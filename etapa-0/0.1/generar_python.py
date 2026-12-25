"""Genera el cuaderno Py0.1, Python desde cero para entender P0.1.
Uso, desde la carpeta del curso:  python etapa-0/0.1/generar_python.py etapa-0/0.1

El código del taller se toma de generar_cuadernos.py, para que sea siempre
exactamente el mismo que el de P0.1."""
import re
import sys
from pathlib import Path

OUT = sys.argv[1]
fuente = (Path(__file__).parent / "generar_cuadernos.py").read_text(encoding="utf-8")
g = {"sys": sys}
exec(fuente.split("# ============================================================ P0.1")[0].replace("OUT = sys.argv[1]", "OUT = None"), g)
TALLER, P_EXTRA, md, code, save = g["TALLER"], g["P_EXTRA"], g["md"], g["code"], g["save"]


def trozos_del_taller():
    """Parte el taller en trozos: un trozo por bloque (A, B, ...) y uno por función."""
    texto = "\n".join(l for l in (TALLER + P_EXTRA).splitlines() if not l.startswith("#@title"))
    trozos, actual, clave = [], [], None

    def cerrar():
        if actual and any(l.strip() for l in actual):
            trozos.append((clave, "\n".join(actual).strip("\n")))

    for linea in texto.splitlines():
        m = re.match(r"# --- ([A-G])\. ", linea)
        f = re.match(r"def (\w+)\(", linea)
        if m:
            cerrar()
            actual, clave = [linea], m.group(1)
        elif f:
            cerrar()
            actual, clave = [linea], f.group(1)
        elif linea.startswith("print(") and clave != "final":
            cerrar()
            actual, clave = [linea], "final"
        else:
            actual.append(linea)
    cerrar()
    return trozos


