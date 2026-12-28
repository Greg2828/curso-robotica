# Carta del cuaderno C3.6

## Los calcetines y los zapatos

*Para leer antes de abrir `C3.6_maquinas_de_girar_flechas.ipynb`. Va después de la carta de P3.6.*

---

Querido nieto:

De pequeña, tu madre tuvo una temporada en que quería vestirse sola. Una mañana apareció en la cocina con los zapatos puestos y, **encima**, los calcetines. Muy digna. Había hecho las dos cosas que le habíamos dicho. Las dos. No faltaba ninguna.

Tu abuela se rio hasta que se le saltaron las lágrimas, y luego le dijo algo que yo he repetido mucho: «Está todo, hija. Está en otro orden».

Para quitárselos, por cierto, primero los calcetines y luego los zapatos. **Lo último que te pones es lo primero que te quitas.**

Pues ya está. Eso es la mitad de la carta de hoy. Con los números de toda la vida, 3 × 5 y 5 × 3 son lo mismo. Con las matrices, no. Y para deshacer lo hecho, se empieza por el final.

En P3.6 usaste matrices como quien usa un taladro. Hoy lo desmontamos encima de un periódico. Al final verás una pieza que ya conocías.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P3.6:** una matriz es una tablita. Sus columnas dicen dónde acaban «delante», «de lado» y «arriba».
>
> **De C1.4:** el coseno de 0 es 1, y el de 90 es 0. Y el radián: la cuerda enrollada.
>
> **De P2.4:** el ojo tiene su derecha, su arriba y su delante.
>
> **De P3.4:** una neurona multiplica entradas por pesos, y suma.

---

## Parte 1 · ¿Cuánto vas en mi dirección?

### 1.1 · La maleta

Vas por el aeropuerto tirando de una maleta con ruedas. La correa va inclinada hacia arriba, hacia tu mano. Tiras con ganas. ¿Todo ese esfuerzo sirve para que la maleta **avance**?

No. Una parte la arrastra, y otra la levanta un poco. Si llevas la correa casi tumbada, casi todo empuja hacia delante. Si la llevas derecha hacia arriba, como si fuera un cubo de un pozo, puedes tirar hasta reventar, que la maleta no avanza ni un palmo.

La pregunta «¿cuánto de tu flecha va en la dirección de la mía?» se contesta con el **producto escalar**. Y la cuenta es de risa: se multiplican los números de las dos flechas, uno a uno, y se suma.

$$
a \cdot b = a_1 b_1 + a_2 b_2 + a_3 b_3
$$

A mano, con `[1, 2, 3]` y `[4, 0, −1]`: 1 × 4 = 4. 2 × 0 = 0. 3 × (−1) = −3. Suma: **1**.

Se llama *escalar* porque entran dos flechas y sale un número suelto, sin dirección. Un número de una escala, como el de una regla.

### 1.2 · Las tres respuestas

![Cuatro parejas de flechas con su sombra. En la misma dirección sale 6; torcida 40 grados, 4,6; perpendicular, 0; en contra, −4,6](imagenes/C3.6_cuanto_vas_en_mi_direccion.png)

La gris mide 3 y la azul mide 2. La barra amarilla es la **sombra** que la azul hace sobre la gris, la de P2.1. Y el producto escalar es esa sombra, por el largo de la gris:

- En la misma dirección: sombra entera, 2. Sale 2 × 3 = 6. **Grande y positivo.**
- A 90 grados: ni sombra. **Cero.** Se dice que son **perpendiculares**, y quiere decir que no se ayudan nada. El cubo del pozo.
- En contra: sombra hacia atrás. **Negativo.** Está frenando.

### 1.3 · Por qué sale el coseno

¿Y por qué multiplicar y sumar da una sombra? Parece un truco de cartas. Se ve poniendo el papel derecho.

