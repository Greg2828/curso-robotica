# Carta del cuaderno P2.3

## Oírse a uno mismo, tarde

*Para leer antes de abrir `P2.3_motores_de_verdad.ipynb`. Va después de la carta de C2.2.*

---

Querido nieto:

Una vez me hicieron leer cuatro frases por la megafonía de un estadio vacío. Cuatro frases tontas, de bienvenida. Las llevaba aprendidas. Abrí la boca, dije «buenas tardes», y medio segundo después, desde el fondo de las gradas, **me contestó mi propia voz**: «…enas tardes».

No fui capaz de acabar la segunda frase. Empecé a tartamudear, yo, que hablo por los codos. Alargaba las palabras, me paraba, volvía atrás. El técnico se reía. «Le pasa a todo el mundo», me dijo. «Tápese los oídos.»

Me los tapé y lo leí del tirón.

La boca era la misma. Las palabras, las mismas. Lo único que había cambiado es que mi voz **me llegaba tarde**. Y con eso basta para que alguien que sabe hablar tiemble.

Hoy le vas a hacer eso a la mano que afinaste con tanto mimo en P2.2. Le vas a poner tres defectos, los tres que tiene cualquier motor de verdad: la fuerza se le acaba, se entera tarde de las cosas, y su sensor duda. Y vas a verla temblar.

¿Para qué estropear algo que iba bien? Porque este curso acaba en una mano real. Quien aprende con motores perfectos descubre los defectos el peor día. Tú los vas a descubrir hoy, sentado y con un café.

Una hora de lectura larga. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P2.2:** la fuerza de un motor es rigidez por lo que falta, menos freno por velocidad. Con poca rigidez, el dedo se queda más lejos de la orden. Y la mano está quieta cuando de una foto a la siguiente casi no cambia ningún píxel.
>
> **De C2.2:** el lazo: ordeno, miro qué pasa, corrijo. Y la **I**, la libreta donde se apunta lo que falta.
>
> **De Py0.3:** una lista se alarga con `append`.
>
> **De Py0.4:** la media: sumar todo y repartir.

---

## Parte 1 · El muro

La misma mano, la misma orden, los mismos frenos de P2.2. Una sola diferencia: el ángulo de cada dedo le llega al control con **10 milésimas de retraso**. La centésima parte de un segundo. Un parpadeo dura quince veces más.

![La punta del dedo corazón. Con el retraso y los frenos de antes, sube y baja sin parar entre 18 y 52 grados. Con el freno corregido llega a 35 y se queda quieta](imagenes/P2.3_una_centesima_tarde.png)

La línea roja es la punta del dedo corazón. Va y viene entre 18 y 52 grados, sin cansarse, más de veinte veces por segundo. Nadie la empuja. Nadie ha tocado un número. Solo se entera de las cosas **un pelín tarde**.

La verde es el mismo dedo con el mismo retraso, después de hacer una resta.

> **¿Qué resta convierte la roja en la verde?**

A eso vamos. Defecto a defecto, del más fácil al más traicionero.

---

## Parte 2 · Primer defecto: la fuerza se acaba

El motor de la mano LEAP de verdad tiene nombre de matrícula: XC330-M288-T. Su fabricante dice que hace, como mucho, **0,93 N·m**.

¿Y cuánto le pide tu control? Haz la cuenta. Si el dedo está a 60 grados de su orden, eso son 1,05 radianes. Por una rigidez de 3,5, salen unos **3,7 N·m**. Cuatro veces más de lo que tiene.

¿Qué hace el motor cuando le pides cuatro veces lo que puede? No se rompe ni protesta. Da **0,93, y punto**. Como un grifo abierto del todo: puedes seguir girando la llave, que no sale más agua. Se llama **tope de fuerza**, y cuando un motor está en él se dice que está *saturado*.

En Python eso se escribe con `np.clip(número, mínimo, máximo)`. En inglés, *clip* es recortar, como quien recorta un seto: lo que sobresale por arriba se corta a la altura del tope, lo que se hunde por abajo se sube al otro tope, y lo que está entre los dos se queda como estaba.

