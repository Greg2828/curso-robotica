"""Piezas comunes a los cuadernos de la etapa 2. Se añaden detrás de TALLER y DIECISEIS (herramientas/cuaderno.py) y de
MUNDOS (etapa-1/comun.py). Si cambias algo aquí, regenera los cuadernos de la etapa que lo lleven."""

# ------------------------------------------------------------------ El cuerpo de la mano: piezas, postura relajada y firmas
CUERPO = '''
# --- El cuerpo de la mano: 17 piezas y 16 articulaciones ---
DEDOS = ["indice", "corazon", "anular", "pulgar"]
PIEZAS = ["palma"] + [f"{dedo} {n}" for dedo in ["índice", "corazón", "anular", "pulgar"] for n in [1, 2, 3, 4]]
PADRE = {PIEZAS[i]: PIEZAS[int(modelo.body_parentid[i + 1]) - 1] for i in range(1, 17)}     # de qué pieza cuelga cada una
MUEVE = {NOMBRES[i]: PIEZAS[i + 1] for i in range(16)}                                       # qué pieza mueve cada articulación
RELAJADA = [25, 0, 30, 20, 25, 0, 30, 20, 25, 0, 30, 20, 30, 20, 20, 10]

def ponerse(postura):
    """Empieza de cero, va a esa postura y espera seis décimas a que la mano se quede quieta."""
    mujoco.mj_resetData(modelo, datos)
    mandar(postura)
    mujoco.mj_step(modelo, datos, nstep=300)

def ver_yemas():
    """Lo que ve el ojo: una tabla de cuatro filas, una por dedo, con la columna y la fila de su yema."""
    imagen = foto()
    return np.array([buscar_yema(imagen, dedo) or [np.nan, np.nan] for dedo in DEDOS])

def firma(motor, grados=15, postura=RELAJADA):
    """Mueve un solo motor esos grados. Devuelve cuánto se ha movido cada yema en la foto: cuatro filas, columna y fila."""
    ponerse(postura)
    antes = ver_yemas()
    datos.ctrl[motor] += np.radians(grados)
    mujoco.mj_step(modelo, datos, nstep=300)
    return np.nan_to_num(ver_yemas() - antes)
'''

# ------------------------------------------------------------------ Ajustar los 16 motores, desde P2.2
AJUSTE = '''
import copy

# --- Ajustar los motores: la rigidez y el freno de cada uno ---
PIEZAS_CON_YEMA = [modelo.body(nombre).id for nombre in ("if_ds", "mf_ds", "rf_ds", "th_ds")]
MASAS = modelo.body_mass.copy()

def ajustar_motores(rigidez, frenos):
    """Pone la rigidez y el freno de los 16 motores. Vale un número para todos o una lista de 16."""
    rigidez = np.ones(16) * rigidez
    modelo.actuator_gainprm[:, 0] = rigidez
    modelo.actuator_biasprm[:, 1] = -rigidez
    modelo.actuator_biasprm[:, 2] = 0
    modelo.dof_damping[:] = frenos

def poner_dedales(gramos):
    """Un dedal de esos gramos en cada yema. En la foto no se ven."""
    modelo.body_mass[:] = MASAS
    modelo.body_mass[PIEZAS_CON_YEMA] += gramos / 1000

MODELO_GORDO = copy.copy(modelo)                 # la misma mano, con 3 milímetros de más por todas partes
MODELO_GORDO.geom_margin[:] = 0.003
ENSAYO = mujoco.MjData(MODELO_GORDO)

def se_tocan(postura):
    """¿Se tocan los dedos en esa postura, o les falta muy poco?"""
    ENSAYO.qpos[:] = np.radians(postura)
    mujoco.mj_forward(MODELO_GORDO, ENSAYO)
    return ENSAYO.ncon > 0

def posturas_al_azar(cuantas, azar):
    """Posturas en las que los dedos no se tocan: una lista de listas de 16 grados."""
    desde = np.array([10, -8, 0, 0] * 3 + [10, 0, 0, 0])
    hasta = np.array([75, 8, 65, 45] * 3 + [65, 45, 35, 35])
    buenas = []
    while len(buenas) < cuantas:
        postura = azar.uniform(desde, hasta).tolist()
        if not se_tocan(postura):
            buenas.append(postura)
    return buenas

def moverse(postura, segundos=0.6):
    """Parte de la postura relajada, da la orden de golpe y apunta los 16 ángulos cada 4 milésimas."""
    ponerse(RELAJADA)
    mandar(postura)
    paginas = []
    for _ in range(round(segundos / 0.004)):
        mujoco.mj_step(modelo, datos, nstep=2)
        paginas.append(datos.qpos.copy())
    return np.degrees(paginas)

def examinar(posturas):
    """Va a cada postura. Devuelve, de cada motor, lo peor de todas: lo que rebota y lo lejos que se queda, en grados."""
    rebotes, errores = [], []
    for postura in posturas:
        diario = moverse(postura)
        final = diario[-1]
        sentido = np.sign(final - diario[0])                         # hacia dónde se ha movido de verdad
        rebotes.append(((diario - final) * sentido).max(axis=0))
        errores.append(np.abs(final - postura))
    return np.max(rebotes, axis=0), np.max(errores, axis=0)

def peso_que_aguantan():
    """Con los dedos en horizontal, que es lo peor, la fuerza de giro que necesita cada motor solo para sostener la mano."""
    mujoco.mj_resetData(modelo, datos)
    mujoco.mj_forward(modelo, datos)
    return np.abs(datos.qfrc_bias).copy()
'''