# ---------------------------------------------------------------------------
# Parte 1: Python desde cero
# ---------------------------------------------------------------------------
PARTE_1 = [md('''
# Py0.1 · Python desde cero, para entender P0.1

**Etapa 0, el taller. Cuaderno de Python.** Va en paralelo a P0.1. Este cuaderno no mueve la mano hasta la tercera parte: primero aprenderás el idioma en el que está escrita.

## Para qué sirve este cuaderno

Al abrir P0.1 hay una celda, «Preparar el taller», con unas 200 líneas de código. Asusta, y es normal. Este cuaderno existe para que **al terminarlo puedas leer cada una de esas líneas y decir qué hace**.

Está en tres partes:

| Parte | Qué aprendes | Necesita la mano |
|---|---|---|
| 1. Python desde cero | Las piezas del idioma: escribir en pantalla, números, cajas con nombre, textos, listas, diccionarios, decisiones, repeticiones y recetas | No |
| 2. Las herramientas | Qué es una biblioteca, qué es un objeto y cómo se usan NumPy, las imágenes y las gráficas | No |
| 3. El taller línea a línea | Se ejecuta la celda del taller de P0.1 **trozo a trozo**, y cada trozo se explica línea por línea y se prueba | Sí |

Cómo usarlo:

1. Lee P0.1 por encima, sin preocuparte por el código.
2. Estudia este cuaderno despacio. Ejecuta todas las celdas, en orden.
3. Antes de ejecutar una celda, **intenta adivinar qué va a salir**. Equivocarse está bien: es como más se aprende.
4. Cambia los números y los textos de las celdas y vuelve a ejecutarlas. No se rompe nada: como mucho sale un error, y aprenderás a leerlo en el apartado 13.
5. Vuelve a P0.1 y léelo otra vez. Esta vez entenderás el código.

Calcula entre cinco y siete horas, mejor en varios días. Al final tienes una prueba con cinco ejercicios, una chuleta con todo lo aprendido y un mapa de adónde te lleva cada pieza.

## Por qué Python, y por qué tan a fondo

Python es el idioma en el que hoy se investiga y se enseña a aprender a los robots. El simulador MuJoCo, las bibliotecas de redes neuronales y casi todos los ejemplos que encontrarás en internet se usan desde Python. A lo largo del curso no vas a escribir programas enormes. Vas a escribir muchos programas cortos para mover la mano, mirarla, medir lo que pasa y dejar que aprenda. Para eso necesitas leer y escribir Python con soltura, igual que se necesita leer con soltura para estudiar cualquier otra cosa.

Por eso cada apartado empieza con un recuadro **«Para qué te servirá»**. Te cuenta la idea de fondo de esa herramienta y los temas concretos del curso donde volverás a usarla, con su número del índice. No hace falta que entiendas ahora todo lo que nombra: está para que sepas **por qué** merece la pena aprender cada pieza, y para que, cuando llegues a esos temas, la reconozcas. En tres sitios hay además **un adelanto**: un trocito de un tema futuro que ya puedes ejecutar con lo que sabes.
'''), md('''
## 0. Cómo funciona una celda

Este cuaderno está hecho de **celdas**. Las de texto, como esta, se leen. Las de código tienen un botón ▶ a la izquierda: al pulsarlo, el ordenador ejecuta lo que hay dentro y escribe el resultado debajo. También puedes pulsar **Mayúsculas + Intro** con el cursor dentro de la celda.

Tres cosas que conviene saber desde el principio:

- **El cuaderno tiene memoria.** Lo que guardas en una celda sigue ahí para las siguientes. Por eso hay que ejecutarlas en orden: si te saltas una, las de después pueden fallar.
- **El número entre corchetes**, `[1]`, `[2]`…, que aparece junto a cada celda dice en qué orden se han ejecutado.
- **Si todo se lía**, reinicia: en Colab, menú *Entorno de ejecución → Reiniciar sesión*; en Jupyter, *Kernel → Restart*. El cuaderno olvida todo y puedes empezar de arriba.

Prueba ahora con la primera celda de código:
'''), code('''print("Hola. Soy tu primer programa.")'''), md('''
## 1. Escribir en pantalla: `print`

`print` significa «imprimir»: escribe en pantalla lo que pongas entre los paréntesis. Es la orden que más vas a ver, porque es la manera que tiene el programa de contarte cosas.

Lo que va entre comillas es un **texto**: Python lo escribe tal cual. Lo que va sin comillas, Python lo calcula primero:
'''), code('''print("2 + 3")
print(2 + 3)'''), md('''
La primera línea escribe los cinco caracteres `2 + 3`; la segunda hace la suma y escribe `5`.

`print` admite varias cosas separadas por comas, y las escribe en la misma línea con un espacio entre ellas. P0.1 lo usa todo el rato, como en `print("Ese dedo admite de 0 a", TOPES[dedo], "grados.")`.
'''), code('''print("La mano tiene", 4, "dedos y", 16, "motores")
print()
print("La línea de arriba estaba vacía: print() sin nada deja una línea en blanco")'''), md('''
### Comentarios: notas para personas

Todo lo que va detrás de una almohadilla `#` es un **comentario**: Python lo ignora. Sirve para dejar notas a quien lee el código. En el taller de P0.1, las líneas como `# --- C. Construir la mano ---` son comentarios que hacen de títulos.
'''), code('''# Esta línea entera es un comentario: no hace nada
print("Esto sí se escribe")   # y esto de aquí tampoco hace nada'''), md('''
## 2. Números y cuentas

Python es una calculadora muy potente. Los signos son estos:

| Signo | Qué hace | Ejemplo | Resultado |
|---|---|---|---|
| `+` | sumar | `7 + 2` | `9` |
| `-` | restar | `7 - 2` | `5` |
| `*` | multiplicar (el asterisco) | `7 * 2` | `14` |
| `/` | dividir | `7 / 2` | `3.5` |
| `//` | dividir y quedarse con la parte entera | `7 // 2` | `3` |
| `%` | el resto de la división | `7 % 2` | `1` |
| `**` | elevar a una potencia | `2 ** 3` | `8` |

**Ojo con los decimales:** Python usa el **punto** como separador decimal, a la inglesa: `3.5`, no `3,5`. La coma sirve para separar cosas, como en `print`.
'''), code('''print(7 + 2, 7 - 2, 7 * 2, 7 / 2)
print(7 // 2, 7 % 2, 2 ** 3)
print("Pasos de 2 milésimas en un segundo:", 1 / 0.002)'''), md('''
### El orden de las operaciones

Como en el colegio: primero potencias, después multiplicaciones y divisiones, y al final sumas y restas. Los **paréntesis** mandan sobre todo.
'''), code('''print(2 + 3 * 4)
print((2 + 3) * 4)'''), md('''
### Tres órdenes con números que salen en P0.1

| Orden | Qué hace | Ejemplo | Resultado |
|---|---|---|---|
| `round(x)` | Redondea al entero más cercano | `round(9.7)` | `10` |
| `abs(x)` | El valor absoluto: quita el signo menos | `abs(-1.4)` | `1.4` |
| `max(...)` y `min(...)` | El mayor y el menor | `max(3, 8, 5)` | `8` |
'''), code('''print(round(9.7), round(0.4 * 25), abs(-1.4), abs(1.4), max(3, 8, 5), min(3, 8, 5))'''), md('''
`round(0.4 * 25)` sale en `dejar_pasar`, en el taller: 0,4 segundos a 25 fotos por segundo son 10 fotos.

**Una rareza que conviene conocer.** Los ordenadores guardan los decimales en binario, y algunos no caben exactos. Por eso a veces sale una cola de cifras inesperada:
'''), code('''print(0.1 + 0.2)'''), md('''
No es un fallo de tu programa: pasa en todos los lenguajes. C0.2 lo explica. Por eso P0.1 escribe los resultados con una orden propia, `con_coma`, que redondea y pone coma decimal (apartado 22).

## 3. Variables: cajas con nombre

Una **variable** es una caja con un nombre en la que se guarda un dato para usarlo después. Se crea con el signo `=`:
'''), code('''angulo = 60
print(angulo)
print(angulo + 10)'''), md('''
**El `=` de Python no significa «es igual a».** Significa «**guarda** lo de la derecha en la caja de la izquierda». Se lee de derecha a izquierda: primero se calcula lo de la derecha y después se guarda.

Por eso esta línea, que en matemáticas sería absurda, en Python es normalísima. Sale en el hito de P0.1:
'''), code('''fallos = 0
fallos = fallos + 1
fallos = fallos + 1
print("Fallos contados:", fallos)'''), md('''
Paso a paso: la caja `fallos` empieza con 0. En la segunda línea, Python calcula `fallos + 1`, que es 0 + 1 = 1, y lo guarda otra vez en `fallos`. En la tercera, 1 + 1 = 2.

### Normas para los nombres

- Letras sin tildes ni eñes, números y el guion bajo `_`. Sin espacios: `mi_angulo`, no `mi angulo`.
- No pueden empezar por un número.
- **Mayúsculas y minúsculas son distintas:** `angulo` y `Angulo` son dos cajas diferentes.
- Por costumbre, los nombres en MAYÚSCULAS, como `PASOS_POR_FOTO` o `TOPES` en el taller, son datos que no deberían cambiar: ajustes fijos. Python no lo impide; es un aviso para las personas.

Elige nombres que digan lo que guardan. `angulo_real` se entiende; `x2` no.

## 4. Textos

Un texto, que los programadores llaman *string*, va entre comillas, dobles `"..."` o simples `'...'`, da igual cuáles mientras abran y cierren las mismas.

### Pegar textos

El `+` entre dos textos los **pega**. Un número no se puede pegar a un texto directamente: antes hay que convertirlo con `str()`. Es lo que hace `tres_formas` en P0.1 para escribir los títulos de las fotos:
'''), code('''angulo = 30
titulo = "orden " + str(angulo) + " grados"
print(titulo)
print(len(titulo), "caracteres")'''), md('''
`len` dice cuántos caracteres tiene un texto, espacios incluidos. Más adelante verás que también cuenta lo que hay en una lista.

En el taller pasa algo parecido con los nombres de los motores: `MOTORES[dedo] + "_act"` pega `"if_mcp"` y `"_act"` para formar `"if_mcp_act"`, el nombre que MuJoCo da al motor del nudillo del índice (apartado 22).

### Órdenes que lleva dentro un texto

Un texto trae sus propias órdenes, llamadas **métodos**. Se escriben detrás del texto, con un punto:

| Método | Qué hace | Ejemplo | Resultado |
|---|---|---|---|
| `.lower()` | Todo a minúsculas | `"Índice".lower()` | `"índice"` |
| `.upper()` | Todo a mayúsculas | `"pulgar".upper()` | `"PULGAR"` |
| `.strip()` | Quita los espacios del principio y del final | `"  pulgar ".strip()` | `"pulgar"` |
| `.replace(a, b)` | Cambia cada `a` por `b` | `"3.5".replace(".", ",")` | `"3,5"` |

Se pueden **encadenar**: cada método trabaja sobre el resultado del anterior, de izquierda a derecha. La primera línea de `mover`, en P0.1, hace exactamente esto, para que no importe si escribes «Índice», «índice » o «indice»:
'''), code('''dedo = "  Índice "
print("[" + dedo + "]")
dedo = dedo.lower().strip().replace("í", "i").replace("ó", "o")
print("[" + dedo + "]")'''), md('''
Los corchetes de la celda solo están para que veas dónde empiezan y acaban los espacios.

### Textos con huecos: las *f-strings*

Si pones una `f` justo antes de las comillas, puedes meter dentro del texto, entre llaves `{}`, cualquier variable o cuenta. Python la sustituye por su valor:
'''), code('''dedo = "pulgar"
angulo = 40
print(f"El {dedo} va a {angulo} grados, la mitad de {angulo * 2}")'''), md('''
Además, detrás de dos puntos dentro de las llaves se puede decir **cómo** escribir el número. P0.1 usa tres formatos:

| Formato | Qué significa | Ejemplo | Resultado |
|---|---|---|---|
| `{x:.2f}` | Con 2 decimales | `f"{3.14159:.2f}"` | `3.14` |
| `{x:>8}` | Ocupar 8 caracteres, pegado a la derecha | `f"{'hola':>8}"` | `    hola` |
| `{x:3d}` | Número entero ocupando 3 caracteres | `f"{7:3d}"` | `  7` |

Los dos últimos sirven para que las tablas que escribe P0.1 salgan con las columnas alineadas.
'''), code('''print(f"|{3.14159:.2f}|{'hola':>8}|{7:3d}|")
for nombre, fila in [("índice", 284), ("pulgar", 61)]:
    print(f"{nombre:>8}: fila {fila:3d}")'''), md('''
(La segunda parte de la celda usa un bucle `for`, que verás en el apartado 11. De momento fíjate solo en cómo quedan alineadas las columnas.)

## 5. Tipos de datos

Cada dato es de un **tipo**, y el tipo decide qué se puede hacer con él. `type()` dice de qué tipo es:
'''), code('''print(type(60))
print(type(59.1))
print(type("pulgar"))
print(type(True))
print(type(None))'''), md('''
| Tipo | Nombre en Python | Ejemplos | Para qué |
|---|---|---|---|
| Entero | `int` | `60`, `-15`, `0` | Contar: pasos, fotos, filas |
| Decimal | `float` | `59.1`, `0.002` | Medir: ángulos, segundos |
| Texto | `str` | `"pulgar"` | Nombres y mensajes |
| Verdadero o falso | `bool` | `True`, `False` | Respuestas a preguntas (apartado 9) |
| Nada | `NoneType` | `None` | «No hay dato». `buscar_yema` lo devuelve cuando no ve la yema |

Para convertir de un tipo a otro: `int()`, `float()` y `str()`. P0.1 los usa varias veces:
'''), code('''print(int(59.87))
print(float("2.5") + 1)
print(str(60) + " grados")'''), md('''
`int()` **corta** los decimales, no redondea: `int(59.87)` es 59. Para redondear se usa `round()`.

## 6. Listas: muchos datos en una caja

Una **lista** guarda varios datos en orden, entre corchetes y separados por comas:
'''), code('''angulos = [0, 30, 60, 90]
print(angulos)
print("Hay", len(angulos), "ángulos")'''), md('''
### Pedir un dato por su posición

Cada dato tiene una **posición**, y **se empieza a contar desde 0**: el primero está en la posición 0, el segundo en la 1… Es la regla que más errores provoca al principio. Los números negativos cuentan desde el final: `-1` es el último.
'''), code('''angulos = [0, 30, 60, 90]
print(angulos[0])
print(angulos[1])
print(angulos[-1])'''), md('''
```text
lista:        [  0,  30,  60,  90 ]
posición:        0    1    2    3
desde el final: -4   -3   -2   -1
```

P0.1 usa mucho esto. `punto[0]` es la columna de una yema y `punto[1]` su fila; `fotos[-1]` es la última foto de un vídeo; `filas[-1]`, la última fila medida.

### Cambiar, añadir y juntar
'''), code('''fotos = []
print("Al principio:", fotos)
fotos.append("foto 1")
fotos.append("foto 2")
print("Tras dos append:", fotos)
fotos = fotos + ["foto 3", "foto 4"]
print("Tras sumar otra lista:", fotos)
fotos[0] = "foto nueva"
print("Tras cambiar la primera:", fotos)'''), md('''
| Qué escribes | Qué hace |
|---|---|
| `[]` | Una lista vacía |
| `lista.append(x)` | Añade `x` al final. Es un método, como los de los textos |
| `lista + otra` | Una lista nueva con las dos pegadas |
| `lista[0] = x` | Cambia el dato de la posición 0 |
| `len(lista)` | Cuántos datos tiene |
| `max(lista)`, `min(lista)` | El mayor y el menor |
| `x in lista` | ¿Está `x` en la lista? Responde `True` o `False` |

`dejar_pasar`, en el taller, empieza con `fotos = []` y hace `fotos.append(foto())` cada vez que saca una foto. Y `saludar` va pegando vídeos con `fotos = fotos + dejar_pasar(0.4)`.

### Rebanadas: un trozo de la lista

`lista[a:b]` da los datos desde la posición `a` hasta **antes** de la `b`. Si no pones `a`, empieza al principio; si no pones `b`, llega hasta el final. Esto es básico para trabajar con fotos (apartado 16).
'''), code('''letras = ["a", "b", "c", "d", "e", "f"]
print(letras[1:4])
print(letras[:2])
print(letras[3:])
print(letras[::2])'''), md('''
El último, `[::2]`, añade un tercer número: el **salto**. Toma de dos en dos. La lupa de P0.1 lo usa para dibujar una rejilla.

## 7. Repartir una lista en varias cajas

Si una lista tiene dos datos, puedes guardarlos en dos cajas de una vez, separando los nombres con una coma. Se llama **desempaquetar**, y sale muchísimo en P0.1:
'''), code('''punto = [336, 284]
c, f = punto
print("columna:", c, "| fila:", f)'''), md('''
`c, f = punto` guarda el primer dato en `c` y el segundo en `f`. Tiene que haber tantos nombres como datos.

Con la misma idea se crean varias cajas a la vez, como hace `seguir_con_la_camara`:
'''), code('''tiempos, angulos, filas = [], [], []
print(tiempos, angulos, filas)'''), md('''
### Tuplas

A veces verás datos entre **paréntesis** en lugar de corchetes: `(-120, 50)`. Es una **tupla**: como una lista, pero que no se puede cambiar después de creada. Para leerla y desempaquetarla funciona igual. `presentar_mano` guarda así dónde poner cada letrero.
'''), code('''desplazamiento = (-120, 50)
dc, df = desplazamiento
print(dc, df, desplazamiento[0])'''), md('''
## 8. Diccionarios: datos con nombre

Una lista se consulta por **posición**. Un **diccionario** se consulta por **nombre**, como un diccionario de papel: buscas la palabra y te da su significado. Va entre llaves, con parejas `clave: valor`:
'''), code('''TOPES = {"indice": 90, "corazon": 90, "anular": 90, "pulgar": 75}
print(TOPES["pulgar"])
print(TOPES["indice"])'''), md('''
El taller de P0.1 tiene cinco diccionarios, y todos traducen el nombre de un dedo a otra cosa:

| Diccionario | Traduce el dedo a… | Ejemplo |
|---|---|---|
| `COLORES` | El color de su pegatina, en rojo, verde y azul | `COLORES["indice"]` → `[1.0, 0.05, 0.05]` |
| `YEMAS` | El nombre de su yema dentro de MuJoCo | `YEMAS["indice"]` → `"if_tip"` |
| `MOTORES` | El nombre del motor de su nudillo dentro de MuJoCo | `MOTORES["indice"]` → `"if_mcp"` |
| `TOPES` | El ángulo máximo que se le permite | `TOPES["pulgar"]` → `75` |
| `NOMBRES_BONITOS` | Su nombre con tilde, para escribirlo en pantalla | `NOMBRES_BONITOS["indice"]` → `"índice"` |

Así el resto del código puede hablar de «índice» y no tiene que recordar que en MuJoCo se llama `if_mcp`.

Más cosas que se hacen con diccionarios:
'''), code('''COLORES = {"indice": [1.0, 0.05, 0.05], "corazon": [0.05, 0.9, 0.05]}
print("anular" in COLORES)
COLORES["anular"] = [0.9, 0.05, 0.9]
print("anular" in COLORES)
print(len(COLORES), "dedos con color")
print(COLORES["indice"][0], "es el rojo del índice")'''), md('''
- `clave in diccionario` pregunta si esa clave existe. `mover` lo usa para comprobar que el dedo que escribes es uno de los cuatro.
- `diccionario[clave] = valor` añade una pareja, o cambia el valor si la clave ya estaba.
- `COLORES["indice"][0]`: primero se busca la clave, que da una lista, y después se pide la posición 0 de esa lista. Los corchetes se leen de izquierda a derecha.

Si pides una clave que no existe, Python da un error `KeyError`. Lo verás en el apartado 13.

## 9. Preguntas: verdadero o falso

Una comparación es una pregunta, y Python la contesta con `True` (verdadero) o `False` (falso):

| Signo | Pregunta |
|---|---|
| `==` | ¿son iguales? Con **dos** iguales: uno solo guarda |
| `!=` | ¿son distintos? |
| `<`, `>` | ¿menor que?, ¿mayor que? |
| `<=`, `>=` | ¿menor o igual?, ¿mayor o igual? |
| `in`, `not in` | ¿está dentro de una lista, un texto o un diccionario? |
| `is None` | ¿está vacía la caja, sin dato? |
'''), code('''angulo = 95
print(angulo > 90)
print(angulo == 95)
print("pulgar" in ["indice", "pulgar"])
print("meñique" not in ["indice", "pulgar"])
punto = None
print(punto is None)'''), md('''
### Juntar preguntas: `and`, `or` y `not`

- `a and b`: verdadero solo si **las dos** lo son.
- `a or b`: verdadero si **al menos una** lo es.
- `not a`: le da la vuelta.

`mover` usa `or` para rechazar ángulos fuera de rango: `angulo < 0 or angulo > TOPES[dedo]`. Basta con que pase una de las dos cosas para que el ángulo no valga.
'''), code('''angulo = 120
tope = 90
print(angulo < 0 or angulo > tope)
angulo = 45
print(angulo < 0 or angulo > tope)
print(angulo >= 0 and angulo <= tope)'''), md('''
## 10. Decidir: `if`, `elif` y `else`

`if` («si») hace algo **solo si** la pregunta es verdadera. `else` («si no») recoge el caso contrario, y `elif` («si no, y si…») permite encadenar varias posibilidades.
'''), code('''diferencia = 0.9

if diferencia < 2:
    print("El dedo ha llegado: diferencia de", diferencia, "grados")
else:
    print("El dedo no ha llegado")'''), md('''
### El sangrado: la regla más importante de Python

Fíjate en los dos detalles de la celda:

1. La línea del `if` y la del `else` terminan con **dos puntos** `:`.
2. Lo que depende de ellas va **sangrado**: metido cuatro espacios a la derecha.

En Python, el sangrado no es decoración: **dice qué líneas están dentro de qué**. Todo lo que está sangrado bajo el `if` se hace solo si la respuesta es sí. La primera línea que vuelve a la izquierda ya está fuera.

En Colab y Jupyter, la tecla Tabulador mete cuatro espacios.

### Preguntas sin comparación

A veces verás un `if` con una caja sola, sin signo: `if punto:`. Python decide si la caja «cuenta como verdadera»:

| Cuenta como falso | Cuenta como verdadero |
|---|---|
| `None`, `0`, `""` (texto vacío), `[]` (lista vacía) | Todo lo demás, por ejemplo `[336, 284]` |

Por eso `marcar` puede escribir `if punto:`: si `buscar_yema` ha devuelto un punto, se dibuja la cruz; si ha devuelto `None` porque no ve la yema, no se dibuja nada.
'''), code('''for punto in [[336, 284], None]:
    if punto:
        print(punto, "→ se dibuja la cruz")
    else:
        print(punto, "→ no hay nada que dibujar")'''), md('''
### Varias posibilidades

`es_del_color`, en el taller, tiene una regla distinta para cada dedo. Usa varios `if` seguidos, cada uno con su `return`, que verás en el apartado 12. El efecto es el mismo que con `elif`:
'''), code('''dedo = "anular"
if dedo == "indice":
    print("regla del rojo")
elif dedo == "corazon":
    print("regla del verde")
elif dedo == "anular":
    print("regla del magenta")
else:
    print("regla del amarillo")'''), md('''
## 11. Repetir: el bucle `for`

`for` repite unas líneas **con cada dato** de una lista:
'''), code('''for dedo in ["indice", "corazon", "anular", "pulgar"]:
    print("Ahora toca el", dedo)
print("Fin: esta línea está fuera del bucle y sale una sola vez")'''), md('''
`for dedo in lista:` se lee «**para cada** `dedo` **de** la lista». En cada vuelta, la caja `dedo` guarda el dato que toca, y se ejecuta todo lo sangrado debajo. Las mismas reglas que en el `if`: dos puntos y sangrado.

`saludar`, en P0.1, es justo esto: un bucle que dobla los cuatro dedos uno detrás de otro, y otro que los estira en orden contrario.

### Recorrer un diccionario

Un `for` sobre un diccionario recorre sus **claves**, en el orden en que se escribieron. Es lo que hace el taller para pegar la pegatina en cada yema:
'''), code('''YEMAS = {"indice": "if_tip", "corazon": "mf_tip", "anular": "rf_tip", "pulgar": "th_tip"}
for dedo in YEMAS:
    print(dedo, "→ en MuJoCo su yema se llama", YEMAS[dedo])'''), md('''
### Repetir un número de veces: `range`

`range(5)` da los números 0, 1, 2, 3 y 4: cinco números, empezando en 0, como las posiciones de una lista.
'''), code('''for n in range(5):
    print("Vuelta", n, "→ tiempo", (n + 1) * 4 * 0.002, "segundos")'''), md('''
Esa cuenta, `(n + 1) * 4 * 0.002`, es la de `seguir_con_la_camara`: en cada vuelta avanzan 4 pasos de 2 milésimas.

Si la caja del bucle no se va a usar para nada, por costumbre se llama `_`, un guion bajo. `dejar_pasar` lo hace: `for _ in range(10):` significa «hazlo 10 veces», sin importar qué vuelta es.

### Ir llenando una lista

Un bucle que va añadiendo resultados a una lista vacía es el patrón más típico de P0.1:
'''), code('''angulos = []
for paso in range(6):
    angulos.append(paso * 10)
print(angulos)'''), md('''
### Un adelanto del tema 5.1: quedarse con lo mejor

En el tema 5.1 la mano aprende a pulsar un botón probando cosas y quedándose con la que mejor le ha ido. La parte de «quedarse con lo mejor» ya la puedes escribir tú. Aquí las notas son inventadas; allí las pondrá la simulación según lo cerca que se quede del botón.
'''), code('''notas = {"postura A": 3.1, "postura B": 7.4, "postura C": 5.0, "postura D": 6.9}

mejor = None
mejor_nota = -1
for postura in notas:
    if notas[postura] > mejor_nota:
        mejor = postura
        mejor_nota = notas[postura]
    print("Probada", postura, "| la mejor hasta ahora:", mejor)
print("Me quedo con", mejor, "con nota", mejor_nota)'''), md('''
Es un `for` con un `if` dentro, y dos cajas que **recuerdan lo mejor visto hasta ahora**. `mejor_nota` empieza en −1 para que la primera postura gane seguro. Este patrón saldrá muchísimo: el mejor intento, el menor error, el entrenamiento que mejor ha salido.
'''), md('''
## 12. Funciones: recetas con nombre

Una **función** es una receta guardada con un nombre. Se escribe una vez con `def` y se usa todas las veces que quieras, **llamándola** por su nombre con paréntesis. Ya has usado funciones de Python: `print`, `len`, `round`… P0.1 está lleno de funciones escritas para el curso: `saludar`, `mover`, `foto`…
'''), code('''def saludo_corto():
    print("Hola")
    print("Soy la mano")

saludo_corto()
saludo_corto()'''), md('''
Escribir el `def` **no hace nada**: solo guarda la receta. Se ejecuta al llamarla. Por eso, al ejecutar la celda del taller, la mano no se mueve: solo se guardan recetas. Se mueve cuando llamas a `saludar()`.

### Parámetros: lo que necesita la receta

Entre los paréntesis del `def` van los **parámetros**: cajas que se llenan con lo que pongas al llamar a la función.
'''), code('''def presentar(dedo, angulo):
    print("Voy a mover el", dedo, "a", angulo, "grados")

presentar("pulgar", 40)
presentar("indice", 60)'''), md('''
Al llamar a `presentar("pulgar", 40)`, la caja `dedo` se llena con `"pulgar"` y la caja `angulo` con `40`, en el mismo orden. Es lo que pasa cuando escribes `mover("indice", 60)` en P0.1.

### `return`: devolver un resultado

`print` enseña algo en pantalla, pero ese resultado no se puede seguir usando. `return` **devuelve** el resultado a quien llamó a la función, para guardarlo en una caja. Además, **termina** la función en ese momento: lo que haya debajo ya no se hace.
'''), code('''def a_grados(radianes):
    return radianes * 180 / 3.141592653589793

resultado = a_grados(1)
print("1 radián son", resultado, "grados")
print("Y el doble:", resultado * 2)'''), md('''
`return` solo, sin nada detrás, termina la función sin devolver nada; en realidad devuelve `None`. `mover` lo usa para pararse si el dedo o el ángulo no valen:
'''), code('''def comprobar(angulo):
    if angulo > 90:
        print("Demasiado: no sigo")
        return
    print("Correcto: sigo adelante con", angulo)

comprobar(120)
comprobar(45)'''), md('''
### Parámetros con valor por defecto

Un parámetro puede traer un valor ya puesto, con `=` en el `def`. Si al llamar no lo das, se usa ese. `con_coma(numero, decimales=1)` escribe un decimal si no le dices otra cosa:
'''), code('''def con_puntos(numero, decimales=1):
    return round(numero, decimales)

print(con_puntos(59.1234))
print(con_puntos(59.1234, 3))
print(con_puntos(59.1234, decimales=2))'''), md('''
La última línea pasa el parámetro **por su nombre**, `decimales=2`. Es muy cómodo cuando una función tiene muchos parámetros: no hace falta acordarse del orden. P0.1 lo hace a menudo con las órdenes de las bibliotecas, como en `mediapy.show_video(fotos, fps=25)` o `mujoco.mj_step(modelo, datos, nstep=500)`.

### Las cajas de dentro se quedan dentro

Las variables creadas dentro de una función, como `fotos` dentro de `dejar_pasar`, **solo existen mientras la función trabaja**. Al terminar, desaparecen; lo único que sale es lo que se devuelve con `return`. Así, dos funciones pueden tener cada una su `fotos` sin pisarse.

En cambio, una función sí puede **leer** las cajas creadas fuera, en el cuaderno. `foto()` usa `fotografo`, `datos` y `camara`, que se crearon en el taller antes que ella.

### Un adelanto del tema 3.3: aprender es repetir una corrección

Este es el adelanto más importante del cuaderno. No tienes que entender hoy cada detalle: vuelve a él cuando llegues al tema 3.3.

La mano quiere saber **cuántos grados se mueve su nudillo por cada fila que baja la yema en la foto**. Nadie se lo dice. Tiene tres observaciones, parejas de «la yema bajó tantas filas» y «el nudillo se movió tantos grados», y un número `k` que empieza en 0 porque al principio no sabe nada. Su modelo es una función muy sencilla: grados = `k` × filas. En cada vuelta mira cuánto se equivoca con cada observación y corrige `k` un poquito en contra del error.
'''), code('''observaciones = [(10, 3.4), (20, 6.8), (40, 13.6)]   # (filas que baja la yema, grados del nudillo)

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
`k` va subiendo desde 0 hasta unos **0,34 grados por fila**, y el error baja hasta casi cero. **La mano ha aprendido un número que nadie le ha dicho**, solo con observaciones y una corrección repetida. Ya conoces todas las piezas:

| Línea | Qué hace |
|---|---|
| `def predecir(k, filas):` | El modelo: una función con un número ajustable, `k` |
| `for vuelta in range(15):` | Quince repasos de todas las observaciones |
| `for filas, grados in observaciones:` | Cada pareja, desempaquetada en dos cajas (apartado 7) |
| `error = predecir(k, filas) - grados` | Cuánto se equivoca: positivo si se pasa, negativo si se queda corta |
| `k = k - 0.0002 * error * filas` | Si se pasa, `k` baja; si se queda corta, sube. Es la línea «lo nuevo = lo de antes + un cambio» del apartado 3 |
| `0.0002` | El **tamaño del paso**: cuánto se fía de cada corrección |

Una red neuronal aprende exactamente así. La diferencia es que no tiene un solo `k`, sino millones, y la corrección de cada uno se calcula con derivadas, que verás en el tema 3.3.

**Pruébalo:** cambia `0.0002` por `0.005` y vuelve a ejecutar. El paso es tan grande que cada corrección se pasa de largo y `k` se descontrola. Es una de las averías que aprenderás a reconocer en el tema 3.11. Después déjalo otra vez en `0.0002`, porque el apartado 17 dibuja estos errores.
'''), md('''
## 13. Leer los errores sin miedo

Un error no es un desastre: es Python diciéndote qué no ha entendido. Las celdas de este apartado fallan **a propósito**, para que aprendas a leer el mensaje. Lo importante está en **la última línea**: el tipo de error y una explicación.
'''), code('''print(angulo_que_no_existe)''', falla=True), md('''
`NameError: name 'angulo_que_no_existe' is not defined`: «el nombre no está definido». Usas una caja que no existe. Las causas típicas son una errata en el nombre o no haber ejecutado la celda donde se creaba. Es el error más común al saltarse una celda.
'''), code('''TOPES = {"indice": 90, "pulgar": 75}
print(TOPES["meñique"])''', falla=True), md('''
`KeyError: 'meñique'`: esa clave no está en el diccionario.
'''), code('''angulos = [0, 30, 60, 90]
print(angulos[4])''', falla=True), md('''
`IndexError: list index out of range`: has pedido una posición que no existe. La lista tiene 4 datos, en las posiciones 0 a 3.
'''), code('''print("Ángulo: " + 60)''', falla=True), md('''
`TypeError: can only concatenate str (not "int") to str`: no se puede pegar un número a un texto. Se arregla con `str(60)`, o separando con comas en el `print`.
'''), code('''punto = None
print(punto[0])''', falla=True), md('''
`TypeError: 'NoneType' object is not subscriptable`: has pedido una posición, `[0]`, a algo que es `None`. En P0.1 pasaría si `buscar_yema` no ve la yema y luego pides su columna. Por eso el código comprueba antes `if punto:`.
'''), code('''if 5 > 3
    print("sí")''', falla=True), md('''
`SyntaxError: expected ':'`: falta un signo obligatorio. Python ni siquiera empieza a ejecutar la celda.

| Error | Qué significa | Qué mirar |
|---|---|---|
| `NameError` | Ese nombre no existe | Erratas; ¿ejecutaste la celda que lo crea? |
| `KeyError` | Esa clave no está en el diccionario | Erratas en la clave; tildes |
| `IndexError` | Esa posición no existe | Se cuenta desde 0 |
| `TypeError` | Ese tipo de dato no admite esa operación | ¿Texto con número? ¿Algo es `None`? |
| `SyntaxError` | Está mal escrito | Dos puntos, paréntesis y comillas sin cerrar |
| `IndentationError` | El sangrado está mal | Cuatro espacios dentro de `if`, `for` y `def` |
''')]

