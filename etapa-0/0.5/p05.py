"""El cuaderno P0.5: el retrato de la mano, con tablas y gráficas. Lo monta generar_cuadernos.py."""
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar ---
dedos = ["indice", "corazon", "anular", "pulgar"]
COLOR = {"indice": "#d42020", "corazon": "#0f8a5f", "anular": "#8e3bd0", "pulgar": "#c08a00"}
abierta = [0] * 16
os.makedirs("guardado", exist_ok=True)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#e3e6e8", "axes.edgecolor": "#8a949c", "font.size": 10, "axes.axisbelow": True})

def dedo_de(motor):
    return dedos[motor // 4]

def foto_de(postura):
    mujoco.mj_resetData(modelo, datos)
    mandar(postura)
    mujoco.mj_step(modelo, datos, nstep=1000)
    return foto()

def aclarar(imagen):
    return (imagen * 0.35 + 255 * 0.65).astype(np.uint8)

def buscador_lento(imagen):
    suma_columnas = suma_filas = cuantos = 0
    for fila in range(360):
        for columna in range(480):
            pixel = imagen[fila, columna]
            rojo, verde, azul = int(pixel[0]), int(pixel[1]), int(pixel[2])
            if rojo > 100 and verde * 3 < rojo and azul * 3 < rojo:
                suma_columnas = suma_columnas + columna
                suma_filas = suma_filas + fila
                cuantos = cuantos + 1
    if cuantos < 5:
        return None
    return [round(suma_columnas / cuantos), round(suma_filas / cuantos)]

def leer_retrato(retrato, motor, orden):
    """Dónde se vería la yema con una orden cualquiera, aunque no esté en la tabla."""
    ordenes = retrato[motor, :, 0]
    return [float(np.interp(orden, ordenes, retrato[motor, :, 2])), float(np.interp(orden, ordenes, retrato[motor, :, 3]))]

def demostracion():
    fotos, puntos = [], []
    for orden in range(-15, 126, 10):
        imagen = foto_de([orden] + [0] * 15)
        fotos.append(marcar(imagen, ["indice"]))
        puntos.append(buscar_yema(imagen, "indice"))
    mediapy.show_video(fotos, fps=5, width=480)
    plt.figure(figsize=(7, 5.25))
    plt.imshow(aclarar(foto_de(abierta)))
    plt.plot([p[0] for p in puntos], [p[1] for p in puntos], color=COLOR["indice"], linewidth=2, marker="o", markersize=6)
    plt.axis("off")
    plt.show()

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

print("Taller listo. La mano está preparada para conocerse.")
'''

P = [md('''
# P0.5 · El retrato de la mano

**Etapa 0, el taller. Cuaderno de práctica.** Va después de Py0.5a, donde conociste las tablas de NumPy y las gráficas.

## Qué vas a hacer hoy

Un bebé pasa horas moviendo las manos delante de la cara. No está jugando sin más: está averiguando **qué pasa con su mano cuando hace fuerza aquí o allá**.

Hoy la mano del curso hará eso mismo, con orden. Moverá cada uno de sus 16 motores, de un extremo al otro, mientras se mira. Todo lo que sienta y vea irá a una **tabla**, y de la tabla saldrá un **retrato**: 16 dibujos que cuentan, de un vistazo, qué hace cada motor.

Y el retrato guarda sorpresas:

- Hay motores que **no llegan** adonde se les pide.
- Hay uno que la cámara **no ve moverse**, aunque dé media vuelta.
- Con el retrato en la mano, sabrá **qué orden dar para que su yema salga donde ella quiera**.

Hay seis «✏ Tu turno». Con el hito de hoy se cierra la etapa 0.

Calcula unas dos horas. El final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("En una tabla de NumPy, ¿qué es `tabla[:, 2]`?", "Todas las filas, columna 2: la tercera columna entera."),
    ("¿Qué se mira primero en una gráfica?", "Los ejes: qué se mide, en qué unidad y entre qué valores."),
    ("La distancia entre dos puntos de la foto, ¿cómo se calcula?", "Con Pitágoras: la raíz de las columnas al cuadrado más las filas al cuadrado."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado

La mano mueve **un solo motor**, el nudillo del índice, de un extremo al otro, y se mira en cada paso. Debajo, el camino de la yema dibujado sobre la foto.
'''), code('demostracion()'), md('''
**Qué acabas de ver.** Cada punto rojo es una postura. El dedo estirado está abajo; al doblarse, la yema sube en la foto y, arriba del todo, empieza a bajar otra vez.

Fíjate en la separación: los puntos están **más separados en el centro** y se amontonan arriba, aunque el motor ha girado siempre lo mismo entre uno y otro, 10 grados. Guarda esa observación: C0.5 trata de ella.

Este es el retrato de un motor. Al terminar tendrás los dieciséis.
'''), md('''
## 3. Del diario a la tabla

### 3.1. Por qué una tabla

En P0.4, cada página del diario era un diccionario. Se lee muy bien, pero para hacer cuentas con todas las páginas hay que recorrerlas con un bucle. Si las páginas tienen siempre **los mismos datos en el mismo orden**, es mejor una tabla: una fila por postura y una columna por dato.

```text
              columna 0   columna 1   columna 2   columna 3
                orden      sensor      columna      fila      ← dónde ve la yema
 postura 0    [  -18         -18         327         310  ]
 postura 1    [   -2          -3         336         288  ]
 postura 2    [   14          13         339         251  ]
    ...
```

### 3.2. Repartir el recorrido: `np.linspace`

Queremos 10 órdenes repartidas por igual entre el mínimo y el máximo del motor. Eso hace `np.linspace(desde, hasta, cuantos)`. A diferencia de `range`, **incluye los dos extremos** y admite decimales:
'''), code('''print(np.linspace(0, 90, 10))
print(np.linspace(MINIMOS[0], MAXIMOS[0], 10).round(1))'''), md('''
### 3.3. Barrer un motor

«Barrer» es la palabra que usan los ingenieros para recorrer algo de punta a punta, midiendo.
'''), *turno('''
Completa la función que barre un motor. Falta la línea que guarda los **cuatro datos** de cada postura en su fila de la tabla.
''', '''def barrer(motor):
    ordenes = np.linspace(MINIMOS[motor], MAXIMOS[motor], 10)
    tabla = np.zeros((10, 4))
    for n in range(10):
        postura = [0] * 16
        postura[motor] = float(ordenes[n])
        imagen = foto_de(postura)
        yema = buscar_yema(imagen, dedo_de(motor)) or [np.nan, np.nan]
        ...        # en la fila n: la orden, lo que marca el sensor de ese motor, la columna y la fila de la yema
    return tabla

tabla = barrer(0)
print(tabla.round(1))
foto_de([float(tabla[9, 0])] + [0] * 15)
comprueba(round(float(tabla[9, 1]), 3), round(sensores()[0], 3))
comprueba(tabla[9, 2:].tolist(), [float(x) for x in buscar_yema(foto(), "indice")])''', [
    '''        tabla[n] = [ordenes[n], sensores()[motor], yema[0], yema[1]]'''],
    "`tabla[n] = [..., ..., ..., ...]` llena la fila `n` de golpe. `sensores()` da los 16; quédate con el de este motor. `yema` es `[columna, fila]`.",
    "`tabla[n]` es la fila `n` entera: lo mismo que `tabla[n, :]`. El corrector repite la última postura y comprueba que tu tabla dice la verdad.", titulo="Barrer un motor"), md('''
Dos piezas de esa función que son nuevas:

- `np.nan` significa «**no es un número**» (*not a number*). Es el hueco de las tablas: donde un diccionario pondría `None`, una tabla de números pone `nan`.
- `buscar_yema(...) or [np.nan, np.nan]`: si la yema no se ve, y por tanto sale `None`, usa la segunda parte.

### 3.4. Preguntar a la tabla

Con una tabla, las preguntas se contestan **sin bucles**:
'''), code('''print("Todas las órdenes:", tabla[:, 0].round())
print("Todas las filas de la yema:", tabla[:, 3])
print("La fila más alta de la foto:", tabla[:, 3].min())
print("Órdenes en las que la yema se ve por encima de la fila 100:", tabla[tabla[:, 3] < 100, 0].round())'''), md('''
La última es una **máscara**, como las de Py0.5a: `tabla[:, 3] < 100` contesta sí o no por cada postura, y entre corchetes elige solo las que dicen que sí. La `0` de detrás pide de ellas la columna de las órdenes.
'''), *turno('''
¿Cuántos grados se aparta el sensor de la orden, **en el peor caso** de toda la tabla? Una línea, sin bucles.
''', '''peor = ...
comprueba(peor, max([abs(float(fila[1] - fila[0])) for fila in tabla]))''', [
    '''peor = float(np.abs(tabla[:, 1] - tabla[:, 0]).max())'''],
    "De dentro hacia fuera: la columna del sensor menos la de las órdenes, `np.abs(...)`, `.max()`, y todo dentro de `float(...)`.",
    "Un grado y medio, como en P0.2. El corrector hace lo mismo con un bucle, para que compares: una línea frente a recorrerla fila a fila.", titulo="El peor error"), md('''
> **Para recordar:** una fila por experiencia, una columna por dato. Con `tabla[:, k]` preguntas a todas a la vez.
'''), md('''
## 4. Tus primeras gráficas de la mano

Una tabla de 40 números no se ve. Una gráfica, sí.

### 4.1. Lo que siente: orden y sensor
'''), code('''plt.figure(figsize=(6, 4))
plt.plot(tabla[:, 0], tabla[:, 1], color=COLOR["indice"], linewidth=2, marker="o")
plt.xlabel("orden (grados)")
plt.ylabel("sensor (grados)")
plt.title("Lo que siente el nudillo del índice")
plt.show()'''), md('''
Léela como en Py0.5a: primero los ejes, y después cuéntala con palabras. «Cuando la orden sube, el sensor sube lo mismo.» Es una **línea recta** en diagonal: el motor obedece en todo su recorrido.

### 4.2. Lo que ve: orden y fila
'''), *turno('''
Ahora la otra: en horizontal, la **orden**; en vertical, la **fila** donde la cámara ve la yema. Elige las dos columnas de la tabla.
''', '''horizontal = ...
vertical = ...

if horizontal is not ... and vertical is not ...:
    plt.figure(figsize=(6, 4))
    plt.plot(horizontal, vertical, color=COLOR["indice"], linewidth=2, marker="o")
    plt.xlabel("orden (grados)")
    plt.ylabel("fila de la foto")
    plt.gca().invert_yaxis()
    plt.title("Lo que ve la cámara del nudillo del índice")
    plt.show()
    comprueba(list(horizontal) == list(tabla[:, 0]) and list(vertical) == list(tabla[:, 3]), True)
else:
    print("✏ Todavía no: elige las dos columnas")''', {
    'horizontal = ...': 'horizontal = tabla[:, 0]', 'vertical = ...': 'vertical = tabla[:, 3]'},
    "Mira el dibujo del apartado 3.1: ¿qué número de columna tiene cada dato?",
    "`plt.gca().invert_yaxis()` da la vuelta al eje vertical. Así, arriba en la gráfica es arriba en la foto, que es donde están las filas pequeñas.", titulo="Orden y fila"), md('''
Esta **no** es una recta. Cuéntala: «al principio la yema sube despacio; en el centro, muy deprisa; hacia los 100 grados se queda casi plana, y al final baja un poco».

Compara las dos gráficas, porque aquí está medio curso:

- **Lo que siente** la mano es sencillo: una recta.
- **Lo que ve** es una curva. El mismo giro de 16 grados mueve la yema 50 filas en el centro y casi ninguna al final.

La mano obedece igual de bien en todo su recorrido, pero **se ve moverse mucho en unos sitios y casi nada en otros**. Aprender esa curva es aprender cómo es su cuerpo visto desde su ojo.

> **Para recordar:** una recta significa «siempre cambia igual»; una curva, «depende de dónde estés».
'''), md('''
## 5. Lo que ve la mano: tu buscador, sin un solo bucle

El retrato entero pide 160 fotos, y la mano tendrá que mirar miles cuando aprenda. Tu buscador de P0.3 recorría los píxeles de uno en uno. ¿Cuánto tarda? Aquí está otra vez, para la yema roja:
'''), code('''imagen = foto_de(abierta)
inicio = time.perf_counter()
print(buscador_lento(imagen))
lento = time.perf_counter() - inicio
print("Ha tardado", con_coma(lento * 1000, 0), "milésimas. Para 160 fotos:", con_coma(lento * 160, 0), "segundos")'''), md('''
Con lo que sabes de máscaras puedes hacerlo de golpe.
'''), *turno('''
Escribe el buscador rápido de la yema roja. La regla es la de siempre: rojo mayor que 100, y más del triple que el verde y que el azul. A la máscara le faltan **dos** de las tres preguntas, y también falta lo que se devuelve.
''', '''def buscar_rapido(imagen):
    rojo = imagen[:, :, 0].astype(int)
    verde = imagen[:, :, 1].astype(int)
    azul = imagen[:, :, 2].astype(int)
    es_roja = (rojo > 100)
    filas, columnas = np.nonzero(es_roja)
    if len(filas) < 5:
        return None
    return ...

comprueba(buscar_rapido(imagen), buscador_lento(imagen))
inicio = time.perf_counter()
for _ in range(20):
    buscar_rapido(imagen)
rapido = (time.perf_counter() - inicio) / 20
print("Es unas", round(lento / rapido), "veces más rápido que el lento")''', {
    '    es_roja = (rojo > 100)': '    es_roja = (rojo > 100) & (verde * 3 < rojo) & (azul * 3 < rojo)',
    '    return ...': '    return [round(float(columnas.mean())), round(float(filas.mean()))]'},
    "Con tablas se usa `&`, no `and`, y cada pregunta va entre paréntesis. Se devuelve `[columna, fila]`: la media de cada una, redondeada.",
    "El `.astype(int)` es el `int(...)` del paciente 3 de P0.4, pero para la foto entera. Con una sola pregunta, la máscara acepta también la piel de la mano, que es clara y tiene bastante rojo.", titulo="El buscador rápido"), md('''
Las dos versiones contestan lo mismo. La lenta se entiende mejor; la rápida es la que se usa. Has escrito las dos, y sabes que por dentro hacen **la misma pregunta a cada píxel**.
'''), md('''
## 6. El retrato completo

### 6.1. Una tabla de tablas

Son 16 motores, con 10 posturas cada uno y 4 datos por postura. Es decir, una tabla con **tres** direcciones, como una foto, que tiene filas, columnas y colores:
'''), code('''inicio = time.perf_counter()
retrato = np.zeros((16, 10, 4))
for motor in range(16):
    retrato[motor] = barrer(motor)
print("La mano se ha explorado en", con_coma(time.perf_counter() - inicio, 0), "segundos")
print(retrato.shape, "→", retrato.size, "números")'''), md('''
`retrato[motor]` es la tabla de un motor. `retrato[0, :, 3]` son las filas de la foto del motor 0. Y `retrato[:, :, 1]`, todos los sensores de todos los motores.

### 6.2. Lo que siente cada motor

Dieciséis gráficas en una hoja de 4 × 4. Cada fila de la hoja es un dedo. La línea gris es lo que saldría si el motor obedeciera siempre.
'''), code('''figura, cuadros = plt.subplots(4, 4, figsize=(11, 10))
for motor in range(16):
    cuadro = cuadros[motor // 4, motor % 4]
    ordenes = retrato[motor, :, 0]
    cuadro.plot(ordenes, ordenes, color="#a8b0b6", linewidth=5)
    cuadro.plot(ordenes, retrato[motor, :, 1], color=COLOR[dedo_de(motor)], linewidth=2, marker="o", markersize=4)
    cuadro.set_title(NOMBRES[motor])
figura.supxlabel("orden (grados)")
figura.supylabel("sensor (grados)")
plt.tight_layout()
plt.show()'''), md('''
`motor // 4` y `motor % 4` son los de Py0.1: en qué grupo de cuatro está el motor, y en qué puesto. Aquí dicen en qué fila y en qué columna de la hoja va su cuadro.

Donde la línea de color tapa la gris, el motor obedece. **Donde se separa, no llega.** Mira los cuadros de «lado», los de «medio» y el nudillo del pulgar.
'''), *turno('''
Haz que la mano averigüe sola **qué motores no llegan**: aquellos en los que el sensor se aparta más de 3 grados de la orden en algún momento. `errores` tiene que ser una tabla de 16 números, el peor error de cada motor.
''', '''errores = ...
no_llegan = []
if errores is not ...:
    no_llegan = [NOMBRES[motor] for motor in range(16) if errores[motor] > MARGEN]
print(no_llegan)
comprueba(len(no_llegan), 7)''', [
    '''errores = np.abs(retrato[:, :, 1] - retrato[:, :, 0]).max(axis=1)'''],
    "Es tu línea del «peor error», pero con todos los motores a la vez: `retrato[:, :, 1]` son los sensores. Para que `.max` dé uno por motor y no uno solo, dile en qué dirección buscar: `.max(axis=1)`, a lo largo de las posturas.",
    "`axis=0` iría a lo largo de los motores; `axis=1`, a lo largo de las posturas. Lo que se recorre desaparece: de una tabla de 16 × 10 quedan 16 números.", titulo="¿Quién no llega?"), md('''
**Por qué no llegan.** No están estropeados: **chocan**.

- Los de «lado» abren y cierran los dedos como un abanico. Con todos estirados, enseguida tropiezan con el vecino, y además **lo empujan**: si el índice intenta abrirse del todo hacia el corazón, mueve también el corazón y el anular. Solo llegan hasta el final el índice y el anular cuando se abren hacia fuera, donde no hay nadie.
- El nudillo del pulgar se para hacia los 84 grados, porque choca con la propia mano.
- Los de «medio» no pueden doblarse del todo hacia atrás: tropiezan con otra pieza de su propio dedo.

Nadie le ha explicado a la mano qué es un choque ni dónde están sus vecinos. Lo ha descubierto **moviéndose y comparando lo que pidió con lo que sintió**.

### 6.3. Lo que ve la cámara de cada motor

Y ahora el retrato de verdad: el camino de la yema en la foto, motor a motor.
'''), code('''def dibujar_retrato(retrato):
    fondo = aclarar(foto_de(abierta))
    figura, cuadros = plt.subplots(4, 4, figsize=(12, 9.6))
    for motor in range(16):
        cuadro = cuadros[motor // 4, motor % 4]
        columnas = retrato[motor, :, 2]
        filas = retrato[motor, :, 3]
        cuadro.imshow(fondo)
        cuadro.plot(columnas, filas, color=COLOR[dedo_de(motor)], linewidth=2, marker="o", markersize=4)
        cuadro.set_title(NOMBRES[motor])
        cuadro.axis("off")
    plt.tight_layout()

dibujar_retrato(retrato)
plt.savefig("guardado/retrato.png")
plt.show()'''), md('''
**Este es el retrato de la mano, visto por ella misma.** (`plt.savefig` guarda además la hoja como foto en la carpeta `guardado`.)

Míralo por columnas:

- Los tres **nudillos** dibujan el mismo arco, uno al lado del otro: son la misma pieza repetida tres veces. Son los que más mueven la yema.
- Los de **lado** la mueven de izquierda a derecha.
- Los de **medio** y **punta** hacen arcos cada vez más cortos: cuanto más cerca de la yema está el motor, menos dedo arrastra.
- La **base del pulgar** dibuja un arco propio. El pulgar no está hecho como los demás.

### 6.4. ⚠️ El motor invisible

Busca el cuadro «pulgar giro». El motor ha girado 140 grados, y su sensor lo confirma: en la hoja anterior obedecía perfectamente. Pero en la foto, **todos los puntos caen en el mismo sitio**.

Calculemos cuántos píxeles recorre cada yema, sumando con Pitágoras los pasos de una postura a la siguiente. `np.diff` da la diferencia entre cada número y el anterior:
'''), code('''pasos_columna = np.diff(retrato[:, :, 2], axis=1)
pasos_fila = np.diff(retrato[:, :, 3], axis=1)
recorrido = np.sqrt(pasos_columna ** 2 + pasos_fila ** 2).sum(axis=1)

plt.figure(figsize=(7, 5))
plt.barh(NOMBRES, recorrido, color=[COLOR[dedo_de(m)] for m in range(16)], height=0.7)
plt.gca().invert_yaxis()
plt.grid(axis="y", visible=False)
for motor in range(16):
    plt.text(recorrido[motor] + 4, motor, round(float(recorrido[motor])), va="center")
plt.xlabel("píxeles que recorre la yema")
plt.title("Cuánto se ve moverse cada motor")
plt.show()'''), md('''
Unos 300 píxeles los nudillos; el giro del pulgar, unos pocos. ¿Por qué? Ese motor hace girar el pulgar **sobre sí mismo**, como un destornillador. La punta gira, pero no cambia de sitio, y la cámara solo apunta **dónde** está la yema.

Si la mano solo se mirase, juraría que ese motor no hace nada. ¿Es verdad? Haz la prueba con el pulgar **doblado**:
'''), code('''for doblado in [0, 60]:
    print("Con el nudillo del pulgar a", doblado, "grados:")
    for giro in [0, 60, 120]:
        print("   giro", giro, "→ yema en", buscar_yema(foto_de([0] * 13 + [giro, doblado, 0]), "pulgar"))'''), md('''
Con el pulgar recto, la yema no se mueve. Con el pulgar doblado, **el mismo motor la lleva de una punta a otra**. Es como girar la muñeca con el índice estirado o con el índice en ángulo: en el segundo caso, la punta del dedo dibuja un círculo.

De aquí salen dos lecciones que te acompañarán todo el curso:

1. **Que no se vea no significa que no pase.** Sentir y ver se completan: aquí el sensor lo sabía y la cámara no.
2. **Lo que hace un motor depende de cómo estén los demás.** Este retrato los ha movido de uno en uno, con el resto a cero. Es verdad, pero **no es toda la verdad**. Para conocerse entera, la mano tendrá que moverlos a la vez y al azar, y es lo que hará en el tema 2.5 con 2000 posturas.

> **Para recordar:** un retrato motor a motor dice mucho, pero no cómo se combinan. Y la cámara no lo ve todo.
'''), md('''
## 7. Usar el retrato: «quiero mi yema aquí»

Hasta ahora, la mano pregunta «si hago esto, ¿dónde me veré?». Lo útil es al revés: «quiero verme **ahí**, ¿qué hago?». Con el retrato se puede contestar: se busca en la tabla **la postura que más se parece** a lo que quieres.
'''), *turno('''
La mano quiere ver la yema del índice en la fila 150, usando el nudillo, que es el motor 0. Encuentra en qué posición de la tabla está la fila más cercana a 150.
''', '''meta = 150
filas = retrato[0, :, 3]
posicion = ...
if posicion is not ...:
    orden = float(retrato[0, posicion, 0])
    visto = buscar_yema(foto_de([orden] + [0] * 15), "indice")
    print("Orden elegida:", con_coma(orden), "grados | quería la fila", meta, "y se ve en la", visto[1])
comprueba(posicion, min(range(10), key=lambda n: abs(filas[n] - meta)))''', [
    '''posicion = int(np.abs(filas - meta).argmin())'''],
    "Resta la meta a todas las filas y quita el signo. `.argmin()` dice **en qué posición** está el número más pequeño, en lugar de decir cuánto vale. Todo, dentro de `int(...)`.",
    "Es la idea de «quedarse con lo mejor» de Py0.3, en una línea. En el corrector, `lambda` es una función escrita en medio de una línea; no hace falta que la entiendas hoy.", titulo="Buscar en el retrato"), md('''
Muy cerca. La mano ha decidido **sola** qué orden dar, mirando sus recuerdos. ¿Y con otras filas?
'''), code('''for meta in [100, 180, 230, 270]:
    posicion = int(np.abs(retrato[0, :, 3] - meta).argmin())
    orden = float(retrato[0, posicion, 0])
    visto = buscar_yema(foto_de([orden] + [0] * 15), "indice")
    print("Quería la fila", meta, "→ orden", con_coma(orden), "→ se ve en la fila", visto[1], "| falla por", abs(visto[1] - meta))'''), md('''
Unas veces acierta bastante y otras falla por más de 20 filas. La razón es sencilla: la tabla solo tiene 10 posturas, y si lo que quieres cae **entre dos**, esta forma de buscar se queda con una de ellas.

En P0.1, la mano hacía otra cosa: sacaba una **regla** y con ella acertaba en cualquier sitio. Aquí solo **recuerda**. ¿Se pueden juntar las dos, recordar los puntos y además saber moverse entre ellos? Sí, y es la mejor parte de C0.5.
'''), md('''
## 8. Dónde está el aprendizaje

- **La experiencia:** 160 posturas que nadie ha elegido una a una. La mano las ha recorrido y ha apuntado lo que pasaba.
- **El modelo:** el retrato. Contesta preguntas sobre su cuerpo **sin moverse**: en el hito lo comprobarás con órdenes que nunca ha probado.
- **Lo que ha descubierto sin que se lo dijéramos:** qué motores chocan, cuáles se ven y cuáles no.

Falta la segunda mitad: que decida ella misma **qué probar**, y que el modelo sirva con los 16 motores moviéndose a la vez. Con 10 posturas por motor serían $10^{16}$ combinaciones, y ya viste en C0.4 cuántos millones de años cuesta. Ahí es donde una tabla no llega y hace falta una red neuronal.

**Dónde falla la comparación con un bebé.** Un bebé no mueve los músculos de uno en uno ni de punta a punta: sus primeros movimientos los mezclan todos, y a menudo sin querer. Lo que hemos hecho hoy se parece más a lo que hace un técnico al revisar un robot nuevo. El balbuceo de verdad llega en la etapa 2.
'''), md('''
## 9. Hito 0.5

**El retrato de los 16 motores está completo y dice la verdad, también sobre órdenes que la mano nunca ha probado.**

El hito usa lo que has escrito tú: el `retrato`, hecho con tu función `barrer`, tu lista `no_llegan` y tu `buscar_rapido`. La celda comprueba:

1. Que el retrato tiene los 16 motores enteros, sin huecos.
2. Que **predice**. Elige 32 órdenes al azar, dos por motor, ninguna sacada de la tabla. El retrato dice dónde se vería la yema; después se mueve la mano y se mira. Tiene que fallar por menos de 5 píxeles en al menos 30 de las 32.
3. Que tu buscador rápido da lo mismo que el del curso en las fotos nuevas del índice.
4. Que tu lista de motores que no llegan es correcta.

Al final dibuja el retrato y lo guarda. `leer_retrato`, que está en el taller, lee entre dos puntos de la tabla; C0.5 explica cómo.
'''), code('''fallos = 0

if retrato.shape != (16, 10, 4) or np.isnan(retrato).any() or (retrato[:, :, 3] <= 0).any():
    print("Retrato: está incompleto. Revisa tu función barrer y vuelve a ejecutar el apartado 6.1")
    fallos = fallos + 1
else:
    print("Retrato: 16 motores completos")

azar = np.random.default_rng(5)
aciertos = 0
buscador_bien = True
for motor in list(range(16)) * 2:
    orden = float(azar.uniform(MINIMOS[motor], MAXIMOS[motor]))
    previsto = leer_retrato(retrato, motor, orden)
    postura = [0] * 16
    postura[motor] = orden
    imagen = foto_de(postura)
    visto = buscar_yema(imagen, dedo_de(motor))
    error = float(np.sqrt((previsto[0] - visto[0]) ** 2 + (previsto[1] - visto[1]) ** 2))
    if error < 5:
        aciertos = aciertos + 1
    else:
        print("  ", NOMBRES[motor], "a", con_coma(orden), "grados: el retrato falla por", con_coma(error), "píxeles")
    if motor < 4 and respuesta_de(buscar_rapido, imagen) != visto:
        buscador_bien = False
print("Predicciones con órdenes nuevas:", aciertos, "de 32 a menos de 5 píxeles")
if aciertos < 30:
    fallos = fallos + 1

if buscador_bien:
    print("Tu buscador rápido coincide con el del curso")
else:
    print("Tu buscador rápido no coincide con el del curso. Revisa el apartado 5")
    fallos = fallos + 1

correctos = [NOMBRES[m] for m in range(16) if max(abs(retrato[m, :, 1] - retrato[m, :, 0])) > MARGEN]
if no_llegan == correctos and len(correctos) > 0:
    print("Motores que no llegan:", ", ".join(no_llegan))
else:
    print("La lista no_llegan no es correcta. Revisa el apartado 6.2")
    fallos = fallos + 1

if fallos == 0:
    dibujar_retrato(retrato)
    plt.savefig("guardado/retrato.png")
    plt.show()
    np.save("guardado/retrato.npy", retrato)
    print("HITO 0.5 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas nuevas de esta celda:

| Línea | Qué hace |
|---|---|
| `np.isnan(retrato).any()` | ¿Hay algún hueco (`nan`) en la tabla? |
| `for motor in list(range(16)) * 2:` | Los 16 motores, dos veces seguidas |
| `azar.uniform(MINIMOS[motor], MAXIMOS[motor])` | Una orden cualquiera dentro de lo que admite ese motor |
| `np.save("guardado/retrato.npy", retrato)` | Guarda la tabla en un archivo, tal cual. Se recupera con `np.load`. Es el `json` de las tablas |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `COLOR` | El color de cada dedo en las gráficas. Recuerdan a las pegatinas, pero algo más oscuros, y elegidos para que también se distingan si eres daltónico |
| `plt.rcParams.update({...})` | El aspecto de todas las gráficas: sin marco arriba ni a la derecha, y con una cuadrícula suave |
| `dedo_de(motor)` | De qué dedo es un motor, con `motor // 4` |
| `aclarar(imagen)` | Mezcla la foto con blanco, para que las líneas se vean encima |
| `buscador_lento(imagen)` | Tu buscador de P0.3, solo para la yema roja |
| `leer_retrato(retrato, motor, orden)` | Busca los dos puntos de la tabla que rodean esa orden y calcula lo que tocaría en medio, con `np.interp` |
| `demostracion()` | El apartado 2: 15 posturas del nudillo del índice, en vídeo y en dibujo |
| `respuesta_de(funcion, ...)` | La de P0.4: llama a tu función y, si falla, devuelve el nombre del error |
'''), md('''
## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `could not broadcast input array` | Metes en una fila de la tabla más o menos números de los que caben. Tienen que ser cuatro |
| Las gráficas salen planas, a cero | `barrer` devuelve la tabla vacía: falta tu línea, o no has vuelto a ejecutar el apartado 6.1 después de ponerla |
| `The truth value of an array... is ambiguous` | Has usado `and` con tablas. Es `&`, y cada pregunta entre paréntesis |
| `errores` es un solo número | Falta el `axis=1` dentro de `.max(...)` |
| `IndexError: too many indices` | Le pides tres posiciones a una tabla de dos direcciones, o al revés. Mira su `.shape` |
| La gráfica sale boca abajo | En una foto, las filas crecen hacia abajo: usa `plt.gca().invert_yaxis()` |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Barrido | Recorrer algo de un extremo a otro, midiendo |
| `np.linspace` | Números repartidos por igual entre dos, con los extremos incluidos |
| `nan` | El hueco de una tabla de números |
| `axis` | En qué dirección se hace la cuenta en una tabla |
| `argmin` | En qué **posición** está el número más pequeño |
| `np.diff` | La diferencia entre cada número y el anterior |
| Retrato | Aquí, la tabla que une cada orden con lo que la mano siente y ve |

**Sigue en C0.5**, el cuaderno de ciencia: qué es una función, qué dice la pendiente de una gráfica, y cómo acertar **entre** dos puntos del retrato.
''')]
