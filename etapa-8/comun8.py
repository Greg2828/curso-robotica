"""Piezas comunes a los cuadernos de la etapa 8. Se añaden detrás de TALLER y DIECISEIS (herramientas/cuaderno.py) y de los
bloques de las etapas anteriores. Si cambias algo aquí, regenera los cuadernos que lo lleven."""

# ------------------------------------------------------------------ El brazo UR5e, con la mano atornillada por el dorso (desde 8.1)
BRAZO = '''
# --- El brazo: un UR5e de Universal Robots, con la mano atornillada por el dorso. Va en su propia carpeta, para no pisar la de la mano ---
!test -d brazos || git clone -q --filter=blob:none --sparse https://github.com/google-deepmind/mujoco_menagerie brazos 2>/dev/null
!cd brazos && git sparse-checkout set universal_robots_ur5e 2>/dev/null && git checkout -q 0b8773ab17a2472e819ac366cd9f73d4df352435 2>/dev/null
import warnings
warnings.filterwarnings("ignore", message="Attach")
MOTORES_BRAZO = ["base", "hombro", "codo", "muñeca 1", "muñeca 2", "muñeca 3"]
ABIERTA = np.array([10, 0, 0, 0] * 3 + [0, 30, 0, 0], float)
HUECO_EN_LA_PALMA = np.array([-0.020, -0.025, -0.057])       # el hueco de la mano, visto desde la palma
OJO_EN_LA_PALMA, OJO_MIRA_A = np.array([-0.020, 0.205, 0.063]), np.array([-0.010, -0.025, -0.107])       # el mismo ojo de la etapa 7
REPOSO = np.array([159, -66, 141, -75, 69, 0], float)        # el brazo recogido, con la mano delante

def mano_en_brazo():
    """El plano del brazo, con la mano puesta. Los motores 0 a 5 son del brazo, y los 6 a 21, de los dedos."""
    plano = mujoco.MjSpec.from_file("brazos/universal_robots_ur5e/scene.xml")
    for material in plano.materials:                         # los dos planos tienen un color que se llama «black»
        if material.name == "black":
            material.name = "negro del brazo"
    for cuerpo in plano.bodies:
        for forma in cuerpo.geoms:
            if forma.material == "black":
                forma.material = "negro del brazo"
        if cuerpo.name != "world":
            cuerpo.gravcomp = 1                              # el brazo ya sabe aguantar su propio peso. En 8.4 verás cómo
    mano = mujoco.MjSpec.from_file("menagerie/leap_hand/right_hand.xml")
    palma, q = mano.body("palm"), np.zeros(4)
    gira = np.diag([-1.0, 1, -1])                            # el dorso, contra la brida del brazo
    mujoco.mju_mat2Quat(q, gira.flatten())
    palma.quat, palma.pos = q, -gira @ np.array([-0.048, -0.037, 0.041])
    palma.add_site(name="hueco", pos=HUECO_EN_LA_PALMA, size=[0.001, 0, 0], rgba=[0, 0, 0, 0])
    delante = (OJO_MIRA_A - OJO_EN_LA_PALMA) / np.linalg.norm(OJO_MIRA_A - OJO_EN_LA_PALMA)
    derecha = np.cross(delante, [0, 1, 0]) / np.linalg.norm(np.cross(delante, [0, 1, 0]))
    palma.add_camera(name="ojo", pos=OJO_EN_LA_PALMA, xyaxes=np.concatenate([derecha, np.cross(derecha, delante)]), fovy=60)
    for cuerpo in mano.bodies:
        if cuerpo.name != "world":
            cuerpo.gravcomp = 1
    plano.attach(mano, site=plano.site("attachment_site"), prefix="")
    plano.worldbody.add_camera(name="fuera", pos=[1.35, -1.35, 1.15], fovy=45)
    return plano

def montar_brazo(cosas=None):
    """Monta el brazo, la mano y lo que añada `cosas(plano)`. El suelo es la mesa, y el brazo está atornillado en su centro."""
    global modelo, datos, fotografo, HUECO_ID, OJO_ID
    plano = mano_en_brazo()
    if cosas is not None:
        cosas(plano)
    modelo = plano.compile()
    datos = mujoco.MjData(modelo)
    modelo.mat("black").rgba = [0.45, 0.50, 0.58, 1]
    for yema in YEMAS.values():
        modelo.geom(yema).matid, modelo.geom(yema).rgba = -1, [0.30, 0.34, 0.40, 1]
    HUECO_ID, OJO_ID = modelo.site("hueco").id, modelo.camera("ojo").id
    fotografo.close()
    fotografo = mujoco.Renderer(modelo, height=360, width=480)
    fotografo.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False
    colocar(REPOSO)

def colocar(postura, dedos=ABIERTA):
    """Pone el brazo en esos seis ángulos, en grados. Es colocar, no mover: aquí no hay motores ni golpes."""
    datos.qpos[:6], datos.qpos[6:22] = np.radians(postura), np.radians(dedos)
    mujoco.mj_kinematics(modelo, datos)
    mujoco.mj_comPos(modelo, datos)

def la_mano():
    """Dónde está el hueco de la mano (milímetros, desde la base del brazo) y cómo está girada."""
    return 1000 * datos.site_xpos[HUECO_ID], datos.site_xmat[HUECO_ID].reshape(3, 3).copy()

def meta(x, y, alto=85, hacia=0):
    """La mano que queremos: el hueco en ese sitio, la palma mirando hacia ese lado (grados), los dedos tumbados y el pulgar arriba."""
    mira = np.array([np.cos(np.radians(hacia)), np.sin(np.radians(hacia)), 0])
    return np.array([x, y, alto], float), np.stack([np.cross([0, 0, 1], -mira), [0, 0, 1], -mira], axis=1)

def lo_que_falta(sitio, giro):
    """Seis números: los milímetros y los grados que faltan para estar ahí."""
    esta, girada = la_mano()
    gira = giro @ girada.T
    q, eje = np.zeros(4), np.zeros(3)
    mujoco.mju_mat2Quat(q, gira.flatten())
    mujoco.mju_quat2Vel(eje, q, 1.0)
    return np.concatenate([sitio - esta, np.degrees(eje)])

def tabla_de_cambios():
    """Seis filas (milímetros y grados de la mano) y seis columnas: qué cambia si cada motor gira un grado."""
    mueve, gira = np.zeros((3, modelo.nv)), np.zeros((3, modelo.nv))
    mujoco.mj_jacSite(modelo, datos, mueve, gira, HUECO_ID)
    return np.concatenate([1000 * np.radians(1) * mueve[:, :6], gira[:, :6]])

def choca():
    """¿Toca el brazo o la mano la mesa, a sí mismo u otra cosa?"""
    mujoco.mj_collision(modelo, datos)
    return any(datos.contact[k].dist < 0 for k in range(datos.ncon))

def foto(desde="fuera"):
    """Una foto desde fuera, o desde el ojo de la mano."""
    if desde == "fuera":
        atras = np.array([1.5, -1.5, 1.0]) / np.linalg.norm([1.5, -1.5, 1.0])
        derecha = np.cross([0, 0, 1], atras) / np.linalg.norm(np.cross([0, 0, 1], atras))
        modelo.cam_pos[modelo.camera("fuera").id] = np.array([0.25, 0, 0.25]) + 1.75 * atras
        mujoco.mju_mat2Quat(modelo.cam_quat[modelo.camera("fuera").id], np.stack([derecha, np.cross(atras, derecha), atras], axis=1).flatten())
    mujoco.mj_forward(modelo, datos)
    fotografo.update_scene(datos, desde)
    return fotografo.render().copy()
'''
