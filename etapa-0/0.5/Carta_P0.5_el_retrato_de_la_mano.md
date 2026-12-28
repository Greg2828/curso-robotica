# Carta del cuaderno P0.5

## El autorretrato

*Para leer antes de abrir `P0.5_el_retrato_de_la_mano.ipynb`. Necesitas la carta de Py0.5a.*

---

Querido nieto:

Tumba a un bebé de tres meses boca arriba y espera. Llegará un momento en que se encuentre una mano delante de la cara. Y se quedará mirándola. La abre, la cierra, la gira, la mira. Puede estar así media hora. Quien no sabe piensa que está entretenido. En realidad está haciendo el trabajo más serio de su vida: averiguar **qué le pasa a esa cosa cuando él hace fuerza aquí, o aquí, o aquí**.

Hoy tu mano hace eso, con más orden que el bebé. Coge sus 16 motores, uno por uno, y los lleva de un extremo al otro mientras se mira. Todo lo que siente y todo lo que ve lo apunta en una tabla. Y de esa tabla sale su **autorretrato**.

Te adelanto que se lleva tres sorpresas. Hay motores que no llegan adonde se les manda. Hay uno que da media vuelta y **no se ve**. Y cuando cree que ya lo sabe todo sobre sí misma, resulta que no.

Una hora larga. El corte está al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De Py0.5a:** `tabla[:, 2]` es la columna 2 entera. Una pregunta a una tabla la contestan todos a la vez, y sale una máscara. En una gráfica se miran primero los ejes.
>
> **De C0.4:** la distancia entre dos puntos de la foto se saca con Pitágoras: columnas al cuadrado, más filas al cuadrado, y la raíz.
>
> **De P0.4:** el diario, una página por postura, con lo que sintió y lo que vio.
>
> **De Py0.4:** cuatro postes, tres huecos.

---

## Parte 1 · El muro

La mano ya sabe mover un dedo y mirar dónde queda. Si le preguntas «si doblo el nudillo 60 grados, ¿dónde me veré?», puede probarlo y contestarte.

Pero eso es contestar **haciendo**. Tú no necesitas levantarte de la silla para saber dónde estará tu mano si la levantas. Lo sabes. Llevas dentro un dibujo de ti mismo, y lo consultas sin moverte.

> **¿Cómo se construye ese dibujo?** ¿Y hasta dónde se puede uno fiar de él?

---

## Parte 2 · Del diario a la tabla

### 2.1 · Por qué una tabla

En P0.4, cada página del diario era un diccionario, con su nombre en cada cosa. Se lee de maravilla. Pero si quieres preguntar algo a **todas** las páginas, tienes que ir pasándolas con un bucle.

Cuando todas las páginas llevan los mismos datos y en el mismo orden, hay algo mejor. Es la diferencia entre un montón de cartas de tus primos contándote cuánto miden, y una hoja con dos columnas, nombre y altura. Con la hoja, la pregunta «¿quién es el más alto?» se contesta bajando el dedo.

```text
              columna 0   columna 1   columna 2   columna 3
                orden      sensor      columna      fila      ← dónde ve la yema
 postura 0    [  -18         -18         327         310  ]
 postura 1    [   -2          -3         336         288  ]
 postura 2    [   14          13         339         251  ]
    …
```

**Una fila por experiencia, una columna por dato.** Esta frase vale para todos los datos que veas en tu vida, sean de robots o de facturas. (Cuidado con la palabra «columna», que aquí tiene dos trabajos: la columna de la tabla, y la columna de la foto donde está la yema.)

### 2.2 · Repartir el camino

El nudillo del índice puede ir de −18 a 127,8 grados. Queremos 10 paradas, bien repartidas, y que entren las dos puntas. `range` no sirve: no admite decimales y deja fuera el último. La herramienta es otra:

```python
np.linspace(0, 90, 10)      # [ 0. 10. 20. 30. 40. 50. 60. 70. 80. 90.]
```

