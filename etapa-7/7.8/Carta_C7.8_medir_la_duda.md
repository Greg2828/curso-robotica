# Carta del cuaderno C7.8

## El perro que ladraba de más

*Para leer antes de abrir `C7.8_medir_la_duda.ipynb`. Va después de la carta de P7.8, y cierra la etapa.*

---

Querido nieto:

Mi abuelo guardaba las ovejas en el monte, y tenía un perro buenísimo. Si venía el lobo, ladraba. Noventa y cinco veces de cada cien. No se le escapaba casi ninguno.

Una noche ladró. Yo me levanté de un salto. «¡El lobo!» Mi abuelo no se movió.

—Es una liebre —dijo, con los ojos cerrados.

—¡Pero si el perro no falla nunca!

—El perro no. Pero **¿cuántas noches viene el lobo?**

Me tuvo un rato pensando. El lobo venía una noche de cada cien. Las otras noventa y nueve no había lobo. Y alguna que otra, por una liebre, por el viento, por nada, el perro también ladraba.

Entonces, a lo lejos, ladró **otro** perro. El de los Pardal, en la otra ladera.

Mi abuelo abrió los ojos. Y cogió el garrote.

Hoy vas a hacer con lápiz lo que él hizo con los ojos cerrados. Por qué un perro que acierta casi siempre se equivoca casi siempre. Y por qué dos perros son otra cosa.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P7.8:** para cambiar de opinión, lo que creías por lo que se parece, y divides entre la suma. Y la duda se mide en preguntas de sí o no.
>
> **Un falso positivo** es decir que sí cuando era que no. La liebre.
>
> **De C4.6:** el logaritmo en base 2 es cuántas veces hay que doblar, o partir por la mitad.

---

## Parte 1 · El muro

Una cámara busca piezas rotas. De cada 100 rotas, pilla **95**. De cada 100 sanas, solo se equivoca con **5**. En esa fábrica se rompe una de cada cien.

Suena la alarma.

> **¿Está rota la pieza? Di un número antes de seguir.**

Casi todo el mundo dice «al 95 por ciento». Lo dicen hasta los médicos, con los análisis. Hay estudios.

---

## Parte 2 · Contar noches

### 2.1 · Mil piezas

No hagas cuentas. **Cuenta piezas.** Que pasen mil:

- **10** están rotas. Suena en casi todas: 9 o 10.
- **990** están sanas. Suena en 5 de cada 100: unas **50**.

![Mil cuadritos, uno por pieza. Diez rojos: rotas en las que suena. Unos cincuenta naranjas: sanas en las que también suena. El resto, grises](imagenes/C7.8_mil_piezas.png)

Los rojos y los naranjas son **todas** las veces que suena. Unas sesenta. ¿Cuántas son rojas?

$$\text{está rota} = \frac{\text{rotas que suenan}}{\text{rotas que suenan} + \text{sanas que suenan}}$$

9,5 entre 9,5 más 49,5. Es **0,16**.

Dieciséis de cada cien. Suena la alarma, y **84 veces de cada 100 es mentira**. Y la cámara es buena.

*(El «Tu turno 1»: `rotas_que_suenan / (rotas_que_suenan + sanas_que_suenan)`.)*

No es que la cámara falle mucho con las sanas. Es que sanas hay **muchísimas**. Un error pequeño, repetido 990 veces, hace un ruido tremendo.

### 2.2 · La misma cámara, en otro sitio

| Se rompen, de cada 1.000 | Cuando suena, está rota |
|---|---|
| 500 | 95 de cada 100 |
| 100 | 68 |
| **10** | **16** |
| 1 | 2 |

Es la **misma** cámara. No le has tocado un tornillo. En una fábrica con la mitad de piezas malas, es una joya. En una con una de cada mil, cuando suena ni te levantas de la silla.

Lo que ya era probable **antes** de que sonara se llama probabilidad previa. Mi abuelo lo llamaba «¿cuántas noches viene el lobo?».

El día que alguien te venda un sistema de inspección que «acierta el 95 por ciento», pregúntale eso. **¿Y cuántas se rompen aquí?** Verás la cara que pone.

(Lo que sí vale de algo, y mucho, es que **no** suene. Si calla, está rota media de cada mil. El silencio de un buen perro es de fiar.)

