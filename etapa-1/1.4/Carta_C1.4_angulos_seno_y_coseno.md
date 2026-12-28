# Carta del cuaderno C1.4

## Una vuelta, desenrollada

*Para leer antes de abrir `C1.4_angulos_seno_y_coseno.ipynb`. Va después de la carta de P1.4.*

---

Querido nieto:

Pon tu bici del revés y fíjate en la válvula de la rueda delantera. Dale un empujón suave. La válvula sube, llega arriba, baja, pasa por abajo y vuelve a subir.

Ahora no mires la rueda. Mira **solo la altura** de la válvula. Imagina que alguien va apuntando esa altura en un papel largo, uno de esos rollos de caja registradora, mientras la rueda da la vuelta. ¿Qué dibujo sale?

Una ola del mar. Exacta, redonda, tranquila. Y esa ola es el seno.

No es un dibujo que se inventara nadie. Es **la altura de algo que da vueltas**. Por eso sale en todas partes: en una rueda, en un columpio, en un dedo, en la cuerda de una guitarra, en la luz.

En P1.4 usaste el seno y el coseno como quien usa el mando de la tele. Hoy abrimos el mando. Una hora larga, y la parada al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P1.4:** colgando, el seno es lo que la punta se va de lado, y el coseno, lo que baja, con un palo de 1 metro. El que vale todo en el ángulo 0 es el coseno.
>
> **De C1.1:** la derivada es la pendiente con los dos puntos muy juntos: cuánto cambia algo por cada pasito.
>
> **De C0.4:** el rompecabezas del marco: $\text{lado}^2 + \text{bajada}^2 = \text{diagonal}^2$.
>
> **De C1.3:** el simulador, entero: suma de fuerzas, aceleración, velocidad, posición.

---

## Parte 1 · El muro

![A la izquierda, una rueda con cuatro puntos marcados. A la derecha, la altura de la válvula según lo que ha girado: una onda que sube hasta 1 a los 90 grados, cruza el cero a los 180, baja hasta menos 1 a los 270 y vuelve](imagenes/C1.4_una_vuelta_desenrollada.png)

Sigue los colores. A 30 grados, la válvula está a media altura. A 90, arriba del todo. A 210 y a 330, por debajo del centro, a la misma profundidad. La línea de la derecha es la vuelta de la izquierda, **desenrollada**.

Muy bonito. Y quedan preguntas de sobra. ¿Por qué todo el mundo se empeña en medir los ángulos en radianes, con lo cómodos que son los grados? ¿A qué ritmo sube esa ola? ¿Y qué tiene que ver con lo que tarda un columpio?

> **¿Qué hay dentro del seno?**

---

## Parte 2 · Medir con un trozo de cuerda

### 2.1 · De dónde salen los 360

De la costumbre. A los astrónomos antiguos les venía bien 360 porque se parte sin decimales entre 2, 3, 4, 5, 6, 8, 9, 10 y 12, y porque se parece a los días del año. Podían haber puesto 100, o 400. A un círculo le da igual.

¿Habrá una manera de medir ángulos que **no** se haya inventado nadie? Una que salga del propio círculo. La hay, y solo hace falta una cuerda.

Corta una cuerda tan larga como el radio. Ponla en el borde, siguiendo la curva:

![Un círculo con un radio en azul y la misma longitud enrollada en el borde, en naranja. El ángulo que abarca es un radián. Hay marcas en 2, 3, 4, 5 y 6 radianes, y sobra un trocito](imagenes/C1.4_el_radian.png)

El ángulo que abarca es **un radián**. Sin inventar nada: un radio, enrollado.

Sigue poniendo cuerdas, una detrás de otra. ¿Cuántas caben en la vuelta? Seis… y sobra un trocito. **6,28**. Es así en un plato, en una plaza de toros y en la órbita de la Luna. La mitad de ese número es famosísima: 3,14, $\pi$, «pi». Es lo que mide el borde de cualquier círculo dividido entre lo que mide de ancho.

$$360 \text{ grados} = 2\pi \text{ radianes} \qquad 180 \text{ grados} = \pi \text{ radianes}$$

