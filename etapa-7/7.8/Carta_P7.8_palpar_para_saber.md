# Carta del cuaderno P7.8

## Los paquetes de Reyes

*Para leer antes de abrir `P7.8_palpar_para_saber.ipynb`. Va después de la carta de C7.7. Es la última práctica de la etapa.*

---

Querido nieto:

La noche de Reyes, cuando ya no se oía a nadie, mi hermana y yo bajábamos descalzos al comedor. A oscuras. Los paquetes estaban en la mesa.

No se podían abrir. Pero se podían **tocar**.

El problema era el papel. Cada vez que ponías un dedo, crujía. Y con cada crujido, mi madre se daba la vuelta en la cama. Teníamos cuatro o cinco toques por noche. Ni uno más.

Mi hermana los gastaba a lo loco. Tocaba aquí, tocaba allí, tocaba dos veces en el mismo sitio. Al quinto crujido no sabía nada, y tosía mi madre.

Yo me quedaba quieto delante del paquete. **Pensaba**. «Por lo largo, puede ser un libro o una armónica. ¿Dónde se distinguen? En la punta. Si es un libro, la esquina pincha. Si es una armónica, es redonda.» Un toque. En la punta. Redonda.

Me fui a la cama con dos crujidos, y sabiendo lo que tenía.

Por la mañana hubo que poner cara de sorpresa. No he hecho nada peor en mi vida.

Hoy la mano se queda a oscuras delante de ocho piezas. Cada toque cuesta. Y va a aprender a **pensar antes de tocar**.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C2.5:** los errores de un sensor tienen forma de campana. Muchos cerca del centro, y pocos lejos.
>
> **De C4.6:** la entropía, y el logaritmo en base 2.
>
> **De P5.9:** la mano curiosa iba a practicar donde menos sabía lo que iba a pasar.
>
> **De P7.6:** una red puede decir «no lo sé», con una flecha corta.

---

## Parte 1 · El muro

Hay ocho piezas. A oscuras, a la mano le toca una. Tiene que adivinar cuál, **palpando lo menos posible**.

> **¿Dónde tocas primero?**

No vale «donde caiga». Eso es mi hermana.

---

## Parte 2 · Ocho piezas y siete palpadas

![Las cuatro formas, vistas de lado: tubo, botella, copa y pesa. Unas flechas señalan los seis sitios donde puede tocar](imagenes/P7.8_las_cuatro_formas.png)

Cuatro formas: tubo, botella, copa y pesa. Cada una, en **ligera** (100 gramos) y en **pesada** (300). Ocho.

La mano puede hacer siete cosas. Seis son **cerrar un solo dedo** a una altura, y ver cuánto se dobla hasta que topa. En lo ancho para pronto. En lo estrecho se dobla más. La séptima es **levantar** un poco, y sentir cuánto tira.

Mira las flechas y piénsalo como yo delante del paquete. ¿Dónde se distinguen la copa y la pesa? ¿Arriba? No, ahí son iguales.

---

## Parte 3 · Practicar con la luz encendida

Primero practica **sabiendo** qué pieza tiene delante. Doce palpadas de cada clase en cada pieza: 672. En la Raspberry, veinte segundos. Y apunta dos cosas. Lo que siente de media, y cuánto le **tiembla** la medida de una vez a otra.

| | Tubo 100 g | Botella 100 g | Copa 100 g | Pesa 100 g | Tubo **300** g |
|---|---|---|---|---|---|
| anular, abajo | 59,5 ± 0,8 | 55,7 ± 2,5 | 66,8 ± 0,9 | 57,2 ± 2,2 | 59,8 ± 1,2 |
| **anular** | 60,9 ± 1,6 | 53,9 ± 0,8 | 66,6 ± 0,8 | 53,8 ± 0,6 | 60,4 ± 1,0 |
| corazón, abajo | 63,8 ± 0,5 | 56,1 ± 0,7 | 63,0 ± 0,6 | 61,7 ± 0,7 | 65,4 ± 2,3 |
| corazón | 63,4 ± 0,7 | 59,3 ± 2,8 | 63,3 ± 1,0 | 67,5 ± 1,2 | 63,7 ± 0,8 |
| índice, abajo | 63,0 ± 1,0 | 56,2 ± 0,5 | 56,1 ± 0,8 | 56,3 ± 0,6 | 64,1 ± 1,0 |
| índice | 63,6 ± 1,4 | 64,2 ± 0,7 | 56,1 ± 0,8 | 56,2 ± 0,7 | 64,6 ± 1,5 |
| **levantar** | 0,9 ± 0,4 | 1,0 ± 0,4 | 1,0 ± 0,4 | 0,9 ± 0,4 | **2,9** |

