# Carta del cuaderno P0.3

## Repetir, decidir y poner nombre

*Para leer antes de abrir `P0.3_coreografia_y_buscador.ipynb`. Necesitas las cartas de los temas 0.1 y 0.2.*

---

Querido nieto:

Desde el primer día, la cámara ha encontrado las yemas con un buscador que alguien había escrito por ti. Te conté cómo pensaba: se queda con los píxeles rojos y calcula el punto medio. Hoy lo escribes tú.

Quiero que calibres lo que significa esa frase. Vas a escribir un programa que recibe una foto y contesta **dónde está una cosa**. Eso tiene nombre, visión por ordenador, y hay gente que lo estudia durante años. El tuyo será pequeño y lento. Y dará exactamente la misma respuesta que el del curso.

Para llegar hacen falta tres palabras nuevas: `for`, `if` y `def`. Repetir, decidir y poner nombre. No hay más. Cualquier programa que hayas usado en tu vida, el del cajero, el del móvil, el que lleva un robot, está hecho de esas tres piezas apiladas.

Calcula algo más de una hora, en dos ratos. El corte bueno está al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De Py0.1:** *lo nuevo = lo de antes + un cambio*. Y que las líneas largas se leen de dentro hacia fuera.
>
> **De P0.2 y Py0.2:** una lista es un mueble con cajones; el primero es el 0 y, si hay 16, el último es el 15. En una foto se pide primero la fila y después la columna. `None` es la manera honrada de decir «no hay dato».
>
> **De P0.1:** un píxel es rojo si tiene bastante rojo y ese rojo es más del triple que el verde y más del triple que el azul. El centro de una mancha es la media de sus columnas y la media de sus filas.

---

## Parte 1 · El muro

Tu foto tiene 172 800 piedrecitas. Hay que preguntarle a cada una si es roja.

Con lo que sabes hasta hoy, eso serían 172 800 líneas de código, casi iguales. Si tardaras un segundo en escribir cada una, sin dormir, sin comer y sin equivocarte, acabarías dentro de **cuarenta y ocho horas**. Dos días enteros. Para una foto. Y en el vídeo de la mano hay veinticinco cada segundo.

Y no es solo la cantidad. A cada piedrecita hay que hacerle una pregunta, y **hacer una cosa u otra según conteste**. Todavía no sabes decirle eso a tu ayudante. Tus programas van en línea recta: hacen la primera orden, la segunda, la tercera, y se acaban.

> ¿Cómo se le dice al ordenador «haz esto con cada uno», «pero solo si…», sin escribirlo todo?

---

## Parte 2 · Lo que vas a saber hacer

El cuaderno empieza enseñándote el final. La mano baila cinco posturas seguidas y unas cruces blancas persiguen a cada yema mientras se mueve.

Fíjate en un detalle: al cerrar el puño, las cruces del corazón y del anular **desaparecen**. Y vuelven solas cuando los dedos salen. Es la oclusión de P0.2. El buscador mira cada foto y, si no ve la yema, no se inventa nada.

Esa demostración tiene dos piezas: algo que encadena posturas y algo que pone cruces. Al acabar el cuaderno sabrás escribir las dos.

---

## Parte 3 · Repetir

### 3.1 · El sello

Tienes un montón de cartas y un sello. ¿Qué instrucciones le darías a alguien para que las selle todas?

No le dirías «sella la primera, sella la segunda, sella la tercera…». Le dirías: **«para cada carta del montón, séllala»**. Una frase. Y vale para diez cartas y para diez mil.

En Python esa frase se escribe así:

```python
dedos = ["indice", "corazon", "anular", "pulgar"]
for dedo in dedos:
    print("Este dedo se llama", dedo)
```

Léela en voz alta: «**para cada** *dedo* **de** *dedos*, escribe…». A esto se le llama **bucle**.

### 3.2 · La caja que se rellena sola

Hay algo en esa línea que suele quedarse a medias: ¿qué es `dedo`, en singular? Nadie lo ha creado. No hay ningún `dedo = …`.

Lo crea el propio `for`. Es una caja, como las de siempre, y el bucle **mete en ella el dato que toca antes de cada vuelta**. Es la mano que coge la carta siguiente del montón y te la pone delante.

