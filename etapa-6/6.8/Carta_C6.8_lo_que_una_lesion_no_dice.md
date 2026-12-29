# Carta del cuaderno C6.8

## El tronzador

*Para leer antes de abrir `C6.8_lo_que_una_lesion_no_dice.ipynb`. Va después de la carta de P6.8, y cierra la etapa 6.*

---

Querido nieto:

Mi padre y mi tío Eusebio cortaban leña con un tronzador. Es una sierra larga, de dos metros, con un mango en cada punta. Uno tira, el otro tira. Ras, ras.

Un lunes mi tío no vino. Mi padre cortó, ese día, **cero** troncos. Un tronzador no se puede usar solo: se dobla.

El patrón echó la cuenta. «Con los dos, veinte troncos. Sin Eusebio, ninguno. Luego los veinte los corta Eusebio». Y quiso pagarle el jornal entero a él.

El martes el que faltó fue mi padre. Cero troncos. «Luego los veinte los corta usted», le dijo el patrón, muy confundido. Y ya llevaba prometidos **cuarenta** troncos de jornal, de veinte que había en el suelo.

Ayer, en P6.8, le tapaste un sentido a la mano para ver qué le pasaba. Muy bien hecho. Hoy toca lo que hizo mal el patrón. Las lesiones dicen mucho, y es facilísimo leerlas al revés.

La carta se lee en menos de una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P6.8:** un sentido se tapa poniéndolo en lo normal, que es 0. No en un valor raro.
>
> **De C4.6:** dos sentidos que dicen lo mismo se promedian, y se equivocan menos.
>
> **De C3.10:** que un dato esté dentro de una red no quiere decir que lo use.

---

## Parte 1 · El muro

Le quitas una pieza a la radio y empieza a pitar. ¿Esa pieza servía para que no pitara?

> **Si quito algo y pasa esto… ¿qué he aprendido?**

---

## Parte 2 · Dos testigos

### 2.1 · El daño

Lo primero es medirlo. El **daño** de una lesión es lo que falla de más: lo que falla cortada, menos lo que falla entera. Si entera falla 0,2 y cortada 0,7, el daño es 0,5.

*(El «Tu turno 1» es esa resta: `cortada - entera`.)*

### 2.2 · Nadie hace falta

Tres sentidos quieren adivinar una cosa. El primero y el segundo dicen **lo mismo**, cada uno con su poquito de error. El tercero no sabe nada. Y mientras la red aprendía, a veces uno de los dos testigos se quedaba mudo. Así que ha aprendido a apañarse con el otro.

Entera, falla 0,17. Vamos cortando:

| Sin… | Daño |
|---|---|
| El primero | 0,04 |
| El segundo | 0,03 |
| El tercero | 0,00 |
| **El primero ni el segundo** | **0,83** |

Lee las tres primeras filas solas, como habría hecho el patrón. Ninguno de los tres hace falta. Que se vayan a su casa.

Y ahora la cuarta.

Cada uno tapaba la falta del otro. En casa hay dos relojes. Si se para uno, llegas a tiempo a misa. Si se para el otro, también. No quiere decir que sobren los dos relojes.

> **«Sin esto sigue funcionando» no quiere decir «esto no sirve».**

En un robot se hace **a propósito**: dos sensores que miden lo mismo, para que si uno se estropea no pase nada. Se llama **redundancia**. Pero si después cortas de uno en uno para ver cuál importa, te dirán menos de lo que valen.

---

## Parte 3 · Un equipo

Ahora, el tronzador. El primero dice cuánto, y el segundo dice hacia qué **lado**. La respuesta es uno **por** el otro:

```text
cuánto 2, lado −1:    2 · (−1) = −2
cuánto 3, lado  1:    3 · 1    =  3
```

*(El «Tu turno 2»: `sentidos[:, 0] * sentidos[:, 1]`.)*

| Sin… | Daño |
|---|---|
| El primero | **0,97** |
| El segundo | **0,97** |
| El tercero | −0,01 |
| El primero ni el segundo | 0,97 |

Al revés que antes. Quitar a cualquiera la hunde del todo. Y quitar a los **dos** hace el mismo daño que quitar a uno.

Si de cada lesión sacas «este vale 97», los dos juntos valdrían el doble de lo que hay. Cuarenta troncos.

No es que cada uno lo sepa todo. Es que solos no saben nada.

Le pasa a tu mano de P6.4. Para saber el peso hacen falta los motores **y** la memoria. Quitas la memoria, y no sabe nada. Quitas los motores, y tampoco. ¿Dónde estaba el peso? En ninguno de los dos. En el **ras, ras**.

> **Buen sitio para parar.** Quitas uno y no pasa nada: a lo mejor hay otro que lo tapa. Quitas uno y se hunde: a lo mejor solo era la mitad de un equipo. Una lesión sola no distingue.