```text
   el control pide   0,2   →   el motor da   0,20      cabe
   el control pide   3,7   →   el motor da   0,93      recortado
   el control pide  −5,0   →   el motor da  −0,93      recortado por el otro lado
```

El signo menos es apretar hacia el otro lado. Por eso hay dos topes, uno de cada signo.

¿Y qué le pasa a la mano? Que tarda más. Nada más:

| Tope | El nudillo gira 60 grados en… |
|---|---|
| sin tope | 60 milésimas |
| **0,93** | **122** |
| 0,50 | 212 |
| 0,20 | 586 |

No tiembla ni se queda más lejos. ¿Por qué? Porque el tope solo se nota **al principio**, cuando falta mucho y el control pide una barbaridad. Conforme se acerca, lo que falta mengua, y lo que se pide también. Llega un momento en que pide menos de 0,93, y desde ahí todo vuelve a ser como en P2.2. El final del viaje, que es donde uno se la juega, es idéntico.

Es el defecto más llevadero. En la carta siguiente verás otro tope, el de **velocidad**, que manda bastante más que este.

---

## Parte 3 · Segundo defecto: todo llega tarde

### 3.1 · La cola del pan

¿Cómo se fabrica un retraso dentro de un programa? Con una **cola**, como la de la panadería. El que llega se pone al final. El que lleva más rato, delante, y es el que sale.

Si siempre hay tres personas esperando, entra uno, sale uno, y tú tardas tres turnos en llegar al mostrador. Cambia personas por **lecturas del sensor**, y ya tienes un sensor que llega tres turnos tarde.

Con una lista de Python son dos órdenes. La primera la conoces. La segunda, casi:

- `cola.append(nuevo)` pone algo **al final**.
- `cola.pop(0)` **saca lo primero y te lo da**. El 0 es la posición, y ya sabes que Python empieza a contar en el cero. La lista se queda con uno menos.

Vamos a verlo despacio, con un dedo que avanza 10 grados en cada turno. La cola empieza con tres ceros dentro, tres clientes que ya estaban:

```text
   turno   entra    la cola, justo antes de sacar     sale    al control le dicen
     1      10          0    0    0   10                0        «está en 0»
     2      20          0    0   10   20                0        «está en 0»
     3      30          0   10   20   30                0        «está en 0»
     4      40         10   20   30   40               10        «está en 10»
     5      50         20   30   40   50               20        «está en 20»
```

Compara la segunda columna con la quinta. En el turno 5 el dedo está en 50, y al control le dicen 20. En el 4, en 40, y le dicen 10. **Siempre 30 grados por detrás.** Tres turnos, a diez grados por turno.

*(El «Tu turno 1» es la línea que saca al primero de la cola. Una orden que hace las dos cosas a la vez: quitarlo y dártelo.)*

### 3.2 · Cuánto se equivoca

Treinta grados porque el dedo avanzaba a diez por turno. Si avanzara a veinte, serían sesenta. Y si estuviera parado, **cero**: a quien no se mueve da igual verlo tarde.

Es la cuenta del coche, velocidad por tiempo:

$$\text{lo que no sabe} = \text{velocidad} \cdot \text{retraso}$$

Guárdate esto, porque es la semilla de todo lo que viene. El retraso no es un error fijo. **Crece con la velocidad.** ¿Y qué otra cosa conoces que crezca con la velocidad?

### 3.3 · Un freno al revés

El freno. Freno por velocidad.

Míralo en un dedo de verdad, con números. La punta del corazón va hacia su orden a 5 radianes por segundo, y el retraso es de 0,010 segundos.

**Primero, lo que no sabe.** 5 × 0,010 = 0,05 radianes, unos 3 grados. El dedo está 3 grados **más adelante** de lo que el control cree.

**Segundo, lo que hace con esa mentira.** El control cree que le falta un poco más de lo que le falta. Así que tira un poco más de la cuenta. ¿Cuánto? Rigidez por ese poco: 3,5 × 0,05 = **0,175 N·m** de más, **hacia donde ya iba**.

**Tercero, lo que hace el freno.** El de ese motor vale 0,024. A 5 radianes por segundo: 0,024 × 5 = **0,12 N·m**, en contra.