Gira la hoja hasta que la flecha gris quede tumbada hacia delante. Entonces la gris es `[3, 0]`. Y la azul, inclinada un ángulo, es la de C1.4: avanza *2 × coseno* y sube *2 × seno*. Ahora, la cuenta:

```text
      3 × (2 · coseno)  +  0 × (2 · seno)   =   3 × 2 × coseno
```

La parte que subía se ha multiplicado por **cero**, y ha desaparecido. Solo queda lo que avanzaba. Largo por largo por coseno:

$$
a \cdot b = \text{largo de } a \times \text{largo de } b \times \cos(\text{ángulo})
$$

Y girar la hoja no cambia ni los largos ni la sombra. Así que vale con la hoja puesta de cualquier manera.

### 1.4 · Para qué quiero yo esto

Dale la vuelta a esa fórmula. Si divides el producto entre los dos largos, te queda el **coseno**. Y del coseno se vuelve al ángulo con `np.arccos`. O sea: **con dos flechas, sabes el ángulo que hacen, sin ningún transportador**.

El cuaderno lo usa para medir cuánto está doblado un dedo sin mirar el sensor. Solo con el sitio de tres articulaciones. Los dos huesos son `[50,0 ; 0,2 ; 18,0]` y `[13,0 ; 0,2 ; 33,7]`:

```text
      producto escalar     50 × 13  +  0,2 × 0,2  +  18 × 33,7   =   1 257
      los dos largos       53,1 × 36,1                            =   1 917
      coseno               1 257 / 1 917                          =   0,656
      ángulo               el que tiene ese coseno                =   49,0 grados
```

El sensor dice **49,9**. Casi. ¿Y el grado que falta? ¿Un error?

Lo he perseguido. Con el dedo **estirado del todo**, esos dos huesos tampoco están en línea recta perfecta: hacen un ángulo de 0,87 grados. El fabricante los montó así. 49,0 y 0,87 son… 49,9. **Aparece entero.** El sensor cuenta desde donde el fabricante dijo «cero», y tú has medido los huesos.

Así se mide la rodilla de un corredor en un vídeo. Tres puntos: cadera, rodilla y tobillo. Dos flechas y un producto escalar.

*(El «Tu turno 1» son los dos huecos: el producto, que es una línea, y el coseno, que es el producto entre los dos largos. Un paréntesis para los dos largos de abajo, que si no, divides por uno y multiplicas por el otro.)*

### 1.5 · Ya lo conocías

Lo has usado tres veces sin saber cómo se llamaba.

En la **correlación** de C3.1: la media de los productos, uno a uno. ¿Van estas dos cosas en la misma dirección?

En la **sombra sobre el eje** de P2.1.

Y en **cada neurona** de tu red. *Entradas por pesos, y suma.* Una neurona no hace otra cosa que preguntar: «¿cuánto se parece lo que me llega a lo que yo busco?». Guárdate esto. En la Parte 7 lo cobramos.

---

## Parte 2 · Se lee en las columnas

Coge el dibujo de una mano y pásalo por cuatro matrices. En gris, la que entra. En azul, la que sale. La flecha roja es la primera columna, y la verde, la segunda:

![El dibujo de una mano pasado por cuatro matrices: una la gira, otra la ensancha y la aplasta, otra la convierte en la otra mano, y otra la inclina](imagenes/C3.6_cuatro_matrices.png)

| Matriz | Primera columna: «delante» acaba en | Segunda: «arriba» acaba en | Qué hace |
|---|---|---|---|
| Giro de 40 | [0,77 ; 0,64] | [−0,64 ; 0,77] | Gira |
| [[1,4 ; 0], [0 ; 0,6]] | [1,4 ; 0]. Más larga | [0 ; 0,6]. Más corta | Ensancha y aplasta |
| [[−1 ; 0], [0 ; 1]] | [−1 ; 0]. Al revés | [0 ; 1]. Igual | Espejo |
| [[1 ; 0,6], [0 ; 1]] | [1 ; 0]. Igual | [0,6 ; 1]. Tumbada | La inclina, como la letra cursiva |

