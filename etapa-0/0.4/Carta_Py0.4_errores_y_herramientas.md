# Carta del cuaderno Py0.4

## La nota en rojo

*Para leer antes de abrir `Py0.4_errores_y_herramientas.ipynb`. Va después de la carta de C0.3 y antes de la de P0.4.*

---

Querido nieto:

Te voy a contar un secreto del oficio que nadie dice el primer día. **Los programadores pasan más tiempo leyendo y arreglando que escribiendo.** Todos. También los que llevan treinta años. La diferencia entre un principiante y un maestro no es que al maestro no le salgan errores. Es la cara que pone cuando le salen.

El principiante ve el rojo y piensa: «lo he roto, no valgo para esto». El maestro ve el rojo y piensa: «ah, mira, me han dejado una nota».

Hoy aprendes a leer la nota. Después verás cómo se construye un programa desde cero, sin inspiración ni milagros. Y al final abriremos el armario donde están las herramientas que otros han fabricado para ti.

El cuaderno son dos ratos, y la carta también. Entre tres cuartos de hora y una hora cada uno. Mejor en días distintos.

> **Lo que necesitas de antes**
>
> **De Py0.3:** `print` lo dice en voz alta; `return` te da el tique. Lo más pequeño de una lista se busca con un podio: una caja que recuerda lo mejor visto hasta ahora, empezando por un número enorme. Y aprender son tres palabras: predecir, comparar, corregir.
>
> **De Py0.2:** una lista se pide por posición, contando desde 0; un diccionario, por nombre. `None` es la casilla en blanco.
>
> **De Py0.1:** el texto `"60"` y el número `60` no son lo mismo, aunque en pantalla se vean igual.

---

# Primer rato

## Parte 1 · El muro

Tu ayudante, el de las cualidades rarísimas, sigue siendo quien era. Rapidísimo, obediente y sin una gota de imaginación. Cuando no entiende algo, no improvisa. **Se para y te escribe una nota.**

La nota está en inglés, es larga, es roja y suena enfadada. No lo está. Dice tres cosas: qué no ha entendido, dónde estaba y cómo había llegado hasta allí. Compáralo con un coche que se para en mitad de la carretera sin encender ni una luz. Eso sí que es para asustarse.

> El muro no es el error. El muro es **no leerlo**.

Porque lo que hacemos casi todos la primera vez es mirar el bulto rojo, no leer ni una palabra y ponernos a cambiar cosas a ver si se arregla. Como quien mueve cables detrás de la tele.

---

## Parte 2 · Cómo se lee la nota

### 2.1 · Anatomía de un error

Esta es una de verdad, tal como sale en el cuaderno:

```text
NameError                                 Traceback (most recent call last)
Cell In[2], line 2
      1 angulo_medido = 59.1
----> 2 print(angulo_mediddo)

NameError: name 'angulo_mediddo' is not defined
```

Tu vista se va al principio, porque así se lee todo. Aquí es al revés. **Empieza por el final.**

1. **La última línea.** «NameError: el nombre `angulo_mediddo` no está definido». Antes de los dos puntos, qué clase de error es. Después, la explicación.
2. **La flecha** `---->`. Aquí me he parado. Línea 2.
3. **Esa línea y la de encima.** Mira la 1: `angulo_medido`. Mira la 2: `angulo_mediddo`. Sobra una letra.

Quince segundos. Final, flecha, línea de encima. Esa es toda la técnica, y vale para los miles de errores que te van a salir en la vida.

*Traceback* quiere decir «desandar el camino». Enseguida verás por qué se llama así.

### 2.2 · La familia

Los errores tienen apellidos, y con diez conoces a casi toda la familia. El cuaderno los provoca uno por uno. No los memorices. Léelos como quien pasea por un pueblo y va saludando.

**`NameError`: «no conozco a ese».** Has escrito un nombre que no está en la pizarra. O es una errata, o no has ejecutado la celda que creaba esa caja. Lo segundo pasa muchísimo al volver al cuaderno al día siguiente: la pizarra está borrada.