```text
         el freno tira hacia atrás          0,12   ◄──────
         el retraso empuja hacia delante           ─────────►   0,175
                                       quedan 0,055 HACIA DELANTE
```

Le has puesto a un coche un pedal de freno, y alguien le ha puesto, sin decírtelo, un pie en el acelerador. Y el acelerador gana.

¿Y a la vuelta? Cuando se pasa y regresa, pasa lo mismo: el control sigue creyendo que falta más de lo que falta, y tira de más **hacia donde va**, que ahora es el otro lado. El retraso empuja siempre a favor de la marcha, vayas para donde vayas. Cada vaivén sale un poco mayor que el anterior. Eso es el temblor.

### 3.4 · La resta

Escribamos los dos tirones, uno debajo del otro:

| | Vale | Hacia dónde |
|---|---|---|
| El freno | freno · velocidad | **En contra** |
| El tirón de sobra | rigidez · retraso · velocidad | **A favor** |

Los dos llevan *· velocidad* al final. Son **la misma clase de cosa**, con el signo cambiado. Así que se pueden restar, y lo que queda es el freno que tienes de verdad:

$$\text{freno neto} = \text{freno} - \text{rigidez} \cdot \text{retraso}$$

*Neto*, como en el sueldo: lo que de verdad te llega cuando ya te han quitado lo que te quitan. Si sale positivo, queda freno. Si sale negativo, no tienes un freno. Tienes un acelerador.

*(El «Tu turno 2» es esa resta. Ojo con las unidades: el retraso va en **segundos**. Diez milésimas se escriben 0.010. Si pones 10, sale un número enorme y negativo, y todo parece condenado.)*

Con los números de hace un momento: 0,024 − 3,5 × 0,010 = **−0,011**. Acelerador. ¿Y el nudillo? Su freno vale 0,086, porque arrastra el dedo entero. 0,086 − 0,035 = **0,051**. Le sobra.

![A la izquierda, el freno neto de los dieciséis motores: los nudillos y los medios quedan por encima de cero, los lados y las puntas por debajo. A la derecha, lo que tiembla cada uno: los lados y la punta del corazón, entre 17 y 34 grados](imagenes/P2.3_la_resta_avisa.png)

A la izquierda, tu resta, hecha **antes** de mover nada. Los barrotes por debajo de la raya son los sentenciados. A la derecha, lo que tiembla cada uno cuando de verdad se mueven.

Los que tiemblan estaban todos avisados. Has predicho con una resta algo que parecía cosa de brujas.

¿Y las puntas del índice y del anular, que salen negativas y no se mueven? Están justo en el borde. Tienen un acelerador tan flojito que tardan más en arrancar. No están curadas. Están esperando.

---

## Parte 4 · Devolver lo robado

### 4.1 · Sin buscar

En P2.2, encontrar los frenos costó trece vueltas de ensayo. Ahora no hay que buscar nada. Si el retraso se come *rigidez × retraso*, **se lo devolvemos**. A todos: 3,5 × 0,010 = 0,035 más de freno.

Con los frenos de antes, el que más tiembla, tiembla **33,9 grados**. Con el freno devuelto, **0,0**. Es la línea verde del principio.

> **Un retraso es un freno al revés. Cuanta más rigidez y más retraso, más freno hace falta.**

### 4.2 · ¿Cuánto retraso aguanta un motor?

Tienes una balanza, y las balanzas se despejan. ¿En qué momento el freno neto llega justo a cero? Cuando *rigidez × retraso* es igual que el freno. Así que:

```text
   retraso que aguanta  =  freno / rigidez
```

Para un nudillo, 0,086 / 3,5 = 0,025: aguanta **25 milésimas**. Para un motor de lado, **8**. Para la punta del corazón, **7**. He puesto la mano entera a prueba, subiendo el retraso poco a poco:

| Retraso | Motores que tiemblan más de 3 grados |
|---|---|
| 6 milésimas | ninguno |
| 8 | ninguno, por los pelos |
| **10** | 4 |
| 12 | 8 |
| 20 | 15 |

De 8 a 10, el precipicio. Ahí es exactamente donde lo ponía la división.

