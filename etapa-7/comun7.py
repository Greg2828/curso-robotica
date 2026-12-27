"""Piezas comunes a los cuadernos de la etapa 7. Se añaden detrás de TALLER y DIECISEIS (herramientas/cuaderno.py) y de los
bloques de las etapas anteriores. Si cambias algo aquí, regenera los cuadernos que lo lleven."""

# ------------------------------------------------------------------ Una muñeca que se mueve, y vasos en la mesa (desde 7.1)
MUNECA = '''
# --- La mano, con muñeca. El suelo es la mesa. Medidas en milímetros y grados, desde el centro de la mesa ---
import copy
from mujoco import rollout
FOTO_FIJA = mujoco.mjtState.mjSTATE_FULLPHYSICS              # todo lo que hace falta guardar para seguir una simulación
NUCLEOS = os.cpu_count() or 1
TOPE_MOTOR = 0.5                                             # N·m, como en la etapa 6
ABIERTA = np.array([10, 0, 0, 0] * 3 + [0, 30, 0, 0], float)
HUECO = np.array([-0.020, 0.025, 0.157])                     # el hueco de la mano, medido en la mano quieta de siempre (P6.1)
OJO_NUEVO, OJO_MIRA = np.array([0, -0.23, -0.12]), np.array([0.01, 0, 0.05])      # ahora la mano viaja: su ojo mira hacia donde va, por encima del pulgar
DE_LADO = np.array([[0, 0, 1], [-1, 0, 0], [0, -1, 0]], float)                  # la palma mira hacia +x, los dedos hacia -y y el pulgar arriba
EJES_MUNECA = ["x", "y", "z", "giro", "cabeceo", "balanceo"]
FRENOS_DEDOS = np.array([0.086, 0.029, 0.072, 0.029, 0.086, 0.029, 0.060, 0.024, 0.086, 0.029, 0.086, 0.029, 0.072, 0.035, 0.072, 0.035])

def mano_con_muneca():
    """El plano de la mano, de lado, con seis motores que la llevan a donde sea. Con todo a cero, su hueco está en el centro de la mesa."""
    plano = mujoco.MjSpec.from_file("menagerie/leap_hand/scene_right.xml")
    palma, q = plano.body("palm"), np.zeros(4)
    ejes = DE_LADO @ np.diag([1.0, -1, -1])
    delante = (OJO_MIRA - OJO_NUEVO) / np.linalg.norm(OJO_MIRA - OJO_NUEVO)
    derecha = np.cross(delante, [0, -1, 0]) / np.linalg.norm(np.cross(delante, [0, -1, 0]))
    palma.add_camera(name="ojo", pos=(HUECO + OJO_NUEVO - PALMA_EN_EL_MUNDO) * AL_REVES, xyaxes=np.concatenate([derecha * AL_REVES, np.cross(derecha, delante) * AL_REVES]), fovy=60)
    mujoco.mju_mat2Quat(q, ejes.flatten())
    palma.quat, palma.pos = q, -DE_LADO @ (HUECO - PALMA_EN_EL_MUNDO)
    ancla = ejes.T @ (DE_LADO @ (HUECO - PALMA_EN_EL_MUNDO))                    # los giros, alrededor del hueco de la mano
    for nombre, eje in zip(EJES_MUNECA, [[1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 0, 1], [0, 1, 0], [1, 0, 0]]):
        recto = nombre in "xyz"
        palma.add_joint(name="muñeca " + nombre, type=mujoco.mjtJoint.mjJNT_SLIDE if recto else mujoco.mjtJoint.mjJNT_HINGE,
                        axis=ejes.T @ np.array(eje, float), pos=[0, 0, 0] if recto else ancla, damping=60 if recto else 2)
        motor_nuevo = plano.add_actuator(name="muñeca " + nombre, target="muñeca " + nombre, trntype=mujoco.mjtTrn.mjTRN_JOINT)
        motor_nuevo.gainprm[0], motor_nuevo.biastype, motor_nuevo.biasprm[1] = (4000, mujoco.mjtBias.mjBIAS_AFFINE, -4000) if recto else (120, mujoco.mjtBias.mjBIAS_AFFINE, -120)
    for cuerpo in plano.bodies:
        if cuerpo.name != "world":
            cuerpo.gravcomp = 1                              # la muñeca aguanta el peso de la mano, como un brazo de verdad
    for dedo in DEDOS:
        centro = [0, -0.055, -0.0145] if dedo == "pulgar" else [0, -0.045, 0.0145]
        plano.body(ULTIMA_PIEZA[dedo]).add_site(name="piel_" + dedo, type=mujoco.mjtGeom.mjGEOM_SPHERE, size=[0.03, 0, 0], pos=centro, rgba=[0, 0, 0, 0])
        plano.add_sensor(name="tacto_" + dedo, type=mujoco.mjtSensor.mjSENS_TOUCH, objtype=mujoco.mjtObj.mjOBJ_SITE, objname="piel_" + dedo)
    plano.worldbody.add_site(name="mesa", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.8, 0.8, 0.02], rgba=[0, 0, 0, 0])
    plano.add_sensor(name="mesa", type=mujoco.mjtSensor.mjSENS_TOUCH, objtype=mujoco.mjtObj.mjOBJ_SITE, objname="mesa")         # la mesa también tiene piel: así se mide el golpe
    plano.worldbody.add_camera(name="fuera", pos=[0.42, -0.50, 0.42], fovy=45)
    plano.option.timestep, plano.option.impratio, plano.option.noslip_iterations = 0.004, 10, 3
    return plano

def afinar_todo(mundo):
    mundo.actuator_gainprm[:16, 0], mundo.actuator_biasprm[:16, 1], mundo.actuator_biasprm[:16, 2] = 3.5, -3.5, 0
    mundo.actuator_forcelimited[:16], mundo.actuator_forcerange[:16] = 1, [-TOPE_MOTOR, TOPE_MOTOR]
    mundo.dof_damping[6:22] = FRENOS_DEDOS
'''

