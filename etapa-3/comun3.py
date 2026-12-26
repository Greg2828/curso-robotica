"""Piezas comunes a los cuadernos de la etapa 3. Se añaden detrás de TALLER y DIECISEIS (herramientas/cuaderno.py), de
MUNDOS (etapa-1/comun.py) y de los bloques de etapa-2/comun2.py. Si cambias algo aquí, regenera los cuadernos que lo lleven."""

# ------------------------------------------------------------------ Dos manos en la misma foto (3.1)
DOS_MANOS = '''
# --- Dos manos en la misma foto, y solo una obedece ---
PRUEBA = {}

def montar_dos_manos(separacion=0.13):
    """Un mundo con dos manos iguales, y un ojo entre las dos. En la foto, la 0 sale a la izquierda y la 1 a la derecha."""
    global modelo, datos, camara
    plano = mujoco.MjSpec.from_file("menagerie/leap_hand/scene_right.xml")
    gemela = mujoco.MjSpec.from_file("menagerie/leap_hand/right_hand.xml")
    plano.body("palm").pos = np.array(plano.body("palm").pos) + [0, separacion, 0]
    plano.attach(gemela, prefix="otra_", frame=plano.worldbody.add_frame(pos=[0, -separacion, 0]))
    sitio, hacia = [-0.22, 0, 0.52], [0.02, 0, 0.12]
    derecha, arriba, delante = mirar_desde(sitio, hacia)
    plano.worldbody.add_camera(name="ojo", pos=sitio, xyaxes=np.concatenate([derecha, arriba]), fovy=56)
    modelo = plano.compile()
    datos = mujoco.MjData(modelo)
    for n in range(modelo.nmat):
        if "black" in modelo.mat(n).name:
            modelo.mat(n).rgba = [0.45, 0.50, 0.58, 1]
    for mano in ["", "otra_"]:
        for dedo in YEMAS:
            modelo.geom(mano + YEMAS[dedo]).matid = -1
            modelo.geom(mano + YEMAS[dedo]).rgba = COLORES[dedo] + [1]
    ajustar_motores(3.5, FRENOS_BUENOS)
    camara = "ojo"
    revelar(modelo)

def ajustar_motores(rigidez, frenos):
    """Como en P2.2, pero sirve para una mano o para dos."""
    manos = modelo.nu // 16
    modelo.actuator_gainprm[:, 0] = np.tile(np.ones(16) * rigidez, manos)
    modelo.actuator_biasprm[:, 1] = -np.tile(np.ones(16) * rigidez, manos)
    modelo.actuator_biasprm[:, 2] = 0
    modelo.dof_damping[:] = np.tile(np.ones(16) * frenos, manos)

def empezar(semilla, otra="a su aire"):
    """Una prueba nueva. Se sortea qué mano está conectada a tus órdenes, y no se dice.
    otra: lo que hace la que no es tuya. "a su aire", "inquieta", "quieta", "al compás", "me imita", o "ninguna" (ni una ni otra te obedecen)."""
    azar = np.random.default_rng(semilla)
    PRUEBA.update(azar=azar, mia=int(azar.integers(2)), otra=otra, instante=0, antes=False)
    mujoco.mj_resetData(modelo, datos)
    datos.ctrl[:] = np.radians(RELAJADA * 2)
    mujoco.mj_step(modelo, datos, nstep=300)
    return foto()

def cambiar_de_postura(mano, dedos):
    """Esa mano lleva a un sitio nuevo los dedos que se le dicen: cuatro síes o noes."""
    motores = np.repeat(np.ones(4) * dedos > 0, 4)
    ahora = np.degrees(datos.ctrl[16 * mano:16 * mano + 16])
    while True:
        nueva = np.where(motores, PRUEBA["azar"].uniform(DESDE, HASTA), ahora)
        if not se_tocan(nueva):
            datos.ctrl[16 * mano:16 * mano + 16] = np.radians(nueva)
            return

def un_instante(me_muevo):
    """Pasan tres décimas. Si me_muevo es verdadero, la mano conectada cambia de postura; si no, se queda quieta.
    La otra va a lo suyo. Devuelve la foto. En vez de un sí o un no, valen cuatro: uno por dedo."""
    azar, t = PRUEBA["azar"], PRUEBA["instante"]
    suyo = {"a su aire": azar.random() < 0.5, "ninguna": azar.random() < 0.5, "inquieta": True, "quieta": False,
            "al compás": t % 2 == 0, "me imita": PRUEBA["antes"]}[PRUEBA["otra"]]
    if suyo:
        cambiar_de_postura(1 - PRUEBA["mia"], True)
    if PRUEBA["otra"] == "ninguna":
        if azar.random() < 0.5:
            cambiar_de_postura(PRUEBA["mia"], True)
    elif np.any(me_muevo):
        cambiar_de_postura(PRUEBA["mia"], me_muevo)
    PRUEBA.update(instante=t + 1, antes=bool(np.any(me_muevo)))
    mujoco.mj_step(modelo, datos, nstep=150)
    return foto()
'''

