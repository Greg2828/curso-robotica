# Carta del cuaderno P10.1

## El nudo de los zapatos

*Para leer antes de abrir `P10.1_mira_como_lo_hago.ipynb`. Va después de la carta de C9.5. Con esta empieza la etapa 10.*

---

Querido nieto:

A atarte los zapatos te enseñé yo. Tú no te acuerdas.

Me senté a tu lado, en el escalón. **A tu lado**, no enfrente. Si me ponía enfrente lo veías todo del revés. Y te dije: «Mira cómo lo hago».

Lo hice despacio. Una oreja, la vuelta, el agujero, tirar. Tú no quitabas los ojos. Lo hice otra vez. Y otra.

—¡Ya sé! —me dijiste.

Te miré las manos. Hacías una oreja, dabas la vuelta, buscabas el agujero y tirabas. Perfecto. Clavado.

En el **aire**. No tenías los cordones cogidos.

Me reí tanto que se asomó tu abuela. Pero me quedé pensando, y todavía lo pienso. Los gestos estaban **todos**. Y no servían para nada. Te sabías el baile, y no sabías para qué era.

Tardaste dos semanas más en atártelos.

Hasta hoy, tu mano lo ha aprendido todo **probando**. En esta etapa va a aprender de otra manera. Mirando a quien ya sabe. Y quien ya sabe, esta vez, eres tú.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P8.1:** la máquina sabe encontrar los ángulos del brazo que ponen la mano en un sitio.
>
> **De P2.5:** el robot del álbum. Buscaba el recuerdo más parecido, y lo repetía.
>
> **De P3.5:** un ejemplo es una entrada, y su respuesta buena.

---

## Parte 1 · El muro

Hay tareas largas en las que acertar **por casualidad** no pasa nunca. Nadie aprende a atarse los zapatos probando nudos al azar.

> **¿Qué hay que apuntar cuando alguien enseña, para que otro pueda aprender de ello?**

---

## Parte 2 · Un mando de cuatro números

La tarea de toda la etapa es esta: **coger la pieza azul y dejarla en el círculo amarillo**.

![Ocho fotos del brazo. Baja, coge el cilindro azul, lo lleva por el aire y lo deja en un círculo amarillo](imagenes/P10.1_la_tarea.png)

El brazo y la mano tienen 22 motores. Nadie puede llevar 22 motores con un ratón. Así que se reparte el trabajo:

| Quién | Qué decide |
|---|---|
| Quien enseña | **Cuatro** números, diez veces por segundo: `x`, `y`, `alto` y cuánto `cierra` |
| La máquina | Los 22 ángulos que hacen falta para cumplirlo |

A esto se le llama **teleoperar**. Llevar un robot a distancia. Así se enseña hoy a la mayoría de los robots que aprenden mirando.

Primero, un programa que ya sabe hacerlo. Lo llaman el **experto**. Tarda 6,6 segundos: 66 órdenes de cuatro números. Una lista de 66 filas y cuatro columnas, y ahí dentro está la tarea entera.

Eso es una **demostración**. Alguien que sabe, haciéndolo una vez.

---

## Parte 3 · Ahora, tú

### 3.1 · Del dibujo a la mesa

Vas a llevar la mano por un dibujo de la mesa, vista desde arriba. El dibujo mide en **píxeles**, y la mano, en **milímetros**.

La esquina de arriba a la izquierda es el punto x = 820, y = 620. Al bajar por el dibujo, x disminuye. Al ir a la derecha, disminuye y. Y cada milímetro son 0,6 píxeles.

La columna 372. ¿Cuánto es `y`? 372 píxeles entre 0,6 son 620 milímetros. 620 − 620 = **0**. Justo en medio de la mesa.

*(El «Tu turno 1»: `IZQUIERDA - columna / ESCALA`. Una resta y una división. Es lo que hace un mapa: una escala, y un punto de partida.)*

### 3.2 · Cinco piezas, tres clics

