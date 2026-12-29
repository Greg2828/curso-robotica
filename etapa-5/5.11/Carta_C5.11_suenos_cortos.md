# Carta del cuaderno C5.11

## Al baño, a oscuras

*Para leer antes de abrir `C5.11_suenos_cortos.ipynb`. Va después de la carta de P5.11, y cierra la etapa 5.*

---

Querido nieto:

A mi edad, uno se levanta por las noches. Y si enciendo la luz, tu abuela se despierta. Así que voy a oscuras.

Me sé el pasillo de memoria. Cuarenta años andándolo. Sé que hay once pasos hasta la puerta del baño. Podría hacer un plano. Y durante mucho tiempo iba así, muy digno, con los brazos pegados al cuerpo, contando: uno, dos, tres… Y al noveno, el **dedo pequeño** contra la cómoda.

No me había equivocado en el plano. Me había torcido un poquito en el segundo paso. Y el tercero salió desde donde yo **creía** que estaba.

Ahora voy de otra manera. Doy dos pasos, y toco la pared. Dos pasos, y toco la pared. No es que sepa más del pasillo. Es que no me fío más de dos pasos seguidos.

En la carta de P5.11 la mano aprendió a imaginar. Pero imaginaba **un** paso, y volvía a la realidad. Parecía poca cosa. Si sabe imaginar uno, ¿por qué no imagina veinticinco, prueba mil planes en la cabeza, y hace el mejor? Hoy vas a ver por qué. Hay dos motivos. El primero es la cómoda. El segundo es más raro, y vale para muchas cosas que no son robots.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P5.11:** un modelo del mundo es una red que contesta «¿qué pasará si hago esto?». La duda es lo que se desvían entre sí varios modelos.
>
> **De C5.10:** infinitos sumandos, cada uno el anterior por 0,81, suman el primero entre 1 − 0,81.
>
> **De C5.7:** el melón que mejor suena siempre promete de más.

---

## Parte 1 · El muro

Tres adivinas. En un paso, fallan un milímetro y medio, más o menos. Está muy bien. ¿Y en veinticinco? Uno diría: pues veinticinco veces más, o ni eso, que unas veces se pasarán y otras se quedarán cortas.

> **Si sé dar un paso con los ojos cerrados, ¿por qué no sé cruzar la casa?**

---

## Parte 2 · Errores que crían

### 2.1 · El contagio

En cada paso a ciegas pasan **dos** cosas:

- El error que ya traías se multiplica por un número. Lo llamaremos **contagio**.
- Y se le añade el fallo nuevo de ese paso.

> error nuevo = contagio · error + fallo

Con un contagio de 2, un error de 1,5 y un fallo de 0,5: 2 × 1,5 + 0,5 = **3,5**.

*(El «Tu turno 1» es esa línea. Los nombres van en otro orden que en la fórmula. Fíjate.)*

### 2.2 · Tres mundos

Ponemos el **mismo** fallo en los tres: medio milímetro por paso. Solo cambia el contagio:

![Tres curvas de error según los pasos con los ojos cerrados. Con contagio 0,8 se queda en 2,5. Con 1 sube en línea recta hasta 12,5. Con 1,2 se dispara y se sale de la gráfica](imagenes/C5.11_errores_que_crian.png)

| Contagio | Tras 5 pasos | Tras 25 |
|---|---|---|
| 0,8 | 1,7 mm | 2,5 |
| 1 | 2,5 | 12,5 |
| 1,2 | 3,7 | **236** |

Con 0,8, los errores viejos se van **olvidando**. Nunca pasan de 2,5, que es la suma infinita de C5.10: 0,5 / (1 − 0,8). Con 1, se van sumando. Con 1,2 el error se multiplica solo. Veintitrés centímetros, a base de medios milímetros.

A los cinco pasos, los tres mundos casi no se distinguen. Esa es la trampa.

### 2.3 · No es culpa de la red

¿De qué depende el contagio? No de la red. Del **mundo**.

Una canica dentro de un cuenco. Muévela un poco. Vuelve al fondo. El error se borra solo. Contagio menor que 1. Mi pasillo tendría que ser así, y lo es, si toco la pared.

Un lápiz de pie, sobre la punta. Un pelo de diferencia, y cae para el otro lado. Contagio muchísimo mayor que 1.

