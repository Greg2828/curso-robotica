"""Piezas comunes a los cuadernos de la etapa 5. Se añaden detrás de TALLER y DIECISEIS (herramientas/cuaderno.py), de
MUNDOS (etapa-1/comun.py) y de los bloques de etapa-2/comun2.py, etapa-3/comun3.py y etapa-4/comun4.py. Si cambias algo
aquí, regenera los cuadernos que lo lleven."""

# ------------------------------------------------------------------ El timbre de P5.1
TIMBRE = '''
# --- Un timbre en una pared, con una bombilla que se enciende al pulsarlo ---
RECOGIDO = np.array([70.0, 0, 85, 50])                       # el índice, antes de salir hacia el timbre
LOS_DEMAS = np.array([0.0, 0, 0, 0] * 2 + [10, 0, 0, 0])
MINIMO, MAXIMO = np.array([0.0, -25, 0, 0]), np.array([90.0, 25, 90, 60])      # hasta dónde llega cada motor del índice
SITIO_TIMBRE = np.array([0.102, -0.012, 0.190])
TEMBLOR = 2.0                                                # grados: ningún motor repite dos veces lo mismo
AZAR = np.random.default_rng(55)

def con_timbre(plano):
    pared = plano.worldbody.add_body(name="pared", pos=SITIO_TIMBRE)
    pared.add_geom(name="pared", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.004, 0.045, 0.045], rgba=[0.80, 0.82, 0.85, 1])
    pared.add_geom(name="bombilla", type=mujoco.mjtGeom.mjGEOM_SPHERE, size=[0.009, 0, 0], pos=[-0.004, 0, 0.030],
                   rgba=[0.1, 0.1, 0.1, 1], contype=0, conaffinity=0)
    boton = pared.add_body(name="boton", pos=[-0.012, 0, 0])
    boton.add_joint(name="boton", type=mujoco.mjtJoint.mjJNT_SLIDE, axis=[1, 0, 0], stiffness=150, damping=1, range=[0, 0.007], limited=True)
    boton.add_geom(name="boton", type=mujoco.mjtGeom.mjGEOM_CYLINDER, size=[0.011, 0.005, 0], quat=[0.7071, 0, 0.7071, 0],
                   mass=0.02, rgba=[0.05, 0.15, 1, 1])

montar_tacto(con_timbre)
OJITO = mujoco.Renderer(modelo, 120, 160)
OJITO.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
OJITO.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False

def mirar():
    """Una foto pequeña, de 160 x 120, como las que usa la mano para aprender."""
    OJITO.update_scene(datos, camera="ojo")
    return OJITO.render().copy()

def mover_timbre(milimetros=(0, 0, 0)):
    """Cambia el timbre de sitio: milímetros hacia delante, hacia el meñique y hacia arriba."""
    modelo.body("pared").pos[:] = SITIO_TIMBRE + np.array(milimetros) / 1000

def otro_sitio(azar):
    return azar.uniform([-3, -10, -3], [4, 6, 10]).round(1)

def intentar(gesto, fotos=None, funciona=True, siempre=False):
    """Un intento: el índice sale de su sitio hacia esa postura (cuatro grados). Si hunde el botón 4 milímetros, se
    enciende la bombilla. Devuelve la foto del final. funciona=False: bombilla fundida. siempre=True: encendida siempre."""
    mujoco.mj_resetData(modelo, datos)
    salida = np.concatenate([RECOGIDO, LOS_DEMAS])
    datos.qpos[:16] = np.radians(salida)
    bombilla = modelo.geom("bombilla")
    bombilla.rgba[:3] = 1 if siempre else 0.1
    mandar(np.concatenate([np.array(gesto) + AZAR.normal(0, TEMBLOR, 4), LOS_DEMAS]))
    for paso in range(60):
        mujoco.mj_step(modelo, datos, nstep=5)
        if datos.joint("boton").qpos[0] > 0.004 and funciona:
            bombilla.rgba[:3] = 1
        if fotos is not None and paso % 2 == 0:
            fotos.append(foto())
    return mirar()

def zona_bombilla():
    """Las filas y las columnas de la foto pequeña donde está la bombilla."""
    columna, fila = a_pixel((modelo.body("pared").pos + [-0.004, 0, 0.030]) * 1000) / 3
    return slice(round(fila) - 1, round(fila) + 2), slice(round(columna) - 1, round(columna) + 2)
'''

