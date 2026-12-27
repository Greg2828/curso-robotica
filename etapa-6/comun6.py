"""Piezas comunes a los cuadernos de la etapa 6. Se añaden detrás de TALLER y DIECISEIS (herramientas/cuaderno.py) y de los
bloques de las etapas anteriores. Si cambias algo aquí, regenera los cuadernos que lo lleven."""

# ------------------------------------------------------------------ Un cubo suelto en la palma, y la mano que se da la vuelta (desde 6.1)
PALMA = '''
# --- Un cubo suelto sobre la palma. Las medidas del cubo, en milímetros, desde el centro del hueco de la mano ---
import copy
from mujoco import rollout
FOTO_FIJA = mujoco.mjtState.mjSTATE_FULLPHYSICS              # todo lo que hace falta guardar para seguir una simulación
NUCLEOS = os.cpu_count() or 1
LADO = 0.05                                                  # el cubo: 5 cm de lado
HUECO = np.array([-0.020, 0.025, 0.157])                     # dónde descansa el centro del cubo, en metros
TOPE_MOTOR = 0.5                                             # N·m. El motor de verdad da 0,93 un momento; esto lo aguanta un rato
ABIERTA = np.array([10, 0, 0, 0] * 3 + [0, 30, 0, 0], float)
LIMITES = np.zeros((16, 2))                                  # hasta dónde gira cada motor, en grados

def con_cubo(plano):
    cubo = plano.worldbody.add_body(name="cubo", pos=HUECO)
    cubo.add_freejoint(name="cubo")
    cubo.add_geom(name="cubo", type=mujoco.mjtGeom.mjGEOM_BOX, size=[LADO / 2] * 3, mass=0.06, rgba=[0.05, 0.15, 1, 1],
                  friction=[0.8, 0.005, 0.0001], priority=1, condim=4)
    plano.worldbody.add_camera(name="fuera", pos=[0.4, 0, 0.15], fovy=40)

GIRADAS = {}

def montar_palma(cosas=con_cubo):
    global DONDE_CUBO, copias, motor
    montar_tacto(cosas)
    modelo.opt.timestep = 0.004
    modelo.opt.noslip_iterations = 3                         # que lo que está quieto no se escurra poco a poco
    modelo.actuator_forcelimited[:16], modelo.actuator_forcerange[:16] = 1, [-TOPE_MOTOR, TOPE_MOTOR]
    LIMITES[:] = np.degrees(modelo.jnt_range[:16])
    DONDE_CUBO = modelo.joint("cubo").qposadr[0]
    copias = [mujoco.MjData(modelo) for _ in range(NUCLEOS)]
    motor = rollout.Rollout(nthread=NUCLEOS if NUCLEOS > 1 else 0)
    GIRADAS.clear()

montar_palma()

def ver_cubo(imagen):
    """El centro de lo azul de la foto: columna y fila. Es el de P4.1."""
    rojo, verde, azul = (imagen[:, :, n].astype(int) for n in range(3))
    filas, columnas = np.nonzero((azul > 100) & (rojo * 2 < azul) & (verde * 2 < azul))
    return np.array([columnas.mean(), filas.mean()]) if len(filas) >= 5 else np.array([np.nan, np.nan])

def gravedad_vista(grados):
    """Hacia dónde tira la gravedad, vista desde la mano, cuando la mano ha girado esos grados. Con 0, la palma mira arriba; con 180, abajo."""
    return 9.81 * np.array([0, np.sin(np.radians(grados)), -np.cos(np.radians(grados))])

def girada(grados):
    """La misma mano, con la gravedad que notaría girada esos grados."""
    grados = round(float(grados), 3)
    if grados not in GIRADAS:
        GIRADAS[grados] = copy.deepcopy(modelo)
        GIRADAS[grados].opt.gravity[:] = gravedad_vista(grados)
    return GIRADAS[grados]

class Palmas:
    """Tantas manos como pidas, cada una con su cubo en la palma. Se mueven todas a la vez."""
    def __init__(self, cuantas, semilla=0, baile=8, giro=12):
        azar = np.random.default_rng(semilla)
        self.fisica = np.zeros((cuantas, mujoco.mj_stateSize(modelo, FOTO_FIJA)))
        self.fisica[:, 1:17] = np.radians(ABIERTA)
        c = 1 + DONDE_CUBO
        self.fisica[:, c:c + 3] = HUECO
        self.fisica[:, c:c + 2] += azar.uniform(-baile, baile, (cuantas, 2)) / 1000        # el cubo no cae siempre en el mismo sitio
        ladeado = np.radians(azar.uniform(-giro, giro, cuantas)) / 2
        self.fisica[:, c + 3], self.fisica[:, c + 6] = np.cos(ladeado), np.sin(ladeado)
        self.ordenes = np.tile(ABIERTA, (cuantas, 1))

    def mover(self, ordenes, segundos, grados=0):
        """Lleva los motores a esas órdenes, poco a poco, durante esos segundos, con la mano girada esos grados."""
        pasos = max(1, round(segundos / modelo.opt.timestep))
        ordenes = np.broadcast_to(np.asarray(ordenes, float), self.ordenes.shape)
        camino = self.ordenes[:, None] + (ordenes - self.ordenes)[:, None] * np.linspace(1 / pasos, 1, pasos)[None, :, None]
        self.fisica = motor.rollout(girada(grados), copias, self.fisica, np.radians(camino))[0][:, -1].copy()
        self.ordenes = ordenes.copy()

    @property
    def cubo(self):
        """Dónde está cada cubo, en milímetros desde el hueco."""
        return (self.fisica[:, 1 + DONDE_CUBO:4 + DONDE_CUBO] - HUECO) * 1000

    def mirar(self, cual, desde="ojo", grados=0):
        """Una foto de una de las manos, desde el ojo o desde fuera."""
        mujoco.mj_setState(modelo, datos, self.fisica[cual], FOTO_FIJA)
        mujoco.mj_forward(modelo, datos)
        if desde == "ojo":
            return foto().copy()
        g = np.radians(grados)                                # la cámara de fuera ve la mano dar la vuelta: gira al revés que la gravedad
        arriba, lado = np.array([0, -np.sin(g), np.cos(g)]), np.array([0, np.cos(g), np.sin(g)])
        atras = np.array([1.0, 0, 0]) * np.cos(0.35) + arriba * np.sin(0.35)
        modelo.cam_pos[modelo.camera("fuera").id] = HUECO + 0.42 * atras
        ejes = np.stack([lado, np.cross(atras, lado), atras], axis=1)
        mujoco.mju_mat2Quat(modelo.cam_quat[modelo.camera("fuera").id], ejes.flatten())
        mujoco.mj_forward(modelo, datos)
        suelo = modelo.geom("floor")
        antes, suelo.matid, suelo.rgba = (suelo.matid.copy(), suelo.rgba.copy()), -1, [0, 0, 0, 0]          # sin suelo, que marearía
        fotografo.update_scene(datos, "fuera")
        suelo.matid, suelo.rgba = antes
        return fotografo.render().copy()
'''

