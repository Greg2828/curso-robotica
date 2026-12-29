# Carta del cuaderno P5.1

## El golpe de la radio

*Para leer antes de abrir `P5.1_el_timbre.ipynb`. Va después de la carta de C4.6. Aquí empieza la etapa 5, y con ella el bloque «Aprender de la experiencia».*

---

Querido nieto:

En casa de mis padres había una radio de válvulas, grande como una maleta, que funcionaba **a golpes**. Se quedaba muda, le dabas un porrazo, y volvía. A veces.

Cada uno tenía su teoría. Mi padre le daba en lo alto, con la palma. Mi hermano, un puñetazo de lado. Un domingo de fútbol le di yo un codazo sin querer, y sonó. ¡El codazo! Durante una semana fui el hombre de la casa: «Apartaos, que yo sé». Y le daba codazos, y codazos, y aquello no sonaba ni a tiros.

La única que siempre acertaba era mi madre. Un toquecito seco, abajo, a la derecha. Cien de cien. Nadie se lo había enseñado. Tampoco sabía qué había dentro. «Es que llevo años dándole», decía.

Fíjate en lo que tenía mi madre para aprender. Nadie le dijo nunca *«más a la izquierda»*, ni *«te ha faltado un poco»*. Solo sabía una cosa después de cada golpe: **suena, o no suena**.

Hoy le quitamos a la mano todas las muletas, y la dejamos delante de la radio. Se llama **aprendizaje por refuerzo**, y es el corazón de este curso.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C2.5:** la probabilidad es la parte de las veces que algo ocurre, si lo repites muchísimo.
>
> **De P2.3:** un motor no hace dos veces lo mismo. Tiembla, y se queda a un par de grados.
>
> **De P2.5:** la mano ya sabe moverse al azar. Entonces balbuceaba sin buscar nada. Hoy busca.

---

## Parte 1 · El muro

Hasta hoy, cada vez que le pedías algo, la mano podía medir **por cuánto** había fallado. Diez filas. Tres milímetros. Medio newton. Con eso, corregir es fácil: si te has pasado, afloja. Toda la etapa 3 va de ahí.

Hoy hay un **timbre** en una pared. Si hunde el botón, se enciende una bombilla.

![Dos fotos de la mano con el índice estirado hacia una pared con un botón azul. En la primera, la bombilla de encima está apagada. En la segunda, encendida, blanca](imagenes/P5.1_luz_o_no_luz.png)

A la izquierda, no. A la derecha, sí. Y eso es **todo** lo que va a saber. Nadie le dice que hay un botón. Nadie le dice que hay que hundirlo. Si se ha quedado a un milímetro, ve lo mismo que si se ha quedado a un palmo: no luz.

Prueba a bajar una cuesta con eso. No hay cuesta. Es un campo llano, a oscuras, y en algún sitio hay un pozo iluminado.

> **¿Cómo se aprende algo, si lo único que te dicen es «sí» o «no»?**

---

## Parte 2 · Una luz es una nota

Lo primero es decidir qué es un intento. Un **gesto** son cuatro números: a cuántos grados va cada motor del índice. El dedo sale recogido, se estira hacia esa postura, y ya está. No hay correcciones a mitad de camino. Un porrazo a la radio.

Y lo segundo, convertir la foto del final en una **nota**. Un 1 si hay luz. Un 0 si no.

¿Cómo sabe que hay luz? Mira un trocito de su propia foto, el de la bombilla. Apagada, esos puntos valen unos 30. Encendida, unos 250. Pones la raya en 100, y sobra sitio por los dos lados.

*(El «Tu turno 1» es esa raya. La media del trocito, ¿pasa de 100? La respuesta es un sí o un no, y `float(...)` lo convierte en 1.0 o 0.0.)*

A esa nota, en refuerzo, se la llama **recompensa**. Y hay algo que no quiero que se te escape: ¿quién la pone? **Su propio ojo.** No hay un profesor. Mueve, mira qué ha pasado, y eso es todo lo que hay.

---

## Parte 3 · Probar al azar

¿Por dónde empiezas, si no sabes nada? Por cualquier sitio.

La mano se inventa cuatro números al azar, cada uno entre lo mínimo y lo máximo de su motor, y prueba. Y otra vez. **Trescientas** veces.

*(El «Tu turno 2» es inventarse el gesto. `azar.uniform(MINIMO, MAXIMO)` saca los cuatro de una vez, porque el mínimo y el máximo son tablas de cuatro.)*

![La foto de la mano y la pared, llena de puntos blancos repartidos por todas partes, donde acabó la yema en cada intento. Unos pocos, amarillos, cerca del botón](imagenes/P5.1_trescientos_intentos.png)

Cada punto es donde acabó la yema en un intento. En amarillo, los que encendieron la luz. De trescientos, en mi prueba, **dieciséis**.

