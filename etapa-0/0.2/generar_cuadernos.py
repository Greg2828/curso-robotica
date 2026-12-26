"""Genera los cuadernos P0.2 y C0.2. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-0/0.2/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-0/0.2/generar_cuadernos.py --entregar P0.2      solo uno
    python etapa-0/0.2/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "herramientas"))
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, con_huecos, md, recuerda, terminar, turno  # noqa: E402

P_EXTRA = '''
# --- H. Las órdenes que vas a usar ---
NOMBRES_BONITOS = {"indice": "índice", "corazon": "corazón", "anular": "anular", "pulgar": "pulgar"}
azar = np.random.default_rng(0)

def mover(dedo, angulo):
    dedo = dedo.lower().strip().replace("í", "i").replace("ó", "o")
    if dedo not in MOTORES:
        print("No conozco ese dedo. Escribe indice, corazon, anular o pulgar.")
        return
    if angulo < 0 or angulo > TOPES[dedo]:
        print("Ese dedo admite de 0 a", TOPES[dedo], "grados. La mano no se ha movido.")
        return
    mujoco.mj_resetData(modelo, datos)
    fotos = dejar_pasar(0.4)
    ordenar(dedo, angulo)
    fotos = fotos + dejar_pasar(2)
    mediapy.show_video(fotos, fps=25)
    print("Orden que has escrito:    ", con_coma(angulo), "grados")
    print("Ángulo que mide el sensor:", con_coma(angulo_real(dedo)), "grados")
    punto = buscar_yema(fotos[-1], dedo)
    if punto:
        print("La cámara ve la yema en:   columna", punto[0], "y fila", punto[1])
    else:
        print("La cámara no ve la yema: algo la tapa")

def mostrar_motores():
    print("posición | motor            | admite, en grados")
    for i in range(16):
        print(f"{i:8d} | {NOMBRES[i]:16s} | de {con_coma(MINIMOS[i]):>6} a {con_coma(MAXIMOS[i]):>6}")

def poner(postura):
    problema = revisar(postura)
    if problema:
        print(problema)
        print("La mano no se ha movido.")
        return
    mujoco.mj_resetData(modelo, datos)
    fotos = dejar_pasar(0.4)
    mandar(postura)
    fotos = fotos + dejar_pasar(2)
    mediapy.show_video(fotos, fps=25)
    peor, donde = peor_diferencia(postura)
    print("Mayor diferencia entre orden y sensor:", con_coma(peor), "grados, en", NOMBRES[donde])

def comparar(postura):
    problema = revisar(postura)
    if problema:
        print(problema)
        return
    mujoco.mj_resetData(modelo, datos)
    mandar(postura)
    mujoco.mj_step(modelo, datos, nstep=1000)
    medido = sensores()
    print("posición | motor            |  orden | sensor | diferencia")
    for i in range(16):
        print(f"{i:8d} | {NOMBRES[i]:16s} | {con_coma(postura[i]):>6} | {con_coma(medido[i]):>6} | {con_coma(medido[i] - postura[i]):>6}")

def ver_posturas(posturas, nombres):
    fotos = []
    for postura in posturas:
        problema = revisar(postura)
        if problema:
            print(problema)
            return
        fotos.append(marcar(foto_de(postura), ["indice", "corazon", "anular", "pulgar"]))
    mediapy.show_images(fotos, titles=nombres, columns=3, width=300)

def encadenar(posturas, nombres):
    for postura in posturas:
        problema = revisar(postura)
        if problema:
            print(problema)
            print("La mano no se ha movido.")
            return
    mujoco.mj_resetData(modelo, datos)
    fotos = dejar_pasar(0.4)
    for i in range(len(posturas)):
        mandar(posturas[i])
        fotos = fotos + dejar_pasar(1.2)
        peor, donde = peor_diferencia(posturas[i])
        print(f"{nombres[i]:>14}: mayor diferencia {con_coma(peor)} grados, en {NOMBRES[donde]}")
    mediapy.show_video(fotos, fps=25)

def demostracion():
    encadenar([[90, 0, 80, 50,   90, 0, 80, 50,   90, 0, 80, 50,   10, 80, 40, 40],
               [0, 0, 0, 0,      90, 0, 80, 50,   90, 0, 80, 50,   10, 80, 40, 40],
               [0, -15, 0, 0,    0, 15, 0, 0,     90, 0, 80, 50,   10, 80, 40, 40],
               [0, -25, 0, 0,    0, 0, 0, 0,      0, 25, 0, 0,     0, 0, 0, 0]],
              ["puño", "señalar", "victoria", "abanico"])

# --- I. Lo que ve la mano ---
def foto_de(postura):
    mujoco.mj_resetData(modelo, datos)
    mandar(postura)
    mujoco.mj_step(modelo, datos, nstep=1000)
    return foto()

def que_ve(postura):
    imagen = foto_de(postura)
    mediapy.show_image(marcar(imagen, ["indice", "corazon", "anular", "pulgar"]), width=360)
    for dedo in YEMAS:
        punto = buscar_yema(imagen, dedo)
        cuantos = int(es_del_color(imagen, dedo).sum())
        if punto:
            print(f"{NOMBRES_BONITOS[dedo]:>8}: la ve en la columna {punto[0]}, fila {punto[1]} ({cuantos} píxeles de su color)")
        else:
            print(f"{NOMBRES_BONITOS[dedo]:>8}: no la ve ({cuantos} píxeles de su color)")

def memorizar(posturas):
    fotos = []
    for postura in posturas:
        fotos.append(foto_de(postura))
    return fotos

def diferencia_de_fotos(una, otra):
    return float(np.abs(una.astype(int) - otra.astype(int)).mean())

def reconocer(imagen, memoria, nombres):
    mejor = 0
    for i in range(len(memoria)):
        if diferencia_de_fotos(imagen, memoria[i]) < diferencia_de_fotos(imagen, memoria[mejor]):
            mejor = i
    return nombres[mejor]

def mostrar_parecidos(imagen, memoria, nombres):
    mediapy.show_images([imagen] + memoria, titles=["la foto nueva"] + nombres, columns=4, width=220)
    for i in range(len(memoria)):
        print(f"{nombres[i]:>10}: diferencia {con_coma(diferencia_de_fotos(imagen, memoria[i]), 2)}")
    print("La mano cree que es:", reconocer(imagen, memoria, nombres))

def parecida(postura, grados):
    nueva = []
    for i in range(16):
        cambio = float(azar.uniform(-grados, grados))
        nueva.append(round(min(max(postura[i] + cambio, MINIMOS[i]), MAXIMOS[i]), 1))
    return nueva

print("Taller listo. La mano tiene", modelo.nu, "motores, una pegatina de color en cada yema y su cámara.")
'''


# ============================================================ P0.2
P = [md('''
# P0.2 · Posturas con nombre, y la mano que se reconoce

**Etapa 0, el taller. Cuaderno de práctica.** Viene de P0.1, donde moviste un dedo escribiendo un ángulo y miraste la mano con su cámara.

## Qué vas a hacer hoy

En P0.1 mandabas **un** número a **un** motor. La mano tiene 16 motores, y una postura de verdad, como cerrar el puño o hacer el signo de la victoria, necesita darles orden a todos a la vez.

Al terminar este cuaderno:

1. Habrás guardado tres posturas con el nombre que tú elijas, y la mano las adoptará cuando se lo pidas.
2. Habrás visto que **una foto también es una lista de números**, igual que una postura.
3. La mano **reconocerá en qué postura está con solo mirarse**, comparando lo que ve con fotos que recuerda. Es su primer paso para conocerse a sí misma.

Para eso usarás las dos primeras herramientas de cualquier programador. La primera ya la conoces de Py0.1; aquí la verás mover la mano:

| Herramienta | Qué es | Para qué la usamos hoy |
|---|---|---|
| **Variable** | Un dato guardado con un nombre | Guardar un ángulo, un dedo o una postura entera |
| **Lista** | Muchos datos en fila bajo un solo nombre | Una postura son 16 números en fila; una foto, miles |

Hay cuatro «✏ Tu turno»: ejercicios cortos con corrector, una pista y la solución escondidas. Donde veas **tres puntos** `...`, van tus palabras. Inténtalo de verdad antes de abrir la solución: ese rato de buscar es cuando más se aprende.

Calcula alrededor de dos horas, mejor en dos ratos. Un buen sitio para partirlo es el final del apartado 5. Para seguir otro día, ejecuta las celdas desde el principio: en VS Code, clic en la celda donde te quedaste y «Ejecutar celdas anteriores» (*Execute Above Cells*).

## Antes de empezar

Funciona igual que P0.1: pulsa ▶ en cada celda, de arriba abajo y sin saltarte ninguna. En Jupyter también vale *Mayúsculas + Intro*.

Los vídeos y cifras que ya aparecen son de una ejecución de prueba. Al pulsar ▶ se sustituyen por los tuyos.

Algunas celdas **fallan a propósito**, para que veas qué aspecto tiene un error y qué te está diciendo. Están avisadas con ⚠️. Un error en rojo no rompe nada: el ordenador solo dice que no ha entendido.
'''), recuerda([
    ("En Py0.1 guardaste datos en cajas. ¿Qué hace exactamente `angulo = angulo + 10`?", "Calcula primero la derecha, lo que hay en la caja más 10, y guarda el resultado en la misma caja. Lo de antes se pierde."),
    ("¿Qué ve la cámara: grados o colores en sitios?", "Colores en sitios. La yema del índice es una mancha roja en una columna y una fila."),
    ("La mano practicó con órdenes de 15 a 60 grados. ¿Por qué falló al pedirle la fila 75?", "Porque nunca se había acercado a ella. Lo aprendido solo es de fiar cerca de lo practicado."),
]), md('''
## 1. Preparar el taller

Como en P0.1: trae el simulador y la mano, pega las pegatinas de color en las yemas y coloca la cámara en el mismo sitio de siempre. Además trae órdenes nuevas para mover los 16 motores a la vez y para que la mano compare fotos. Están explicadas en el apartado 12.

Ha terminado cuando leas «Taller listo».
'''), code(TALLER + DIECISEIS + CORRECTOR + P_EXTRA, True), md('''
## 2. Ver el resultado

Pulsa ▶. La mano pasa por cuatro posturas seguidas: puño, señalar, victoria y abanico. Debajo aparece, para cada una, cuánto se ha alejado el motor que peor lo ha hecho.
'''), code('demostracion()'), md('''
**Qué acabas de ver.** Cada una de esas cuatro posturas es una fila de 16 números, una orden para cada motor. Al final de este cuaderno escribirás las tuyas.

Las cifras de debajo confirman lo que viste en P0.1: ningún motor clava su orden, pero se quedan muy cerca, a grado y medio como mucho. Ya sabes por qué: cada motor tira como una goma elástica, y el peso del dedo le gana ese último tramo.
'''), md('''
## 3. Variables: cajas con etiqueta

Imagina una caja de zapatos con una etiqueta pegada que dice `angulo`. Dentro metes un papel con el número 60. A partir de ahí, cuando alguien diga «coge lo que hay en la caja `angulo`», sacará un 60.

```text
     ┌──────────┐
     │    60    │   ← lo que hay dentro: el dato
     └──────────┘
        angulo      ← la etiqueta: el nombre
```

Eso es una **variable**: un nombre que el ordenador asocia a un dato. Se crea así:
'''), code('angulo = 60'), md('''
No ha salido nada, y es lo correcto: has guardado, no has pedido que se vea nada.

El signo `=` **no** significa «es igual a» como en el colegio. En Python significa **«guarda lo de la derecha en la caja de la izquierda»**. Se lee de derecha a izquierda: coge el 60 y mételo en `angulo`.

Para ver qué hay dentro de una caja se usa `print`, que ya apareció en P0.1:
'''), code('print(angulo)'), md('''
Y ahora lo útil: en cualquier sitio donde antes escribías un número, puedes escribir el nombre de la caja. La orden `mover` de P0.1 sigue disponible:
'''), code('mover("indice", angulo)'), md('''
El ordenador ha cambiado `angulo` por lo que había dentro, el 60, y ha hecho lo mismo que `mover("indice", 60)`. Fíjate en que `mover` también te dice dónde ve la cámara la yema, como en P0.1.

### Cambiar lo que hay en la caja

Una caja se puede vaciar y volver a llenar. La línea de abajo tiene algo que en matemáticas sería un disparate: `angulo = angulo - 20`. Como `=` significa «guarda», se lee así: «coge lo que hay en `angulo` (60), réstale 20 y guarda el resultado (40) otra vez en `angulo`». El 60 se pierde y queda un 40.
'''), code('''angulo = angulo - 20
print(angulo)
mover("indice", angulo)'''), md('''
Pulsa ▶ en esa celda una segunda vez. Ahora la caja tiene 40, así que se le restan otros 20 y el dedo va a 20 grados. Una tercera vez, a 0. Una cuarta, a -20, y `mover` te dirá que ese ángulo no lo acepta.

Aquí hay una idea muy importante sobre los cuadernos: **las cajas viven en la memoria del ordenador, no en la página**. Lo que hay en `angulo` depende de qué celdas has ejecutado y cuántas veces, no de lo que se lee de arriba abajo. Es como una pizarra que se borra y se reescribe: la página es la receta, la memoria es la cocina. Si te lías, vuelve a ejecutar la celda de `angulo = 60` y todo vuelve a empezar desde ahí.

### Tres clases de datos

Hasta ahora hemos guardado números enteros, pero una caja puede guardar otras cosas.
'''), code('''dedo = "corazon"
angulo = 45.5
mover(dedo, angulo)'''), md('''
| Dato | Cómo se escribe | Ejemplo |
|---|---|---|
| Número entero | Tal cual | `60`, `-15` |
| Número con decimales | Con **punto**, nunca con coma | `45.5` |
| Texto | Entre comillas | `"corazon"` |

Python está hecho en inglés, y en inglés los decimales se escriben con punto. Este curso escribe con coma los números de las explicaciones y de los resultados, como se hace en España (por eso el resultado dice 45,5), pero **dentro del código siempre van con punto**.

Las comillas sirven para separar un texto de un nombre de caja: `"corazon"` es la palabra corazón, mientras que `dedo`, sin comillas, es la caja que la guarda.

### ⚠️ Dos errores a propósito

¿Qué pasa si se te escapa la coma española dentro del código?
'''), code('mover("indice", 45,5)', falla=True), md('''
**Cómo leer un error.** El mensaje rojo puede parecer largo y asustar, pero tiene truco: **empieza por la última línea**, que es la que explica el problema. Aquí dice `TypeError: mover() takes 2 positional arguments but 3 were given`. Traducido: «`mover` necesita 2 datos y le has dado 3».

Para Python, la coma separa datos. Así que ha leído tres: `"indice"`, `45` y `5`. No hay manera de que adivine que querías decir cuarenta y cinco y medio. Este error es tan frecuente entre hispanohablantes que conviene reconocerlo a la primera.

El segundo error típico es pedir una caja que no existe:
'''), code('print(angulo_del_menique)', falla=True), md('''
`NameError: name 'angulo_del_menique' is not defined`: «no hay ninguna caja con ese nombre». Suele pasar por una de estas tres razones: el nombre está mal escrito, la celda que creaba la caja no se ha ejecutado, o la caja nunca ha existido (esta mano, por cierto, no tiene meñique).

### Cómo poner nombres

- Sin espacios. Para juntar palabras se usa el guion bajo: `angulo_del_indice`.
- Sin empezar por un número: `postura2` vale, `2postura` no.
- Mayúsculas y minúsculas son distintas: `Angulo` y `angulo` son dos cajas diferentes.
- Python admite tildes y eñes, pero en este curso escribimos sin ellas los nombres de las cajas y los textos que entiende `mover`, como `"indice"` o `"corazon"`. Así funcionan en cualquier teclado y en cualquier programa.
- Que el nombre diga qué guarda. `angulo_indice` se entiende dentro de un mes; `x` no.

> **Para recordar:** una variable es una caja con etiqueta. `=` guarda. Los decimales van con punto. El texto va entre comillas.
'''), *turno('''
La caja `giro` tiene 35. Súmale 20 **usando la propia caja**, sin escribir tú el resultado.
''', '''giro = 35
giro = ...
comprueba(giro, 55)''', ['''giro = giro + 20'''],
    "Es como `angulo = angulo - 20`, pero sumando.",
    "Si has escrito `giro = 55` también sale bien, pero dejaría de valer en cuanto el 35 cambiara. Para ver el resultado en la mano, escribe debajo `mover(\"anular\", giro)`."), md('''
## 4. Listas: muchos datos en fila

Una variable guarda un dato. Para una postura hacen falta 16. Se podrían crear 16 cajas sueltas, pero sería muy incómodo. Para eso existen las **listas**: un estante con huecos numerados, todo bajo un solo nombre.

```text
            dedos
   ┌──────────┬──────────┬──────────┬──────────┐
   │ "indice" │"corazon" │ "anular" │ "pulgar" │
   └──────────┴──────────┴──────────┴──────────┘
     hueco 0    hueco 1    hueco 2    hueco 3
```

Una lista se escribe entre **corchetes** `[ ]`, con los datos separados por comas:
'''), code('''dedos = ["indice", "corazon", "anular", "pulgar"]
print(dedos)'''), md('''
`len`, del inglés *length* (longitud), cuenta cuántos datos tiene:
'''), code('print(len(dedos))'), md('''
### Cada hueco tiene un número, y se empieza por el 0

Para sacar un dato concreto se pone el nombre de la lista y, entre corchetes, su **posición**. Aquí está la primera sorpresa: **la primera posición es la 0, no la 1**.
'''), code('''print(dedos[0])
print(dedos[1])
print(dedos[3])'''), md('''
Parece un capricho, pero tiene lógica. La posición dice **cuántos huecos hay que saltar desde el principio**. Para llegar al primero no hay que saltar ninguno: 0. Ocurre lo mismo con las plantas de un edificio en España: la planta baja es la 0 y la primera está un piso por encima. Y es lo mismo que pasaba con las filas y columnas de la foto en P0.1, que también empiezan en 0.

La consecuencia es que, en una lista de 4 datos, el último está en la posición 3. Pedir la 4 es salirse del estante:
'''), code('print(dedos[4])', falla=True), md('''
`IndexError: list index out of range`: «esa posición no existe en la lista». Es el error más común al trabajar con listas, y casi siempre viene de olvidar que se empieza a contar por 0.

Un truco útil: las posiciones **negativas** cuentan desde el final. `-1` es el último, `-2` el penúltimo.
'''), code('print(dedos[-1])'), md('''
Un dato sacado de una lista se usa como cualquier otro. Aquí la lista dice qué dedo mover:
'''), code('mover(dedos[1], 50)'), md('''
> **Para recordar:** una lista va entre corchetes. `len` cuenta sus datos. La primera posición es la 0, y la última, la longitud menos uno.
'''), *turno('''
Esta lista guarda las filas donde la cámara vio la yema en P0.1, con el dedo a 0, 30, 60 y 90 grados. Saca de ella la fila que corresponde a **60 grados**.
''', '''filas = [284, 205, 115, 61]
fila_con_60 = ...
comprueba(fila_con_60, 115)''', ['''fila_con_60 = filas[2]'''],
    "Cuenta los huecos empezando por 0: el de 0 grados, el de 30, el de 60…",
    "Es el tercer dato, así que está en la posición 2. Si te ha salido 61, has contado desde 1."), md('''
## 5. Los 16 motores

Ya puedes leer la lista más importante del curso. Cada dedo tiene cuatro motores, y MuJoCo los cuenta siempre en el mismo orden: primero los cuatro del índice, después los del corazón, los del anular y, al final, los del pulgar.
'''), code('mostrar_motores()'), md('''
Qué hace cada motor en los tres dedos largos:

| Motor | Qué mueve | A 0 grados | Con números positivos |
|---|---|---|---|
| nudillo | La unión del dedo con la palma | Dedo estirado | El dedo entero sube hacia el techo |
| lado | El dedo entero, hacia un costado | Dedo recto | Se aparta del pulgar. En negativo, se acerca a él |
| medio | La segunda falange (cada uno de los huesecillos del dedo) | Recta | Se dobla |
| punta | La tercera falange, la de la yema | Recta | Se dobla |

```text
     palma ══╗
             ●──────●──────●─────▶ yema (con pegatina)
          nudillo  medio  punta
          (y lado)
```

El pulgar es distinto y se mueve de otra forma: su **base** lo levanta por encima de la palma, el **giro** lo lleva de un lado a otro, y su **nudillo** y su **punta** lo doblan.

La última columna de la tabla anterior dice cuánto admite cada motor. Algunos aceptan **números negativos**: el nudillo del índice puede ir hasta -18 grados, es decir, 18 grados en sentido contrario al de doblarse. El cuaderno C0.2 explica a fondo qué es un número negativo y por qué aquí sirve tan bien.

### Una postura es una lista de 16 números

Por fin, la primera postura: la mano abierta. Todos los motores a 0. La lista se puede partir en varias líneas mientras esté dentro de los corchetes, y así se lee mucho mejor: una línea por dedo.
'''), code('''abierta = [0, 0, 0, 0,     # índice:  nudillo, lado, medio, punta
           0, 0, 0, 0,     # corazón
           0, 0, 0, 0,     # anular
           0, 0, 0, 0]     # pulgar:  base, giro, nudillo, punta
print(len(abierta))'''), md('''
Lo que va detrás de `#` es una nota para personas. Python la ignora, así que puedes escribir ahí lo que te ayude a orientarte.

`poner` es la orden nueva de este cuaderno. Recibe una postura, comprueba que tiene 16 números y que todos caben en su motor, y la manda a la mano.
'''), code('poner(abierta)'), md('''
La mano ya estaba casi así, así que apenas se mueve. Lo único que cambia es que los dedos ceden un poco: estirados en horizontal, pesan más contra su motor. Ahora una de verdad, el puño:
'''), code('''puno = [90, 0, 80, 50,     # índice
        90, 0, 80, 50,     # corazón
        90, 0, 80, 50,     # anular
        10, 80, 40, 40]    # pulgar
poner(puno)'''), md('''
Para ver motor por motor qué se pidió y qué marca cada sensor, usa `comparar`. No hace vídeo, así que es instantánea:
'''), code('comparar(puno)'), md('''
La columna **diferencia** es sensor menos orden. Aquí, con órdenes positivas, un número negativo significa que el motor se ha quedado corto, y uno positivo, que se ha pasado. Todo está a menos de un grado.

¿Y si mandas una postura mal escrita? `poner` la revisa antes de mover nada. Esta tiene un número de menos:
'''), code('''incompleta = [90, 0, 80, 50,   90, 0, 80, 50,   90, 0, 80, 50,   10, 80, 40]
poner(incompleta)'''), md('''
## 6. Cambiar un hueco de la lista

Un hueco de una lista se cambia igual que una caja suelta, con `=`. Fíjate en la línea con `copy`, porque esconde una trampa que se explica justo después.
'''), code('''senalar = puno.copy()
senalar[0] = 0       # nudillo del índice: estirado
senalar[2] = 0       # medio del índice
senalar[3] = 0       # punta del índice
print(senalar)
poner(senalar)'''), md('''
`puno.copy()` hace una **copia** del puño. Sobre esa copia se estiran los tres motores que doblan el índice, en las posiciones 0, 2 y 3, y sale la mano señalando. El puño original no cambia:
'''), code('print(puno)'), md('''
### ⚠️ La trampa: dos nombres, una sola lista

¿Por qué no basta con escribir `senalar = puno`? Pruébalo con una lista de juguete:
'''), code('''original = [1, 2, 3]
otra = original
otra[0] = 99
print("otra:    ", otra)
print("original:", original)'''), md('''
¡Ha cambiado también `original`! La línea `otra = original` **no copia nada**: pega una segunda etiqueta en el mismo estante.

```text
   original ──┐
              ├──►  [99, 2, 3]     un solo estante, dos etiquetas
   otra ──────┘
```

Lo que se toque por un nombre se ve por el otro. Con cajas sueltas de números esto no pasa, pero con listas sí, y es fuente de errores que hacen perder horas a programadores con experiencia. La regla para este curso:

> Para crear una postura a partir de otra, usa siempre `.copy()`.

El punto de `puno.copy()` significa «la acción `copy` de la lista `puno`». Las listas traen sus propias acciones, y esta es la primera que usas.
'''), *turno('''
Haz que la mano señale con **dos** dedos. Parte de `senalar`, que ya tiene el índice estirado, y estira también el corazón: su nudillo, su medio y su punta tienen que quedar a 0. Necesitas tres líneas; escríbelas en lugar de los tres puntos.
''', '''dos_dedos = senalar.copy()
...
comprueba(dos_dedos, [0, 0, 0, 0,   0, 0, 0, 0,   90, 0, 80, 50,   10, 80, 40, 40])
poner(dos_dedos)''', ['''dos_dedos[4] = 0
dos_dedos[6] = 0
dos_dedos[7] = 0'''],
    "Busca en la tabla del apartado 5 las posiciones de «corazón nudillo», «corazón medio» y «corazón punta».",
    "Los cuatro motores del corazón ocupan las posiciones 4 a 7. El 5, «lado», ya estaba a 0."), md('''
## 7. Números negativos: hacia un lado o hacia el otro

El motor **lado** es el que mejor enseña para qué sirve el signo menos. Con 0, el dedo va recto. Con un número positivo se aparta del pulgar; con uno negativo, se acerca a él. El signo dice **hacia qué lado**, y el número, **cuánto**.

Esta postura abre los dedos en abanico: el índice se acerca al pulgar (-25) y el anular se aleja de él (+25).
'''), code('''abanico = [0, -25, 0, 0,     # índice hacia el pulgar
           0, 0, 0, 0,       # corazón recto
           0, 25, 0, 0,      # anular hacia el otro lado
           0, 0, 0, 0]
poner(abanico)'''), md('''
Con el nudillo pasa lo mismo, en otra dirección. Un número negativo dobla el dedo hacia atrás, hacia el suelo. Esta vez el peso del dedo ayuda al motor en lugar de frenarlo, y por eso el sensor se pasa un poco en lugar de quedarse corto.
'''), code('''hacia_atras = abierta.copy()
hacia_atras[0] = -15
comparar(hacia_atras)'''), md('''
Mira la primera fila: la orden es −15,0 y el sensor marca −16,3. La diferencia es negativa, −1,3, pero esta vez el dedo **se ha pasado**. El signo no dice «corto» ni «largo»: dice hacia qué lado del número pedido ha quedado, y aquí es más hacia el suelo.

Y el signo de la victoria: índice y corazón estirados y separados, uno hacia cada lado, y el anular y el pulgar recogidos.
'''), code('''victoria = [0, -15, 0, 0,    # índice estirado, hacia el pulgar
            0, 15, 0, 0,     # corazón estirado, hacia el otro lado
            90, 0, 80, 50,   # anular recogido
            10, 80, 40, 40]  # pulgar recogido
poner(victoria)'''), md('''
## 8. Una lista de posturas

Las listas pueden guardar cualquier cosa, también otras listas. `ver_posturas` recibe dos: una con las posturas y otra con sus nombres, en el mismo orden. Hace una foto de cada una y marca con una cruz cada yema que encuentra la cámara.
'''), code('''mis_fotos = [abierta, puno, senalar, abanico, hacia_atras, victoria]
sus_nombres = ["abierta", "puño", "señalar", "abanico", "hacia atrás", "victoria"]
ver_posturas(mis_fotos, sus_nombres)'''), md('''
Aquí se ve por qué una lista de 16 números «es» una postura. La foto no se guarda en ningún sitio: cada vez que quieras ver el puño, basta con mandar a la mano los 16 números de `puno`.

Mira también las cruces. En la mano abierta hay cuatro. En el puño, menos. Eso es lo que estudia el apartado siguiente.
'''), md('''
## 9. Lo que ve la mano

Como en todos los cuadernos de práctica, esta sección mira la mano a través de su cámara. Hoy, con lo que ya sabes de listas, vas a descubrir de qué está hecha una foto por dentro y cómo puede la mano usar las fotos para saber en qué postura está.

### 9.1. Una foto es una lista de listas de números

`foto_de` pone la mano en una postura, espera 2 segundos y le hace una foto. Guardemos la de la mano abierta en una caja y preguntemos su forma con `shape`:
'''), code('''foto_abierta = foto_de(abierta)
print(foto_abierta.shape)'''), md('''
`(360, 480, 3)` se lee así: la foto tiene **360 filas**, cada fila tiene **480 píxeles**, y cada píxel tiene **3 números**. Es una lista de 360 listas, cada una con 480 listas de 3 números. Una estantería de estanterías.

```text
   foto_abierta
   ├── fila 0:    [píxel 0] [píxel 1] [píxel 2] … [píxel 479]
   ├── fila 1:    [píxel 0] [píxel 1] …
   │   …
   └── fila 359:  …
                      │
                      └── cada píxel: [rojo, verde, azul]
```

En realidad no es una lista de Python, sino una **tabla de NumPy**, una prima de las listas pensada para guardar muchísimos números y hacer cuentas con ellos muy deprisa. La conocerás a fondo en el tema 0.5. Hoy basta con saber que se usa casi igual: con corchetes y posiciones que empiezan en 0.

### 9.2. Mirar un píxel

En P0.1 la cámara encontraba el centro de la yema roja en la columna 336 y la fila 284. Pidamos ese píxel a la tabla, y otro del suelo, en la esquina de arriba a la izquierda:
'''), code('''print(foto_abierta[284, 336])
print(foto_abierta[20, 20])'''), md('''
Cada píxel son **tres números**: cuánto rojo, cuánto verde y cuánto azul tiene, cada uno de 0 (nada) a 255 (todo). El de la yema tiene mucho rojo y casi nada de lo demás: rojo. El del suelo tiene un poco de los tres, con más azul: azul oscuro grisáceo. El cuaderno C0.2 explica por qué 255 y cómo tres números bastan para cualquier color.

### ⚠️ La trampa de las dos órdenes

Fíjate en el orden de los números entre corchetes: **primero la fila, después la columna**. Es el orden de la tabla: primero eliges la fila del estante y después el hueco dentro de esa fila.

Pero cuando la cámara dice dónde está una yema, como en P0.1, da primero la columna y después la fila, igual que en las gráficas se da primero la distancia horizontal y después la vertical. Son dos costumbres distintas que conviven en todos los programas de imagen del mundo, y confundirlas es un error clásico, también entre profesionales. Si alguna vez una yema aparece en un sitio absurdo, comprueba lo primero si has dado la vuelta a fila y columna.
'''), *turno('''
En P0.1, la cámara veía el centro de la yema del corazón en la **columna 390 y la fila 268**. ¿Qué dos números, y en qué orden, hay que poner entre los corchetes de `foto_abierta[ , ]` para pedir ese píxel?
''', '''primero = ...
segundo = ...
comprueba([primero, segundo], [268, 390])''', ['''primero = 268''', '''segundo = 390'''],
    "La cámara lo dice al revés de como lo quiere la tabla.",
    "Primero la fila. Escribe debajo `print(foto_abierta[primero, segundo])` y verás tres números con el del medio muy alto: verde, el color del corazón."), md('''

### 9.3. Cada postura se ve distinta, y algunas cosas se tapan

`que_ve` hace una foto de una postura, marca las yemas que encuentra y dice, de cada dedo, cuántos píxeles de su color hay en la foto.
'''), code('que_ve(abierta)'), md('''
Con la mano abierta se ven las cuatro yemas, cada una con entre 700 y 1500 píxeles de su color. El pulgar tiene menos porque está más lejos de la cámara y se ve más pequeño. Ahora el puño:
'''), code('que_ve(puno)'), md('''
En el puño, la cámara solo encuentra bien el pulgar. Del índice quedan unas pocas decenas de píxeles rojos que asoman entre los dedos, y el corazón y el anular han desaparecido de la foto: sus yemas están metidas hacia la palma, detrás de los propios dedos.

Esto se llama **oclusión**: una parte del cuerpo tapa a otra. Es uno de los problemas más importantes de la visión por ordenador, y lo vas a encontrar en todo el curso. Fíjate en lo que significa:

- **Que la cámara no vea una yema no quiere decir que la yema no esté.** El sensor del motor sigue diciendo exactamente dónde está el dedo.
- Los bebés tardan meses en entender esto: hasta cierta edad, un juguete tapado con una manta «deja de existir» para ellos.
- Una mano que aprenda solo de lo que ve tendrá que aprender también a **recordar e imaginar** lo que no ve. Por eso, en el curso, la vista se combina con los sensores y, más adelante, con el tacto.

### 9.4. La mano se reconoce viéndose

Ahora el experimento principal. Vamos a darle a la mano una **memoria de fotos**: una foto de cada una de tres posturas, con su nombre.
'''), code('''memoria = memorizar([puno, senalar, victoria])
nombres_de_la_memoria = ["puño", "señalar", "victoria"]'''), md('''
`memorizar` hace una foto de cada postura de la lista y devuelve otra lista, ahora de fotos. Una lista de tablas de números: ya ves que las listas guardan lo que haga falta.

Ahora le enseñamos una postura **que no ha visto nunca**: la victoria, pero con cada uno de sus 16 motores movido un poquito, hasta 5 grados arriba o abajo, sin que nosotros elijamos cuánto. Es como pedirle a una persona que haga el signo de la victoria: nunca lo hará exactamente igual dos veces.
'''), code('''prueba = parecida(victoria, 5)
print(prueba)'''), md('''
Se parece a `victoria`, pero ningún número es exactamente igual. Ahora la mano mira su foto y la compara con las tres de su memoria:
'''), code('mostrar_parecidos(foto_de(prueba), memoria, nombres_de_la_memoria)'), md('''
**Cómo compara.** Para cada foto de la memoria, la mano coge los 518 400 números de la foto nueva y los de la recordada, los resta uno a uno, quita el signo a cada resta y hace la media. Si dos fotos son idénticas, la diferencia es 0. Cuanto más distintas, más grande. La mano elige la de la memoria con la diferencia más pequeña.

Es la forma más sencilla posible de reconocer algo con la vista, y funciona: con la victoria cambiada, la diferencia con la victoria recordada es mucho menor que con las otras dos.

### 9.5. Lo que este reconocedor no sabe hacer

Funciona, pero conviene conocer sus límites desde ya. Enséñale una postura que **no está en su memoria**, la mano abierta:
'''), code('mostrar_parecidos(foto_abierta, memoria, nombres_de_la_memoria)'), md('''
Contesta con total seguridad una de las tres, aunque la mano abierta no se parezca de verdad a ninguna. **Siempre elige la menos distinta, y nunca dice «no lo sé».** Fíjate en las cifras: incluso la diferencia más pequeña, alrededor de 10, es más del doble que la de la victoria cuando acertó, alrededor de 4. Esa es la pista de que algo no encaja, pero el reconocedor no la usa.

Tiene más límites. Si movieras la cámara de sitio o cambiaras la luz, todas las fotos cambiarían y dejaría de acertar, porque compara píxel a píxel sin entender qué hay en ellos. Arreglar eso es justo lo que hará una red neuronal, a partir de la etapa 3: aprender qué importa de una foto y qué no.

> **Para recordar:** una foto es una tabla de números, y cada píxel, tres números de color. Una parte del cuerpo puede tapar otra. Comparar fotos permite a la mano reconocer su postura, pero solo entre las que recuerda, y sin saber decir «no lo sé».
'''), md('''
## 10. Cuando la orden es imposible

Intenta cerrar el puño más fuerte, doblando el medio y la punta hasta 90 y 70 grados:
'''), code('''puno_apretado = [90, 0, 90, 70,
                 90, 0, 90, 70,
                 90, 0, 90, 70,
                 10, 80, 40, 40]
comparar(puno_apretado)'''), md('''
Ahora los nudillos y las falanges medias se quedan entre 6 y 8 grados por debajo de lo pedido. En el puño normal, esos mismos motores no se alejaban ni medio grado. No es el peso: si quitas la gravedad del simulador, la diferencia apenas cambia. Es que **la yema choca con la palma**. Doblados tanto, los dedos se encuentran con la mano antes de llegar, y los motores se quedan empujando contra ella.

Esto enseña algo que vale para todo el curso:

- **La orden es un deseo; el sensor dice lo que ha ocurrido.** Ningún programa puede saltarse el cuerpo.
- `poner` solo comprueba que cada número cabe en su motor. No sabe si los dedos chocarán. Eso solo se descubre probando y midiendo.

Un bebé aprende a cerrar la mano igual: probando, notando dónde topa y recordándolo. Más adelante, la mano del curso aprenderá sola qué posturas son posibles a partir de lo que miden sus sensores y de lo que ve.
'''), md('''
## 11. Hito 0.2

**La mano adopta tres posturas guardadas con nombre, y se reconoce en ellas viéndose.** Las dos primeras están escritas, como ejemplo. **La tercera la inventas tú**: cambia los tres puntos por una lista de 16 números, y ponle nombre en `mis_nombres`. Si quieres, cambia también las otras dos.

Consejo: empieza por algo sencillo, copiando una postura que ya conozcas y cambiando un dedo. Pruébala antes con `poner`, y mira qué dice.

La celda comprueba seis cosas:

1. Que hay un nombre para cada postura.
2. Que cada postura tiene 16 números y cada uno cabe en su motor.
3. Que las tres son distintas entre sí.
4. Que, partiendo de la mano abierta, cada motor llega a menos de 3 grados de su orden.
5. Que también llega partiendo del puño, una postura desde la que no la habías mandado nunca. Así se comprueba que no ha salido bien por casualidad, por el sitio desde el que empezaba.
6. Que **la mano reconoce cada postura en al menos 9 de 10 fotos nuevas**, hechas con todos sus motores movidos hasta 5 grados. La mano solo recuerda una foto de cada postura; las diez de la prueba no las ha visto nunca.

Si una postura falla, la celda dice qué ha pasado. Lo más probable es un choque entre dedos, como en el apartado 10: prueba a doblar menos ese dedo o a separarlo de su vecino. Si falla el reconocimiento, seguramente dos de tus posturas se ven casi iguales desde la cámara: haz que se distingan más.
'''), con_huecos('''garra = [0, 0, 60, 60,      # índice
         0, 0, 60, 60,      # corazón
         0, 0, 60, 60,      # anular
         0, 0, 40, 40]      # pulgar
pulgar_fuera = [90, 0, 80, 50,
                90, 0, 80, 50,
                90, 0, 80, 50,
                0, 0, 0, 0]
mi_postura = ...

mis_posturas = [garra, pulgar_fuera, mi_postura]
mis_nombres = ["garra", "pulgar fuera", "la mía"]

ver_posturas(mis_posturas, mis_nombres)
encadenar(mis_posturas, mis_nombres)

print()
fallos = 0
if len(mis_nombres) != len(mis_posturas):
    print("Hay", len(mis_posturas), "posturas y", len(mis_nombres), "nombres: tiene que haber uno de cada")
    fallos = fallos + 1
if mis_posturas[0] == mis_posturas[1] or mis_posturas[0] == mis_posturas[2] or mis_posturas[1] == mis_posturas[2]:
    print("Hay dos posturas iguales: el hito pide tres distintas")
    fallos = fallos + 1
for i in range(len(mis_posturas)):
    postura = mis_posturas[i]
    if revisar(postura):
        print("Postura", i, ":", revisar(postura))
        fallos = fallos + 1
        continue
    desde_abierta, motor_1 = llegada(postura, abierta)
    desde_puno, motor_2 = llegada(postura, puno)
    print(f"{mis_nombres[i]:>14}: desde la mano abierta, {con_coma(desde_abierta)} grados como mucho | desde el puño, {con_coma(desde_puno)}")
    if desde_abierta >= MARGEN:
        print("                se queda lejos", NOMBRES[motor_1])
        fallos = fallos + 1
    if desde_puno >= MARGEN:
        print("                se queda lejos", NOMBRES[motor_2])
        fallos = fallos + 1

if fallos == 0:
    print()
    print("Reconocimiento: la mano recuerda una foto de cada postura y mira 10 fotos nuevas de cada una")
    memoria = memorizar(mis_posturas)
    for i in range(len(mis_posturas)):
        aciertos = 0
        for prueba in range(10):
            imagen = foto_de(parecida(mis_posturas[i], 5))
            if reconocer(imagen, memoria, mis_nombres) == mis_nombres[i]:
                aciertos = aciertos + 1
        print(f"{mis_nombres[i]:>14}: la reconoce en {aciertos} de 10 fotos")
        if aciertos < 9:
            fallos = fallos + 1

print()
if fallos == 0:
    print("HITO 0.2 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")''', ['''mi_postura = [0, -10, 0, 0,
              90, 0, 80, 50,
              0, 10, 0, 0,
              10, 80, 40, 40]''']), md('''
<details>
<summary>Una postura que funciona, por si te atascas</summary>

Los cuernos: índice y anular estirados, corazón y pulgar recogidos.

```python
mi_postura = [0, -10, 0, 0,
              90, 0, 80, 50,
              0, 10, 0, 0,
              10, 80, 40, 40]
```

</details>

Las líneas de la celda, en orden. Las palabras `for`, `if` y `continue` se enseñan en el tema 0.3; hoy basta con saber qué hace cada línea.

| Línea | Qué hace |
|---|---|
| `garra = [...]`, `pulgar_fuera = [...]` y `mi_postura = ...` | Crean tres posturas, cada una con su nombre de caja |
| `mis_posturas = [garra, pulgar_fuera, mi_postura]` | Una lista cuyos datos son, a su vez, listas |
| `mis_nombres = [...]` | Los nombres que saldrán en pantalla, en el mismo orden |
| `ver_posturas(...)` | Una foto de cada postura, con las yemas marcadas |
| `encadenar(...)` | Un vídeo que pasa de una postura a la siguiente sin volver a la mano abierta |
| `fallos = 0` | Cuenta los problemas encontrados |
| `if len(mis_nombres) != len(mis_posturas):` | Si no hay tantos nombres como posturas… `!=` significa «es distinto de» |
| `if mis_posturas[0] == mis_posturas[1] or ...` | Si alguna pareja de posturas es igual. `==` pregunta si dos cosas son iguales, y con listas compara los 16 números uno a uno |
| `for i in range(len(mis_posturas)):` | Repite lo de debajo con `i` valiendo 0, 1 y 2, una vez por postura |
| `postura = mis_posturas[i]` | Saca la postura de la posición `i` |
| `if revisar(postura):` | Si la revisión encuentra un problema, lo escribe, lo cuenta y, con `continue`, salta a la siguiente postura |
| `desde_abierta, motor_1 = llegada(postura, abierta)` | Pone la mano abierta, manda la postura, espera 2 segundos y devuelve **dos** datos: la mayor diferencia y en qué motor está. Cada uno va a su caja |
| `desde_puno, motor_2 = llegada(postura, puno)` | Lo mismo, partiendo del puño |
| `print(f"...")` | Escribe el resultado. La `f` delante de las comillas permite meter cajas dentro del texto, entre llaves `{ }` |
| `if desde_abierta >= MARGEN:` | Si se ha alejado 3 grados o más, escribe qué motor y lo cuenta. `>=` es «mayor o igual que» |
| `if fallos == 0:` (el primero) | El reconocimiento solo se prueba si las posturas están bien |
| `memoria = memorizar(mis_posturas)` | Una foto de cada una de tus posturas: lo único que la mano recuerda |
| `for prueba in range(10):` | Diez veces por postura |
| `imagen = foto_de(parecida(...))` | Una foto de la postura con sus 16 motores movidos hasta 5 grados |
| `if reconocer(...) == mis_nombres[i]:` | Si el nombre que elige la mano es el correcto, cuenta un acierto |
| `if aciertos < 9:` | Menos de 9 de 10 cuenta como fallo |
| `if fallos == 0:` y `else:` (el último) | Con cero fallos, hito superado; si no, avisa |
'''), md('''
## 12. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a F son los de P0.1 y están explicados en su apartado 10. Lo nuevo está en G, H e I, y `comprueba`, el corrector de los «Tu turno», que compara lo que sale con lo que tiene que salir.

**G. Los 16 motores**

| Línea | Qué hace |
|---|---|
| `TECNICOS = [...]` | Pregunta a MuJoCo el nombre técnico de cada motor (`if_mcp`, `if_rot`…) y le quita el final `_act`. Es una lista de 16 textos |
| `NOMBRES = [...]` | Los mismos 16 motores con nombre en castellano, en el mismo orden |
| `MINIMOS = [...]` y `MAXIMOS = [...]` | Lee en el modelo de la mano cuánto admite cada motor y lo pasa a grados, con un decimal |
| `MARGEN = 3` | La distancia, en grados, a partir de la cual el hito da una postura por no alcanzada |
| `def revisar(postura)` | Busca problemas antes de mover nada. Devuelve un texto que explica el primero que encuentra o, si todo está bien, un texto vacío `""` |
| `type(postura) != list` | Comprueba que lo que llega es una lista |
| `len(postura) != 16` | Comprueba que tiene 16 datos |
| `type(postura[i]) not in (int, float)` | Comprueba que cada dato es un número: entero (`int`) o con decimales (`float`) |
| `postura[i] < MINIMOS[i] or ...` | Comprueba que cada número cabe en su motor |
| `def mandar(postura)` | Pasa cada número de grados a radianes y lo deja como orden de su motor. `datos.ctrl` es la lista de las 16 órdenes que lee MuJoCo |
| `def sensores()` | Lee los 16 ángulos reales y los devuelve en una lista, en grados |
| `def peor_diferencia(postura)` | Calcula la diferencia de cada motor sin signo (`abs`), se queda con la mayor (`max`) y busca en qué posición está (`index`) |
| `def llegada(postura, desde)` | Pone la mano en `desde`, espera 2 segundos, manda `postura`, espera otros 2 y mide |

**H. Las órdenes que usas**

| Orden | Qué hace |
|---|---|
| `azar = np.random.default_rng(0)` | Un generador de números al azar. El 0 hace que dé siempre la misma serie, para que el cuaderno salga igual cada vez |
| `mover(dedo, angulo)` | La de P0.1, sin cambios |
| `mostrar_motores()` | Escribe la tabla de los 16 motores. Los `:8d` y `:16s` del texto solo alinean las columnas |
| `poner(postura)` | Revisa la postura y, si está bien, parte de la postura inicial, la manda, graba 2 segundos y dice cuál ha sido la mayor diferencia |
| `comparar(postura)` | Lo mismo, sin vídeo, y con la tabla completa de los 16 motores |
| `ver_posturas(posturas, nombres)` | Una foto por postura, en filas de tres, con una cruz en cada yema que encuentra |
| `encadenar(posturas, nombres)` | Un solo vídeo, 1,2 segundos por postura, sin volver a la posición inicial entre una y otra |
| `demostracion()` | El vídeo del apartado 2: `encadenar` con cuatro posturas escritas dentro |

**I. Lo que ve la mano**

| Orden | Qué hace |
|---|---|
| `foto_de(postura)` | Parte de la postura inicial, manda la postura, espera 2 segundos y devuelve la foto |
| `que_ve(postura)` | Enseña la foto con las yemas marcadas y, de cada dedo, dónde ve su yema y cuántos píxeles de su color encuentra |
| `memorizar(posturas)` | Devuelve una lista con una foto de cada postura |
| `diferencia_de_fotos(una, otra)` | Resta las dos fotos número a número, quita el signo y hace la media. `astype(int)` es necesario por una trampa de los números de las fotos que se explica en C0.2 |
| `reconocer(imagen, memoria, nombres)` | Recorre la memoria, se queda con la posición de la foto menos distinta y devuelve su nombre |
| `mostrar_parecidos(...)` | Enseña la foto nueva junto a las de la memoria, escribe las diferencias y lo que cree la mano |
| `parecida(postura, grados)` | Copia la postura moviendo cada motor un número al azar entre `-grados` y `grados`, sin salirse de lo que admite, y redondea a un decimal |
'''), md('''
## 13. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `NameError: name 'poner' is not defined` | El taller no está preparado. Ejecuta la celda 1 |
| `NameError` con el nombre de una postura | Falta ejecutar la celda que crea esa caja, o el nombre está mal escrito |
| `TypeError: ... takes 2 positional arguments but 3 were given` | Una coma de más. Casi siempre, un decimal escrito con coma: `45,5` en lugar de `45.5` |
| `IndexError: list index out of range` | Has pedido una posición que no existe. Recuerda que se empieza por 0 |
| `SyntaxError` | Falta un corchete, una coma entre dos números o una comilla. Compara con `abierta` |
| «La postura tiene 15 números…» | Falta un número. Escribe una línea por dedo y cuenta cuatro en cada una |
| Una postura cambia sola | Seguramente la creaste con `nueva = vieja` en lugar de `nueva = vieja.copy()`. Vuelve a escribir la vieja |
| El hito dice que un motor se queda lejos | Dos dedos, o un dedo y la palma, chocan. Dobla menos o separa más |
| El hito no reconoce una postura | Dos de tus posturas se ven casi iguales desde la cámara. Cambia más una de ellas |
| Un píxel sale en un sitio absurdo | Has dado la vuelta a fila y columna: la tabla quiere primero la fila |

## 14. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Variable | Un nombre que guarda un dato, como una caja con etiqueta |
| `=` | «Guarda lo de la derecha en la caja de la izquierda» |
| `==` | Pregunta si dos cosas son iguales |
| Texto | Un dato escrito entre comillas: `"indice"` |
| Lista | Muchos datos en fila bajo un solo nombre, entre corchetes: `[0, 90, -25]` |
| Posición | El número de un hueco de la lista. El primero es el 0 |
| `len` | Cuenta los datos de una lista |
| `.copy()` | Hace una copia independiente de una lista |
| Postura | En este curso, una lista de 16 números: el ángulo pedido a cada motor |
| `shape` | La forma de una tabla de números: cuántas filas, columnas y números por píxel |
| Oclusión | Cuando una cosa tapa a otra y la cámara deja de verla |
| Memoria de fotos | Las fotos que la mano guarda para compararse con ellas |

**Sigue en Py0.2**: a fondo con los textos, las listas y los diccionarios, en ratos cortos. Después, en C0.2, la ciencia de este tema: qué son de verdad los números que has escrito, los negativos y los decimales, en qué orden hace las cuentas el ordenador, por qué un número sin su unidad no significa nada, y cómo tres números hacen un color.
''')]

# ============================================================ C0.2
C_EXTRA = '''
# --- H. Lo que usa este cuaderno ---
def empezar(orden):
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_forward(modelo, datos)

def de_lado(angulos):
    fotos = []
    titulos = []
    for angulo in angulos:
        mujoco.mj_resetData(modelo, datos)
        datos.actuator("if_rot_act").ctrl[0] = np.radians(angulo)
        mujoco.mj_step(modelo, datos, nstep=1000)
        fotos.append(foto())
        medido = float(np.degrees(datos.joint("if_rot").qpos[0]))
        titulos.append("orden " + con_coma(angulo, 0) + " | sensor " + con_coma(medido))
    mediapy.show_images(fotos, titles=titulos, columns=3, width=300)

def foto_de_la_mano():
    mujoco.mj_resetData(modelo, datos)
    mujoco.mj_step(modelo, datos, nstep=1000)
    return foto()

def muestra_de_colores(colores, nombres):
    cuadros = []
    for color in colores:
        cuadro = np.zeros((60, 60, 3), dtype=np.uint8)
        cuadro[:, :] = color
        cuadros.append(cuadro)
    mediapy.show_images(cuadros, titles=nombres, columns=len(cuadros), width=90)

def olvidar_la_unidad():
    fotos = []
    titulos = []
    for convertir in [True, False]:
        mujoco.mj_resetData(modelo, datos)
        if convertir:
            datos.actuator("if_mcp_act").ctrl[0] = np.radians(60)
        else:
            datos.actuator("if_mcp_act").ctrl[0] = 60
        mujoco.mj_step(modelo, datos, nstep=1000)
        fotos.append(foto())
        titulos.append(("convertido" if convertir else "sin convertir") + ": " + con_coma(angulo_real("indice")) + " grados")
    mediapy.show_images(fotos, titles=titulos, columns=2, width=360)
    print("Orden guardada sin convertir:", datos.actuator("if_mcp_act").ctrl[0])
    print("Lo más que admite ese motor: ", con_coma(MAXIMOS[0]), "grados")

print("Taller listo.")
'''

C = [md('''
# C0.2 · Números y unidades

**Etapa 0, el taller. Cuaderno de ciencia.** Acompaña a P0.2, donde guardaste posturas como listas de 16 números.

En P0.2 escribiste números de varias clases sin pararte a pensarlo: `90`, `-25`, `45.5`, `0.002`. Detrás de cada uno hay una idea de matemáticas que conviene tener muy firme, porque todo el curso está hecho de números: ángulos, velocidades, tiempos, distancias y, más adelante, los miles de números que forman la red neuronal de la mano.

Este cuaderno repasa cinco ideas, desde cero:

1. **Los números negativos**: qué significa el signo menos y cómo se hacen las cuentas con él.
2. **Los decimales**: qué cuentan las cifras detrás de la coma y por qué el ordenador no siempre los guarda exactos.
3. **El orden de las operaciones**: qué se calcula primero cuando una cuenta tiene varias.
4. **Las unidades**: por qué un número solo no significa nada.
5. **Los números de una foto**: cómo tres números hacen un color, y la trampa que esconden.

Casi todas las celdas son cuentas que Python hace al momento. Cambia los números y vuelve a pulsar ▶ todas las veces que quieras: es la mejor manera de comprobar que lo has entendido. Hay cuatro «✏ Tu turno» con corrector.

Calcula alrededor de hora y media. Si lo partes en dos, el final del apartado 5 es buen sitio.
'''), recuerda([
    ("¿Cuántos números hacen falta para una postura de la mano, y qué es cada uno?", "16: el ángulo que se le pide a cada motor."),
    ("Al pedir un píxel a la foto, ¿qué va primero, la fila o la columna?", "La fila: `foto[fila, columna]`."),
    ("La mano reconocía su postura comparando fotos. ¿Qué era incapaz de decir?", "«No lo sé». Siempre elige la menos distinta, aunque no se parezca."),
]), md('''
## 1. Preparar el taller

El mismo de P0.2, con dos órdenes para este cuaderno. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + CORRECTOR + C_EXTRA, True), md('''
## 2. Python como calculadora

Antes de nada, los signos. Python hace cuentas como una calculadora, pero algunos signos no son los del colegio, porque tienen que estar en cualquier teclado:

| Operación | En el papel | En Python |
|---|---|---|
| Sumar | 7 + 2 | `7 + 2` |
| Restar | 7 − 2 | `7 - 2` |
| Multiplicar | 7 × 2 | `7 * 2` |
| Dividir | 7 : 2 | `7 / 2` |
'''), code('''print(7 + 2)
print(7 - 2)
print(7 * 2)
print(7 / 2)'''), md('''
Fíjate en el último: 7 entre 2 da 3,5, y Python lo escribe `3.5`, con punto. Al dividir, Python siempre da un número con decimales, aunque la división sea exacta. Prueba a cambiar el 7 por un 8: saldrá `4.0`, no `4`.
'''), md('''
## 3. Números negativos

### Contar y quitar

Los primeros números que aprende cualquiera son los de contar: 1, 2, 3… Les añadimos el 0, que es «nada». Con ellos se puede sumar siempre, pero no siempre restar. Si tienes 3 euros, no puedes gastar 5… salvo que aceptes deber 2.

Ese «deber 2» es un **número negativo**, y se escribe −2. Los negativos aparecen siempre que algo puede ir en **dos sentidos** desde un punto de partida:

| Situación | El cero | Positivo | Negativo |
|---|---|---|---|
| Termómetro | El agua se congela | Calor | Bajo cero |
| Ascensor | Planta baja | Pisos de arriba | Sótanos |
| Cuenta del banco | No tienes nada | Tienes dinero | Debes dinero |
| Motor «lado» del índice | Dedo recto | Se aparta del pulgar | Se acerca al pulgar |

### La recta de los números

Una forma de verlos todos juntos es una regla que se alarga hacia los dos lados:

```text
 ← más negativo                               más positivo →
 ──┼─────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┼──
  -4    -3    -2    -1     0     1     2     3     4
```

El número dice **a qué distancia del cero** estás, y el signo, **de qué lado**. −3 y 3 están igual de lejos del cero, en lados opuestos. A esa distancia sin signo se le llama **valor absoluto**, y es lo que calculaba `abs` en P0.1 y P0.2: `abs(-3)` vale 3.

### El cero lo elige alguien

Esto es importante y se olvida con facilidad: **el cero no es una propiedad de la naturaleza, es un acuerdo**. Celsius decidió que el agua se congela a 0 grados; en los termómetros de Estados Unidos, eso son 32. En la mano LEAP, quien hizo el modelo decidió que el 0 de cada motor fuera el dedo recto. Podría haber elegido otro, y todos los números de las posturas serían distintos sin que la mano cambiase nada.

La celda hace tres fotos del motor «lado» del índice. Con −25 el dedo se acerca al pulgar. Con 10 se aparta, pero no se puede ir mucho más allá, porque enseguida choca con el corazón.
'''), code('de_lado([-25, 0, 10])'), md('''
### Sumar y restar con negativos

En la recta, **sumar un positivo es andar hacia la derecha** y **restar un positivo es andar hacia la izquierda**.
'''), code('''print(3 - 5)
print(-2 + 7)
print(-2 - 3)'''), md('''
- 3 − 5: desde el 3, cinco pasos a la izquierda. Se pasa del cero y llega a −2.
- −2 + 7: desde el −2, siete a la derecha: 5.
- −2 − 3: desde el −2, tres más a la izquierda: −5.

Restar un número negativo es lo contrario de restar uno positivo, así que se anda hacia la derecha: **restar un negativo es sumar**. Suena raro, pero lo usaste sin darte cuenta en P0.2. La diferencia del nudillo del índice en `hacia_atras` era sensor menos orden: (−16,3) − (−15) = −16,3 + 15 = −1,3.
'''), code('''print(-16.3 - (-15))'''), md('''
Sale −1,3 y un rastro de cifras extrañas al final. Esas cifras se explican en el apartado 4; de momento quédate con el −1,3. El signo menos dice que el dedo se ha pasado hacia el lado negativo: hacia el suelo.

### Multiplicar con negativos

Aquí hay una regla que muchos recuerdan del colegio sin saber de dónde sale: **menos por menos da más**. Se entiende mirando una tabla en la que cada fila baja el primer número en 1:
'''), code('''print(3 * -2)
print(2 * -2)
print(1 * -2)
print(0 * -2)
print(-1 * -2)
print(-2 * -2)'''), md('''
Mira la columna de resultados: −6, −4, −2, 0… Cada vez que el primer número baja 1, el resultado **sube 2**. Si ese patrón se mantiene al cruzar el cero, y no hay ningún motivo para que se rompa, el siguiente tiene que ser 2, y el siguiente 4. Por eso −1 × −2 = 2.

Hay una forma física de verlo. Un ascensor baja 1 piso cada segundo: su velocidad es −1. ¿Dónde estaba hace 2 segundos, es decir, en el tiempo −2? Velocidad por tiempo: −1 × −2 = **+2** pisos respecto a ahora. Más arriba, claro: si está bajando, antes estaba más alto.

| Signos | Resultado | Ejemplo |
|---|---|---|
| más por más | más | 3 × 2 = 6 |
| más por menos | menos | 3 × −2 = −6 |
| menos por más | menos | −3 × 2 = −6 |
| menos por menos | más | −3 × −2 = 6 |

Para dividir, la regla es la misma.
'''), *turno('''
El motor «lado» del índice tenía la orden −25 y su sensor marca −24. Calcula la **diferencia, sensor menos orden**. Piensa antes si saldrá positiva o negativa.
''', '''diferencia = ...
comprueba(diferencia, 1)''', ['''diferencia = -24 - (-25)'''],
    "Restar un negativo es sumar.",
    "−24 + 25 = 1. Sale positiva, y sin embargo el dedo se ha quedado **corto**: con órdenes negativas el signo se lee al revés, como en `hacia_atras`."), md('''
## 4. Decimales

### Qué cuenta cada cifra

En el número 59,1 hay dos partes. A la izquierda de la coma, las unidades enteras: 59. A la derecha, los trozos: 1 **décima**, es decir, una de las 10 partes en que se corta una unidad.

Cada cifra a la derecha vale diez veces menos que la anterior:

| Número | Se lee | Trozos de una unidad |
|---|---|---|
| 0,1 | una décima | 1 de cada 10 |
| 0,01 | una centésima | 1 de cada 100 |
| 0,001 | una milésima | 1 de cada 1000 |
| 0,002 | dos milésimas | el paso de MuJoCo, en segundos |

### Coma en el papel, punto en el código

En España los decimales se escriben con coma; en los países de habla inglesa, con punto. Python usa el punto, y en Python la coma separa datos, como viste en el error de P0.2. Este curso escribe con coma los números del texto y de los resultados, y por eso todos los cuadernos traen la función `con_coma`, que solo cambia el punto por la coma al escribir.
'''), code('''print(59.1)
print(con_coma(59.1))'''), md('''
### Redondear

A veces sobran cifras. `round(numero, cifras)` se queda con las cifras decimales que le digas y escoge **el número más cercano**: 59,07 está más cerca de 59,1 que de 59,0.
'''), code('''angulo = 59.053567020679
print(round(angulo, 3))
print(round(angulo, 1))
print(round(angulo))'''), md('''
Ese número largo es el ángulo exacto al que llegó el índice en C0.1, con todas las cifras que guarda el ordenador.

Hay un caso raro: ¿y si está justo en el medio, como 2,5? En el colegio se sube siempre. Python elige **el par**: `round(2.5)` da 2 y `round(3.5)` da 4. Así, al redondear muchos números, unas veces se sube y otras se baja, y los errores no se amontonan hacia el mismo lado. En este curso casi nunca lo notarás.

Redondear pierde información, y eso explica una cosa de C0.1. Allí, al rehacer a mano la cuenta de un paso con los números de la tabla, a veces la última cifra no coincidía con la de MuJoCo. Compruébalo con el segundo paso de aquella tabla: ángulo antes, 1,531, y velocidad, 1174,7 grados por segundo.
'''), code('''print(1.531 + 1174.7 * 0.002)'''), md('''
Sale 3,8804, y MuJoCo decía 3,881. No hay ningún error: los números de la tabla estaban redondeados. MuJoCo hace la cuenta con todas las cifras, y el resultado redondeado a tres decimales sale 3,881. Moraleja: **redondea solo al final, para escribir; nunca en medio de una cuenta**.

### El ordenador no guarda exactos todos los decimales

Ahora, una sorpresa:
'''), code('''print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)'''), md('''
¿0,1 más 0,2 no es 0,3? Para el ordenador, casi. Sale 0,30000000000000004, y al preguntar si es igual a 0,3 contesta `False`, que significa «falso».

La causa se parece a lo que te pasa a ti con 1 ÷ 3. En decimal sale 0,3333…, con infinitos treses. Si solo puedes escribir 16 cifras, te quedas con 0,3333333333333333, que está muy cerca pero no es exacto. El ordenador no guarda los números en decimal, sino en binario, un sistema que usa solo ceros y unos, y en binario es 0,1 el que no tiene final, como el tercio en decimal. Guarda una aproximación finísima y, al sumar dos aproximaciones, aparece ese 4 en la cifra decimal decimoséptima.

Para un dedo, una diferencia de 0,00000000000000004 grados no importa nada. Sí importa a la hora de **comparar**. Por eso:

- Nunca compares dos números con decimales con `==` si salen de cuentas distintas. Pregunta si están **a menos de cierta distancia**. Es lo que hace el hito de P0.2: no exige que el sensor marque exactamente la orden, sino que esté a menos de 3 grados.
- En C0.1, `repetir()` sí comparó con `==`, y con razón: allí se hacía **exactamente la misma cuenta** dos veces, y la misma cuenta da siempre la misma aproximación.

Los números con decimales del ordenador se llaman **de coma flotante** (en inglés, *float*). Es la palabra que aparecía en la función `revisar` de P0.2.
'''), md('''
## 5. El orden de las operaciones

¿Cuánto es 2 + 3 × 4? Si vas de izquierda a derecha, 2 + 3 = 5 y 5 × 4 = 20. Pero la respuesta aceptada en todo el mundo es 14, porque se hace primero la multiplicación: 3 × 4 = 12, y 2 + 12 = 14.
'''), code('''print(2 + 3 * 4)
print((2 + 3) * 4)'''), md('''
No es un capricho: es un acuerdo, como el del cero, para que una misma cuenta escrita dé lo mismo a todo el mundo. Python sigue el mismo acuerdo:

| Orden | Qué | Ejemplo |
|---|---|---|
| 1.º | Lo que está entre **paréntesis** | (2 + 3) × 4 = 5 × 4 = 20 |
| 2.º | Las **potencias**, que se ven en el tema 0.4 | |
| 3.º | **Multiplicar y dividir**, de izquierda a derecha | 2 + 3 × 4 = 2 + 12 = 14 |
| 4.º | **Sumar y restar**, de izquierda a derecha | 10 − 4 − 2 = 6 − 2 = 4 |

La última fila tiene trampa. 10 − 4 − 2 se hace de izquierda a derecha: 10 − 4 = 6, y 6 − 2 = 4. Si restaras primero 4 − 2, saldría 10 − 2 = 8, que está mal.
'''), code('''print(10 - 4 - 2)
print(60 / 2 / 3)'''), md('''
### Un error real: la media de dos ángulos

En P0.2, el índice se quedó en 59,1 grados en una prueba y en 38,7 en otra. Para calcular la **media** se suman los dos y se divide entre 2. Mira qué pasa si se olvidan los paréntesis:
'''), code('''print((59.1 + 38.7) / 2)
print(59.1 + 38.7 / 2)'''), md('''
La primera, 48,9 con su rastro de coma flotante, es la media. La segunda, 78,45, no significa nada: ha dividido solo el 38,7 entre 2 y le ha sumado 59,1. Python no avisa, porque para él las dos cuentas son correctas; simplemente son **cuentas distintas**. Este tipo de error es de los más peligrosos, porque da un número que parece razonable.

**Consejo:** si dudas, pon paréntesis. Nunca sobran, y quien lea tu código después lo entenderá a la primera.

'''), *turno('''
Las yemas del índice y del corazón están en las columnas 336 y 390. Calcula **la columna que queda justo en medio**.
''', '''en_medio = ...
comprueba(en_medio, 363)''', ['''en_medio = (336 + 390) / 2'''],
    "El punto medio es la media de los dos.",
    "Sin los paréntesis sale 531, una columna que ni siquiera existe: la foto tiene 480. Mirar si el resultado es posible descubre muchos errores."), md('''
### La cuenta del simulador, revisada

Ya puedes leer con todo detalle la regla de C0.1:

> ángulo nuevo = ángulo antes + velocidad × 0,002

En Python se escribía `antes + velocidad_real() * 0.002`. Gracias al orden de las operaciones, primero se multiplica la velocidad por el tiempo, que da lo que avanza el dedo, y después se suma al ángulo de antes. Justo lo que tiene que ser. Sin ese acuerdo, habría que escribir `antes + (velocidad_real() * 0.002)`, que también vale y es igual de correcto.
'''), md('''
## 6. Unidades

### Un número solo no dice nada

Si alguien te dice «el dedo está a 60», ¿qué significa? ¿60 grados? ¿60 milímetros? ¿60 por ciento de su recorrido? El número es el mismo, la realidad es muy distinta. Una medida tiene siempre dos partes: **cuánto** (el número) y **de qué** (la **unidad**).

Las unidades que han salido hasta ahora en el curso:

| Qué se mide | Unidad | Ejemplo |
|---|---|---|
| Ángulo | grado | el índice a 60 grados |
| Tiempo | segundo | un paso dura 0,002 segundos |
| Tiempo | milésima de segundo | el mismo paso: 2 milésimas |
| Distancia | metro | la cámara está a 0,42 metros |
| Distancia | centímetro | los mismos 42 centímetros |
| Velocidad | grados por segundo | el dedo arranca a 765,6 grados por segundo |

### Cambiar de unidad es multiplicar por un número fijo

Un segundo tiene 1000 milésimas. Para pasar de segundos a milésimas se multiplica por 1000; para volver, se divide entre 1000. Ese número fijo se llama **factor de conversión**.
'''), code('''paso_en_segundos = 0.002
paso_en_milesimas = paso_en_segundos * 1000
print(paso_en_milesimas)

distancia_en_metros = 0.42
print(distancia_en_metros * 100, "centímetros")'''), md('''
Fíjate en los nombres de las cajas: llevan la unidad dentro. Es una costumbre de los buenos programadores, porque el ordenador guarda solo el número, y la unidad **se pierde** si no la escribes en el nombre.

### Las unidades también se multiplican

En C0.1 se calculó cuánto avanza el dedo en un paso: 765,6 × 0,002 = 1,531. ¿1,531 qué? Se puede averiguar tratando las unidades como si fueran números:

$$\\text{grados por segundo} \\times \\text{segundos} = \\frac{\\text{grados}}{\\text{segundo}} \\times \\text{segundos} = \\text{grados}$$

«Por segundo» significa «dividido entre segundos». Al multiplicar por segundos, el segundo de arriba y el de abajo se cancelan, igual que 5 ÷ 5 = 1, y quedan grados. Así que avanza 1,531 **grados**, como tenía que ser.

Los ingenieros llaman a esto **análisis dimensional** y lo usan como comprobación rápida: si al final de una cuenta de distancia te quedan segundos, sabes que te has equivocado en algún sitio, aunque no sepas todavía dónde.
'''), code('''velocidad_en_grados_por_segundo = 765.6
paso_en_segundos = 0.002
avance_en_grados = velocidad_en_grados_por_segundo * paso_en_segundos
print(avance_en_grados)'''), md('''
Sale 1,5312, con otro rastro de coma flotante al final. No es exactamente el 1,531 de C0.1 porque 765,6 es la velocidad ya redondeada que se veía en su tabla. Lo que importa aquí es la unidad: la caja dice «grados», lo mismo que daba el análisis dimensional.
'''), *turno('''
Una cámara hace 25 fotos por segundo. ¿Cuántas **milésimas de segundo** pasan entre una foto y la siguiente?
''', '''milesimas = ...
comprueba(milesimas, 40)''', ['''milesimas = 1 / 25 * 1000'''],
    "Primero, cuántos segundos dura cada foto: un segundo repartido entre 25. Después, de segundos a milésimas.",
    "1 / 25 = 0,04 segundos, y por 1000 son 40 milésimas. En ese rato, MuJoCo da 20 pasos de 2 milésimas: el 20 de C0.1."), md('''
### Grados y radianes: la unidad escondida de MuJoCo

Tú escribes los ángulos en grados, pero MuJoCo trabaja por dentro con otra unidad de ángulo, el **radián**. Qué es exactamente un radián y por qué lo usan los ingenieros se explica en el tema 1.4, con el péndulo. De momento basta con el factor de conversión: **un radián son unos 57,3 grados**.
'''), code('''print(np.degrees(1))
print(np.radians(60))'''), md('''
`np.degrees` pasa de radianes a grados, y `np.radians`, de grados a radianes. 60 grados son 1,047 radianes. Esta conversión estaba escondida desde P0.1 dentro de `ordenar` y de `mandar`, que pasan tus grados a radianes antes de dárselos al motor, y dentro de `angulo_real` y `sensores`, que hacen el camino contrario.

¿Qué pasaría si alguien se saltase la conversión y le diese al motor directamente un 60? MuJoCo lo leería como 60 **radianes**, unos 3438 grados: casi diez vueltas completas. La celda lo prueba:
'''), code('olvidar_la_unidad()'), md('''
Con la conversión, el dedo se queda en 59,1 grados, como siempre. Sin ella, se dobla todo lo que puede, hasta casi 128 grados, porque el motor no admite más y recorta la orden a su máximo. Nadie ha dado un error. El programa ha hecho exactamente lo que se le pidió, que no era lo que se quería.

Un ejemplo famoso de lo que cuesta esto: en 1999, la NASA perdió la sonda **Mars Climate Orbiter** al llegar a Marte. Un equipo calculaba los empujones de los motores en unidades inglesas, y el programa que los recibía esperaba unidades métricas. Ningún ordenador se quejó; los números eran válidos. La sonda bajó demasiado y se perdió en la atmósfera de Marte.

Con un robot de verdad, mandar grados a un motor que espera radianes puede romper el dedo o golpear a alguien. Por eso, en este curso:

- Cada número de un cuaderno va con su unidad, en el texto o en el nombre de la caja.
- La conversión a radianes está en un solo sitio, `ordenar` y `mandar`, para no tener que acordarse cada vez.
'''), md('''
## 7. Los números de una foto

En P0.2 viste que cada píxel de la foto son tres números, como `[255 19 19]`. Con todo lo que ya sabes de números, puedes entender a fondo qué son y qué trampas esconden. Esto importa mucho: la mano aprende **mirando**, así que todo lo que aprenda saldrá de estos números.

### 7.1. Un color son tres luces

Mira una pantalla con una lupa y verás que cada píxel está hecho de tres lucecitas: una roja, una verde y una azul. Encendiendo cada una más o menos se consigue cualquier color. Los tres números del píxel dicen cuánto se enciende cada una, de 0 (apagada) a 255 (a tope).

Las luces no se mezclan como las pinturas. Con pintura, rojo y verde dan un marrón sucio; con luz, **rojo y verde dan amarillo**. Las tres a tope dan blanco, y las tres apagadas, negro.
'''), code('''muestra_de_colores([[255, 0, 0], [0, 255, 0], [0, 0, 255], [255, 255, 0],
                    [255, 0, 255], [255, 255, 255], [0, 0, 0], [128, 128, 128]],
                   ["rojo", "verde", "azul", "rojo + verde", "rojo + azul", "las tres", "ninguna", "las tres a medias"])'''), md('''
Por eso la pegatina del pulgar es amarilla: mucho rojo, mucho verde y casi nada de azul. Y la del anular es magenta: rojo y azul, sin verde.

### 7.2. Por qué de 0 a 255

Cada uno de los tres números se guarda en un **byte**, una cajita de memoria que admite exactamente 256 valores distintos. Como se empieza a contar por 0, igual que las posiciones de una lista, van del 0 al 255. De dónde sale exactamente el 256 lo verás en el tema 0.4, con las potencias.

¿Cuántos colores distintos se pueden hacer así?
'''), code('''print(256 * 256 * 256)'''), md('''
Más de 16 millones de colores, combinando 256 posibilidades de rojo, 256 de verde y 256 de azul. Bastantes más de los que distingue el ojo humano.

### 7.3. El mismo color en dos escalas

En la celda del taller, la pegatina del índice se pinta con `[1.0, 0.05, 0.05]`: números **de 0 a 1**. En la foto, los colores salen **de 0 a 255**. Es el mismo color medido en dos escalas distintas, como los grados y los radianes, o los metros y los centímetros. Y se pasa de una a otra igual: multiplicando por un factor de conversión, aquí 255.
'''), code('''print(1.0 * 255)
print(0.05 * 255)'''), md('''
Así que la pegatina debería salir en la foto como `[255, 13, 13]`, redondeando el 12,75. Veamos qué sale de verdad en dos sitios de la yema: el centro, que mira hacia la luz, y un punto más abajo, en el borde que queda en sombra.
'''), code('''foto_mano = foto_de_la_mano()
print("centro de la yema:", foto_mano[284, 336])
print("borde en sombra:  ", foto_mano[300, 336])'''), md('''
Ninguno de los dos es exactamente `[255, 13, 13]`. La luz de la escena lo cambia todo: donde da de lleno, el color se aclara y los números suben; en la sombra, bajan los tres. **Un mismo objeto no tiene un único color en la foto.**

Por eso la regla que usa la cámara para encontrar la yema roja no pregunta si el píxel vale exactamente `[255, 13, 13]`. Pregunta otra cosa: `(rojo > 100) & (verde * 3 < rojo) & (azul * 3 < rojo)`, es decir, que haya bastante rojo y que el rojo sea más de tres veces el verde y más de tres veces el azul. Con luz o con sombra, esa **proporción** se mantiene. Fíjate además en el orden de las operaciones: en `verde * 3 < rojo` primero se multiplica y después se compara.

### 7.4. ⚠️ La trampa del cuentakilómetros

Los números de un píxel tienen una particularidad peligrosa: **no admiten negativos**. Solo pueden valer de 0 a 255. ¿Qué pasa entonces al restar dos píxeles, como hace la mano para comparar fotos? Resta el suelo menos la yema:
'''), code('''pixel_suelo = foto_mano[20, 20]
pixel_yema = foto_mano[284, 336]
print("suelo:", pixel_suelo)
print("yema: ", pixel_yema)
print("suelo - yema:", pixel_suelo - pixel_yema)'''), md('''
La primera cifra debería ser 51 − 255 = −204, y sale 52. ¿Qué ha pasado?

Piensa en el cuentakilómetros de un coche antiguo, con tres ruedecitas de números. Si marca 000 y lo haces retroceder un kilómetro, no marca −1: da la vuelta y marca 999. Un byte hace lo mismo: por debajo del 0 da la vuelta y vuelve a empezar por el 255. Al restar 204 más de lo que hay, da la vuelta: 256 − 204 = 52.

El ordenador no avisa. Simplemente devuelve un número que parece razonable y está completamente mal. Es uno de los errores más clásicos de la visión por ordenador.

**El arreglo** es convertir los números a enteros normales, que sí admiten negativos, antes de restar. Eso hace `astype(int)`, y es la razón de que aparezca dentro de `diferencia_de_fotos` y de `es_del_color`, en la celda del taller.
'''), code('''print("suelo - yema, bien hecho:", pixel_suelo.astype(int) - pixel_yema.astype(int))'''), md('''
Ahora sí: −204, 57 y 83. El suelo tiene 204 de rojo menos que la yema, y 57 de verde y 83 de azul más.
'''), *turno('''
Un byte vale 10 y le restas 30, sin convertirlo antes. ¿Qué número guardará?
''', '''resultado = ...
comprueba(resultado, int(np.array([10], dtype=np.uint8)[0] - np.array([30], dtype=np.uint8)[0]))''', ['''resultado = 256 - 20'''],
    "La cuenta de verdad da −20. El cuentakilómetros retrocede 20 desde el 0.",
    "Sale 236. El corrector no lleva la respuesta escrita: hace la resta con dos bytes de verdad (`np.uint8` es el nombre del byte en NumPy). Puede salir un aviso rojizo, *overflow*: es NumPy diciendo que el número ha dado la vuelta."), md('''

### 7.5. Comparar dos fotos: negativos, valor absoluto y media

En P0.2, la mano reconocía su postura calculando la **diferencia** entre dos fotos. Ya tienes todas las piezas para entender esa cuenta. Hagámosla a mano con dos «fotos» diminutas de solo 4 números:
'''), code('''foto_a = [10, 200, 30, 0]
foto_b = [20, 180, 30, 5]

resta_0 = foto_a[0] - foto_b[0]
resta_1 = foto_a[1] - foto_b[1]
resta_2 = foto_a[2] - foto_b[2]
resta_3 = foto_a[3] - foto_b[3]
print("restas:", resta_0, resta_1, resta_2, resta_3)

media = (abs(resta_0) + abs(resta_1) + abs(resta_2) + abs(resta_3)) / 4
print("diferencia media:", media)'''), md('''
Paso a paso:

1. **Restar número a número**: −10, 20, 0 y −5. Unas restas salen negativas y otras positivas.
2. **Quitar el signo** con `abs`: 10, 20, 0 y 5. Si no se quitara, el −10 y el 20 se compensarían en parte, y dos fotos muy distintas podrían parecer iguales. Lo que importa es **cuánto** se diferencian, no hacia qué lado.
3. **Hacer la media**: sumar y dividir entre cuántos son, con **paréntesis** para que la suma se haga antes que la división. 35 ÷ 4 = 8,75.

`diferencia_de_fotos` hace exactamente esto, pero con 518 400 números en lugar de 4, y con `astype(int)` para no caer en la trampa del cuentakilómetros. Una diferencia de 0 significa fotos idénticas; cuanto más grande, más distintas.
'''), md('''
## 8. Todo junto: cuántos números calcula MuJoCo

Una última cuenta que usa casi todas las ideas del cuaderno. ¿Cuántos números calcula MuJoCo para la mano en un minuto?

- El estado de la mano son dos números por motor (ángulo y velocidad), como se vio en C0.1: 16 × 2 = 32 números.
- Se calculan de nuevo en cada paso, y en un minuto hay 60 segundos × 500 pasos por segundo.
'''), code('''numeros_del_estado = 16 * 2
pasos_por_segundo = 1 / 0.002
pasos_en_un_minuto = 60 * pasos_por_segundo
print("Pasos en un minuto:", pasos_en_un_minuto)
print("Números calculados:", numeros_del_estado * pasos_en_un_minuto)'''), md('''
Casi un millón de números por cada minuto de vida de la mano, y eso que es solo el estado: por dentro hace muchas más cuentas para calcular las fuerzas. Aparecen casi todas las ideas del cuaderno: una división que da un decimal (1 ÷ 0,002 = `500.0`, con su `.0`), multiplicaciones en el orden correcto y unidades que se cancelan: segundos por pasos por segundo dan pasos.
'''), md('''
## 9. Qué está simplificado

- **Las cuatro reglas de los negativos** se han justificado con un patrón y con un ejemplo de movimiento, no con una demostración formal. Para este curso es suficiente.
- **La coma flotante** se ha contado con una comparación (el tercio en decimal). Cómo se guarda exactamente un número en binario no se ve en este curso, porque no hace falta para entender la mano.
- **El radián** solo se ha presentado como factor de conversión. Qué es y por qué se usa se explica en el tema 1.4.
- **Los colores** se han contado como tres luces. Las cámaras y pantallas reales tienen más detalles, como que el ojo no percibe igual los tres colores, que no hacen falta todavía.
- **El caso de la Mars Climate Orbiter** está resumido. La investigación oficial encontró más fallos además del de las unidades, aunque ese fue el principal.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G de la celda del taller son los de P0.1 y P0.2, y están explicados allí.

**H. Lo que usa este cuaderno**

| Línea | Qué hace |
|---|---|
| `def empezar(orden)` | Igual que en C0.1: vuelve a la postura inicial y manda la orden al índice |
| `def de_lado(angulos)` | Recibe una lista de ángulos y, para cada uno, empieza de cero, manda ese ángulo al motor «lado» del índice, espera 2 segundos y hace una foto |
| `titulos.append("orden " + ...)` | Prepara el letrero de cada foto. El signo `+` entre textos los pega uno detrás de otro |
| `def olvidar_la_unidad()` | Repite la misma prueba dos veces: una con la conversión a radianes y otra sin ella |
| `for convertir in [True, False]:` | Repite dos veces. `True` es verdadero y `False`, falso |
| `if convertir:` y `else:` | En la primera vuelta convierte los 60 grados a radianes; en la segunda deja el 60 tal cual |
| `datos.actuator("if_mcp_act").ctrl[0]` | La orden que tiene guardada el motor del nudillo del índice |
| `def foto_de_la_mano()` | Parte de la postura inicial, espera 2 segundos y hace una foto |
| `def muestra_de_colores(colores, nombres)` | Para cada color, crea un cuadrado de 60 × 60 píxeles (`np.zeros` lo crea negro, y la línea siguiente lo pinta entero de ese color) y los enseña en fila |

**Las cuentas de las celdas**

| Escrito | Qué es |
|---|---|
| `+`, `-`, `*`, `/` | Sumar, restar, multiplicar y dividir |
| `( )` | Lo que va dentro se calcula primero |
| `-16.3 - (-15)` | Restar un número negativo. El paréntesis evita escribir dos signos menos seguidos |
| `round(numero, 3)` | Redondea a 3 cifras decimales. Sin el segundo número, al entero más cercano |
| `0.1 + 0.2 == 0.3` | Pregunta si son iguales. Contesta `True` (verdadero) o `False` (falso) |
| `np.degrees(1)` y `np.radians(60)` | Pasan de radianes a grados y de grados a radianes |
| `print("Pasos en un minuto:", ...)` | Escribe un texto y un número en la misma línea, separados por un espacio |
| `foto_mano[284, 336]` | El píxel de la fila 284 y la columna 336: primero la fila |
| `pixel_suelo - pixel_yema` | Resta los tres números de un píxel de una vez, uno a uno. Sin convertir, cae en la trampa del cuentakilómetros |
| `.astype(int)` | Convierte los números del píxel en enteros normales, que admiten negativos |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Número negativo | Un número menor que cero. Indica el sentido contrario a partir de un punto de partida |
| Valor absoluto | La distancia al cero, sin signo. `abs(-3)` vale 3 |
| Décima, centésima, milésima | Una de las 10, 100 o 1000 partes de una unidad |
| Redondear | Quitar cifras decimales, quedándose con el número más cercano |
| Coma flotante (*float*) | Cómo guarda el ordenador los números con decimales: con muchísimas cifras, pero no siempre exactos |
| Orden de las operaciones | Primero paréntesis, después multiplicar y dividir, después sumar y restar |
| Media | La suma de varios números dividida entre cuántos son |
| Unidad | De qué es una medida: grados, segundos, metros |
| Factor de conversión | El número fijo por el que se multiplica para cambiar de unidad |
| Análisis dimensional | Comprobar una cuenta mirando qué unidad sale al final |
| Radián | La unidad de ángulo de MuJoCo. Uno son unos 57,3 grados |
| Rojo, verde y azul | Las tres luces con las que se hace cualquier color de una foto o una pantalla |
| Byte | Una cajita de memoria con 256 valores posibles, del 0 al 255 |
| Dar la vuelta | Lo que hace un byte al pasar de 0 hacia abajo o de 255 hacia arriba, como un cuentakilómetros |
| Diferencia entre fotos | La media de las restas sin signo de todos sus números. 0 significa idénticas |

**Has terminado el tema 0.2.** **Sigue en P0.3**: bucles, condiciones y funciones, para que la mano encadene una coreografía de posturas y para que escribas tú mismo el buscador de yemas, recorriendo la foto píxel a píxel.
''')]

terminar([(AQUI, "P0.2_posturas_con_nombre.ipynb", P, "HITO 0.2 SUPERADO"),
          (AQUI, "C0.2_numeros_y_unidades.ipynb", C, "")], sys.argv)