*(Los dedos, en grados. Levantar, en newtons.)*

No la leas entera. Lee dos filas.

**La última.** Las cuatro ligeras tiran de 1 newton, y la pesada, de 3. Del peso lo dice todo. De la forma, **nada**.

**«Índice».** La copa y la pesa dan 56. Normal: ahí arriba son igual de anchas. Pero el tubo y la botella dan **casi lo mismo**, 64. Y uno mide 50 milímetros, y la otra, 35. ¿Por qué?

Porque el dedo ya se ha doblado todo lo que iba a doblarse. No llega. Es un sitio donde esa mano **no sabe** distinguir. No se lo hemos dicho nosotros. Lo ha apuntado ella. Conocerse también es eso.

---

## Parte 4 · Cambiar de opinión

### 4.1 · Lo que se parece

Al empezar no sabe nada. Las ocho son igual de posibles: 1/8 cada una. Palpa arriba, con el índice, y siente **56,2**. ¿Cuál es?

Las que suelen dar 56 suben. Las que suelen dar 64 bajan. ¿Cuánto? Lo dice la **campana** de cada pieza. Lo alta que está justo en el 56,2:

$$\text{parecido} = \frac{1}{\text{temblor}} \; e^{-\frac{1}{2}\left(\frac{\text{siente} - \text{media}}{\text{temblor}}\right)^2}$$

Asusta más de lo que es. Lo de dentro del paréntesis es «a cuántos temblores está». La copa da 56,1 y tiembla 0,8: está a una **octava** de temblor. Es ella, o puede serlo. El tubo da 63,6 y tiembla 1,4: está a **cinco** temblores. Eso no pasa ni una vez de cada cien mil.

Esa línea te la dan hecha. Y lleva un `+ 0.0001` al final. Nunca es cero del todo. Siempre puede pasar algo raro.

### 4.2 · Bayes, en una línea

Lo tuyo viene después. Lo que **creías**, por lo que se **parece**. Eso ya no suma 1, así que divides entre la suma:

$$\text{ahora} = \frac{\text{antes} \cdot \text{parecido}}{\text{suma de todos los } \text{antes} \cdot \text{parecido}}$$

A mano, con tres piezas. Creías 0,5, 0,5 y 0. Se parecen 0,3, 0,1 y 0,9:

```text
antes · parecido:     0,15     0,05     0
suma:                 0,20
dividir:              0,75     0,25     0
```

*(El «Tu turno 1»: `antes * parecido / np.sum(antes * parecido)`. Y ese es el corrector.)*

La primera sube. La segunda baja. Y la tercera se parece **muchísimo**… y sigue en cero. Quien está seguro de que algo es imposible no cambia de opinión ni viéndolo. Por eso el `+ 0.0001`.

### 4.3 · Tres toques

Le toca la pesa ligera, y ella no lo sabe:

![Cuatro gráficas de barras con lo que cree. Al empezar, ocho barras iguales. Tras tocar arriba, quedan cuatro. Tras tocar en medio, dos. Tras levantar, una](imagenes/P7.8_cambia_de_opinion.png)

Toca arriba. Es ancho, y se cae la mitad: copa o pesa. Toca en medio. Es estrecho, y adiós copas. Le queda una sola duda. ¿Ligera o pesada? La levanta. Resuelto.

Fíjate en que no **borra** nada. Baja y sube. Si se equivocara en una, la siguiente lo podría arreglar.

---

## Parte 5 · Medir la duda

¿Cuánto duda? Si estás entre dos cosas, te falta **una** pregunta de sí o no. Entre cuatro, dos. Entre ocho, tres.

¿Y si no son igual de probables? Hay una cuenta que da justo eso, y también los casos de en medio:

$$\text{duda} = -\sum p \cdot \log_2(p)$$