# ------------------------------------------------------------------ Muchos agarres distintos, y la mesa de tortura (desde 6.2)
AGARRES = '''
# --- Una colección de agarres, sus toques y la mesa de tortura ---
from scipy.optimize import linprog
ROCE = 0.8                                                   # el del cubo
PESO = np.array([0, 0, 0.06 * 9.81])                         # el del cubo con la mano boca abajo, en newtons: tira hacia fuera de la palma
ALREDEDOR = np.array([[x, y, z] for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if abs(x) + abs(y) + abs(z) in (1, 3)], float)
ALREDEDOR = ALREDEDOR / np.linalg.norm(ALREDEDOR, axis=1, keepdims=True)                                # 14 direcciones, repartidas
MANDO_Y_EMPUJON = int(mujoco.mjtState.mjSTATE_CTRL | mujoco.mjtState.mjSTATE_XFRC_APPLIED)

class Toque:
    """Un sitio donde la mano toca el cubo. sitio: en metros, desde el centro del cubo. normal: hacia dónde empuja de frente. aprieta: en newtons."""
    def __init__(self, sitio, normal, aprieta, pieza):
        self.sitio, self.normal, self.aprieta, self.pieza = sitio, normal, aprieta, pieza

def toques_de(fisica, ordenes, grados=180):
    """Todos los sitios donde la mano toca el cubo."""
    mundo = girada(grados)
    mesa = mujoco.MjData(mundo)
    mujoco.mj_setState(mundo, mesa, fisica, FOTO_FIJA)
    mesa.ctrl[:16] = np.radians(ordenes)
    mujoco.mj_forward(mundo, mesa)
    cubo, lista = mundo.body("cubo").id, []
    for n in range(mesa.ncon):
        toque = mesa.contact[n]
        cuerpos = [mundo.geom_bodyid[toque.geom1], mundo.geom_bodyid[toque.geom2]]
        if cubo in cuerpos:
            fuerza = np.zeros(6)
            mujoco.mj_contactForce(mundo, mesa, n, fuerza)
            otro, signo = (cuerpos[0], 1) if cuerpos[1] == cubo else (cuerpos[1], -1)
            if fuerza[0] > 0.02:
                nombre = mundo.body(otro).name
                pieza = "palma" if nombre == "palm" else {"if": "índice", "mf": "corazón", "rf": "anular", "th": "pulgar"}[nombre[:2]]
                lista.append(Toque(toque.pos - mesa.xpos[cubo], signo * toque.frame.reshape(3, 3)[0], fuerza[0], pieza))
    return lista

class Agarre:
    """Una mano boca abajo que sostiene el cubo: cómo está todo, qué se le ha mandado y dónde toca."""
    def __init__(self, fisica, ordenes):
        self.fisica, self.ordenes = fisica, ordenes
        self.toques = toques_de(fisica, ordenes)

def coleccion(semilla, cuantos=40):
    """Prueba 256 posturas muy distintas y se queda con las que sostienen el cubo boca abajo."""
    azar = np.random.default_rng(semilla)
    puno = np.array([60, 0, 40, 30] * 3 + [60, 20, 40, 30], float)
    posturas = puno + (azar.uniform(*LIMITES.T, (256, 16)) - puno) * azar.uniform(0, 1, (256, 1))
    manos = Palmas(256, semilla, baile=0, giro=0)
    manos.mover(ABIERTA, 0.2)
    manos.mover(posturas, 0.6)
    for grados in range(15, 181, 15):
        manos.mover(posturas, 1 / 12, grados)
    manos.mover(posturas, 1, 180)
    buenas = np.flatnonzero(np.linalg.norm(manos.cubo, axis=1) < 45)[:cuantos]
    return [Agarre(manos.fisica[cual], posturas[cual]) for cual in buenas]

def torturar(agarres, hasta=15, segundos=1):
    """Empuja cada cubo en las 14 direcciones, cada vez más fuerte, y apunta con cuántos newtons se escapa. Devuelve agarres x direcciones."""
    pasos, cubo, aguantes = round(segundos / modelo.opt.timestep), modelo.body("cubo").id, []
    fisica, donde = np.array([agarre.fisica for agarre in agarres]), slice(1 + DONDE_CUBO, 4 + DONDE_CUBO)
    empuje = np.linspace(0, hasta, pasos)
    for direccion in ALREDEDOR:
        mandos = np.zeros((len(agarres), pasos, 16 + 6 * modelo.nbody))
        mandos[:, :, :16] = np.radians([agarre.ordenes for agarre in agarres])[:, None]
        mandos[:, :, 16 + 6 * cubo:19 + 6 * cubo] = empuje[:, None] * direccion
        camino = motor.rollout(girada(180), copias, fisica, mandos, control_spec=MANDO_Y_EMPUJON)[0][:, :, donde]
        escapa = np.linalg.norm(camino - fisica[:, None, donde], axis=2) > 0.03
        aguantes.append(np.where(escapa.any(axis=1), empuje[escapa.argmax(axis=1)], hasta))
    return np.array(aguantes).T
'''