¿Y el cubo? Dice el cuaderno que es de los malos. Si crees que el dedo está medio milímetro más a la derecha de lo que está, crees que lo empujas por una esquina, y no por la otra. Y gira al revés.

Eso se puede medir **sin red ninguna**, así que lo medí. Doscientas mesas dobles. En una, el cubo en su sitio. En la otra, corrido medio milímetro, nada más. Las mismas órdenes en las dos, al azar. A los 25 pasos, ¿cuánto se separan?

De media, **5 milímetros**. Diez veces más que al principio. Pero esa media engaña, y es bonito ver cómo. En más de la mitad de las mesas siguen separadas **medio milímetro**, clavado. No ha pasado nada. Y en 18 de cada 100 se han separado más de cinco milímetros, y algunas, varios centímetros.

O sea, que el cubo no es un lápiz sobre la punta. Es un pasillo larguísimo, tranquilo, con una cómoda.

---

## Parte 3 · Soñar con el cubo

### 3.1 · De un tirón

Las tres adivinas practican 128 intentos de verdad. Luego les damos el **principio** de un intento nuevo, y las 25 órdenes. Y que se lo imaginen entero. Paso sobre paso, sin mirar.

*(El «Tu turno 2» es la línea que encadena: dónde está ahora el cubo imaginado. Donde estaba **en la imaginación**, más lo que dice la adivina que se mueve. Si estaba en 10 y dice −2,5, en 7,5.)*

![Error en milímetros según los pasos imaginados. La roja, de un tirón, sube hasta 29 y va pegada a la de puntos, que es decir que el cubo no se mueve. La azul, mirando cada 5 pasos, hace dientes de sierra. La verde, mirando en cada paso, no pasa de 4](imagenes/C5.11_abrir_los_ojos.png)

Mira la roja, y mira la de puntos. Van **juntas**. La de puntos es no soñar nada: decir «el cubo no se va a mover», y cruzarse de brazos. Soñar el intento entero acierta **lo mismo**.

Y es la misma red que, mirando en cada paso, falla milímetro y medio.

La azul es mi pasillo. Cada cinco pasos abre los ojos, y el error cae casi a cero. Y vuelve a crecer. Dientes de sierra.

### 3.2 · ¿Cada cuánto hay que tocar la pared?

El cuaderno prueba cada 1, cada 5 y nunca. Rellené los huecos:

| Abre los ojos cada… | Error medio, en mm |
|---|---|
| 1 paso | 1,8 |
| 2 | 2,5 |
| 3 | 3,2 |
| 5 | 4,3 |
| 10 | 7,6 |
| nunca | 18,9 |
| (no soñar: decir que no se mueve) | 18,9 |

No hay un escalón. Hay una cuesta. Cada paso de más con los ojos cerrados cuesta algo menos de un milímetro. Tú decides cuánto estás dispuesto a pagar.

> **Imaginar un paso desde mil sitios reales es mucho más fiable que imaginar mil pasos desde un sitio.**

Eso es justo lo que hacía P5.11. Cada ensayo salía de un recuerdo **de verdad**. La idea es de Richard Sutton, de 1990, y se llama **Dyna**.

### 3.3 · Un respiro

> **Buen sitio para parar.** Cada paso imaginado se apoya en el anterior, y los errores crían. Cuánto crían no depende de la red, sino del mundo. El remedio no es imaginar mejor. Es tocar la pared más a menudo.
>
> Queda el segundo motivo. El raro.

---

## Parte 4 · El plan que mejor pinta

### 4.1 · Mil planes iguales

Imaginas mil planes, y eliges el mejor. ¿Qué puede salir mal, si cada nota se equivoca solo un poco, y unas veces de más y otras de menos?

Ponte en el peor caso. Los mil planes valen, en realidad, **lo mismo**: cero.

*(El «Tu turno 3» es elegir el puesto de la mejor nota. `np.argmax`, por enésima vez.)*

| Planes que miras | Lo que promete el elegido | Lo que da |
|---|---|---|
| 1 | 0 | 0 |
| 10 | 1,5 | 0 |
| 100 | 2,5 | 0 |
| 1.000 | **3,2** | **0** |

Es el melón de C5.7. Cuantos más miras, más promete. Y lo mismo da.

