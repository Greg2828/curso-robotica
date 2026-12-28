# Carta del cuaderno C3.3

## El pitido del altavoz

*Para leer antes de abrir `C3.3_la_cuesta_por_dentro.ipynb`. Va después de la carta de P3.3.*

---

Querido nieto:

En todas las fiestas de pueblo hay un momento así. El alcalde coge el micrófono, se acerca demasiado al altavoz, y… *iiiiIIIIIIII*. Todo el mundo se tapa los oídos. Alguien corre a bajar una rueda, y el pitido se muere.

¿De dónde sale ese ruido, si nadie ha gritado? De un susurro. El micrófono lo recoge, el altavoz lo devuelve **un poco más fuerte**, el micrófono lo vuelve a recoger, y otra vez un poco más. En cada vuelta se multiplica por lo mismo. Si ese número es 1,1, en cincuenta vueltas tienes un grito cien veces mayor. Si es 0,9, en cincuenta vueltas no queda nada.

Es el mismo micrófono, el mismo altavoz y el mismo alcalde. Lo único que ha cambiado es si el número está **por encima o por debajo de uno**. Y se mueve con una ruedecita.

En P3.3, un paso de 0,054 llegaba al fondo del valle, y uno de 0,06 salía volando. Hoy vas a encontrar esa ruedecita. Vas a poder decir, *antes* de entrenar nada, si va a pitar.

Una hora de lectura. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P3.3:** la línea. *Mando nuevo = mando − paso × cuesta.* Y que las cuatro entradas hay que ponerlas en la misma escala.
>
> **De C1.1:** la derivada de «algo al cuadrado» es dos veces ese algo.
>
> **De C1.5:** el muelle con freno. Con pasos de tiempo largos, explotaba.
>
> **De C2.5:** una media con *n* datos baila como la raíz de *n*.

---

## Parte 1 · El muro

Los cuatro pasos de ayer, con el mismo valle:

| Paso | Qué hacía |
|---|---|
| 0,0005 | No llegaba nunca |
| 0,02 | En cinco pasos estaba abajo |
| 0,054 | Rebotaba, y llegaba |
| 0,06 | Rebotaba cada vez más alto, y explotaba |

Hay gente que lleva años entrenando redes, y elige el paso probando números hasta que suena la flauta. No es un delito. Pero tú puedes hacerlo mejor.

> **¿Dónde está exactamente la raya entre 0,054 y 0,06? ¿Y se puede saber sin probar?**

---

## Parte 2 · De dónde salen las cuestas

### 2.1 · Dos eslabones

Ayer te di dos fórmulas y te pedí que me creyeras. Toca pagar la deuda. Es corto.

Coge **un solo recuerdo**: una orden *x*, y la columna *y* que se vio. El castigo es el fallo al cuadrado:

$$\text{castigo} = (\underbrace{a x + b - y}_{\text{fallo}})^2$$

Quiero saber cuánto cambia el castigo si muevo *a* **una pizca**. Pero *a* no toca el castigo directamente. Toca el fallo, y el fallo toca el castigo. Es una cadena de dos eslabones, como los pedales y la rueda de una bici:

```text
   muevo a     ──►     cambia el fallo     ──►     cambia el castigo
   una pizca           x pizcas                    2 · fallo  por cada una
```

**El primero.** Como *a* multiplica a *x*, si *a* crece una pizca, el fallo crece *x* pizcas. Con una orden de 8 grados, tocar *a* se nota ocho veces. Con una orden de 0, no se nota nada.

**El segundo.** Es «algo al cuadrado», de C1.1. Si el fallo cambia una pizca, su cuadrado cambia dos veces el fallo.

¿Y las dos seguidas? Si por cada vuelta de pedal el piñón da 3, y por cada vuelta del piñón la rueda da 2, por cada vuelta de pedal la rueda da 6. Se **multiplican**:

$$\text{cuesta de } a = 2 \cdot \text{fallo} \cdot x \qquad\qquad \text{cuesta de } b = 2 \cdot \text{fallo}$$

La de *b* es igual, pero *b* no multiplica a nadie: su primer eslabón vale 1. Con muchos recuerdos se hace la media. Y ya está. Deuda pagada.

*(El «Tu turno 1» son esas dos cuentas para un solo recuerdo, separadas por una coma. Con x = 3, y = 10, a = 2 y b = 1: predice 7, falla por −3, y las culpas son −18 y −6.)*

### 2.2 · Un reparto de culpas