«Diez números repartidos por igual entre 0 y 90, **los dos incluidos**». ¿Y por qué van de 10 en 10, y no de 9 en 9? Los postes de la valla: diez postes, **nueve** huecos. 90 entre 9, 10. Con el nudillo son 145,8 grados entre 9 huecos: 16,2 grados de parada a parada. Acuérdate de ese 16.

### 2.3 · Barrer

Los ingenieros llaman **barrer** a recorrer algo de punta a punta midiendo, como quien barre un pasillo. La función `barrer(motor)` hace esto diez veces: pone los 16 motores a cero menos ese, manda la orden, espera, hace la foto, busca la yema y apunta cuatro cosas en su renglón.

*(El «Tu turno 1» es ese renglón. `tabla[n] = […]` llena la fila `n` de un golpe. Son cuatro datos, en el orden del dibujo de arriba. Pregúntate de cada uno: ¿de dónde sale? Y del sensor, ojo: `sensores()` te da los dieciséis. ¿Cuál quieres?)*

Hay dos piezas nuevas en esa función.

**`np.nan`**, «no es un número». Es la casilla en blanco de las tablas. En un diario ponías `None`; una tabla de NumPy solo admite números, así que tiene un número especial que significa «no hay número». Y es contagioso: cualquier cuenta en la que entre un `nan` da `nan`. Está bien que sea así. Un hueco no debe disfrazarse de cero.

**`buscar_yema(…) or [np.nan, np.nan]`**. «Lo que diga el buscador; y si no dice nada, esto otro». Es la pereza de Python de Py0.3, con `or`: si lo primero vale, se queda con ello y ni mira lo segundo. Como `None` cuenta como vacío, pasa al segundo.

### 2.4 · Preguntar a la tabla

Y ahora se cobra el trabajo. Sin un bucle:

| Pregunta | En Python | Contesta |
|---|---|---|
| ¿En qué filas se ha visto la yema? | `tabla[:, 3]` | 310, 288, 251, 204, 153, 107, 75, 57, 54, 61 |
| ¿Cuál es la más alta en la foto? | `tabla[:, 3].min()` | 54 |
| ¿Con qué órdenes se ve por encima de la fila 100? | `tabla[tabla[:, 3] < 100, 0]` | 79, 95, 112, 128 |

La tercera merece leerse con calma, porque es una cebolla de dos capas. Dentro: `tabla[:, 3] < 100`, el micrófono. «Que levante la mano la postura cuya fila sea menor que 100». Sale una máscara de diez síes y noes. Fuera: `tabla[esa máscara, 0]`. «De las que han levantado la mano, dime la columna 0, la orden».

*(El «Tu turno 2» es la peor diferencia entre sensor y orden, en una línea. Cebolla otra vez: resta, tamaño, el mayor.)*

---

## Parte 3 · Sentir y ver no son lo mismo

Cuarenta números en una tabla no se ven. Dibujados, sí. Y salen dos dibujos muy distintos **del mismo movimiento**:

![Dos gráficas del nudillo del índice. A la izquierda, orden y sensor: una recta en diagonal. A la derecha, orden y fila de la foto: una curva que sube despacio, luego deprisa, se aplana y al final baja](imagenes/P0.5_sentir_y_ver.png)

Primero los ejes, siempre. Los dos tienen abajo lo mismo, la orden. A la izquierda, en vertical, lo que marca el sensor. A la derecha, la fila donde la cámara ve la yema, con el eje dado la vuelta para que arriba en el dibujo sea arriba en la foto.

Ahora cuéntalos.

**La de la izquierda:** «cuando la orden sube, el sensor sube lo mismo». Una recta. El motor obedece igual de bien en todo su recorrido. Es un dibujo aburrido, y en un robot lo aburrido es una bendición.

**La de la derecha:** «al principio la yema sube despacio; en el centro, muy deprisa; hacia los 100 grados casi se para, y al final baja un poquito».

