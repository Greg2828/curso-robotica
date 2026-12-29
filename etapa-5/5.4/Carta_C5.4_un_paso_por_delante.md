# Carta del cuaderno C5.4

## El helado que llegaba a casa

*Para leer antes de abrir `C5.4_un_paso_por_delante.ipynb`. Va después de la carta de P5.4.*

---

Querido nieto:

En la plaza de mi pueblo, en agosto, vendían helado de corte: una loncha gorda entre dos galletas. Y yo tenía una abuela que no podía bajar a la plaza.

Un domingo compré uno y eché a correr. De la plaza a su casa había diez calles. Y a cada calle, el helado perdía un poco. No perdía siempre lo mismo, fíjate. Perdía **la décima parte de lo que quedaba**. De un helado grande goteaba mucho. De uno pequeño, poco.

Llegué con un tercio de helado y los dos brazos pringados hasta el codo. Mi abuela se lo comió como si fuera entero.

Aquella tarde aprendí tres cosas, aunque tardé cincuenta años en saber que las había aprendido. Que un helado en la plaza no vale lo mismo que un helado en la plaza **visto desde casa**. Que para saber cuánto vale desde mi calle me basta con saber cuánto vale desde la siguiente. Y que, si oigo la campanilla del heladero, se me hace la boca agua **antes** de ver el helado.

Con eso está hecho el cuaderno de hoy. En la carta de P5.4, una regla de una línea encontró todos los caminos. Parecía magia. Hoy le quitamos la tapa.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P5.4:** el valor es lo bien que se puede acabar desde una situación. Se calcula preguntando a la vecina, y un barrido es aplicar la regla una vez a todas.
>
> **De C5.1:** el valor esperado. Cada premio por su probabilidad, y se suma. Con 0,8 de ganar 10, son 8.
>
> **De Python:** `0.9 ** 3` es 0,9 multiplicado por sí mismo tres veces. Sale 0,729.

---

## Parte 1 · El muro

De la carta de P5.4 te quedaste con tres cosas sin explicar. Unas las viste. Otras, a lo mejor, se te colaron:

1. **¿Por qué 0,9?** ¿Quién dijo ese número? ¿Qué pasa con otro?
2. Al principio, **todos los valores eran inventados**. Cada uno se fiaba de otro que tampoco sabía nada. ¿Por qué no se engañaron todos para siempre?
3. La mano probó **las 960 cosas** antes de empezar. ¿Y si no se puede?

La segunda es la que quita el sueño.

> **¿Cómo puede salir una verdad de preguntarse unos a otros, cuando nadie la sabe?**

---

## Parte 2 · Lo que se derrite

### 2.1 · Cien hoy, o cien dentro de un año

¿Prefieres 100 euros hoy o 100 dentro de un año? Hoy. Ni lo piensas.

¿Y **90** hoy o 100 dentro de un año? Ah. Ahí ya te rascas la cabeza. Pues si dudas justo ahí, es que un año de espera te derrite la décima parte. Tu descuento es **0,9**.

En los libros, ese número se escribe con una letra griega, **γ**. Se lee «gamma».

### 2.2 · A mano

Un premio de 100 que llega dentro de **dos** pasos, con gamma 0,9:

```text
al llegar            100
un paso antes        100 × 0,9 = 90
dos pasos antes       90 × 0,9 = 81
```

Hoy vale **81**. Con diez pasos, como mis diez calles, 35. Un tercio de helado. En fórmula, γᵏ · premio, donde la *k* es cuántos pasos faltan.

*(El «Tu turno 1» es esa cuenta. El premio, por gamma elevado a la espera. En Python, «elevado» son dos asteriscos, y van antes que la multiplicación.)*

![Tres curvas que bajan desde 100. Con gamma 0,5 llega a cero en seis pasos. Con 0,9, en unos cuarenta. Con 0,99, a los sesenta pasos aún va por 55](imagenes/C5.4_un_premio_que_se_derrite.png)

### 2.3 · Un euro para siempre

El cuaderno te hace entonces una pregunta con trampa. Te dan un euro en cada paso, **para siempre**. No se acaba nunca. ¿Cuánto vale eso hoy?

Infinito, ¿no? Pues no. Con gamma 0,9 vale **10 euros**.

Vamos a ver por qué, que es bonito. Llama *tesoro* a todo ese montón. ¿Qué tienes? Un euro ahora mismo. ¿Y mañana? Mañana tendrás otra vez… un euro por paso, para siempre. O sea, **el mismo tesoro**. Pero mañana. Y lo de mañana se derrite:

```text
tesoro = 1 + 0,9 × tesoro
```