# ---------------------------------------------------------------------------
# Parte 2: las herramientas
# ---------------------------------------------------------------------------
PARTE_2 = [md('''
# Parte 2. Las herramientas

Python trae pocas cosas de serie. Para simular una mano, hacer cuentas con fotos o dibujar gráficas se usan **bibliotecas**: código que otras personas han escrito y comparten. Esta parte explica cómo se usan, con ejemplos pequeños y todavía sin la mano.

## 14. Bibliotecas: `import`

Una biblioteca se abre con `import`. Después, sus órdenes se usan con el nombre de la biblioteca, un punto y el nombre de la orden:
'''), code('''import math
print(math.sqrt(16))
print(math.pi)'''), md('''
`math` es la biblioteca de matemáticas de Python: `math.sqrt` es la raíz cuadrada y `math.pi` el número pi.

Las bibliotecas con nombre largo se suelen abrir con un nombre corto, usando `as` («como»):

```python
import numpy as np                 # a partir de aquí, np significa numpy
import matplotlib.pyplot as plt    # y plt, la parte de matplotlib que dibuja gráficas
```

Es pura comodidad: `np.degrees` es lo mismo que `numpy.degrees`. Estos dos nombres cortos son una costumbre mundial, y los verás en cualquier ejemplo de internet.

### Las seis bibliotecas de P0.1

| Biblioteca | Para qué | Viene con Python |
|---|---|---|
| `os` | Hablar con el sistema operativo. P0.1 solo la usa para un ajuste | Sí |
| `time` | Medir el tiempo. La usa C0.1 para cronometrar | Sí |
| `mujoco` | El simulador: la física de la mano, sus motores, sus sensores y la cámara | No |
| `mediapy` | Enseñar fotos y vídeos en el cuaderno | No |
| `numpy` | Cuentas con tablas enormes de números, como las fotos | Colab la trae |
| `matplotlib` | Dibujar gráficas y fotos con letreros | Colab la trae |

### Instalar con `pip`

Las que no vienen hay que **instalarlas** antes, con `pip`, el instalador de bibliotecas de Python. En un cuaderno, una línea que empieza por `!` no es Python: es una orden para la **terminal** del ordenador, que el cuaderno le pasa. Por eso el taller empieza así:

```python
!pip install -q --disable-pip-version-check mujoco==4.2.0 mediapy==1.2.7
```

`==4.2.0` fija la versión exacta, para que el cuaderno dé el mismo resultado a todo el mundo y dentro de un año. Lo verás con detalle en el apartado 18.

## 15. Objetos: el punto

En Python, casi todo es un **objeto**: un dato que lleva dentro otros datos y sus propias órdenes. Ya has usado dos sin saberlo:

- Un texto es un objeto: `"Índice".lower()` llama a la orden `lower` que lleva dentro.
- Una lista también: `fotos.append(x)` llama a su orden `append`.

**El punto `.` significa «de dentro de»**. Lo que va detrás del punto puede ser:

| Tipo | Qué es | Cómo se reconoce | Ejemplo de P0.1 |
|---|---|---|---|
| Atributo | Un dato guardado dentro del objeto | Sin paréntesis | `camara.distance = 0.42`, `modelo.nu` |
| Método | Una orden que el objeto sabe hacer | Con paréntesis | `fotografo.render()`, `imagen.copy()` |

Y se encadenan, de izquierda a derecha. Esta línea del taller se lee así:

```python
modelo.geom("if_tip").rgba = [1.0, 0.05, 0.05, 1]
```

1. `modelo`: el objeto con la mano entera.
2. `.geom("if_tip")`: de dentro del modelo, la **pieza** que se llama `if_tip`, la yema del índice.
3. `.rgba`: de dentro de esa pieza, su **color**.
4. `= [...]`: guarda ahí este color nuevo, rojo.

En palabras: «pinta de rojo la yema del índice».

Un objeto se puede imaginar como una ficha con casillas. En el apartado 21 crearás una cámara, un objeto `MjvCamera`, y rellenarás sus casillas: hacia dónde mira, a qué distancia está y desde qué ángulo.

## 16. NumPy: tablas de números

Una foto de la cámara de la mano es una **tabla de números**: 360 filas, 480 columnas y, en cada casilla, tres números, el rojo, el verde y el azul de ese punto. Son 518 400 números. Con listas normales sería lentísimo; para eso está **NumPy**, la biblioteca de tablas de números.

### Una foto en miniatura

Para entenderlo, construimos a mano una foto diminuta: 3 filas por 4 columnas. Cada punto, o **píxel**, son tres números de 0 a 255. Hay un punto rojo y otro amarillo sobre un fondo azul oscuro.
'''), code('''import numpy as np

azul = [40, 60, 100]
rojo = [250, 20, 20]
amarillo = [250, 210, 0]

mini = np.array([[azul, azul,  azul, azul],
                 [azul, rojo,  azul, azul],
                 [azul, azul,  amarillo, azul]], dtype=np.uint8)

print(mini.shape)
print(mini.dtype)'''), md('''
- `np.array(...)` convierte unas listas en una **matriz** de NumPy: una tabla de números.
- `dtype=np.uint8` dice el tipo de los números: enteros de 0 a 255, que ocupan un *byte* cada uno. Es el tipo de las fotos, y también el que devuelve la cámara de MuJoCo.
- `.shape` es un atributo que dice el tamaño: `(3, 4, 3)` son 3 filas, 4 columnas y 3 colores. Las fotos de la mano dan `(360, 480, 3)`.

Para verla, hay que agrandarla: si no, serían 12 puntitos. `plt.imshow` dibuja una matriz como imagen.
'''), code('''import matplotlib.pyplot as plt

plt.figure(figsize=(4, 3))
plt.imshow(mini)
plt.show()'''), md('''
Los números de los bordes son las posiciones: las columnas abajo, de 0 a 3, y las filas a la izquierda, de 0 a 2, contando desde arriba.

### Pedir un píxel: primero la fila

Con NumPy, un dato se pide con **todas sus posiciones dentro del mismo corchete**, separadas por comas: `mini[fila, columna]`. **Primero la fila, después la columna**, y las dos se cuentan desde 0 y desde arriba a la izquierda.
'''), code('''print(mini[1, 1])
print(mini[2, 2])
print(mini[1, 1, 0])'''), md('''
- `mini[1, 1]`: fila 1, columna 1 → el píxel rojo, sus tres números.
- `mini[2, 2]`: fila 2, columna 2 → el amarillo.
- `mini[1, 1, 0]`: y de ese píxel, el número de la posición 0, el rojo.

**La trampa del orden.** Al hablar de un punto en la foto, P0.1 dice «columna y fila», como en un mapa: primero lo de izquierda a derecha y después lo de arriba abajo. `buscar_yema` devuelve `[columna, fila]`. Pero al pedir el píxel a NumPy va al revés: `imagen[fila, columna]`. Por eso verás líneas como `c, f = punto` seguidas de `imagen[f, c]`.

### Rebanadas en varias direcciones

Las rebanadas del apartado 6 también funcionan, una por dirección. Un `:` solo significa «todo»:
'''), code('''rojos = mini[:, :, 0]
print(rojos)'''), md('''
`mini[:, :, 0]` es «todas las filas, todas las columnas, el color 0»: la cantidad de rojo de cada píxel, una tabla de 3 × 4. Es la primera línea de `es_del_color`.

### Cuentas con la tabla entera a la vez

La gran ventaja de NumPy: una cuenta con una matriz se hace **con todos sus números a la vez**, sin bucles.
'''), code('''verdes = mini[:, :, 1].astype(int)
print(verdes)
print(verdes * 3)'''), md('''
`verdes * 3` multiplica cada número por 3 de golpe. El `.astype(int)` convierte la tabla a enteros normales antes de hacer cuentas. Es imprescindible, por esto:
'''), code('''sin_convertir = np.array([100], dtype=np.uint8)
print(sin_convertir * 3)'''), md('''
¡100 × 3 da 44! Un `uint8` solo llega hasta 255. Al pasarse, vuelve a empezar desde 0, como el cuentakilómetros de un coche viejo: 300 − 256 = 44. `astype(int)` lo evita. C0.2 lo explica más despacio.

### Preguntas a toda la tabla: máscaras

Una comparación con una matriz contesta **para cada número**. El resultado es una tabla de `True` y `False`, que se llama **máscara**. Y `&` es el «y» de las máscaras: verdadero donde las dos lo son.
'''), code('''rojo = mini[:, :, 0].astype(int)
verde = mini[:, :, 1].astype(int)
azul = mini[:, :, 2].astype(int)

es_rojo = (rojo > 100) & (verde * 3 < rojo) & (azul * 3 < rojo)
print(es_rojo)'''), md('''
Es exactamente la regla del índice en `es_del_color`: un píxel es de la yema roja si tiene bastante rojo y el rojo es más de tres veces el verde y más de tres veces el azul. Solo la casilla de la fila 1 y la columna 1 sale `True`. El amarillo no pasa, porque tiene mucho verde.

Dos detalles:

- Con matrices se usa `&` y no `and`. `and` es para preguntas con una sola respuesta.
- Los paréntesis alrededor de cada comparación son obligatorios con `&`.

### Dónde están los `True`: `np.nonzero`

`np.nonzero(mascara)` devuelve dos listas: las filas y las columnas de las casillas verdaderas.
'''), code('''es_amarillo = (rojo > 100) & (verde * 3 > rojo * 2) & (azul * 3 < rojo)
filas, columnas = np.nonzero(es_amarillo)
print("filas:", filas, "| columnas:", columnas)
print("centro: columna", columnas.mean(), "y fila", filas.mean())'''), md('''
Y `.mean()` calcula la **media**. Con una sola casilla amarilla la media es esa casilla, pero en una foto de verdad la yema ocupa más de mil píxeles, y su media es el centro de la yema. Eso es todo `buscar_yema`: tres líneas.

### Copiar y pintar

`.copy()` hace una copia independiente, para pintar en ella sin estropear el original. Asignar a una rebanada cambia todos sus píxeles a la vez: `255` en los tres colores es blanco.
'''), code('''copia = mini.copy()
copia[0, :] = 255
copia[:, 3] = 255
print("Original, fila 0:", mini[0, 0], "| copia, fila 0:", copia[0, 0])
plt.figure(figsize=(4, 3))
plt.imshow(copia)
plt.show()'''), md('''
Así dibuja `marcar` sus cruces blancas: pinta de 255 dos rebanadas finas, una horizontal y otra vertical, centradas en la yema.

### Agrandar: `np.repeat`

`np.repeat(tabla, n, axis=0)` repite cada fila `n` veces; con `axis=1`, cada columna. Haciendo las dos cosas, cada píxel se convierte en un cuadrado de `n × n`. Es la lupa de P0.1.
'''), code('''grande = np.repeat(np.repeat(mini, 20, axis=0), 20, axis=1)
print("Antes:", mini.shape, "| después:", grande.shape)'''), md('''
`axis` significa «eje»: `axis=0` es la dirección de las filas (de arriba abajo) y `axis=1` la de las columnas (de izquierda a derecha).

### Grados y radianes

Las personas medimos los ángulos en grados; MuJoCo, en **radianes**: una vuelta entera son unos 6,28 radianes en lugar de 360 grados. NumPy convierte:
'''), code('''print(np.radians(60))
print(np.degrees(1.0471975511965976))
print(float(np.degrees(1.0)))'''), md('''
`ordenar` convierte tu orden en grados a radianes antes de dársela a MuJoCo, y `angulo_real` convierte el sensor de radianes a grados antes de dártelo. El `float(...)` del final convierte el número de NumPy en un decimal normal de Python.

## 17. Dibujar: matplotlib

`matplotlib` dibuja gráficas. Su parte `pyplot`, abierta como `plt`, funciona como una hoja en la que vas añadiendo cosas antes de enseñarla:
'''), code('''tiempos = [0, 0.1, 0.2, 0.3, 0.4, 0.5]
angulos = [0, 35, 62, 66, 60, 59]

plt.figure(figsize=(6, 3))
plt.plot(tiempos, angulos, color="tab:blue")
plt.axhline(60, color="gray", linestyle="--")
plt.xlabel("tiempo (segundos)")
plt.ylabel("ángulo (grados)")
plt.title("Una gráfica de ejemplo, con números inventados")
plt.show()'''), md('''
| Orden | Qué hace |
|---|---|
| `plt.figure(figsize=(6, 3))` | Una hoja nueva de 6 × 3 pulgadas |
| `plt.plot(x, y)` | Una línea que une los puntos: `x` horizontal, `y` vertical |
| `plt.axhline(60)` | Una línea horizontal a la altura 60: la orden |
| `plt.xlabel`, `plt.ylabel`, `plt.title` | Los rótulos de los ejes y el título |
| `plt.imshow(imagen)` | Dibuja una foto |
| `plt.axis("off")` | Quita los ejes con números alrededor de una foto |
| `plt.annotate(texto, xy=..., xytext=...)` | Un letrero en `xytext` con una flecha que apunta a `xy` |
| `plt.show()` | Enseña la hoja |

Para dos gráficas, una encima de otra, `seguir_con_la_camara` usa `plt.subplots(2, 1, ...)`, que da la hoja y sus dos cuadros. Lo verás en el apartado 24.

### Un adelanto de los temas 3.3 y 3.11: la curva de aprendizaje

¿Recuerdas el adelanto del apartado 12, donde la mano aprendía `k`? Guardaste el error de cada vuelta en la lista `errores_por_vuelta`. Dibujado, se ve de un vistazo si ha aprendido:
'''), code('''plt.figure(figsize=(6, 3))
plt.plot(errores_por_vuelta, marker="o")
plt.xlabel("vuelta")
plt.ylabel("error total (grados)")
plt.title("Curva de aprendizaje del adelanto del apartado 12")
plt.show()'''), md('''
Con una sola lista, `plt.plot` usa como posición horizontal el número de cada dato: 0, 1, 2… `marker="o"` pone un punto en cada dato.

Esta gráfica, el error frente a las vueltas, se llama **curva de aprendizaje**, y la mirarás en todos los entrenamientos del curso. Si baja y se aplana, aprende. Si sube o salta, algo va mal. Si no baja nada, se ha atascado. En el tema 3.11, el hito consiste precisamente en averiguar qué le pasa a cinco entrenamientos **mirando solo sus curvas**.

**Con esto ya conoces todo el Python que hay en P0.1.** Lo que queda es MuJoCo, y se aprende mejor usándolo.
''')]

