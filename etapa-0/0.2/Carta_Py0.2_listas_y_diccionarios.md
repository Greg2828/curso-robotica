# Carta del cuaderno Py0.2

## El mueble y el listín

*Para leer antes de abrir `Py0.2_listas_y_diccionarios.ipynb`. Va después de la carta de P0.2.*

---

Querido nieto:

En la carta anterior usaste un mueble con cajones numerados para guardar un gesto. Lo usaste como se usa un coche de alquiler: arrancar, girar, frenar. Hoy levantamos el capó.

Es un cuaderno de Python, sin mano. Pero quiero que lo leas pensando en ella, porque lo que hay hoy dentro es **la forma que tiene la memoria de un robot**. Todo lo que tu mano aprenda en este curso lo aprenderá de listas. Y todo lo que sepas de ella lo buscarás en diccionarios.

Calcula tres cuartos de hora. Hay una parada a la mitad.

> **Lo que necesitas de antes**
>
> **De Py0.1:** *lo nuevo = lo de antes + un cambio*. Y las llaves de una *f-string*, que dicen «esto, resuélvelo».
>
> **De P0.2:** una lista es un mueble con cajones, y el número dice cuántos te saltas para llegar. Y la trampa: `=` no copia un mueble, copia el papelito que dice dónde está. Para construir otro mueble, `.copy()`.

---

## Parte 1 · El muro

Piensa en todo lo que ha pasado hoy desde que te has levantado. Seguro que lo recuerdas **en orden**: primero esto, luego aquello.

Y ahora piensa en el teléfono de tu madre. Eso no lo recuerdas en orden. No dices «es el cuarto teléfono que me aprendí». Vas directo: *madre → este número*.

Son dos maneras de recordar, y no se parecen en nada:

- Una **por orden**: qué vino después de qué.
- Otra **por nombre**: a quién pertenece cada cosa.

Un robot necesita las dos. Para recordar lo que ha vivido, el orden: «vi esto, hice esto, pasó esto». Para no perderse entre sus piezas, el nombre: «el tope del pulgar es 75».

El muro de hoy es que tiene **muchos** datos, y mil cajas sueltas son un caos. Python trae un mueble para cada manera de recordar: la **lista** y el **diccionario**. Antes de abrirlos, hay que saber qué clase de cosas se pueden meter dentro.

---

## Parte 2 · De qué está hecho cada dato

### 2.1 · Cinco clases

En una cocina no se trata igual un huevo que una sartén, aunque los dos estén encima de la mesa. Lo que puedes hacer con una cosa depende de **qué clase de cosa** es.

Los datos también tienen clase, que en Python se llama **tipo**. Si preguntas `type(60)`, te contesta `<class 'int'>`: «clase: int». Hoy hacen falta cinco:

| Tipo | Cómo lo llama Python | Ejemplos | Para qué sirve |
|---|---|---|---|
| Entero | `int` | `60`, `-15`, `0` | **Contar**: pasos, fotos, filas |
| Decimal | `float` | `59.1`, `0.002` | **Medir**: ángulos, segundos |
| Texto | `str` | `"pulgar"` | Nombres y mensajes |
| Verdadero o falso | `bool` | `True`, `False` | Contestar preguntas |
| Nada | `NoneType` | `None` | «No hay dato» |

Mira la diferencia entre los dos primeros, que parecen lo mismo. **Contar no es medir.** Tienes 3 hijos o tienes 4; nunca 3,2. Pero mides 1,74, o 1,743, o más fino si tienes con qué. Los pasos de simulador se cuentan. Los grados se miden.

### 2.2 · El honrado «no lo sé»

El último, `None`, parece inútil y es uno de los más valiosos.

Tú le preguntas a la cámara dónde está la yema, y la yema está tapada. ¿Qué debe contestar? Tiene que devolver algo. Podría decir «columna 0, fila 0», por decir algo. Y entonces tu robot iría, con toda su buena voluntad, a buscar el dedo a **la esquina de arriba a la izquierda**.

`None` es la respuesta decente: *no hay dato*. No es un cero. El cero es un sitio, una cantidad, una temperatura. `None` es la casilla en blanco.