Y si en 180 grados hay 3,14 radianes, uno son 180 / 3,14 = **57,3 grados**. Ya sabes de dónde venía aquel número tan feo. No es el radián el que es raro: el raro es el grado.

### 2.2 · Para qué sirve

Para esto. Un radián es un largo de cuerda. Dos radianes, dos. Medio, medio. O sea, que lo que recorre la punta es:

$$\text{camino} = \text{largo} \cdot \text{ángulo}$$

Y ya está. Sin tablas ni números escondidos.

*(El «Tu turno 1»: la yema está a 12,5 centímetros de su nudillo, y este gira 60 grados. ¿Cuánto camina la yema? Primero, los grados a radianes, a mano: por π y entre 180. Después, por el largo. Ojo: sale en metros.)*

Haz tú la misma cuenta con **un solo grado**: 0,125 × 0,01745 = 0,0022. Dos milímetros. Si el sensor de un nudillo se equivoca en un grado, la yema está dos milímetros más allá de donde la mano cree. Para coger un vaso da igual. Para meter un tornillo en su agujero, es un fracaso. Por eso los sensores de los brazos industriales afinan hasta las milésimas de grado: con un brazo de un metro, un grado son casi dos **centímetros**.

---

## Parte 3 · Las dos olas

### 3.1 · Mirarlas despacio

![El seno y el coseno en una vuelta entera. Son la misma onda, una adelantada 90 grados. Donde una está en lo alto, la otra cruza el cero](imagenes/C1.4_dos_ondas.png)

El seno, en naranja. El coseno, en azul. Casi todo lo que hay que saber está en este dibujo:

- **Nunca pasan de 1 ni bajan de −1.** El palo mide 1. Con el sol encima, una sombra no puede ser más larga que el palo.
- **Son la misma ola**, una adelantada un cuarto de vuelta. Por eso en P1.4 bastó con tumbar el dedo para que se cambiaran los papeles.
- **Se repiten.** Una vuelta de más no cambia dónde está la punta. Quien ha dado una vuelta entera está donde estaba.
- **Donde una está en lo alto, la otra cruza el cero.** Donde una está más quieta, la otra cambia más deprisa que nunca.

Subraya esa última. Va a salir dos veces más en esta carta, y la segunda es de las que se recuerdan.

### 3.2 · Lo que no cambia

El palo, el lado y la bajada forman un triángulo con una esquina recta. Y para esos ya demostraste algo en C0.4, moviendo piezas dentro de un marco:

$$\text{lado}^2 + \text{bajada}^2 = \text{largo}^2$$

Es **Pitágoras**. Si quieres el largo, hay que deshacer el cuadrado, y eso lo hace la **raíz**: $\text{largo} = \sqrt{\text{lado}^2 + \text{bajada}^2}$.

*(El «Tu turno 2»: una bola a 0,24 metros de lado y 0,32 por debajo. ¿Cuánto mide el palo? El cuadrado de cada uno, la suma, y la raíz de todo. Si te sale 0,56, has sumado sin elevar: eso es ir por la acera, no en línea recta.)*

Después, el ojo mide un péndulo que no conoce en cinco posturas. El lado cambia. La bajada cambia. Y el largo le sale **siempre igual**: 33 centímetros.

> **Lo que no cambia cuando todo se mueve es lo que de verdad es el objeto.**

Un perro que corre se ve grande, pequeño, de frente, de lado. Tú ves *un* perro. En algún sitio de tu cabeza hay algo que busca lo que no cambia. La mano usará esta idea para reconocer su propio cuerpo.

Y si el palo mide 1, lo de arriba se escribe así: **el seno al cuadrado más el coseno al cuadrado dan siempre 1**. Lo que pierde uno lo gana el otro. Guárdalo también.

---

## Parte 4 · A qué ritmo sube la ola

### 4.1 · Descubrirlo midiendo

En C1.1 te quedé a deber una regla: la derivada del seno. Vamos a encontrarla como siempre, con un pasito $h$: el seno un poco más allá, menos el de ahora, entre $h$.