# ---------------------------------------------------------------------------
# Parte 3: el taller, trozo a trozo
# ---------------------------------------------------------------------------
INTRO_3 = md('''
# Parte 3. El taller de P0.1, línea a línea

Ahora vas a ejecutar la celda «Preparar el taller» de P0.1, pero **partida en trozos**: uno por cada bloque y uno por cada función. El código es exactamente el mismo, letra por letra. Detrás de cada trozo tienes la explicación de todas sus líneas y, a menudo, una celda para probarlo.

Ejecuta los trozos **en orden**: cada uno usa lo que crearon los anteriores.

| Bloque | Qué hace | Apartado |
|---|---|---|
| A | Traer las herramientas | 18 |
| B | Abrir las herramientas | 19 |
| C | Construir la mano y pegarle las pegatinas | 20 |
| D | Colocar la cámara | 21 |
| E | Las órdenes básicas: mover, medir y fotografiar | 22 |
| F | Lo que ve el ojo: buscar las yemas | 23 |
| G | Las órdenes que usas en P0.1 | 24 |
''')

EXPLICA = {}
PRUEBA = {}

EXPLICA["A"] = '''
## 18. Bloque A: traer las herramientas

Las tres líneas empiezan por `!`: son órdenes para la terminal, no Python. Tardan un poco la primera vez.

| Trozo | Qué significa |
|---|---|
| `pip install` | Instala bibliotecas de Python |
| `-q` | *quiet*, «en silencio»: sin escribir cientos de líneas de progreso |
| `--disable-pip-version-check` | No avisar de que hay una versión nueva de pip |
| `mujoco==4.2.0 mediapy==1.2.7` | Las dos bibliotecas que faltan, en una versión exacta |
| `test -d menagerie` | ¿Existe ya una carpeta llamada `menagerie`? |
| `\\|\\|` | «Si no»: lo de la derecha solo se hace si lo de la izquierda falla. Así la carpeta se descarga solo la primera vez |
| `git clone ... URL menagerie` | Descarga una copia de un repositorio de internet en la carpeta `menagerie`. Es MuJoCo Menagerie, la colección de robots de Google DeepMind, donde está la mano LEAP |
| `--filter=blob:none --sparse` | Descargar solo lo imprescindible: la colección entera es muy grande |
| `2>/dev/null` | Tirar los mensajes de error a la papelera, para que no asusten si ya estaba todo |
| `cd menagerie` | Entrar en la carpeta |
| `&&` | «Y después», solo si lo anterior ha ido bien |
| `git sparse-checkout set leap_hand` | De toda la colección, quedarse solo con la carpeta de la mano LEAP |
| `git checkout -q 0b8773ab...` | Fijar la versión exacta de los archivos de la mano. Ese número largo identifica una versión concreta, como la fecha de una edición de un libro |

**Git** es el programa con el que los programadores guardan y comparten versiones de su trabajo. Lo usarás tú mismo en el tema 5.8.
'''

EXPLICA["B"] = '''
## 19. Bloque B: abrir las herramientas

| Línea | Qué hace |
|---|---|
| `import os` | Abre la biblioteca del sistema operativo |
| `os.environ["MUJOCO_GL"] = "egl"` | `os.environ` es un diccionario con los ajustes del sistema. Esta línea le dice a MuJoCo que dibuje con **EGL**, una manera de dibujar en tres dimensiones sin pantalla. Tiene que ir **antes** de `import mujoco` |
| `import time` | El reloj. P0.1 no lo usa, pero C0.1 sí, y el taller es el mismo para los dos |
| `import mujoco` | El simulador |
| `import mediapy` | Enseñar fotos y vídeos |
| `import numpy as np` | Las tablas de números, con el nombre corto `np` |
| `import matplotlib.pyplot as plt` | Las gráficas, con el nombre corto `plt` |
'''

EXPLICA["C"] = '''
## 20. Bloque C: construir la mano y pegarle las pegatinas

MuJoCo guarda una simulación en **dos objetos** que conviene distinguir desde ya:

| Objeto | Qué guarda | Cambia mientras simulas | Como si fuera… |
|---|---|---|---|
| `modelo` (un `MjModel`) | Cómo es la mano: piezas, tamaños, pesos, colores, motores | No | Los planos de la mano |
| `datos` (un `MjData`) | Cómo está ahora: ángulos, velocidades, órdenes, el reloj | Sí, en cada paso | Una foto del momento |

| Línea | Qué hace |
|---|---|
| `modelo = mujoco.MjModel.from_xml_path("...scene_right.xml")` | Lee el archivo que describe la mano derecha y el suelo, y construye el modelo. XML es un formato de texto para describir cosas con etiquetas |
| `datos = mujoco.MjData(modelo)` | Crea el estado de esa mano: todo a cero, la mano abierta y el reloj en 0 |
| `modelo.mat("black").rgba = [0.45, 0.50, 0.58, 1]` | Cambia el color del material llamado «black», que es casi toda la mano, por un gris azulado, para que se vea mejor en las fotos. RGBA son rojo, verde, azul y opacidad, cada uno de 0 a 1 |
| `COLORES = {...}` | El color de la pegatina de cada dedo, en rojo, verde y azul de 0 a 1. Ocupa dos líneas: dentro de llaves, Python deja partir la línea donde quieras |
| `YEMAS = {...}` | El nombre que tiene en MuJoCo la pieza de la yema de cada dedo |
| `for dedo in YEMAS:` | Para cada uno de los cuatro dedos… |
| `modelo.geom(YEMAS[dedo]).matid = -1` | …quita a su yema el material que trae (`-1` significa «ninguno»), para que use el color que le pongamos… |
| `modelo.geom(YEMAS[dedo]).rgba = COLORES[dedo] + [1]` | …y le pone su color. `COLORES[dedo] + [1]` pega a los tres colores un 1 de opacidad: totalmente opaca |

`geom` viene de *geometry*: cada pieza sólida del modelo es una geometría.
'''
PRUEBA["C"] = [md('''
Mira dentro de los dos objetos. Estos atributos existen en cualquier modelo de MuJoCo:
'''), code('''print("Motores:", modelo.nu)
print("Piezas sólidas:", modelo.ngeom)
print("Duración de un paso:", modelo.opt.timestep, "segundos")
print("Color de la yema del índice:", modelo.geom("if_tip").rgba)
print("Reloj de la simulación:", datos.time, "segundos")
print("Color que se ha pegado:", COLORES["indice"] + [1])''')]

EXPLICA["D"] = '''
## 21. Bloque D: colocar el ojo de la mano

Para sacar una foto hacen falta dos objetos: el que **dibuja** y el que dice **desde dónde** se mira.

| Línea | Qué hace |
|---|---|
| `fotografo = mujoco.Renderer(modelo, height=360, width=480)` | Crea el dibujante: el que convierte la mano en una foto de 360 filas por 480 columnas. *Render* significa dibujar una escena en tres dimensiones |
| `fotografo.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False` | Apaga las sombras. `flags` es una lista de interruptores; `mjRND_SHADOW` dice cuál es el de las sombras. Sin sombras las fotos se dibujan más deprisa y los colores de las pegatinas son más regulares |
| `...mjRND_REFLECTION] = False` | Apaga los reflejos del suelo, por lo mismo |
| `camara = mujoco.MjvCamera()` | Crea una cámara libre, una ficha vacía con sus casillas por rellenar |
| `camara.lookat = [-0.03, -0.03, 0.12]` | El punto al que mira, en metros (x, y, altura): el centro de la mano |
| `camara.distance = 0.42` | A qué distancia de ese punto está: 42 centímetros |
| `camara.azimuth = 160` | Desde qué lado mira, en grados, como los rumbos de una brújula |
| `camara.elevation = -35` | Desde qué altura: −35 grados es mirar desde arriba, inclinada hacia abajo |

Para dejar la cámara en ese sitio exacto se probaron muchas posiciones. Esta es la elegida porque se ven bien las cuatro yemas con la mano abierta.
'''