---

## Parte 3 · El perro de los Pardal

### 3.1 · Apostar

Suena la alarma, y no paras la fábrica. Mandas la pieza a una **segunda** cámara. ¿Cuánto cambia?

Hay una manera cómoda de llevar la cuenta, y es la de los que apuestan. En vez de «1 de cada 100», di «**1 contra 99**».

¿Y qué hace una pista? Multiplica. Nuestra cámara suena 95 veces con las rotas y 5 con las sanas: 95 / 5 = **19 veces** más.

$$\text{apuesta nueva} = \text{apuesta} \times \text{veces}$$

Una alarma: 1 · 19 = 19 contra 99. Dos: 19 · 19 = 361 contra 99. Y ya está. Eso es todo Bayes, sin dividir hasta el final.

Para volver a «de cada cien», divides lo tuyo entre el total: 361 / (361 + 99) = 0,78.

*(El «Tu turno 2»: `apuesta * veces**pistas`.)*

| Alarmas que suenan | Está rota |
|---|---|
| 0 | 1 de cada 100 |
| 1 | 16 |
| **2** | **78** |
| 3 | 98,6 |

Con uno, duermes. Con dos, coges el garrote.

Para conseguir ese 78 con **un solo** aparato, tendría que sonar 361 veces más con las rotas que con las sanas. Eso no lo fabrica nadie. Dos regulares valen más que uno buenísimo.

### 3.2 · ¿Y si ladra porque ha oído al nuestro?

Aquí mi abuelo hacía una cosa rara. Antes de coger el garrote, contaba cuánto había tardado el otro perro. Si ladraba **enseguida**, no se movía.

—Ese no ha visto al lobo. Ese ha oído al **nuestro**.

La cuenta de antes vale si cada pista va **por su cuenta**. Si las dos cámaras son iguales y están en el mismo sitio, el mismo reflejo engaña a las dos. La segunda no te dice nada. Es leer la misma noticia en dos periódicos que se la han copiado.

Quise saber cuánto daño hace. Hice pasar cuatro millones de piezas, con dos cámaras que a veces se copian:

| La segunda repite lo de la primera | Suenan las dos: está rota |
|---|---|
| Nunca | 78 de cada 100 |
| **1 vez de cada 5** | **43** |
| La mitad | 26 |
| Siempre | 16: como si no estuviera |

Mira la segunda fila. Que se copien solo **una de cada cinco** veces, y de 78 bajas a 43. Casi la mitad de lo que ganabas.

Y lo malo es que en la pantalla sigue poniendo «dos de dos». Muy segura, y equivocada.

Para que dos pistas sumen, tienen que mirar **distinto**. Una con luz y otra con tacto. Un perro en cada ladera.

> **Buen sitio para parar.** Una alarma se juzga por lo que ya era probable antes. Las pistas multiplican la apuesta. Pero solo si no se han copiado.

---

## Parte 4 · Partir por la mitad

En los viajes largos, tu madre y yo jugábamos a adivinar a alguien del pueblo. Solo valían preguntas de sí o no.

Al principio ella tiraba a lo loco. «¿Es Ramón?» No. «¿Es don Anselmo?» No. Así se puede uno pasar el viaje. Luego aprendió. «¿Es mujer?» Y de golpe se quitaba **medio pueblo**.

Un número del 1 al 8. «¿Es mayor que 4?» «¿Mayor que 6?» «¿Es el 7?» Tres preguntas, y lo tienes. Siempre. Quedan 8, 4, 2, **1**.

¿Cuántas veces hay que partir por la mitad hasta quedarse en uno? Eso es el **logaritmo en base 2**. *(El «Tu turno 3»: `np.log2(cuantas)`.)*

| Encontrar… | Preguntas |
|---|---|
| Una pieza de P7.8, entre 8 | 3 |
| Una carta de la baraja, entre 40 | 5,3 |
| Una palabra del diccionario, entre 93.000 | 16,5 |
| Una persona de España | 25,5 |
| Una persona **del mundo** | **32,9** |

Treinta y tres preguntas bien hechas, y encuentras a **cualquiera** de los ocho mil millones. Las primeras veces no me lo creía. Dobla tú: 2, 4, 8, 16… treinta y tres veces.

