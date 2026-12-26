"""Piezas comunes a los cuadernos de la etapa 4. Se añaden detrás de TALLER y DIECISEIS (herramientas/cuaderno.py), de
MUNDOS (etapa-1/comun.py) y de los bloques de etapa-2/comun2.py y etapa-3/comun3.py. Si cambias algo aquí, regenera los
cuadernos que lo lleven."""

# ------------------------------------------------------------------ Tacto en las cuatro yemas (desde 4.1)
TACTO = '''
# --- La mano con tacto: un sensor de presión en cada yema ---
ULTIMA_PIEZA = {"indice": "if_ds", "corazon": "mf_ds", "anular": "rf_ds", "pulgar": "th_ds"}

def montar_tacto(cosas=None):
    """La mano con su ojo y con un sensor de presión en cada yema. cosas: una receta que añade al plano lo que haga falta."""
    global modelo, datos, camara
    derecha, arriba, delante = mirar_desde(OJO_SITIO, OJO_HACIA)
    plano = mujoco.MjSpec.from_file("menagerie/leap_hand/scene_right.xml")
    plano.body("palm").add_camera(name="ojo", pos=(np.array(OJO_SITIO) - PALMA_EN_EL_MUNDO) * AL_REVES,
                                  xyaxes=np.concatenate([derecha * AL_REVES, arriba * AL_REVES]), fovy=OJO_APERTURA)
    for dedo in DEDOS:
        centro = [0, -0.055, -0.0145] if dedo == "pulgar" else [0, -0.045, 0.0145]
        plano.body(ULTIMA_PIEZA[dedo]).add_site(name="piel_" + dedo, type=mujoco.mjtGeom.mjGEOM_SPHERE, size=[0.03, 0, 0], pos=centro, rgba=[0, 0, 0, 0])
        plano.add_sensor(name="tacto_" + dedo, type=mujoco.mjtSensor.mjSENS_TOUCH, objtype=mujoco.mjtObj.mjOBJ_SITE, objname="piel_" + dedo)
    if cosas is not None:
        cosas(plano)
    modelo = plano.compile()
    datos = mujoco.MjData(modelo)
    modelo.mat("black").rgba = [0.45, 0.50, 0.58, 1]
    for dedo in YEMAS:
        modelo.geom(YEMAS[dedo]).matid = -1
        modelo.geom(YEMAS[dedo]).rgba = COLORES[dedo] + [1]
    revelar(modelo)
    camara = "ojo"
    afinar(3.5, FRENOS_BUENOS)

def afinar(rigidez, frenos):
    """Como ajustar_motores, pero sirve también cuando hay más cosas en el mundo."""
    modelo.actuator_gainprm[:16, 0] = rigidez
    modelo.actuator_biasprm[:16, 1] = -np.ones(16) * rigidez
    modelo.actuator_biasprm[:16, 2] = 0
    modelo.dof_damping[:16] = frenos

def newtons():
    """Lo que nota cada yema, en newtons: cuatro números, en el orden de DEDOS."""
    return np.array([datos.sensor("tacto_" + dedo).data[0] for dedo in DEDOS])
'''