Le pasa como a una bañera con el tapón mal puesto y el grifo abierto. Entra un litro por minuto, y se va la décima parte de lo que hay. Cuando hay poca agua, entra más de la que sale, y sube. Cuando hay mucha, sale más de la que entra, y baja. ¿Dónde se queda? Donde la décima parte sea justo un litro. En **diez**.

La cuenta general es 1 / (1 − γ), y tiene una lectura que vale oro:

| Gamma | Un euro para siempre vale | O sea, la vista le alcanza… |
|---|---|---|
| 0,5 | 2 | dos pasos |
| 0,9 | 10 | diez pasos |
| 0,99 | 100 | cien pasos |

### 2.4 · Ni miope, ni con la vista perdida

¿Entonces, cuanta más vista, mejor? Tampoco. Un intento en P5.3 duraba 25 pasos. Mira cuánto vale un premio de 1 que está a 25 pasos, y cuánto si está a 24:

| Gamma | A 25 pasos | A 24 pasos | ¿Se nota haber avanzado uno? |
|---|---|---|---|
| 0,5 | 0,00000003 | 0,00000006 | El doble… de nada |
| 0,9 | 0,072 | 0,080 | Sí |
| 0,99 | 0,778 | 0,786 | Un poco |
| 0,999 | 0,975 | 0,976 | Casi nada |

Con 0,5, el premio está tan lejos que se confunde con el cero. Con 0,999 lo ve de sobra, pero acercarse o no acercarse le parece lo mismo. Es el que tiene paciencia infinita, dando vueltas, que vimos en P5.4.

No hay un gamma bueno. Hay uno que **pega** con lo larga que es tu tarea.

---

## Parte 3 · La ecuación entera

### 3.1 · Pieza a pieza

En P5.4 todo era sencillo: solo había premio al llegar, y nada patinaba. La ecuación de verdad tiene las dos cosas. En el cuaderno la verás así:

> V(s) = máx ( r + γ · media de V(s′) )

No la leas de corrido. Se lee como una factura:

| Trozo | Lo que dice |
|---|---|
| V(s) | Lo que vale estar **aquí** |
| máx | De todo lo que puedo hacer, me quedo con lo mejor |
| r | Lo que gano en este paso |
| γ | Lo siguiente llega un paso tarde, así que se derrite un poco |
| media de V(s′) | Lo que vale, **de media**, el sitio en el que caeré. La comilla se lee «prima», y quiere decir «el siguiente» |

*Lo de ahora, más lo de luego, derretido.* Ya está.

### 3.2 · El pasillo que patina

Vuelve el pasillo de C5.3, ahora con ocho casillas. La última es la salida, y vale 1. De cada 10 pasos que das, 8 te llevan a la siguiente. En los otros 2, patinas y te quedas donde estás.

Coge una casilla que cree valer 0,5, y que tiene delante la salida, que vale 1. ¿Cuánto vale de verdad?

```text
8 de cada 10 veces acabo en la salida:   0,8 × 1    = 0,80
2 de cada 10 veces me quedo aquí:        0,2 × 0,5  = 0,10
de media                                              0,90
y llega un paso tarde                    0,90 × 0,9 = 0,81
```

*(El «Tu turno 2» es esa cuenta, para la casilla `i`. La de delante es `valor[i + 1]`. No te olvides del paréntesis: gamma multiplica a todo.)*

¿Has visto lo raro? Para calcular lo que vale **ella**, hemos usado lo que ella **cree** que vale. Un poco de su mentira se ha colado: 0,10. No pasa nada. En la siguiente pasada se colará menos.

### 3.3 · Dos maneras de saber lo mismo

Cien barridos después, el cuaderno te pone dos columnas:

| Casilla | Con la ecuación | Paseando 4.000 veces |
|---|---|---|
| 1 | 0,402 | 0,40 |
| 4 | 0,594 | 0,59 |
| 7 | 0,878 | 0,88 |
| 8 | 1 | 1 |

(A ti la segunda columna te bailará en la tercera cifra. Son paseos.)

Párate un momento delante de esta tabla. La columna de la derecha es **vivirlo**: recorrer el pasillo cuatro mil veces desde cada casilla, apuntar, y hacer la media. La de la izquierda no ha dado **ni un paseo**. Solo ha preguntado a la casilla de al lado. Muchas veces.

Y dicen lo mismo.

Una curiosidad más. Entre una casilla y la siguiente siempre hay el mismo cociente: 0,878. Si no se patinara, sería 0,9. Esa diferencia es **lo que cuestan los patinazos**: a cada calle, el helado se derrite un poco más, porque a veces te caes y tardas más en recorrerla.