# ------------------------------------------------------------------ Vasos de pie en la mesa, y muchas mesas a la vez (desde 7.1)
MESAS = '''
# --- Muchas mesas a la vez: en cada una, la mano y sus vasos ---
def con_vasos(plano, medidas):
    """Un vaso por cada (radio, alto, color), en milímetros. El primero es el que se coge; los demás estorban."""
    for n, (radio, alto, color) in enumerate(medidas):
        vaso = plano.worldbody.add_body(name=f"vaso {n}", pos=[0.6, 0.2 * n, alto / 2000])
        vaso.add_freejoint(name=f"vaso {n}")
        vaso.add_geom(name=f"vaso {n}", type=mujoco.mjtGeom.mjGEOM_CYLINDER, size=[radio / 1000, alto / 2000, 0], mass=0.15, rgba=color, priority=1, condim=4,
                      friction=[0.8, 0.005, 0.0001], solref=[0.01, 1], solimp=[0.9, 0.95, 0.001, 0.5, 2])

def montar_mesa(medidas):
    """Dos planos iguales: uno para hacer fotos, y otro sin adornos, que pesa diez veces menos, para simular muchos a la vez."""
    global modelo, datos, camara, LIGERA, copias, motor, RESERVA, DONDE_VASO, LIMITES, PIEL
    planos = [mano_con_muneca(), mano_con_muneca()]
    for plano in planos:
        con_vasos(plano, medidas)
    for forma in list(planos[1].geoms):
        if forma.contype == 0 and forma.conaffinity == 0:
            planos[1].delete(forma)
    usadas = {forma.meshname for forma in planos[1].geoms}
    for malla in list(planos[1].meshes):
        if malla.name not in usadas:
            planos[1].delete(malla)
    modelo, LIGERA = planos[0].compile(), planos[1].compile()
    afinar_todo(modelo)
    afinar_todo(LIGERA)
    datos = mujoco.MjData(modelo)
    modelo.mat("black").rgba = [0.45, 0.50, 0.58, 1]
    for dedo in YEMAS:
        modelo.geom(YEMAS[dedo]).matid = -1
        modelo.geom(YEMAS[dedo]).rgba = COLORES[dedo] + [1]
    revelar(modelo)
    camara, RESERVA = "ojo", []
    DONDE_VASO = [modelo.joint(f"vaso {n}").qposadr[0] for n in range(len(medidas))]
    LIMITES = np.degrees(modelo.jnt_range[6:22])
    PIEL = [LIGERA.sensor("tacto_" + dedo).adr[0] for dedo in DEDOS]
    copias = [mujoco.MjData(LIGERA) for _ in range(NUCLEOS)]
    motor = rollout.Rollout(nthread=NUCLEOS if NUCLEOS > 1 else 0)

A_METROS = np.array([0.001] * 3 + [np.pi / 180] * 3)         # la muñeca se manda en milímetros y grados

class Mesas:
    """Tantas mesas como sitios. `sitios` dice dónde está cada vaso: mesas x vasos x 2, en milímetros. `casa`, dónde empieza la mano."""
    def __init__(self, sitios, casa=(-250, 0, 250, 0, 0, 0), pesos=None, roces=None):
        sitios = np.asarray(sitios, float)
        self.fisica = np.zeros((len(sitios), mujoco.mj_stateSize(modelo, FOTO_FIJA)))
        self.fisica[:, 1:7] = np.asarray(casa) * A_METROS
        self.fisica[:, 7:23] = np.radians(ABIERTA)
        for n, sitio in enumerate(DONDE_VASO):
            self.fisica[:, 1 + sitio:3 + sitio] = sitios[:, n] / 1000
            self.fisica[:, 3 + sitio] = modelo.geom(f"vaso {n}").size[1]
            self.fisica[:, 4 + sitio] = 1
        self.muneca, self.dedos = np.tile(np.asarray(casa, float), (len(sitios), 1)), np.tile(ABIERTA, (len(sitios), 1))
        self.mundos = LIGERA if pesos is None and roces is None else self.a_medida(len(sitios), pesos, roces)

    def a_medida(self, cuantas, pesos, roces):
        """Un mundo por mesa, cada uno con el peso y el roce de su vaso."""
        while len(RESERVA) < cuantas:
            RESERVA.append(copy.deepcopy(LIGERA))
        for n in range(cuantas):
            peso = (150 if pesos is None else pesos[n]) / 1000
            for cual in range(len(DONDE_VASO)):
                vaso = LIGERA.body(f"vaso {cual}").id
                RESERVA[n].body_mass[vaso], RESERVA[n].body_inertia[vaso] = peso, LIGERA.body_inertia[vaso] * peso / LIGERA.body_mass[vaso]
                RESERVA[n].geom_friction[LIGERA.geom(f"vaso {cual}").id, 0] = 0.8 if roces is None else roces[n]
            mujoco.mj_setConst(RESERVA[n], copias[0])
        return RESERVA[:cuantas]

    def mover(self, muneca=None, dedos=None, segundos=1.0, camino=None, todo=False):
        """Lleva la muñeca y los dedos a esos sitios. `camino(t)`, de 0 a 1, dice cómo se reparte el tiempo. Con `todo`, devuelve cada paso."""
        pasos = max(1, round(segundos / LIGERA.opt.timestep))
        t = np.linspace(1 / pasos, 1, pasos)
        t = (t if camino is None else camino(t))[None, :, None]
        muneca = self.muneca if muneca is None else np.broadcast_to(np.asarray(muneca, float), self.muneca.shape)
        dedos = self.dedos if dedos is None else np.broadcast_to(np.asarray(dedos, float), self.dedos.shape)
        ordenes = np.concatenate([np.radians(self.dedos[:, None] + (dedos - self.dedos)[:, None] * t), (self.muneca[:, None] + (muneca - self.muneca)[:, None] * t) * A_METROS], axis=2)
        estados, sensores = motor.rollout(self.mundos, copias, self.fisica, ordenes)
        self.piel = sensores[:, :, PIEL]                     # lo que han notado las yemas en cada paso: mesas x pasos x 4, en newtons
        self.golpe = sensores[:, :, LIGERA.sensor("mesa").adr[0]]                   # y lo que ha notado la mesa
        self.fisica, self.muneca, self.dedos = estados[:, -1].copy(), muneca.copy(), dedos.copy()
        return estados if todo else None

    def vaso(self, cual=0, estados=None):
        """Dónde está ese vaso (milímetros; el centro) y cuántos grados está inclinado."""
        estados, sitio = self.fisica if estados is None else estados, 1 + DONDE_VASO[cual]
        q = estados[..., sitio + 3:sitio + 7]
        return estados[..., sitio:sitio + 3] * 1000, np.degrees(np.arccos(np.clip(1 - 2 * (q[..., 1] ** 2 + q[..., 2] ** 2), -1, 1)))

    def mirar(self, cual=0, desde="fuera"):
        """Una foto de una de las mesas: desde fuera, o desde el ojo de la mano."""
        mujoco.mj_setState(modelo, datos, self.fisica[cual], FOTO_FIJA)
        if desde == "fuera":
            atras = np.array([0.55, -0.62, 0.45]) / np.linalg.norm([0.55, -0.62, 0.45])
            derecha = np.cross([0, 0, 1], atras) / np.linalg.norm(np.cross([0, 0, 1], atras))
            modelo.cam_pos[modelo.camera("fuera").id] = np.array([0, 0, 0.12]) + 0.85 * atras
            mujoco.mju_mat2Quat(modelo.cam_quat[modelo.camera("fuera").id], np.stack([derecha, np.cross(atras, derecha), atras], axis=1).flatten())
        mujoco.mj_forward(modelo, datos)
        fotografo.update_scene(datos, desde)
        return fotografo.render().copy()
'''