*(El «Tu turno 3» es esa línea. La celda la calcula en varios ángulos y te pone al lado el seno y el coseno. Busca en qué columna está la respuesta.)*

| Grados | Seno | Coseno | Pendiente del seno |
|---|---|---|---|
| 0 | 0 | 1 | **1** |
| 30 | 0,5 | 0,866 | **0,866** |
| 60 | 0,866 | 0,5 | **0,5** |
| 90 | 1 | 0 | **0** |
| 180 | 0 | −1 | **−1** |

**La derivada del seno es el coseno.** Es la última frase del dibujo de antes, la que subrayaste: donde el seno sube más deprisa, en el 0, el coseno está en lo alto. Donde el seno llega a la cima y no sube ni baja, el coseno vale cero.

### 4.2 · Verlo

El cuaderno lo descubre con números. Yo quiero que lo veas, porque cabe en un dibujo:

![Tres momentos del mismo pasito por el borde del círculo. A 0 grados, el pasito es casi vertical y todo es subir. A 40, sube una parte. A 90, el pasito es casi horizontal y no sube casi nada](imagenes/C1.4_un_pasito_por_el_circulo.png)

El seno es **la altura**. Un pasito por el borde, en naranja. ¿Cuánta altura has ganado? La barra azul.

- En el 0, el borde va derecho hacia arriba. Todo el paso es subir.
- En el 90, el borde va de lado. Caminas, pero no subes.
- En medio, una parte.

Y esa parte es la **sombra del pasito en la pared**. El borde del círculo siempre va en perpendicular al palo. Cuando el palo está tumbado, el paso está de pie; cuando el palo está de pie, el paso está tumbado. Así que la sombra vertical del paso funciona como la sombra horizontal del palo. Y la horizontal del palo es el **coseno**.

Por la misma razón, la derivada del coseno es el seno con un **menos**: al empezar a girar desde el 0, lo que ganas de altura lo pierdes de lado.

### 4.3 · Por qué radianes

Fíjate en una cosa que se cuela en ese dibujo sin hacer ruido. He dicho «un pasito $h$ por el borde». Pero $h$ era un trocito **de ángulo**. ¿Cómo sé que el paso por el borde mide lo mismo que el ángulo?

Porque **camino = largo × ángulo**, y el largo es 1. Eso solo es verdad en radianes. Si midieras en grados, un paso de 1 grado sería un camino de 0,01745, y ese número se te metería en la derivada:

> En radianes, la pendiente del seno en el 0 es **1,00000**. En grados, **0,01745**.

Una vez se perdona. Pero cuando llegues a las redes, aprender será seguir derivadas, una detrás de otra, millones de veces. Y ese 57,3 estaría en todas, como arena en la comida. Por eso MuJoCo y NumPy son tan pesados con los radianes. No es una manía. Es higiene.

> **En radianes: el camino es largo por ángulo, y la derivada del seno es el coseno.**

---

## Parte 5 · Un respiro

Una vuelta desenrollada es una ola. La ola sube al ritmo de su hermana. Y la cuerda manda.

> **Buen sitio para parar.** Lo que viene es el columpio: qué lo empuja, y por qué va siempre al mismo compás.

---

## Parte 6 · Un tobogán curvo

### 6.1 · La parte del peso que cuenta

El peso de la bola tira siempre hacia abajo, y siempre igual. Pero la bola no puede ir hacia abajo. El palo solo la deja ir **por el arco**. Así que del peso, solo cuenta la parte que va en esa dirección:

![Tres péndulos. Colgando, el peso tira del palo y no empuja nada por el arco. A 40 grados, una parte del peso empuja por el arco. A 90, todo el peso empuja](imagenes/C1.4_la_parte_que_empuja.png)

Piensa en un tobogán. Si está tumbado en el suelo, te sientas y no vas a ninguna parte, por mucho que peses. Si está casi vertical, caes a plomo. Cuanto más empinado, más parte de tu peso trabaja para ti. El péndulo va por un tobogán **curvo**: abajo es llano, y a los lados es una pared.