# ------------------------------------------------------------------ El mando de P5.2
MANDO = '''
# --- Un mando con palanca, y una aguja azul que dice por dónde va ---
RECOGIDO = np.array([70.0, 0, 85, 50])                       # el índice, antes de salir hacia el mando
LOS_DEMAS = np.array([0.0, 0, 0, 0] * 2 + [10, 0, 0, 0])
MINIMO, MAXIMO = np.array([-15.0, -25, 0, 0]), np.array([90.0, 25, 90, 60])    # hasta dónde llega cada motor del índice
SALIDA = 45                                                  # la palanca empieza 45 grados hacia arriba
TEMBLOR = 1.0                                                # grados: ningún motor repite dos veces lo mismo
AZAR = np.random.default_rng(52)

def con_mando(plano):
    pared = plano.worldbody.add_body(name="pared", pos=[0.100, -0.055, 0.120])
    pared.add_geom(name="pared", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.004, 0.045, 0.050], rgba=[0.80, 0.82, 0.85, 1])
    mando = pared.add_body(name="mando", pos=[-0.008, 0, 0], gravcomp=1)
    mando.add_joint(name="mando", type=mujoco.mjtJoint.mjJNT_HINGE, axis=[-1, 0, 0], damping=0.003, frictionloss=0.02,
                    armature=1e-5, range=np.radians([-SALIDA - 3, 50]).tolist(), limited=True)
    mando.add_geom(name="eje", type=mujoco.mjtGeom.mjGEOM_CYLINDER, size=[0.010, 0.004, 0], quat=[0.7071, 0, 0.7071, 0],
                   mass=0.005, rgba=[0.95, 0.95, 0.97, 1], contype=0, conaffinity=0)
    mando.add_geom(name="aguja", type=mujoco.mjtGeom.mjGEOM_SPHERE, size=[0.008, 0, 0], pos=[0, -0.032, 0], mass=0.0001,
                   rgba=[0.05, 0.15, 1, 1], contype=0, conaffinity=0)
    mando.add_geom(name="palanca", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.006, 0.026, 0.002], pos=[-0.006, 0.030, 0],
                   mass=0.01, rgba=[0.95, 0.55, 0.10, 1], friction=[0.1, 0.005, 0.0001], priority=1)

montar_tacto(con_mando)
OJITO = mujoco.Renderer(modelo, 120, 160)
OJITO.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
OJITO.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False

def mirar():
    """Una foto pequeña, de 160 x 120, como las que usa la mano para aprender."""
    OJITO.update_scene(datos, camera="ojo")
    return OJITO.render().copy()

def recoger():
    mujoco.mj_resetData(modelo, datos)
    datos.qpos[:16] = np.radians(np.concatenate([RECOGIDO, LOS_DEMAS]))
    datos.joint("mando").qpos[0] = np.radians(-SALIDA)
    mandar(np.concatenate([RECOGIDO, LOS_DEMAS]))
    mujoco.mj_forward(modelo, datos)

def aguja(imagen):
    """El centro de la bola azul en la foto pequeña: columna y fila."""
    puntos = imagen.astype(int)
    azules = (puntos[..., 2] > 80) & (puntos[..., 2] > 2 * puntos[..., 0]) & (puntos[..., 2] > 1.6 * puntos[..., 1])
    filas, columnas = np.nonzero(azules)
    return np.array([columnas.mean(), filas.mean()]) if len(filas) > 3 else np.array([np.nan, np.nan])

def aprender_esfera():
    """Dónde se ve la aguja con el mando a 0, 1, 2… 95 grados. Es como leer los números de un dial."""
    recoger()
    sitios = []
    for grados in range(96):
        datos.joint("mando").qpos[0] = np.radians(grados - SALIDA)
        mujoco.mj_forward(modelo, datos)
        sitios.append(aguja(mirar()))
    return np.array(sitios)

ESFERA = aprender_esfera()

def leer_mando(imagen):
    """A cuántos grados está el mando, según la foto."""
    return float(np.linalg.norm(ESFERA - aguja(imagen), axis=1).argmin())

def angulo_real():
    return float(np.degrees(datos.joint("mando").qpos[0]) + SALIDA)

def girar_mando(gesto, fotos=None, desgaste=0):
    """Un intento: el índice sale hacia esa postura (cuatro grados), vuelve a su sitio y mira cómo ha quedado el mando.
    Devuelve los grados que lee en su foto. desgaste: grados que se queda corto el motor del nudillo."""
    recoger()
    orden = np.array(gesto) + AZAR.normal(0, TEMBLOR, 4) - [desgaste, 0, 0, 0]
    for postura, pasos in [(orden, 80), (RECOGIDO, 50)]:
        mandar(np.concatenate([postura, LOS_DEMAS]))
        if fotos is None:
            mujoco.mj_step(modelo, datos, nstep=pasos * 5)
        else:
            for paso in range(pasos):
                mujoco.mj_step(modelo, datos, nstep=5)
                if paso % 3 == 0:
                    fotos.append(foto())
    return leer_mando(mirar())
'''