La receta es siempre la misma: **mira a dónde van las dos flechas. Lo demás va detrás**, como un dibujo en una goma.

Fíjate en la tercera. Es la **otra mano**. Por mucho que gires tu mano derecha encima de la mesa, nunca encajará en el dibujo de la izquierda. Un espejo no es un giro. Cuando una mano robótica sale «del revés» en la pantalla, casi siempre es que alguien ha colado un espejo donde iba un giro: un signo menos en una sola columna.

¿Y para calcular una flecha cualquiera? Como con el papel de calco. `[3, 2]` son «tres de la primera, y dos de la segunda». Después de la matriz, también:

```text
        M  =  [ 1   10 ]         3 × [1 ; 2]    =   [ 3 ;  6]
              [ 2   20 ]         2 × [10 ; 20]  =   [20 ; 40]
                                         suma   =   [23 ; 46]
```

*(El «Tu turno 2» es hacer eso sin usar la arroba. `M[:, 0]` es la primera columna: todas las filas, columna cero. Y la prueba es justo esta matriz, así que ya sabes que tiene que salir 23 y 46.)*

**Una cosa rara de esa matriz.** Mira sus dos columnas. `[10 ; 20]` es diez veces `[1 ; 2]`. Las dos flechas van **en la misma dirección**. ¿Qué hace entonces con el dibujo de la mano? Lo aplasta en una raya. Todo el papel, a una línea. Y de ahí no hay quien vuelva: si te dan un punto de la raya, no sabes de qué sitio del papel venía. Hay máquinas sin marcha atrás. En el 3.7 te encontrarás un dedo que se ha metido en una de esas, y no sabe salir.

> **Las columnas de una matriz dicen dónde acaban las flechas básicas. Con eso está dicho todo.**

---

## Parte 3 · El orden

### 3.1 · Coge un libro

Esto hay que hacerlo. De verdad. Un libro en la mesa, con la portada hacia arriba y el lomo a tu izquierda.

1. **Levántalo** 90 grados, hasta que se quede de pie. Y luego gíralo un cuarto de vuelta sobre la mesa, como una **peonza**.
2. Vuelve al principio. Ahora primero la peonza, y luego levántalo.

![Un libro al empezar, tumbado. Levantar y luego peonza: queda de pie, con el lomo vertical. Peonza y luego levantar: queda de pie, con el lomo abajo](imagenes/C3.6_el_libro.png)

En rojo, el lomo. En verde, una flecha que sale de la portada. En un caso el libro está de pie como en una estantería. En el otro, apoyado sobre el lomo. Los mismos dos giros. **Los calcetines y los zapatos.**

### 3.2 · Dos máquinas en una

Si pones dos tostadoras en fila, tienes una máquina que hace las dos cosas. Con las matrices pasa igual, y encima la máquina doble **cabe en una sola tablita**. Se saca multiplicándolas con la arroba.

¿Cómo? No hace falta fórmula nueva. ¿Qué dicen las columnas de una matriz? Dónde acaban las flechas básicas. Pues coge las columnas de la **primera** máquina, que es donde las ha dejado ella, y pásalas por la **segunda**.

Con el libro. *Levantar* deja «delante» quieta, manda «de lado» hacia arriba, y «arriba» la echa hacia el lado contrario. Y ahora la *peonza*, sobre lo que ha quedado:

| Flecha básica | Después de levantar | Y después de la peonza |
|---|---|---|
| delante | [1, 0, 0] | [0, 1, 0] |
| de lado | [0, 0, 1] | [0, 0, 1] |
| arriba | [0, −1, 0] | **[1, 0, 0]** |

La última fila es la portada del libro. Miraba al techo, y acaba mirando hacia delante. En el otro orden acaba mirando de lado, `[0, −1, 0]`.

### 3.3 · Se lee al revés