Nada en el 0, todo en el 90. ¿Quién es ese? El **seno**. La aceleración por el arco es $g \cdot \sin(\text{ángulo})$. Y tira siempre **hacia el centro**: si la bola está a la derecha, hacia la izquierda. De ahí un signo menos.

Falta un detalle. La bisagra no cuenta metros, cuenta ángulo. Pero sabes pasar de uno a otro: camino = largo × ángulo, luego ángulo = camino / largo. Con la aceleración, igual, dividir entre el largo:

$$\text{aceleración del giro} = -\frac{g}{\text{largo}} \cdot \sin(\text{ángulo})$$

Busca la masa. No está. Se fue, como en la caída: tu primo y tú.

### 6.2 · Una línea

*(El «Tu turno 4» es esa fórmula. La celda la mete en tu simulador de P1.2 y lo compara con MuJoCo durante 3 segundos, desde 60 grados y desde 150.)*

Fíjate en lo que has tocado: **una línea**. El simulador de caídas se ha convertido en uno de péndulos. El bucle es el mismo: velocidad nueva, posición nueva. Lo que cambia es la fuerza. La física entera es ese bucle con distintos inquilinos.

Desde 60 grados sale una ola. Desde 150, algo más raro: arriba, la bola se queda casi parada un buen rato, como si dudara. Allí el seno es pequeño. El tobogán, cerca de la punta de arriba, vuelve a ser llano.

(El tuyo y el de MuJoCo se separan grado y medio al cabo de 3 segundos. No es un fallo tuyo. Para ti la bola es un punto. Para MuJoCo es una bola de 4 centímetros que, además de ir y venir, **da vueltas** sobre sí misma, y eso cuesta. Si haces como si el palo midiera 40,16 centímetros en vez de 40, las dos curvas son la misma. Se llama *inercia de giro*, y te la encontrarás más adelante.)

### 6.3 · De cerca, una recta

| Grados | En radianes | Seno |
|---|---|---|
| 1 | 0,0175 | 0,0175 |
| 5 | 0,0873 | 0,0872 |
| 10 | 0,1745 | 0,1736 |
| 20 | 0,3491 | 0,3420 |
| 45 | 0,7854 | 0,7071 |
| 90 | 1,5708 | 1,0000 |

Hasta unos 20 grados, el seno y el ángulo son casi el mismo número. Es la calle plana del puerto de montaña, de C0.5: de cerca, toda curva parece una recta.

Y eso quiere decir algo muy concreto. En un balanceo corto, la fuerza que te devuelve al centro es **proporcional a lo que te has apartado**. El doble de lejos, el doble de tirón.

Algo que tira hacia el centro, y más cuanto más te alejas. ¿Conoces algo que haga eso? Un **muelle**. Es el tema 1.5. Dentro de un columpio hay un muelle escondido.

### 6.4 · Los tres renglones

Te prometí el compás. Un palo cuatro veces más largo tarda **el doble**. ¿Por qué el doble, y no cuatro veces más?

1. Soltado desde el mismo ángulo, la aceleración por el arco es la misma: $g \cdot \sin$. El largo no sale.
2. Pero el arco es **cuatro veces más largo**. Cuatro veces más camino.
3. Y en C1.2 aprendiste que el camino crece con el **cuadrado** del tiempo. Para recorrer cuatro veces más hace falta el **doble** de tiempo.

Ya está. Si se hace la cuenta entera, para balanceos cortos sale:

$$T = 2\pi \sqrt{\frac{\text{largo}}{g}}$$

$T$ es el **periodo**: lo que tarda en ir y volver. No te la demuestro hoy, porque el $2\pi$ exacto pide un poco más de carrete. Pero mira si te la crees:

- Más largo, más tarda. Y con una raíz: cuatro veces más largo, el doble. Bien.
- Más gravedad, menos tarda. En la Luna, el mismo péndulo de 40 centímetros tarda 3,1 segundos en vez de 1,27. Lo he cronometrado. Bien.
- La masa no aparece. Tu primo. Bien.
- Las unidades: metros entre metros por segundo al cuadrado dejan segundos al cuadrado, y la raíz, **segundos**. Bien.

