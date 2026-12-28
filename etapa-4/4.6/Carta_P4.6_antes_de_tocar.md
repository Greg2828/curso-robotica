# Carta del cuaderno P4.6

## El escalón que no estaba

*Para leer antes de abrir `P4.6_antes_de_tocar.ipynb`. Va después de la carta de C4.5. Es el último cuaderno de práctica de la etapa 4.*

---

Querido nieto:

Bajas una escalera a oscuras. Es la de tu casa, la has bajado mil veces. Un pie, otro pie, otro. Crees que queda un escalón. Y no queda.

¿Verdad que lo has notado solo de leerlo? Ese porrazo del pie contra el suelo, demasiado pronto. El estómago que se te sube. No te ha pasado nada. El suelo estaba donde ha estado siempre. Y te has llevado un susto de muerte.

Piensa en lo que significa. Para asustarte porque el suelo ha llegado **antes**, tenías que tener una idea muy exacta de cuándo iba a llegar. Una idea que no sabías que tenías. En cada escalón de tu vida, algo dentro de ti ha ido por delante de tu pie, diciendo: *ahora… ahora… ahora*. Y como siempre acertaba, nunca lo habías oído.

Eso es lo que le falta a nuestra mano. Ve, se conoce, nota, aprieta con tino. Pero todo le pasa **cuando le pasa**. Hoy va a empezar a ir por delante.

La carta se lee en hora y cuarto. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P3.8:** la red convolucional: pequeños detectores que se pasean por la foto.
>
> **De P3.10:** para mirar dentro de una red sin engañarse, hace falta un **control**: la misma red, recién nacida.
>
> **De P4.3:** el tacto es quien sabe si hay contacto. Al ojo se le escapa el fondo.
>
> **De P3.9 y P4.2:** la sorpresa es lo que llega, menos lo que esperabas.

---

## Parte 1 · El muro

Una pelota azul aparece flotando delante de los dedos. Cada vez, en un sitio distinto. La mano la mira **una vez**, con los dedos abiertos. Y luego se cierra a ciegas, en seis décimas de segundo.

![Cuatro imágenes. La mano abierta con una pelota azul delante. Los dedos a medio cerrar, con la pelota tocando la yema roja. Los dedos cerrados del todo. Y una foto pequeña y gris con las puntas de los dedos y la pelota](imagenes/P4.6_mirar_y_cerrar.png)

En la primera foto ya está todo. Mírala. ¿Qué dedo la va a tocar? El índice, casi seguro. ¿Pronto o tarde? Más o menos a medio camino.

Lo has dicho en un segundo, sin mover la mano. Y ella no puede. Ella tiene que cerrarse para enterarse.

> **¿Cómo se sabe lo que vas a sentir, antes de sentirlo?**

---

## Parte 2 · Mil preguntas por intento

### 2.1 · El juego

La mano juega sola. Pelota en un sitio al azar. Mira. Se cierra. Apunta qué yema la nota, y en qué momento. Otra vez. **Mil doscientas** veces.

El momento lo cuenta con un número que llamaremos **cierre**: 0 son los dedos abiertos, 1, cerrados del todo. Con la pelota de la foto, el índice la nota cuando el cierre va por **0,44**. Los otros dos, nunca.

(En uno de cada diez intentos no hay pelota. También hay que aprender cómo es que **no** haya nada. Si solo hubieras bajado escaleras, no sabrías lo que es un pasillo.)

### 2.2 · Un número que contesta a muchas cosas

Un intento parece poca cosa: *índice, 0,44*. Pero fíjate en cuánto sabes con eso:

| Si cierro hasta… | ¿La habré tocado con el índice? |
|---|---|
| 0,2 | No |
| 0,43 | No |
| 0,45 | Sí |
| 0,9 | Sí |

Y así las que quieras. De un solo intento salen mil preguntas con su respuesta. Es sacarle el jugo a la naranja.

