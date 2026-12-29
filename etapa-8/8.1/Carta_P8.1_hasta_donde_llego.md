# Carta del cuaderno P8.1

## El tarro de las galletas

*Para leer antes de abrir `P8.1_hasta_donde_llego.ipynb`. Va después de la carta de C7.8, y abre la etapa 8.*

---

Querido nieto:

Mi madre guardaba las galletas en lo alto de la alacena. No era un secreto. Era un reto.

Yo tenía seis años, y un verano entero por delante.

Desde el suelo, de puntillas, no llegaba. Desde la silla, sí, pero solo por la izquierda: por la derecha me estorbaba la puerta. Subido a la encimera, también, metiendo el brazo por detrás de los vasos. Por ahí se podía. Pero el codo tiraba los vasos.

En agosto ya no probaba. **Miraba** el tarro, y sabía. Si estaba al fondo, no. Si estaba en la esquina, por la silla. Nadie me había medido el brazo. Lo que tenía yo en la cabeza era un mapa de la alacena, hecho a base de estirarme.

Y al verano siguiente pasó una cosa buenísima. Fui a coger el tarro del fondo, de los que «no». Y **llegué**. Había crecido cuatro dedos, y mi mapa no se había enterado.

Hoy, tu mano deja de flotar. Tiene brazo. Y lo primero que hace es lo que hice yo: estirarse, y aprender hasta dónde llega.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P3.7:** para llevar la yema a un sitio hace falta una tabla: cuánto se mueve la yema con cada motor.
>
> **De C6.6:** entre 350 grados y 10 grados hay 20. Por el camino corto.
>
> **De P7.5:** de un píxel a la mesa se va saliendo del ojo en esa dirección, y andando hasta la altura cero.

---

## Parte 1 · El muro

Hasta ahora la mano flotaba. Una muñeca invisible la llevaba a donde hiciera falta. Se acabó.

Desde hoy va atornillada a un **UR5e**. Es uno de los brazos que más verás en fábricas. Seis motores, veinte kilos, y carga hasta cinco.

Tener brazo es una ventaja. Y también es un **límite**.

> **¿A qué sitios llego? ¿Y cómo lo sé sin moverme?**

---

## Parte 2 · Seis motores

El cuaderno los gira de uno en uno, 40 grados, y les hace una foto:

![Seis fotos del brazo, cada una con un motor girado cuarenta grados. Con los tres primeros la mano se va lejos. Con los tres de la muñeca se queda casi en el mismo sitio y cambia hacia dónde mira](imagenes/P8.1_seis_motores.png)

¿Y con **un** solo grado de cada uno?

| Motor | La mano se mueve |
|---|---|
| Base | 8,8 mm |
| Hombro | 8,3 mm |
| Codo | 9,6 mm |
| Muñeca 1 | 3,7 mm |
| Muñeca 2 | 3,5 mm |
| Muñeca 3 | 0,5 mm |

Se parten en dos equipos. Los tres primeros son los del **viaje**. Los tres de la muñeca apenas mueven la mano de sitio, pero la **giran**.

Tú haces lo mismo. Llevas la mano a la puerta con el hombro y el codo. Y metes la llave con la muñeca.

Quédate con la cifra. Un grado, casi **un centímetro**. Cuanto más largo es el brazo, más se paga cada error.

---

## Parte 3 · Llevar la mano a un sitio

Le pedimos una **meta**. El hueco de la mano en un punto de la mesa, a 85 milímetros de alto, con los dedos tumbados y la palma mirando hacia un lado. Son seis cosas: tres de sitio y tres de giro. Y hay seis motores. **Justo**.

La receta es la de P3.7. Mira cuánto **falta**. Mira la **tabla de cambios**. Resuelve qué mezcla de los seis motores tapa lo que falta. Da el paso, y repite.

Con una diferencia. De un salto puede pedir una barbaridad. La tabla vale para movimientos pequeños, y si la mano está lejos, la cuenta sale disparada. Así que se le pone un tope: 20 grados por motor en cada paso.

*(El «Tu turno 1»: `np.clip(np.linalg.lstsq(tabla, falta, rcond=None)[0], -20, 20)`. El corrector pide −90 en uno de los motores, y tiene que salir −20.)*

![A la izquierda, el brazo con la mano sobre la mesa. A la derecha, lo que ve la mano desde su ojo](imagenes/P8.1_ha_llegado.png)

Ha llegado. A menos de un milímetro y de un grado.