# ------------------------------------------------------------------ Leer el álbum del balbuceo (desde 3.2)
MEMORIA = '''
# --- El álbum de P2.5: si no está, la mano vuelve a balbucear ---
def balbucear_otra_vez(cuantas=2000):
    """Lo mismo que hiciste en P2.5, con la misma semilla: salen las mismas experiencias."""
    montar_ojo()
    azar, tablas = np.random.default_rng(0), {"ordenes": [], "cuerpos": [], "ojos": [], "fotos": []}
    while len(tablas["ordenes"]) < cuantas:
        postura = azar.uniform(DESDE, HASTA)
        if se_tocan(postura):
            continue
        ir_a(postura)
        imagen = foto()
        for nombre, cosa in zip(tablas, [postura, np.array(sensores()), yemas_de(imagen), imagen[::4, ::4].copy()]):
            tablas[nombre].append(cosa)
    carpeta_de_datos().mkdir(exist_ok=True)
    np.savez_compressed(carpeta_de_datos() / "balbuceo.npz", **{nombre: np.array(tabla) for nombre, tabla in tablas.items()})

def leer_album():
    """Devuelve las tablas del álbum: ordenes, cuerpos, ojos y fotos."""
    archivo = carpeta_de_datos() / "balbuceo.npz"
    if not archivo.exists() or len(np.load(archivo)["ordenes"]) < 2000:
        print("No encuentro el álbum de P2.5. La mano vuelve a balbucear: un minuto...")
        balbucear_otra_vez()
    album = np.load(archivo)
    print("Álbum abierto:", len(album["ordenes"]), "experiencias")
    return album["ordenes"], album["cuerpos"], album["ojos"], album["fotos"]
'''

# ------------------------------------------------------------------ Preguntar si un ejercicio está hecho (desde 3.2)
HECHO = '''
# --- Para que las celdas no se rompan si falta un ejercicio ---
def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

def hecho(funcion, *datos_de_entrada):
    """¿Está ya escrita esa función?"""
    respuesta = respuesta_de(funcion, *datos_de_entrada)
    return type(respuesta) not in (type(...), str, type(None)) and not (type(respuesta) in (tuple, list) and any(r is ... for r in respuesta))

def numeros(cosa, decimales=3):
    """Prepara varios números para el corrector, redondeados. Si el ejercicio está sin hacer, tres puntos."""
    if type(cosa) not in (tuple, list, np.ndarray) or any(n is ... for n in cosa):
        return ...
    return [numeros(n, decimales) if np.ndim(n) else round(float(n), decimales) + 0.0 for n in cosa]

def nube(cuadro, x, y, titulo="", color=AZUL, ejes=("", ""), tamano=3):
    cuadro.plot(x, y, "o", color=color, markersize=tamano, alpha=0.5, markeredgewidth=0)
    cuadro.set_title(titulo, fontsize=10.5)
    cuadro.set_xlabel(ejes[0])
    cuadro.set_ylabel(ejes[1])
'''

