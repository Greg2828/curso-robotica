# Carta del cuaderno C6.7

## La feria de mulas

*Para leer antes de abrir `C6.7_dos_premios_a_la_vez.ipynb`. Va después de la carta de P6.7. Los dos son **opcionales**: nada de lo que viene los necesita.*

---

Querido nieto:

En septiembre, mi padre me llevaba a la feria de ganado. Buscaba una mula **fuerte y barata**.

Las había muy fuertes. Las había muy baratas. La fuerte y barata no existía. Mi padre lo sabía, y aun así se pasaba el día entero mirando dientes.

Pero tenía un método, y me lo enseñó. Daba una primera vuelta **tachando**. Esta cuesta más que aquella y tira menos: fuera. No la mires más. Esa, lo mismo. A media mañana había tachado nueve de cada diez, sin discutir con nadie.

Quedaban seis o siete. Y ahí se callaba. Porque ya no había una mejor. Había una más fuerte y más cara, y otra más floja y más barata. «Ahora —me decía— ya no se trata de mulas. Se trata de **qué necesito yo**».

Luego venía el regateo. Y a eso también hay que saber ponerle fin.

Casi todo lo que se le pide a un robot es una mula fuerte y barata. Rápido **y** suave. Exacto **y** sin gastar. Hoy verás cómo se piden dos cosas a la vez, y cómo engaña pedirlas mal.

La carta se lee en menos de una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P5.10:** la mano hace lo que dice el premio, no lo que tú querías.
>
> **De C3.2:** medir algo en desviaciones es decir cuánto es *para lo que suele variar*.
>
> **De C5.8:** para saber si algo ha mejorado hay que saber cuánto baila solo.

---

## Parte 1 · El muro

La nube, la red, la mano: todas aprenden con **una** nota. Un número. El más alto gana.

Y tú quieres dos cosas.

> **¿Cómo caben dos deseos en un número?**

---

## Parte 2 · La nota de dos cosas

### 2.1 · Una tarta en un carrito

Un carrito lleva una tarta a un metro de distancia. Queremos que llegue **pronto** y **sin tirones**. Solo hay un mando, el brío. Con mucho brío llega en nada, y la tarta acaba en el suelo.

Lo normal es **restar**. Los segundos que tarda, y un poco por cada tirón. Ese «un poco» es el **peso**, y lo eliges tú:

$$\text{nota} = -\text{tarda} - \text{peso} \cdot \text{tirón}$$

Tarda 2 segundos, con un tirón de 10, y el peso es 0,1: −2 − 0,1 · 10 = **−3**.

Es negativa porque las dos cosas son malas. Cuanto más cerca de cero, mejor.

*(El «Tu turno 1» es esa línea, y ese es el número del corrector.)*

### 2.2 · Cinco preguntas

| Peso del tirón | Brío que gana | Tarda | Tirón |
|---|---|---|---|
| 0 | 60 | 0,9 s | 60 |
| 0,01 | 51 | 0,9 s | 51 |
| 0,1 | 10 | 2,1 s | 10 |
| 1 | 2,2 | 4,5 s | 2,2 |
| 10 | 0,5 | 9,4 s | 0,5 |

Con peso 0 es un loco. Sesenta de tirón son seis veces la gravedad. Con peso 10, una tortuga.

¿Cuál está mal? **Ninguno.** Has preguntado cinco cosas distintas, y te ha contestado bien a las cinco. Si no te gusta la respuesta, mira la pregunta.

---

## Parte 3 · La frontera

### 3.1 · Tachar

¿Y cuál es el bueno? No hay **uno**. Pero sí hay muchos malos.

Un carrito le gana a otro **sin discusión** si no es peor en nada y es mejor en algo:

```text
(1 s, 5) contra (2 s, 6):   más rápido y más suave.  Le gana
(1 s, 5) contra (2 s, 4):   más rápido y más brusco. Se discute
(1 s, 5) contra (1 s, 5):   iguales.                 No le gana
```

*(El «Tu turno 2»: `np.all(a <= b) and np.any(a < b)`. «En **todo** menor o igual, y en **algo** menor». El segundo trozo está por los iguales. Sin él, dos gemelos se tacharían el uno al otro.)*

