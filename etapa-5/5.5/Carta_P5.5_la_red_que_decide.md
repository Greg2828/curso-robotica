# Carta del cuaderno P5.5

## El dedal

*Para leer antes de abrir `P5.5_la_red_que_decide.ipynb`. Va después de la carta de C5.4.*

---

Querido nieto:

Las tardes de lluvia, mi madre escondía el dedal. Uno de nosotros salía al pasillo, y ella lo metía en algún sitio de la cocina. Entrabas, y te ponían a buscar. Y nadie te decía dónde estaba. Solo te decían cómo ibas.

«Frío.» «Frío.» «Templado.» «¡Caliente, caliente!»

Fíjate en qué clase de ayuda es esa. No te dice qué hacer. No te dice «abre el segundo cajón». Te dice **qué tal ha sido lo que acabas de hacer**. Y si te quedas quieto en medio de la cocina, no te dice nada. Hay que moverse para que hablen.

Había además una cosa muy mala. Dabas cinco pasos, y gritaban «¡caliente!». ¿Y cuál de los cinco había sido el bueno? El último, no necesariamente. A lo mejor fue el segundo, cuando te apartaste de la ventana.

Mi hermano, que era listo, encontraba el dedal siempre antes que yo. Hoy he entendido cómo lo hacía. Y es como va a aprender la mano.

En la carta de C5.4 nos despedimos de las casillas. Volvemos a la mesa de verdad, con sus milímetros. Y la que decide es una **red**. La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P3.5:** una red son capas de multiplicar por unos mandos, sumar y doblar. Aprende repartiendo la culpa del error hacia atrás, con `backward`.
>
> **De P5.3:** la mesa de cristal, los seis números del estado y las 25 decisiones de cada intento.
>
> **De C5.4:** un premio que tarda se derrite. Gamma dice cuánto.
>
> **De P5.2:** quien no explora se queda con lo primero que sabía hacer.

---

## Parte 1 · El muro

Mira lo que tenemos, cada cosa por su lado:

- En la **etapa 3**, una red aprendía de maravilla. Pero alguien le daba la **respuesta correcta**: «en esta foto, la yema está aquí».
- En **P5.1**, la mano aprendía sin respuestas, solo con notas. Pero era **un** gesto, siempre el mismo.
- En **P5.4** decidía a cada paso. Pero sobre 240 casillas contadas.

Hoy queremos las tres cosas juntas. Una red, sin respuestas, que decida a cada paso, en una mesa donde nada se repite nunca.

Y el muro es este. A una red se la entrena con un error. El error es la distancia entre lo que dijo y la respuesta correcta. ¿Y si no hay respuesta correcta? Nadie sabe cuál era. Ni la mano, ni el cuaderno, ni yo.

> **¿Cómo se corrige a alguien cuando no sabes qué tendría que haber hecho?**

---

## Parte 2 · Una red al mando

Entran los seis números de P5.3: del cubo a la yema, del cubo a la meta, y dónde está el cubo. Salen **dos**: cuánto mover el dedo hacia delante, y cuánto hacia el lado.

A lo que decide qué hacer en cada situación se lo llama **política**. No tiene que ver con los partidos. En P5.3, la política era una regla que escribiste tú. En P5.4, «ve a la vecina que más valga». Hoy es una red con **1.346 mandos**.

Y recién nacida no sabe nada. Se le han puesto los mandos del final casi a cero, adrede, para que no salga con manías. ¿Qué hace? Nada. Se queda ahí. El cubo acaba a 20,5 milímetros de la meta, que es donde empezó.

### El listón

Antes de entrenar, el cuaderno hace algo que es de persona honrada. Se pregunta: ¿cuánto se consigue **sin mirar**? Una mano que repite siempre el mismo gesto, empuja recto y ya, algo acerca el cubo. Probaron 49 gestos fijos. El mejor deja el cubo a **14,2** milímetros.

Ese es el listón. Si nuestra red no baja de 14,2, no ha aprendido a decidir. Ha aprendido **un gesto**. Será como el que contesta «bien, ¿y tú?» sin haber oído la pregunta.