---

## Parte 4 · Repartir el mérito

### 4.1 · Llegar primero, llegar último

¿Cuánto le toca, entonces, a mi padre?

En 1953, un matemático, Lloyd Shapley, dio con una manera justa. Imagina que los trabajadores llegan al monte **de uno en uno**. Apunta cuánto sube lo que se gana al llegar cada uno. Repítelo con **todos los órdenes** de llegada posibles. Y haz la media.

Con dos solo hay dos órdenes. O llegas el primero, o llegas el último:

$$\text{mérito de A} = \frac{(\text{A solo} - \text{nadie}) + (\text{los dos} - \text{B solo})}{2}$$

Mi padre, con el tronzador. Solo no corta nada. Los dos juntos, veinte:

```text
llega el primero:   0 − 0   =  0
llega el último:   20 − 0   = 20
la media:                     10
```

Diez para él. Diez para mi tío. Suman veinte. **Los que hay.**

Y con dos leñadores que van con hacha, cada uno por su lado, y un solo árbol, que cualquiera de los dos tumba:

```text
llega el primero:   20 − 0  = 20
llega el último:    20 − 20 =  0      (ya lo ha tumbado el otro)
la media:                     10
```

También diez. También suman veinte.

*(El «Tu turno 3»: `((a_solo - nadie) + (los_dos - b_solo)) / 2`. El corrector lo prueba con el tronzador, con las hachas, y con dos que valen distinto.)*

### 4.2 · Las cuatro cuentas

| | Al cortar uno | Mérito |
|---|---|---|
| Testigos: el primero | 2 | **49** |
| Testigos: el segundo | 1 | **49** |
| Equipo: el primero | 100 | **50** |
| Equipo: el segundo | 100 | **50** |

![El daño al cortar uno y el mérito. En los testigos, al cortar salen 2 y 1, y el mérito es 49 y 49. En el tronzador, al cortar salen 100 y 100, y el mérito es 50 y 50](imagenes/C6.8_el_merito.png)

De cada 100 que hay para repartir. Cortando, a los testigos les tocaba una miseria, y a los del equipo, el doble de lo que hay. El mérito les da a los cuatro alrededor de cincuenta. Y en los dos casos **suma** lo que tiene que sumar.

A Shapley le dieron el Nobel de Economía en 2012. Hoy su reparto es una de las maneras más usadas de explicar qué ha mirado una red.

### 4.3 · El precio

Con 3 sentidos hay que probar 8 combinaciones: cada uno está o no está, y 2 · 2 · 2 son 8. Con 20, más de **un millón**. Por eso en la práctica se usa la cuesta, como en P6.8, o se prueban unos cuantos órdenes al azar.

---

## Parte 5 · Volver a aprender

### 5.1 · La mano escayolada

De mozo me rompí la muñeca derecha. Seis semanas con escayola. El primer día no sabía ni peinarme. A las dos semanas escribía con la izquierda, torcido, pero se entendía.

¿Había perdido algo al romperme? Muy poco. Casi todo el daño del primer día era **costumbre**. Seguía mandando las órdenes a una mano que no estaba.

Tapar un sentido a una red ya hecha dice en qué se apoya **hoy**. No dice si podría vivir sin él. Para eso hay que dejarla aprender otra vez.

### 5.2 · La confiada

Esta red se ha criado con los dos testigos siempre delante. Nunca le ha fallado ninguno. Se le tapa el primero:

| | Falla |
|---|---|
| Entera | 0,15 |
| Recién cortada | **0,54** |
| Tras 5 vueltas aprendiendo sin él | 0,29 |
| Tras 20 | 0,22 |
| Tras 100 | 0,21 |
| *Lo mejor que se puede con un solo testigo* | *0,20* |

*(El «Tu turno 4» es la llamada: `criar(testigos[:2000], cosa[:2000], vueltas, red=copia, tapada=0)`.)*

Recién cortada falla casi cuatro veces más. Con **cinco** vueltas ya ha recuperado más de la mitad. La red seguía repartiendo su confianza entre uno que habla y otro que ya no está.

> **Una lesión mide de qué depende hoy, no de qué sería capaz mañana.**

### 5.3 · Criarse con todo

Fíjate en las dos redes de hoy. A la del apartado 2, que se crió con testigos que fallaban a ratos, el corte casi no le hizo nada: 0,04. A la confiada, 0,39. Diez veces más.

¿Y qué pagó la primera? Miré lo que falla cada una con todo en su sitio. La confiada, 0,15. La otra, 0,17. Dos centésimas. Es el paraguas de mi madre, y sale baratísimo.

### 5.4 · Me quitaron la escayola