Aquí va el momento bueno de la etapa, y te lo digo para que no tengas prisa. Cinco piezas. En cada una:

1. **Clic en la mano**, abajo. Ella sola baja a la altura de la mesa.
2. Mueve el ratón, sin apretar. Acércate a la pieza **por detrás**, con la boca de la mano mirando hacia ella, hasta que quede dentro. **Clic**: cierra y levanta.
3. Llévala al círculo amarillo. **Clic**: la posa y abre.
4. Aparta la mano **hacia atrás**. Al cabo de un segundo sale la siguiente.

Al acabar pulsas «Copiar el texto», y lo pegas entre las comillas de la celda siguiente.

No tiene que salir perfecto. Que se note que eres una persona es parte de la gracia. Y si lo dejas vacío, el cuaderno usa cinco trazos de ejemplo. Pero los buenos son los tuyos.

### 3.3 · Dos estilos

![Un mapa de la mesa. En gris, el camino del programa para cinco piezas: arcos limpios. En verde, el de una persona: se tuerce, duda, da rodeos](imagenes/P10.1_dos_estilos.png)

En gris, el programa. Siempre el mismo arco. En verde, una persona. Se tuerce, duda y tarda más. Y **las dos valen**.

Guarda esta idea. Hay muchas maneras buenas de hacer lo mismo. En 10.6 dará un problema muy serio.

---

## Parte 4 · Qué se apunta

### 4.1 · Tres cosas

Con las órdenes solas no basta. Es el baile sin cordones. El día de mañana, una red tendrá que decidir **mirando**: «veo esto, siento esto, ¿qué hago?». Así que en cada décima de segundo se apuntan tres cosas. La **foto** de la palma. Lo que **siente**: dónde está la mano y cuánto están cerrados los dedos. Y la **orden**.

### 4.2 · La trampa

En cada décima hay **dos** fotos posibles. La de antes de obedecer la orden, y la de después. ¿Cuál se guarda con ella?

Piensa en cuándo se usará. La red verá la foto de **ahora**, y tendrá que decir la orden que viene. Nunca tendrá la foto de lo que aún no ha pasado.

La de **antes**.

*(El «Tu turno 2»: `return antes, orden`.)*

Es el error más corriente al montar un conjunto de demostraciones. Y es de los malos. No da ningún aviso. El archivo se guarda, la red entrena, y luego el robot va siempre una décima por detrás.

### 4.3 · Por dentro

![Tres gráficas de una demostración, segundo a segundo. Lo que le falta a la mano para llegar a la orden, lo que cierran los dedos y lo que se ve de azul en la foto](imagenes/P10.1_por_dentro.png)

- **La orden va por delante.** La mano tarda un par de décimas en llegar. Cuando más, 119 milímetros.
- **Los dedos nunca llegan al 1.** Se les manda cerrar del todo, y se quedan en 0,81. La pieza no les deja más. Eso es **apretar**. Y la cámara no puede verlo. Una mano que aprieta y otra que solo roza salen iguales en la foto.
- **La pieza no desaparece del todo** al cogerla. El ojo ve la tapa por el hueco de los dedos.

---

## Parte 5 · Cuarenta y cinco más

### 5.1 · Tirar las malas

Un experto de verdad también falla. A propósito, al programa le han **estropeado la vista**: cree que la pieza está unos milímetros más allá. Casi siempre le sale bien. Alguna vez, no.

Una demostración mala enseña a hacerlo mal. Hay que decidir cuáles se quedan. A menos de 20 milímetros de la marca, **y** de pie. A 4 y derecha: sí. A 35: no. A 4, pero tumbada: no.

*(El «Tu turno 3»: `lejos < BIEN_DEJADA and inclinada < 5`. Las dos cosas.)*

### 5.2 · Una caja de llaves con etiquetas

Las 50 tienen duraciones distintas. No caben en una tabla rectangular. El truco que usa todo el mundo es ponerlas **una detrás de otra**, en una tabla muy larga, con una columna que dice de quién es cada fila.