# ------------------------------------------------------------------ El cubo bajo el cristal (desde P5.3)
CRISTAL = '''
# --- Un cubo con un imán, pegado por debajo de una mesa de cristal. Las medidas, en milímetros desde el centro del cristal ---
CENTRO_CRISTAL = np.array([30.0, -8.0])
CAMPO = 36.0                                                 # la yema se mueve entre -36 y 36, a lo largo y a lo ancho
PASO = 8.0                                                   # lo más que se mueve la yema en cada decisión
DECISIONES = 25                                              # decisiones por intento
TEMBLOR = 0.5                                                # milímetros: la yema nunca va justo adonde se le manda
SALIDA = np.array([-30.0, 0.0])
QUIETOS = np.array([0.0, 0, 0, 0] * 2 + [10, 0, 0, 0])       # los otros tres dedos

def con_cristal(plano):
    mundo = plano.worldbody
    mundo.add_geom(name="cristal", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.052, 0.052, 0.0015], pos=[0.030, -0.008, 0.2235],
                   rgba=[0.75, 0.88, 0.95, 0.18], contype=0, conaffinity=0)
    mundo.add_geom(name="meta", type=mujoco.mjtGeom.mjGEOM_CYLINDER, size=[0.010, 0.0004, 0], pos=[0.03, -0.008, 0.2126],
                   rgba=[1, 0.50, 0, 1], contype=0, conaffinity=0)                    # solo es un dibujo
    cubo = mundo.add_body(name="cubo", pos=[0.030, -0.008, 0.217], gravcomp=1)
    for nombre, eje in [("cubo_x", [1, 0, 0]), ("cubo_y", [0, 1, 0])]:
        cubo.add_joint(name=nombre, type=mujoco.mjtJoint.mjJNT_SLIDE, axis=eje, frictionloss=0.3, damping=1, range=[-0.045, 0.045], limited=True)
    cubo.add_geom(name="cubo", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.010, 0.010, 0.004], mass=0.03, rgba=[0.05, 0.15, 1, 1],
                  friction=[1, 0.005, 0.0001], priority=1)

montar_tacto(con_cristal)
modelo.opt.timestep = 0.004                                  # pasos el doble de largos que hasta ahora: aquí basta, y va el doble de rápido
DONDE_CUBO = modelo.joint("cubo_x").qposadr[0]
OJITO = mujoco.Renderer(modelo, 120, 160)
OJITO.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
OJITO.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False

def hacer_mapa():
    """Con el jacobiano de P3.7: los cuatro ángulos del índice que ponen la yema en 81 puntos bajo el cristal, uno cada centímetro."""
    comodo, topes = np.radians([20, 0, 72, 8]), modelo.jnt_range[:4]
    def yema(q):
        datos.qpos[:4] = q
        mujoco.mj_kinematics(modelo, datos)
        return datos.geom("if_tip").xpos.copy()
    def buscar_postura(meta, q):
        for vuelta in range(200):
            aqui = yema(q)
            tabla = np.array([(yema(q + 0.0001 * uno) - aqui) / 0.0001 for uno in np.eye(4)]).T
            vuelve = tabla.T @ np.linalg.inv(tabla @ tabla.T + 1e-6 * np.eye(3))
            giro = vuelve @ (meta - aqui) + (np.eye(4) - vuelve @ tabla) @ (comodo - q) * 0.1       # y, si sobra libertad, cómodo
            giro = giro * min(1, 0.08 / max(np.abs(giro).max(), 1e-9))
            q = np.clip(q + giro, topes[:, 0] + 0.02, topes[:, 1] - 0.02)
            if np.abs(meta - aqui).max() < 0.0001 and np.abs(giro).max() < 0.002:
                break
        return q
    mapa = np.zeros((9, 9, 4))
    for i in [4, 5, 6, 7, 8, 3, 2, 1, 0]:
        for j in [4, 5, 6, 7, 8, 3, 2, 1, 0]:
            if j != 4:
                desde = mapa[i, j - 1 if j > 4 else j + 1]
            else:
                desde = comodo if i == 4 else mapa[i - 1 if i > 4 else i + 1, 4]
            mapa[i, j] = buscar_postura(np.array([CENTRO_CRISTAL[0] + 10 * (i - 4), CENTRO_CRISTAL[1] + 10 * (j - 4), 200]) / 1000, desde)
    return np.degrees(mapa)

MAPA = hacer_mapa()

def postura_para(yemas):
    """Los ángulos del índice para llevar la yema a cada punto: los del mapa, mezclando los cuatro más cercanos."""
    sitio = np.clip((np.atleast_2d(yemas) + 40) / 10, 0, 7.9999)
    casilla = sitio.astype(int)
    a, b = casilla.T
    resto = sitio - casilla
    x, y = resto[:, :1], resto[:, 1:]
    return (1 - x) * ((1 - y) * MAPA[a, b] + y * MAPA[a, b + 1]) + x * ((1 - y) * MAPA[a + 1, b] + y * MAPA[a + 1, b + 1])

def repartir(azar):
    """Un comienzo al azar: dónde está el cubo y dónde está la meta."""
    return np.array([azar.uniform(-7, 5), azar.uniform(-12, 12)]), np.array([azar.uniform(12, 24), azar.uniform(-12, 12)])

class Mesa:
    """Lo que hay ahora mismo en la mesa: la yema, el cubo y la meta, en milímetros."""

mesa = Mesa()

def poner(cubo, meta, yema=SALIDA):
    """Prepara un intento."""
    mujoco.mj_resetData(modelo, datos)
    mesa.yema, mesa.cubo, mesa.meta = np.array(yema, float), np.array(cubo, float), np.array(meta, float)
    postura = np.concatenate([postura_para(mesa.yema)[0], QUIETOS])
    datos.qpos[:16] = np.radians(postura)
    datos.qpos[DONDE_CUBO:DONDE_CUBO + 2] = mesa.cubo / 1000
    modelo.geom("meta").pos[:2] = (mesa.meta + CENTRO_CRISTAL) / 1000
    mandar(postura)
    mujoco.mj_forward(modelo, datos)

def mover_yema(milimetros, azar=None):
    """Una decisión: mueve la yema esos milímetros (delante, lado) y espera 40 milésimas."""
    tiembla = 0 if azar is None else azar.normal(0, TEMBLOR, 2)
    mesa.yema = np.clip(mesa.yema + np.array(milimetros) + tiembla, -CAMPO, CAMPO)
    mandar(np.concatenate([postura_para(mesa.yema)[0], QUIETOS]))
    mujoco.mj_step(modelo, datos, nstep=10)
    mesa.cubo = datos.qpos[DONDE_CUBO:DONDE_CUBO + 2] * 1000

def distancia(uno, otro):
    return float(np.linalg.norm(np.array(uno) - np.array(otro)))

# --- El ojo: del color a los milímetros ---
def mirar():
    OJITO.update_scene(datos, camera="ojo")
    return OJITO.render().copy()

def mancha_azul(imagen):
    """El centro del cubo en la foto pequeña: columna y fila."""
    rojo, verde, azul = imagen.astype(int).transpose(2, 0, 1)
    filas, columnas = np.nonzero((azul > 110) & (azul > 1.5 * rojo) & (azul > 1.35 * verde))
    return np.array([columnas.mean(), filas.mean()]) if len(filas) > 3 else np.array([np.nan, np.nan])

def terminos(puntos):
    """Para pasar de píxeles a milímetros: 1, columna, fila, y sus productos."""
    c, f = (np.atleast_2d(puntos) - [90, 25]).T / 20
    return np.stack([np.ones_like(c), c, f, c * f, c * c, f * f], axis=1)

def calibrar_ojo():
    """Enseña el cubo en 25 sitios conocidos y ajusta, con mínimos cuadrados (P3.7), el paso de píxeles a milímetros."""
    sitios = [np.array([x, y]) for x in np.linspace(-14, 34, 5) for y in np.linspace(-24, 24, 5)]
    puntos = []
    for sitio in sitios:
        poner(sitio, [0, 0])
        puntos.append(mancha_azul(mirar()))
    return np.linalg.lstsq(terminos(puntos), np.array(sitios), rcond=None)[0]

DE_PIXEL_A_MILIMETRO = calibrar_ojo()

def cubo_en_la_foto():
    """Dónde está el cubo, en milímetros, según el ojo."""
    return (terminos(mancha_azul(mirar())) @ DE_PIXEL_A_MILIMETRO)[0]
'''