**`TypeError`: «con esto no se puede hacer eso».** Quieres pegar un texto y un número, `"Ángulo: " + 60`. Y él contesta: *can only concatenate str (not "int") to str*, «solo sé pegar texto con texto». Se arregla convirtiendo, `str(60)`, o con una f-string.

Dentro de este apellido hay uno que merece nombre propio, porque es **el error estrella de la robótica**:

```text
TypeError: 'NoneType' object is not subscriptable
```

Traducido: «me pides un cajón de una cosa que no tiene cajones, porque es `None`». Es la cámara, que no ha visto la yema, y tu programa que pregunta igualmente en qué columna está. El día que lo veas, no mires la línea: pregúntate **quién ha contestado «no lo sé» y no le he hecho caso**.

**`IndexError`: «ese cajón no existe».** Cuatro cajones, del 0 al 3, y pides el 4.

**`KeyError`: «ese nombre no está en el listín».** El cuaderno pide `TOPES["índice"]` y el listín pone `"indice"`. La tilde cuenta. Para ti es la misma palabra; para él, son dos dibujos distintos.

**`ValueError`: «la clase está bien, pero lo de dentro no».** `float` acepta textos, sí. Pero `"59,1"` lleva una coma, y él espera un punto. Es distinto del `TypeError`: allí le dabas un pez a quien esperaba una carta. Aquí le das una carta, con la dirección ilegible.

**`AttributeError`: «eso no sabe hacer lo que le pides».** `angulos.add(90)`: una lista no tiene ninguna orden que se llame `add`. Se llama `append`. Si el mensaje dice `'NoneType' object has no attribute…`, es el mismo problema estrella de antes.

**`ZeroDivisionError`: «reparto entre nadie».** La media de una lista vacía.

**`ModuleNotFoundError`: «esa herramienta no está en el taller».** Falta instalar una biblioteca, o has elegido un Python que no es el del curso. Lo vemos en la Parte 4.

### 2.3 · Los que no llegan a empezar

Hay dos distintos a todos los demás: `SyntaxError` e `IndentationError`.

```text
    if 5 > 3
            ^
SyntaxError: expected ':'
```

No hay flecha. Hay un acento circunflejo, `^`, debajo del sitio exacto donde se ha perdido.

¿Y por qué son distintos? Porque antes de hacer nada, Python **lee la celda entera** para ver si está bien escrita. Es alguien a quien le das una receta y la repasa antes de encender el fuego. Si falta un paso o la letra no se entiende, ni enciende. Con un `NameError`, en cambio, ya estaba cocinando.

Eso tiene una consecuencia práctica. Con un `SyntaxError`, **no se ha ejecutado nada**, ni las líneas buenas de arriba. Con los otros, todo lo anterior a la flecha sí se ha hecho.

Y una rareza: a veces señala una línea que está perfecta. Mira la anterior. Si abriste un paréntesis y no lo cerraste, él siguió leyendo tan tranquilo, creyendo que la frase continuaba, y se dio cuenta un renglón más tarde.

### 2.4 · Cuando el error está dentro de una receta

Ahora uno largo. `informe` llama a `centro`, y a `informe` le damos una lista vacía:

```text
Cell In[13], line 7
      4 def informe(filas):
      5     print("Centro:", centro(filas))
----> 7 informe([])

Cell In[13], line 5, in informe(filas)
      4 def informe(filas):
----> 5     print("Centro:", centro(filas))

Cell In[13], line 2, in centro(filas)
      1 def centro(filas):
----> 2     return sum(filas) / len(filas)

ZeroDivisionError: division by zero
```

Tres trozos y tres flechas. Es la llamada de teléfono de Py0.3, contada al revés. Se lee **de abajo arriba**, desandando el camino:

```text
 ③ informe([])                     …y a informe la llamaste tú, aquí.
     └─► ② centro(filas)           A centro la llamó informe…
             └─► ① sum / len       Aquí ha explotado: dividir entre cero.
```

Y ahora la lección de verdad: **donde explota no es siempre donde está la culpa.** ¿Hay algo mal en `centro`? No. Suma y reparte, como debe. El problema es que alguien le dio una lista vacía para repartir. La cañería revienta en la cocina, y el grifo que alguien dejó abierto está en el baño.