---

## Parte 3 · Moverse para que hablen

Si la mano hace siempre justo lo que propone la red, nunca sabrá si había algo mejor. Así que hace lo propuesto, **más un poco de azar**.

Con un atrevimiento de 0,25: si la idea es 0,5 y el dado dice 2, hace 0,5 + 0,25 × 2 = **1**.

*(El «Tu turno 1» es esa cuenta.)*

![Una nube de puntos grises alrededor de un punto rojo. El rojo es la idea de la red. Los grises, lo que la mano hace de verdad](imagenes/P5.5_la_idea_y_la_nube.png)

El punto rojo es lo que la red **piensa**. Los grises, lo que la mano **hace**. Cada punto gris es una pregunta: *¿y si en vez de esto, esto otro?* Es el paso que das en la cocina para ver si gritan.

---

## Parte 4 · ¿Cuál de los cinco pasos fue?

### 4.1 · El que marca y el que da el pase

Un intento son 25 decisiones, y 25 premios. El cubo llega a la meta en la decisión 18. ¿De quién es el mérito?

De la 18, algo. Pero la que puso el dedo **detrás** del cubo fue la 4. Y ese día la 4 no se llevó ningún premio. Es el que da el pase. Si solo aplaudes al que marca, en un mes nadie pasa la pelota.

La solución la tienes de C5.4. A cada decisión se le apunta **todo lo que vino después**, derretido. ¿Y lo que vino antes? Nada. De lo de antes no pudo tener la culpa.

### 4.2 · De atrás hacia delante

Se calcula empezando por el final, porque así cada una solo tiene que mirar a la siguiente. (La cola del pescado, otra vez.) Con premios 0, 0 y 100, y paciencia 0,95:

```text
la última     100
la de antes     0 + 0,95 × 100 = 95
la primera      0 + 0,95 × 95  = 90,25
```

*(El «Tu turno 2» es esa línea. El premio de ese paso, más la paciencia por la nota de la siguiente, que está guardada en `despues`.)*

![Diez decisiones. En gris, el premio de cada una: cero en las tres primeras, algo negativo en la cuarta, y buenos en la sexta, la séptima y la octava. En verde, la nota: alta ya desde la primera, y cero en las dos últimas](imagenes/P5.5_de_quien_es_el_merito.png)

Mira la **cuarta**. Su premio fue malo: alejó el cubo. Y tiene una nota estupenda, un 0,99. Porque justo detrás vino todo lo bueno. A lo mejor hubo que apartar el cubo un poco para poder colocarse. Yo no lo sé, y la mano tampoco. Pero la nota le da el beneficio de la duda.

¿Y si de verdad fue una torpeza? Entonces saldrá mal otras veces, en otros intentos, y la media lo dirá.

---

## Parte 5 · Acercarse o alejarse

### 5.1 · Una multiplicación

Y ahora, el muro. No sabemos la respuesta correcta. Sabemos dos cosas: **lo que probó**, y **la nota que sacó**.

Pues con eso:

- Si la nota fue **buena**, que la red se acerque a lo que probó. Como si aquello fuera la respuesta correcta.
- Si fue **mala**, que se aleje.
- Si fue **cero**, que ni caso.

¿Tres casos, tres programas? No. **Una multiplicación.** Coges el error de toda la vida, la distancia entre lo que dice la red y lo que se probó. Y lo multiplicas por la nota.

La red, ya lo sabes, siempre intenta bajar el error. Si la nota es +1, bajar el error es acercarse. Si es −1, el error está puesto del revés, y para bajarlo tiene que **alejarse**. Y si es 0, no hay nada que bajar.

### 5.2 · A mano

Dos decisiones. La red estaba a distancia 1 y a distancia 2 de lo que probó. Las notas, 3 y −1:

```text
1 × 3 = 3        2 × −1 = −2        media = (3 − 2) / 2 = 0,5
```

*(El «Tu turno 3» es eso: las dos listas multiplicadas, y la media.)*

