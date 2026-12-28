# Carta del cuaderno P3.8

## Las gemelas sin lazo

*Para leer antes de abrir `P3.8_sin_pegatinas.ipynb`. Va después de la carta de C3.7.*

---

Querido nieto:

En mi escuela había dos gemelas iguales como dos gotas de agua. Su madre, para que nadie se liara, a una le ponía un lazo **rojo** en el pelo y a la otra uno **azul**. Funcionaba de maravilla. El maestro las llamaba por su nombre, los demás también, y todos creíamos que las conocíamos.

Un día de primavera se quitaron los lazos.

El maestro se quedó con la boca abierta. Miraba a una, miraba a la otra. Nada. **Ciego.** Y entonces apareció la madre en la puerta, con el bocadillo olvidado, y sin pararse a pensar dijo: «Toma, Rosa». A la que era.

El maestro conocía los lazos. La madre conocía a sus hijas.

Pues a nuestra mano le pasa lo del maestro. Lleva desde el 0.3 encontrando sus yemas porque se las pintamos de colores chillones. Hoy le quitamos los lazos.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C3.6:** una neurona hace un producto escalar. Pregunta: «¿cuánto se parece lo que me llega a lo que yo busco?».
>
> **De P3.6:** con los ángulos y el plano se sabe dónde está cada yema, **sin verla**.
>
> **De P3.5:** el tren de vagones, los cinco pasos, y la llave que devuelve `entrenar`.
>
> **De C3.5:** el maestro que tiembla y el maestro torcido.

---

## Parte 1 · El muro

![Tres fotos de la mano. En la primera las yemas llevan colores; en la segunda son grises como todo lo demás; la tercera es pequeña, en gris y a cuadraditos](imagenes/P3.8_sin_pegatinas.png)

A la izquierda, lo de siempre. Encuentra las cuatro. En medio, sin pegatinas. ¿Cuántas encuentra? **Cero.** El color era lo único que sabía buscar.

Y a la derecha, lo que le vamos a dar hoy. Una foto de **64 × 48 puntos**, en gris. 3 072 números. Un punto son unos cinco milímetros y medio de mano. Mírala con los ojos entrecerrados: ¿sabrías decir, con un dedo de margen, dónde está cada yema?

Tú sí. Y no por el color. Por la **forma**. Porque sabes cómo es un dedo.

> **¿Cómo se busca una forma en una tabla de números?**

---

## Parte 2 · Una plantilla que se pasea

### 2.1 · La pieza del puzle

Estás haciendo un puzle y te falta una pieza: la que tiene el borde del tejado. La llevas en la cabeza, y paseas los ojos por la mesa. En cada sitio te preguntas lo mismo: *¿se parece esto a lo que busco?* No. No. No. Un poco. No. **¡Sí!**

Un **filtro** es eso. Una plantilla pequeña de números, por ejemplo de 3 × 3, que se pasea por toda la foto. Y en cada sitio hace la pregunta de la neurona, la de C3.6: multiplicar uno a uno, y sumar. **Un producto escalar.**

Mira esta:

$$
\begin{bmatrix} -1 & -1 & -1 \\ 0 & 0 & 0 \\ 1 & 1 & 1 \end{bmatrix}
$$

¿Qué busca? Resta los tres de arriba y suma los tres de abajo. A mano, sobre dos trozos de foto:

```text
     un trozo liso              un borde
     70  70  70                 10  10  10     oscuro
     70  70  70                 50  50  50
     70  70  70                 90  90  90     claro

     −210 + 210  =  0           −30 + 270  =  240
```

En el liso, arriba y abajo se anulan. **Cero**: aquí no hay nada. En el otro, 240: *aquí hay un borde, oscuro arriba y claro abajo*. ¿Y si fuera al revés, claro arriba? Saldría −240. *Aquí está justo lo contrario de lo que busco.*

*(El «Tu turno 1» es esa cuenta, en una línea: el trozo por el filtro, casilla a casilla, y todo sumado. Con el asterisco, y no con la arroba.)*