# ------------------------------------------------------------------ Cada mano con un cubo distinto, y empujones (desde 6.3)
VARIADAS = '''
# --- Manos en mundos distintos: cada cubo, con su peso y su roce ---
def con_cubo_a_medida(plano):
    global PLANO
    con_cubo(plano)
    cubo = plano.geom("cubo")                                # contactos algo más blandos: con cubos de 30 gramos, los duros dan tirones
    cubo.solref, cubo.solimp = [0.01, 1], [0.9, 0.95, 0.001, 0.5, 2]
    PLANO = plano

def montar_variadas():
    """La misma mano, y otra igual sin adornos: pesa diez veces menos en la memoria, y así caben muchas, cada una con su cubo."""
    global LIGERA, RESERVA
    montar_palma(con_cubo_a_medida)
    modelo.opt.impratio = 10
    plano = PLANO.copy()
    for forma in list(plano.geoms):
        if (forma.contype == 0 and forma.conaffinity == 0) or forma.name == "floor":
            plano.delete(forma)
    usadas = {forma.meshname for forma in plano.geoms}
    for malla in list(plano.meshes):
        if malla.name not in usadas:
            plano.delete(malla)
    LIGERA, RESERVA = plano.compile(), []
    for cosa in ["actuator_gainprm", "actuator_biasprm", "actuator_forcelimited", "actuator_forcerange", "dof_damping"]:
        getattr(LIGERA, cosa)[:] = getattr(modelo, cosa)
    for cosa in ["timestep", "noslip_iterations", "impratio"]:
        setattr(LIGERA.opt, cosa, getattr(modelo.opt, cosa))
    copias[:] = [mujoco.MjData(LIGERA) for _ in range(NUCLEOS)]

class Variadas(Palmas):
    """Como Palmas, pero el cubo de cada mano tiene su peso (en gramos) y su roce. Y se le pueden dar empujones."""
    def __init__(self, pesos, roces, semilla=0, baile=8, giro=12):
        super().__init__(len(pesos), semilla, baile, giro)
        self.pesos, self.roces = np.asarray(pesos, float), np.asarray(roces, float)

    def preparar(self, grados):
        """Pone a punto un mundo para cada mano."""
        while len(RESERVA) < len(self.pesos):
            RESERVA.append(copy.deepcopy(LIGERA))
        cubo, forma = LIGERA.body("cubo").id, LIGERA.geom("cubo").id
        for mundo, peso, roce in zip(RESERVA, self.pesos, self.roces):
            veces = peso / 1000 / LIGERA.body_mass[cubo]
            if mundo.body_mass[cubo] != LIGERA.body_mass[cubo] * veces:
                mundo.body_mass[cubo], mundo.body_inertia[cubo] = LIGERA.body_mass[cubo] * veces, LIGERA.body_inertia[cubo] * veces
                mujoco.mj_setConst(mundo, copias[0])         # rehace lo que depende del peso. Sin esta línea, los cubos salen volando
            mundo.geom_friction[forma, 0] = roce
            mundo.opt.gravity[:] = gravedad_vista(grados)
        return RESERVA[:len(self.pesos)]

    def mover(self, ordenes, segundos, grados=0, empujon=None):
        """Como en Palmas. `empujon`: una flecha para cada mano, en newtons, que empuja su cubo todo ese rato."""
        pasos = max(1, round(segundos / LIGERA.opt.timestep))
        ordenes = np.broadcast_to(np.asarray(ordenes, float), self.ordenes.shape)
        camino = self.ordenes[:, None] + (ordenes - self.ordenes)[:, None] * np.linspace(1 / pasos, 1, pasos)[None, :, None]
        manda = np.zeros((len(self.pesos), pasos, 16 + 6 * LIGERA.nbody))
        manda[:, :, :16] = np.radians(camino)
        if empujon is not None:
            c = 16 + 6 * LIGERA.body("cubo").id
            manda[:, :, c:c + 3] = np.asarray(empujon)[:, None]
        que = mujoco.mjtState.mjSTATE_CTRL | mujoco.mjtState.mjSTATE_XFRC_APPLIED
        self.fisica = motor.rollout(self.preparar(grados), copias, self.fisica, manda, control_spec=int(que))[0][:, -1].copy()
        self.ordenes = ordenes.copy()

montar_variadas()
'''