La celda coge cuatro recuerdos tuyos de verdad y pregunta a cada uno. Los mandos están en *a = −1* y *b = 250*:

| Orden | Vio | Predice | Culpa de *a* | Culpa de *b* |
|---|---|---|---|---|
| 0,7 | 252,3 | 249,3 | −3,9 | −5,9 |
| 7,6 | 245,3 | 242,4 | **−43,7** | −5,8 |
| 6,6 | 238,9 | 243,4 | **59,6** | 9,1 |
| 3,9 | 243,5 | 246,1 | 20,1 | 5,1 |

Compara las dos primeras filas. Han fallado **lo mismo**, tres columnas. A *b* le echan la misma culpa. Pero a *a*, la primera apenas le reprocha nada, −3,9, y la segunda, once veces más. Es lógico. Con una orden de 0,7, ¿qué culpa va a tener *a*, si casi no ha intervenido?

Y mira cómo se contradicen. El segundo recuerdo quiere que *a* suba. El tercero, que baje. Cada uno tira para que **él, y solo él**, quede contento. Entrenar es escucharlos a todos y hacer caso a la media. Como en una comunidad de vecinos, pero funcionando.

> **La culpa de un peso es el fallo por la entrada que le llegó.** Guárdate esta frase. En el 3.4, repetida hacia atrás, entrenará una red entera.

---

## Parte 3 · La ruedecita

### 3.1 · Cada paso multiplica

Con un solo mando, el valle es el cuenco de C3.2. Vamos a mirarlo desde el fondo. Llamemos ***d*** a **lo que te falta para llegar**. El castigo es *A · d²*, más algo fijo que nos da igual. La *A* dice lo **cerrada** que es la U.

La cuesta de *A · d²* es *2 · A · d*. Das un paso:

```text
   d nuevo   =   d  −  paso · 2 · A · d
             =   ( 1  −  2 · paso · A )  ·  d
```

He sacado *d* fuera, porque estaba en los dos sitios. Y ahora léelo despacio, que es una maravilla. **Lo que te falta después es lo que te faltaba antes, por un número.** Siempre el mismo número, estés donde estés. Es el altavoz.

A ese número lo llamamos **factor**:

| Factor | Qué pasa |
|---|---|
| Entre 0 y 1 | Te acercas sin pasarte. Con 0,5, cada paso recorre la mitad de lo que falta |
| Justo 0 | Llegas **de un solo paso** |
| Entre −1 y 0 | Te pasas de largo, pero cada vez menos. Rebotas y llegas |
| Menor que −1 | Te pasas, y cada vez **más**. Pita |

El signo menos es cambiar de lado: el rebote.

*(El «Tu turno 2» es lo que hay dentro de ese paréntesis, nada más.)*

Para tu recta, *A* es la media de los cuadrados de las órdenes, **17,56**. Con eso, y sin entrenar nada:

| Paso | Factor | Qué dice que va a pasar |
|---|---|---|
| 0,0005 | 0,98 | Cada paso recorre un 2 %. Eterno |
| 0,02 | 0,30 | En cada paso queda menos de un tercio |
| 0,054 | **−0,90** | Rebota, y se apaga poco a poco |
| 0,06 | **−1,11** | Rebota y crece. Explota |

Los cuatro casos de ayer, clavados. Tras diez pasos, el cuaderno compara lo que debería faltar con lo que falta de verdad, y coinciden hasta el tercer decimal.

### 3.2 · La raya

Explota cuando el factor baja de −1. Se despeja, y sale lo más limpio que te puedas imaginar:

$$\text{paso máximo} = \frac{1}{A}$$

Con tu 17,56: 1 / 17,56 = **0,0569**. Ahí está la raya. Justo entre 0,054 y 0,06.

**Cuanto más cerrada es la U, más corto tiene que ser el paso.** En una calle ancha puedes ir a zancadas. En un callejón, te das con la pared.

Y como te conozco, estarás pensando en el factor 0. ¿Hay un paso con el que se llega **de una vez**? Sí: la mitad del máximo, 0,0285. No me lo creía y lo he probado. Un solo paso desde *a = 0*, y cae en −1,65205. El fondo está en −1,65205.

### 3.3 · El muelle y el mando

*(El «Tu turno 3» escribe el paso máximo. Y la celda lo prueba por los dos lados, un 5 % por debajo y un 5 % por encima. Primero en el aprendizaje. Y luego, en el muelle con freno de C1.5.)*