Cada punto está a los mismos 16 grados del siguiente. Pero mira cuántas filas hay de uno a otro. En el centro, unas 50. Arriba, entre el octavo y el noveno, **3**. El dedo ha girado lo mismo. La cámara ha visto una cosa y la otra.

Es el reloj de agujas de la primera carta. Quien gira es la mano, siempre igual. Quien ve subir y bajar la punta eres tú, desde tu sitio, y desde tu sitio unas veces sube mucho y otras casi nada.

> **Una recta dice «siempre cambia igual». Una curva dice «depende de dónde estés».**

Lo que la mano siente es una recta. Lo que ve es una curva. Medio curso consiste en aprender esa curva, porque esa curva es **su cuerpo visto desde su ojo**.

*(El «Tu turno 3» es dibujar la segunda: elegir qué columna de la tabla va en horizontal y cuál en vertical.)*

---

## Parte 4 · Tu buscador, con micrófono

El retrato completo pide 160 fotos. Tu buscador de P0.3, el que lee la foto con el dedo, tarda una octava de segundo en cada una. Son 20 segundos solo para la yema roja. Aguantable. Con las miles que vendrán, no.

Toca escribir la versión de estadio. Es el «Tu turno 4». La máscara te la dan con **una** pregunta de las tres, y tú pones las otras dos. Quiero que veas qué hace cada una, porque nunca se dice:

![Cuatro fotos. Con la pregunta «mucho rojo» se ilumina la mano entera y tres yemas. Al añadir «poco verde» quedan la roja y la magenta. Con «poco azul» quedan la roja y la amarilla. Con las tres, solo la roja](imagenes/P0.5_tres_preguntas.png)

| Preguntas | Quién levanta la mano |
|---|---|
| ¿Mucho rojo? | 19 509 píxeles. La chapa clara entera, y tres yemas |
| …¿y poco verde? | Se sientan la chapa y la amarilla. Quedan la roja y la **magenta** |
| …¿o poco azul? | Se sientan la chapa y la magenta. Quedan la roja y la **amarilla** |
| Las tres | Solo la roja |

Cada pregunta echa a un impostor distinto. La del verde echa a la amarilla. La del azul, a la magenta. Quita una y se cuela uno. Las tres hacen falta, y ahora sabes para qué está cada una.

Acuérdate de los tres detalles: `&` y no `and`; cada pregunta entre paréntesis; y se entrega `[columna, fila]`, con las dos medias redondeadas.

Cuando salga ✔, tendrás dos programas que contestan lo mismo. Uno se entiende. El otro corre. Has escrito los dos, y eso vale más que cualquiera de ellos por separado.

---

## Parte 5 · Lo que la mano descubre de sí misma

### 5.1 · Un álbum

Son 16 motores, 10 posturas por motor y 4 datos por postura. ¿Cómo se guarda eso? En un **álbum**: 16 páginas, y en cada página una tabla de 10 renglones y 4 columnas. `retrato.shape` es `(16, 10, 4)`. Tres direcciones, como una foto.

| Pides | Te da |
|---|---|
| `retrato[0]` | La página del motor 0, entera |
| `retrato[0, :, 3]` | De esa página, la columna 3: en qué filas se vio la yema |
| `retrato[:, :, 1]` | De **todas** las páginas, la columna del sensor. Una hoja de 16 × 10 |

La mano se explora entera en unos segundos. 640 números.

### 5.2 · Dieciséis dibujos de lo que siente

El cuaderno dibuja las dieciséis gráficas en una hoja de 4 × 4, un dedo en cada fila. ¿Cómo sabe en qué sitio va cada motor? Con los huevos y las cajas de Py0.1: `motor // 4` dice en qué caja, la fila; `motor % 4`, qué hueco, la columna. El motor 6 es la caja 1, hueco 2: fila 1, columna 2.

En cada cuadro hay una línea gris: lo que saldría si el motor obedeciera siempre. La de color es lo que hizo. **Donde se tapan, obedece. Donde se separan, no llega.** Aquí tienes tres de los que se separan:

![Tres gráficas de orden y sensor. El índice de lado deja de seguir la línea gris a partir de unos 10 grados. El motor medio del índice falla un poco en el extremo de atrás. El nudillo del pulgar se queda plano en 84 grados](imagenes/P0.5_quien_no_llega.png)

### 5.3 · Que lo averigüe ella

*(El «Tu turno 5».)* Queremos una lista de los motores que se apartan más de 3 grados de lo pedido. Para eso hace falta **un número por motor**: su peor error. Es tu línea de antes, pero con las dieciséis páginas de golpe. Y ahí aparece `axis`, que tengo prometido explicarte bien.

Coge una tabla pequeña de errores, dos motores y tres posturas:

```text
                 postura 0   postura 1   postura 2
   motor A          0,5          1           0,2
   motor B          3           35           8
```

- `.max()`: el mayor de **toda** la tabla. 35. Un solo número. No me dice de quién.
- `.max(axis=1)`: recorre cada renglón **hacia la derecha** y quédate con el mayor. A: 1. B: 35. **Uno por motor.**
- `.max(axis=0)`: recorre cada columna **hacia abajo**. 3, 35, 8. Uno por postura.

El truco para no liarse: `axis` no dice lo que quieres conservar. Dice **lo que se aplasta**. La tabla es de 2 × 3, motores por posturas. La dirección 0 son los motores; la 1, las posturas. ¿Quieres quedarte con los motores? Pues aplasta las posturas: `axis=1`. En el retrato, de 16 × 10 quedan 16.

### 5.4 · No están rotos

Salen siete. Y la explicación es la parte que más me gusta de este cuaderno: **chocan**.

**Los de «lado»** abren y cierran los dedos como un abanico. Con todos estirados, enseguida tropiezan con el vecino. Y no solo tropiezan: **lo empujan**. Lo he medido. Le pido al índice que se abra del todo hacia el corazón, 60 grados. Él se queda en 25. Pero el corazón, al que nadie ha pedido nada, se ha ladeado 18, y el anular, 10. Es el metro en hora punta: uno se mueve y se mueven tres.

Hacia fuera es otra cosa. El índice, hacia el lado del pulgar, llega a sus 60 sin despeinarse. El anular, hacia el otro, también. Allí no hay nadie.

**El nudillo del pulgar** se para en 84 grados, de los 140 que le piden. Ha tocado la propia mano.

**Los de «medio»** no pueden doblarse del todo hacia atrás. Se quedan a 5 grados: tropiezan con otra pieza de su mismo dedo.

Ahora piensa en lo que ha pasado. Nadie le ha dicho a esta mano qué es un choque. Nadie le ha dicho que tiene vecinos, ni dónde. No lo pone en ninguna línea. **Lo ha descubierto moviéndose y comparando lo que pidió con lo que sintió.** Así es como descubriste tú los bordes de tu cuna.

> **Buen sitio para parar.** Falta lo que ve, y ahí están las sorpresas gordas.

---

## Parte 6 · El autorretrato

### 6.1 · Míralo

Aquí está. En cada cuadro, un motor. La línea es el camino que hace la yema en la foto cuando ese motor va de punta a punta:

![Dieciséis fotos de la mano con el camino de la yema dibujado. Los nudillos hacen arcos grandes; los de lado, arcos tumbados; los medios y las puntas, arcos cada vez más cortos; en el giro del pulgar solo hay un punto](imagenes/P0.5_el_retrato.png)

Este es el autorretrato de una mano, hecho por ella misma. Nadie ha dibujado nada. Son los sitios donde se ha visto.

Léelo por **columnas**, de arriba abajo:

- **Los nudillos.** Tres arcos grandes y casi iguales, en el índice, el corazón y el anular. Son la misma pieza puesta tres veces. Recorren unos 300 píxeles.
- **Los de lado.** Arcos tumbados: llevan la yema de izquierda a derecha.
- **Los medios**, unos 175 píxeles. **Las puntas**, unos 90. Cada vez más cortos. ¿Por qué? Porque cuanto más cerca de la yema está la bisagra, menos dedo arrastra. Mueve el brazo entero desde el hombro: tu mano hace un arco enorme. Muévelo desde el codo: la mitad. Desde la muñeca: un palmo.
- **El pulgar** va a su aire. No está hecho como los demás, y el dibujo lo cuenta mejor que cualquier explicación.