*(El «Tu turno 1» es la regla de esa tabla: ¿ha llegado el cierre a donde estaba el toque? Una comparación. Cuando no la notó nunca, el cuaderno apunta un **9**, que es un cierre al que no se llega jamás. Así la misma comparación contesta «no» ella solita, sin ponerle un caso aparte.)*

De las 1.200 veces, alguna yema la tocó en unas 80 de cada 100. De media, un poco antes de la mitad del camino. Y otros **doscientos** intentos se guardan bajo llave, para el examen.

---

## Parte 3 · Un embudo

### 3.1 · Dos mitades

La red de hoy está partida en dos, con un paso muy estrecho en medio:

```text
  foto                                                      cierre de cada dedo
  3.072 puntos ──► [ OJOS ] ──►  ● ●  ──────► [ IMAGINAR ] ◄──┘
                              dos números          │
                            el mapa interior       ▼
                                          ¿tocará el índice? ¿el corazón? ¿el anular?
```

La primera mitad, **los ojos**, mira la foto. Tiene delante 3.072 puntos grises. Y al otro lado solo puede pasar **dos números**. Dos. Todo lo demás, a la basura.

La segunda, **imaginar**, no ve la foto. Jamás. Está al otro lado de una pared, y por un agujerito le pasan dos números. A ella le preguntan: *«si cierro hasta aquí, ¿qué notaré?»*. Y tiene que contestar con eso.

Es como describirle una escena por teléfono a alguien que solo te deja decir dos cifras. ¿Cuáles dirías? Nadie se lo ha dicho a la red. Lo decide ella, según lo que le vaya sirviendo para acertar.

### 3.2 · Los tamaños

*(En el «Tu turno 2» faltan dos piezas, y el enunciado las trae casi escritas. Lo importante es que veas por qué miden lo que miden.)*

- **El cuello.** Los ojos acaban en 32 neuronas. De ahí tienen que salir los números del mapa. O sea: de 32 a `numeros`.
- **La entrada de imaginar.** ¿Qué recibe? Los números del mapa, **y además** la pregunta. Y la pregunta son tres cierres, uno por dedo. O sea: `numeros + 3`. Si se te olvida el `+ 3`, Python dirá que `mat1 and mat2 shapes cannot be multiplied`: los enchufes no casan.

(Si te intriga ese `16 * 10 * 14`: son los 16 detectores, y a cada uno le quedan 10 filas y 14 columnas después de pasearse dos veces por la foto de dos en dos.)

La última pieza se llama `Sigmoid`. Coge cualquier número y lo aplasta entre 0 y 1, para que se pueda leer como una **probabilidad**: 0,9 es «casi seguro que sí». La abrimos en C4.6.

He contado lo que tiene dentro. Los ojos, unos **73.000** números. Imaginar, menos de **5.000**. Casi todo el trabajo se va en resumir. Imaginar, con un buen resumen delante, es fácil.

### 3.3 · Sin moverse

Se entrena. Y le enseñamos la pelota de la foto. La mano **no se mueve**. Mira, y contesta:

![Una curva roja, la del índice, que está en cero, sube deprisa alrededor de 0,44 y se queda en 100 %. Una raya vertical marca 0,44, donde la notó de verdad. Los otros dos dedos siguen en cero](imagenes/P4.6_si_cierro_hasta_aqui.png)

Le he preguntado por cien cierres distintos. Léela como la leería ella: *«Si cierro hasta 0,2, no notaré nada. Si llego a 0,6, seguro que sí, con el índice. ¿Y en 0,44? Ahí, ahí… cincuenta por ciento»*. Y la raya es donde la notó de verdad.

Miré si era casualidad, con las doscientas pelotas del examen. Se equivoca en el momento, normalmente, en **una centésima** de cierre. Son seis milésimas de segundo.

Ese es el «ahora» que decías tú en la escalera.

---

## Parte 4 · El examen

Doscientas pelotas nuevas, cinco preguntas por pelota: mil casos. Antes de moverse, tiene que avisar si va a notar algo.

¿Cuándo avisa? Hay tres probabilidades, una por dedo. Con que **una** sea alta, ya hay contacto. Así que se mira **la mayor**, y si pasa de 0,5, avisa.