Acuérdate de la mano de P0.2, que ante una postura desconocida contestaba «señalar» sin pestañear. Le faltaba esto. Un robot que confunde «no lo veo» con «está en la esquina» se equivoca con total seguridad, y **eso es lo que lo hace peligroso**, más que equivocarse.

### 2.3 · El mismo signo, dos trabajos

```python
print(60 + 1)        # 61
print("60" + "1")    # 601
```

Solo cambian las comillas. Con números, `+` suma. Con textos, pega. `"60"` no es sesenta: es el dibujo de un seis y el dibujo de un cero, uno al lado del otro. En pantalla se ven idénticos, y por eso este error es tan traicionero.

Y con la multiplicación, más sorpresa. `"59.1" * 2` no se queja: da `"59.159.1"`. Multiplicar un texto es **repetirlo**. Para Python tiene todo el sentido. Otro de esos errores que no avisan.

### 2.4 · Cambiar de clase

A veces te llega un número disfrazado de texto, por ejemplo desde un archivo. Hay tres órdenes para convertir:

```python
int(59.87)          # 59
float("2.5") + 1    # 3.5
str(60) + " grados" # "60 grados"
```

Ojo con la primera. `int(59.87)` da **59**, no 60. No redondea: **corta**. Le pasa la tijera por la coma y tira lo de la derecha. Para ir al más cercano está `round`.

*(El «Tu turno 1» es una lectura del sensor que ha llegado como texto, y hay que calcular su doble. Ya sabes lo que saldría si la doblas sin convertirla. El «Tu turno 2» pregunta de qué tipo es `8 / 2`; la respuesta está en una de las rarezas de la división que contamos en Py0.1.)*

### 2.5 · Verdadero vale uno

Por dentro, `True` cuenta como 1 y `False` como 0. Así que se pueden sumar:

```python
True + True + False    # 2
```

Parece una excentricidad. Pero piensa en lo que significa. Pasas lista en una clase: ¿ha venido Ana?, sí; ¿Bruno?, sí; ¿Carla?, no. Si cada «sí» vale 1 y cada «no» vale 0, **la suma es cuántos han venido**.

> **Sumar respuestas es contar cuántas son «sí».**

Así contaba la cámara los píxeles rojos. Le preguntaba a cada uno de los 172 800 «¿eres rojo?», y sumaba las respuestas. Salían 1510 síes. No hay más truco.

> **Para qué te servirá.** En el tema 3.5, una foto llegará a la red como enteros de 0 a 255 y habrá que convertirla en decimales antes de dársela. Y en el 3.11 aprenderás a diagnosticar redes enfermas; una de las enfermedades es justo que le llegaron números de 0 a 255 donde esperaba números pequeños.

---

## Parte 3 · El mueble, a fondo

### 3.1 · Una lista es el tiempo

Te voy a dar una manera de mirar las listas que no está en el cuaderno con todas las letras y que vale por todas las tablas: **una lista es una cosa detrás de otra, y eso es exactamente lo que es el tiempo.**

Un vídeo es una lista de fotos. Un movimiento es una lista de posturas. La vida de tu robot es una lista larguísima de «vi esto, hice esto, pasó esto». Aquella libreta de P0.1, con sus veinte apuntes de orden y fila, era una lista. Cuando en el tema 2.5 la mano se haga 2.000 fotos, será una lista. Cuando en la 5 tenga memoria de experiencias, otra.

Trabajaremos con una corta, las filas donde la cámara vio la yema a 0, 30, 60 y 90 grados:

```text
 filas:            [ 284 , 205 , 115 ,  61 ]
 posición:            0     1     2     3
 desde el final:     -4    -3    -2    -1
```

`filas[0]` es 284, `filas[-1]` es 61. Con los textos funciona igual, porque son ristras: `"indice"[0]` es `"i"`.

En el taller lo has visto mil veces sin fijarte. `punto[0]` es la columna de una yema y `punto[1]`, su fila. `fotos[-1]` es la última foto de un vídeo.

### 3.2 · Un mueble que crece

Un armario de verdad tiene los cajones que tiene. Este, no. Puede empezar vacío y crecer:

```python
fotos = []                            # un mueble sin cajones
fotos.append("foto 1")                # un cajón más, al final
fotos.append("foto 2")
fotos.extend(["foto 3", "foto 4"])    # los de otra lista, uno a uno
fotos = fotos + ["foto 5"]            # un mueble nuevo con los dos pegados
fotos[0] = "foto nueva"               # cambia lo que hay en el cajón 0
fotos.clear()                         # lo vacía
```

