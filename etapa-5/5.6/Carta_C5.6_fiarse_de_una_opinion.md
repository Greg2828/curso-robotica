# Carta del cuaderno C5.6

## Nueve meses hasta saberlo

*Para leer antes de abrir `C5.6_fiarse_de_una_opinion.ipynb`. Va después de la carta de P5.6.*

---

Querido nieto:

Mi padre sembraba en octubre. Y hasta julio no sabía si lo había hecho bien.

Nueve meses. Y en nueve meses pasa de todo. Hiela. No llueve. Llueve cuando no toca. Una tarde de mayo cae una granizada que deja la mitad de las espigas en el suelo. Llega julio, y el trigo es malo. ¿Y qué has aprendido de cómo sembraste? Pues muy poco. ¿Fue la siembra, o fue el granizo?

Pero en el pueblo vivía el tío Eusebio. Ochenta años, y no se le escapaba un surco. En noviembre pasaba por el camino, se apoyaba en la tapia, miraba el campo un rato, con los brotes así de altos, y decía: «Esto va para bueno». O no decía nada, que era peor.

Mi padre tenía entonces dos maneras de saber si había sembrado bien. Esperar a julio. O preguntarle a Eusebio en noviembre. Julio no engaña, pero trae mezclados el hielo y el granizo. Eusebio contesta enseguida, pero **puede equivocarse**.

¿De quién te fías?

De eso va la carta de hoy. En la de P5.6 le pusiste a la mano una segunda red que opina, y un tope para no cambiar demasiado deprisa. Las dos piezas son, en el fondo, la misma pregunta: **cuánto fiarse**.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P5.6:** la ventaja es lo que ha salido, menos lo que se esperaba. Y el cociente, cuántas veces más probable es ahora una decisión que cuando se tomó.
>
> **De C5.4:** la sorpresa. Lo que gano ahora, más lo que vale el sitio al que llego, derretido, menos lo que esperaba.
>
> **De C5.5:** la varianza, que es lo que se desvían entre sí las opiniones.

---

## Parte 1 · El muro

En P5.6, para saber si una decisión había sido buena, esperabas al final del intento y sumabas todo lo que vino después. Esperabas a julio.

Y en esa suma va dentro el azar de los veinte pasos siguientes. El temblor, el resbalón, lo que decidiste luego. Nada de eso tiene que ver con **aquella** decisión.

Tienes al lado una red que opina. ¿Por qué no preguntarle ya, en el paso siguiente? Pues porque a lo mejor se equivoca. Y al principio, recién nacida, se equivoca **seguro**.

> **¿Qué es mejor: una verdad llena de ruido, o una opinión clara que puede ser falsa?**

---

## Parte 2 · La sorpresa de un paso

Empecemos por preguntar enseguida. La cuenta es la de C5.4:

> sorpresa = premio + γ · opinión del sitio nuevo − opinión del sitio de antes

Estás en un sitio que, según Eusebio, vale 2. Das un paso y te llevas un premio de 1. Y caes en un sitio que, según él, vale 3. Con gamma 0,95:

```text
lo que ha salido     1 + 0,95 × 3 = 3,85
lo que se esperaba                  2
sorpresa             3,85 − 2     = 1,85
```

Positiva. Vas mejor de lo previsto.

*(El «Tu turno 1» es esa línea. Cuidado con cuál es cuál: la opinión de **después** se derrite, porque llega un paso más tarde. La de antes se resta entera.)*

Fíjate en lo que **no** hay en esa cuenta. No hay granizo. Lo que pase dentro de diez pasos no entra. Solo hay un premio y dos opiniones.

---

## Parte 3 · Ni noviembre ni julio

### 3.1 · Preguntar todos los meses

¿Y por qué elegir? Mi padre no elegía. Escuchaba a Eusebio en noviembre. Volvía a escucharlo en enero. Y en marzo. Y cada vez que decía algo distinto que la vez anterior, eso era **una sorpresa**. Buena o mala.

Pues hacemos lo mismo. Sumamos las sorpresas de los pasos siguientes, pero cada vez con **menos peso**. ¿Cuánto menos? Lo dice un número entre 0 y 1, que se llama **lambda**, λ:

- Con λ = 0, solo cuenta la primera sorpresa. Noviembre. Te fías de Eusebio del todo.
- Con λ = 1, cuentan todas, enteras. Y entonces pasa una cosa curiosa.

### 3.2 · Las opiniones que se tachan solas

Mira qué pasa con λ = 1. Lo escribo sin derretir nada, para que se vea:

```text
sorpresa de octubre      premio 1 + opinión de noviembre − opinión de octubre
sorpresa de noviembre    premio 2 + opinión de enero     − opinión de noviembre
sorpresa de enero        premio 3 + opinión de julio     − opinión de enero
```

Súmalas. La opinión de noviembre sale una vez sumando y otra restando. Se tacha. La de enero, también. Todo lo de en medio desaparece, y quedan los premios, menos lo que se esperaba en octubre. Es decir: **esperar a julio**.

Da igual que Eusebio dijera barbaridades en enero. Se han borrado solas. Por eso λ = 1 no engaña a nadie. Y por eso se come todo el granizo.

### 3.3 · A mano

Se calcula de atrás hacia delante, como las notas de P5.5. La ventaja de cada paso es su sorpresa, más gamma por lambda por la ventaja del siguiente. Con premios 0 y 100, un consejero que opina cero de todo, y λ = 1:

```text
el último paso    sorpresa 100      ventaja 100
el primero        sorpresa 0        ventaja 0 + 0,95 × 1 × 100 = 95
```

*(El «Tu turno 2» es esa línea. La sorpresa de ese paso ya te la dan, en `una`. Y la ventaja del siguiente está en `despues`.)*

En los libros, esta mezcla se llama **GAE**. La usan todos los programas profesionales.

### 3.4 · ¿Y cuánto?

El cuaderno monta un campo de mentira donde **sabemos la verdad**: la primera decisión aporta medio punto. Lo demás son veinte premios de puro azar. Y pone a opinar a consejeros mejores y peores. Se trata de ver quién mide mejor ese medio punto.

![Cuatro líneas de error según lambda. Con un consejero que acierta, lo mejor es lambda cero. Con uno que falla en 1, 0,4. En 3, 0,7. En 6, 0,9. En lambda uno, todas acaban en el mismo sitio, algo por encima de 3](imagenes/C5.6_cuanto_fiarse.png)

El círculo marca lo mejor de cada línea. La línea roja, la del que falla en 6, la he añadido yo.

| El consejero… | Lo mejor es λ = | Y el error queda en |
|---|---|---|
| acierta | 0 | 0,98 |
| falla en 1 | 0,4 | 1,24 |
| falla en 3 | 0,7 | 1,73 |
| falla en 6 | 0,9 | 2,20 |
| da igual: esperar a julio | 1 | **3,1** |

Mira cómo se mueve el círculo. Cuanto peor es el consejero, más conviene esperar. Pero **nunca del todo**. Ni siquiera con uno que falla en 6, cuando lo que hay que medir es medio punto. Preguntar un poco siempre ayuda.

Ahora mira la otra punta, la de la izquierda. El cuaderno te dirá que esperar al final es lo peor de todo. Con sus tres consejeros es verdad, aunque con el que falla en 3 es un empate: 2,97 frente a 3,00. Con el mío, ya no. Fiarse **del todo** de alguien que falla en 6 sale por 5,9. Mucho peor que esperar a julio.

O sea, que hay dos maneras de estropearlo. No escuchar a nadie. Y creerse a cualquiera.

### 3.5 · El que se equivoca siempre igual

En ese experimento, los consejeros fallan **al azar**. Unas veces por arriba y otras por abajo. Pero hay otro tipo, mucho más traicionero: el optimista. El que siempre ve el campo mejor de lo que está.

Le puse uno, que opina siempre 3 de más, y miré no el error, sino **hacia dónde** falla la media:

| Lambda | 0 | 0,5 | 0,9 | 1 |
|---|---|---|---|---|
| Se equivoca, de media, en | +2,8 | +2,7 | +1,9 | **0** |