Con las bibliotecas esto se nota mucho. Salen diez trozos de código que no has visto en tu vida. No los leas. **Busca los tuyos**, y empieza por ahí.

### 2.5 · El que no deja nota

Queda el peor. El programa funciona, no sale nada rojo, y el resultado está mal.

De esos ya te he presentado a unos cuantos: el texto repetido en vez de multiplicado, la hucha que se vacía sola, la mano que contesta «señalar» a cualquier cosa. Contra ellos hay un método de cuatro pasos:

1. **Ten un caso del que ya sepas la respuesta.** Pequeño y hecho a mano.
2. **Mira por dentro.** Pon un `print` a mitad de camino, o ejecuta a cámara lenta.
3. **Busca el primer sitio** donde un número deja de ser el que esperabas. El fallo está justo antes.
4. **Cambia una sola cosa** y vuelve a probar.

Sobre el tercero, un truco que el cuaderno no cuenta. Si el programa es largo, no mires línea por línea desde el principio. **Mira en el medio.** ¿Ahí todavía está bien? Entonces el fallo está en la segunda mitad. ¿Ya está mal? En la primera. Y vuelves a partir por la mitad. Con mil líneas bastan diez miradas. Es el juego de adivinar un número del 1 al 1000 preguntando «¿es mayor que 500?».

Y sobre el cuarto: si cambias cinco cosas a la vez y se arregla, no sabes qué lo ha curado. Si cambias cinco y empeora, no sabes qué lo ha empeorado.

*(El «Tu turno 1» trae tres errores en un programa de cuatro líneas. Python solo te enseña uno cada vez: arreglas el primero y sale el segundo. **Eso no es ir a peor. Es avanzar.** El «Tu turno 2» es de los que callan: da una media, y es mentira. Cuenta cuántos datos entran en la hucha.)*

> **Para qué te servirá.** En P0.4 curarás tres programas rotos, uno de ellos de visión. En la etapa 3, con redes, el error de cada día será que dos tablas no encajan, y se lee igual: última línea, tipo y explicación. Y en los temas 3.11 y 5.10 vendrán los que no dejan nota: redes que no aprenden, manos que hacen trampas. A esos se los caza midiendo. Por eso cada tema del curso termina en un hito.

---

## Parte 3 · De una idea a un programa

### 3.1 · Nadie lo escribe de un tirón

Saber muchas palabras no te enseña a escribir una carta. Y conocer `for`, `if` y `def` no te dice qué hacer delante de una celda vacía. Lo que falta no es talento. Es un **orden**.

El cuaderno construye un programa contigo, paso a paso. El encargo:

> La cámara ha seguido la yema en cinco fotos y ha apuntado en qué fila la veía. En una no se veía. ¿Cuántas filas ha recorrido en total? ¿Y cuál fue el salto más grande?

### 3.2 · Primer paso: ni tocar el teclado

Coge un papel y hazlo tú. Pero hazlo **vigilándote**, fijándote en qué haces con las manos y con la cabeza:

```text
 lo que hay:        284   205   (nada)   115    61
 quito el hueco:    284   205    115     61
 saltos:                79     90     54
 total:             79 + 90 + 54 = 223        el mayor: 90
```

Acabas de hacer dos cosas muy valiosas sin darte cuenta. Tienes la **receta**: quitar huecos, calcular saltos, sumar y buscar el mayor. Y tienes la **respuesta**, 223 y 90. Cuando el programa conteste, sabrás si miente.

### 3.3 · Una pieza, y mirarla

Primera pieza, quitar los huecos. Es la cinta con inspector:

```python
vistas = [f for f in filas if f is not None]
```

La ejecutas, la imprimes y miras. ¿Sale `[284, 205, 115, 61]`? Pues adelante. **Y si no sale, no sigas.** Un segundo piso no arregla un primer piso torcido.

### 3.4 · Los postes y los huecos

Segunda pieza, los saltos. Un salto es lo que hay entre una fila y **la anterior**. Aquí hay un tropiezo clásico, y quiero que lo veas venir.