# ------------------------------------------------------------------ Muchas manos practicando a la vez (desde P5.5)
MANOS = '''
# --- Muchas copias de la misma mesa, simuladas a la vez en todos los núcleos del procesador ---
from mujoco import rollout
FOTO_FIJA = mujoco.mjtState.mjSTATE_FULLPHYSICS              # todo lo que hace falta guardar para seguir una simulación
NUCLEOS = os.cpu_count() or 1

class Manos:
    """Tantas manos como pidas, cada una con su cubo y su meta. Todas se mueven a la vez."""
    def __init__(self, cuantas=32, semilla=0):
        self.cuantas, self.azar = cuantas, np.random.default_rng(semilla)
        self.copias = [mujoco.MjData(modelo) for _ in range(NUCLEOS)]
        self.motor = rollout.Rollout(nthread=NUCLEOS if NUCLEOS > 1 else 0)
        self.fisica = np.zeros((cuantas, mujoco.mj_stateSize(modelo, FOTO_FIJA)))
        self.yema, self.meta, self.paso = np.zeros((cuantas, 2)), np.zeros((cuantas, 2)), np.zeros(cuantas, int)
        self.empezar(range(cuantas))

    def empezar(self, cuales):
        """Prepara un intento nuevo en esas manos."""
        for i in cuales:
            cubo, self.meta[i] = repartir(self.azar)
            self.yema[i], self.paso[i] = SALIDA, 0
            self.fisica[i] = 0
            self.fisica[i, 1:17] = np.radians(np.concatenate([postura_para(SALIDA)[0], QUIETOS]))
            self.fisica[i, 1 + DONDE_CUBO:3 + DONDE_CUBO] = cubo / 1000

    @property
    def cubo(self):
        return self.fisica[:, 1 + DONDE_CUBO:3 + DONDE_CUBO] * 1000

    def falta(self):
        """A cuántos milímetros está cada cubo de su meta."""
        return np.linalg.norm(self.cubo - self.meta, axis=1)

    def estado(self):
        """Seis números por mano: del cubo a la yema, del cubo a la meta y dónde está el cubo. En unidades cómodas para una red."""
        cubo = self.cubo
        return np.concatenate([(self.yema - cubo) / 20, (self.meta - cubo) / 20, cubo / 40], axis=1).astype(np.float32)

    def mover(self, acciones):
        """Una decisión de cada mano, de -1 a 1. Devuelve la recompensa: los centímetros que el cubo se ha acercado."""
        antes = self.falta()
        self.yema = np.clip(self.yema + PASO * np.clip(acciones, -1, 1) + self.azar.normal(0, TEMBLOR, self.yema.shape), -CAMPO, CAMPO)
        ordenes = np.zeros((self.cuantas, 16))
        ordenes[:, :4], ordenes[:, 4:] = np.radians(postura_para(self.yema)), np.radians(QUIETOS)
        self.fisica = self.motor.rollout(modelo, self.copias, self.fisica, np.repeat(ordenes[:, None], 10, axis=1))[0][:, -1].copy()
        self.paso += 1
        return ((antes - self.falta()) / 10).astype(np.float32)

def examen(decidir, cuantas=200, semilla=999):
    """Doscientos intentos nuevos, con cubos y metas que nadie ha practicado. Devuelve a cuántos milímetros quedó cada cubo."""
    manos = Manos(cuantas, semilla)
    for paso in range(DECISIONES):
        manos.mover(decidir(manos.estado()))
    return manos.falta()

def pelicula(decidir, semilla=0, cada=1):
    """Los fotogramas de un intento."""
    manos, fotos = Manos(1, semilla), []
    modelo.geom("meta").pos[:2] = (manos.meta[0] + CENTRO_CRISTAL) / 1000
    for paso in range(DECISIONES + 1):
        if paso % cada == 0 or paso == DECISIONES:
            mujoco.mj_setState(modelo, datos, manos.fisica[0], FOTO_FIJA)
            mujoco.mj_forward(modelo, datos)
            fotos.append(foto()[45:240, 130:390])
        manos.mover(decidir(manos.estado()))
    return fotos
'''