A ese no se lo arregla haciendo más medias. Puedes preguntarle mil veces, y mil veces te dirá lo mismo. Solo esperando a julio te libras de él. A equivocarse siempre hacia el mismo lado se lo llama **sesgo**. Y una red se equivoca así, no al azar: si le parece bueno un rincón de la mesa, le parecerá bueno todo ese rincón.

Por eso el número que usa casi todo el mundo es **0,95**. Fiarse un poco. Y con la mosca detrás de la oreja.

En P5.6 pusimos 1, para no meterte otra pieza. El que escribió el cuaderno lo probó luego con 0,9 y cinco semillas, y le salió entre 84 y 96 aciertos de cada cien. Con 1 habían sido entre 84 y 93. ¿Mejor? Quizá. Él mismo dice que no pondría la mano en el fuego.

> **Una opinión con algo de error vale más que una verdad con muchísimo ruido. Cuánto más, depende de lo buena que sea la opinión.**

### 3.6 · Un respiro

> **Buen sitio para parar.** Esperar al final no engaña, pero trae ruido. Preguntar enseguida no trae ruido, pero puede engañar. Lambda mezcla las dos cosas, y lo mejor casi nunca está en las puntas.
>
> Queda la otra confianza: la de las pruebas viejas.

---

## Parte 4 · El cuaderno del abuelo

### 4.1 · Repasar en vez de probar

Mi padre tenía un cuaderno de su padre. Cuarenta cosechas apuntadas: cuándo sembró, cuánto grano echó, cuánto sacó. ¿Servía?

Depende. Si mi padre pensaba sembrar **parecido**, servía muchísimo. Si se le ocurría sembrar en enero, no servía de nada. En aquel cuaderno nadie había sembrado en enero.

El cuaderno te plantea justo eso. Has hecho cien pruebas con la idea puesta en el 0. Y te preguntas: *¿cuánto ganaría si mi idea fuera el 0,3?* Podrías ir a probar. O podrías **repasar las que ya tienes**, dándoles más peso a las que con la idea nueva serían más frecuentes.

Ese peso es el **cociente** de P5.6. Dos pruebas, con notas 10 y 4. Con la idea nueva, la primera sería vez y media más frecuente, y la segunda, la mitad:

```text
10 × 1,5 = 15       4 × 0,5 = 2       media = 17 / 2 = 8,5
```

*(El «Tu turno 3» es eso: las notas por los cocientes, y la media.)*

### 4.2 · Hasta dónde llega

| Idea nueva | De verdad ganaría | Repasando, sale | Pero baila |
|---|---|---|---|
| 0 | 7,28 | 7,27 | 0,4 |
| 0,3 | 8,00 | 8,02 | 0,6 |
| 0,6 | 7,28 | 7,31 | 1,2 |
| 1 | 4,08 | 3,91 | **13** |
| 1,5 | −3,52 | −2,33 | **62** |

(La tabla del cuaderno, con más repeticiones. Tus dos últimas filas pueden salir muy distintas. De eso se trata.)

Con ideas cercanas acierta de pleno, **sin hacer ni una prueba nueva**. Parece un regalo. Pero a partir del 1 se vuelve loca. La media todavía anda cerca. Pero una sola consulta puede salirte 17, o −9.

¿Por qué? Quise ver cuántas de las cien pruebas viejas estaban contando de verdad:

![Barras. Con la idea en 0 cuentan las 100 pruebas. En 0,3, 71. En 0,6, 31. En 1, 11. En 1,5, 5](imagenes/C5.6_pruebas_que_cuentan.png)

Ahí lo tienes. Con la idea en 1,5, de tus cien pruebas cuentan **cinco**. Y una sola se lleva casi la mitad del voto. Tu abuelo sembró en enero una vez, un año rarísimo que no heló, y le fue de maravilla. Si te fías de ese renglón…

**Las pruebas viejas valen mientras no te alejes.** Ese es el porqué del tope.

---

## Parte 5 · Exprimir el limón

### 5.1 · Veinte pruebas y ciento cincuenta apretones

Ahora lo vemos entero. Veinte pruebas, con ruido. Se hacen **una** vez. Y a exprimirlas: 150 pasos de corrección con las mismas veinte. En cada paso miramos cuánto ganaría **de verdad**. (Aquí podemos, porque la diana la hemos puesto nosotros.)