Fíjate en lo traicionero que es esto. Con 8 milésimas, la mano va perfecta. Con 10, es un sonajero. Entre una y otra puede haber un cable más largo, o un ordenador más ocupado. No avisa.

### 4.3 · Si no se puede poner más freno

A veces no se puede. Entonces queda la otra pieza de la resta: **bajar la rigidez**. Lo he probado, con los frenos viejos y las 10 milésimas:

| Rigidez | Tiembla | Se queda corta |
|---|---|---|
| 3,5 | 33,9° | 1,3° |
| 2,5 | **0** | 1,7° |
| 1,75 | **0** | 2,5° |

Una mano más blanda perdona el retraso. A cambio, llega peor. ¿Se puede tener una mano blanda *y* que llegue bien? Guarda la pregunta. La contesto en la Parte 6.

Por todo esto insistía tanto la carta de C2.2 en que el control viva **dentro del motor**. Ahí el retraso no llega a una milésima. Las 10 de hoy son las de un robot que lleva el control en el ordenador, al otro lado de un cable.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Si te vas ahora, llévate el estadio y la resta. Tu voz tarde te hace tartamudear; el ángulo tarde hace temblar. Y el retraso se come *rigidez × retraso* del freno.
>
> A la vuelta: un sensor que duda, una mano blanda que llega justo, y un ojo que no sabe cuánto tarda.

---

## Parte 6 · Tercer defecto: el sensor duda

### 6.1 · Preguntar muchas veces

Un sensor de verdad nunca dice dos veces lo mismo. El dedo está quieto a 45 grados, y él lee 45,3. Luego 44,1. Luego 46,0. A ese baile se le llama **ruido**, aunque no suene. Hoy es de 1 grado, bastante peor que el de un motor bueno, para que lo notes.

¿Cómo se saca la verdad de alguien que duda? Preguntándole muchas veces. Unas lecturas se pasan, otras se quedan cortas. Al hacer la media, **los fallos se tapan unos a otros**. Es el concurso de adivinar cuántos caramelos hay en el tarro: cada vecino falla, y la media del barrio clava el número.

*(El «Tu turno 3» hace esa media. `lecturas` es una tabla: cada fila, una lectura; cada columna, un motor. Quieres una media **por motor**, así que hay que aplastar las filas. `axis=0`, te acordarás de Py0.5a, es la dirección que se aplasta. Si se te olvida, sale un solo número: habrás mezclado los dedos con el pulgar.)*

| Lecturas | La media falla |
|---|---|
| 1 | 0,78° |
| 4 | 0,41° |
| 16 | 0,20° |
| 64 | 0,10° |
| 256 | 0,05° |

Lee la tabla de arriba abajo, y busca el ritmo. Cada fila tiene **cuatro** veces más lecturas que la anterior. Y el fallo es **la mitad**. Pasar de 1 a 4 cuesta tres preguntas. Pasar de 64 a 256 cuesta ciento noventa y dos, para ganar lo mismo.

¿Por qué no baja más deprisa? Acuérdate del borracho de C1.2. Da pasos al azar, a un lado y a otro, y al cabo de cien pasos no se ha alejado cien: se ha alejado unos diez, la raíz de cien. Los errores de tus lecturas son ese borracho. Al sumar cien lecturas, los errores no suman cien, suman unos diez. Y al repartir entre cien, queda una décima. **El fallo baja con la raíz del número de medidas.** En el 2.5 lo verás con todas las letras.

### 6.2 · Blanda y precisa

Vuelve la pregunta de antes. En P2.2 pusimos rigidez alta para que la mano no se quedara corta. Pero la rigidez pide más fuerza, tiembla más con el retraso, y hace una mano dura. ¿Y si la dejamos blanda, y arreglamos el quedarse corto **de otra manera**?

Piensa en un reloj que se atrasa cinco minutos, y no tiene arreglo. ¿Qué haces? No lo cambias por otro. Aprendes a **leerlo**. O lo pones cinco minutos por delante, y ya da bien la hora.

La mano, igual. La mente manda 50 grados. El dedo, blando, se queda en 47. Pues la mente aprende: «para que se quede en 50, tengo que pedirle 53».