| Índice | Corazón | Anular | La mayor | Avisa |
|---|---|---|---|---|
| 0,1 | 0,9 | 0,0 | 0,9 | Sí |
| 0,2 | 0,3 | 0,1 | 0,3 | No |

*(El «Tu turno 3» es eso, para todas las filas de golpe. `axis=1` es «dentro de cada fila».)*

A mí me ha salido que, cuando iba a tocar, avisa en 95 de cada 100. Y cuando no, se calla en 98. Y lo dice, de media, **un cuarto de segundo** antes de que ocurra.

Un cuarto de segundo parece una birria. Es un mundo. Da tiempo a frenar antes de tocar. A cambiar de dedo. O a no ir.

¿Hacían falta 1.200 intentos? He probado con menos:

| Intentos | Avisa cuando toca | Se calla cuando no |
|---|---|---|
| 50 | 73 de cada 100 | 95 |
| 100 | 88 | 98 |
| 300 | 95 | 98 |
| 1.200 | 95 | 98 |

Con cien ya va bien. Con trescientos, no mejora más. Mil preguntas por intento dan para mucho.

---

## Parte 5 · ¿Cuántos números hacen falta?

Hemos dicho dos, sin más. ¿Y con uno? ¿Y con ocho?

| Números en el cuello | Se equivoca en… yemas de cada 100 |
|---|---|
| 1 | 2,1 |
| **2** | **1,3** |
| 8 | 0,8 |

De uno a dos, mejora mucho. De dos a ocho, un poquito. El cuaderno, que es honrado, avisa de que cada entrenamiento tiene su suerte. Y lo repitió con tres redes de cada: con uno, entre 1,8 y 2,6 fallos; con dos, entre 1,2 y 1,4. Ni una sola vez ganó el uno.

> **Un buen resumen tiene tantos números como cosas pueden cambiar en lo que importa.** La pelota puede ir más hacia delante o más hacia un lado: dos.

Esa frase me gustó tanto que quise buscarle las vueltas. En el cuaderno la pelota está siempre a la misma **altura**. Pues que cambie también. Ahora puede moverse de tres maneras. ¿Hará falta un tercer número?

| Con altura también, media de tres redes | 1 | 2 | 3 | 8 |
|---|---|---|---|---|
| Se equivoca en | 4,5 | 2,1 | 2,3 | 1,6 |

Del uno al dos, el salto de antes. **Y del dos al tres, nada.** ¿Se ha roto la regla? Yo creo que no. Vuelve a leerla despacio: cosas que pueden cambiar **en lo que importa**. La pelota se mueve de tres maneras. Pero a los dedos solo les pasan dos cosas: **qué** dedo la toca, y **cuándo**. Más alta o más lejos, para una yema que baja en curva, se nota parecido: antes o después.

No cuentes lo que se mueve. Cuenta lo que se nota.

> **Buen sitio para parar.** De un intento salen mil preguntas. La red resume la foto en dos números, y con ellos imagina qué va a notar, y cuándo. Acierta con un cuarto de segundo de ventaja.
>
> Lo que viene es abrir esos dos números, a ver qué hay.

---

## Parte 6 · Abrir el mapa

### 6.1 · La alfombra

Dos números se pueden dibujar: uno en horizontal, y otro en vertical. Cada pelota, un punto. El color dice qué yema la notó primero. En gris, las que no tocó nadie.

![A la izquierda, la foto con las pelotas formando una alfombra continua de tres franjas de color delante de los dedos. A la derecha, el mapa interior: tres grupos de color separados, y los grises aparte](imagenes/P4.6_la_alfombra_y_la_estrella.png)

A la izquierda, dónde estaban. Una **alfombra**, sin huecos: las rojas pegadas a las verdes, y las verdes, a las moradas.

A la derecha, dónde las ha puesto la red. La alfombra **se ha roto**. Un sitio para cada dedo, y las que no toca nadie, por su lado. (Tu dibujo no será como el mío. En el cuaderno sale una estrella con tres brazos. Cada red gira y dobla su mapa como quiere. Lo que no cambia es quién es vecino de quién.)