### 2.2 · Una foto entra, otra foto sale

Ahora paséala por toda la foto, y apunta en cada sitio lo que contesta. Sale **otra foto**:

![La foto de la mano y lo que contestan tres filtros: uno enciende los bordes horizontales, otro los verticales, y el tercero la desenfoca](imagenes/P3.8_tres_filtros.png)

En blanco, «aquí sí». En negro, «aquí, justo al revés». En gris, nada. La segunda es la de nuestro filtro: se encienden los bordes tumbados, los de las falanges. La tercera es el mismo filtro **de lado**, y se encienden los costados de los dedos. La cuarta es la media de nueve puntos: no busca nada, solo emborrona.

A cada una de esas fotos la llaman **mapa**. El mapa de dónde está lo que ese filtro busca.

> **Un filtro es una neurona pequeñita que mira un trozo de foto y se pasea por toda ella.**

---

## Parte 3 · La red que ve

### 3.1 · Filtros que nadie ha dibujado

Una **capa convolucional** son varios filtros a la vez. *Convolucional* es un nombre feo para «que se pasea». Y aquí viene la gracia: los números de los filtros **no los eliges tú**. Son mandos. Empiezan al azar, y se aprenden bajando la cuesta. La red decide qué le conviene buscar.

Y se apilan, unas detrás de otras. ¿Para qué?

La primera capa busca **bordes** en la foto. La segunda pasea sus filtros por los *mapas* de la primera. O sea, busca **combinaciones de bordes**: uno tumbado encima de dos de pie, una esquina, una curva. La tercera, **combinaciones de combinaciones**: una punta redondeada, una articulación.

Es como leer. Primero trazos. Los trazos hacen letras. Las letras, palabras. Y nadie lee trazo a trazo.

![La foto de 48 por 64 pasa a 12 mapas de 24 por 32, luego a 24 de 12 por 16, luego a 48 de 6 por 8. Después, 64 neuronas y 12 números](imagenes/P3.8_de_la_foto_a_los_milimetros.png)

### 3.2 · La orden, pieza a pieza

```text
     torch.nn.Conv2d( entran, salen, tamaño, stride=2, padding=1 )
```

- `entran` y `salen`. Cuántos mapas recibe, y cuántos filtros tiene. Cada filtro da un mapa, así que salen tantos como filtros haya. La foto gris es un mapa: entra 1.
- `tamaño`. 3 quiere decir filtros de 3 × 3.
- `stride=2`. *Zancada.* No para en todos los puntos: avanza **de dos en dos**. El mapa que sale mide la mitad por cada lado. 48 × 64 se queda en 24 × 32, luego en 12 × 16, y luego en 6 × 8.
- `padding=1`. *Relleno.* Un marco de ceros alrededor de la foto, para que el filtro pueda ponerse también en el borde sin caerse.

Es un regateo. Cada capa ve **menos sitio** y **más cosas**. Al principio, una foto grande con un solo dato en cada punto. Al final, un cuadradito de 6 × 8, con cuarenta y ocho datos en cada casilla. Menos *dónde* y más *qué*.

Y al final se ponen todos en fila (`Flatten`, aplanar), y dos capas normales, las de P3.5, los convierten en milímetros.

*(El «Tu turno 2» son la segunda y la tercera capas. La regla del ferroviario: lo que sale de un vagón tiene que caber en el siguiente. La primera saca `filtros`. La segunda recibe `filtros` y saca el doble. La tercera recibe ese doble, y saca el doble otra vez.)*

### 3.3 · Dónde están los mandos

| Capa | Mandos |
|---|---|
| Primera que ve | 312 |
| Segunda | 2 616 |
| Tercera | 10 416 |
| La que junta los mapas | **147 520** |
| La última | 195 |

Las tres que **ven** suman poco más de trece mil. Casi todo se va en juntar. ¿Por qué las que ven gastan tan poco? Porque el filtro es **el mismo en toda la foto**. No necesita un juego de números para cada rincón. De eso trata la carta de C3.8 entera.

---

## Parte 4 · El cuerpo enseña a los ojos