# ------------------------------------------------------------------ Aprender con la nube que se encoge, en mundos distintos (desde 6.3)
NUBE = '''
# --- La nube de P6.1, ahora con un cubo distinto en cada mano, y con empujones ---
PUNO = np.array([60, 0, 40, 30] * 3 + [60, 20, 40, 30], float)
ANCHO = np.array([25, 8, 25, 25] * 3 + [30, 30, 30, 30], float)

def ensayar(posturas, pesos, roces, semilla, newtons=0):
    """Cada mano cierra, se da la vuelta, y luego recibe cinco empujones. Devuelve una tabla de momentos x manos: ¿seguía ahí el cubo?"""
    posturas = np.broadcast_to(posturas, (len(pesos), 16))
    manos, azar, dentro = Variadas(pesos, roces, semilla), np.random.default_rng(semilla + 5), []
    manos.mover(ABIERTA, 0.12)
    manos.mover(posturas, 0.4)
    al_cerrar = manos.cubo.copy()
    for grados in range(30, 181, 30):
        manos.mover(posturas, 0.1, grados)
        dentro.append(np.linalg.norm(manos.cubo - al_cerrar, axis=1) < 45)
    for vez in range(5):
        manos.mover(posturas, 0.12, 180, un_empujon(azar.normal(size=(len(pesos), 3)), newtons))
        manos.mover(posturas, 0.05, 180)
        dentro.append(np.linalg.norm(manos.cubo - al_cerrar, axis=1) < 45)
    return np.array(dentro)

def aprender(cubos, semilla, newtons=0, vueltas=10):
    """La nube entera: 32 posturas por vuelta, y cada una se prueba con 4 cubos, para que no gane una por suerte.
    `cubos(azar, cuantos)` sortea los pesos y los roces. Devuelve la postura, y cuántas aguantaban en cada vuelta."""
    azar, centro, ancho, llegan = np.random.default_rng(semilla), PUNO, ANCHO, []
    for vuelta in range(vueltas):
        posturas = np.clip(centro + ancho * azar.normal(size=(32, 16)), *LIMITES.T)
        dentro = ensayar(np.repeat(posturas, 4, axis=0), *cubos(azar, 128), 1000 * semilla + vuelta, newtons)
        notas = dentro.mean(axis=0).reshape(32, 4).mean(axis=1)
        mejores = posturas[np.argsort(-notas)[:8]]
        centro, ancho = mejores.mean(axis=0), np.maximum(mejores.std(axis=0), 3)
        llegan.append(dentro[-1].mean())
    return centro, llegan
'''