### 6.2 · Medido en consecuencias

Mira estos dos números, que son del cuaderno. El 1 es la distancia normal entre dos pelotas cualesquiera, en el mapa:

| | En el mapa están a |
|---|---|
| **Casi juntas** (a menos de 12 mm), pero las tocan dedos distintos | **0,66** |
| **Separadas** (30 o 40 mm), pero las toca el mismo dedo | **0,23** |

Dos pelotas pegadas, una a cada lado de la frontera, están **lejos** en su cabeza. Dos bien separadas, pero que va a tocar el mismo dedo, están **cerca**.

> **No es un mapa de dónde están las cosas. Es un mapa de lo que voy a sentir.** Está medido en consecuencias, no en milímetros.

Tú tienes de esos. Tu casa y la del vecino están a tres metros, y en tu cabeza están lejísimos. La de tus padres está a cien kilómetros, y está al lado.

Y lo mejor: no se lo ha enseñado nadie. No había una lista de «esta es del índice». Lo ha ordenado así porque le salía a cuenta.

### 6.3 · La vecina

Para no fiarnos del dibujo, con números. Para cada una de las 200 pelotas nuevas, busca en el mapa **la más parecida** de las 1.200 vividas. ¿La tocó el mismo dedo?

*(El «Tu turno 4» es dar con ella. La lista `lejos` ya está hecha: tú devuelves **el puesto** del menor. `.argmin()`, el hermano de `.argmax()`.)*

| | La vecina la toca el mismo dedo | Y estaba a |
|---|---|---|
| Mapa aprendido | 98 de cada 100 | 4 mm |
| Recién nacida, sin haber jugado | 42 | 39 mm |

La segunda fila es el **control** de P3.10. La misma red, con la misma forma y sin haber vivido nada. Sus vecinas no significan gran cosa. Sin esa fila, no podrías decir que lo ha **aprendido**.

(Y los 4 milímetros dicen otra cosa. Dentro del grupo de cada dedo, el mapa también guarda en qué punto está la pelota. Porque de eso depende **cuándo**.)

### 6.4 · ¿Lo sabe, o lo usa?

También en P3.10 aprendimos a desconfiar. Que algo **esté** dentro no quiere decir que se **use**. La prueba es cambiárselo a escondidas, y ver qué hace.

Le ponemos una pelota delante del **anular**. Sus ojos la ven, hacen su resumen de dos números. Y justo ahí, en el cuello, se los cambiamos por los de una pelota del **índice**:

| | Índice | Corazón | Anular |
|---|---|---|---|
| Ve la del anular, y piensa en ella | 0 % | 2 % | **100 %** |
| Ve la del anular, y **piensa en la del índice** | **100 %** | 0 % | 0 % |

Los ojos siguen viendo la pelota delante del anular. Y ella espera notarla en el índice, segurísima. Le has cambiado la idea, y ha cambiado lo que cree que va a sentir. **Lo usa.** No tiene otra cosa.

---

## Parte 7 · Lo que ve la mano: la foto de lo que espera

Ahora al revés. De cada sitio de la foto, ¿qué espera sentir si se cierra del todo? Sin moverse. Solo imaginando.

![La foto de la mano con doscientos puntos de colores delante de los dedos: morados, verdes y rojos, según el dedo que espera notar. Diez cruces blancas marcan los fallos, casi todas entre los verdes y los rojos](imagenes/P4.6_la_foto_de_lo_que_espera.png)

Las cruces blancas son los fallos: **diez** de doscientos. Y mira dónde caen. No están salpicados. Casi todos están en las **fronteras**, donde la pelota roza una yema por los pelos. Ahí dudarías hasta tú.

Mira el dibujo con otros ojos. Es una foto del espacio, pero pintada con **lo que se va a sentir**. Cada trozo de aire tiene un dedo asignado. En el cerebro de los monos se han encontrado neuronas que hacen eso mismo. Se encienden cuando les tocan una mano. Y también cuando **ven** algo acercarse a esa mano. (Acerca un dedo a la mejilla, sin tocarla. ¿Lo notas?)