El cuaderno te lo enseña a cámara lenta. Míralo crecer.

`append` y `extend` se confunden siempre, así que imagínate una estantería y una caja de libros. `extend` abre la caja y coloca **los libros** uno a uno. `append` coge **la caja cerrada** y la pone en la estantería como si fuera un libro más. Si le das a `append` una lista de dos fotos, la lista entera ocupa un solo cajón.

El resto es para consultarlo cuando haga falta:

| Escribes | Qué hace |
|---|---|
| `lista * 3` | Una lista nueva que la repite tres veces |
| `lista.copy()` | Otro mueble igual |
| `lista.index(x)` | En qué cajón está `x` |
| `len(lista)` | Cuántos cajones tiene |
| `sum(lista)`, `max(lista)`, `min(lista)` | La suma, el mayor, el menor |
| `x in lista` | «¿Está `x`?». Contesta `True` o `False` |

### 3.3 · Un escalón: por qué `append` cambia la lista y `lower` no cambiaba el texto

En Py0.1 te repetí una regla: los métodos de un texto no lo cambian, devuelven otro, y si no lo guardas se pierde. `dedo = dedo.lower()`.

Con las listas es **al revés**. `fotos.append(x)` cambia el mueble, ahí mismo, y no devuelve nada. Hay que escribirlo a secas:

```python
fotos.append(x)            # bien
fotos = fotos.append(x)    # desastre
```

¿Por qué desastre? Léelo en dos tiempos, como siempre. Primero la derecha: añade `x` al mueble, y como resultado entrega… nada, `None`. Luego la izquierda: en la caja `fotos`, guarda `None`. **Acabas de tirar el papelito que decía dónde estaba el mueble.** El mueble tenía tu foto. Nadie sabe ya dónde está.

Pero ¿por qué dos reglas contrarias? ¿No podían ponerse de acuerdo? Tiene lógica si piensas en de qué está hecho cada uno:

- Un texto o un número están **grabados en piedra**. No puedes cambiarle una letra a una inscripción: tallas otra. Por eso `lower` te da una piedra nueva.
- Una lista es **un mueble**. Está hecho para meter y sacar cosas. Lo raro sería que cada vez que guardas un calcetín te construyeran otro armario.

Y es la misma razón por la que existe la trampa de los dos papelitos. Con las cosas de piedra da igual que haya dos etiquetas, porque nadie puede cambiarlas. Con las que se pueden cambiar por dentro (listas, diccionarios, fotos), importa muchísimo.

> **¿Se puede cambiar por dentro? Entonces cuidado con las copias, y no guardes lo que devuelve `append`.**

### 3.4 · Rebanadas

Muchas veces no quieres un cajón, sino un tramo. Las últimas diez fotos. La primera mitad de los datos. Los cuatro motores de un dedo. Se escribe con dos puntos, `lista[a:b]`, y se llama **rebanada**.

El cuaderno dice que va «desde la posición `a` hasta **antes** de la `b`». Es correcto y nadie se acuerda nunca de si entra o no entra. Quédate mejor con el dibujo: los números no señalan los trozos. **Señalan por dónde pasa el cuchillo.**

```text
 pan:         a     b     c     d     e     f
 cortes:   0     1     2     3     4     5     6

 letras[1:4]     └─────────────────┘                b, c, d
```

Cortas por el 1, cortas por el 4 y te llevas lo de en medio. Y ya no hay nada que recordar. ¿Cuántos trozos salen? 4 − 1 = 3.

Si te dejas uno sin escribir, es el extremo del pan: `letras[:2]` es desde el principio hasta el corte 2; `letras[3:]`, desde el corte 3 hasta el final.

Y un tercer número da el **salto**: `letras[::2]` coge uno sí y uno no. Con él se dibujaba la rejilla de la lupa, en P0.1: una raya cada tantos píxeles.

Aquí hay una diferencia que conviene saber, porque despista. Si pides **un cajón** que no existe, `letras[9]`, Python se para con un `IndexError`. Pero si pides **una rebanada** que se sale, `letras[4:100]`, no se queja: te da lo que haya. Es como cortar pan. Si el cuchillo cae fuera, simplemente no corta.

