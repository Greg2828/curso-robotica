"""Piezas comunes de la etapa 9: mecanismos. Cada bloque es texto que se pega en la celda del taller de los cuadernos, detrás de los de la etapa 8."""

# ------------------------------------------------------------------ El cajón y la muñeca que siente (desde 9.1). Detrás de PIEZAS
CAJON = '''
# --- Un cajón con un tirador de barra. Su guía puede salir hacia cualquier lado, y desde fuera no se nota ---
GORDO_TIRADOR, ALTO_TIRADOR, RECORRIDO = 30.0, 115.0, 200.0  # milímetros

def con_cajon(plano):
    con_piezas(plano)
    caja, barra = mujoco.mjtGeom.mjGEOM_BOX, mujoco.mjtGeom.mjGEOM_CYLINDER
    mueble = plano.worldbody.add_body(name="mueble", pos=[0.8, -0.15, 0])
    for sitio, medidas in [([0.17, 0, 0.005], [0.17, 0.15, 0.005]), ([0.17, 0.155, 0.11], [0.17, 0.005, 0.11]), ([0.17, -0.155, 0.11], [0.17, 0.005, 0.11]),
                           ([0.17, 0, 0.225], [0.17, 0.16, 0.005]), ([0.345, 0, 0.11], [0.005, 0.16, 0.11])]:
        mueble.add_geom(type=caja, pos=sitio, size=medidas, rgba=[0.55, 0.4, 0.28, 1])
    cajon = mueble.add_body(name="cajón")
    cajon.add_joint(name="cajón", type=mujoco.mjtJoint.mjJNT_SLIDE, axis=[-1, 0, 0], range=[0, RECORRIDO / 1000], limited=1, frictionloss=6, damping=20)
    cajon.add_geom(type=caja, pos=[-0.006, 0, 0.115], size=[0.006, 0.15, 0.1], mass=1, rgba=[0.8, 0.65, 0.45, 1])
    cajon.add_geom(type=caja, pos=[0.15, 0, 0.03], size=[0.15, 0.14, 0.005], mass=1, rgba=[0.8, 0.65, 0.45, 1])
    cajon.add_geom(name="tirador", type=barra, pos=[-0.085, 0, 0.115], size=[GORDO_TIRADOR / 2000, 0.095, 0], mass=0.2, priority=1, condim=4,
                   friction=[0.8, 0.005, 0.0001], solref=[0.01, 1], solimp=[0.9, 0.95, 0.001, 0.5, 2], rgba=[0.8, 0.8, 0.85, 1])
    for alto in [0.022, 0.208]:
        cajon.add_geom(type=caja, pos=[-0.045, 0, alto], size=[0.045, 0.012, 0.006], mass=0.05, rgba=[0.8, 0.8, 0.85, 1])
    plano.add_exclude(bodyname1="mueble", bodyname2="cajón")
    con_muneca(plano)

def con_muneca(plano):
    """La muñeca que siente: mide la fuerza entre el brazo y la mano. El UR5e de verdad lo trae puesto."""
    plano.body("palm").add_site(name="muñeca", size=[0.001, 0, 0], rgba=[0, 0, 0, 0])
    plano.add_sensor(name="muñeca", type=mujoco.mjtSensor.mjSENS_FORCE, objtype=mujoco.mjtObj.mjOBJ_SITE, objname="muñeca")

def poner_cajon(x, y, mira=0.0, sale=0.0):
    """Pone el mueble en (x, y), cerrado. `mira`: hacia dónde va la palma que lo agarra. `sale`: cuántos grados se tuerce la guía."""
    poner_pieza(None, 0, 0)
    mueble, guia, q = modelo.body("mueble").id, modelo.joint("cajón").id, np.zeros(4)
    mujoco.mju_axisAngle2Quat(q, np.array([0, 0, 1.0]), np.radians(mira))
    modelo.body_pos[mueble], modelo.body_quat[mueble] = [x / 1000, y / 1000, 0], q
    modelo.jnt_axis[guia] = [-np.cos(np.radians(sale)), -np.sin(np.radians(sale)), 0]
    datos.joint("cajón").qpos[0], datos.joint("cajón").qvel[0] = 0, 0
    mujoco.mj_forward(modelo, datos)

def abierto():
    """Cuántos milímetros está abierto el cajón, de verdad. La mano no lo mira: es para corregir."""
    return 1000 * datos.joint("cajón").qpos[0]

def lo_que_siente(azar):
    """La fuerza que nota la muñeca, en newtons, en los ejes de la mesa: x, y, alto. Con ruido, como una de verdad."""
    return datos.site("muñeca").xmat.reshape(3, 3) @ datos.sensor("muñeca").data + azar.normal(0, 0.5, 3)

def agarrar_tirador(x, y, mira, azar, vistas=None):
    """Va al tirador y lo agarra, como si fuera una pieza de 30 milímetros. Devuelve lo que sentía la muñeca antes de tocar nada: su cero."""
    barra = np.array([x, y]) - 85 * np.array([np.cos(np.radians(mira)), np.sin(np.radians(mira))])
    empezar_en(MIRADOR)
    lejos, cerca = posturas_por([lugar_de_coger(*barra, GORDO_TIRADOR, 120, ALTO_TIRADOR, mira), lugar_de_coger(*barra, GORDO_TIRADOR, 0, ALTO_TIRADOR, mira)])
    ir(lejos, ABIERTA, 1.2, vistas)
    ir(segundos=0.2)
    cero = np.mean([lo_que_siente(azar) for vez in range(20)], axis=0)
    ir(cerca, segundos=0.8, vistas=vistas)
    ir(dedos=postura_para(GORDO_TIRADOR)[:16], segundos=0.5, vistas=vistas)
    ir(segundos=0.2)
    return cero

def lugar_de_coger(x, y, diametro, lejos=0.0, alto=85.0, hacia=None):
    """Dónde poner la mano para coger algo de ese grosor que está en (x, y), como en P8.5. `lejos`: cuántos milímetros antes se queda."""
    hacia = np.degrees(np.arctan2(y, x - 150)) if hacia is None else hacia
    se_para = 25 - diametro / 2 - postura_para(diametro)[16] - lejos
    return [x + se_para * np.cos(np.radians(hacia)), y + se_para * np.sin(np.radians(hacia)), alto, hacia]

def llevar_la_mano_a(x, y, segundos=0.08, vistas=None):
    """Un pasito: la mano a (x, y), sin cambiar de altura ni girarse. Dice si llega."""
    mira = la_mirada()
    def pensar():
        final, llega = llevar(postura_ahora(), *meta(x, y, ALTO_TIRADOR, mira))
        return cerca_de(postura_ahora(), final) if llega else None
    postura = imaginar(pensar)
    if postura is not None:
        ir(postura, segundos=segundos, vistas=vistas)
    return postura is not None

def la_mirada():
    """Hacia dónde mira la palma según sus órdenes, en grados."""
    def pensar():
        colocar(postura_ahora())
        delante = -la_mano()[1][:, 2]
        return np.degrees(np.arctan2(delante[1], delante[0]))
    return imaginar(pensar)
'''