> **Para saber lo que vale un sitio no hace falta llegar al final. Basta con dar un paso, y preguntarle al siguiente.**

---

## Parte 4 · Un respiro

> **Buen sitio para parar.** Un premio que tarda se derrite, y gamma dice cuánto. La ecuación de Bellman es una factura de dos líneas: lo de ahora, más lo de luego derretido. Y da lo mismo que vivirlo miles de veces.
>
> Queda la que quita el sueño. Todos se fían de todos, y nadie sabe nada.

---

## Parte 5 · El optimista y el pesimista

### 5.1 · Dos calles de mentirosos

Hagamos la prueba a lo bestia. Dos pasillos iguales. En uno, cada casilla está convencida de que vale **50**. En el otro, de que vale **−30**. Los dos son un disparate: la verdad está entre 0,4 y 1.

Y que se pregunten unas a otras. A ver qué pasa.

Para saber si se van poniendo de acuerdo hay que medir cuánto discrepan. Usamos la **peor** diferencia, casilla por casilla. Con `[1, 5, 2]` y `[1,5, 2, 2]`, las diferencias son 0,5, 3 y 0. La peor, **3**.

*(El «Tu turno 3» es eso. `np.abs` quita el signo, y `.max()` se queda con la mayor.)*

### 5.2 · Las mentiras se derriten

Al empezar discrepan en 80: de −30 a 50. Un barrido. El optimista pasa a decir 45. El pesimista, −27. Ahora discrepan en **72**.

¿De dónde sale el 72? De 80 × 0,9. Piénsalo con el helado. Cada valor nuevo es lo que decía la vecina, **derretido**. Si lo que decían las vecinas era mentira, la mentira también se derrite. En cada barrido, un poco. 80, 72, 64,8…

![Una línea discontinua que baja despacio desde 80. La línea azul de lo medido va encima hasta el barrido 7, y entonces se desploma, y en el 12 ya está casi en cero](imagenes/C5.4_el_optimista_y_el_pesimista.png)

Y hay **una sola cosa** que no se derrite. La salida. La salida vale 1 porque sí, porque es verdad. No le pregunta a nadie.

En la cola del pescado también había uno así. El que estaba pagando.

Así que, barrido a barrido, las mentiras se gastan, y lo único que queda en pie es lo que venía de la furgoneta. Esa es toda la demostración, y no hay más. Quien la escribió para los libros necesitó una página, pero dice esto.

### 5.3 · Por qué se desploma en el siete

Mira otra vez la línea azul. El cuaderno te dice que el desacuerdo baja **como mucho** así de despacio, que nunca pasa de la raya. Y es cierto. Pero hay algo más, y me quedé un rato mirándolo.

Hasta el barrido 7, clava la raya. Y en el 8, se cae. ¿Por qué en el 8?

Porque la verdad **viaja**. Sale de la salida y avanza una casilla en cada barrido. La casilla 1 está a siete pasos. Durante siete barridos, la pobre no ha oído más que mentiras, cada vez más derretidas: 45, 40,5… y por el séptimo, aún dice 23,9. En el octavo le llega el primer rumor de verdad. Y entonces cae: 17,1. 9,8. 4,9. En el 20 ya dice 0,402.

Hay dos maneras de curarse de una mentira. Que se gaste sola. O que llegue alguien que lo sabe.

### 5.4 · Un corro sin salida

El cuaderno dice que hace falta que gamma sea **menor que 1**. Lo probé con 1, para ver el desastre. Y no hubo desastre. En el pasillo, con gamma 1, también acabaron de acuerdo. Claro: aunque las mentiras no se gasten, la verdad **llega** a todas partes.

Entonces quité la salida. Ocho casillas en corro, cada una preguntando a la de delante, y ninguna que lo sepa. Con gamma 1:

| | Al empezar | Tras 60 barridos |
|---|---|---|
| Pasillo, con salida | 80 | 0,0000 |
| Corro sin salida, gamma 0,9 | 80 | 0,14 |
| Corro sin salida, gamma 1 | 80 | **80** |

Ahí está el pueblo que se engaña para siempre. El rumor da vueltas al corro y vuelve a quien lo inventó, que dice: «¿Ves? Si lo dicen todos».

Con gamma por debajo de 1 no puede pasar, haya salida o no. Es un seguro. Por eso se pone.

---

## Parte 6 · Aprender de la sorpresa

### 6.1 · Sin tabla

Y vamos con la tercera pregunta. Sin tabla de saltos. Sin plano. Solo tienes **lo que te va pasando**.

