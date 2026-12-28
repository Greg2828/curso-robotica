# Carta del cuaderno P1.4

## El columpio

*Para leer antes de abrir `P1.4_un_pendulo_y_tu_dedo.ipynb`. Va después de la carta de C1.3.*

---

Querido nieto:

De pequeño te empujaba en el columpio, y había algo que me tenía intrigado. Daba igual que estuvieras tú o que se subiera tu primo, que pesaba el doble. Daba igual que fueras muy alto o que casi te pararas. El columpio iba y venía **siempre al mismo compás**. Como si llevara un reloj dentro y no le importara nada de lo que hacíamos.

Hoy vas a construir uno. Una bola colgada de un palo. Los físicos lo llaman **péndulo**, y es la máquina más sencilla que gira.

¿Y a nosotros qué nos importa un columpio? Mírate la mano. Dobla el índice por el nudillo, sin doblar nada más. La yema no va en línea recta: **dibuja un arco**. Una bisagra, un hueso y una yema en la punta. Tu dedo es un columpio.

Por el camino vas a encontrarte con el seno y el coseno. Si del colegio los recuerdas con angustia, olvídalo. Hoy son dos sombras. Nada más que dos sombras.

Una hora larga de lectura, y la parada al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P1.3:** una articulación da permiso para **un** movimiento. `slide` era un cajón, y `axis` decía en qué dirección se abría.
>
> **De P0.4 y C0.2:** MuJoCo y NumPy hablan en radianes. `np.radians` pasa de grados a radianes, y `np.degrees`, al revés.
>
> **De C0.5:** una recta es $y = m \cdot x + b$. Por dos puntos pasa una sola, y su pendiente es lo que cambia la salida entre lo que cambia la entrada.
>
> **De P0.5:** la mano se hizo un retrato con muchas posturas apuntadas en un álbum.

---

## Parte 1 · El muro

El cuaderno suelta la bola desde un lado y junta varias fotos en una, una cada seis centésimas:

![Doce posiciones de la bola en una sola foto, a lo largo de un arco. En los extremos se pisan unas a otras, y abajo están separadas](imagenes/P1.4_el_balanceo.png)

Dos cosas saltan a la vista.

La bola va por un **arco de círculo**. No puede hacer otra cosa. El palo la obliga a estar siempre a 40 centímetros de la bisagra, y todos los puntos que están a la misma distancia de otro forman un círculo. Es lo que hace un compás.

Y en los extremos las bolas se pisan, mientras que abajo están separadas. Ya sabes leer eso desde la foto estroboscópica: **deprisa abajo, despacio en las puntas**.

Ahora cambia el palo por un hueso, y la bola por una yema. Hay una pregunta que un robot se hace miles de veces por segundo. Sus sensores le dicen en qué **ángulo** está cada bisagra. Y lo que él quiere saber es otra cosa:

> **Si la bisagra está en este ángulo, ¿dónde está la punta?**

---

## Parte 2 · Una bisagra

### 2.1 · Escribirla

El mundo del péndulo es casi el del cubo. Lo importante son tres líneas:

```text
<body name="pendulo" pos="0 0 0.7">
  <joint name="giro" type="hinge" axis="0 -1 0"/>
  <geom name="bola" type="sphere" size="0.04" pos="0 0 -0.4" mass="0.2" …/>
```

*Hinge* es **bisagra**. Con `slide`, `axis` decía hacia dónde se desliza el cajón. Con `hinge` dice **alrededor de qué línea gira**. Mira una puerta: la línea es la de sus goznes, de abajo arriba. La puerta se mueve; esa línea, no.

La línea de nuestro péndulo es la `y`, la que va desde tus ojos hacia el fondo. Clava un lápiz en la pared, cuelga algo de él, y ya lo tienes. Por eso lo vemos moverse como la aguja de un reloj.

¿Y el signo menos? El cuaderno dice que decide el sentido y pasa de largo. Hay un truco para no equivocarse nunca, y te servirá toda la vida. Pon la **mano derecha** con el pulgar señalando hacia donde va el eje. Los otros dedos, al cerrarse, te enseñan hacia dónde se gira en positivo. Aquí el eje es `0 -1 0`, menos `y`: en vez de irse al fondo, **viene hacia ti**. Apúntate con el pulgar a la nariz. Los dedos se cierran en sentido contrario a las agujas del reloj. Y algo que cuelga y gira así, se va hacia la **derecha**. Con ese signo, los ángulos positivos son los de la derecha de la foto.