El truco es lo de «bien hechas». «¿Es mujer?» parte por la mitad. «¿Se llama Ulises?», casi seguro que no. Y te quedas como estabas.

---

## Parte 5 · La joroba

### 5.1 · Cuando no es mitad y mitad

¿Y si las dos cosas no son igual de probables? Una pieza está rota con probabilidad $p$, y sana con $1 - p$:

$$\text{duda} = -p \log_2 p - (1-p) \log_2 (1-p)$$

Es una media. Cada posibilidad cuesta sus preguntas, y pesa lo probable que es. (Los menos están porque el logaritmo de un número menor que uno sale negativo.)

Con cara o cruz: la mitad cuesta 1, y la otra mitad, 1. En total, **1** pregunta. Lo que tenía que salir.

*(El «Tu turno 4»: `-p * np.log2(p) - (1 - p) * np.log2(1 - p)`.)*

![La duda según lo probable que sea que esté rota. Es una joroba: cero en las puntas y uno en el medio. Antes de sonar la alarma está abajo del todo, en 0,08. Después de sonar, en 0,64](imagenes/C7.8_la_joroba.png)

En las puntas no hay duda. Sabes que sí, o sabes que no. En el medio está toda.

### 5.2 · Una pista que hace dudar

Mira los dos puntos de la izquierda, que tienen miga.

Antes de que sonara la alarma casi no dudabas: 0,08. Seguro que está sana. **Suena**. Y dudas 0,64. ¡**Ocho veces más**!

¿Una pista que te hace dudar? ¿No servían para saber?

Es buena señal. Es que estabas demasiado tranquilo. Yo dormía a pierna suelta hasta que ladró el perro.

El cuaderno dice que **de media** las pistas quitan duda, aunque una suelta la ponga. Vamos a comprobarlo:

```text
antes:                                    0,081
suena  (6 de cada 100 veces):  duda       0,637
calla (94 de cada 100 veces):  duda       0,0065

de media:  0,059 · 0,637 + 0,941 · 0,0065  =  0,044
```

De 0,081 a 0,044. Casi la mitad. Cuando ladra, te deja peor. Pero las noches que calla, que son casi todas, te deja dormir mejor. Y sale a cuenta.

---

## Parte 6 · Lo que vale una pregunta

Antes de preguntar no sabes qué te van a contestar. Pero sí sabes cuánta duda te quedará **de media**. Lo que vale la pregunta es la diferencia:

$$\text{vale} = \text{duda antes} - \text{duda media después}$$

*(El «Tu turno 5»: `antes - np.sum(p * quedan)`. `p` es lo probable que es caer en cada grupo, y `quedan`, la duda que habría en cada uno.)*

Ocho piezas iguales: 3 preguntas de duda. Una palpada las separa en dos grupos de 4. En los dos te quedan 2 preguntas. 3 − 2 = **1**.

¿Y si las separa en 1 y 7? Con suerte, una vez de cada ocho, has acabado. Las otras siete te quedan 2,8. De media, 7/8 · 2,8 = 2,46. Vale **0,54**.

![Lo que vale una pregunta según cómo parte las ocho piezas. Partir en cuatro y cuatro vale una. Partir en una y siete, la mitad](imagenes/C7.8_como_parte.png)

Una entera es lo máximo que da un sí o un no. «¿Es Ramón?» vale poquísimo. Aunque un día, por chiripa, sea Ramón.

Y otra cosa. Las preguntas no cuestan todas lo mismo:

| Palpada | Vale | Tarda | Por segundo |
|---|---|---|---|
| Rozar con un dedo | 1,0 | 1,2 s | **0,83** |
| Levantar | 1,0 | 2,0 s | 0,50 |
| Cerrar la mano entera | **1,6** | 3,5 s | 0,46 |

Cerrar la mano entera es la que más dice. Y es la **peor** compra. En el mismo tiempo rozas casi tres veces.

En una fábrica no se cuentan preguntas. Se cuentan segundos.

> **Una medida vale lo que te hace cambiar de opinión.** Si ya sabes lo que va a salir, no la hagas.

---

## Parte 7 · ¿Y la cámara?