Y luego el cuaderno te lo deja ver con una red de juguete que solo tiene **una** idea, el 0. La mano prueba el 0,5:

| Probó 0,5, y sacó un… | La idea pasa de 0 a… |
|---|---|
| +1 | **0,1** |
| 0 | 0 |
| −1 | **−0,1** |

Con la misma prueba, la nota decide si la idea va hacia ella o huye.

Este truco se llama **gradiente de política**. Mi hermano, en la cocina, hacía eso. No se preguntaba dónde estaba el dedal. Se preguntaba: «Lo último que he hecho, ¿lo repito o lo deshago?».

> **No hace falta saber cuál era la respuesta buena. Basta con probar cosas parecidas a lo que harías, y fijarse en cuáles salieron mejor.**

### 5.3 · Un respiro

> **Buen sitio para parar.** La red propone, y la mano hace algo parecido. A cada decisión se le apunta lo que vino después. Y una sola multiplicación hace que se acerque a lo bueno y huya de lo malo.
>
> Por qué eso funciona, y no solo parece razonable, es la carta de C5.5. Ahora toca practicar.

---

## Parte 6 · Tres mil doscientos intentos

### 6.1 · Usar y tirar

Cada **tanda** son 32 manos haciendo un intento a la vez. 800 decisiones. Con ellas se corrige la red. Y luego **se tiran**. Y a por otra tanda.

¿Por qué tirarlas, si han costado tanto? Porque dicen qué tal salían las cosas *cerca de lo que la red pensaba entonces*. En cuanto cambia de idea, ya no hablan de ella. Es como seguir oyendo el «¡caliente!» de cuando estabas junto al fregadero, estando ya en la despensa. Es un derroche, y arreglarlo nos ocupará los temas 5.6 y 5.7.

*(El «Tu turno 4» es una llamada: que las manos se muevan. Pero cuidado con lo que les das. Tienen que hacer la `accion`, con su azar, y no la `idea`. Si les das la idea, nadie se mueve, y nadie grita.)*

### 6.2 · Primero, peor

![Cien tandas. Las primeras quedan por debajo de cero. A partir de la quinta sube deprisa, y se frena hacia la 60, algo por encima de un centímetro](imagenes/P5.5_tres_mil_intentos.png)

Mira el principio. En la cuarta tanda, los cubos acaban medio centímetro **más lejos** que al empezar. Los primeros empujones salen torcidos. Si juzgaras a esta mano en la tanda cuatro, la mandabas a casa. Y es justo después cuando arranca.

Le hice un examen a mitad de camino, varias veces:

| Tras… | Se queda a | Si la meta está 10 mm más adelante, empuja… | Si está 10 mm más a un lado… |
|---|---|---|---|
| 5 tandas | 20,5 mm | 1 mm más | nada |
| 10 | 16,8 | 4 | nada |
| 20 | 13,1 | 7,5 | nada |
| 30 | 9,9 | 8 | nada |
| 50 | 7,3 | 8,5 | 2 |
| 100 | 5,5 | 10,7 | 4,4 |

¿Ves el orden? Primero aprende a **empujar**. Luego, a empujar **lo justo**. Y solo al final, y a medias, a **apuntar**. Nadie le ha puesto ese programa de estudios. Sale solo, porque lo que más premio da se aprende antes.

Al acabar, el cuaderno te dirá que se queda a unos **5 milímetros**, y que 159 de 200 intentos acaban a menos de un centímetro. (Tus cifras bailarán.) Muy por debajo del listón de 14,2. Un gesto fijo no llega ahí.

![Ocho fotos de un intento. El dedo sale casi rozando el cubo, lo empuja, y en la cuarta decisión ya está junto a la meta. Después, el dedo se retira y se aparta a un lado](imagenes/P5.5_un_intento.png)

En la cuarta decisión ya ha terminado. Y fíjate en lo que hace después: **se aparta**. Nadie se lo pidió. Pero si el dedo se queda encima, cada temblor empuja el cubo, y eso resta.

---

## Parte 7 · Verle la política

