# Carta del cuaderno C5.1

## Las cuentas de la tómbola

*Para leer antes de abrir `C5.1_la_nota.ipynb`. Va después de la carta de P5.1.*

---

Querido nieto:

En la feria había un hombre con un dado gigante de gomaespuma. Pagabas un euro, tirabas, y si salía un seis te daba **cinco**. Tenía cola. «¡Cinco por uno!», gritaba. «¡Cinco por uno!» Y de vez en cuando salía un seis, y la gente aplaudía, y la cola se hacía más larga.

Tu abuela no hizo cola. Se sentó en un banco de enfrente con una libreta. Una raya por cada tirada. Una cruz por cada seis. Estuvo toda la tarde, y no gastó un céntimo.

A la hora de la cena me enseñó la hoja. «Mira», dijo. «Ese hombre no tiene suerte. No la necesita. Le sobra con la **paciencia**.»

En P5.1 elegimos varios números sin dar explicaciones: 300 intentos para explorar, 10 repeticiones para medir un gesto, 100 para el examen. ¿Por qué esos? Hoy vas a saber calcularlo, sentado en el banco.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De C2.5:** si dos cosas van cada una por su lado, la probabilidad de las dos a la vez se saca **multiplicando**. Y la desviación mide cuánto se suelen apartar los números de su media.
>
> **De P4.2 y C4.2:** para la mitad de temblor, cuatro veces más lecturas. La raíz.
>
> **De P5.1:** recompensa, 1 o 0. Valor, la media de muchas.

---

## Parte 1 · ¿Cuántas veces hay que probar?

### 1.1 · La cuenta que hace todo el mundo

Al azar, la mano encendía el timbre unas 4 de cada 100 veces. ¿Bastan 25 intentos? Uno piensa: 25 por 4, cien. Seguro que cae uno.

Pues no. Es la cuenta que hace todo el mundo, y está mal. Con esa cuenta, tirando una moneda dos veces saldría cara seguro. Y tú sabes que no.

La buena se hace **al revés**. No preguntes si aciertas alguna. Pregunta qué probabilidad hay de fallarlas **todas**. Eso sí es fácil, porque hay una sola manera: fallar, y fallar, y fallar.

```text
     fallar una                       1 − 0,04            =   0,96
     fallar dos seguidas              0,96 × 0,96         =   0,92
     fallar 25 seguidas               0,96 multiplicado 25 veces por sí mismo   =   0,36
     acertar alguna                   1 − 0,36            =   0,64
```

O sea que con 25 intentos, **una de cada tres** veces te quedas con las manos vacías. En una fórmula:

$$\text{acertar alguna} = 1 - (1 - p)^N$$

*(El «Tu turno 1» es esa línea. La potencia, con dos asteriscos. La prueba es la de la moneda: con 0,5 y dos tiradas, 0,75.)*

![Dos curvas. La azul, para lo que acierta 4 de cada 100, sube deprisa y llega casi a 100 con 100 intentos. La naranja, para lo que acierta 1 de cada 1.000, con 300 intentos solo va por 26](imagenes/C5.1_acertar_alguna_vez.png)

| Intentos | Si acierta 4 de cada 100 | Si acierta 1 de cada 1.000 |
|---|---|---|
| 10 | 34 % | 1 % |
| 25 | 64 | 2,5 |
| 100 | 98 | 9,5 |
| 300 | 99,9995 | **26** |
| 1.000 | 100 | 63 |

La columna azul explica los 300 de P5.1. Con eso, no falla casi nunca. ¿Y aquella mano mía que tardó 218 en acertar por primera vez? Haz la cuenta: una racha así sale **una vez de cada tres mil**, más o menos. Cuando te pasa algo tan raro, hay que sospechar de que algo esté roto. Así que le di a esa misma mano 1.300 intentos más, y acertó 3 o 4 de cada 100, como todas. No había nada roto. Tuvo mala suerte, y punto. También existe.

### 1.2 · El campo llano

Ahora mira la **naranja**, porque es donde está el drama. Un timbre cuarenta veces más difícil. Trescientos intentos, y tres de cada cuatro veces no has visto la luz ni una vez.

¿Y qué has aprendido, después de trescientos intentos sin luz? **Nada.** Todas las notas son 0. Todos los gestos parecen igual de malos. El que casi lo consigue y el que apunta al techo tienen la misma nota. No hay de dónde tirar.