| Vuelta | Qué mete en `dedo` | Qué hace |
|---|---|---|
| 1.ª | `"indice"` | Escribe «Este dedo se llama indice» |
| 2.ª | `"corazon"` | Escribe «Este dedo se llama corazon» |
| 3.ª | `"anular"` | … |
| 4.ª | `"pulgar"` | … |
| | no quedan cartas | Se acaba |

La línea de dentro es siempre la misma. Lo que cambia es lo que hay en la caja. ¿Te suena? Es la pizarra del cocinero: la misma línea, distinto resultado.

El nombre lo eliges tú. Por costumbre se usa el singular de la lista, porque se lee mejor: `for foto in fotos`, `for angulo in angulos`.

### 3.3 · Los dos puntos y el escalón

Dos detalles de escritura que en Python no son manías, sino **gramática**.

**Los dos puntos.** La línea del `for` termina en `:`. Es lo que haces al escribir una lista de la compra: «Comprar:», y debajo, las cosas.

**El escalón.** Lo que se repite va metido hacia la derecha, cuatro espacios. Se llama **sangrado**, y dice **qué está dentro del bucle y qué está fuera**. Lo que está dentro se hace en cada vuelta. Lo primero que vuelve a la izquierda ya no se repite.

```text
   for carta in monton:         ← para cada carta:
       sellarla                 ←    dentro: se hace con cada una
       dejarla en la bandeja    ←    dentro: también
   irse a casa                  ← fuera: una sola vez, al final
```

Si metieras «irse a casa» en el escalón, te irías a casa después de cada carta. Cuatro espacios cambian el programa entero.

El cuaderno provoca los dos olvidos para que les veas la cara:

- `SyntaxError: expected ':'` → «Esperaba dos puntos».
- `IndentationError: expected an indented block` → «Esperaba un bloque metido hacia dentro». No sabe qué querías repetir.

### 3.4 · Repetir un número de veces

A veces no hay montón de cartas: solo quieres hacer algo cinco veces. Entonces fabricas un montón de números con `range(5)`, que da 0, 1, 2, 3 y 4.

Son **cinco**, y empieza en **cero**. Es la costumbre de los cajones, y aquí se ve para qué sirve. Una postura tiene 16 huecos, del 0 al 15, y `range(16)` da justo esos números. Encajan sin sumar ni restar nada:

```python
for i in range(16):
    print("Posición", i, "→", NOMBRES[i], ":", victoria[i], "grados")
```

En cada vuelta, `i` es un número de cajón. Con ese mismo número abres **dos muebles a la vez**: el de los nombres y el de la postura. En la vuelta 5 sale «corazón lado» de uno y 15 del otro.

Ahí está la diferencia entre las dos maneras de repetir. `for angulo in victoria` te da **lo que hay** en cada cajón. `for i in range(16)` te da **el número** del cajón, y tú abres los que quieras. Si solo te interesa el dato, usa la primera. Si necesitas mirar en varios muebles por el mismo sitio, la segunda.

### 3.5 · La hucha

Vamos con el truco que lo sostiene todo. ¿Cuántos grados suman las 16 órdenes de la victoria?

Haz lo que harías con un bote de monedas de un amigo que tiene deudas: coges una hucha vacía, vas echando, y al final miras cuánto hay.

```python
total = 0
for angulo in victoria:
    total = total + angulo
print("Suma de las 16 órdenes:", total)
```

Tres sitios, y cada uno es importante:

- **Antes** del bucle, la hucha vacía. Una sola vez.
- **Dentro**, echar una moneda. En cada vuelta.
- **Después**, mirar cuánto hay. Una sola vez.

La línea de dentro es una vieja amiga: *lo nuevo = lo de antes + un cambio*. Sigue el contenido de la hucha con el dedo:

```text
 moneda:      0  −15   0    0    0   15   0   0   90   0   80   50   10   80   40   40
 en la hucha: 0  −15  −15  −15  −15   0   0   0   90  90  170  220  230  310  350  390
```

A la segunda moneda debes 15. A la sexta, estás en paz. Al final hay 390. Repartidos entre 16 motores, 24,4 grados de media.

A esto se le llama **acumular**. No lo pierdas de vista, porque dentro de un rato tu buscador hará exactamente esto, echando en la hucha filas y columnas.

*(El «Tu turno 1» es calcular la media de cuatro filas. Hay que poner dos líneas: una dentro del bucle y otra fuera. Pregúntate de cada una si se hace en cada vuelta o solo al final, y sabrás cuántos espacios lleva delante.)*

### 3.6 · La coreografía