![Dos gráficas idénticas. A la izquierda, lo que le falta al mando para llegar; a la derecha, lo que le falta al muelle. En las dos, un paso un 5 por ciento menor que el máximo se apaga, y uno un 5 por ciento mayor crece sin parar](imagenes/C3.3_la_misma_grafica.png)

**Es la misma gráfica.** No se parecen: son la misma. Una es una máquina aprendiendo dónde está su yema. La otra, una bola colgada de un muelle.

El castigo tira del mando hacia el fondo igual que el muelle tira de la bola. Y los dos se rompen por el mismo motivo: con un paso largo actúas con **información vieja**. Cuando tocaste el suelo, estabas en una ladera. Cuando pones el pie, ya estás en la otra. Es el dedo de P2.3, que se enteraba tarde. Es el estadio. Es el alcalde.

Llevas tres etapas tropezando con la misma piedra, cada vez con un disfraz distinto. Ya la conoces por su nombre.

> **Cada paso multiplica lo que falta por un factor. Si pasa de 1, en cualquiera de los dos sentidos, explota.**

---

## Parte 4 · El cañón, con números

### 4.1 · Un paso para dos direcciones

Con dos mandos hay **dos** curvaturas, una por cada dirección del valle. Y un solo paso para las dos. Ahí está el drama:

![Tres valles vistos desde arriba, con el camino de 30 pasos. En el cuenco redondo se llega. En el valle de 8 a 1 se llega zigzagueando. En el cañón de 40 a 1, a los 30 pasos aún falta un buen trecho](imagenes/C3.3_cuenco_valle_canon.png)

El paso no puede pasar del que aguanta la dirección **más cerrada**. Y con ese paso, la **más abierta** apenas avanza. En el cañón de la derecha, a los treinta pasos está todo hecho de arriba abajo, y falta un trecho larguísimo de izquierda a derecha.

¿Cuánto cuesta? Pon la mitad del paso máximo, para que la dirección cerrada llegue de golpe, con factor 0. La abierta se queda con este:

```text
   factor de la abierta   =   1  −  1 / razón
```

La *razón* es cuántas veces más cerrada es una que la otra. Con 10 a 1, el factor es 0,9: en cada paso avanza la décima parte. Hacen falta 44 para que quede menos del 1 %.

*(El «Tu turno 4» cuenta esos pasos con un `while`: se empieza con 1, y se multiplica por el factor hasta que quede menos de 0,01. En el hueco va el factor.)*

### 4.2 · Tus cuatro motores

¿Qué razón tenía el desastre de P3.3, con las cuatro entradas tal cual?

| Entradas | Razón | Pasos necesarios |
|---|---|---|
| Tal cual | **42 773** a 1 | **196 976** |
| En desviaciones | 1,1 a 1 | **2** |

Casi doscientos mil, contra **dos**. El mismo problema, los mismos datos, el mismo algoritmo. Solo has cambiado las unidades.

(La razón la calcula una herramienta del álgebra, los *autovalores*, que mide lo cerrado que es un valle en cada dirección. No hace falta que la entiendas todavía.)

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Una cadena de dos eslabones, un altavoz que multiplica, y un cañón que tarda doscientos mil pasos por no haber cambiado de unidades.

---

## Parte 6 · ¿Dos mil recuerdos o uno?

### 6.1 · Fiarse de una anécdota

Para dar un paso, ¿hace falta preguntar a los dos mil recuerdos? La cuesta es una **media**. Y a una media con menos datos le pasa lo de C2.5: baila más, con la raíz de cuántos son.

*(El «Tu turno 5» calcula la cuesta con unos pocos, elegidos al azar.)*

![La cuesta que sale preguntando a 1, a 16 y a 256 recuerdos, repetido dos mil veces. Con uno está muy desparramada, con 256 es una aguja](imagenes/C3.3_a_cuantos_pregunto.png)

La cuesta verdadera es 13,8, la raya discontinua. La raya roja es el cero: a su izquierda, el pie señala **para el lado malo**.

| Pregunta a… | De media sale | Baila | Señala el lado bueno |
|---|---|---|---|
| 1 | 14,4 | 15,6 | el **94 %** de las veces |
| 4 | 13,6 | 7,8 | casi siempre |
| 16 | 13,8 | 3,9 | siempre |
| 256 | 13,8 | 1,0 | siempre |

