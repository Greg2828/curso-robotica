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

# ------------------------------------------------------------------ Seis fichas en la mesa, y encontrarlas con el ojo (desde 8.1)
FICHAS = '''# --- Seis fichas de colores en la mesa ---
FICHAS = {"roja": [0.95, 0.05, 0.05], "verde": [0.05, 0.85, 0.05], "azul": [0.05, 0.15, 1.0], "amarilla": [0.95, 0.85, 0.02], "morada": [0.75, 0.05, 0.85], "celeste": [0.05, 0.85, 0.90]}

def con_fichas(plano):
    for n, (nombre, color) in enumerate(FICHAS.items()):
        plano.worldbody.add_geom(name=nombre, type=mujoco.mjtGeom.mjGEOM_CYLINDER, size=[0.022, 0.004, 0], pos=[0.4, 0.1 * n - 0.25, 0.004], rgba=color + [1], contype=0, conaffinity=0)

def repartir_fichas(semilla):
    """Pone las fichas al azar, separadas entre sí. Devuelve dónde están, en milímetros. La mano no lo mira."""
    azar, sitios = np.random.default_rng(semilla), []
    while len(sitios) < len(FICHAS):
        nuevo = azar.uniform([-300, -1000], [1150, 1000])
        if np.linalg.norm(nuevo) > 200 and all(np.linalg.norm(nuevo - otro) > 120 for otro in sitios):
            sitios.append(nuevo)
    for nombre, sitio in zip(FICHAS, sitios):
        modelo.geom_pos[modelo.geom(nombre).id, :2] = sitio / 1000
    return np.array(sitios)

def ficha_en(imagen, nombre):
    """Dónde sale esa ficha en la foto: columna y fila. Si no se ve entera, nada."""
    color, colores = np.array(FICHAS[nombre]), imagen.reshape(-1, 3) / 255
    tono = colores / np.maximum(np.linalg.norm(colores, axis=1, keepdims=True), 0.01)
    es = (tono @ (color / np.linalg.norm(color)) > 0.985) & (colores.max(axis=1) - colores.min(axis=1) > 0.35)
    filas, columnas = np.nonzero(es.reshape(360, 480))
    if len(filas) < 25 or columnas.min() < 2 or columnas.max() > 477 or filas.min() < 2 or filas.max() > 357:
        return None
    return np.array([columnas.mean(), filas.mean()])

def a_la_mesa(pixel):
    """Del píxel al sitio de la mesa, como en P7.5: sale del ojo en esa dirección y anda hasta la mesa. El brazo sabe dónde está su ojo."""
    foco, ojo, giro = 180 / np.tan(np.radians(modelo.cam_fovy[OJO_ID] / 2)), datos.cam_xpos[OJO_ID], datos.cam_xmat[OJO_ID].reshape(3, 3)
    direccion = giro @ np.array([(pixel[0] - 240) / foco, -(pixel[1] - 180) / foco, -1])
    return None if direccion[2] > -0.1 else 1000 * (ojo - direccion * (ojo[2] - 0.008) / direccion[2])[:2]

'''

