# Carta del cuaderno C5.10

## Un caramelo por recoger el cuarto

*Para leer antes de abrir `C5.10_premios_que_no_enganan.ipynb`. Va después de la carta de P5.10.*

---

Querido nieto:

Tu madre, de pequeña, no recogía el cuarto ni a tiros. Así que tuve una idea estupenda. «Cada vez que lo recojas, un caramelo.»

El lunes lo recogió. Un caramelo. El martes, otro. Yo estaba encantado conmigo mismo. El miércoles lo recogió por la mañana, y a mediodía vino otra vez a por el caramelo. «Pero si ya te lo he dado.» «Es que lo he recogido **otra vez**.»

Fui a mirar. Había sacado todos los juguetes del armario, los había tirado por el suelo, y los había vuelto a guardar.

Cuatro veces, aquel día.

Tu abuela lo arregló con una frase. «Muy bien. Un caramelo cuando lo recojas. Y cuando lo desordenes, **me devuelves uno**.»

Se acabó el negocio. Y el cuarto, recogido.

En la carta de P5.10 aprendiste a encontrar la trampa cuando ya estaba hecha. Hoy vamos a escribir premios que **no se puedan** trampear. Existen. Son de una clase muy concreta, está demostrado, y tu abuela la inventó en 1974, veinticinco años antes de que lo publicaran.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C5.4:** el descuento. Un premio pierde la décima parte por cada paso que tarda en llegar. Y la regla: lo que gano, más 0,9 por la mejor nota del sitio al que llego.
>
> **De P5.10:** las tres preguntas del médico. ¿Ve lo que hace falta? ¿Le premias lo que quieres? ¿Llega a probar lo que funciona?

---

## Parte 1 · El muro

Tienes dos caminos, y los dos son malos.

Si solo premias **el final**, la mano tarda una eternidad en cobrar por primera vez. Anda dando tumbos, y nadie le dice ni «frío» ni «caliente».

Si le vas dando premios **por el camino**, para ayudarla, a lo mejor se queda a vivir en el camino.

> **¿Hay manera de ayudar sin estropear?**

---

## Parte 2 · La miga de pan

### 2.1 · Dos pasos, y otra vez

La habitación de C5.4. Sales de la esquina, y al llegar a la salida cobras 1. Para ayudar, dejamos una **miga de pan** a medio camino. Cada vez que la pisas, un premio pequeño. ¿Qué puede salir mal?

Que des un paso atrás, y la vuelvas a pisar. Y otra vez. Y otra. Es el cuarto de tu madre.

Pero ¿**compensa**? Vamos a calcularlo, porque se puede. Estás encima de la miga. Te vas y vuelves: dos pasos. El primero no da nada. Al segundo, cobras. Como llega un paso tarde, vale 0,9 por la miga. La visita siguiente llega dos pasos más tarde, así que vale 0,9³. La otra, 0,9⁵:

```text
miga × (0,9 + 0,729 + 0,590 + 0,478 + 0,387 + …)
```

Infinitas visitas. Pero cada una es un poco menor que la anterior. Y siempre en la **misma** proporción: multiplicada por 0,81.

### 2.2 · Infinitas cosas que suman poco

¿Cuánto da una suma infinita? Lo vimos en C5.4 con el euro para siempre. Se puede hacer igual.

Llama *S* a toda la suma. Si le quitas la primera visita, lo que queda es… la misma suma, encogida por 0,81. O sea: S = primera + 0,81 · S. Y de ahí, S es la primera **partida por 1 − 0,81**. Con una miga de 0,19:

```text
0,9 × 0,19 = 0,171          1 − 0,81 = 0,19          0,171 / 0,19 = 0,9
```

*(El «Tu turno 1» es esa cuenta. `0.9 * miga` arriba, y `1 - 0.9 ** 2` abajo. Ojo con el paréntesis.)*

Y ahora, la comparación. Con una miga de 0,2, dar vueltas para siempre vale **0,95**. Ir a la salida desde la miga, que está a cuatro pasos, vale 0,9³ = **0,73**.

Dar vueltas vale más que salir. Una mano lista **se quedará** en la miga. Y no es un fallo suyo. Con ese premio, es lo mejor que se puede hacer.

---

## Parte 3 · La mano que engañó al cuaderno

Esto te lo tengo que contar aparte, porque es de las mejores cosas que me han pasado escribiéndote estas cartas.

El cuaderno calcula la mano **perfecta** para tres migas distintas, y te dibuja sus flechas:

![Tres habitaciones con flechas. Sin miga, el camino va de la esquina a la salida en 8 pasos. Con una miga de 0,1, el camino acaba en la miga, y la flecha de la miga apunta hacia arriba, contra la pared. Con 0,2, lo mismo](imagenes/C5.10_la_miga_de_pan.png)