### 2.2 · Contar desde el cuerpo

El cuerpo está en `0 0 0.7`: la bisagra, a 70 centímetros del suelo. Y la bola está en `0 0 -0.4`. ¿Menos cuarenta? ¿Bajo tierra?

No. Lo que va **dentro** de un cuerpo se cuenta **desde el cuerpo**. «Cuarenta centímetros por debajo de la bisagra». Es como decir «el botón está a un palmo del cuello de la camisa»: vale igual si estás de pie, tumbado o en un avión. Así, cuando el cuerpo gire, todo lo que lleva dentro irá con él.

Con ángulo 0, cuelga recto.

*(El «Tu turno 1» es un péndulo con el palo de 30 centímetros. Dos líneas: la bisagra, igual, y la bola, en su sitio nuevo. Solo cambia un número.)*

---

## Parte 3 · Dos sombras

### 3.1 · Lado y bajada

La bola está siempre a 40 centímetros. Eso no dice **dónde**. Para decirlo hacen falta dos números:

![El péndulo a 50 grados. En rojo, lo que la bola se ha ido hacia la derecha: el lado. En azul, lo que está por debajo de la bisagra: la bajada](imagenes/P1.4_lado_y_bajada.png)

El **lado**: cuánto se ha ido hacia la derecha. La **bajada**: cuánto está por debajo de la bisagra.

Puedes verlos con una linterna. Ponla **justo encima** del péndulo: la sombra del palo en el suelo mide el lado. Ponla **a la izquierda**, a ras, y mira la pared de la derecha: la sombra mide la bajada. Un palo inclinado tiene dos sombras. Una se alarga cuando la otra se encoge.

### 3.2 · Los números

El cuaderno los mide en varios ángulos. Y como el palo mide 0,4, divide entre 0,4, para saber lo que saldría con un palo de **un metro**. Así la tabla sirve para todos los palos del mundo:

| Ángulo | Lado | Bajada |
|---|---|---|
| 0 | 0 | 1 |
| 30 | **0,5** | 0,866 |
| 45 | 0,707 | 0,707 |
| 60 | 0,866 | 0,5 |
| 90 | 1 | 0 |

A 0 cuelga: nada de lado y toda la bajada. A 90 está tumbado: todo de lado y nada de bajada. Hasta ahí, normal.

Ahora mira el 30. Treinta es la tercera parte de noventa. ¿No tendría que haberse ido **un tercio**? Se ha ido **la mitad**.

El cuaderno te lo señala y sigue. A mí me gustaría que lo **vieras**. Coge otro palo igual y ponlo a 30 grados hacia el otro lado:

![Dos palos de un metro, a 30 grados a cada lado de la vertical. La distancia entre las dos bolas también es de un metro, así que cada una se ha apartado medio](imagenes/P1.4_por_que_la_mitad.png)

Entre los dos palos hay 60 grados. Los dos miden un metro. Y un triángulo con dos lados iguales y 60 grados entre ellos **tiene los tres lados iguales**. Como un trozo de pizza de los de seis por pizza, con el borde cortado recto. Así que de bola a bola hay también un metro. La mitad para cada una: **medio metro**. Exacto. Ni medida ni ordenador.

Y si lo miras con otros ojos, verás por qué no va «a tercios». Cuando cuelga, moverse un poco es irse casi todo **de lado**. Cuando está casi tumbado, moverse un poco es casi todo **subir**. El lado crece deprisa al principio y despacio al final.

### 3.3 · Tienen nombre

Estos números son los mismos para cualquier palo inclinado: un péndulo, una escalera, un tejado. Por eso hace unos dos mil años ya había quien los apuntaba en tablas. Hoy los lleva NumPy, y se llaman:

- **Seno** (`np.sin`): el **lado**, con un palo de 1 metro.
- **Coseno** (`np.cos`): la **bajada**, con un palo de 1 metro.

Eso es todo. Dos sombras con nombre raro. Si el palo es más largo, multiplicas: uno de 0,4 a 30 grados se va 0,4 × 0,5 = 0,2 metros.

⚠️ Y el tropiezo de siempre. `np.sin(30)` no da 0,5. Da **−0,988**, sin una queja. Porque para NumPy 30 son 30 **radianes**, que son casi cinco vueltas enteras, y después de tanta vuelta ha caído donde ha caído. Pasa antes por `np.radians`.