# ------------------------------------------------------------------ La bandeja de P4.1
BANDEJA = '''
# --- El camarero: una bandeja de cristal sobre las cuatro yemas, y un cubo azul encima ---
CAMARERO = [35, 0, 30, 20] * 3 + [60, 70, 60, 20]            # las cuatro yemas, a la misma altura
BANDEJA_SITIO = np.array([0.0, 0.037])                       # el centro de la bandeja, en metros
CRISTAL = dict(priority=1, solref=[0.004, 1], solimp=[0.9, 0.95, 0.001, 0.5, 2], friction=[0.5, 0.005, 0.0001])       # contactos sin temblor

def con_bandeja(plano):
    bandeja = plano.worldbody.add_body(name="bandeja", pos=[*BANDEJA_SITIO, 0.24])
    bandeja.add_freejoint(name="bandeja")
    bandeja.add_geom(name="bandeja", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.08, 0.08, 0.001], mass=0.04, rgba=[0.85, 0.93, 1, 0.12], **CRISTAL)
    for nombre, aparcado in [("cubo", -1.0), ("otro", -1.2)]:              # esperan su turno lejos, donde el ojo no llega
        cubo = plano.worldbody.add_body(name=nombre, pos=[aparcado, 0, 0.015])
        cubo.add_freejoint(name=nombre)
        cubo.add_geom(name=nombre, type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.015, 0.015, 0.015], mass=0.05, rgba=[0.05, 0.15, 1, 1], **CRISTAL)

def pesa(nombre, gramos):
    """Cambia lo que pesa una cosa. Por fuera sigue igual."""
    cual = modelo.body(nombre).id
    nueva = max(gramos, 1) / 1000
    modelo.body_inertia[cual] *= nueva / modelo.body_mass[cual]
    modelo.body_mass[cual] = nueva
    mujoco.mj_setConst(modelo, mujoco.MjData(modelo))

def sitio_al_azar(azar):
    """Un sitio de la bandeja donde el cubo no la vuelca: siempre entre las yemas. En milímetros, desde el centro."""
    reparto = azar.dirichlet([1, 1, 1]) * 0.55 + 0.15                       # cuánto se acerca a cada esquina del triángulo
    return reparto @ np.array([[53, -45], [53, 45], [-53, 3]])

def servir(gramos=0, sitio=(0, 0), otro=None):
    """Pone la bandeja sobre las yemas, y el cubo en ese sitio, en milímetros desde el centro. Espera 1,2 segundos.
    Con 0 gramos no hay cubo. otro: gramos y sitio de un segundo cubo."""
    mujoco.mj_resetData(modelo, datos)
    datos.qpos[:16] = datos.ctrl[:16] = np.radians(CAMARERO)
    mujoco.mj_forward(modelo, datos)
    altura = max(datos.geom(YEMAS[dedo]).xpos[2] for dedo in DEDOS) + 0.022
    datos.joint("bandeja").qpos[:3] = [*BANDEJA_SITIO, altura]
    for nombre, cuanto, donde in [("cubo", gramos, sitio), ("otro", *(otro or (0, (0, 0))))]:
        if cuanto > 0:
            pesa(nombre, cuanto)
            datos.joint(nombre).qpos[:3] = [*(BANDEJA_SITIO + np.array(donde) / 1000), altura + 0.0165]
    mujoco.mj_step(modelo, datos, nstep=600)

def ver_cubo(imagen):
    """El centro de lo azul de la foto: columna y fila. Es el buscador de siempre, con otro color."""
    rojo, verde, azul = (imagen[:, :, n].astype(int) for n in range(3))
    filas, columnas = np.nonzero((azul > 100) & (rojo * 2 < azul) & (verde * 2 < azul))
    return np.array([columnas.mean(), filas.mean()]) if len(filas) >= 5 else np.array([np.nan, np.nan])

def cambiar_piel(semilla):
    """Pega en las yemas cuatro sensores nuevos. Cada uno cuenta a su manera, y nadie dice cuál."""
    azar = np.random.default_rng(semilla)
    PIEL.update(cambio=azar.uniform(300, 600, 4), cero=azar.uniform(50, 200, 4))

def piel():
    """Lo que sale de verdad por el cable: cuatro números sin unidades, uno por yema."""
    return np.round(newtons() * PIEL["cambio"] + PIEL["cero"])

PIEL = {}
cambiar_piel(0)
'''