Al que tiene a otro que le gana se le tacha. Los que quedan forman la **frontera de Pareto**. Vilfredo Pareto, 1906. Estudiaba el reparto del dinero. Mi padre no lo había leído.

![Ciento sesenta y cinco carritos según lo que tardan y lo bruscos que son. Los verdes forman una línea abajo a la izquierda: la frontera. Los grises quedan por encima. Tres verdes están rodeados de naranja](imagenes/C6.7_la_frontera.png)

De 165, quedan **19**. Los otros 146 no hay que mirarlos más.

Y entre esos 19 ya no hay uno mejor. Si quieres llegar antes, te toca un tirón más fuerte. El ordenador ha terminado su trabajo, y empieza el tuyo. ¿Llevas una tarta, o ladrillos?

> **El peso no dice cuál es el mejor. Dice cuál prefieres tú.**

### 3.2 · Los que nadie elige

El cuaderno avisa al final de algo que me picó: «con el peso no se llega a todas partes». Lo probé. Cogí los 19 de la frontera y fui pasando **veinte mil** pesos distintos, de casi nada a cien.

A 16 los elige alguno. A los otros **tres**, ninguno. Son los que he rodeado de naranja.

Están en la frontera. Nadie les gana en todo. Y no hay peso en el mundo que los saque. Están en un **hueco**, un poco hacia dentro, y siempre hay un vecino que con ese peso queda una pizca mejor.

Quien solo mueve el peso no sabrá nunca que existían. Por eso, además de mover el peso, conviene **dibujar los puntos**.

> **Buen sitio para parar.** Dos deseos se juntan en una nota con un peso, y el peso es una opinión tuya. Se tachan los que otro gana en todo. Los que quedan son la frontera, y ahí decides tú.

---

## Parte 4 · Las unidades engañan

«Le he puesto el mismo peso a las dos cosas. Un 1». ¿El mismo?

Los segundos van de 1 a 9. Los tirones, de 0,5 a **60**. En la nota, el que tiene los números más grandes grita más. Con «peso 1 para cada cosa», el tiempo ponía **14 de cada 100** partes de la nota. Creías que pedías las dos por igual, y estabas pidiendo casi solo suavidad.

Es comprar la mula sumando pesetas y arrobas. Cuesta 9.000 y arrastra 40. Total, 9.040. La fuerza no pinta nada.

El arreglo lo conoces de C3.2: medir cada cosa en **desviaciones**. Se quita la media y se divide entre lo que suele variar:

```text
valores:          1 y 3
la media:         2
lo que varían:    1
en desviaciones:  (1 − 2)/1 = −1     y     (3 − 2)/1 = 1
```

*(El «Tu turno 3»: `(valores - valores.mean()) / valores.std()`.)*

Con eso, cada cosa pone la mitad, y con el mismo peso 1 gana otro carrito, mucho más vivo: 2,5 segundos en vez de 4,5.

---

## Parte 5 · Sumar o multiplicar

En P6.7 hay dos premios: estar **cerca** de la postura pedida, y **no perder** el cubo.

Si los **sumas**, hay trato. Pierde el cubo, pero como antes estaba cerca, algo rasca. Si los **multiplicas**, no lo hay. Un cero en una lo deja todo en cero.

| | Sumando | Multiplicando |
|---|---|---|
| Hace bien las dos (0,8 y 0,9) | 0,85 | 0,72 |
| Clava la postura y lo tira (1 y 0) | 0,50 | **0** |
| No lo tira y no hace nada (0 y 1) | **0,50** | **0** |
| Regular en las dos (0,5 y 0,5) | 0,50 | 0,25 |

Mira las tres filas de abajo. **Sumando, las tres sacan lo mismo.** La que no hace nada, igual que la que lo intenta con las dos. Es la trampa de P5.10: la mano aprende a quedarse quieta.

Una mula fortísima que cojea de las cuatro patas no vale la mitad. No vale nada. Eso es multiplicar.