EXPLICA["E"] = '''
## 22. Bloque E: las órdenes básicas

Empieza con tres ajustes fijos, en mayúsculas:

| Línea | Qué hace |
|---|---|
| `MOTORES = {...}` | El nombre en MuJoCo de la articulación del **nudillo** de cada dedo: `if` es *index finger*, `mf` *middle finger*, `rf` *ring finger*, `th` *thumb*, y `mcp` el nudillo. En P0.1 solo se mueve el nudillo; los 16 motores llegan en P0.2 |
| `TOPES = {...}` | El ángulo máximo permitido a cada dedo. El pulgar llega a menos |
| `PASOS_POR_FOTO = 20` | Cada cuántos pasos de física se saca una foto: 20 pasos de 2 milésimas son 0,04 segundos, es decir, 25 fotos por segundo, como un vídeo |

Detrás vienen cinco funciones. Cada una tiene su trozo.
'''

EXPLICA["con_coma"] = '''
### `con_coma`: escribir un número a la española

| Línea | Qué hace |
|---|---|
| `def con_coma(numero, decimales=1):` | Recibe un número y cuántos decimales escribir, uno si no se dice |
| `texto = f"{numero:.{decimales}f}"` | Una f-string con el formato `.1f`, pero con el número de decimales sacado de la caja `decimales`: por eso hay llaves dentro de las llaves |
| `if float(texto) == 0:` | Si el texto, convertido otra vez en número, vale cero… |
| `texto = f"{0:.{decimales}f}"` | …se escribe un cero limpio. Sin esto, un −0,04 redondeado saldría «−0,0», que despista |
| `return texto.replace(".", ",")` | Cambia el punto decimal por una coma y devuelve el texto |
'''
PRUEBA["con_coma"] = [code('''print(con_coma(59.1234))
print(con_coma(59.1234, 3))
print(con_coma(-0.04))''')]

EXPLICA["foto"] = '''
### `foto`: sacar una foto

| Línea | Qué hace |
|---|---|
| `def foto():` | No necesita nada: los paréntesis van vacíos |
| `fotografo.update_scene(datos, camara)` | Le dice al dibujante cómo está ahora la mano (`datos`) y desde dónde mirar (`camara`) |
| `return fotografo.render()` | Dibuja la foto y la devuelve: una matriz de NumPy de 360 × 480 × 3 |
'''
PRUEBA["foto"] = [code('''imagen = foto()
print(type(imagen), imagen.shape, imagen.dtype)
mediapy.show_image(imagen, width=480)
print("Píxel de la esquina de arriba a la izquierda, el suelo:", imagen[0, 0])''')]

EXPLICA["angulo_real"] = '''
### `angulo_real`: leer el sensor

```python
return float(np.degrees(datos.joint(MOTORES[dedo]).qpos[0]))
```

Una línea con cinco pasos. Se lee **de dentro hacia fuera**, como las cuentas con paréntesis:

1. `MOTORES[dedo]`: el nombre de la articulación, por ejemplo `"if_mcp"`.
2. `datos.joint(...)`: de dentro del estado de la mano, esa articulación (*joint*).
3. `.qpos[0]`: su posición, es decir, su ángulo, en radianes. `qpos` es una lista, aunque aquí solo tenga un número; por eso el `[0]`.
4. `np.degrees(...)`: de radianes a grados.
5. `float(...)`: de número de NumPy a decimal normal.
'''

EXPLICA["ordenar"] = '''
### `ordenar`: dar una orden a un motor

```python
datos.actuator(MOTORES[dedo] + "_act").ctrl[0] = np.radians(angulo)
```

- `MOTORES[dedo] + "_act"`: el nombre del motor que mueve esa articulación, por ejemplo `"if_mcp_act"`. En este modelo de la mano, cada motor se llama como su articulación, más `_act` de *actuator*.
- `datos.actuator(...)`: de dentro del estado, ese motor.
- `.ctrl[0] = ...`: su **orden** (*control*), el ángulo al que debe ir.
- `np.radians(angulo)`: tu orden en grados, pasada a radianes.

**Ordenar no mueve nada todavía.** Solo deja escrita la orden. El dedo se mueve cuando el tiempo avanza, en la siguiente función.
'''
PRUEBA["ordenar"] = [code('''ordenar("indice", 60)
print("Orden guardada, en radianes:", datos.actuator("if_mcp_act").ctrl[0])
print("Ángulo real antes de dejar pasar el tiempo:", angulo_real("indice"))''')]

EXPLICA["dejar_pasar"] = '''
### `dejar_pasar`: que pase el tiempo y grabarlo

| Línea | Qué hace |
|---|---|
| `def dejar_pasar(segundos):` | Recibe cuántos segundos dejar pasar |
| `fotos = []` | Una lista vacía para ir guardando fotos |
| `for _ in range(round(segundos * 25)):` | Repite tantas veces como fotos caben en ese tiempo a 25 por segundo. El `_` dice que no importa qué vuelta es |
| `mujoco.mj_step(modelo, datos, nstep=PASOS_POR_FOTO)` | **El corazón del simulador.** Avanza la física 20 pasos de 2 milésimas: calcula fuerzas, motores y choques, y actualiza `datos` |
| `fotos.append(foto())` | Saca una foto y la añade a la lista |
| `return fotos` | Devuelve la lista de fotos: un vídeo |
'''
PRUEBA["dejar_pasar"] = [code('''fotos = dejar_pasar(1)
print("Fotos grabadas:", len(fotos))
print("Reloj:", datos.time, "segundos")
print("Ángulo real ahora:", con_coma(angulo_real("indice")), "grados")
mediapy.show_video(fotos, fps=25)'''), md('''
El reloj marca un segundo, con una cola de cifras: la rareza de los decimales del apartado 2. Y el índice, que tenía la orden de 60 grados, se queda en unos 59: P0.1 explica por qué no llega del todo.

`mediapy.show_video(fotos, fps=25)` enseña la lista de fotos como vídeo, a 25 fotos por segundo (*frames per second*). `mediapy.show_image` enseña una sola foto, y `mediapy.show_images`, varias en fila.
''')]

EXPLICA["F"] = '''
## 23. Bloque F: lo que ve el ojo

Estas cuatro funciones son la visión por ordenador de P0.1. Ya conoces todas sus piezas del apartado 16; ahora trabajan con fotos de verdad.
'''

EXPLICA["es_del_color"] = '''
### `es_del_color`: ¿qué píxeles son de la yema de este dedo?

| Línea | Qué hace |
|---|---|
| `rojo = imagen[:, :, 0].astype(int)` | La tabla de 360 × 480 con el rojo de cada píxel, en enteros normales para que no dé la vuelta como un cuentakilómetros |
| `verde = ...`, `azul = ...` | Lo mismo con el verde (posición 1) y el azul (posición 2) |
| `if dedo == "indice":` | Si buscamos el índice… |
| `return (rojo > 100) & (verde * 3 < rojo) & (azul * 3 < rojo)` | …devuelve la máscara de los píxeles rojos: bastante rojo y mucho más rojo que verde y que azul |
| `if dedo == "corazon":` … | La regla del verde |
| `if dedo == "anular":` … | La del magenta: rojo y azul parecidos, poco verde |
| La última `return` | Si no era ninguno de los tres, es el pulgar: la regla del amarillo, rojo y verde parecidos y poco azul |

Usa **proporciones**, «tres veces más que», y no valores exactos. Así la regla funciona también en la parte de la yema que está en sombra, donde todos los números bajan a la vez.
'''

EXPLICA["buscar_yema"] = '''
### `buscar_yema`: el centro de la yema

| Línea | Qué hace |
|---|---|
| `filas, columnas = np.nonzero(es_del_color(imagen, dedo))` | Las filas y las columnas de todos los píxeles de ese color |
| `if len(filas) < 5:` | Si hay menos de 5… |
| `return None` | …no se fía: puede ser una mota suelta. Devuelve «nada» |
| `return [round(float(columnas.mean())), round(float(filas.mean()))]` | La media de las columnas y la media de las filas, redondeadas: el centro de la yema, como `[columna, fila]` |
'''
PRUEBA["buscar_yema"] = [code('''mujoco.mj_resetData(modelo, datos)
mujoco.mj_step(modelo, datos, nstep=500)
imagen = foto()

mascara = es_del_color(imagen, "indice")
print("La máscara tiene la forma", mascara.shape, "y", int(mascara.sum()), "píxeles rojos")
print("Centro de la yema del índice:", buscar_yema(imagen, "indice"))
mediapy.show_images([imagen, mascara], titles=["la foto", "la máscara del rojo"], width=300)'''), md('''
Dos órdenes nuevas de MuJoCo: `mujoco.mj_resetData(modelo, datos)` devuelve la mano a como estaba al principio, abierta y con el reloj a cero; y `mj_step` con `nstep=500` deja pasar 500 pasos, un segundo, para que se asiente.

`mascara.sum()` suma la máscara: cada `True` cuenta como 1, así que es el número de píxeles rojos. En la máscara, blanco es `True` y negro es `False`: **eso es lo que «ve» el programa**, una mancha blanca donde está la yema.
''')]

EXPLICA["marcar"] = '''
### `marcar`: dibujar una cruz en cada yema

| Línea | Qué hace |
|---|---|
| `copia = imagen.copy()` | Una copia de la foto, para pintar sin estropear la original |
| `for dedo in dedos:` | Para cada dedo de la lista que le pases… |
| `punto = buscar_yema(imagen, dedo)` | …busca su yema en la foto original |
| `if punto:` | Si la ha encontrado, es decir, si no es `None`… |
| `c, f = punto` | …reparte el punto en columna y fila |
| `copia[max(f - 1, 0):f + 2, max(c - 14, 0):c + 15] = 255` | Pinta de blanco el brazo horizontal de la cruz: 3 filas de alto (de `f - 1` a `f + 1`) y 29 columnas de ancho |
| `copia[max(f - 14, 0):f + 15, max(c - 1, 0):c + 2] = 255` | Y el brazo vertical |
| `return copia` | Devuelve la foto con las cruces |

El `max(..., 0)` evita un número negativo cuando la yema está pegada al borde de arriba o al izquierdo: en una rebanada, un número negativo contaría desde el final y la cruz saldría mal.
'''

EXPLICA["lupa"] = '''
### `lupa`: ver los píxeles de cerca

| Línea | Qué hace |
|---|---|
| `def lupa(imagen, punto, lado=8, aumento=20):` | Dos parámetros con valor por defecto |
| `c, f = punto` | Columna y fila del centro de la lupa |
| `trozo = imagen[f - lado:f + lado, c - lado:c + lado]` | Recorta un cuadrado de 16 × 16 píxeles alrededor del punto |
| `grande = np.repeat(np.repeat(trozo, aumento, axis=0), aumento, axis=1).copy()` | Convierte cada píxel en un cuadrado de 20 × 20 |
| `grande[::aumento, :] = 30` | Pinta casi de negro (30) una fila de cada 20: las rayas horizontales de la rejilla, para que se distinga cada píxel |
| `grande[:, ::aumento] = 30` | Y una columna de cada 20: las verticales |
| `return grande` | Devuelve la imagen agrandada |
'''
PRUEBA["lupa"] = [code('''punto = buscar_yema(imagen, "indice")
mediapy.show_images([marcar(imagen, ["indice", "pulgar"]), lupa(imagen, punto)],
                    titles=["con cruces", "el centro de la yema, con lupa"], width=320)''')]

EXPLICA["G"] = '''
## 24. Bloque G: las órdenes que usas en P0.1

Este bloque no está en el taller de C0.1: son las órdenes de la práctica. Todas usan lo de los bloques anteriores. Empieza con un diccionario:

| Línea | Qué hace |
|---|---|
| `NOMBRES_BONITOS = {...}` | El nombre de cada dedo con tilde, para escribirlo en pantalla. En el código se usan sin tilde, que es más seguro al teclear |
'''

EXPLICA["saludar"] = '''
### `saludar`

| Línea | Qué hace |
|---|---|
| `mujoco.mj_resetData(modelo, datos)` | La mano, a la postura inicial |
| `fotos = dejar_pasar(0.4)` | Graba 0,4 segundos quieta, para que el vídeo no empiece de golpe |
| `for dedo in ["indice", "corazon", "anular", "pulgar"]:` | Para cada dedo, en este orden… |
| `ordenar(dedo, 70)` | …la orden de doblarse a 70 grados… |
| `fotos = fotos + dejar_pasar(0.4)` | …y graba 0,4 segundos más, pegados al vídeo |
| El segundo `for` | Los estira, en orden contrario, con 0,3 segundos cada uno |
| `mediapy.show_video(fotos, fps=25)` | Enseña el vídeo entero |
'''

EXPLICA["presentar_mano"] = '''
### `presentar_mano`

| Línea | Qué hace |
|---|---|
| `mj_resetData` y `mj_step(..., nstep=500)` | Postura inicial y un segundo para asentarse |
| `imagen = foto()` | La foto |
| `plt.figure(figsize=(8, 6))`, `plt.imshow(imagen)`, `plt.axis("off")` | Una hoja de matplotlib con la foto, sin ejes |
| `sitio_del_letrero = {...}` | Para cada dedo, cuánto apartar su letrero de la yema: columnas y filas. Se ajustó a mano, para que no se tapen |
| `for dedo in YEMAS:` | Para cada dedo… |
| `c, f = buscar_yema(imagen, dedo)` | …dónde está su yema… |
| `dc, df = sitio_del_letrero[dedo]` | …cuánto apartar el letrero… |
| `plt.annotate(NOMBRES_BONITOS[dedo], xy=(c, f), xytext=(c + dc, f + df), ...)` | …y escribe su nombre en `xytext` con una flecha a la yema, en `xy`. El resto son ajustes de color y tamaño |
| `arrowprops=dict(color="white", arrowstyle="->", lw=1.5)` | Cómo es la flecha. `dict(a=1)` es otra forma de escribir el diccionario `{"a": 1}`; `lw` es el grosor de la línea |
| El último `plt.annotate` | El letrero de la palma, en un sitio fijo |
| `plt.show()` | Enseña la hoja |
'''