Ahora el bucle mueve la mano. Hay tres órdenes para rodar: `empezar_rodaje()`, `ir_a(postura, segundos)` y `ver_rodaje()`.

```python
mi_baile = [puno, senalar, victoria, abierta]

empezar_rodaje()
for postura in mi_baile:
    ir_a(postura, 1)
ver_rodaje()
```

Léelo como el de las cartas. Empieza a rodar. Para cada postura del baile, ve a ella y graba un segundo. Enséñame el rodaje.

Si mañana quieres un baile de treinta posturas, **el bucle no cambia**. Solo alargas la lista. El programa y los datos se han separado: por un lado, *qué hay que bailar*; por otro, *cómo se baila*. Es una de las ideas más productivas que existen.

---

## Parte 4 · Decidir

### 4.1 · Preguntas de sí o no

Tu ayudante sabe comparar, y contesta con dos palabras: `True`, verdadero, y `False`, falso.

| Escribes | Pregunta | Ejemplo que da `True` |
|---|---|---|
| `>` | ¿mayor que? | `5 > 3` |
| `<` | ¿menor que? | `3 < 5` |
| `>=` | ¿mayor o igual? | `5 >= 5` |
| `<=` | ¿menor o igual? | `3 <= 5` |
| `==` | ¿igual a? | `60 == 60` |
| `!=` | ¿distinto de? | `60 != 59.1` |

Un truco para no confundir `<` y `>`: la boca se abre siempre hacia el más grande, como un cocodrilo con hambre. Y otra vez lo de siempre: con **un** igual guardas, con **dos** preguntas.

### 4.2 · El cruce

Con una pregunta ya se puede hacer un cruce de caminos:

```python
if medido < 60:
    print("El índice se ha quedado corto")
else:
    print("El índice ha llegado o se ha pasado")
```

`if` es «si». `else`, «si no». Dos puntos y escalón, como en el bucle. El programa llega al cruce, hace la pregunta y toma **uno** de los dos caminos. El otro, ni lo pisa.

Hasta hoy todas las líneas que escribías se ejecutaban. Desde hoy hay líneas que a lo mejor no se ejecutan nunca. Tus programas ya no son una carretera recta.

### 4.3 · Varias preguntas a la vez

La regla del rojo tiene tres condiciones. Se juntan con `and`, «y»:

```python
if rojo > 100 and verde * 3 < rojo and azul * 3 < rojo:
```

Con `and` tienen que cumplirse **todas**. Es el portero que pide la entrada **y** el carné. Con `or`, «o», basta con **una**: el que deja pasar con entrada **o** con invitación.

¿Y si te equivocas y pones `or` en la regla del rojo? Lo hiciste tú mismo, casi, en la carta de P0.1: con solo «mucho rojo» pasaba la palma gris entera. Cada `and` que añades deja pasar a menos. Cada `or`, a más.

El cuaderno la prueba con tres píxeles de verdad: `[255, 19, 19]`, el centro de la yema, pasa; `[192, 10, 10]`, su borde en sombra, pasa; `[51, 76, 102]`, el suelo, no.

### 4.4 · Más de dos caminos, y por qué el orden importa

Si hay más de dos casos, se encadenan con `elif`, abreviatura de *else if*: «si no, y si…».

```python
if es rojo:        → yema del índice
elif es verde:     → yema del corazón
else:              → otra cosa
```

Python prueba **en orden** y se queda con **la primera** que se cumpla. Las demás no las mira. Eso tiene una consecuencia que el cuaderno menciona y conviene ver con un ejemplo. Quieres avisar según el calor de un motor:

```text
   si pasa de 40 grados:       «templado»
   si no, si pasa de 80:       «¡peligro!»
```

El motor está a 95. ¿Qué dice? «Templado». Se ha quedado con la primera, que se cumple, y nunca ha llegado a la segunda. Con las mismas dos preguntas en el otro orden, funciona. **En una cadena de `elif`, primero lo más exigente.**

### 4.5 · Decidir dentro de repetir

Ahora las dos herramientas juntas, que es donde empieza la magia. ¿Cuántos motores de la victoria se quedan a más de 1 grado de lo que se les pidió?

```text
lejos = 0                                  ← una vez, antes: el contador a cero
for i in range(16):                        ← 16 vueltas
    diferencia = ...                       ←   en cada vuelta: mide
    if diferencia > 1:                     ←   en cada vuelta: pregunta
        print(...)                         ←     solo si es que sí
        lejos = lejos + 1                  ←     solo si es que sí
print("Motores a más de 1 grado:", lejos)  ← una vez, después
```