Se llama **recompensa escasa**, y es *el* problema del aprendizaje por refuerzo. Hay dos salidas. Una es dar **pistas**: una nota pequeña por acercarse. La otra es tener **curiosidad**, y premiarse por ver algo nuevo. Las pistas tienen trampa, y es el tema 5.10. La curiosidad es el 5.9.

---

## Parte 2 · El valor esperado

### 2.1 · La hoja de tu abuela

Vamos al dado. Cinco por uno. ¿Merece la pena?

Imagina **600** partidas. Un seis sale una de cada seis, así que saldrá unas 100 veces. Cobras 100 × 5 = 500 euros. Y has pagado 600. Pierdes 100 euros en 600 partidas. **17 céntimos cada vez.**

Ese 17 es el **valor esperado**. Y no hace falta imaginar 600 partidas. Cada resultado, por su probabilidad, y se suma todo:

$$\text{valor} = \sum \text{probabilidad} \times \text{premio} = \tfrac{1}{6} \cdot 4 + \tfrac{5}{6} \cdot (-1) = -0{,}17$$

(Ganas 4 y no 5, porque has pagado uno. Y esa letra tan solemne, Σ, se llama *sigma*, y quiere decir «suma de todos». Es un `for` con corbata.)

*(El «Tu turno 2» es eso para cualquier juego. Dos tablas: las probabilidades y los premios. Multiplícalas, y suma el resultado.)*

### 2.2 · Le sobra con la paciencia

He jugado veinte mil partidas. Mira cómo va la media, según juego:

![Una línea que empieza dando saltos: baja a menos 1, sube a más 1, y poco a poco se calma hasta pegarse a la raya de menos 0,17](imagenes/C5.1_muchas_partidas.png)

Al principio, cualquier cosa. A las cinco partidas iba **ganando** un euro por partida. Ahí es donde uno se compra una gorra y vuelve al día siguiente. A las cien ya perdía. Y a partir de mil, no se mueve de la raya.

Eso es lo que tu abuela vio desde el banco. El jugador vive en la parte izquierda del dibujo. El hombre del dado, en la derecha. Los dos miran el mismo dado, y uno ve suerte y el otro ve un sueldo.

### 2.3 · Lo que busca la mano

Con premios de 1 y 0, como la bombilla, la cuenta se queda en nada:

$$p \times 1 + (1 - p) \times 0 = p$$

Por eso el valor de un gesto es, sin más, la probabilidad de que encienda la luz. Y ya se puede decir con precisión qué es lo que quiere una mano que aprende por refuerzo:

> **No busca el gesto que ha dado más. Busca el que dará más, de media.**

Entre el *ha dado* y el *dará* cabe un codazo.

---

## Parte 3 · Un respiro

> **Buen sitio para parar.** Para saber si acertarás alguna, calcula la de fallarlas todas. El valor es cada premio por su probabilidad, sumado. Y el que tiene muchas partidas por delante no necesita suerte.
>
> Queda la otra mitad: cuánto te puedes fiar de lo que has visto.

---

## Parte 4 · ¿Cuántas veces hay que repetir?

### 4.1 · Lo que baila una media

Un gesto vale 0,8. Tú no lo sabes. Lo repites 10 veces. ¿Te saldrán 8? A veces 6. A veces 10. ¿Cuánto baila?

Para notas de 0 y 1 hay una fórmula corta:

$$\text{duda} = \sqrt{\frac{p\,(1-p)}{n}}$$

Míralo por partes. **Abajo, n**, las repeticiones. Más, menos duda. Con raíz, como siempre: la raíz de C4.2, el paseo de la moneda.

**Arriba, p × (1 − p)**. ¿Y eso qué es? Pruébalo con números:

| p | p × (1 − p) | |
|---|---|---|
| 0 | 0 | No acierta nunca. No baila |
| 0,1 | 0,09 | |
| **0,5** | **0,25** | A medias. **Lo que más baila** |
| 0,8 | 0,16 | |
| 1 | 0 | Acierta siempre. No baila |

Es de sentido común puesto en una multiplicación. Una cosa segura no te sorprende, ni para bien ni para mal. Lo que está a medias, siempre.

A mano: p = 0,5 y 100 repeticiones. 0,25 entre 100, y la raíz: **0,05**. Cinco puntos arriba o abajo.

*(El «Tu turno 3» es la fórmula, y la prueba es justo esa.)*

### 4.2 · Un diez que no lo es

