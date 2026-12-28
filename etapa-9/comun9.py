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