# ------------------------------------------------------------------ Motores con defectos, desde P2.3
REALES = '''
# --- Motores de verdad: con tope de fuerza, retraso y ruido ---
FRENOS_22 = np.array([0.086, 0.029, 0.072, 0.029, 0.086, 0.029, 0.060, 0.024,      # los que encontró la mano en P2.2
                      0.086, 0.029, 0.086, 0.029, 0.072, 0.035, 0.072, 0.035])
REAL = {"tope": 1000, "retraso": 0, "ruido": 0}
SUERTE = np.random.default_rng(0)

def motores_reales(tope=0.93, retraso=10, ruido=1):
    """tope: fuerza de giro máxima, en N·m. retraso: lo que tarda el ángulo en llegar, en milésimas. ruido: en grados."""
    REAL.update(tope=tope, retraso=retraso, ruido=ruido)
    modelo.actuator_forcelimited[:] = 1
    modelo.actuator_forcerange[:] = [-tope, tope]

def motores_perfectos():
    """Los de siempre: fuerza de sobra, al instante y sin ruido."""
    motores_reales(1000, 0, 0)

def leer_sensores():
    """Los 16 ángulos, como los daría un sensor de verdad: cada lectura sale un poco distinta."""
    return np.degrees(datos.qpos) + SUERTE.normal(0, REAL["ruido"], 16)

def seguir(postura, segundos=0.6):
    """La mano sigue desde donde está hacia esa postura, con sus defectos. Devuelve el diario de ángulos verdaderos."""
    orden = np.radians(postura)
    cola = [datos.qpos.copy()] * (REAL["retraso"] // 2)              # cada paso son 2 milésimas
    diario = []
    for _ in range(round(segundos / 0.002)):
        cola.append(datos.qpos.copy())
        cree = cola.pop(0) + np.radians(SUERTE.normal(0, REAL["ruido"], 16))
        datos.ctrl[:] = orden + datos.qpos - cree                    # el muelle tira según lo que cree
        mujoco.mj_step(modelo, datos)
        diario.append(datos.qpos.copy())
    return np.degrees(diario)

def examinar_de_verdad(posturas):
    """De cada motor, lo peor de todas las posturas: lo que se queda lejos y lo que tiembla cuando ya debería estar quieto."""
    errores, temblores = [], []
    for postura in posturas:
        ponerse(RELAJADA)
        final = seguir(postura)[-50:]
        errores.append(np.abs(final.mean(axis=0) - postura))
        temblores.append(final.max(axis=0) - final.min(axis=0))
    return np.max(errores, axis=0), np.max(temblores, axis=0)

def barras(valores, titulo, limite=None):
    """Dieciséis barras, una por motor, con el color de su dedo."""
    colores = [c for c in ["#d42020", "#0f8a5f", "#8e3bd0", "#c08a00"] for _ in range(4)]
    plt.figure(figsize=(10.5, 3.2))
    plt.bar(range(16), valores, color=colores)
    if limite is not None:
        plt.axhline(limite, color="#3b444b", linewidth=1.2, linestyle="--")
    plt.xticks(range(16), [n.replace(" ", chr(10)) for n in NOMBRES], fontsize=7)
    plt.title(titulo, fontsize=11)
    plt.show()
'''