Eso se llama **cinemática inversa**. De dónde quieres la mano, a qué ángulos necesitas. Suena a cosa de la NASA. La hiciste con un dedo en la etapa 3, y vale igual para un brazo de veinte kilos.

---

## Parte 4 · Ocho maneras de llegar

### 4.1 · El codo

Pon la mano plana en la mesa, y no la muevas. ¿Puedes mover el codo? Sí. Arriba y abajo. La mano está en el mismo sitio. El brazo, no.

El cuaderno busca **todas** las posturas para una meta. Sale desde 60 posturas al azar, y se queda con las que lleguen y sean distintas.

¿Cuándo son la misma? Cuando **ningún** motor se diferencia en más de 3 grados. Por el camino corto, que 179 y −180 están al lado:

*(El «Tu turno 2»: `np.abs((a - b + 180) % 360 - 180).max() < 3`. El `.max()` mira el peor de los seis. Si el peor vale, valen todos.)*

![Ocho fotos del brazo con la mano exactamente en el mismo sitio. En seis, el brazo atraviesa la mesa. En dos, no](imagenes/P8.1_ocho_posturas.png)

**Ocho**. Y en las ocho, la mano está exactamente igual.

Pero seis no sirven. Meten el brazo dentro de la mesa. Quedan dos.

Es mi codo tirando los vasos. Que la mano pueda estar en un sitio no quiere decir que el brazo **quepa**.

(¿Por qué justo ocho? Es la carta de C8.1. Hay una excavadora.)

### 4.2 · ¿Siempre ocho?

Me picó, y probé en otros sitios:

| La mano, a… | Maneras de llegar | Que quepan |
|---|---|---|
| 30 cm de la base, de frente | **0** | 0 |
| 70 | 8 | 2 |
| 85 | 8 | 2 |
| 95 | 8 | 2 |
| 100 | 8 | **4** |
| A 70, con la palma vuelta hacia sí misma | **0** | 0 |
| Muy cerca y de lado | 7 | **0** |

O ninguna, u ocho. Casi nunca hay término medio. O el sitio está fuera del brazo, o está dentro y vale todo.

Las dos últimas filas son las que hay que mirar. A 70 centímetros llega de sobra. Pero con la palma vuelta hacia sí misma, no hay **ninguna** manera. Y muy cerca tiene siete, y en las siete se da un golpe.

> **Buen sitio para parar.** Tres motores viajan y tres giran. Para llegar, lo que falta, la tabla, y un paso con tope. Y a un mismo sitio se llega de varias maneras, aunque no todas caben.

---

## Parte 5 · Aprender hasta dónde llega

### 5.1 · Estirarse

¿Y a ese otro punto, llega? Para saberlo hay que buscar la postura. Y eso tarda.

Así que la mano se va a **estirar** 1.500 veces. Hacia sitios al azar, con la palma mirando a cualquier lado. Apunta si ha llegado sin chocar. Llega 48 de cada 100.

Luego, una red pequeña aprende a contestar **sin moverse**. Le entran cuatro números: el sitio, que son dos, y hacia dónde mira la palma, en flecha. Sale uno, de 0 a 1.

![Tres mapas de la mesa vista desde arriba, con la base del brazo en el centro. En verde, donde cree que llega: un anillo. Con la palma mirando hacia fuera el anillo es grande. Con la palma mirando al brazo es más pequeño](imagenes/P8.1_el_anillo.png)

Es un **anillo**. Por fuera se acaba el brazo. Y por dentro también hay un sitio al que no llega: alrededor de su propia base. No se puede plegar tanto.

Compara los tres dibujos. Con la palma mirando a la derecha llega hasta un metro. Mirando hacia sí misma, se queda en 64 centímetros. Es el mismo brazo. Pero la mano mide lo suyo. En un caso alarga, y en el otro **acorta**, porque la muñeca tiene que pasar por encima y volver.

Así que «¿llego a este punto?» no es una pregunta completa. Falta decir **cómo**. Yo al tarro llegaba por la izquierda.

### 5.2 · ¿Cuántas veces hay que estirarse?

1.500 estirones me parecieron muchos. Le di menos, y la examiné con 600 sitios nuevos:

| Se ha estirado… | Acierta, de 100 |
|---|---|
| 50 veces | 71 |
| 100 | 86 |
| 200 | 92 |
| **500** | **97** |
| 1.500 | 98 |

(Decir siempre «no llego» acierta 53.)

Con la tercera parte habría bastado. Los últimos mil estirones compran **un** punto.