| Repeticiones, un gesto de 0,8 | Baila | Saca un **diez redondo** |
|---|---|---|
| 1 | ± 0,40 | 80 % de los días |
| 10 | ± 0,13 | **11 %** |
| 40 | ± 0,06 | nunca |
| 160 | ± 0,03 | nunca |

Con diez repeticiones, un gesto de notable saca matrícula uno de cada nueve días. Con cuarenta, se acabó la broma. Y mira la columna del medio: de 10 a 40, la mitad. De 40 a 160, la mitad. **Cuatro veces más trabajo para dudar la mitad.**

Por eso P5.1 usa 10 para quitarse de encima a los malos, que se ven a la legua. 20, para comparar a dos buenos. Y 100, para el examen. Cada pregunta, con las repeticiones que se merece.

¿Te acuerdas de aquel gesto de la orilla, que una vez sacó 9 de cada 100, y a la siguiente, 5? Haz la cuenta con 0,07 y 100 repeticiones: ± 0,026. O sea, entre 4 y 10. Los dos caben de sobra. No había cambiado nada. **Era el mismo número, visto dos veces con las gafas sucias.**

---

## Parte 5 · La maldición del ganador

### 5.1 · El fichaje de la temporada

Doce gestos. Los repites diez veces cada uno, y te quedas con el que mejor nota saca. Llega el examen de verdad, y saca **menos**. Vaya. Lo haces otro día con otros doce. Y otra vez, menos.

¿Mala suerte? No. Es **inevitable**. Piénsalo. ¿Por qué ha ganado ese? Por dos cosas a la vez. Porque es bueno. Y porque ese día **tuvo suerte**. Si solo fuera bueno, quizá habría quedado segundo, detrás de uno un poco peor con el día tonto. Y al examen de verdad, lo bueno va. La suerte se queda en casa.

*(El «Tu turno 4» es medir la decepción: la nota del ganador en el examen, menos lo que ese mismo gesto vale de verdad. Con el puesto del ganador, miras en las dos tablas.)*

![Parejas de barras. Uno cualquiera, 55 y 55. El mejor de 3, 73 y 64. El mejor de 12, 87 y 70. El mejor de 50, 95 y 72. El mejor de 200, 100 y 73](imagenes/C5.1_la_maldicion_del_ganador.png)

En naranja, la nota con la que ganó. En azul, lo que vale.

| | Ganó con | Vale | Inflado en |
|---|---|---|---|
| Uno cualquiera | 55 | 55 | 0 |
| El mejor de 3 | 73 | 64 | 9 puntos |
| El mejor de 12 | 87 | 70 | **17** |
| El mejor de 50 | 95 | 72 | 23 |
| El mejor de 200 | 100 | 73 | 26 |

Mira las naranjas: suben, suben, hasta el cien. Y las azules se quedan en 73. De doce candidatos a doscientos, el ganador **parece** muchísimo mejor, y es casi el mismo.

No miente nadie. Es que elegir el máximo es elegir **también la suerte**. Y cuantos más compiten, más suerte hay para elegir.

### 5.2 · Dónde te lo vas a encontrar

En todas partes. El fichaje de la temporada que luego pincha. El fondo de inversión del año. La receta que te salió de cine el día de los invitados. Y el robot de un artículo científico, que era el mejor de veinte entrenamientos, y el artículo no lo decía.

> **La nota con la que eliges no vale como nota final. Vuelve a examinar al ganador, de cero.**

Es lo que hace el hito de P5.1. Primero aprende. Y luego, cien intentos nuevos.

(¿Se cura repitiendo más? Sí, mucho. He hecho el de doce con más repeticiones. Con 10, sale inflado en 17 puntos. Con 40, en 6. Con 160, en 2. Y además se elige mejor. La maldición se alimenta de la duda.)

---

## Parte 6 · Por qué el centro

Queda la última pieza de P5.1. Te tiembla la mano. ¿A dónde apuntas en una diana?

![Tres curvas según a qué distancia del centro apuntas. Con pulso firme se mantiene en 100 hasta cerca del borde y se desploma. Con pulso normal va bajando. Con mal pulso empieza en 64 y baja poco a poco](imagenes/C5.1_apuntar_a_la_diana.png)

Mira primero la raya del **borde**. Ahí se cruzan casi las tres. Apuntando justo al borde das menos de la mitad de las veces, tengas el pulso que tengas. La mitad de los temblores te echan fuera.

