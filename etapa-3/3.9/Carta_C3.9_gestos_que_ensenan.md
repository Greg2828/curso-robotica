# Carta del cuaderno C3.9

## El médico de las tres preguntas

*Para leer antes de abrir `C3.9_gestos_que_ensenan.ipynb`. Va después de la carta de P3.9.*

---

Querido nieto:

En el pueblo había un médico viejo, don Anselmo, que llegaba a las casas con un maletín medio vacío. Mientras otros pedían análisis de todo, él se sentaba en el borde de la cama, te miraba, y te hacía **tres preguntas**. Nada más. «¿Te duele más al subir la escalera o al bajarla?» «¿Y tumbado del lado izquierdo?»

Y con eso lo sabía. O decía, tan tranquilo: «**No lo sé.** Mañana vengo y te hago otra».

De mayor entendí lo que hacía. No tenía más conocimientos que los demás. Es que nunca preguntaba nada cuya respuesta fuera a dejarle igual. Cada pregunta estaba elegida para **partir en dos** lo que no sabía. Y tenía otra virtud más rara todavía: sabía **cuánto** no sabía.

De eso va hoy. En P3.9 la mano encontró el hueso cambiado probando 61 longitudes en cada uno. Funcionaba porque solo había cambiado **uno**. ¿Y si han cambiado los tres a la vez? 61 × 61 × 61: más de doscientas mil combinaciones.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De C3.7:** las dos líneas de los mínimos cuadrados. Y que la tabla caduca.
>
> **De P3.7:** la tabla de efectos. Tocar un mando y apuntar qué pasa.
>
> **De C3.6:** el producto escalar, entre los dos largos, es el coseno. Si sale 1, las dos flechas van en la misma dirección.
>
> **De C2.5:** la duda de una media: lo que varía, entre la raíz de cuántos.

---

## Parte 1 · Los tres a la vez

### 1.1 · La misma tabla, otros mandos

Operamos los tres huesos del índice. El primero, un 12 % más largo. El segundo, un 10 % más corto. El último, un 15 % más largo.

¿Te acuerdas de la grúa de P3.7? Tocabas una palanca, mirabas cuánto se movía la yema, y te lo apuntabas en una tabla. Allí las palancas eran los **motores**. Hoy son los **huesos**: «si este hueso fuera un poquito más largo, ¿cuánto cambiaría lo que espero ver?». Una columna por hueso.

Y lo demás, igual. Miro lo que **sobra**, lo que veo menos lo que esperaba. Leo la tabla al revés, con las dos líneas de C3.7. Corrijo los tres a la vez. Y otra vez, porque la tabla solo vale cerca.

A mano, con dos mandos y una tabla facilona:

```text
     la tabla          lo que sobra
      10    0               1
       0   20              −2
       0    0               7

     al primero:     10 × 1   /  (10 × 10)    =   0,1        1  →  1,1
     al segundo:     20 × −2  /  (20 × 20)    =  −0,1        1  →  0,9
```

¿Y el 7 de abajo? Se queda sin explicar. Ningún mando toca esa fila. Es el residuo, y no hay nada que hacer con él.

*(El «Tu turno 1» es un paso: a los factores se les **suma** la solución de los mínimos cuadrados. Es tu función de C3.7, con lo que sobra en el sitio de las `y`.)*

### 1.2 · Dos pasos

Con treinta gestos:

| Paso | Los tres factores | Sin explicar |
|---|---|---|
| al empezar | 1 · 1 · 1 | 6,83 píxeles |
| 1 | 1,121 · 0,917 · 1,138 | 1,33 |
| 2 | 1,118 · 0,920 · 1,136 | 1,32 |
| *de verdad* | *1,12 · 0,90 · 1,15* | |

En un solo paso ya los tiene. En vez de doscientas mil combinaciones, **dos cuentas**. Se llama método de **Gauss y Newton**. Gauss lo usó con veinticuatro años para encontrar un planeta enano, Ceres, que los astrónomos habían visto unas noches y se les había perdido detrás del Sol. Dijo: «miren ahí». Miraron, y ahí estaba.

