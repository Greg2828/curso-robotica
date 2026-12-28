# Carta del cuaderno C0.2

## Un número no es nada hasta que dices de qué

*Para leer antes de abrir `C0.2_numeros_y_unidades.ipynb`. Necesitas las cartas de P0.2 y Py0.2. Si crees que las matemáticas no son lo tuyo, esta es para ti.*

---

Querido nieto:

Hoy toca hablar de los números de siempre. Los negativos, los decimales, sumar antes o multiplicar antes. Cosas de cuando tenías once años.

Y sé lo que estás pensando: «eso ya me lo sé». O al contrario: «eso nunca se me dio bien». Te pido que dejes las dos ideas en la puerta. Lo que casi todos aprendimos en el colegio fueron **reglas**. «Menos por menos, más». «Primero multiplicar». Funcionan, y nadie nos dijo por qué. Hoy vamos a por los porqués, que son mucho más bonitos y, además, no se olvidan.

¿Y qué hace esto en un curso de robots? Que tu mano está hecha de números. Sus ángulos, sus fotos, su velocidad y, un día, su mente. Un número mal entendido no se queda en un cuaderno: mueve un motor.

Una hora, con una parada en medio.

> **Lo que necesitas de antes**
>
> **De P0.2:** una postura son 16 números, uno por motor. Para pedir una piedrecita de la foto, primero la fila y después la columna. Y la mano reconocía posturas restando fotos, aunque era incapaz de decir «no lo sé».
>
> **De Py0.1:** las líneas largas se leen de dentro hacia fuera. Y dos decimales se comparan con un margen.

---

## Parte 1 · El muro

En septiembre de 1999, una sonda de la NASA llegó a Marte después de casi diez meses de viaje. Se llamaba *Mars Climate Orbiter*. Tenía que colocarse en órbita, pasar un rato por detrás del planeta y volver a saludar. Pasó por detrás. No volvió a saludar nunca.

No falló un motor. No chocó con nada. Lo que ocurrió fue que un equipo calculaba los empujones en unas unidades, las inglesas, y el programa que recibía esos números los leía como si fueran métricas. Los números llegaban perfectos. **Nadie dijo de qué eran.** La sonda entró demasiado baja y se perdió en la atmósfera.

Y ningún ordenador se quejó. ¿De qué se iba a quejar? Los números eran números.

Ese es el muro de hoy:

> **Un ordenador guarda números, y no sabe nada de lo que significan.** ¿Cómo se trabaja con alguien así, sin estrellar la sonda?

Se hace sabiendo muy bien cuatro cosas: qué quiere decir un signo, qué quiere decir una coma, en qué orden se calcula y **de qué** es cada número. Y, para tu mano, una quinta: qué hay dentro de los números de una foto.

---

## Parte 2 · Los signos de la calculadora

Brevísimo, porque ya los conoces de Py0.1:

| Operación | En el papel | En Python |
|---|---|---|
| Sumar | 7 + 2 | `7 + 2` |
| Restar | 7 − 2 | `7 - 2` |
| Multiplicar | 7 × 2 | `7 * 2` |
| Dividir | 7 : 2 | `7 / 2` |

Al dividir, Python siempre da decimales, aunque la división salga justa: `8 / 2` es `4.0`.

---

## Parte 3 · El signo menos

### 3.1 · De dónde salen los negativos

Con los números de contar, 1, 2, 3, y con el cero, puedes sumar siempre. Restar, no siempre. Tienes 3 euros y quieres gastarte 5. No se puede. A no ser que alguien te fíe.

«Te fío» es, literalmente, el invento de los números negativos. Te quedas a **deber 2**, y a eso se le llama −2.

Aparecen siempre que algo puede ir **en dos sentidos** desde un punto de partida:

| | El cero | Positivo | Negativo |
|---|---|---|---|
| Termómetro | El agua se congela | Calor | Bajo cero |
| Ascensor | Planta baja | Pisos de arriba | Sótanos |
| Banco | No tienes nada | Tienes | Debes |
| Motor «lado» del índice | Dedo recto | Se aparta del pulgar | Se acerca al pulgar |

Y se ven todos juntos en una regla que se alarga hacia los dos lados:

```text
 ← más negativo                               más positivo →
 ──┼─────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┼──
  -4    -3    -2    -1     0     1     2     3     4
```

El número dice **a qué distancia del cero** estás. El signo, **de qué lado**. El 3 y el −3 están igual de lejos de casa, en calles opuestas. A esa distancia sin signo se la llama **valor absoluto**, y es lo que calcula `abs`.

### 3.2 · El cero lo puso alguien

Esta idea se olvida siempre, y es de las profundas. **El cero no está en la naturaleza. Es un acuerdo.**

El señor Celsius decidió que el agua se congela a 0 grados. En los termómetros de Estados Unidos, esa misma agua se congela a 32. No es que allí haga más calor: es que clavaron el cero en otro sitio.

En tu mano, quien hizo el modelo decidió que el cero de cada motor fuera el dedo recto. Pudo haber elegido el puño cerrado. Entonces la mano abierta sería una fila de números raros, y la mano no habría cambiado en nada.

Míralo en el motor «lado» del índice:

![Tres fotos con el motor lado del índice a −25, 0 y 10 grados: se acerca al pulgar, recto, y se aparta](imagenes/C0.2_de_lado.png)

Con −25 se acerca al pulgar. Con 0, recto. Con 10 se aparta, y no puede ir mucho más allá, porque choca con el corazón. ¿Ves algo «malo» o «de menos» en el dedo de la izquierda? Nada. Es el mismo giro, hacia el otro lado de un cero que puso alguien.

### 3.3 · Sumar y restar es andar

En la regla, sumar un positivo es **andar hacia la derecha** y restarlo es **andar hacia la izquierda**. Pon el dedo encima y hazlo:

- 3 − 5. Desde el 3, cinco pasos a la izquierda. Pasas por el cero y acabas en −2.
- −2 + 7. Desde el −2, siete a la derecha. 5.
- −2 − 3. Desde el −2, tres más a la izquierda. −5.

Este último confunde: «menos y menos, ¿no daba más?». No. Eso es al **multiplicar**. Aquí debes 2, y te gastas 3 más que no tienes. Debes 5.

### 3.4 · Restar una deuda

¿Y restar un negativo? 7 − (−3). Es la que más se atraganta, así que olvida los números.

Tienes 10 euros en el bolsillo y le debes 3 a tu hermana. En total, eres dueño de 7. Un día, tu hermana te dice: «déjalo, no me debes nada». Te ha **quitado una deuda de 3**. ¿De cuánto eres dueño ahora? De 10. A 7 le han restado una deuda de 3, y 7 − (−3) = 10. Has ganado 3, y nadie te ha dado un billete.

> **Quitar una deuda es ganar dinero. Restar un negativo es sumar.**

Lo usaste en P0.2 sin que nadie te avisara. El nudillo tenía la orden −15 y el sensor marcaba −16,3. La diferencia, sensor menos orden: −16,3 − (−15) = −16,3 + 15 = **−1,3**. El signo menos del resultado dice que el dedo quedó 1,3 grados más allá hacia el lado negativo, hacia el suelo.

*(El paréntesis de `-16.3 - (-15)` está para no escribir dos signos menos seguidos. Y al hacer la cuenta en Python saldrá `-1.3000000000000007`. Es la cola de las monedas, de Py0.1. Volvemos a ella en la Parte 4.)*

*(El «Tu turno 1» es otra diferencia: orden −25 y sensor −24. Antes de calcular, dibuja los dos en la regla y mira cuál está más a la derecha. El signo te lo dirá el dibujo.)*

### 3.5 · Por qué menos por menos da más

