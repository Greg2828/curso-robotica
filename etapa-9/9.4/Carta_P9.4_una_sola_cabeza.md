# Carta del cuaderno P9.4

## El sacristán y el cerrajero

*Para leer antes de abrir `P9.4_una_sola_cabeza.ipynb`. Va después de la carta de C9.3.*

---

Querido nieto:

El sacristán de mi pueblo llevaba un aro colgado del cinto, con **cuarenta** llaves. Una para la sacristía. Otra para el campanario. Otra para el armario de las casullas. Sonaba como una vaca.

Las conocía todas al tacto. Pero un día cambiaron la cerradura del cementerio, y se quedó en la puerta, probando las cuarenta.

Llamaron a Zacarías, el cerrajero. Vino con un alambre.

Metió el alambre. Cerró los ojos. Hizo un gesto pequeñito, esperó, hizo otro. *Clac.*

—¿Cómo sabías cuál era? —le pregunté.

—No lo sabía. —Limpió el alambre en el pantalón—. Todas las cerraduras hacen lo mismo. Solo se mueven **de una manera**. Tú empujas un poquito, y ella te dice por dónde.

El sacristán tenía cuarenta respuestas. Zacarías tenía una **pregunta**.

Y te cuento el final, que también es de hoy. Zacarías tenía un hijo que aprendió el oficio con él. Se fue un año a la capital, a hacer cajas fuertes. Todo el día, cajas fuertes. Cuando volvió, su padre le pidió que abriera el gallinero.

No supo.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P9.1:** la mano se deja llevar, y el camino que hace le enseña por dónde va la guía.
>
> **De P5.7:** memoria de experiencia. Guardar lo antiguo, y volver a aprender de ello.
>
> **De P6.3:** practicar en muchos mundos un poco distintos, para que valga con el de verdad.
>
> **De C1.5:** la ley del muelle. Dureza, por lo que se ha estirado.

---

## Parte 1 · El muro

En esta etapa, la mano ha aprendido a abrir un cajón, una puerta y un tarro. Con **tres programas distintos**, escritos aparte. Es el sacristán. Si mañana le ponemos delante un grifo, no sabe ni por dónde empezar.

Tú no tienes una cabeza para los cajones y otra para las puertas.

> **¿Cabe todo en una sola cabeza?**

---

## Parte 2 · Cuatro caminos

Un cajón, una puerta, una manilla y una tapa parecen cosas muy distintas. Pero las cuatro hacen lo mismo. **Solo dejan ir por un camino.** Lo que cambia es la forma del camino.

La mano se puede mover de cinco maneras: hacia atrás, de lado, hacia arriba, ladearse y girar. Así que un camino es una lista de sitios. Y cada sitio, cinco números.

![Cuatro gráficas con doce ejemplos cada una. Los cajones van rectos, cada uno hacia su lado. Las puertas se curvan, a izquierda o a derecha. La manilla baja mientras va de lado. La tapa sube despacito mientras gira](imagenes/P9.4_cuatro_caminos.png)

Son dibujos de mentira, y muy sencillos. La mano no practica con cajones. Practica con **rayas**. Cientos de rayas, en su imaginación. Sin dedos ni brazo. Va atada a la raya con un muelle.

Ella **quiere** estar en un sitio, y el mecanismo solo la deja estar en otro. El muelle se estira, y eso es lo que nota la muñeca. Dureza 2, quiere estar en 15, y la dejan en 10: 2 · 5 = **10** newtons.

*(El «Tu turno 1»: `dureza * (orden - esta)`.)*

Falta el rozamiento de los dedos, el temblor del brazo y mil cosas más. Al final verás si aun así le sirven.

---

## Parte 3 · El maestro es el mecanismo

### 3.1 · Nadie le da la respuesta

La red tiene que contestar **hacia dónde tirar**. ¿Y quién le dice cuál era la respuesta buena?

Nadie. La mano tira hacia algún sitio, casi siempre mal. Y el mecanismo se mueve **por donde puede**. Ese movimiento **es** la respuesta. Tiras torcido, y el cajón te dice: «era por aquí».

Es el alambre de Zacarías.

### 3.2 · Abre, cierra, abre, cierra

Primero, sin más. Que aprenda a copiar cualquier movimiento que haya conseguido. De cada 100 cajones, abre… **cero**.

Y mira cómo está el cajón, paso a paso: 7, 0, 8, 0, 8, 0, 8, 0 milímetros.

Abre, cierra, abre, cierra. Tiene su gracia. Ha aprendido algo de verdad: por dónde va la guía. No fuerza nada. Pero ha copiado los movimientos de ida **y** los de vuelta. Sabe moverse, y no sabe **para qué**.

### 3.3 · Con metas

Hay que darle un dato más. **Qué se le pide.** Un 1, abrir. Un −1, cerrar.