Cuando te den una fórmula y no puedas demostrarla, haz siempre esto. Zarandéala un poco, a ver si se cae algo.

*(El «Tu turno 5»: quieres un péndulo que tarde 1 segundo justo. ¿Cuánto mide el palo? Despejada, la fórmula es $g \cdot (T / 2\pi)^2$. Cuidado: se divide entre **todo** el $2\pi$, así que va entre paréntesis. Salen unos 25 centímetros. Para que cada tic y cada tac duren un segundo hace falta un metro. Por eso los relojes de pared del abuelo son armarios.)*

### 6.5 · Dónde se rompe

«Para balanceos cortos». ¿Y si no son cortos? Los he cronometrado todos, desde 10 grados hasta casi boca abajo:

![Lo que tarda el péndulo según desde dónde se suelta. Hasta 60 grados va casi igual que la fórmula, a los 90 tarda 1,5 segundos y desde 179 casi 5](imagenes/C1.4_la_formula_y_la_verdad.png)

Hasta 30 grados, la fórmula casi clava. A 60 ya se nota. A 90 falla un 15 %. Y desde 179 tarda **cinco segundos**: cuatro veces más. Ahí arriba el tobogán es llano, y la bola se lo piensa muchísimo antes de caer.

La fórmula no es falsa. Se hizo suponiendo que el seno y el ángulo son lo mismo, y vale **mientras eso sea verdad**. Toda fórmula tiene su barrio. Lo malo no es que tenga vallas. Lo malo es no saber dónde están.

---

## Parte 7 · La fila y la columna se reparten el trabajo

### 7.1 · El ojo ciego

En P0.5, la mano descubrió algo raro: hay posturas en las que mueve el dedo y **la yema casi no cambia de fila**. Allí lo llamamos ir a ciegas. Ahora puedes explicarlo.

La fila de la bola depende del **coseno**. ¿A qué ritmo cambia el coseno? Al del seno (con un menos). Y cuando el péndulo cuelga, el seno vale **cero**. O sea, que ahí la fila no cambia.

Lo he comprobado. Colgando recto, giro el péndulo grado a grado y miro la foto. Hasta los 7 grados, **la fila no se mueve ni una vez**. Siete grados enteros en los que, para un ojo que solo mira filas, no ha pasado nada. Y mientras tanto la columna se ha movido 14 píxeles.

A los 90 grados ocurre justo al revés: la columna está ciega y la fila ve de maravilla. Es la frase que subrayaste: donde una está quieta, la otra cambia más deprisa que nunca.

### 7.2 · Las dos juntas

El cuaderno mide el ángulo de tres maneras: usando solo la fila, solo la columna, o las dos:

![El error del ojo según el ángulo. Con solo la fila, más de 4 grados cuando cuelga y casi nada en horizontal. Con solo la columna, al revés. Con las dos, una décima de grado en todas partes](imagenes/C1.4_fila_y_columna.png)

Solo la fila: 4,4 grados de error colgando, y casi nada en horizontal. Solo la columna: exactamente lo contrario. Con las dos, **poco más de una décima de grado, en todas partes**.

No es suerte. Es Pitágoras: seno al cuadrado más coseno al cuadrado, siempre 1. Lo que una deja de ver lo ve la otra, y entre las dos ven siempre lo mismo. Son dos guardias en un faro que se turnan sin haberse puesto de acuerdo.

Quédate con la idea, que es más grande que el péndulo:

> **Dos medidas que fallan en sitios distintos valen mucho más que una sola medida buena.**

Es lo de C1.2, el cuerpo y el ojo. Por eso la mano tendrá vista y tacto. Y hay una consecuencia que a mucha gente le cuesta dinero: si a una red le das solo la fila, no puede aprender lo que la fila no cuenta. Da igual lo grande que sea y las horas que entrene. **La información que no entra no se puede adivinar.** Es el tren en el andén, otra vez.