# ------------------------------------------------------------------ La mesa de casillas de P5.4
CASILLAS = '''
# --- La misma mesa, cuadriculada: 4 x 4 casillas de 24 milímetros ---
CASILLA = 24.0
FLECHAS = np.array([[1, 0], [-1, 0], [0, 1], [0, -1]])       # delante, atrás, hacia el meñique, hacia el pulgar
DIBUJO = ["↑", "↓", "←", "→"]                                # las mismas, tal como se ven en la foto
SITUACIONES = np.array([(dedo, cubo) for dedo in range(16) for cubo in range(16) if dedo != cubo])
NUMERO = np.full((16, 16), -1)
NUMERO[SITUACIONES[:, 0], SITUACIONES[:, 1]] = np.arange(len(SITUACIONES))

def sitio_de(casilla):
    """El centro de una casilla, en milímetros."""
    casilla = np.asarray(casilla)
    return (np.stack([casilla // 4, casilla % 4], axis=-1) - 1.5) * CASILLA

def casilla_de(milimetros):
    """En qué casilla cae un punto."""
    cual = np.clip(np.round(np.asarray(milimetros) / CASILLA + 1.5), 0, 3).astype(int)
    return cual[..., 0] * 4 + cual[..., 1]

def destino(dedo, flecha):
    """La casilla a la que va el dedo. Si se sale de la mesa, se queda donde está."""
    fila, columna = dedo // 4 + FLECHAS[flecha][0], dedo % 4 + FLECHAS[flecha][1]
    return fila * 4 + columna if 0 <= fila < 4 and 0 <= columna < 4 else dedo

def probar_en_todas(flecha):
    """Prueba esa flecha en las 240 situaciones, de verdad, con la física. Devuelve en qué situación acaba cada una."""
    cuantas = len(SITUACIONES)
    llega = np.array([destino(dedo, flecha) for dedo in SITUACIONES[:, 0]])
    desde, hasta = sitio_de(SITUACIONES[:, 0]), sitio_de(llega)
    fisica = np.zeros((cuantas, mujoco.mj_stateSize(modelo, FOTO_FIJA)))
    fisica[:, 1:5], fisica[:, 5:17] = np.radians(postura_para(desde)), np.radians(QUIETOS)
    fisica[:, 1 + DONDE_CUBO:3 + DONDE_CUBO] = sitio_de(SITUACIONES[:, 1]) / 1000
    ordenes = np.zeros((cuantas, 50, 16))
    ordenes[:, :, 4:] = np.radians(QUIETOS)
    for paso in range(50):
        ordenes[:, paso, :4] = np.radians(postura_para(desde + (hasta - desde) * min(1, (paso + 1) / 30)))
    motor = rollout.Rollout(nthread=NUCLEOS if NUCLEOS > 1 else 0)
    final = motor.rollout(modelo, [mujoco.MjData(modelo) for _ in range(NUCLEOS)], fisica, ordenes)[0][:, -1]
    nuevas = NUMERO[llega, casilla_de(final[:, 1 + DONDE_CUBO:3 + DONDE_CUBO] * 1000)]
    return np.where(nuevas < 0, np.arange(cuantas), nuevas)      # si el dedo resbala y acaba en la misma casilla que el cubo, no vale

def colocar_en(situacion, meta):
    dedo, cubo = SITUACIONES[situacion]
    poner(sitio_de(cubo), sitio_de(meta), sitio_de(dedo))
    mesa.dedo = dedo

def mover_casilla(flecha, azar=None, fotos=None):
    """El dedo se mueve una casilla, de verdad y con suavidad. Devuelve la situación nueva."""
    mesa.dedo = destino(mesa.dedo, flecha)
    desde = mesa.yema
    mesa.yema = sitio_de(mesa.dedo) + (0 if azar is None else azar.normal(0, TEMBLOR, 2))
    for paso in range(50):
        mandar(np.concatenate([postura_para(desde + (mesa.yema - desde) * min(1, (paso + 1) / 30))[0], QUIETOS]))
        mujoco.mj_step(modelo, datos)
        if fotos is not None and paso % 10 == 9:
            fotos.append(foto()[45:240, 130:390])
    mesa.cubo = datos.qpos[DONDE_CUBO:DONDE_CUBO + 2] * 1000
    return NUMERO[mesa.dedo, casilla_de(mesa.cubo)]

def cuadricula():
    """Dibuja las casillas encima de la foto."""
    for i in range(5):
        for a, b in [((i, 0), (i, 4)), ((0, i), (4, i))]:
            extremos = [a_pixel([*((np.array(p) - 2) * CASILLA + CENTRO_CRISTAL), 217]) - [130, 45] for p in (a, b)]
            plt.plot(*np.array(extremos).T, color="white", linewidth=1, alpha=0.7)
'''