El logaritmo en base 2 es «cuántas veces hay que partir por la mitad». Entre cuatro iguales: cada una vale 0,25, y su logaritmo es −2. 0,25 · (−2) son −0,5. Cuatro veces, −2. Con el menos de delante, **2** preguntas.

*(El «Tu turno 2»: `-np.sum(p * np.log2(p), axis=-1)`. El `axis=-1` suma a lo largo de las piezas, aunque haya muchas manos a la vez.)*

| Situación | Duda |
|---|---|
| Ni idea: ocho iguales | 3 preguntas |
| Entre dos | 1 |
| Casi segura: 95 y 5 | 0,29 |
| Segura | 0 |

Es una medida de lo que **no** sabes. Con su unidad, como los kilos. Se llama entropía, y la unidad es el **bit**. El mismo bit de los ordenadores.

> **Buen sitio para parar.** La mano lleva la cuenta de lo que cree. Cada toque sube a unas y baja a otras. Y lo que le falta por saber se mide en preguntas de sí o no.

---

## Parte 6 · Imaginar antes de tocar

### 6.1 · Si fuera el tubo…

Ahora, lo bueno. Yo, quieto, delante del paquete.

Antes de palpar, la mano **imagina**. Para cada palpada se dice: «Si fuera el tubo, sentiría esto, y me quedaría con tanta duda. Si fuera la botella, sentiría esto otro, y me quedaría con tanta». Hace la media, dándole más peso a lo más probable. Y ya sabe, **sin moverse**, cuánta duda le quedaría.

Con dos piezas. Una es probable 0,75, y si fuera esa se quedaría sin dudas. La otra, 0,25, y le quedarían 2. De media: 0,75 · 0 + 0,25 · 2 = **0,5**.

*(El «Tu turno 3»: `np.sum(cree * duda_despues, axis=-1)`.)*

Al empezar tiene tres preguntas de duda. Esto es lo que se imagina que le quedaría con cada palpada:

| Si tocara con… | Le quedarían |
|---|---|
| **El anular** | **1,37 preguntas** |
| El corazón, abajo | 1,66 |
| El corazón | 1,66 |
| El anular, abajo | 1,70 |
| El índice | 1,86 |
| Levantar | 2,02 |
| El índice, abajo | 2,07 |

Empieza por el anular, a 40 milímetros de la mesa. ¿Por qué ahí? Vuelve al dibujo de las cuatro formas. A esa altura hay **tres** anchos distintos.

«Índice, abajo» es la peor. A esa altura casi todas miden lo mismo. Tocar ahí es hacer crujir el papel para nada.

¿Y levantar? Ahora mismo quita una pregunta de tres. Espera, que le llegará su momento.

### 6.2 · La que menos deja

Y elige. De todas, la que **menos** duda deja.

*(El «Tu turno 4»: `esperan.argmin(axis=1)`. `argmin` dice **cuál** es la más pequeña, no cuánto vale.)*

![Cuántas palpadas necesita hasta estar segura. Eligiendo, una, dos o tres, y nunca más. Al azar, desde una hasta doce](imagenes/P7.8_la_hermana_y_yo.png)

Con **la mitad** de palpadas. Y encima acierta más.

Mi hermana es la roja. Algunas piezas se le atragantan. Repite sitios que no le dicen nada, y llega a doce toques sin aclararse. La que piensa nunca pasa de tres.

No se ha vuelto más fina de tacto. Los dedos son los mismos. Solo sabe **qué preguntar**.

### 6.3 · Lo que probé yo

**¿Mi hermana es torpe, o solo repite?** Probé a una hermana que toca al azar, pero nunca dos veces en el mismo sitio. Baja de 5,3 palpadas a 4,1. La que piensa, 2,5. Así que no es solo cosa de repetir.

**¿Y si alguien le escribe el plan?** Miré lo que hacía la que piensa. Empieza **siempre** por el anular. Y 111 veces de cada 120 sigue por el índice. Así que hice una que no piensa nada, y va siempre igual: anular, índice y levantar.

Le hacen falta 2,7. Casi lo mismo.

O sea, que con estas ocho piezas pensar en cada toque no da casi nada **más** que un buen plan de papel. Lo que da es el plan. Alguien tenía que encontrarlo.