(Fíjate en lo que baila: 15,6, 7,8, 3,9. Cuatro veces más datos, la mitad. La raíz otra vez.)

Con **uno solo** baila una barbaridad. Pero de media es la misma. Y diecinueve de cada veinte veces, casi, señala hacia el lado bueno.

### 6.2 · Al mismo precio

Entonces, ¿un paso perfecto, o muchos pasos torpes por el mismo precio? He echado las cuentas con la fila de la yema. En todos los casos se lee cada recuerdo **una sola vez**, así que cuestan igual. Sin empezar, falla 101 píxeles. Lo mejor posible es 15,1:

| | Pasos | Tamaño | Falla |
|---|---|---|---|
| Todos juntos | **1** | 0,1 | **81,1** |
| En lotes de 300 | 5 | 0,1 | 35,7 |
| En lotes de 64 | 24 | 0,1 | **15,2** |
| De uno en uno | 1500 | 0,005 | 15,2 |

El paso perfecto se queda en la puerta de casa. Los torpes ya han llegado. Por eso las redes se entrenan con **lotes**, en inglés *batches*, de 32 o de 64: bastante baratos, y no demasiado temblorosos. Se llama descenso de gradiente **estocástico**, que es una manera elegante de decir «al azar».

Pero no te voy a engañar. Con un paso de 0,5, el de todos juntos llega **de una vez**: 15,2. Es el factor 0 de la Parte 3. En un cuenco redondo, y sabiendo el paso exacto, el perfecto empata. Lo que pasa es que una red no es un cuenco redondo, y ese número no lo sabe nadie.

### 6.3 · Posarse

Los torpes tienen un precio. **Nunca se quedan quietos en el fondo.** Bailan alrededor, porque cada anécdota los empuja un poco. He dejado a uno dando pasos de 0,03 durante diez pasadas, y se queda en 16,9. A otro le he ido **acortando** el paso, y se posa en 15,09. Lo mejor posible es 15,07.

Es lo que hace un gorrión: vuelo largo para llegar pronto, y aleteos cada vez más cortos para posarse en la rama.

---

## Parte 7 · Lo que ve la mano: veinte gestos

En P3.3 le movimos el ojo a la mano, y se recuperó «en unos veinte gestos». ¿Podíamos haberlo sabido? Claro que sí. Sus entradas están en desviaciones, así que su *A* es 1. Y daba pasos de 0,04:

```text
   factor  =  1 − 2 × 0,04 × 1   =   0,92

   cada gesto deja un 92 % de lo que faltaba

   tras 10 gestos queda el 43 %
   tras 20 gestos queda el 19 %
   tras 40 gestos queda el  4 %
```

Veinte gestos para curar cuatro quintas partes del golpe. Ahí estaba, en una multiplicación.

¿Y por qué no un paso enorme, y se adapta al instante? Con 0,2 lo haría en 4 gestos. Ya viste ayer lo que pasa: con un solo ejemplo por paso, el paso decide también **cuánto caso haces a cada anécdota**. Aprender deprisa es olvidar deprisa. Es un dilema que no tiene solución perfecta, y tú lo conoces de sobra, porque lo tienes en la familia. Está el que cambia de opinión con cada cosa que le cuentan, y está el que no ha cambiado de opinión desde 1974. Ninguno de los dos aprende.

> **El paso decide dos cosas a la vez: lo rápido que aprendes, y lo rápido que olvidas.**

---

## Parte 8 · Cuando hay más de un valle

### 8.1 · Atrapada

Las rectas tienen un solo valle. Las redes, no:

![Un paisaje con dos hondonadas, la de la izquierda más honda. Sin inercia, la bola naranja, que sale de la derecha, se queda en la hondonada menos profunda. Con inercia, pasa por encima de la loma y llega a la otra](imagenes/C3.3_dos_valles.png)

Bajar te lleva al valle que tengas **más cerca**, no al mejor. En la izquierda, la bola naranja se queda en la hondonada mala. Allí el suelo es llano. Tantea a un lado: sube. Al otro: sube. Para ella, eso *es* el fondo del mundo. Se llama **mínimo local**.

### 8.2 · Una bola que rueda

A la derecha le damos **inercia**. En vez de dar un paso y pararse, conserva parte de la velocidad que traía. Y sube la loma de enfrente con el impulso.

La reconoces, ¿verdad? Una masa, una cuesta y un freno. **Es la bola de P1.5.** Los métodos con los que hoy se entrenan casi todas las redes, el del 3.5 entre ellos, llevan esa bola dentro.