Y aquí, la trampa que ha hecho perder más horas de la historia de la robótica. *Primero una y después la otra* se escribe **`segunda @ primera`**.

¿Por qué al revés? Por dónde está la flecha. La cuenta completa es `segunda @ primera @ flecha`, y la flecha está **a la derecha del todo**. La que toca antes a la flecha es la que está pegada a ella. Es como la ropa: lo que te pusiste primero es lo que está pegado a la piel. Un jersey, encima de una camisa, encima de la piel.

*(El «Tu turno 3» es una sola línea, y todo el ejercicio es no caer. Dilo en voz alta: «la primera va pegada a la flecha».)*

Un brazo que gira en el orden equivocado no va «un poco mal». Va a otro sitio.

### 3.4 · ¿Siempre importa tanto?

Con el libro la diferencia es enorme. Pero son giros de 90 grados. He medido cuánto se separan los dos órdenes con giros más pequeños:

| Los dos giros son de | Un orden y el otro se separan |
|---|---|
| 90 grados | 120 grados |
| 30 | 15,4 |
| 10 | 1,7 |
| 1 | 0,017 |

Mira cómo cae. De 10 grados a 1, los giros son **diez** veces más pequeños, y la diferencia es **cien** veces más pequeña. Con giros muy chiquititos, el orden casi da igual.

Esto no es una curiosidad. Quiere decir que una vuelta entera hay que darla en su orden, pero un **pasito** lo puedes sumar con otros pasitos sin mirar quién va antes. Y en el 3.7 buscaremos a base de pasitos.

---

## Parte 4 · De regalo, y un respiro

En el instituto te hicieron memorizar una cosa horrorosa: el coseno de una suma. Nadie te dijo de dónde salía. Mira.

Girar 30, y luego 20, es girar 50. De lado, por una vez, el orden da igual. ¿Dónde acaba «delante» después del primer giro? En `[cos 30 ; sen 30]`. Pues pásala por la segunda máquina: tanto de su primera columna, y tanto de la segunda:

```text
     cos 30 × [ cos 20 ;  sen 20 ]
   + sen 30 × [ −sen 20 ; cos 20 ]
   ─────────────────────────────────────
     avanza:   cos 30 · cos 20  −  sen 30 · sen 20
```

Y girar 50 de una vez avanza… `cos 50`. Es lo mismo. Ahí la tienes:

$$
\cos(a + b) = \cos a \cos b - \sin a \sin b
$$

No es una fórmula. Es **dar dos giros seguidos** y mirar dónde has acabado. Ya no hace falta que te la sepas nunca más.

Y ya sabes por qué en P3.6 había que ir de la última a la primera. Las cuatro matrices del dedo, multiplicadas en su orden, dan **una** que lo resume todo.

> **Buen sitio para parar.** El producto escalar es la sombra. Las columnas dicen dónde acaba cada flecha. Y la primera máquina va pegada a la flecha, como la camisa a la piel.

---

## Parte 5 · Deshacer un giro

### 5.1 · Cambiar filas por columnas

Si una matriz gira 30 grados, ¿cuál la deshace? La que gira −30. De acuerdo. Pero si te dan un giro raro, hecho de cuatro giros, ¿tienes que buscar los cuatro y deshacerlos de uno en uno, empezando por el final, como los zapatos?

No. Vale con una cosa que parece una broma: **cambiar filas por columnas**. La primera columna se tumba y se convierte en la primera fila. La segunda, en la segunda. Se llama **traspuesta**, y se escribe `M.T`.

Pruébalo con el de 30:

```text
      M   =  [ 0,87   −0,5  ]          M.T   =  [  0,87   0,5  ]
             [ 0,5     0,87 ]                   [ −0,5    0,87 ]
```

La de la derecha gira 30 grados hacia el otro lado. El menos se ha mudado, y con eso ha bastado.

### 5.2 · Por qué funciona