---

## Parte 2 · Treinta gestos que no enseñan nada

### 2.1 · El disparate

Ahora la mano hace otros treinta gestos. Pero todos con el dedo **casi estirado**, moviendo el nudillo y poco más. El mismo número de datos:

| | Primero | Segundo | Último |
|---|---|---|---|
| De verdad | 1,12 | 0,90 | 1,15 |
| Con gestos variados | 1,12 | 0,92 | 1,14 |
| Con el dedo siempre estirado | **−0,41** | **3,18** | 1,15 |

Un hueso de longitud **negativa**. Y otro, el triple de largo. ¿Se ha vuelto loca?

Vamos a hacer una cuenta que no está en el cuaderno. Los dos primeros huesos miden de fábrica 53,1 y 36,1 milímetros. Súmalos, con cada respuesta:

```text
     de verdad:       53,1 × 1,12     +   36,1 × 0,90     =    92,0 mm
     el disparate:    53,1 × (−0,41)  +   36,1 × 3,18     =    93,0 mm
```

**La suma la tiene bien.** Con un milímetro de error. Lo que no sabe es cómo **repartirla**.

### 2.2 · Un palo de tres trozos

Coge un palo hecho de tres trozos en línea. Alguien lo ha alargado un centímetro. ¿Qué trozo ha crecido?

![A la izquierda, un palo recto de tres trozos: al alargar cualquiera de ellos la punta se mueve igual. A la derecha, el palo doblado: la punta se mueve hacia un lado distinto según el trozo que crezca](imagenes/C3.9_que_trozo_ha_crecido.png)

**No se puede saber.** Alargar uno u otro mueve la punta exactamente igual. Puedes mirarlo mil veces, desde mil sitios, con la mejor cámara del mundo. Solo **doblándolo** se distinguen, porque entonces cada trozo apunta hacia un lado.

En la tabla se nota: dos columnas que van en la misma dirección. Y para eso tienes el coseno:

| ¿Se parecen lo que hacen… | Gestos variados | Dedo estirado |
|---|---|---|
| el primero y el segundo? | 0,924 | **1,000** |
| el primero y el último? | 0,505 | 0,918 |
| el segundo y el último? | 0,670 | 0,919 |

**Uno.** Para la mano estirada, el primer hueso y el segundo son *el mismo mando*. No le faltan datos. Le faltan datos **distintos**. Es el dedo estirado de C3.7, visto desde el otro lado: allí no podía moverse, y aquí no puede distinguir.

*(El «Tu turno 2» es ese coseno: el producto escalar, entre los dos largos. Lo escribiste en C3.6.)*

Cuando los datos permiten distinguir una cosa de otra, se dice que esa cosa es **identificable**. Pregunta antes de medir: *lo que quiero saber, ¿es identificable con lo que voy a hacer?*

> **No importa cuántos datos tienes, sino cuántas cosas distintas te cuentan.**

---

## Parte 3 · Un respiro

> **Buen sitio para parar.** Una tabla con una columna por hueso, las dos líneas, y en dos pasos salen los tres. Pero solo si los gestos son variados: con el palo recto se sabe el total, y no el reparto.
>
> Lo que viene separa a un aficionado de un ingeniero. No es difícil. Es una costumbre.

---

## Parte 4 · ¿Cuánto me fío?

### 4.1 · Más o menos cuánto

«El hueso mide 40 milímetros» **no es una respuesta completa**. Falta: *más o menos cuánto*. Un hueso de 40 ± 1, y uno de 40 ± 30, no son lo mismo si vas a entrar en el quirófano.

¿De dónde se saca? De la tabla. Para un solo mando ya lo sabes: *lo que varía, entre la raíz de cuántos*. Para muchos, es la misma idea, y se escribe así:

$$
\text{duda de cada mando} = \text{temblor} \times \sqrt{\text{diagonal de } (T^T T)^{-1}}
$$

Vamos a desmontarla con un ejemplo que se hace de cabeza. Dos mandos, cada uno en su fila. El primero mueve lo que veo 10 píxeles. El segundo, 5. Y el ojo tiembla 2:

```text
     primer mando:     2 / 10   =   0,2
     segundo mando:    2 / 5    =   0,4
```

Ya está. **El temblor, dividido entre lo que se nota ese mando.** Si al tocar un mando se ve mucho, el temblor apenas molesta. Si casi no se nota, no te fíes. Todo el lío de la inversa y la diagonal es para hacer eso mismo cuando los mandos se mezclan. Y más gestos hacen que cada mando se note más, así que la duda encoge.

*(El «Tu turno 3» es copiar la fórmula de dentro afuera: multiplicar, invertir, coger la diagonal, raíz, y por el temblor. Cuatro paréntesis que se cierran juntos.)*

| | Primero | Segundo | Último |
|---|---|---|---|
| Gestos variados | 1,12 ± 0,01 | 0,92 ± 0,02 | 1,14 ± 0,01 |
| Dedo estirado | −0,41 **± 0,35** | 3,18 **± 0,52** | 1,15 ± 0,01 |

Mira la segunda fila. Los dos huesos que no puede distinguir tienen dudas treinta y cuarenta veces mayores. ¿Y el último, que sí se distingue algo? ± 0,01, y lo clava.

**Ahora la mano sabe cuándo no sabe.** Don Anselmo.

### 4.2 · ¿Y es verdad?

Un «más o menos» también puede ser mentira. ¿Cómo se comprueba? Repitiendo. He hecho el experimento **doscientas veces**, cada una con treinta gestos distintos, y he mirado cuánto bailan las respuestas:

![Doscientas respuestas para el segundo hueso, amontonadas alrededor de 0,89. La verdad es 0,90, y una franja marca la duda calculada](imagenes/C3.9_doscientas_veces.png)

La fórmula decía ± 0,016 para el segundo hueso. Las doscientas respuestas bailan **0,017**. ¡Y la fórmula lo dijo **antes** de repetir nada, y sin conocer la respuesta!

Pero mira también lo que no cuadra. El montón no está centrado en la verdad: está un pelín a la izquierda, en 0,89. Dentro de dos dudas caen el 90 % de las respuestas, y deberían ser el 95. ¿Por qué? Porque la duda solo cuenta el **temblor al azar**. Y el ojo, además de temblar, tiene su **manía**: según la postura, ve la yema un poco más hacia aquí o hacia allá. De las manías la fórmula no sabe nada. Es el maestro torcido de C3.5.

La duda calculada es el **mínimo** de lo que deberías dudar.

---

## Parte 5 · La curiosidad

### 5.1 · Preguntar lo que más duda quita

Vuelve a leer una frase de antes: *la fórmula lo dijo sin conocer la respuesta*. Y ni siquiera hace falta haber mirado. Solo la tabla. O sea, solo saber **qué gesto vas a hacer**.

Esa frase es una mina de oro. Si la duda se puede calcular **antes** de moverse, la mano puede imaginar ciento veinte gestos, preguntarse en cada uno *«¿y si hago este, cuánta duda me quedaría?»*, y hacer **el mejor**.

Eso es la **curiosidad**, dicha con números. No moverse por moverse. Moverse hacia donde más se aprende.

*(El «Tu turno 4» es la posición del más pequeño de una lista. Una palabra. El ejercicio más corto del curso, y a lo mejor el que tiene la idea más grande.)*

![Dudas que quedan según los gestos hechos. Con gestos al azar bajan despacio. Eligiendo el que más dudas quita, caen de golpe con el tercero](imagenes/C3.9_la_curiosidad.png)

Con el tercer gesto, la curiosa se ha quitado tres cuartas partes de las dudas. La que va al azar, la mitad. Lo que la curiosa consigue con **6** gestos, la otra lo consigue con unos **15**.