### 6.2 · El motor que no se ve

Busca «pulgar giro». Un punto. Diez posturas, y todos los puntos caen en el mismo sitio.

¿Está estropeado? No. Su sensor dice que ha girado 140 grados y ha obedecido como un reloj.

El cuaderno lo mide. Entre cada postura y la siguiente calcula la distancia con Pitágoras, y suma los nueve tramos. `np.diff` da las diferencias entre cada número y el anterior: diez filas, nueve saltos, los huecos de la valla. El nudillo del índice recorre 303 píxeles. El giro del pulgar, **4**.

Ese motor hace girar el pulgar **sobre sí mismo**. Coge un destornillador recto y gíralo entre los dedos. Da vueltas, y la punta no se mueve del sitio. Eso es lo que ve la cámara: una punta que no se mueve.

Ahora coge una llave Allen, de esas que vienen con los muebles, las que tienen forma de L. Agárrala por el lado largo y gírala igual. **La punta dibuja un círculo entero.**

Tus dedos han hecho lo mismo las dos veces. Lo que ha cambiado es la forma de lo que giraban. Pues mira el pulgar, recto y doblado:

![A la izquierda, el pulgar recto: girarlo 120 grados no mueve la yema. A la derecha, el pulgar doblado 60 grados: el mismo giro la lleva de abajo arriba de la foto](imagenes/P0.5_motor_invisible.png)

| Giro | Con el pulgar recto | Con el pulgar doblado 60 |
|---|---|---|
| 0 | `[135, 172]` | `[202, 206]` |
| 60 | `[134, 170]` | `[185, 118]` |
| 120 | `[134, 171]` | `[164, 81]` |

El mismo motor. La misma orden. Con el pulgar recto, nada. Con el pulgar doblado, 125 filas.

De aquí salen dos lecciones, y las dos son para siempre:

> **Que no se vea no quiere decir que no pase.** El sensor lo sabía. La cámara, no.

> **Lo que hace un motor depende de cómo estén los demás.**

### 6.3 · Lo que el retrato no sabe

La segunda lección tiene una consecuencia seria, y el cuaderno la dice con palabras: «es verdad, pero no es toda la verdad». Yo he querido medir cuánto le falta.

La mano ha aprendido qué hace el nudillo solo, y qué hace el motor medio solo. ¿Y si mueve **los dos**? Lo natural sería sumar. «El nudillo a 60 me lleva la yema de aquí a allí. El medio a 60 me la lleva otro tanto. Pues los dos juntos, la suma». Es lo que haríamos todos. Se lo he pedido, y después he movido la mano de verdad:

| Nudillo y medio | Sumando, se vería en | Se ve en | Falla por |
|---|---|---|---|
| 30 y 30 | `[335, 163]` | `[321, 154]` | 16 píxeles |
| 60 y 30 | `[310, 72]` | `[289, 83]` | 23 píxeles |
| 60 y 60 | `[296, 22]` | `[270, 77]` | **61 píxeles** |
| 90 y 45 | `[269, −5]` | `[251, 63]` | **71 píxeles** |

Mira la última. Dice que la yema se verá en la fila **−5**. No existe. Se sale por arriba de la foto. Otra vez un resultado imposible haciendo de campana.

¿Por qué no se pueden sumar? Porque el nudillo, al doblarse, **ha girado el suelo sobre el que se apoya el siguiente motor**. Es dar instrucciones a alguien por la calle: «dos pasos al frente» no lleva al mismo sitio si antes ha girado a la derecha.

Conocer cada parte por separado no es conocer el conjunto. Vale para manos, para equipos y para familias. Por eso, en el tema 2.5, la mano dejará de mover los motores de uno en uno y los agitará **todos a la vez y al azar**, dos mil veces. Como el bebé.

