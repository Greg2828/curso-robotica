"""Py0.1, parte 2: las herramientas (bibliotecas, objetos, NumPy, azar y gráficas)."""
from .piezas import code, md, turno

DIBUJO = '''dibujo = ["........",
          "..RR....",
          "..RRR...",
          "...R..A.",
          ".....AAA",
          "........"]
paleta = {".": [40, 60, 100], "R": [250, 20, 20], "A": [250, 210, 0]}

mini = np.zeros((6, 8, 3), dtype=np.uint8)
for fila in range(6):
    for columna in range(8):
        mini[fila, columna] = paleta[dibujo[fila][columna]]'''

CELDAS = [md('''
# Parte 2. Las herramientas

Python no trae de serie nada para simular una mano, hacer cuentas rápidas con fotos o dibujar gráficas. Para eso se usan **bibliotecas**: código que otras personas han escrito y comparten. Esta parte explica cómo se usan, con ejemplos pequeños y todavía sin la mano.

## §bibliotecas. Bibliotecas: `import`

Una biblioteca se abre con `import`. Después, sus órdenes se usan con el nombre de la biblioteca, un punto y el nombre de la orden:
'''), code('''import math
print(math.sqrt(16))
print(math.pi)'''), md('''
`math` es la biblioteca de matemáticas de Python. `math.sqrt` es la raíz cuadrada: el número que, multiplicado por sí mismo, da 16. `math.pi` es el número pi.

Hay tres formas de abrir una biblioteca, y las verás todas:

| Escribes | Y después usas | Cuándo |
|---|---|---|
| `import math` | `math.sqrt(16)` | Lo normal |
| `import numpy as np` | `np.array(...)` | Para acortar un nombre largo: `as` significa «como» |
| `from math import sqrt` | `sqrt(16)` | Para sacar una sola orden y usarla sin apellido |

`np` y `plt` son nombres cortos que usa todo el mundo. Los encontrarás en cualquier ejemplo de internet.

### Pedir ayuda

Nadie se sabe las bibliotecas de memoria. `help(orden)` enseña su explicación, en inglés. En VS Code basta con dejar el ratón quieto encima del nombre.
'''), code('''help(abs)'''), md('''
Se lee así: `abs(x, /)` es cómo se llama (la barra `/` puedes ignorarla), y debajo dice qué devuelve: «el valor absoluto de lo que le des».

### Las seis bibliotecas de P0.1

| Biblioteca | Para qué | ¿Viene con Python? |
|---|---|---|
| `os` | Hablar con el sistema operativo. P0.1 solo la usa para un ajuste | Sí |
| `time` | Medir el tiempo. La usa C0.1 para cronometrar | Sí |
| `mujoco` | El simulador: la física de la mano, sus motores, sus sensores y la cámara | No |
| `mediapy` | Enseñar fotos y vídeos en el cuaderno | No |
| `numpy` | Cuentas con tablas enormes de números, como las fotos | No, pero Colab la trae |
| `matplotlib` | Dibujar gráficas y fotos con letreros | No, pero Colab la trae |

### Instalar con `pip`

Las que no vienen hay que **instalarlas** antes, con `pip`, el instalador de bibliotecas de Python. En un cuaderno, una línea que empieza por `!` no es Python: es una orden para la **terminal** del ordenador, que el cuaderno le pasa. Por eso el taller empieza así:

```python
!pip install -q --disable-pip-version-check mujoco==4.2.0 mediapy==1.2.7
```

`==4.2.0` fija la versión exacta, para que el cuaderno dé el mismo resultado a todo el mundo, también dentro de un año. Lo verás con detalle en el apartado §bloque_a.

> **Para recordar:** `import` abre una biblioteca y el punto usa lo que lleva dentro. Si no sabes qué hace una orden, `help`.
'''), *turno('''
Abre la biblioteca `math` con el nombre corto `m` y guarda en `raiz` la raíz cuadrada de 2, redondeada a 3 decimales.
''', '''...
raiz = ...
comprueba(raiz, 1.414)''', ['''import math as m''', '''raiz = round(m.sqrt(2), 3)'''],
    "La primera línea es un `import … as …`. En la segunda, `m.sqrt(2)` va dentro de un `round`.",
    "Compruébalo al revés: 1,414 × 1,414 da 1,999396, casi 2."), md('''
## §objetos. Objetos: el punto

En Python, casi todo es un **objeto**: un dato que lleva dentro otros datos y sus propias órdenes. Ya has usado muchos sin saberlo. Un texto es un objeto: `"Índice".lower()` llama a la orden `lower` que lleva dentro. Una lista también: `fotos.append(x)`.

**El punto `.` significa «de dentro de»**. Detrás puede haber dos cosas:

| Tipo | Qué es | Cómo se reconoce | Ejemplo de P0.1 |
|---|---|---|---|
| Atributo | Un **dato** guardado dentro | Sin paréntesis | `camara.distance = 0.42`, `modelo.nu` |
| Método | Una **orden** que el objeto sabe hacer | Con paréntesis | `fotografo.render()`, `imagen.copy()` |

### Un objeto de juguete

La forma más sencilla de imaginarlo es una **ficha con casillas**. `SimpleNamespace` fabrica una ficha con las casillas que le digas, ya rellenas:
'''), code('''from types import SimpleNamespace

camara = SimpleNamespace(distancia=0.42, acimut=160)
print("Distancia:", camara.distancia)
camara.distancia = 0.30
print("Distancia:", camara.distancia)
print(camara)'''), md('''
```text
        camara
   ┌───────────────────┐
   │ distancia │  0.30 │   ← camara.distancia
   │ acimut    │   160 │   ← camara.acimut
   └───────────────────┘
```

`camara.distancia` se lee «la distancia **de** la cámara». Se consulta y se cambia como cualquier caja. En el apartado §bloque_d harás esto mismo con la cámara de verdad de MuJoCo.

### Objetos dentro de objetos: leer cadenas de puntos

Una casilla puede guardar otro objeto, y ese, otro. Los puntos se leen **de izquierda a derecha**, entrando un nivel cada vez:
'''), code('''yema = SimpleNamespace(color="gris", ancho=12)
dedo = SimpleNamespace(nombre="índice", yema=yema)
mano = SimpleNamespace(motores=16, dedo=dedo)

print(mano.dedo.yema.color)
mano.dedo.yema.color = "rojo"
print(mano.dedo.yema.color)'''), md('''
«Del objeto `mano`, el `dedo`; de él, la `yema`; de ella, el `color`». Esto es lo que hace el taller con la yema del índice, con una consulta por nombre en medio:

```python
modelo.geom("if_tip").rgba = [1.0, 0.05, 0.05, 1]
```

1. `modelo`: el objeto con la mano entera.
2. `.geom("if_tip")`: de dentro del modelo, la **pieza** que se llama `if_tip`, la yema del índice. Lleva paréntesis porque es una orden: buscar por nombre.
3. `.rgba`: de dentro de esa pieza, su **color**.
4. `= [...]`: guarda ahí este color nuevo, rojo.

En palabras: «pinta de rojo la yema del índice».

**Un truco:** en VS Code, escribe el nombre de un objeto y un punto, y espera un momento. Sale la lista de todo lo que lleva dentro.

> **Para recordar:** el punto es «de dentro de». Sin paréntesis, un dato; con paréntesis, una orden. Las cadenas se leen de izquierda a derecha.
'''), *turno('''
Sin crear nada nuevo, cambia el nombre del dedo de esta mano a `"pulgar"`, entrando desde `mano` con puntos.
''', '''mano = SimpleNamespace(motores=16, dedo=SimpleNamespace(nombre="índice"))
...
comprueba(mano.dedo.nombre, "pulgar")''', ['''mano.dedo.nombre = "pulgar"'''],
    "«De la mano, el dedo; del dedo, el nombre».",
    "Es la misma forma que `modelo.geom(...).rgba = ...`."), md('''
## §numpy. NumPy: cuentas con muchos números a la vez

**NumPy** es la biblioteca de tablas de números. Una postura es una fila de 16 números; una foto de la mano, una tabla de 518 400. NumPy hace una cuenta con **todos a la vez**, sin escribir un bucle.

### Una lista no es una tabla

**Adivina antes de ejecutar:** ¿qué dará `* 2` en cada caso?
'''), code('''import numpy as np

lista = [10, 20, 30]
tabla = np.array([10, 20, 30])
print(lista * 2)
print(tabla * 2)
print(tabla + 1)'''), md('''
Con una lista, `* 2` la repite. Con una tabla de NumPy, **multiplica cada número**. `np.array(...)` convierte una lista en una tabla; en inglés se llama *array*. Fíjate también en cómo se escriben: la lista lleva comas y la tabla, no.

### Dos tablas: posición con posición

Si operas dos tablas del mismo tamaño, se empareja cada número con el que ocupa **su mismo sitio**:

```text
   sensor        [ 59.1   0.2  39.7  19.9 ]
 - orden         [ 60     0    40    20   ]
                    │     │     │     │
   resta         [ -0.9   0.2  -0.3  -0.1 ]
```
'''), code('''orden = np.array([60, 0, 40, 20])
sensor = np.array([59.1, 0.2, 39.7, 19.9])
diferencias = np.abs(sensor - orden)
print(diferencias.round(1))
print("La peor:", round(diferencias.max(), 1), "| la media:", round(diferencias.mean(), 3))'''), md('''
Es la cuenta que en el apartado §enlinea hacías con `[abs(sensor[i] - orden[i]) for i in range(4)]`. `np.abs` es el `abs` de las tablas, y una tabla trae sus propias órdenes: `.max()`, `.min()`, `.sum()`, `.mean()` (la media) y `.round(1)`.

### Tablas con filas y columnas
'''), code('''posturas = np.array([[90, 0, 80, 50],
                     [0, 0, 0, 0],
                     [0, -15, 0, 0]])
print(posturas.shape)
print(posturas[0, 2])
print(posturas[:, 0])'''), md('''
- `.shape` es un atributo, así que va sin paréntesis. Dice el tamaño: `(3, 4)`, 3 filas y 4 columnas.
- `posturas[0, 2]`: fila 0, columna 2. En NumPy las posiciones van **en el mismo corchete**, separadas por comas. **Primero la fila, después la columna.**
- `posturas[:, 0]`: un `:` solo significa «todo». Es decir, todas las filas, columna 0: el nudillo de cada postura.

### Los números de NumPy tienen apellido
'''), code('''media = diferencias.mean()
print(media)
print([media])
print([float(media)])'''), md('''
Al sacar un número de una tabla, sigue siendo un número «de NumPy». Suelto se escribe normal, pero dentro de una lista sale como `np.float64(…)`. No es un error, solo estorba. `float(...)` e `int(...)` lo convierten en un número normal de Python. Por eso verás tantos `float(...)` en el taller.

### Grados y radianes

Las personas medimos los ángulos en grados; MuJoCo, en **radianes**. Es otra unidad para lo mismo, como los kilómetros y las millas: una vuelta entera son 360 grados o unos 6,28 radianes. NumPy convierte en los dos sentidos, y también tablas enteras:
'''), code('''print(np.radians(60))
print(np.degrees(1.0471975511965976))
print(np.radians(np.array([0, 90, 180, 360])).round(2))'''), md('''
(Otra vez una cola de cifras: 59,99999999999999 es 60, con la rareza de los decimales del apartado §numeros.)

`ordenar`, en el taller, pasa tu orden de grados a radianes antes de dársela a MuJoCo. `angulo_real` hace lo contrario con el sensor antes de dártelo.

> **Para recordar:** con tablas de NumPy, las cuentas se hacen número a número y sin bucles. `tabla[fila, columna]`, y `:` significa «todo».
'''), *turno('''
Resta las dos tablas y calcula, en una sola línea y sin bucles, la media de las diferencias sin signo, redondeada a 2 decimales.
''', '''orden = np.array([30, 60, 90])
sensor = np.array([28.6, 59.1, 89.8])
media = ...
comprueba(media, 0.83)''', ['''media = round(float(np.abs(sensor - orden).mean()), 2)'''],
    "De dentro hacia fuera: resta, `np.abs(...)`, detrás `.mean()`, y todo eso dentro de `round(..., 2)`. Si el corrector dice que sale una lista, falta el `.mean()`.",
    "Las diferencias son 1.4, 0.9 y 0.2; suman 2.5, y entre 3 da 0.83. En el tema 0.2, la mano compara dos fotos enteras con esta misma cuenta."), *turno('''
De la tabla `posturas`, saca la columna 2, la de los motores medios, y suma sus números.
''', '''posturas = np.array([[90, 0, 80, 50],
                     [0, 0, 0, 0],
                     [0, -15, 0, 0]])
suma = ...
comprueba(suma, 80)''', ['''suma = posturas[:, 2].sum()'''],
    "«Todas las filas, columna 2», y detrás `.sum()`. Si el corrector dice que sale una lista, falta el `.sum()`.",
    "La columna es `[80, 0, 0]`. Si te sale −15, has pedido `posturas[2, :]`, que es la **fila** 2: primero van las filas y después las columnas."), md('''
## §foto. Una foto es una tabla de números

Una foto de la cámara de la mano tiene 360 filas, 480 columnas y, en cada casilla, **tres números**: cuánto rojo, cuánto verde y cuánto azul tiene ese punto, de 0 a 255. Cada punto se llama **píxel**.

Vamos a fabricar una foto diminuta con el dibujo de letras del apartado §anidados: a cada letra le damos un color con un diccionario.
'''), code("import numpy as np\n\n" + DIBUJO + '''

print(mini.shape)
print(mini.dtype)'''), md('''
| Trozo | Qué hace |
|---|---|
| `paleta = {...}` | Traduce cada letra a su color: rojo, verde y azul |
| `np.zeros((6, 8, 3), dtype=np.uint8)` | Una tabla llena de ceros, de 6 filas, 8 columnas y 3 colores: una foto toda negra |
| Los dos bucles | Recorren los 48 puntos |
| `mini[fila, columna] = paleta[...]` | Escribe en ese píxel sus tres números de golpe |
| `mini.shape` | `(6, 8, 3)`. Las fotos de la mano dan `(360, 480, 3)` |
| `mini.dtype` | El tipo de los números: `uint8`, enteros de 0 a 255. Es el de todas las fotos |

Para verla se usa `plt.imshow`, que dibuja una tabla como imagen. Antes, `plt.figure(figsize=(4, 3))` prepara una hoja de 4 × 3 pulgadas, y al final `plt.show()` la enseña. Lo verás con calma en el apartado §graficas.
'''), code('''import matplotlib.pyplot as plt

plt.figure(figsize=(4, 3))
plt.imshow(mini)
plt.show()'''), md('''
Ahí están las dos manchas. Los números de los bordes son las posiciones: las columnas, abajo; las filas, a la izquierda, contando desde arriba.

### Pedir un píxel
'''), code('''print("Fila 1, columna 2:", mini[1, 2])
print("Fila 3, columna 6:", mini[3, 6])
print("Cuánto rojo tiene:", mini[1, 2, 0])'''), md('''
`mini[1, 2]` da los tres números de un píxel; `mini[1, 2, 0]`, solo el primero, el rojo.

**La trampa del orden.** Al hablar de un punto de la foto, el curso dice «columna y fila», como en un mapa: primero de izquierda a derecha y después de arriba abajo. Por eso `buscar_yema` devuelve `[columna, fila]`. Pero al pedir el píxel a NumPy va al revés: `imagen[fila, columna]`. De ahí que veas parejas de líneas como `c, f = punto` y después `imagen[f, c]`.

### Los tres colores por separado

Una foto son en realidad tres tablas, una encima de otra. Con `:` se saca una entera: «todas las filas, todas las columnas, el color 0»:
'''), code('''print(mini[:, :, 0])'''), md('''
Es la cantidad de rojo de cada píxel. Hay números altos, 250, en las **dos** manchas: el amarillo se hace con rojo y verde. Tenlo presente: para encontrar el rojo no bastará con mirar si hay mucho rojo.

### Recortar un trozo

Las rebanadas funcionan igual que en las listas, una por dirección. Las filas 1, 2 y 3, y las columnas 2, 3 y 4, son la mancha roja:
'''), code('''trozo = mini[1:4, 2:5]
print(trozo.shape)
plt.figure(figsize=(2, 2))
plt.imshow(trozo)
plt.show()'''), md('''
### Copiar y pintar

Si guardas un color en una rebanada, se pintan **todos** sus píxeles a la vez. `255` en los tres colores es blanco. Así dibuja `marcar` sus cruces: dos rebanadas finas, una horizontal y otra vertical.
'''), code('''copia = mini.copy()
copia[2, :] = 255
copia[:, 3] = 255
plt.figure(figsize=(4, 3))
plt.imshow(copia)
plt.show()
print("La original sigue igual:", mini[2, 0])'''), md('''
### ⚠️ Dos trampas de las rebanadas

**Primera: una rebanada de una tabla no es una copia.** Es una ventana a la misma foto; si pintas en ella, pintas la original. Es la trampa de las dos etiquetas del apartado §listas. (Con las listas no pasa: `lista[0:2]` es una lista nueva.)
'''), code('''prueba = mini.copy()
ventana = prueba[0:2, 0:2]
ventana[:] = 255
print("La foto de la que salió ha cambiado:", prueba[0, 0])'''), md('''
Por eso `marcar`, en el taller, pone `.copy()` antes de pintar.

**Segunda: los números negativos cuentan desde el final.** Si la yema está pegada al borde de arriba, `fila - 2` puede salir negativo, y la rebanada se queda vacía sin avisar:
'''), code('''fila = 0
print("Sin cuidado:   ", mini[fila - 2:fila + 3].shape)
print("Con max(…, 0): ", mini[max(fila - 2, 0):fila + 3].shape)'''), md('''
La primera empieza en la fila −2, que es la penúltima, la 4, y tendría que acabar antes de la 3: cero filas. `max(..., 0)` lo arregla, porque nunca baja de 0. Lo verás en `marcar`.

### Agrandar: `np.repeat`

`np.repeat(tabla, n, axis=0)` repite cada fila `n` veces; con `axis=1`, cada columna. Haciendo las dos cosas, cada píxel se convierte en un cuadrado. Es la lupa de P0.1. (`axis` significa «eje»: el 0 va de arriba abajo y el 1, de izquierda a derecha.)
'''), code('''grande = np.repeat(np.repeat(mini, 20, axis=0), 20, axis=1)
print("Antes:", mini.shape, "| después:", grande.shape)'''), md('''
> **Para recordar:** una foto es una tabla de filas × columnas × 3 colores. `imagen[fila, columna]`, pero los puntos se dicen `[columna, fila]`. Antes de pintar, `.copy()`.
'''), *turno('''
Pinta de blanco, en la copia, un cuadrado de 2 × 2 píxeles en la esquina de **abajo a la derecha**. La foto tiene 6 filas y 8 columnas.
''', '''copia = mini.copy()
...
comprueba(int((copia == 255).all(axis=2).sum()), 4)
comprueba(copia[5, 7].tolist(), [255, 255, 255])''', ['''copia[4:6, 6:8] = 255'''],
    "Las dos últimas filas son la 4 y la 5; las dos últimas columnas, la 6 y la 7. ¿Hasta qué número llega cada rebanada?",
    "También vale `copia[-2:, -2:] = 255`: «desde la penúltima hasta el final». La primera comprobación cuenta cuántos píxeles tienen sus tres números a 255."), md('''
## §mascaras. Máscaras: preguntar a toda la foto a la vez

Este apartado es el corazón de la visión de P0.1. El objetivo: encontrar la mancha roja **sin escribir ni un bucle**.
'''), code("import numpy as np\n\n" + DIBUJO + '''

rojo = mini[:, :, 0].astype(int)
verde = mini[:, :, 1].astype(int)
azul = mini[:, :, 2].astype(int)
print(rojo > 100)'''), md('''
Una pregunta a una tabla se contesta **para cada número**. El resultado es una tabla de `True` y `False` que se llama **máscara**. Se lee mejor con unos y ceros, y para eso sirve `.astype(int)`, que cambia el tipo de una tabla entera:
'''), code('''print((rojo > 100).astype(int))'''), md('''
Hay unos en las dos manchas, la roja y la amarilla. Falta afinar la pregunta. El rojo de la yema no solo tiene mucho rojo: tiene **mucho más rojo que verde y que azul**.

### Juntar máscaras con `&`

`&` es el «y» de las máscaras: deja un 1 solo donde **las dos** tienen un 1.
'''), code('''es_rojo = (rojo > 100) & (verde * 3 < rojo) & (azul * 3 < rojo)
print(es_rojo.astype(int))
print("Píxeles rojos:", es_rojo.sum())'''), md('''
Solo queda la mancha roja, con sus 6 píxeles. Es **exactamente** la regla que usa `es_del_color` para el índice. En palabras: «bastante rojo, y más de tres veces el verde, y más de tres veces el azul». El amarillo no pasa, porque tiene mucho verde.

`.sum()` cuenta los unos, porque cada `True` vale 1.

### Dónde están: `np.nonzero`

`np.nonzero(mascara)` da las posiciones de los unos en dos tablas: en una, las filas; en la otra, las columnas. Con la media de cada una tienes el centro de la mancha.
'''), code('''filas, columnas = np.nonzero(es_rojo)
print("filas:   ", filas)
print("columnas:", columnas)
print("Centro: fila", round(float(filas.mean()), 2), "y columna", round(float(columnas.mean()), 2))'''), md('''
Los píxeles se leen en vertical: el primero está en la fila 1, columna 2; el segundo, en la fila 1, columna 3. Y el centro, 1,83 y 2,83, es **el mismo** que calculaste con dos bucles y nueve líneas en el apartado §anidados. Esto es todo lo que hace `buscar_yema`.

### ⚠️ La trampa del cuentakilómetros

¿Por qué ese `.astype(int)` al separar los colores? Mira lo que pasa sin él:
'''), code('''sin_convertir = np.array([210], dtype=np.uint8)
print(sin_convertir * 3)'''), md('''
¡210 × 3 da 118! Un `uint8` solo llega hasta 255. Al pasarse, vuelve a empezar desde 0, como el cuentakilómetros de un coche viejo: 630 − 256 − 256 = 118. Y no avisa. En la foto, la consecuencia es esta:
'''), code('''r = mini[:, :, 0]
v = mini[:, :, 1]
a = mini[:, :, 2]
mal = (r > 100) & (v * 3 < r) & (a * 3 < r)
print(mal.astype(int))
print("Píxeles «rojos»:", mal.sum())'''), md('''
Los amarillos se han colado: con 118 de verde en vez de 630, a la regla le parecen rojos. `.astype(int)` pasa la tabla a enteros normales, que no tienen ese límite. Es un fallo de los que no avisan, y muy frecuente al trabajar con fotos.

### ⚠️ Con tablas, `&` y no `and`
'''), code('''(rojo > 100) and (verde * 3 < rojo)''', falla=True), md('''
«¿Es verdadera una tabla con muchos elementos? Es ambiguo». `and` espera **una** respuesta, y una máscara tiene 48. Con tablas se usa `&` para «y», `|` para «o» y `~` para «no». Y cada comparación va **entre paréntesis**: sin ellos, Python hace las cuentas en otro orden y sale el mismo error.

### Elegir con una máscara

Si pones una máscara entre corchetes, eliges solo los píxeles que tienen un 1. Sirve para pintarlos o para hacer cuentas con ellos:
'''), code('''pintada = mini.copy()
pintada[es_rojo] = [255, 255, 255]
print("Píxeles elegidos:", mini[es_rojo].shape)
print("Antes:", mini[1, 2], "| después:", pintada[1, 2])'''), md('''
> **Para recordar:** `tabla > 100` pregunta a todos a la vez y da una máscara. Se juntan con `&` y paréntesis. `.sum()` cuenta, `np.nonzero` localiza y `.mean()` centra. Antes de hacer cuentas con una foto, `.astype(int)`.
'''), *turno('''
Escribe la función `centro_amarillo(imagen)`, que devuelva `[columna, fila]` del centro de la mancha amarilla. La regla del amarillo está puesta; faltan las dos líneas del final: una encuentra las posiciones con `np.nonzero` y la otra devuelve las dos medias, **sin redondear**.
''', '''def centro_amarillo(imagen):
    rojo = imagen[:, :, 0].astype(int)
    verde = imagen[:, :, 1].astype(int)
    azul = imagen[:, :, 2].astype(int)
    es_amarillo = (rojo > 100) & (verde * 3 > rojo * 2) & (azul * 3 < rojo)
    ...

comprueba(centro_amarillo(mini), [6.0, 3.75])''', ['''    filas, columnas = np.nonzero(es_amarillo)
    return [float(columnas.mean()), float(filas.mean())]'''],
    "Primera línea: `np.nonzero` de la máscara, repartido en dos cajas. Segunda: un `return` con una lista. Ojo al orden: primero la columna.",
    "La regla `verde * 3 > rojo * 2` dice que el verde es más de dos tercios del rojo, que es lo que distingue el amarillo."), md('''
## §azar. Azar que se repite, y medir el tiempo

### Números al azar

Una mano que aprende necesita probar cosas distintas, y para eso hace falta el azar. NumPy trae un generador, una especie de máquina de dados:
'''), code('''import numpy as np

azar = np.random.default_rng(0)
print([round(float(azar.uniform(0, 90)), 1) for _ in range(5)])
print([round(float(azar.uniform(0, 90)), 1) for _ in range(5)])

azar = np.random.default_rng(0)
print([round(float(azar.uniform(0, 90)), 1) for _ in range(5)])'''), md('''
- `np.random.default_rng(0)` crea la máquina. El número que le das, aquí un 0, se llama **semilla**.
- `azar.uniform(0, 90)` saca un decimal entre 0 y 90; todos tienen las mismas posibilidades.

Las dos primeras listas son distintas, como debe ser. Pero al crear otra máquina **con la misma semilla**, la tercera repite la primera. Parece una trampa y es una gran ventaja: el experimento se puede **repetir exactamente igual**, y así se sabe si un cambio ha mejorado algo o ha sido suerte.

### Cuánto se parecen dos fotos

Se restan píxel a píxel, se quita el signo y se hace la media. Cuanto más pequeño el número, más se parecen:
'''), code('''una = np.zeros((360, 480, 3), dtype=np.uint8)
otra = una.copy()
otra[100:140, 200:260] = 255
diferencia = np.abs(una.astype(int) - otra.astype(int)).mean()
print("¿Son idénticas?", np.array_equal(una, otra))
print("Diferencia media:", round(float(diferencia), 2))
print("Consigo misma:", float(np.abs(una.astype(int) - una.astype(int)).mean()))'''), md('''
Con esta línea, la mano reconocerá en el tema 0.2 qué postura tiene, comparando lo que ve con sus recuerdos. `np.array_equal` pregunta si dos tablas son iguales del todo; C0.1 la usa para comprobar que la simulación se puede repetir.

### Medir cuánto tarda algo

`time.perf_counter()` es un cronómetro. Se mira antes, se mira después y se restan las dos lecturas. Vamos a contar píxeles con mucho rojo en una foto del tamaño de las de la mano, de las dos maneras. La foto es inventada: `azar.integers(0, 256, (360, 480, 3), …)` saca de golpe una tabla entera de enteros al azar, de 0 a 255 (el 256 no entra).
'''), code('''import time

foto_al_azar = azar.integers(0, 256, (360, 480, 3), dtype=np.uint8)

inicio = time.perf_counter()
cuantos = 0
for fila in range(360):
    for columna in range(480):
        if foto_al_azar[fila, columna, 0] > 200:
            cuantos = cuantos + 1
con_bucles = time.perf_counter() - inicio

inicio = time.perf_counter()
cuantos_numpy = (foto_al_azar[:, :, 0] > 200).sum()
con_numpy = time.perf_counter() - inicio

print("Los dos cuentan lo mismo:", cuantos, "y", cuantos_numpy)
print("Con bucles:", round(con_bucles * 1000, 1), "milésimas de segundo")
print("Con NumPy: ", round(con_numpy * 1000, 1), "milésimas de segundo")
print("NumPy es unas", round(con_bucles / con_numpy), "veces más rápido")'''), md('''
El resultado es el mismo y el tiempo, muy distinto. Los números cambian un poco cada vez que ejecutas, porque el ordenador hace otras cosas a la vez. Python da 172 800 vueltas una a una; NumPy tiene ese bucle escrito por dentro en un lenguaje mucho más rápido.

Un robot tiene que mirar muchas veces por segundo. Por eso los bucles sirven para **entender** y NumPy, para **trabajar**.

> **Para recordar:** misma semilla, mismos números: así se repite un experimento. Para medir el tiempo, cronómetro antes y después, y restar.
'''), *turno('''
Saca 10 ángulos al azar entre 0 y 90 y quédate con el que más se acerque a 45. La lista y el `for` ya están; escribe lo que va dentro, con el patrón de «quedarse con lo mejor». (Mientras no lo hagas, el corrector dirá que sale `None`: es lo que guarda `mejor` al empezar.)
''', '''azar = np.random.default_rng(3)
angulos = [round(float(azar.uniform(0, 90)), 1) for _ in range(10)]
mejor = None
menor_distancia = 1000
for angulo in angulos:
    ...
comprueba(mejor, 43.1)''', ['''    distancia = abs(angulo - 45)
    if distancia < menor_distancia:
        mejor = angulo
        menor_distancia = distancia'''],
    "La distancia a 45 es `abs(angulo - 45)`. Compárala con la menor vista hasta ahora.",
    "Esto ya es aprender a base de probar: en la parte 4 la mano lo hará con su cámara."), md('''
## §graficas. Dibujar gráficas: matplotlib

`matplotlib` dibuja gráficas. Su parte `pyplot`, abierta como `plt`, funciona como una hoja en la que vas añadiendo cosas antes de enseñarla:
'''), code('''import matplotlib.pyplot as plt
import numpy as np

tiempos = [0, 0.1, 0.2, 0.3, 0.4, 0.5]
angulos = [0, 35, 62, 66, 60, 59]

plt.figure(figsize=(6, 3))
plt.plot(tiempos, angulos, color="tab:blue", marker="o", label="sensor")
plt.axhline(60, color="gray", linestyle="--", label="orden")
plt.xlabel("tiempo (segundos)")
plt.ylabel("ángulo (grados)")
plt.title("Una gráfica de ejemplo, con números inventados")
plt.legend()
plt.show()'''), md('''
Cada punto es una pareja: el primer tiempo con el primer ángulo, el segundo con el segundo… Por eso las dos listas tienen que ser igual de largas. Quita `plt.axhline` y vuelve a ejecutar: verás qué dibujaba. Es la mejor manera de saber qué hace cada línea.

| Orden | Qué hace |
|---|---|
| `plt.figure(figsize=(6, 3))` | Una hoja nueva de 6 × 3 pulgadas |
| `plt.plot(x, y)` | Una línea que une los puntos: `x` en horizontal, `y` en vertical |
| `marker="o"`, `color=...`, `linestyle="--"` | Un punto en cada dato, el color y la línea discontinua |
| `plt.axhline(60)` | Una línea horizontal a la altura 60 |
| `plt.xlabel`, `plt.ylabel`, `plt.title` | Los rótulos de los ejes y el título |
| `label=...` y `plt.legend()` | El nombre de cada línea y el cuadrito que los enseña |
| `plt.imshow(imagen)` | Dibuja una foto |
| `plt.axis("off")` | Quita los números de alrededor de una foto |
| `plt.annotate(texto, xy=..., xytext=..., arrowprops=...)` | Un letrero en `xytext`. Con `arrowprops`, además, una flecha que apunta a `xy` |
| `plt.show()` | Enseña la hoja |

### Leer una gráfica

Antes de mirar la línea, mira **los ejes**: qué se mide, en qué unidad y entre qué valores. Después sigue la línea de izquierda a derecha y cuéntalo con palabras: «el dedo sube deprisa, a las dos décimas ya se ha pasado de los 60, a las tres llega a 66 y luego vuelve». Si no puedes contarlo, todavía no la has leído.

### Dos gráficas en la misma hoja

`plt.subplots(2, 1)` da una hoja con 2 filas y 1 columna de cuadros. Devuelve dos cosas: la hoja, y los cuadros. Se recogen repartiendo (apartado §repartir), esta vez en dos niveles: `figura` se queda la hoja, y los paréntesis de `(arriba, abajo)` reparten a su vez los dos cuadros:
'''), code('''filas = [284, 195, 110, 98, 114, 117]

figura, (arriba, abajo) = plt.subplots(2, 1, figsize=(6, 5), sharex=True)
arriba.plot(tiempos, angulos, color="tab:blue")
arriba.set_ylabel("sensor (grados)")
abajo.plot(tiempos, filas, color="tab:red")
abajo.set_ylabel("fila de la yema")
abajo.set_xlabel("tiempo (segundos)")
plt.tight_layout()
plt.show()'''), md('''
Con cuadros, las órdenes van detrás de cada uno, `arriba.plot(...)`, y algunas cambian de nombre: `set_ylabel` en lugar de `plt.ylabel`. `sharex=True` hace que compartan el eje del tiempo, y `plt.tight_layout()` separa los cuadros para que no se pisen los rótulos.

Las dos líneas van al revés, y no es un error. Las filas de una foto se cuentan **desde arriba**: cuando la yema sube en la imagen, su fila baja. (Los números son inventados; los de verdad los dibujarás en el apartado §bloque_g.)

### Letreros con flecha

`presentar_mano`, en P0.1, los usa para señalar cada dedo:
'''), code('''mancha = np.zeros((6, 8, 3), dtype=np.uint8)
mancha[1:4, 2:5] = [250, 20, 20]

plt.figure(figsize=(4, 3))
plt.imshow(mancha)
plt.axis("off")
plt.annotate("aquí", xy=(3, 2), xytext=(5.5, 4.5), color="white", fontsize=14,
             arrowprops=dict(color="white", arrowstyle="->"))
plt.show()'''), md('''
`xy` es adónde apunta la flecha y `xytext`, dónde va el letrero. Los dos se dan como **(columna, fila)**. `arrowprops` es un diccionario que dice cómo es la flecha; sin él sale el letrero solo. Está escrito con `dict(a=1)`, que es otra forma de escribir `{"a": 1}`.

### Un adelanto del tema 3.11: la curva de aprendizaje

¿Recuerdas cómo aprendía la mano en el apartado §aprender? Aquí está el mismo programa, metido en una función, y ejecutado con tres tamaños de paso. Se dibuja el error de cada vuelta:
'''), code('''def aprender(paso):
    k = 0.0
    errores = []
    for vuelta in range(15):
        error_total = 0
        for filas, grados in [(10, 3.4), (20, 6.8), (40, 13.6)]:
            error = k * filas - grados
            k = k - paso * error * filas
            error_total = error_total + abs(error)
        errores.append(error_total)
    return errores

plt.figure(figsize=(6, 3.5))
for paso, nombre in [(0.0002, "0,0002: aprende"), (0.00002, "0,00002: muy lento"), (0.004, "0,004: se descontrola")]:
    plt.plot(aprender(paso), marker="o", label=nombre)
plt.ylim(0, 60)
plt.xlabel("vuelta")
plt.ylabel("error total (grados)")
plt.title("Tres curvas de aprendizaje")
plt.legend()
plt.show()'''), md('''
Con una sola lista, `plt.plot` usa como posición horizontal el número de cada dato: 0, 1, 2… Y `plt.ylim(0, 60)` corta el dibujo a esa altura; si no, la línea descontrolada subiría tanto que las otras dos parecerían planas.

Una gráfica así, el error frente a las vueltas, se llama **curva de aprendizaje**, y la mirarás en todos los entrenamientos del curso. Las tres son un diagnóstico:

- **Baja y se aplana cerca de cero:** aprende.
- **Baja tan despacio que no llega:** el paso es demasiado pequeño.
- **Sube y se dispara:** el paso es demasiado grande.

En el tema 3.11, el hito consiste en averiguar qué le pasa a cinco entrenamientos **mirando solo sus curvas**. Ya tienes la idea.

> **Para recordar:** primero los ejes, después la línea, y cuéntalo con palabras. En una foto, subir es bajar de fila.
'''), *turno('''
Dibujas `plt.plot([5, 9, 2, 7])`, con una sola lista. ¿Qué posición horizontal tiene el punto más alto?
''', '''posicion = ...
comprueba(posicion, 1)''', ['''posicion = 1'''],
    "Los datos se numeran desde 0.",
    "El más alto es el 9, que está en la posición 1. Con Python: `[5, 9, 2, 7].index(max([5, 9, 2, 7]))`."), md('''
**Fin de la parte 2.** Con esto ya conoces todas las piezas de Python que hay en P0.1. Lo que queda es MuJoCo, y se aprende mejor usándolo.
''')]