---

## Parte 8 · La mente del robot

### 8.1 · Medir el susto

Si esperas algo y pasa otra cosa, hay que **sorprenderse**. ¿Cuánto? La distancia entre lo que pasó y lo que creías. Lo que pasó es 1 si tocó, y 0 si no. Creía que sí al 75 %, y no: 0 − 0,75, sin signo, **0,75**.

*(El «Tu turno 5» es esa resta con `abs`.)*

Le he hecho cuatro cosas:

| | Lo esperaba al | Y | Sorpresa |
|---|---|---|---|
| Una pelota normal | 100 % | la nota | **0** |
| 1. Un **holograma**: se ve, y no se toca | 100 % | nada | **1** |
| 2. Una pelota **invisible**: se toca, y no se ve | 1 % | ¡la nota! | **0,99** |
| 3. Cuatro centímetros **más alta** | 100 % | nada | **1** |

El holograma es el escalón que no estaba. La invisible es el escalón que sí estaba, y no lo sabías.

### 8.2 · Las cinco preguntas

**1. ¿Qué percibe, y qué se le escapa?**

Percibe la pelota, y la convierte en **consecuencias para sus dedos**. Se le escapa la altura. En sus 1.200 intentos fue siempre la misma, así que no sabe que puede cambiar. En la prueba 3, los dedos le pasan por debajo.

He medido cuánto le cuesta, con ochenta pelotas a cada altura. Y al lado, otra mano que **sí** ha vivido alturas distintas:

| Altura de la pelota | La de siempre: avisa / se calla | La que vivió alturas |
|---|---|---|
| 3 cm más baja | 59 / 81 | 72 / 97 |
| La de sus prácticas | 96 / 98 | 93 / 98 |
| 4 cm más alta | 89 / 74 | 94 / 85 |

Haber vivido más cosas la hace mejor en todas las que no son la de siempre. Y en la de siempre, un poquito **peor**: 93 en vez de 96. Repartió los mismos 1.200 intentos entre más mundo. No hay nada gratis. Pero yo sé cuál de las dos llevaría a trabajar.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que todo lo que se ve se puede tocar, y que todo lo que se toca se ve. El holograma y la pelota invisible rompen justo esas dos creencias. Que no están escritas en ningún sitio. Las ha sacado de vivir en un mundo en que siempre fue así. (Las tuyas, igual.)

**3. ¿Cómo decide?**

Resume en dos números, y contesta desde ahí. Lo has comprobado cambiándoselos.

**4. ¿Qué ha cambiado dentro al aprender?**

Tiene un **mapa**, ordenado por lo que va a sentir. Un barrio por dedo, y vecinas las pelotas que se sienten parecido.

**5. ¿Qué ayuda necesita ahora?**

Variedad: otras alturas, otros tamaños, otra luz. Y algo mucho más importante. Todo esto que sabe, ¿para qué lo quiere? Predice, y ya está. No elige nada. **No quiere nada.**

---

## Parte 9 · Dónde está hoy el aprendizaje

Mira el camino de la etapa, que se acaba aquí. En el 4.1, notaba. En el 4.2, distinguía la tos del crujido. En el 4.3, se conoció tocándose. En el 4.4 supo qué resbala, y en el 4.5, cuánto apretar. Hoy ha **unido** la vista con el tacto, y va por delante de los dos.

Y nadie le ha puesto una etiqueta. El tacto ha sido el maestro de la vista: *lo que ves ahí se siente así*. En P4.1 fue al revés, ¿te acuerdas? El ojo le enseñó al tacto dónde estaban las cosas. Se devuelven el favor.

**¿Y un bebé?** Hacia los cuatro o cinco meses alarga la mano a lo que ve. Hacia los nueve, abre la mano más o menos según el **tamaño** de lo que va a coger, **antes** de tocarlo. Ya espera algo. Ya tiene escalones.