Son pocos. Pero ya tiene algo que hace medio minuto no tenía: gestos que **funcionan**. Con eso, ¿hemos acabado? Cogemos el primero que funcionó, y a vivir.

Cogemos ese primero, y lo repetimos cien veces. Enciende la luz… **29**.

El codazo.

---

## Parte 4 · ¿Suerte o acierto?

### 4.1 · Qué ha pasado

No hay nada roto. Los motores tiemblan un par de grados. Aquel gesto pasa **rozando** el borde del botón. Un día le da, y al siguiente no. Y el día que lo probamos, le dio.

El cuaderno es honrado con esto, y me gusta que lo sea. Dice que el azar está elegido para que se vea bien. Probó con 18 azares distintos, y en 11 el primero que funcionó acertaba menos de 90 de cada 100. En los otros 7 era bueno. Yo he hecho quince vidas por mi cuenta, y sale lo mismo: algunos primeros valían el 100, y otros, el 2, el 4 o el 12.

Y ahí está la gracia. Con un solo acierto, **no hay manera de saber en cuál de los dos casos estás**. Yo no era tonto con mi codazo. Yo tenía un dato. Uno.

### 4.2 · Repetir

La única forma de saberlo es repetir. Si lo repites muchas veces y haces la media de las notas, sale un número que ya no depende de la suerte de un día. Se llama **valor esperado**, o a secas, **valor**. Con notas de 0 y 1, es la probabilidad de acertar.

*(El «Tu turno 3» es una media. La lista de notas ya está hecha.)*

Hacemos eso con los dieciséis. Todos habían encendido la luz una vez. Todos parecían iguales:

![Dieciséis barras de menor a mayor. Las primeras, de un 5 a un 48 por ciento. Las cuatro últimas, en verde, cerca del 100](imagenes/P5.1_todos_funcionaron_una_vez.png)

Uno vale un 5 por ciento. Otros, un 30. Y **cuatro** valen casi cien. El codazo, el puñetazo de mi hermano, y el toquecito de mi madre.

> **Una nota suelta te dice qué ha pasado. Solo la media de muchas te dice lo que vale lo que haces.**

Vale para un robot, para una receta, y para el que ha ganado tres veces seguidas en la bolsa.

> **Buen sitio para parar.** La recompensa es la única pista, y se la pone ella misma, mirando. Al azar se encuentra algo que funciona. Y acertar una vez no significa casi nada.
>
> Lo que viene es cómo llegar del codazo al toquecito.

---

## Parte 5 · Apuntar al medio

### 5.1 · La diana

Encontrar los buenos ha salido caro. Trescientas pruebas, y luego repetir todos los que funcionaron. Y total, para quedarnos con uno que cayó ahí por casualidad. ¿Y si solo tuviéramos el **malo**, el primero? ¿Se puede arreglar?

Piensa en una diana, y en que te tiembla el pulso. ¿A dónde apuntas? A un sitio que dé en la diana, no: el borde también da, a veces. Apuntas al sitio que está **más lejos de todos los bordes**. Al centro.

¿Y cómo encuentras el centro, si no ves la diana? Así: prueba muchos gestos **parecidos** al tuyo. Unos aciertan, y otros no. Quédate con los que aciertan, y haz la **media**. Si tu gesto estaba en la orilla, los que aciertan estarán casi todos hacia dentro. Y la media tirará de ti hacia allí.

A mano, con dos motores. Tres gestos, y aciertan los dos últimos:

```text
     (0, 0)     nota 0       fuera
     (2, 4)     nota 1  ┐
     (4, 8)     nota 1  ┘    la media, columna a columna:   (3, 6)
```

*(El «Tu turno 4» es eso en una línea. `gestos[notas == 1]` son las filas de los que aciertan. Y la media, `axis=0`, que es aplastar las filas y quedarte con una sola: la del gesto medio.)*

### 5.2 · Rondas

No se hace de una vez. En la primera ronda se prueban 50 variantes muy distintas. Se busca el centro. En la segunda, otras 50 **alrededor del nuevo**, un poco más parecidas. Y así cinco rondas, cada vez más finas. Como quien afina una radio: primero vueltas grandes, luego un pelo.

Y con una precaución. Antes de cambiarse al gesto nuevo, lo repite veinte veces, y repite el viejo otras veinte. Solo se cambia si gana. Un centro mal calculado podría caer fuera.

Cogí a propósito **el peor** de los dieciséis, uno que valía el 9 por ciento:

| | Aciertos de cada 100 |
|---|---|
| El peor, tal como salió | 9 |
| Después de **una** ronda | **100** |
| Después de cinco | 100 |

Una ronda. Cincuenta variantes, y ya era el toquecito de mi madre.