Y sirve también para el cañón:

![El cañón de 40 a 1. Sin inercia, 95 pasos en zigzag. Con inercia, 18 pasos en un recorrido más suelto](imagenes/C3.3_bola_en_el_canon.png)

**95 pasos, o 18.** Los empujones de un lado y del otro se anulan entre sí, y los que van a lo largo del cañón se van sumando. La bola coge carrerilla en la única dirección en la que todos están de acuerdo.

### 8.3 · Hasta donde llega el impulso

No es magia, y te lo enseño. La bola naranja salió de 3,1 y pasó la loma. La he soltado un poquito más abajo, desde 2,6. No traía bastante carrerilla. **Se queda en el valle malo.** La inercia ayuda a salir de los hoyos, si vienes de suficientemente arriba. No garantiza nada.

---

## Parte 9 · Los tropiezos de siempre

| El tropiezo | Qué se ve | Qué se hace |
|---|---|---|
| Paso demasiado largo | El error sube, o sale `nan` | Dividir entre 3, o entre 10 |
| Paso demasiado corto | La curva baja recta y despacio, sin aplanarse | Multiplicar por 3 |
| Entradas en escalas distintas | O explota, o no avanza, con cualquier paso | En desviaciones |
| Signo cambiado | El error sube siempre, aun con pasos diminutos | Comprobar la cuesta a tientas |
| Parar en cuanto la curva «parece plana» | Se deja la mitad sin aprender | Más pasos. En un cañón, plano no es el fondo |

---

## Parte 10 · Lo que está simplificado

- **Los cañones de verdad van torcidos.** Los de los dibujos iban alineados con los mandos. Si dos entradas están muy correlacionadas, el valle se tuerce, y ponerlo todo en desviaciones no lo arregla del todo.
- **El límite 1/A** es exacto en un cuenco. En una red, la curvatura cambia por el camino, y el paso que servía al principio puede explotar después. Por eso a veces una red va de maravilla durante una hora, y de pronto pita.
- **En los paisajes de las redes grandes**, con millones de mandos, los hoyos aislados son menos problema de lo que parece en un dibujo. Con tantas direcciones, casi siempre hay alguna por la que seguir bajando.

---

## Parte 11 · Por dentro: el código

De consulta. Los bloques anteriores son los de P3.3.

| Orden | Qué hace |
|---|---|
| `bajar(curvas, paso, pasos, salida)` | Descenso de gradiente en un valle inventado, del que sabemos las dos curvaturas |
| `mapa_del_valle(…)` | El paisaje, con el camino encima |
| `rodar(funcion, salida, paso, pasos, inercia)` | En cada paso guarda una parte de la velocidad y le suma el empujón de la cuesta |
| `muelle_a_pasos(…)` | El muelle de C1.5 cuando el freno manda más que la masa |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Curvatura | Lo cerrada que es una curva. Decide el paso máximo |
| Factor de convergencia | Por cuánto se multiplica en cada paso lo que falta. El altavoz |
| Lote, *batch* | Los pocos ejemplos con los que se calcula cada paso |
| Estocástico | Al azar |
| Mínimo local | Un valle que no es el más hondo |
| Inercia, *momentum* | Conservar parte de la velocidad al bajar |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro y Parte 1 |
| 2. De dónde salen las cuestas | Parte 2 |
| 3. El paso más largo que no explota | Parte 3 |
| 4. El cañón | Partes 4 y 5 |
| 5. ¿Dos mil recuerdos o uno? | Parte 6 |
| 6. Cuánto tarda en adaptarse | Parte 7 |
| 7. Cuando hay más de un valle | Parte 8 |
| 8 y 9. Errores típicos y simplificado | Partes 9 y 10 |
| 10 y 11. Por dentro y palabras | Partes 11 y 12 |

Una hora y tres cuartos. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: un alcalde con cara de susto, un altavoz pitando, y un técnico que, sin prisa, le quita un pelo a una rueda. De 1,1 a 0,9. Y se hace el silencio.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Sabes bajar cualquier cuesta. Ahora toca cambiar de montaña. En P3.4 vas a construir una **neurona** con tus manos: una recta, y una bisagra. Y con unas pocas, la mano aprenderá una curva que ninguna recta puede. Si algo de hoy no te ha quedado claro, coge una calculadora, escribe 1, y multiplícalo por −0,9 diez veces. Luego, por −1,1. Es toda la Parte 3.