*(El «Tu turno 5» es sacar los motores del corazón, que son del 4 al 7. Dibuja los cortes antes de escribir los números.)*

### 3.5 · El puño, en una línea

Con lo que tienes, el puño que en P0.2 ocupaba cuatro líneas cabe en una:

```python
puno = [90, 0, 80, 50] * 3 + [10, 80, 40, 40]
```

De dentro hacia fuera: los cuatro números de un dedo, repetidos tres veces, son los doce de los dedos largos. Y pegados detrás, los cuatro del pulgar. Dieciséis.

`puno[4]` es el nudillo del corazón. `puno[8:12]`, los cuatro del anular: cortas por el 8 y cortas por el 12.

### 3.6 · Muebles dentro de muebles

```python
medidas = [[0, 284], [30, 205], [60, 115], [90, 61]]   # parejas [orden, fila]
```

Una lista cuyos cajones contienen listas. Para sacar algo se leen los corchetes **de izquierda a derecha**, abriendo uno cada vez:

```text
   medidas[1][1]
   medidas[1]        →  [30, 205]       abro el cajón 1: dentro hay otro mueblecito
            [1]      →  205             y de ese, el cajón 1
```

Esto es una **tabla**: cada mueblecito es una fila. Y una foto es esto mismo a lo grande, una lista de filas, y cada fila, una lista de piedrecitas.

### 3.7 · La trampa, a cámara lenta

El cuaderno vuelve a la trampa de los dos papelitos, y esta vez te deja verla ocurrir:

```python
%%camara_lenta
original = [90, 0, 80]
otra = original
otra[0] = 5
copia = original.copy()
copia[1] = 77
```

Fíjate en el paso 3. Solo tocas `otra`, y en la tabla se ponen amarillas **las dos**. En el paso 5 tocas `copia` y solo se enciende ella.

```text
   original ──┐
              ├──►  [5, 0, 80]          un mueble, dos papelitos
   otra ──────┘
   copia ────────►  [5, 77, 80]         otro mueble
```

La orden `marcar`, la que pinta cruces blancas en las fotos, empieza haciendo una copia por esto. Si no, estropearía la foto original, y la siguiente vez que la mano la mirase vería una cruz donde había una yema.

*(El «Tu turno 4» es copiar el puño y estirar el índice. Tiene dos comprobaciones: la segunda mira si has estropeado el original.)*

> **Buen sitio para parar.** Es el fin del rato 1 del cuaderno.

---

## Parte 4 · Repartir

### 4.1 · Cada cosa a su caja, de un golpe

Muchas órdenes devuelven varias cosas juntas. La cámara, por ejemplo, devuelve dos números, columna y fila. Podrías ir sacándolos con `punto[0]` y `punto[1]`, y a la tercera línea ya no sabrías cuál era cuál. Hay una manera más limpia:

```python
punto = [336, 284]
c, f = punto
```

```text
   c , f = [336, 284]
   │   │     │    │
   │   └─────│────┘
   └─────────┘
```

El primero a la primera caja, el segundo a la segunda. Se llama **desempaquetar**, como cuando sacas la compra: la leche a la nevera, el pan a la panera. Tiene que haber tantas cajas como datos. Si sobra o falta alguna, se para.

A partir de ahí, en lugar de `punto[1]` escribes `f`, que se entiende sola.

Con la misma idea se estrenan varias cajas a la vez. Al empezar a grabar el rebote, el taller hace esto:

```python
tiempos, angulos, filas = [], [], []
```

Tres libretas en blanco, una para cada cosa que va a apuntar. Son tres muebles distintos: hay tres `[]` escritos.

*(El «Tu turno 6» trae un punto guardado al revés, primero la fila. Al desempaquetar, mira qué viene primero en la lista, no qué te gustaría que viniera.)*

### 4.2 · Las tuplas: una lista precintada

A veces verás datos entre paréntesis en lugar de corchetes: `(-120, 50)`. Es una **tupla**. Se lee, se consulta y se reparte igual que una lista, pero **no se puede cambiar** una vez hecha. Un mueble precintado.

¿Para qué querría uno eso? Para lo que no debe cambiar. La forma de una foto, `(360, 480, 3)`, es una tupla. Nadie debería poder decir «ahora tiene 361 filas» escribiendo un número encima.