Tienes una valla con cuatro postes. ¿Cuántos huecos hay entre ellos? **Tres.** Siempre uno menos.

```text
   284 ─────── 205 ─────── 115 ─────── 61        4 filas
         79          90          54              3 saltos
```

Por eso el bucle no empieza en la posición 0. El primer poste no tiene ninguno detrás. Empieza en la 1 y mira hacia atrás:

```python
for i in range(1, len(vistas)):
    salto = abs(vistas[i] - vistas[i - 1])
```

| `i` | `vistas[i]` | `vistas[i - 1]` | Salto |
|---|---|---|---|
| 1 | 205 | 284 | 79 |
| 2 | 115 | 205 | 90 |
| 3 | 61 | 115 | 54 |

`i - 1` es «el cajón de al lado, a la izquierda». Y los tres saltos coinciden con los del papel. Buena señal.

¿Y si empezaras en 0? `vistas[0 - 1]` es `vistas[-1]`, y ya sabes lo que hace un −1 en una lista: coge **el último**. No daría error. Compararía la primera fila con la última y te colaría un salto de 223 filas que nunca ha ocurrido. De los que no dejan nota.

### 3.5 · Ponerle nombre

Cuando funciona, se mete en una receta, para usarla con cualquier recorrido:

```python
def recorrido(filas):
    """Devuelve cuántas filas ha recorrido la yema y su salto más grande."""
```

Ese texto entre comillas triples no hace nada. Es la etiqueta del tarro: dice qué hay dentro. Los programadores la llaman *docstring*. Escríbela siempre, y no para los demás. Es para ti, dentro de tres meses.

### 3.6 · Los casos raros

El programa funciona. ¿Has terminado? Ahora hazle preguntas de niño pequeño. ¿Y si la yema no se mueve? ¿Y si solo se ve en una foto? ¿Y si no se ve en ninguna?

Con una sola foto hay un poste y ningún hueco. La lista de saltos queda vacía, y buscar el mayor de nadie da error. Se arregla con un aviso en la puerta: «si hay menos de dos, contesta 0 y 0». Esa línea va **la primera**, y con un `return` que se marcha, como en Py0.3.

Los programas no se rompen por el medio. Se rompen por los bordes.

### 3.7 · Lo que el programa no dice

Y ahora, una rotura que no está en el cuaderno. Mira el dibujo del recorrido:

![Las filas de la yema en cinco fotos. En la tercera no se ve. El salto de 90 filas une la segunda foto con la cuarta](imagenes/Py0.4_los_saltos.png)

«El salto más grande fue de 90 filas, entre dos fotos». ¿Es verdad? Fíjate en cuáles. Van de la foto 2 a la **4**. En medio hay una en la que no se veía. Los otros saltos se hicieron en un intervalo; este, en dos. A lo mejor la yema hizo 45 y 45, y el salto grande de verdad fue el de 79.

El programa no está roto. Hace lo que le dijimos. Lo que pasa es que al **quitar el hueco** borramos también la información de que ahí había un hueco. Cuando limpies datos, y en este curso limpiarás muchos, acuérdate de preguntar qué has tirado con el agua sucia.

*(El «Tu turno 3» es el ejercicio más difícil hasta hoy. Dos listas, una de órdenes y otra de medidas: hay que devolver la media de los errores y **la orden** que peor salió. Son tres piezas. Hazlas de una en una, con un `print` después de cada una, y no te saltes el papel. Fíjate en que te piden la orden, no el error: primero averiguas en qué cajón está el error más grande, y con ese número abres el otro mueble. Si un día no sale, vuelve mañana. No es un examen.)*

> **Para qué te servirá.** En el tema 1.2 programarás una caída paso a paso y la compararás con la de MuJoCo: un caso del que ya sabes la respuesta. Y en el 8.5, coger una pieza y colocarla en otro sitio se construye así: cada fase por separado, probada, y después juntas.

> **Fin del primer rato.** Haz los apartados 1 y 2 del cuaderno.

---

# Segundo rato

## Parte 4 · El armario de los demás