### 4.1 · ¿Quién pone las respuestas?

La red necesita miles de fotos, y en cada una, la respuesta: «la yema está aquí». ¿Y quién lo dice, si no se ven?

En las empresas, personas. Con un ratón, foto a foto. Dos mil fotos con cuatro puntos cada una son varios días de trabajo.

Aquí no hace falta nadie. Haz la prueba: cierra los ojos y pon la mano delante de la cara. ¿Sabes dónde está? Claro. Lo **sientes**. Ahora ábrelos. Lo que ves en ese sitio es tu mano. Tu cuerpo le acaba de decir a tus ojos qué están mirando.

La mano hace lo mismo. En el momento de la foto **siente sus ángulos**, con los sensores de los motores. Y con la geometría de P3.6 calcula dónde tiene cada yema. **No necesita verla.** Así que puede decirse a sí misma: «esto que veo ahora, ahí, es una yema».

Se llama **aprendizaje autosupervisado**. Las respuestas se las pone ella. Gratis, sin cansarse, y a cualquier hora.

*(El «Tu turno 3» es darle a cada dedo **sus** cuatro ángulos de los dieciséis. Al dedo `d` le tocan los que empiezan en `4 * d`. Es la rebanada de siempre: desde aquí, y cuatro.)*

### 4.2 · ¿Y si el cuerpo se equivoca?

En el simulador los sensores son perfectos. Pero me acordé del maestro de C3.5, y quise ver qué pasa si el que enseña falla. Le estropeé los sensores de dos maneras:

| | Las respuestas del cuerpo fallan | La red que aprende de ellas falla |
|---|---|---|
| Sensores buenos | 0 mm | 3,8 mm |
| **Tiemblan** 3 grados, cada vez hacia un lado | 6,9 | **5,4** |
| El nudillo del índice marca siempre **3 grados de más** | 5,8 en el índice | **6,3** en el índice |

Con el temblor, los ojos acaban sabiendo **más que el cuerpo que les enseñó**. Es la relojería de los sesenta relojes. Con el sensor torcido, no: han aprendido la manía. Te lo prometí en aquella carta, y aquí lo tienes.

---

## Parte 5 · Que aprenda

### 5.1 · Un dedo

Primero se mueve solo el índice. Ochocientas fotos para aprender, y cien para el examen. En las cien nuevas falla **2,8 milímetros**. Contestar siempre lo mismo fallaría 37,9.

Espera. Un punto de la foto son cinco milímetros y medio. ¿Cómo puede fallar **menos de un punto**? Es como medir pelos con una regla de centímetros.

Porque no mira un punto. Mira muchos. Y porque un punto del borde no es ni blanco ni negro: es una **mezcla**. Si el dedo tapa un tercio de ese cuadradito, sale un gris un poco más claro. Si tapa la mitad, más. El **tono** del gris te dice por dónde pasa exactamente el borde. La información estaba ahí. Había que saber leerla.

### 5.2 · Los cuatro

Ahora se mueven todos. Se cruzan, se tapan, y se parecen un montón. Dos mil fotos:

| Dedo | Falla |
|---|---|
| índice | 3,6 mm |
| corazón | 4,3 |
| anular | 3,3 |
| pulgar | 2,8 |

He mirado cuántas hacían falta de verdad. Con 100 fotos falla 11,2 milímetros. Con 300, 6,5. Con 1 000, 4,3. Con 2 000, 3,8. Las primeras cunden muchísimo. Las últimas, casi nada.

> **Buen sitio para parar.** Un filtro es una plantilla que se pasea y pregunta. Se apilan: bordes, combinaciones, combinaciones de combinaciones. Y las respuestas las pone el cuerpo, que siente lo que los ojos no saben todavía.
>
> Lo que viene es ponerla a prueba. Primero te va a emocionar, y después te va a dar un disgusto.

---

## Parte 6 · Se reconoce

![Cuatro fotos de la mano sin pegatinas en posturas nuevas, con una cruz blanca sobre cada yema](imagenes/P3.8_se_reconoce.png)