---

## Parte 8 · Los tropiezos de siempre

| El tropiezo | Ejemplo | Cómo es |
|---|---|---|
| Dar grados a un seno | `np.sin(90)` da 0,894 | `np.sin(np.radians(90))` da 1 |
| «El doble de ángulo, el doble de seno» | seno de 60 = 2 × 0,5 = 1 | Es 0,866. Solo vale con ángulos pequeños |
| Cambiar seno por coseno | | Prueba con el 0: el coseno es 1, y el seno, 0 |
| Sumar los lados sin elevar | 0,24 + 0,32 = 0,56 | La raíz de la suma de cuadrados: 0,4 |
| Olvidar el menos del péndulo | La bola se escapa hacia arriba | La fuerza devuelve al centro |
| Camino = largo × ángulo, en grados | 0,125 × 60 = 7,5 metros de yema | Solo en radianes |

---

## Parte 9 · Lo que está simplificado

- **La bola no es un punto.** Lo has visto: grado y medio en tres segundos.
- **No hay freno.** Este péndulo no se pararía nunca. Uno de verdad roza con el aire y con su bisagra. Es justo lo que añade el tema 1.5.
- **La fórmula del periodo** es para balanceos cortos. Ya conoces sus vallas.
- **Una bisagra, y en un plano.** Con varias seguidas y en cualquier dirección hacen falta vectores y matrices, en el 3.6.
- **La cámara mira de frente.** Si mira en diagonal, el círculo se ve como un plato de lado. Es el 2.4.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques de los mundos son los de P1.4.

| Orden | Qué hace |
|---|---|
| `desenrollar()`, `el_radian()`, `seno_y_coseno()` | Los tres dibujos de los apartados 2, 3 y 4 |
| `cuanto_falla_el_ojo(grados)` | Coloca el péndulo en 17 ángulos muy próximos y calcula cada uno de las tres maneras |
| `np.arcsin(x)`, `np.arccos(x)` | Al revés que el seno y el coseno: de la sombra al ángulo |
| `np.clip(x, -1, 1)` | Suelo y techo. El ojo, al redondear, a veces ve una sombra más larga que el palo, y eso no corresponde a ningún ángulo |
| `zip(cuadros, [60, 150])` | Recorre dos listas a la vez, como una cremallera: la primera gráfica con el primer ángulo, la segunda con el segundo |
| `for k, nombre, color in […]` | Tres vueltas con tres datos cada una |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Radián | Un radio, enrollado en el borde. Unos 57,3 grados |
| $\pi$ | 3,14159… Lo que mide el borde de un círculo entre su anchura |
| Pitágoras | Lado² + bajada² = largo². Lo que pierde uno lo gana el otro |
| Raíz cuadrada | Deshacer el cuadrado: la de 9 es 3 |
| Periodo, $T$ | Lo que tarda algo que va y viene en volver a empezar |
| Velocidad de giro | Cuánto cambia el ángulo por segundo. En radianes |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y una vuelta desenrollada | Recuadro y Parte 1 |
| 3. El radián | Parte 2 |
| 4. Seno y coseno, vistos enteros | Parte 3 |
| 5. La derivada del seno | Partes 4 y 5 |
| 6. Qué fuerza mueve un péndulo | Parte 6 |
| 7. La fila y la columna | Parte 7 |
| 8 y 9. Errores típicos y simplificado | Partes 8 y 9 |
| 10 y 11. Por dentro y palabras | Partes 10 y 11 |

Unas dos horas. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: una bici del revés, una rueda que gira despacio, y alguien al lado que desenrolla un papel larguísimo donde ha quedado dibujado el mar.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Tu péndulo no se para nunca. Es muy elegante, y para un dedo es una catástrofe: imagina uno que, para señalar algo, se pasara diez minutos yendo y viniendo. En P1.5 le ponemos un muelle y un freno, y buscamos el punto justo entre el flan y la melaza. Si algo de hoy no ha entrado, vuelve al dibujo del pasito, el de la Parte 4.2. Con él se entiende la mitad de la carta.