Si quieres hacer una mesa, no empiezas fundiendo hierro para fabricarte un martillo. Vas a la ferretería.

Nadie programa un robot desde cero. Cientos de personas han dedicado años a escribir un buen simulador, buenas cuentas con tablas, buenos dibujos. Y lo **comparten**. Cada uno de esos paquetes se llama **biblioteca**. Tú pones la idea y las unes. Eso no es hacer trampa: es el oficio.

### 4.1 · Abrir la caja

```python
import math
print(math.sqrt(16))     # 4.0
print(math.pi)           # 3.141592653589793
```

`import` trae la caja de herramientas a la mesa. Después, `math.sqrt` es «de la caja `math`, la herramienta `sqrt`». *Square root*, la raíz cuadrada: el número que, multiplicado por sí mismo, da 16. En C0.4 la verás con calma. `math.pi` es el número pi, y no es una herramienta sino un dato guardado en la caja. Por eso va sin paréntesis.

¿Por qué hay que decir siempre de qué caja? Porque hay muchas cajas, y en varias hay un martillo.

Lo verás escrito de tres maneras:

| Escribes | Después usas | Es como… |
|---|---|---|
| `import math` | `math.sqrt(16)` | Traer la caja a la mesa |
| `import numpy as np` | `np.array(…)` | Traerla y ponerle un mote corto |
| `from math import sqrt` | `sqrt(16)` | Sacar una sola herramienta y llevarla en el bolsillo |

`np` y `plt` son motes que usa todo el mundo. En cualquier ejemplo de internet los encontrarás igual.

### 4.2 · Las seis del curso

| Biblioteca | Para qué | ¿Viene con Python? |
|---|---|---|
| `os` | Hablar con el ordenador: carpetas, ajustes | Sí |
| `time` | El cronómetro | Sí |
| `mujoco` | El simulador: la mano, sus motores, sus sensores y su cámara | No |
| `mediapy` | Enseñar fotos y vídeos en la página | No |
| `numpy` | Cuentas con miles de números a la vez | No, aunque Colab la trae |
| `matplotlib` | Dibujar gráficas | No, aunque Colab la trae |

### 4.3 · Pedir ayuda

Nadie se sabe las bibliotecas de memoria. Ni quien las escribió. `help(abs)` te enseña la etiqueta del tarro: cómo se llama la orden y qué devuelve. Está en inglés y es seca, pero cada vez la entenderás mejor. En VS Code ni eso hace falta: deja el ratón quieto encima del nombre.

### 4.4 · Traerlas de la ferretería

Las que no vienen de serie hay que **instalarlas**. Una vez. La línea que lo hace la has visto al principio de todos los talleres, y ya puedes leerla entera:

```python
!{sys.executable} -m pip install -q --disable-pip-version-check mujoco==4.2.0 mediapy==1.2.7
```

| Trozo | Qué dice |
|---|---|
| `!` | Esto no es Python. Es una orden para el ordenador, para su **terminal** |
| `{sys.executable}` | La dirección del Python que está ejecutando esta página. Entre llaves, como en una f-string: «esto, resuélvelo» |
| `-m pip install` | «Usa a `pip`, el repartidor, para instalar…» |
| `-q --disable-pip-version-check` | «…calladito, y sin decirme que hay una versión nueva de ti mismo» |
| `mujoco==4.2.0 mediapy==1.2.7` | «…estas dos, y exactamente estas versiones» |

Dos cosas merecen una explicación.

**¿Por qué tanta historia con la dirección de Python?** Porque en un ordenador puede haber tres o cuatro Pythons, cada uno en su casa. Si dices solo «instala esto», puede que el repartidor lo deje en la casa de al lado. Luego vienen el `ModuleNotFoundError` y tú jurando que lo has instalado. Y es verdad. En otra casa.

**¿Por qué la versión exacta?** Porque las bibliotecas cambian. Si dentro de un año la física de MuJoCo afina una cuenta, tu dedo llegaría a 59,2 en vez de a 59,1, y no sabrías si has cambiado tú o ha cambiado ella. Fijar la versión es apuntar la marca de la harina en la receta. Y hay una razón más seria: **un resultado que nadie puede repetir no prueba nada.** Eso, en ciencia, es sagrado.