Entonces, en vez de barrer, haces lo que hacemos todos. Tenías una idea de cómo iba a salir algo. Lo haces. Ves cómo ha salido. Y **corriges un poco** la idea.

```text
esperaba 0,5     ha salido 1      sorpresa +0,5     nota nueva: 0,5 + 0,1 × 0,5 = 0,55
esperaba 0,5     ha salido 0      sorpresa −0,5     nota nueva: 0,5 − 0,1 × 0,5 = 0,45
```

*(El «Tu turno 4» es esa línea. La nota vieja, más `paso` por la sorpresa. La sorpresa es lo que ha salido menos lo que esperaba, en ese orden. Al revés, aprende a hacerlo mal.)*

¿Y qué es «lo que ha salido»? No hace falta esperar al final. Es lo de siempre: lo que gano ahora, más lo que vale, derretido, el sitio al que he ido a parar. **Es Bellman, vivido paso a paso.**

A esas notas se las llama **Q**, y a este método, **Q-learning**. Hay una nota por cada sitio **y cada movimiento**. ¿Por qué no una por sitio, como en P5.4? Porque allí, para decidir, la mano miraba adónde llevaba cada flecha. Aquí no tiene ese plano. Pero si ya tiene apuntado «desde aquí, hacia la derecha: 0,97», no lo necesita. Lee, y va.

### 6.2 · Una habitación a oscuras

El cuaderno la suelta en una habitación de cinco por cinco, con paredes, en la esquina contraria a la salida. Y el suelo patina: 2 de cada 10 veces va a cualquier lado. Tiene cien notas, todas a cero.

![A la izquierda, los pasos que tarda: 159 al principio, y unos 11 a partir del paseo 200. A la derecha, la habitación, con sus paredes y las flechas aprendidas, que van hacia la salida](imagenes/C5.4_sin_tabla_ni_plano.png)

Los veinte primeros paseos, 159 pasos de media. Los veinte últimos, 12. Nadie le ha dado el plano, y no lo tiene. Si le preguntas dónde están las paredes, no sabe de qué le hablas. Tiene cien números, y le basta.

### 6.3 · Lo que ha vivido, y lo que no

Yo sí tengo el plano. Así que calculé los valores de verdad, con Bellman, y los comparé con los suyos:

| Casilla | La verdad | Lo que ella cree | Veces que estuvo allí |
|---|---|---|---|
| Esquina de donde sale | 0,40 | 0,38 | 1.249 |
| Centro de la habitación | 0,65 | 0,66 | 1.065 |
| Junto a la salida | 0,98 | 0,97 | 923 |
| Esquina de arriba a la derecha | 0,39 | **0,03** | 185 |

En su camino de todos los días lo clava. Sale de la esquina y tarda 10,1 pasos. Con el plano en la mano se tardan 9,9.

Pero hay un rincón al que no va casi nunca. Desde allí la salida no está lejos, y ella cree que aquello no vale nada. No es que lo haya comprobado. Es que **no ha vuelto**.

Me hizo pensar. ¿De cuántos sitios decimos «allí no hay nada», y lo que pasa es que hemos ido dos veces, y un mal día?

### 6.4 · Dos averías

Las dos están en la lista de errores típicos del cuaderno, y las probé:

**No explorar.** Con todas las notas a cero, gana la primera de la lista: ↑. Se pasa el paseo entero contra la pared de arriba. Los 600 paseos agotan los 300 pasos.

**Creérselo todo.** Con paso 1, en vez de corregir un poco, borra la nota y apunta lo último. Coge algo que sale bien 8 de cada 10 veces. Con paso 0,1, la nota ronda 0,8, y baila unas nueve centésimas. Con paso 1 dice 0, 1, 0, 1, 1, 1. **Nunca dice 0,8.** Es ese amigo para quien un restaurante es el mejor del mundo o una vergüenza, según cenó ayer.

---

## Parte 7 · La campanilla

¿Te acuerdas de las neuronas de mono de P5.4, las de Schultz? Pues ya puedes entender lo que decían. No decían «zumo». Decían **sorpresa**.

| Qué pasa | Lo que esperaba | Lo que sale | Las neuronas |
|---|---|---|---|
| Llega zumo sin avisar | nada | zumo | Se encienden |
| Una luz lo anuncia, y llega | zumo | zumo | Al llegar el zumo, **ni caso**. Se encienden con la luz |
| Una luz lo anuncia, y no llega | zumo | nada | **Se callan de golpe** |

Es la campanilla del heladero. El primer verano, me ponía contento el helado. El segundo, la campanilla. Y si sonaba la campanilla y al doblar la esquina era el afilador… Aquello era peor que no haber oído nada.

