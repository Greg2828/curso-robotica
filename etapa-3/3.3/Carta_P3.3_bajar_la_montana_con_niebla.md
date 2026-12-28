# Carta del cuaderno P3.3

## Bajar tocando con el pie

*Para leer antes de abrir `P3.3_bajar_la_montana_con_niebla.ipynb`. Va después de la carta de C3.2.*

---

Querido nieto:

Una vez se nos hizo de noche en el monte. Éramos tres, con una linterna, y a la media hora la linterna dijo que hasta ahí. Luego bajó la niebla. No se veía ni la mano delante de la cara.

El pueblo estaba abajo, en el valle. ¿Por dónde? Ni idea. Pero el que nos guiaba no se puso nervioso. Alargó un pie, tanteó el suelo a un lado, tanteó al otro, y dijo: «por aquí cae». Dio un paso corto. Y otra vez el pie. *Por aquí cae.* Otro paso.

Tardamos lo nuestro. Pero llegamos, y sin mapa. Nunca supo dónde estaba el pueblo. Solo supo, cada vez, **hacia dónde bajaba el suelo donde tenía el pie**.

Ese es el algoritmo de hoy. **Entero.** No es un resumen para niños. Se llama *descenso de gradiente*, y con él se ha entrenado prácticamente toda red neuronal que hayas visto funcionar: la que traduce, la que reconoce una cara, la que conduce. Lo vas a escribir tú, y cabe en una línea.

Una hora de lectura. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P3.2:** el valle. Cada punto del mapa es una recta distinta, y la altura, lo mal que lo hace. El −1,65 y el 252 son el fondo.
>
> **De C1.1:** la derivada es la cuesta: cuánto cambia el resultado si muevo un poquito la entrada.
>
> **De C3.2:** el castigo al cuadrado tiene forma de cuenco, suave, sin esquinas.
>
> **De C3.1:** contar en desviaciones.

---

## Parte 1 · El muro

![Dos momentos. En el primer gesto, la cruz blanca de la predicción está lejos de la yema roja. En el gesto 46, la cruz cae encima de la yema](imagenes/P3.3_la_cruz.png)

La cruz blanca es lo que la mano **predice** antes de moverse: «mi yema aparecerá ahí». Después hace el gesto, mira dónde está de verdad, y corrige sus mandos **un poquito**.

En el primero no sabe nada. Dice «en el centro de la foto», por decir algo. En los diez primeros gestos falla unos 61 píxeles. En los veinte últimos, 10.

No ha usado el álbum. No ha guardado nada. Cada experiencia le ha servido **una vez**, y la ha olvidado.

En C3.2 encontraste el fondo del valle con una fórmula. Pero esa fórmula solo sirve para rectas. Una red neuronal no tiene fórmula. Tiene un paisaje de miles de mandos, y niebla.

> **¿Cómo se baja un valle que no se ve?**

---

## Parte 2 · Tantear

Empezamos con **un solo mando**, la inclinación *a* de la recta de ayer. El otro, *b*, lo dejamos quieto en 252. Cada *a* tiene su castigo, la media de los fallos al cuadrado:

| a | Castigo |
|---|---|
| 0 | 53,6 |
| −1 | 13,2 |
| −2 | 7,8 |
| −3 | 37,6 |

Tú ves la tabla entera, y ves que el fondo anda entre −1 y −2. **Ella no.** Ella está en *a = 0*, y solo sabe que ahí el castigo es 53,6.

Así que alarga el pie. Un poquito a la derecha, a 0,1. Un poquito a la izquierda, a −0,1:

```text
   a la derecha    castigo(0,1)    =   59,6
   a la izquierda  castigo(−0,1)   =   48,0
                                      ──────
   diferencia                          11,6

   entre los dos pies hay 0,2         11,6 / 0,2   =   58
```

La cuesta vale **58**. Es la derivada de C1.1, medida con la bota:

$$\text{cuesta} \approx \frac{\text{castigo}(a + h) - \text{castigo}(a - h)}{2h}$$

La *h* es lo que alargas el pie. El cuaderno usa una milésima.

*(El «Tu turno 1» es esa línea. Recibe **cualquier** función y un sitio. Los paréntesis de abajo hacen falta: sin ellos, divides entre 2 y luego multiplicas por h.)*

Ese 58 te dice dos cosas, y conviene separarlas:

- **El signo dice hacia dónde.** Positiva: el suelo sube hacia la derecha. El valle está a la izquierda.
- **El tamaño dice cuánta prisa hay.** En *a = 0*, 58. En −1, 23. En −1,65, un 0,1: casi llano. Has llegado.

---

## Parte 3 · La línea más importante del curso

La cuesta señala hacia **arriba**. Tú quieres bajar. Así que vas **en contra**: se resta. Y no la cuesta entera, que sería tirarse de cabeza, sino un pellizco. A ese pellizco lo llamamos **paso**:

```text
   mando nuevo   =   mando   −   paso  ×  cuesta
```

Apréndetela. Es el corazón del aprendizaje automático. Lo demás son maneras de calcular la cuesta.

*(El «Tu turno 2» es esa línea. Es una resta. Si sumas, subes el monte.)*

Con un paso de 0,02, desde el 0:

```text
   0        −  0,02 × 58     =   −1,16
   −1,16    −  0,02 × 17     =   −1,51
   −1,51    −  0,02 × 5      =   −1,61
   −1,61    −  0,02 × 1,5    =   −1,64
```

Fíjate en la segunda columna: 58, 17, 5, 1,5. La cuesta se va acabando, y los pasos **se acortan solos**. No hay que decirle que frene.

¿Y cómo se elige el paso? Mira los cuatro que prueba el cuaderno:

![Cuatro cuencos con el camino de 25 pasos. Con el paso enano avanza muy poco. Con el bueno llega en cinco. Con el grande rebota de lado a lado y se acerca. Con el demasiado grande rebota cada vez más arriba](imagenes/P3.3_cuatro_pasos.png)

- El **enano**, 0,0005: va bien encaminado, y a los 25 pasos sigue en −0,59. Se hará viejo por el camino.
- El **bueno**, 0,02: en cinco está abajo.
- El **grande**, 0,054: se pasa de largo, da en la otra ladera, vuelve, se pasa… Rebota, y aun así acaba llegando.
- El **demasiado**, 0,06: cada rebote es **más alto** que el anterior. −3,5, 0,4, −3,9, 0,8, −4,4… A los 25 va por −22. Explota.

De 0,054 a 0,06 no hay casi nada. Uno llega y el otro sale volando. ¿Dónde has visto ya esto? En C1.5, con el muelle y los pasos de tiempo largos. Conducir mirando la carretera cada diez segundos. **No es una casualidad: son las mismas matemáticas**, y lo verás en C3.3.

> **Se baja restando paso × cuesta. Si el paso es corto, no llegas. Si es largo, sales disparado.**

---

## Parte 4 · Muchos mandos a la vez

### 4.1 · Una cuesta por mando

En el monte no hay solo izquierda y derecha. También hay delante y detrás. Con dos mandos se hace lo mismo **con cada uno**: la cuesta de *a*, dejando quieto *b*; y la de *b*, dejando quieto *a*. Al conjunto de todas las cuestas lo llaman **gradiente**. Ya puedes decirlo en una cena.

Tantear funciona, pero sale caro. Hay que calcular el castigo **dos veces por mando**. Con un millón de mandos sería una locura. Por suerte, derivando salen dos fórmulas exactas (de dónde, en C3.3):

$$\text{cuesta de } a = 2 \cdot \text{media de }(\text{fallo} \cdot x) \qquad \text{cuesta de } b = 2 \cdot \text{media de }(\text{fallo})$$