# ------------------------------------------------------------------ Lo que el alumno escribió en 3.1 y 3.2 (desde 3.3)
RECTAS = '''
# --- Lo que ya escribiste en 3.1 y 3.2 ---
def en_desviaciones(valores):
    """Cuántas desviaciones se aparta cada valor de su media. Si es una tabla, columna a columna."""
    return (valores - valores.mean(axis=0)) / valores.std(axis=0)

def recta(x, a, b):
    return a * x + b

def error_tipico(prediccion, verdad):
    return np.sqrt(((prediccion - verdad) ** 2).mean())

def separar(tabla, cuantos):
    return tabla[:cuantos], tabla[cuantos:]

def cruz(imagen, punto):
    """Una cruz blanca en ese píxel: columna y fila."""
    copia = imagen.copy()
    c, f = int(np.clip(round(float(punto[0])), 0, 479)), int(np.clip(round(float(punto[1])), 0, 359))
    copia[max(f - 1, 0):f + 2, max(c - 15, 0):c + 16] = 255
    copia[max(f - 15, 0):f + 16, max(c - 1, 0):c + 2] = 255
    return copia
'''

# ------------------------------------------------------------------ Cerrar un dedo con un solo número (3.4)
CIERRE = '''
# --- Cerrar un dedo entero con un solo número, de 0 (abierto) a 1 (cerrado) ---
ABIERTO = {"indice": [5, 0, 5, 5], "corazon": [5, 0, 5, 5], "anular": [5, 0, 5, 5], "pulgar": [10, 0, 5, 0]}
CERRADO = {"indice": [80, 0, 80, 65], "corazon": [80, 0, 80, 65], "anular": [80, 0, 80, 65], "pulgar": [65, 45, 35, 35]}

def cerrar(dedo, cuanto):
    """Lleva ese dedo a la postura intermedia que toca, espera a que se quede quieto y devuelve la foto."""
    postura, d = np.array(RELAJADA, float), DEDOS.index(dedo)
    abierto, cerrado = np.array(ABIERTO[dedo]), np.array(CERRADO[dedo])
    postura[4 * d:4 * d + 4] = abierto + cuanto * (cerrado - abierto)
    ir_a(postura)
    return foto()

def probar_cierres(dedo, cierres):
    """Prueba todos esos cierres. Devuelve en qué fila de la foto se vio la yema en cada uno."""
    ponerse(RELAJADA)
    return np.array([yemas_de(cerrar(dedo, c))[DEDOS.index(dedo), 1] for c in cierres])
'''

# ------------------------------------------------------------------ PyTorch, y las yemas en milímetros (desde 3.5)
ANTORCHA = '''
# --- PyTorch. En Colab ya viene; en la Raspberry se instala la versión para procesador ---
try:
    import torch
except ModuleNotFoundError:
    !{sys.executable} -m pip install -q --disable-pip-version-check torch --index-url https://download.pytorch.org/whl/cpu
    import torch
torch.set_num_threads(1)                         # para redes tan pequeñas, más hilos no van más rápido

# --- Las yemas en el espacio, en milímetros ---
def donde_estan():
    """Dónde está cada yema: cuatro filas y tres columnas. La primera, hacia delante (hacia donde apuntan los dedos);
    la segunda, hacia el meñique; la tercera, hacia arriba. Lo mide el simulador, como haría un laboratorio."""
    return np.array([datos.geom(YEMAS[dedo]).xpos for dedo in DEDOS]) * 1000

def balbucear_midiendo(cuantas, azar):
    """Posturas al azar sin choques. Devuelve las órdenes (16 por fila) y dónde acabó cada yema, en milímetros."""
    ordenes, sitios = np.array(posturas_al_azar(cuantas, azar)), []
    for postura in ordenes:
        ir_a(postura)
        sitios.append(donde_estan())
    return ordenes, np.array(sitios)

def a_pixel(punto):
    """La fórmula de P2.4: en qué columna y fila ve el ojo un punto del espacio, dado en milímetros."""
    derecha, arriba, delante = mirar_desde(OJO_SITIO, OJO_HACIA)
    hasta_el_punto = np.array(punto) / 1000 - np.array(OJO_SITIO)
    focal, lejos = 180 / np.tan(np.radians(OJO_APERTURA / 2)), hasta_el_punto @ delante
    return np.array([239.5 + focal * (hasta_el_punto @ derecha) / lejos, 179.5 - focal * (hasta_el_punto @ arriba) / lejos])
'''