```text
   nueva orden  =  la orden que di  +  ( lo que quería  −  lo que ha salido )
       53       =        50         +  (      50        −         47        )
```

Prueba, y mira otra vez. Si con 53 sale 51, se ha pasado uno. La misma línea lo corrige hacia abajo: 53 + (50 − 51) = 52. No hace falta escribir dos casos. El signo de la resta decide solo si hay que pedir más o menos.

*(El «Tu turno 4» es esa línea. Lo que se corrige es siempre **la última orden que diste**, no la postura que querías. Si el fallo se dobla en vez de bajar, tienes la resta al revés.)*

### 6.3 · Primero medir bien

Vamos a juntarlo todo. Una mano **el doble de blanda**, con su tope, su retraso y su ruido. Se le pide una postura, se mira dónde se queda, se corrige la orden. Dos veces. ¿Con cuántas lecturas se mira? Me ha salido esto:

| Lecturas por mirada | Sin corregir | Tras una | Tras dos |
|---|---|---|---|
| **1** | 2,45° | **3,39°** | 2,24° |
| 16 | 2,55° | 1,06° | 0,71° |
| **250** | 2,54° | 0,31° | **0,28°** |

Mira la primera fila. Corrigiendo con una sola lectura, la mano **empeora**. No es que la fórmula esté mal: es la misma en las tres filas. Es que el sensor le ha dicho «te has quedado corta tres grados», y de esos tres, dos eran un baile del sensor. Ha corregido con mucha diligencia un error que no existía.

Me he pasado media vida viendo a gente hacer eso. Un mal dato, y a mover todas las piezas.

> **Primero medir bien. Después, corregir.**

Con 250 lecturas, que a dos milésimas cada una es medio segundo de estarse quieta mirando, el fallo baja a tres décimas de grado. Con una mano blanda, que tiembla menos y aprieta menos. La precisión no está en los motores. Está en la cabeza. Casi todas las manos de robot modernas trabajan así.

¿Y no te suena esto de ir sumando lo que falta? Es la **I**, la libreta del rencoroso de C2.2. Con una diferencia de carácter: esta apunta con calma, solo cuando la mano está quieta, y **solo si no toca nada**. Al preparar el cuaderno, en una postura el pulgar rozaba el índice. La mano no llegaba, corregía, pedía más, seguía sin llegar, pedía más… y acabó a casi tres grados, empujando contra sí misma. Por eso las posturas de hoy son todas sin roces. Cuando algo te cierra el paso, insistir no es corregir.

---

## Parte 7 · Lo que ve la mano: un ojo que llega tarde

### 7.1 · Un ojo con grano

La cámara también duda. Con la mano **completamente quieta**, dos fotos seguidas. ¿Cuántos píxeles cambian, de los 172 800 que tiene la foto?

| Cambian más de… | Píxeles |
|---|---|
| 0 | 172 659 |
| 5 | 82 465 |
| 10 | 6 823 |
| 20 | **0** |

Ahí tienes por qué el umbral de P2.2 era 20 y no 0. Con 0, el ojo juraría que se está moviendo la mano, la mesa y la pared.

### 7.2 · El hombre del martillo

Y la cámara llega **tarde**. Más tarde que los sensores: hay que captar la imagen, mandarla y procesarla. Nadie le dice a la mano cuánto. ¿Cómo puede averiguarlo **ella sola**?

De pequeño veía a un hombre clavar estacas al otro lado del valle. El martillo bajaba en silencio. Y cuando ya lo tenía otra vez en alto, llegaba el golpe: *toc*. Dos testigos del mismo martillazo. El ojo, puntual. El oído, tarde.

Para saber cuánto tarda el sonido no hace falta preguntárselo a nadie. Apuntas cuándo **ves** los golpes, apuntas cuándo los **oyes**, y buscas qué adelanto hace que las dos listas encajen.

La mano también tiene dos testigos:

- Su **cuerpo**, que cuenta cuántos motores se están moviendo. Puntual.
- Su **ojo**, que cuenta cuántos píxeles cambian. Tarde.

Hace tres gestos, y cada 10 milésimas apunta los dos recuentos.