El *fallo* es la predicción menos la verdad. Léelas despacio, que tienen mucho sentido. Si la recta se pasa por arriba, los fallos son positivos, la cuesta de *b* sale positiva, y al restarla *b* **baja**. Justo lo que hacía falta. Y a *a* se le echa la culpa **en proporción a la entrada**: con una orden de 8 grados, *a* tiene mucho que ver con el resultado; con una orden de 0, ninguna.

A mano, con dos recuerdos. Las órdenes, 1 y 3. Lo que se vio, 0 y 2. Los mandos, *a = 1* y *b = 1*:

```text
   orden    predice    vio    fallo    fallo × orden
     1         2        0       2            2
     3         4        2       2            6
                              media 2      media 4

   cuesta de a  =  2 × 4  =  8            cuesta de b  =  2 × 2  =  4
```

*(El «Tu turno 3» son esas dos líneas. La celda las compara con las que salen a tientas: 58,0 y 58,0. Es lo primero que hace un profesional cuando escribe una red desde cero. Es la mejor manera de cazar un signo mal puesto.)*

### 4.2 · El bucle entero

Ya tienes todas las piezas. Un entrenamiento es esto, y nunca será mucho más que esto:

```text
   empieza en cualquier sitio
   repite muchas veces:
        calcula las cuestas
        da un paso con cada mando
```

*(El «Tu turno 4» completa las dos líneas de los pasos con tu función `un_paso`. Cada mando, con su cuesta.)*

![A la izquierda, la recta después de 0, 10, 25 y 400 pasos: empieza abajo del todo y va subiendo hasta meterse en la nube. A la derecha, el error según los pasos: baja deprisa y luego se aplana](imagenes/P3.3_a_ciegas.png)

A los 400 pasos: *a = −1,653, b = 251,89*, error 2,384. La fórmula exacta de Gauss: *−1,653, 251,89, 2,384*. **El mismo sitio.** Sin fórmula. Solo con «¿hacia dónde cae?», cuatrocientas veces.

La gráfica de la derecha es, seguramente, la más mirada del mundo en inteligencia artificial. Se llama **curva de aprendizaje**. Baja deprisa al principio y luego se aplana. Hay gente que se pasa la noche mirando una.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** El pie a un lado, el pie al otro, y un paso en contra de la cuesta. Con eso has llegado al mismo sitio que Gauss.

---

## Parte 6 · Del cañón al cuenco

### 6.1 · Cuatro motores

Ayer se nos quedó clavada la **fila** de la yema. Con un motor, la mejor recta fallaba 26 píxeles, porque dependía de tres a la vez. Pues démosle los cuatro:

```text
   predicción  =  p0·nudillo  +  p1·lado  +  p2·medio  +  p3·punta  +  b
```

Es la cuenta del mercado: los kilos de cada cosa por su precio, y se suma. Cuatro mandos que multiplican, que se llaman **pesos**, y uno que suma.

En NumPy, con una tabla de cuatro columnas: `(entradas * pesos).sum(axis=1) + b`. Cada columna por su peso, y se suma a lo ancho.

### 6.2 · El desastre

Se entrena tal cual. Con un paso normal, **explota** a los diez pasos. Con uno pequeño no explota, pero después de dos mil la columna sigue fallando 67 píxeles. La recta de ayer, con *un* motor, fallaba 2,4.

¿Le damos más información y lo hace peor? ¿Qué pasa aquí?

Que las entradas son muy distintas. El nudillo anda entre 10 y 75. El lado, entre −8 y 8. Y el valle ya no es un cuenco. Es un **cañón**, larguísimo y estrecho, con paredes de piedra. ¿Qué paso le pones? Si es largo, te estampas contra la pared de enfrente, y rebotas, y explotas. Si es corto, para no estamparte, tardas una eternidad en recorrer el cañón a lo largo. **No hay paso bueno.** Lo que sirve para una dirección no sirve para la otra.

