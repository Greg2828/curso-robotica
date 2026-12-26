"""Genera los cuadernos P0.3 y C0.3. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-0/0.3/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-0/0.3/generar_cuadernos.py --entregar P0.3      solo uno
    python etapa-0/0.3/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "herramientas"))
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, con_huecos, md, recuerda, terminar, turno  # noqa: E402

P_EXTRA = '''
# --- H. Las órdenes que vas a usar ---
NOMBRES_BONITOS = {"indice": "índice", "corazon": "corazón", "anular": "anular", "pulgar": "pulgar"}
abierta = [0] * 16
puno = [90, 0, 80, 50] * 3 + [10, 80, 40, 40]
rodaje = []

def foto_de(postura):
    mujoco.mj_resetData(modelo, datos)
    mandar(postura)
    mujoco.mj_step(modelo, datos, nstep=1000)
    return foto()

def empezar_rodaje():
    rodaje.clear()
    mujoco.mj_resetData(modelo, datos)
    rodaje.extend(dejar_pasar(0.4))

def ir_a(postura, segundos):
    problema = revisar(postura)
    if problema:
        print(problema)
        print("Esa postura se ha saltado.")
        return
    mandar(postura)
    rodaje.extend(dejar_pasar(segundos))

def ver_rodaje():
    mediapy.show_video(rodaje, fps=25)
    print("El rodaje tiene", len(rodaje), "fotos:", con_coma(len(rodaje) / 25), "segundos")

def ver_rodaje_con_cruces():
    marcadas = []
    for imagen in rodaje:
        marcadas.append(marcar(imagen, ["indice", "corazon", "anular", "pulgar"]))
    mediapy.show_video(marcadas, fps=25)

def camino_de_la_yema(buscador, dedo):
    puntos = []
    for imagen in rodaje:
        punto = buscador(imagen, dedo)
        if punto is not None:
            puntos.append(punto)
    dibujo = rodaje[-1].copy()
    for i in range(1, len(puntos)):
        c1, f1 = puntos[i - 1]
        c2, f2 = puntos[i]
        for k in range(31):
            c = round(c1 + (c2 - c1) * k / 30)
            f = round(f1 + (f2 - f1) * k / 30)
            dibujo[max(f - 1, 0):f + 2, max(c - 1, 0):c + 2] = 255
    for c, f in puntos:
        dibujo[max(f - 3, 0):f + 4, max(c - 3, 0):c + 4] = [255, 255, 0]
    mediapy.show_image(dibujo, width=480)
    print("La cámara ha encontrado la yema en", len(puntos), "de las", len(rodaje), "fotos del rodaje")

def demostracion():
    empezar_rodaje()
    for postura in [puno,
                    [0, 0, 0, 0] + [90, 0, 80, 50] * 2 + [10, 80, 40, 40],
                    [0, -15, 0, 0, 0, 15, 0, 0, 90, 0, 80, 50, 10, 80, 40, 40],
                    [0, -25, 0, 0, 0, 0, 0, 0, 0, 25, 0, 0, 0, 0, 0, 0],
                    abierta]:
        ir_a(postura, 1)
    ver_rodaje_con_cruces()

print("Taller listo. La mano tiene", modelo.nu, "motores, una pegatina de color en cada yema y su cámara.")
'''


# ============================================================ P0.3
P = [md('''
# P0.3 · Una coreografía, y tu propio buscador de yemas

**Etapa 0, el taller. Cuaderno de práctica.** Viene de P0.2, donde guardaste posturas como listas de 16 números y la mano se reconoció mirándose.

## Qué vas a hacer hoy

Hasta ahora, cada orden la escribías tú, una por una. Hoy aprenderás a que el ordenador **repita**, **decida** y **recuerde recetas** por ti. Son las tres herramientas que convierten unas pocas líneas en un programa de verdad:

| Herramienta | Palabra de Python | Qué hace | Como si dijeras |
|---|---|---|---|
| **Bucle** | `for` | Repite unas líneas con cada dato de una lista | «Para cada postura de la lista, ponla» |
| **Condición** | `if` | Hace algo solo si se cumple una pregunta | «Si este píxel es rojo, cuéntalo» |
| **Función** | `def` | Guarda una receta con nombre para usarla cuando quieras | «Llamaré *buscar* a todo esto» |

Con ellas harás dos cosas:

1. **Una coreografía**: la mano encadena posturas en un vídeo, escrito con un bucle de dos líneas.
2. **Tu propio buscador de yemas**. En P0.1 y P0.2 la cámara encontraba cada yema con una herramienta ya hecha. Hoy la escribes tú: recorrerás la foto píxel a píxel, decidirás de qué color es cada uno y calcularás dónde está el centro de la yema. Es tu primer programa de visión por ordenador, y hace exactamente lo mismo que el del curso.

Hay cinco «✏ Tu turno». Los dos últimos son el buscador: **sus líneas importantes están en blanco y las pones tú**. El hito lo pone a prueba.

Calcula entre dos y tres horas, mejor en dos o tres ratos: los finales de los apartados 3 y 5 son buenos sitios para parar. Como siempre: de arriba abajo, sin saltarse celdas, y las celdas con ⚠️ fallan a propósito.
'''), recuerda([
    ("En una lista de 16 números, ¿qué posición tiene el primero? ¿Y el último?", "La 0 y la 15. También vale −1 para el último."),
    ("¿Qué tres números hay en un píxel de la yema roja, más o menos?", "Mucho rojo, y muy poco verde y azul, como `[255, 19, 19]`."),
    ("¿Cómo se calcula la media de dos números, y qué pasa si olvidas los paréntesis?", "Se suman y se divide entre 2: `(a + b) / 2`. Sin paréntesis solo se divide el segundo, y sale otra cosa sin que Python avise."),
]), md('''
## 1. Preparar el taller

El de siempre, con dos posturas ya guardadas, `abierta` y `puno`, y unas órdenes nuevas para grabar una coreografía. Están explicadas en el apartado 9.

Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + CORRECTOR + P_EXTRA, True), md('''
## 2. Ver el resultado

Pulsa ▶. La mano baila cinco posturas seguidas, y la cámara sigue cada yema con una cruz blanca mientras se mueve.
'''), code('demostracion()'), md('''
**Qué acabas de ver.** Las cruces siguen a las yemas foto a foto: la cámara las busca en cada una de las fotos del vídeo. Cuando una yema se esconde, como las del corazón y el anular en el puño, su cruz desaparece, y vuelve cuando el dedo sale otra vez a la vista.

Al terminar este cuaderno sabrás escribir las dos piezas de esa demostración: el bucle que encadena las posturas y el buscador que pone las cruces.
'''), md('''
## 3. Bucles: repetir sin escribirlo todo

### 3.1. El problema

Imagina que quieres escribir en pantalla el nombre de los cuatro dedos. Con lo que sabes, serían cuatro líneas:

```python
print("indice")
print("corazon")
print("anular")
print("pulgar")
```

Con cuatro dedos se puede. Con 172 800 píxeles, no. Un **bucle** le dice al ordenador: «haz esto con cada dato de esta lista».
'''), code('''dedos = ["indice", "corazon", "anular", "pulgar"]
for dedo in dedos:
    print("Este dedo se llama", dedo)'''), md('''
### 3.2. Cómo se lee un bucle

`for dedo in dedos:` se lee «**para cada** `dedo` **en** la lista `dedos`, haz lo de debajo». Lo que pasa por dentro:

| Vuelta | Qué guarda en `dedo` | Qué hace |
|---|---|---|
| 1.ª | `"indice"` | Escribe «Este dedo se llama indice» |
| 2.ª | `"corazon"` | Escribe «Este dedo se llama corazon» |
| 3.ª | `"anular"` | … |
| 4.ª | `"pulgar"` | … |
| — | se acabó la lista | El bucle termina |

Tres detalles que hay que escribir siempre bien:

- `dedo` es una caja nueva que el bucle llena en cada vuelta con el dato que toca. El nombre lo eliges tú.
- La línea del `for` termina en **dos puntos** `:`.
- Lo que se repite va **sangrado**: metido hacia la derecha, normalmente cuatro espacios. En Python el sangrado no es adorno: **dice qué líneas están dentro del bucle**.

### ⚠️ Dos errores a propósito

Sin los dos puntos:
'''), code('''for dedo in dedos
    print(dedo)''', falla=True), md('''
`SyntaxError: expected ':'`: «esperaba dos puntos». Y sin sangrado:
'''), code('''for dedo in dedos:
print(dedo)''', falla=True), md('''
`IndentationError: expected an indented block`: «esperaba un bloque sangrado». Python no sabe qué querías repetir.

### 3.3. Contar con `range`

A veces no tienes una lista, sino que quieres repetir algo un número de veces. `range(5)` da los números 0, 1, 2, 3 y 4: cinco números, empezando por 0, igual que las posiciones de una lista.
'''), code('''for numero in range(5):
    print("Vuelta número", numero)'''), md('''
Con `range` se recorre una postura posición a posición. `NOMBRES` es la lista de los 16 motores que ya conoces de P0.2:
'''), code('''victoria = [0, -15, 0, 0,   0, 15, 0, 0,   90, 0, 80, 50,   10, 80, 40, 40]
for i in range(16):
    print("Posición", i, "→", NOMBRES[i], ":", victoria[i], "grados")'''), md('''
### 3.4. Acumular: la cuenta que va creciendo

El truco más útil de los bucles es **acumular**: empezar una caja en 0 y añadirle algo en cada vuelta. Así se suma una lista entera. ¿Cuántos grados suman en total las órdenes de la victoria?
'''), code('''total = 0
for angulo in victoria:
    total = total + angulo
print("Suma de las 16 órdenes:", total)
print("Media por motor:", total / len(victoria))'''), md('''
Paso a paso: `total` empieza en 0. En la primera vuelta vale 0 + 0 = 0; en la segunda, 0 + (−15) = −15; en la tercera, −15 + 0 = −15… y así hasta la última. Es como ir echando monedas en una hucha y mirar al final cuánto hay.

**Guarda esta idea.** Tu buscador de yemas hará exactamente esto: recorrer los píxeles e ir sumando las columnas y las filas de los que sean del color buscado.
'''), *turno('''
Calcula la **fila media** de estas cuatro medidas. Falta la línea que acumula, dentro del bucle, y la división del final.
''', '''filas = [284, 205, 115, 61]
suma = 0
for fila in filas:
    ...
media = ...
comprueba(media, 166.25)''', ['''    suma = suma + fila''', '''media = suma / len(filas)'''],
    "La primera es como `total = total + angulo`. Para la segunda, `len(filas)` dice cuántas hay.",
    "La línea de dentro del bucle se hace cuatro veces; la división, una sola, al final. Por eso una va sangrada y la otra no."), md('''

### 3.5. Tu primera coreografía

Ahora el bucle mueve la mano. Las órdenes para grabar son tres:

| Orden | Qué hace |
|---|---|
| `empezar_rodaje()` | Pone la mano en la postura inicial y empieza a grabar |
| `ir_a(postura, segundos)` | Manda la postura y graba durante esos segundos |
| `ver_rodaje()` | Enseña todo lo grabado como un vídeo |

`ir_a` no vuelve a la postura inicial: la mano va de una postura a la siguiente, como en un baile.
'''), code('''senalar = [0, 0, 0, 0] + [90, 0, 80, 50] * 2 + [10, 80, 40, 40]
mi_baile = [puno, senalar, victoria, abierta]

empezar_rodaje()
for postura in mi_baile:
    ir_a(postura, 1)
ver_rodaje()'''), md('''
Dos líneas de bucle han encadenado cuatro posturas. Si añades más posturas a la lista `mi_baile`, el bucle no cambia: simplemente da más vueltas.

En la primera línea aparece un truco nuevo de las listas: `[90, 0, 80, 50] * 2` repite esa lista dos veces, y el `+` pega listas una detrás de otra. Así se escribe más corto una postura con dedos iguales. Compruébalo con `print(senalar)` si quieres.

> **Para recordar:** `for caja in lista:` repite lo sangrado con cada dato. `range(n)` da los números de 0 a n − 1. Para acumular, empieza una caja en 0 y súmale algo en cada vuelta.
'''), md('''
## 4. Condiciones: decidir

### 4.1. Preguntas que se contestan con sí o no

Un ordenador puede comparar dos números y contestar **verdadero** (`True`) o **falso** (`False`):
'''), code('''print(5 > 3)
print(5 < 3)
print(60 == 60)
print(60 != 59.1)'''), md('''
| Signo | Pregunta | Ejemplo verdadero |
|---|---|---|
| `>` | ¿mayor que? | `5 > 3` |
| `<` | ¿menor que? | `3 < 5` |
| `>=` | ¿mayor o igual que? | `5 >= 5` |
| `<=` | ¿menor o igual que? | `3 <= 5` |
| `==` | ¿igual a? Con **dos** signos | `60 == 60` |
| `!=` | ¿distinto de? | `60 != 59.1` |

Recuerda la diferencia de P0.2: un `=` **guarda**; dos `==` **preguntan**.

### 4.2. `if`: hacerlo solo si…

`if` significa «si». Lo sangrado debajo solo se hace si la pregunta es verdadera. `else` significa «si no».
'''), code('''mujoco.mj_resetData(modelo, datos)
ordenar("indice", 60)
mujoco.mj_step(modelo, datos, nstep=1000)
medido = angulo_real("indice")

if medido < 60:
    print("El índice se ha quedado corto:", con_coma(medido), "grados")
else:
    print("El índice ha llegado o se ha pasado:", con_coma(medido), "grados")'''), md('''
### 4.3. Juntar preguntas: `and` y `or`

- `and` («y»): verdadero solo si **las dos** preguntas lo son.
- `or` («o»): verdadero si **al menos una** lo es.

Con `and` se escribe la regla para saber si un píxel es rojo. Recuerda que cada píxel son tres números, rojo, verde y azul. La regla del curso dice que un píxel es de la yema roja si tiene bastante rojo **y** el rojo es más de tres veces el verde **y** más de tres veces el azul. Pruébala con tres píxeles reales, medidos en C0.2: el centro de la yema, su borde en sombra y el suelo.
'''), code('''pixeles = [[255, 19, 19], [192, 10, 10], [51, 76, 102]]
for pixel in pixeles:
    rojo = pixel[0]
    verde = pixel[1]
    azul = pixel[2]
    if rojo > 100 and verde * 3 < rojo and azul * 3 < rojo:
        print(pixel, "→ es rojo")
    else:
        print(pixel, "→ no es rojo")'''), md('''
Los dos de la yema, con luz o en sombra, pasan la regla. El del suelo no: tiene muy poco rojo.

### 4.4. Varias posibilidades: `elif`

Si hay más de dos casos, se encadenan con `elif`, que es la abreviatura de *else if*: «si no, y si…». Python prueba las preguntas en orden y se queda con **la primera** que sea verdadera.
'''), code('''for pixel in [[255, 19, 19], [20, 230, 20], [51, 76, 102]]:
    rojo = pixel[0]
    verde = pixel[1]
    azul = pixel[2]
    if rojo > 100 and verde * 3 < rojo and azul * 3 < rojo:
        print(pixel, "→ yema del índice")
    elif verde > 100 and rojo * 2 < verde and azul * 2 < verde:
        print(pixel, "→ yema del corazón")
    else:
        print(pixel, "→ otra cosa")'''), md('''
### 4.5. Un `if` dentro de un `for`

Las dos herramientas juntas son muy potentes. ¿Cuántos de los 16 motores de la victoria se quedan a más de 1 grado de su orden?
'''), code('''mujoco.mj_resetData(modelo, datos)
mandar(victoria)
mujoco.mj_step(modelo, datos, nstep=1000)
medido = sensores()

lejos = 0
for i in range(16):
    diferencia = abs(medido[i] - victoria[i])
    if diferencia > 1:
        print(NOMBRES[i], "se queda a", con_coma(diferencia), "grados")
        lejos = lejos + 1
print("Motores a más de 1 grado:", lejos, "de 16")'''), md('''
Fíjate en el sangrado: el `if` está dentro del `for` (cuatro espacios), y lo que hace el `if` está dentro del `if` (ocho espacios). El último `print` vuelve a la izquierda del todo: está fuera del bucle y solo se hace una vez, al final.

```text
lejos = 0                                  ← una vez, antes
for i in range(16):                        ← 16 vueltas
    diferencia = ...                       ←   en cada vuelta
    if diferencia > 1:                     ←   en cada vuelta, pregunta
        print(...)                         ←     solo si la respuesta es sí
        lejos = lejos + 1                  ←     solo si la respuesta es sí
print("Motores a más de 1 grado:", ...)    ← una vez, después
```

> **Para recordar:** `if` hace algo solo si la pregunta es verdadera; `elif` prueba otra; `else` recoge el resto. `and` exige las dos; `or`, una. El sangrado dice quién está dentro de quién.
'''), *turno('''
¿Cuántas órdenes **negativas** tiene la postura `victoria`? Cuéntalas con un `if` dentro del bucle. Son dos líneas, en lugar de los tres puntos.
''', '''negativas = 0
for angulo in victoria:
    ...
comprueba(negativas, 1)''', ['''    if angulo < 0:
        negativas = negativas + 1'''],
    "Es el mismo dibujo que `lejos = lejos + 1`, con otra pregunta.",
    "Es la −15 del lado del índice. La línea que suma lleva ocho espacios: está dentro del `if`, que está dentro del `for`."), md('''
## 5. Funciones: recetas con nombre

### 5.1. Por qué

Has usado muchas funciones: `print`, `len`, `mover`, `poner`… Cada una es una receta con nombre: la llamas y hace su trabajo, sin que tengas que escribir sus pasos otra vez. Ahora vas a escribir las tuyas.

Una función se crea con `def`, de *define*:
'''), code('''def presentar(dedo):
    print("Hola, soy el", dedo)

presentar("pulgar")
presentar("anular")'''), md('''
| Trozo | Qué es |
|---|---|
| `def` | «Voy a enseñarte una receta nueva» |
| `presentar` | Su nombre |
| `(dedo)` | Lo que necesita para trabajar: un **parámetro**. Al llamarla, `dedo` se llena con lo que pongas entre paréntesis |
| `:` y el sangrado | Lo que hace la receta |

Escribir el `def` **no hace nada todavía**: solo guarda la receta. Se ejecuta al **llamarla**, con su nombre y los paréntesis.

### 5.2. Devolver un resultado: `return`

`print` enseña algo en pantalla, pero el resultado se pierde. `return` **devuelve** el resultado a quien llamó a la función, para que lo guarde en una caja y lo siga usando. Es la diferencia entre que el camarero te diga el precio en voz alta y que te dé el tique.
'''), code('''def es_rojo(rojo, verde, azul):
    return rojo > 100 and verde * 3 < rojo and azul * 3 < rojo

respuesta = es_rojo(255, 19, 19)
print(respuesta)
print(es_rojo(51, 76, 102))'''), md('''
### 5.3. La receta de los cuatro colores

Ahora, una función que mira un píxel y dice de qué yema es. Devuelve el nombre del dedo o, si no es de ninguna, `None`, la palabra de Python para «nada». Las cuatro reglas son las que usa el curso desde P0.1.
'''), code('''def de_que_yema_es(rojo, verde, azul):
    if rojo > 100 and verde * 3 < rojo and azul * 3 < rojo:
        return "indice"
    if verde > 100 and rojo * 2 < verde and azul * 2 < verde:
        return "corazon"
    if rojo > 100 and azul * 3 > rojo * 2 and verde * 3 < rojo:
        return "anular"
    if rojo > 100 and verde * 3 > rojo * 2 and azul * 3 < rojo:
        return "pulgar"
    return None

print(de_que_yema_es(255, 19, 19))
print(de_que_yema_es(20, 230, 20))
print(de_que_yema_es(230, 20, 230))
print(de_que_yema_es(255, 220, 0))
print(de_que_yema_es(51, 76, 102))'''), md('''
Fíjate en un detalle: aquí no hay `elif`, y no hace falta. En cuanto una función llega a un `return`, **termina**. Si el píxel es rojo, devuelve `"indice"` y no mira las demás reglas. Solo si ninguna se cumple llega a la última línea y devuelve `None`.

> **Para recordar:** `def nombre(parámetros):` guarda una receta; se ejecuta al llamarla. `return` devuelve el resultado y termina la función.
'''), *turno('''
Escribe `ha_llegado(orden, medido)`: devuelve `True` si el sensor está a menos de 3 grados de la orden, y `False` si no. Es la pregunta que hacen todos los hitos.
''', '''def ha_llegado(orden, medido):
    return ...

comprueba(ha_llegado(60, 59.1), True)
comprueba(ha_llegado(60, 71), False)
comprueba(ha_llegado(-15, -16.3), True)''', ['''    return abs(medido - orden) < 3'''],
    "`abs(...)` quita el signo de la resta. Y una pregunta se puede devolver tal cual, como en `es_rojo`.",
    "Sin `abs`, un dedo que se pasara de largo por 11 grados no se notaría, o uno que se quedara muy corto, según el orden de la resta."), md('''
## 6. Lo que ve la mano: escribe tu propio buscador

Ya tienes todas las piezas. Vas a construir, paso a paso, el programa que encuentra las yemas en la foto. Hace lo mismo que el que ha usado la cámara desde P0.1, pero escrito por ti, con bucles normales. Los dos primeros pasos te los doy hechos; los dos siguientes son tuyos.

Primero, una foto de la mano abierta:
'''), code('''foto_abierta = foto_de(abierta)'''), md('''
### 6.1. Recorrer una fila

En P0.1 la cámara veía el centro de la yema roja en la fila 284. Recorramos esa fila de izquierda a derecha, columna a columna, y contemos sus píxeles rojos. Recuerda de P0.2: al pedir un píxel a la tabla, **primero la fila, después la columna**.
'''), code('''fila = 284
rojos = 0
for columna in range(480):
    pixel = foto_abierta[fila, columna]
    if de_que_yema_es(int(pixel[0]), int(pixel[1]), int(pixel[2])) == "indice":
        rojos = rojos + 1
print("Píxeles rojos en la fila", fila, ":", rojos)'''), md('''
Unas decenas de píxeles rojos seguidos: el ancho de la yema en esa fila. Los `int(...)` convierten cada número del píxel en un entero normal, para no caer en la trampa del cuentakilómetros que explica C0.2.

### 6.2. Recorrer la foto entera: un bucle dentro de otro

Para recorrer toda la foto hay que repetir lo anterior **con cada fila**. Eso es un bucle dentro de otro: el de fuera va fila a fila, y el de dentro, columna a columna dentro de cada fila. Como cuando lees un libro: renglón a renglón y, en cada renglón, letra a letra.
'''), code('''rojos = 0
for fila in range(360):
    for columna in range(480):
        pixel = foto_abierta[fila, columna]
        if de_que_yema_es(int(pixel[0]), int(pixel[1]), int(pixel[2])) == "indice":
            rojos = rojos + 1
print("Píxeles rojos en toda la foto:", rojos)'''), md('''
El bucle de dentro da 480 vueltas por cada una de las 360 del de fuera: 172 800 píxeles mirados, uno por uno. El número de píxeles rojos coincide con el que daba `que_ve` en P0.2.

### 6.3. El centro de la yema

El centro de un grupo de puntos es su **media**: la columna media y la fila media. Igual que en el apartado 3.4, se acumula y al final se divide. Es decir, además de contar los píxeles rojos, hay que ir sumando en qué columna y en qué fila está cada uno.

Un ejemplo en pequeño: si solo hubiera tres píxeles rojos, en las columnas 10, 11 y 12, la columna del centro sería (10 + 11 + 12) / 3 = 11.
'''), *turno('''
Completa las tres líneas que faltan. Las dos primeras van dentro del `if`, porque solo cuentan los píxeles rojos.
''', '''suma_columnas = 0
suma_filas = 0
cuantos = 0
for fila in range(360):
    for columna in range(480):
        pixel = foto_abierta[fila, columna]
        if de_que_yema_es(int(pixel[0]), int(pixel[1]), int(pixel[2])) == "indice":
            cuantos = cuantos + 1
            ...        # añade la columna de este píxel a suma_columnas
            ...        # y su fila a suma_filas

centro = ...           # [columna media, fila media], las dos redondeadas con round
comprueba(centro, buscar_yema(foto_abierta, "indice"))''', ['''            suma_columnas = suma_columnas + columna''',
    '''            suma_filas = suma_filas + fila''',
    '''centro = [round(suma_columnas / cuantos), round(suma_filas / cuantos)]'''],
    "Las dos primeras son como `total = total + angulo`. La media de las columnas es `suma_columnas / cuantos`; ponla dentro de `round(...)`, y las dos medias entre corchetes, separadas por una coma.",
    "El corrector compara tu resultado con el del buscador del curso. **Si coincide, acabas de escribir un programa de visión por ordenador que encuentra un objeto en una foto.**", titulo="El centro"), md('''
### 6.4. Convertirlo en una función

Para usarlo con cualquier foto y cualquier dedo, lo metemos en una receta. Hay dos cambios:

- La foto y el dedo son **parámetros**, en lugar de estar fijos.
- Si encuentra menos de 5 píxeles del color, devuelve `None`. Con tan pocos, puede ser una mota suelta, no una yema. Es la misma regla que usa el curso.
'''), *turno('''
Faltan tres trozos: qué color se busca, cuándo rendirse y qué se devuelve. Aquí los tres puntos están **en medio de la línea**: cámbialos solo a ellos.
''', '''def mi_buscador(imagen, dedo):
    suma_columnas = 0
    suma_filas = 0
    cuantos = 0
    for fila in range(360):
        for columna in range(480):
            pixel = imagen[fila, columna]
            if de_que_yema_es(int(pixel[0]), int(pixel[1]), int(pixel[2])) == ...:
                suma_columnas = suma_columnas + columna
                suma_filas = suma_filas + fila
                cuantos = cuantos + 1
    if ...:            # ¿son muy pocos?
        return None
    return ...

for dedo in dedos:
    print("Yema:", dedo)
    comprueba(mi_buscador(foto_abierta, dedo), buscar_yema(foto_abierta, dedo))''', ['''            if de_que_yema_es(int(pixel[0]), int(pixel[1]), int(pixel[2])) == dedo:''',
    '''    if cuantos < 5:''',
    '''    return [round(suma_columnas / cuantos), round(suma_filas / cuantos)]'''],
    "Lo primero ya no es `\"indice\"`, sino lo que llegue como parámetro. Lo segundo es una pregunta sobre `cuantos`. Lo tercero es el `centro` del ejercicio anterior.",
    "Con `== \"indice\"` saldría siempre la yema roja, pidas el dedo que pidas. Es un fallo muy común al convertir algo en función: dejar dentro un valor fijo que tenía que ser un parámetro.", titulo="Tu buscador"), md('''
Si han salido las cuatro ✔, **tienes tu propio buscador**. Guárdalo bien, porque lo usan el resto del cuaderno y el hito.

Ahora pruébalo con el puño, donde varias yemas se esconden. `:>8` solo alinea los nombres, como viste en Py0.1:
'''), code('''foto_puno = foto_de(puno)
for dedo in dedos:
    print(f"{NOMBRES_BONITOS[dedo]:>8}: el tuyo {mi_buscador(foto_puno, dedo)} | el del curso {buscar_yema(foto_puno, dedo)}")'''), md('''
Tu buscador también sabe decir que no ve el corazón ni el anular: devuelve `None`, igual que el del curso.

### 6.5. ¿Por qué el del curso es más rápido?

Los dos dan lo mismo, pero no tardan lo mismo:
'''), code('''inicio = time.perf_counter()
mi_buscador(foto_abierta, "indice")
tuyo = time.perf_counter() - inicio

inicio = time.perf_counter()
buscar_yema(foto_abierta, "indice")
del_curso = time.perf_counter() - inicio

print("Tu buscador:  ", con_coma(tuyo * 1000, 1), "milésimas de segundo")
print("El del curso: ", con_coma(del_curso * 1000, 1), "milésimas de segundo")
print("El del curso es unas", round(tuyo / del_curso), "veces más rápido")'''), md('''
El tuyo mira los píxeles **de uno en uno**, con un bucle de Python. El del curso usa NumPy, que hace la misma pregunta a los 172 800 píxeles **a la vez**, con instrucciones especiales del procesador. Es como corregir un examen pregunta por pregunta frente a pasar la hoja por una máquina lectora. Aprenderás a hacerlo así en el tema 0.5.

¿Importa la diferencia? Para una foto, no. Pero un vídeo de 10 segundos tiene 250 fotos y cuatro yemas que buscar en cada una, y cuando la mano aprenda mirándose verá cientos de miles de fotos. Ahí, cada milésima cuenta.

### 6.6. El camino de la yema

Para terminar, una cosa que solo se puede hacer con un bucle: seguir una yema **durante todo el vídeo**. La orden `camino_de_la_yema` recibe tu buscador y lo usa con cada foto del último rodaje, la coreografía del apartado 3.5. Después lo dibuja sobre la última foto: un cuadradito amarillo en cada sitio donde encontró la yema y una línea blanca que une cada uno con el siguiente.
'''), code('camino_de_la_yema(mi_buscador, "indice")'), md('''
Esa línea es **el camino que ha hecho la yema del índice, visto por la cámara**. Sale de la yema estirada, sube en diagonal hasta cerca de la palma, donde asoma un poquito en el puño, y vuelve. En las otras tres posturas el índice está estirado, así que la yema regresa casi al mismo sitio y sus cuadraditos se amontonan abajo. Los cuadraditos se agrupan donde la mano se queda quieta; los tramos de línea larga son los movimientos rápidos de una postura a otra, que duran solo unas pocas fotos.

Fíjate también en la frase de debajo: la cámara ha encontrado la yema en todas las fotos, también en el puño. Con 34 píxeles rojos asomando entre los dedos, tu buscador la sigue viendo.

Para la mano, esto es mucho más que un dibujo. Es la primera vez que **une lo que ordenó con lo que vio a lo largo del tiempo**. Cuando en la etapa 2 grabe miles de posturas junto con sus fotos, estará haciendo esto mismo a lo grande: su diario de «hice esto y me vi así».

> **Para recordar:** buscar una yema es recorrer los píxeles con dos bucles, decidir con `if` cuáles son de su color y calcular la media de sus posiciones. Hacerlo con cada foto de un vídeo da el camino del dedo, visto por la propia mano.
'''), md('''
## 7. Dónde está el aprendizaje

Hoy, en ningún sitio: la coreografía la has escrito tú, y las reglas de color también. En P0.1, en cambio, viste a la mano sacar sola una regla de 20 intentos. Fíjate en que para aprender necesitaba tres cosas, y hoy has programado las tres:

- Puede **actuar en secuencia** (el bucle de la coreografía).
- Puede **verse** y encontrar sus yemas en cada foto (tu buscador).
- Puede **guardar** a la vez lo que hizo y lo que vio (el rodaje y el camino de la yema).

Falta que sea ella quien decida las órdenes **a partir de lo que ve**. Ya lo hizo en P0.1 con un dedo y una regla muy sencilla; con la mano entera hará falta una red neuronal, en la etapa 3. Las reglas de color las has escrito tú a mano; una red las aprendería sola a partir de ejemplos, y podría reconocer las yemas incluso sin pegatinas.

**Dónde falla la comparación con un bebé.** Un bebé no tiene que escribir su buscador de manos: su cerebro trae de serie un sistema visual muy elaborado, fruto de millones de años de evolución. La mano del curso empieza sin nada, y hoy le hemos dado, programada a mano, una habilidad que un bebé ya tiene.
'''), md('''
## 8. Hito 0.3

**Una secuencia de 5 posturas escrita por ti, y tu buscador encuentra las yemas igual que el del curso.**

Cuatro posturas ya están puestas, como ejemplo. **La quinta, `mi_postura`, la inventas tú**, y si te animas, cambia las demás. Tiene que ser distinta del puño, que va justo antes, y de los cuernos, que van justo después. La celda comprueba:

1. Que hay 5 posturas y que cada una es válida.
2. Que cada postura es distinta de la anterior, para que de verdad haya movimiento.
3. Que en el rodaje, al terminar cada postura, todos los motores están a menos de 3 grados de su orden.
4. Que **tu buscador**, `mi_buscador`, da lo mismo que el del curso en las fotos de las cinco posturas: cuando el del curso ve una yema, el tuyo la ve a menos de 2 píxeles; cuando el del curso no la ve, el tuyo tampoco.

Las fotos de la prueba 4 son nuevas: no son las que usaste para escribir el buscador.
'''), con_huecos('''mi_postura = ...

mi_coreografia = [[0, -20, 0, 0,   0, 0, 0, 0,   0, 20, 0, 0,   0, 0, 0, 0],
                  [0, 0, 60, 60] * 3 + [0, 0, 40, 40],
                  puno,
                  mi_postura,
                  [0, -10, 0, 0,   90, 0, 80, 50,   0, 10, 0, 0,   10, 80, 40, 40]]

fallos = 0
if len(mi_coreografia) != 5:
    print("La coreografía tiene", len(mi_coreografia), "posturas, y el hito pide 5")
    fallos = fallos + 1

for i in range(len(mi_coreografia)):
    if revisar(mi_coreografia[i]):
        print("Postura", i, ":", revisar(mi_coreografia[i]))
        fallos = fallos + 1
    if i > 0 and mi_coreografia[i] == mi_coreografia[i - 1]:
        print("La postura", i, "es igual que la anterior")
        fallos = fallos + 1

if fallos == 0:
    empezar_rodaje()
    for i in range(5):
        ir_a(mi_coreografia[i], 1.2)
        peor, donde = peor_diferencia(mi_coreografia[i])
        print("Postura", i, ": mayor diferencia", con_coma(peor), "grados, en", NOMBRES[donde])
        if peor >= MARGEN:
            fallos = fallos + 1
    ver_rodaje_con_cruces()

    print()
    print("Tu buscador frente al del curso, en las fotos de las 5 posturas:")
    for i in range(5):
        imagen = foto_de(mi_coreografia[i])
        for dedo in dedos:
            tuyo = mi_buscador(imagen, dedo)
            del_curso = buscar_yema(imagen, dedo)
            if del_curso is None:
                bien = tuyo is None
            else:
                bien = tuyo is not None and abs(tuyo[0] - del_curso[0]) < 2 and abs(tuyo[1] - del_curso[1]) < 2
            if not bien:
                print("  Postura", i, NOMBRES_BONITOS[dedo], ": el tuyo", tuyo, "y el del curso", del_curso)
                fallos = fallos + 1
        print("  Postura", i, ": revisada")

print()
if fallos == 0:
    print("HITO 0.3 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")''', ['''mi_postura = [90, 0, 80, 50] * 3 + [0, 0, 0, 0]''']), md('''
<details>
<summary>Una postura que funciona, por si te atascas</summary>

El puño con el pulgar fuera:

```python
mi_postura = [90, 0, 80, 50] * 3 + [0, 0, 0, 0]
```

</details>

Las líneas nuevas de esta celda:

| Línea | Qué hace |
|---|---|
| `[0, 0, 60, 60] * 3 + [0, 0, 40, 40]` | Repite tres veces la lista de un dedo y le pega la del pulgar: 16 números |
| `if i > 0 and mi_coreografia[i] == mi_coreografia[i - 1]:` | A partir de la segunda postura, compara cada una con la anterior, la de la posición `i - 1` |
| `if fallos == 0:` | El rodaje y la prueba del buscador solo se hacen si las posturas están bien escritas |
| `ir_a(mi_coreografia[i], 1.2)` | Graba la postura durante 1,2 segundos, partiendo de la anterior |
| `if del_curso is None:` | Si el del curso no ve la yema… |
| `bien = tuyo is None` | …el tuyo está bien solo si tampoco la ve. `bien` guarda `True` o `False` |
| `bien = tuyo is not None and abs(...) < 2 and ...` | Si el del curso sí la ve, el tuyo tiene que verla y estar a menos de 2 píxeles en columna y en fila |
| `if not bien:` | `not` da la vuelta a la respuesta: «si no está bien» |
'''), md('''
## 9. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de P0.1 y P0.2, y están explicados allí. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `abierta = [0] * 16` | La mano abierta: una lista con un 0 repetido 16 veces |
| `puno = [90, 0, 80, 50] * 3 + [10, 80, 40, 40]` | El puño de P0.2, escrito más corto |
| `rodaje = []` | Una lista vacía donde se irán guardando las fotos de la coreografía |
| `foto_de(postura)` | La de P0.2: parte de la postura inicial, manda la postura, espera 2 segundos y devuelve la foto |
| `empezar_rodaje()` | Vacía el rodaje (`clear`), pone la mano en la postura inicial y graba casi medio segundo quieta |
| `ir_a(postura, segundos)` | Revisa la postura; si está bien, la manda sin volver a la postura inicial y añade al rodaje (`extend`) las fotos de esos segundos |
| `ver_rodaje()` | Enseña el rodaje como vídeo y dice cuánto dura |
| `ver_rodaje_con_cruces()` | Copia cada foto del rodaje con las cruces de las yemas, usando el buscador del curso, y enseña el vídeo |
| `camino_de_la_yema(buscador, dedo)` | Usa el buscador que le pases con cada foto del rodaje y guarda los puntos encontrados. Sobre la última foto, une cada punto con el siguiente con 31 puntitos blancos en línea recta y marca cada punto con un cuadradito amarillo. Una función puede recibir otra función como dato, igual que recibe un número |
| `demostracion()` | El baile del apartado 2: un rodaje con cinco posturas y sus cruces |
'''), md('''
## 10. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `SyntaxError: expected ':'` | Falta el `:` al final de la línea del `for`, del `if`, del `elif`, del `else` o del `def` |
| `IndentationError` | El sangrado está mal: lo de dentro de un `for`, un `if` o un `def` va cuatro espacios a la derecha, y todo el bloque con el mismo sangrado |
| Un bucle hace las cosas una sola vez | La línea que querías repetir no está sangrada: está fuera del bucle |
| `NameError: name 'mi_buscador' is not defined` | No has ejecutado la celda del apartado 6.4, que crea la función |
| Tu buscador dice `None` con todo | Quedan tres puntos sin cambiar en la celda del apartado 6.4, o no la has vuelto a ejecutar después de cambiarla |
| `TypeError: ... not subscriptable` al usar `mi_buscador` | Lo que devuelve es `None` porque no ha visto la yema, y luego le pides una posición. Comprueba antes `if punto is not None:` |
| `ZeroDivisionError: division by zero` | Has dividido entre `cuantos` cuando valía 0: no había ningún píxel del color. Por eso `mi_buscador` comprueba `cuantos < 5` antes de dividir |
| Tu buscador da otra cosa que el del curso | Revisa que pides la fila primero, `imagen[fila, columna]`, y que devuelves la columna primero, `[columna, fila]` |

## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Bucle (`for`) | Repite unas líneas con cada dato de una lista |
| `range(n)` | Los números de 0 a n − 1 |
| Sangrado | Los espacios a la izquierda que dicen qué líneas están dentro de un bucle, una condición o una función |
| Acumular | Empezar una caja en 0 e ir añadiéndole algo en cada vuelta |
| `True` y `False` | Verdadero y falso: las respuestas de una comparación |
| Condición (`if`, `elif`, `else`) | Hacer algo solo si se cumple una pregunta |
| `and`, `or`, `not` | «Y», «o» y «no»: juntan o dan la vuelta a preguntas |
| Función (`def`) | Una receta con nombre |
| Parámetro | Lo que una función necesita para trabajar, entre paréntesis |
| `return` | Devuelve el resultado de una función y la termina |
| `None` | «Nada»: lo que devuelve tu buscador cuando no ve la yema |
| Bucle dentro de otro | Recorrer una tabla: filas por fuera, columnas por dentro |

**Sigue en Py0.3**: los mismos bucles, condiciones y funciones, a fondo y en ratos cortos. Después, en C0.3, la ciencia: qué es una ecuación, cómo se despeja, y cómo, despejando, la mano puede calcular su propia velocidad y deducir el ángulo de su dedo a partir de dónde lo ve.
''')]

# ============================================================ C0.3
C_EXTRA = '''
# --- H. Lo que usa este cuaderno ---
def empezar(orden):
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_forward(modelo, datos)

def medir_un_paso():
    empezar(60)
    antes = angulo_real("indice")
    mujoco.mj_step(modelo, datos)
    despues = angulo_real("indice")
    velocidad_de_mujoco = float(np.degrees(datos.joint("if_mcp").qvel[0]))
    return antes, despues, velocidad_de_mujoco

def dos_fotos():
    empezar(60)
    mujoco.mj_step(modelo, datos, nstep=10)
    primera = foto()
    angulo_1 = angulo_real("indice")
    mujoco.mj_step(modelo, datos, nstep=10)
    segunda = foto()
    angulo_2 = angulo_real("indice")
    mediapy.show_images([marcar(primera, ["indice"]), marcar(segunda, ["indice"])],
                        titles=["a los 10 pasos", "a los 20 pasos"], width=300)
    return buscar_yema(primera, "indice")[1], buscar_yema(segunda, "indice")[1], angulo_1, angulo_2

def donde_lo_ve(angulo):
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", angulo)
    mujoco.mj_step(modelo, datos, nstep=1000)
    return buscar_yema(foto(), "indice")[1], angulo_real("indice")

print("Taller listo.")
'''

C = [md(r'''
# C0.3 · Ecuaciones: letras que guardan números

**Etapa 0, el taller. Cuaderno de ciencia.** Acompaña a P0.3, donde escribiste bucles, condiciones, funciones y tu propio buscador de yemas.

## Qué vas a entender hoy

En P0.3 guardaste números en cajas con nombre, como `suma_filas` o `cuantos`, y escribiste cuentas con ellas. Los matemáticos hacen lo mismo desde hace siglos, con una sola letra en lugar de un nombre largo. Una **ecuación** es una frase que dice que dos cuentas valen lo mismo, y **despejar** es darle la vuelta a esa frase para averiguar un número que no conoces.

Es la herramienta matemática más usada de todo el curso, y hoy la verás funcionar en tres sitios:

1. **Calcular la velocidad del dedo** a partir de dos medidas del sensor.
2. **Medir la velocidad de la yema con la cámara**, a partir de dos fotos.
3. **Deducir el ángulo del dedo a partir de dónde lo ve la cámara**, es decir, saber algo del propio cuerpo solo por cómo se ve.

Hay tres «✏ Tu turno» con corrector. Calcula entre una hora y hora y media.
'''), recuerda([
    ("Escribe de memoria la regla de MuJoCo: ¿cómo se calcula el ángulo nuevo?", "Ángulo nuevo = ángulo antes + velocidad × tiempo del paso."),
    ("¿Qué hace primero Python en `28.6 + 90 * 0.34`?", "La multiplicación. Después, la suma."),
    ("Tu buscador de yemas recorre todos los píxeles. ¿Qué cuenta hace al final?", "La media de las columnas y la de las filas de los píxeles de ese color."),
]), md('''
## 1. Preparar el taller

El de siempre, con unas órdenes para medir. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + CORRECTOR + C_EXTRA, True), md(r'''
## 2. Letras que guardan números

En C0.1 viste la regla con la que MuJoCo mueve el dedo en cada paso:

> ángulo nuevo = ángulo antes + velocidad × tiempo del paso

Escribir eso cada vez es largo. Los matemáticos lo abrevian con letras:

$$n = a + v \cdot t$$

| Letra | Qué guarda | Unidad |
|---|---|---|
| $n$ | el ángulo **n**uevo | grados |
| $a$ | el ángulo de **a**ntes | grados |
| $v$ | la **v**elocidad | grados por segundo |
| $t$ | el **t**iempo de un paso, 0,002 | segundos |

El punto $\cdot$ es el signo de multiplicar; en matemáticas se usa en lugar del aspa × para no confundirlo con una letra x. Y si dos letras van pegadas, como $vt$, también se están multiplicando.

**Una letra es una caja.** Es exactamente lo mismo que una variable de Python, con un nombre más corto. La línea de arriba en Python sería `n = a + v * t`.

**Las letras se eligen en cada ecuación.** No significan siempre lo mismo: aquí $a$ es el ángulo de antes, y en C0.1 una $a$ era la orden. Por eso, junto a una ecuación siempre hay que decir qué guarda cada letra. Si falta esa lista, pregunta.

Hay una diferencia importante, y es la de P0.2: en Python `=` significa «guarda». En una ecuación, `=` vuelve a significar lo de siempre: **las dos partes valen lo mismo**.
'''), md(r'''
## 3. Una ecuación es una balanza

Imagina una balanza de dos platos, de las antiguas, perfectamente equilibrada. En el plato izquierdo hay una caja cerrada, de la que no sabes cuánto pesa, y 5 pesas de un kilo. En el derecho, 12 pesas de un kilo.

```text
        [caja] + 5 kg          12 kg
        ─────────────    =    ───────
                    \        /
                     \      /
                       ▲
```

En ecuación: $x + 5 = 12$. La $x$ es la caja, el número que no conoces. ¿Cuánto pesa?

La regla de oro: **la balanza sigue equilibrada si haces lo mismo en los dos platos**. Quita 5 kilos de cada lado:

$$x + 5 - 5 = 12 - 5$$
$$x = 7$$

En el plato izquierdo queda la caja sola, y en el derecho, 7 kilos. La caja pesa 7. A eso se le llama **despejar la $x$**: dejarla sola a un lado.

### Las operaciones que se deshacen

Despejar consiste en deshacer, una por una, las operaciones que rodean a la letra. Cada operación tiene su contraria:

| Si a la letra le están… | …se deshace… | Ejemplo |
|---|---|---|
| sumando 5 | restando 5 a los dos lados | $x + 5 = 12 \Rightarrow x = 12 - 5 = 7$ |
| restando 5 | sumando 5 a los dos lados | $x - 5 = 12 \Rightarrow x = 12 + 5 = 17$ |
| multiplicando por 3 | dividiendo entre 3 los dos lados | $3x = 12 \Rightarrow x = 12 / 3 = 4$ |
| dividiendo entre 3 | multiplicando por 3 los dos lados | $x / 3 = 12 \Rightarrow x = 12 \cdot 3 = 36$ |

La flecha $\Rightarrow$ se lee «por tanto».

### Comprobar siempre

Una vez despejada, **mete el resultado en la ecuación original** y mira si la balanza se equilibra. Python lo hace al momento:
'''), code('''x = 7
print(x + 5 == 12)

x = 4
print(3 * x == 12)'''), md(r'''
### Dos pasos

¿Y si la letra tiene dos cosas alrededor? Por ejemplo, $2x + 3 = 11$. Se deshace **de fuera hacia dentro**, al revés de como se hizo la cuenta. La cuenta original era «multiplica por 2 y después suma 3». Para deshacerla:

1. Primero se quita lo último que se hizo, la suma: $2x = 11 - 3 = 8$.
2. Después, la multiplicación: $x = 8 / 2 = 4$.

Es como quitarse la ropa: lo último que te pusiste, el abrigo, es lo primero que te quitas.
'''), code('''x = (11 - 3) / 2
print("x vale", x)
print("Comprobación:", 2 * x + 3 == 11)'''), *turno(r'''
Despeja la $x$ en $4x - 6 = 30$, primero en papel. Después escribe la cuenta.
''', '''x = ...
comprueba(x, 9)''', ['''x = (30 + 6) / 4'''],
    "Lo último que se hizo fue restar 6. Deshaz eso primero, en los dos lados.",
    "$4x = 30 + 6 = 36$, y $x = 36 / 4 = 9$. Comprobación: 4 × 9 − 6 = 30."), md(r'''
## 4. La velocidad del dedo, despejada

Vuelve a la regla de MuJoCo: $n = a + v \cdot t$. En C0.1 la usábamos para calcular el ángulo nuevo, sabiendo la velocidad. Pero ¿y al revés? Si el sensor te dice el ángulo antes y el ángulo después, ¿puedes saber la velocidad?

Sí, despejando $v$. Hay dos cosas alrededor de la $v$: está multiplicada por $t$ y después se le suma $a$. De fuera hacia dentro:

1. Quita la suma restando $a$ a los dos lados: $n - a = v \cdot t$
2. Quita la multiplicación dividiendo los dos lados entre $t$:

$$v = \frac{n - a}{t}$$

La raya horizontal es una división: lo de arriba entre lo de abajo. Se lee «ene menos a, entre te». En palabras: **la velocidad es lo que ha avanzado, dividido entre el tiempo que ha tardado**. Es lo que haces sin pensar cuando dices que un coche que recorre 180 kilómetros en 2 horas va a 90 por hora.

Pruébalo con el primer paso del dedo:
'''), code('''antes, despues, velocidad_de_mujoco = medir_un_paso()
velocidad_despejada = (despues - antes) / 0.002

print("Ángulo antes:   ", con_coma(antes, 6), "grados")
print("Ángulo después: ", con_coma(despues, 6), "grados")
print("Velocidad despejada:", con_coma(velocidad_despejada, 6), "grados por segundo")
print("Velocidad de MuJoCo:", con_coma(velocidad_de_mujoco, 6), "grados por segundo")'''), md(r'''
Coinciden, salvo quizá en la última cifra por el redondeo de la coma flotante que viste en C0.2. Con dos medidas del sensor y una ecuación despejada has calculado algo que el sensor **no mide**: el sensor da ángulos, no velocidades.

Fíjate también en los **paréntesis** de `(despues - antes) / 0.002`. Sin ellos, el orden de las operaciones de C0.2 haría primero la división, `antes / 0.002`, y el resultado no tendría sentido.
'''), md(r'''
## 5. Lo que ve la mano: la cámara también mide velocidades

La misma ecuación sirve con la cámara. Si la yema está en la fila $f_1$ en una foto y en la fila $f_2$ en otra, tomada un tiempo $t$ después, su velocidad en la foto es:

$$v_{\text{foto}} = \frac{f_2 - f_1}{t}$$

Sus unidades salen del análisis dimensional de C0.2: filas entre segundos, **filas por segundo**. La celda hace dos fotos del índice mientras sube, separadas 10 pasos, es decir, 10 × 0,002 = 0,02 segundos.
'''), code('''fila_1, fila_2, angulo_1, angulo_2 = dos_fotos()
tiempo = 10 * 0.002

velocidad_en_la_foto = (fila_2 - fila_1) / tiempo
velocidad_del_sensor = (angulo_2 - angulo_1) / tiempo

print("Fila en la primera foto:", fila_1, "| en la segunda:", fila_2)
print("Velocidad que ve la cámara:", con_coma(velocidad_en_la_foto, 0), "filas por segundo")
print("Velocidad del sensor:      ", con_coma(velocidad_del_sensor, 0), "grados por segundo")'''), md(r'''
Fíjate en tres cosas:

- **La velocidad de la foto es negativa.** El dedo sube, y en la foto subir es ir hacia filas más pequeñas, como viste en P0.1. El signo dice hacia dónde: los negativos de C0.2 trabajando.
- **Es la misma ecuación, con otras letras y otras unidades.** Una ecuación no sabe de dedos ni de fotos: es una forma de razonar que sirve para cualquier cosa que cambie con el tiempo.
- **Es aproximada.** Es una media de lo que ha pasado entre las dos fotos, no la velocidad de un instante, y el dedo está acelerando todo el rato. Con fotos más seguidas se acercaría más, pero cada foto cuesta mucho, como viste en C0.1.

Esto es importante para la mano: **puede saber lo deprisa que se mueve solo mirándose**. Un robot real a veces no tiene sensor de velocidad y tiene que calcularla así, restando dos medidas.
'''), *turno('''
La cámara ve una yema en la columna 336 y, 0,1 segundos después, en la 310. ¿A qué velocidad se mueve por la foto, en **columnas por segundo**? Decide antes si saldrá positiva o negativa.
''', '''velocidad = ...
comprueba(velocidad, -260)''', ['''velocidad = (310 - 336) / 0.1'''],
    "Lo de después menos lo de antes, entre el tiempo. Acuérdate de los paréntesis.",
    "Se mueve 26 columnas hacia la izquierda en una décima de segundo: −260 por segundo. El signo dice «hacia la izquierda»."), md(r'''
## 6. Lo que ve la mano: deducir el ángulo de una foto

Este es el apartado más importante del cuaderno, porque toca el corazón del curso. En P0.1 aprendiste que **la cámara no ve grados**: ve la yema en una fila. ¿Puede la mano deducir el ángulo de su dedo solo a partir de la fila donde se ve?

En P0.1 la mano ya lo hizo por su cuenta: con 20 intentos sacó una regla de «tantos grados por fila». Ahora vas a construir esa misma regla tú, a mano, con una ecuación y solo dos medidas.

### 6.1. Dos puntos de referencia

En P0.1 se midieron, entre otros, estos dos casos:

| Sensor | Fila donde la ve la cámara |
|---|---|
| 28,6 grados | 205 |
| 59,1 grados | 115 |

Entre uno y otro, el dedo ha subido 59,1 − 28,6 = 30,5 grados y la yema ha subido 205 − 115 = 90 filas. Si suponemos que **cada fila equivale siempre a los mismos grados**, cada fila son 30,5 / 90 = 0,339 grados.
'''), code('''grados_por_fila = (59.1 - 28.6) / (205 - 115)
print(grados_por_fila)'''), md(r'''
### 6.2. La ecuación

Con eso se puede escribir una ecuación. Si la cámara ve la yema en la fila $f$, la yema está $205 - f$ filas por encima de la referencia de 28,6 grados. Cada fila son 0,339 grados, así que:

$$\text{ángulo} = 28{,}6 + (205 - f) \cdot 0{,}339$$

Pruébalo con una fila que la mano no ha usado para hacer la ecuación. Pide al dedo 45 grados y mira dónde lo ve la cámara:
'''), code('''fila, sensor = donde_lo_ve(45)
angulo_deducido = 28.6 + (205 - fila) * grados_por_fila

print("La cámara ve la yema en la fila", fila)
print("Ángulo deducido de la foto:", con_coma(angulo_deducido), "grados")
print("Ángulo que mide el sensor: ", con_coma(sensor), "grados")'''), md(r'''
A menos de un grado. **La mano acaba de saber el ángulo de su dedo mirándose**, sin preguntar al sensor. El sensor solo lo usamos para comprobar si acierta.

### 6.3. Despejar al revés: ¿dónde me veré?

La ecuación también sirve en el otro sentido. Si la mano quiere poner el dedo a cierto ángulo, ¿en qué fila debería verse? Hay que despejar $f$ en

$$\text{ángulo} = 28{,}6 + (205 - f) \cdot 0{,}339$$

De fuera hacia dentro:

1. Resta 28,6: $\text{ángulo} - 28{,}6 = (205 - f) \cdot 0{,}339$
2. Divide entre 0,339: $\dfrac{\text{ángulo} - 28{,}6}{0{,}339} = 205 - f$
3. Para dejar $f$ sola, súmala a los dos lados y resta el lado izquierdo de los dos lados:

$$f = 205 - \frac{\text{ángulo} - 28{,}6}{0{,}339}$$

El paso 3 es el más delicado. Si te lía, piénsalo con números: si $8 = 205 - f$, entonces $f$ es lo que hay que quitarle a 205 para que quede 8, es decir, $205 - 8 = 197$.
'''), code('''angulo_deseado = 50
fila_prevista = 205 - (angulo_deseado - 28.6) / grados_por_fila
fila_real, sensor = donde_lo_ve(angulo_deseado)

print("Fila prevista por la ecuación:", con_coma(fila_prevista))
print("Fila donde la ve la cámara:   ", fila_real)'''), md(r'''
Es una **predicción** de la mano sobre sí misma: antes de moverse, dice dónde se va a ver. Que la predicción y lo visto coincidan, o no, es justo la señal con la que, en la etapa 3, la mano aprenderá.

'''), *turno('''
Ahora, lo que hacía la mano en P0.1: **elegir la orden**. Quieres que la yema se vea en la fila 150. ¿Qué ángulo hace falta, según la ecuación? Usa `grados_por_fila` y redondea a 1 decimal con `round(..., 1)`.
''', '''angulo_necesario = ...
comprueba(angulo_necesario, 47.2)''', ['''angulo_necesario = round(28.6 + (205 - 150) * grados_por_fila, 1)'''],
    "Es la ecuación del apartado 6.2, con 150 en el sitio de la fila.",
    "En P0.1 la mano eligió 48,0 para esa misma fila, y acertó con un fallo de una fila. Ella ordenaba, y aquí calculas el ángulo del sensor, que siempre queda cerca de un grado por debajo de la orden. Las dos reglas cuentan lo mismo."), md(r'''
### 6.4. Dónde falla, y por qué

Una ecuación tan sencilla no puede ser perfecta. La celda prueba la ecuación con todo el recorrido del dedo:
'''), code('''print(" orden | fila | ángulo deducido | sensor | error")
for orden in [0, 15, 30, 45, 60, 75, 90]:
    fila, sensor = donde_lo_ve(orden)
    deducido = 28.6 + (205 - fila) * grados_por_fila
    print(f"{orden:6d} | {fila:4d} | {con_coma(deducido):>15} | {con_coma(sensor):>6} | {con_coma(deducido - sensor):>5}")'''), md(r'''
Entre 15 y 60 grados acierta a menos de un grado. Fuera de ahí se va estropeando, y a 90 grados se equivoca en más de 12.

La razón: la ecuación supone que **cada fila son siempre 0,339 grados**, y no es verdad. Ya lo viste en P0.1: cuando el dedo apunta casi al techo, sube muy poco en la foto por cada grado, porque desde donde está la cámara se ve de frente y apenas cambia de fila. La relación entre ángulo y fila **no es una recta**, y la ecuación que hemos escrito es la de una recta.

Esto deja tres lecciones para todo el curso:

1. **Un modelo es una ecuación que imita la realidad**, y casi siempre funciona bien solo en la zona donde se midió. Fuera de ella, hay que comprobarlo antes de fiarse.
2. **Siempre hay que medir el error con casos que no se usaron para construir el modelo.** Esta tabla lo hace: los puntos de 28,6 y 59,1 grados se usaron para la ecuación; los demás, no.
3. **Para hacerlo mejor, hace falta algo más que una recta.** En el tema 0.5 verás gráficas de esta relación, en la etapa 2 la geometría de la cámara que la explica, y en la etapa 3 una red neuronal que la aprende sola, con muchos ejemplos.
'''), md(r'''
## 7. Más ecuaciones del curso, despejadas

Todas las cuentas que han salido hasta ahora son ecuaciones, y se pueden despejar en cualquier dirección. Aquí tienes cuatro, con su comprobación en Python.

**Pasos y tiempo.** Si $s = p \cdot 0{,}002$, donde $s$ son los segundos y $p$ los pasos, ¿cuántos pasos hacen falta para 3 segundos? $p = s / 0{,}002$.
'''), code('''segundos = 3
pasos = segundos / 0.002
print("Pasos para", segundos, "segundos:", pasos)'''), md(r'''
**Grados y radianes.** Si $g = r \cdot 57{,}3$, entonces $r = g / 57{,}3$. Es lo que hace `ordenar` cada vez que mandas un ángulo.
'''), code('''grados = 60
radianes = grados / 57.3
print(grados, "grados son", con_coma(radianes, 3), "radianes; con la cuenta exacta de NumPy,", con_coma(float(np.radians(grados)), 3))'''), md(r'''
**El centro de la yema.** Tu buscador calculaba $c = S / k$: la columna media $c$ es la suma de columnas $S$ entre cuántos píxeles hay, $k$. Despejando, $S = c \cdot k$: si sabes el centro y cuántos píxeles hay, sabes cuánto sumaban.
'''), code('''centro = 336
cuantos = 1510
suma = centro * cuantos
print("La suma de columnas era de unas", suma)'''), md(r'''
**La regla del color.** La regla del rojo decía `verde * 3 < rojo`. Eso no es una ecuación sino una **inecuación**: en lugar de decir que dos cuentas valen lo mismo, dice que una es menor que la otra. Se despeja casi igual. Dividiendo los dos lados entre 3:

$$\text{verde} < \frac{\text{rojo}}{3}$$

«El verde tiene que ser menor que un tercio del rojo». Con una excepción importante que tendrás que recordar: **si divides o multiplicas los dos lados por un número negativo, el signo se da la vuelta**. Por ejemplo, $3 < 5$, pero multiplicando por −1 queda $-3 > -5$. Mira la recta de C0.2: −3 está a la derecha de −5.
'''), code('''rojo = 192
verde = 10
print(verde * 3 < rojo)
print(verde < rojo / 3)
print(3 < 5, -3 > -5)'''), md(r'''
## 8. Errores típicos al despejar

| Error | Ejemplo mal hecho | Cómo es |
|---|---|---|
| Hacer algo solo en un lado | $x + 5 = 12 \Rightarrow x = 12$ | Lo que se quita de un lado, se quita del otro: $x = 12 - 5$ |
| Dividir solo una parte | $2x + 3 = 11 \Rightarrow x + 3 = 5{,}5$ | Al dividir, se divide **todo** el lado: primero quita el 3 |
| Olvidar los paréntesis en Python | `(n - a) / t` escrito como `n - a / t` | Sin paréntesis se divide solo la $a$ |
| Perder el signo | $8 = 205 - f \Rightarrow f = 213$ | $f = 205 - 8 = 197$. Comprueba siempre metiendo el resultado |
| Mezclar unidades | velocidad en grados por segundo y tiempo en milésimas | Pasa todo a las mismas unidades antes de despejar |

La defensa contra todos ellos es la misma: **comprobar**. Mete el resultado en la ecuación original y mira si la balanza se equilibra.
'''), md(r'''
## 9. Qué está simplificado

- **La velocidad que ve la cámara** es una media entre dos fotos, no la velocidad de un instante. La velocidad de un instante necesita derivadas, que llegan en el tema 1.1.
- **La ecuación del ángulo** es una recta construida con solo dos puntos. Sirve para enseñar la idea, no para usarla en serio fuera de la zona entre 15 y 60 grados.
- **El 57,3** es un redondeo. El número exacto tiene infinitas cifras decimales y se explica en el tema 1.4.
- **Las inecuaciones** solo se han presentado. Se usarán más cuando haga falta.
'''), md(r'''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G de la celda del taller son los de cuadernos anteriores. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `empezar(orden)` | Como en C0.1: postura inicial y orden al índice, sin que pase el tiempo |
| `medir_un_paso()` | Lee el ángulo, da un paso, lo lee otra vez y lee la velocidad que tiene guardada MuJoCo. Devuelve **tres** datos, que la celda reparte en tres cajas |
| `dos_fotos()` | Manda el índice a 60, deja pasar 10 pasos, hace una foto, deja pasar otros 10 y hace otra. Enseña las dos y devuelve las dos filas de la yema y los dos ángulos del sensor |
| `donde_lo_ve(angulo)` | Manda el índice a ese ángulo, espera 2 segundos y devuelve la fila donde lo ve la cámara y el ángulo del sensor |

| En las celdas | Qué es |
|---|---|
| `antes, despues, velocidad_de_mujoco = medir_un_paso()` | Tres cajas a la izquierda reciben, en orden, los tres datos que devuelve la función |
| `(despues - antes) / 0.002` | La velocidad despejada. Los paréntesis obligan a restar antes de dividir |
| `28.6 + (205 - fila) * grados_por_fila` | La ecuación del ángulo, tal cual |
| `205 - (angulo_deseado - 28.6) / grados_por_fila` | La misma ecuación, despejada para la fila |
'''), md(r'''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Ecuación | Una frase que dice que dos cuentas valen lo mismo |
| Incógnita | La letra cuyo valor no se conoce, a menudo $x$ |
| Despejar | Dejar una letra sola a un lado, deshaciendo las operaciones que la rodean |
| Operación contraria | La que deshace otra: restar deshace sumar; dividir deshace multiplicar |
| Comprobar | Meter el resultado en la ecuación original y ver si se cumple |
| Velocidad media | Lo que se ha avanzado dividido entre el tiempo que ha tardado |
| Modelo | Una ecuación que imita la realidad, casi siempre solo dentro de una zona |
| Predicción | Lo que dice un modelo antes de mirar lo que pasa de verdad |
| Inecuación | Como una ecuación, pero con «menor que» o «mayor que» |

**Has terminado el tema 0.3.** **Sigue en Py0.4**: en el tema 0.4 el cuaderno de Python va primero. En él aprendes a leer un error sin asustarte, y con eso, en P0.4, curarás tres programas rotos de la mano, uno de ellos de visión.
''')]

terminar([(AQUI, "P0.3_coreografia_y_buscador.ipynb", P, "HITO 0.3 SUPERADO"),
          (AQUI, "C0.3_ecuaciones.ipynb", C, "")], sys.argv)