> **Para qué te servirá.** En el tema 2.4, un punto del espacio serán tres números, `x, y, z = posicion`, y su sitio en la foto, dos, `c, f = pixel`. En el 5.3, el mundo contestará a la mano con varias cosas de golpe (lo que ve, la nota del paso, si ha terminado), y las recogerás en una línea.

---

## Parte 5 · El listín: datos con nombre

### 5.1 · Buscar por nombre

Quieres saber el ángulo máximo del pulgar. Con una lista:

```python
topes = [90, 90, 90, 75]
topes[3]
```

Funciona. Pero ¿quién se acuerda de que el pulgar es el 3? Tú, hoy. Dentro de un mes, nadie.

El otro mueble de Python no tiene números en los cajones. Tiene **nombres**:

```python
TOPES = {"indice": 90, "corazon": 90, "anular": 90, "pulgar": 75}
TOPES["pulgar"]     # 75
```

Es un **diccionario**, y el nombre es buenísimo. En uno de papel no buscas «la palabra número 4.812». Buscas *zapato* y lees lo que pone al lado. O piensa en un listín de teléfonos: buscas por la persona, y te da el número.

Se escribe entre **llaves**, con parejas separadas por comas. Lo de la izquierda de los dos puntos es la **clave**, por lo que buscas. Lo de la derecha, el **valor**, lo que encuentras.

```text
 lista:          posición       0         1         2         3
                 dato          90        90        90        75

 diccionario:    clave      "indice"  "corazon"  "anular"  "pulgar"
                 valor         90        90        90        75
```

Un aviso sobre las llaves: en una *f-string* también salían, y hacían otra cosa. Allí iban dentro de un texto. Aquí van solas.

### 5.2 · Un intérprete en la mesa

El taller de P0.1 tiene cinco diccionarios, y todos hacen lo mismo: coger el nombre de un dedo y traducirlo a otra cosa.

| Diccionario | Traduce el dedo a… | Ejemplo |
|---|---|---|
| `COLORES` | El color de su pegatina | `COLORES["indice"]` → `[1.0, 0.05, 0.05]` |
| `YEMAS` | El nombre de su yema en MuJoCo | `YEMAS["indice"]` → `"if_tip"` |
| `MOTORES` | El nombre de su motor en MuJoCo | `MOTORES["indice"]` → `"if_mcp"` |
| `TOPES` | El ángulo máximo | `TOPES["pulgar"]` → `75` |
| `NOMBRES_BONITOS` | Su nombre con tilde | `NOMBRES_BONITOS["indice"]` → `"índice"` |

Para MuJoCo, el motor se llama `if_mcp`. Son siglas en inglés: *index finger*, dedo índice, y el nombre médico del nudillo. Sin el diccionario, tendrías que hablar tú el idioma de la máquina. Con él, escribes `mover("indice", 60)` y **la traducción la hace el listín**. Tú hablas tu idioma, ella el suyo, y en medio alguien traduce.

### 5.3 · Preguntar, añadir y seguir abriendo

```python
"anular" in colores                     # ¿está esa clave? True o False
colores["anular"] = [0.9, 0.05, 0.9]    # la añade, o la cambia si ya estaba
colores["indice"][0]                    # primero el listín, luego el mueble
```

La primera es la que usa `mover` para comprobar que el dedo que escribes existe. Fíjate en que `in` pregunta por las **claves**, no por los valores: busca en los nombres del listín, no en los teléfonos.

La tercera encadena, y ya sabes leerla, de izquierda a derecha. `colores["indice"]` da una lista, `[1.0, 0.05, 0.05]`, y de esa lista, el cajón 0: el rojo.

Si pides una clave que no existe, Python se para con un `KeyError`, «no tengo esa clave». Es el hermano del `IndexError`.

Verás también una escritura rara, `dict(color="white", lw=1.5)`. Es otra forma de escribir `{"color": "white", "lw": 1.5}`. Lo mismo con otro traje.

### 5.4 · Con comillas y sin comillas, por última vez

El «Tu turno 7» esconde la confusión que más se repite con los diccionarios, así que la adelanto. Tienes esto:

```python
dedo = "anular"
```

¿Qué diferencia hay entre `MOTORES["dedo"]` y `MOTORES[dedo]`?