No has encontrado el mejor plan. Has encontrado **el error más grande a tu favor**. El modelo no miente a propósito. Eres tú, que al elegir el máximo vas a buscar justo donde se equivoca.

### 4.2 · El olivar de los tres hermanos

Se llama la **maldición del ganador**. La descubrieron unos ingenieros de petróleo, en 1971. Pero yo la vi antes, en la subasta de un olivar.

Pujaron tres. Los tres sabían de olivos. Uno calculó que aquello valía cuarenta mil pesetas. Otro, cincuenta y cinco. Otro, setenta. ¿Quién se lo llevó? El de setenta. ¿Y cuánto valía? Pues lo más probable es que valiera algo parecido a lo del **medio**.

Se lo llevó el que más se había equivocado hacia arriba. Ganar era una mala noticia. Y salió de la plaza abrazando a todo el mundo.

Ahora míralo por ahí. La oferta más barata de una obra: la del que se ha olvidado de algo. La receta que ganó entre cien, probadas con una sola semilla. Por eso en P5.8 la elegías con unas semillas, y la examinabas con otras.

---

## Parte 5 · Desconfiar

### 5.1 · La nota prudente

¿Hay remedio? Sí, y ya tienes la pieza: la **duda**.

Unos planes van por terreno conocido, y su nota es fiable. Otros van por donde nunca has pisado. Si dos prometen lo mismo, mejor el conocido. Pues a cada nota se le **resta** algo, por lo que se duda de ella:

> nota prudente = lo imaginado − miedo · duda

Un plan que promete 5, con una duda de 1,5 y un miedo de 2: 5 − 2 × 1,5 = **2**.

*(El «Tu turno 4» es esa resta.)*

### 5.2 · Cuánto miedo

El cuaderno pone doscientos planes. Esta vez, unos son mejores que otros de verdad. La mitad, por terreno conocido. La otra mitad, no:

| Miedo | 0 | 1 | 2 | 3 | 6 |
|---|---|---|---|---|---|
| Lo que da el plan elegido | 0,8 | 0,8 | 1,9 | **2,4** | 2,4 |

Sin miedo, elige casi siempre un desconocido. Son los que más se pasan al prometer. Y luego dan 0,8. Con un miedo de 3 se queda en su barrio, y saca el triple.

¿Entonces, cuanto más miedo, mejor? El cuaderno avisa de que no, y no lo enseña. Lo miré. ¿Y si de los doscientos planes solo **dos** fueran conocidos?

| Miedo | 0 | 1 | 2 | 3 | 6 |
|---|---|---|---|---|---|
| Con cien conocidos | 0,8 | 0,8 | 1,9 | 2,4 | 2,4 |
| Con **dos** conocidos | 0,9 | 0,9 | 0,9 | 0,9 | **0,5** |

En la segunda fila, el muy miedoso es el que **peor** sale. No se mueve de sus dos caminos, y sus dos caminos son del montón.

El miedo es bueno cuando ya conoces mucho mundo. Cuando no, te deja en casa.

### 5.3 · La misma cuenta, con un más

El `me_fio` de P5.11 es la versión más sencilla de esto. Miedo infinito a partir de un milímetro de duda, y ninguno por debajo.

¿Y la **curiosidad**? Mira qué cosa. En P5.9, la mano iba adonde más se dudaba. Es la misma cuenta, **con un más**. Sirve para aprender. Con un menos, sirve para no meter la pata.

Un buen robot hace lo primero en el taller, y lo segundo delante de un cliente. Y un buen nieto, también.

---

## Parte 6 · Lo que pasó al intentarlo

El que escribió el cuaderno probó primero lo que parecía más listo. Ninguna red que decida. Solo las adivinas. En cada paso, imaginar cientos de planes, y hacer el mejor.

Con 1.200 intentos de verdad para aprender, el cubo llegaba a su meta de 35 a 60 veces de cada 100. Y de ahí no pasaba. Imaginar más pasos por delante no lo mejoraba. Y hacer **el mejor plan** salía peor que hacer la **media** de los mejores. La maldición, en directo.

Lo que funcionó fue lo modesto. Sueños de un paso, mezclados a medias con recuerdos de verdad.