Para sacar una, te quedas con sus filas. Tabla (10, 11, 20, 21, 22). Demo (0, 0, 1, 1, 1). La número 1: **(20, 21, 22)**.

*(El «Tu turno 4»: `tabla[demo == cual]`.)*

Y una **ficha**. Es lo que más se olvida. ¿Milímetros o metros? ¿La foto es de antes, o de después? Dentro de un año no te acordarás ni tú. En casa hay un cajón con catorce llaves, y tu abuela no sabe de qué es ninguna.

> **Buen sitio para parar.** Se apunta lo que se ve **antes** de obedecer, y la orden. Se tiran las malas. Y se escribe la ficha. Pero ejecuta antes la celda que guarda el archivo.

---

## Parte 6 · ¿Repetir es saber?

### 6.1 · En el aire

Ya se puede repetir cualquiera de las 50, orden por orden. Sale clavada. ¿Ha aprendido la mano a hacerlo?

Repite cada vez una, pero le **mueven la pieza** antes de empezar:

| Pieza movida | Le sale bien, de 12 |
|---|---|
| 0 mm | **12** |
| 10 | 10 |
| 20 | 7 |
| 40 | 6 |
| 60 | 6 |
| 120 | **2** |

No ha aprendido nada. **Se lo sabe de memoria.** Un poco de descuido lo perdona la mano, que es grande y abraza la pieza. Más allá, cierra en el aire.

Una oreja, la vuelta, el agujero, tirar.

### 6.2 · La que más se parece

Pero tiene 50, no una. ¿Y si antes de empezar **mira** la pieza, busca la demostración que empezaba con una foto más parecida, y repite esa? Es el álbum de P2.5.

¿Cuánto se diferencian dos fotos? Se restan, se quitan los signos, y se hace la media de todo. Una foto entera a 40, y otra a 10: **30**. Con una a 50: **10**. Gana la segunda.

*(El «Tu turno 5»: `np.abs(fotos - foto).mean(axis=(1, 2, 3))`. Los tres ejes son filas, columnas y colores. El primero, el 0, es la lista de fotos, y ese no se toca.)*

Con una sola demostración acierta la mitad. Con las cincuenta, casi todas: 83 de 96. **Sin entender nada.** Mira, elige y repite.

¿Y entre una y cincuenta? Lo medí en mi ordenador, con 48 piezas nuevas:

| Tiene… | Bien, de 48 |
|---|---|
| 1 demostración | 20 |
| 3 | 25 |
| 5 | 23 |
| 10 | 26 |
| 20 | 28 |
| **45** | **37** |

Sube, pero qué despacio. De 1 a 20 demostraciones, veinte veces más trabajo, ocho piezas más. Quien solo sabe repetir necesita que le hayas enseñado **casi** cada caso.

(Y la fila de cinco sale peor que la de tres. ¿Más es menos? No. Es que importa **cuáles** te tocan. Sigue leyendo.)

### 6.3 · Quién enseña mejor

Aquí hay una lección que vale por todo el cuaderno. Cinco demostraciones de los trazos ganaban de largo a cinco del programa. ¿Será que las personas enseñan mejor? Es lo que uno **querría** creer. Así que lo comprobaron con 96 piezas:

| Cinco demostraciones… | Bien, de 96 |
|---|---|
| Del programa, en cinco sitios al azar | 49 |
| De los trazos, en sus cinco sitios | 71 |
| Del programa, **en esos mismos cinco sitios** | **72** |

No es **quién** enseña. Es **dónde** estaba la pieza.

Cuatro de esos sitios están lejos. Para llegar hasta allí, la mano barre lo que hay antes, y si la pieza está más cerca de lo que cree, la recoge por el camino.

> **Cuando recojas datos, piensa primero dónde.**

---

## Parte 7 · La mente del robot

### 7.1 · Memoria, y nada más

Este robot no tiene red. Tiene **memoria**. Tres pruebas:

| Prueba | Bien, de 12 | Diferencia con la foto elegida |
|---|---|---|
| Piezas donde siempre | 10 | 0,27 |
| Piezas **fuera** de la zona | **0** | **0,44** |
| Se la mueven a mitad | **0** | 0,24 |

Si se la mueven cuando ya ha empezado, sigue como si nada. Mira una vez, y **cierra los ojos**.

Y mira la columna de la derecha. Fuera de la zona, la diferencia sube a 0,44. Ahí había un **aviso**: «esto no se parece a nada de lo mío». Pero nadie le ha dicho que lo mire. Coge la menor, sea la que sea, y falla las doce.

**No sabe que no sabe.**

### 7.2 · ¿Y si se lo decimos?

Pues díselo, pensé yo. Que si no se parece a nada, se **niegue**. Probé con distintas rayas:

| Se niega si la diferencia pasa de… | Lo intenta, de 48 | Le salen bien | Fuera de la zona |
|---|---|---|---|
| Nunca se niega | 48 | 37: tres de cada cuatro | Falla las 24 |
| 0,40 | 35 | 30 | Se niega las 24 |
| **0,35** | 29 | **26: nueve de cada diez** | Se niega las 24 |
| 0,25 | 22 | 20 | Se niega las 24 |

Las 24 de fuera las rechaza **todas**, ponga la raya donde la ponga. Con una línea de programa. De darse 24 golpes a no darse ninguno.

Dentro tiene un precio. Con la raya en 0,35 deja pasar 19 piezas, y once de esas las habría hecho bien. Ahora, cuando dice «voy», va.

¿Merece la pena? Depende de lo que cueste cada cosa. Si fallar es romper un vaso, sí. Si es que alguien se acerque a mover la pieza un poquito, también. Eso no lo decide el robot. Lo decides **tú**.

### 7.3 · ¿Y si mezcla?

Y la otra idea. En vez de copiar una entera, que haga la **media** de las dos que más se parezcan:

| | Bien, de 48 |
|---|---|
| Copia la más parecida | 37 |
| La media de las dos más parecidas | 40 |
| La media de las tres | 40 |

Un poquito mejor. Tres piezas de 48 pueden ser suerte, así que no lo juro. Pero tiene sentido. Una pieza que cae **entre** dos demostraciones pide un gesto entre los dos.

Ojo, que aquí hay una trampa escondida. Sale bien porque las que se parecen van todas por el mismo lado. ¿Y si una rodea por la izquierda y la otra por la derecha? La media va **por en medio**. Guárdatelo para 10.6.

### 7.4 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Cincuenta tardes ajenas, segundo a segundo |
| ¿Qué cree que pasará? | Que hoy será como una de esas cincuenta. Siempre |
| ¿De qué duda? | De nada. Y tenía el aviso delante |
| ¿Qué mira? | Una foto, al empezar. Luego cierra los ojos |
| ¿Dónde lo tiene guardado? | En un archivo. Por dentro no ha cambiado ni un número |

Le hacen falta dos cosas. **Mirar todo el rato.** Y poder **mezclar** lo que vio en varias. Es lo que hará la red de 10.2.

---

## Parte 8 · Dónde está hoy el aprendizaje

En el archivo. La mano no ha cambiado. Lo que hay de nuevo es **experiencia ajena**, ordenada para que se pueda aprender de ella.

**¿Y una persona?** Un bebé de un año y pico imita. Ve a su padre barrer, coge la escoba y la menea. Al principio copia el gesto, sin saber para qué sirve. Justo lo que ha hecho hoy la mano.

**Dónde falla la comparación.** El bebé te ve desde **fuera**, y con otro cuerpo. Tiene que adivinar qué músculos mover. A la mano se lo hemos dado traducido: las órdenes eran ya las suyas. En C10.1 verás lo que cuesta esa traducción. Y un bebé pronto entiende **para qué** barres.

---

## Parte 9 · El hito