# ------------------------------------------------------------------ La red que decide, de P5.5, ya resuelta (desde P5.6)
PRACTICA = '''
# --- Lo que hiciste en P5.5 ---
SALIDA = np.array([-21.0, 0.0])
ATREVIMIENTO, PACIENCIA = 0.25, 0.95

def capas(entran, salen):
    """La red de siempre: dos capas de 32 neuronas y una de salida."""
    return torch.nn.Sequential(torch.nn.Linear(entran, 32), torch.nn.Tanh(), torch.nn.Linear(32, 32), torch.nn.Tanh(), torch.nn.Linear(32, salen))

def red_nueva(semilla):
    """Una política recién nacida: seis números entran, dos salen, entre -1 y 1. Al nacer casi no propone nada."""
    torch.manual_seed(semilla)
    red = capas(6, 2)
    with torch.no_grad():
        red[4].weight.mul_(0.01)
        red[4].bias.zero_()
    return red.append(torch.nn.Tanh())

def politica(red):
    """Convierte la red en algo que recibe estados y devuelve decisiones."""
    def decidir(estados):
        with torch.no_grad():
            return red(torch.from_numpy(estados)).numpy()
    return decidir

def lo_que_vino_despues(premios):
    """La nota de cada decisión: su premio y los que vinieron detrás, cada vez más descontados."""
    notas, despues = np.zeros_like(premios), 0
    for paso in reversed(range(len(premios))):
        despues = premios[paso] + PACIENCIA * despues
        notas[paso] = despues
    return notas

def una_tanda(red, manos):
    """Todas las manos hacen un intento. Devuelve lo que vieron, lo que hicieron y los premios, paso a paso."""
    manos.empezar(range(manos.cuantas))
    estados, acciones, premios = [], [], []
    for paso in range(DECISIONES):
        estados.append(manos.estado())
        acciones.append((politica(red)(estados[-1]) + ATREVIMIENTO * manos.azar.normal(size=(manos.cuantas, 2))).astype(np.float32))
        premios.append(manos.mover(acciones[-1]))
    return np.array(estados), np.array(acciones), np.array(premios)

def dibujar_politica(cuadro, decidir, titulo, cubo=(0, 0), meta=(18, 0)):
    """Una flecha en cada sitio donde podría estar la yema: hacia dónde la movería. Puesto como se ve en la foto."""
    rejilla = np.array([(x, y) for x in np.arange(-36, 37, 9) for y in np.arange(-36, 37, 9) if np.hypot(x - cubo[0], y - cubo[1]) > 17])
    cubos, metas = np.tile(cubo, (len(rejilla), 1)), np.tile(meta, (len(rejilla), 1))
    estados = np.concatenate([(rejilla - cubos) / 20, (metas - cubos) / 20, cubos / 40], axis=1).astype(np.float32)
    flechas = np.clip(decidir(estados), -1, 1)
    cuadro.add_patch(plt.Rectangle((-cubo[1] - 12, cubo[0] - 12), 24, 24, color=AZUL, alpha=0.6))
    cuadro.plot(-meta[1], meta[0], "o", color="orange", markersize=9)
    cuadro.quiver(-rejilla[:, 1], rejilla[:, 0], -flechas[:, 1], flechas[:, 0], color=ROJO, scale=14, width=0.007)
    cuadro.set_title(titulo, fontsize=10)
    cuadro.set_aspect("equal")
    cuadro.set_xticks([])
    cuadro.set_yticks([])
'''

