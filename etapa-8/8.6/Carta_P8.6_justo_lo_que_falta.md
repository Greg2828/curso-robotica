# Carta del cuaderno P8.6

## El manillar torcido

*Para leer antes de abrir `P8.6_justo_lo_que_falta.ipynb`. Va después de la carta de C8.5.*

---

Querido nieto:

Ya te conté cómo aprendí a montar en bici, en la era. Lo que no te conté es lo que pasó después.

Un día me caí de verdad. A mí no me pasó nada. A la bici se le **torció el manillar**. Para ir derecho había que llevarlo un palmo girado a la izquierda.

Enderezarlo costaba dinero. Así que me monté.

El primer día acabé en la acequia. El segundo iba haciendo eses. Al cuarto iba recto, silbando. Ni me acordaba.

Fíjate en lo que **no** tuve que aprender. Pedalear. Mantener el equilibrio. Frenar. Todo eso ya lo sabía. Solo aprendí una cosa, y pequeña: «un palmo a la izquierda».

Mi hermano pequeño no sabía montar. Se empeñó en aprender con aquella bici. Tardó **todo el verano**. Tenía que aprenderlo todo de golpe, y encima torcido.

Misma bici, mismas caídas. Yo aprendía la **diferencia**. Él, la bici entera.

Hoy, tu brazo lleva puestas las reglas de ayer. Y le han torcido la bandeja.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P8.5:** una máquina de estados hace siempre lo mismo. Para lo bueno y para lo malo.
>
> **De P6.1:** la nube que se encoge prueba muchas cosas, se queda con las mejores, y vuelve a probar alrededor.
>
> **De C5.1:** si solo sabes que ha salido mal, no sabes qué tendrías que haber hecho. Hay que probar.
>
> **De C3.1:** la pendiente de una recta es lo que se mueve hacia un lado por cada paso hacia el otro.

---

## Parte 1 · El muro

El programa de ayer hace veinte de veinte. Hoy han traído una **bandeja vieja**, y está torcida. Las piezas llegan inclinadas. Las reglas no contaban con eso.

Hay tres salidas. Sentarte a escribir más reglas. Tirarlas, y poner una red que lo aprenda todo desde cero. O dejarlas como están, y que una red aprenda **solo lo que les falta**.

> **¿Se le puede enseñar a un programa que ya funciona sin estropear lo que hace bien?**

---

## Parte 2 · Lo que ve la mano: está torcida

### 2.1 · Corridos

La mano ve la cara de delante, como ayer. Si la pieza está inclinada, los puntos de arriba salen **corridos** respecto a los de abajo. ¿Cuánto? Es la pendiente de una recta. Por cada milímetro que subes, cuántos te vas de lado.

Alturas 0, 10 y 20. Lados 5, 15 y 25. Por cada milímetro que subes, uno de lado. Pendiente 1. Y una cuesta de uno por uno son **45 grados**.

*(El «Tu turno 1»: `np.degrees(np.arctan(np.polyfit(alturas, lados, 1)[0]))`. De dentro afuera: busca la recta, quédate con la pendiente, pásala a ángulo y luego a grados.)*

Solo ve una cara, y acierta la inclinación con **1 grado** de error.

### 2.2 · Y las reglas, ¿qué hacen?

Lo de siempre. Van derechas. Una pieza está bien cogida si ha subido, y si ha quedado derecha. Con más de 8 grados, al dejarla en la mesa se caería.

| Bandeja torcida | Las reglas aciertan |
|---|---|
| 0, 5 y 10 grados | 100 de cada 100 |
| 15 | 62 |
| **20** | **42** |

Hasta 10, ni se enteran. A 20 fallan más de la mitad.

Y fíjate en **cómo** fallan. Casi nunca se les cae. La suben, pero torcida. El programa no ha hecho nada mal. Ha hecho lo de siempre. Es el **mundo** el que ha cambiado.

---

## Parte 3 · Una red que empieza callada

### 3.1 · Veinte pesos

Las reglas dicen dónde poner la mano. La red va a decir una **corrección**, que se le suma. Cinco números:

- Cuánto más hacia delante, hacia la izquierda y hacia arriba, en milímetros.
- Cuánto **cabecear**, que es inclinar la mano hacia delante, y cuánto **ladearla**, en grados.

¿Y qué mira? Cuatro cosas. Un 1 fijo. Cuánto se inclina la pieza hacia delante. Cuánto hacia la izquierda. Y lo gorda que es.

Cuatro entradas y cinco salidas: **20 pesos**. No hay más red que esa. Una tabla de cinco filas y cuatro columnas.

