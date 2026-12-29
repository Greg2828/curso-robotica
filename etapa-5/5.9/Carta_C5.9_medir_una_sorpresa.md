# Carta del cuaderno C5.9

## Lo que vale un telegrama

*Para leer antes de abrir `C5.9_medir_una_sorpresa.ipynb`. Va después de la carta de P5.9.*

---

Querido nieto:

Los telegramas se pagaban **por palabras**. Y mi abuela era de una tacañería legendaria.

Cuando su hermano se fue a trabajar fuera, quedaron en una cosa. Si iba todo bien, que no mandara nada. Si iba mal, que mandara un telegrama. Y así pasaron once años. Once años sin un telegrama. «¿Sabe algo de su hermano, señora?» «Todos los días», contestaba ella.

Y tenía razón. Cada mañana sin telegrama era una noticia. Pero una noticia **pequeñita**, porque ya se la esperaba. Y el día que sonó el timbre, y era el cartero con la gorra en la mano, no hizo falta ni abrirlo. Una sola cosa, tan rara que valía por once años de silencio.

(Era para decir que se casaba. Se le había olvidado el trato.)

En la carta de P5.9 le dimos a la mano gusto por las sorpresas, y casi se nos queda pegada a una lamparita. Hoy vamos a **medir** las sorpresas. Tienen unidad, como los metros. Es la misma con la que se mide lo que ocupa una foto en el móvil. Y midiéndolas verás por qué la lamparita la atrapó, y por qué **aburrirse** es una de las cosas más útiles que sabe hacer una cabeza.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P5.9:** la mano curiosa cobra por el error de la red que adivina. Y se quedó embobada con algo imposible de adivinar.
>
> **De C4.6:** la sorpresa de algo es menos el logaritmo de su probabilidad.
>
> **De C5.1:** el valor esperado. Cada cosa por su probabilidad, y se suma.

---

## Parte 1 · El muro

«Hoy ha salido el sol.» «Hoy ha nevado en Sevilla.» Las dos frases tienen casi las mismas letras. ¿Cuál dice más?

La segunda, claro. Pero ¿**cuánto** más? ¿El doble? ¿Mil veces más?

> **¿Cómo se pesa una noticia?**

---

## Parte 2 · Cuántas preguntas te ahorra

### 2.1 · Un número del uno al ocho

Pienso un número del 1 al 8. Tú solo puedes preguntarme cosas de sí o no. Si preguntas bien, ¿cuántas necesitas?

**Tres.** «¿Es mayor que 4?» Sí. «¿Es mayor que 6?» Sí. «¿Es el 7?» No. Pues es el 8. Cada pregunta parte por la mitad lo que queda: 8, 4, 2, 1.

Ahora imagina que voy y te digo el número, sin más. ¿Cuánto vale lo que te he dicho? Te he ahorrado **tres preguntas**. Pues eso vale. Tres.

A cada pregunta de sí o no se la llama **bit**. Mi noticia valía **3 bits**. Si el número fuera del 1 al 16, valdría 4. Del 1 al 1.000, casi 10.

### 2.2 · La cuenta

«¿Cuántas veces hay que partir por la mitad?» es una pregunta que tiene nombre: el **logaritmo en base 2**. Y como cada número tenía una probabilidad de 1 entre 8:

> sorpresa, en bits = − log₂ (probabilidad)

El menos está porque los logaritmos de números más pequeños que 1 salen negativos, y nadie quiere una sorpresa negativa. Bueno, algunas.

*(El «Tu turno 1» es eso. `np.log2`, y el menos delante.)*

| Noticia | Bits |
|---|---|
| Mañana sale el sol | 0,0 |
| Ha salido cara | 1 |
| Ha salido un 6 en el dado | 2,6 |
| Hoy nieva en Sevilla | 12,3 |
| Te ha tocado el Gordo con un décimo | 16,6 |

Lo seguro no es noticia. Y mira el Gordo: ni 17 preguntas. Una entre cien mil, y con diecisiete preguntas de sí o no la encuentras. Partir por la mitad cunde una barbaridad.

En P5.9 medíamos la sorpresa en milímetros, por comodidad. Es la misma idea. Cuanto más lejos cae lo que ha pasado de lo que esperabas, más improbable era. Y más bits.