# ------------------------------------------------------------------ El ojo dentro de la mano, desde P2.4
OJO = '''
# --- El ojo montado en la mano, desde P2.4 ---
FRENOS_BUENOS = np.array([0.086, 0.029, 0.072, 0.029, 0.086, 0.029, 0.060, 0.024, 0.086, 0.029, 0.086, 0.029, 0.072, 0.035, 0.072, 0.035])
OJO_SITIO, OJO_HACIA, OJO_APERTURA = [-0.15, 0.0, 0.40], [0.02, 0.0, 0.13], 50
PALMA_EN_EL_MUNDO = np.array([0, 0, 0.1])            # la palma está boca arriba: su «y» y su «z» van al revés que las del mundo
AL_REVES = np.array([1, -1, -1])

def mirar_desde(sitio, hacia):
    """Las tres direcciones de un ojo que está en 'sitio' y mira 'hacia': su derecha, su arriba y su delante. Cada una mide 1."""
    delante = np.array(hacia, float) - np.array(sitio, float)
    delante = delante / np.sqrt((delante ** 2).sum())
    derecha = np.array([delante[1], -delante[0], 0.0])
    if np.abs(derecha).max() < 0.001:                # mira justo hacia abajo
        derecha = np.array([0.0, -1.0, 0.0])
    derecha = derecha / np.sqrt((derecha ** 2).sum())
    return derecha, np.cross(derecha, delante), delante

def montar_ojo(sitio=OJO_SITIO, hacia=OJO_HACIA, apertura=OJO_APERTURA, bolitas=False, carton=None):
    """Construye la mano otra vez, con una cámara atornillada a la palma. Desde ahora, foto() usa ese ojo.
    bolitas: en vez de pintar la yema, le pone una bolita de color en la punta. carton: pone un cartón en ese sitio."""
    global modelo, datos, fotografo, camara
    derecha, arriba, delante = mirar_desde(sitio, hacia)
    plano = mujoco.MjSpec.from_file("menagerie/leap_hand/scene_right.xml")
    plano.body("palm").add_camera(name="ojo", pos=(np.array(sitio) - PALMA_EN_EL_MUNDO) * AL_REVES,
                                  xyaxes=np.concatenate([derecha * AL_REVES, arriba * AL_REVES]), fovy=apertura)
    if bolitas:
        for dedo, pieza, punta in [("indice", "if_ds", [-0.0008, -0.054, 0.0145]), ("corazon", "mf_ds", [-0.0008, -0.054, 0.0145]),
                                   ("anular", "rf_ds", [-0.0008, -0.054, 0.0145]), ("pulgar", "th_ds", [-0.0008, -0.0661, -0.0145])]:
            plano.body(pieza).add_geom(name="bolita_" + dedo, type=mujoco.mjtGeom.mjGEOM_SPHERE, size=[0.004, 0, 0], pos=punta,
                                       rgba=COLORES[dedo] + [1], contype=0, conaffinity=0, mass=0)
    if carton:
        plano.worldbody.add_geom(name="carton", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.035, 0.045, 0.001], pos=carton,
                                 rgba=[0.42, 0.29, 0.16, 1], contype=0, conaffinity=0)
    modelo = plano.compile()
    datos = mujoco.MjData(modelo)
    modelo.mat("black").rgba = [0.45, 0.50, 0.58, 1]
    for dedo in YEMAS:
        modelo.geom(YEMAS[dedo]).matid = -1
        modelo.geom(YEMAS[dedo]).rgba = [0.30, 0.34, 0.40, 1] if bolitas else COLORES[dedo] + [1]
    fotografo.close()
    fotografo = mujoco.Renderer(modelo, height=360, width=480)
    fotografo.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
    fotografo.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False
    camara = "ojo"
    ajustar_motores(3.5, FRENOS_BUENOS)
    ponerse(RELAJADA)
'''

# ------------------------------------------------------------------ El balbuceo y su álbum, desde P2.5
ALBUM = '''
# --- El álbum: dónde se guarda y cómo se lee ---
from pathlib import Path

def carpeta_de_datos():
    """La carpeta datos/ del curso. Si el cuaderno está suelto, como en Colab, una a su lado."""
    for sitio in [Path.cwd(), *Path.cwd().parents]:
        if (sitio / "herramientas" / "cuaderno.py").exists():
            return sitio / "datos"
    return Path("datos")

DESDE = np.array([10, -8, 0, 0] * 3 + [10, 0, 0, 0])               # entre estos grados se balbucea
HASTA = np.array([75, 8, 65, 45] * 3 + [65, 45, 35, 35])

def yemas_de(imagen):
    """Dónde ve el ojo cada yema, con decimales: cuatro filas, columna y fila. Lo que no se ve sale como nan."""
    rojo, verde, azul = (imagen[:, :, n].astype(np.int16) for n in range(3))
    manchas = [(rojo > 100) & (verde * 3 < rojo) & (azul * 3 < rojo), (verde > 100) & (rojo * 2 < verde) & (azul * 2 < verde),
               (rojo > 100) & (azul * 3 > rojo * 2) & (verde * 3 < rojo), (rojo > 100) & (verde * 3 > rojo * 2) & (azul * 3 < rojo)]
    sitios = []
    for mancha in manchas:
        cuantos = mancha.sum()
        sitios.append([mancha.sum(axis=0) @ np.arange(480) / cuantos, mancha.sum(axis=1) @ np.arange(360) / cuantos] if cuantos >= 5 else [np.nan, np.nan])
    return np.array(sitios)

def ir_a(postura):
    """La mano va desde donde esté hasta esa postura y espera cuatro décimas a quedarse quieta."""
    mandar(postura)
    mujoco.mj_step(modelo, datos, nstep=200)
'''