# ------------------------------------------------------------------ PPO, de P5.6, ya montado (desde P5.7)
PPO = '''
# --- Lo que hiciste en P5.6: PPO ---
TOPE = 0.2

def parecido(hace, estados, acciones):
    """El logaritmo de lo probable que es cada acción para esa red, quitando constantes."""
    return -((hace(estados) - acciones) ** 2).sum(axis=1) / (2 * ATREVIMIENTO ** 2)

def ppo(semilla, tandas=150, vueltas=10, al_acabar_cada_tanda=None):
    """Entrena de cero a las dos redes. Devuelve la que hace, la que opina y el premio medio de cada tanda."""
    hace, manos, marcha = red_nueva(semilla), Manos(32, semilla), []
    opina = capas(6, 1)
    paso_hace, paso_opina = torch.optim.Adam(hace.parameters(), lr=0.002), torch.optim.Adam(opina.parameters(), lr=0.002)
    for tanda in range(tandas):
        estados, acciones, premios = una_tanda(hace, manos)
        marcha.append(premios.sum(axis=0).mean())
        notas = lo_que_vino_despues(premios)
        estados, acciones, notas = [torch.tensor(cosa).flatten(0, 1) for cosa in (estados, acciones, notas)]
        with torch.no_grad():
            entonces, ventajas = parecido(hace, estados, acciones), notas - opina(estados)[:, 0]
        ventajas = (ventajas - ventajas.mean()) / (ventajas.std() + 0.001)
        for vuelta in range(vueltas):
            for lote in torch.randperm(len(estados)).chunk(4):
                cociente = torch.exp(parecido(hace, estados[lote], acciones[lote]) - entonces[lote])
                ganancia = torch.min(cociente * ventajas[lote], cociente.clamp(1 - TOPE, 1 + TOPE) * ventajas[lote])
                paso_hace.zero_grad()
                (-ganancia.mean()).backward()
                torch.nn.utils.clip_grad_norm_(hace.parameters(), 1.0)
                paso_hace.step()
        for vuelta in range(4):
            for lote in torch.randperm(len(estados)).chunk(4):
                paso_opina.zero_grad()
                ((opina(estados[lote])[:, 0] - notas[lote]) ** 2).mean().backward()
                paso_opina.step()
        if al_acabar_cada_tanda:
            al_acabar_cada_tanda(tanda + 1, hace)
    return hace, opina, np.array(marcha)
'''

# ------------------------------------------------------------------ PPO en una sola pieza, con los premios que quieras (desde P5.9)
APRENDIZ = '''
# --- El PPO de P5.6, en una sola pieza. Le das los premios que quieras, y mejora. Con el tope flojo de P5.8 ---
class Aprendiz:
    """La que hace y la que opina, con sus optimizadores."""
    def __init__(self, semilla, tope=0.3):
        self.hace, self.opina, self.tope = red_nueva(semilla), capas(6, 1), tope
        self.paso_hace = torch.optim.Adam(self.hace.parameters(), lr=0.002)
        self.paso_opina = torch.optim.Adam(self.opina.parameters(), lr=0.002)

    def decidir(self, estados):
        """Lo que haría, sin azar."""
        return politica(self.hace)(estados)

    def atreverse(self, estados, azar):
        """Lo que haría, más el azar con el que prueba cosas nuevas."""
        return (self.decidir(estados) + ATREVIMIENTO * azar.normal(size=(len(estados), 2))).astype(np.float32)

    def mejorar(self, estados, acciones, premios):
        """Una tanda de PPO: tablas de 25 pasos por tantas manos. Los premios pueden ser cualesquiera."""
        notas = lo_que_vino_despues(np.array(premios, np.float32))
        estados, acciones, notas = [torch.tensor(np.array(cosa)).flatten(0, 1) for cosa in (estados, acciones, notas)]
        with torch.no_grad():
            entonces, ventajas = parecido(self.hace, estados, acciones), notas - self.opina(estados)[:, 0]
        ventajas = (ventajas - ventajas.mean()) / (ventajas.std() + 0.001)
        for vuelta in range(10):
            for lote in torch.randperm(len(estados)).chunk(4):
                cociente = torch.exp(parecido(self.hace, estados[lote], acciones[lote]) - entonces[lote])
                ganancia = torch.min(cociente * ventajas[lote], cociente.clamp(1 - self.tope, 1 + self.tope) * ventajas[lote])
                self.paso_hace.zero_grad()
                (-ganancia.mean()).backward()
                torch.nn.utils.clip_grad_norm_(self.hace.parameters(), 1.0)
                self.paso_hace.step()
        for vuelta in range(4):
            for lote in torch.randperm(len(estados)).chunk(4):
                self.paso_opina.zero_grad()
                ((self.opina(estados[lote])[:, 0] - notas[lote]) ** 2).mean().backward()
                self.paso_opina.step()
'''