---

## Parte 7 · «Quiero mi yema ahí»

Hasta ahora la pregunta era: «si hago esto, ¿dónde me veré?». La que sirve para algo es la contraria: «**quiero verme ahí. ¿Qué hago?**».

Con el retrato se puede contestar. Quieres la fila 150. Recorres la columna de las filas, 310, 288, 251, 204, 153, 107…, y buscas la que más se parece. La 153. Está en la posición 4. ¿Qué orden diste ese día? 46,8. Pues esa.

*(El «Tu turno 6». Restas 150 a todas, les quitas el signo y buscas la más pequeña. Pero cuidado: `.min()` te diría **cuánto vale** la más pequeña, 3. Y tú quieres saber **en qué posición está**. Eso lo dice `.argmin()`. Una cosa es el tiempo del ganador; otra, su dorsal. En el corrector verás `lambda`, una función escrita al vuelo en medio de una línea. Hoy puedes pasar de largo.)*

La mano da la orden, se mira y se ve en la 153. Muy cerca. Ha decidido **ella sola** qué hacer, consultando sus recuerdos. ¿Y con otras?

| Quiere | Se ve en | Falla por |
|---|---|---|
| 100 | 107 | 7 |
| 180 | 204 | **24** |
| 230 | 251 | **21** |
| 270 | 288 | **18** |

Mal asunto. ¿Qué pasa con la 180? Busca en la tabla. Tienes la 204 y la 153. La 180 está **en medio**, y ninguna de las dos se le parece. Solo tiene diez recuerdos, y si lo que quieres cae entre dos, se tiene que conformar con uno. Es como cambiar de talla en unos zapatos que solo hacen del 38 y del 41.

Se podría arreglar con más recuerdos. Pero fíjate en lo que harías tú: «si con 30 me vi en la 204 y con 47 en la 153, para verme en la 180 daré algo así como 38». Eso no es recordar. Es **leer entre dos recuerdos**. Es la mejor parte de C0.5, y con los mismos diez recuerdos la mano dejará de fallar por 24 para fallar por 1.

---

## Parte 8 · Dónde está hoy el aprendizaje

- **La experiencia**: 160 posturas, y lo que pasó en cada una.
- **El modelo**: el retrato. Contesta sobre su cuerpo **sin moverse**.
- **Lo que ha descubierto sin que nadie se lo diga**: quién choca, quién se ve y quién no.

Falta la otra mitad. Hoy el plan de exploración lo has puesto tú: de punta a punta y de uno en uno. Falta que ella decida **qué probar**, y que su modelo valga con los 16 a la vez. Con diez posturas por motor serían las $10^{16}$ de C0.4, los diecisiete millones de años. Ahí se rompen las tablas, y ahí entran las redes.

Y en qué se queda corta la comparación con el bebé. Él no mueve los músculos de uno en uno, ni va de tope a tope tomando notas. Sus primeros movimientos los mezclan todos, y a menudo sin querer. Lo de hoy se parece más al técnico que revisa una máquina recién llegada, botón por botón, con un cuaderno en la mano. También es una manera muy respetable de conocerse.

---

## Parte 9 · El hito

**El retrato está completo y dice la verdad, también sobre lo que la mano nunca ha probado.**

Usa tus tres trabajos: el `retrato`, tu lista `no_llegan` y tu `buscar_rapido`. Comprueba cuatro cosas:

1. Que están los 16 motores, sin huecos.
2. Que **predice**. Saca 32 órdenes de una baraja, la número 5, dos por motor. Ninguna está en la tabla. El retrato dice dónde se vería la yema. *Después* se mueve la mano y se mira. Tiene que fallar por menos de 5 píxeles en al menos 30.
3. Que tu buscador rápido coincide con el del curso.
4. Que tu lista de los que no llegan es la buena.