# ------------------------------------------------------------------ El plano de la mano y su esqueleto (desde 3.6)
PLANO = '''
# --- El plano del fabricante: dónde está cada articulación con la mano estirada ---
def plano_del_fabricante(dedo):
    """Con todos los motores a cero: el sitio de las cuatro articulaciones y de la yema, en milímetros, y alrededor de qué
    eje gira cada una (x, y o z) y en qué sentido (1 o -1)."""
    estirada = mujoco.MjData(modelo)
    mujoco.mj_forward(modelo, estirada)
    centros, ejes, sentidos = [], [], []
    for n in range(4 * DEDOS.index(dedo), 4 * DEDOS.index(dedo) + 4):
        direccion = estirada.joint(TECNICOS[n]).xaxis
        cual = int(np.abs(direccion).argmax())
        centros.append(estirada.joint(TECNICOS[n]).xanchor * 1000)
        ejes.append("xyz"[cual])
        sentidos.append(int(np.sign(direccion[cual])))
    return {"centros": np.array(centros), "ejes": ejes, "sentidos": sentidos, "yema": estirada.geom(YEMAS[dedo]).xpos * 1000}

def trazo(imagen, desde, hasta, color, grosor=1):
    """Una línea recta entre dos píxeles."""
    pasos = int(np.abs(np.array(hasta) - desde).max()) + 2
    for c, f in np.round(np.linspace(desde, hasta, pasos)).astype(int):
        imagen[max(f - grosor, 0):f + grosor + 1, max(c - grosor, 0):c + grosor + 1] = color
    return imagen

def rayos_x(imagen, esqueletos):
    """Dibuja encima de la foto los huesos y las articulaciones. Cada esqueleto, una lista de puntos en milímetros."""
    copia = (imagen * 0.55).astype(np.uint8)
    for puntos in esqueletos:
        pixeles = [a_pixel(p) for p in puntos]
        for uno, otro in zip(pixeles, pixeles[1:]):
            trazo(copia, uno, otro, [255, 255, 255])
        for p in pixeles[:-1]:
            trazo(copia, p, p, [255, 170, 0], 3)
        trazo(copia, pixeles[-1], pixeles[-1], [255, 255, 255], 3)
    return copia
'''

# ------------------------------------------------------------------ La cinemática directa que se escribe en P3.6 (desde 3.7)
GEOMETRIA = '''
# --- Lo que escribiste en P3.6: de los ángulos, al sitio ---
def matriz_de_giro(eje, grados):
    c, s = np.cos(np.radians(grados)), np.sin(np.radians(grados))
    return {"x": np.array([[1, 0, 0], [0, c, -s], [0, s, c]]), "y": np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]),
            "z": np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[eje]

def yema_con_geometria(plano, angulos):
    """Gira la yema alrededor de cada articulación, de la última a la primera. En milímetros."""
    punto = plano["yema"]
    for n in reversed(range(4)):
        centro = plano["centros"][n]
        punto = centro + matriz_de_giro(plano["ejes"][n], plano["sentidos"][n] * angulos[n]) @ (punto - centro)
    return punto

def limites(dedo):
    """Hasta dónde llegan los cuatro motores de un dedo: los mínimos y los máximos."""
    d = DEDOS.index(dedo)
    return np.array(MINIMOS[4 * d:4 * d + 4]), np.array(MAXIMOS[4 * d:4 * d + 4])

def con_este_dedo(dedo, angulos):
    """La mano relajada, menos un dedo. Devuelve las 16 órdenes."""
    completa, d = np.array(RELAJADA, float), DEDOS.index(dedo)
    completa[4 * d:4 * d + 4] = angulos
    return completa.tolist()
'''

# ------------------------------------------------------------------ La mano sin pegatinas y sus fotos pequeñas (desde 3.8)
DESNUDA = '''
# --- La mano sin pegatinas, y un ojo de 64 x 48 puntos en gris ---
def quitar_pegatinas():
    """Las yemas, del mismo gris que el resto de la goma."""
    for dedo in YEMAS:
        modelo.geom(YEMAS[dedo]).rgba = [0.30, 0.34, 0.40, 1]

def fotografiar(ordenes):
    """Va a cada postura y hace una foto pequeña en gris. Devuelve las fotos, lo que marcaban los sensores
    y dónde estaba de verdad cada yema (eso solo para examinar)."""
    pequeno = mujoco.Renderer(modelo, 48, 64)
    pequeno.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
    pequeno.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False
    fotos, sensados, sitios = [], [], []
    for orden in ordenes:
        ir_a(orden)
        pequeno.update_scene(datos, camera="ojo")
        fotos.append(pequeno.render().mean(axis=2))
        sensados.append(sensores())
        sitios.append(donde_estan())
    pequeno.close()
    return np.array(fotos, np.float32), np.array(sensados), np.array(sitios)
'''