Mira los escalones. Hay dos, y se leen como una escalera: lo que está en el segundo está **dentro del `if`, que está dentro del `for`**. Con solo mirar la forma del texto, sin leer las palabras, ya sabes qué manda sobre qué.

Son 2 motores de 16: los nudillos del índice y del corazón, los dos dedos estirados. Un dedo estirado tira hacia abajo de su nudillo más que uno encogido, igual que una escoba cansa más con el brazo extendido.

Este dibujo (un contador a cero, un bucle, una pregunta y un «más uno») lo vas a ver en **todos** los hitos del curso. Es la hucha, pero solo echa moneda si la respuesta es que sí.

*(El «Tu turno 2» es ese mismo dibujo con otra pregunta: cuántas órdenes de la victoria son negativas.)*

---

## Parte 5 · Poner nombre

### 5.1 · Una receta

Llevas días usando `mover`, `poner`, `foto`. No sabes qué hay dentro y te da igual: dices el nombre y ocurre. Alguien escribió una vez los pasos y les puso nombre.

Se hace con `def`, de *define*:

```python
def presentar(dedo):
    print("Hola, soy el", dedo)
```

Es escribir una receta en una ficha. Y aquí hay un escalón que despista a todo el mundo: al ejecutar esta celda, **no pasa nada**. Ni un saludo. Es normal. Escribir la receta del cocido no llena la cazuela.

Para cocinar hay que **llamarla**, por su nombre y con paréntesis:

```python
presentar("pulgar")
presentar("anular")
```

Ahora sí. Y `dedo`, en la receta, ¿qué es? Es un hueco. La ficha dice «saluda a ___». Cuando llamas a `presentar("pulgar")`, el hueco se rellena con «pulgar» y se siguen los pasos. A ese hueco se le llama **parámetro**. En el `for`, la caja la rellenaba el bucle; aquí la rellenas tú al llamar.

### 5.2 · Decirlo o darlo

Hay recetas que hacen algo, y recetas que **te dan** algo. La diferencia está en una palabra, `return`, «devuelve».

Preguntas el precio en un bar. El camarero puede **decírtelo** en voz alta: «cuatro con cincuenta». Lo has oído, pero no tienes nada en la mano. O puede darte **el tique**. Con el tique sí puedes hacer cosas: guardarlo, sumarlo con otros, reclamar.

- `print` lo dice en voz alta.
- `return` te da el tique.

```python
def es_rojo(rojo, verde, azul):
    return rojo > 100 and verde * 3 < rojo and azul * 3 < rojo

respuesta = es_rojo(255, 19, 19)
```

Lo que hay detrás del `return` es una pregunta. Python la contesta, sale `True`, y ese `True` es lo que se entrega y acaba en la caja `respuesta`. No hacía falta un `if`: la respuesta ya es el dato que queremos.

### 5.3 · La receta de los cuatro colores

La función grande del cuaderno coge un píxel y dice **de qué yema es**:

```python
def de_que_yema_es(rojo, verde, azul):
    if rojo > 100 and verde * 3 < rojo and azul * 3 < rojo:
        return "indice"
    if verde > 100 and rojo * 2 < verde and azul * 2 < verde:
        return "corazon"
    if rojo > 100 and azul * 3 > rojo * 2 and verde * 3 < rojo:
        return "anular"
    if rojo > 100 and verde * 3 > rojo * 2 and azul * 3 < rojo:
        return "pulgar"
    return None
```

Tradúcela con lo que sabes de lámparas, de la carta de C0.2:

| Yema | En palabras |
|---|---|
| índice, roja | Mucho rojo; el verde y el azul, menos de un tercio de ese rojo |
| corazón, verde | Mucho verde; el rojo y el azul, menos de la mitad de ese verde |
| anular, magenta | Mucho rojo, casi otro tanto de azul (más de dos tercios), y muy poco verde |
| pulgar, amarilla | Mucho rojo, casi otro tanto de verde (más de dos tercios), y muy poco azul |
| ninguna | `None` |

`azul * 3 > rojo * 2` parece un acertijo y dice «el azul es más de dos tercios del rojo». Compruébalo con un píxel magenta de verdad, `255, 18, 255`: 255 × 3 = 765, y 255 × 2 = 510. 765 es mayor. Pasa.