Se multiplica la tabla por lo que mira, y todo por diez, para que un peso de 1 sea una corrección de 10 milímetros o de 10 grados. Pesos (1, 0) y (0, 0,5), y mira (1, 2): 1 · 1 + 0 · 2 = 1, y 0 · 1 + 0,5 · 2 = 1. Por diez: **(10, 10)**.

*(El «Tu turno 2»: `10 * (pesos @ rasgos)`.)*

Y un **tope**. Diga lo que diga, no puede mandar la mano a más de 3 centímetros ni de 30 grados de donde dicen las reglas. Si un día se vuelve loca, el daño es pequeño. En una fábrica, esa línea es la que te deja dormir.

### 3.2 · A cero

¿Con qué pesos empieza? Todas las redes de este curso empezaban con números al azar. Aquí sería un disparate.

*(El «Tu turno 3»: `np.zeros((5, 4))`. Todo ceros.)*

Con la bandeja **plana**, donde las reglas ya iban bien:

| La red empieza con… | Aciertos, de 100 |
|---|---|
| **Ceros** | **100** |
| Números al azar, tres veces | 100, 68 y 90 |

Con ceros no corrige nada. Trabaja igual que ayer, ni mejor ni peor. Con números al azar es una lotería. Imagínate enchufar eso en una línea que ya funcionaba.

> **La red residual empieza en cero. Desde el primer minuto trabaja, por lo menos, como ayer.**

---

## Parte 4 · Practicar

### 4.1 · La nota

Nadie sabe cuál es la corrección buena. Solo se ve si la pieza ha subido, y lo derecha que ha quedado. Así que hay que **probar**. Y ponerle nota a cada intento.

Si ha subido más de 90 milímetros, 1, menos lo que le toque por inclinada. Con 30 grados, nada. Subió 120 y quedó recta: 1. Subió y quedó a 15 grados: 0,5. No subió: 0.

*(El «Tu turno 4»: `np.where(sube > 90, 1 - np.minimum(inclinada, 30) / 30, 0)`.)*

### 4.2 · Imitarse a sí misma

Y ahora, lo más bonito del cuaderno.

Con cada pieza prueba **24** correcciones distintas. Lo que diga la red, más un poco de azar. Mira cuáles son las **5** que mejor han salido. Y la red aprende a decir **eso** la próxima vez.

La vuelta siguiente ya sale de un sitio mejor. Y otra vez.

Nadie le ha enseñado la corrección buena. Ha probado, ha visto cuáles de **sus propias** pruebas salían mejor, y se ha **imitado a sí misma**. En la etapa 10 imitará a una persona. Con la misma cuenta.

Diez piezas por vuelta, 24 intentos por pieza, 4 vueltas: 960 intentos. En la Raspberry, dos minutos.

Me paré a examinarla por el camino, con 40 piezas y la bandeja torcida entre 10 y 20 grados. Esto es en mi ordenador:

| Ha practicado | Nota media | Coge bien, de 100 |
|---|---|---|
| Nada: las reglas solas | | 55 |
| Una vuelta | 0,54 | 85 |
| **Dos** | 0,74 | **98** |
| Cuatro | 0,87 | 92 |

Con **una** vuelta, 240 intentos, ya ha pegado casi todo el salto. Con dos, está. (Que de 98 baje a 92 no es que empeore. Son 40 piezas, y la suerte baila.) Eduqué a otras dos, y se quedaron en 95 y 92.

El cuaderno cuenta que también lo probaron con la nube de P6.1, buscando los veinte pesos de golpe. Una vez llegó a 100. Otra se quedó en 83. Imitarse pieza a pieza es más de fiar, porque aprovecha lo que ha visto en **cada una**.

![La misma pieza, en la misma bandeja torcida. En la primera foto, solo las reglas: la sube inclinada. En la segunda, con la red: la mano se ha ladeado, y la pieza sube derecha](imagenes/P8.6_la_misma_pieza.png)

Solo las reglas: queda inclinada 21 grados. Con la red, **4**.

---

## Parte 5 · Mi hermano pequeño

Si la red aprende tan bien, ¿para qué queremos las reglas? Fuera.

La mano va siempre al centro de la zona, y la red tiene que corregirlo **todo**. Se le dan dos datos más, para que sepa dónde está la pieza. Y practica lo mismo. Los mismos 960 intentos.

![La nota media en cada vuelta de práctica. Con reglas empieza alta y sube. Sin reglas empieza por el suelo, sube a trompicones, y en doce vueltas no llega a donde la otra estaba en la tercera](imagenes/P8.6_la_bici_entera.png)

| Vuelta | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Nota, sin reglas | 0,24 | 0,30 | 0,52 | 0,62 |

En el examen, **60 de cada 100**. Justo lo que cogían las reglas sin haber practicado nada.

