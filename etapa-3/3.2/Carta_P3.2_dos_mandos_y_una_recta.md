# Carta del cuaderno P3.2

## La radio de dos mandos

*Para leer antes de abrir `P3.2_dos_mandos_y_una_recta.ipynb`. Va después de la carta de C3.1.*

---

Querido nieto:

Mi padre tenía una radio de las de antes, con dos ruedas. No había números que valieran: el papel del dial se había borrado. Para coger una emisora girabas la primera, despacito, y escuchabas. *Shhhh.* Un poco más. *Shhhh-buenas-noches-shhh.* Te has pasado. Atrás. Ahí. Luego la segunda rueda, un pelín. Y de pronto la voz, limpia, como si estuviera en la cocina.

Fíjate en lo que hacía aquel hombre. No sabía en qué frecuencia estaba nada. No había leído el manual. Solo tenía dos cosas: **unos mandos** y **una oreja** que le decía si iba a mejor o a peor. Con eso basta. Giras, escuchas, corriges.

Eso es aprender. No es una manera de hablar. Las inteligencias artificiales más famosas del mundo son esa radio, con cientos de miles de millones de ruedas en vez de dos. Y la oreja se llama *error*.

En P2.5, la mano sabía hacer cosas porque se **acordaba** de dos mil experiencias. Hoy vas a tirar el álbum a la basura y quedarte con **dos números**. Y seguirá acertando.

Una hora de lectura. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P2.5:** el álbum. Dos mil recuerdos con lo que ordené, lo que sentí y dónde vi cada yema.
>
> **De C0.5:** una recta tiene una pendiente, lo que sube por cada paso, y una altura de salida.
>
> **De C2.5:** la desviación. Restar la media, elevar al cuadrado, hacer la media y la raíz.
>
> **De C3.1:** la correlación, *r*. Y contar cada cosa en desviaciones.

---

## Parte 1 · El muro

![La mano con el dedo índice inclinado hacia un lado y hacia el otro. Una raya blanca vertical pasa por la yema roja en las dos fotos](imagenes/P3.2_la_raya.png)

El índice se va a un lado y a otro. La **raya blanca** se dibuja *antes* de mirar la foto. Solo con la orden que se va a dar. Y cae encima de la yema.

No hay álbum detrás. Ni geometría, ni focal, ni cámara. Solo esta cuenta:

```text
   columna  =  −1,7  ×  orden   +   252
```

> **¿De dónde salen el −1,7 y el 252?**

---

## Parte 2 · Los dos mandos

### 2.1 · Una fila de puntos

Coge tus dos mil recuerdos, y de cada uno mira solo dos cosas: qué le ordenaste al motor «índice lado», y en qué columna viste la yema. Un punto por recuerdo.

![Dos mil puntos que bajan de izquierda a derecha casi en fila. Una recta naranja los atraviesa por el medio, y una raya discontinua horizontal marca la media](imagenes/P3.2_la_recta.png)

Bajan casi en fila. Una **recta** los resume bien. Y una recta, desde C0.5, son dos números:

$$\text{predicción} = a \cdot \text{orden} + b$$

- El mando **a** la *inclina*. Dice cuántas columnas se mueve la yema por cada grado.
- El mando **b** la *sube o la baja*. Dice en qué columna está la yema con la orden 0.

A los mandos, en el oficio, los llaman **parámetros**. A la fórmula entera, con sus mandos, **modelo**.

*(El «Tu turno 1» es esa línea. Como `x` puede ser una tabla, las dos mil predicciones salen de una vez.)*

### 2.2 · A ojo

Ahora haz de mi padre. Gira las ruedas hasta que la recta pase por el medio de la nube.

¿Por dónde empezar? Mira la nube con la orden 0: ¿por qué columna anda? Ese es **b**. Y ahora la inclinación. De la orden −8 a la orden 8 hay 16 grados. ¿Cuántas columnas baja en ese tramo? Reparte esas columnas entre los 16 grados. Y acuérdate del signo: si baja, es negativo.

*(El «Tu turno 2» es eso. Dos números, los que tú veas. Vale cualquier pareja razonable. Prueba, mira el dibujo y corrige. No tengas prisa: es la única vez en el curso que lo harás con la mano, y conviene notar en los dedos lo que hace cada rueda.)*

Lo que acabas de hacer es, de verdad, lo que hace una máquina al aprender: **mover los mandos hasta que las predicciones se parezcan a la realidad.** Lo que falta es que no haga falta tu ojo.

> **Un modelo es una fórmula con mandos. Aprender es girar los mandos.**

---

## Parte 3 · La oreja

### 3.1 · Una nota que no sirve