En un robot, cada gesto cuesta tiempo y desgaste. En un hospital, cada prueba molesta a alguien. Elegir bien la próxima pregunta tiene un nombre muy serio, **diseño de experimentos**. Y es lo que hacía don Anselmo sentado en el borde de la cama.

### 5.2 · Los gestos que ha elegido

![Cinco fotos del dedo índice en los gestos elegidos: siempre muy doblado por el nudillo, y alternando el medio y la punta](imagenes/C3.9_los_gestos_elegidos.png)

Todos con el nudillo muy doblado, entre 61 y 72 grados, cuando la media de los que podía elegir era 41. Y van **alternando**: unas veces doblado por el medio, otras por la punta.

Tiene toda la lógica del palo de tres trozos: así cada hueso apunta hacia un lado, y el ojo distingue cuál ha crecido. Pero nadie le ha explicado la lógica del palo. Le ha salido sola, de querer dudar menos.

Es lo que hace un niño con un juguete nuevo. No lo mueve un poquito. Lo pone del revés, lo dobla, lo lleva a posturas raras. Y le decimos que lo va a romper.

### 5.3 · ¿De verdad aprende más?

Esa gráfica mide **dudas**, que salen de una fórmula. Y ya hemos visto que la fórmula no sabe de manías. Así que hice lo que hay que hacer siempre: comprobar si al final **acierta** más. Cuarenta veces, con gestos de verdad:

| Gestos hechos | La curiosa se equivoca | La que va al azar |
|---|---|---|
| 4 | **1,8 %** | 2,4 % |
| 6 | **1,2 %** | 2,1 % |
| 8 | 1,9 % | 1,8 % |
| 12 | 1,6 % | 1,5 % |

Con pocos gestos, gana la curiosa, y por bastante. Pero a partir de ocho **empatan**. ¿Se ha estropeado la idea? No. Repetí la cuenta con un ojo de mentira, que tiembla lo mismo y no tiene manías, y ahí la curiosa gana siempre. Es el ojo de verdad. Llega un momento en que lo que te frena ya no es la falta de datos, sino **la manía de tu instrumento**. Y contra esa, preguntar mejor no sirve. Hay que ir con el destornillador.

Una curva que baja es una promesa. Hay que ir a ver si se cumple.

---

## Parte 6 · La navaja

Una última trampa. En P3.9 la mano suponía que había cambiado **un** hueso. ¿No sería más prudente dejar siempre libres **los tres**, por si acaso?

El cuaderno hace la prueba. Cambia solo el segundo hueso, por 1,12. Y compara dos explicaciones, con solo **cuatro** gestos:

| | Dice | En sus 4 gestos deja | En otros 30 |
|---|---|---|---|
| Un hueso libre | 1 · **1,13** · 1 | 1,11 píxeles | **1,33** |
| Tres huesos libres | 1 · 1,15 · 0,97 | **0,91** | 1,38 |

En los suyos, la de tres **explica más**. Siempre pasa. Con más mandos te acomodas mejor… también al temblor. Y en los demás gestos no le sirve de nada. Es el sobreajuste de P3.5, con tres mandos en vez de quinientos.

La diferencia de esa tabla es pequeña: 1,33 y 1,38. ¿Será casualidad? Lo repetí **cuarenta veces**, con cuatro gestos distintos cada una. En 39 de las 40 ganó la explicación sencilla. Y con el hueso se equivocaba en una centésima, y la otra, en más de cuatro.

Dejar libres a los tres es repartir la culpa entre inocentes.

Esa regla tiene casi setecientos años. (El cuaderno dice seiscientos.) La usaba tanto un fraile inglés, Guillermo de Ockham, que se quedó con su nombre: **la navaja de Ockham**. Entre dos explicaciones que cuadran igual, quédate con la más sencilla. Y ahora sabes algo que el fraile no sabía: **por qué**. Porque la complicada se ha gastado parte de sus mandos en aprenderse el ruido.