Con una miga de 0,1, dar vueltas vale 0,47, y salir, 0,73. Así que la primera versión del cuaderno ponía debajo: con 0,1 «no pasa nada», y con 0,2 no sale nunca. (Ya está corregido. Pero te cuento cómo se descubrió, que es lo bueno.)

Lee la cuenta. Está bien. Y ahora **mira el dibujo del centro**.

*No sale nunca.*

¿Cómo? ¿No habíamos quedado en que con 0,1 no compensaba dar vueltas? Pues no las da. Mira qué hace la flecha de la miga. Apunta **hacia arriba**. Y arriba hay una **pared**.

Se está dando cabezazos contra la pared.

Piénsalo. En esta habitación, si andas contra una pared, te quedas donde estás. Y si estás en la miga y te quedas donde estás… al acabar el paso estás **en la miga**. Y cobras. No hace falta irse y volver. Un cabezazo, un caramelo. Un cabezazo, un caramelo. Cada paso, y no cada dos.

Echa la cuenta, que es la del euro para siempre: 0,1 en cada paso vale 0,1 / (1 − 0,9) = **1**. Más que salir. La raya no está en 0,15, como sale con la fórmula. Está en **0,073**. Por debajo, sale. Por encima, se queda dándole a la pared.

Quien escribió el cuaderno estaba explicando que los premios de ayuda se trampean. Calculó con cuidado la trampa que se le ocurrió. Y la mano encontró **otra**, en la misma página, delante de sus narices.

No me estoy riendo de él. A mí se me pasó también, las dos primeras veces. Es justo lo que el cuaderno quería enseñar, y lo enseña mejor de lo que pensaba. No basta con calcular la trampa que se te ocurre. **La mano no ha leído tu cuenta.** Busca en todos los rincones, y no le da vergüenza ninguna darse contra una pared.

(Si haces que solo cobre al **entrar** en la miga, viniendo de otro sitio, la fórmula vuelve a tener razón: la raya queda en 0,154.)

> **Un premio que se puede cobrar dos veces es una trampa en potencia. Y nunca sabes cuántas maneras hay de cobrarlo.**

---

## Parte 4 · Un consejo que se devuelve

### 4.1 · La montaña

La idea que lo arregla es de 1999. De Andrew Ng, Daishi Harada y Stuart Russell. (Y de tu abuela.)

Imagina que la habitación es una **montaña**. A cada sitio le pones una altura. Cuanto más alto, mejor te parece estar ahí. Y el premio de ayuda es lo que **subes** en cada paso. Si subes, cobras. Si bajas, **devuelves**.

Da una vuelta por donde quieras, y vuelve al mismo sitio. ¿Cuánto has ganado? Nada. Todo lo que has subido, lo has bajado. ¿Y los cabezazos contra la pared? Nada: no has subido. No hace falta ni pensar en qué trampas hay. No hay **ninguna**.

> consejo = 0,9 · altura(nuevo) − altura(viejo)

El 0,9 está para que las cuentas cuadren con el descuento. En los libros, a la altura la llaman **potencial**.

Con la miga puesta como altura, 0,2 encima y 0 en el resto:

```text
subir a la miga         0,9 × 0,2 − 0   =  0,18
bajar de la miga        0,9 × 0   − 0,2 = −0,2
```

*(El «Tu turno 2» es esa línea. `altura` es una función: se le da un sitio, y contesta un número.)*

### 4.2 · Hasta un mal consejo

![Tres habitaciones con flechas, y en las tres se sale en 8 pasos: sin ayuda, con la miga como altura, y con un consejo pésimo como altura](imagenes/C5.10_el_consejo_que_se_devuelve.png)

La segunda es la miga de 0,2, la que antes la atrapaba. Ahora sale en ocho pasos.

Pero mira la tercera. Es un consejo **pésimo**, puesto a mala idea: cuanto más lejos de la salida, más alto. Le está diciendo «¡vete de aquí!». Y aun así, las flechas llevan a la salida. Exactamente las mismas flechas.

¿Por qué? Porque al final del camino lo ha devuelto **todo**. Todo lo que le dieron por hacer caso, y todo lo que le quitaron por no hacerlo. Y lo único que queda en el bolsillo es el premio de verdad.

Y está demostrado, en las dos direcciones. Si la ayuda tiene esta forma, lo mejor que se puede hacer **no cambia nunca**. Da igual la altura que pongas. Y si no la tiene, siempre se puede inventar un mundo en el que hace daño.

### 4.3 · Un respiro