Para girar las ruedas sola, la máquina necesita saber si va a mejor o a peor. Necesita una nota.

La primera idea de todo el mundo: la **media de los fallos**. Vamos a probarla con una recta desastrosa, completamente plana, que contesta siempre lo mismo. Los primeros fallos son 0,0, 7,5, −1,5, 7,0, −2,7… ¿Y la media de los dos mil? **Cero.**

Cero. Según esa nota, la peor recta del mundo es perfecta. Los fallos hacia un lado se han tapado con los del otro. Ya te pasó en C2.5, con la desviación, y el remedio es el mismo: **al cuadrado** antes de hacer la media, y la raíz al final.

$$\text{error típico} = \sqrt{\text{media de } (\text{predicción} - \text{verdad})^2}$$

Sale en píxeles, y se lee en cristiano: «suele fallar por unos tantos píxeles».

A mano, con dos fallos. Predices 1 y 5, y la verdad era 4 y 1. Te has equivocado en −3 y en 4. Al cuadrado, 9 y 16. La media, 12,5. La raíz, **3,5**.

*(El «Tu turno 3» lo escribe. Es la desviación de C2.5, y en vez de restar la media se resta la verdad.)*

### 3.2 · El rival que no sabe nada

La recta plana falla **7,3 píxeles**. La que puedas poner tú a ojo andará por 2,6. Y la mejor posible, por **2,4**.

No desprecies a la plana. Es lo que diría alguien que **no sabe nada** y contesta siempre la media. Es el rival mínimo. Cuando alguien te enseñe un modelo impresionante, pregunta siempre lo mismo: ¿y contestando la media, cuánto falla? Si no le gana, no ha aprendido nada, por muchas luces que tenga.

---

## Parte 4 · Que gire ella

### 4.1 · El valle

Un ordenador no se aburre. Puede probar **todas** las posiciones de las dos ruedas, ponerles nota, y quedarse con la mejor. Son 2 499 rectas:

![Un mapa de anillos ovalados. En el centro, oscuro, está la mejor recta. La que se puso a ojo está al lado. La plana, fuera, en una zona más clara](imagenes/P3.2_el_valle.png)

**Mira bien este dibujo, porque es el más importante de toda la etapa.** No es un mapa de sitios. Es un mapa de **rectas**. Cada punto es una pareja de mandos, o sea, *una recta distinta*. El color dice lo mal que lo hace: claro, mucho error; oscuro, poco.

El punto rojo es la mejor: a = −1,7, b = 252. Al lado, una puesta a ojo. A la derecha, la plana, con su a = 0.

Es un **paisaje**. Un valle, con su fondo y sus laderas. Aprender es **bajar al fondo del valle**. Así de literal. Cuando dentro de unos temas tengas una red con miles de ruedas, el valle estará en un mundo de miles de direcciones que nadie puede dibujar. Pero seguirá siendo esto.

### 4.2 · El atajo

Probar 2 500 rectas es fácil con dos ruedas. ¿Y con doce, a cincuenta posiciones cada una? Más combinaciones que granos de arena tiene la Tierra. Es el candado de C2.5. Hacen falta ideas mejores.

Para una recta hay una, y es preciosa. En C3.1 contabas cada cosa **en desviaciones** de su media. Pues contada así, la mejor recta es simplemente:

```text
   predicción (en desviaciones)   =   r   ×   orden (en desviaciones)
```

La correlación **es** la pendiente. Si la orden está una desviación por encima de lo normal, la columna estará *r* desviaciones por encima. Nada más.

Falta volver a los grados y los píxeles de siempre, deshaciendo las desviaciones:

$$a = r \cdot \frac{\text{desviación de } y}{\text{desviación de } x} \qquad\qquad b = \text{media de } y - a \cdot \text{media de } x$$

Con los números del álbum. La correlación es −0,945. La columna tiene 7,32 píxeles de desviación. La orden, 4,18 grados:

```text
   a  =  −0,945 × 7,32 / 4,18      =   −1,65
   b  =  252,26 − (−1,65) × (−0,22)  =   251,89
```

Ahí los tienes. El −1,7 y el 252 del principio. ¿Por qué funciona? Lo vas a **deducir** tú en la carta de C3.2. Hoy lo usamos.

*(El «Tu turno 4» son esas dos fórmulas. La correlación te la dan hecha: `np.corrcoef(x, y)[0, 1]`.)*

Dos mil recuerdos y ocho megas, resumidos en **dos números**. Con dos píxeles y medio de error.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Dos ruedas, una oreja que no se deja engañar por los signos, y un valle.
>
> Lo que queda es menos vistoso, y es lo que separa a los que saben de los que se engañan solos.