¿Y por qué aquí no hay `elif`? Porque en cuanto una función llega a un `return`, **se acaba**. Entrega el tique y se marcha. Si el píxel es rojo, dice «indice» y no mira nada más. Solo si no se cumple ninguna de las cuatro llega viva a la última línea y contesta `None`.

*(El «Tu turno 3» es la pregunta de todos los hitos: ¿está el sensor a menos de 3 grados de la orden? Una resta, un `abs` y una comparación, detrás de un `return`. El corrector la prueba con un dedo que se pasa y con uno que se queda corto, y por eso hace falta el `abs`.)*

> **Buen sitio para parar.** Ya tienes las tres piezas: `for`, `if` y `def`. En la segunda mitad las montamos.

---

## Parte 6 · Tu buscador

### 6.1 · Primero, a mano y en pequeño

Antes de la foto grande, una de juguete. Cuatro filas y cinco columnas. La `R` es un píxel rojo; el punto, fondo:

```text
              columna
              0  1  2  3  4
   fila 0     .  .  .  .  .
   fila 1     .  R  R  .  .
   fila 2     .  R  R  R  .
   fila 3     .  .  .  .  .
```

¿Dónde está el centro de la mancha? Coge un papel y tres huchas: una para las columnas, otra para las filas y otra para contar. Ahora recorre la foto **como se lee un libro**: la primera línea entera de izquierda a derecha, luego la segunda, luego la tercera. En cada casilla, una pregunta: ¿es roja? Si no, sigues. Si sí, echas su columna en la primera hucha, su fila en la segunda y un uno en la tercera.

| Encuentras una R en | Hucha de columnas | Hucha de filas | Cuántas |
|---|---|---|---|
| fila 1, columna 1 | 1 | 1 | 1 |
| fila 1, columna 2 | 3 | 2 | 2 |
| fila 2, columna 1 | 4 | 4 | 3 |
| fila 2, columna 2 | 6 | 6 | 4 |
| fila 2, columna 3 | 9 | 8 | 5 |

Has mirado 20 casillas y has encontrado 5. Ahora, a repartir: 9 / 5 = 1,8 y 8 / 5 = 1,6. El centro está en la columna 1,8 y la fila 1,6. Redondeado, columna 2, fila 2. Míralo en el dibujo: justo en medio de la mancha, un poco hacia el lado donde hay más.

**Ya está. Eso es el buscador.** Lo acabas de ejecutar tú, con un lápiz. Ahora solo falta contárselo al ayudante.

### 6.2 · Leer un renglón

El cuaderno empieza por una sola fila, la 284, donde ya sabíamos que estaba la yema:

```python
fila = 284
rojos = 0
for columna in range(480):
    pixel = foto_abierta[fila, columna]
    if de_que_yema_es(int(pixel[0]), int(pixel[1]), int(pixel[2])) == "indice":
        rojos = rojos + 1
```

La fila se queda quieta y la columna va de 0 a 479. Es el contador de la Parte 4 con otra pregunta. Encuentra **43** píxeles rojos, seguidos, de la columna 316 a la 358: el ancho de la yema a esa altura.

La línea larga del medio se lee de dentro hacia fuera. `pixel[0]`, `pixel[1]` y `pixel[2]` son su rojo, su verde y su azul. Cada uno va dentro de `int(…)`, que lo saca de su cajita de 0 a 255 y lo pone en una caja normal. ¿Para qué? Para no caer en la trampa del cuentakilómetros de C0.2: `verde * 3` puede pasar de 255 con facilidad, y en la cajita daría la vuelta. Los tres números entran en la receta, la receta contesta un nombre, y se compara con `"indice"`.

### 6.3 · Leer la página entera

Para leer la página entera, haces lo del renglón **con cada renglón**. Un bucle dentro de otro:

```python
for fila in range(360):
    for columna in range(480):
        …
```

Es un reloj. Por cada hora, el minutero da la vuelta completa. Por cada fila, la columna recorre las 480. Cuando el de dentro termina, el de fuera avanza **uno**, y el de dentro vuelve a empezar desde cero.

360 × 480 = 172 800 preguntas. Las cuarenta y ocho horas de la Parte 1, en cinco líneas. El resultado es 1510 píxeles rojos, los mismos que contaba `que_ve` en P0.2.