---

## Parte 3 · La sorpresa que cabe esperar

### 3.1 · Mi abuela y su hermano

Una moneda trucada sale cara 99 de cada 100 veces. Casi siempre te da una noticia de 0,01 bits. Un telegrama que no llega. Y de vez en cuando, un bombazo de 6,6.

¿Cuánto te sorprende, **de media**? Cada resultado por su probabilidad, y se suma. Como la tómbola de C5.1:

```text
99 de cada 100 veces, 0,014 bits      0,99 × 0,014 = 0,014
 1 de cada 100 veces, 6,6 bits        0,01 × 6,6   = 0,066
                                      en total       0,08 bits
```

A esa media se la llama **entropía**. Mide lo **imprevisible** que es algo.

*(El «Tu turno 2» es esa suma, para una lista de probabilidades. Con dos caras iguales sale 1. Con cuatro cosas iguales, 2. Que son las preguntas que harían falta.)*

### 3.2 · La más imprevisible de todas

![Una curva en forma de colina. Si la moneda sale cara siempre o nunca, la sorpresa media es cero. En el centro, con la moneda sin trucar, llega a 1 bit](imagenes/C5.9_la_moneda_mas_imprevisible.png)

El pico está justo en medio. La moneda más imprevisible del mundo es la que **no está trucada**. Un bit entero en cada tirada. Siempre. Da igual que la hayas visto tirar un millón de veces: la próxima te dará otro bit, recién hecho.

¿La reconoces? Es la lamparita de P5.9.

Por eso la mano se quedó pegada. Con esta medida, una pantalla llena de puntitos al azar es **el programa más interesante de la tele**. Cada fotograma trae millones de bits nuevos. Ni el Quijote.

Y tú te aburres a los dos segundos. ¿Qué sabes tú, que no sabe la fórmula?

> **La entropía mide cuánto no se puede prever. No mide cuánto se puede aprender.**

### 3.3 · Un respiro

> **Buen sitio para parar.** Una noticia pesa las preguntas que te ahorra. La entropía es ese peso, de media. Y lo más imprevisible que hay es, justamente, lo que no enseña nada.
>
> Falta averiguar qué hace una cabeza sensata con todo eso.

---

## Parte 4 · Dos maneras de no saber

### 4.1 · Todavía, y nunca

Pregúntale a un niño de cuatro años qué pasa si empuja el cubo por la esquina. No lo sabe. Pregúntale si la moneda saldrá cara. Tampoco. Parece lo mismo. Y no se parece en nada:

| | No lo sé **todavía** | No lo puede saber **nadie** |
|---|---|---|
| Ejemplo | Qué hace el cubo si lo empujo por la esquina | Si la lamparita se encenderá |
| Más práctica | Lo arregla | No cambia nada |
| Si preguntas a varios | Cada uno dice una cosa | Todos acaban diciendo lo mismo: «ni idea, la mitad» |
| En los libros | Incertidumbre *epistémica* | Incertidumbre *aleatoria* |

La tercera fila es lo que usaste en P5.9: las cuatro adivinas. Pero hay otra manera de distinguirlas, con **una** sola. Más sencilla, y a mí me parece más humana.

No mires cuánto falla. Mira **si falla cada vez menos**.

### 4.2 · El progreso

Coge los últimos veinte ratos con un juguete. La media de los fallos de los diez primeros, menos la media de los diez últimos. Si antes fallabas 0,9 y ahora 0,6, el progreso es **0,3**. Si es cero, no estás aprendiendo nada.

*(El «Tu turno 3» es esa resta. `fallos[-20:-10]` son diez números: del vigésimo por el final al undécimo por el final. Ojo al orden: antes menos ahora.)*

El cuaderno pone cuatro juguetes. Abrir y cerrar la mano, que es fácil. Empujar el cubo. Girarlo, que es más difícil. Y mirar la tele con nieve:

![Dos gráficas. A la izquierda, cuánto falla: abrir baja enseguida, empujar y girar más despacio, y la tele se queda arriba siempre. A la derecha, cuánto está mejorando: todas acaban en cero, y la tele está en cero de principio a fin](imagenes/C5.9_fallar_y_mejorar.png)