> **Colgando: el seno es lo que se va de lado, y el coseno, lo que baja.**

---

## Parte 4 · Del ángulo a la punta, y de la punta al ángulo

### 4.1 · Hacia allí

Ya puedes contestar la pregunta del muro.

- **Lado** = largo × seno.
- **Altura** = 0,7 − largo × coseno. La bisagra está a 0,7 del suelo, y la bola, por debajo. Por eso se **resta** la bajada.

*(El «Tu turno 2» son esas dos líneas. Cuando aciertas, la celda dibuja una cruz donde tu función dice que está la bola, en cinco posturas. Tienen que caer en el centro.)*

Dos de esas posturas son raras, y son las que más enseñan. A **−100** grados, el lado sale negativo: está a la izquierda. A **150**, el coseno sale negativo, y «baja menos que nada». ¿Cómo se come eso? Restar un negativo es sumar: 0,7 + algo. La bola está **por encima** de la bisagra. No has escrito ni un `if` para esos casos. Los signos trabajan solos.

Esto que has escrito tiene un nombre muy serio: **cinemática directa**. De los ángulos a la punta. En el 3.6 lo harás para un dedo con cuatro bisagras seguidas, y no será más que esto, cuatro veces.

### 4.2 · Y de vuelta

El ojo ve la bola. Sabe su lado y su bajada. ¿Puede saber el ángulo, sin preguntar a ningún sensor?

Hay una orden para eso, `np.arctan2(lado, bajada)`. Le das los dos y te devuelve el ángulo. En radianes, claro.

*(El «Tu turno 3» es esa línea, pasada a grados.)*

El nombre viene de *arcotangente*, y el cuaderno te dice, con razón, que no hace falta saber más. Pero te cuento lo del **2**, porque explica un error que comete todo el mundo. Hay otra orden más vieja, `np.arctan`, que recibe **un** número: el lado dividido entre la bajada. ¿Qué pasa si la bola está a la derecha y abajo, 0,3 y 0,3? La división da 1. ¿Y si está a la izquierda y **arriba**, −0,3 y −0,3? También da 1. Menos entre menos, más. Al dividir has tirado los signos, y con ellos la mitad de la información. La que recibe **dos** números los ve antes de que se pierdan, y sabe en qué rincón está.

El orden importa: primero el que vale nada en el ángulo 0, después el que lo vale todo.

El cuaderno lo prueba con el péndulo en marcha, 100 miradas en 2 segundos. El ojo se equivoca **una décima de grado** de media. Ha sustituido a un sensor. En las fábricas se hace a diario: a la pieza donde no cabe un sensor se le pega una marca, y se la mira.

---

## Parte 5 · Lo que marca el compás

¿De qué depende lo que tarda en ir y volver? Tres sospechosos. Apuesta antes de mirar.

| Palo | Bola | Desde | Tarda |
|---|---|---|---|
| 0,40 m | 0,2 kg | 10° | 1,27 s |
| 0,40 m | **2 kg** | 10° | 1,27 s |
| 0,40 m | 0,2 kg | **30°** | 1,29 s |
| 0,40 m | 0,2 kg | **90°** | 1,50 s |
| **0,15 m** | 0,2 kg | 10° | 0,79 s |
| **0,60 m** | 0,2 kg | 10° | 1,56 s |

**El peso, nada.** Es tu primo en el columpio. Lo sabes desde P1.3: el planeta tira más de él, y él se resiste más. Empate.

**Desde dónde, casi nada.** Esto sí es raro. Si sueltas desde más arriba, hay **más camino**. ¿Por qué no tarda más? Porque también empieza en un sitio más inclinado y coge más velocidad. Más camino, más prisa. Se compensa. No del todo: fíjate en los 90 grados. Pero para balanceos normales, sí. Gracias a eso existen los relojes de péndulo: aunque el balanceo se vaya cansando, el tictac no se retrasa.

**El largo es quien manda.** De 0,15 a 0,60 es cuatro veces más largo, y tarda **el doble**. No cuatro veces más: el doble. En C1.4 verás por qué, y es una de esas explicaciones que dejan buen cuerpo.

Compruébalo andando. Tus piernas son péndulos. Por eso los niños dan pasitos rápidos, y las jirafas parecen ir a cámara lenta.