![Tres pasos: la fila 284 marcada en la foto; la foto convertida en síes y noes, con una única mancha blanca; y la mancha ampliada con una cruz en su centro](imagenes/P0.3_el_buscador.png)

Mira la imagen del medio, porque es lo que «ve» tu programa después de preguntar. La mano ha desaparecido. El suelo, el pulgar, la palma, todo es «no». Solo queda una mancha de «sí». **Ver, para este programa, ha sido tirar casi todo.**

### 6.4 · Las tres huchas

Queda calcular el centro. Es la mesa de juguete, tal cual: tres huchas a cero antes de los bucles, y dentro del `if`, echar en cada una. Es el «Tu turno 4», y te toca a ti.

Fíjate en los escalones: esas líneas van **dentro del `if`**, que está dentro de un `for`, que está dentro de otro `for`. Tres escalones. Si las pusieras en el segundo, sumarías también las columnas del suelo, y el centro te saldría en mitad de la foto.

La división va fuera de todo, al final. Solo se reparte cuando ya se ha contado todo.

El corrector compara tu respuesta con la del buscador del curso. El día que salga ese ✔, guarda la celda. Es tu primer programa de visión.

### 6.5 · Ponerle nombre

Ese código encuentra **la yema roja** en **esa foto**. Para que sirva con cualquiera, se mete en una receta con dos huecos: `mi_buscador(imagen, dedo)`.

Al hacerlo aparece el fallo más típico de este paso, y te lo adelanto. Dentro hay una comparación con `"indice"`. Si la dejas así, pedirás el pulgar y te contestará dónde está el índice. **Todo lo que antes estaba fijo y ahora tiene que cambiar, hay que cambiarlo por el nombre del hueco.** Repasa el código preguntándote de cada valor: ¿esto es siempre así, o depende de lo que me pidan?

Y se añade una prudencia: si encuentra **menos de 5** píxeles, contesta `None`. Tan pocos pueden ser una mota, no una yema. Esa línea, además, evita un accidente. Si no hubiera ninguno, la división sería entre cero, y eso no lo sabe hacer ni Python ni nadie: ¿cuánto toca a cada uno si no hay nadie? Sale `ZeroDivisionError`.

*(Es el «Tu turno 5». Los tres puntos están en medio de tres líneas: qué se busca, cuándo rendirse y qué se entrega. Se prueba con los cuatro dedos.)*

Con el puño, tu buscador dice `[238, 132]` para el índice, `[193, 85]` para el pulgar y `None` para los otros dos. Igual que el del curso.

---

## Parte 7 · Dónde falla

Tu buscador es honrado y es muy simple. Lo he puesto en dos apuros.

![A la izquierda, en el puño, el buscador señala el trocito rojo que asoma, a un lado de donde está de verdad la yema. A la derecha, con un cuadrado rojo pintado en la foto, el centro cae en mitad de la nada](imagenes/P0.3_donde_falla.png)

**Lo que se ve no es el dedo entero.** En el puño asoman 34 píxeles rojos. El buscador calcula su centro, y es un centro perfecto… **del trocito que asoma**. El simulador, que sabe la verdad, pone la yema unas 10 columnas más a la derecha. Tu programa no ha hecho ninguna cuenta mal. Contesta «dónde está el rojo que veo», y nosotros entendemos «dónde está el dedo». Casi siempre es lo mismo. Hoy, no.

**No sabe qué es una yema.** He pintado un cuadrado rojo en una esquina de la foto, como si alguien hubiera dejado ahí un tapón. El buscador encuentra dos manchas rojas, las junta y da el punto medio: columna 184, fila 158, en mitad del dedo pulgar. Donde no hay **nada** rojo. Es la media de dos cosas que no tenían que ver.

Ninguno de los dos casos da error. Ya vas conociendo a los malos. Quien use este buscador en serio tiene que saber que da por buenas dos cosas: que la yema se ve entera y que no hay nada más de su color.

### ¿Y la velocidad?

El tuyo mira los píxeles de uno en uno. El del curso usa **NumPy**, que hace la misma pregunta a los 172 800 de golpe. Es corregir un examen leyendo pregunta a pregunta, o pasar la hoja por la máquina lectora.

En la ejecución guardada en el cuaderno, el tuyo tarda 131 milésimas de segundo y el del curso, 7: diecinueve veces menos. En el ordenador donde escribo esta carta he medido unas 55 veces, y en Py0.3 leerás «unas 50». No es que alguien mienta: la cifra depende del ordenador y de lo ocupado que esté. Lo que no cambia es quién gana, ni que gana por mucho.