# ------------------------------------------------------------------ Sopesar antes de apretar (desde 6.4)
SOPESAR = '''
# --- Sopesar: menear el cubo un segundo, antes de decidir cuánto apretar ---
AGARRE = np.array([72.0, 1.5, 49.0, 22.3, 75.6, 0.0, 59.0, 22.6, 86.3, -16.1, 73.3, 23.2, 99.6, 16.1, 43.8, 67.3])     # el de P6.3
MENEO = [0, 12, 24, 35, 24, 12, 0, -12, -24, -35, -24, -12, 0]                 # cuánto se inclina la mano en cada mirada, en grados. Luego abre
FLOJO = 0.75                                                                   # con qué cierre se sopesa: 0 es la mano abierta; 1, el agarre entero

PASO_MOTOR = 360 / 4096                                                        # el motor de la mano cuenta su ángulo de 0,088 en 0,088 grados

def cerrar_a(cierres):
    """Las posturas que corresponden a esos cierres."""
    return np.clip(ABIERTA + np.reshape(cierres, (-1, 1)) * (AGARRE - ABIERTA), *LIMITES.T)

def sentir(manos, grados, instante):
    """Lo que nota cada mano, 24 números: 2 del ojo (en qué píxel está el cubo), 16 de los motores (en qué ángulo están), 4 de la piel, y 2 que ya sabe
    (cuánto se ha inclinado y qué instante es). El ojo calcula el píxel con la fórmula de P2.4, que es mucho más rápido que hacer la foto."""
    mesa, filas = copias[0], []
    for cual, mundo in enumerate(manos.preparar(grados)):
        mujoco.mj_setState(mundo, mesa, manos.fisica[cual], FOTO_FIJA)
        mesa.ctrl[:16] = np.radians(manos.ordenes[cual])
        mujoco.mj_forward(mundo, mesa)
        ojo_ve = a_pixel(manos.fisica[cual, 1 + DONDE_CUBO:4 + DONDE_CUBO] * 1000)
        nota_la_piel = [mesa.sensor("tacto_" + dedo).data[0] for dedo in DEDOS]
        filas.append(np.concatenate([np.clip(ojo_ve, -100, 600), PASO_MOTOR * np.round(np.degrees(mesa.qpos[:16]) / PASO_MOTOR), nota_la_piel, [grados, instante]]))
    return np.array(filas)

def sopesar(pesos, roces, semilla):
    """Cierra flojo, menea el cubo y vuelve a abrir. Devuelve las manos, ya abiertas y con el cubo en la palma, y lo que han sentido: cubos x 14 miradas x 24 números."""
    manos, miradas = Variadas(pesos, roces, semilla), []
    manos.mover(ABIERTA, 0.12)
    manos.mover(cerrar_a([FLOJO]), 0.4)
    for instante, grados in enumerate(MENEO):
        manos.mover(manos.ordenes, 0.1, grados)
        miradas.append(sentir(manos, grados, instante))
    manos.mover(ABIERTA, 0.4)
    miradas.append(sentir(manos, 0, 13))
    return manos, np.stack(miradas, axis=1)

def dar_la_vuelta(manos, cierres, semilla):
    """Cierra hasta ahí, se pone boca abajo y recibe cuatro empujones de 1 newton. Devuelve si aguanta cada una, y cuánto se cansa, de 0 a 1.
    El 1 es la mitad de la fuerza de sus motores: lo que pueden hacer mucho rato sin quemarse."""
    posturas, azar = cerrar_a(cierres), np.random.default_rng(semilla)
    manos.mover(posturas, 0.4)
    for grados in range(30, 181, 30):
        manos.mover(posturas, 0.1, grados)
    for vez in range(4):
        hacia = azar.normal(size=(len(manos.pesos), 3))
        manos.mover(posturas, 0.12, 180, hacia / np.linalg.norm(hacia, axis=1, keepdims=True))
        manos.mover(posturas, 0.05, 180)
    fuerza = np.minimum(modelo.actuator_gainprm[0, 0] * np.abs(np.radians(manos.ordenes) - manos.fisica[:, 1:17]), TOPE_MOTOR)
    return np.linalg.norm(manos.cubo, axis=1) < 45, np.minimum(fuerza.mean(axis=1) / (TOPE_MOTOR / 2), 1)
'''