---

## Parte 6 · El examen de verdad

### 6.1 · Un cero redondo

La recta falla 2,4 píxeles… **en los mismos recuerdos con los que la hemos ajustado**. ¿Y en posturas que no ha visto nunca? Parece una pregunta de quisquilloso. A ver si lo es.

En vez de dos mil recuerdos, le doy **dos**:

![La nube de recuerdos baja, pero la recta roja sube: pasa exactamente por los dos únicos puntos que ha visto](imagenes/P3.2_dos_recuerdos.png)

Error en los dos que ha visto: **0,00**. Perfecta. Error en los demás: **22 píxeles**. Tres veces *peor* que no saber nada.

Por dos puntos siempre pasa una recta, digan lo que digan. No ha aprendido cómo se mueve el dedo. Se ha aprendido **dos casos de memoria**. Es el alumno que se sabe las preguntas del examen del año pasado.

Por eso la nota que vale se pone con **casos nuevos**. Antes de empezar, se aparta una parte de los datos, se mete en un cajón, y no se toca hasta el examen:

- Los de **entrenar**: con ellos se giran los mandos.
- Los de **probar**: solo sirven para poner la nota.

*(El «Tu turno 5» es separar una tabla en dos: los primeros `cuantos`, y el resto. Dos rebanadas.)*

### 6.2 · Lo que cree y lo que es

¿Cuántos recuerdos hacen falta para que la nota sea de fiar? Se prueba con 2, con 3, con 5… hasta 1 500:

![Dos curvas según el número de recuerdos. La de los casos nuevos empieza en 4 y baja. La de los que ha usado empieza en 0 y sube. Se juntan alrededor de 2,4](imagenes/P3.2_lo_que_cree_y_lo_que_es.png)

La azul es el error **en los que ha usado**. Lo que ella *cree* que es. La naranja, en casos nuevos. Lo que *es*.

Con dos recuerdos, se cree perfecta y es un desastre. Conforme ve más, la azul **sube**: se le bajan los humos. Y la naranja baja: aprende de verdad. Con doscientos, casi se tocan. *Lo que cree y lo que es coinciden.*

Guárdate esta gráfica en la cabeza. Vale para cualquier máquina que aprenda. Y para más de una persona. En el 3.5 volverá, mucho más seria.

> **La nota que cuenta es la de los casos que no ha visto. La otra solo mide la memoria.**

---

## Parte 7 · Lo que una recta no puede saber

### 7.1 · La fila

La columna sale muy bien. ¿Y la **fila**? ¿Y los otros dedos? Para cada yema, el cuaderno prueba los cuatro motores de su dedo y se queda con el que mejor la predice:

| Yema | El que mejor la predice | La media falla | La recta falla |
|---|---|---|---|
| índice, columna | índice lado | 7,2 | **2,5** |
| índice, fila | índice medio | 33,6 | 25,7 |
| corazón, columna | corazón lado | 10,2 | 7,5 |
| corazón, fila | corazón medio | 34,5 | 25,7 |
| anular, columna | anular nudillo | 17,2 | 9,3 |
| anular, fila | anular medio | 34,2 | 26,4 |
| pulgar, columna | pulgar base | 36,7 | 24,9 |
| pulgar, fila | pulgar nudillo | 27,3 | 18,1 |

Le gana a la media en las ocho. Pero mira las filas: unos 26 píxeles de fallo. Y no es que esté mal ajustada. Es **la mejor recta posible**.

Lo que pasa es que la altura de la yema depende de **tres motores a la vez**, y la recta solo mira uno. Los otros dos son, para ella, puro azar. Es como adivinar lo que has pagado en el mercado sabiendo solo los kilos de tomates. Se arregla en el 3.3: una recta con cuatro entradas.

### 7.2 · Los fallos tienen forma

¿Y en la columna, que iba tan bien? ¿Dónde se equivoca? Se pinta cada fallo según lo **doblado** que estaba el dedo:

![Los fallos de la recta según lo doblado que está el dedo. No están repartidos al azar: empiezan por encima de cero con el dedo estirado y bajan conforme se dobla. En rojo, los 64 peores](imagenes/P3.2_los_fallos_tienen_forma.png)

**No son azar.** Con el dedo estirado se pasa siempre un poco. Con el dedo doblado se queda corta. En rojo, los 64 peores.

Dibujar los fallos es la mejor costumbre que puedes coger en tu vida. Si parecen una nube sin forma, el modelo ya ha sacado todo lo que podía. Si se ve un dibujo, ahí hay algo que **todavía no sabe**.