# ------------------------------------------------------------------ La puerta con manilla (desde 9.2). Detrás de PIEZAS y CAJON
PUERTA = '''
# --- Una puerta con la manilla en el centro. Por fuera no se sabe de qué lado está la bisagra, ni hacia dónde gira la manilla ---
EJE_MANILLA = 20.0                                           # a qué altura gira la manilla (mm)

def con_puerta(plano):
    con_piezas(plano)
    caja, barra = mujoco.mjtGeom.mjGEOM_BOX, mujoco.mjtGeom.mjGEOM_CYLINDER
    puerta = plano.worldbody.add_body(name="puerta", pos=[3, 0, 0])
    puerta.add_joint(name="puerta", type=mujoco.mjtJoint.mjJNT_HINGE, pos=[-0.09, 0, 0], axis=[0, 0, 1], range=[0, 1.75], limited=1, frictionloss=0.6, damping=1.5)
    puerta.add_geom(name="puerta", type=caja, pos=[0, 0.3, 0.13], size=[0.006, 0.3, 0.12], mass=2, rgba=[0.8, 0.65, 0.45, 1])
    manilla = puerta.add_body(name="manilla", pos=[-0.105, 0.3, EJE_MANILLA / 1000])
    manilla.add_joint(name="manilla", type=mujoco.mjtJoint.mjJNT_HINGE, axis=[1, 0, 0], range=[0, 0.7], limited=1, stiffness=1.2, springref=-0.35, damping=0.05)
    manilla.add_geom(name="tirador", type=barra, pos=[0, 0, 0.095], size=[0.015, 0.095, 0], mass=0.15, priority=1, condim=4,
                     friction=[0.8, 0.005, 0.0001], solref=[0.01, 1], solimp=[0.9, 0.95, 0.001, 0.5, 2], rgba=[0.8, 0.8, 0.85, 1])
    manilla.add_geom(name="eje", type=barra, fromto=[0, 0, 0, 0.099, 0, 0], size=[0.008, 0, 0], mass=0.02, rgba=[0.6, 0.6, 0.65, 1])
    pestillo = puerta.add_body(name="pestillo", pos=[0, 0.6, 0.2])
    pestillo.add_joint(name="pestillo", type=mujoco.mjtJoint.mjJNT_SLIDE, axis=[0, 1, 0], damping=2)
    pestillo.add_geom(name="pestillo", type=caja, size=[0.005, 0.016, 0.012], mass=0.05, contype=2, conaffinity=2, rgba=[0.9, 0.75, 0.2, 1])
    marco = plano.worldbody.add_body(name="marco", pos=[3, 0.6, 0.2])
    marco.add_geom(name="marco", type=caja, size=[0.008, 0.012, 0.03], contype=2, conaffinity=2, rgba=[0.55, 0.4, 0.28, 1])
    plano.add_equality(type=mujoco.mjtEq.mjEQ_JOINT, objtype=mujoco.mjtObj.mjOBJ_JOINT, name1="pestillo", name2="manilla", data=[0, -0.045, *[0] * 10], solref=[0.005, 1])
    con_muneca(plano)

def poner_puerta(x, y, mira=0.0, ancho=280.0, bisagra=1, manilla=1):
    """Pone la puerta cerrada, con el centro de la manilla en (x, y). `ancho`: milímetros de la bisagra a la manilla. `bisagra` y `manilla`: 1 o -1, de qué lado."""
    poner_pieza(None, 0, 0)
    puerta, marco, q = modelo.body("puerta").id, modelo.body("marco").id, np.zeros(4)
    lejos, delante = -bisagra * ancho / 1000, np.array([np.cos(np.radians(mira)), np.sin(np.radians(mira))])
    lado = np.array([-delante[1], delante[0]])
    mujoco.mju_axisAngle2Quat(q, np.array([0, 0, 1.0]), np.radians(mira))
    gozne = np.array([x, y]) / 1000 + 0.105 * delante - lejos * lado
    modelo.body_pos[puerta], modelo.body_quat[puerta] = [*gozne, 0], q
    modelo.jnt_axis[modelo.joint("puerta").id] = [0, 0, np.sign(lejos)]
    modelo.geom("puerta").pos[1], modelo.geom("puerta").size[1] = lejos, ancho / 1000
    modelo.geom_rbound[modelo.geom("puerta").id] = np.linalg.norm(modelo.geom("puerta").size)
    modelo.body_pos[modelo.body("manilla").id][1] = lejos
    modelo.jnt_axis[modelo.joint("manilla").id] = [manilla, 0, 0]
    modelo.body_pos[modelo.body("pestillo").id][1] = 2 * lejos
    modelo.jnt_axis[modelo.joint("pestillo").id] = [0, np.sign(lejos), 0]
    modelo.body_pos[marco], modelo.body_quat[marco] = [*(gozne + (2 * lejos + 0.012 * np.sign(lejos)) * lado - 0.0145 * delante), 0.2], q
    for cosa in ["puerta", "manilla", "pestillo"]:
        datos.joint(cosa).qpos[0], datos.joint(cosa).qvel[0] = 0, 0
    mujoco.mj_forward(modelo, datos)

DESDE_FUERA = [[0.05, -1.05, 0.95], [0.6, -0.1, 0.1]]         # dónde está la cámara de fuera, y a dónde mira (metros)

def foto(desde="fuera"):
    """Una foto desde fuera, del lado del robot para que la puerta no tape la mano, o desde el ojo de la mano."""
    if desde == "fuera":
        camara, (sitio, mira) = modelo.camera("fuera").id, np.array(DESDE_FUERA)
        atras = (sitio - mira) / np.linalg.norm(sitio - mira)
        derecha = np.cross([0, 0, 1], atras) / np.linalg.norm(np.cross([0, 0, 1], atras))
        modelo.cam_pos[camara] = sitio
        mujoco.mju_mat2Quat(modelo.cam_quat[camara], np.stack([derecha, np.cross(atras, derecha), atras], axis=1).flatten())
    mujoco.mj_forward(modelo, datos)
    fotografo.update_scene(datos, desde)
    return fotografo.render().copy()

def como_esta_la_puerta():
    """Cuántos grados está abierta la puerta, y cuántos está girada la manilla, de verdad. Es para corregir."""
    return np.degrees(datos.joint("puerta").qpos[0]), np.degrees(datos.joint("manilla").qpos[0])

def meta_torcida(x, y, alto, hacia, cabeceo=0.0, ladeo=0.0):
    """Como `meta`, con la mano inclinada: hacia delante (cabeceo) o hacia un lado (ladeo), en grados (P8.6)."""
    sitio, giro = meta(x, y, alto, hacia)
    delante = np.array([np.cos(np.radians(hacia)), np.sin(np.radians(hacia)), 0])
    eje = np.radians(cabeceo) * np.cross([0, 0, 1], delante) + np.radians(ladeo) * delante
    if np.linalg.norm(eje) > 1e-6:
        q, gira = np.zeros(4), np.zeros(9)
        mujoco.mju_axisAngle2Quat(q, eje / np.linalg.norm(eje), np.linalg.norm(eje))
        mujoco.mju_quat2Mat(gira, q)
        giro = gira.reshape(3, 3) @ giro
    return sitio, giro

def pasito(x, y, alto, mira, ladeo=0.0, vistas=None):
    """Un pasito de 8 centésimas: la mano a ese sitio, con ese ladeo. Dice si llega."""
    def pensar():
        final, llega = llevar(postura_ahora(), *meta_torcida(x, y, alto, mira, 0, ladeo))
        return cerca_de(postura_ahora(), final) if llega else None
    postura = imaginar(pensar)
    if postura is not None:
        ir(postura, segundos=0.08, vistas=vistas)
    return postura is not None

def agarrar_manilla(puerta, azar, alto=115.0, vistas=None):
    """Va a la manilla de esa puerta y la agarra a esa altura. Devuelve el cero de la muñeca. Nada, si no llega."""
    x, y, mira = puerta[:3]
    empezar_en(MIRADOR)
    camino = posturas_por([lugar_de_coger(x, y, GORDO_TIRADOR, 120, alto, mira), lugar_de_coger(x, y, GORDO_TIRADOR, 0, alto, mira)])
    if camino is None:
        return None
    ir(camino[0], ABIERTA, 1.2, vistas)
    ir(segundos=0.2)
    cero = np.mean([lo_que_siente(azar) for vez in range(20)], axis=0)
    ir(camino[1], segundos=0.8, vistas=vistas)
    ir(dedos=postura_para(GORDO_TIRADOR)[:16], segundos=0.5, vistas=vistas)
    ir(segundos=0.2)
    return cero
'''