La cuenta que has escrito en el «Tu turno 4» la inventaron en los años ochenta unos señores que querían que aprendieran las máquinas. Y años después apareció, tal cual, dentro de una cabeza.

---

## Parte 8 · ¿Y la cámara?

Una habitación, 25 sitios. Una mesa de casillas, 240. ¿Y si el estado fuera **la foto**?

Una foto pequeña, de 160 por 120, tiene 57.600 números, y cada uno puede valer 256 cosas. No hay papel en el universo para una tabla así. Y lo peor ni siquiera es el papel. Es que **nunca verías dos veces la misma foto**. Cada una sería un rincón al que no has ido.

Lo que hace falta es que lo aprendido en una foto sirva para las que se le **parecen**. Y eso ya sabes quién lo hace, desde P3.5: una red. Quitar la tabla y poner una red en su sitio fue lo que, en 2013, puso a un programa a jugar a la consola Atari mirando solo la pantalla.

Y es lo que empieza en P5.5.

---

## Parte 9 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Gamma 1 en algo que no se acaba | El tesoro crece sin parar | Menor que 1 |
| Gamma muy bajo | No ve el premio | 1 / (1 − γ) pasos de vista |
| Al terminar, sumar lo que vale «después» | Después de la salida no hay nada | Ahí, solo el premio |
| Paso de corrección 1 | Se cree cada golpe de suerte | Pequeño: 0,1 |
| No explorar | Notas a cero para siempre | El atrevimiento de P5.2 |

El tercero es traicionero, porque en esta habitación **no se nota**: las notas de la salida no las toca nadie, y son cero. Con una red sí se notará, y mucho.

---

## Parte 10 · Lo que está simplificado

**La demostración vale para tablas.** El helado se derrite porque cada casilla tiene su propio número. Con una red, al tocar una nota se mueven un poco todas las demás, y ya no hay garantía. A veces acaba mal. Parte del trabajo de 5.7 es domar eso.

**El paso de corrección debería ir bajando.** Con 0,1 fijo, las notas tiemblan un poco siempre. Aquellas nueve centésimas.

---

## Parte 11 · Por dentro: el código

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `recorrer(desde, gamma)` | Un paseo de verdad por el pasillo, y lo que valió |
| `dar_un_paso(sitio, movimiento)` | Mueve por la habitación. 2 de cada 10 veces, a cualquier lado |
| `PAREDES` | Un conjunto. `nuevo in PAREDES` pregunta si está dentro |
| `notas[sitio]` | `sitio` es una pareja (fila, columna). Saca de ahí las cuatro notas |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Las dos columnas del pasillo no coinciden | Gamma solo multiplica a un trozo: falta el paréntesis |
| El desacuerdo sale negativo, o de cero | Falta `np.abs`, y las diferencias se tapan unas a otras |
| Los paseos no bajan de 300 | La sorpresa está restada al revés, o `corregir` no suma la nota vieja |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Gamma, γ | El descuento: cuánto se derrite un premio por cada paso de espera |
| Q | La nota de hacer un movimiento en un sitio |
| Q-learning | Aprender esas notas corrigiendo un poco después de cada paso |
| Sorpresa | Lo que ha salido, menos lo que se esperaba. En los libros, *error de diferencia temporal* |

Gamma vuelve mañana mismo, repartiendo méritos. La sorpresa, en el 5.6, con un nombre muy fino. Y las notas Q, en el 5.7, dentro de una red.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Un premio que se derrite | Parte 2 |
| 3. La ecuación entera | Partes 3 y 4 |
| 4. ¿Y si las vecinas mienten? | Parte 5 |
| 5. Sin tabla: aprender de cada paso | Partes 6 y 7 |
| 6. Y la cámara, ¿qué pinta aquí? | Parte 8 |
| 7 y 8. Errores típicos y lo simplificado | Partes 9 y 10 |
| 9 y 10. Por dentro y palabras | Partes 11 y 13 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un crío que corre calle arriba con un helado en la mano. En cada esquina queda un poco menos. Y las mentiras, por suerte, se derriten igual que los helados.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Se acabaron las casillas. En la carta de P5.5 volvemos a la mesa de verdad, con sus milímetros, y la que decide es una red. Nadie le dirá nunca qué había que hacer. Solo «frío» o «caliente», como en aquel juego. Y aun así aprende. Si hoy algo se te resiste, será el corro sin salida. Júntate con dos amigos, y que cada uno diga la hora que ha dicho el de al lado. Hasta que uno no mire un reloj, no hay nada que hacer.