A una red se le puede preguntar todo. Ponemos el cubo en medio, y preguntamos: *si la yema estuviera aquí, ¿hacia dónde la moverías?* ¿Y aquí? ¿Y aquí?

![Cuatro mapas de flechas alrededor del cubo. En la recién nacida no hay flechas. En la entrenada, con la meta delante, todas apuntan hacia delante. Con la meta a un lado, se inclinan hacia ese lado. Con el cubo ya en la meta, son cortas y cada una va por su sitio](imagenes/P5.5_verle_la_politica.png)

Al nacer, nada. Después, flechas, y **cambian con la meta**. Si está a un lado, se inclinan hacia allí. Eso es decidir mirando.

Ahora mira lo que **no** sabe. En el segundo mapa, arriba, por delante del cubo. Ahí el dedo tendría que dar media vuelta. Y las flechas dicen: ¡adelante! ¿Es tonta? No. Es que **nunca ha estado ahí**. El dedo siempre sale de detrás.

Y aun así contesta. Con la misma seguridad con la que contesta lo que sabe. Acuérdate de esto cuando te las veas con una red, sea la que sea: no distingue lo que ha practicado de lo que se inventa. No te avisa. No tartamudea.

---

## Parte 8 · Lo que ve la mano

Ha practicado con los números exactos del simulador. ¿Y si decide con lo que ve su ojo, una foto antes de cada decisión?

| | Se queda a | A menos de 1 cm |
|---|---|---|
| Con los números del simulador | 4,3 mm | 34 de 40 |
| Con el ojo | 3,8 mm | 32 de 40 |

Igual, en la práctica. El ojo falla algo más de medio milímetro, y como vuelve a mirar cada vez, el error de una foto lo arregla la siguiente.

Es una noticia estupenda, y te digo por qué. Practicar con fotos es lentísimo. Practicar sin ellas, un suspiro. Pues **se practica sin fotos, y se trabaja con el ojo**. Con una condición: que el ojo dé los mismos seis números.

---

## Parte 9 · La mente del robot

El cuaderno cría aquí a unas cuantas hermanas, iguales en todo menos en una cosa:

| | Se queda a | A menos de 1 cm |
|---|---|---|
| Tal cual | 4,8 mm | 159 de 200 |
| Mintiéndole sobre la meta | 29,1 | 7 |
| Una hermana **impaciente**, que solo cuenta el premio de cada momento | 10,2 | 98 |
| Una hermana con más del doble de **atrevimiento** | 13,8 | 61 |
| Una hermana que practicó saliendo 9 mm **más lejos** | 21,1 | **1** |

**1. ¿Qué percibe, y qué se le escapa?**

Los seis números. Le mientes sobre la meta, y falla seis veces más. Eso prueba dos cosas: que la mira, y que se la **cree**.

Quise ir más lejos, y crié hermanas **tapándoles** alguno de los números desde que nacieron. Tres de cada:

| Nunca pudo ver… | Se quedan a | A menos de 1 cm |
|---|---|---|
| (nada tapado) | 5,5 · 7,0 · 6,5 mm | 158 · 137 · 157 |
| dónde está **la meta** | 9,4 · 10,5 · 10,1 | 105 · 96 · 98 |
| dónde está **su propia yema** | 5,8 · 8,0 · 6,3 | 154 · 125 · 154 |

Dos cosas me dejaron pensando. La primera: sin saber dónde tiene el dedo se apaña **casi igual**. Es lógico, si lo piensas: siempre sale del mismo sitio. No le hace falta mirarse la mano.

La segunda es una advertencia. La que no ve la meta se queda a 10 milímetros. ¡Y el listón era 14,2! O sea, que **se puede pasar el listón sin mirar la meta**. ¿Cómo? Mira el cubo, y lo lleva siempre al centro de la zona donde suelen estar las metas. Pasar un listón demuestra que has pasado ese listón. Nada más.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que siempre estará detrás del cubo. Nunca ha estado en otro sitio.

**3. ¿Cómo decide?**