Y dos veces: cuando hay que decidir **un** número, y cuando hay que decidir **cinco** a la vez.

![Dos gráficas. Decidiendo un número, sin tope sube y pierde lo ganado; con tope, sube y ahí se queda. Decidiendo cinco, sin tope sube hasta 8,6 y se hunde hasta 3,2, muy por debajo del principio; con tope se queda en 7,6](imagenes/C5.6_exprimir_el_limon.png)

Mira la roja de la derecha. ¡Qué bien empieza! Sube más que la verde. Y hacia el paso 15 se da la vuelta, y se cae. Y no vuelve a donde estaba: acaba **mucho peor que al empezar**.

¿Qué le ha pasado? Al principio, las veinte pruebas le enseñaban algo de verdad: hacia dónde está la diana. Cuando eso se acabó, siguió apretando. Y lo único que quedaba en el limón era el **azar** de aquellas veinte. Se lo ha aprendido de memoria. Es la errata de la página 43, ¿te acuerdas? De C3.5.

La verde sube algo menos, y ahí se queda.

### 5.2 · «Pues para en lo más alto»

Es lo que dije yo. Si la roja llega más arriba, para en el paso 15, y listo.

Claro. Pero esa curva la vemos **porque sabemos dónde está la diana**. En un entrenamiento de verdad no hay curva. Tú estás en el paso 40, tan contento, y no sabes que hace 25 que vas cuesta abajo. El tope renuncia a lo más alto, y a cambio no se despeña. Es el cinturón de seguridad: no te hace ir más deprisa.

Y con cinco números ya ves el batacazo. Probé con diez:

| Se deciden… | Empieza en | Sin tope acaba en | Con tope acaba en |
|---|---|---|---|
| 1 número | 9,3 | 9,3 | 9,6 |
| 5 | 6,4 | 3,2 | 7,6 |
| 10 | 2,8 | **−6,5** | 4,4 |

Cuantas más cosas se deciden a la vez, más fácil es aprenderse el azar. Nuestra red tiene 1.346.

¿Y no hay otra cura? Sí. **Más limones.** Sin ningún tope, pero con 1.000 pruebas en vez de 20, acaba en 8,9. El tope es lo que se pone cuando las pruebas son caras.

### 5.3 · Vigilar desde fuera

Si no puedes ver la curva, ¿qué miras? Una cosa sí puedes saber: de cada cien decisiones, **cuántas se han salido ya del margen**. Si con cocientes de 1, 1,1, 1,5 y 0,5 el tope es 0,2, se han salido dos de cuatro: **0,5**.

*(El «Tu turno 4» es esa fracción. La comparación da unos y ceros, y la media de unos y ceros es la parte de unos. Lo hiciste en C5.1.)*

Con cinco números y sin tope, al final se han salido **96 de cada 100**. Esas noticias ya no hablan de ti. Hablan de alguien que se te parecía.

---

## Parte 6 · Los mandos de PPO

Cuando uses PPO en un trabajo no lo escribirás a mano. Usarás una biblioteca, y te recibirá con una lista de palabras en inglés. Mucha gente las copia de un tutorial sin saber lo que son. Tú ya las conoces **todas**:

| Cómo lo llaman | Qué es | En P5.6 |
|---|---|---|
| `learning_rate` | El tamaño del paso | 0,002 |
| `n_steps` × `n_envs` | Cuántas decisiones por tanda | 25 × 32 |
| `batch_size` | De cuántas en cuántas se corrige | 200 |
| `n_epochs` | Cuántas vueltas a los mismos datos | 10 |
| `gamma` | La paciencia | 0,95 |
| `gae_lambda` | Cuánto esperar antes de fiarse de la que opina | 1 |
| `clip_range` | El tope | 0,2 |

Y dos números que se miran **mientras** entrena, como el termómetro y el aceite:

- `clip_fraction`, la fracción topada. Si anda por encima de 0,3, va demasiado deprisa.
- `explained_variance`, cuánto acierta la que opina. Cerca de 1, un Eusebio. Cerca de 0, opina al tuntún.