¿Y si en vez de una red ponemos una regla? «Llego si está entre 16 y 80 centímetros de la base.» Es el mejor anillo que encontré a mano. Acierta 83. El resto es lo que la regla no sabe: que depende de hacia dónde mire la palma.

### 5.3 · Dónde duda

Fíjate en el borde de los mapas. Es la franja donde no está segura. Ahí duda, y ahí se equivoca. Es lo que tiene que pasar.

Lo comprobé. De esos 600 sitios falla **doce**. Y en casi la mitad de los doce, antes de fallar, había dicho un número entre 0,4 y 0,6. O sea, «ni idea».

Cuando está segura, por debajo de 0,1 o por encima de 0,9, acierta 99 de cada 100. Y está segura casi siempre.

Es una red con la que se puede trabajar. No porque no falle. Porque casi siempre que falla, **avisa**.

---

## Parte 6 · Lo que ve la mano: ¿a qué fichas llego?

### 6.1 · Mirar alrededor

Hay seis fichas en la mesa, y no le decimos dónde. La mano se levanta, gira la base y mira alrededor, desde 24 sitios. El brazo sabe dónde tiene el ojo en cada momento. Así que cada ficha que ve, la pone en su mapa.

Las encuentra las seis. Falla entre 1 y 4 milímetros.

### 6.2 · Por algún lado

Ahora la pregunta de verdad. A una ficha se puede ir por **cualquier** lado. Prueba en la cabeza 12 direcciones, y si llega por **alguna**, vale. O sea: si la mayor de las doce pasa de 0,5.

*(El «Tu turno 3»: `creencias.max(axis=1) > 0.5`. Con creencias 0,1, 0,9 y 0,2, sí. Con 0,3, 0,4 y 0,1, no.)*

A cinco llega. A la roja, no. Está a más de un metro de la base. Y lo sabe **sin haberlo intentado**.

### 6.3 · La más cómoda

Y a ir. Si hay varias posturas que valen, ¿con cuál se queda? Con la que menos la haga moverse:

*(El «Tu turno 4»: `np.argmin(cuanto_mueven)`. El **número** de la menor. Con 50, 20 y 90, la 1, que es la segunda.)*

¿Y por qué se mira el motor que **más** gira, y no la suma de los seis? Porque se mueven a la vez, y no se llega hasta que acaba el último. Es salir de casa en familia. Se tarda lo que tarda el más lento.

Lo comparé en diez recorridos:

| Se queda con… | El motor que más gira, de media |
|---|---|
| **La que menos mueve al más perezoso** | **96 grados** |
| La que menos mueve sumando los seis | 102 |
| Una cualquiera de las que valen | 134 |

Elegir ahorra casi un tercio. En cada viaje. Todo el día.

---

## Parte 7 · La mente del robot

### 7.1 · Lo que no le has enseñado

Vamos a preguntarle algo que no le hemos enseñado con esas palabras. A cada distancia de la base, ¿por **cuántas** de las doce direcciones cree que llega?

![Por cuántas de las doce direcciones cree que llega, según la distancia a la base. Cerca, por ninguna. Entre cuarenta y sesenta centímetros, por casi todas. Después baja, y a un metro apenas queda una](imagenes/P8.1_la_meseta.png)

Nadie le ha hablado de «zonas buenas». Solo ha visto intentos sueltos. Este sí, este no. Y al preguntarle por doce direcciones a la vez, **sale**.

Entre 40 y 60 centímetros llega por casi todos los lados. A 80, por la mitad. A un metro, por una o dos. Llega, sí. Pero sin poder elegir.

Ese dibujo vale dinero. Quien monta una célula de trabajo pone las piezas en la **meseta**, y no en el borde. En el borde el robot llega el primer día. Y el día que cambias de pieza, no.

### 7.2 · Lo que no sabe

Nada de lo que haya en la mesa. Si pones una caja en medio, dirá que llega igual.

Y si le cambias la mano por otra más larga, el mapa entero es falso. Y ella no se entera. Es mi segundo verano.

### 7.3 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | A qué sitios llega, y con la palma hacia dónde |
| ¿Qué cree que pasará? | Lo dice antes de moverse |
| ¿De qué duda? | Del borde. Y hace bien |
| ¿Qué mira? | La mesa entera, dando una vuelta |
| ¿Dónde lo tiene guardado? | El mapa, en una red pequeña. Cómo llegar, en ningún sitio: es una cuenta |

---

## Parte 8 · Dónde está hoy el aprendizaje