La solución ya la escribiste, en C3.1, el día del pediatra. Contar cada entrada **en desviaciones**. Todas pasan a ir, más o menos, de −2 a 2. Y el cañón se vuelve cuenco.

*(El «Tu turno 5» es una palabra: llamar a tu función `en_desviaciones`, que ya sirve para una tabla entera, columna a columna.)*

![A la izquierda, el error de la columna y de la fila, que llegan al fondo en menos de 50 pasos. A la derecha, los pesos de cada motor en la fila: nudillo 20, lado casi 0, medio 21 y punta 8](imagenes/P3.3_del_canon_al_cuenco.png)

De explotar, a llegar al fondo en cincuenta pasos. Con los mismos datos y el mismo algoritmo. **Solo has cambiado las unidades.** La columna baja a 1,8 píxeles. La fila, de 26 a 15.

Y ahora mira las barras. La mano ha descubierto **qué motores suben y bajan la yema**: el nudillo y el medio, mucho; la punta, algo. Y el de lado, nada. Nadie se lo ha dicho. Como todas las entradas están en la misma escala, los pesos se pueden comparar. Se pueden **leer**. Con las redes grandes echaremos esto muchísimo de menos.

> **Antes de entrenar nada, pon todas las entradas en la misma escala.**

---

## Parte 7 · Aprender mientras vives

### 7.1 · Un recuerdo cada vez

En la Parte 4, cada paso preguntaba a los dos mil recuerdos. En el vídeo del principio, la mano hacía otra cosa. Miraba **uno**, el que acababa de vivir, y daba un pasito.

Con un solo caso, la cuesta sale temblorosa, a veces equivocada. Es fiarse de una anécdota. Pero de media apunta hacia abajo, y es baratísima. Y tiene una ventaja que no tiene ninguna otra manera de aprender: **no para nunca**.

### 7.2 · Una faena

Cuando ya sabe, le movemos el ojo **tres centímetros**. Y lo hacemos con dos manos. Una sigue aprendiendo. A la otra le ponemos el paso a cero: ya sabe bastante, dice, y no piensa aprender más.

![Fallo a lo largo de 300 gestos. Baja de 55 a unos 13. En el gesto 200 se mueve el ojo y las dos saltan a unos 30. La que sigue aprendiendo vuelve a 13. La que dejó de aprender se queda en 34](imagenes/P3.3_el_golpe.png)

Las dos se despistan. La que aprende está curada en unos **veinte gestos**. La otra seguirá fallando 34 píxeles **para siempre**, con toda la seguridad de quien aprobó hace años.

Y ahora he hecho lo que no hace el cuaderno. A la que se había adaptado al ojo torcido, **se lo he vuelto a poner recto**. ¿Qué pasa? Que falla. **26 píxeles.** Con el ojo en su sitio de toda la vida. Se había acostumbrado al torcido. A los pocos gestos, vuelve a 13.

Ese experimento se hace con personas. Te ponen unas gafas que desvían la vista hacia un lado. Vas a coger un vaso y fallas. A los pocos intentos, aciertas. Te las quitan… y fallas **hacia el otro lado**. Tus mandos se habían movido.

Eso sí, no te confundas. Ninguna de las dos sabe que le han movido el ojo. La que aprende no ha entendido nada: ha notado que fallaba, y ha girado ruedas. Distinguir «me han movido la cámara» de «se me ha torcido un dedo» es mucho más difícil. Será el 3.9.

---

## Parte 8 · Dónde se rompe

### 8.1 · Con un solo recuerdo hay que ir con más tiento

Preguntando a los dos mil, en desviaciones, he llegado a dar pasos de **0,9** sin problema. Perdona muchísimo. Así que he pensado: pues en directo también, y aprenderá antes. Esto es lo que ha pasado:

| Paso, aprendiendo gesto a gesto | Fallo antes del golpe | Diez gestos después | Al final |
|---|---|---|---|
| 0,005 | 18 | 34 | 22: aún no se ha repuesto |
| **0,04** | **13** | 21 | **13** |
| 0,15 | 35, con sustos de 124 | 57 | 27 |
| 0,25 | explota: miles de millones | | |

