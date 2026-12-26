"""Piezas comunes a los cuadernos de la etapa 1: abrir mundos propios, soltar cosas en ellos y mirarlas.

Se añaden detrás de TALLER (herramientas/cuaderno.py). Si cambias algo aquí, regenera todos los cuadernos de la etapa."""

MUNDOS = '''
# --- G. Abrir otros mundos, además del de la mano ---
ROJO, AZUL, VERDE, GRIS = "#d42020", "#1f6fd6", "#0f8a5f", "#8a949c"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#e3e6e8", "axes.edgecolor": "#8a949c", "font.size": 10, "axes.axisbelow": True})

def limpio(cosa, decimales=3):
    """Deja un resultado listo para el corrector: las tablas de NumPy, como listas, y los decimales, redondeados."""
    if cosa is ... or (type(cosa) == np.ndarray and cosa.dtype == object):
        return ...
    if type(cosa) == np.ndarray:
        return cosa.round(decimales).tolist()
    return round(float(cosa), decimales)

MANO = (modelo, datos, camara)

def revelar(mundo):
    """Prepara el fotógrafo para ese mundo."""
    global fotografo
    fotografo.close()
    fotografo = mujoco.Renderer(mundo, height=360, width=480)
    fotografo.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
    fotografo.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False

def volver_a_la_mano():
    """Sale del mundo que haya abierto y vuelve al de la mano."""
    global modelo, datos, camara
    modelo, datos, camara = MANO
    revelar(modelo)

def abrir(texto, regla=True):
    """Construye el mundo que describe el texto y se muda a él: desde ahora, modelo, datos y foto() son los suyos."""
    global modelo, datos, camara
    plano = mujoco.MjSpec.from_string(texto)
    caja = mujoco.mjtGeom.mjGEOM_BOX
    plano.worldbody.add_geom(name="pared", type=caja, pos=[0, 0.4, 1], size=[2, 0.01, 1], rgba=[0.9, 0.92, 0.94, 1])
    for k in range(1, 12 if regla else 1):       # la regla: una raya cada 10 cm
        plano.worldbody.add_geom(name=f"raya {k}", type=caja, pos=[0.27, -0.05, k / 10], contype=0, conaffinity=0,
                                 size=[0.06 if k % 5 == 0 else 0.03, 0.001, 0.002], rgba=[0.05, 0.07, 0.1, 1])
    modelo = plano.compile()
    datos = mujoco.MjData(modelo)
    modelo.vis.headlight.ambient[:] = 0.45
    modelo.vis.headlight.diffuse[:] = 0.5
    modelo.vis.headlight.specular[:] = 0
    revelar(modelo)
    camara = mujoco.MjvCamera()                  # el ojo, de frente y a media altura
    camara.lookat = [0, 0, 0.55]
    camara.distance = 1.6
    camara.azimuth = 90
    camara.elevation = 0
    mujoco.mj_forward(modelo, datos)

def foto():
    mujoco.mj_forward(modelo, datos)             # sin esto, la foto enseñaría el mundo de un paso antes
    fotografo.update_scene(datos, camara)
    return fotografo.render()

def colocar(altura, velocidad=0):
    """Pone el reloj a cero y el cubo a esa altura, quieto o ya en marcha."""
    mujoco.mj_resetData(modelo, datos)
    datos.joint("cubo").qpos[2] = altura
    datos.joint("cubo").qvel[2] = velocidad
    mujoco.mj_forward(modelo, datos)

def donde_lo_ve():
    """La fila de la foto donde el ojo ve el cubo rojo. Es el buscador de la yema roja, sin cambiar nada."""
    punto = buscar_yema(foto(), "indice")
    return punto[1] if punto else None

def con_regla(imagen, tamano=(7, 5.25)):
    """Enseña una foto y pone números a las rayas de la regla."""
    plt.figure(figsize=tamano)
    plt.imshow(imagen)
    fila_de_raya = lambda altura: 179.5 - (altura - 0.55) * 360 / (2 * 1.55 * np.tan(np.radians(22.5)))
    for k in range(1, 12):
        plt.text(364 if k % 5 == 0 else 354, fila_de_raya(k / 10), "1 m" if k == 10 else f"{k * 10} cm" if k % 5 == 0 else "", va="center", fontsize=9)
    plt.axis("off")

def tabla_de_caida(altura, cada, velocidad=0):
    """El diario de una caída: una fila cada tantos pasos, con el tiempo, la altura y la velocidad."""
    colocar(altura, velocidad)
    paginas = []
    while datos.ncon == 0 and datos.time < 3:
        paginas.append([datos.time, datos.joint("cubo").qpos[2], datos.joint("cubo").qvel[2]])
        mujoco.mj_step(modelo, datos, nstep=cada)
    return np.array(paginas)

def fotografiar_caida(altura, cada=1):
    """Suelta el cubo y lo fotografía cada tantos pasos. Una fila por foto: tiempo, fila donde se ve, velocidad del simulador."""
    colocar(altura)
    paginas = []
    while datos.ncon == 0 and datos.time < 3:
        paginas.append([datos.time, donde_lo_ve(), datos.joint("cubo").qvel[2]])
        mujoco.mj_step(modelo, datos, nstep=cada)
    return np.array(paginas)
'''