# ------------------------------------------------------------------ El tarro con tapa de rosca (desde 9.3). Detrás de PIEZAS y CAJON
TARRO = '''
# --- Un tarro atornillado a la mesa, con una tapa alta que se enrosca. Encima de la tapa, dos pegatinas: una roja y otra verde ---
ANCHO_TAPA, ALTO_TAPA, CERRADA = 55.0, 110.0, 82.0           # milímetros. CERRADA: a qué altura está el centro de la tapa con el tarro cerrado
ALTO_COGER = 110.0                                           # a qué altura la coge la mano
SITIO_TAPA = np.array([450.0, 150.0])                        # dónde la deja, en la mesa
ROJA_ES, VERDE_ES = [0.95, 0.05, 0.05], [0.05, 0.85, 0.05]

def con_tarro(plano):
    con_piezas(plano)
    redondo, justo = mujoco.mjtGeom.mjGEOM_CYLINDER, [0.99, 0.999, 0.001, 0.5, 2]
    tarro = plano.worldbody.add_body(name="tarro", pos=[3, 0, 0])
    tarro.add_geom(name="tarro", type=redondo, pos=[0, 0, 0.0125], size=[0.045, 0.0125, 0], rgba=[0.6, 0.8, 0.85, 1])
    tarro.add_geom(name="cuello", type=redondo, pos=[0, 0, 0.02], size=[0.018, 0.02, 0], rgba=[0.6, 0.8, 0.85, 1], contype=0, conaffinity=0)
    hilo = tarro.add_body(name="rosca", pos=[0, 0, CERRADA / 1000])       # el hilo de la rosca: gira y sube, las dos cosas atadas
    hilo.add_joint(name="sube", type=mujoco.mjtJoint.mjJNT_SLIDE, axis=[0, 0, 1], damping=5, armature=0.1)
    hilo.add_joint(name="gira", type=mujoco.mjtJoint.mjJNT_HINGE, axis=[0, 0, 1], range=[0, 99], limited=1, frictionloss=0.3, damping=0.01, armature=0.001)
    hilo.add_geom(type=redondo, size=[0.005, 0.005, 0], mass=0.05, contype=0, conaffinity=0, rgba=[0, 0, 0, 0])
    tapa = plano.worldbody.add_body(name="tapa", pos=[3, 0, CERRADA / 1000])
    tapa.add_freejoint(name="tapa")
    tapa.add_geom(name="tapa", type=redondo, size=[ANCHO_TAPA / 2000, ALTO_TAPA / 2000, 0], mass=0.12, rgba=[0.85, 0.85, 0.88, 1], priority=1, condim=4,
                  friction=[0.8, 0.005, 0.0001], solref=[0.01, 1], solimp=[0.9, 0.95, 0.001, 0.5, 2])
    for lado, color in [(0.013, ROJA_ES), (-0.013, VERDE_ES)]:
        tapa.add_geom(type=redondo, pos=[lado, 0, 0.0552], size=[0.007, 0.0004, 0], mass=0.001, contype=0, conaffinity=0, rgba=color + [1])
    plano.add_equality(name="hélice", type=mujoco.mjtEq.mjEQ_JOINT, objtype=mujoco.mjtObj.mjOBJ_JOINT, name1="sube", name2="gira", data=[0, 0.001, *[0] * 10], solref=[0.005, 1], solimp=justo)
    plano.add_equality(name="enroscada", type=mujoco.mjtEq.mjEQ_WELD, objtype=mujoco.mjtObj.mjOBJ_BODY, name1="rosca", name2="tapa", data=[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0], solref=[0.005, 1], solimp=justo)
    con_muneca(plano)

def un_tarro(azar):
    """Un tarro cualquiera: x, y, cuántos milímetros sube la tapa en cada vuelta, cuántas vueltas tiene la rosca y lo dura que va (en newtons por metro)."""
    return *azar.uniform([500, -200], [560, -80]), azar.uniform(4, 8), azar.uniform(1, 1.5), azar.uniform(0.2, 0.6)

def poner_tarro(tarro, abierto=False):
    """Pone ese tarro en la mesa, cerrado, y el brazo en su sitio de empezar. Si se pide abierto, con la tapa de pie al lado."""
    global TARRO, SUELTA
    TARRO, SUELTA = tarro, False
    x, y, paso, vueltas, dureza = tarro
    empezar_en(MIRADOR)
    modelo.body_pos[modelo.body("tarro").id][:2] = [x / 1000, y / 1000]
    modelo.dof_frictionloss[modelo.joint("gira").dofadr[0]] = dureza
    modelo.eq("hélice").data[1] = paso / 1000 / (2 * np.pi)
    modelo.eq("enroscada").data[3:11] = [0, 0, 0, 1, 0, 0, 0, 1]
    datos.joint("tapa").qpos[:] = [x / 1000, y / 1000, CERRADA / 1000, 1, 0, 0, 0]
    datos.eq_active[modelo.eq("enroscada").id] = 1
    if abierto:
        datos.eq_active[modelo.eq("enroscada").id], SUELTA = 0, True
        datos.joint("tapa").qpos[:3] = [*SITIO_TAPA / 1000, ALTO_TAPA / 2000 + 0.0002]
    mujoco.mj_forward(modelo, datos)

def como_esta_la_tapa():
    """La verdad, para corregir: cuántos grados le quedan para estar cerrada (nada, si está fuera), dónde está, cuánto ha girado y cuánto está inclinada."""
    giro = datos.body("tapa").xmat.reshape(3, 3)
    puesta = datos.eq_active[modelo.eq("enroscada").id]
    return (np.degrees(datos.joint("gira").qpos[0]) if puesta else None), 1000 * datos.body("tapa").xpos, np.degrees(np.arctan2(giro[1, 0], giro[0, 0])), np.degrees(np.arccos(min(1, giro[2, 2])))

def la_rosca():
    """Lo que haría una rosca de verdad. Suelta la tapa cuando ha dado todas sus vueltas, y la vuelve a coger si se la ponen encima, derecha y centrada a menos de 4 milímetros."""
    global SUELTA
    x, y, paso, vueltas, _ = TARRO
    quedan, sitio, giro, inclinada = como_esta_la_tapa()
    if quedan is not None:
        if quedan > 360 * vueltas:
            datos.eq_active[modelo.eq("enroscada").id], SUELTA = 0, False
        return False
    subida = sitio[2] - CERRADA - paso * vueltas             # milímetros por encima de donde empieza la rosca
    SUELTA = SUELTA or subida > 8
    if not SUELTA or np.hypot(sitio[0] - x, sitio[1] - y) > 4 or inclinada > 6 or subida > -0.5:
        return False
    entra = 2 * np.pi * vueltas - 0.09
    datos.joint("gira").qpos[0], datos.joint("gira").qvel[0] = entra, 0
    datos.joint("sube").qpos[0], datos.joint("sube").qvel[0] = entra * paso / 1000 / (2 * np.pi), 0
    torcida = (np.radians(giro) - entra) / 2
    modelo.eq("enroscada").data[6:10] = [np.cos(torcida), 0, 0, np.sin(torcida)]
    datos.eq_active[modelo.eq("enroscada").id] = 1
    return True

DESDE_CERCA = [[1.0, -0.62, 0.62], [0.46, 0.0, 0.08]]         # dónde está la cámara de fuera, y a dónde mira (metros)

def foto(desde="fuera"):
    """Una foto desde fuera, de cerca, o desde el ojo de la mano."""
    if desde == "fuera":
        camara, (sitio, mira) = modelo.camera("fuera").id, np.array(DESDE_CERCA)
        atras = (sitio - mira) / np.linalg.norm(sitio - mira)
        derecha = np.cross([0, 0, 1], atras) / np.linalg.norm(np.cross([0, 0, 1], atras))
        modelo.cam_pos[camara] = sitio
        mujoco.mju_mat2Quat(modelo.cam_quat[camara], np.stack([derecha, np.cross(atras, derecha), atras], axis=1).flatten())
    mujoco.mj_forward(modelo, datos)
    fotografo.update_scene(datos, desde)
    return fotografo.render().copy()

def natural(x, y):
    """Hacia dónde mira la palma si va derecha a ese sitio."""
    return np.degrees(np.arctan2(y, x - 150))

def girar_vector(vector, grados):
    """Ese vector, girado esos grados (P3.6)."""
    c, s = np.cos(np.radians(grados)), np.sin(np.radians(grados))
    return np.array([[c, -s], [s, c]]) @ np.asarray(vector, float)

def mano_a(sitio, hacia, alto, lejos=0, corre=(0, 0), segundos=0.08, vistas=None):
    """La mano alrededor de ese sitio, mirando hacia ahí. `lejos`: milímetros que se queda atrás. `corre`: un retoque, visto desde la mano. Dice si la tapa acaba de entrar en la rosca."""
    x, y = np.asarray(sitio, float) + girar_vector(corre, hacia)
    def pensar():
        final, llega = llevar(postura_ahora(), *meta(*lugar_de_coger(x, y, ANCHO_TAPA, lejos, alto, hacia)))
        return postura_ahora() + vuelta_corta(final - postura_ahora()) if llega else None
    postura = imaginar(pensar)
    if postura is not None:
        ir(postura, segundos=segundos, vistas=vistas)
    return la_rosca()

def acercarse(sitio, hacia, alto, vistas=None):
    """Va hasta quedarse a 10 centímetros de la tapa. Primero por arriba y luego baja, para no barrerla por el camino."""
    mano_a(sitio, hacia, alto + 150, 100, segundos=1.0, vistas=vistas)
    mano_a(sitio, hacia, alto, 100, segundos=0.6, vistas=vistas)

def rodear(sitio, desde, hasta, alto, vistas=None):
    """Con la mano abierta y 6 centímetros apartada, da la vuelta alrededor de la tapa."""
    for hacia in np.linspace(desde, hasta, max(2, int(abs(hasta - desde) / 30) + 1))[1:]:
        mano_a(sitio, hacia, alto, 60, segundos=0.2, vistas=vistas)

def agarrar_tapa(sitio, hacia, alto, azar, vistas=None):
    """Se acerca, cierra los dedos y aprieta. Devuelve el cero de la muñeca."""
    mano_a(sitio, hacia, alto, 60, segundos=0.4, vistas=vistas)
    ir(segundos=0.15)
    cero = np.mean([lo_que_siente(azar) for vez in range(20)], axis=0)
    mano_a(sitio, hacia, alto, segundos=0.5, vistas=vistas)
    ir(dedos=postura_para(ANCHO_TAPA)[:16] + 8 * np.array([0, 0, 1, 1] * 4), segundos=0.4, vistas=vistas)
    ir(segundos=0.1)
    return cero

def soltar_tapa(sitio, hacia, alto, despacio=False, vistas=None):
    """Abre y se aparta 6 centímetros. Despacio, si la tapa está suelta en la mesa: deprisa, un dedo la engancha y la tumba."""
    ir(dedos=ABIERTA, segundos=0.8 if despacio else 0.3, vistas=vistas)
    ir(segundos=0.2 if despacio else 0.02)
    mano_a(sitio, hacia, alto, 60, segundos=0.9 if despacio else 0.4, vistas=vistas)

def girar_mano(sitio, desde, hasta, alto, cero, azar, corre=(0, 0), tope=99, prisa=3, vistas=None):
    """Gira alrededor de la tapa sin soltarla, tantos grados en cada paso como diga `prisa`, y la tercera parte si le pesa. Va cediendo: un poco de lado y, si algo la sube o la baja, también hacia arriba o hacia abajo.
    Devuelve cuánto se ha apartado (x, y, alto), la fuerza más grande y hacia dónde mira al acabar. Si nota más de `tope` newtons, se para."""
    cede, hacia, nota, mayor, quieta = np.zeros(3), desde, 0, 0, 0
    for paso in range(250):
        if paso >= 6:                                        # los seis primeros, quieta: para colocarse
            avanza = prisa if nota < 20 else prisa / 3       # si pesa, más despacio (P9.2)
            hacia = hacia + np.clip(hasta - hacia, -avanza, avanza)
        mano_a(np.asarray(sitio) + cede[:2], hacia, alto + cede[2], corre=corre, vistas=vistas if paso % 2 else None)
        fuerza = lo_que_siente(azar) - cero
        nota = np.linalg.norm(fuerza)
        mayor, quieta = max(mayor, nota), quieta + (abs(hasta - hacia) < 0.001)
        if nota > tope or quieta > 6:
            break
        fuerza[2] = np.sign(fuerza[2]) * max(0, abs(fuerza[2]) - 2)                       # el peso de la tapa no cuenta
        cede = np.clip(cede - np.clip(fuerza * [0.06, 0.06, 0.1], -1, 1), -12, 12)
    return cede, mayor, hacia

def dar_un_tiron(sitio, hacia, alto, azar, vistas=None):
    """Tira 6 milímetros hacia arriba. Devuelve lo que le cuesta, en newtons: la media de todo el tirón, porque el brazo tiembla y un solo instante engaña."""
    def esperar(veces):
        siente = []
        for vez in range(veces):
            ir(segundos=0.02, vistas=vistas if vez % 5 == 0 else None)
            siente.append(lo_que_siente(azar)[2])
        return siente
    antes, siente = np.mean(esperar(20)[4:]), []
    for sube in range(1, 7):
        mano_a(sitio, hacia, alto + sube, vistas=vistas)
        siente.append(lo_que_siente(azar)[2])
    return abs(np.mean(siente + esperar(8)) - antes)

def pegatina(imagen, color):
    """El centro de esa pegatina en la foto: columna y fila. Nada, si apenas se ve."""
    color, colores = np.array(color), imagen.reshape(-1, 3) / 255
    tono = colores / np.maximum(np.linalg.norm(colores, axis=1, keepdims=True), 0.01)
    es = (tono @ (color / np.linalg.norm(color)) > 0.97) & (colores.max(axis=1) - colores.min(axis=1) > 0.3)
    filas, columnas = np.nonzero(es.reshape(360, 480))
    return None if len(filas) < 25 else np.array([columnas.mean(), filas.mean()])

def ver_pegatinas(alto):
    """Mira con su ojo la tapa, que tiene la parte de arriba a esa altura. Devuelve dónde están la roja y la verde, en milímetros. Nada, si no ve alguna."""
    imagen, salen = foto("ojo"), []
    foco, ojo, giro = 180 / np.tan(np.radians(modelo.cam_fovy[OJO_ID] / 2)), datos.cam_xpos[OJO_ID], datos.cam_xmat[OJO_ID].reshape(3, 3)
    for color in [ROJA_ES, VERDE_ES]:
        pixel = pegatina(imagen, color)
        if pixel is None:
            return None
        direccion = giro @ np.array([(pixel[0] - 239.5) / foco, -(pixel[1] - 179.5) / foco, -1])                    # como en P7.5, pero sin llegar a la mesa
        salen.append(1000 * (ojo - direccion * (ojo[2] - alto / 1000) / direccion[2])[:2])
    return salen
'''