# ------------------------------------------------------------------ Lo que el alumno escribió en P8.1, resuelto (desde 8.2)
LLEGAR = '''
# --- De un lugar a una postura, como en P8.1. Un lugar son cuatro números: x, y, alto, y hacia dónde mira la palma ---
SALIDAS = np.array([[159, -66, 141, -75, 69, 0], [32, -114, -141, -105, -58, 0], [90, -66, 120, -75, 69, 0], [-60, -114, -120, -105, -58, 0], [170, -32, 65, -33, 81, 0], [10, -140, -65, -147, -77, 0]], float)

def vuelta_corta(grados):
    """El mismo giro, por el camino corto: entre -180 y 180."""
    return (grados + 180) % 360 - 180

def llevar(postura, sitio, giro, pasos=40):
    """Desde esa postura, da pasos hasta llegar a la meta. Devuelve la postura, y si ha llegado."""
    postura = np.array(postura, float)
    for paso in range(pasos):
        colocar(postura)
        falta = lo_que_falta(sitio, giro)
        if np.linalg.norm(falta[:3]) < 1 and np.linalg.norm(falta[3:]) < 1:
            return vuelta_corta(postura), True
        postura = postura + np.clip(np.linalg.lstsq(tabla_de_cambios(), falta, rcond=None)[0], -20, 20)
    return vuelta_corta(postura), False

def posturas_para(lugar, salidas=SALIDAS):
    """Las posturas que ponen la mano en ese lugar sin chocar. Si no llega, una lista vacía."""
    lugar, valen = np.array(lugar, float), []
    for salida in salidas:
        postura, llega = llevar(salida + [np.degrees(np.arctan2(lugar[1], lugar[0])), 0, 0, 0, 0, 0], *meta(*lugar))
        if llega and not choca() and not any(np.abs(vuelta_corta(postura - otra)).max() < 3 for otra in valen):
            valen.append(postura)
    return valen

def suave(parte):
    """Arrancar y frenar sin tirones (P7.1). De 0 a 1."""
    return 10 * parte**3 - 15 * parte**4 + 6 * parte**5
'''

MIRAR = '''
def mirar_alrededor():
    """Las fichas que encuentra con su ojo, desde 24 sitios (P8.1)."""
    vistos = {nombre: [] for nombre in FICHAS}
    for radio, alto, vuelta in [(350, 350, 0), (550, 250, 180)]:
        for giro in range(-180, 180, 30):
            posturas = posturas_para([radio * np.cos(np.radians(giro)), radio * np.sin(np.radians(giro)), alto, giro + vuelta])
            if posturas:
                colocar(posturas[0])
                imagen = foto("ojo")
                for nombre in FICHAS:
                    pixel = ficha_en(imagen, nombre)
                    sitio = a_la_mesa(pixel) if pixel is not None else None
                    if sitio is not None:
                        vistos[nombre].append(sitio)
    return {nombre: np.median(sitios, axis=0) for nombre, sitios in vistos.items() if sitios}
'''

# ------------------------------------------------------------------ Moverse, como en P8.2, resuelto (desde 8.3)
VIAJAR = '''
# --- Moverse con motores y física, como en P8.2 ---
CADA, TOPE = 0.04, 180                                       # segundos entre órdenes, y lo más deprisa que gira un motor, en grados por segundo

def partes(segundos):
    """Cuánto camino lleva hecho en cada instante: de 0 a 1, arrancando y frenando suave."""
    return suave(np.linspace(0, 1, round(segundos / CADA) + 1))

def cerca_de(postura, final):
    """La postura final, contada desde la de ahora. Cada motor va por el camino corto, menos dos: el codo, que tiene tope, y la segunda muñeca, que por el otro lado metería la mano en el antebrazo."""
    giro = vuelta_corta(final - postura)
    giro[[2, 4]] = (final - postura)[[2, 4]]
    return postura + giro

def mover(camino, vistas=None, espera=1.0):
    """Lo hace de verdad. Devuelve lo más deprisa que ha ido un motor, y si ha tocado algo."""
    colocar(camino[0])
    datos.qvel[:], deprisa, toca = 0, 0, False
    datos.ctrl[6:22] = np.radians(ABIERTA)
    for n, postura in enumerate([*camino, *[camino[-1]] * round(espera / CADA)]):
        datos.ctrl[:6] = np.radians(postura)
        for paso in range(round(CADA / modelo.opt.timestep)):
            mujoco.mj_step(modelo, datos)
        deprisa = max(deprisa, np.degrees(np.abs(datos.qvel[:6]).max()))
        toca = toca or any(datos.contact[k].dist < 0 for k in range(datos.ncon))
        if vistas is not None and n % 2 == 0:
            vistas.append(foto())
    mujoco.mj_kinematics(modelo, datos)
    return deprisa, toca

def al_azar(azar, bajo=85, alto=400):
    """Un lugar cualquiera, ni pegado a la base ni demasiado lejos."""
    while True:
        lugar = azar.uniform([-300, -1000, bajo, -180], [1150, 1000, alto, 180])
        if 250 < np.linalg.norm(lugar[:2]) < 1000:
            return lugar
'''