# ------------------------------------------------------------------ El cubo que cae, desde C1.1: lo que ya se escribió en P1.1
CUBO = '''
# --- El mundo de P1.1, y la regla que aprendió el ojo ---
primer_mundo = """
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>
    <body name="cubo" pos="0 0 1">
      <freejoint name="cubo"/>
      <geom type="box" size="0.05 0.05 0.05" rgba="1 0.05 0.05 1"/>
    </body>
  </worldbody>
</mujoco>
"""

def altura_de(fila):
    return 0.2 + (fila - 275) * (0.9 - 0.2) / (84 - 275)

def fila_de(altura):
    return 275 + (altura - 0.2) * (84 - 275) / (0.9 - 0.2)
'''

# ------------------------------------------------------------------ Empujar: un cubo en un carril sin roce, desde P1.3
CARRIL = '''
# --- Empujar cosas: un carril sin roce y una fuerza ---
mundo_carril = """
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>
    <geom name="carril" type="box" pos="0 0 0.434" size="0.75 0.02 0.01" rgba="0.45 0.5 0.55 1"/>
    <body name="cubo" pos="-0.6 0 0.5">
      <joint name="cubo" type="slide" axis="1 0 0"/>
      <geom type="box" size="0.05 0.05 0.05" mass="0.5" rgba="1 0.05 0.05 1"/>
    </body>
  </worldbody>
</mujoco>
"""

def abrir_carril(masa):
    """El mundo del carril, con un cubo de esa masa quieto en la salida."""
    abrir(mundo_carril.replace('mass="0.5"', f'mass="{masa}"'), regla=False)

def columna():
    """La columna de la foto donde el ojo ve el cubo rojo."""
    return buscar_yema(foto(), "indice")[0]

METROS_POR_COLUMNA = (0.9 - 0.2) / (275 - 84)        # la misma regla que aprendió el ojo en P1.1, ahora de lado

def empujar(fuerza, segundos):
    """Empuja el cubo del carril desde parado. Una fila por paso: tiempo, metros recorridos y velocidad."""
    mujoco.mj_resetData(modelo, datos)
    paginas = []
    for _ in range(round(segundos / 0.002) + 1):
        paginas.append([datos.time, datos.joint("cubo").qpos[0], datos.joint("cubo").qvel[0]])
        datos.body("cubo").xfrc_applied[0] = fuerza
        mujoco.mj_step(modelo, datos)
    return np.array(paginas)
'''