Aquí está la regla que todos recitamos y casi nadie sabe defender. Te doy dos explicaciones, y quédate con la que más te guste.

**La del patrón.** Multiplica −2 por números cada vez más pequeños, bajando de uno en uno:

```text
     3 × −2  =  −6
     2 × −2  =  −4       ↓ cada vez que bajas uno,
     1 × −2  =  −2         el resultado SUBE dos
     0 × −2  =   0
    −1 × −2  =   ?
    −2 × −2  =   ?
```

Las cuatro primeras no tienen discusión. Mira la columna de la derecha: −6, −4, −2, 0. Sube de dos en dos, como un reloj. Al cruzar el cero, ¿por qué iba a dejar de subir? Si quieres que las matemáticas no den un tropezón justo ahí, la siguiente tiene que ser **2**, y la otra, **4**. No es un decreto. Es la única manera de que el dibujo no se rompa.

**La del ascensor.** Un ascensor **baja** un piso cada segundo. Su velocidad es −1. Tú ya sabes, por C0.1, que lo que avanza es velocidad por tiempo.

- ¿Dónde estará dentro de 2 segundos? −1 × 2 = −2. Dos pisos **más abajo**. Claro.
- ¿Y dónde estaba **hace** 2 segundos? «Hace 2» es el tiempo −2. −1 × −2 = … Piénsalo sin números: si está bajando, antes estaba **más arriba**. +2.

Menos (baja) por menos (hacia atrás en el tiempo), más (arriba). Rebobina una película de alguien bajando unas escaleras y lo verás subir. Eso es menos por menos.

| Signos | Resultado | Ejemplo |
|---|---|---|
| más por más | más | 3 × 2 = 6 |
| más por menos | menos | 3 × −2 = −6 |
| menos por más | menos | −3 × 2 = −6 |
| menos por menos | más | −3 × −2 = 6 |

Para dividir, igual.

---

## Parte 4 · La coma

### 4.1 · Partir la unidad

En 59,1 hay dos partes. A la izquierda de la coma, las cosas enteras. A la derecha, los trozos. Coge una unidad y córtala en 10: cada trozo es una **décima**. Coge una décima y córtala en 10: una **centésima**. Y otra vez: una **milésima**.

| Número | Se lee | Es |
|---|---|---|
| 0,1 | una décima | 1 trozo de cada 10 |
| 0,01 | una centésima | 1 de cada 100 |
| 0,001 | una milésima | 1 de cada 1000 |
| 0,002 | dos milésimas | el paso de MuJoCo, en segundos |

Cada sitio hacia la derecha vale diez veces menos. Por eso 0,5 es más que 0,125, aunque el segundo tenga más cifras. **Después de la coma, más largo no es más grande.**

En el papel ponemos coma; en el código, punto. Para que los resultados salgan a la española, el taller lleva la orden `con_coma`, que no calcula nada: solo cambia el dibujo al escribir.

### 4.2 · Redondear

`round(59.053567020679, 1)` da 59,1. Se queda con las cifras que le pides y elige **el número más cercano**: 59,05 y pico está más cerca de 59,1 que de 59,0. *(Ese número largo es el ángulo exacto en que se quedó el índice en C0.1.)*

¿Y si está justo en medio, como 2,5? En el colegio se sube siempre. Python tiene otra costumbre: elige **el par**. `round(2.5)` es 2, y `round(3.5)` es 4. Parece caprichoso y es muy sensato. Si siempre subieras, en una suma larguísima de números redondeados te irías desviando hacia arriba, poquito a poco, siempre hacia el mismo lado. Yendo al par, unas veces subes y otras bajas, y los errores se compensan. Aquí casi nunca lo notarás, pero si algún día te da un 2 donde esperabas un 3, ya sabes.

### 4.3 · Redondear a mitad de camino