Hay robots que llegan más lejos soñando. En 2022, un perro robot aprendió a andar **en una hora** de práctica real, desde cero, soñando el resto. Y en el mismo trabajo, dos brazos aprendieron a coger piezas **mirando con una cámara**. Sus modelos son mucho mayores que estos, y no imaginan milímetros. Imaginan lo que notarán sus sensores, resumido en una lista de números que la propia red se inventa. Es la misma idea que la tuya, con un ojo dentro.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Examinar el modelo a un paso, y usarlo a veinte | Parecía buenísimo | Examínalo a los pasos a los que lo vas a usar |
| Creerse la nota imaginada del plan elegido | Promete mucho más de lo que da | Solo cuenta la nota de verdad |
| Practicar solo con sueños | Aprende un mundo que no existe | Mezclados siempre con recuerdos reales |
| Un modelo entrenado con otra mano, u otro cubo | Falla sin avisar | Las adivinas estudian siempre lo último |

---

## Parte 8 · Lo que está simplificado

**El contagio no es un número fijo.** Cambia de un sitio a otro. Con el dedo lejos del cubo, no pasa nada. En una esquina, es enorme. Lo has visto con las mesas dobles.

**La duda también se equivoca.** Tres adivinas pueden estar de acuerdo, y equivocadas las tres. Sobre todo si han visto lo mismo.

**En la Parte 5** hay dos dudas posibles, y las sabemos exactas. En la vida, la duda es otra cosa que hay que adivinar.

---

## Parte 9 · Por dentro: el código

De consulta. Los bloques A a G son los de siempre. La mesa y las muchas manos son las de P5.4.

| Orden | Qué hace |
|---|---|
| `sonar(adivinas, estado, acciones, mira_cada)` | Encadena pasos imaginados, y abre los ojos cada tantos |
| `tabla.reshape(4, DECISIONES, 32, 6)` | Reordena los recuerdos: tandas, pasos, manos y números |
| `.transpose(0, 1).flatten(1, 2)` | Pone los pasos delante, y junta tandas y manos en una sola lista de intentos |
| `AZAR.choice([0.2, 3.0], 200)` | Doscientas veces, una de las dos, a suertes |

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El ejemplo del contagio da 2 o 2,75, y no 3,5 | Has multiplicado lo que no era: el contagio va con el error, y el fallo se suma al final |
| La línea roja sale igual que la verde | `sonar` está abriendo los ojos en cada paso. Mira `mira_cada` |
| Con más miedo sale peor desde el principio | El miedo está sumando, y no restando. Eso es curiosidad |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Error acumulado | El de un camino imaginado, que crece porque cada paso sale del anterior |
| Horizonte | Cuántos pasos por delante se imagina |
| Maldición del ganador | Lo elegido por tener la mejor nota suele ser peor de lo que decía su nota |
| Dyna | Aprender a la vez de recuerdos reales y de pasos imaginados |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Errores que crían | Partes 1 y 2 |
| 3. Soñar con el cubo | Parte 3 |
| 4. El plan que mejor pinta | Parte 4 |
| 5. Desconfiar | Parte 5 |
| 6. Lo que pasó al intentarlo con la mano | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 7 y 8 |
| 9 y 10. Por dentro y palabras | Partes 9 y 11 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un viejo en pijama, a oscuras, en medio de un pasillo, con la punta de los dedos en la pared.

---

## Antes de pasar de etapa

Has terminado la quinta. Párate un momento, y mira de dónde vienes.

En P5.1, la mano daba golpes a un timbre, al azar, como yo a la radio de mi madre. Ahora empuja mirando. Sabe cuánto vale un sitio desde el que aún no se ve la meta. Tiene a un viejo en un banco que le dice si ha estado bien **para como estaba eso**. No tira ni un recuerdo. Siente curiosidad, y sabe aburrirse. Hace trampas, y tú sabes por qué. Y practica con los ojos cerrados, tocando la pared.

Y ninguno de sus gestos lo has escrito tú.

Hasta ahora había un cristal que sujetaba el cubo. En la etapa 6 lo quitamos. Lo tendrá en la palma, con los cuatro dedos. Y si se descuida, se le caerá.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Descansa unos días antes de la carta de P6.1. Es otra cosa, y conviene llegar con ganas. Si de hoy se te resiste algo, será el olivar: por qué ganar es una mala noticia. Hazlo con un bote de garbanzos. Que cada uno de la familia diga cuántos hay. Quédate con el que diga **más**, y luego cuéntalos.