He tirado del hilo, a ver qué era. He separado los recuerdos en dos montones, según lo doblado que tenía el motor «índice medio», y he ajustado una recta a cada uno:

```text
   con el medio casi recto    (0 a 15 grados)     a  =  −1,92
   con el medio muy doblado   (45 a 65 grados)    a  =  −1,09
```

¡El mando **a** no es un número! Con el dedo estirado, cada grado de lado mueve la yema casi dos columnas. Con el dedo encogido, solo una. Y es lógico: *extiende el brazo y gira el cuerpo; ahora encógelo y gira igual*. La mano barre mucho menos. La rueda **a** tiene, por dentro, otra rueda que la mueve. Eso ya no lo arregla ninguna recta, con una entrada ni con cuatro. Para eso harán falta neuronas.

---

## Parte 8 · Dónde se rompe

### 8.1 · Fuera de lo vivido

Todos sus recuerdos del motor de lado van de −8 a 8 grados. Le he seguido pidiendo más, hasta 40:

![Lo que predice la recta y lo que pasa de verdad al pedir más lado. Dentro de la zona vivida coinciden. A partir de unos 10 grados, lo que pasa se aplana y la recta sigue bajando](imagenes/P3.2_el_choque.png)

Dentro de la franja azul, lo que ha vivido, clava. Y a partir de unos 10 grados, la realidad **se dobla**. ¿Qué ha pasado? Que el índice ha llegado al dedo corazón y va empujándolo. Le pides 20 grados, y no pasa de 15.

La recta no se entera. Sigue bajando, tan recta, hasta sitios donde el dedo no puede estar. ¿Y cómo iba a saberlo? En su álbum no hay choques. **Los tiramos**, ¿te acuerdas? Es el aviso de los aviones de C2.5, cumplido punto por punto.

### 8.2 · Un cajón se gasta

El cajón de probar tiene un secreto, y casi nadie lo cuenta. **Se gasta al usarlo.**

He hecho una maldad. Me he inventado mil motores que no existen, con números al azar. A cada uno le he ajustado una recta, y los he examinado a todos con los mismos veinte recuerdos del cajón. Y me he quedado con el mejor.

| | Falla en el examen | Falla en otros 480 nuevos |
|---|---|---|
| Contestar la media | 8,5 | **7,1** |
| El campeón de mil motores inventados | **7,1** | 8,0 |

¡Le ganó a la media en el examen! Y era **ruido puro**. Entre mil, alguno tenía que acertar de casualidad. En datos nuevos de verdad, pierde.

Es «el que busca mucho» de C3.1, disfrazado de examen. Si usas el cajón para *elegir*, ya no te sirve para *poner nota*. Elegir es una forma de aprender. (El cuaderno elige un motor entre cuatro mirando el cajón, y con 500 recuerdos dentro no pasa nada: he comprobado que, eligiendo solo con los de entrenar, salen los mismos ocho. Pero ten el ojo abierto.)

---

## Parte 9 · La mente del robot

Una mente de dos números. Las cinco preguntas:

**1. ¿Qué percibe, y qué se le escapa?** Una sola cosa: la orden de un motor. En la *prueba 1* el dedo cambia por completo, de estirado a encogido, y ella predice lo mismo, 251,9. No es que ignore los otros motores. **No le han llegado nunca.**

**2. ¿Qué cree sobre su cuerpo y su entorno?** Que cada grado mueve la yema 1,7 columnas. Siempre igual, desde siempre y para siempre. La *prueba 2* es el choque que acabas de ver.

**3. ¿Cómo decide?** Multiplica y suma. La *prueba 3* es la más honrada de todas. Se le pide el lado a **500 grados**, que es imposible. Y contesta: columna **−574,8**. Una columna negativa no existe. Lo dice con la misma seguridad que todo lo demás. *Un modelo no sabe lo que no sabe.*

**4. ¿Qué ha cambiado dentro al aprender?** Dos números. Y esto sí que es nuevo. Hasta ayer, aprender era **llenar** una memoria. Hoy ha sido **ajustar**. Ya no recuerda ni una sola experiencia. Ha olvidado todas, y ha aprendido de todas. Como tú: no te acuerdas de ninguna de las veces que aprendiste a andar.

**5. ¿Qué ayuda necesita ahora?** Más entradas, para la fila. Y una manera de ajustar que sirva también cuando **no** haya fórmula. Las dos cosas, en el 3.3.

---

## Parte 10 · Dónde está hoy el aprendizaje

La mano de P2.5 necesitaba dos mil filas para predecir. Esta, dos números. Y además acierta **entre** los recuerdos. Nunca vivió la orden 3,456, y no le importa: la recta pasa por ahí. *Resumir y generalizar son la misma cosa.*