Y en las quince vidas que probé, empezando cada una de cero, el gesto pulido acabó acertando **cien de cien. En las quince**. También la que empezó con un 2. No hace falta tener buena estrella. Hace falta mejorar lo que te ha tocado.

Probar cerca, quedarse con lo que funciona, y repetir. Es de una sencillez insultante, y con ella se han entrenado robots de verdad. Se llama **método de la entropía cruzada**. El nombre es mucho más difícil que la idea.

### 5.3 · La isla

![Una nube de puntos según dos de los motores. Los verdes, que encienden la luz, forman una isla. Una línea naranja va de la orilla al centro](imagenes/P5.1_la_isla.png)

Cada punto es un intento. En verde, los que encienden. Es la **isla** de los gestos que funcionan, vista desde un avión. La línea naranja es el camino del nuestro: del borde, al medio. (La isla tiene en realidad cuatro dimensiones, una por motor, y aquí solo ves dos. Por eso hay grises mezclados con los verdes. Y la hilera pegada a la izquierda son gestos que se pasaban del tope del motor, y se han quedado en 0.)

### 5.4 · Lo que se nota al temblar

Un gesto en medio de la isla aguanta sus propios errores. Para verlo, le cambié el pulso a la mano:

| Temblor de los motores | El de la orilla | El pulido |
|---|---|---|
| Ninguno | **0** de cada 100 | 100 |
| 2 grados, lo normal | 5 | 100 |
| 4 | 13 | 100 |
| 8 | 25 | 81 |

(Hace un momento el de la orilla valía 9, y aquí sale 5. Es el mismo gesto, y son cien tiradas nuevas: bailan. Cuánto bailan, en la carta de C5.1.)

Mira la primera columna. Sin temblor, el de la orilla **no acierta jamás**. Está fuera. Solo daba en el botón cuando se equivocaba. Aquella primera vez, la luz se encendió porque el dedo **no hizo** lo que le habían mandado.

Me acordé de mi codazo, y me entró la risa.

---

## Parte 6 · Lo que ve la mano

La nota le entra por el ojo. ¿Y si se lo tapas? El timbre funciona igual. El dedo es el mismo. Trescientos intentos, y notas de 1: **cero**. No aprende nada. No porque lo haga peor, sino porque no se entera de cuándo lo hace bien.

Vuelve a mirar la foto de los trescientos puntos. Hay blancos **pegados** a los amarillos. Algunos son el temblor. Y en otros, la yema está en el mismo punto de la foto, pero más cerca o más lejos de la pared. Con un solo ojo, eso no se ve. Lo sabes desde P2.4.

Lo bonito es que **le da igual**. No tiene que resolver la profundidad. No tiene que saber dónde está el botón. Le basta con la luz.

---

## Parte 7 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?**

Una luz. Se le escapa **todo lo demás**. Que hay un botón, que hay que hundirlo, que está en un sitio. Lo tiene delante, en la misma foto. Y nadie le ha dicho que mire ahí.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que el mundo no cambia. *Prueba 1*: alguien mueve el timbre dos centímetros y medio. En la foto se ve de sobra. El gesto que valía 100 vale ahora **0**. Va al sitio de antes, tan decidido.

**3. ¿Cómo decide?**

No decide. Repite. Ha guardado **un** gesto, el mejor que encontró.

**4. ¿Qué ha cambiado dentro al aprender?**

Cuatro números. Nada más. Es poquísimo. Y ya tiene lo esencial, lo que va a tener hasta el final del curso: actuar, recibir una nota, y cambiar.

**5. ¿Qué ayuda necesita ahora?**

Dos. La primera, mirar **antes** de actuar, y que el gesto dependa de lo que ve. Es el tema 5.2.

La segunda es una nota honrada. *Prueba 2*: la bombilla está fundida. Pulsa el botón de verdad, muchas veces, y su nota suma **0**. Lo ha hecho bien y no lo sabrá nunca. *Prueba 3*, al revés: la bombilla está siempre encendida. Aprende enseguida un gesto con nota **100**. ¿Cuántas veces pulsa el timbre? **Ninguna.**

Y no se ha equivocado. Ha hecho exactamente lo que le pedíamos, que era sacar buena nota. Lo que no ha hecho es lo que **queríamos**. Entre esas dos cosas cabe un mundo. Guárdate esa idea, porque tiene su propio tema, el 5.10, y da un poco de miedo.

---

## Parte 8 · Dónde está hoy el aprendizaje

Compáralo con todo lo de antes. En la etapa 3, cada ejemplo traía la **respuesta correcta**: con estos ángulos, la yema está aquí. Hoy nadie le ha dado la respuesta. Le han dicho si estaba bien. Es la diferencia entre que te enseñen la solución del examen, y que te enseñen la nota.