# ------------------------------------------------------------------ Coger un cilindro: ponerse detrás, cerrar, subir (desde 7.2)
COGER = '''
# --- Un intento de coger. Cada mesa tiene todos los cilindros, y solo uno está a mano: los demás esperan lejos ---
PUNO_DE_LADO = np.array([60, 0, 45, 35] * 3 + [80, 10, 40, 40] + [0], float)    # cerrar sin más. El último número: cuántos milímetros de más se acerca la palma

def suave(t):
    """Arranca y frena poco a poco (P7.1)."""
    return 10 * t**3 - 15 * t**4 + 6 * t**5

def mesa_con(cuales, semilla=0, baile=5, pesos=None, roces=None):
    """Una mesa por cada número de `cuales`, con ese cilindro delante de la mano, a 12 cm. No está justo donde ella cree: falla hasta `baile` milímetros."""
    cuales = np.asarray(cuales)
    sitios = np.full((len(cuales), len(DONDE_VASO), 2), 2000.0) + 200 * np.arange(len(DONDE_VASO))[None, :, None]
    sitios[np.arange(len(cuales)), cuales] = np.random.default_rng(semilla).uniform(-baile, baile, (len(cuales), 2))
    return Mesas(sitios, casa=(-120, 0, 85, 0, 0, 0), pesos=pesos, roces=roces)

def el_suyo(mesas, cuales):
    """De cada mesa, el sitio de su cilindro y lo inclinado que está."""
    todos = [mesas.vaso(n) for n in range(len(DONDE_VASO))]
    return np.array([todos[n][0][mesa] for mesa, n in enumerate(cuales)]), np.array([todos[n][1][mesa] for mesa, n in enumerate(cuales)])

def coger(posturas, cuales, semilla, creidos=None, **mesa):
    """Se acerca, cierra, sube 12 cm y aguanta medio segundo. Devuelve cuántos milímetros ha subido cada cilindro, lo inclinado que ha quedado, y las mesas.
    `creidos`: el diámetro que la mano cree que tiene cada uno, y que decide dónde se para la palma. Si no se dice, el de verdad."""
    posturas, cuales = np.asarray(posturas, float), np.asarray(cuales)
    mesas = mesa_con(cuales, semilla, **mesa)
    radios, altos = np.array([modelo.geom(f"vaso {n}").size[:2] * 1000 for n in range(len(DONDE_VASO))]).T
    cerca = 25 - (radios[cuales] if creidos is None else np.asarray(creidos) / 2) - posturas[:, 16]            # la palma se para justo delante: cuanto más gordo, más lejos del centro
    sitio = lambda alto: np.column_stack([cerca, np.zeros(len(cuales)), np.full(len(cuales), alto), np.zeros((len(cuales), 3))])
    mesas.mover(sitio(85.0), segundos=0.6, camino=suave)
    mesas.mover(dedos=np.clip(posturas[:, :16], *LIMITES.T), segundos=0.5)
    mesas.mover(segundos=0.2)
    mesas.mover(sitio(205.0), segundos=0.8, camino=suave)
    mesas.mover(segundos=0.5)
    donde, inclinado = el_suyo(mesas, cuales)
    return donde[:, 2] - altos[cuales], inclinado, mesas

def notan(mesas):
    """Los newtons que nota cada yema, de media, en las últimas dos décimas de segundo."""
    return mesas.piel[:, -50:].mean(axis=1)

def cuantas_lo_tocan(mesas):
    """De 0 a 1: qué parte de las cuatro yemas toca el **cilindro**, y no otro dedo. Medio newton ya cuenta como tocarlo del todo."""
    yemas = {LIGERA.body(ULTIMA_PIEZA[dedo]).id: n for n, dedo in enumerate(DEDOS)}
    vasos = {LIGERA.body(f"vaso {n}").id for n in range(len(DONDE_VASO))}
    fuerzas, una, d = np.zeros((len(mesas.fisica), 4)), np.zeros(6), copias[0]
    for mesa, estado in enumerate(mesas.fisica):
        mujoco.mj_setState(LIGERA, d, estado, FOTO_FIJA)
        d.ctrl[:16], d.ctrl[16:22] = np.radians(mesas.dedos[mesa]), mesas.muneca[mesa] * A_METROS
        mujoco.mj_forward(LIGERA, d)
        for k in range(d.ncon):
            a, b = (LIGERA.geom_bodyid[g] for g in (d.contact[k].geom1, d.contact[k].geom2))
            yema, otro = (a, b) if a in yemas else (b, a)
            if yema in yemas and otro in vasos:
                mujoco.mj_contactForce(LIGERA, d, k, una)
                fuerzas[mesa, yemas[yema]] += una[0]
    return np.clip(fuerzas / 0.5, 0, 1).mean(axis=1)

def de_cerca(mesas, mesa, cual, vueltas=180, sube=-5):
    """Una foto con la cámara pegada al cilindro. `vueltas` y `sube` dicen desde qué lado, en grados."""
    mujoco.mj_setState(modelo, datos, mesas.fisica[mesa], FOTO_FIJA)
    mujoco.mj_forward(modelo, datos)
    suelta = mujoco.MjvCamera()
    suelta.lookat[:], suelta.distance, suelta.azimuth, suelta.elevation = datos.body(f"vaso {cual}").xpos, 0.42, vueltas, sube
    fotografo.update_scene(datos, suelta)
    return fotografo.render()

def bien_cogido(sube, inclinado):
    return (np.asarray(sube) > 100) & (np.asarray(inclinado) < 10)

def medir_en_la_foto(imagen):
    """Lo ancho que se ve lo azul, en píxeles; a qué distancia está el cilindro del ojo, en milímetros; y el foco de la cámara.
    El ancho se mide de lado a lado, en la dirección en la que el cilindro es más estrecho, y en las filas de en medio."""
    rojo, verde, azul = (imagen[:, :, n].astype(int) for n in range(3))
    filas, columnas = np.nonzero((azul > 90) & (rojo * 2 < azul) & (verde * 2 < azul))
    if len(filas) < 30:
        return np.nan, 1.0, 1.0
    centro, ojo = np.array([columnas.mean(), filas.mean()]), modelo.camera("ojo").id
    foco = 180 / np.tan(np.radians(modelo.cam_fovy[ojo] / 2))
    puntos = np.stack([columnas, filas], axis=1) - centro
    _, ejes = np.linalg.eigh(np.cov(puntos.T))               # el eje corto y el largo de la mancha
    corto, largo = puntos @ ejes[:, 0], puntos @ ejes[:, 1]
    medio = np.abs(largo) < 12
    distancia = 1000 * np.linalg.norm(datos.cam_xpos[ojo] - np.array([0, 0, 0.07]))
    return np.ptp(corto[medio]) + 1, distancia, foco
'''