*(El «Tu turno 4» es abrir `math` con el mote `m` y sacar la raíz de 2 con tres decimales. Compruébala al revés, multiplicando lo que salga por sí mismo. No dará 2 exacto. Dará casi, porque la has redondeado.)*

> **Para qué te servirá.** En el tema 3.5 abrirás PyTorch, la caja con la que se entrenan las redes. En el 5.3 escribirás un entorno con la forma que entienden todas las herramientas de aprendizaje por refuerzo. En el 5.8 aprenderás Git, que guarda versiones de tu propio trabajo. Y en el 14.4, ROS 2, el sistema con el que se hablan los programas de un robot real.

---

## Parte 5 · El punto

### 5.1 · Una ficha con casillas

Llevas escribiendo puntos desde el primer día: `fotos.append`, `camara.distance`, `modelo.nu`. Es hora de saber qué dicen.

Piensa en una ficha de biblioteca de las de cartón. Un nombre arriba y, debajo, casillas: autor, título, estante. En Python, una cosa que lleva dentro sus propias casillas se llama **objeto**.

```text
        camara
   ┌───────────────────┐
   │ distancia │  0.42 │   ← camara.distancia
   │ acimut    │   160 │   ← camara.acimut
   └───────────────────┘
```

El punto se lee «**de dentro de**», o simplemente «de», al revés. `camara.distancia`: «la distancia **de** la cámara». Se mira y se cambia como cualquier caja: `camara.distancia = 0.30`.

El cuaderno fabrica fichas de juguete con una herramienta que se llama `SimpleNamespace`. El nombre asusta más que la cosa: es un taco de fichas en blanco.

¿Y en qué se diferencia de un diccionario? En poco, y es buena pregunta. Los dos guardan cosas por nombre. En el diccionario las buscas, `TOPES["pulgar"]`. En el objeto entras, `camara.distancia`. Y el objeto puede hacer algo que el listín no hace: tener **habilidades**.

### 5.2 · Lo que tiene y lo que sabe hacer

De dentro de un objeto pueden salir dos clases de cosas:

| | Qué es | Cómo se distingue | Ejemplos |
|---|---|---|---|
| **Atributo** | Algo que **tiene** | Sin paréntesis | `camara.distance`, `modelo.nu` |
| **Método** | Algo que **sabe hacer** | Con paréntesis | `fotografo.render()`, `imagen.copy()` |

Un perro *tiene* un color y *sabe* ladrar. `perro.color` te dice «marrón». `perro.ladrar()` hace ruido. Los paréntesis son el botón, como te conté en Py0.3.

Y ya puedes leer lo de siempre con otros ojos. `fotos.append(x)`: la lista `fotos` sabe añadir; que añada `x`. `"Índice".lower()`: ese texto sabe pasarse a minúsculas.

### 5.3 · Muñecas dentro de muñecas

En una casilla puede haber otra ficha, y en esa, otra. Los puntos se leen **de izquierda a derecha**, abriendo una puerta cada vez:

```text
   mano . dedo . yema . color
    │      │      │       └─ …y de la yema, el color
    │      │      └─ …del dedo, la yema…
    │      └─ …entra en el dedo…
    └─ coge la mano…
```

Es al contrario que las llamadas de Py0.1, que se leían de dentro hacia fuera. Los paréntesis se abren como una cebolla. Los puntos se recorren como un pasillo.

Con eso se lee entera una línea del taller que lleva ahí desde el primer cuaderno:

```python
modelo.geom("if_tip").rgba = [1.0, 0.05, 0.05, 1]
```

1. `modelo`: la mano entera.
2. `.geom("if_tip")`: busca, dentro de ella, la **pieza** que se llama `if_tip`. Lleva paréntesis porque buscar es una habilidad.
3. `.rgba`: de esa pieza, su **color**.
4. `= […]`: guarda ahí este otro. Rojo a tope, casi nada de verde, casi nada de azul. El cuarto número es cuánto se ve: 1 es opaco, y 0 sería transparente.