Mira en qué gasta la primera vuelta. En averiguar que hay que **ir a donde está la pieza**. Eso las reglas ya lo sabían. Mi hermano, aprendiendo a pedalear.

¿Y con más intentos? Le di el triple:

| | Coge bien, de 100 |
|---|---|
| Las reglas, sin practicar | 55 |
| Sin reglas, 4 vueltas | 55 |
| Sin reglas, **12** vueltas | **65** |
| Reglas más red, **1** vuelta | **85** |

Casi tres mil intentos para llegar a 65. Y su nota no sube derecha: 0,49, 0,57, 0,56, 0,75, 0,59. Aprende algo, se le va, lo vuelve a coger. Con más intentos, y con una red más grande, llegaría. Pero mira la última fila. Con el empujón de las reglas, 240 intentos valen más que 2.880.

En un robot de verdad, cada intento cuesta unos segundos y alguna pieza rota. Mil son una mañana. Cien mil, un mes.

> **Buen sitio para parar.** La red solo dice la diferencia. Empieza callada. Prueba, y se imita a sí misma en lo que le ha salido bien.

---

## Parte 6 · La mente del robot

### 6.1 · Leerla en voz alta

Veinte números. Caben en una tabla. Cada fila, una cosa que puede corregir. Cada columna, una cosa que mira.

![Una tabla de cinco filas y cuatro columnas, con los veinte pesos en colores. Hay dos casillas fuertes: cabecear cuando se inclina hacia delante, y ladear, en negativo, cuando se inclina a la izquierda](imagenes/P8.6_veinte_numeros.png)

Busca los dos números más fuertes que dependan de la inclinación. Y léelos:

- Si la pieza se inclina hacia **delante**, **cabecea** hacia delante.
- Si se inclina hacia la **izquierda**, **ládeate** a la izquierda. (Sale negativo porque el ladeo se cuenta hacia el otro lado.)

O sea: **«pon la mano como está la pieza»**.

Es lo que harías tú. Nadie se lo ha dicho. Y ahí está, escrito en veinte números.

Los de la primera columna son otra cosa. Son correcciones que hace **siempre**, esté como esté la bandeja. Pequeños defectos de nuestras reglas, que ha arreglado de paso, sin que nadie se lo pidiera.

### 6.2 · Taparle un ojo

¿De verdad usa la inclinación? Tápasela. Los mismos pesos, con las columnas 1 y 2 a cero.

*(El «Tu turno 5»: `pesos * np.array([1, 0, 0, 1])`. Cada número tapa o deja su columna.)*

Se queda **como si no hubiera practicado**. Es la prueba de que la usa.

### 6.3 · Lo que probé yo

Una vez que le has leído la mente, ¿para qué quieres la red? Cogí la frase, «pon la mano como está la pieza», y la escribí yo a mano. Un 1 en una casilla y un −1 en la otra. Los otros dieciocho, a cero:

| | Un examen | Otro examen |
|---|---|---|
| Las reglas | 55 | 68 |
| Reglas y **mis dos números** | **88** | **95** |
| Reglas y la red, con sus veinte | 92 | 100 |

Casi lo mismo. Dos números, escritos en medio minuto.

¿Entonces la red no servía para nada? Al revés. Yo no habría escrito esos dos números sin haberla leído a **ella**. Me dijo **dónde** mirar. Se llevó cuatro puntos más, que son sus pequeños arreglos. Y me regaló una regla nueva para el cartón, de las que se pueden leer y firmar.

(Y lo comprobé al revés. A la suya le borré esas dos casillas, y dejé las otras dieciocho. De 92 cae a 65. Ahí estaba casi todo.)

¿Y si la bandeja viene **más** torcida que en la práctica? Practicó entre 10 y 20 grados. Esto es con 160 piezas por casilla:

| Torcida | Reglas | Con la red | Con mis dos números |
|---|---|---|---|
| 15 grados | 57 | 100 | 99 |
| 20 | 22 | **96** | 94 |
| **25** | 1 | **24** | 20 |
| 30 | 0 | **0** | 0 |

(A 20 grados, en la Parte 2, las reglas cogían 42. Eran 24 piezas. Con 160 me salen 22. Ya sabes lo que pasa cuando se mira poco.)

Donde ha practicado, muy bien. Cinco grados más allá, se hunde. Y no es culpa suya, porque mis dos números, que no han practicado nada, se hunden **igual**. A 25 grados no basta con poner la mano como está la pieza. Hace falta otra manera de cogerla. Y eso no lo tapa una corrección. Lo tiene que cambiar el programa.

> **Una corrección arregla lo que estaba casi bien.**