# ------------------------------------------------------------------ Girar el cubo sobre la palma (desde 6.6)
GIRO = '''
# --- Un baile: cada motor va y viene a su aire, una vez por segundo, y se corrige con lo que ve ---
CADA = 0.1                                                   # segundos entre dos miradas
SUELTA = np.array([45, 0, 35, 25] * 3 + [60, 20, 30, 30], float)                # por dónde empieza a probar: la mano a medio cerrar

def como_esta(manos):
    """De cada mano: dónde está el cubo (milímetros desde el hueco), cuánto está girado visto desde arriba, y cuánto está inclinado, en grados."""
    q = manos.fisica[:, 4 + DONDE_CUBO:8 + DONDE_CUBO]
    girado = np.degrees(np.arctan2(2 * (q[:, 0] * q[:, 3] + q[:, 1] * q[:, 2]), 1 - 2 * (q[:, 2] ** 2 + q[:, 3] ** 2)))
    inclinado = np.degrees(np.arccos(np.clip(1 - 2 * (q[:, 1] ** 2 + q[:, 2] ** 2), -1, 1)))
    return manos.cubo, girado, inclinado

def en_cuatro_numeros(cubo, girado):
    """Lo que mira la mano: dónde está el cubo, en centímetros, y cómo está girado. Como cada 90 grados se ve igual, el giro va en un reloj que da
    una vuelta cada 90 grados: el seno y el coseno de cuatro veces el ángulo."""
    return np.stack([np.clip(cubo[:, 0] / 10, -3, 3), np.clip(cubo[:, 1] / 10, -3, 3), np.sin(np.radians(4 * girado)), np.cos(np.radians(4 * girado))], axis=1)

def camino_corto(antes, ahora):
    """Lo que ha girado entre dos miradas. Se cuenta en C6.6."""
    return (ahora - antes + 45) % 90 - 45

class Baile:
    """112 números: 16 de la postura, 32 del vaivén y 64 de las correcciones."""
    def __init__(self, numeros):
        numeros = np.asarray(numeros, float)
        self.numeros, self.centro, self.seno, self.coseno, self.correcciones = numeros, numeros[:16], numeros[16:32], numeros[32:48], numeros[48:].reshape(16, 4)

def bailar(bailes, segundos, semilla, mira=en_cuatro_numeros, pesos=None, roces=None, al_mirar=None, torcido=45):
    """Un baile por mano, desde una postura del cubo sorteada. Devuelve, mirada a mirada, los grados que lleva girados cada cubo y si sigue en la palma.
    Usa las funciones del alumno: el_baile y corregir. `mira` dice qué ve la mano; `al_mirar(instante, manos)` se llama en cada mirada."""
    n = len(bailes)
    manos = Variadas(np.full(n, 60.0) if pesos is None else pesos, np.full(n, 0.8) if roces is None else roces, semilla, 5, torcido)
    manos.mover(ABIERTA, 0.1)
    manos.mover(np.clip([el_baile(b.centro, b.seno, b.coseno, 0.0) for b in bailes], *LIMITES.T), 0.5)
    (cubo, girado, _), lleva, sigue, giros, siguen = como_esta(manos), np.zeros(n), np.ones(n, bool), [], []
    for instante in range(round(segundos / CADA)):
        visto, angulo = mira(cubo, girado), 2 * np.pi * (instante + 1) * CADA
        ordenes = [el_baile(b.centro, b.seno, b.coseno, angulo) + min(1, instante / 5) * corregir(b.correcciones, v) for b, v in zip(bailes, visto)]
        manos.mover(np.clip(ordenes, *LIMITES.T), CADA)
        antes, (cubo, girado, inclinado) = girado, como_esta(manos)
        sigue = sigue & (np.linalg.norm(cubo, axis=1) < 40) & (inclinado < 45)                     # ni fuera de la palma ni volcado
        lleva = np.where(sigue, lleva + camino_corto(antes, girado), lleva)
        giros.append(lleva)
        siguen.append(sigue)
        if al_mirar is not None:
            al_mirar(instante, manos)
    return np.array(giros).T, np.array(siguen).T
'''