Mirar es la pregunta **más barata** que existe. Una foto tarda milésimas, y contesta a mil cosas de golpe. Por eso la mano mira primero.

Pero hay cosas que no contesta por muchas fotos que hagas. Cuánto pesa. Si está suelto por dentro. Si resbala.

Otra foto, cuando lo que dudas es el peso, vale **cero**. Ni la mejor cámara del mundo.

Saber eso es saber cuándo hay que dejar de mirar, y tocar.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Olvidar lo probable que era antes | Crees a la alarma, y casi siempre es mentira | Cuenta piezas: mil, y a repartir |
| Contar dos veces la misma pista | Muy segura, y equivocada | Que las pistas sean de verdad distintas |
| Poner una probabilidad a **cero** | Nada la podrá levantar nunca. Cero por lo que sea es cero | Deja siempre un poquito |
| Seguir midiendo cuando ya da igual | Tiempo tirado | Para cuando la decisión ya no vaya a cambiar |

El tercero es el más traicionero. Lo miré. Si dices «rota, imposible», con un cero redondo, pueden sonar cinco alarmas seguidas y sigues en cero. Si dices «una de cada diez mil», con cinco alarmas ya vas por **99,6** de cada 100.

La diferencia entre cero y casi cero es la diferencia entre un cabezota y uno que escucha.

---

## Parte 9 · Lo que está simplificado

**La mano solo mira un paso por delante.** Elige la mejor palpada de ahora, no la mejor **pareja** de palpadas. Casi siempre sale bien, y buscar el plan entero cuesta muchísimo más.

**Equivocarse cuesta siempre lo mismo.** En una fábrica, no. Dejar pasar un freno roto es mucho peor que tirar uno bueno. Entonces no basta con mirar la duda. Lo viste con los euros de P6.4, la bombona y la paella. Y mi abuelo, con un cordero recién nacido en el corral, se levantaba con **un** ladrido.

**Solo hay ocho cosas posibles.** Con infinitas, como un sitio en milímetros, la idea es la misma. Las sumas se hacen con campanas, como en C4.2.

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| En el «Tu turno 1» sale siempre lo mismo | Has dividido entre 1.000. Se divide entre las que **suenan** |
| La duda sale negativa | Falta el menos de delante |
| Sale `nan` | Le has pedido el logaritmo de cero. La joroba se dibuja de 0,001 a 0,999 |
| Lo que vale sale mayor que 1 | Falta multiplicar por `p` antes de sumar |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Probabilidad previa | Lo que creías antes de la pista. Cuántas noches viene el lobo |
| Apuesta, *odds* | Cuántas veces es más probable que sí que que no |
| Bit | La duda de una moneda. Una pregunta de sí o no |
| Ganancia de información | La duda que te quita una medida, de media |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La alarma que acierta y se equivoca | Partes 1 y 2 |
| 3. Juntar pistas | Parte 3 |
| 4. Partir por la mitad | Parte 4 |
| 5. La duda de una moneda | Parte 5 |
| 6. Lo que vale una pregunta | Parte 6 |
| 7. Y la cámara | Parte 7 |
| 8 y 9. Errores típicos y lo simplificado | Partes 8 y 9 |
| 10. Palabras nuevas | Parte 11 |

Dos horas, y cinco «Tu turno». El final del apartado 3 es el sitio para partirlo.

---

Y con este se acaba la **etapa 7**.

Mira lo que sabe hacer. Llega sin tropezar. Coge, y deja. Lleva un vaso de agua sin derramarlo, y decide ella la prisa. Se calibra el ojo mirándose los dedos. Encuentra una pieza en la mesa, y dice cómo está girada. Aprende de otra. Y cuando duda, **pregunta**.

Hace siete etapas era un montón de motores que no sabían que eran suyos.

En la 8 le ponemos un **brazo**.

La imagen para llevarte: una noche de monte, un perro que ladra, y mi abuelo con los ojos cerrados, contando noches.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Aquella noche sí era el lobo. Se fue sin ovejas. Al volver, mi abuelo le dio al perro un trozo de tocino. «Te equivocas mucho», le dijo. «Pero no te calles nunca». Si hoy algo se te resiste, será el 16 de cada 100. No busques la fórmula. Dibuja mil cuadritos. O cien, y un lobo.