Con 0,15 ya no hay quien viva. Cada anécdota le hace cambiar de opinión entera. Con 0,25 sale volando. Un solo recuerdo puede ser raro, un dedo muy encogido, y su cuesta, enorme. Entre dos mil se diluye. A solas, **manda él**. Cuantos menos testigos escuchas, más cortos tienen que ser tus pasos.

### 8.2 · El signo

Cambia el menos por un más en la línea más importante del curso. El error, paso a paso: **102, 122, 146, 174, 209**. No hay ningún mensaje en rojo. El programa funciona perfectamente. Solo que sube el monte, con la misma aplicación con que lo bajaría. Si ves que el error crece desde el primer paso, aunque el paso sea diminuto, no busques más: es el signo.

---

## Parte 9 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?** Ahora, los cuatro motores del dedo. Se le escapa cómo **se combinan**. Para ella, doblar la punta aporta siempre lo mismo, esté el nudillo estirado o doblado. Y no es verdad.

**2. ¿Qué cree sobre su cuerpo y su entorno?** Que el mundo es una **suma**. La *prueba 1* lo desmiente:

![Los fallos en la fila según lo doblado que está el dedo dibujan una joroba: negativos con el dedo estirado, positivos a medio doblar y negativos otra vez muy cerrado](imagenes/P3.3_recta_en_mundo_redondo.png)

Una joroba clarísima. Falla hacia un lado con el dedo estirado o muy cerrado, y hacia el otro a medio doblar. Esos 15 píxeles que quedan no son ruido. Son **su manera de pensar**, que es recta en un mundo redondo.

**3. ¿Cómo decide?** Sigue multiplicando y sumando.

**4. ¿Qué ha cambiado dentro al aprender?** Cinco números. Y sabemos *cómo*: cada uno se movió en contra de su culpa. En la *prueba 2* se empieza en tres sitios al azar, lejísimos unos de otros, y los tres acaban en los mismos pesos: 20,0, 0,5, 21,4 y 8,1. Solo hay un valle, y todas las aguas van al mismo río. Con una red, esto dejará de ser cierto.

**5. ¿Qué ayuda necesita ahora?** Más práctica, no: ya está en el fondo de su valle. Más entradas, tampoco. Necesita **poder doblarse**. Una recta no puede. Una neurona, sí. Es el tema siguiente.

---

## Parte 10 · Dónde está hoy el aprendizaje

Mira lo que ha pasado en dos cuadernos. En el 3.2 ajustaste la recta tú, a ojo. Hoy lo ha hecho una regla que **no sabe qué es una recta**. Ni una yema, ni una mano. Solo sabe bajar. Todo lo que aprenda el robot de aquí a la etapa 16 saldrá de esa misma línea.

**¿Y un bebé?** Predecir, fallar y corregir un poco se parece a cómo creemos que afina sus movimientos una persona. Las gafas torcidas lo sugieren.

**Dónde falla la comparación.** Tu cerebro no calcula derivadas con una fórmula, y todavía se discute cómo se reparte la culpa entre sus neuronas. Además, tú no olvidas cada experiencia nada más usarla. Yo de aquella noche en el monte me acuerdo muy bien.

---

## Parte 11 · El hito

**Llegar al mismo error que la mejor recta posible.**

Con tus funciones se entrenan **ocho** predicciones, columna y fila de las cuatro yemas, cada una con los cuatro motores de su dedo y 1 500 recuerdos. Se examinan con los 500 que no han visto. La mejor posible la calcula NumPy con la fórmula exacta. Tienes que quedarte a menos de un **1 %** en las ocho.

*(El «Tu turno 6» es elegir dos números: cuántos pasos, y de qué tamaño. Tienes todo para decidirlo. Mira en la figura de la Parte 6 cuándo se aplanan las curvas, y acuérdate de que el cuenco perdona, pero no lo perdona todo: con 1, explota.)*