# ------------------------------------------------------------------ Cajas en la mesa: las de verdad y las que la mano se imagina (desde 8.3)
CAJAS = '''
# --- Cajas: cuatro de verdad (marrones) y ocho imaginadas (azules). Las que no se usan esperan debajo del suelo ---
DE_VERDAD, IMAGINADAS = 4, 8

def con_cajas(plano):
    for n in range(DE_VERDAD + IMAGINADAS):
        caja = plano.worldbody.add_body(name=f"caja {n}", mocap=True, pos=[n, 3, -5])
        caja.add_geom(name=f"caja {n}", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.05, 0.05, 0.05], rgba=[0.72, 0.52, 0.32, 1] if n < DE_VERDAD else [0.25, 0.5, 0.95, 0.35])

def poner_caja(n, x, y, ancho, largo, alto, girada=0):
    """Pone la caja n de pie en la mesa. Todo en milímetros; el giro, en grados."""
    forma, medio = modelo.geom(f"caja {n}").id, np.array([ancho, largo, alto]) / 2000
    modelo.geom_size[forma], modelo.geom_rbound[forma], modelo.geom_aabb[forma, 3:] = medio, np.linalg.norm(medio), medio
    datos.mocap_pos[n], datos.mocap_quat[n] = [x / 1000, y / 1000, medio[2]], [np.cos(np.radians(girada) / 2), 0, 0, np.sin(np.radians(girada) / 2)]

def quitar_cajas(cuales):
    for n in cuales:
        datos.mocap_pos[n] = [n, 3, -5]

def repartir_cajas(semilla, cuantas=3):
    """Cajas de tamaños distintos, en sitios al azar y torcidas. La mano no lo mira. Devuelve lo que ha puesto."""
    azar, puestas = np.random.default_rng(semilla), []
    quitar_cajas(range(DE_VERDAD + IMAGINADAS))
    while len(puestas) < cuantas:
        x, y = azar.uniform([-300, -900], [950, 900])
        if 330 < np.hypot(x, y) < 900 and all(np.hypot(x - otra[0], y - otra[1]) > 300 for otra in puestas):
            puestas.append([x, y, *azar.uniform([100, 100, 120], [180, 180, 400]), azar.uniform(-45, 45)])
            poner_caja(len(puestas) - 1, *puestas[-1])
    return np.array(puestas)
'''