# ------------------------------------------------------------------ Las tres posturas que encontró P7.2, para no volver a buscarlas (desde C7.2)
COGIDAS = '''
# --- Lo que la mano aprendió en P7.2: una postura para 30, otra para 50 y otra para 70 mm ---
COGIDAS = np.array([[64.0, 1.1, 34.1, 23.9, 58.7, 2.1, 76.2, 101.0, 55.6, -1.9, 47.5, 51.2, 102.9, 20.5, 63.8, 83.4, -3.0],
                    [70.3, 5.1, 89.6, 75.9, 64.5, 0.4, 89.9, 92.8, 64.7, -0.1, 82.6, 57.5, 78.7, 0.3, 53.8, 28.7, -4.8],
                    [61.1, -0.9, 67.4, 49.4, 69.7, -0.5, 60.5, 43.7, 58.1, 0.8, 64.7, 40.7, 116.1, 19.3, 42.3, 58.3, -4.9]])


def postura_para(diametro, posturas=COGIDAS):
    """Busca entre qué dos tamaños conocidos cae, y mezcla sus posturas (P7.2)."""
    diametro = np.clip(diametro, 30, 70)
    n = min(int((diametro - 30) // 20), 1)
    parte = (diametro - 30 - 20 * n) / 20
    return (1 - parte) * posturas[n] + parte * posturas[n + 1]
'''