EXPLICA["mover"] = '''
### `mover`: la orden que más vas a usar

| Línea | Qué hace |
|---|---|
| `dedo = dedo.lower().strip().replace(...)...` | Limpia lo que escribiste: minúsculas, sin espacios y sin tildes (apartado 4) |
| `if dedo not in MOTORES:` | Si no es uno de los cuatro dedos… |
| `print(...)` y `return` | …avisa y se para. La mano no se mueve |
| `if angulo < 0 or angulo > TOPES[dedo]:` | Si el ángulo se sale del rango permitido… |
| `print(...)` y `return` | …avisa y se para |
| `mujoco.mj_resetData(modelo, datos)` | Postura inicial |
| `fotos = dejar_pasar(0.4)` | 0,4 segundos quieta |
| `ordenar(dedo, angulo)` | La orden |
| `fotos = fotos + dejar_pasar(2)` | Dos segundos de vídeo mientras obedece |
| `mediapy.show_video(fotos, fps=25)` | El vídeo |
| Dos `print` | Lo que pediste y lo que mide el sensor. Los espacios dentro de los textos sirven para que los números queden alineados |
| `punto = buscar_yema(fotos[-1], dedo)` | Busca la yema en la **última** foto del vídeo |
| `if punto:` … `else:` | Si la ve, dice dónde; si no, dice que algo la tapa |
'''

EXPLICA["mirar_de_cerca"] = '''
### `mirar_de_cerca`

| Línea | Qué hace |
|---|---|
| Las tres primeras | Postura inicial, un segundo y la foto |
| `c, f = buscar_yema(imagen, "indice")` | El centro de la yema roja |
| `filas_rojas = np.nonzero(es_del_color(imagen, "indice")[:, c])[0]` | De la máscara del rojo, solo la columna `c`, la vertical que pasa por el centro de la yema; y de ella, en qué filas hay rojo. Como la columna es una sola línea, `np.nonzero` da una sola lista, que se saca con `[0]` |
| `borde = [c, int(filas_rojas.max())]` | La fila roja más baja: el borde de abajo de la yema. Ahí la lupa enseña a la vez píxeles rojos, píxeles grises y los de en medio |
| `mediapy.show_images([...], titles=[...], width=360)` | Dos imágenes en fila, con sus títulos: la foto con la cruz y la lupa |
| El `print` | El tamaño de la foto: `imagen.shape[1]` es el ancho (columnas) y `imagen.shape[0]` el alto (filas) |
'''

EXPLICA["donde_ve_cada_yema"] = '''
### `donde_ve_cada_yema`

Postura inicial, foto, la foto con las cuatro cruces y, con un bucle, una línea por dedo. La f-string `f"{NOMBRES_BONITOS[dedo]:>8}: columna {punto[0]:3d}, fila {punto[1]:3d}"` usa los formatos del apartado 4 para que salga una tabla alineada.
'''

EXPLICA["tres_formas"] = '''
### `tres_formas`: orden, sensor y cámara

| Línea | Qué hace |
|---|---|
| `fotos = []` y `titulos = []` | Dos listas vacías |
| El primer `print` | La cabecera de la tabla |
| `for angulo in angulos:` | Para cada ángulo de la lista que le pases… |
| `mj_resetData`, `ordenar("indice", angulo)` y `mj_step(..., nstep=1000)` | …postura inicial, la orden y dos segundos para llegar… |
| `imagen = foto()` y `punto = buscar_yema(...)` | …la foto y dónde ve la yema… |
| `print(f"{angulo:6d} \\| {con_coma(angulo_real('indice')):>6} \\| ...")` | …una fila de la tabla con las tres formas de saber dónde está el dedo. Dentro de la f-string, `'indice'` va con comillas simples, porque las dobles ya abren y cierran el texto |
| `fotos.append(marcar(imagen, ["indice"]))` | Guarda la foto con la cruz… |
| `titulos.append("orden " + str(angulo) + " grados")` | …y su título |
| `mediapy.show_images(fotos, titles=titulos, columns=4, width=240)` | Todas las fotos en una rejilla de 4 columnas |
'''

EXPLICA["seguir_con_la_camara"] = '''
### `seguir_con_la_camara`: dos gráficas a la vez

| Línea | Qué hace |
|---|---|
| `mj_resetData` y `ordenar("indice", 60)` | Postura inicial y la orden de 60 grados |
| `tiempos, angulos, filas = [], [], []` | Tres listas vacías a la vez (apartado 7) |
| `for n in range(125):` | 125 vueltas… |
| `mujoco.mj_step(modelo, datos, nstep=4)` | …de 4 pasos cada una: 500 pasos, un segundo |
| `tiempos.append((n + 1) * 4 * 0.002)` | El momento de cada medida, en segundos |
| `angulos.append(angulo_real("indice"))` | Lo que mide el sensor |
| `filas.append(buscar_yema(foto(), "indice")[1])` | Saca una foto, busca la yema y se queda con su fila, la posición `[1]` |
| `figura, (arriba, abajo) = plt.subplots(2, 1, figsize=(7, 6), sharex=True)` | Una hoja con dos cuadros, 2 filas y 1 columna, que comparten el eje del tiempo. Devuelve la hoja y los dos cuadros, que se desempaquetan a la vez |
| `arriba.plot(...)`, `arriba.axhline(60, ...)`, `arriba.set_ylabel(...)`, `arriba.set_title(...)` | El cuadro de arriba: el sensor, la línea de la orden, el rótulo y el título. Con cuadros se usa `set_ylabel` en lugar de `plt.ylabel` |
| Las líneas de `abajo` | El cuadro de abajo: la fila donde la ve la cámara |
| `plt.tight_layout()` | Coloca los cuadros para que no se pisen los rótulos |
| `plt.show()` | Enseña la hoja |
| Los dos `print` | `max(angulos)`: hasta dónde se pasó el dedo; `angulos[-1]`: dónde se quedó; `min(filas)`: la fila más alta que alcanzó la yema (en la foto, más arriba es una fila más pequeña); `filas[-1]`: la última |
'''
PRUEBA["seguir_con_la_camara"] = [code('''seguir_con_la_camara()''')]

EXPLICA["final"] = '''
### La última línea del taller

`print("Taller listo. La mano tiene", modelo.nu, "motores y una pegatina de color en cada yema.")`: avisa de que todo ha ido bien. `modelo.nu` es el número de motores del modelo, 16.

**Ya has ejecutado y entendido el taller completo de P0.1**, las mismas líneas que en la celda «Preparar el taller».
'''

FINAL = [md('''
## 25. El hito de P0.1, línea a línea

La celda del hito de P0.1 ya no tiene nada nuevo. Aquí está, para leerla con todo lo que sabes:

```python
mi_angulo = 45

mover("indice", mi_angulo)

print()
fallos = 0
for orden in [mi_angulo, 25, 50, 80]:
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=1000)
    diferencia = abs(angulo_real("indice") - orden)
    punto = buscar_yema(foto(), "indice")
    print("Orden", orden, "-> sensor", con_coma(angulo_real("indice")), "| diferencia", con_coma(diferencia),
          "grados | la cámara ve la yema en", punto)
    if diferencia >= 2 or orden < 0 or orden > 90:
        fallos = fallos + 1
    if punto is None:
        fallos = fallos + 1

print()
if fallos == 0:
    print("HITO 0.1 SUPERADO")
else:
    print("Hito sin superar: comprueba que mi_angulo está entre 0 y 90")
```

| Línea | Qué hace |
|---|---|
| `mi_angulo = 45` | Tu ángulo, en una caja |
| `mover("indice", mi_angulo)` | Mueve el índice y enseña el vídeo |
| `fallos = 0` | Un contador de problemas, que empieza a cero |
| `for orden in [mi_angulo, 25, 50, 80]:` | Prueba con tu ángulo y con otros tres que no has elegido tú |
| Las tres líneas de MuJoCo | Postura inicial, la orden y dos segundos para llegar |
| `diferencia = abs(angulo_real("indice") - orden)` | Lo lejos que se ha quedado el dedo de la orden, sin signo |
| `punto = buscar_yema(foto(), "indice")` | Dónde lo ve la cámara |
| El `print` partido en dos líneas | Dentro de unos paréntesis abiertos, Python deja seguir en la línea siguiente |
| `if diferencia >= 2 or orden < 0 or orden > 90:` | Si se ha quedado a 2 grados o más, o el ángulo no valía… |
| `fallos = fallos + 1` | …un fallo más |
| `if punto is None:` | Si la cámara no ha visto la yema, otro fallo |
| El `if` final | Sin fallos, hito superado |

## 26. Prueba final: cinco ejercicios

Cada ejercicio tiene una línea con `...` (tres puntos). Cámbiala por tu respuesta y ejecuta la celda: la comprobación de debajo te dirá si está bien. Mientras no la cambies, dirá «Todavía no» y verás la palabra `Ellipsis`, que es como llama Python a los tres puntos.

Las soluciones están al final, escondidas. Intenta cada ejercicio de verdad antes de mirarlas.

**Ejercicio 1.** Guarda en la caja `pasos` cuántos pasos de 2 milésimas hay en 3 segundos. Usa una cuenta, no escribas el resultado a mano.
'''), code('''pasos = ...

if pasos == 1500:
    print("¡Bien!", pasos, "pasos")
else:
    print("Todavía no. Ahora vale:", pasos)'''), md('''
**Ejercicio 2.** Guarda en `ultimo` el último dato de la lista `angulos` usando una posición negativa, y en `cuantos` cuántos datos tiene.
'''), code('''angulos = [0, 15, 30, 45, 60, 75]
ultimo = ...
cuantos = ...

if ultimo == 75 and cuantos == 6:
    print("¡Bien!")
else:
    print("Todavía no. ultimo vale", ultimo, "y cuantos vale", cuantos)'''), md('''
**Ejercicio 3.** Escribe la función `doblar_todos(angulo)`: con un bucle sobre `MOTORES`, tiene que dar la orden `ordenar(dedo, angulo)` a los cuatro dedos. Después la celda deja pasar el tiempo y lo comprueba con los sensores.
'''), code('''def doblar_todos(angulo):
    ...

mujoco.mj_resetData(modelo, datos)
doblar_todos(40)
mujoco.mj_step(modelo, datos, nstep=1000)
medidos = [round(angulo_real(dedo)) for dedo in MOTORES]
if all(abs(m - 40) <= 2 for m in medidos):
    print("¡Bien! Los cuatro dedos están cerca de 40 grados:", medidos)
else:
    print("Todavía no. Los sensores marcan:", medidos)
mediapy.show_image(marcar(foto(), ["indice", "corazon", "anular", "pulgar"]), width=360)'''), md('''
(La comprobación usa dos cosas que no has visto: `[... for dedo in MOTORES]`, una forma corta de crear una lista con un bucle, y `all(...)`, que pregunta si todas las respuestas son verdaderas. No hace falta que las entiendas todavía.)

**Ejercicio 4.** Escribe la función `cuantos_pixeles(imagen, dedo)`, que devuelva **cuántos** píxeles de la foto son del color de ese dedo. Pista: `es_del_color` y `.sum()`, como en el apartado 23.
'''), code('''def cuantos_pixeles(imagen, dedo):
    return ...

mujoco.mj_resetData(modelo, datos)
mujoco.mj_step(modelo, datos, nstep=500)
abierta = foto()
respuesta = cuantos_pixeles(abierta, "indice")
if respuesta == int(es_del_color(abierta, "indice").sum()):
    print("¡Bien! La yema del índice ocupa", respuesta, "píxeles")
else:
    print("Todavía no. Tu función devuelve:", respuesta)'''), md('''
**Ejercicio 5.** Escribe la función `se_ve(imagen, dedo)`, que devuelva `True` si la cámara encuentra la yema y `False` si no. Pista: `buscar_yema` devuelve `None` cuando no la ve. La celda la prueba con la foto de la mano abierta y con una foto toda negra, como si la cámara estuviera tapada. `np.zeros((360, 480, 3), dtype=np.uint8)` crea esa foto: una matriz de ese tamaño llena de ceros.
'''), code('''def se_ve(imagen, dedo):
    return ...

tapada = np.zeros((360, 480, 3), dtype=np.uint8)
print("Con la mano abierta, ¿se ve el índice?", se_ve(abierta, "indice"))
print("Con la cámara tapada, ¿se ve el índice?", se_ve(tapada, "indice"))
if se_ve(abierta, "indice") is True and se_ve(tapada, "indice") is False:
    print("¡Bien!")
else:
    print("Todavía no")'''), md('''
<details>
<summary><b>Soluciones</b> (pulsa para verlas)</summary>

```python
# Ejercicio 1
pasos = round(3 / 0.002)

# Ejercicio 2
ultimo = angulos[-1]
cuantos = len(angulos)

# Ejercicio 3
def doblar_todos(angulo):
    for dedo in MOTORES:
        ordenar(dedo, angulo)

# Ejercicio 4
def cuantos_pixeles(imagen, dedo):
    return int(es_del_color(imagen, dedo).sum())

# Ejercicio 5
def se_ve(imagen, dedo):
    return buscar_yema(imagen, dedo) is not None
```

En el ejercicio 1, `3 / 0.002` da `1500.0`, que para Python es igual a `1500`; el `round` solo lo deja como entero. En el 5, `buscar_yema(imagen, dedo) is not None` ya es una pregunta, así que su respuesta, `True` o `False`, se puede devolver directamente, sin `if`.

</details>

## 27. Chuleta

Todo lo de este cuaderno, en una tabla. Tenla a mano cuando leas P0.1 y los cuadernos siguientes.

| Escribes | Significa | Apartado |
|---|---|---|
| `print(a, b)` | Escribe en pantalla | 1 |
| `# texto` | Comentario: Python lo ignora | 1 |
| `+ - * / // % **` | Cuentas | 2 |
| `round(x)`, `abs(x)`, `max(...)`, `min(...)` | Redondear, quitar el signo, mayor y menor | 2 |
| `caja = valor` | Guarda el valor en la caja | 3 |
| `"texto"`, `"a" + "b"`, `str(x)` | Textos, pegar, convertir a texto | 4 |
| `texto.lower()`, `.strip()`, `.replace(a, b)` | Minúsculas, quitar espacios, cambiar | 4 |
| `f"vale {x:.2f}"` | Texto con huecos y formato | 4 |
| `int`, `float`, `str`, `bool`, `None` | Entero, decimal, texto, verdadero o falso, nada | 5 |
| `[a, b, c]`, `lista[0]`, `lista[-1]`, `lista[1:3]` | Lista, primero, último, trozo | 6 |
| `lista.append(x)`, `len(lista)`, `x in lista` | Añadir, contar, ¿está? | 6 |
| `c, f = punto` | Repartir en varias cajas | 7 |
| `{"clave": valor}`, `d["clave"]` | Diccionario y consulta | 8 |
| `== != < > <= >=`, `and or not`, `is None` | Preguntas | 9 |
| `if ...:`, `elif ...:`, `else:` | Decidir | 10 |
| `for x in lista:`, `range(n)` | Repetir | 11 |
| `def nombre(a, b=1):`, `return x` | Receta, con valor por defecto, y su resultado | 12 |
| `import x as y`, `!pip install` | Abrir e instalar bibliotecas | 14 |
| `objeto.atributo`, `objeto.metodo()` | Lo que hay dentro de un objeto | 15 |
| `np.array`, `.shape`, `.astype(int)`, `imagen[fila, columna]`, `imagen[:, :, 0]` | NumPy | 16 |
| `(a > 1) & (b < 2)`, `np.nonzero`, `.mean()`, `.sum()`, `.copy()` | Máscaras y cuentas con tablas | 16 |
| `plt.plot`, `plt.imshow`, `plt.show()` | Gráficas | 17 |
| `mujoco.mj_resetData`, `mujoco.mj_step`, `modelo`, `datos` | El simulador | 20 a 22 |
| `mediapy.show_image`, `show_images`, `show_video` | Enseñar fotos y vídeos | 22 |

## 28. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Celda | Un trozo del cuaderno: de texto o de código |
| Variable | Una caja con nombre que guarda un dato |
| Texto (*string*) | Una ristra de caracteres entre comillas |
| Lista | Varios datos en orden, entre corchetes |
| Tupla | Como una lista, entre paréntesis, que no se puede cambiar |
| Diccionario | Datos consultados por nombre, entre llaves |
| Método | Una orden que lleva dentro un objeto: `texto.lower()` |
| Atributo | Un dato que lleva dentro un objeto: `camara.distance` |
| Objeto | Un dato que lleva dentro otros datos y sus propias órdenes |
| Sangrado | Los espacios a la izquierda que dicen qué está dentro de qué |
| Bucle | Repetir unas líneas |
| Función | Una receta con nombre |
| Parámetro | Lo que necesita una función, entre paréntesis |
| Biblioteca | Código ajeno que se abre con `import` |
| Matriz (*array*) | Una tabla de números de NumPy |
| Píxel | Un punto de una foto: tres números, rojo, verde y azul |
| Máscara | Una tabla de verdadero o falso: qué píxeles cumplen una regla |
| Radián | Otra unidad de ángulo: una vuelta son unos 6,28 radianes |
| Terminal | Donde se escriben órdenes al ordenador; en un cuaderno, las líneas con `!` |
| Curva de aprendizaje | La gráfica del error frente a los intentos: dice si algo está aprendiendo |

## 29. El mapa: adónde te lleva cada pieza

Lo que has aprendido no es Python «para practicar»: son las piezas con las que se construye todo el curso. Esta tabla resume los recuadros «Para qué te servirá».

| Pieza | Hoy, en P0.1 | Lo que hará en el curso |
|---|---|---|
| Cuentas y `abs` | Diferencia entre orden y sensor | El control PD (2.2), los errores de los modelos (3.2) y los márgenes de todos los hitos |
| `x = x + cambio` | Contar fallos | Simular paso a paso (1.2) y aprender corrigiendo números (3.3) |
| Textos y *f-strings* | Nombres de motores, mensajes | Nombres de miles de archivos (2.5), informes (5.8) y órdenes con una frase (10.8) |
| `None` | «No veo la yema» | Un robot que sabe decir «no lo sé» |
| Listas | Un vídeo: fotos una detrás de otra | Balbuceo (2.5), memoria de experiencia (5.7), demostraciones (10.1) |
| Diccionarios | Traducir el nombre del dedo | Ajustes de cada experimento (5.8) y datos de cada demostración (10.1) |
| `if` | ¿Ha llegado el dedo? | Seguridad (14.3), máquinas de estados (8.5), y la comparación entre reglas y aprendizaje (13.3) |
| `for` | Doblar los cuatro dedos | El bucle de simular, controlar, entrenar y evaluar: en todos los temas |
| Funciones | `mover`, `foto`, `buscar_yema` | Redes (3.4), políticas (5.5) y recompensas (5.10): todo lo que aprende es una función |
| Objetos | `modelo`, `datos`, `camara` | Redes de PyTorch (3.5) y entornos de aprendizaje (5.3) |
| NumPy | La foto como tabla; máscaras | Geometría de la mano (3.6), proyección (2.4), visión de objetos (7.6) y la base de PyTorch |
| matplotlib | La gráfica de orden y sensor | Curvas de aprendizaje (3.11) e informes (15.7) |
| `modelo` y `datos` | La mano y su estado | Cambiar el cuerpo en secreto (3.9) y variar el mundo para que lo aprendido sirva en la realidad (6.3) |
| `ordenar`, `angulo_real`, `foto` | Actuar, sentir, ver | Los tres verbos de cualquier robot; el resto del curso los combina |
| Buscar el color | Encontrar las yemas | Tu buscador (0.3), y una red que aprende a ver sin reglas (3.8) |

**Ahora vuelve a P0.1** y léelo otra vez, celda a celda. Esta vez entenderás cada línea del taller.
''')]