# ------------------------------------------------------------------ La red con memoria de P6.4, resuelta (desde 6.8)
RECUERDA = '''
# --- La mano que se acuerda: lo de P6.4, ya montado ---
import torch.nn.functional as F
from torch import nn
SENTIDOS = {"el ojo": [0, 1], "los motores": list(range(2, 18)), "la piel": [18, 19, 20, 21]}

def cubos_variados(azar, cuantos):
    """Pesos de 30 a 400 gramos y roces de 0,12 a 1,2, sorteados por multiplicaciones (C6.3)."""
    return 30 * (400 / 30) ** azar.random(cuantos), 0.12 * 10 ** azar.random(cuantos)

def sopesar_muchos(pesos, roces, semilla):
    """De 200 en 200, que así caben en la memoria del ordenador."""
    return np.concatenate([sopesar(pesos[a:a + 200], roces[a:a + 200], semilla + a)[1] for a in range(0, len(pesos), 200)])

class Memoriosa(nn.Module):
    """Mira, recuerda y contesta, 14 veces: dos números, el peso y el roce, en desviaciones. Con `borrar`, se le vacía la memoria después de esa mirada."""
    def __init__(self):
        super().__init__()
        self.mira, self.vuelve, self.contesta = nn.Linear(24, 32), nn.Linear(32, 32), nn.Linear(32, 2)

    def forward(self, miradas, borrar=None):
        memoria, respuestas = torch.zeros(len(miradas), 32), []
        for instante in range(miradas.shape[1]):
            memoria = torch.tanh(self.mira(miradas[:, instante]) + self.vuelve(memoria))
            respuestas.append(self.contesta(memoria))
            if instante + 1 == borrar:
                memoria = torch.zeros_like(memoria)
        return torch.stack(respuestas, dim=1)

def ensuciar(miradas, estropeado):
    """Le pone ruido a cada sentido: uno que dura todo el meneo y otro que cambia en cada mirada."""
    sucias = miradas.clone()
    for columnas, cuanto in zip(SENTIDOS.values(), estropeado):
        sucias[:, :, columnas] += cuanto * (torch.randn(len(miradas), 1, len(columnas)) + torch.randn(len(miradas), miradas.shape[1], len(columnas)))
    return sucias

def criar(miradas, respuestas, semilla, estropeado=(0, 0, 0), vueltas=500, red=None):
    """Entrena una red con esos sentidos más o menos estropeados. Con `red`, sigue entrenando una que ya existe."""
    torch.set_num_threads(1)
    torch.manual_seed(semilla)
    red = red or Memoriosa()
    ajusta = torch.optim.Adam(red.parameters(), lr=0.004, weight_decay=0.001)
    for vuelta in range(vueltas):
        unos = torch.randint(0, len(miradas), (128,))
        dice = red(ensuciar(miradas[unos], estropeado) + 0.05 * torch.randn(128, miradas.shape[1], 24))
        error = F.mse_loss(dice, respuestas[unos, None].expand(-1, miradas.shape[1], -1))
        ajusta.zero_grad()
        error.backward()
        nn.utils.clip_grad_norm_(red.parameters(), 1.0)
        ajusta.step()
    return red
'''