Una matriz por una flecha se puede calcular de dos maneras. *Por columnas*: tanto de esta y tanto de aquella. O *por filas*: el producto escalar de **cada fila** con la flecha. Sale lo mismo. Compruébalo con el 23 y el 46 de antes: 1 × 3 + 10 × 2 = 23. 2 × 3 + 20 × 2 = 46.

Ahora mira la traspuesta. En sus **filas** están las flechas básicas, ya giradas. Y una fila por una flecha es un producto escalar. O sea, una pregunta: *«¿cuánto vas en la dirección de **mi** delante?»*. Y la segunda fila: *«¿y de **mi** arriba?»*.

¿Y quién pregunta eso? **Alguien que está girado.** La traspuesta te dice cómo se ve una flecha desde los ojos del que se ha girado.

Es una de esas cosas que hay que pensar dos veces. Girar tú hacia la derecha, y que el mundo gire hacia la izquierda, *se ve igual* desde dentro. Como el tren del andén de al lado cuando arranca.

### 5.3 · El ojo

Y eso es, exactamente, lo que hace el ojo de la mano. Tiene su derecha, su arriba y su delante. Pónselas en las tres filas de una tabla, y ya está hecha su matriz:

![Vista de lado: el ojo arriba a la izquierda con sus flechas «su arriba» y «su delante», y la yema abajo. De un sitio a otro se va 285 milímetros por delante y 82 hacia su arriba](imagenes/C3.6_visto_desde_el_ojo.png)

A mano. El ojo está en (−150, 0, 400) milímetros. La yema del índice, en (70,8 ; −8,1 ; 202,6). La flecha que va del uno a la otra: **(220,8 ; −8,1 ; −197,4)**. Y ahora, tres preguntas:

| ¿Cuánto vas en la dirección de… | Esa dirección | La cuenta | Sale |
|---|---|---|---|
| mi derecha? | (0 ; −1 ; 0) | 8,1 | **8,1 mm** |
| mi arriba? | (0,846 ; 0 ; 0,533) | 186,8 − 105,2 | **81,7 mm** |
| mi delante? | (0,533 ; 0 ; −0,846) | 117,7 + 167,0 | **284,7 mm** |

Ya sabes dónde está la yema *vista por él*. Falta lo del cristal de la ventana, de P2.4: dividir entre lo lejos que está, y multiplicar por la focal, 386. Columna 239,5 + 386 × 8,1 / 284,7 = **250,5**. Fila 179,5 − 386 × 81,7 / 284,7 = **68,8**. En la foto se ve en 250,7 y 69,4.

La fórmula de P2.4, que te costó una tarde entera, son dos ideas: **girar** al punto de vista del ojo, y **dividir** entre la distancia. Así funciona toda cámara. Y todo videojuego en tres dimensiones.

*(El «Tu turno 4» es apilar las tres direcciones: `np.array([derecha, arriba, delante])`. Parece poca cosa. Lo que vale es saber por qué van en **filas**, y no en columnas: porque son preguntas, y no respuestas. Luego el cuaderno multiplica esa matriz por su traspuesta. Tiene que salir la **identidad**, unos en diagonal y ceros en lo demás. La máquina que no hace nada.)*

### 5.4 · Cuidado con esto

La traspuesta deshace giros. **No deshace cualquier cosa.** Prueba con la que ensanchaba y aplastaba: `[[1,4 ; 0], [0 ; 0,6]]`. Cambia filas por columnas… y se queda igual. Así que en vez de deshacer, lo haces **dos veces**: donde había 1,4, ahora hay 1,96. Donde había 0,6, ahora 0,36.

¿Qué tienen los giros de especial? Que sus flechas miden 1 y son perpendiculares entre sí. Al preguntarse a sí mismas sale 1, y al preguntar a las otras, 0. Unos en la diagonal, ceros en lo demás. Para las otras matrices está `np.linalg.inv`, que busca la marcha atrás. Si la hay.