# ---------------------------------------------------------------------------
# Recuadros «Para qué te servirá»: uno por apartado, justo debajo de su título.
# Cada uno es (la idea de fondo, [dónde vuelve a salir en el curso]).
# ---------------------------------------------------------------------------
CONTEXTO = {
    0: ("Los cuadernos son tu laboratorio: escribes un poco, lo ejecutas, miras el resultado y cambias algo. Así trabajan también los investigadores de robótica cuando prueban una idea. La memoria del cuaderno es a la vez una ventaja y una trampa. Guarda lo que has hecho, pero si ejecutas las celdas desordenadas puede guardar cosas que ya no corresponden a lo que ves escrito.", [
        "**Todo el curso, hasta la etapa 13**: cada tema son cuadernos como este, en la Raspberry o en Colab.",
        "**Tema 0.4**: guardar el trabajo en archivos, también las fotos. Lo que solo está en la memoria del cuaderno se pierde al reiniciar.",
        "**Tema 2.5**: generar 2.000 posturas con su foto lleva un buen rato. Ahí verás por qué conviene guardarlas en disco en vez de repetir el cálculo cada vez.",
        "**Tema 14.1**: dejarás Colab por un ordenador propio con Linux y su terminal, y verás que el cuaderno es solo una de las maneras de ejecutar Python."]),
    1: ("`print` es la ventana por la que miras dentro del programa. El robot no te habla: si quieres saber qué vale un ángulo, qué ha visto la cámara o si una red está aprendiendo, se lo preguntas con un `print`. Es la herramienta más humilde y la que más usarás para encontrar fallos. Los comentarios son lo contrario: no los lee el ordenador, sino la persona que vendrá después, que muchas veces serás tú dentro de un mes.", [
        "**Tema 0.4**: para encontrar el fallo de un programa roto, lo primero es poner `print` en varios sitios y ver dónde deja de valer lo que esperabas.",
        "**Tema 3.5**: mientras una red aprende, escribirás su error cada pocas vueltas para ver si baja.",
        "**Tema 5.8**: un informe que otra persona pueda repetir necesita código con comentarios que expliquen qué hace cada parte y por qué."]),
    2: ("Un robot es, por dentro, una máquina de hacer cuentas. Cada 2 milésimas de segundo el simulador calcula dónde estará cada pieza. Un controlador decide la fuerza de cada motor con una resta y unas multiplicaciones. Una red neuronal son millones de multiplicaciones y sumas. Todas son las cuentas de esta tabla, repetidas muchísimas veces. Y la rareza de `0.1 + 0.2` explica algo que verás en todos los hitos: dos decimales nunca se comparan esperando que sean exactamente iguales, sino con un margen.", [
        "**Tema 2.2**: el control PD, la forma más común de mover un motor, es una línea de cuentas: fuerza = rigidez × (meta − ángulo) − freno × velocidad.",
        "**Tema 0.4 (ciencia)**: potencias y raíces con `**`. Con ellas se calcula la distancia entre dos puntos de la foto, y en el tema 3.2 el error de un modelo, que se eleva al cuadrado.",
        "**Los hitos de todo el curso**: «coincide con un 1 % de margen», «error menor de 5 mm». `abs()` mide lo lejos que te quedas, sin importar hacia qué lado.",
        "**`%`**: «saca una foto cada 4 pasos» es preguntar si `paso % 4 == 0`, es decir, si el resto de dividir entre 4 es cero. Lo usarás al grabar vídeos y datos."]),
    3: ("Las variables guardan el **estado**: cómo está todo en este momento. Y la línea rara `fallos = fallos + 1` es, sin exagerar, la idea más importante del curso. «Lo nuevo = lo de antes + un cambio» es cómo avanza el simulador en cada paso, cómo se va sumando la nota de un intento y cómo aprende una red neuronal: corrigiendo sus números un poquito, millones de veces.", [
        "**C0.2 y tema 1.2**: ángulo nuevo = ángulo antes + velocidad × 0,002. Así funciona un simulador por dentro, y en el 1.2 escribirás el tuyo.",
        "**Tema 3.3**: el descenso de gradiente, número nuevo = número antes − paso × corrección, es aprender escrito en una línea. Tienes un adelanto al final del apartado 12.",
        "**Etapa 5**: la nota de un intento se acumula paso a paso: `nota = nota + recompensa`.",
        "**Todos los hitos**: contar aciertos y fallos, como el «lo pulsa 95 de cada 100 veces» del tema 5.1."]),
    4: ("Los textos parecen lo menos robótico de Python, pero son el pegamento. MuJoCo llama por su nombre a cada pieza, motor y sensor. Los archivos se llaman con textos. Y los resultados que enseñas a otras personas son textos bien escritos. Las *f-strings* te ahorrarán mucho trabajo.", [
        "**Tema 2.1**: recorrerás las 16 articulaciones de la mano por su nombre, formando nombres como `if_mcp_act` con textos pegados.",
        "**Tema 2.5**: guardarás 2.000 fotos, cada una con su nombre, como `f\"balbuceo_{n:04d}.png\"`. El formato `04d` rellena con ceros delante, y la foto 7 se llama `balbuceo_0007.png`.",
        "**Temas 5.8 y 13.1**: informes y hojas de requisitos con números redondeados y bien alineados.",
        "**Tema 10.8 (opcional)**: la orden al robot será una frase, como «coge el cilindro rojo», y un modelo de lenguaje la convertirá en movimiento."]),
    5: ("El tipo dice qué clase de dato es, y eso decide qué puedes hacer con él. En robótica importa más de lo que parece. Contar (`int`) y medir (`float`) no son lo mismo. Y `None` es la manera honrada de decir «no lo sé». Un robot que confunde «no veo la yema» con «la yema está en la esquina 0, 0» se equivoca con total seguridad, y eso es peligroso.", [
        "**Tema 0.2**: verás que reconocer la postura comparando fotos tiene un defecto: siempre elige alguna, aunque ninguna se parezca. Contestar «no lo sé» cuando nada se parece lo bastante es la solución honrada.",
        "**Tema 3.5**: PyTorch, la biblioteca de redes neuronales, también tiene tipos. Una foto llega como enteros de 0 a 255 y hay que convertirla a decimales antes de dársela a la red.",
        "**Tema 3.11**: una de las averías de entrenamiento que aprenderás a reconocer es la escala de los datos: números de 0 a 255 donde la red esperaba números pequeños."]),
    6: ("Una lista es una cosa **detrás de otra**, y eso es el tiempo. Un vídeo es una lista de fotos. Un movimiento es una lista de posturas. La experiencia de un robot es una lista larguísima de «vi esto, hice esto, pasó esto». Casi todo lo que la mano aprende, lo aprende de listas así. Las rebanadas sirven para quedarse con un trozo: las últimas fotos, o la primera mitad de los datos.", [
        "**Tema 0.3**: una coreografía de dedos es una lista de posturas que la mano recorre.",
        "**Tema 2.5**: el balbuceo motor guarda 2.000 posturas al azar, cada una con su foto. Son los primeros datos con los que la mano aprenderá sobre sí misma.",
        "**Tema 3.5**: los datos se parten en dos trozos con rebanadas, como `datos[:400]` y `datos[400:]`: uno para aprender y otro para comprobar con casos que la red no ha visto.",
        "**Temas 5.7, 6.4 y 10.1**: la memoria de experiencia y las demostraciones son listas de intentos, y la red con memoria mira las últimas posturas, `historia[-10:]`."]),
    7: ("Muchas órdenes devuelven varias cosas a la vez, y desempaquetar es la forma limpia de recogerlas, cada una en su caja y con un nombre que diga qué es. `c, f = punto` se lee mucho mejor que andar con `punto[0]` y `punto[1]`.", [
        "**Tema 2.4**: un punto del espacio tiene tres números y su píxel en la foto dos: `x, y, z = posicion` y `c, f = pixel`.",
        "**Tema 3.5**: separar los datos en una parte para aprender y otra para comprobar se escribe así: `aprender, comprobar = ...`.",
        "**Tema 5.3**: el entorno de aprendizaje por refuerzo devuelve de golpe lo que ve el robot, la nota de ese paso y si ha terminado. Se recoge en una sola línea con varias cajas."]),
    8: ("Un diccionario traduce un nombre a un dato. Sirve para que el código hable el idioma de las personas, «el índice», y no el de la máquina, «if_mcp». Y es la forma natural de guardar ajustes y medidas con nombre, que es justo lo que hará falta para no perderse cuando tengas docenas de experimentos.", [
        "**Tema 2.1**: las 16 articulaciones, cada una con su nombre, su motor y sus límites.",
        "**Etapa 4**: las lecturas de los cuatro sensores de presión, una por yema, consultadas por el nombre del dedo.",
        "**Tema 5.8**: para comparar dos entrenamientos sin engañarte, guardarás sus ajustes en un diccionario, como `{\"paso\": 0.0003, \"intentos\": 5000}`, junto a sus resultados.",
        "**Tema 10.1**: cada instante de una demostración guardará con nombre la foto, la postura y la orden."]),
    9: ("Una pregunta de sí o no es la unidad mínima de juicio de un programa. Cada hito del curso es una pregunta: ¿ha llegado el dedo?, ¿está el error por debajo de 5 mm? En el mundo real serán preguntas de seguridad: ¿se está pasando de fuerza? Fíjate también en que las **máscaras** del apartado 16 son estas mismas preguntas, hechas a cada píxel de la foto a la vez.", [
        "**Tema 4.4**: ¿resbala la yema? Es una comparación entre dos fuerzas.",
        "**Tema 7.2**: ¿ha cogido el cilindro? Se pregunta tras cada intento y se cuentan los aciertos.",
        "**Tema 14.3**: la parada de emergencia es, en el fondo, una pregunta que se hace muchas veces por segundo: ¿fuerza mayor que el límite, o velocidad mayor que el límite?"]),
    10: ("Con `if` el programa decide. Hay una idea de fondo que conviene tener presente desde ya. Un robot programado a base de `if` hace exactamente lo que alguien previó, y nada más. Este curso existe porque, para una mano con 16 motores, nadie puede prever todos los casos: la mano tendrá que **aprender** sus propias reglas. Aun así, los `if` siguen siendo imprescindibles para la seguridad, para medir y como punto de comparación.", [
        "**Tema 8.5**: coger y colocar piezas con reglas y sin red, con una máquina de estados hecha de `if`: «si me estoy acercando y ya he llegado, cierro la mano».",
        "**Tema 8.6**: una red que aprende a corregir ese programa de reglas.",
        "**Tema 13.3**: comparar con datos reglas, imitación y refuerzo, y elegir el método que mejor funcione.",
        "**Tema 5.1**: quedarse con el mejor intento es un `if`: si esta nota supera a la mejor, la guardas. Tienes un adelanto al final del apartado 11."]),
    11: ("El bucle es el latido de la robótica. La simulación es un bucle de pasos. El control es un bucle que mira y corrige cientos de veces por segundo. Aprender es un bucle de intentos. Y evaluar es un bucle de pruebas, el «9 de cada 10» de los hitos. Cuando leas un programa de robótica, busca primero sus bucles: te dirán cómo está organizado.", [
        "**Tema 0.3**: escribirás tu propio buscador de yemas con dos bucles, uno por filas y otro por columnas. Funciona, pero es unas 50 veces más lento que el que usa NumPy. Así verás por qué existe NumPy.",
        "**Tema 2.5**: un bucle de 2.000 vueltas: postura al azar, esperar, foto y guardar.",
        "**Tema 5.3**: el bucle de decisión: mirar, decidir, actuar y recibir una nota, paso a paso.",
        "**Desde la etapa 3**: entrenar una red son bucles dentro de bucles, muchas vueltas a todos los datos. Tienes un adelanto al final del apartado 12."]),
    12: ("Una función envuelve una idea con un nombre: después ya no piensas en sus líneas, solo en lo que hace. Pero hay algo más profundo. En el curso, casi todo lo importante es una función. Un modelo recibe una orden y devuelve dónde estará la yema. Una **política** recibe lo que ve el robot y devuelve qué hacer. Una **recompensa** recibe lo que ha pasado y devuelve una nota. El aprendizaje automático consiste en encontrar funciones que nadie sabría escribir a mano, ajustando sus números con datos.", [
        "**Tema 0.3**: escribirás tus propias funciones, entre ellas tu buscador de yemas.",
        "**Tema 3.4**: una neurona es una función pequeña, y una red, funciones dentro de funciones.",
        "**Tema 5.5**: la política, la función que decide, será una red.",
        "**Tema 5.10**: la recompensa la escribes tú como función, y si está mal pensada la mano encuentra trampas para sacar buena nota sin hacer la tarea."]),
    13: ("Programar es, en buena parte, arreglar errores. Los de este apartado son los buenos, porque avisan: Python se para y te dice qué ha pasado y dónde. Los peligrosos son los que no avisan: un programa que funciona pero hace otra cosa, o una red que no aprende sin dar ningún mensaje. Por eso cada tema tiene un hito que **mide** si lo que crees que pasa pasa de verdad.", [
        "**Tema 0.4**: arreglarás tres programas rotos a propósito, uno de ellos de visión, leyendo los mensajes como aquí.",
        "**Etapa 3**: con redes, el error más típico es que los tamaños de dos tablas no encajan. Se lee igual: última línea, tipo y explicación.",
        "**Temas 3.11 y 5.10**: fallos sin mensaje, como entrenamientos que se atascan y manos que hacen trampas. Se descubren midiendo y mirando gráficas."]),
    14: ("Nadie programa un robot desde cero. Se apoya en bibliotecas que otros han escrito y probado durante años: tú pones la idea y las unes. Fijar la versión exacta, como `mujoco==4.2.0`, tiene un porqué serio: un resultado que no se puede repetir no vale como prueba.", [
        "**Tema 3.5**: PyTorch, la biblioteca con la que se entrenan las redes neuronales.",
        "**Tema 5.3**: escribirás un entorno en el formato estándar que entienden todas las herramientas de aprendizaje por refuerzo.",
        "**Tema 5.8**: Git, para guardar versiones de tu trabajo, y la costumbre de anotar versiones para que otra persona pueda repetir tus resultados.",
        "**Tema 14.4**: ROS 2, el sistema con el que se pasan mensajes los programas de un robot real."]),
    15: ("Las bibliotecas grandes se organizan en objetos: el modelo de la mano, sus datos, la cámara, y más adelante la red neuronal y el entorno. Cuando sepas leer `objeto.casilla` y `objeto.orden()`, podrás leer el código de cualquier biblioteca. Y fíjate en la cámara. Hoy rellenas tú sus casillas: hacia dónde mira y desde qué distancia. Más adelante la mano tendrá que **averiguar** esos números, mirando.", [
        "**Tema 2.4**: el ojo pasará a formar parte del modelo de la mano, como una pieza más.",
        "**Tema 3.5**: una red de PyTorch es un objeto: `red(entrada)` da su respuesta, y `red.parameters()` son los números que aprende.",
        "**Tema 5.3**: el entorno es un objeto con dos órdenes: `reset()` para empezar y `step(accion)` para dar un paso.",
        "**Tema 7.5**: calibrar la cámara, es decir, descubrir dónde está respecto a la mano, con menos de 2 mm de error."]),
    16: ("NumPy es la herramienta más importante de este cuaderno, porque en robótica todo son tablas de números. Una foto es una tabla de 360 × 480 × 3. Una postura, una fila de 16 ángulos. 2.000 posturas, una tabla de 2.000 × 16. Una red neuronal, unas cuantas tablas de pesos. NumPy hace las cuentas con la tabla entera de golpe, y por eso es rapidísimo. Lo que vas a hacer con la foto en miniatura, elegir píxeles con una regla y calcular su centro, es visión por ordenador de verdad, la más sencilla que existe.", [
        "**Tema 0.5**: un tema entero de tablas con NumPy, con la foto como tabla.",
        "**Temas 2.4 y 3.6**: llevar un punto del espacio a un píxel, y calcular dónde está la yema a partir de los ángulos. Son cuentas con tablas pequeñas, las **matrices**.",
        "**Tema 1.4**: el seno y el coseno trabajan en radianes, como MuJoCo.",
        "**Tema 3.5**: las tablas de PyTorch se manejan casi igual que las de NumPy. Lo que aprendes aquí sirve tal cual.",
        "**Tema 3.8**: una red aprenderá a encontrar las yemas en la foto sin reglas de color. El buscador hecho con máscaras será la referencia con la que compararla.",
        "**Tema 7.6**: separar un objeto del fondo con una máscara y hallar su centro con `.mean()`, igual que la yema."]),
    17: ("Una gráfica deja ver de un vistazo lo que en una lista de números no se ve. Los investigadores miran gráficas a todas horas: si un dedo tiembla, si se pasa de largo, si una red está aprendiendo o se ha atascado. Aprender a leerlas es tan importante como aprender a dibujarlas.", [
        "**Tema 0.5**: la primera gráfica de verdad: el ángulo del dedo frente a la fila donde lo ve la cámara.",
        "**Tema 2.2**: cómo llega un dedo a su meta: rápido, lento o temblando.",
        "**Tema 3.11**: el hito consiste en averiguar la avería de 5 entrenamientos **mirando solo sus gráficas**. Tienes un adelanto al final de este apartado.",
        "**Temas 5.8 y 15.7**: comparar entrenamientos, e informar del desarrollo de tu robot, con gráficas."]),
    18: ("Estas líneas preparan el taller igual en cualquier ordenador: la Raspberry, Colab o el que tengas dentro de cinco años. Es la misma idea que fijar versiones: que el resultado se pueda repetir.", [
        "**Tema 5.8**: Git, que aquí solo descarga la mano, lo usarás para guardar las versiones de tu propio trabajo.",
        "**Tema 14.1**: las órdenes de terminal, que aquí van detrás de un `!`, serán tu día a día en un ordenador propio con Linux."]),
    19: ("Casi todos los cuadernos del curso empezarán con estas mismas líneas. Cuando entre en juego una biblioteca nueva, se añadirá aquí un `import` más.", [
        "**Tema 3.5**: `import torch`, la biblioteca de redes neuronales PyTorch.",
        "**Tema 14.4**: las bibliotecas para hablar con ROS 2 y con el robot real."]),
    20: ("Separar el `modelo`, cómo es la mano, de los `datos`, cómo está ahora, es una idea que te acompañará siempre. Cambiar los `datos` es mover la mano. Cambiar el `modelo` es cambiar la mano misma: sus pesos, sus longitudes, el roce de sus yemas. Aquí cambias los colores de las yemas; más adelante cambiarás cosas mucho más interesantes.", [
        "**Tema 1.1**: escribirás tu propio archivo XML: un mundo con un cubo.",
        "**Tema 3.9**: cambiarás en secreto un dato del modelo de un dedo, y la mano tendrá que notarlo y descubrir el valor nuevo.",
        "**Tema 6.3**: la aleatorización de dominio: cambiar pesos y roces del modelo en cada intento, para que lo aprendido aguante en el mundo real."]),
    21: ("La cámara es el sentido que da sentido al curso. Hoy la colocas tú, a mano, con cuatro números, y la mano no sabe dónde está su propio ojo. Saberlo es imprescindible para pasar de «veo la yema en el píxel (336, 284)» a «la yema está en este punto del espacio».", [
        "**Tema 2.4**: el ojo irá montado dentro del modelo, y aprenderás cómo un punto del espacio acaba en un píxel. El hito: predecir el píxel de una yema con menos de 2 píxeles de error.",
        "**Tema 7.5**: la calibración mano-ojo: averiguar dónde está la cámara mirando a la mano.",
        "**Tema 14.8**: poner y calibrar una cámara real."]),
    22: ("Estas órdenes son los tres verbos de cualquier robot: **actuar** (`ordenar`), **sentir** su propio cuerpo (`angulo_real`) y **ver** (`foto`). El resto del curso consiste en combinarlos cada vez mejor. Primero la mano se mira, después aprende qué orden produce qué foto y, al final, usa ese conocimiento para hacer cosas en el mundo.", [
        "**Tema 2.3**: motores realistas, con ruido y retraso: el sensor deja de ser perfecto.",
        "**Tema 2.5**: el balbuceo: ordenar al azar, sentir y ver, miles de veces.",
        "**Tema 5.3**: estos verbos se convierten en la acción y lo observado de un entorno de aprendizaje.",
        "**Tema 14.6**: lo mismo, con un motor real, comparado con su gemelo simulado."]),
    23: ("Esto es visión por ordenador hecha a mano: reglas de color que puedes leer y entender. Funciona porque el mundo simulado es limpio: colores puros, sin sombras y con pegatinas. En el mundo real esas reglas se rompen. Por eso el curso las irá cambiando por redes que aprenden a ver.", [
        "**Tema 0.3**: escribirás tu propio buscador de yemas, píxel a píxel.",
        "**Tema 3.8**: una red convolucional que encuentra las yemas mirando la foto, sin reglas de color.",
        "**Tema 7.6**: encontrar un objeto en la imagen y saber cómo está girado.",
        "**Tema 15.3**: fotos reales, con reflejos, sombras y objetos nuevos."]),
    24: ("Estas órdenes son atajos para que P0.1 se lea fácil. En cada etapa nacerán atajos nuevos apoyados en los anteriores. Así se construye un programa grande: capas de funciones pequeñas, cada una apoyada en las de debajo.", [
        "**Tema 0.3**: crearás tus propios atajos, como una coreografía de dedos.",
        "**Tema 8.5**: coger y colocar piezas en cadena se escribirá con atajos como acercarse, coger y dejar, que se apoyan en todo lo anterior."]),
    25: ("Fíjate en un detalle del hito: no se fía solo de tu ángulo, también prueba con otros tres que no has elegido tú. Es la idea más importante para evaluar a un robot que aprende: **hay que probarlo en casos que no ha visto**. Si solo lo pruebas con lo que ya conoce, te engañarás.", [
        "**Tema 3.5**: el hito pide menos de 3 mm de error **en posturas nuevas**; acertar en las de entrenamiento no basta. Se llama sobreajuste a aprender de memoria sin entender.",
        "**Tema 5.8**: distinguir la suerte de una mejora de verdad.",
        "**Tema 13.5**: probar con otra física que el robot no ha visto, antes de pasar al robot real."]),
}