Posturas que no ha visto nunca. Las cruces son **lo que dice la red**, pasado por tu fórmula de P2.4. No hay ni un color que la ayude. La mano se ha reconocido.

**¿Y cuando no se ve la yema?** El cuaderno te dirá que te fijes en los momentos en que un dedo se tapa a sí mismo. La cruz sigue ahí. Quise ponerle un número, y me llevé una sorpresa: en mis cien fotos de examen no había ni una yema tapada **del todo**. Medio tapadas, sí. Así que se las tapé yo. Un cuadrado gris de cuatro centímetros, encima de una yema:

| El cuadrado mide | Ese dedo falla | Los demás |
|---|---|---|
| nada | 4 mm | 4 mm |
| 4 centímetros | 6 a 8 | 4 |
| 6 centímetros, medio dedo | 13 a 19 | 4 a 6 |

Le tapas la yema **entera**, y se equivoca en 7 milímetros. Porque ve el resto del dedo, y ha aprendido que *un dedo así acaba allí*. Lo que no ve, lo **deduce**.

### 6.1 · ¿Qué está mirando?

¿Y si hace trampa, y mira otra cosa? Se le puede preguntar. Tapamos un cuadradito de la foto con gris, y miramos cuánto cambia la respuesta. Donde cambia mucho, **ahí estaba mirando**:

![Cuatro mapas de calor sobre la foto. Para cada dedo se enciende sobre todo la zona de ese dedo, y una mancha en el suelo por encima](imagenes/P3.8_donde_mira.png)

Para saber del índice, mira el índice. Para el pulgar, el pulgar. Nadie le ha dicho cuál es cuál.

Y fíjate en la mancha de **más arriba**, encima de los dedos, donde muchas veces solo hay suelo. ¿Por qué mira el suelo? Porque ahí estaría la yema **si el dedo estuviera estirado**. Que un sitio esté vacío también es información. Es el perro que no ladró, el del cuento de Sherlock Holmes.

---

## Parte 7 · El disgusto

### 7.1 · Cambiarle la habitación

Hasta aquí parece que ve como tú. Vamos a cambiarle el mundo **un poco**. Menos luz. El ojo, movido medio centímetro. Otro suelo. Tú ni lo notarías:

![La misma mano en cuatro mundos: todo igual falla 4 milímetros; con menos luz, 24; con el ojo movido, 16; con el suelo claro, 219](imagenes/P3.8_cuatro_mundos.png)

| | Falla |
|---|---|
| Todo igual | 3,8 mm |
| Menos luz | 24 |
| El ojo, medio centímetro al lado | 16 |
| Suelo claro | **219** |
| Contestar siempre lo mismo, sin mirar | 35 |

**Veintidós centímetros.** Más de un palmo. Con otro suelo le iría muchísimo mejor con los ojos cerrados. Y lo dice con la misma seguridad de antes.

¿Qué ha pasado? Que no ha aprendido «cómo es un dedo». Ha aprendido «cómo es un dedo **en esta habitación, con esta luz, sobre este suelo**». Para ella todo eso formaba parte de la pregunta. Nadie le dijo que el suelo no contaba. Es el maestro y los lazos, otra vez. Solo que ahora el lazo es la habitación entera.

Es sobreajuste. Y esta vez **no lo avisó ninguna curva**. Porque los datos del examen eran nuevos en las posturas, y viejos en todo lo demás.

> **Una red solo es de fiar en un mundo parecido al que la entrenó. El examen tiene que parecerse al día de trabajo.**

### 7.2 · Que haya visto de todo

El primer remedio es de sentido común. Si la luz va a cambiar, que **la vea cambiar mientras aprende**. Y no hace falta repetir ni una foto: basta con **multiplicar** cada una por un número al azar, entre 0,4 y 1,3. Más oscura, más clara. ¿Y la respuesta? La misma. El dedo no se ha movido.

*(El «Tu turno 4» es esa multiplicación. Una palabra, un asterisco y otra palabra. Hay un número por foto, y PyTorch se encarga de repartirlo por todos sus puntos.)*