- **Pulso firme**: da igual apuntar a cualquier parte de dentro. Hasta que de pronto no da igual.
- **Mal pulso**: ni en el centro estás seguro. Dos de cada tres. Pero es lo mejor que hay, y cada paso hacia el borde cuesta.

Por eso los dieciséis gestos valían tan distinto. Todos estaban en la isla el día que los probaste. Unos, en medio. Y otros, con un pie en el agua. A un gesto que aguanta sus propios errores se le llama **robusto**. Vale mucho más que uno perfecto que no perdona.

---

## Parte 7 · Y la cámara, ¿qué pinta aquí?

La nota sale de una foto. Así que **también se equivoca**. Imagina un ojo que 2 de cada 100 veces ve luz donde no la hay. No parece grave.

Haz la cuenta con 300 intentos. Aciertos buenos, 4 de cada 100: **12**. Y de los otros 288, el 2 por ciento da una luz falsa: **6**.

Tienes 18 finalistas, y **un tercio son mentira**. Con un ojo que acierta el 98 % de las veces. Pasa siempre que buscas algo raro: aunque el error sea pequeño, lo que buscas es más pequeño todavía. (Los médicos se las ven con esto en cada análisis.)

¿Se arregla? Repitiendo. Un gesto falso, repetido diez veces, no vuelve a dar luz casi nunca. **Repetir limpia a la vez la suerte del dedo y los errores del ojo.** Dos por el precio de uno.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| «4 de cada 100, luego con 25 basta» | Una de cada tres veces, nada | `1 - (1 - p) ** n` |
| Quedarse con lo que funcionó una vez | Puede valer casi cero | Repetir |
| Enseñar la nota con la que elegiste | Sale inflada | Examen nuevo |
| Comparar 0,80 con 0,85 con 10 repeticiones | Es puro ruido | Mirar la duda: ± 0,13 |

---

## Parte 9 · Lo que está simplificado

- **Los intentos son independientes**, y el timbre no cambia. Si se fuera desgastando, el valor de ayer no serviría hoy.
- **La isla no es un círculo.** En P5.1 tiene cuatro dimensiones y una forma rara. La media de los que aciertan suele caer dentro. Pero si la isla tuviera forma de **herradura**, el centro de los que están en tierra caería en el agua. Por eso `pulir` comprueba antes de cambiar.

---

## Parte 10 · Por dentro

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `AZAR.binomial(n, p, 20000)` | Tira 20.000 veces una tanda de `n` monedas que salen cara con probabilidad `p`, y cuenta las caras |
| `AZAR.choice(premio, size=…, p=p)` | Elige premios al azar, cada uno con su probabilidad |
| `diana(donde, temblor)` | Dos mil tiros temblorosos, y qué parte cae a menos de 1 del centro |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Recompensa escasa | Cuando casi todos los intentos dan 0, y no hay de qué aprender |
| Valor esperado | La suma de cada premio por su probabilidad |
| Error típico de la media | Cuánto baila una media según las veces que repites |
| Maldición del ganador | El mejor de muchos parece mejor de lo que es |
| Robusto | Que sigue funcionando aunque algo salga un poco mal |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y cuántas veces probar | Recuadro y Parte 1 |
| 3. El valor esperado | Partes 2 y 3 |
| 4. ¿Cuántas veces hay que repetir? | Parte 4 |
| 5. La maldición del ganador | Parte 5 |
| 6. Por qué el centro | Parte 6 |
| 7. Y la cámara, ¿qué pinta aquí? | Parte 7 |
| 8. Errores típicos | Parte 8 |
| 9 a 11. Simplificaciones, por dentro y palabras | Partes 9, 10 y 11 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: una cola de gente delante de un dado de gomaespuma, y enfrente, en un banco, una mujer con una libreta que hace rayas y sonríe.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** El timbre tenía una sola respuesta. En la carta de P5.2 hay un **mando** que gira, y cada vez te piden una cosa distinta: 30 grados, 55, 12. Y aparece una duda que conoces de sobra, delante de la carta de cualquier restaurante: ¿lo de siempre, o pruebo algo nuevo? Si hoy algo se te atraganta, será lo de fallarlas todas. Hazlo con dos monedas y los dedos. Cara-cara, cara-cruz, cruz-cara, cruz-cruz. ¿En cuántas de las cuatro sale alguna cara? En todas menos **una**. Pues esa «una» es la que se calcula.