Y arreglar las lecciones. Cuando la mano se aleja de donde empezó, estaba abriendo. Cuando se acerca, estaba cerrando, y para abrir habría que ir justo **al revés**. Un movimiento (1, 0) que se aleja se queda igual. Uno (−0,8, −0,6) que se acerca se da la vuelta: **(0,8, 0,6)**.

*(El «Tu turno 2»: `np.where(se_aleja, movimiento, -movimiento)`.)*

De cero a **cien**. Y abre y cierra con la **misma** red. Solo cambia un número de los catorce que le entran.

Fíjate en el truco, porque es de los buenos. Un movimiento «malo», hacia dentro, no se tira a la basura. Es una lección perfecta de cómo se **cierra**.

> **Ningún intento es un fracaso si te preguntas para qué habría servido.**

---

## Parte 4 · Cuatro cabezas, o una

Ahora, los cuatro mecanismos. Primero, **cuatro redes separadas**, cada una con lo suyo. El sacristán. Y luego **una sola**, que lo practica todo mezclado.

La única tiene que saber qué tiene delante. Se lo dice el ojo, con una ficha de cuatro números. Todos cero, menos uno. El cajón es (1, 0, 0, 0). La manilla, que es la número 2 contando desde cero, **(0, 0, 1, 0)**.

*(El «Tu turno 3»: `np.eye(4)[cual]`. `np.eye(4)` es una tabla con unos en la diagonal. Cada fila es una ficha.)*

La única **empata** con las cuatro, en todo. No ha perdido nada por saber de todo. Y ha practicado lo mismo que las cuatro juntas, ni más ni menos.

¿Y si no le dicen qué es? El cajón, la puerta y la tapa le salen casi igual. Tira un poco, y **nota**. Pero la manilla solo la abre 3 veces de cada 100. Para saber que es una manilla tendría que moverla. Y para moverla, tendría que saberlo antes.

¿Y si le **mienten**? Eso no está en el cuaderno, y me picó:

| Es… | Le dicen «cajón» | «puerta» | «manilla» | «tapa» |
|---|---|---|---|---|
| Un cajón | 100 | 100 | **0** | **0** |
| Una puerta | 100 | 100 | **0** | **0** |
| Una manilla | 54 | 68 | 100 | 46 |
| Una tapa | **0** | **0** | **0** | 100 |

Confundir un cajón con una puerta no tiene importancia. Confundirlo con una tapa lo echa todo a perder. Se pone a darle vueltas, muy segura, y ni un cajón de cada 100. Con la ficha en blanco los abría casi todos.

> **Es mejor no saber qué es algo que estar seguro de que es otra cosa.**

Con una excepción, que tiene su gracia. La **manilla**. Callándote, la abre 3 veces de cada 100. Mintiéndole, más o menos la mitad. Si no sabe nada, no se arranca. Con una mentira por lo menos tira hacia algún sitio, y entonces **nota**.

---

## Parte 5 · El hijo de Zacarías

### 5.1 · De uno en uno

Han hecho una cosa que en la vida no pasa. Practicar los cuatro **mezclados**. Lo normal es aprender de uno en uno. Hoy cajones. Mañana, puertas. El jueves, manillas.

Pues así. La misma red, un mecanismo detrás de otro. Y al acabar cada uno, examen de los cuatro:

![A la izquierda, una tabla de cuatro por cuatro. Al aprender el cajón, cien. Tras la puerta, sigue. Tras la manilla, el cajón se hunde. Tras la tapa, cajón y puerta están a cero. A la derecha, cuántos cajones abre mientras aprende lo demás: cien, cien, y cae a plomo en cuanto empieza con la manilla](imagenes/P9.4_se_le_olvida.png)

Léela de arriba abajo. Aprende el cajón: 100. Aprende la puerta, y el cajón sigue bien. Aprende la manilla… y el cajón se **hunde**. Al acabar, el cajón y la puerta están a cero.

(Cambié el orden, a ver. Lo de la tapa siempre se borra con lo que venga detrás. Y mira qué raro. Practicar manillas se lleva por delante los cajones. Pero practicar cajones casi no toca las manillas: de 100 baja a 84. El olvido no va igual en los dos sentidos.)

En **dos vueltas** de practicar manillas pasa de abrir 100 cajones a abrir 14. No se le va borrando con el tiempo, como a ti. Se lo borra lo siguiente que aprende. Se llama **olvido catastrófico**.

### 5.2 · Darle vueltas al cajón

Le preguntas a la olvidadiza hacia dónde hay que tirar de un cajón cerrado. La que lo mezcló todo dice: «hacia atrás». La olvidadiza quiere… **girarlo**. Como si fuera un tarro, que es lo último que ha aprendido.

El chico de las cajas fuertes, buscándole la rueda al gallinero.