Lo importante es el segundo. Primero se dice, después se mira. **Un modelo no se examina con lo que ya vivió.** El cuaderno acierta las 32. Yo, por curiosidad, he sacado otras 192 de otra baraja: las 192, y con menos de un píxel de error de media.

*(Con motores de uno en uno. Ya sabes que con dos a la vez es otra historia.)*

Las líneas nuevas:

| Línea | Cómo leerla |
|---|---|
| `np.isnan(retrato).any()` | «¿Hay algún hueco en alguna parte?» |
| `list(range(16)) * 2` | Los 16 motores, y otra vez los 16. Es una lista, así que `* 2` la repite |
| `azar.uniform(MINIMOS[motor], MAXIMOS[motor])` | Una orden cualquiera de las que ese motor admite |
| `leer_retrato(…)` | Lee **entre** dos puntos de la tabla. C0.5 te enseña cómo |
| `np.save("guardado/retrato.npy", retrato)` | Pasa la tabla al papel, tal cual. `np.load` la recupera |

---

## Parte 10 · Por dentro: lo nuevo de la celda del taller

De consulta. Los bloques A a G son los de siempre.

- `COLOR`: el color de cada dedo en las gráficas. Algo más oscuros que las pegatinas, y elegidos para que se distingan también si eres daltónico.
- `plt.rcParams.update({…})`: el aspecto de todas las gráficas.
- `dedo_de(motor)`: de qué dedo es un motor, con `motor // 4`.
- `aclarar(imagen)`: mezcla la foto con blanco, para que las líneas destaquen.
- `buscador_lento(imagen)`: tu buscador de P0.3.
- `leer_retrato(retrato, motor, orden)`: con `np.interp`, calcula lo que tocaría entre dos posturas.
- `demostracion()`: el vídeo del principio, 15 posturas del nudillo.
- `respuesta_de(…)`: la de P0.4, que recoge tus errores sin pararse.

---

## Parte 11 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| `could not broadcast input array` | Metes en un renglón más o menos números de los que caben. Son cuatro |
| Las gráficas salen planas, a cero | Falta tu renglón en `barrer`, o no has repetido el apartado 6.1 después de ponerlo |
| `The truth value of an array… is ambiguous` | Has puesto `and` con tablas. Es `&`, y con paréntesis |
| `errores` es un solo número | Falta el `axis=1` |
| `IndexError: too many indices` | Pides tres direcciones a una tabla de dos, o al revés. Mira su `.shape` |
| La gráfica sale boca abajo | `plt.gca().invert_yaxis()`. En una foto, las filas crecen hacia abajo |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Barrido | Recorrer de punta a punta, midiendo |
| `np.linspace` | Paradas repartidas por igual, con las dos puntas |
| `nan` | La casilla en blanco de una tabla. Contagia |
| `axis` | La dirección que se **aplasta** |
| `argmin` | El dorsal del más pequeño, no su tiempo |
| `np.diff` | Los huecos entre postes |
| Retrato | La tabla que une cada orden con lo que la mano siente y ve |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y demostración | Recuadro y Parte 1; por dentro, Parte 10 |
| 3. Del diario a la tabla | Parte 2 |
| 4. Tus primeras gráficas | Parte 3 |
| 5. Tu buscador, sin un solo bucle | Parte 4 |
| 6. El retrato completo | Partes 5 y 6 |
| 7. Usar el retrato | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 0.5 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10, 11 y 12 |

Unas dos horas. El cuaderno propone parar al final del apartado 5.

La imagen para llevarte: dos personas giran algo entre los dedos con el mismo gesto. Una tiene un destornillador; la otra, una llave en forma de L. Quien mire solo la punta dirá que la primera no hace nada. No la creas.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La siguiente es la de C0.5, y con ella se cierra la ciencia de esta etapa. Aprenderás a leer entre dos recuerdos, y verás que «la pendiente» de una gráfica contesta a una pregunta que te importa mucho: si muevo el dedo un grado, ¿**se nota**? Si `axis` te sigue bailando, dímelo. Baila a todo el mundo.