Para una foto da igual. Para un vídeo de 10 segundos, con 250 fotos y cuatro yemas en cada una, ya no. En el tema 0.5 aprenderás a preguntar a todos a la vez.

---

## Parte 8 · El camino de la yema

Una última cosa, y es bonita. El buscador da un punto por foto. Tienes un rodaje de 110 fotos, la coreografía de antes. ¿Y si se lo aplicas a todas y unes los puntos?

![La mano con una línea blanca que une los sitios donde se ha visto la yema del índice durante el baile: de la yema estirada hasta cerca de la palma, y vuelta](imagenes/P0.3_el_camino.png)

Eso es **el camino que ha hecho tu dedo, visto por la propia mano**. Los cuadraditos amarillos se amontonan donde se queda quieta. Los tramos largos y limpios son los viajes de una postura a otra, que duran tan poco que apenas hay fotos.

Fíjate en cómo se pide: `camino_de_la_yema(mi_buscador, "indice")`. El primer dato que le das no es un número ni un texto. Es **tu receta**. Sin paréntesis, porque no quieres que la cocine ahora: le estás prestando la ficha para que la use ella, foto a foto. Una función puede ser un dato, como cualquier otro. Suena raro la primera vez, y en Py0.3 lo miramos despacio.

La cámara ha visto la yema en las 110 fotos, incluido el puño, gracias a aquellos 34 píxeles.

Y hay algo más que un dibujo. Es la primera vez que la mano une **lo que ordenó** con **lo que vio, a lo largo del tiempo**. Es un diario: «hice esto y me vi así». En la etapa 2 escribirá uno de miles de páginas, y de ese diario aprenderá.

---

## Parte 9 · Dónde está hoy el aprendizaje

En ningún sitio, y hay que decirlo claro. La coreografía la has escrito tú. Las reglas de los colores, también. La mano ha obedecido.

Pero mira lo que tiene ahora, que ayer no tenía:

- Puede **actuar en secuencia**. Es el bucle.
- Puede **verse** en cada foto. Es tu buscador.
- Puede **guardar** a la vez lo que hizo y lo que vio. Es el rodaje.

Son las tres cosas que usaba en P0.1 cuando aprendió con veinte intentos. Falta que las órdenes las elija ella, a partir de lo que ve. Con un dedo bastó una regla muy sencilla. Con la mano entera hará falta una red neuronal, en la etapa 3. Esa misma red podría aprender sola, viendo ejemplos, las reglas de color que hoy has escrito a mano. E incluso reconocer las yemas sin pegatinas.

¿Y el bebé? Él no tiene que escribir su buscador de manos. Nace con un cerebro que trae de serie millones de años de práctica en eso de mirar. Nuestra mano empieza de cero, y hoy le hemos regalado, escrita, una habilidad que el bebé ya traía puesta.

---

## Parte 10 · El hito

**Una secuencia de 5 posturas, y tu buscador encuentra las yemas igual que el del curso.** Cuatro ya están puestas. Falta una, `mi_postura`, y esa la inventas tú. En la lista va entre el puño y los cuernos, y tiene que ser distinta de los dos. Si te animas, cambia también las otras.

Se comprueban cuatro cosas:

1. Que hay 5 posturas y que todas son válidas.
2. Que ninguna es igual que la anterior, para que haya movimiento de verdad.
3. Que, al acabar cada una, todos los motores están a menos de 3 grados de su orden.
4. Que `mi_buscador` coincide con el del curso en fotos **nuevas**, con menos de 2 píxeles de diferencia. Y que, cuando el del curso no ve una yema, el tuyo tampoco.

La cuarta tiene dos mitades, y la segunda se olvida mucho. Un buscador que siempre encuentra algo no es bueno: es un mentiroso con suerte. **Acertar incluye saber callarse.**

Estas son las líneas nuevas de la celda:

| Línea | Cómo leerla |
|---|---|
| `[0, 0, 60, 60] * 3 + [0, 0, 40, 40]` | Los cuatro números de un dedo, tres veces, y pegados los del pulgar |
| `if i > 0 and mi_coreografia[i] == mi_coreografia[i - 1]:` | «Si no es la primera, y es igual que la de antes…». El `i > 0` va delante porque la primera no tiene anterior |
| `if fallos == 0:` | Solo se rueda si las posturas están bien escritas |
| `if del_curso is None:` | «Si el del curso no la ve…» |
| `bien = tuyo is None` | «…el tuyo está bien solo si tampoco la ve». Guarda un `True` o un `False` |
| `bien = tuyo is not None and abs(…) < 2 and …` | «Si la ve, el tuyo tiene que verla y estar cerca» |
| `if not bien:` | `not` da la vuelta a la respuesta: «si no está bien» |

---

## Parte 11 · Por dentro: lo nuevo de la celda del taller

De consulta. Los bloques A a G son los de siempre.

- `abierta = [0] * 16`: la mano abierta, un cero repetido 16 veces. Y `puno`, escrito corto.
- `rodaje = []` es la lata de película, vacía. `empezar_rodaje()` la vacía (`clear`), pone la mano al principio y graba casi medio segundo quieta.
- `ir_a(postura, segundos)` revisa la postura. Si está mal, lo dice y se la salta con un `return` a secas, que significa «déjalo aquí». Si está bien, la manda **sin volver al principio** y añade sus fotos al rodaje con `extend`.
- `ver_rodaje()` lo proyecta. `ver_rodaje_con_cruces()` marca antes las yemas en una copia de cada foto.
- `camino_de_la_yema(buscador, dedo)` usa el buscador que le prestes con cada foto. Une cada punto con el siguiente poniendo 31 puntitos blancos entre los dos, y encima pinta los cuadraditos.
- `demostracion()` es el baile del principio.

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué te está diciendo | Qué haces |
|---|---|---|
| `SyntaxError: expected ':'` | Faltan los dos puntos | Al final de `for`, `if`, `elif`, `else` o `def` |
| `IndentationError` | El escalón está mal | Cuatro espacios, y todo el bloque igual |
| El bucle hace algo una sola vez | Esa línea está fuera | Métela en el escalón |
| `NameError: name 'mi_buscador'…` | La receta no está escrita en la pizarra | Ejecuta la celda que la crea |
| `mi_buscador` dice siempre `None` | Quedan tres puntos, o no la has vuelto a ejecutar | Escribir no es ejecutar |
| `TypeError: … not subscriptable` | Le pides una posición a un `None` | Pregunta antes `if punto is not None:` |
| `ZeroDivisionError` | Has dividido entre cero | No había ningún píxel de ese color |
| Sale otra cosa que en el del curso | Fila y columna cambiadas | Se pide `[fila, columna]` y se entrega `[columna, fila]` |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Bucle (`for`) | «Para cada carta del montón, haz esto» |
| `range(n)` | Los números de 0 a n − 1 |
| Sangrado | El escalón que dice qué está dentro de qué |
| Acumular | Una hucha: vacía antes, monedas dentro, mirar después |
| `True` y `False` | Las dos respuestas posibles a una pregunta |
| Condición (`if`, `elif`, `else`) | Un cruce de caminos |
| `and`, `or`, `not` | Todas, al menos una, lo contrario |
| Función (`def`) | Una receta con nombre |
| Parámetro | El hueco de la receta que se rellena al llamarla |
| `return` | El tique: lo que la receta te entrega, y su final |
| Bucle dentro de otro | Leer una página: renglón a renglón, letra a letra |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? | Recuadro del principio |
| 1 y 2. Preparar el taller; ver el resultado | Parte 2; por dentro, Parte 11 |
| 3. Bucles | Parte 3 |
| 4. Condiciones | Parte 4 |
| 5. Funciones | Parte 5 |
| 6. Escribe tu propio buscador | Partes 6, 7 y 8 |
| 7. Dónde está el aprendizaje | Parte 9 |
| 8. Hito 0.3 | Parte 10 |
| 9 a 11. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

El cuaderno pide entre dos y tres horas. Repártelo en dos o tres días.

La imagen para llevarte: alguien leyendo una página con el dedo, renglón a renglón. En cada letra hace la misma pregunta. Casi siempre es que no. Cuando es que sí, echa tres monedas en tres huchas. Al llegar al final de la página, reparte. Y señala con el dedo: «está aquí».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La siguiente es la de Py0.3. Es el cuaderno de Python más importante de la etapa, y al final verás aprender a un programa de seis líneas. Si en esta te has perdido, dime en qué frase; el bucle dentro del bucle suele necesitar dos lecturas, y no pasa nada.