*(El «Tu turno 4»: `[(cerca + sujeta) / 2, cerca * sujeta]`.)*

Pero el producto tiene su pega. Una novata saca cero siempre, y de cero no se aprende. Acuérdate del cuarto de puño de P6.1. Se suele empezar sumando y acabar multiplicando. O multiplicar por algo que nunca llegue a cero del todo.

---

## Parte 6 · ¿Hasta cuándo?

### 6.1 · El regateo

En la primera media hora de regateo mi padre bajaba mil pesetas. En la segunda, doscientas. En la tercera, veinte duros. Hay un momento en que se paga y se va uno a comer.

Un entrenamiento es igual. Mejora mucho al principio y casi nada al final. ¿Cuándo paras? Cuando lo que mejora ya no se distingue de lo que **baila sola** la nota.

Se compara la media de las 10 últimas con la de las 10 anteriores. Si la diferencia es menor que el baile, es una **meseta**.

*(El «Tu turno 5»: `notas[-10:].mean() - notas[-20:-10].mean() < baile`. `[-10:]` son las diez últimas, contando desde el final. `[-20:-10]`, las diez de antes.)*

![Una nota que sube deprisa hasta la vuelta 60 y luego se aplana, temblando. Una raya marca la vuelta 76](imagenes/C6.7_la_meseta.png)

En el ejemplo dice «para» en la vuelta **76**, con 84 puntos. En la 200 habría llegado a 91. Se deja siete por el camino.

¿Ha hecho mal? Depende de lo que cueste cada vuelta. Las 124 que faltaban eran casi el doble de trabajo para subir un poco. En P6.6, una vuelta son segundos. En una fábrica, a lo mejor, un día de máquina.

### 6.2 · ¿Es de fiar?

Lo repetí con mil entrenamientos inventados, iguales salvo por el temblor. Casi siempre dice «para» entre la vuelta **66 y la 92**. Nunca antes de la 50. No es un reloj, y tampoco un loco. Y si eres más prudente y esperas a que lo diga tres veces seguidas, para hacia la 87. Once vueltas más, por un punto.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Un premio con ocho sumandos | Nadie sabe qué está aprendiendo | Dos o tres, y dibuja cada uno por separado |
| Cambiar un peso y comparar las notas | La nota ya no mide lo mismo | Compara el tiempo y el tirón, no la nota |
| Dar por bueno «peso 1» | Manda el de números más grandes | En desviaciones |

---

## Parte 8 · Lo que está simplificado

**El carrito tiene un solo mando.** Con 112 números no se puede dibujar la frontera entera. Se entrena con tres o cuatro pesos distintos, y se elige.

**La cámara, hoy, no sale.** Pero también tiene su frontera: más fotos por segundo, o fotos más grandes. Las dos, no.

---

## Parte 9 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Con más peso, el carrito va más deprisa | El signo. Las **dos** cosas restan |
| En la frontera salen todos, o ninguno | En `le_gana`, ¿has puesto `all` y luego `any`? |
| La meseta sale en la vuelta 20 | Has comparado al revés: es lo último **menos** lo anterior |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Recompensa compuesta | Una nota hecha con varias |
| Frontera de Pareto | Lo que no se puede mejorar en una cosa sin empeorar en otra |
| Meseta | Cuando seguir entrenando ya no se nota |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Peras con manzanas | Partes 1 y 2 |
| 3. La frontera | Parte 3 |
| 4. Las unidades engañan | Parte 4 |
| 5. Sumar o multiplicar | Parte 5 |
| 6. ¿Hasta cuándo? | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 7 y 8 |
| 9. Palabras nuevas | Parte 10 |

Hora y media, y cinco «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: mi padre en la feria, a media mañana, callado delante de siete mulas.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** ¿Qué mula compró? La segunda más barata, y me la dejó llevar del ronzal hasta casa. En P6.8 se cierra la etapa, y es de las que más me gustan: taparle un sentido a la mano y **adivinar**, antes de mirar, qué le va a pasar. Si hoy algo se te resiste, será la frontera. Hazla con pisos de alquiler. Precio y metros. Tacha.