---

## Parte 7 · Los tropiezos de siempre

| El error | Qué pasa | Cómo es |
|---|---|---|
| Dar un número sin su duda | Nadie sabe si fiarse | 1,12 ± 0,02 |
| Repetir el mismo gesto mil veces | Un gesto da dos números, columna y fila, y tú buscas tres. Ni con un millón de repeticiones | Gestos distintos |
| Creer que la duda lo cubre todo | Solo cuenta el temblor. Si el modelo está mal, o el ojo tiene manías, no se entera | Mirar también lo que queda sin explicar |
| Dejar libres todos los mandos | Se reparten la culpa entre inocentes | Empezar por la explicación más simple |

---

## Parte 8 · Lo que está simplificado

- **La duda** supone que el temblor va cada vez por su lado. El del ojo, en parte, depende de la postura. Es lo que hemos visto en la Parte 5.3.
- **Empezar cerca** importa. Gauss y Newton puede perderse si el cambio es enorme. Se le pone un freno, como al dedo estirado de C3.7, y entonces tiene nombre propio: Levenberg y Marquardt.
- **Calibrar un robot industrial** es esto mismo, con unos treinta números en vez de tres: largos, ángulos de montaje y desvíos de cada sensor. Si algún día ves a un técnico moviendo un brazo a posturas rarísimas delante de una cámara, ya sabes por qué son raras.

---

## Parte 9 · Por dentro: el código

De consulta. Los bloques anteriores son los de P3.9. Lo nuevo está en el bloque R.

| Orden | Qué hace |
|---|---|
| `con_estos_huesos(factores)` | El plano del índice con los tres huesos cambiados a la vez |
| `prediccion(factores, sentido)` | Lo que esperaría ver con ese cuerpo, en una sola lista |
| `tabla_de(sentido)` | La tabla de efectos: una columna por hueso, dos filas por gesto |
| `moverse(posturas)` | Hace los gestos y mira. Ya descuenta la costumbre |

| En las celdas | Qué es |
|---|---|
| `.ravel()` | Pone una tabla en una sola fila de números. Como deshacer una madeja |
| `next((… for … if …), None)` | El primero que cumpla la condición, o `None` si no hay |
| `min(pruebas, key=…)` | El de la lista que hace más pequeña esa cuenta |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Gauss y Newton | Mínimos cuadrados repetidos, midiendo la tabla en cada paso |
| Identificable | Que los datos permiten distinguirlo |
| Duda, o incertidumbre | Más o menos cuánto puede equivocarse tu respuesta |
| Diseño de experimentos | Elegir la prueba que más enseña. Don Anselmo |
| Navaja de Ockham | Entre dos explicaciones iguales de buenas, la más sencilla |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y los tres a la vez | Recuadro y Parte 1 |
| 3. Gestos que no enseñan nada | Partes 2 y 3 |
| 4. ¿Cuánto me fío? | Parte 4 |
| 5 y 6. La curiosidad, y los gestos que ha elegido | Parte 5 |
| 7. Más mandos siempre explican mejor | Parte 6 |
| 8 y 9. Errores típicos y simplificado | Partes 7 y 8 |
| 10 y 11. Por dentro y palabras | Partes 9 y 10 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un médico viejo sentado en el borde de una cama, con el maletín medio vacío, pensando qué preguntar. Y diciendo, sin que se le caiga el mundo: «no lo sé».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** El plano sabe explicarse: «mi segundo hueso mide tanto». La red de P3.5 acierta igual, y cuando le preguntas por qué, no dice nada. ¿Tendrá también huesos por dentro? En la carta de P3.10 cogemos el destornillador y la abrimos. Lo que hay ahí me tuvo despierto una noche. Si hoy se te resiste algo, será la fórmula de la Parte 4. No la mires. Mira las dos divisiones de debajo, 2 entre 10 y 2 entre 5. Todo lo que dice está ahí.