En C0.1 te avisé: con los números de la tabla, 1,531 + 1174,7 × 0,002 da 3,8804, y MuJoCo decía 3,881. ¿Quién se equivoca?

Nadie. Los números de la tabla ya venían recortados. MuJoCo lleva todas las cifras de principio a fin y **solo recorta al enseñar**. Tú has recortado antes de calcular, y el recorte ha entrado en la cuenta.

Es como medir una tabla, apuntar «más o menos 1,5», y luego cortar cuatro a partir del «más o menos».

> **Redondea solo al final, para enseñar. Nunca en medio de una cuenta.**

### 4.4 · Las monedas que no llegan

`0.1 + 0.2` da `0.30000000000000004`. Y si le preguntas `0.1 + 0.2 == 0.3`, contesta `False`.

Te lo conté en Py0.1 con unas monedas que solo valen un medio, un cuarto, un octavo… El cuaderno te lo cuenta con el tercio: 1 entre 3 es 0,3333…, y por muchos treses que pongas, nunca es exacto. Al ordenador, que no escribe en decimal sino en **binario**, con ceros y unos, eso le pasa con el 0,1.

Para un dedo, una diferencia de 0,00000000000000004 grados no es nada. **Para comparar, lo es todo.** De ahí la norma:

- Dos decimales que vienen de cuentas distintas **no se comparan con `==`**. Se pregunta si están *a menos de tanto*. Es lo que hace el hito de P0.2, que admite 3 grados.
- Si es **exactamente la misma cuenta hecha dos veces**, sí se puede. Las mismas monedas dan el mismo casi. Por eso en C0.1 comparábamos con `==`, y estaba bien.

Estos números con decimales se llaman **de coma flotante**, *float* en inglés: el tipo que en Py0.2 servía para medir.

---

## Parte 5 · Quién va primero

### 5.1 · Un acuerdo, como el del cero

¿Cuánto es 2 + 3 × 4? Si vas de izquierda a derecha, 20. La respuesta que da todo el mundo es **14**.

¿Es una ley de la naturaleza? No: es un acuerdo, para que una cuenta escrita signifique lo mismo en Lugo y en Tokio. Pero es un acuerdo con cabeza. Compras un café de 2 euros y 3 bocadillos de 4. ¿Cuánto pagas? 2 + 12 = 14. Primero cada **montón**, y luego juntas los montones. Multiplicar es hacer montones; sumar, juntarlos.

| Orden | Qué | Ejemplo |
|---|---|---|
| 1.º | Paréntesis | (2 + 3) × 4 = 20 |
| 2.º | Potencias (llegan en 0.4) | |
| 3.º | Multiplicar y dividir, de izquierda a derecha | 2 + 12 = 14 |
| 4.º | Sumar y restar, de izquierda a derecha | 10 − 4 − 2 = 4 |

La última fila tiene trampa. En 10 − 4 − 2, si haces primero 4 − 2, te sale 8. Tenías 10, te gastaste 4 y luego otros 2: te quedan 4. De izquierda a derecha, que es como ocurrió.

### 5.2 · El error que no avisa, otra vez

La media de 59,1 y 38,7:

```python
(59.1 + 38.7) / 2     # 48,9
59.1 + 38.7 / 2       # 78,45
```

La segunda ha dividido solo el 38,7. Y mira qué fácil es descubrirla sin repasar la cuenta: **una media no puede ser mayor que los dos números**. 78 no cae entre 38 y 59. Está mal.

*(El «Tu turno 2» pide la columna que queda justo en medio de dos yemas, la 336 y la 390. Es una media. Y si te equivocas con el orden te saldrá la columna 531. La foto tiene 480. Mirar si el resultado **es posible** caza más errores que repasar tres veces.)*

Si dudas, pon paréntesis. Nunca sobran.

### 5.3 · Leer por fin la línea del simulador

```python
antes + velocidad_real() * 0.002
```