### 6.4 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Lo que hay que añadir a las reglas, según lo torcida que venga |
| ¿Qué cree que pasará? | Nada. Corrige, y a ver |
| ¿De qué duda? | No lo dice. Para eso tiene el tope |
| ¿Qué mira? | Cuánto se inclina la pieza. Una vez, antes de ir |
| ¿Dónde lo tiene guardado? | En veinte números que empezaron a cero |

---

## Parte 7 · Dónde está hoy el aprendizaje

En `PESOS`. Todo lo demás sigue siendo el programa de ayer.

Fíjate en el reparto. Lo que sabemos hacer, y es siempre igual, lo ponen las **reglas**. Ir, cerrar, subir. Lo que es difícil de escribir lo pone la **experiencia**. Ninguna de las dos lo habría hecho sola.

**¿Y una persona?** Nadie te enseña a conducir desde cero cada vez que cambias de coche. Traes las reglas puestas. Y en diez minutos tu pie aprende la diferencia: este embrague va más duro.

**Dónde falla la comparación.** Tú notas la diferencia y la corriges **en marcha**. Nuestra red practica 960 veces antes de salir. Y luego ya no aprende más. Si mañana enderezan la bandeja, no pasa nada: sin inclinación no corrige. Pero si la tuercen de otra manera, tendrá que volver a la era.

---

## Parte 8 · El hito

**Superar a las reglas donde fallan, sin estropearlas donde aciertan.** Sesenta piezas con la bandeja muy torcida. Llegar a 90 de cada 100, y sacarles 15 o más. Y luego, veinte con la bandeja **plana**: no bajar de 95.

| | Reglas | Con la red |
|---|---|---|
| Muy torcida | 62 | **100** |
| Plana | — | **100** |

Quédate con la segunda mitad del examen. Casi todo el mundo se olvida de ella. Enseñas algo nuevo, lo pruebas, funciona… y nadie vuelve a mirar **lo de antes**.

| Línea | Cómo leerla |
|---|---|
| `[caso for caso in casos for vez in range(24)]` | Cada pieza, repetida 24 veces seguidas |
| `practicar = practicar_sin_reglas` | Cambia por un rato lo que significa `practicar`. Luego se deja como estaba |
| `dice[:, None] + …` | A lo que dice la red para cada pieza le suma 24 azares distintos |

**Una trampa que el cuaderno dice.** Al practicar, cada intento empieza con el brazo ya cerca de la pieza, y acaba al subirla. Lo que decide si sale bien pasa en ese rato, y así caben muchos más intentos.

---

## Parte 9 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `poner_en_bandeja(cual, x, y, torcida, hacia)` | La bandeja, inclinada, y la pieza encima |
| `camino_de_coger(cree, correccion)` | Las reglas de ayer, más la corrección. Cuatro posturas |
| `practicar(casos, creencias, correcciones)` | Muchos intentos a la vez. Dice cuánto ha subido cada pieza y lo inclinada que ha quedado |

| Qué ves | Qué pasa |
|---|---|
| El primer día sale peor que las reglas | Los pesos no empiezan a cero |
| La nota no sube | En `nota`, la inclinación tiene que **restar** |
| Aprende, pero el hito se queda corto | Más vueltas, desde donde está: `PESOS, notas = aprender(2, PESOS, alcance=5.0)` |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Residuo | Lo que queda por arreglar después de lo que ya haces |
| Política residual | Una red que se suma a un programa, y solo aprende la corrección |
| Rasgos | Los números que se le dan a una red para que decida |

Empezar sin estropear lo que hay vuelve en 10.7 y en 15.4, al mejorar un robot que ya trabaja. El tope, en la etapa 14, donde un error se paga.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Lo que ve la mano: está torcida | Partes 1 y 2 |
| 3. Una red que empieza callada | Parte 3 |
| 4. Practicar | Parte 4 |
| 5. ¿Y sin reglas? | Parte 5 |
| 6. La mente del robot | Parte 6 |
| 7. Dónde está el aprendizaje | Parte 7 |
| 8. Hito 8.6 | Parte 8 |
| 9 a 11. Por dentro, problemas y palabras | Partes 9 y 10 |

Dos horas, y cinco «Tu turno». Hay dos celdas de un par de minutos: es cuando practica. El cuaderno propone partirlo al final del apartado 4.

La imagen para llevarte: un chaval silbando por la era, muy derecho, con el manillar mirando a otro sitio.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Al cabo de un año mi padre me lo enderezó, de sorpresa. ¿A que no sabes dónde acabé? En la carta de C8.6 hay un librito gris con notas al margen. Si hoy algo se te resiste, ponte los zapatos cambiados de pie y anda hasta la cocina. No hace falta que aprendas a andar.
