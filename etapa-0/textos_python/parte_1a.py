"""Python desde cero: apartados de «celda» a «decidir». Qué cuaderno lleva cada uno lo dice libros.py."""
from .piezas import AYUDANTES, code, lento, md, turno

CELDAS = [md('''
## §celda. Cómo funciona una celda

Este cuaderno está hecho de **celdas**. Las de texto, como esta, se leen. Las de código se ejecutan: al pulsar el botón ▶ de su izquierda, el ordenador hace lo que hay escrito dentro y pone el resultado debajo. También puedes pulsar **Mayúsculas + Intro** con el cursor dentro de la celda.

Si usas VS Code, la primera vez te pedirá que elijas un *kernel*, que es el motor de Python que ejecuta las celdas. Elige **Curso robótica (mano LEAP)**, como en P0.1.

Prueba con esta. Es la única que se entrega sin resultado: la vas a estrenar tú.
'''), code('''print("Hola. Soy tu primer programa.")'''), md('''
### La página y la memoria

Un cuaderno son en realidad dos cosas: **la página**, que es lo que ves, y **la memoria**, que no se ve y guarda lo que han hecho las celdas ejecutadas.

```text
      LA PÁGINA                               LA MEMORIA
  ┌─────────────────────────┐
  │ [1]  angulo = 60        │ ── ejecutar ──►  angulo: 60
  │                         │
  │ [2]  angulo = angulo+10 │ ── ejecutar ──►  angulo: 70
  │                         │ ── otra vez ──►  angulo: 80
  └─────────────────────────┘
```

De ahí salen cuatro reglas que ahorran muchos disgustos:

- **Escribir no es ejecutar.** Si cambias una celda y no pulsas ▶, la memoria no se entera.
- **El orden que cuenta es el de ejecución**, no el de la página. Ejecuta de arriba abajo; si te saltas una celda, las de después pueden fallar.
- **El número entre corchetes**, `[1]`, `[2]`…, dice en qué orden se han ejecutado. Un asterisco `[*]` significa «estoy trabajando».
- **Si todo se lía, reinicia.** La memoria se vacía, la página se queda como está y puedes empezar de arriba.

### Los botones que necesitas

| Quiero… | VS Code | Jupyter | Colab |
|---|---|---|---|
| Ejecutar una celda | ▶ a su izquierda | ▶ arriba | ▶ a su izquierda |
| Borrar los resultados guardados | *Clear All Outputs*, arriba | *Edit → Clear Outputs of All Cells* | *Editar → Borrar todos los resultados* |
| Parar una celda que no termina | ■ a su izquierda | ■ arriba | ■ a su izquierda |
| Vaciar la memoria y empezar | *Restart*, arriba | *Kernel → Restart Kernel* | *Entorno de ejecución → Reiniciar sesión* |
| Añadir una celda para probar cosas | *+ Code*, arriba | *+*, arriba | *+ Código*, arriba |
| Ver el índice de apartados | *Outline*, arriba | la lista, en la barra izquierda | la lista, en la barra izquierda |

**Un consejo antes de seguir:** este cuaderno se entrega con los resultados ya escritos. Bórralos todos ahora, con la segunda fila de la tabla. Así podrás adivinar qué va a salir antes de ejecutar, que es como más se aprende.
'''), md('''
### Los dos ayudantes

La celda siguiente es distinta de todas las demás: **no es para leerla**. Guarda dos herramientas que usarás durante todo el cuaderno:

- `comprueba`, el corrector de los ejercicios.
- La **cámara lenta**, que enseña cómo trabaja Python por dentro.

Sí, es larga y parece un jeroglífico. No importa: pulsa ▶ y sigue bajando. Usar una herramienta sin saber cómo está hecha es normal; lo haces cada día con el teléfono. Al final de la etapa (apartado §ayudantes) la abriremos trozo a trozo, y para entonces reconocerás casi todas sus piezas.
'''), code(AYUDANTES, True), md('''
### Cuando vuelvas otro día

Al cerrar el cuaderno, la memoria se borra y la página se queda. Para seguir donde lo dejaste, ejecuta la celda de los ayudantes, la de aquí arriba, y continúa por el apartado que te toque. Cada apartado crea todo lo que necesita.

> **Para recordar:** la página es lo escrito; la memoria, lo ejecutado. Si algo no cuadra, reinicia y ejecuta de arriba abajo.
'''), md('''
## §print. Escribir en pantalla: `print`

`print` significa «imprimir»: escribe en pantalla lo que pongas entre los paréntesis. Es la orden que más vas a ver, porque es la manera que tiene el programa de contarte cosas.

Fíjate en su forma, porque casi todas las órdenes de Python se escriben así: **el nombre de la orden y, entre paréntesis, lo que necesita, separado por comas**.

```text
   print( "La mano tiene" , 4 , "dedos" )
     │            │         │      │
  la orden     un texto     │   otro texto
                        un número
```

Lo que va entre comillas es un **texto**: Python lo escribe tal cual, sin mirarlo. Lo que va sin comillas, Python lo calcula primero. **Adivina antes de ejecutar:** ¿saldrá lo mismo en las dos líneas?
'''), code('''print("2 + 3")
print(2 + 3)'''), md('''
La primera línea escribe los cinco caracteres `2 + 3`; la segunda hace la suma y escribe `5`.

Si le das varias cosas separadas por comas, las escribe en la misma línea y pone un espacio entre ellas. P0.1 lo usa todo el rato, como en `print("Ese dedo admite de 0 a", TOPES[dedo], "grados.")`.
'''), code('''print("La mano tiene", 4, "dedos y", 16, "motores")
print()
print("La línea de arriba estaba vacía: print() sin nada deja una línea en blanco")'''), md('''
### ⚠️ Tu primer error, a propósito

¿Qué pasa si se te olvidan las comillas? Ejecuta la celda sin miedo: tiene que fallar.
'''), code('''print(Hola)''', falla=True), md('''
Sale un bloque de texto con colores. De momento mira solo **la última línea**: `NameError: name 'Hola' is not defined`, «el nombre Hola no está definido». Sin comillas, Python ha creído que `Hola` era el nombre de algo guardado, lo ha buscado y no lo ha encontrado. No se ha roto nada: corriges, vuelves a ejecutar y listo. El apartado §errores enseña a leer estos mensajes con calma.

### Comentarios: notas para personas

Todo lo que va detrás de una almohadilla `#` es un **comentario**: Python lo ignora. Sirve para dejar notas a quien lee el código. En el taller de P0.1, las líneas como `# --- C. Construir la mano ---` son comentarios que hacen de títulos.
'''), code('''# Esta línea entera es un comentario: no hace nada
print("Esto sí se escribe")   # y esto de aquí tampoco hace nada'''), md('''
> **Para recordar:** `print(...)` escribe en pantalla. Con comillas, tal cual; sin comillas, primero calcula. Lo que va detrás de `#` es para las personas.
'''), *turno('''
Escribe con un solo `print` la frase «En 2 minutos hay 120 segundos», pero sin escribir tú el 120: que lo calcule Python.

En todos los ejercicios, los tres puntos `...` marcan el sitio de tu respuesta: bórralos y escribe ahí. Python los llama `Ellipsis`, y esa es la palabra que verás si ejecutas la celda sin cambiarlos.
''', '''print(...)''', ['''print("En 2 minutos hay", 2 * 60, "segundos")'''],
    "Son tres cosas separadas por comas: un texto, una cuenta y otro texto. Multiplicar se escribe con un asterisco: `2 * 60`.",
    "No hace falta poner espacios al final de «hay» ni al principio de «segundos»: `print` los añade solo."), md('''
## §numeros. Números y cuentas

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

**Y con la división:** `/` da siempre un número con decimales, aunque la división sea exacta. `6 / 2` es `3.0`.
'''), code('''print(7 + 2, 7 - 2, 7 * 2, 7 / 2)
print(7 // 2, 7 % 2, 2 ** 3)
print("Pasos de 2 milésimas en un segundo:", 1 / 0.002)'''), md('''
### Para qué sirven `//` y `%`: los 16 motores

Los 16 motores de la mano van numerados de 0 a 15, de cuatro en cuatro: del 0 al 3 son del índice; del 4 al 7, del corazón; después vienen los del anular y los del pulgar.

```text
 motor:       0  1  2  3 │ 4  5  6  7 │ 8  9 10 11 │12 13 14 15
 dedo:          índice   │  corazón   │   anular   │   pulgar
 motor // 4:       0     │     1      │     2      │     3        ← qué dedo
 motor % 4:   0  1  2  3 │ 0  1  2  3 │ 0  1  2  3 │ 0  1  2  3   ← qué puesto en ese dedo
```

¿De qué dedo es el motor 9? Se reparte 9 en grupos de 4: salen **2** grupos enteros, que es `9 // 4`, y sobra **1**, que es `9 % 4`. Es el dedo número 2, el anular, y dentro de él el puesto 1. Siempre que algo vaya en grupos iguales, `//` dice en qué grupo estás y `%`, en qué puesto del grupo.
'''), code('''print("El motor 9 es del dedo", 9 // 4, "y ocupa el puesto", 9 % 4)'''), md('''
### El orden de las operaciones

Como en el colegio: primero potencias, después multiplicaciones y divisiones, y al final sumas y restas. Los **paréntesis** mandan sobre todo.
'''), code('''print(2 + 3 * 4)
print((2 + 3) * 4)'''), md('''
### Órdenes con números que salen en P0.1

| Orden | Qué hace | Ejemplo | Resultado |
|---|---|---|---|
| `round(x)` | Redondea al entero más cercano | `round(9.7)` | `10` |
| `round(x, n)` | Redondea dejando `n` decimales | `round(59.1234, 2)` | `59.12` |
| `abs(x)` | El valor absoluto: quita el signo menos | `abs(-1.4)` | `1.4` |
| `max(...)` y `min(...)` | El mayor y el menor | `max(3, 8, 5)` | `8` |
'''), code('''print(round(9.7), round(59.1234, 2), abs(-1.4), abs(1.4), max(3, 8, 5), min(3, 8, 5))
print(round(0.4 * 25))'''), md('''
La última línea sale en `dejar_pasar`, en el taller: 0,4 segundos a 25 fotos por segundo son 10 fotos.

### Cómo calcula Python una línea larga

Las líneas largas asustan hasta que se conoce el truco: Python las resuelve **de dentro hacia fuera**, una operación cada vez, y va cambiando cada trozo por su resultado. Por ejemplo, ¿cuánto le falta a un dedo que está en 59,1 grados para llegar a los 60 que le pediste?

```text
 round(abs(59.1 - 60), 1)
           └───────┘              1.º  la resta, que es lo de más adentro
 round(abs(-0.9), 1)
       └───────┘                  2.º  abs quita el signo menos
 round(0.9, 1)
 └───────────┘                    3.º  round deja un solo decimal
 0.9
```

**Este truco vale para todas las líneas del curso.** Cuando una te supere, cópiala en un papel y resuélvela así, trozo a trozo.
'''), code('''print(59.1 - 60)
print(abs(59.1 - 60))
print(round(abs(59.1 - 60), 1))'''), md('''
### Una rareza: las colas de cifras

En la celda anterior no ha salido `-0.9`, sino `-0.8999999999999986`. Los ordenadores guardan los decimales en binario, y muchos no caben exactos, igual que 1/3 no cabe exacto en 0,3333. Por eso a veces aparece una cola de cifras inesperada. El caso más famoso:
'''), code('''print(0.1 + 0.2)'''), md('''
No es un fallo de tu programa: pasa en casi todos los lenguajes. La diferencia es ridícula, pero tiene dos consecuencias. Los resultados se **redondean** al escribirlos, y dos decimales **no se comparan esperando que sean idénticos**, sino con un margen. C0.2 lo explica más despacio.

### Números con una `e` dentro

Cuando un número es muy grande o muy pequeño, Python lo escribe de otra manera:
'''), code('''print(0.00001)
print(3e-4)
print(2.5e6)'''), md('''
`1e-05` se lee «un 1 con la coma movida 5 sitios a la izquierda»: 0,00001. `3e-4` es 0,0003, y `2.5e6`, con la coma 6 sitios a la derecha, son dos millones y medio. **Mira siempre el final del número:** `1.2e-16` no es 1,2; es casi cero. En la etapa 3 verás muchos, porque el tamaño del paso con el que aprende una red se suele escribir así.

> **Para recordar:** decimales con punto. `/` siempre da decimales. Una línea larga se lee de dentro hacia fuera. Los decimales se comparan con margen.
'''), *turno('''
¿Cuántos pasos de 2 milésimas hay en 3 segundos? Escribe la cuenta detrás del signo `=`, en lugar de los tres puntos. Una cuenta, no el resultado.

La primera línea guarda tu respuesta con el nombre `pasos`; cómo funciona eso es justo el tema del apartado siguiente. La de `comprueba` es el corrector: no la toques.
''', '''pasos = ...
comprueba(pasos, 1500)''', ['''pasos = 3 / 0.002'''],
    "Es la misma cuenta que «pasos en un segundo», pero con 3 segundos.",
    "Sale `1500.0`, con decimales, porque `/` siempre los da. Para Python, `1500.0` y `1500` son iguales. Con `round(3 / 0.002)` saldría `1500` a secas."), *turno('''
¿De qué dedo es el motor 14, y qué puesto ocupa en él? Que lo calcule Python con `//` y `%`.
''', '''dedo = ...
puesto = ...
comprueba(dedo, 3)
comprueba(puesto, 2)''', ['''dedo = 14 // 4''', '''puesto = 14 % 4'''],
    "Copia la cuenta del motor 9 y cambia el número.",
    "14 son 3 grupos enteros de 4, que suman 12, y sobran 2. El dedo 3 es el pulgar."), *turno('''
Esta celda quiere calcular la media de dos ángulos, 28,6 y 59,1, y da un disparate. No hay error en rojo: la cuenta está mal pensada. Arréglala.
''', '''media = 28.6 + 59.1 / 2
comprueba(round(media, 2), 43.85)''', {"media = 28.6 + 59.1 / 2": "media = (28.6 + 59.1) / 2"},
    "¿Qué hace Python primero, la suma o la división?",
    "Sin paréntesis, Python divide solo el 59,1. Los errores que no avisan, como este, son los más peligrosos: por eso conviene saber de antemano qué número esperas, aunque sea a ojo."), md('''
## §variables. Variables: cajas con nombre

Una **variable** es una caja con una etiqueta en la que se guarda un dato para usarlo después. Se crea con el signo `=`:

```text
      angulo = 60

     ┌──────────┐
     │    60    │   ← lo que hay dentro: el dato
     └──────────┘
        angulo      ← la etiqueta: el nombre
```
'''), code('''angulo = 60
print(angulo)
print(angulo + 10)
print(angulo)'''), md('''
Fíjate en la última línea: sigue diciendo 60. `angulo + 10` calcula 70 y lo escribe, pero no cambia la caja. **Una caja solo cambia cuando hay un `=`.**

### El `=` no significa «es igual a»

Significa «**guarda** lo de la derecha en la caja de la izquierda». Python lo hace siempre en este orden:

1. Calcula lo que hay a la **derecha** del `=`.
2. Guarda el resultado en la caja de la **izquierda**. Si ya tenía algo, lo borra.

Por eso esta línea, que en matemáticas sería absurda, en Python es normalísima. Sale en el hito de P0.1 para contar fallos:

```python
fallos = fallos + 1
```

### Ver trabajar a Python: la cámara lenta

Aquí tienes la herramienta de la que hablábamos. Si escribes `%%camara_lenta` en la **primera línea** de una celda, el ordenador la ejecuta línea a línea y te enseña una tabla con lo que ha pasado en cada paso. Las cajas que acaban de cambiar salen en amarillo.
'''), lento('''fallos = 0
fallos = fallos + 1
fallos = fallos + 1
print("Fallos contados:", fallos)'''), md('''
Léela fila a fila:

- **Paso 1.** La caja `fallos` se crea con un 0.
- **Paso 2.** A la derecha del `=` pone `fallos + 1`. En ese momento `fallos` vale 0, así que la cuenta es 0 + 1 = 1. Ese 1 se guarda en `fallos`, encima del 0.
- **Paso 3.** La misma línea, pero ahora `fallos` vale 1: 1 + 1 = 2.
- **Paso 4.** `print` lee la caja, sin cambiarla.

Puedes poner `%%camara_lenta` en cualquier celda de este cuaderno y de los tres siguientes, también en tus ejercicios. Es la mejor respuesta a «no entiendo qué hace esto».

En internet verás a menudo `fallos += 1`. Es una forma corta de escribir `fallos = fallos + 1`: hace exactamente lo mismo.

### La caja guarda el resultado, no la cuenta

**Adivina antes de ejecutar:** ¿qué escribirá, 60 o 100?
'''), code('''angulo = 30
doble = angulo * 2
angulo = 50
print(doble)'''), md('''
Sale 60. En una hoja de cálculo, si cambias una casilla se recalculan las demás. Las cajas de Python no funcionan así: `doble` guardó un 60 y no recuerda de dónde salió. Si quieres el doble del ángulo nuevo, hay que volver a hacer la cuenta. A cámara lenta se ve en el paso 3: cambia `angulo`, y `doble` ni se inmuta.
'''), lento('''angulo = 30
doble = angulo * 2
angulo = 50
print(doble)'''), md('''
### Normas para los nombres

- Letras, números y el guion bajo `_`. Sin espacios: `mi_angulo`, no `mi angulo`. Python admite tildes y eñes, pero en el curso no las usamos en los nombres, para que funcionen en cualquier teclado.
- No pueden empezar por un número: `postura2` vale, `2postura` no.
- **Mayúsculas y minúsculas son distintas:** `angulo` y `Angulo` son dos cajas diferentes.
- Por costumbre, los nombres en MAYÚSCULAS, como `PASOS_POR_FOTO` o `TOPES` en el taller, son ajustes fijos que no deberían cambiar. Python no lo impide; es un aviso para las personas.
- **No uses el nombre de una orden**, como `max` o `print`. Si escribes `max = 5`, tapas la orden, y la próxima vez que quieras el mayor de dos números Python dirá que no puede. Si te pasa, reinicia.

Elige nombres que digan lo que guardan. `angulo_real` se entiende dentro de un mes; `x2` no.

En VS Code, el botón *Jupyter Variables* de arriba abre una tabla con todas las cajas que hay ahora mismo en la memoria. Pruébalo.

> **Para recordar:** `=` guarda: calcula la derecha y lo mete en la caja de la izquierda. La caja guarda el resultado, no la cuenta. «Lo nuevo = lo de antes + un cambio».
'''), *turno('''
Un dedo está a 20 grados y cada orden lo sube 15. Escribe **dos veces** la línea que guarda en `angulo` el ángulo nuevo a partir del que ya hay. No escribas ni 35 ni 50.
''', '''angulo = 20
angulo = ...
angulo = ...
comprueba(angulo, 50)''', ['''angulo = angulo + 15''', '''angulo = angulo + 15'''],
    "Es la misma forma que `fallos = fallos + 1`.",
    "También vale `angulo += 15`. Si pones `%%camara_lenta` en la primera línea, verás los tres valores: 20, 35 y 50."), *turno('''
Sin ejecutar nada, decide cuánto vale `b` al final y escríbelo en `mi_prediccion`. Después ejecuta.
''', '''a = 5
b = a + 1
a = 10
b = b + 1

mi_prediccion = ...
comprueba(mi_prediccion, b)''', ['''mi_prediccion = 7'''],
    "Hazlo con papel: una columna para `a`, otra para `b`, y una fila por línea.",
    "`b` guarda 6 en la segunda línea. Que después cambie `a` no le afecta. La cuarta línea le suma 1 y queda en 7."), md('''
## §textos. Textos

Un texto, que los programadores llaman *string*, va entre comillas. Pueden ser dobles `"..."` o simples `'...'`, mientras abran y cierren las mismas.

### Pegar textos

El `+` entre dos textos los **pega**, sin añadir espacios. Un número no se puede pegar a un texto directamente: antes hay que convertirlo con `str()`. Es lo que hace `tres_formas` en P0.1 para escribir los títulos de las fotos:
'''), code('''angulo = 30
titulo = "orden " + str(angulo) + " grados"
print(titulo)
print(len(titulo), "caracteres")'''), md('''
`len` dice cuántos caracteres tiene un texto, espacios incluidos. Más adelante verás que también cuenta lo que hay en una lista.

En el taller se pegan así los nombres de los motores: `MOTORES[dedo] + "_act"` une `"if_mcp"` y `"_act"` para formar `"if_mcp_act"`, el nombre que MuJoCo da al motor del nudillo del índice (apartado §bloque_e).

### Órdenes que lleva dentro un texto

Un texto trae sus propias órdenes, llamadas **métodos**. Se escriben detrás del texto, con un punto:

| Método | Qué hace | Ejemplo | Resultado |
|---|---|---|---|
| `.lower()` | Todo a minúsculas | `"Índice".lower()` | `"índice"` |
| `.upper()` | Todo a mayúsculas | `"pulgar".upper()` | `"PULGAR"` |
| `.strip()` | Quita los espacios del principio y del final | `"  pulgar ".strip()` | `"pulgar"` |
| `.replace(a, b)` | Cambia cada `a` por `b` | `"3.5".replace(".", ",")` | `"3,5"` |

Se pueden **encadenar**. Python va de izquierda a derecha, y cada método trabaja sobre el resultado del anterior:

```text
 "  Índice ".lower().strip().replace("í", "i")
 └──────────────────┘                           "  índice "
            "  índice ".strip()                 "índice"
                       "índice".replace(...)    "indice"
```

La primera línea de `mover`, en P0.1, hace exactamente esto, para que dé igual si escribes «Índice», «índice » o «indice»:
'''), code('''dedo = "  Índice "
print("[" + dedo + "]")
dedo = dedo.lower().strip().replace("í", "i").replace("ó", "o")
print("[" + dedo + "]")'''), md('''
Los corchetes solo están para que veas dónde empiezan y acaban los espacios. Y fíjate en el `dedo =` de la tercera línea: los métodos de un texto **no lo cambian**, devuelven uno nuevo. Si no lo guardas, se pierde.

### Textos con huecos: las *f-strings*

Pegar trozos con `+` y `str()` es incómodo. Si pones una `f` justo antes de las comillas, puedes meter dentro del texto, entre llaves `{}`, cualquier caja o cuenta. Python la cambia por su valor:
'''), code('''dedo = "pulgar"
angulo = 40
print(f"El {dedo} va a {angulo} grados, la mitad de {angulo * 2}")'''), md('''
Detrás de dos puntos, dentro de las llaves, se dice **cómo** escribir el dato. Estos son los formatos que salen en los primeros cuadernos:

| Formato | Qué significa | Ejemplo | Resultado |
|---|---|---|---|
| `{x:.2f}` | Con 2 decimales | `f"{3.14159:.2f}"` | `3.14` |
| `{x:3d}` | Un entero, ocupando 3 caracteres | `f"{7:3d}"` | `  7` |
| `{x:>8}` | Ocupar 8 caracteres, pegado a la derecha | `f"{'hola':>8}"` | `    hola` |
| `{x:8s}` | Un texto ocupando 8 caracteres, pegado a la izquierda | `f"{'hola':8s}"` | `hola    ` |
| `{x:04d}` | Un entero de 4 cifras, rellenando con ceros | `f"{7:04d}"` | `0007` |

Todos sirven para lo mismo: que las tablas salgan con las columnas alineadas. Las rayas `|` de la celda dejan ver los huecos:
'''), code('''print(f"|{3.14159:.2f}|{7:3d}|{'hola':>8}|{'hola':8s}|{7:04d}|")
print()
print(f"{'índice':>8}: fila {284:3d}")
print(f"{'pulgar':>8}: fila {61:3d}")'''), md('''
Un detalle de esa celda: dentro de una f-string que empieza con comillas dobles, los textos de los huecos van con comillas **simples**, `'índice'`. Así Python no confunde dónde acaba el texto grande.

> **Para recordar:** `+` pega textos y `str()` convierte un número en texto. Los métodos van detrás de un punto y devuelven un texto nuevo. Con `f"...{caja}..."` se rellenan huecos.
'''), *turno('''
MuJoCo llama a cada motor con tres trozos unidos por guiones bajos: el dedo, la articulación y `act`. Construye el nombre del motor a partir de las dos cajas.
''', '''dedo = "mf"
articulacion = "pip"
nombre = ...
comprueba(nombre, "mf_pip_act")''', ['''nombre = dedo + "_" + articulacion + "_act"'''],
    "Hay que pegar cuatro trozos: `dedo`, un guion bajo, `articulacion` y `\"_act\"`.",
    "Con una f-string queda más corto: `f\"{dedo}_{articulacion}_act\"`. Las dos formas valen."), *turno('''
Convierte el ángulo en un texto que diga `corazón: 38.7 grados`, con un solo decimal, usando una f-string.
''', '''dedo = "corazón"
angulo = 38.7123
frase = ...
comprueba(frase, "corazón: 38.7 grados")''', ['''frase = f"{dedo}: {angulo:.1f} grados"'''],
    "Dos huecos: `{dedo}` y `{angulo:...}` con el formato de un decimal.",
    "Si te sale `38.7123`, falta el `:.1f`. Si salen las llaves tal cual, falta la `f` de delante de las comillas."), md('''
## §tipos. Tipos de datos

Cada dato es de un **tipo**, y el tipo decide qué se puede hacer con él. `type()` dice de qué tipo es:
'''), code('''print(type(60))
print(type(59.1))
print(type("pulgar"))
print(type(True))
print(type(None))'''), md('''
La palabra `class` significa «clase», es decir, tipo. Los cinco que necesitas de momento:

| Tipo | Nombre en Python | Ejemplos | Para qué |
|---|---|---|---|
| Entero | `int` | `60`, `-15`, `0` | Contar: pasos, fotos, filas |
| Decimal | `float` | `59.1`, `0.002` | Medir: ángulos, segundos |
| Texto | `str` | `"pulgar"` | Nombres y mensajes |
| Verdadero o falso | `bool` | `True`, `False` | Respuestas a preguntas (apartado §preguntas) |
| Nada | `NoneType` | `None` | «No hay dato». `buscar_yema` lo devuelve cuando no ve la yema |

### El mismo signo, distinto según el tipo

**Adivina antes de ejecutar:** solo cambian las comillas.
'''), code('''print(60 + 1)
print("60" + "1")'''), md('''
Con números, `+` suma. Con textos, pega: `"60"` son los caracteres 6 y 0, no el número sesenta. Es una confusión muy típica, porque en pantalla se ven iguales.

### Convertir de un tipo a otro

`int()`, `float()` y `str()` convierten. P0.1 los usa varias veces:
'''), code('''print(int(59.87))
print(float("2.5") + 1)
print(str(60) + " grados")'''), md('''
`int()` **corta** los decimales, no redondea: `int(59.87)` es 59. Para redondear se usa `round()`.

### Verdadero vale 1

Por dentro, `True` cuenta como 1 y `False` como 0, así que se pueden sumar. Parece una rareza, pero es un truco muy usado: **sumar respuestas es contar cuántas son verdaderas**. Así cuenta el curso los píxeles rojos de una foto.
'''), code('''print(True + True + False)'''), md('''
> **Para recordar:** `int` cuenta, `float` mide, `str` es texto, `bool` contesta sí o no y `None` es «no hay dato». `"60"` no es `60`.
'''), *turno('''
El sensor te ha llegado como texto. Calcula el doble de ese ángulo.
''', '''lectura = "59.1"
doble = ...
comprueba(doble, 118.2)''', ['''doble = float(lectura) * 2'''],
    "Primero convierte el texto en un número con decimales.",
    "Si escribes `lectura * 2` sale `\"59.159.1\"`: multiplicar un texto lo repite. Python no se queja, porque para él tiene sentido."), *turno('''
¿De qué tipo es el resultado de `8 / 2`? Escribe el nombre del tipo, sin comillas: `int`, `float` o `str`.
''', '''mi_respuesta = ...
comprueba(mi_respuesta, type(8 / 2))''', ['''mi_respuesta = float'''],
    "Vuelve a leer lo que dice el apartado §numeros sobre `/`.",
    "`8 / 2` es `4.0`. En cambio, `8 // 2` es `4`, un `int`."), md('''
## §listas. Listas: muchos datos en una caja

Una **lista** guarda varios datos en orden, entre corchetes y separados por comas:
'''), code('''filas = [284, 205, 115, 61]
print(filas)
print("Hay", len(filas), "filas")'''), md('''
Son medidas de verdad, de P0.1: las filas de la foto donde la cámara ve la yema del índice con el dedo a 0, 30, 60 y 90 grados.

### Pedir un dato por su posición

Cada dato tiene una **posición**, y **se empieza a contar desde 0**: el primero está en la posición 0, el segundo en la 1… Es la regla que más errores provoca al principio. Los números negativos cuentan desde el final: `-1` es el último.

```text
 lista:            [ 284 , 205 , 115 ,  61 ]
 posición:            0     1     2     3
 desde el final:     -4    -3    -2    -1
```
'''), code('''filas = [284, 205, 115, 61]
print(filas[0])
print(filas[1])
print(filas[-1])'''), md('''
¿Por qué desde 0? Porque la posición dice **cuántos datos hay que saltar** para llegar: para el primero, ninguno.

P0.1 lo usa mucho. `punto[0]` es la columna de una yema y `punto[1]` su fila; `fotos[-1]` es la última foto de un vídeo. Con los textos funciona igual: `"indice"[0]` es `"i"`.

### Cambiar, añadir y juntar
'''), lento('''fotos = []
fotos.append("foto 1")
fotos.append("foto 2")
fotos.extend(["foto 3", "foto 4"])
fotos = fotos + ["foto 5"]
fotos[0] = "foto nueva"
fotos.clear()'''), md('''
`append` añade **un** dato; `extend`, **todos los de otra lista**. Si en la cuarta línea pusieras `append`, la lista entera entraría como un solo dato, metida dentro de la otra.

Todas las operaciones con listas que salen en los primeros cuadernos:

| Qué escribes | Qué hace |
|---|---|
| `[]` | Una lista vacía |
| `lista.append(x)` | Añade **un** dato al final |
| `lista.extend(otra)` | Añade al final **todos** los datos de otra lista |
| `lista + otra` | Una lista nueva con las dos pegadas |
| `lista * 3` | Una lista nueva que la repite tres veces |
| `lista[0] = x` | Cambia el dato de la posición 0 |
| `lista.copy()` | Una copia independiente |
| `lista.clear()` | La vacía |
| `lista.index(x)` | En qué posición está `x` |
| `len(lista)` | Cuántos datos tiene |
| `sum(lista)`, `max(lista)`, `min(lista)` | La suma, el mayor y el menor |
| `x in lista` | ¿Está `x` en la lista? Responde `True` o `False` |

`dejar_pasar`, en el taller, empieza con `fotos = []` y hace `fotos.append(foto())` cada vez que saca una foto. Y `saludar` va pegando vídeos con `fotos = fotos + dejar_pasar(0.4)`.

Una diferencia con los textos: `append`, `extend` y `clear` **sí cambian la lista**, y no devuelven nada. Se escribe `fotos.append(x)`, no `fotos = fotos.append(x)`; eso dejaría la caja con `None`.
'''), code('''filas = [284, 205, 115, 61]
print("Suma:", sum(filas), "| mayor:", max(filas), "| menor:", min(filas))
print("El 115 está en la posición", filas.index(115))
print("¿Está el 300?", 300 in filas)'''), md('''
### Rebanadas: un trozo de la lista

`lista[a:b]` da los datos desde la posición `a` hasta **antes** de la `b`. Para no liarte, imagina que los números no señalan los datos, sino los **cortes** entre ellos:

```text
 datos:       a     b     c     d     e     f
 cortes:   0     1     2     3     4     5     6

 letras[1:4]     └─────────────────┘                b, c, d
```

Así se ve por qué `letras[1:4]` da tres datos: del corte 1 al corte 4 hay 4 − 1 = 3. Si no pones `a`, empieza al principio; si no pones `b`, llega hasta el final.
'''), code('''letras = ["a", "b", "c", "d", "e", "f"]
print(letras[1:4])
print(letras[:2])
print(letras[3:])
print(letras[::2])'''), md('''
La última, `[::2]`, añade un tercer número: el **salto**. Toma de dos en dos. La lupa de P0.1 lo usa para dibujar una rejilla. Las rebanadas son básicas para trabajar con fotos (apartado §foto).

### Una postura entera de la mano

Con lo que sabes ya puedes escribir una postura: **16 números, uno por motor**, en grados. Este es el puño del tema 0.2, y se escribe así de corto:
'''), code('''puno = [90, 0, 80, 50] * 3 + [10, 80, 40, 40]
print(puno)
print(len(puno), "números, uno por motor")
print("Nudillo del corazón:", puno[4])
print("Los cuatro motores del anular:", puno[8:12])'''), md('''
`[90, 0, 80, 50] * 3` repite los cuatro números de un dedo tres veces, y el `+` pega los del pulgar. Los del anular son las posiciones 8, 9, 10 y 11: por eso la rebanada es `[8:12]`.

### Listas dentro de listas

Una lista puede guardar cualquier cosa, también otras listas. Es la forma de escribir una **tabla**:
'''), code('''medidas = [[0, 284], [30, 205], [60, 115], [90, 61]]   # parejas [orden, fila]
print(medidas[1])
print(medidas[1][0], "grados → fila", medidas[1][1])'''), md('''
Se lee de izquierda a derecha: `medidas[1]` es la segunda pareja, que es una lista, y `medidas[1][1]` saca de esa lista su segundo dato. Una foto es esto mismo a lo grande: una lista de filas, y cada fila, una lista de puntos.

### ⚠️ La trampa: dos nombres, una sola lista

**Adivina antes de ejecutar:** solo se cambia `otra`. ¿Cambiará también `original`?
'''), lento('''original = [90, 0, 80]
otra = original
otra[0] = 5
copia = original.copy()
copia[1] = 77'''), md('''
En el paso 3 se ponen amarillas **las dos**. La línea `otra = original` no copia nada: pega una segunda etiqueta en la misma lista. Lo que toques por un nombre se ve por el otro. En cambio, `.copy()` crea una lista nueva, y en el paso 5 solo cambia ella.

```text
   original ──┐
              ├──►  [5, 0, 80]          una sola lista, dos etiquetas
   otra ──────┘
   copia ────────►  [5, 77, 80]         otra lista distinta
```

Con los números y los textos no pasa, porque no se pueden cambiar por dentro. Pasa con las listas, los diccionarios y las fotos. **Si vas a modificar algo y quieres conservar el original, usa `.copy()`.** Es lo que hace `marcar`, en el taller, antes de pintar sobre una foto.

> **Para recordar:** se cuenta desde 0 y `-1` es el último. `lista[a:b]` llega hasta antes de `b`. `append` añade un dato. `=` no copia una lista; `.copy()`, sí.
'''), *turno('''
Guarda en `ultimo` el último dato de la lista, con una posición negativa, y en `cuantos`, cuántos datos tiene.
''', '''angulos = [0, 15, 30, 45, 60, 75]
ultimo = ...
cuantos = ...
comprueba(ultimo, 75)
comprueba(cuantos, 6)''', ['''ultimo = angulos[-1]''', '''cuantos = len(angulos)'''],
    "`-1` y `len`.",
    "También valdría `angulos[5]`, pero dejaría de ser el último en cuanto la lista creciera. `-1` lo es siempre."), *turno('''
Copia el puño y, en la copia, estira el dedo índice: sus motores de las posiciones 0, 2 y 3 tienen que valer 0. El puño original no debe cambiar.
''', '''puno = [90, 0, 80, 50] * 3 + [10, 80, 40, 40]
senalar = ...
...
comprueba(senalar, [0, 0, 0, 0, 90, 0, 80, 50, 90, 0, 80, 50, 10, 80, 40, 40])
comprueba(puno[0], 90)''', ['''senalar = puno.copy()''', '''senalar[0] = 0
senalar[2] = 0
senalar[3] = 0'''],
    "La primera línea es una copia con `.copy()`. Donde están los otros tres puntos van tres líneas, una por motor, como `senalar[0] = 0`.",
    "Si la segunda comprobación falla, has escrito `senalar = puno`: es la trampa de las dos etiquetas."), *turno('''
De la postura entera, saca solo los cuatro números del **corazón**, con una rebanada.
''', '''postura = [0, -15, 0, 0,   5, 15, 25, 35,   90, 0, 80, 50,   10, 80, 40, 40]
corazon = ...
comprueba(corazon, [5, 15, 25, 35])''', ['''corazon = postura[4:8]'''],
    "Los motores del corazón son del 4 al 7. ¿Hasta qué número hay que escribir para que entre el 7?",
    "Del corte 4 al corte 8 hay cuatro datos. Con `[4:7]` faltaría el último."), md('''
## §repartir. Repartir una lista en varias cajas

Si una lista tiene dos datos, puedes guardarlos en dos cajas de una vez, separando los nombres con una coma. Se llama **desempaquetar**, y sale muchísimo en P0.1:

```text
   c , f = [336, 284]
   │   │     │    │
   │   └─────│────┘
   └─────────┘
```
'''), code('''punto = [336, 284]
c, f = punto
print("columna:", c, "| fila:", f)'''), md('''
`c, f = punto` guarda el primer dato en `c` y el segundo en `f`. Tiene que haber tantos nombres como datos; si no, da error.

Con la misma idea se crean varias cajas a la vez, como hace `seguir_con_la_camara`:
'''), code('''tiempos, angulos, filas = [], [], []
print(tiempos, angulos, filas)'''), md('''
### Tuplas

A veces verás datos entre **paréntesis** en lugar de corchetes: `(-120, 50)`. Es una **tupla**: como una lista, pero que no se puede cambiar después de creada. Para leerla y desempaquetarla funciona igual. `presentar_mano` guarda así dónde poner cada letrero.
'''), code('''desplazamiento = (-120, 50)
dc, df = desplazamiento
print(dc, df, desplazamiento[0])'''), md('''
> **Para recordar:** `c, f = punto` reparte los datos en orden. Una tupla, entre paréntesis, es una lista que no se puede cambiar.
'''), *turno('''
Alguien ha guardado el punto al revés: primero la fila y después la columna. Repártelo en `f` y `c`, y crea `punto` en el orden bueno, `[columna, fila]`.
''', '''al_reves = [115, 310]     # [fila, columna]
...
punto = ...
comprueba(punto, [310, 115])''', ['''f, c = al_reves''', '''punto = [c, f]'''],
    "Primera línea: `f, c = al_reves`, porque el primer dato es la fila.",
    "Confundir fila y columna es el error más clásico al trabajar con fotos. Volverá a salir en el apartado §foto."), md('''
## §diccionarios. Diccionarios: datos con nombre

Una lista se consulta por **posición**. Un **diccionario** se consulta por **nombre**, como uno de papel: buscas la palabra y te da su significado. Va entre llaves, con parejas `clave: valor`.

```text
 lista:          posición       0         1         2         3
                 dato          90        90        90        75

 diccionario:    clave      "indice"  "corazon"  "anular"  "pulgar"
                 valor         90        90        90        75
```
'''), code('''TOPES = {"indice": 90, "corazon": 90, "anular": 90, "pulgar": 75}
print(TOPES["pulgar"])
print(TOPES["indice"])'''), md('''
`TOPES["pulgar"]` se entiende solo; `topes[3]` obligaría a recordar que el 3 es el pulgar. Por eso el taller de P0.1 tiene cinco diccionarios, y todos traducen el nombre de un dedo a otra cosa:

| Diccionario | Traduce el dedo a… | Ejemplo |
|---|---|---|
| `COLORES` | El color de su pegatina, en rojo, verde y azul | `COLORES["indice"]` → `[1.0, 0.05, 0.05]` |
| `YEMAS` | El nombre de su yema dentro de MuJoCo | `YEMAS["indice"]` → `"if_tip"` |
| `MOTORES` | El nombre del motor de su nudillo dentro de MuJoCo | `MOTORES["indice"]` → `"if_mcp"` |
| `TOPES` | El ángulo máximo que se le permite | `TOPES["pulgar"]` → `75` |
| `NOMBRES_BONITOS` | Su nombre con tilde, para escribirlo en pantalla | `NOMBRES_BONITOS["indice"]` → `"índice"` |

Así el resto del código puede hablar de «índice» y no tiene que recordar que en MuJoCo se llama `if_mcp`.

### Preguntar, añadir y encadenar
'''), code('''colores = {"indice": [1.0, 0.05, 0.05], "corazon": [0.05, 0.9, 0.05]}
print("anular" in colores)
colores["anular"] = [0.9, 0.05, 0.9]
print("anular" in colores)
print(len(colores), "dedos con color")
print(colores["indice"][0], "es el rojo del índice")'''), md('''
- `clave in diccionario` pregunta si esa **clave** existe. `mover` lo usa para comprobar que el dedo que escribes es uno de los cuatro.
- `diccionario[clave] = valor` añade una pareja, o cambia el valor si la clave ya estaba.
- `colores["indice"][0]`: primero se busca la clave, que da una lista, y después se pide la posición 0 de esa lista. Los corchetes seguidos se leen de izquierda a derecha.

Si pides una clave que no existe, Python da un error `KeyError`. Lo verás en el apartado §errores.

En el taller aparece también `dict(color="white", lw=1.5)`. Es otra forma de escribir `{"color": "white", "lw": 1.5}`.

> **Para recordar:** una lista se consulta por posición; un diccionario, por nombre: `TOPES["pulgar"]`. `in` pregunta si la clave existe.
'''), *turno('''
Usando el diccionario, construye el nombre del motor del dedo que haya en la caja `dedo`: el de su articulación más `"_act"`. Es la primera mitad de la función `ordenar` del taller.
''', '''MOTORES = {"indice": "if_mcp", "corazon": "mf_mcp", "anular": "rf_mcp", "pulgar": "th_mcp"}
dedo = "anular"
nombre = ...
comprueba(nombre, "rf_mcp_act")''', ['''nombre = MOTORES[dedo] + "_act"'''],
    "Primero la consulta, con la caja `dedo` entre los corchetes y sin comillas. Después, pegar.",
    "`MOTORES[dedo]` usa lo que hay **dentro** de la caja. Con comillas, `MOTORES[\"dedo\"]`, buscaría la palabra «dedo», que no está, y daría `KeyError`."), md('''
## §preguntas. Preguntas: verdadero o falso

Una comparación es una pregunta, y Python la contesta con `True` (verdadero) o `False` (falso):

| Signo | Pregunta |
|---|---|
| `==` | ¿son iguales? Con **dos** iguales: uno solo guarda |
| `!=` | ¿son distintos? |
| `<`, `>` | ¿menor que?, ¿mayor que? |
| `<=`, `>=` | ¿menor o igual?, ¿mayor o igual? |
| `in`, `not in` | ¿está, o no está, dentro de una lista, un texto o un diccionario? |
| `is None`, `is not None` | ¿no hay dato?, ¿hay dato? |
'''), code('''angulo = 95
print(angulo > 90)
print(angulo == 95)
print(angulo != 95)
print("pulgar" in ["indice", "pulgar"])
print("meñique" not in ["indice", "pulgar"])
punto = None
print(punto is None, punto is not None)'''), md('''
La respuesta es un dato como otro cualquiera: se puede guardar en una caja con un buen nombre, y el código se lee casi como una frase.
'''), code('''diferencia = 0.9
ha_llegado = diferencia < 2
print("¿Ha llegado el dedo?", ha_llegado)'''), md('''
### Juntar preguntas: `and`, `or` y `not`

- `a and b` («y»): verdadero solo si **las dos** lo son.
- `a or b` («o»): verdadero si **al menos una** lo es.
- `not a` («no»): le da la vuelta.

| `a` | `b` | `a and b` | `a or b` |
|---|---|---|---|
| `True` | `True` | `True` | `True` |
| `True` | `False` | `False` | `True` |
| `False` | `True` | `False` | `True` |
| `False` | `False` | `False` | `False` |

`mover` usa `or` para rechazar ángulos fuera de rango: `angulo < 0 or angulo > TOPES[dedo]`. Basta con que pase una de las dos cosas para que el ángulo no valga.
'''), code('''angulo = 120
tope = 90
print(angulo < 0 or angulo > tope)
angulo = 45
print(angulo < 0 or angulo > tope)
print(angulo >= 0 and angulo <= tope)
print(not angulo > tope)'''), md('''
Las líneas 5 y 6 hacen preguntas contrarias. «No vale» es *por debajo de 0* **o** *por encima del tope*; «vale» es *0 o más* **y** *tope o menos*. Al dar la vuelta a una pregunta, el `or` se convierte en `and`.

### Python solo mira lo que necesita

Esta celda parece peligrosa: `punto` es `None`, y a `None` no se le puede pedir la posición 0. ¿Fallará?
'''), code('''punto = None
print(punto is not None and punto[0] > 300)'''), md('''
No falla. Python lee de izquierda a derecha y se para en cuanto sabe la respuesta. La primera pregunta ya es falsa, y con un `and` eso basta: la segunda **ni se mira**. Por eso el orden importa. Primero, «¿hay punto?»; después, «¿dónde está?». Verás este truco en el hito del tema 0.3.

> **Para recordar:** `=` guarda y `==` pregunta. `and` exige las dos; `or`, al menos una. Pregunta primero si hay dato y después cómo es.
'''), *turno('''
Guarda en `vale` la respuesta a: «¿está el ángulo entre 0 y el tope, los dos incluidos?».
''', '''angulo = 75
tope = 75
vale = ...
comprueba(vale, True)''', ['''vale = angulo >= 0 and angulo <= tope'''],
    "Son dos preguntas unidas con `and`. Los extremos entran: usa `>=` y `<=`.",
    "Aquí el ángulo está justo en el tope: con `<` en lugar de `<=` saldría `False`. Los casos límite son los que más fallos esconden. Python permite también escribirlo como en matemáticas: `0 <= angulo <= tope`."), md('''
## §decidir. Decidir: `if`, `elif` y `else`

`if` («si») hace algo **solo si** la pregunta es verdadera. `else` («si no») recoge el caso contrario.

```text
            ¿angulo > tope?
             │           │
            sí           no
             ▼           ▼
        lo de debajo   lo de debajo
           del if        del else
             │           │
             └─────┬─────┘
                   ▼
        la línea siguiente, en los dos casos
```
'''), lento('''angulo = 120
tope = 90

if angulo > tope:
    print("Me paso: lo dejo en el tope")
    angulo = tope
else:
    print("El ángulo vale")
print("Orden final:", angulo)'''), md('''
Mira la columna «Qué pasa»: la respuesta es sí, así que entra en las dos líneas del `if` y se salta las del `else`. La última línea se ejecuta siempre. Cambia el 120 por un 45 y vuelve a ejecutarla: el camino será el otro.

### El sangrado: la regla más importante de Python

Fíjate en los dos detalles de la celda:

1. Las líneas del `if` y del `else` terminan con **dos puntos** `:`.
2. Lo que depende de ellas va **sangrado**: metido cuatro espacios a la derecha.

En Python, el sangrado no es decoración: **dice qué líneas están dentro de qué**. La primera línea que vuelve a la izquierda ya está fuera. La tecla Tabulador mete los cuatro espacios.

### Varias posibilidades: `elif`

`elif` («si no, y si…») encadena más preguntas. Python las prueba en orden y se queda con **la primera** que sea verdadera; las demás ni las mira.
'''), code('''dedo = "anular"
if dedo == "indice":
    print("regla del rojo")
elif dedo == "corazon":
    print("regla del verde")
elif dedo == "anular":
    print("regla del magenta")
else:
    print("regla del amarillo")'''), md('''
Es la estructura de `es_del_color`, en el taller, que tiene una regla distinta para cada dedo.

### Preguntas sin comparación

A veces verás un `if` con una caja sola, sin signo: `if punto:`. Python decide si la caja «cuenta como verdadera»:

| Cuenta como falso | Cuenta como verdadero |
|---|---|
| `None`, `0`, `""` (texto vacío), `[]` (lista vacía) | Todo lo demás, por ejemplo `[336, 284]` |

Por eso `marcar` puede escribir `if punto:`. Si `buscar_yema` ha devuelto un punto, se dibuja la cruz; si ha devuelto `None` porque no ve la yema, no se dibuja nada.
'''), code('''punto = None
if punto:
    print("Dibujo la cruz en", punto)
else:
    print("No hay nada que dibujar")'''), md('''
Cambia `None` por `[336, 284]` y vuelve a ejecutarla.

### Un `if` en una sola línea

Cuando solo se trata de elegir entre dos valores, hay una forma corta. Se lee casi como una frase: «*esto* si se cumple; si no, *lo otro*»:
'''), code('''diferencia = 0.9
estado = "ha llegado" if diferencia < 2 else "se ha quedado lejos"
print("El dedo", estado)'''), md('''
C0.1 y C0.2 la usan para escribir mensajes. Hace lo mismo que un `if` y un `else` de cuatro líneas.

### Recortar un número con `min` y `max`

Otra forma de no pasarse, sin `if`. Sale en el tema 0.2, y es un buen ejemplo de leer de dentro hacia fuera:

```text
 min(max(angulo, 0), 90)

 con -20:   max(-20, 0) → 0       min(0, 90)   → 0      sube hasta el mínimo
 con  45:   max(45, 0)  → 45      min(45, 90)  → 45     se queda igual
 con 120:   max(120, 0) → 120     min(120, 90) → 90     baja hasta el máximo
```
'''), code('''print(min(max(-20, 0), 90), min(max(45, 0), 90), min(max(120, 0), 90))'''), md('''
> **Para recordar:** `if pregunta:` y lo de dentro, sangrado cuatro espacios. Con `elif`, solo se hace el primero que se cumple. `a if pregunta else b` elige entre dos valores.
'''), *turno('''
Escribe un `if` que, cuando `angulo` sea menor que 0, lo deje en 0. Son dos líneas y no hace falta `else`.
''', '''angulo = -12
...
comprueba(angulo, 0)''', ['''if angulo < 0:
    angulo = 0'''],
    "Dos puntos al final del `if`, y la segunda línea sangrada.",
    "Pruébalo también con `angulo = 30`: no debe cambiar, y el corrector te dirá que sale 30. Es lo correcto en ese caso."), *turno('''
Con un `if` en una sola línea, guarda en `mensaje` el texto `"la veo"` si hay punto y `"no la veo"` si `punto` es `None`.
''', '''punto = [310, 115]
mensaje = ...
comprueba(mensaje, "la veo")''', ['''mensaje = "la veo" if punto is not None else "no la veo"'''],
    "La forma es `valor_si_sí if pregunta else valor_si_no`.",
    "También vale `\"la veo\" if punto else \"no la veo\"`. Cambia el punto por `None` para probar el otro camino.")]