# ------------------------------------------------------------------ El pulgar que busca a los otros dedos (4.3)
AUTOTOQUE = '''
# --- Tocarse: el plano de la mano, las citas del pulgar y un golpe en sus motores ---
PULGAR_ABIERTO = np.array([0, 0, 40, 20])                    # lo que se abre el pulgar antes de ir a tocar
MANO_ABIERTA = [10, 0, 10, 5] * 3 + [10, 20, 10, 0]
GOLPE = np.zeros(4)                                          # lo que se han corrido los ceros del pulgar. La mano no lo sabe

def con_lapiz(plano):
    """Un lápiz que se mueve solo. Espera lejos."""
    lapiz = plano.worldbody.add_body(name="lapiz", pos=[-1, 0, 0.5], mocap=True)
    lapiz.add_geom(name="lapiz", type=mujoco.mjtGeom.mjGEOM_CAPSULE, size=[0.004, 0.04, 0], pos=[0, 0, 0.044], rgba=[0.9, 0.55, 0.1, 1])

def pinchar(dedo):
    """El lápiz baja hasta tocar esa yema."""
    sitio = datos.geom(YEMAS[dedo]).xpos + [0, 0, 0.03]
    for _ in range(200):
        datos.mocap_pos[0] = sitio
        mujoco.mj_step(modelo, datos, nstep=5)
        if newtons()[DEDOS.index(dedo)] > 0.1:
            break
        sitio = sitio - [0, 0, 0.0005]

def dar_un_golpe(semilla=None, desde=7, hasta=14):
    """Corre el cero de los cuatro motores del pulgar, entre esos grados, de manera que se queda más abierto de lo que cree.
    Sin semilla, el pulgar vuelve a estar sano."""
    azar = np.random.default_rng(semilla)
    GOLPE[:] = 0 if semilla is None else azar.uniform(desde, hasta, 4) * [-1, azar.choice([-1, 1]), -1, -1]

def llevar(postura):
    """Como mandar, pero el pulgar va a donde le lleven sus ceros corridos."""
    mandar(np.array(postura, float) + np.concatenate([np.zeros(12), GOLPE]))

def lo_que_siento():
    """Los 16 sensores. Los del pulgar mienten lo mismo que sus motores."""
    return np.array(sensores()) - np.concatenate([np.zeros(12), GOLPE])

def buscar(plano, meta, empezar):
    """La de P3.7, para el pulgar: los ángulos que, según ese plano, llevan la yema a la meta, y a cuánto se queda."""
    angulos = np.array(empezar, float)
    for _ in range(25):
        ahora = yema_con_geometria(plano, angulos)
        tabla = np.column_stack([yema_con_geometria(plano, angulos + np.eye(4)[m]) - ahora for m in range(4)])
        giros = np.linalg.solve(tabla.T @ tabla + 0.02 * np.eye(4), tabla.T @ (meta - ahora))
        angulos = np.clip(angulos + np.clip(giros, -15, 15), *limites("pulgar"))
    return angulos, np.linalg.norm(yema_con_geometria(plano, angulos) - meta)

def citas(cuantas, semilla):
    """Sitios donde quedar: un dedo, la postura de ese dedo y los ángulos que, según el plano, llevan el pulgar hasta su yema.
    Van por turnos: índice, corazón, anular, índice..."""
    azar, lista = np.random.default_rng(semilla), []
    while len(lista) < cuantas:
        dedo = DEDOS[len(lista) % 3]
        rango = ([40, -20, 30, 20], [80, 0, 80, 50]) if dedo == "anular" else ([35, -10, 30, 15], [75, 10, 70, 45])
        postura = azar.uniform(*rango)
        meta = yema_con_geometria(PLANO_DE[dedo], postura)
        pulgar, lejos = min((buscar(PLANO_DE["pulgar"], meta, inicio) for inicio in ([60, 60, 30, 20], [40, 90, 20, 20], [80, 40, 40, 30])), key=lambda r: r[1])
        if lejos < 2 and pulgar[2] < 60 and pulgar[3] < 45:                  # sin retorcer el pulgar
            lista.append((dedo, postura, pulgar))
    return lista

def acercarse(cita, creo, cuanto):
    """Coloca el dedo y acerca el pulgar: con 0 está abierto, y con 1, encima de la yema. creo: el golpe que la mano cree llevar, y descuenta."""
    dedo, postura, pulgar = cita
    completa, d = np.array(MANO_ABIERTA, float), DEDOS.index(dedo)
    completa[4 * d:4 * d + 4] = postura
    completa[12:] = pulgar - PULGAR_ABIERTO * (1 - cuanto) - creo
    if cuanto == 0:
        mujoco.mj_resetData(modelo, datos)
        llevar(completa)
        mujoco.mj_step(modelo, datos, nstep=300)
    llevar(completa)
    mujoco.mj_step(modelo, datos, nstep=40)
'''