Mira la línea roja en las dos. A la izquierda gana **siempre**: es donde más falla. A la derecha está en el suelo **de principio a fin**. Mil horas de tele con nieve, y ni un milímetro de progreso.

Y mira la gris. Abrir y cerrar la mano da muchísimo progreso, un ratito. Y luego, cero. Ya se la sabe.

Así que hay dos maneras de estar en cero. Saberlo todo, y no poder saber nada. Lo único que da progreso es lo que está **a medio aprender**.

### 4.3 · Aburrirse

Que el progreso llegue a cero tiene un nombre de andar por casa. **Aburrirse.**

De pequeño, cuando le decía a mi madre «me aburro», me contestaba: «Pues cómprate un mono». Tardé sesenta años en entender que aburrirse no es que a la cabeza le falte algo. Es que la cabeza **funciona**. Te está diciendo: de aquí ya no se saca nada. Y te lo dice igual cuando ya te lo sabes que cuando no hay nada que saber. Las dos veces, con la misma sensación, y las dos veces con razón.

---

## Parte 5 · Una mano que se pone los deberes

### 5.1 · Una sola regla

Le damos los cuatro juguetes, y una sola regla: *dedícate a lo que más te esté haciendo mejorar*. Y uno de cada diez ratos, cualquier cosa, por si acaso.

*(El «Tu turno 4» es elegir el puesto del mayor progreso. `np.argmax`.)*

Pero hay una dificultad **escondida**. Girar el cubo no se aprende mientras no se sepa empujarlo. Y a la mano no se lo decimos.

![Dos gráficas de franjas. A la izquierda, la que busca sorpresas pasa casi todo el rato entre la tele y girar. A la derecha, la que busca progreso empieza con un poco de todo, luego se dedica a empujar, y al final a girar](imagenes/C5.9_se_pone_los_deberes.png)

Mira la de la derecha. Un rato de todo. Luego se pone con **empujar**. Y cuando ya sabe empujar, con **girar**. A la tele no va, más que cuando toca probar por probar.

Es un **temario**. Con su orden, de lo fácil a lo difícil. Y no lo ha escrito nadie.

La de la izquierda busca lo que más le sorprende. ¿Y qué le sorprende? La tele, que no se acaba nunca. Y girar el cubo, que tampoco: no avanza, porque no sabe empujar. Y empujar ya no le parece lo más sorprendente, así que no lo practica. Está atascada en la puerta, enfadada con la cerradura, y tiene la llave en el bolsillo.

> **Ir a por lo más difícil no es lo mismo que ir a por lo que más enseña.**

### 5.2 · Cuarenta de cada

Una sola mano no prueba nada, eso ya lo sabemos desde P5.8. Así que crié cuarenta de cada clase, y añadí dos más: la que elige al azar, y la **cómoda**, que va siempre a lo que mejor le sale. Esto es lo que sabían al acabar, de 0 a 1:

| Dedica el rato a… | Abrir | Empujar | Girar | Aprendió a girar |
|---|---|---|---|---|
| Lo que más le hace **mejorar** | 1 | 0,96 | **0,92** | 40 de 40 |
| Cualquier cosa, al azar | 1 | 0,90 | 0,40 | 0 de 40 |
| Lo que **mejor le sale** | 0,76 | 0,69 | 0,08 | 0 de 40 |
| Lo que más le **sorprende** | 0,63 | **0,22** | 0 | 0 de 40 |

Mira quién queda la última. La ambiciosa. La que va siempre a lo más difícil. Aprende menos que la cómoda, y menos que tirar un dado.

Blas, el maestro, habría dado algo por tener esta tabla. Al crío que se atasca con las divisiones no hay que ponerle más divisiones. Hay que ver si sabe restar.

### 5.3 · Ricitos de Oro

Celeste Kidd y otros investigadores sentaron a bebés de siete y ocho meses delante de una pantalla donde iban apareciendo cosas. A veces, previsibles. A veces, sin orden ninguno. Y midieron **cuándo apartaban la vista**.

La apartaban antes con lo demasiado previsible. Y también con lo **demasiado sorprendente**. Donde más aguantaban era en el medio. Ni muy caliente, ni muy fría. Lo llamaron el efecto Ricitos de Oro, por la niña del cuento de los osos.