**¿Cuánto de segura hay que estar?** Para cuando cree algo por encima de 95 de cada 100. Moví esa raya:

| Para cuando cree que acierta… | Acierta | Palpadas |
|---|---|---|
| 50 de cada 100 | 56 | 1,5 |
| 80 | 90 | 2,3 |
| **95** | 96 | 2,5 |
| 99,9 | 99 | 3,1 |

Con media palpada más, casi nunca falla. Es un precio que cada uno pone según lo que cueste equivocarse. Con un regalo, 95 sobra. Con una medicina, no.

**¿Y si practica poco?** La tabla de las palpadas sale de tocar cada pieza doce veces. Le dejé tocarlas solo **dos**. Acierta 57. Y está segura… al **99**. Con dos toques, dos veces le ha salido casi lo mismo, y se cree finísima.

---

## Parte 7 · Lo que ve la mano: se enciende la luz

Hasta ahora iba a oscuras. ¿Y si le dejamos **una foto** antes de empezar? Apunta lo ancha que ve la pieza a seis alturas. También lo practica antes, con piezas conocidas.

![Cuatro fotos desde el ojo de la mano: un tubo, una botella, una copa y una pesa](imagenes/P7.8_con_la_luz.png)

Con una sola foto, la duda baja de 3 preguntas a **una**. Acierta la forma **siempre**. Y la pieza entera, 45 de cada 100.

Es lo normal. El peso no se ve. Es cara o cruz.

Y ahora lo mejor de la etapa. ¿Qué hace **después** de mirar?

**Levantarla. 100 de cada 100 veces.**

A oscuras, levantar era de las peores ideas para empezar. Con la foto, es la única que falta. Nadie ha escrito «si ya la has visto, levántala». Ha salido de tus cuatro líneas. Elige lo que más duda le quita, y la vista ya le ha quitado la otra.

Con una mirada y una palpada, resuelto. Cien de cien.

> El ojo y la piel no compiten. Se **reparten** las preguntas.

---

## Parte 8 · La mente del robot

### 8.1 · Quién es quién

Lo que tiene dentro es una tabla. Lo demás sale de tus cuatro cuentas. El cuaderno le saca el plan entero:

| Toca con el anular, y siente… | Puede ser | Y sigue por |
|---|---|---|
| 53 o 55 | botella o pesa, y de las dos clases | «índice» |
| 57 | tubo ligero, casi seguro | «corazón, abajo» |
| 59 o 61 | un tubo, y no sabe cuál | «levantar» |
| 63 | copa pesada, o tubo ligero | «índice, abajo» |
| 65 | una copa, y no sabe cuál | «levantar» |
| **67** | copa **ligera** | nada: ya está segura |

Es el juego de «¿quién es quién?». Empieza por donde más parte. Si siente 53, es ancha por abajo. Botella o pesa. Y sigue por **arriba**, que es donde esas dos se distinguen.

Mira la fila del 63. «Índice, abajo». La palpada que era la peor de todas para empezar. Aquí es la **mejor**, porque entre una copa y un tubo, a esa altura, sí hay diferencia. No hay preguntas malas. Hay preguntas a destiempo.

Y mira lo de 67. Ya está segura, **hasta del peso**. ¡Si no la ha levantado! Es que la copa ligera, tan estrecha de abajo, se deja empujar un poquito más que la pesada. Eso no lo había pensado nadie. Lo ha encontrado ella practicando, y lo usa.

### 8.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Qué se siente en cada sitio de cada pieza, y cuánto tiembla |
| ¿Qué cree que pasará? | Lo que sentiría si fuera cada una. Lo imagina **antes** de tocar |
| ¿De qué duda? | Lo sabe con un número. Por primera vez |
| ¿Qué mira? | Lo que más duda le quita |
| ¿Dónde lo tiene guardado? | En una tabla de siete por ocho |

---

## Parte 9 · Dónde está hoy el aprendizaje

En esa tabla. Medias y temblores. Eso lo ha aprendido **tocando**.

El plan, no. El plan **sale solo**, de la tabla y de querer dudar menos. Cámbiale las piezas, déjala practicar un minuto, y tendrá otro plan. Sin que toques una línea.

