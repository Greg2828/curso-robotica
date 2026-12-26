"""El cuaderno P2.5: el balbuceo motor. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar hoy ---
montar_ojo()

def tira(fotos, por_fila=8):
    """Junta fotos pequeñas en una sola imagen, como un álbum."""
    fotos = list(fotos)[:len(fotos) // por_fila * por_fila]
    return np.concatenate([np.concatenate(fotos[n:n + por_fila], axis=1) for n in range(0, len(fotos), por_fila)], axis=0)

def balbucear_timida(cuantas, azar):
    """Una mano tímida: se mueve poquito alrededor de la postura relajada."""
    posturas = []
    while len(posturas) < cuantas:
        postura = np.array(RELAJADA) + azar.normal(0, 6, 16)
        if not se_tocan(postura):
            posturas.append(postura)
    return posturas

def cajones_de(valores, desde, hasta, titulo, cuadro, color):
    """Un histograma: cuántos valores caen en cada uno de los 10 cajones."""
    cuadro.hist(valores, bins=10, range=(desde, hasta), color=color, edgecolor="white")
    cuadro.set_title(titulo, fontsize=11)
    cuadro.set_xlabel("grados")

def nubes(vistas, imagen):
    """Pinta sobre una foto todos los sitios donde se ha visto cada yema."""
    plt.figure(figsize=(7.5, 5.6))
    plt.imshow(imagen // 2 + 110)
    for dedo, color in enumerate(["#d42020", "#0f8a5f", "#8e3bd0", "#e0a800"]):
        plt.plot(vistas[:, dedo, 0], vistas[:, dedo, 1], ".", color=color, markersize=2.5, alpha=0.7)
    plt.axis("off")
    plt.show()

def cruz(imagen, punto):
    """Una cruz blanca en ese píxel."""
    copia = imagen.copy()
    c, f = int(np.clip(round(float(punto[0])), 0, 479)), int(np.clip(round(float(punto[1])), 0, 359))
    copia[max(f - 1, 0):f + 2, max(c - 15, 0):c + 16] = 255
    copia[max(f - 15, 0):f + 16, max(c - 1, 0):c + 2] = 255
    return copia

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

def sabe_vivir(una_experiencia):
    """¿Está escrita la función que vive una experiencia?"""
    respuesta = respuesta_de(una_experiencia, RELAJADA)
    return type(respuesta) == list and all(type(cosa) == np.ndarray for cosa in respuesta)

print("Taller listo. Hoy la mano juega sola.")
'''

P = [md(r'''
# P2.5 · Balbuceo: dos mil posturas y un álbum

**Etapa 2, se mueve y se ve. Cuaderno de práctica.** Va después de C2.4 y cierra la etapa.

## Qué vas a hacer hoy

Un bebé en la cuna mueve los brazos sin ton ni son. No quiere coger nada: está **descubriendo qué pasa** cuando hace cosas. Con la voz hace lo mismo antes de hablar, y por eso a esto se le llama **balbuceo motor**.

Hoy la mano balbucea. Hará 2.000 posturas al azar, y de cada una guardará lo que ordenó, lo que sintió y **lo que vio**. Es su primera experiencia propia, y el material con el que aprenderá toda la etapa 3.

Al terminar:

- Sabrás crear un **conjunto de datos** y, más difícil, sabrás si es bueno.
- Verás dibujada en una foto **toda la zona a la que llega cada dedo**.
- La mano llevará una yema a un punto elegido de su propia imagen. Es su **primer gesto a propósito**, y nadie le habrá dado ninguna fórmula.
- Estrenaremos la sección **«La mente del robot»**, que ya no faltará en ningún cuaderno.

Hay cuatro «✏ Tu turno». Calcula unas dos horas; el final del apartado 5 es un buen sitio para parar. En una de las celdas la mano trabaja sola alrededor de un minuto.
'''), recuerda([
    ("¿Qué necesitaba la fórmula de P2.4 para predecir en qué píxel cae una yema?", "Saber dónde está la yema, dónde está el ojo, hacia dónde mira y su focal."),
    ("¿Cómo sabe la mano que ya está quieta y puede hacer la foto?", "Porque de una foto a la siguiente casi no cambian píxeles."),
    ("¿Por qué el ajuste de P2.2 salía mejor practicando con 12 posturas que con 4?", "Porque con más variedad funciona también en posturas que no ha visto."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado: la mano juega
'''), code('''azar = np.random.default_rng(8)
ponerse(RELAJADA)
fotos = []
for postura in posturas_al_azar(8, azar):
    mandar(postura)
    for _ in range(9):
        mujoco.mj_step(modelo, datos, nstep=15)
        fotos.append(foto())
mediapy.show_video(fotos, fps=15, width=480)'''), md('''
**Qué acabas de ver.** Ocho órdenes sin ningún sentido. Y sin embargo, de cada una se puede aprender algo: «cuando ordené **esto**, vi **aquello**».

Hasta hoy, cada vez que la mano ha sabido algo de sí misma, se lo habíamos preparado nosotros. A partir de hoy, la experiencia es suya.
'''), md('''
## 3. Una postura al azar

### 3.1. El dado del ordenador

`azar.uniform(desde, hasta)` da un número cualquiera entre esos dos, sin preferencia por ninguno. Si `desde` y `hasta` son listas de 16 números, da 16 de golpe, cada uno entre sus límites.

`azar` es un dado preparado con `np.random.default_rng(semilla)`. Con la **misma semilla** salen siempre los mismos números, en tu ordenador y en el mío. Parece lo contrario del azar, y es utilísimo: permite repetir un experimento exactamente.
'''), *turno('''
Sortea una postura con los 16 motores, entre `DESDE` y `HASTA`, que son dos listas de 16 topes ya preparadas.

La celda sortea mil, y cuenta en cuántas se tocan los dedos.
''', '''def sortear(azar):
    return ...

comprueba(limpio(sortear(np.random.default_rng(1)), 1), [43.3, 7.2, 9.4, 42.7, 30.3, -1.2, 53.8, 18.4, 45.7, -7.6, 49.0, 24.2, 28.1, 35.5, 10.6, 15.9])
if sortear(np.random.default_rng(1)) is not ...:
    azar = np.random.default_rng(2)
    tocan = sum(se_tocan(sortear(azar)) for _ in range(1000))
    print("De mil posturas, los dedos se tocan (o casi) en", tocan)''', [
    '''    return azar.uniform(DESDE, HASTA)'''],
    "`azar.uniform(DESDE, HASTA)`.",
    "¡Más de una de cada tres! Aquí «casi» quiere decir a menos de 6 milímetros. Esas se tiran, y se sortea otra vez. Tocarse es una experiencia importantísima, pero ahora la confundiría: el dedo no llegaría a donde se le manda, y todavía no tiene tacto para saber por qué. Lo hará en el tema 4.6.",
    titulo="Sortear una postura"), md('''
## 4. Vivir una experiencia

### 4.1. Las cuatro cosas que se guardan

Una **experiencia** es: qué ordené, qué sintió mi cuerpo, qué vio mi ojo. Y la foto entera, porque más adelante querremos volver a mirarla.
'''), *turno('''
Completa los tres huecos. Las órdenes ya las conoces todas menos una:

- `sensores()`: los 16 ángulos medidos.
- `foto()`: la imagen.
- `yemas_de(imagen)`: dónde se ve cada yema. Cuatro filas, columna y fila, con decimales.
''', '''def una_experiencia(postura):
    ir_a(postura)                     # va y espera a estar quieta
    cuerpo = ...
    imagen = ...
    ojo = ...
    return [np.array(postura, float), cuerpo, ojo, imagen]

una = una_experiencia(RELAJADA)
comprueba([np.shape(cosa) if cosa is not ... else cosa for cosa in una], [(16,), (16,), (4, 2), (360, 480, 3)])
if sabe_vivir(una_experiencia):
    orden, cuerpo, ojo, imagen = una
    print("Le pedí al nudillo del índice", con_coma(orden[0]), "grados, y se quedó en", con_coma(cuerpo[0]))
    print("La yema del índice la veo en la columna", con_coma(ojo[0, 0]), "y la fila", con_coma(ojo[0, 1]))''', [
    '''    cuerpo = np.array(sensores())''',
    '''    imagen = foto()''',
    '''    ojo = yemas_de(imagen)'''],
    "`np.array(sensores())`, `foto()` y `yemas_de(imagen)`, en ese orden: para buscar las yemas hace falta tener ya la foto.",
    "Fíjate en que **lo ordenado y lo sentido no coinciden** del todo: es el error en reposo de P2.2. Se guardan los dos. Un buen conjunto de datos apunta lo que pasó, y no lo que debería haber pasado.",
    titulo="Una experiencia"), md('''
### 4.2. Dos mil

Ahora, a jugar. En la Raspberry tarda alrededor de un minuto; en Colab, algo más. Es la primera vez que dejas a un robot trabajando solo.
'''), code('''CUANTAS = 2000
if sabe_vivir(una_experiencia) and sortear(np.random.default_rng(1)) is not ...:
    azar, empieza = np.random.default_rng(0), time.time()
    ordenes, cuerpos, ojos, fotos = [], [], [], []
    ponerse(RELAJADA)
    while len(ordenes) < CUANTAS:
        postura = sortear(azar)
        if se_tocan(postura):
            continue
        orden, cuerpo, ojo, imagen = una_experiencia(postura)
        ordenes.append(orden)
        cuerpos.append(cuerpo)
        ojos.append(ojo)
        fotos.append(imagen[::4, ::4].copy())       # la foto pequeña: una fila y una columna de cada cuatro
        if len(ordenes) % 500 == 0:
            print(len(ordenes), "experiencias en", round(time.time() - empieza), "segundos")
    ordenes, cuerpos, ojos, fotos = np.array(ordenes), np.array(cuerpos), np.array(ojos), np.array(fotos)

    carpeta_de_datos().mkdir(exist_ok=True)
    np.savez_compressed(carpeta_de_datos() / "balbuceo.npz", ordenes=ordenes, cuerpos=cuerpos, ojos=ojos, fotos=fotos)
    print("Guardado en datos/balbuceo.npz:", round((carpeta_de_datos() / "balbuceo.npz").stat().st_size / 1e6), "megas")
else:
    print("Primero, los dos ejercicios de arriba")'''), md('''
`continue` salta al principio del bucle: «esta no vale, a por otra». `[::4, ::4]` coge una de cada cuatro filas y columnas: la foto pasa de 480 × 360 a 120 × 90, y ocupa dieciséis veces menos. El `.copy()` hace falta: sin él, NumPy guarda la foto pequeña como un recorte de la grande, y la grande sigue ocupando sitio. Con 2.000 fotos, un giga entero.

Un archivo `.npz` guarda varias tablas de NumPy juntas. En Colab se borra al cerrar: descárgalo, o vuelve a ejecutar la celda. Con la misma semilla saldrá idéntico.

**El álbum:**
'''), code('''if "ordenes" in globals():
    print("ordenes:", ordenes.shape, "| cuerpos:", cuerpos.shape, "| ojos:", ojos.shape, "| fotos:", fotos.shape)
    mediapy.show_image(tira(fotos[:40]), width=960)'''), md('''
> **Para recordar:** cada experiencia es una fila. Dos mil filas de «hice esto, sentí esto, vi esto».
'''), md('''
## 5. ¿Es un buen álbum?

Tener muchos datos no es tener buenos datos. Lo primero que hace un profesional con un conjunto de datos es **mirarlo**, antes de entrenar nada.

### 5.1. Los cajones

Coge los 65 grados que recorre un nudillo y pártelos en **diez cajones** iguales. Mete cada postura en su cajón y cuenta. Ese dibujo es un **histograma**. Si algún cajón está vacío, hay una zona en la que la mano **no tiene ninguna experiencia**.

Comparamos dos manos: la tuya y una **tímida**, que solo se mueve un poquito alrededor de su postura relajada.
'''), *turno('''
`np.histogram(valores, bins=10, range=(desde, hasta))` devuelve dos cosas, y la primera, `[0]`, es la lista de los diez recuentos. Divídela entre cuántos valores hay, `len(valores)`, para tener la **parte** que cae en cada cajón.
''', '''def reparto(valores, desde, hasta):
    return ...

comprueba(limpio(reparto(np.array([1, 1, 5, 9]), 0, 10)), [0.0, 0.5, 0.0, 0.0, 0.0, 0.25, 0.0, 0.0, 0.0, 0.25])
if reparto(np.array([1, 2]), 0, 10) is not ... and "ordenes" in globals():
    timidas = np.array(balbucear_timida(300, np.random.default_rng(1)))
    figura, cuadros = plt.subplots(1, 2, figsize=(11, 3))
    cajones_de(ordenes[:, 0], 10, 75, "nudillo del índice: tu mano", cuadros[0], VERDE)
    cajones_de(timidas[:, 0], 10, 75, "nudillo del índice: la mano tímida", cuadros[1], ROJO)
    plt.show()
    for nombre, tabla in [("tu mano", ordenes), ("la tímida", timidas)]:
        peor = min(reparto(tabla[:, m], DESDE[m], HASTA[m]).min() for m in range(16))
        print(f"{nombre}: el cajón más vacío de los 160 tiene el {con_coma(100 * peor)} % de las experiencias")''', [
    '''    return np.histogram(valores, bins=10, range=(desde, hasta))[0] / len(valores)'''],
    "`np.histogram(valores, bins=10, range=(desde, hasta))[0] / len(valores)`.",
    "Lo ideal sería un 10 % en cada cajón. Tu mano se acerca; la tímida tiene cajones a **cero**. ¿Importa? Lo vamos a medir enseguida, y te adelanto que muchísimo.",
    titulo="Diez cajones"), md('''
### 5.2. El mapa de lo que alcanzo

Ahora, la parte del ojo. Pintamos en una sola foto **todos los sitios** donde se ha visto cada yema:
'''), code('''if "ordenes" in globals():
    ponerse(RELAJADA)
    nubes(ojos, foto())
    print("Yemas que el ojo no ha encontrado:", int(np.isnan(ojos).any(axis=2).sum()), "de", 4 * len(ojos))'''), md('''
Es **el espacio de la mano**: a dónde llega cada dedo, visto por su propio ojo. Las zonas sin puntos son sitios a los que no puede ir. Nadie se lo ha explicado. Lo ha recorrido.

Los ingenieros lo calculan con geometría y lo llaman *espacio de trabajo*. Lo verás así en el tema 7.1.

**Buen sitio para parar.** El álbum está guardado: al volver, ejecuta todo hasta aquí.
'''), md('''
## 6. Lo que ve la mano: el primer gesto a propósito

Hasta ahora la mano ha hecho cosas y ha mirado qué salía. Ahora le das la vuelta: **quiero ver mi yema ahí. ¿Qué ordeno?**

No sabe geometría, ni qué es una focal. Pero tiene 2.000 recuerdos. Le basta con buscar **el recuerdo en que la yema estuvo más cerca de ahí** y repetir lo que ordenó entonces.
'''), *turno('''
`vistas` es la tabla con los sitios donde se vio una yema, una fila por recuerdo, y `meta` es el píxel que quiere. Calcula las distancias y devuelve **en qué recuerdo** está la más corta.

- La distancia, por Pitágoras (C1.4): la raíz de la suma de los cuadrados. `((vistas - meta) ** 2).sum(axis=1)` suma por filas.
- La posición del más pequeño, `np.argmin`, como en P0.5.
''', '''def recordar(vistas, meta):
    distancias = ...
    return ...

comprueba(limpio(recordar(np.array([[0, 0], [30, 40], [100, 100]]), np.array([33, 44])), 0), 1)
if recordar(np.array([[0, 0], [3, 4]]), np.array([3, 3])) is not ... and "ordenes" in globals():
    metas = np.array([[238, 70], [262, 80], [250, 125], [250, 180]])
    imagenes = []
    for meta in metas:
        cual = recordar(ojos[:, 0], meta)
        ir_a(ordenes[cual])
        imagen = foto()
        llega = yemas_de(imagen)[0]
        imagenes.append(cruz(imagen, meta))
        print(f"quiero la yema en {meta.tolist()} | me acuerdo de la experiencia {cual:>4} | la veo en ({con_coma(llega[0], 0)}, {con_coma(llega[1], 0)}) | fallo: {con_coma(np.hypot(*(llega - meta)))} píxeles")
    mediapy.show_images(imagenes, titles=[str(meta.tolist()) for meta in metas], width=240)''', [
    '''    distancias = np.sqrt(((vistas - meta) ** 2).sum(axis=1))''',
    '''    return int(np.argmin(distancias))'''],
    "`np.sqrt(((vistas - meta) ** 2).sum(axis=1))`, y después `int(np.argmin(distancias))`.",
    "**La yema va a la cruz.** Ha hecho falta un cuaderno entero de geometría (P2.4) para calcular lo contrario, y aquí ha bastado con jugar, guardar y recordar. Es el primer movimiento de la mano que tiene una intención detrás.",
    titulo="Llevar la yema a la cruz"), md('''
### ¿Y la mano tímida?

Le damos a cada una **300 recuerdos**, los mismos a las dos, y les pedimos 100 sitios a los que se puede llegar. Y a tu mano, además, con más y menos memoria:
'''), code('''if "ordenes" in globals() and recordar(np.array([[0, 0], [3, 4]]), np.array([3, 3])) is not ...:
    azar = np.random.default_rng(55)
    metas = np.array([una_experiencia(p)[2] for p in posturas_al_azar(100, azar)])
    vistas_timidas = np.array([una_experiencia(p)[2] for p in timidas])

    def fallo_medio(vistas, metas):
        """Lo que se aleja, de media, el mejor recuerdo de cada meta, contando los cuatro dedos."""
        return np.mean([np.hypot(*(vistas[recordar(vistas[:, d], meta[d]), d] - meta[d])) for meta in metas for d in range(4)])

    print("con 300 recuerdos variados:", con_coma(fallo_medio(ojos[:300], metas)), "píxeles de fallo")
    print("con 300 recuerdos tímidos: ", con_coma(fallo_medio(vistas_timidas, metas)))
    cuantos = [5, 10, 20, 50, 100, 200, 500, 1000, 2000]
    curva = [fallo_medio(ojos[:n], metas) for n in cuantos]
    plt.figure(figsize=(7, 3.2))
    plt.plot(cuantos, curva, "o-", color=AZUL, label="variados")
    plt.plot([300], [fallo_medio(vistas_timidas, metas)], "s", color=ROJO, markersize=10, label="300 tímidos")
    plt.xscale("log")
    plt.xticks(cuantos, cuantos)
    plt.xlabel("recuerdos")
    plt.ylabel("fallo (píxeles)")
    plt.legend()
    plt.show()
    print("De 5 a 2.000 recuerdos, el fallo baja de", con_coma(curva[0]), "a", con_coma(curva[-1]), "píxeles")'''), md('''
El mismo número de recuerdos y **ocho veces** más fallo. La tímida no es más tonta: usa **exactamente la misma función**. Solo ha vivido menos cosas distintas.

> **Para recordar:** un robot aprende de lo que ha vivido. Si no se ha atrevido a ir a un sitio, no sabe volver a él.

Esto vale para toda la inteligencia artificial. Cuando un sistema falla con cierta gente o en ciertas situaciones, casi siempre es porque en sus datos había cajones vacíos.
'''), md('''
## 7. La mente del robot

Desde hoy, todos los cuadernos de práctica llevan esta sección, siempre con las **mismas cinco preguntas**. Las respuestas no salen de impresiones, sino de pruebas. Su mente, por ahora, es muy sencilla: un álbum y una manera de buscar en él.
'''), code('''if "ordenes" in globals() and recordar(np.array([[0, 0], [3, 4]]), np.array([3, 3])) is not ...:
    # Prueba 1: dos recuerdos con la yema del índice en el mismo sitio y el dedo muy distinto
    vistas, mejor = ojos[:, 0], (0, 0, 0)
    for a in range(len(vistas)):
        iguales = np.where(((vistas - vistas[a]) ** 2).sum(axis=1) < 4)[0]
        cambio = np.abs(cuerpos[iguales, :4] - cuerpos[a, :4]).max(axis=1)
        if cambio.max() > mejor[0]:
            mejor = (cambio.max(), a, int(iguales[cambio.argmax()]))
    _, a, b = mejor
    print("Prueba 1. La misma yema en el mismo píxel, y el índice en", cuerpos[a, :4].round().astype(int).tolist(), "o en", cuerpos[b, :4].round().astype(int).tolist())
    pareja = []
    for cual in (a, b):
        ir_a(ordenes[cual])
        pareja.append(cruz(foto(), vistas[a]))
    mediapy.show_images(pareja, titles=["recuerdo " + str(a), "recuerdo " + str(b)], width=330)

    # Prueba 2: ¿se cumple lo que cree?
    fallos_de_fe = []
    for cual in np.random.default_rng(3).integers(0, len(ordenes), 30):
        fallos_de_fe.append(np.hypot(*(una_experiencia(ordenes[cual])[2] - ojos[cual]).T).max())
    print("Prueba 2. Repite 30 órdenes antiguas: lo que ve se aparta de lo que recuerda, como mucho,", con_coma(max(fallos_de_fe)), "píxeles")

    # Prueba 3: le pedimos un imposible
    cual = recordar(ojos[:, 0], np.array([460, 20]))
    print("Prueba 3. Le pedimos la yema en una esquina de la foto. Elige el recuerdo", cual, "y se queda a", con_coma(np.hypot(*(ojos[cual, 0] - [460, 20])), 0), "píxeles")'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Percibe sus 16 ángulos y dónde ve sus cuatro yemas. Se le escapa mucho: en la prueba 1, el mismo píxel sale con dos dedos completamente distintos. Mirando solo la yema, **no puede saber cómo tiene doblado el dedo**. Tampoco ve la distancia (C2.4), y no nota nada al tocar.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Cree una sola cosa: «si repito lo que hice, veré lo que vi». La prueba 2 dice que acierta siempre, y con razón: el simulador repite clavado. Un robot de verdad, con el ruido y la holgura del tema 2.3, ya no tanto. Y es una creencia frágil. Si se afloja un tornillo o alguien mueve la cámara, el álbum entero pasa a ser mentira, y no se enteraría. No sabe que hay un mundo: solo conoce su mano.

**3. ¿Cómo decide?**
Al balbucear no decide: tira un dado. Al ir a la cruz, elige el recuerdo más parecido. La prueba 3 enseña su límite: ante un imposible, **no sabe decir «no puedo»**. Va al sitio menos malo tan tranquila.

**4. ¿Qué ha cambiado dentro de la red al aprender?**
Todavía no hay red. Lo que ha cambiado es la memoria, de 0 a 2.000 filas, y se ve en la curva de fallos del apartado 6. Aprender, aquí, es **acumular**. No ha entendido nada: no podría decirte qué hace el motor 5.

**5. ¿Qué ayuda necesita ahora?**
No más práctica: de 1.000 a 2.000 recuerdos solo gana unas décimas de píxel. Necesita **resumir**. Guardar 2.000 fotos para saber moverse es como aprenderse de memoria todas las sumas en vez de aprender a sumar. Una recta (3.2) y después una red (3.5) harán lo mismo con unos pocos números, y acertarán **entre** los recuerdos.
'''), md('''
## 8. Dónde está el aprendizaje

En P2.4 la mano predecía píxeles perfectamente con una fórmula que **le dimos**. Hoy hace algo peor con algo que **es suyo**. La diferencia se verá en el tema 3.9: cuando le cambiemos un dedo en secreto, la fórmula fallará para siempre, y quien ha aprendido de su experiencia podrá volver a jugar y corregirse.

**Con un bebé.** Los movimientos de un recién nacido parecen al azar, y no lo son del todo. Si se le pone un peso en el brazo **que está viendo**, lo compensa y lo mantiene; en el que no ve, el brazo se le va ([revisión de 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738858)). O sea, que ya desde la cuna, ver la mano y moverla van juntos. Es la idea de este curso.

**Dónde falla la comparación.** El bebé no tira un dado: repite lo que le ha gustado y busca lo que le sorprende. Nuestra mano juega con el mismo interés a todo, incluso a lo que ya se sabe de memoria. La curiosidad llegará en el tema 5.9. Además, el bebé crece mientras aprende, y su álbum se le queda viejo cada mes.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| El álbum, `datos/balbuceo.npz` | En casi toda la etapa 3: es con lo que aprenderán la recta, la neurona y la red |
| Mirar los datos antes de usarlos | Siempre. Es la mitad del trabajo |
| Buscar el recuerdo más parecido | En 3.5, como rival: si la red no lo mejora, no vale la pena |
| Juntar experiencia sin un objetivo | En 5.9, con curiosidad; en 10.1, copiando a una persona |
'''), md('''
## 9. Hito 2.5

**Un álbum completo y repartido por todo el recorrido de los dedos.**

El hito lo lee del disco, como hará la etapa 3, y pide:

1. Las 2.000 experiencias, sin ninguna yema perdida, y de verdad: repite cinco al azar y compara lo que ve con lo que hay apuntado.
2. Cada uno de los 160 cajones (16 motores, 10 cajones) con al menos el **4 %** de las experiencias. Y tu `reparto` tiene que **suspender** a la mano tímida.
3. Con tu `recordar`, llevar de verdad las cuatro yemas a 25 sitios nuevos, con menos de **2 píxeles** de fallo medio.
'''), code('''fallos = 0
archivo = carpeta_de_datos() / "balbuceo.npz"
if not archivo.exists():
    print("No hay álbum en datos/balbuceo.npz. Ejecuta el apartado 4.2")
    fallos = fallos + 1
else:
    album = np.load(archivo)
    a_ordenes, a_cuerpos, a_ojos = album["ordenes"], album["cuerpos"], album["ojos"]
    montar_ojo()
    print(len(a_ordenes), "experiencias,", int(np.isnan(a_ojos).sum()), "yemas perdidas")
    if len(a_ordenes) < 2000 or np.isnan(a_ojos).any():
        fallos = fallos + 1

    azar = np.random.default_rng(25)
    for cual in azar.integers(0, len(a_ordenes), 5):
        repetida = respuesta_de(una_experiencia, a_ordenes[cual])
        if type(repetida) != list or type(repetida[2]) != np.ndarray or np.abs(repetida[2] - a_ojos[cual]).max() > 2 or np.abs(repetida[1] - a_cuerpos[cual]).max() > 1 or np.abs(repetida[1] - sensores()).max() > 0.1:
            print("La experiencia", cual, "no se puede repetir: lo apuntado no es lo que pasa")
            fallos = fallos + 1

    def peor_cajon(tabla):
        return min(np.min(respuesta_de(reparto, tabla[:, m], DESDE[m], HASTA[m])) for m in range(16))

    ensayo = respuesta_de(reparto, np.array([1.5, 1.6]), 0, 10)
    if type(ensayo) != np.ndarray or ensayo[1] != 1:
        print("Falta reparto, o no usa los topes que recibe. Revisa el apartado 5")
        fallos = fallos + 1
    else:
        bueno, malo = peor_cajon(a_ordenes), peor_cajon(np.array(balbucear_timida(2000, azar)))
        print(f"El cajón más vacío de tu álbum: {con_coma(100 * bueno)} %. El de una mano tímida, {con_coma(100 * malo)} %")
        if bueno < 0.04 or malo >= 0.04:
            fallos = fallos + 1

    if respuesta_de(recordar, np.array([[0, 0], [30, 40], [50, 0]]), np.array([49, 5])) != 2:
        print("Falta recordar. Revisa el apartado 6")
        fallos = fallos + 1
    else:
        distancias = []
        for postura in posturas_al_azar(25, azar):
            ir_a(postura)
            meta = yemas_de(foto())
            nueva = np.concatenate([a_ordenes[recordar(a_ojos[:, d], meta[d]), 4 * d:4 * d + 4] for d in range(4)])
            if se_tocan(nueva):
                continue
            ir_a(nueva)
            distancias.append(np.hypot(*(yemas_de(foto()) - meta).T))
        print(f"Las cuatro yemas a la vez, en {len(distancias)} sitios nuevos: {con_coma(np.mean(distancias), 2)} píxeles de fallo medio")
        if len(distancias) < 15 or np.mean(distancias) >= 2:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 2.5 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.load(archivo)` | Abre el álbum. Cada tabla se pide por su nombre: `album["ojos"]` |
| `np.concatenate([... for d in range(4)])` | Coge los cuatro motores del índice de un recuerdo, los del corazón de otro, y así: **junta trozos de recuerdos distintos** en una postura que nunca ha hecho |
| `if se_tocan(nueva): continue` | Al juntar trozos puede salir una postura en la que los dedos chocan. Esa se salta |

El tercer punto tiene su miga. La mano nunca había hecho esas posturas. Las ha **compuesto** con piezas de su experiencia, porque cada dedo va por su cuenta.
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P2.4. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `carpeta_de_datos()` | Busca la carpeta `datos/` del curso, subiendo desde donde está el cuaderno |
| `yemas_de(imagen)` | El buscador por color de siempre, pero más rápido y con decimales. Suma los números de fila y columna de cada mancha y divide entre cuántos hay |
| `ir_a(postura)` | Da la orden y espera cuatro décimas. Sabemos de P2.2 que en tres ya suele estar quieta |
| `DESDE`, `HASTA` | Los topes del balbuceo: más estrechos que los de los motores, para que los dedos no se estorben tanto |
| `balbucear_timida(...)` | Suma a la postura relajada números pequeños al azar, con `azar.normal` |
| `tira(fotos)` | Pega fotos una al lado de otra |
| `nubes(vistas, imagen)` | Aclara la foto y pinta un punto por experiencia y dedo |
'''), md('''
## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| La celda larga dice «Primero, los dos ejercicios» | Falta `sortear` o `una_experiencia` |
| Los números de `sortear` no coinciden con el corrector | Estás creando otro dado dentro. Usa el `azar` que recibe la función |
| La yema va a sitios absurdos | Falta `axis=1` en la suma: estás sumando toda la tabla |
| `recordar` devuelve siempre 0 | Has puesto `np.min` en vez de `np.argmin` |
| El hito no encuentra el álbum | Has reiniciado en Colab: se ha borrado. Ejecuta otra vez el apartado 4.2 |
| Se queda sin memoria | Baja `CUANTAS` para probar, y sube a 2000 para el hito |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Balbuceo motor | Moverse sin objetivo para descubrir qué pasa |
| Experiencia | Lo que ordené, lo que sentí y lo que vi, juntos |
| Conjunto de datos (*dataset*) | Muchas experiencias guardadas con el mismo formato |
| Semilla | El número que decide todo el azar de un experimento, para poder repetirlo |
| Histograma | Un dibujo de cuántos valores caen en cada cajón |
| Espacio de trabajo | Todos los sitios a los que llega un dedo |

**Sigue en C2.5**, el cuaderno de ciencia: qué es de verdad el azar, por qué la suma de muchos azares tiene forma de campana, y una cuenta que demuestra que dos mil experiencias no son **nada**.
''')]