**¿Y un bebé?** En los años sesenta, la psicóloga Carolyn Rovee-Collier ató una cinta del tobillo de bebés de unos tres meses al móvil que colgaba sobre su cuna. Si pataleaban, el móvil bailaba. A los pocos minutos pataleaban muchísimo más. Nadie se lo explicó. Hicieron algo, pasó algo interesante, y lo repitieron.

**Dónde falla la comparación.** El bebé no necesitó trescientos pataleos al azar. Y el móvil le interesó **solo**, sin que nadie decidiera que eso valía un punto. Aquí la nota la has puesto tú. De dónde sale lo que a uno le interesa es una pregunta de las grandes, y volveremos a ella.

---

## Parte 9 · El hito

**Pulsar el timbre 95 de cada 100 veces.** Y no una mano con suerte. Tres timbres en tres sitios nuevos, y en cada uno empieza **sin saber nada**.

| Timbre | Movido (mm) | Lo pulsa |
|---|---|---|
| 1 | 1,6 / −8,5 / 9,4 | 100 de cada 100 |
| 2 | 3,6 / 1,6 / 7,9 | 100 |
| 3 | 3,9 / −4,6 / 6,4 | 100 |

Un detalle del examen: aquí se mira si ha hundido **el botón**, no si se ha encendido la bombilla. Después de la prueba 3, ya sabes por qué.

¿Y cuánto le cuesta a cada mano el primer acierto? En mis quince vidas, la mitad lo tuvo en unos treinta intentos o menos. Dos, **a la primera**. Y una tardó **218**. De eso trata la carta de C5.1.

| Línea | Cómo leerla |
|---|---|
| `def explorar(cuantos=300, **timbre)` | `**timbre` recoge cualquier otro ajuste con nombre, y se lo pasa tal cual a `intentar` |
| `gestos[notas == 1]` | Solo las filas de los que acertaron |
| `np.argsort(valores)` | Los puestos, ordenados de menor a mayor valor |
| `np.clip(..., MINIMO, MAXIMO)` | Que ninguna variante pida al motor lo que no puede hacer |

---

## Parte 10 · Por dentro: lo nuevo del taller

De consulta. Lo nuevo es el bloque del timbre.

| Orden | Qué hace |
|---|---|
| `con_timbre(plano)` | Una pared con un botón que se hunde contra un muelle, y una bombilla de adorno |
| `intentar(gesto)` | Recoge el dedo, lo manda a esa postura con 2 grados de temblor, y devuelve la foto del final |
| `mirar()` | Una foto pequeña. Las grandes son para ti |
| `zona_bombilla()` | Calcula en qué píxeles cae la bombilla, con lo de P2.4 |
| `mover_timbre(milimetros)` | Cambia la pared de sitio |

---

## Parte 11 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Todas las notas son 1, o todas 0 | Mira el número con el que comparas en `nota` |
| `aciertan[0]` da `IndexError` | No ha acertado ninguno en 300. Vuelve a ejecutar la celda. Es raro, pero puede pasar |
| El pulido es peor que el finalista | Pasa a veces, por poco: son medias de 20 repeticiones |
| El hito falla en un solo timbre | Ejecuta la celda otra vez. Si vuelve a fallar, revisa `centro` |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Aprendizaje por refuerzo | Aprender de las consecuencias: actuar, recibir una nota, y cambiar |
| Recompensa | La nota de un intento |
| Valor esperado | La nota media de hacer lo mismo muchísimas veces |
| Explorar | Probar cosas que no sabes si funcionan |

La recompensa vuelve en todo lo que queda de bloque. El valor, en el 5.4: el valor de cada **sitio**. Explorar y luego afinar, en el 5.2: cuándo dejar de probar. Repetir antes de fiarse, en el 5.8, para comparar dos entrenamientos. Y la nota que se consigue con trampas, en el 5.10.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller, y una luz es una nota | Recuadro, Partes 1 y 2 |
| 3. Probar al azar | Parte 3 |
| 4. ¿Suerte o acierto? | Parte 4 |
| 5. Buscar el centro | Parte 5 |
| 6. Lo que ve la mano | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 5.1 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10, 11 y 12 |

Hora y media, y cuatro «Tu turno». Hay esperas de medio minuto, y el hito tarda más de uno. El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una radio muda, un crío que le da codazos muy convencido, y una mujer que pasa por detrás y le da un toquecito, abajo, a la derecha.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** ¿Por qué trescientos intentos, y no cien? ¿Por qué repetir diez veces, y no tres? En la carta de C5.1 vamos a la feria, a echar las cuentas de la tómbola. Y verás por qué el mejor de muchos casi siempre decepciona al día siguiente. Si hoy algo se te resiste, será eso de que el gesto malo **acertó**. Piénsalo con un reloj parado. A las seis y diez, da la hora exacta. ¿Es un buen reloj?