**Un conjunto que cualquiera puede cargar y repetir.** El hito olvida todo lo que tiene en la memoria, y se queda solo con el archivo. De ahí tiene que sacar las 50, al menos tres hechas con trazos, y repetirlas una por una, clavadas. Y con 20 piezas en sitios nuevos, acertar 12.

En el cuaderno: 50 de 50, y 17 de 20.

| Línea | Cómo leerla |
|---|---|
| `leer_trazos(MI_TEXTO or EJEMPLO)` | Si tu texto está vacío, usa el de ejemplo |
| `[ve[0] for ve, _ in apuntes]` | De cada pareja, lo que veía. Y de eso, la foto |
| `np.repeat(np.arange(50), largos)` | Repite cada número de demostración tantas veces como filas tiene |
| `np.kron(foto, np.ones((4, 4, 1)))` | Agranda la foto: cada píxel pasa a ser un cuadro de 4 por 4 |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `obedecer(orden)` | Cumple una orden de cuatro números durante una décima |
| `experto(x, y, prisa)` | La lista de órdenes del programa, sabiendo dónde está la pieza |
| `lo_que_ve()`, `lo_que_siente()` | La foto pequeña, y los cuatro números de los sensores |
| `como_ha_quedado()` | A cuántos milímetros de la marca, y cuánto se inclina. Es para corregir |
| `lienzo(sitios)` | El dibujo donde llevas la mano. Está en JavaScript, el idioma de las páginas web. No hace falta entenderlo |

**Lo que está simplificado.** El dibujo no tiene física: la pieza se pega a la mano al cerrar. Quien decide si ha salido bien es la simulación. Y en la vida real se teleopera viendo al robot en directo.

**Lo que no se ha comprobado.** El lienzo está probado con un ratón simulado, en Chromium y dentro de JupyterLab. En Colab, y con el dedo en una tableta, debería ir. Pero no está probado.

| Qué ves | Qué pasa |
|---|---|
| El dibujo no aparece | Ejecuta otra vez la celda. En GitHub no se ve nunca: hay que abrir el cuaderno en Jupyter o en Colab |
| «Ahí cerraría en el aire» | La pieza no está dentro de la mano. Acércate hasta que el círculo azul quede en la boca |
| Tus piezas acaban a cientos de milímetros | Repasa `a_milimetros`. Si solo falla una, la has empujado al llegar |
| «La … no se repite igual» | La foto guardada no es la de antes, o se mezclan demostraciones |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Demostración | Una tarea hecha una vez por quien sabe, apuntada instante a instante |
| Teleoperar | Llevar un robot a distancia, con un mando, un ratón o un guante |
| Experto | Quien enseña. Puede ser una persona o un programa |
| Conjunto de datos | Muchas demostraciones juntas, con su ficha |

Este archivo entrena la red de 10.2, y las de 10.3, 10.4 y 10.5. Y el que repite la más parecida se queda como **rival**. Si una red no la mejora, no vale la pena.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Un mando de cuatro números | Partes 1 y 2 |
| 3. Ahora, tú | Parte 3 |
| 4. Qué se apunta | Parte 4 |
| 5. Cuarenta y cinco más, y tirar las malas | Parte 5 |
| 6. Un archivo que entienda cualquiera | Parte 5 |
| 7. ¿Repetir es saber? | Parte 6 |
| 8. La mente del robot | Parte 7 |
| 9. Dónde está el aprendizaje | Parte 8 |
| 10. Hito 10.1 | Parte 9 |
| 11 a 13. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cinco «Tu turno». Más el rato que quieras jugar con el lienzo. No lo cuentes como tiempo perdido: es la primera vez que un robot aprende de **ti**.

La imagen para llevarte: un niño en un escalón, atándose con todo cuidado un nudo de aire.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** El día que te salió no dijiste nada. Te levantaste, anduviste hasta la verja y volviste, mirándote los pies. En la carta de C10.1, mi madre hace rosquillas. Si hoy algo se te resiste, enséñale a alguien a hacer un nudo por teléfono. Verás todo lo que se te olvida apuntar.