No se ha vaciado. Es que todo lo que sabe está en los **mismos números**. Para aprender a girar tapas hay que moverlos. Y nadie estaba mirando qué pasaba mientras con los cajones.

### 5.3 · Mitad y mitad

El remedio ya lo conoces de P5.7. No tirar las lecciones viejas. Cada vez que estudia algo nuevo, mitad y mitad.

*(El «Tu turno 4»: `np.concatenate([nuevas, viejas])`. Una lista detrás de otra.)*

No se le olvida **nada**. Todo a 100. Y no le ha hecho falta guardarlo todo. Mil lecciones de cada mecanismo, de más de un millón.

¿Harían falta mil? Probé con menos:

| Guarda de cada mecanismo… | Al final, cajón, puerta, manilla y tapa |
|---|---|
| Nada | 0, 0, 100, 100 |
| 10 lecciones | 34, 100, 100, 100 |
| **30** | **97, 100, 100, 100** |
| 100 | 99, 100, 100, 100 |
| 1.000 | 100, 100, 100, 100 |

(Probé dos veces cada fila. Esta es la que salió peor.)

**Treinta.** De más de un millón. Cabrían en una servilleta. Con diez se la juega: una vez los abrió todos, y la otra se quedó en 34.

No hace falta acordarse de todo. Hace falta no dejar de **mirarlo**, aunque sea poquito.

Es lo que haces tú cuando repasas el tema 1 mientras estudias el 5. Y se cree que el cerebro hace algo parecido por la noche. Mientras duermes, vuelve a pasar cosas del día, y las mezcla con lo que ya sabías.

> **Buen sitio para parar.** El mecanismo enseña el camino. Un número dice qué se le pide. Todo cabe en una cabeza. Y si no repasa, lo nuevo se lleva lo viejo.

---

## Parte 6 · La mente del robot: ¿cuatro cajones en la cabeza?

La red lleva dentro 64 neuronas en la última capa. ¿Tendrá unas para los cajones y otras para las puertas?

Se le enseñan muchas situaciones, y se apunta qué hacen sus neuronas. Sesenta y cuatro números no se pueden dibujar. Se resumen en dos:

![Un mapa de puntos de cuatro colores. Los del cajón y los de la puerta caen unos encima de otros. Los de la manilla y los de la tapa forman grupos aparte. De cada color hay dos grupos](imagenes/P9.4_por_dentro.png)

Busca el cajón y la puerta. Caen **en el mismo sitio**.

Nadie le ha dicho que se parezcan. Lo ha descubierto ella. En los dos hay que tirar hacia atrás y dejarse llevar. Por eso, en la tabla de antes, con solo cajones ya abría 100 puertas de cada 100. **Sin haber visto ninguna.**

(Y hay dos grupos de cada color. Son abrir y cerrar.)

De las 64 neuronas, 24 trabajan con **los cuatro** mecanismos. Solo 8 son de uno solo. No hay un cajón en la cabeza para cada cosa. Está todo encima de todo. Eso le permite **aprovechar** lo que sabe. Y es también lo que hace que se le **borre**.

Son las dos caras de lo mismo. En la carta de C9.4 está mi manta.

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Que un cajón y una puerta son casi lo mismo. Y que una manilla y una tapa, no |
| ¿Qué cree que pasará? | Que el mecanismo seguirá yendo por donde se ha movido |
| ¿De qué duda? | No lo dice. Si le mientes con la ficha, se lo cree |
| ¿Qué mira? | Qué tiene delante, una vez. Luego solo nota la fuerza y hacia dónde se mueve |
| ¿Dónde lo tiene guardado? | En unos 5.400 números, los mismos para todo |

---

## Parte 7 · Ahora, de verdad

### 7.1 · Con dedos

Bueno, de verdad no. En el simulador. Con su brazo, sus dedos y sus rozamientos. Pero esta red **nunca ha estado aquí**. Todo lo que sabe lo ha aprendido imaginando rayas.

Se le dice lo de siempre. Si pesa, más despacio. Hasta 12 newtons, el paso entero, 5 milímetros. Con 24, la mitad: **2,5**.

*(El «Tu turno 5»: `5 * min(1, 12 / fuerza)`.)*

![Cuatro fotos del brazo con la mano puesta en un cajón, en una puerta, en una manilla y en la tapa de un tarro](imagenes/P9.4_de_verdad.png)

Y funciona. Una red que solo había visto rayas mueve una mano con dieciséis motores, y abre las cuatro cosas.

¿Por qué le sirven unas rayas? Porque no se ha aprendido **un** camino. Ha aprendido a preguntarse, en cada paso, por dónde le dejan ir. Es una pregunta. Y las preguntas valen aquí y allí.

### 7.2 · Lo que no han conseguido