> **Buen sitio para parar.** Lo que viene es tu mano, vista por fin de lado.

---

## Parte 6 · Tu dedo también cuelga de una bisagra

### 6.1 · Cambiar de sitio para mirar

Hasta ahora el ojo miraba la mano en diagonal. Hoy lo ponemos **a un lado**, a la altura del índice. Se le dan cinco órdenes, y se apunta dónde ve la yema:

![La mano vista de lado con el índice en cinco posturas. Las cinco yemas caen sobre un arco de círculo. Una cruz amarilla marca el centro, donde está el nudillo](imagenes/P1.4_el_circulo_de_la_yema.png)

Un arco. El mismo de la bola. (La línea de trazos y la cruz amarilla no estaban: las ha puesto la mano. Ahora te cuento cómo.)

Hay una diferencia. El péndulo, en el 0, **cuelga**. El dedo, en el 0, está **tumbado**, apuntando a la derecha. Y entonces las dos sombras se cambian los papeles. Con el péndulo en 0, el lado era nada y la bajada, todo. Con el dedo en 0, el lado es **todo**, y la altura, nada.

Mucha gente intenta memorizar cuándo es seno y cuándo es coseno, y se vuelve loca. No memorices. Hazte siempre la misma pregunta:

> **Con el ángulo 0, ¿cuál de los dos es todo, y cuál es nada?** El que es todo es el coseno. El que es nada es el seno.

### 6.2 · Una curva que se endereza

En C0.5, la relación entre el ángulo y lo que ve la cámara era una **curva**. Tuvimos que conformarnos con una recta que solo valía en su barrio. Mira lo que ocurre ahora con un cambio pequeñísimo: en el eje de abajo, en vez del ángulo, pongo su **coseno**.

![Los mismos datos dos veces. A la izquierda, la columna según el ángulo: una curva. A la derecha, la columna según el coseno del ángulo: una recta perfecta](imagenes/P1.4_curva_o_recta.png)

**Una recta.** Los puntos son los mismos. La mano es la misma. Lo que ha cambiado es **la pregunta**.

Piénsalo y verás que tenía que ser. La columna es, sencillamente, hasta dónde llega el lado. Y el lado es el largo por el coseno. A la columna el ángulo le da igual: lo que le importa es la sombra.

> columna = $m$ · coseno + $b$     ·     fila = $m$ · seno + $b$  (con otros $m$ y $b$)

Y una recta entera se conoce con **dos puntos**.

*(El «Tu turno 4» es la recta por dos puntos, la de C0.5: primero la pendiente, después la $b$, que es $y_1 - m \cdot x_1$. Con ella, la mano aprende su dedo con dos fotos, la de la orden 0 y la de la 90. En P0.5 hicieron falta diez por motor.)*

### 6.3 · El nudillo que nunca ha visto

Y ahora, mi trozo preferido de todo el cuaderno. Mira las dos $b$ que han salido.

¿Qué es la $b$ de una recta? Lo que sale cuando la entrada vale **cero**. Aquí, la columna cuando el coseno es 0, y la fila cuando el seno es 0. O sea, cuando el dedo **no se aparta nada**. ¿Y dónde estaría la yema si el dedo no la apartara nada, si midiera cero? En la bisagra.

La $b$ de las columnas y la $b$ de las filas son **el nudillo**.

El nudillo no lleva pegatina. El ojo no lo ha buscado, no sabe qué aspecto tiene, ni sabe que existe. Y viendo girar la yema en dos fotos, la mano ha deducido dónde está: columna 233, fila 219. El simulador dice 234 y 221. Tres píxeles, unos cuatro milímetros.

Es como ver de noche la luz de una noria que da vueltas. No ves la noria. Pero sabes dónde está el centro.

¿Y las $m$? Son lo que mide el dedo en la foto, del nudillo a la yema: unos 100 píxeles. La de las filas sale negativa, porque subir es bajar de fila.

### 6.4 · Imaginar la yema

Con las dos rectas puede imaginar la yema en cualquier postura. *(El «Tu turno 5»: dos líneas, $m \cdot x + b$. En la columna, la $x$ es el coseno. En la fila, el seno.)*

La celda la prueba con órdenes que no ha visto, y la compara con la recta vieja de C0.5, la que usaba el ángulo a secas, aprendida con las mismas dos fotos. La nueva acierta con un píxel de margen en todo el recorrido. Incluso en la orden 110, que está **fuera** de lo que ha visto. El álbum de P0.5 no podía hacer eso: un álbum solo sabe de sus fotos.