Se llama **aumento de datos**: cambiar los ejemplos sin que cambie la respuesta. Y mira lo que hace, y lo que no:

| | Antes | Con luces variadas |
|---|---|---|
| Todo igual | 3,8 mm | 4,5 |
| Menos luz | 24 | **10** |
| El ojo, medio centímetro al lado | 16 | 18 |
| Suelo claro | 219 | 64 |

La luz, arreglada. Lo demás, no. **Solo aprende a ignorar lo que ha visto variar.** (Y paga un precio pequeño: cuando todo es igual, es un pelín peor. Saber de todo cuesta un poco de saber de lo tuyo.)

### 7.3 · Llevarlo hasta el final

El cuaderno lo deja ahí. Yo tenía curiosidad. Si aprende a ignorar lo que varía… hice otras dos mil fotos variándolo **todo**: suelos de cualquier gris, el ojo hasta un centímetro para cada lado, y las luces:

![Cuatro fotos de entrenamiento: con suelos claros y oscuros, con mucha y poca luz, y con la cámara un poco corrida](imagenes/P3.8_ver_de_todo.png)

| | Antes | Luces | **Todo variado** |
|---|---|---|---|
| Todo igual | 3,8 mm | 4,5 | 5,6 |
| Menos luz | 24 | 10 | **7,5** |
| El ojo, medio centímetro al lado | 16 | 18 | **8,1** |
| Suelo claro | 219 | 64 | **9,0** |

De 219 a 9. La red es la misma, los mandos son los mismos. Solo ha visto más mundo.

Y para que no te vengas arriba: con el ojo **dos** centímetros al lado, el doble de lo que vio variar, falla 32. Fuera de lo vivido, otra vez.

Esta idea, llevada al extremo, es la que en la etapa 14 permitirá sacar un robot del simulador y ponerlo en una mesa de verdad.

---

## Parte 8 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?**

3 072 grises. Ningún color, ninguna distancia. Se le escapa lo que no cabe en un punto. Y todo lo que **nunca ha visto cambiar**.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que el mundo es siempre su habitación. Y **no sabe que lo cree**. Cuando le cambias el suelo no dice «no entiendo lo que veo». Contesta un sitio a más de veinte centímetros, con la misma cara.

**3. ¿Cómo decide?**

Con 12 filtros, luego 24, luego 48, y al final una suma. Y usando cada dedo para contestar por ese dedo.

**4. ¿Qué ha cambiado dentro al aprender?**

Los filtros. Empezaron siendo ruido, y se han vuelto detectores. Nadie los ha dibujado.

**5. ¿Qué ayuda necesita ahora?**

**Variedad.** Ver su mano en muchos sitios. Y algo que la **avise** cuando no entiende. Y fíjate en que ya lo tiene: su cuerpo le dice dónde está la yema, y sus ojos, también. Si no coinciden, *algo pasa*. Es el tema 3.9.

---

## Parte 9 · Dónde está hoy el aprendizaje

Mira la cadena entera, que es de lo mejor del curso. La mano balbuceó. Con el plano de su cuerpo supo dónde estaban sus yemas **sin verlas**. Y con eso se enseñó a sí misma a **verlas**. Un sentido ha educado a otro.

**¿Y un bebé?** Desde los dos o tres meses se pasa las horas mirándose las manos. Mueve, siente y ve, todo a la vez. Lo que siente el brazo y lo que ven los ojos van juntos, y cada uno enseña al otro. Y nuestro cerebro también tiene neuronas que buscan bordes en una zona pequeñita de lo que vemos. Se descubrieron en gatos, hace más de sesenta años, y de ahí salió la idea de estas redes.

**Dónde falla la comparación.** Un bebé reconoce su mano de noche, con guantes y en casa de los abuelos. Ha visto un mundo que no para de cambiar. Nuestra red solo ha visto una habitación.

---

## Parte 10 · El hito

**Menos de 10 milímetros con un dedo, y menos de 20 con la mano entera.** Sin pegatinas y con fotos recién hechas. Y con **menos luz**, menos de 15: para eso hace falta tu último ejercicio.