def recuadro(n):
    idea, usos = CONTEXTO[n]
    lineas = [f"> **Para qué te servirá.** {idea}", ">", "> **Dónde volverá a salir:**", ">"]
    lineas += [f"> - {u}" for u in usos]
    return "\n".join(lineas)


def poner_recuadros(celdas):
    """Mete el recuadro de cada apartado justo debajo de su título «## N. ...»."""
    puestos = set()
    for c in celdas:
        if c["cell_type"] != "markdown":
            continue
        texto = "".join(c["source"])

        def meter(m):
            n = int(m.group(1))
            if n not in CONTEXTO:
                return m.group(0)
            puestos.add(n)
            return m.group(0) + "\n" + recuadro(n) + "\n"

        nuevo = re.sub(r"^## (\d+)\. .*\n", meter, texto + "\n", flags=re.M)[:-1]
        c["source"] = nuevo.splitlines(True)
    faltan = set(CONTEXTO) - puestos
    if faltan:
        raise SystemExit(f"Recuadros sin apartado: {sorted(faltan)}")


def construir():
    celdas = PARTE_1 + PARTE_2 + [INTRO_3]
    usados = set()
    for clave, trozo in trozos_del_taller():
        if clave not in EXPLICA:
            raise SystemExit(f"Falta la explicación del trozo {clave}")
        usados.add(clave)
        celdas.append(code(trozo))
        celdas.append(md(EXPLICA[clave]))
        celdas.extend(PRUEBA.get(clave, []))
    sobran = set(EXPLICA) - usados
    if sobran:
        raise SystemExit(f"Explicaciones sin trozo: {sobran}")
    celdas += FINAL
    poner_recuadros(celdas)
    save("Py0.1_python_desde_cero.ipynb", celdas)
    print("Cuaderno escrito en", OUT)


g["OUT"] = OUT
construir()
