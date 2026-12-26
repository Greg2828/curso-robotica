"""El cuaderno P2.1: el mapa del cuerpo. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import CUERPO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar hoy ---
TINTES = {"índice": "#d42020", "corazón": "#0f8a5f", "anular": "#8e3bd0", "pulgar": "#c08a00"}

def mapa_de_piezas():
    """La mano con cada pieza de un tono, y su número encima."""
    ponerse(RELAJADA)
    colores, materiales = modelo.geom_rgba.copy(), modelo.geom_matid.copy()
    for g in range(modelo.ngeom):
        pieza = int(modelo.geom_bodyid[g]) - 1
        if pieza > 0 and modelo.geom(g).name not in YEMAS.values():
            dedo, n = PIEZAS[pieza].split()
            tono = np.array([int(TINTES[dedo][k:k + 2], 16) / 255 for k in (1, 3, 5)])
            modelo.geom_matid[g] = -1
            modelo.geom_rgba[g, :3] = tono * (0.45 + 0.18 * int(n))
    imagen = foto()
    modelo.geom_rgba[:], modelo.geom_matid[:] = colores, materiales
    contorno = mujoco.Renderer(modelo, height=360, width=480)          # una foto donde cada píxel dice de qué pieza es
    contorno.enable_segmentation_rendering()
    contorno.update_scene(datos, camara)
    dueno = contorno.render()[:, :, 0]
    contorno.close()
    plt.figure(figsize=(8, 6))
    plt.imshow(imagen)
    for pieza in range(17):
        suyas = [g for g in range(modelo.ngeom) if modelo.geom_bodyid[g] == pieza + 1]
        filas, columnas = np.nonzero(np.isin(dueno, suyas))
        if len(filas) > 40:
            plt.text(np.median(columnas), np.median(filas), PIEZAS[pieza].split()[-1], ha="center", va="center", fontsize=10,
                     bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="none", alpha=0.85))
    for dedo, (columna, fila) in zip(TINTES, ver_yemas()):
        plt.text(columna, fila - 36, dedo, color="white", fontsize=12, ha="center")
    plt.axis("off")
    plt.show()

def una_a_una():
    """Dieciséis vídeos pequeños: en cada uno se mueve una sola articulación."""
    videos = []
    for motor in range(16):
        ponerse(RELAJADA)
        fotos = []
        for grados in np.radians(RELAJADA[motor] + 28 * np.sin(np.linspace(0, 2 * np.pi, 14))):
            datos.ctrl[motor] = grados
            mujoco.mj_step(modelo, datos, nstep=50)
            fotos.append(foto()[30:330:2, 80:460:2])
        videos.append(fotos)
    mediapy.show_videos(videos, titles=NOMBRES, fps=8, columns=4, width=190)

def antes_y_despues(motores):
    """Para cada motor misterioso, una foto con la postura de antes en gris y la de después en color."""
    imagenes = []
    for motor in motores:
        ponerse(RELAJADA)
        antes = foto()
        datos.ctrl[motor] += np.radians(28)
        mujoco.mj_step(modelo, datos, nstep=300)
        despues = foto()
        fantasma = np.repeat(antes.mean(axis=2, keepdims=True), 3, axis=2)
        imagenes.append((0.45 * fantasma + 0.55 * despues).astype(np.uint8)[20:340, 90:470])
    mediapy.show_images(imagenes, titles=["misterio " + str(n + 1) for n in range(len(motores))], width=330)

def dibujar_firmas(firmas):
    """Una lupa sobre cada yema y, desde su centro, una flecha por cada motor que la mueve."""
    ponerse(RELAJADA)
    imagen, yemas = foto(), ver_yemas()
    figura, cuadros = plt.subplots(1, 4, figsize=(14, 3.9))
    for n in range(4):
        columna, fila = yemas[n]
        cuadros[n].imshow(imagen // 3 + 25)
        for motor in range(4 * n, 4 * n + 4):
            dc, df = firmas[motor][n]
            largo = np.hypot(dc, df)
            cuadros[n].annotate("", xy=(columna + dc, fila + df), xytext=(columna, fila), arrowprops=dict(arrowstyle="->", color="white", lw=2.2))
            a_un_lado = 9 if dc >= 0 else -9
            cuadros[n].text(columna + dc + a_un_lado, fila + df, NOMBRES[motor].split()[1], color="white", fontsize=11,
                            ha="left" if dc >= 0 else "right", va="center")
        cuadros[n].set_xlim(columna - 60, columna + 60)
        cuadros[n].set_ylim(fila + 38, fila - 58)
        cuadros[n].set_title("yema del " + NOMBRES[4 * n].split()[0])
        cuadros[n].axis("off")
    plt.tight_layout()
    plt.show()

def casos_nuevos(cuantos, desde, hasta, azar):
    """Motores al azar, con la mano algo cambiada y gestos de tamaño variable. Devuelve parejas: el motor y lo que se ha visto."""
    casos = []
    for n in range(cuantos):
        motor = n % 16
        postura = [grados + float(azar.uniform(-5, 5)) for grados in RELAJADA]
        casos.append((motor, firma(motor, float(azar.uniform(desde, hasta)), postura)))
    return casos

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

print("Taller listo. Hoy la mano se estudia a sí misma.")
'''

P = [md(r'''
# P2.1 · El mapa del cuerpo

**Etapa 2, se mueve y se ve. Cuaderno de práctica.** Es el primero de la etapa: hasta aquí conocías un dedo; hoy, la mano entera.

## Qué vas a hacer hoy

Si cierras los ojos y alguien te toca un dedo, sabes cuál es. Si lo mueves, sabes cuál has movido. Tu cerebro lleva dentro un **mapa de tu cuerpo**. Nadie nace con él terminado: se construye moviéndose y mirando.

Hoy ese mapa se hace dos veces:

- **Lo haces tú**, leyendo cómo está construida la mano: qué piezas tiene, cuál cuelga de cuál y qué mueve cada motor.
- **Lo hace la mano**, sin leer nada. Mueve sus motores uno a uno, mira qué pasa en su foto y descubre **sola** cuáles forman cada dedo. Después le moverás un motor en secreto, y dirá cuál ha sido.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es una articulación `hinge` y qué dice su `axis`?", "Una bisagra. El `axis` es la línea alrededor de la que gira, como los goznes de una puerta."),
    ("¿Por qué el dedo rebotaba al darle una orden de golpe?", "Porque su motor es un muelle hacia la orden, y le faltaba freno."),
    ("En P0.2, la mano reconocía su postura en una foto. ¿Cómo?", "La comparaba con las fotos que tenía guardadas y se quedaba con la que menos se diferenciaba."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado: una a una

Dieciséis vídeos. En cada uno se mueve **una sola articulación**, y el resto de los motores no recibe ninguna orden nueva. Tarda unos segundos en prepararse.
'''), code('una_a_una()'), md('''
**Qué acabas de ver.** Fíjate en las columnas. En los tres dedos largos se repite lo mismo:

| Articulación | Qué hace |
|---|---|
| **nudillo** | Dobla el dedo entero, desde la palma |
| **lado** | Lo abre y lo cierra, como cuando separas los dedos |
| **medio** | Dobla desde la mitad |
| **punta** | Dobla solo el final |

El pulgar es distinto, igual que el tuyo: la **base** y el **giro** lo llevan de un lado a otro de la palma, y el **nudillo** y la **punta** lo doblan.

Míralos otra vez pensando en otra cosa: el nudillo del índice **arrastra** todo el dedo; la punta, solo su último trozo. No es casualidad. Es cómo está montada.
'''), md('''
## 3. Las piezas: quién cuelga de quién

### 3.1. Diecisiete piezas

La mano LEAP son una **palma** y cuatro dedos de cuatro piezas cada uno. Aquí están, cada una con su número, contando desde la palma hacia la yema:
'''), code('mapa_de_piezas()'), md('''
(A la pieza 2 del anular no se le ve el número: la tapan sus vecinas. También a eso tiene que acostumbrarse un ojo.)

En MuJoCo, cada pieza se escribe **dentro** de la que la sujeta, como cajas dentro de cajas:

```text
palma
├── índice 1 ── índice 2 ── índice 3 ── índice 4   (yema)
├── corazón 1 ── corazón 2 ── corazón 3 ── corazón 4
├── anular 1 ── anular 2 ── anular 3 ── anular 4
└── pulgar 1 ── pulgar 2 ── pulgar 3 ── pulgar 4
```

A la pieza que sujeta a otra se le llama su **padre**. El taller ya ha leído el archivo de la mano y lo ha apuntado en un diccionario:
'''), code('''print(PADRE)
print()
print("El padre de «índice 3» es:", PADRE["índice 3"])'''), md('''
### 3.2. El camino hasta la palma

Si sabes el padre de cada pieza, puedes ir de cualquiera a la palma: el padre, el padre del padre… hasta llegar. Es lo que hace MuJoCo para saber dónde está la yema: tiene que recorrer todo ese camino.
'''), *turno('''
Completa la función que devuelve ese camino, empezando por la propia pieza. El bucle `while` (Py0.3) repite **mientras** no hayamos llegado a la palma. En cada vuelta hay que pasar de la pieza a su padre; la línea siguiente lo apunta.
''', '''def camino(pieza):
    recorrido = [pieza]
    while pieza != "palma" and len(recorrido) < 20:        # lo del 20 es un seguro, por si algo sale mal
        pieza = ...
        recorrido.append(pieza)
    return recorrido

comprueba(camino("índice 2"), ["índice 2", "índice 1", "palma"])
comprueba(camino("pulgar 4"), ["pulgar 4", "pulgar 3", "pulgar 2", "pulgar 1", "palma"])''', [
    '''        pieza = PADRE[pieza]'''],
    "El diccionario `PADRE` te da el padre si le preguntas por la pieza, entre corchetes.",
    "Cinco pasos desde la yema del pulgar hasta la palma. En el tema 3.6 recorrerás este mismo camino sumando giros, y sabrás dónde está la yema con una décima de milímetro.",
    titulo="Hasta la palma"), md('''
### 3.3. A quién arrastra cada una

Al mover una articulación se mueve su pieza **y todo lo que cuelga de ella**. ¿Y cómo se sabe qué cuelga de una pieza? Son todas las que, en su camino hacia la palma, **pasan por ella**.
'''), *turno('''
Usa tu función `camino` para hacer la lista de las piezas que se mueven con una. Una pieza `p` entra en la lista si `pieza` está en su camino.

Es un bucle en una sola línea, de Py0.3: `[p for p in PIEZAS if condición]`.
''', '''def arrastra(pieza):
    return ...

comprueba(arrastra("índice 3"), ["índice 3", "índice 4"])
if arrastra("índice 3") is not ...:
    comprueba(len(arrastra("palma")), 17)
    for nombre in ["índice nudillo", "índice lado", "índice medio", "índice punta"]:
        print(f"{nombre:>14} mueve {arrastra(MUEVE[nombre])}")''', [
    '''    return [p for p in PIEZAS if pieza in camino(p)]'''],
    "La condición es una pregunta con `in`: ¿está `pieza` dentro de `camino(p)`?",
    "Por eso un error pequeño en el nudillo se nota tanto en la yema: lo arrastra todo. Y por eso los motores de la base de un robot tienen que ser los más fuertes: cargan con todos los demás.",
    titulo="A quién arrastra"), md('''
> **Para recordar:** un robot es un árbol de piezas. Al girar una articulación se mueve su pieza y todo lo que cuelga de ella.
'''), md('''
## 4. Dieciséis números

Cada articulación de la mano es una bisagra, y una bisagra se describe con **un número**: su ángulo. Dieciséis bisagras, dieciséis números. Con ellos, y nada más, queda dicho dónde está cada tornillo de la mano.

A cada número que se puede cambiar por separado se le llama **grado de libertad**. Esta mano tiene 16. La tuya, contando la muñeca, unos 27.

Ahora te toca a ti nombrarlos. En cada foto, lo gris es la postura de antes y lo que tiene más color, la de después. Se ha movido **una** articulación.
'''), code('antes_y_despues([4, 11, 9])'), *turno('''
¿Cuál es cada una? Escribe los tres nombres entre comillas, como en los vídeos del apartado 2: por ejemplo, `"índice medio"`.
''', '''misterio_1 = ...
misterio_2 = ...
misterio_3 = ...
comprueba(misterio_1, "corazón nudillo")
comprueba(misterio_2, "anular punta")
comprueba(misterio_3, "anular lado")''', [
    '''misterio_1 = "corazón nudillo"''', '''misterio_2 = "anular punta"''', '''misterio_3 = "anular lado"'''],
    "Primero, qué dedo se ha movido: mira el color de la yema. Verde, corazón; magenta, anular. Después, cuánto dedo se ha movido, y hacia dónde.",
    "Has usado dos pistas: **qué yema** se mueve, y **cuánto y hacia dónde**. Son justo las que va a usar la mano.",
    titulo="Ponles nombre"), md('''
**Buen sitio para parar.**
'''), md('''
## 5. Lo que ve la mano: el mapa, sin que nadie se lo cuente

### 5.1. Una firma por motor

Ahora olvida todo lo anterior: ni árbol, ni nombres. La mano solo tiene 16 cables, numerados del 0 al 15, y un ojo. No sabe qué hay al final de cada cable. ¿Cómo lo averigua?

**Tirando de uno y mirando.** La función `firma(motor)` parte de la postura relajada, mueve ese motor 15 grados y apunta cuánto se ha desplazado cada yema en la foto. Son cuatro filas, una por dedo, con el cambio de columna y de fila:
'''), code('''print("índice, corazón, anular y pulgar. Cambio de [columna, fila] al mover...")
print("el motor 0:")
print(firma(0))
print("el motor 13:")
print(firma(13))'''), md('''
Al mover el motor 0, la yema del índice salta 14 columnas y 39 filas, y las demás no se enteran. Al mover el 13, solo cambia la del pulgar.

Es como una **firma**: cada motor deja la suya en la foto. La mano hace las dieciséis:
'''), code('''FIRMAS = np.array([firma(motor) for motor in range(16)])
print("Forma de la tabla:", FIRMAS.shape, " 16 motores, 4 yemas, 2 números")
dibujar_firmas(FIRMAS)'''), md('''
Cada cuadro es una lupa sobre una yema, y cada flecha, el salto que da al mover un motor 15 grados. Los nombres se los hemos puesto nosotros para entendernos. La mano solo tiene las flechas.

### 5.2. ¿De qué dedo es cada motor?

Mira las flechas: cada motor mueve **mucho** una yema y poco o nada las demás. Eso basta para saber de qué dedo es.
'''), *turno('''
`una_firma` tiene cuatro filas, una por yema, con dos números cada una. Primero hay que saber **cuánto** se ha movido cada yema: la distancia, con `np.hypot(columnas, filas)`, de P1.4. Después, **cuál** se ha movido más: `argmax()` da la posición del mayor.

Escribe la segunda línea.
''', '''def dedo_del_motor(una_firma):
    distancias = np.hypot(una_firma[:, 0], una_firma[:, 1])
    return ...

comprueba(limpio(dedo_del_motor(np.array([[0, 0], [3, 4], [0, 1], [0, 0]])), 0), 1)
if dedo_del_motor(FIRMAS[0]) is not ...:
    for n in range(4):
        suyos = [motor for motor in range(16) if dedo_del_motor(FIRMAS[motor]) == n]
        tamanos = [round(float(np.hypot(*FIRMAS[motor][n]))) for motor in suyos]
        print("Yema", DEDOS[n], "| motores", suyos, "| la mueven", tamanos, "píxeles")''', [
    '''    return distancias.argmax()'''],
    "`distancias` es una tabla de NumPy con cuatro números. Pídele la posición del más grande: `.argmax()`.",
    "**La mano ha descubierto que tiene cuatro dedos con cuatro motores cada uno.** Nadie se lo ha dicho. Mira además los tamaños en los dedos largos: el primero, el nudillo, mueve la yema unos 40 píxeles; el tercero, el medio, unos 21, y el cuarto, la punta, unos 9. De las que doblan el dedo, cuanto más cerca de la palma, más lejos lanza la yema. El segundo, el lado, no sigue esa regla: no dobla, gira alrededor de otra línea.",
    titulo="Descubrir los dedos"), md('''
### 5.3. ¿Quién ha sido?

Última prueba. Alguien mueve un motor en secreto, y la mano tiene que decir cuál ha sido viendo solo el cambio en la foto. Tiene sus dieciséis firmas guardadas: basta con buscar la que más se parece.
'''), *turno('''
Es la misma idea que en P0.2, con las posturas. Son dos líneas:

1. **Cuánto se diferencian** lo que se acaba de ver y una firma: la suma de las restas, sin signo.
2. **En qué posición** de la lista está la menor diferencia: `.index(...)` da la posición de un valor.

La celda lo prueba con 48 movimientos nuevos: la mano está algo cambiada, hasta 5 grados en cada motor, y el gesto secreto mide entre 12 y 18 grados.
''', '''def diferencia(visto, una_firma):
    return ...

def quien_ha_sido(visto, firmas):
    diferencias = [diferencia(visto, una_firma) for una_firma in firmas]
    return ...

comprueba(limpio(diferencia(np.array([[1, 2], [3, 4]]), np.array([[1, 0], [5, 4]]))), 4)
comprueba(quien_ha_sido(FIRMAS[7], FIRMAS), 7)
sabe_nombrar = quien_ha_sido(FIRMAS[7], FIRMAS) == 7
if sabe_nombrar:
    casos = casos_nuevos(48, 12, 18, np.random.default_rng(1))
    aciertos = [quien_ha_sido(visto, FIRMAS) == motor for motor, visto in casos]
    print("Acierta", sum(aciertos), "de 48")
    motor, visto = casos[21]
    print("Por ejemplo: la mano dice que se ha movido", NOMBRES[quien_ha_sido(visto, FIRMAS)], "| y se había movido", NOMBRES[motor])''', [
    '''    return np.abs(visto - una_firma).sum()''', '''    return diferencias.index(min(diferencias))'''],
    "`visto - una_firma` resta las dos tablas enteras, `np.abs(...)` quita los signos y `.sum()` lo suma todo. Para la segunda, el valor más pequeño de la lista es `min(diferencias)`.",
    "Dieciséis experiencias, y se conoce lo bastante para notar qué parte de su cuerpo se ha movido. Un robot de verdad usa esto para saber si le han cambiado dos cables de sitio, una avería muy corriente.",
    titulo="Adivinar el motor"), md('''
### 5.4. ⚠️ Lo que no puede saber

Se lo hemos puesto fácil: los gestos se parecían a los que practicó. ¿Y si pueden ser de cualquier tamaño, entre 4 y 28 grados?
'''), code('''if sabe_nombrar:
    fallos_vistos = []
    casos = casos_nuevos(48, 4, 28, np.random.default_rng(2))
    for motor, visto in casos:
        dice = quien_ha_sido(visto, FIRMAS)
        if dice != motor:
            fallos_vistos.append(NOMBRES[motor] + " → dice " + NOMBRES[dice])
    print("Acierta", 48 - len(fallos_vistos), "de 48. Los fallos:")
    for fallo in fallos_vistos:
        print("  ", fallo)
else:
    print("Primero, el ejercicio anterior")'''), md('''
Se equivoca bastante más, y **nunca de dedo**. Confunde articulaciones del **mismo** dedo: un gesto grande de la punta se parece a uno pequeño del medio, porque las dos llevan la yema casi en la misma dirección.

No es que le falte práctica. Es que en la foto **no está la respuesta**: mirando solo la yema, los dos gestos son iguales. Para distinguirlos necesitaría ver también las otras piezas del dedo, o sentir sus motores. Ya conoces la lección: dos sentidos que fallan en sitios distintos valen más que uno bueno.

> **Para recordar:** la mano descubre su cuerpo moviendo una cosa cada vez y mirando qué cambia.
'''), md('''
## 6. Dónde está el aprendizaje

Aprender el cuerpo ha costado dieciséis movimientos y un segundo. Tan barato porque la mano ha hecho **una sola cosa cada vez**. Si hubiera movido los 16 motores a la vez, las cuatro yemas habrían saltado y no habría manera de saber quién era el responsable de qué.

Es la regla de oro de cualquier experimento, y te servirá con las redes: **cambia una cosa, y mira qué pasa**. En el tema 3.10 abrirás una red y la estudiarás exactamente así, apagando sus neuronas de una en una.

Y hay un detalle que se volverá importante. Aquí la mano da por hecho que lo que se mueve en la foto es **suyo**. ¿Y si hubiera dos manos? Es el tema 3.1.

**Dónde falla la comparación con un bebé.** Los bebés de pocos meses pasan mucho rato mirándose las manos mientras las mueven, y parece que hacen algo así. Pero no pueden mover un solo músculo cada vez: al principio lo mueven casi todo junto, y separar un dedo de otro les cuesta más de un año. Además, un bebé no tiene pegatinas de colores en las yemas.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| El árbol de piezas y el camino a la palma | En 3.6, para calcular dónde está la yema |
| Los nombres de los 16 motores | En todo el curso |
| Mover una cosa cada vez y mirar | En 2.5, para decidir cómo practicar; en 3.10, para estudiar una red |
| Saber qué motor manda en qué | En 3.7: el **jacobiano** es esta misma tabla de firmas, con otro nombre |
'''), md('''
## 7. Hito 2.1

**Se mueve y se nombra cada una de las 16 articulaciones: tú con el árbol, y la mano con la vista.**

El hito usa `camino`, `arrastra`, `dedo_del_motor` y `quien_ha_sido`. Pide:

1. Que tu árbol sepa qué piezas arrastra **cada una** de las 16 articulaciones. Se comprueba moviéndola en el simulador y viendo qué piezas cambian de sitio.
2. Que la mano vuelva a aprender sus firmas desde cero y reparta los 16 motores en sus cuatro dedos.
3. Que nombre 32 movimientos nuevos, dos de cada motor, y acierte **30 como poco**.
'''), code('''fallos = 0

mal = []
for motor in range(16):
    ponerse([0] * 12 + [30, 30, 0, 0])
    antes = datos.xmat.copy()
    datos.qpos[motor] += np.radians(10)
    mujoco.mj_forward(modelo, datos)
    movidas = [PIEZAS[i] for i in range(17) if np.abs(datos.xmat[i + 1] - antes[i + 1]).max() > 0.01]
    if respuesta_de(arrastra, MUEVE[NOMBRES[motor]]) != movidas:
        mal.append(NOMBRES[motor])
if mal:
    print("Tu árbol no acierta con:", ", ".join(mal) + ". Revisa el apartado 3")
    fallos = fallos + 1
else:
    print("Tu árbol acierta qué arrastra cada una de las 16 articulaciones")

nuevas = np.array([firma(motor) for motor in range(16)])
dedos_vistos = [respuesta_de(dedo_del_motor, una) for una in nuevas]
if [str(d) for d in dedos_vistos] != [str(motor // 4) for motor in range(16)]:
    print("La mano no reparte bien los motores entre los dedos. Revisa el apartado 5.2")
    fallos = fallos + 1
else:
    print("La mano ha descubierto sus cuatro dedos, con cuatro motores cada uno")

aciertos = 0
for motor, visto in casos_nuevos(32, 12, 18, np.random.default_rng(21)):
    dice = respuesta_de(quien_ha_sido, visto, nuevas)
    if type(dice) == int and dice == motor:
        aciertos = aciertos + 1
print("Nombra", aciertos, "de los 32 movimientos secretos")
if aciertos < 30:
    fallos = fallos + 1

if fallos == 0:
    print("HITO 2.1 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `datos.xmat` | Cómo está girada cada pieza, en una tabla de nueve números que se explica en el tema 3.6. Aquí solo se mira si ha cambiado |
| `antes = datos.xmat.copy()` | Una copia aparte. Sin `.copy()`, `antes` sería la misma tabla, y cambiaría a la vez |
| `movidas = [...]` | Los nombres de las piezas cuyo giro ha cambiado al mover esa articulación |
'''), md('''
## 8. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de la etapa 0, con los 16 motores, y las piezas de la etapa 1. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `PIEZAS`, `PADRE`, `MUEVE` | Los nombres de las 17 piezas, de quién cuelga cada una y cuál mueve cada articulación. El árbol se lee del modelo: `modelo.body_parentid` |
| `RELAJADA` | Una postura con los dedos medio doblados, en la que el ojo ve las cuatro yemas |
| `ponerse(postura)` | Empieza de cero, va a la postura y espera seis décimas |
| `ver_yemas()` | Las cuatro yemas en una tabla de 4 × 2 |
| `firma(motor, grados, postura)` | Foto antes, movimiento, foto después y resta. Si no ve una yema, cuenta como que no se ha movido |
| `mapa_de_piezas()` | Colorea cada pieza y hace además una foto especial, de **segmentación**, donde cada píxel dice de qué pieza es. Con ella coloca los números |
| `una_a_una()` | Los 16 vídeos |
| `antes_y_despues(motores)` | Mezcla dos fotos: 45 % la de antes, en gris, y 55 % la de después |
| `casos_nuevos(...)` | Movimientos secretos, con la postura algo cambiada |
'''), md('''
## 9. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `KeyError: 'palma'` | Has pedido el padre de la palma, que no tiene. El bucle tiene que parar al llegar a ella |
| `camino` devuelve la misma pieza repetida | Falta cambiar `pieza` por su padre en cada vuelta |
| `arrastra` devuelve las de arriba, y no las de abajo | Está al revés: es `pieza in camino(p)`, y no `p in camino(pieza)` |
| `quien_ha_sido` devuelve un número enorme | Has devuelto la diferencia en vez de su **posición**: falta `.index(...)` |
| Falla mucho aunque la función esté bien | ¿Has quitado los signos con `np.abs` **antes** de sumar? Si no, los positivos y los negativos se anulan |

## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Pieza o cuerpo (`body`) | Cada trozo rígido de un robot |
| Padre | La pieza de la que cuelga otra |
| Árbol | Una forma de ordenar cosas en la que cada una cuelga de una sola |
| Grado de libertad | Cada número que se puede cambiar por separado. Esta mano tiene 16 |
| Firma | Aquí, el cambio que deja un motor en la foto |
| Esquema corporal | El mapa que un cerebro tiene de su propio cuerpo |

**Sigue en C2.1**, el cuaderno de ciencia: cuántos números hacen falta para describir algo, y por qué «a la derecha» depende de quién lo diga.
''')]