El cuaderno lo dice claro. Cerrar la **tapa** le sale mal 6 veces de 15: a medio camino hace demasiada fuerza, y «no sabemos bien por qué». Y la **puerta** se le queda entornada a un centímetro, porque ahí topa el pestillo, y tendría que girar la manilla a la vez. Por eso el hito pide abrir con la mano, y cerrar solo en la imaginación.

---

## Parte 8 · Dónde está hoy el aprendizaje

En los números de la red, y todos juntos. No se puede señalar cuáles son «los del cajón».

La respuesta buena no la ha puesto nadie. La ha dado cada mecanismo, al moverse. Lo que sí hemos puesto nosotros es la **manera de preguntar**: cinco maneras de moverse, una orden de abrir o cerrar, y el repaso.

**¿Y una persona?** Quien sabe abrir cajones abre también puertas correderas, persianas y maletas, sin que nadie le enseñe.

**Dónde falla la comparación.** Tú no te olvidas de golpe de las cerraduras de tu casa por un año fuera. (El hijo de Zacarías tampoco, la verdad. Le salió a la segunda. Estaba nervioso.) A ella sí se le borra, en dos vueltas. Cómo lo evita el cerebro es una pregunta **todavía abierta**.

---

## Parte 9 · El hito

**Una sola red, tan buena como las cuatro separadas.** Mil mecanismos imaginados de cada, para abrir y para cerrar, sin quedarse más de 5 puntos por debajo en **ninguno**. La que aprendió de uno en uno, repasando, abriendo por lo menos 80. Y con la mano, 16 de 20.

Lo de «en ninguno» es el «Tu turno 6». Una saca 99 y 94. Las otras, 90 y 100. De media gana la primera, 96,5 contra 95. Pero en la segunda cosa se queda 6 por debajo. No vale.

*(`np.all(una >= otras - 5)`. `np.all` pide que sean **todas**.)*

> **Una media buena puede esconder algo que ha dejado de saber hacer.**

En el cuaderno, 20 de 20 con la mano.

| Línea | Cómo leerla |
|---|---|
| `np.linalg.svd(…)` | Busca los dos ejes en los que más se separan los puntos, para poder dibujarlos |
| `sabia * np.where(np.arange(14) == 12, -1, 1)` | Cambia de signo solo el dato número 12: lo que se le pide |
| `libreta or None` | Si la libreta está vacía, es como no tener nada que repasar |
| `(junta + [...])[-6:]` | Añade lo último, y se queda con las seis últimas vueltas |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `Imaginados(cuales, azar)` | Muchos mecanismos de mentira a la vez, cada uno con su camino, su roce y su dureza |
| `montar_mecanismo(cual)` | Monta el puesto con ese mecanismo, en el simulador |
| `agarrar(azar)` | Pone uno cualquiera y lo agarra |
| `mandar(orden)` | Lleva la mano a esos cinco números, contados desde donde agarró |
| `donde_y_fuerza(azar)` | Dónde está la mano, y qué fuerza nota |

| Qué ves | Qué pasa |
|---|---|
| Abre 0 cajones después del ejercicio 2 | Va y viene, o hace lo contrario. En `hacia_abrir`, el menos va cuando **no** se aleja |
| La red única va mal en todo | Repasa `ficha_de` |
| Con repaso también se olvida | En `mezclar` tienen que entrar las nuevas **y** las viejas |
| Con la mano se pasa de fuerza | En `cuanto_avanza`, a más fuerza, paso más corto |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Aprender con metas, *goal-conditioned* | Que lo que se le pide sea un dato más |
| Aprender varias tareas, *multi-task learning* | Una sola red para todas |
| Olvido catastrófico, *catastrophic forgetting* | Al aprender lo nuevo, lo viejo se borra de golpe |
| Repaso, *rehearsal* | Mezclar lecciones viejas con las nuevas |

Que la orden sea un dato más vuelve en 10.8, donde la orden será **una frase**. Y repasar para no olvidar, siempre que un robot aprenda algo después de estar trabajando.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Cuatro caminos | Partes 1 y 2 |
| 3. El maestro es el mecanismo | Parte 3 |
| 4. Cuatro cabezas, o una | Parte 4 |
| 5. Olvidar | Parte 5 |
| 6. La mente del robot | Parte 6 |
| 7. Lo que ve la mano: ahora, de verdad | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 9.4 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y seis «Tu turno». El cuaderno propone partirlo al final del apartado 4.

La imagen para llevarte: un hombre con cuarenta llaves, y otro con un alambre y los ojos cerrados.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** El sacristán le compró el alambre. Nunca consiguió abrir nada con él. En la carta de C9.4 dormimos dos en una cama. Si hoy algo se te resiste, será por qué basta con rayas. Coge una caja que no hayas abierto nunca, de esas de los regalos. No busques las instrucciones. Empuja un poquito, y espera a que te lo diga.