Primero, la multiplicación: velocidad por tiempo, lo que avanza. Después, la suma: donde estaba más lo que avanza. El acuerdo hace que esa línea, sin un solo paréntesis, diga exactamente lo que tiene que decir.

> **Buen sitio para parar.** Lo que viene es de qué son los números, y los números de una foto.

---

## Parte 6 · ¿De qué?

### 6.1 · Las dos mitades de una medida

«El dedo está a 60». ¿Sesenta qué? ¿Grados? ¿Milímetros? ¿Por ciento de su recorrido?

Una medida tiene siempre **dos partes**: cuánto y **de qué**. El de qué se llama **unidad**. Quita una de las dos y no te queda media medida. No te queda nada.

| Se mide | Unidad | En la mano |
|---|---|---|
| Ángulo | grado | el índice a 60 grados |
| Tiempo | segundo, milésima de segundo | un paso: 0,002 segundos, o 2 milésimas |
| Distancia | metro, centímetro | la cámara, a 0,42 metros, o 42 centímetros |
| Velocidad | grados por segundo | el dedo arranca a 765,6 |

### 6.2 · Cambiar de unidad

Un segundo son 1000 milésimas. Para pasar de segundos a milésimas, multiplicas por 1000. Para volver, divides. Ese número fijo se llama **factor de conversión**. Es cambiar un billete en monedas: tienes lo mismo, contado de otra manera.

Si dudas entre multiplicar y dividir, no busques una regla. **Pregúntate si te tiene que salir más o menos.** Las milésimas son pequeñitas, así que harán falta muchas: el número tiene que crecer.

Fíjate en cómo lo escribe el cuaderno:

```python
paso_en_segundos = 0.002
paso_en_milesimas = paso_en_segundos * 1000
```

La unidad va **dentro del nombre de la caja**. No es por adornar. El ordenador guarda un 0.002 pelado. Si tú no apuntas de qué es, no lo apunta nadie. Es lo que le faltó a la sonda.

### 6.3 · Las unidades hacen sus propias cuentas

Esto te va a gustar. En C0.1 multiplicamos 765,6 por 0,002 y salió 1,531. ¿1,531 **qué**? Lo dimos por hecho, y se puede calcular.

«Grados **por** segundo» quiere decir «grados **divididos entre** segundos». Escríbelo como una fracción y multiplica las unidades como si fueran números:

```text
      grados
    ─────────  ×  segundos   =   grados
     segundos

    los segundos de arriba y los de abajo se van,
    como se van los cincos en 5 / 5
```

Quedan grados. Lo que tenía que ser.

¿Para qué sirve? Para cazar errores **sin saber hacer la cuenta**. Si buscas una distancia y al final te quedan segundos, algo has hecho mal, aunque todavía no sepas dónde. Los ingenieros lo llaman **análisis dimensional** y lo hacen casi sin pensar, como quien se palpa el bolsillo para ver si lleva las llaves. Adquiere la costumbre. Te sacará de apuros en etapas enteras del curso en las que la fórmula te venga grande.

*(«Tu turno 3»: una cámara hace 25 fotos por segundo, ¿cuántas milésimas hay entre una y la siguiente? Son dos pasos: cuánto le toca a cada foto de un segundo repartido entre 25, y de segundos a milésimas.)*

### 6.4 · La unidad escondida

Tú le hablas a la mano en grados. MuJoCo, por dentro, usa otra unidad de ángulo, el **radián**. Qué es y por qué lo prefieren los ingenieros es una historia preciosa que toca en el tema 1.4. Hoy solo necesitas el cambio de moneda: **un radián son unos 57,3 grados**. `np.radians(60)` da 1,047; `np.degrees(1)`, 57,3.

Esa conversión estaba ahí desde el primer día, dentro de `ordenar`, `mandar`, `angulo_real` y `sensores`. Trabajaban de intérpretes en silencio.

¿Y si un día el intérprete no viene? El cuaderno lo prueba. Le da al motor un 60 a secas:

![A la izquierda, con la conversión hecha, el dedo se queda en 59,1 grados. A la derecha, sin ella, se dobla del todo hacia atrás, hasta 127,9](imagenes/C0.2_sin_unidad.png)

MuJoCo ha leído 60 **radianes**. Son unos 3438 grados, casi diez vueltas. El motor ha hecho lo que ha podido: doblarse hasta el tope, casi 128 grados.

Míralo bien, porque es la sonda de Marte en miniatura. No ha salido ningún error. No hay nada en rojo. El programa ha obedecido al pie de la letra. Y con una mano de verdad, ese dedo se habría roto, o habría roto lo que tuviera delante.

De ahí dos costumbres del curso:

- Todo número va con su unidad, en el texto o en el nombre de la caja.
- La conversión se hace **en un solo sitio**. Si hay que acordarse cada vez, un día alguien se olvida.

---

## Parte 7 · Los números de una foto

### 7.1 · Tres luces

En P0.1 te hablé de tres lamparitas en cada píxel. No era una metáfora: si acercas una lupa a una pantalla, las ves. Roja, verde y azul. Los tres números dicen cuánto se enciende cada una, de 0 a 255.

![Ocho cuadros de color: rojo, verde, azul, rojo más verde da amarillo, rojo más azul da magenta, las tres dan blanco, ninguna da negro, las tres a medias dan gris](imagenes/C0.2_colores.png)

Rojo y verde, ¿amarillo? Si has pintado alguna vez con témperas, te suena a mentira: con pintura sale un marrón feo. Y las dos cosas son verdad. La pintura **quita** luz: cada color que añades se come un poco más. Las lámparas **ponen** luz. Todas a la vez, blanco. Todas apagadas, negro.

Por eso la pegatina del pulgar, `223, 189, 0`, es amarilla: mucho rojo, mucho verde, nada de azul. Y la del anular, `255, 18, 255`, magenta: rojo y azul, sin verde.

### 7.2 · Por qué 255

Es un número raro. ¿Por qué no 100, que sería tan cómodo?

Porque cada número de color se guarda en una cajita de memoria muy pequeña, un **byte**, en la que caben exactamente **256 valores** distintos. Como se empieza a contar por el 0, van del 0 al 255. De dónde sale el 256 lo verás en el tema 0.4.

Con 256 rojos, 256 verdes y 256 azules se pueden hacer 256 × 256 × 256 = **16 777 216** colores. Más de los que distingue tu ojo.

### 7.3 · El mismo color, con otra regla

En la celda del taller, el rojo de la pegatina se escribe `[1.0, 0.05, 0.05]`. En la foto sale con números de hasta 255. ¿Son dos colores? No: son dos **unidades**. Una va de 0 a 1 y la otra de 0 a 255. El factor de conversión es 255. Grados y radianes, otra vez.

1,0 × 255 = 255. Y 0,05 × 255 = 12,75. Así que la pegatina debería salir en la foto como `[255, 13, 13]`. Vamos a mirar:

```text
   centro de la yema:   [255  19  19]
   borde en sombra:     [192  10  10]
```

Ninguno es `[255, 13, 13]`. ¿Se ha roto algo?

No: hay **luz**. Donde da de lleno, los números suben; en la sombra, bajan. Un mismo objeto **no tiene un único color** en una foto. Mira tu camiseta: la manga que da a la ventana y la que no son, para una cámara, dos colores distintos. Tú ves una camiseta porque tu cerebro lleva toda la vida corrigiéndolo sin decírtelo.

Por eso el buscador de yemas no pregunta «¿eres `[255, 13, 13]`?». Pregunta si hay bastante rojo y si es más del triple que el verde y que el azul. En el centro, el rojo es unas 13 veces los otros dos; en la sombra, unas 19. En los dos casos, muy por encima de 3. **Los números cambian; la proporción aguanta.**