---

## Parte 6 · La palanca

En P3.6 te quedaste con una mosca detrás de la oreja. ¿Por qué un grado de error en el nudillo mueve la yema dos milímetros, y en la punta, medio?

![Un dedo estirado, y los arcos que hace la yema al girar cada articulación. El del nudillo es mucho más largo que el de la punta](imagenes/C3.6_la_palanca.png)

Cuando algo gira, recorre un arco. Y el arco mide **radio × ángulo**, con el ángulo en radianes. Es la cuerda enrollada de C1.4. Un grado son 0,01745 radianes. Entonces:

| Articulación | Hasta la yema hay | Un grado mueve la yema |
|---|---|---|
| nudillo | 123 mm | 123 × 0,01745 = **2,14 mm** |
| medio | 70 | **1,22** |
| punta | 34 | **0,59** |

(En P3.6 el nudillo daba 2,00, y no 2,14. Allí el dedo estaba un poco doblado, y la yema quedaba más cerca del nudillo. Menos radio, menos arco.)

Ahora piensa en un robot de fábrica, con un brazo de **un metro**. Un grado son 17,5 milímetros. Y te piden colocar piezas con una décima de margen. ¿Con cuánta precisión hay que saber el ángulo del hombro? 0,1 entre 1 000 son 0,0001 radianes: **0,0057 grados**. Es partir la vuelta entera en 63 000 trocitos, y no equivocarse ni en uno.

Por eso los sensores buenos van en el **hombro**, y no en la muñeca. Y por eso los brazos largos son caros.

---

## Parte 7 · La pieza que ya conocías

Vuelve al final de la Parte 1. Una neurona multiplica entradas por pesos, y suma. **Es un producto escalar.**

Y una matriz por una flecha, por filas, es… un producto escalar **por cada fila**.

Pon los pesos de la primera neurona en la primera fila. Los de la segunda, en la segunda. Los de las 64, en 64 filas. ¿Qué tienes?

$$
\text{sale} = W\,x + b
$$

La capa entera. Una **matriz por una flecha**, más un desplazamiento. Todo lo que has estado haciendo desde P3.4 era esto. *W* viene de *weights*, pesos.

A mano. *W* = `[[1 ; 2], [0 ; −1]]`, *b* = `[1 ; 0,5]`, y entra `[3 ; 1]`:

```text
     neurona 1:   1 × 3 + 2 × 1  =   5     + 1     =   6      codo →  6
     neurona 2:   0 × 3 − 1 × 1  =  −1     + 0,5   =  −0,5    codo →  0
```

¿Y qué le hace una capa a un dibujo? Lo mismo que las máquinas de la Parte 2, y una cosa más:

![El dibujo de la mano pasando por una capa: primero gira y se estira, luego se desplaza, y al final el codo lo dobla contra los ejes](imagenes/C3.6_una_capa.png)

La matriz **gira y estira**. El sesgo **desplaza**. Y el codo **dobla**: todo lo que caía a la izquierda o por debajo de cero lo aplasta contra la raya. Es el folio arrugado de C3.4, visto por dentro. Una red es girar, estirar, desplazar y doblar. Una vez. Y otra. Y otra.

Y ahora entiendes del todo por qué **sin codo no hay red**, que en C3.4 comprobaste con cuentas. Sin codo, dos capas son dos matrices seguidas. ¿Y dos matrices seguidas qué son? **Una sola matriz.** Lo acabas de ver con el libro. Cien capas sin codo son una tostadora.

*(El «Tu turno 5» es escribir la capa: `W @ x + b`, y por el codo. La celda la compara con una de PyTorch de 4 entradas y 5 neuronas. Van a coincidir hasta el último decimal. Fíjate en la forma de W: 5 filas, una por neurona, y 4 columnas, una por entrada.)*