A las seis semanas me la quitaron. Y ahora viene lo que nadie me había avisado. La mano derecha estaba **bien**. Y no me servía. Se me caía el tenedor.

¿Le pasará a la red? Cogí la confiada, después de aprender sin el primer testigo. Y se lo **devolví**:

| Había aprendido sin él… | Con los dos otra vez, falla |
|---|---|
| *(antes de cortar)* | 0,15 |
| 5 vueltas | **0,58** |
| 100 vueltas | 0,30 |
| 400 vueltas | 0,26 |

![Lo que falla la red según las vueltas que lleva aprendiendo sin el primer testigo. Sin él baja deprisa de 0,54 a 0,2. Si se le devuelve, falla cada vez más hasta las cinco vueltas, y luego menos, pero nunca vuelve a ser la de antes](imagenes/C6.8_devolverle_el_testigo.png)

Falla **más** con los dos que con uno solo. El testigo ha vuelto, dice la verdad, y ella ya no sabe escucharlo.

Devolver un sentido no es deshacer la lesión. Hay que volver a aprender también eso. Si un día arreglas el sensor de un robot que llevaba un mes apañándose sin él, no te vayas a casa.

---

## Parte 6 · ¿Y la cámara?

El ojo y los motores de la mano, ¿son testigos, o son un tronzador?

Un poco de cada. Para el **roce**, son testigos: los dos lo notan, cada uno a su manera, y se tapan las faltas. Por eso las diez infancias de P6.8 se apoyaban en uno o en otro. Para el **peso**, casi todo lo pone uno. Y para los dos hace falta la memoria. Con esa, siempre es tronzador.

Un sentido no es redundante, ni imprescindible, a secas. Lo es **para algo**.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| «Lo quito y no pasa nada: sobra» | A lo mejor hay otro que dice lo mismo | Quítalos también a la vez |
| «Lo quito y se hunde: el dato está ahí» | A lo mejor solo era uno del equipo | Prueba a quitar a los demás |
| Tapar con un valor imposible | La red se vuelve loca por lo raro, no por lo que falta | Tapa con lo normal |
| Cortar una sola red y sacar conclusiones | Otra, con otra infancia, se apoya en otra cosa | Varias |

El tercero lo medí, porque parece exagerado. Al tercer sentido, **el que no sabe nada**, le puse un 20 en vez de un 0. La red pasó de fallar 0,14 a fallar **0,70**. Quien lo viera diría que es el más importante de los tres. Y no sabe nada. Solo gritaba.

---

## Parte 8 · Lo que está simplificado

**Dos o tres sentidos.** En una red grande hay miles de piezas, y equipos de cientos. Encontrarlos es un campo de investigación entero. Se llama interpretabilidad.

**Tapar con «lo normal».** Si dos sentidos van siempre juntos, poner uno en lo normal y dejar el otro como está crea una situación que no existe. Hay maneras más finas, como cambiarlo por el de otro cubo parecido.

---

## Parte 9 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Los daños salen negativos | Has restado al revés |
| El mérito del tronzador sale 100 y no 50 | Falta dividir entre 2, o un paréntesis |
| `reaprender` no mejora nada | ¿Le has pasado `red=copia`? Sin eso, cría una nueva desde cero |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Redundancia | Que dos cosas digan lo mismo |
| Valor de Shapley | El reparto justo: la media de lo que aporta cada uno en todos los órdenes de llegada |
| Plasticidad | Volver a aprender cuando falta una parte |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Dos testigos | Partes 1 y 2 |
| 3. Un equipo | Parte 3 |
| 4. Repartir el mérito | Parte 4 |
| 5. Volver a aprender | Parte 5 |
| 6 y 7. Errores típicos y lo simplificado | Partes 7 y 8 |
| 8. Palabras nuevas | Parte 10 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un tronzador apoyado en un tronco, un lunes, y mi padre al lado, con los brazos cruzados.

---

## Antes de pasar de etapa

Has terminado la **sexta**. Para un momento y mira de dónde vienes.

Al empezar, el cubo se caía. Ahora la mano lo encierra boca abajo, aunque sea de jabón. Lo sopesa con un meneo, y dice si va vacío. Le da una vuelta entera con los dedos, mirando. Lo deja donde le piden. Y tú sabes en qué se apoya, y sabes desconfiar de lo que sabes.

Le falta una cosa muy tonta. **No se mueve del sitio.** Todo esto lo ha hecho atornillada, con el cubo servido en la palma, como un señorito.

En la etapa 7 se levanta y va a por las cosas.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Descansa unos días antes de la carta de P7.1. Si de hoy algo se te resiste, será el reparto de Shapley. Hazlo en casa. Quién friega y quién seca. Cuántos platos limpios hay si falta uno, si falta el otro y si faltan los dos. Y luego discute con quien tengas al lado, que es para lo que sirve.