**Dónde falla la comparación.** El bebé rehace ese mapa toda la vida, mientras crece y le cambian los brazos. (Y por eso los adolescentes tropiezan con las puertas.) Aquí la red aprende de golpe, y se queda como está.

---

## Parte 10 · El hito

**Predecir el contacto antes de que ocurra, en 9 de cada 10 casos nuevos.** Y con una trampa cerrada: 9 de cada 10 cuando toca, **y** 9 de cada 10 cuando no. Si dijera siempre «sí», acertaría todas las primeras y ninguna de las segundas.

Dos veces: la mano que has entrenado, y otra recién nacida, que aprende desde cero con sus propios intentos.

| | Avisa cuando toca | Se calla cuando no |
|---|---|---|
| La mano que has entrenado | 97 de cada 100 | 99 |
| Otra mano, otra vida | 98 | 99 |

Que salga con la segunda es lo que vale. La primera podría ser suerte.

| Línea | Cómo leerla |
|---|---|
| `np.array(list(COLOR.values()))[primero]` | De una lista de números de dedo, una lista de colores. Elegir de una carta con muchos dedos a la vez |
| `(~dice[~pasa]).mean()` | De los casos en que **no** pasaba nada, en cuántos **no** avisó. La `~` es «no» |
| `escribir = lambda p: ...` | Una función de un renglón, para no repetir la misma línea |
| `pelota.contype = 0` | La pelota deja de chocar con nada. El holograma |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta.

| Orden | Qué hace |
|---|---|
| `presentar(sitio)` | Mano abierta, pelota en su sitio, y una foto pequeña en gris |
| `cerrar_la_mano()` | Cierra los tres dedos y apunta en qué momento nota algo cada uno |
| `jugar(cuantas, semilla)` | Tantos intentos seguidos. En uno de cada diez no hay pelota |
| `MapaInterior(...)` | Une las dos mitades y las entrena. A cada foto le hace doce preguntas por vuelta |
| `.mapa(fotos)` y `.desde(mapa, cierres)` | La primera mitad sola, y la segunda sola. Es lo que permite cambiarle la idea |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| `mat1 and mat2 shapes cannot be multiplied` | Un tamaño no encaja. ¿Has sumado los 3 cierres? |
| Avisa siempre | Has comparado al revés en `ya_ha_tocado` |
| Un mapa distinto al de la explicación | Es normal. En otro ordenador sale girado o doblado. Mira quién es vecino de quién |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Representación interna | Los números con los que una red resume lo que percibe |
| Cuello de botella | El paso estrecho que obliga a resumir |
| Probabilidad | Lo seguro que está de algo, entre 0 y 1 |
| Predicción sensorial | Saber qué vas a notar antes de notarlo |

Resumir en pocos números lo que importa vuelve en el 5.7 y siguientes, para aprender con menos intentos. Imaginar «¿y si hiciera esto?», en el 5.11: ensayar en la cabeza antes de actuar. La sorpresa, en el 5.9, que trata de la curiosidad: ir adonde menos aciertas. Y un mapa que sirve para otra cosa, en el 9.5.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y el juego | Recuadro, Partes 1 y 2 |
| 3. Un embudo | Parte 3 |
| 4. El examen | Parte 4 |
| 5. ¿Cuántos números hacen falta? | Parte 5 |
| 6. Abrir el mapa | Parte 6 |
| 7. Lo que ve la mano | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 4.6 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Dos horas, y cinco «Tu turno». Hay varias esperas. En la mía, jugar los 1.400 intentos ha sido la más larga: un par de minutos. El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: una escalera a oscuras, un pie en el aire, y algo muy dentro que dice *ahora*.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Para llegar a nuestra casa, tu abuela dibuja un mapa en una servilleta. Las distancias están todas mal, falta medio pueblo, y no se ha perdido nadie jamás. En la carta de C4.6 te explico por qué es un mapa estupendo. Y también quién acierta más: el que dice «va a llover seguro», o el que dice «siete de cada diez». Si hoy algo se te atasca, será el embudo. Haz esto: piensa en una película, y dísela a alguien con **dos** palabras. Las que elijas, ese es tu mapa interior.