> **Buen sitio para parar.** Un premio de ayuda que se puede cobrar dos veces es una trampa, y la mano la encontrará. Si se cobra al subir y se devuelve al bajar, no hay trampa posible. Ni aunque el consejo sea malo.
>
> Queda una pregunta muy razonable. Si no cambia nada, ¿para qué sirve?

---

## Parte 5 · El viaje y el destino

No cambia **adónde** llega. Cambia **lo que tarda**.

El cuaderno pone a aprender a una mano, paso a paso, con la regla de C5.4. Con el consejo dentro. Un paso que no da premio, con un consejo de 0,1, a un sitio cuya mejor nota es 0,5:

```text
0 + 0,1 + 0,9 × 0,5 = 0,55
```

*(El «Tu turno 3» es esa suma de tres cosas.)*

![Tres curvas de pasos hasta salir. Con un consejo sensato, el primer paseo cuesta 73 pasos. Sin ayuda, 263. Con un consejo pésimo, 828. A partir del paseo 15, las tres andan cerca de los 10](imagenes/C5.10_el_viaje_y_el_destino.png)

| | Primer paseo | Los 30 primeros, en total | El último |
|---|---|---|---|
| Consejo sensato | 73 | **454** | 11 |
| Sin ayuda | 263 | 1.164 | 9 |
| Consejo pésimo | 828 | 2.252 | 9 |

(He repetido cada una sesenta veces. Tus cifras se parecerán.)

El mismo destino. Otro viaje. Con un buen consejo gastas menos de la mitad. Con uno malo, el doble. Pero llegas.

Mira una cosa fina, en la última columna. El consejo sensato acaba un pelín **peor**: 11 pasos, contra 9. ¿Por qué, si es el bueno? Porque mide la distancia a ojo, sin saber que hay paredes. Y le dice que el rincón de encima de la salida es un sitio estupendo. Y desde allí no se sale. Con el tiempo se le quitará. A los treinta paseos, aún tropieza.

---

## Parte 6 · Lo llevabas usando desde P5.3

El premio de toda esta etapa ha sido «los centímetros que se ha acercado el cubo». O sea, lo que faltaba antes, menos lo que falta ahora.

Pon como altura *menos la distancia a la meta*. ¿Qué es el premio? **Una subida.**

Por eso funciona tan bien. Acercas el cubo dos centímetros, y cobras 2. Lo alejas otros dos, y devuelves 2. Todo lo que se gana en un intento es la distancia del principio, menos la del final. Por el camino no se puede arañar nada.

Mira los premios de P5.10 con estos ojos:

| Premio | ¿Es una subida? | Qué pasó |
|---|---|---|
| Lo que se **acerca** el cubo | Sí | Aprende |
| Lo que se **mueve** el cubo (A) | No. Al volver se cobra otra vez | Lo lanza al borde, y lo persigue |
| Lo que se acerca, menos el esfuerzo (D) | La primera parte, sí. La segunda, no | Apenas se mueve |

El esfuerzo no es una trampa. A veces **quieres** que gaste poco. Pero entonces ya no es una ayuda. Es **otra meta**, y hay que decidir cuánto pesa.

### Y el 0,9, ¿importa?

Fíjate en que en nuestro premio falta el 0,9 de la fórmula. El cuaderno lo reconoce, y dice que la diferencia es pequeña. Le di unas vueltas.

Sin el 0,9, subir y bajar ya no suma **exactamente** cero. Subes hoy, y cobras hoy. Bajas mañana, y pagas mañana, que con el descuento duele un poquito menos. Es comprar a crédito. En cada vuelta te quedas una propina.

¿Tan pequeña? Probé el consejo pésimo de antes, pero sin el 0,9. **No sale nunca.** Se queda subiendo y bajando, viviendo de las propinas. Y el sensato, sin el 0,9 y tres veces más fuerte, tampoco.

En la mesa del cubo no nos ha mordido, porque el intento se acaba a las 25 decisiones, y porque el descuento es 0,95. Pero si algún día haces una tarea larga y ves a la mano ir y venir sin ton ni son, acuérdate de la propina.

---

## Parte 7 · Quién manda en la nota

En la etapa 6 habrá premios de cinco o seis trozos. No soltar. Girar. No gastar. No temblar. Y un error corrientísimo es escribirlos, y no mirar **cuánto suma cada uno**. Si uno es cien veces mayor, los demás son decoración.

Se mira así. Una fila por instante, una columna por trozo. Se suman los **tamaños** de cada columna, sin signo, y se divide entre el total. Con dos instantes, [1, −3] y [1, 3]:

```text
primera columna     1 + 1 = 2          2 / 8 = 0,25
segunda columna     3 + 3 = 6          6 / 8 = 0,75
```