Llevar la mano a un sitio es **cuenta**. La tabla de cambios sale de las medidas del brazo, y las da el fabricante.

Lo aprendido es el **mapa**. También se podría calcular punto a punto, pero tarda. La red ha convertido unos segundos de estirarse en una respuesta que tarda una milésima.

**¿Y una persona?** Ves una taza al fondo de la mesa y, sin pensarlo, te levantas de la silla. Nadie te ha dicho lo que mide tu brazo.

**¿Y un bebé?** A los diez meses se estiran hacia juguetes a los que no llegan. Se caen de bruces. A los doce, ya casi no lo intentan. Han aprendido su mapa.

**Dónde falla la comparación.** Tu mapa **cambia**. Coge un palo, y en unos minutos tu cerebro trata lo que alcanza el palo como si lo alcanzaras tú. Atsushi Iriki lo vio en las neuronas de unos monos, en 1996, con un rastrillo. Nuestra red, con una herramienta en la mano, seguiría dando el mapa de antes.

---

## Parte 9 · El hito

**El mapa de lo que alcanza.** Dos partes:

- 300 sitios nuevos, con direcciones al azar. El mapa acierta en **95 de cada 100**.
- Tres mesas nuevas, con seis fichas cada una. La mano las busca con su ojo, dice a cuáles llega, y **va**. Tiene que acabar encima de todas las que ha dicho, a menos de un centímetro, sin chocar.

Al cuaderno le sale 98 de cada 100. Y en las tres mesas, ve las seis, dice que llega a cinco, y va a las cinco.

Fíjate en que la segunda parte pide dos cosas a la vez. **Saber**, y **cumplir** lo que dices.

| Línea | Cómo leerla |
|---|---|
| `llevar(REPOSO, *meta(500, 200, hacia=0))` | `meta` devuelve dos cosas, y el asterisco se las pasa por separado |
| `(postura + 180) % 360 - 180` | Deja cada ángulo entre −180 y 180 |
| `np.broadcast_arrays(…)` | Estira unas tablas para que todas tengan la misma forma |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta. La primera vez, el taller tarda un poco más: tiene que descargar el brazo.

| Orden | Qué hace |
|---|---|
| `colocar(postura)` | Pone el brazo en seis ángulos, de golpe. No hay motores |
| `la_mano()` | Dónde está el hueco de la mano, y cómo está girada |
| `meta(x, y, alto, hacia)` | El sitio y el giro que quieres |
| `lo_que_falta(sitio, giro)` | Seis números: milímetros y grados |
| `tabla_de_cambios()` | Lo que se mueve la mano con un grado de cada motor. En los libros, el **jacobiano** |
| `choca()` | Si algo se toca |
| `foto("fuera")`, `foto("ojo")` | Desde fuera, o desde la mano |

| Qué ves | Qué pasa |
|---|---|
| No llega nunca | En `el_paso`, primero la tabla, y después lo que falta |
| Salen 20 o 30 posturas distintas | En `es_la_misma` falta el camino corto, o el `.max()` |
| El hito se queda en 93 o 94 | Que se estire 2.500 veces, en vez de 1.500 |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Cinemática inversa | De dónde quieres la mano, a qué ángulos hacen falta |
| Espacio de trabajo | Todos los sitios a los que llega un brazo |
| Grados de libertad | Cuántas cosas puede mover por separado. Este brazo, seis |
| Brida | El plato del final del brazo, donde se atornilla la herramienta |

La cinemática inversa vuelve en 8.2, sin que dé tirones. Las varias posturas para un sitio, en 8.3, para rodear cosas. Y el mapa de lo que alcanza, en 12.1, para repartirse el trabajo entre dos brazos.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Seis motores | Partes 1 y 2 |
| 3. Llevar la mano a un sitio | Parte 3 |
| 4. Ocho maneras de llegar | Parte 4 |
| 5. Aprender hasta dónde llega | Parte 5 |
| 6. Lo que ve la mano: ¿a qué fichas llego? | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 8.1 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un crío de seis años delante de una alacena, quieto. Mirando el tarro, y **sabiendo**.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Mi madre sabía perfectamente quién se comía las galletas. Aquel segundo verano subió el tarro un estante. «Hay que ir subiendo el listón», dijo. Si hoy algo se te resiste, será el `% 360` del camino corto. Es siempre la misma línea. Suma media vuelta, quita vueltas enteras, resta media vuelta. Ya la has escrito tres veces en este curso.