# ------------------------------------------------------------------ Cambiarle un hueso a la mano (desde 3.9)
CIRUGIA = '''
# --- El cirujano, y mirarse mientras se mueve ---
NOMBRES_DE_HUESO = ["primer hueso", "segundo hueso", "último hueso"]

def huesos(plano):
    """Los tres huesos de un dedo, como flechas: del nudillo al medio, del medio a la punta y de la punta a la yema."""
    centros = plano["centros"]
    return [centros[2] - centros[0], centros[3] - centros[2], plano["yema"] - centros[3]]

def cirugia(dedo, hueso, factor):
    """Alarga o acorta un hueso de la mano simulada. Con factor 1,1, un 10 % más largo."""
    d, estirada = DEDOS.index(dedo), mujoco.MjData(modelo)
    mujoco.mj_forward(modelo, estirada)
    cambio = huesos(plano_del_fabricante(dedo))[hueso] / 1000 * (factor - 1)
    if hueso == 2:
        yema = modelo.geom(YEMAS[dedo]).id
        modelo.geom_pos[yema] += estirada.xmat[modelo.geom_bodyid[yema]].reshape(3, 3).T @ cambio
    else:
        pieza = modelo.jnt_bodyid[modelo.joint(TECNICOS[4 * d + 2 + hueso]).id]
        modelo.body_pos[pieza] += estirada.xmat[modelo.body_parentid[pieza]].reshape(3, 3).T @ cambio
    ponerse(RELAJADA)

def cirugia_secreta(semilla):
    """Elige al azar un dedo, un hueso y cuánto, y opera. Devuelve el secreto: no lo mires hasta el final."""
    azar = np.random.default_rng(semilla)
    dedo, hueso = DEDOS[azar.integers(4)], int(azar.integers(3))
    corto = azar.random() < 0.5 and not (dedo == "pulgar" and hueso == 2)       # si se acorta la del pulgar, la yema se mete en el hueso
    factor = float(azar.uniform(0.80, 0.90) if corto else azar.uniform(1.10, 1.20))
    cirugia(dedo, hueso, factor)
    return dedo, hueso, factor

def gestos(cuantos, semilla):
    """Se mueve y se mira. Devuelve lo que marcan los 16 sensores y en qué píxel ve cada yema, en cada gesto."""
    sentido, visto = [], []
    for postura in posturas_al_azar(cuantos, np.random.default_rng(semilla)):
        ir_a(postura)
        sentido.append(sensores())
        visto.append(yemas_de(foto()))
    return np.array(sentido), np.array(visto)

def calcular_pixeles(plano, dedo, sentido):
    """En qué píxel tendría que verse la yema en cada gesto, si el dedo fuera como dice el plano."""
    d = DEDOS.index(dedo)
    return np.array([a_pixel(yema_con_geometria(plano, angulos[4 * d:4 * d + 4])) for angulos in sentido])
'''

# ------------------------------------------------------------------ La red estrecha que se abre en 3.10
RED_ABIERTA = '''
# --- La red que vamos a abrir: 4 motores, 16 neuronas y 3 números ---
def balbucear_con_huesos(cuantas, azar):
    """Mueve el índice. Devuelve las órdenes, dónde acaba la yema y, para examinar, dónde están las articulaciones del medio
    y de la punta. Todo en milímetros. A la red solo se le enseñan las dos primeras cosas."""
    ordenes, yemas, medios, puntas = [], [], [], []
    for postura in posturas_al_azar(cuantas, azar):
        ir_a(con_este_dedo("indice", postura[:4]))
        ordenes.append(postura[:4])
        yemas.append(donde_estan()[0])
        medios.append(datos.joint(TECNICOS[2]).xanchor * 1000)
        puntas.append(datos.joint(TECNICOS[3]).xanchor * 1000)
    return np.array(ordenes, float), np.array(yemas), np.array(medios), np.array(puntas)

def red_del_dedo(x, y, neuronas=16, epocas=200, semilla=0):
    """Entrena la red de P3.5 y la devuelve abierta: sus cuatro grupos de números, como tablas de NumPy.
    También devuelve los que tenía al nacer, antes de aprender nada."""
    torch.manual_seed(semilla)
    red = torch.nn.Sequential(torch.nn.Linear(4, neuronas), torch.nn.ReLU(), torch.nn.Linear(neuronas, 3))
    copiar = lambda: {nombre: m.detach().numpy().astype(float).copy() for nombre, m in zip(["W", "b", "V", "c"], red.parameters())}
    al_nacer, optimizador = copiar(), torch.optim.Adam(red.parameters(), lr=0.005)
    zx, zy = torch.tensor(x, dtype=torch.float32), torch.tensor(y, dtype=torch.float32)
    for _ in range(epocas):
        for lote in torch.randperm(len(x)).split(32):
            optimizador.zero_grad()
            ((red(zx[lote]) - zy[lote]) ** 2).mean().backward()
            optimizador.step()
    return copiar(), al_nacer

def separacion(p, q):
    """La distancia media entre dos listas de puntos, en milímetros."""
    return float(np.linalg.norm(np.array(p) - np.array(q), axis=1).mean())
'''