Hacia delante, con una puntería estupenda: si la meta está 10 milímetros más allá, lleva el cubo unos 10 más allá. De lado, menos de la mitad. Empujar recto es fácil. Para llevarlo de lado hay que apoyarse en una esquina sin que se escurra.

El cuaderno dice que eso «no le ha dado tiempo a aprenderlo». Me lo pregunté, y le di tiempo. El **triple**: 300 tandas. ¿Y sabes qué? De lado pasó de 4,4 a 4,9. Casi nada. Así que tiempo, lo que se dice tiempo, no es lo que le falta. Lo que le falta es sacarle más jugo a cada intento. En P5.6, con la misma mesa y los mismos 1.346 mandos, verás que llega a casi 8.

**4. ¿Qué ha cambiado dentro al aprender?**

Los mandos. Y según **cómo** practicó. Mira a la impaciente. Empuja recto igual de bien. De lado, no corrige nada. ¿Por qué? Porque empujar da premio **ya**. Colocar el dedo un poco de lado, para que el cubo gire luego, en ese momento no da nada. Y ella solo cuenta lo de ese momento. Nunca aplaude al que da el pase.

La atrevida no pasa del listón. No es mejor que un gesto fijo. El cuaderno supone que con tanto azar encima el dedo resbala haga lo que haga, y que ninguna corrección fina se nota. Lo miré de esta manera: cogí a la hermana **buena**, y le puse en el examen el mismo azar que a la atrevida. Pasó de 5,5 a 20,8 milímetros. Sabe hacerlo, y no puede demostrarlo. Es como aprender a enhebrar una aguja montado en un carro. Entre tanto bache, lo que haces bien y lo que haces mal sacan casi la misma nota.

**5. ¿Qué ayuda necesita ahora?**

La última hermana es la que más enseña. Salía solo **nueve milímetros** más lejos. Y acabó sin tocar el cubo jamás.

¿Qué le pasó? Sus primeros roces salieron mal, como los de todas. La nota dijo: «eso no». Y aprendió a no acercarse. Y desde allí ya no hay premio ni castigo. Solo silencio. Nadie grita «frío», ni «caliente». **Nada la va a sacar.**

¿Mala suerte? El cuaderno lo probó con dos semillas, y le pasó a una. Yo, con nueve. Les pasó a **cuatro**. Las otras cinco aprendieron, y alguna muy bien: 162 de 200. La misma receta y el mismo sitio de salida. Unas llegan, y otras se quedan mirando el cubo de lejos para siempre. Saliendo de cerca, en cambio, no se ha quedado ninguna.

**Por dónde se empieza a practicar** es una ayuda enorme. Y se la has dado tú, colocándole el dedo.

---

## Parte 10 · Dónde está hoy el aprendizaje

En los 1.346 mandos, y en ningún otro sitio. No hay tabla de saltos: no sabe **qué pasará** si empuja. No hay valores: no sabe **cuánto vale** estar donde está. Solo tiene **costumbres**. Es como preguntarle a tu abuela cuánta sal lleva el arroz. «La que pida.» Sabe hacerlo, y no sabe explicarlo.

**¿Y un bebé?** Una investigadora, Esther Thelen, siguió semana a semana a cuatro bebés que empezaban a alcanzar juguetes, con tres o cuatro meses. Cada uno partía de los movimientos que **ya hacía**. Uno agitaba los brazos como un molino, y tuvo que aprender a frenarlos. Otro casi no los movía, y tuvo que aprender a lanzarlos. A ninguno le dieron la respuesta correcta. Probaban cerca de lo suyo, y se quedaban con lo que acercaba la mano al juguete.

**Dónde falla la comparación.** Nuestra mano ha tenido 32 cuerpos practicando a la vez, y una nota en centímetros a cada paso. Un bebé tiene un cuerpo, y la nota se la pone él. Y le basta con muchísimos menos intentos.

---

## Parte 11 · El hito

**Mejora visible en cinco entrenamientos distintos.** Cinco redes que nacen distintas, y practican con cubos distintos. Que mejore una puede ser suerte. Que mejoren las cinco, no. Y no basta con «algo mejor que nada». **Cada una** tiene que pasar el listón de la que no mira:

```text
entrenamiento      1      2      3      4      5
acaba a (mm)      8,4    4,9    6,1   10,0    5,7        el listón: 14,2
```

Las cinco pasan. (Aunque la cuarta, con sus 10, no sé yo si mira mucho la meta. Acuérdate de la hermana que no podía verla.) Y fíjate en lo distintas que salen: de 4,9 a 10. Con la misma receta. Las redes son como los hijos. En 5.8 aprenderemos a compararlas con honradez.

| Línea | Cómo leerla |
|---|---|
| `politica(red)(estado)` | `politica(red)` devuelve una función, y los segundos paréntesis la usan |
| `estado[None]` | Convierte una lista de 6 números en una tabla de 1 fila y 6 columnas |
| `np.concatenate(cosa)` | Junta las 25 tablas de una tanda en una sola, de 800 filas |
| `.chunk(4)` | Reparte en cuatro trozos |
| `np.polyfit(x, y, 1)[0]` | La inclinación de la recta: cuánto sube `y` por cada unidad de `x` |

---

## Parte 12 · Por dentro: lo nuevo del taller

De consulta. Lo nuevo es el bloque de las manos.

| Orden | Qué hace |
|---|---|
| `Manos(32, semilla)` | 32 mesas de cristal, cada una con su cubo y su meta |
| `manos.empezar(cuales)` | Prepara un intento nuevo en esas mesas |
| `manos.estado()` | Una tabla. Una fila por mano, y los seis números en columnas |
| `manos.mover(acciones)` | Todas dan un paso a la vez. Devuelve los centímetros que se ha acercado cada cubo |
| `examen(decidir)` | 200 intentos nuevos, sin azar en las decisiones |

La herramienta que reparte las mesas entre los núcleos del procesador es de MuJoCo, y se llama `rollout`. Por eso 3.200 intentos caben en medio minuto. En una mesa de verdad serían días.

---

## Parte 13 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Empeora cuanto más practica | El error lleva el signo al revés |
| No cambia nada | `mover` recibe `idea` en vez de `accion`, o el atrevimiento se ha quedado a cero |
| Un entrenamiento va mucho peor que otro | En este método es normal. Por eso el hito son cinco |

---

## Parte 14 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Política | La manera de decidir: qué hacer en cada situación |
| Gradiente de política | Acercar la red a lo que probó si salió bien, y alejarla si salió mal |
| Tanda | Los intentos que se hacen antes de corregir la red |

La política como red se queda para casi todo lo que falta de curso. El error con nota, en el 5.6, dentro de PPO. Y la manera de no tirar los datos, en el 5.7.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y una red al mando | Recuadro y Partes 1 y 2 |
| 3. Atreverse a hacer otra cosa | Parte 3 |
| 4. ¿De quién es el mérito? | Parte 4 |
| 5. Acercarse o alejarse | Parte 5 |
| 6. Practicar | Parte 6 |
| 7. Verle la política | Parte 7 |
| 8. Lo que ve la mano | Parte 8 |
| 9. La mente del robot | Parte 9 |
| 10. Dónde está el aprendizaje | Parte 10 |
| 11. Hito 5.5 | Parte 11 |
| 12 a 14. Por dentro, problemas y palabras | Partes 12, 13 y 14 |

Hora y media, y cuatro «Tu turno». El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: un crío en medio de una cocina, con la mano estirada. Da un paso que no sabe si es bueno. Y escucha.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** ¿Te has quedado con la mosca detrás de la oreja? Haces bien. «Multiplica por la nota» suena razonable, y muchas cosas razonables no funcionan. En la carta de C5.5 subimos a un tejado, a girar una antena sin ver la televisión, y esa multiplicación dará la pendiente **exacta** de una montaña que nadie ha visto. Si hoy algo se te resiste, será por qué una nota mala aleja. Piensa en un cuenco, y en una canica que rueda al fondo. Con nota mala, alguien le ha dado la vuelta al cuenco.