El precio es que ha tenido que **suponer** algo. Que la relación es una recta. Donde lo es, gana. Donde no, no hay recuerdos en el mundo que la salven.

**¿Y un bebé?** Con pocos meses alarga el brazo hacia un juguete que se mueve, y lo intercepta. No va a donde está: va **a donde va a estar**. También predice. Nadie sabe con qué fórmula. Desde luego, no guarda una lista de casos.

**Dónde falla la comparación.** El bebé duda. Si algo es raro, mira dos veces. Nuestra recta no distingue lo que sabe de lo que se inventa.

---

## Parte 11 · El hito

**La recta predice mejor que la media, en casos nuevos.**

1. Con 1 500 recuerdos para entrenar y 500 en el cajón, ganarle a la media en las **ocho** coordenadas. En la prueba del cuaderno, 8 de 8.
2. **En vivo.** La mano hace 40 posturas recién sorteadas, que no están en ningún álbum. La recta tiene que fallar menos de **la mitad** que la media. Salió 2,5 píxeles contra 7,4.

| Línea | Cómo leerla |
|---|---|
| `recta(x_probar, *mejor_recta(x, y))` | El asterisco abre la pareja y reparte: el primero va a `a`, el segundo a `b` |
| `np.asarray(p)` | Se asegura de que sea una tabla de NumPy |
| `ganadas += … < …` | Suma 1 si la comparación es verdad, y 0 si no. Los síes son unos |

---

## Parte 12 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de la etapa 2.

| Orden | Qué hace |
|---|---|
| `leer_album()` | Abre `datos/balbuceo.npz`. Si no está, por ejemplo en Colab, repite el balbuceo de P2.5 con la misma semilla. Un minuto más |
| `hecho(funcion, …)` | Prueba una función tuya y dice si ya está escrita, para que las celdas no se rompan |
| `raya(imagen, donde)` | Pinta de blanco una columna de la foto |
| `np.unravel_index(…)` | `argmin` da la posición contando seguido, como páginas de un libro. Esto la traduce a fila y columna |
| `contourf` | Un mapa de alturas, como los del tiempo |

---

## Parte 13 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La recta sube en vez de bajar | A `mi_a` le falta el signo menos |
| `mejor_recta` da una recta que no toca la nube | En `b`, las medias de `x` y de `y` están cambiadas |
| El error sale `nan` | Has entrenado con recuerdos iguales: la desviación de `x` es 0, y no se puede dividir |
| La primera celda tarda más de un minuto | No encuentra el álbum y lo está rehaciendo. La próxima vez ya estará |

---

## Parte 14 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Modelo | Una fórmula con mandos que imita algo del mundo |
| Parámetro | Cada uno de los mandos |
| Entrenar | Girar los mandos para que el error baje |
| Error típico, RMSE | La raíz de la media de los fallos al cuadrado. La oreja |
| Datos de entrenar y de probar | Los que se usan para ajustar, y los que se guardan bajo llave para la nota |

Entrenar con unos y probar con otros vuelve en **todos** los modelos que hagas en tu vida. El rival que contesta la media, en cada hito con una red. El paisaje del error, en el 3.3, para bajarlo con los ojos cerrados. Y calibrar un sensor con una recta, en el 14.6, con el motor de verdad.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y la raya blanca | Recuadro y Parte 1 |
| 3. Los dos mandos | Parte 2 |
| 4. ¿Cuánto se equivoca? | Parte 3 |
| 5. Que los mandos los gire la máquina | Partes 4 y 5 |
| 6. El examen de verdad | Partes 6 y 8.2 |
| 7. Lo que una recta no puede saber | Parte 7 |
| 8. La mente del robot | Partes 8.1 y 9 |
| 9. Dónde está el aprendizaje | Parte 10 |
| 10. Hito 3.2 | Parte 11 |
| 11 a 13. Por dentro, problemas y palabras | Partes 12, 13 y 14 |

Unas dos horas. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: una cocina de noche, una radio sin números, y un hombre con la cabeza ladeada girando una rueda. No sabe en qué frecuencia está. Está escuchando si va a mejor.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C3.2, un planeta que se perdió detrás del Sol, y un chaval de 24 años que dijo dónde buscarlo. Y tú vas a deducir de dónde salen las dos fórmulas de hoy, con un cuadrado del colegio y una cuesta. Si algo se te ha quedado a medias, vuelve al mapa del valle, y di en voz alta: *cada punto es una recta distinta*. Cuando eso haga clic, tienes media etapa 3 en el bolsillo.