Son orientaciones de oficio, no leyes. Nadie las ha demostrado. Las ha ido encontrando la gente a base de estropear entrenamientos.

---

## Parte 7 · ¿Y la cámara?

Una vuelta de tuerca, muy usada con robots que miran, y que a mí me parece ingeniosísima.

La que opina **se tira** al acabar. Nunca viaja al robot. Entonces… ¿puede hacer trampa?

- A la que **hace** se le da lo que tendrá de verdad: la foto.
- A la que **opina**, todo lo que sabe el simulador: dónde está el cubo al milímetro, cuánto pesa, cuánto resbala.

La que opina juzga con toda la información, y por eso enseña mejor a la que solo ve. Es aprender a conducir de noche con un profesor que lleva el mapa. El día del examen, el profesor se baja.

Con ese truco aprendió una mano de robot a girar un cubo mirándolo con cámaras, en 2018. Lo usaremos en la etapa 6.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Fiarse del todo de una opinión recién nacida | Al principio no sabe nada | Lambda cerca de 1 |
| Dar 100 vueltas a cada tanda «porque sale gratis» | Se aprende el azar de memoria | Entre 3 y 10 vueltas |
| Quitar el tope porque va lento | Un día se hunde, y no vuelve | Más manos a la vez, no más prisa |
| Mirar solo el premio | No sabes **por qué** falla | Mira también lo topado, y lo que acierta la que opina |

---

## Parte 9 · Lo que está simplificado

**El tope no es una garantía.** Frena, pero la red puede pasarse un poco en un paso. Mira la verde: también baja algo desde lo más alto. Su hermano mayor, TRPO, sí ponía un límite estricto. Es más complicado, y no funciona mucho mejor.

**Los consejeros del apartado 3 fallan al azar.** Los de verdad, no. Ya lo has visto con el optimista.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `un_intento(cuanto_falla)` | Veinte premios al azar, y las opiniones de alguien que se equivoca esa cantidad |
| `np.append(lista, 0.0)` | La lista con un elemento más al final |
| `np.argmin(errores)` | El puesto del menor |
| `cociente.clamp(a, b)` | Recorta. Lo que baja de `a` se queda en `a`, y lo que pasa de `b`, en `b` |

---

## Parte 11 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La sorpresa del ejemplo sale 1,9 y no 1,85 | Has multiplicado por gamma la opinión equivocada: se derrite la de **después** |
| Las líneas de error salen todas iguales | A `ventajas_mezcladas` le falta `lam` |
| La fracción sale mayor que 1 | Falta el `.mean()`, o está sumando en vez de promediar |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| GAE | La mezcla de sorpresas |
| Lambda, λ | Cuánto se espera antes de fiarse de la opinión |
| Fracción topada | Cuántas decisiones se han salido del margen |
| Sesgo | Equivocarse siempre hacia el mismo lado, por fiarse de quien no debías |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Esperar al final, o preguntar por el camino | Partes 1 y 2 |
| 3. Ni lo uno ni lo otro | Parte 3 |
| 4. Sacar partido a pruebas viejas | Parte 4 |
| 5. Lo que pasa si exprimes de más | Parte 5 |
| 6. Los mandos de PPO | Parte 6 |
| 7. Y la cámara, ¿qué pinta aquí? | Parte 7 |
| 8 y 9. Errores típicos y lo simplificado | Partes 8 y 9 |
| 10 y 11. Por dentro y palabras | Partes 10 y 12 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un viejo apoyado en una tapia, en noviembre, mirando unos brotes así de altos. Y mi padre, esperando a que diga algo.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** PPO exprime cada tanda diez veces, y luego la tira. ¿Y si no tiráramos nada **nunca**? En la carta de P5.7, la mano guarda todo lo que le ha pasado, y por las noches lo repasa. Tu abuela guardaba hasta los cordeles. Si hoy algo se te resiste, será por qué las opiniones se tachan en 3.2. Escríbelo con números inventados: que Eusebio diga 5 en noviembre y 80 en enero. Suma, y verás que el 80 no ha dejado ni rastro.