Y de propina, un trozo de historia. Las tarjetas gráficas se inventaron para girar los monigotes de los videojuegos. O sea, para multiplicar matrices, millones de veces por segundo. Años después alguien cayó en la cuenta de que una red… **también** es multiplicar matrices. Y así, sin querer, los que querían matar marcianos con mejores gráficos construyeron las máquinas de la inteligencia artificial.

---

## Parte 8 · Los tropiezos de siempre

| El error | Qué pasa | Cómo es |
|---|---|---|
| `primera @ segunda` | Los giros salen en el orden contrario. Calcetines encima | La que actúa antes va pegada a la flecha |
| Olvidar restar el centro | Gira alrededor del origen, y no de la articulación | Restar, girar, sumar |
| `*` en vez de `@` | Multiplica casilla a casilla. No da error, da otra cosa | `@` es el producto de matrices |
| Grados donde van radianes | La yema acaba en cualquier sitio | `np.radians` antes de seno y coseno |
| `M.T` para deshacer cualquier matriz | Con una que estira no funciona | La traspuesta es para giros. Para las demás, `np.linalg.inv` |

---

## Parte 9 · Lo que está simplificado

- **Los ejes del dedo** coinciden con *x*, *y* y *z* cuando la mano está estirada. En otros robots van torcidos, y hace falta la matriz de giro de un eje cualquiera. Es más larga de escribir, y la idea es la misma.
- **Girar y trasladar** se suelen meter juntos en una tabla de 4 × 4. Es comodidad, para no andar restando y sumando el centro a cada paso. Llega en el 7.1.
- **Describir una orientación con tres giros seguidos** tiene una trampa famosa. Se arregla con unos números muy raros y muy bonitos, los cuaterniones, en el 6.6.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques anteriores son los de P3.6. Lo nuevo está en el bloque O.

| Orden | Qué hace |
|---|---|
| `dibujar_manita(…)` | Pasa por la matriz los puntos de un dibujo |
| `dibujar_libro(…)` | Gira las esquinas de un libro y una flecha que sale de su portada |

| En las celdas | Qué es |
|---|---|
| `np.eye(3)` | La identidad: cada flecha básica se queda donde está. En inglés, *eye* suena igual que la letra I |
| `M.T` | La traspuesta: filas por columnas |
| `np.clip(coseno, -1, 1)` | Por si el redondeo da 1,0000001. Ningún ángulo tiene ese coseno, y `arccos` se quejaría |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Producto escalar | Multiplicar uno a uno y sumar: cuánto va una flecha en la dirección de otra. La sombra |
| Perpendicular | A 90 grados. Su producto escalar es cero |
| Traspuesta | Cambiar filas por columnas. En un giro, lo deshace |
| Identidad | La matriz que no hace nada |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro |
| 2. El producto escalar | Parte 1 |
| 3. Lo que hace una matriz se lee en sus columnas | Parte 2 |
| 4. El orden importa | Partes 3 y 4 |
| 5. Deshacer un giro | Parte 5 |
| 6. La palanca | Parte 6 |
| 7. Una capa de tu red es una matriz | Parte 7 |
| 8 y 9. Errores típicos y simplificado | Partes 8 y 9 |
| 10 y 11. Por dentro y palabras | Partes 10 y 11 |

Hora y tres cuartos, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una niña muy seria en la puerta de la cocina, con los zapatos puestos y los calcetines encima. Está todo. Está en otro orden.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Ya sabes ir de los ángulos al sitio. Pero cuando quieres coger un vaso no piensas «nudillo a treinta, medio a cuarenta». Piensas **«ahí»**. En la carta de P3.7 vamos al revés, y te vas a llevar una sorpresa: al revés no hay fórmula. Hay que **buscar**. Si hoy se te atraganta algo, será la Parte 5.2, la de las preguntas del que está girado. Haz esto: siéntate torcido en la mesa, señala la puerta, y di en voz alta cuánto cae a tu derecha y cuánto delante de ti. Acabas de multiplicar por una traspuesta.