> **Cuando algo gira, no preguntes por el ángulo. Pregunta por su seno y su coseno.**

---

## Parte 7 · Dónde se rompe

### 7.1 · Dos fotos, sí. ¿Cuáles?

El cuaderno usa la 0 y la 90, y no comenta por qué. He probado con otras parejas:

| Las dos órdenes | El nudillo, a… de su sitio | Imaginando, falla como mucho |
|---|---|---|
| 0 y 90 | 3 píxeles | 1,3 píxeles |
| 0 y 60 | 5 | 4 |
| 0 y 30 | 8 | 9 |
| 0 y 15 | 11 | 13 |

![A la izquierda, aprendiendo con las órdenes 0 y 90, el círculo pasa por todas las yemas. A la derecha, con la 0 y la 15, el círculo sale demasiado grande y se aparta al final](imagenes/P1.4_dos_fotos_separadas.png)

Con dos fotos casi iguales, el círculo sale torcido. Es una puerta que quieres atornillar a la pared: si pones los dos tornillos juntos, por poco que bailen, la puerta baila muchísimo. Uno arriba y otro abajo, y no se mueve.

El ojo siempre baila un poco, media columna. Si las fotos están lejos, ese baile no se nota. Es la misma lección de la zapatería y del empujón tímido: **mira donde las respuestas se separan**.

### 7.2 · Cuando el círculo no parece un círculo

La mano sabe la **forma**: un dedo dibuja un círculo. ¿Y si lo miro en diagonal, desde donde lo mirábamos en la etapa 0?

He repetido el aprendizaje con dos fotos desde allí. Falla **18 píxeles** de media, y hasta 33. Un desastre. Y no se arregla con más fotos.

El dedo sigue girando igual. Lo que ha cambiado es que un círculo, mirado de lado, **se ve aplastado**, como un plato en la mesa. Para el ojo, el lado y la altura se mezclan: al moverse la yema hacia arriba, en la foto se desplaza también un poco hacia un costado. «La columna es el coseno» ha dejado de ser verdad.

Tiene arreglo, y es bonito: dejar que la columna dependa **de los dos**, del coseno **y** del seno. Un número más que averiguar por cada recta. Con tres fotos en vez de dos, el error medio baja de 18 píxeles a 4. Los 4 que quedan son porque lo que está más cerca se ve más grande, y de eso trata el tema 2.4.

Guárdate la moraleja, que es la de la caída del corcho, otra vez: saber la forma es un atajo maravilloso… **si la forma es esa**.

---

## Parte 8 · Dónde está hoy el aprendizaje

En P0.5, la mano barrió cada motor con muchas posturas y lo apuntó todo. Hoy, con dos fotos, sabe más. ¿Qué ha cambiado? Que hoy **ya sabía cómo iba a ser la respuesta**. Solo le faltaban unos números.

| | Sabe la forma | No sabe la forma |
|---|---|---|
| Ejemplos que necesita | Muy pocos | Muchos |
| Fuera de lo que ha visto | Suele acertar | Suele fallar |
| Si la forma **no** es esa | Falla siempre, por más que aprenda | Se adapta |

Este tira y afloja te acompañará todo el curso. En el 3.4, la mano aprenderá esto mismo con una **red** a la que nadie habrá hablado de círculos. Necesitará cientos de ejemplos. Y en el 3.6 las pondrás a competir: tu geometría contra su red.

**¿Y un bebé?** No calcula senos, claro. Pero tampoco empieza de cero. Viene al mundo con un cerebro preparado para un cuerpo que tiene articulaciones y que gira. Lo que aquí hemos puesto nosotros con el coseno, en él lo puso la evolución, que tuvo más tiempo.

---

## Parte 9 · El hito

**Predices dónde está la punta para cualquier ángulo, y la mano predice dónde se verá su yema.**

1. **Ocho péndulos** con el largo y el ángulo al azar, en cualquier punto de la vuelta. Tu función, con menos de 1 milímetro de error.
2. **Cinco ángulos leídos con el ojo**, con menos de 2 grados.
3. La mano vuelve a aprender su índice con **otras dos fotos**, al azar pero separadas, e imagina cinco posturas nuevas con menos de 4 píxeles.