- Con comillas, buscas en el listín a alguien que se llame **«dedo»**. No hay nadie. `KeyError`.
- Sin comillas, Python va primero a la caja `dedo`, encuentra dentro `"anular"`, y busca a **«anular»**.

Con comillas, tal cual. Sin comillas, lo que haya dentro. Es la misma regla del primer `print` de tu vida, y sigue mandando.

> **Para qué te servirá.** En el tema 2.1, las 16 articulaciones tendrán su nombre, su motor y sus límites. En la etapa 4, las cuatro yemas tendrán tacto, y consultarás cada una por el nombre del dedo. Y en el 5.8, para comparar entrenamientos sin engañarte, guardarás sus ajustes en un diccionario: `{"paso": 0.0003, "intentos": 5000}`.

---

## Parte 6 · ¿Lista o diccionario?

La pregunta que decide es siempre la misma: **¿cómo voy a buscarlo?**

| Si lo buscarás… | Usa | Ejemplo |
|---|---|---|
| Por orden: el primero, el último, los diez siguientes | Lista | Las fotos de un vídeo |
| Por nombre | Diccionario | El tope de cada dedo |

Y se combinan. La memoria de un robot que aprende por demostración, en el tema 10.1, será una **lista** de instantes, porque pasan uno detrás de otro; y cada instante será un **diccionario**, con su foto, su postura y su orden, cada cosa por su nombre. El tiempo, en una lista. Lo que hay en cada momento, en un listín.

### Dónde se rompe

| Escribes | Pasa | Por qué |
|---|---|---|
| `filas[4]` con 4 datos | `IndexError` | El último es el 3 |
| `filas[2:100]` | Te da lo que hay, sin avisar | El cuchillo cae fuera del pan |
| `TOPES["menique"]` | `KeyError` | No hay nadie con ese nombre |
| `fotos = fotos.append(x)` | La caja se queda con `None` | Has guardado lo que devuelve, que es nada |
| `otra = original` y tocar `otra` | Cambian las dos | Un mueble, dos papelitos |
| `"59.1" * 2` | `"59.159.1"` | Era un texto, no un número |

Cuatro de los seis **no avisan**. Ya sabes cuáles son los malos.

---

## Parte 7 · Lo que te llevas

| Escribes | Se lee | Parte |
|---|---|---|
| `int`, `float`, `str`, `bool`, `None` | Contar, medir, escribir, contestar, «no lo sé» | 2 |
| `lista[0]`, `lista[-1]`, `lista[1:3]` | El primero, el último, un trozo entre dos cortes | 3 |
| `.append(x)`, `.extend(otra)`, `.index(x)`, `.clear()` | Añade uno, añade varios, ¿dónde está?, vacía | 3 |
| `len(lista)`, `sum(lista)`, `x in lista` | Cuántos, la suma, ¿está? | 3 |
| `[0] * 16`, `lista.copy()` | Repetir; construir otro mueble igual | 3 |
| `c, f = punto` | Cada cosa a su caja | 4 |
| `{"clave": valor}`, `d["clave"]`, `d.items()` | Un listín, una consulta, todas sus parejas | 5 |

La última orden, `.items()`, sale en la chuleta del cuaderno sin que se haya explicado: da todas las parejas del listín, clave y valor, para repasarlas una a una. La usarás de verdad en Py0.3, cuando aprendas a repetir.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? | Recuadro del principio |
| Los dos ayudantes | Los de Py0.1: el corrector y la cámara lenta |
| 1. Tipos de datos | Parte 2 |
| 2. Listas: muchos datos en una caja | Parte 3 |
| 3. Repartir una lista en varias cajas | Parte 4 |
| 4. Diccionarios: datos con nombre | Parte 5 |
| Chuleta | Parte 7 |

La imagen para llevarte son dos muebles, uno al lado del otro. En el primero, los cajones llevan números y cuentan una historia: primero esto, después esto. En el segundo llevan nombres, y no cuentan nada: contestan. Un robot que aprende necesita los dos. Y tú, si lo piensas, también.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La siguiente es la de C0.2. Trata de los números de siempre, los del colegio, y te aseguro que hay ahí dos o tres cosas que nadie te contó. Por ejemplo, por qué menos por menos da más. Si hoy te has perdido en algún sitio, dime en qué frase.