| | Falla | El tope |
|---|---|---|
| Un dedo | 2,9 mm | 10 |
| La mano entera | 3,3 | 20 |
| La mano entera, con menos luz | 9,5 | 15 |

| Línea | Cómo leerla |
|---|---|
| `imagen.mean(axis=2)` | La media de rojo, verde y azul: el gris. Aplasta las tres hojas de papel cebolla |
| `[:, None]` | Añade una dimensión. PyTorch quiere saber cuántos canales de color hay: uno |
| `torch.nn.Flatten()` | Pone todos los mapas en una sola fila de números |
| `borde.T` | El mismo filtro, tumbado. La traspuesta de C3.6 |
| `extent=[0, 64, 48, 0]` | Para que el mapa pequeño se dibuje estirado encima de la foto |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P3.7.

| Orden | Qué hace |
|---|---|
| `quitar_pegatinas()` | Pinta las yemas del gris de la goma |
| `fotografiar(ordenes)` | Va a cada postura y hace una foto de 64 × 48. Apunta los sensores y, para el examen, los sitios de verdad |
| `entrenar_ojos(…)` | El bucle de P3.5, con fotos en vez de ángulos. Al final da pasos más cortos, como el que afina una guitarra |
| `pasar_filtro(imagen, filtro)` | Usa la convolución de PyTorch con un filtro escrito a mano |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| `mat1 and mat2 shapes cannot be multiplied` | Alguna capa no reduce a la mitad. Revisa `stride=2` y `padding=1` |
| Falla unos 37 mm y no baja | Contesta siempre la media: no está aprendiendo. Revisa las etiquetas |
| Tarda muchísimo | Cierra otros programas. Tres celdas entrenan redes, y cada una puede llevar un minuto |
| Muy bien en el examen y fatal en el vídeo | Las fotos del vídeo no se hacen igual que las de entrenar: luz, tamaño o colores. Ya sabes lo que pasa |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Filtro | Una plantilla pequeña de números que se pasea por la foto |
| Capa convolucional | Muchos filtros a la vez, que se aprenden |
| Mapa | Lo que sale de un filtro: dónde ha encontrado lo suyo |
| Autosupervisado | Que aprende con respuestas que se pone él mismo |
| Aumento de datos | Cambiar los ejemplos sin que cambie la respuesta |

Que un sentido enseñe a otro vuelve en la etapa 4, con el tacto. Las redes convolucionales, en el 6.3 y el 7.3, para ver un cubo y un vaso. Cambiar la luz a propósito, en la etapa 14. Y tapar para ver qué cambia, en el 3.10, pero **dentro** de la red.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y se acabó la trampa | Recuadro y Parte 1 |
| 3. Un filtro: un detector que se pasea | Parte 2 |
| 4. La red convolucional | Parte 3 |
| 5. El cuerpo enseña a los ojos | Parte 4 |
| 6 y 7. Un dedo, y la mano entera | Parte 5 |
| 8 y 9. Lo que ve la mano, y qué está mirando | Parte 6 |
| 10. La mente del robot: qué la rompe | Partes 7 y 8 |
| 11. Dónde está el aprendizaje | Parte 9 |
| 12. Hito 3.8 | Parte 10 |
| 13 a 15. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Dos horas, y cuatro «Tu turno». Pártelo, si quieres, después del apartado 7.

La imagen para llevarte: dos gemelas sin lazo, muertas de risa. Y una madre en la puerta, con un bocadillo, que no duda.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Te he dicho que un filtro se pasea, y no te he explicado por qué eso es **tan** buena idea. En la carta de C3.8 hay un experimento que no se olvida: dos redes aprenden a buscar una yema que sale siempre en la mitad izquierda de la foto. Y un buen día aparece en la derecha. Si hoy algo se te atasca, serán los tamaños de la Parte 3.2. Coge el dibujo del tren, tápalo, e intenta decir de memoria los cuatro tamaños de mapa. Mitad, mitad, mitad. Ya está.