| Línea | Cómo leerla |
|---|---|
| `np.hypot(a, b)` | La distancia en línea recta cuando te has ido `a` de lado y `b` de alto. La diagonal de C0.4 |
| `for … else:` | Rareza de Python: ese `else` solo se ejecuta si el bucle ha llegado al final **sin** un `break`. «Si no te han interrumpido, haz esto» |
| `fallos + (peor_punta >= 1)` | Una pregunta vale 1 o 0 |

---

## Parte 10 · Por dentro: lo nuevo del taller

De consulta. Los bloques A a G, el cubo y el carril son los de antes.

| Orden | Qué hace |
|---|---|
| `abrir_pendulo(largo, masa)` | Abre el mundo cambiando esos dos números en el texto |
| `girar_a(grados)` | Coloca la bisagra en ese ángulo, quieta |
| `soltar(grados, segundos)` | El diario del balanceo: tiempo y ángulo |
| `ritmo(largo, masa, grados)` | El cronómetro: desde que pasa por abajo hasta que vuelve a pasar en el mismo sentido |
| `balanceo()` | El vídeo y la foto múltiple. Esta se hace con `np.min`: de todas las fotos, cada píxel se queda con el valor más oscuro. La pared es clara y la bola no, así que las bolas ganan siempre |
| `medir_punta()`, `ver_bola()` | Dónde está la bola: según el simulador y según el ojo |
| `angulo_visto(*ver_bola())` | El asterisco reparte: `ver_bola` devuelve dos números, y cada uno va a un hueco |
| `mirar_de_lado()` | Vuelve a la mano y pone la cámara a la altura del índice |
| `probar_orden(orden)` | Mueve, espera un segundo, y devuelve lo que siente y lo que ve |
| `nudillo_de_verdad()` | Le pregunta al simulador dónde está la bisagra, para poder comparar |

---

## Parte 11 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Un seno que no viene a cuento | Le has dado grados |
| Las cruces, giradas o en espejo | Has cambiado seno por coseno, o un signo. Prueba con el ángulo 0: el lado tiene que ser 0 |
| Las cruces, por encima de la bisagra | Has sumado la bajada, y es restarla |
| `angulo_visto` da entre −3 y 3 | Son radianes. Falta `np.degrees` |
| `angulo_visto` da 0 donde debía dar 90 | La bajada va detrás del lado |
| `ZeroDivisionError` en `recta_por` | Los dos puntos tienen la misma $x$. Dos tornillos en el mismo agujero |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| `hinge` | Una bisagra: girar alrededor de una línea, y nada más |
| Péndulo | Algo que cuelga y se balancea. Un columpio |
| Seno | La sombra que vale nada en el ángulo 0 |
| Coseno | La sombra que lo vale todo en el ángulo 0 |
| `np.arctan2(lado, bajada)` | De las dos sombras, al ángulo |
| Cinemática directa | De los ángulos a la punta |

La bisagra vuelve en el 2.1, donde recorrerás las dieciséis de la mano. El seno y el coseno, en el 2.4 y en el 3.6. El camino contrario, de la punta a los ángulos, en el 5.3. Y lo de elegir bien qué se le da a la recta, en el 3.4: buena parte de lo que hace una red es encontrar ella sola esos «cosenos».

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y el balanceo | Recuadro y Parte 1 |
| 3. Una bisagra | Parte 2 |
| 4. ¿Dónde está la punta? | Partes 3 y 4.1 |
| 5. El ángulo, sin sensor, y el ritmo | Partes 4.2 y 5 |
| 6. Tu dedo también es un péndulo | Parte 6 |
| 7. Dónde está el aprendizaje | Partes 7 y 8 |
| 8. Hito 1.4 | Parte 9 |
| 9 a 11. Por dentro, problemas y palabras | Partes 10, 11 y 12 |

Unas dos horas. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: una noche, y una luz que da vueltas en la oscuridad. No ves lo que la sujeta. Pero si la miras girar, puedes señalar con el dedo el sitio exacto donde está el centro.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C1.4 desenrollamos una rueda de bicicleta y sale una ola del mar. También verás por qué tu primo y tú ibais al mismo compás, con una cuenta de tres renglones. Si hoy algo se te ha atragantado, seguramente es lo de «todo y nada» de la Parte 6.1. Pon un lápiz tumbado en la mesa y levántalo por la punta, mirando sus dos sombras. Dos minutos, y es tuyo.