Quien aprenda a ver tendrá que aprender eso: a fijarse en lo que no cambia cuando cambia la luz.

### 7.4 · La trampa del cuentakilómetros

Esta es la que te prometí en la carta de P0.2, y es de las que cuentan los programadores en las cenas.

Vamos a restar dos píxeles. El rojo del suelo es 51 y el de la yema, 255. 51 − 255 = −204. Y Python contesta… **52**.

¿Cincuenta y dos? Ni es negativo, ni se parece.

Piensa en el cuentakilómetros de un coche viejo, de los de ruedecitas. Marca 000 y lo haces ir marcha atrás un kilómetro. No aparece un −1, porque no tiene signo menos en ninguna rueda. **Da la vuelta y marca 999.**

```text
   el byte es una rueda con 256 números

            … 253 · 254 · 255 · 0 · 1 · 2 · 3 …
                              ◄─┘
                 por debajo del 0 viene el 255
```

El byte no sabe escribir negativos. Desde el 0, un paso atrás es el 255. Le hemos pedido llegar 204 pasos por debajo del cero, así que cuenta 204 hacia atrás desde ahí: 256 − 204 = **52**.

Y por supuesto, no avisa. Da un número de lo más normal, y está completamente mal. Si la mano comparase fotos así, vería casi iguales dos cosas distintísimas.

El arreglo es sencillo cuando sabes lo que pasa: antes de restar, saca los números de sus cajitas y mételos en cajas normales, de las que admiten negativos. Eso hace `astype(int)`, «trátalo como entero». Con él, −204. Es la palabreja que había en `diferencia_de_fotos` y en `es_del_color`, y que en P0.1 te expliqué de pasada. Ahora ya sabes de qué te estaba protegiendo.

*(«Tu turno 4»: un byte vale 10 y le restas 30. Imagínate la rueda y ve hacia atrás con el dedo. Puede salir un aviso que dice «overflow», desbordado. Es que ha dado la vuelta.)*

*(Si te suena esto de las ruedas que dan la vuelta es porque es la misma idea que un reloj: después de las 12 viene la 1. Los matemáticos lo llaman congruencia.)*

### 7.5 · Comparar dos fotos, entendiéndolo todo

En P0.2 la mano se reconocía restando fotos. Ahora tienes cada pieza de esa cuenta. El cuaderno la hace a mano con dos fotos de cuatro números:

```text
   foto A:       10   200    30     0
   foto B:       20   180    30     5

   restar:      −10    20     0    −5      ← negativos (Parte 3)
   sin signo:    10    20     0     5      ← valor absoluto
   sumar:        35
   entre 4:       8,75                     ← paréntesis (Parte 5)
```

El signo se quita para que unas diferencias no tapen a otras. La suma va entre paréntesis para que se haga antes de dividir. Y con fotos de verdad, `astype(int)` delante, por el cuentakilómetros. Es la misma cuenta con 518 400 números.

Un 0 son fotos idénticas. Cuanto más grande, más distintas.

---

## Parte 8 · Todo junto

El cuaderno acaba con una cuenta que lo usa casi todo. ¿Cuántos números calcula MuJoCo para describir la vida de la mano durante un minuto?

- El estado son 16 × 2 = 32 números, ángulo y velocidad de cada articulación.
- Pasos en un segundo: 1 / 0,002 = 500.
- Pasos en un minuto: 60 × 500 = 30 000. Con unidades: *segundos × pasos por segundo = pasos*. Los segundos se van.
- 32 × 30 000 = **960 000**.

Casi un millón por minuto. Y eso es solo el resultado. Por dentro, para calcular las fuerzas, hace muchísimas más cuentas.

---

## Parte 9 · Lo que está simplificado

Una carta honrada dice lo que se ha saltado:

- Los negativos los hemos **razonado**, con deudas, patrones y ascensores. Un matemático lo demostraría de otra manera. Para nuestra mano, sobra.
- Cómo se escribe exactamente un número en binario no se ve en el curso, porque no hace falta.
- El radián, hoy, es solo un cambio de moneda. En 1.4 verás qué es.
- Los colores reales tienen más enredo. Tu ojo, por ejemplo, no percibe igual los tres.
- La sonda de Marte tuvo más fallos además del de las unidades. La investigación encontró varios, aunque ese fue el principal.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques A a G ya los conoces. Lo nuevo es el H:

- `de_lado(angulos)` recorre una lista de ángulos. Con cada uno empieza de cero, se lo manda al motor «lado» del índice, espera 2 segundos y hace una foto.
- `olvidar_la_unidad()` hace la misma prueba dos veces, con `for convertir in [True, False]:`. En la primera vuelta convierte a radianes; en la segunda, deja el 60 tal cual. Fíjate en lo elegante que es repetir algo «con sí y con no».
- `foto_de_la_mano()` parte de la postura inicial, espera y hace una foto.
- `muestra_de_colores(colores, nombres)` crea un cuadrado negro por cada color (`np.zeros`, ceros por todas partes: apagado) y lo pinta entero.

Y las expresiones de las celdas que quizá te frenen:

| Escrito | Qué es |
|---|---|
| `-16.3 - (-15)` | Restar un negativo |
| `round(numero, 3)` | Redondear a 3 decimales |
| `0.1 + 0.2 == 0.3` | «¿Son iguales?». Contesta `True` o `False` |
| `foto_mano[284, 336]` | Fila 284, columna 336 |
| `pixel_suelo - pixel_yema` | Resta los tres números de golpe, y cae en la trampa |
| `.astype(int)` | Los saca de sus bytes |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Número negativo | El sentido contrario, desde un cero que puso alguien |
| Valor absoluto | La distancia al cero, sin signo |
| Décima, centésima, milésima | Trozos de una unidad partida en 10, 100, 1000 |
| Redondear | Ir al más cercano. Solo al final |
| Coma flotante (*float*) | Decimales de ordenador: finísimos y no siempre exactos |
| Orden de las operaciones | Paréntesis, montones, y luego juntarlos |
| Media | La suma, repartida. Siempre cae en medio |
| Unidad | El «de qué» de una medida |
| Factor de conversión | El número fijo que cambia una unidad en otra |
| Análisis dimensional | Dejar que las unidades te digan si te has equivocado |
| Radián | La unidad de ángulo de MuJoCo: unos 57,3 grados |
| Rojo, verde y azul | Las tres lámparas de cada píxel |
| Byte | Una rueda con 256 números, del 0 al 255 |
| Dar la vuelta | Lo que hace el byte al pasarse por un extremo |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? | Recuadro del principio |
| 1 y 2. El taller; Python como calculadora | Parte 2 |
| 3. Números negativos | Parte 3 |
| 4. Decimales | Parte 4 |
| 5. El orden de las operaciones | Parte 5 |
| 6. Unidades | Parte 6 |
| 7. Los números de una foto | Parte 7 |
| 8. Todo junto | Parte 8 |
| 9 a 11. Qué está simplificado, el código, palabras | Partes 9, 10 y 11 |

La imagen para llevarte: una sonda dando la vuelta a Marte, con todos sus números perfectos y una pregunta que nadie hizo. *¿De qué?*

Hazla siempre. Cada vez que veas un número suelto, en un cuaderno, en una fábrica o en una factura, pregúntale de qué es, dónde tiene el cero y si es posible. Con esas tres preguntas se evita la mitad de los disgustos.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Con esta acaba el tema 0.2. La siguiente es la de P0.3, y es un salto grande: vas a escribir tú, con tus dedos, el buscador que encuentra una yema en una foto. Ya sabes cómo piensa. Solo falta aprender a decir «repite esto» y «si pasa esto, haz lo otro».
