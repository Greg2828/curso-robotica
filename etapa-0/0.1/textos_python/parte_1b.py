"""Py0.1, parte 1: Python desde cero (apartados de «bucles» a «repaso»)."""
from .piezas import COMPRUEBA, code, lento, md, turno

CELDAS = [md('''
## §bucles. Repetir: el bucle `for`

Un **bucle** repite unas líneas, una vez por cada dato de una lista. Míralo a cámara lenta:
'''), lento('''dedos = ["indice", "corazon", "anular", "pulgar"]
for dedo in dedos:
    print("Doblo el dedo", dedo)
print("Fin")'''), md('''
`for dedo in dedos:` se lee «**para cada** `dedo` **de** la lista `dedos`». Sigue la tabla: cada vez que Python pasa por esa línea, mete en la caja `dedo` el dato siguiente y ejecuta lo que hay sangrado debajo. Cuando no quedan datos, sale y sigue con la primera línea sin sangrar.

```text
 for dedo in dedos:   ◄───────────────────┐
     │                                    │
     ├─ queda un dato: lo guarda en dedo  │
     │        ▼                           │
     │  las líneas sangradas  ────────────┘  y vuelve arriba
     │
     └─ no quedan datos: sale del bucle
              ▼
 la primera línea sin sangrar
```

Las reglas son las mismas que en el `if`: dos puntos al final y sangrado de cuatro espacios. El nombre de la caja lo eliges tú. Por costumbre se usa el singular de la lista: `for foto in fotos`, `for angulo in angulos`.

### Dentro o fuera: el sangrado manda

**Adivina antes de ejecutar:** ¿cuántas veces saldrá cada frase?
'''), code('''for angulo in [30, 60, 90]:
    print("Orden:", angulo)
    print("Espero a que llegue")
print("Saco una foto")'''), md('''
Las dos primeras, tres veces cada una; la última, una sola. Si la sangraras, sacarías una foto en cada vuelta: con cuatro espacios cambias lo que hace el programa. Pruébalo.

`saludar`, en P0.1, es justo esto: un bucle que dobla los cuatro dedos, uno detrás de otro, y otro que los estira en orden contrario.

### Recorrer un diccionario

Un `for` sobre un diccionario recorre sus **claves**. Es lo que hace el taller para pegar la pegatina en cada yema:
'''), code('''YEMAS = {"indice": "if_tip", "corazon": "mf_tip", "anular": "rf_tip", "pulgar": "th_tip"}
for dedo in YEMAS:
    print(dedo, "→ en MuJoCo su yema se llama", YEMAS[dedo])'''), md('''
Si quieres la clave y el valor a la vez, `.items()` te da las parejas y las repartes en dos cajas (apartado §repartir). Hace lo mismo con menos letras:
'''), code('''TOPES = {"indice": 90, "pulgar": 75}
for dedo, tope in TOPES.items():
    print("El", dedo, "llega hasta", tope, "grados")'''), md('''
### Repetir un número de veces: `range`

| Escribes | Da los números | Cuántos son |
|---|---|---|
| `range(5)` | 0, 1, 2, 3, 4 | 5 |
| `range(2, 6)` | 2, 3, 4, 5 | 4 |

Como en las rebanadas, el último número **no entra**. Así, `range(16)` da justo las posiciones de una lista de 16 datos: de la 0 a la 15.
'''), code('''for n in range(5):
    print("Vuelta", n, "→ tiempo", round((n + 1) * 4 * 0.002, 3), "segundos")'''), md('''
Esa cuenta, `(n + 1) * 4 * 0.002`, es la de `seguir_con_la_camara`, en el taller: en cada vuelta avanzan 4 pasos de 2 milésimas. El `+ 1` está porque la primera vuelta es la 0, y al terminarla ya han pasado 4 pasos.

Si la caja del bucle no se va a usar, por costumbre se llama `_`, un guion bajo. `dejar_pasar` lo hace: `for _ in range(10):` significa «hazlo 10 veces», sin que importe qué vuelta es.

### ¿Recorro los datos o las posiciones?

- Si te basta con el dato: `for angulo in postura:`.
- Si necesitas **mirar varias listas en el mismo sitio**, recorre las posiciones: `for i in range(len(postura)):`. La `i` es de «índice», aquí en el sentido de posición; no tiene nada que ver con el dedo.

El segundo caso sale a todas horas en el tema 0.2, para comparar lo que ordenas a cada motor con lo que mide su sensor. Aquí, con los cuatro motores de un dedo y medidas inventadas:
'''), code('''motores = ["nudillo", "lado", "medio", "punta"]
orden = [60, 0, 40, 20]
sensor = [59.1, 0.2, 39.7, 19.9]
for i in range(len(orden)):
    diferencia = abs(sensor[i] - orden[i])
    print(f"{i} | {motores[i]:8s} | {orden[i]:3d} | {sensor[i]:5.1f} | {diferencia:.1f}")'''), md('''
En la vuelta 0, la `i` vale 0 y se leen `motores[0]`, `orden[0]` y `sensor[0]`: los tres datos del mismo motor. En la siguiente, los tres de la posición 1. Es como leer una tabla fila a fila.

> **Para recordar:** `for x in lista:` hace una vuelta por dato. `range(n)` da de 0 a `n - 1`. Lo sangrado se repite; lo que no, sale una vez.
'''), *turno('''
Sin ejecutar nada, ¿cuántas veces escribirá «hola» este bucle? Guarda tu respuesta en `veces`.

```python
for n in range(3, 8):
    print("hola")
```
''', '''veces = ...
comprueba(veces, len(range(3, 8)))''', ['''veces = 5'''],
    "Escribe los números uno a uno: 3, 4…",
    "Da 3, 4, 5, 6 y 7. Atajo: el final menos el principio, 8 − 3 = 5, igual que en las rebanadas."), *turno('''
Sustituye los tres puntos por un bucle que añada a `ordenes` los números 0, 15, 30, 45 y 60. Usa `range(5)`, `append` y una multiplicación.
''', '''ordenes = []
...
comprueba(ordenes, [0, 15, 30, 45, 60])''', ['''for n in range(5):
    ordenes.append(n * 15)'''],
    "En la vuelta 0 hay que añadir 0; en la 1, 15; en la 2, 30. ¿Qué cuenta con `n` da eso?",
    "Si solo sale `[60]`, el `append` está fuera del bucle: revisa el sangrado."), md('''
## §patrones. Los cuatro bucles de siempre

Casi todos los bucles del curso son uno de estos cuatro. Todos tienen la misma forma: **antes** del bucle se prepara una caja, **dentro** se pone al día en cada vuelta y **después** se usa.

| Para… | Antes | Dentro |
|---|---|---|
| **Sumar** | `suma = 0` | `suma = suma + dato` |
| **Contar** | `cuantos = 0` | `if` se cumple: `cuantos = cuantos + 1` |
| **Llenar una lista** | `lista = []` | `lista.append(resultado)` |
| **Quedarse con lo mejor** | `mejor = None` | `if` es mejor que el mejor: guárdalo |

### Sumar, y sacar la media
'''), lento('''filas = [284, 205, 115, 61]
suma = 0
for fila in filas:
    suma = suma + fila
media = suma / len(filas)
print("Media:", media)'''), md('''
Sigue la caja `suma`: 0, 284, 489, 604 y 665. Python ya trae `sum(filas)`, que hace esto mismo. Merece la pena saber escribirlo, porque muchas veces no se suma el dato tal cual, sino algo calculado con él, como un error.

La **media** es la suma repartida entre cuántos son. Con ella se encuentra el centro de una yema: la media de las filas y la media de las columnas de sus píxeles.

### Contar los que cumplen algo
'''), code('''diferencias = [0.9, 0.2, 7.8, 0.1, 3.5]
lejos = 0
for diferencia in diferencias:
    if diferencia > 1:
        lejos = lejos + 1
print("Motores a más de 1 grado:", lejos)'''), md('''
Fíjate en los dos niveles de sangrado: el `if` está dentro del `for`, y la cuenta, dentro del `if`. Solo se suma 1 en las vueltas que cumplen la pregunta. Así cuentan los fallos todos los hitos.

### Llenar una lista con resultados
'''), code('''ordenes = [0, 30, 60, 90]
titulos = []
for orden in ordenes:
    titulos.append("orden " + str(orden) + " grados")
print(titulos)'''), md('''
### Un adelanto del tema 5.1: quedarse con lo mejor

En el tema 5.1 la mano aprende a pulsar un botón probando cosas y quedándose con la que mejor le ha ido. La parte de «quedarse con lo mejor» ya la puedes escribir tú. Aquí las notas son inventadas; allí las pondrá la simulación, según lo cerca que se quede del botón.
'''), lento('''notas = {"A": 3.1, "B": 7.4, "C": 5.0, "D": 6.9}
mejor = None
mejor_nota = -1
for postura in notas:
    if notas[postura] > mejor_nota:
        mejor = postura
        mejor_nota = notas[postura]
print("Me quedo con la postura", mejor)'''), md('''
Dos cajas **recuerdan lo mejor visto hasta ahora**. La A gana porque es la primera; la B la supera y ocupa su sitio; la C y la D no llegan, y el `if` se las salta. `mejor_nota` empieza en −1, menos que cualquier nota de las de aquí, para que la primera gane seguro.

Si lo que buscas es lo **más pequeño**, como el menor error, se le da la vuelta: se empieza con un número enorme y se pregunta con `<`. Este patrón saldrá muchísimo, y en la parte 4 la mano lo usará para buscar una postura.

### ⚠️ El fallo típico: preparar la caja dentro del bucle

Esta celda no da error, y por eso es peligrosa. **¿Por qué sale 61 y no 665?**
'''), lento('''for fila in [284, 205, 115, 61]:
    suma = 0
    suma = suma + fila
print(suma)'''), md('''
En cada vuelta, `suma = 0` borra lo que llevabas. Al final solo queda el último dato. La caja se prepara **antes** del bucle, una sola vez.

### Saltarse una vuelta o parar: `continue` y `break`

- `continue`: deja esta vuelta y pasa al dato siguiente.
- `break`: sale del bucle del todo.
'''), code('''puntos = [None, [336, 284], None, [310, 115]]     # None: en esa foto no se veía la yema

for punto in puntos:
    if punto is None:
        continue
    print("La veo en la fila", punto[1])

for punto in puntos:
    if punto is not None:
        print("La primera vez que la veo es en", punto)
        break'''), md('''
### Repetir mientras se cumpla algo: `while`

`for` sirve cuando sabes qué vas a recorrer. `while` («mientras») repite **mientras la pregunta sea verdadera**, sin saber de antemano cuántas vueltas hacen falta.
'''), lento('''angulo = 0
ordenes = 0
while angulo < 60:
    angulo = angulo + 25
    ordenes = ordenes + 1
print("Con", ordenes, "órdenes llego a", angulo)'''), md('''
La pregunta se hace **antes** de cada vuelta. Con 50 todavía es verdadera, así que da una vuelta más y se pasa a 75.

**Cuidado:** si dentro del `while` nada cambia la respuesta, no termina nunca. Lo notarás porque la celda no acaba nunca: en VS Code, los segundos de debajo siguen corriendo; en Jupyter, se queda el asterisco `[*]`. Párala con el botón ■. En el curso usaremos casi siempre `for`.

> **Para recordar:** prepara la caja antes, ponla al día dentro y úsala después. Sumar, contar, llenar y quedarse con lo mejor: casi todo es uno de los cuatro.
'''), *turno('''
Cuenta en cuántas fotos se ve la yema. Escribe el bucle y el `if` donde están los tres puntos.
''', '''puntos = [[336, 284], None, [336, 205], [310, 115], None]
vistas = 0
...
comprueba(vistas, 3)''', ['''for punto in puntos:
    if punto is not None:
        vistas = vistas + 1'''],
    "Es el patrón de contar. La pregunta es «¿hay dato?».",
    "También vale `if punto:`. Si sale 5, el `if` no está haciendo nada. Si sigue saliendo 0 con el bucle ya escrito, mira si `vistas = 0` ha acabado dentro: cada vuelta borraría la cuenta."), *turno('''
Busca la orden con el **menor** error. Falta lo de dentro del bucle: un `if` con dos líneas debajo.
''', '''errores = {0: 1.5, 30: 1.4, 60: 0.9, 90: 0.2}     # orden: error, en grados
mejor = None
menor_error = 1000
for orden in errores:
    ...
comprueba(mejor, 90)''', ['''    if errores[orden] < menor_error:
        mejor = orden
        menor_error = errores[orden]'''],
    "Es el patrón del adelanto, con `<` en lugar de `>`. Hay que guardar las dos cosas: cuál es y cuánto vale su error.",
    "Si olvidas actualizar `menor_error`, todos ganan a 1000 y te quedas con el último. Aquí el último es justo el bueno, así que el corrector no lo notaría. Para asegurarte, cambia el 0.2 por un 5 y, en la última línea, el 90 por un 60: ahora la orden buena es 60."), md('''
## §enlinea. Un bucle en una sola línea

Llenar una lista con un bucle es tan habitual que Python tiene una forma corta. Los programadores la llaman *list comprehension*; aquí, **lista en una línea**. Estas dos maneras hacen exactamente lo mismo:
'''), code('''ordenes = [0, 30, 60, 90]

dobles = []
for orden in ordenes:
    dobles.append(orden * 2)
print(dobles)

dobles = [orden * 2 for orden in ordenes]
print(dobles)'''), md('''
**El truco para leerla: empieza por el `for`.**

```text
 [ orden * 2   for orden in ordenes ]
   └───┬───┘   └─────────┬────────┘
       │                 └─ 1.º de dónde salen los datos
       └─ 2.º qué se guarda de cada uno
```

«Para cada `orden` de `ordenes`, guarda `orden * 2`». El tema 0.2 tiene una línea así para restar lo que ordenas y lo que miden los 16 motores. Con cuatro queda:
'''), code('''orden = [60, 0, 40, 20]
sensor = [59.1, 0.2, 39.7, 19.9]
diferencias = [round(abs(sensor[i] - orden[i]), 1) for i in range(4)]
print(diferencias)
print("La peor es", max(diferencias), "y está en la posición", diferencias.index(max(diferencias)))'''), md('''
La última línea junta dos piezas del apartado §listas: `max` dice cuál es la mayor, e `index`, en qué posición está.

### Con filtro

Un `if` al final deja pasar solo algunos datos. «Para cada `p` de `puntos`, **si** hay dato, guárdalo»:
'''), code('''puntos = [None, [336, 284], None, [310, 115]]
vistos = [p for p in puntos if p is not None]
print(vistos)'''), md('''
### Preguntar por todos: `all` y `any`

`all(...)` («todos») pregunta si **todas** las respuestas son verdaderas; `any(...)` («alguno»), si lo es **al menos una**. Son el `and` y el `or` para una lista entera. Dentro de sus paréntesis puede ir directamente el bucle en una línea, sin corchetes:
'''), code('''diferencias = [0.9, 0.2, 7.8, 0.1]
print("¿Todos a menos de 2 grados?", all(d < 2 for d in diferencias))
print("¿Alguno a más de 5 grados?", any(d > 5 for d in diferencias))
print("¿Cuántos a menos de 2 grados?", sum(d < 2 for d in diferencias))'''), md('''
La última suma respuestas para contarlas: cada `True` vale 1 (apartado §tipos).

### Dos atajos que verás en programas de otros

| Atajo | Qué da en cada vuelta | En lugar de |
|---|---|---|
| `enumerate(lista)` | La posición y el dato | `for i in range(len(lista)):` y después `lista[i]` |
| `zip(una, otra)` | Un dato de cada lista | `una[i]` y `otra[i]` |
'''), code('''motores = ["nudillo", "lado", "medio", "punta"]
for i, motor in enumerate(motores):
    print(i, motor)
for motor, grados in zip(motores, [60, 0, 40, 20]):
    print(motor, "a", grados)'''), md('''
**¿Cuál uso?** La que entiendas mejor. Una lista en una línea es más corta, no más lista. Si para leerla necesitas tres intentos, escríbela con un `for` normal.

> **Para recordar:** `[qué guardo for dato in lista if pregunta]`. Léela empezando por el `for`. `all` pregunta por todos y `any`, por alguno.
'''), *turno('''
Convierte estos ángulos, medidos con muchas cifras, en enteros redondeados. En una sola línea.
''', '''medidos = [59.053, 28.601, 89.77]
redondeados = ...
comprueba(redondeados, [59, 29, 90])''', ['''redondeados = [round(m) for m in medidos]'''],
    "¿Qué guardas de cada dato? `round(m)`. ¿De dónde sale `m`? De `medidos`.",
    "Fíjate en que `28.601` sube a 29: `round` va al entero más cercano, mientras que `int` lo cortaría a 28."), *turno('''
Al revés: escribe con un `for` normal, de tres líneas, lo que hace `grandes = [a for a in angulos if a > 45]`.
''', '''angulos = [10, 80, 40, 90]
grandes = []
...
comprueba(grandes, [80, 90])''', ['''for a in angulos:
    if a > 45:
        grandes.append(a)'''],
    "La lista vacía ya está. Faltan el `for`, el `if` y el `append`, cada uno un nivel más adentro.",
    "Si sabes pasar de una forma a la otra, en los dos sentidos, no se te resistirá ninguna."), md('''
## §anidados. Un bucle dentro de otro: recorrer un dibujo

Dentro de un bucle puede haber otro. **Por cada vuelta del de fuera, el de dentro las da todas**, como las agujas de un reloj: por cada hora, el minutero da la vuelta completa.
'''), lento('''for fila in range(2):
    for columna in range(3):
        print("fila", fila, "columna", columna)'''), md('''
Así se recorre una tabla entera: primero toda la fila 0, de izquierda a derecha; después toda la fila 1. Son 2 × 3 = 6 puntos.

### Buscar una mancha roja en un dibujo

Este dibujo está hecho de letras: `R` es un punto rojo, `A` uno amarillo y el punto, el fondo. Es una lista de textos: uno por fila.
'''), code('''dibujo = ["........",
          "..RR....",
          "..RRR...",
          "...R..A.",
          ".....AAA",
          "........"]
print("Tiene", len(dibujo), "filas y", len(dibujo[0]), "columnas")
print("Fila 1:", dibujo[1])
print("Fila 1, columna 2:", dibujo[1][2])
print("Fila 3, columna 6:", dibujo[3][6])'''), md('''
`dibujo[1][2]` se lee de izquierda a derecha: la fila 1 y, dentro de ella, la letra 2. **Primero la fila, después la columna**, y las dos se cuentan desde 0 y desde arriba a la izquierda.

```text
            columna
             0 1 2 3 4 5 6 7
           0 . . . . . . . .
           1 . . R R . . . .
     fila  2 . . R R R . . .
           3 . . . R . . A .
           4 . . . . . A A A
           5 . . . . . . . .
```

Ahora lo importante. ¿Dónde está el **centro** de la mancha roja? En la media de sus filas y la media de sus columnas. Son dos bucles, un `if` y el patrón de sumar:
'''), code('''suma_filas = 0
suma_columnas = 0
cuantos = 0
for fila in range(len(dibujo)):
    for columna in range(len(dibujo[0])):
        if dibujo[fila][columna] == "R":
            suma_filas = suma_filas + fila
            suma_columnas = suma_columnas + columna
            cuantos = cuantos + 1

print("Puntos rojos:", cuantos)
print("Centro: fila", round(suma_filas / cuantos, 2), "y columna", round(suma_columnas / cuantos, 2))'''), md('''
Compruébalo con el dibujo: el centro cae entre las filas 1 y 2 y casi en la columna 3, en medio de la mancha.

**Acabas de escribir un buscador de yemas.** Es el mismo programa que harás en el tema 0.3 con las fotos de la mano; allí solo cambia la pregunta, «¿es rojo este píxel?». Y es lo que hace `buscar_yema` en el taller, con otras palabras.

¿Por qué entonces el taller no lo escribe así? Por velocidad. Este dibujo tiene 6 × 8 = 48 puntos. Una foto de la mano tiene 360 × 480 = 172 800, y a Python le lleva su tiempo dar tantas vueltas. En el tema 0.3 medirás que así tarda unas 50 veces más que con NumPy, la herramienta del apartado §numpy.

> **Para recordar:** por cada vuelta del bucle de fuera, el de dentro las da todas. `tabla[fila][columna]`: primero la fila. El centro de una mancha es la media de sus posiciones.
'''), *turno('''
Busca el centro de la mancha **amarilla**. El programa es casi igual al de arriba: escribe los dos bucles y el `if` con sus tres líneas.
''', '''suma_filas = 0
suma_columnas = 0
cuantos = 0
...
comprueba(cuantos, 4)
if cuantos > 0:
    comprueba([suma_filas / cuantos, suma_columnas / cuantos], [3.75, 6.0])''', ['''for fila in range(len(dibujo)):
    for columna in range(len(dibujo[0])):
        if dibujo[fila][columna] == "A":
            suma_filas = suma_filas + fila
            suma_columnas = suma_columnas + columna
            cuantos = cuantos + 1'''],
    "Solo cambia la letra que buscas. Intenta escribirlo sin copiar, mirando arriba lo menos posible.",
    "El `if cuantos > 0` del corrector evita dividir entre cero cuando todavía no has encontrado ningún punto. `buscar_yema` hace algo parecido: si hay menos de 5 píxeles, devuelve `None`."), md('''
## §funciones. Funciones: recetas con nombre

Una **función** es una receta guardada con un nombre. Se escribe una vez con `def` y se usa todas las veces que quieras, **llamándola**: su nombre y unos paréntesis. Ya has usado muchas que trae Python: `print`, `len`, `round`… P0.1 está lleno de funciones escritas para el curso: `saludar`, `mover`, `foto`…

Imagínala como una máquina. Por un lado entran datos; por el otro sale un resultado:

```text
                    ┌───────────────┐
   60 , 59.1  ───►  │  diferencia   │  ───►  0.9
   lo que entra     └───────────────┘        lo que sale
  (los parámetros)                           (el return)
```
'''), lento('''def diferencia(orden, sensor):
    resta = abs(orden - sensor)
    return round(resta, 1)

error = diferencia(60, 59.1)
print("Se queda a", error, "grados")'''), md('''
Léela despacio, porque aquí está todo:

- **Paso 1.** La línea del `def` **solo guarda la receta**. No calcula nada.
- **Paso 2.** `diferencia(60, 59.1)` **llama** a la receta. Python deja esa línea a medias y salta adentro.
- **Los pasos con la flecha ↳** ocurren dentro de la función. Tiene sus propias cajas: `orden` se ha llenado con 60 y `sensor` con 59.1, en el mismo orden en que los escribiste.
- **`return`** devuelve el resultado y termina la función.
- **Después**, Python vuelve a la línea que había dejado a medias y guarda en `error` lo que ha salido.

Por eso, al ejecutar la celda del taller, la mano no se mueve: solo se guardan recetas. Se mueve cuando llamas a `saludar()`.

### Los paréntesis son los que la ponen en marcha

Sin paréntesis hablas **de** la receta; con paréntesis, la **ejecutas**.
'''), code('''def saludo_corto():
    print("Hola, soy la mano")

saludo_corto()
saludo_corto()
print(saludo_corto)'''), md('''
La última línea no saluda: escribe algo como `<function saludo_corto at 0x…>`, que significa «esto es una función, guardada en tal sitio de la memoria». Si alguna vez ves algo así en pantalla, casi seguro que te faltan unos paréntesis. Y si una función no necesita datos, se llama igualmente con los paréntesis vacíos, como `foto()`.

### `print` no es `return`

Es la confusión más común con las funciones. `print` **enseña** un dato en pantalla. `return` lo **entrega** a quien ha llamado, para que lo guarde o siga haciendo cuentas. **Adivina antes de ejecutar:** ¿qué guardará cada caja?
'''), code('''def doble_que_muestra(x):
    print(x * 2)

def doble_que_entrega(x):
    return x * 2

a = doble_que_muestra(10)
b = doble_que_entrega(10)
print("a guarda", a)
print("b guarda", b)'''), md('''
Las dos han calculado 20. Pero la primera solo lo enseñó, así que `a` guarda `None`: nada. Es como preguntar la hora: una cosa es que te la enseñen un momento y otra que te den el reloj.

Una función sin `return` devuelve siempre `None`.

### `return` termina la función

En cuanto se ejecuta un `return`, lo que haya debajo ya no se hace. `mover` lo aprovecha para pararse si el dedo o el ángulo no valen: un `return` solo, sin nada detrás, significa «déjalo aquí».
'''), code('''def comprobar(angulo):
    if angulo > 90:
        print("Demasiado: no sigo")
        return
    print("Correcto: sigo adelante con", angulo)

comprobar(120)
comprobar(45)'''), md('''
Lo mismo permite escribir varios `if` seguidos sin `elif`: si el primero hace `return`, a los demás ni se llega. Así está hecha `es_del_color`, en el taller, y así harás tú la función que dice de quién es un color, en el tema 0.3:
'''), code('''def color_del_dedo(dedo):
    if dedo == "indice":
        return "rojo"
    if dedo == "corazon":
        return "verde"
    if dedo == "anular":
        return "magenta"
    return "amarillo"

print(color_del_dedo("corazon"), color_del_dedo("pulgar"))'''), md('''
### Parámetros con valor por defecto, y por su nombre

Un parámetro puede traer un valor ya puesto, con `=` en el `def`. Si al llamar no lo das, se usa ese. Y al llamar puedes escribir el **nombre** del parámetro: así no hace falta acordarse del orden y se entiende qué es cada número.
'''), code('''def con_decimales(numero, decimales=1):
    return round(numero, decimales)

print(con_decimales(59.1234))
print(con_decimales(59.1234, 3))
print(con_decimales(59.1234, decimales=2))'''), md('''
P0.1 lo hace a menudo con las órdenes de las bibliotecas: `mediapy.show_video(fotos, fps=25)`, `mujoco.mj_step(modelo, datos, nstep=500)`. Cada vez que veas un `=` **dentro** de los paréntesis de una llamada, es esto: un parámetro por su nombre, no una caja nueva.

> **Para recordar:** `def` guarda la receta; los paréntesis la ejecutan. Lo que entra son los parámetros; lo que sale, el `return`. `print` enseña, `return` entrega.
'''), *turno('''
Completa la función `media`, que recibe dos números y devuelve su media.
''', '''def media(a, b):
    return ...

comprueba(media(10, 20), 15.0)
comprueba(media(28.6, 59.1), 43.85)''', ['''    return (a + b) / 2'''],
    "La suma repartida entre 2. Recuerda el orden de las operaciones.",
    "Se prueba con dos casos distintos a propósito: con uno solo, una función equivocada podría acertar por casualidad."), *turno('''
Escribe la función `recortar(angulo, tope=90)`: devuelve 0 si el ángulo es negativo, el tope si lo supera, y el propio ángulo en los demás casos.
''', '''def recortar(angulo, tope=90):
    ...

comprueba(recortar(45), 45)
comprueba(recortar(120), 90)
comprueba(recortar(-20), 0)
comprueba(recortar(80, tope=75), 75)''', ['''    if angulo < 0:
        return 0
    if angulo > tope:
        return tope
    return angulo'''],
    "Dos `if` con su `return`, y un último `return` para los demás casos.",
    "También vale en una línea: `return min(max(angulo, 0), tope)`, del apartado §decidir. Mientras no la escribas, el corrector dice que sale `None`: es lo que devuelve una función sin `return`."), *turno('''
Esta función calcula bien, pero algo falla: `velocidad` se queda en `None`. Arréglala.
''', '''def velocidad_media(grados, segundos):
    resultado = grados / segundos

velocidad = velocidad_media(60, 0.5)
comprueba(velocidad, 120.0)''', {"    resultado = grados / segundos": "    resultado = grados / segundos\n    return resultado"},
    "La cuenta se hace dentro… ¿y cómo sale?",
    "Falta `return resultado`. Olvidar el `return` es de los fallos más frecuentes, y Python no avisa."), md('''
## §equipo. Funciones que trabajan en equipo

Un programa grande son funciones pequeñas que se llaman unas a otras. Para leerlo sin perderse hacen falta cuatro ideas más.

### 1. Las cajas de dentro se quedan dentro

**Adivina antes de ejecutar:** ¿qué valdrá `fotos` al final, 3 o 100?
'''), lento('''fotos = 3

def grabar():
    fotos = 100
    return fotos + 1

resultado = grabar()
print(fotos, resultado)'''), md('''
Sigue valiendo 3. La `fotos` de dentro es **otra caja**, que solo existe mientras la función trabaja y desaparece al terminar. Lo único que sale es lo que se devuelve con `return`. Así dos funciones pueden tener cada una su `fotos` sin pisarse; en el taller pasa varias veces.

En cambio, una función sí puede **leer** las cajas de fuera. `foto()`, en el taller, usa `fotografo`, `datos` y `camara`, que se crearon antes que ella.

### 2. Devolver varias cosas a la vez

Separadas por comas en el `return`. Al recogerlas, se reparten en varias cajas. Esta función sale en el tema 0.2: dice cuál es el peor error y en qué posición está.
'''), code('''def peor(diferencias):
    mayor = max(diferencias)
    return mayor, diferencias.index(mayor)

error, donde = peor([0.9, 0.2, 7.8, 0.1])
print("El peor es", error, "en la posición", donde)'''), md('''
### 3. Una función que llama a otra

Una función puede usar otras dentro, y cada una se ocupa de una cosa. A cámara lenta verás dos niveles de flechas: cada llamada entra un escalón y, al terminar, vuelve al anterior.
'''), lento('''def es_valido(angulo, tope):
    return angulo >= 0 and angulo <= tope

def mensaje(angulo):
    if es_valido(angulo, 90):
        return "adelante"
    return "no puedo"

print(mensaje(120))'''), md('''
En el taller hay cadenas así. `mover` llama a `buscar_yema`, y `buscar_yema`, a `es_del_color`. Cuando leas `buscar_yema` no hace falta que pienses en cómo se decide si un píxel es rojo: te fías de `es_del_color`. **Esa es la gracia de las funciones: pensar en una sola cosa cada vez.**

### 4. Una función es un dato

Una función también se puede entregar a otra, como se entrega un número. Se escribe su nombre **sin paréntesis**: no quieres su resultado, sino la receta misma.
'''), code('''def doble(x):
    return x * 2

def cuadrado(x):
    return x ** 2

def aplicar(receta, numeros):
    return [receta(n) for n in numeros]

print(aplicar(doble, [1, 5, 10]))
print(aplicar(cuadrado, [1, 5, 10]))'''), md('''
Dentro de `aplicar`, la caja `receta` guarda una función, y `receta(n)` la ejecuta. En el tema 0.3 harás esto con tu buscador de yemas: `camino_de_la_yema(mi_buscador, "indice")` recibe **tu** función y la usa con cada foto.

### Ya puedes leer el corrector

`comprueba`, el corrector de los ejercicios, es una función normal, y ya conoces casi todas sus piezas; las dos nuevas están en la tabla de abajo. Este es su código de verdad:

```python
CODIGO_DE_COMPRUEBA
```

| Línea | Qué hace |
|---|---|
| `def comprueba(tuyo, esperado):` | Recibe tu respuesta y la correcta |
| `if hasattr(tuyo, "tolist"):` | ¿Es una tabla de NumPy (apartado §numpy)? Entonces la convierte en una lista normal. `hasattr` pregunta si un dato tiene algo con ese nombre |
| `if tuyo is ...:` | ¿Siguen ahí los tres puntos? |
| `elif tuyo == esperado:` | ¿Son iguales? |
| `elif tuyo is None:` | ¿No ha salido nada? |
| `elif str(tuyo) == str(esperado):` | No son iguales, pero ¿se escriben igual? Entonces son de tipos distintos, como `"60"` y `60` |
| `repr(tuyo)` | Lo mismo que `str`, pero enseña las comillas de los textos. Así se distingue `'60'` de `60`, que con `print` se ven iguales |
| `else:` | En cualquier otro caso, no es la respuesta |

Es un `if` con cuatro preguntas encadenadas y nada más. Hace unos cuantos apartados era un jeroglífico.

> **Para recordar:** las cajas de dentro no salen; sale el `return`. `return a, b` devuelve dos cosas. Una función sin paréntesis es un dato que se puede entregar a otra.
'''), *turno('''
Escribe la función `extremos(lista)`, que devuelva dos cosas: el menor y el mayor.
''', '''def extremos(lista):
    return ...

comprueba(extremos([284, 205, 115, 61]), (61, 284))''', ['''    return min(lista), max(lista)'''],
    "Dos valores separados por una coma detrás del `return`.",
    "La respuesta correcta está escrita entre paréntesis porque lo que devuelve un `return` con comas es una **tupla** (apartado §repartir)."), *turno('''
¿Qué escribirá el `print` de este programa? Decídelo sin ejecutarlo y guarda el número en `mi_prediccion`.

```python
def sumar_diez(x):
    x = x + 10
    return x

x = 1
y = sumar_diez(x)
print(x + y)
```
''', '''mi_prediccion = ...

def sumar_diez(x):
    x = x + 10
    return x

x = 1
y = sumar_diez(x)
comprueba(mi_prediccion, x + y)''', ['''mi_prediccion = 12'''],
    "La `x` de dentro de la función y la de fuera son dos cajas distintas.",
    "La de fuera sigue valiendo 1; `y` guarda 11. En total, 12. Quien responde 22 cree que la función ha cambiado la `x` de fuera."), md('''
## §aprender. Un adelanto del tema 3.3: aprender es repetir una corrección

Este es el adelanto más importante del cuaderno. Tómatelo con calma: solo usa piezas que ya conoces.

La mano quiere saber **cuántos grados se dobla su nudillo por cada fila que sube la yema en la foto**. Nadie se lo dice. Tiene tres observaciones, parejas de «la yema subió tantas filas» y «el nudillo se movió tantos grados»:

| Filas que sube la yema | Grados del nudillo |
|---|---|
| 10 | 3,4 |
| 20 | 6,8 |
| 40 | 13,6 |

Su **modelo**, lo que cree sobre sí misma, es una sola multiplicación: grados = `k` × filas. El número `k` empieza en 0, porque al principio no sabe nada. Tú puedes ver que la respuesta es 0,34; la mano, no. Lo que hace es repetir tres cosas: **predecir, ver cuánto falla y corregir un poquito**.

### La primera vuelta, a mano

La corrección es esta línea. Es la «lo nuevo = lo de antes + un cambio» del apartado §variables:

```python
k = k - 0.0002 * error * filas
```

| Observación | Predice `k × filas` | `error` = predicho − real | `k` corregido |
|---|---|---|---|
| (10; 3,4) | 0 × 10 = 0 | 0 − 3,4 = −3,4 | 0 + 0,0002 × 3,4 × 10 = **0,0068** |
| (20; 6,8) | 0,0068 × 20 = 0,136 | −6,664 | 0,0068 + 0,0002 × 6,664 × 20 = **0,033456** |
| (40; 13,6) | 0,033456 × 40 = 1,338 | −12,262 | 0,033456 + 0,0002 × 12,262 × 40 = **0,1316** |

- El error sale **negativo**: la mano se queda corta. Restar un número negativo es sumar, así que `k` **sube**. Si se pasara de largo, el error sería positivo y `k` bajaría. La cuenta corrige sola en el sentido bueno.
- Se multiplica por `filas` porque, cuanto más se ha movido la yema en esa observación, más responsable es `k` del error. En el tema 3.3 verás de dónde sale exactamente.
- `0.0002` es el **tamaño del paso**: cuánto se fía de cada corrección.

Ahora, quince vueltas:
'''), code('''observaciones = [(10, 3.4), (20, 6.8), (40, 13.6)]   # (filas que sube la yema, grados del nudillo)

def predecir(k, filas):
    return k * filas

k = 0.0                     # al principio, la mano no sabe nada
errores_por_vuelta = []
for vuelta in range(15):
    error_total = 0
    for filas, grados in observaciones:
        error = predecir(k, filas) - grados
        k = k - 0.0002 * error * filas      # corregir un poquito, en contra del error
        error_total = error_total + abs(error)
    errores_por_vuelta.append(error_total)
    print(f"vuelta {vuelta:2d}: k = {k:.4f} grados por fila | error total {error_total:.3f}")'''), md('''
La vuelta 0 termina con `k` en 0,1316: la que acabas de hacer a mano. Después sigue subiendo hasta **0,34 grados por fila**, y el error baja hasta casi cero. **La mano ha aprendido un número que nadie le ha dicho**, solo con observaciones y una corrección repetida.

| Línea | Qué hace | Apartado |
|---|---|---|
| `def predecir(k, filas):` | El modelo: una función con un número ajustable, `k` | §funciones |
| `for vuelta in range(15):` | Quince repasos de todas las observaciones | §bucles |
| `for filas, grados in observaciones:` | Cada pareja, repartida en dos cajas | §repartir |
| `error = predecir(k, filas) - grados` | Cuánto se equivoca, con su signo | §numeros |
| `k = k - 0.0002 * error * filas` | La corrección | §variables |
| `error_total = error_total + abs(error)` | El patrón de sumar, con los errores sin signo | §patrones |

Una red neuronal aprende exactamente así. La diferencia es que no tiene un solo `k`, sino miles o millones, y la corrección de cada uno se calcula con derivadas, que verás en el tema 3.3.

### ⚠️ Rómpelo

Cambia `0.0002` por `0.005` y vuelve a ejecutar. El paso es tan grande que las correcciones se pasan de largo: cada vuelta acaba más lejos que la anterior y `k` se descontrola. Es una de las averías que aprenderás a reconocer en el tema 3.11. Después **déjalo otra vez en `0.0002`** y ejecuta: lo que sigue usa esos resultados.

> **Para recordar:** aprender = predecir, medir el error y corregir un poquito, muchas veces. El tamaño del paso importa: demasiado pequeño, no llegas; demasiado grande, te descontrolas.
'''), *turno('''
La yema ha subido 30 filas. Usa la función `predecir` y el `k` que ha aprendido la mano para saber cuántos grados se ha doblado el nudillo. Redondea a un decimal.
''', '''grados = ...
comprueba(grados, 10.2)''', ['''grados = round(predecir(k, 30), 1)'''],
    "Llama a la función con sus dos parámetros, el `k` aprendido y las filas, y mete esa llamada dentro de `round(..., 1)`.",
    "Con 30 filas nunca había practicado, y aun así acierta: ha aprendido una **regla**, no una lista de casos. Es justo lo que le pediremos a las redes. Si no te sale 10.2, mira si `k` se quedó descontrolado al romperlo."), md('''
## §errores. Leer los errores sin miedo

Un error no es un desastre: es Python diciéndote qué no ha entendido. Las celdas de este apartado fallan **a propósito**.

Cuando salga uno, haz siempre lo mismo:

1. **Baja a la última línea.** Dice el tipo de error y una explicación, en inglés.
2. **Busca la flecha** `---->`. Señala la línea donde Python se ha parado.
3. **Mira esa línea y la de encima.** Muchas veces la causa está justo antes.

### ⚠️ `NameError`: ese nombre no existe
'''), code('''angulo_medido = 59.1
print(angulo_mediddo)''', falla=True), md('''
«El nombre `angulo_mediddo` no está definido». Es una errata: hay una `d` de más. La otra causa típica es no haber ejecutado la celda donde se creaba la caja.

### ⚠️ `TypeError`: con ese tipo de dato no se puede
'''), code('''print("Ángulo: " + 60)''', falla=True), md('''
«Solo puedo pegar un texto con otro texto, no con un entero». Se arregla con `str(60)`, con una f-string o separando con una coma en el `print`.
'''), code('''punto = None
print(punto[0])''', falla=True), md('''
`'NoneType' object is not subscriptable`: has pedido una posición a algo que es `None`. En robótica es el error estrella: la cámara no ha visto la yema y el programa pregunta igualmente en qué columna está. Por eso el código comprueba antes `if punto:`.

### ⚠️ `IndexError`: esa posición no existe
'''), code('''angulos = [0, 30, 60, 90]
print(angulos[4])''', falla=True), md('''
«La posición se sale de la lista». Hay 4 datos, en las posiciones 0 a 3.

### ⚠️ `KeyError`: esa clave no está en el diccionario
'''), code('''TOPES = {"indice": 90, "pulgar": 75}
print(TOPES["índice"])''', falla=True), md('''
Parece que sí está… pero la tilde cuenta: `"índice"` e `"indice"` son textos distintos. Por eso `mover` quita las tildes antes de buscar.

### ⚠️ `ValueError`: el tipo vale, el contenido no
'''), code('''print(float("59,1"))''', falla=True), md('''
A `float` sí se le puede dar un texto, pero este lleva una coma, y Python espera un punto.

### ⚠️ `AttributeError`: eso no tiene esa orden
'''), code('''angulos = [0, 30, 60]
angulos.add(90)''', falla=True), md('''
«Una lista no tiene ninguna orden `add`». Se llama `append`. Cuando veas `'NoneType' object has no attribute…`, es el problema de antes: tienes `None` donde esperabas otra cosa.

### ⚠️ `ZeroDivisionError`: dividir entre cero
'''), code('''suma_filas = 0
cuantos = 0
print(suma_filas / cuantos)''', falla=True), md('''
Pasa al calcular la media de una lista vacía: por ejemplo, el centro de una yema que no se ve.

### ⚠️ `SyntaxError` e `IndentationError`: está mal escrito

En estos dos, Python **ni siquiera empieza** a ejecutar la celda. En lugar de la flecha sale un acento `^`, debajo del sitio exacto donde se ha perdido.
'''), code('''if 5 > 3
    print("sí")''', falla=True), code('''for dedo in ["indice", "pulgar"]:
print(dedo)''', falla=True), md('''
En el primero faltan los dos puntos: `expected ':'`. En el segundo falta el sangrado: `expected an indented block`. Si te dejas un paréntesis sin cerrar, el mensaje es `'(' was never closed`, «este paréntesis no se ha cerrado nunca». Si son unas comillas, `unterminated string literal`, «texto sin terminar».

### ⚠️ `ModuleNotFoundError`: falta una biblioteca
'''), code('''import biblioteca_que_no_existe''', falla=True), md('''
Las bibliotecas son el tema del apartado §bibliotecas. Este error significa que no está instalada, o que has elegido otro *kernel*, uno que no es el del curso.

### ⚠️ Un error dentro de una función

El mensaje es más largo, porque Python cuenta **todo el camino** que llevaba.
'''), code('''def centro(filas):
    return sum(filas) / len(filas)

def informe(filas):
    print("Centro:", centro(filas))

informe([])''', falla=True), md('''
Hay tres trozos, uno por nivel. **Se lee de abajo arriba:**

```text
 informe([])                       ③ …y a informe la llamaste tú, aquí
    └─► print(..., centro(filas))  ② a centro la llamó informe…
            └─► sum / len          ① aquí ha explotado: division by zero
```

La línea donde explota no siempre es la culpable. Aquí `centro` está bien; el problema es que alguien le dio una lista vacía. Con las bibliotecas ocurre mucho: salen diez trozos de código ajeno, y el tuyo es uno de ellos. **Busca tus líneas** y empieza por ahí.

### La tabla de errores

| Error | Qué significa | Qué mirar |
|---|---|---|
| `NameError` | Ese nombre no existe | Erratas; ¿ejecutaste la celda que lo crea? |
| `TypeError` | Ese tipo no admite esa operación | ¿Texto con número? ¿Algo es `None`? |
| `IndexError` | Esa posición no existe | Se cuenta desde 0 |
| `KeyError` | Esa clave no está | Erratas y tildes en la clave |
| `ValueError` | El tipo vale, pero el contenido no | Comas decimales; cuántos datos repartes |
| `AttributeError` | Eso no tiene esa orden o ese dato | El nombre de la orden; ¿es `None`? |
| `ZeroDivisionError` | Has dividido entre cero | ¿Una lista vacía? |
| `SyntaxError` | Está mal escrito | Dos puntos, paréntesis, comillas |
| `IndentationError` | El sangrado está mal | Cuatro espacios dentro de `if`, `for` y `def` |
| `ModuleNotFoundError` | Falta una biblioteca | ¿Está instalada? ¿Es el *kernel* del curso? |

### Cuando no hay error, pero el resultado está mal

Son los peores, porque nada avisa. El método es siempre el mismo:

1. **Ten un caso del que ya sepas la respuesta**, pequeño y hecho a mano.
2. **Mira por dentro.** Pon algún `print` en medio, o ejecuta la celda con `%%camara_lenta`.
3. **Busca el primer sitio** donde un número deja de ser el que esperabas. El fallo está justo antes.
4. **Cambia una sola cosa** cada vez, y vuelve a probar.

> **Para recordar:** última línea, flecha, y de abajo arriba. Un error que avisa es un amigo; el peligroso es el que no avisa.
'''), *turno('''
Este programa tiene **tres** errores. Ejecútalo, lee el mensaje, arregla uno y repite. Tiene que contar cuántos ángulos pasan de 45.
''', '''angulos = [10, 80, 40, 90]
cuantos = 0
for angulo in angulos
    if angulo > "45":
        cuantos = cuanto + 1
comprueba(cuantos, 2)''', {"for angulo in angulos": "for angulo in angulos:", '    if angulo > "45":': "    if angulo > 45:", "        cuantos = cuanto + 1": "        cuantos = cuantos + 1"},
    "El primero es de escritura, el segundo de tipos y el tercero de nombres. Python solo enseña uno cada vez.",
    "Faltaban los dos puntos del `for`; `\"45\"` era un texto y no se puede comparar con un número; y `cuanto` no existe, es `cuantos`. Arreglar uno y que aparezca otro no es ir a peor: es avanzar.", falla=True), *turno('''
Este no da ningún error, pero la media sale mal: tendría que dar 20. Ponle `%%camara_lenta` en la primera línea si no lo ves.
''', '''datos_de_prueba = [10, 20, 30]
suma = 0
for i in range(1, len(datos_de_prueba)):
    suma = suma + datos_de_prueba[i]
media = suma / len(datos_de_prueba)
comprueba(media, 20.0)''', {"for i in range(1, len(datos_de_prueba)):": "for i in range(len(datos_de_prueba)):"},
    "¿Por qué posición empieza el bucle?",
    "`range(1, ...)` se salta la posición 0, así que el 10 no se suma. Es el paso 1 del método: con tres datos fáciles, sabes que la media es 20 sin ordenador."), md('''
## §repaso. De la idea al programa

Leer código es la mitad del oficio. La otra mitad es **pasar de una idea a un programa**, y nadie lo hace de un tirón. Se hace por partes, probando cada una. Vamos a construir uno juntos.

**El encargo.** La cámara ha seguido la yema en cinco fotos y ha apuntado en qué fila la veía. En una no se veía. Queremos saber **cuántas filas ha recorrido en total** y **cuál fue el salto más grande** entre dos fotos.

### Paso 1. Decirlo con palabras, sin código

Coge un caso pequeño y resuélvelo a mano, fijándote en lo que haces:

```text
 lo que hay:        284   205   (nada)   115    61
 quito el hueco:    284   205    115     61
 saltos:                79     90     54
 total:             79 + 90 + 54 = 223        el mayor: 90
```

Ya tienes la receta: **quitar huecos → calcular saltos → sumar y buscar el mayor**. Y también la respuesta correcta, para comprobar el programa.

### Paso 2. La primera parte, y mirarla
'''), code('''filas = [284, 205, None, 115, 61]
vistas = [f for f in filas if f is not None]
print(vistas)'''), md('''
Bien: sin huecos. No sigas adelante hasta ver que cada parte hace lo que toca.

### Paso 3. La segunda parte

Un salto es la diferencia entre una fila y **la anterior**. En la posición `i`, la anterior es la `i - 1`. La primera fila no tiene anterior, así que se empieza en la posición 1: `range(1, len(vistas))`.
'''), lento('''vistas = [284, 205, 115, 61]
saltos = []
for i in range(1, len(vistas)):
    salto = abs(vistas[i] - vistas[i - 1])
    saltos.append(salto)'''), md('''
Salen 79, 90 y 54: los mismos que a mano.

### Paso 4. Juntarlo en una función

Cuando funciona, se envuelve en una función. Así se podrá usar con cualquier recorrido. El texto entre comillas triples que va debajo del `def` es una nota que explica para qué sirve; los programadores la llaman *docstring*.
'''), code('''def recorrido(filas):
    """Devuelve cuántas filas ha recorrido la yema y su salto más grande."""
    vistas = [f for f in filas if f is not None]
    saltos = [abs(vistas[i] - vistas[i - 1]) for i in range(1, len(vistas))]
    return sum(saltos), max(saltos)

total, mayor = recorrido([284, 205, None, 115, 61])
print("Recorrido total:", total, "filas | salto mayor:", mayor)'''), md('''
### Paso 5. Probar los casos raros

¿Y si la yema no se mueve? ¿Y si solo se ve en una foto? Con una sola no hay ningún salto, y `max` de una lista vacía da error. Los programas fallan en los **casos raros**, así que conviene pensarlos antes:
'''), code('''def recorrido(filas):
    """Devuelve cuántas filas ha recorrido la yema y su salto más grande."""
    vistas = [f for f in filas if f is not None]
    if len(vistas) < 2:
        return 0, 0
    saltos = [abs(vistas[i] - vistas[i - 1]) for i in range(1, len(vistas))]
    return sum(saltos), max(saltos)

print(recorrido([284, 205, None, 115, 61]))
print(recorrido([284, 284, 284]))
print(recorrido([284]))
print(recorrido([None, None]))'''), md('''
**Eso es programar:** decirlo con palabras, resolver a mano un caso pequeño, hacerlo por partes mirando cada una, envolverlo en una función y probar los casos raros. Los programas del curso están hechos así, aunque tú los veas ya terminados.

> **Para recordar:** primero con palabras y a mano; después, por partes. No sigas hasta que la parte anterior funcione.
'''), *turno('''
Ahora tú, con todo lo de la parte 1. Escribe `informe(ordenes, medidas)`, que recibe dos listas igual de largas y devuelve **dos cosas**: la media de los errores, redondeada a 2 decimales, y la **orden** que tuvo el error más grande. El error es la diferencia sin signo entre la orden y la medida.

Con las medidas de abajo, los errores son 1.5, 1.4, 0.9 y 0.2: su media es 1.0, y el mayor es el de la orden 0.
''', '''def informe(ordenes, medidas):
    ...

comprueba(informe([0, 30, 60, 90], [-1.5, 28.6, 59.1, 89.8]), (1.0, 0))
comprueba(informe([10, 20], [10, 25]), (2.5, 20))''', ['''    errores = [abs(ordenes[i] - medidas[i]) for i in range(len(ordenes))]
    media = round(sum(errores) / len(errores), 2)
    peor = errores.index(max(errores))
    return media, ordenes[peor]'''],
    "Tres partes. Primero, la lista `errores`, recorriendo las posiciones. Después, la media con `sum` y `len`. Y al final, la posición del mayor con `errores.index(max(errores))`, que sirve para sacar la orden.",
    "Si te ha costado, es normal: es el ejercicio más difícil de la parte 1. Escríbela otra vez mañana, sin mirar."), md('''
**Fin de la parte 1.** Ya conoces el idioma. Lo que queda es conocer las herramientas que otros han escrito con él.
''')]

for celda in CELDAS:
    celda["source"] = "".join(celda["source"]).replace("CODIGO_DE_COMPRUEBA", COMPRUEBA).splitlines(True)