Siete meses, y ya sabían que la tele con nieve no enseña nada.

---

## Parte 6 · ¿Y la cámara?

Imagina que la red que adivina tuviera que adivinar la **foto** siguiente, entera. 57.600 números. Un reflejo que se mueve. El grano de la cámara. Una cortina con el aire. Todo eso cambia sin que la mano tenga nada que ver, y no hay quien lo prevea.

O sea, que cada cámara de verdad lleva una tele con nieve **dentro**.

El remedio es el de siempre en este curso. No adivinar la foto, sino lo que un ojo entrenado saca de ella. Dónde está el cubo son dos números. Y la cortina se ha quedado fuera.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Premiar el error a secas, en un sitio con ruido | La mano se queda mirando el ruido | Desacuerdo, o progreso |
| Premiar solo el progreso, con pocos datos | Abandona antes de empezar | Mezclarlo con algo de azar |
| Mucha curiosidad, y poco premio de fuera | Sabe mucho del cubo, y no lo lleva a ninguna parte | La curiosidad, en pequeño, e ir bajándola |
| Creer que más entropía es más información útil | La nieve tiene más entropía que una película | Pregunta si se puede aprender |

El segundo tropiezo es de verdad. El que escribió el cuaderno probó a premiar el progreso con el cubo de P5.9, y en tres de cuatro semillas la mano descubrió **menos** que moviéndose al azar. Tocaba el cubo tan pocas veces al principio que no llegaba a mejorar, y se «aburrió» antes de tiempo. Por eso allí se usa el desacuerdo. Hay que darle a las cosas un rato antes de decir que son un rollo. Eso también te lo decía tu madre, con las lentejas.

---

## Parte 8 · Lo que está simplificado

**Los juguetes son inventados.** Los fallos bajan con una curva puesta a mano. No salen de una red.

**El orden sale solo, pero ayudado.** Solo hay cuatro cosas, y se distinguen muy bien. En el mundo no hay una lista de actividades colgada en la pared. Hay que inventársela, y eso sigue siendo un problema sin resolver.

**Nadie sabe si un bebé calcula su progreso.** Se comporta de una manera parecida. De ahí a que haga esa cuenta hay un trecho.

---

## Parte 9 · Por dentro: el código

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `np.log2(x)` | Cuántas veces hay que partir por la mitad |
| `juguetes.probar(cual)` | Un rato con ese juguete. Devuelve cuánto ha fallado al predecirlo |
| `fallos[-20:-10]` | Del vigésimo por el final al undécimo por el final: diez números |
| `plt.stackplot(x, partes.T)` | Una gráfica de franjas apiladas, que juntas suman 100 |

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Los bits salen negativos | Falta el menos |
| La entropía de dos caras iguales sale 2 | Has sumado los bits sin multiplicarlos por su probabilidad |
| La que busca progreso se queda en la tele | La resta está al revés: ahora menos antes |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Bit | Lo que vale una respuesta de sí o no |
| Entropía | La sorpresa media: lo imprevisible que es algo |
| Incertidumbre epistémica | Lo que no sé todavía. Se cura practicando |
| Incertidumbre aleatoria | Lo que no puede saber nadie. No se cura |
| Progreso de aprendizaje | Cuánto menos fallo ahora que hace un rato |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. ¿Cuántas preguntas te ahorra? | Partes 1 y 2 |
| 3. La sorpresa que cabe esperar | Parte 3 |
| 4. Dos maneras de no saber | Parte 4 |
| 5. Una mano que se pone los deberes | Parte 5 |
| 6. Y la cámara, ¿qué pinta aquí? | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 7 y 8 |
| 9 y 10. Por dentro y palabras | Partes 9 y 11 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: una mujer en una puerta, once años sin un telegrama, que dice que sabe de su hermano todos los días.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Una mano aprende **justo** lo que le premias. ¿Y si le has premiado, sin querer, otra cosa? En la carta de P5.10 te cuento lo que pasó en mi pueblo el año que pagaron por cada rata muerta. Si hoy algo se te resiste, será por qué la moneda honrada es la más imprevisible. Juega a adivinar con una trucada, que salga cara 9 de cada 10. Di siempre «cara», y mira cuántas aciertas. Ahora prueba con la otra.