# ------------------------------------------------------------------ El hospital de redes (desde 3.11)
HOSPITAL = '''
# --- Entrenar apuntándolo todo, y estropear a propósito ---
def entrenar_apuntando(x, y, x_nuevas, y_nuevas, medir_mudas, medir_paso, paso=0.005, cuantos=500, epocas=40, normalizar=True, arranque=None, semilla=0):
    """Entrena la red de P3.5 (64 neuronas) y apunta, en cada época: el error en los suyos, el error en los nuevos,
    qué parte de las neuronas no habla nunca y cuánto han cambiado los mandos. Devuelve el historial y cómo predecir."""
    torch.manual_seed(semilla)
    x, y = x[:cuantos], y[:cuantos]
    a, b, c, d = (x.mean(axis=0), x.std(axis=0), y.mean(axis=0), y.std(axis=0)) if normalizar else (0.0, 1.0, 0.0, 1.0)
    tensor = lambda t: torch.tensor(t, dtype=torch.float32)
    red = torch.nn.Sequential(torch.nn.Linear(4, 64), torch.nn.ReLU(), torch.nn.Linear(64, 3))
    if arranque is not None:
        red[0].bias.data.fill_(arranque)
    zx, zy = tensor((x - a) / b), tensor((y - c) / d)
    optimizador = torch.optim.Adam(red.parameters(), lr=paso)
    todos = lambda: torch.cat([m.detach().flatten() for m in red.parameters()]).numpy().copy()
    predecir = lambda ordenes: red(tensor((np.atleast_2d(ordenes) - a) / b)).detach().numpy() * d + c
    error = lambda p, q: float(np.linalg.norm(p - q, axis=1).mean())
    historial = {"suyos": [], "nuevos": [], "mudas": [], "paso": []}
    for _ in range(epocas):
        antes = todos()
        for lote in torch.randperm(len(zx)).split(32):
            optimizador.zero_grad()
            ((red(zx[lote]) - zy[lote]) ** 2).mean().backward()
            optimizador.step()
        historial["suyos"].append(error(predecir(x), y))
        historial["nuevos"].append(error(predecir(x_nuevas), y_nuevas))
        historial["mudas"].append(medir_mudas(red[1](red[0](zx)).detach().numpy()))
        historial["paso"].append(medir_paso(antes, todos()))
    return historial, predecir

AVERIAS = ["ninguna", "paso largo", "paso corto", "neuronas mudas", "sin normalizar", "memoriza"]

def paciente(averia, azar):
    """Los ajustes de un entrenamiento con esa avería. Cada paciente es un poco distinto."""
    ajustes = {"semilla": int(azar.integers(1000))}
    if averia == "paso largo":
        ajustes["paso"] = float(azar.uniform(0.2, 0.5))
    if averia == "paso corto":
        ajustes["paso"] = float(azar.uniform(4e-6, 2e-5))
    if averia == "neuronas mudas":
        ajustes["arranque"] = float(azar.uniform(-14, -9))
    if averia == "sin normalizar":
        ajustes["normalizar"] = False
    if averia == "memoriza":
        ajustes.update(cuantos=int(azar.integers(10, 19)), epocas=300)
    return ajustes
'''