# ------------------------------------------------------------------ Una bisagra: el péndulo, desde C1.4
PENDULO = '''
# --- Un péndulo: una bola colgada de una bisagra ---
mundo_pendulo = """
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>
    <body name="pendulo" pos="0 0 0.7">
      <joint name="giro" type="hinge" axis="0 -1 0"/>
      <geom type="capsule" size="0.008" fromto="0 0 0  0 0 -0.4" mass="0" rgba="0.45 0.5 0.55 1"/>
      <geom name="bola" type="sphere" size="0.04" pos="0 0 -0.4" mass="0.2" rgba="1 0.05 0.05 1"/>
    </body>
  </worldbody>
</mujoco>
"""

def abrir_pendulo(largo=0.4, masa=0.2):
    abrir(mundo_pendulo.replace("-0.4", f"-{largo}").replace('mass="0.2"', f'mass="{masa}"'), regla=False)

def girar_a(grados):
    """Pone el péndulo en ese ángulo, quieto, y el reloj a cero."""
    mujoco.mj_resetData(modelo, datos)
    datos.joint("giro").qpos[0] = np.radians(grados)
    mujoco.mj_forward(modelo, datos)

def angulo_del_pendulo():
    """El sensor de la bisagra, en grados."""
    return float(np.degrees(datos.joint("giro").qpos[0]))

def soltar(grados, segundos, cada=1):
    """Suelta el péndulo desde ese ángulo. Una fila cada tantos pasos: tiempo y ángulo en grados."""
    girar_a(grados)
    paginas = []
    for _ in range(round(segundos / 0.002 / cada) + 1):
        paginas.append([datos.time, angulo_del_pendulo()])
        mujoco.mj_step(modelo, datos, nstep=cada)
    return np.array(paginas)

def ritmo(largo, masa, grados):
    """Cuántos segundos tarda en ir y volver, soltado desde ese ángulo."""
    abrir_pendulo(largo, masa)
    girar_a(grados)
    cruces, antes = [], angulo_del_pendulo()
    while len(cruces) < 3:
        mujoco.mj_step(modelo, datos)
        ahora = angulo_del_pendulo()
        if (antes > 0) != (ahora > 0):           # acaba de pasar por el punto más bajo
            cruces.append(datos.time)
        antes = ahora
    return cruces[2] - cruces[0]
'''

# ------------------------------------------------------------------ La mano vista de lado, desde C1.4
DE_LADO = '''
# --- La mano, vista de lado ---
def mirar_de_lado():
    """Vuelve al mundo de la mano y pone el ojo a un lado, a la altura del índice."""
    volver_a_la_mano()
    camara.lookat, camara.distance, camara.azimuth, camara.elevation = [0, -0.008, 0.17], 0.55, 90, 0

def probar_orden(orden):
    """El índice va a esa orden. Devuelve lo que siente (su sensor, en grados) y lo que ve (columna y fila de la yema)."""
    ordenar("indice", orden)
    dejar_pasar(1)
    columna_vista, fila_vista = buscar_yema(foto(), "indice")
    return angulo_real("indice"), columna_vista, fila_vista
'''

# ------------------------------------------------------------------ Un muelle con freno, desde C1.5
MUELLE = '''
# --- Un cubo atado a un muelle, con freno ---
mundo_muelle = """
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>
    <geom name="carril" type="box" pos="0 0 0.434" size="0.75 0.02 0.01" rgba="0.45 0.5 0.55 1"/>
    <body name="cubo" pos="0 0 0.5">
      <joint name="cubo" type="slide" axis="1 0 0" stiffness="50" damping="2"/>
      <geom type="box" size="0.05 0.05 0.05" mass="0.5" rgba="1 0.05 0.05 1"/>
    </body>
  </worldbody>
</mujoco>
"""

def mundo_con(muelle, freno, masa):
    """El texto del mundo del muelle, con esos tres números."""
    return (mundo_muelle.replace('stiffness="50"', f'stiffness="{muelle}"').replace('damping="2"', f'damping="{freno}"')
            .replace('mass="0.5"', f'mass="{masa}"'))

def soltar_muelle(muelle, freno, masa=0.5, segundos=3, desde=-0.3):
    """Aparta el cubo 30 cm, lo suelta y escribe el diario: tiempo, posición y velocidad. No hace fotos, así que es muy rápido."""
    mundo = mujoco.MjModel.from_xml_string(mundo_con(muelle, freno, masa))
    vida = mujoco.MjData(mundo)
    vida.qpos[0] = desde
    paginas = []
    for _ in range(round(segundos / 0.002)):
        paginas.append([vida.time, vida.qpos[0], vida.qvel[0]])
        mujoco.mj_step(mundo, vida)
    return np.array(paginas)

def probar_freno(freno, muelle=50, masa=0.5):
    """Suelta el cubo con ese freno. Devuelve cuántos milímetros se pasa de la meta y cuántos segundos tarda en quedarse en ella."""
    diario = soltar_muelle(muelle, freno, masa)
    fuera = np.where(np.abs(diario[:, 1]) > 0.003)[0]        # los momentos en los que está a más de 3 milímetros
    return max(0, float(diario[:, 1].max()) * 1000), float(diario[fuera[-1], 0]) + 0.002
'''