# ------------------------------------------------------------------ Varias tareas a la vez, una por núcleo (desde P5.10)
A_LA_VEZ = '''
# --- Varias tareas a la vez, una por núcleo. Cada ayudante es una copia del programa ---
import io, multiprocessing, warnings

def _una_tarea(numero):
    global NUCLEOS
    NUCLEOS = 1
    paquete = io.BytesIO()
    torch.save(_TRABAJO[0](*_TRABAJO[1][numero]), paquete)       # la respuesta, empaquetada para mandarla de vuelta
    return paquete.getvalue()

def a_la_vez(funcion, tareas):
    """funcion(*tarea) para cada tarea, repartidas entre los núcleos. Devuelve las respuestas en orden."""
    global _TRABAJO
    _TRABAJO = (funcion, list(tareas))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        with multiprocessing.get_context("fork").Pool(min(NUCLEOS, len(_TRABAJO[1]))) as ayudantes:
            paquetes = ayudantes.map(_una_tarea, range(len(_TRABAJO[1])), chunksize=1)
    return [torch.load(io.BytesIO(paquete), weights_only=False) for paquete in paquetes]
'''

# ------------------------------------------------------------------ SAC, de P5.7, ya montado (desde P5.11)
SAC = '''
# --- Lo que hiciste en P5.7: la memoria y SAC ---
import copy
CALMA, GUSTO = 0.02, 0.01

class Memoria:
    """Todo lo que ha pasado, en cuatro tablas: lo que vio, lo que hizo, el premio y lo que vio después."""
    def __init__(self, sitio=100000):
        self.tablas = [torch.zeros(sitio, columnas) for columnas in (6, 2, 1, 6)]
        self.guardados = 0

    def guardar(self, estado, accion, premio, luego):
        hasta = self.guardados + len(estado)
        for tabla, cosa in zip(self.tablas, (estado, accion, premio[:, None], luego)):
            tabla[self.guardados:hasta] = torch.from_numpy(cosa)
        self.guardados = hasta

    def sacar(self, cuantos=128):
        """Unos cuantos recuerdos sueltos, al azar."""
        cuales = torch.randint(0, self.guardados, (cuantos,))
        return [tabla[cuales] for tabla in self.tablas]

def red_de(entran, salen):
    return torch.nn.Sequential(torch.nn.Linear(entran, 64), torch.nn.ReLU(), torch.nn.Linear(64, 64), torch.nn.ReLU(), torch.nn.Linear(64, salen))

def actuar(hace, estados):
    """Lo que haría en cada estado, con su azar, y lo que se sorprende de hacerlo."""
    ideas, anchuras = hace(estados).chunk(2, dim=1)
    campana = torch.distributions.Normal(ideas, anchuras.clamp(-4, 0.5).exp())
    cruda = campana.rsample()
    accion = torch.tanh(cruda)
    return accion, -(campana.log_prob(cruda) - torch.log(1 - accion ** 2 + 1e-6)).sum(axis=1)

def politica_sac(hace):
    """Para examinarla: solo la idea, sin azar."""
    def decidir(estados):
        with torch.no_grad():
            return torch.tanh(hace(torch.from_numpy(estados))[:, :2]).numpy()
    return decidir

def puntuar(puntua, estados, acciones):
    return puntua(torch.cat([estados, acciones], axis=1))[:, 0]

class AprendizSac:
    """Las redes de SAC. Se le dan recuerdos, y mejora."""
    def __init__(self, semilla):
        torch.manual_seed(semilla)
        self.hace, self.puntua = red_de(6, 4), red_de(8, 1)
        with torch.no_grad():
            self.hace[4].weight.mul_(0.01)
            self.hace[4].bias.copy_(torch.tensor([0.0, 0.0, -1.4, -1.4]))
        self.copia_lenta, self.serena = copy.deepcopy(self.puntua), copy.deepcopy(self.hace)     # serena: copia lenta de la que hace, para examinarla
        self.paso_hace = torch.optim.Adam(self.hace.parameters(), lr=0.001)
        self.paso_puntua = torch.optim.Adam(self.puntua.parameters(), lr=0.001)

    def atreverse(self, estados):
        with torch.no_grad():
            return actuar(self.hace, torch.from_numpy(estados))[0].numpy()

    def repasar(self, vio, hizo, gano, luego):
        """Un repaso de unos cuantos recuerdos."""
        with torch.no_grad():
            haria, sorpresa = actuar(self.hace, luego)
            salio = gano[:, 0] + PACIENCIA * (puntuar(self.copia_lenta, luego, haria) + GUSTO * sorpresa)
        self.paso_puntua.zero_grad()
        ((puntuar(self.puntua, vio, hizo) - salio) ** 2).mean().backward()
        self.paso_puntua.step()
        haria, sorpresa = actuar(self.hace, vio)
        self.paso_hace.zero_grad()
        (-(puntuar(self.puntua, vio, haria) + GUSTO * sorpresa).mean()).backward()
        self.paso_hace.step()
        with torch.no_grad():
            for lenta, rapida in zip(self.copia_lenta.parameters(), self.puntua.parameters()):
                lenta += CALMA * (rapida - lenta)
            for lenta, rapida in zip(self.serena.parameters(), self.hace.parameters()):
                lenta += 0.001 * (rapida - lenta)
'''