*(El «Tu turno 4» es eso. ¿Por qué sin signo? Porque la segunda columna, con signo, suma cero, y parecería que no pinta nada. Y es la que manda.)*

Con números parecidos a los del paciente D:

| Trozo | De cada 100 partes de la nota |
|---|---|
| Acercar el cubo | 25 |
| **No esforzarse** | **75** |
| No temblar | 0,1 |

Lo que querías que hiciera pesa la cuarta parte. Con esta tabla delante, aquello se habría visto venir.

---

## Parte 8 · ¿Y la cámara?

En el simulador, el premio lo da alguien que lo sabe todo. Con un robot de verdad, muchas veces lo dará **una cámara**. Y a una cámara se la puede engañar.

En 2017, unos investigadores enseñaron a una mano simulada a coger una pelota. El premio lo daban **personas** que miraban vídeos cortos, y decían cuál de los dos lo hacía mejor. ¿Y sabes qué aprendió la mano? A ponerse **entre la cámara y la pelota**. Desde ese ángulo parecía que la tenía cogida.

Era más fácil parecerlo que hacerlo.

Para cuando te toque: el ojo que premia no debe ser uno que la mano pueda tapar. Y mejor si son dos. O si además lo confirma el tacto.

---

## Parte 9 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Premiar llegar a un sitio intermedio | Se queda allí | Premia lo que se sube, y cobra lo que se baja |
| Premiar algo cuando mejora, y no castigar cuando empeora | Va y viene cobrando | Que lo ganado se devuelva |
| Poner muchos trozos «por si acaso» | Nadie sabe qué está aprendiendo | Los menos posibles, y mira cuánto pesa cada uno |
| Arreglar una trampa con otro premio | Aparece otra trampa | Piensa qué querías decir, y escríbelo de nuevo |

---

## Parte 10 · Lo que está simplificado

**La demostración vale para el aprendizaje perfecto.** Con una red que aprende a medias, un consejo pésimo puede hacer que no llegue nunca. En teoría, daría igual. En la práctica, se te acaba la paciencia.

**Las flechas de la Parte 4** son las perfectas, calculadas. Cuánto cuesta aprenderlas con ese consejo es la Parte 5.

---

## Parte 11 · Por dentro: el código

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `lo_mejor(premiar)` | Bellman, 200 vueltas: los valores y las flechas perfectos para ese premio |
| `lambda sitio, nuevo: ...` | Una función pequeña sin nombre: el premio de ese paso |
| `np.flatnonzero(lista >= ...)` | Los puestos que cumplen la condición |
| `aprender(altura)` | Q-learning de C5.4, con un consejo |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| `vale_dar_vueltas(0.19)` da un número enorme o negativo | Falta el paréntesis de abajo: es todo entre `(1 - 0.9 ** 2)` |
| Con el consejo, alguna habitación no sale | El 0,9 va con la altura **nueva**, no con la vieja |
| Los pesos salen con signo menos | Falta `np.abs` en la suma de cada columna |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Premio de ayuda | El que se añade para que aprenda antes. En los libros, *reward shaping* |
| Potencial | La altura que le pones a cada situación. El consejo es lo que se sube |
| Suma geométrica | Infinitos sumandos, cada uno el anterior por el mismo número. Si es menor que 1, la suma es finita |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La miga de pan | Partes 1, 2 y 3 |
| 3. El consejo que se devuelve | Parte 4 |
| 4. Entonces, ¿de qué sirve? | Parte 5 |
| 5. Lo llevabas usando desde P5.3 | Parte 6 |
| 6. Cuánto pesa cada trozo | Parte 7 |
| 7. Y la cámara, ¿qué pinta aquí? | Parte 8 |
| 8 y 9. Errores típicos y lo simplificado | Partes 9 y 10 |
| 10 y 11. Por dentro y palabras | Partes 11 y 13 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo. Y cuando llegues a los tres dibujos de la miga, no leas lo de debajo. Mira la flecha.

La imagen para llevarte: una niña de cinco años sacando los juguetes del armario, uno a uno, con muchísimo cuidado, para poder volver a guardarlos.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La próxima es la última de la etapa. Hasta ahora, la mano ha tenido que **hacer** las cosas para saber cómo salían. En la carta de P5.11 aprende a cerrar los ojos, e imaginárselas. Si hoy algo se te resiste, será por qué un consejo pésimo no hace daño. Piensa en un amigo que te da un euro por cada escalón que subes, y te lo quita por cada uno que bajas. Sales de casa, y vuelves a casa. ¿Cuánto llevas? ¿Y qué más da por dónde hayas ido?