**¿Y una persona?** En 1987, Susan Lederman y Roberta Klatzky vendaron los ojos a unas cuantas personas y les fueron dando objetos. Las manos hacían siempre los mismos gestos, y cada uno era para **una** pregunta. Para saber si es rugoso, frotan. Si pesa, lo sostienen en la palma. Para la forma, recorren el borde. Nadie se lo había pedido.

**Dónde falla la comparación.** Tú reconoces miles de cosas. Y sabes decir «esto no lo he tocado nunca». Nuestra mano solo conoce ocho. ¿Qué hace si le das una **novena**?

El cuaderno dice que elegirá la que más se parezca, y tan segura. Lo probé:

| Le doy… | Dice que es… | Segura, de 100 |
|---|---|---|
| Una vela, estrecha de arriba abajo | la copa de 100 gramos, 40 veces de 40 | 99,6 |
| Un bote gordo, de 65 todo él | la pesa de 100 gramos, 37 de 40 | 99,7 |
| Un embudo, estrecho abajo y ancho arriba | la copa, 40 de 40 | 99,2 |
| El tubo de siempre | el tubo, 40 de 40 | 99,6 |

Mira la última columna. Con la vela, que no ha tocado en su vida, está **tan segura** como con el tubo. Y le bastó una palpada.

No hay nada en su cabeza que diga «ninguna de las ocho». Le preguntas cuál es, y contesta cuál es. Si un día tienes una máquina que clasifica, prueba a darle algo que no sea de la lista. Es la primera cosa que hay que probar, y la última que se prueba.

---

## Parte 10 · El hito

**Con menos toques que al azar.** 120 piezas nuevas, a oscuras. Tiene que acertar **95 de cada 100**. Y con **dos tercios** de las palpadas que necesita la que palpa al azar, o menos.

Al cuaderno le salen 98 de cada 100, con 2,5 palpadas. Al azar, 5,5. Es el 46 por ciento.

| Línea | Cómo leerla |
|---|---|
| `np.flatnonzero(cree.max(axis=1) < segura)` | Los números de las manos que todavía dudan |
| `for accion in np.unique(acciones)` | Junta a las manos que van a palpar igual, y las simula a la vez |
| `cree[None]` | Convierte una lista en una tabla de una fila |

---

## Parte 11 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `palpar(accion, piezas, semilla)` | Hace esa palpada en cada pieza. Devuelve un número por pieza, y las mesas |
| `poner_en_la_mesa(piezas, alto, semilla)` | Una mesa por pieza, con el sitio un poco cambiado |
| `silueta(imagen)` | Lo ancha que se ve la pieza a seis alturas |

| Qué ves | Qué pasa |
|---|---|
| La duda sale negativa | En `cuanta_duda` falta el menos de delante |
| Las barras no suman 1 | En `cambiar_de_opinion` falta dividir entre la suma |
| Elige siempre la peor | Es `argmin`, no `argmax`. Quiere quedarse con la **menor** duda |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Creencia | Lo probable que te parece cada cosa. Suma 1 |
| Regla de Bayes | Cómo cambia lo que crees con un dato nuevo |
| Entropía | La medida de la duda, en preguntas de sí o no |
| Percepción activa | Moverse para **saber**, y no solo para hacer |

Cambiar de opinión con cada dato vuelve en la etapa 12, cuando dos manos compartan lo que saben. Elegir lo que más duda quita sirve para buscar averías, y en cualquier inspección. Y saber cuándo parar, en 8.5: cada segundo de una máquina cuesta dinero.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Ocho piezas y siete palpadas | Partes 1 y 2 |
| 3. Practicar con la luz encendida | Parte 3 |
| 4. Cambiar de opinión | Parte 4 |
| 5. Medir la duda | Parte 5 |
| 6. Imaginar antes de tocar | Parte 6 |
| 7. Lo que ve la mano: se enciende la luz | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 7.8 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11 y 12 |

Dos horas, y cuatro «Tu turno». El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: un niño descalzo, a oscuras, quieto delante de un paquete. Pensando dónde poner el dedo.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Muchos años después mi madre me confesó que lo oía todo. «Tu hermana hacía mucho ruido», me dijo. «A ti no te oía. Y eso me daba más miedo». Si hoy algo se te resiste, será la regla de Bayes. No la mires como una fórmula. Es «lo que creía, por lo que cuadra». Lo de dividir es solo para que sume uno.