«Pinta de rojo la yema del índice». La pegatina de tu dedo era una casilla de una ficha dentro de otra.

*(El «Tu turno 5» es entrar desde `mano` hasta el nombre del dedo, con puntos, y cambiarlo. Dilo primero en voz alta: «de la mano, el dedo; del dedo, el nombre».)*

**Un truco impagable:** escribe el nombre de cualquier objeto, un punto, y espera. VS Code te despliega la lista de todo lo que hay dentro. Es la mejor manera de curiosear una biblioteca que no conoces.

**Y un aviso de P0.2.** Una ficha es un mueble, y el nombre es el papelito que dice dónde está. Si escribes `otra = camara` y luego cambias `otra.distancia`, has cambiado también la de `camara`. Es la misma ficha con dos papelitos.

> **Para qué te servirá.** Fíjate en la cámara. Hoy rellenas tú sus casillas: desde dónde mira y a qué distancia. En el tema 7.5, la mano tendrá que **averiguar** esos números mirando, y acertar con menos de 2 milímetros de error. En el 2.4, el ojo será una pieza más de su cuerpo. En el 3.5, una red será un objeto: `red(entrada)` te dará su respuesta, y `red.parameters()`, los números que aprende. Y en el 5.3, el mundo donde practica será otro, con dos habilidades: `reset()`, empezar, y `step(accion)`, dar un paso.

---

## Parte 6 · La chuleta

| Error | Qué te está diciendo | Dónde mirar |
|---|---|---|
| `NameError` | No conozco a ese | Erratas; ¿ejecutaste la celda que lo crea? |
| `TypeError` | Con esto no se puede hacer eso | ¿Texto con número? ¿Algo es `None`? |
| `IndexError` | Ese cajón no existe | Se cuenta desde 0 |
| `KeyError` | Ese nombre no está en el listín | Erratas y tildes |
| `ValueError` | La clase bien, lo de dentro mal | Comas decimales; cuántos datos repartes |
| `AttributeError` | Eso no sabe hacerlo | El nombre de la orden; ¿es `None`? |
| `ZeroDivisionError` | Reparto entre nadie | ¿Una lista vacía? |
| `SyntaxError` | No está bien escrito | Dos puntos, paréntesis, comillas; la línea de antes |
| `IndentationError` | El escalón está mal | Cuatro espacios |
| `ModuleNotFoundError` | Esa caja no está en el taller | ¿Instalada? ¿Es el Python del curso? |

| Escribes | Qué es |
|---|---|
| `import x`, `import x as y`, `from x import y` | Abrir una caja; con mote; una sola herramienta |
| `!… pip install x==1.2` | Traerla de la ferretería, en su versión exacta |
| `help(orden)` | La etiqueta del tarro |
| `objeto.dato` | Lo que tiene |
| `objeto.orden()` | Lo que sabe hacer |

---

## Ahora, abre el cuaderno

| Rato | Apartado del cuaderno | En esta carta |
|---|---|---|
| | ¿Te acuerdas? y los dos ayudantes | Recuadro del principio |
| 1 | 1. Leer los errores sin miedo | Partes 1 y 2 |
| 1 | 2. De la idea al programa | Parte 3 |
| 2 | 3. Bibliotecas | Parte 4 |
| 2 | 4. Objetos: el punto | Parte 5 |
| | Chuleta | Parte 6 |

Las celdas de errores fallan **a propósito**. Ejecútalas todas, aunque ya sepas qué va a salir. Quiero que veas tanto rojo en una tarde que deje de darte respeto.

La imagen para llevarte: vuelves al coche y hay un papel en el parabrisas. Puedes arrugarlo, enfadarte y arrancar. O puedes desdoblarlo y leer: «te has dejado las luces encendidas». Alguien se ha tomado la molestia.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La siguiente es la de P0.4, y tiene tres pacientes en la sala de espera. Uno grita, uno calla y uno susurra. Con lo de hoy sabrás curar al primero. Para los otros dos te enseñaré a hacer radiografías. Si algún error de la familia no te ha quedado claro, dime cuál, y le dedicamos un rato.