![Arriba, los dos diarios: el del ojo repite las montañas del cuerpo, pero más tarde. Abajo, el del ojo adelantado 60 milésimas: las montañas quedan una encima de otra](imagenes/P2.3_dos_testigos.png)

Arriba, los dos diarios tal como llegan. **La misma historia, contada dos veces.** Tres gestos, tres montañas. Abajo he corrido el del ojo hacia atrás 60 milésimas, y encajan. En esta grabación mía, el ojo tardaba 60. En la del cuaderno será otro número, y no te lo dirá hasta el final.

### 7.3 · ¿Qué quiere decir «encajan»?

El ordenador no ve montañas. Hay que darle una cuenta: **la diferencia media**. Pones un diario encima del otro, restas casilla a casilla, quitas los signos y haces la media. Cuanto más pequeña, mejor encajan.

Mira el ejemplo que trae la comprobación del cuaderno. Cuatro casillas. El cuerpo se movió en la segunda. El ojo lo vio en la tercera:

```text
   sin adelantar                     adelantando el ojo 1 casilla

   cuerpo   0  1  0  0               cuerpo   0  1  0  ·
   ojo      0  0  1  0               ojo      0  1  0          (le quito la primera)
   ─────────────────────             ─────────────────────
   resta    0  1  1  0               resta    0  0  0
   media    2 / 4 = 0,5              media    0
```

Adelantar el ojo es **quitarle el principio**. Pero entonces una tira queda más corta que la otra, y no se pueden restar. Así que al cuerpo se le quita **el final**, las mismas casillas. Son las dos tiras deslizadas de P1.1, con sus rebanadas `[turnos:]` y `[:len(cuerpo) - turnos]`. Esas dos líneas ya vienen escritas.

*(El «Tu turno 5» es la resta, el valor absoluto y la media. No te olvides del valor absoluto. Sin él, lo que sobra en un sitio tapa lo que falta en otro, y siempre te dirá que el ojo no tarda nada.)*

Falta probar todos los adelantos, de 0 a 14, y quedarse con el mejor. Es el podio de Py0.3, escrito en una línea:

```text
   min( range(15) , key = lambda turnos: diferencia(cuerpo, ojo, turnos) )
```

`min(lista, key=función)` no busca el elemento más pequeño: busca aquel **con el que la función da menos**. Es la diferencia entre preguntar «¿quién es el más bajo?» y «¿a quién le queda más cerca su casa?». Y `lambda turnos: …` es una función de usar y tirar: una receta de una línea, sin nombre, porque nadie va a volver a llamarla.

Nadie le ha dicho a la mano cuánto tarda su ojo. Lo ha descubierto **moviéndose y mirándose**. Puede hacerlo porque es la única cosa del mundo que se mueve justo cuando ella lo decide. En el 3.1 usará la misma idea para algo enorme: saber cuál de dos manos es **la suya**.

### 7.4 · ¿Y qué más da?

Un ojo con 90 milésimas de retraso ve la mano **donde estaba**. Un dedo que gira a 250 grados por segundo ha recorrido mientras tanto 250 × 0,09, unos **22 grados**. Si la mente une esa foto con el ángulo de *ahora*, aprende una mentira sobre su propio cuerpo.

Dos salidas. La sencilla: **esperar a estar quieta** antes de mirar. A quien no se mueve da igual verlo tarde. Es lo que haremos en el 2.5. La buena: saber cuánto tarda, y **predecir**. Es del 3.7.

---

## Parte 8 · Dónde se rompe

### 8.1 · El martillo que lleva el compás

Vuelve al otro lado del valle. Imagina que el hombre está a 340 metros. El sonido tarda en llegar un segundo justo. Y que da un golpe **cada segundo**, como un reloj.

¿Qué verías? El martillo cae, y *en ese mismo instante* oyes *toc*. Perfecto. Jurarías que el sonido no tarda nada. Pero ese *toc* es el del golpe **anterior**.

Se lo he hecho a la mano. En vez de tres gestos distintos, uno solo, abrir y cerrar, **a compás**:

![A la izquierda, tres gestos distintos: la diferencia tiene un solo fondo, en 60 milésimas. A la derecha, el mismo gesto repetido a compás: tres fondos iguales, en 70, 150 y 230](imagenes/P2.3_a_compas_no_vale.png)

A la izquierda, con gestos distintos, un valle limpio con un solo fondo: 60. A la derecha, con el gesto a compás, **tres fondos igual de hondos**. ¿70? ¿150? ¿230? Todos encajan, porque la historia se repite, y cualquier montaña se parece a cualquier otra.

La cuenta es la misma. La mano es la misma. Lo que falla es **lo que se le dio a mirar**. Para averiguar algo de uno mismo no basta con moverse mucho. Hay que moverse *distinto*. Es lo que hace un bebé en la cuna, que parece que patalea sin ton ni son.

### 8.2 · A quién avisa la resta, y a quién no

Con 12 milésimas de retraso tiemblan ocho motores. Dos de ellos, el nudillo y el medio del dedo corazón, tenían el freno neto **positivo**. La resta los daba por sanos. ¿Se equivoca?

He devuelto el freno solo a los que salían en negativo, y a esos dos no los he tocado. Dejaron de temblar todos. No temblaban ellos: **los zarandeaba el vecino**. Son motores acoplados, la trompa y la viola de P2.2. La resta te dice quién *empieza* el temblor. No quién acaba temblando.

### 8.3 · La letra pequeña del arreglo

En el taller del cuaderno, lo que llega tarde es el **ángulo**. El freno de MuJoCo es puntual. ¿Y si también el freno se enterase tarde de la velocidad? Lo he probado: con el freno devuelto y las mismas 10 milésimas, la mano tiembla unos **diez grados**. Mejor que los treinta de antes, pero no está curada. A las puntas, que no pesan nada, un freno que llega tarde las empuja en vez de pararlas.

Así que devolver freno funciona **si el freno vive en el motor**. Otra razón para que el control esté allí dentro.

---

## Parte 9 · Dónde está hoy el aprendizaje

Hoy la mano ha aprendido dos cosas de sí misma que nadie le había dicho y que no venían en ningún plano: **cuánto pedir de más** para llegar donde quiere, y **cuánto tarda su ojo**. Las dos salen de lo mismo: moverse, medir y comparar.

En una fábrica, a eso se le llama **calibrar**. Y no se hace una vez. Se repite cada cierto tiempo, porque los robots envejecen: los engranajes se gastan, los tornillos ceden, y un motor caliente rinde menos que uno frío. El robot de hoy no es el del mes pasado.

**¿Y un bebé?** Tú también llegas tarde. Y mucho. Desde que algo se mueve hasta que tu mano reacciona a lo que has visto, pasan entre una y dos décimas de segundo: diez veces más que en nuestros motores. Con ese retraso, un control como el de hoy temblaría sin remedio.

¿Y por qué no tiemblas? Porque tu cerebro **no espera a verlo**. Predice dónde va a estar la mano, y actúa sobre la predicción. El bebé tarda años en construirla, y mientras tanto sus movimientos salen a tirones: alarga el brazo, se pasa, corrige, se vuelve a pasar. Es la línea roja del principio. Nuestra mano, por ahora, no predice nada.

---

## Parte 10 · El hito

**Medir cuánto empeora la mano de P2.2 con motores de verdad, y volver a ajustarla.**

Los defectos se sortean. En la prueba del cuaderno salieron un tope de 0,86, un retraso de 12 milésimas y un ruido de 0,65 grados. Se pide:

1. **Demostrar el desastre.** Con el ajuste de P2.2, algún motor tiembla más de 5 grados. Salió 41,2.
2. **Curarlo.** Con tu freno neto y la mano el doble de blanda, en ocho posturas nuevas nadie tiembla más de 2 grados. Salió 0,9.
3. **Afinar.** Con tu media y tu corrección, el peor fallo baja de 1 grado. Pasó de 2,47 a 0,23.
4. **Conocer el ojo.** En tres grabaciones distintas, acertar cuánto tarda sin fallar más de una foto. Acertó las tres: 80, 80 y 100.