En la prueba del cuaderno salieron clavadas las ocho. La columna del índice, 1,95. La fila, 15,07. La mejor recta posible, **los mismos números**.

| Línea | Cómo leerla |
|---|---|
| `fallo[:, None]` | Pone de pie una fila de 2 000 números: 2 000 filas y una columna. Así se puede multiplicar por las cuatro entradas |
| `np.column_stack([z, np.ones(2000)])` | Añade una columna de unos: es la «entrada» del mando `b` |
| `np.linalg.lstsq(…)` | Los mínimos cuadrados de C3.2 con varias entradas, resueltos con álgebra. Será del 3.7 |
| `n // 2` y `n % 2` | El cociente y el resto. Los huevos en cajas |

---

## Parte 12 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P3.2.

| Orden | Qué hace |
|---|---|
| Bloque «Lo que ya escribiste» | `en_desviaciones`, `recta`, `error_tipico` y `separar`. Son **tuyas**, y ya están en el taller |
| `aprender_en_directo(…)` | Predice, se mueve, mira y corrige, un gesto cada vez |
| `pesos @ z` | La suma de productos: cada peso por su entrada. Aquí hay dos filas de pesos, una para la columna y otra para la fila |
| `np.outer(fallo, z)` | Todas las multiplicaciones de un fallo por una entrada: la culpa de cada peso |
| `(HASTA - DESDE) / np.sqrt(12)` | La desviación de un número sorteado por igual entre dos topes. Así puede contar en desviaciones sin tener el álbum |

---

## Parte 13 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Números enormes, `nan` o `inf` | El paso es demasiado grande. Divídelo entre 10 |
| El error **sube** desde el primer paso | Has sumado en vez de restar |
| El error baja, pero lentísimo | Paso corto, o entradas sin preparar |
| Las cuestas no coinciden con las de a tientas | El fallo es predicción **menos** verdad, y no al revés |

---

## Parte 14 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Descenso de gradiente | Mirar hacia dónde baja el error y dar un paso hacia ahí, muchas veces |
| Gradiente | Las cuestas de todos los mandos, juntas |
| Tasa de aprendizaje, *learning rate* | El tamaño del paso |
| Peso | El mando que multiplica a una entrada. El precio del kilo |
| Curva de aprendizaje | El error, paso a paso |

*Mando − paso × cuesta* vuelve en el 3.4, el 3.5, el 3.7, el 3.8 y en toda la etapa 5. El tamaño del paso, en el 3.11, el taller de averías. Poner las entradas en la misma escala, antes de cualquier red. Y seguir aprendiendo en marcha, en el 15.4, con el robot de verdad.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y aprender en directo | Recuadro y Parte 1 |
| 3. Tocar el suelo con el pie | Parte 2 |
| 4. Dar el paso | Parte 3 |
| 5. Muchos mandos a la vez | Partes 4 y 5 |
| 6. Cuatro entradas | Parte 6 |
| 7. Aprender mientras vive | Partes 7 y 8.1 |
| 8. La mente del robot | Parte 9 |
| 9. Dónde está el aprendizaje | Partes 7.2 y 10 |
| 10. Hito 3.3 | Parte 11 |
| 11 a 13. Por dentro, problemas y palabras | Partes 12, 13 y 14 |

Unas dos horas. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: tres personas en la niebla, y un pie que tantea en el aire. A un lado. Al otro. «Por aquí cae.»

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C3.3 abrimos la cuesta y miramos dentro: cuál es exactamente el paso más largo que no explota, y por qué el muelle de la etapa 1 y el aprendizaje se rompen por el mismo sitio. Si algo de hoy se te resiste, repite a mano los cuatro pasos de la Parte 3 con una calculadora. 58, 17, 5, 1,5. Cuando veas que la cuesta se acaba sola, lo tienes.