# ------------------------------------------------------------------ El vaso con agua (desde 7.4)
AGUA = '''
# --- Un vaso de papel de 7 cm de ancho y 14 de alto. Dentro, el agua: una parte va quieta con el vaso, y otra se balancea de lado a lado ---
RADIO_VASO, ALTO_VASO, PAPEL = 0.035, 0.140, 15.0            # metros, metros y gramos
OLA = 1.841                                                  # el número de la primera ola en un recipiente redondo

def olas(lleno):
    """Para un vaso con tantos milímetros de agua: qué parte del agua se balancea, y cuántas veces por segundo."""
    fondo = OLA * max(lleno, 1.0) / 1000 / RADIO_VASO
    return min(0.455 / (max(lleno, 1.0) / 1000 / RADIO_VASO) * np.tanh(fondo), 0.8), np.sqrt(OLA * 9.81 / RADIO_VASO * np.tanh(fondo)) / (2 * np.pi)

def montar_vaso_con_agua(estorbos=()):
    """Como `montar_mesa`, con un solo vaso, que lleva dentro una masa que se balancea."""
    global con_vasos
    antes = con_vasos
    def con_agua(plano, medidas):
        antes(plano, medidas)
        agua = plano.body("vaso 0").add_body(name="agua", pos=[0, 0, 0], mass=0.05, inertia=[1e-5, 1e-5, 1e-5], explicitinertial=True)
        for nombre, eje in [("ola x", [1, 0, 0]), ("ola y", [0, 1, 0])]:
            agua.add_joint(name=nombre, type=mujoco.mjtJoint.mjJNT_SLIDE, axis=eje, stiffness=10, damping=0.02)
        vaso = plano.body("vaso 0")
        for n in range(32):                                  # para las fotos, el vaso es hueco: 32 tablillas de papel en corro
            angulo = 2 * np.pi * n / 32
            vaso.add_geom(name=f"papel {n}", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.0005, RADIO_VASO * np.tan(np.pi / 32) + 0.0002, ALTO_VASO / 2], mass=0, contype=0, conaffinity=0,
                          pos=[RADIO_VASO * np.cos(angulo), RADIO_VASO * np.sin(angulo), 0], quat=[np.cos(angulo / 2), 0, 0, np.sin(angulo / 2)], rgba=[0.05, 0.15, 1, 1])
        vaso.add_geom(name="agua", type=mujoco.mjtGeom.mjGEOM_CYLINDER, size=[RADIO_VASO - 0.001, 0.03, 0], mass=0, contype=0, conaffinity=0, rgba=[0.30, 0.85, 0.90, 1])
    con_vasos = con_agua
    try:
        montar_mesa([(1000 * RADIO_VASO, 1000 * ALTO_VASO, [0.05, 0.15, 1, 1]), *estorbos])
    finally:
        con_vasos = antes
    modelo.geom("vaso 0").rgba[3] = 0                        # el macizo, que es el que se toca, no sale en la foto

def mirar_vaso(mesas, mesa, lleno, desde="ojo"):
    """Una foto con el agua a su altura."""
    alto = max(lleno, 0.5) / 2000
    modelo.geom("agua").size[1], modelo.geom("agua").pos[2] = alto, alto - ALTO_VASO / 2
    return mesas.mirar(mesa, desde)

def llenar(mundo, lleno, quieta=False):
    """Pone en ese mundo un vaso con tantos milímetros de agua (de 0 a 120). Con `quieta`, es hielo: pesa igual y no se mueve."""
    vaso, agua, gramos = mundo.body("vaso 0").id, mundo.body("agua").id, 1e6 * np.pi * RADIO_VASO**2 * lleno / 1000
    parte, frecuencia = olas(lleno)
    movil = 0.001 if quieta or lleno < 5 else parte * gramos / 1000
    fija, alto = gramos / 1000 - movil if lleno >= 5 else 0.0, lleno / 2000 - ALTO_VASO / 2                  # el centro del agua, visto desde el centro del vaso
    papel = PAPEL / 1000
    mundo.body_mass[vaso], mundo.body_ipos[vaso, 2] = papel + fija, fija * alto / (papel + fija)
    mundo.body_inertia[vaso] = (papel + fija) * np.array([ALTO_VASO**2 / 12 + RADIO_VASO**2 / 4] * 2 + [RADIO_VASO**2 / 2])
    mundo.body_mass[agua], mundo.body_inertia[agua], mundo.body_pos[agua, 2] = movil, movil * 1e-4, alto
    for nombre in ["ola x", "ola y"]:
        mundo.jnt_stiffness[mundo.joint(nombre).id] = movil * (2 * np.pi * frecuencia) ** 2
        mundo.dof_damping[mundo.joint(nombre).dofadr[0]] = 2 * 0.04 * movil * 2 * np.pi * frecuencia
    mujoco.mj_setConst(mundo, copias[0])

def con_agua_dentro(mesas, llenos, quietas=None):
    """A cada mesa, su vaso con tantos milímetros de agua."""
    while len(RESERVA) < len(llenos):
        RESERVA.append(copy.deepcopy(LIGERA))
    for n, lleno in enumerate(llenos):
        llenar(RESERVA[n], lleno, False if quietas is None else quietas[n])
    mesas.mundos = RESERVA[:len(llenos)]
    return mesas

def oleaje(estados, llenos):
    """Cuántos grados se inclina el agua dentro del vaso, en cada paso."""
    donde = 1 + modelo.joint("ola x").qposadr[0]
    aparta = np.linalg.norm(estados[..., donde:donde + 2], axis=-1)
    w2 = np.array([(2 * np.pi * olas(lleno)[1]) ** 2 for lleno in llenos])
    return np.degrees(np.arctan(aparta * w2.reshape(-1, *[1] * (aparta.ndim - 1)) / 9.81))
'''