# ------------------------------------------------------------------ El brazo sin ayuda contra la gravedad, y con una pesa en la mano (desde 8.4)
PESO = '''
# --- El brazo sin ayudas: la gravedad tira de él, y puede llevar una pesa atada a la palma ---
TIRON = np.array([2000, 2000, 2000, 500, 500, 500], float)   # con cuánta fuerza tira cada motor por cada radián que le falta para llegar a su orden
PUNTOS = ["codo", "muñeca", "mano"]                          # los tres sitios donde se imagina que está todo su peso

def con_pesa(plano):
    for cuerpo in plano.bodies:
        cuerpo.gravcomp = 0
    pesa = plano.body("palm").add_body(name="pesa", pos=HUECO_EN_LA_PALMA)
    pesa.add_geom(name="pesa", type=mujoco.mjtGeom.mjGEOM_SPHERE, size=[0.03, 0, 0], mass=0.001, contype=0, conaffinity=0, rgba=[0.85, 0.2, 0.2, 1])

def poner_pesa(kilos):
    """Cambia lo que pesa la bola roja que lleva atada a la palma. Con 0, no se ve."""
    pesa = modelo.body("pesa").id
    modelo.body_mass[pesa], modelo.body_inertia[pesa] = max(kilos, 0.001), max(kilos, 0.001) * 4e-4
    modelo.geom("pesa").rgba[3], modelo.geom("pesa").size[0] = float(kilos > 0), 0.02 + 0.008 * kilos

def puntos_y_tabla():
    """De cada punto (codo, muñeca, mano): dónde está, y la tabla de cambios de C8.1: cuántos metros se mueve en x, y, z por cada radián de cada motor."""
    sitios, tablas = [], []
    for punto in ["forearm_link", "wrist_2_link", None]:
        tabla = np.zeros((3, modelo.nv))
        if punto is None:
            mujoco.mj_jacSite(modelo, datos, tabla, None, HUECO_ID)
            sitios.append(datos.site_xpos[HUECO_ID].copy())
        else:
            mujoco.mj_jacBody(modelo, datos, tabla, None, modelo.body(punto).id)
            sitios.append(datos.body(punto).xpos.copy())
        tablas.append(tabla[:, :6].copy())
    return np.array(sitios), np.array(tablas)

def cuanto_suben(postura):
    """Una tabla de 6 motores por 3 puntos: cuántos metros sube cada punto por cada radián que gira cada motor."""
    colocar(postura)
    return puntos_y_tabla()[1][:, 2, :].T

def quieta(postura, orden=None, segundos=1.0):
    """Le da una orden (si no dices otra, la propia postura) y espera a que se pare. Devuelve dónde acaba la mano, en milímetros."""
    colocar(postura)
    datos.qvel[:], datos.ctrl[:6], datos.ctrl[6:22] = 0, np.radians(postura if orden is None else orden), np.radians(ABIERTA)
    for paso in range(round(segundos / modelo.opt.timestep)):
        mujoco.mj_step(modelo, datos)
    mujoco.mj_kinematics(modelo, datos)
    mujoco.mj_comPos(modelo, datos)
    return la_mano()[0].copy()

def lo_que_empuja(azar):
    """Lo que siente que empuja cada motor, en newtons por metro. Con ruido, como en uno de verdad."""
    return datos.actuator_force[:6] + azar.normal(size=6) * [0.5, 0.5, 0.5, 0.1, 0.1, 0.1]

def seguir(camino, ordenes, vistas=None, espera=0.6):
    """Hace el camino con esas órdenes. Devuelve, en cada instante, a cuántos milímetros está la mano de donde debería."""
    quieta(camino[0], ordenes[0], 1.5)
    quieto, desvios, pasos = round(espera / CADA), [], round(CADA / modelo.opt.timestep)
    camino, ordenes = np.concatenate([camino, [camino[-1]] * quieto]), np.concatenate([ordenes, [ordenes[-1]] * quieto])
    for n in range(1, len(camino)):
        for paso in range(1, pasos + 1):
            datos.ctrl[:6] = np.radians(ordenes[n - 1] + (ordenes[n] - ordenes[n - 1]) * paso / pasos)
            mujoco.mj_step(modelo, datos)
        if vistas is not None and n % 2 == 0:
            vistas.append(foto())
        mujoco.mj_kinematics(modelo, datos)
        esta, guarda = la_mano()[0].copy(), datos.qpos.copy()
        colocar(camino[n])
        desvios.append(np.linalg.norm(esta - la_mano()[0]))
        datos.qpos[:] = guarda
    return np.array(desvios)
'''

# ------------------------------------------------------------------ El ojo de profundidad del brazo (desde 8.4; P8.3 lleva el suyo)
HONDO = '''
# --- El ojo de profundidad: por cada píxel, a cuántos milímetros está lo que se ve (P7.6) ---
hondo = mujoco.Renderer(modelo, height=90, width=120)
hondo.enable_depth_rendering()
columna, fila = np.meshgrid(np.arange(120) + 0.5, np.arange(90) + 0.5)
FOCO = 45 / np.tan(np.radians(30))
RAYOS = np.stack([(columna - 60) / FOCO, -(fila - 45) / FOCO, -np.ones((90, 120))], axis=2)

def hondura():
    """Lo que ve ahora el ojo de profundidad, en milímetros."""
    mujoco.mj_forward(modelo, datos)
    hondo.update_scene(datos, "ojo")
    return 1000 * hondo.render()
'''