| Línea | Cómo leerla |
|---|---|
| `2 * int(azar.integers(5, 8))` | El retraso va de 2 en 2 milésimas, que es lo que dura un paso de MuJoCo: 10, 12 o 14 |
| `base + (base - neto)` | Lo que había menos lo que queda es **lo robado**. Lo robado se devuelve |
| `type(neto) != np.ndarray` | «Si esto no es una tabla, es que falta tu función». Avisa en vez de dar un error feo |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P2.2.

| Orden | Qué hace |
|---|---|
| `motores_reales(tope, retraso, ruido)` | Apunta los tres defectos, y escribe el tope en `actuator_forcerange` |
| `motores_perfectos()` | Los quita |
| `leer_sensores()` | El ángulo verdadero, más un número al azar casi siempre pequeño |
| `seguir(postura, segundos)` | En cada paso calcula lo que el control **cree**, y el muelle tira según eso |
| `examinar_de_verdad(posturas)` | Mira la última décima de segundo: cuánto se aleja de media, y cuánto oscila |
| `foto_con_ruido()` | La foto, más un número al azar en cada casilla |
| `grabar_dos_testigos(…)` | Cada 10 milésimas apunta los dos recuentos. Las fotos pasan por **tu** cola |

En `seguir` hay un truco precioso. A un motor de MuJoCo no se le puede dar un ángulo falso: siempre sabe dónde está. Pero sí se le puede dar una **orden** falsa. El motor tira según *orden − ángulo verdadero*. Si en vez de la orden le das

```text
   orden  +  ángulo verdadero  −  lo que cree
```

al restar él su ángulo verdadero, los dos se van, y queda *orden − lo que cree*. Justo el tirón de un control engañado. Se le engaña por la otra oreja.

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La cola devuelve siempre lo último | Es `pop(0)`. Sin el 0 saca el del final |
| El freno neto sale enorme y negativo | El retraso está en milésimas. En segundos: 0.010 |
| La media sale un solo número | Falta `axis=0` |
| Tras corregir, el fallo se dobla | Es `queria - salio`, y no al revés |
| El ojo tarda siempre 0 | Falta `np.abs` en `diferencia` |
| Todo tiembla en un experimento tuyo | Los defectos siguen puestos: `motores_perfectos()` |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Tope de fuerza, saturación | El motor da su máximo, aunque le pidas más. El grifo abierto del todo |
| Retraso, latencia | Lo que tarda un dato en llegar |
| Cola, *buffer* | El primero que entra es el primero que sale. La panadería |
| Ruido | El baile de un sensor que mide siempre lo mismo |
| Freno neto | Lo que te queda de freno después de lo que se come el retraso |
| Calibrar | Medir los defectos de un aparato para poder corregirlos |

El freno neto lo necesitarás en cuanto toques un robot que vibre: retraso o rigidez de más. La media contra el ruido, en el 2.5 y el 4.2. Corregir la orden, en el 3.9, cuando un dedo cambie en secreto. Los dos testigos, en el 3.1. Y simular **con** defectos, en el 6.3 y el 13.5, para que lo aprendido sirva fuera de la pantalla.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y ver el problema | Recuadro y Parte 1 |
| 3. La fuerza se acaba | Parte 2 |
| 4. Todo llega tarde | Partes 3, 4 y 5 |
| 5. El sensor duda | Parte 6 |
| 6. Mi ojo llega tarde, ¿cuánto? | Partes 7 y 8 |
| 7. Dónde está el aprendizaje | Parte 9 |
| 8. Hito 2.3 | Parte 10 |
| 9 a 11. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Unas dos horas. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: un hombre solo, con un micrófono, en mitad de un estadio vacío, tartamudeando. No se le ha olvidado hablar. Es que se oye tarde.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C2.3 abrimos el motor en la mesa de la cocina: agua, imanes, la primera marcha de un coche, y por qué lo que más cansa es apretar sin moverse. También el primer defecto del curso que el cuerpo no puede notar y el ojo sí. Si de hoy se te ha quedado algo a medias, casi seguro que es la Parte 3.3. Vuelve a hacer sus tres cuentas con un lápiz, despacio. Todo lo demás cuelga de ahí.
