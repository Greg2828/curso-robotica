# Carta del cuaderno P5.4

## La cola del pescado

*Para leer antes de abrir `P5.4_la_mesa_de_casillas.ipynb`. Va después de la carta de C5.3.*

---

Querido nieto:

Los jueves venía el pescadero. Paraba la furgoneta en la plaza, y la cola salía de la plaza, doblaba la esquina, subía por la calle de la iglesia y se perdía de vista. A mí me mandaba mi madre. Yo llegaba al final de la cola, y desde allí no se veía ni la furgoneta, ni el pescadero, ni nada.

¿Cuánta gente había delante? Imposible saberlo. Habría que bajar la calle entera, contando.

Hasta que un día oí cómo lo hacían los mayores. El que llegaba le preguntaba al último: «¿Cuántos tiene usted delante?». «Diecisiete.» «Pues yo, dieciocho.» Y ya está. ¿Y el último, cómo lo sabía? Porque se lo había preguntado al penúltimo.

Piénsalo. Nadie en aquella calle veía la furgoneta, salvo cuatro. Y **todos** sabían cuánto les faltaba. No porque hubieran mirado lejos. Porque cada uno se había fiado del de delante.

Esa conversación de cola es la idea más importante de esta etapa. Hoy la mano la va a tener consigo misma, y va a saber cosas que nadie le ha dicho.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C5.3:** un estado basta si el pasado no añade nada. La tabla de saltos dice adónde lleva cada cosa. Y el retorno es la suma de las recompensas de todo el intento.
>
> **De P5.3:** la regla que empujaba el cubo más allá de la meta, y se quedaba ahí, sin arreglo.
>
> **De NumPy:** `tabla.max(axis=1)` es el mayor de cada fila, y `argmax` es su puesto.

---

## Parte 1 · El muro

En P5.3 vimos un desastre. El cubo se pasaba de la meta, y el dedo se quedaba detrás, empujándolo cada vez más lejos. Fíjate en el momento en que se torció todo. El premio de ese paso no había sido tan terrible: menos 0,2. Una cosita. Y sin embargo, ya estaba **perdido**.

Y al revés. Al principio de un rodeo, el premio es cero, cero, cero. Y va estupendamente.

Hay ceros buenos y ceros malos, y desde fuera son iguales. El premio dice lo que pasa **ahora**. Y lo que hace falta saber es otra cosa: *¿cómo de bien puedo acabar, estando aquí?*

> **¿Cómo se sabe si un sitio es bueno, cuando desde él no se ve el final?**

---

## Parte 2 · Dieciséis casillas

La misma mesa, el mismo dedo, el mismo cubo. Pero hoy **cuadriculada**: cuatro por cuatro. El dedo se mueve de casilla en casilla, con cuatro órdenes: ↑ ↓ ← →. Si en la casilla a la que va está el cubo, lo empuja a la siguiente.

Las casillas van numeradas del 0 al 15. Primero, las cuatro de la fila más cercana. Luego, las de la siguiente. Como las butacas de un cine: si estás en la fila 1 y la columna 0, tienes detrás una fila entera, cuatro butacas. Eres la **4**.

*(El «Tu turno 1» es esa cuenta. Filas enteras que dejas atrás, por cuatro, y la columna. Con fila 3 y columna 1, sale 13. Apúntate el 13: es la meta.)*

¿Y para qué cuadricular? Para poder **contar**. Una situación es dónde está el dedo y dónde está el cubo. Dieciséis sitios para uno, quince para el otro: **240 situaciones**. En la mesa de verdad había infinitas. Aquí caben en una lista. Ese es el truco de hoy, y también su trampa.

---

## Parte 3 · Probarlo todo

240 situaciones, y cuatro flechas en cada una. **960** preguntas del tipo *«si estoy así, y hago esto, ¿cómo quedo?»*. La mano las contesta como sabe: haciéndolo. Una por una. Es el balbuceo de P2.5, pero con cosas.

Tarda menos de un segundo, y le queda esto: una tabla con 240 filas y 4 columnas. Dentro, el número de la situación en la que acabas. Es la **tabla de saltos** de C5.3.

Con una diferencia que me gusta mucho. En C5.3 la escribiste tú. Esta **no la ha escrito nadie: está medida**. En 20 de las 960 pruebas el dedo resbaló de lado, o el cubo ya estaba contra el borde. La mano las apuntó como «no sirve». Si las reglas las hubiera escrito alguien en un papel, esos resbalones no estarían.

---

## Parte 4 · La conversación de la cola

### 4.1 · Un premio que pierde con la espera

Cubo en la meta: vale **1**. No hay nada mejor.

¿Y a un paso de conseguirlo? Un poco menos. Digamos 0,9. ¿Y a dos? Un poco menos que 0,9: 0,9 × 0,9 = **0,81**. A tres, 0,73. Cada paso de distancia multiplica por 0,9. Un premio **pierde valor cuanto más hay que esperarlo**.

A ese 0,9 se le llama **descuento**. En el cuaderno se llama `PACIENCIA`, y ya verás por qué.

### 4.2 · Preguntarle al de delante

Muy bien, pero la mano no sabe a cuántos pasos está. No ve la furgoneta. Lo que **sí** sabe es adónde lleva cada flecha. Y con eso basta:

> **Lo que vale una situación es 0,9 por lo que vale la mejor a la que puedes ir desde ella.**

Es la cola. «¿Usted cuánto vale?» «0,81.» «Pues yo, 0,9 por eso.» No mires lejos. Pregúntale al de al lado, y fíate.

*(El «Tu turno 2» es esa regla, para las 240 de golpe. Donde el cubo ya ha llegado, 1. Donde no, 0,9 por la mejor vecina. `np.where` elige entre las dos cosas, y `mejor` ya te lo dan calculado.)*

### 4.3 · La ola

Al principio nadie sabe nada. Todos valen cero. Se aplica la regla a todas a la vez. Y otra vez. Y otra. A cada pasada se la llama **barrido**. Mira:

![Seis cuadrículas de cuatro por cuatro. En el barrido 1, solo la casilla de la meta vale 1. En el 3 ya valen las vecinas, 0,90 y 0,81. En el 11, seis casillas tienen valor, y las del borde siguen en blanco](imagenes/P5.4_la_ola.png)

Cada cuadro es la mesa, vista desde el ojo. El número es lo que vale tener el cubo **ahí**, con el dedo bien puesto. En el primer barrido solo sabe algo la casilla de la meta. Después se enteran las vecinas. Y luego, las vecinas de las vecinas.

**La noticia viaja hacia atrás.** Desde la furgoneta, calle arriba. En once barridos se ha enterado todo el que se podía enterar. En el doce ya no cambia nada.

Esa regla tiene nombre y apellido: es la **ecuación de Bellman**. De ella cuelga casi todo el aprendizaje por refuerzo moderno. Y es lo que le decía a su vecina una señora con una bolsa de la compra.

### 4.4 · Los que se quedan en blanco

Vuelve a mirar el último cuadro. Hay casillas en blanco. Podrías dar mil barridos más, y seguirían en blanco. ¿Por qué?

Pon el cubo pegado al borde de la palma, en la fila de abajo. Para empujarlo hacia delante, el dedo tendría que ponerse **detrás**. Y detrás no hay mesa. En las esquinas, igual. (Quien haya jugado al Sokoban, el de empujar cajas, conoce esta rabia.)

De las 240 situaciones, **150 no tienen arreglo**. Más de la mitad. Hay diez casillas en las que, si el cubo cae ahí, da igual dónde esté el dedo. Está perdido.

Y ahora dime qué tiene de especial. Nadie le ha explicado lo de los bordes. Ella no sabría contártelo. Pero **lo sabe**. Ahí pone cero.

> **La recompensa dice lo que ganas ahora. El valor dice lo que puedes llegar a ganar *desde aquí*. Para decidir, manda el valor.**

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** La mano ha probado las 960 cosas que se pueden hacer. Le ha puesto a cada situación un número, preguntando solo a las de al lado. Y los números han ido llegando desde la meta, hacia atrás.
>
> Tiene un mapa. Falta usarlo. Y es lo más fácil de todo.

---

## Parte 6 · Cuesta arriba

### 6.1 · No hay que pensar

Con los valores hechos, decidir es mirar las cuatro situaciones a las que puedes ir, y elegir **la que más valga**. Y ya está. No hay plan. No hay estrategia. Cuesta arriba.

*(El «Tu turno 3» es eso, en una línea. `valor[SALTOS[situacion]]` te da los cuatro números. Tú devuelves el **puesto** del mayor, que es la flecha. Si devuelves el valor en vez del puesto, el camino da vueltas como una peonza.)*

![Tres cuadrículas con el cubo azul en tres sitios, y la meta marcada con un círculo naranja. En cada casilla, una flecha. En las tres, las flechas rodean el cubo y acaban detrás de él](imagenes/P5.4_nadie_ha_programado_un_rodeo.png)

Aquí los cuadros enseñan dónde está el **dedo**, con el cubo quieto. El círculo naranja es la meta. Pon el dedo en cualquier casilla y sigue las flechas.

¿Lo ves? **Rodean el cubo.** Se van por fuera, bajan, y acaban detrás. En la primera, si el dedo está justo en la meta, ¿qué hace? Se aparta. Baja por un lado. Da toda la vuelta.

En la carta de P5.3 te conté que quise escribir yo una regla con rodeo, y me salió peor que la tonta. Aquí **nadie ha programado un rodeo**. Ha salido de los números.

### 6.2 · Ensayar en la cabeza

Como tiene la tabla de saltos, la mano puede hacer algo que no había hecho nunca: recorrer el camino entero **sin moverse**. *Si hago esto, acabo aquí. Y desde aquí haría esto otro…*

*(El «Tu turno 4» es ese paso. La situación nueva está en la tabla de saltos, en la fila de la de ahora y la columna de la flecha.)*

La más lejana de todas necesita **diez** flechas. Su valor es 0,349, y si multiplicas 0,9 diez veces por sí mismo sale… 0,349. Los números llevaban dentro la distancia, y nadie se la había metido.

Y luego, de verdad, con el dedo, y con su temblor:

![Ocho fotos. El dedo empieza junto a la meta, se retira, da un rodeo por debajo y por detrás del cubo, lo empuja hacia delante, vuelve a rodearlo por el otro lado, y lo empuja hasta la meta](imagenes/P5.4_diez_pasos.png)

Mira las cuatro primeras. **Ni toca el cubo.** Cinco pasos seguidos sin ganar un céntimo. Se está **colocando**. Es el rodeo del pan para hoy. Y ahora sí que sabemos cómo se distingue un cero bueno de uno malo: el valor iba subiendo. 0,35, 0,39, 0,43, 0,48…

---

## Parte 7 · Lo que ve la mano

Para usar la tabla hay que saber en qué situación estás. Y el cubo se ve con el ojo.

El ojo falla **1,4 milímetros** de media. ¿Y la casilla, cuántas veces la acierta? **306 de 306.** Todas. Porque una casilla mide 24 milímetros, y para confundirse tendría que fallar doce. Decidiendo solo con lo que ve, llega a la meta **60 de 60** veces.

Fíjate en lo que ha pasado. Cuadricular hace el mundo más **basto**. Y a cambio, perdona. Es lo mismo que decir «quedamos a las cinco» en vez de «a las cinco y cuatro minutos».

Y fíjate en otra cosa: decide mirando en **cada** paso. Si el temblor le cambia el cubo de casilla, no hay ningún drama. Para esa casilla también tiene una flecha.

---

## Parte 8 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?**

Dos casillas: la del dedo y la del cubo. No percibe los milímetros de dentro. Ni los echa de menos.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que todo será como cuando lo probó. *Prueba*: le cambian la meta a la casilla de al lado. Con los valores de antes, llega desde **34** de 90 situaciones. Recalculando, desde las **90**. ¿Y cuánto tarda en recalcular? Seis milésimas de segundo.

¿Por qué tan poco? Porque la tabla de saltos **no ha cambiado**. El pescadero ha aparcado en otra plaza, pero las calles son las mismas. Solo hay que volver a pasar la voz.

**3. ¿Cómo decide?**

Mira cuatro números, y coge el mayor. *Prueba*: con paciencia **0**, solo se enteran los que están al lado de la meta. Llega desde 22. La paciencia es lo que le deja **ver venir** las cosas.

Me quedé con ganas de probar otras:

| Paciencia | 0 | 0,1 | 0,5 | 0,9 | 0,99 | **1** |
|---|---|---|---|---|---|---|
| Llega desde… de 90 | 22 | 90 | 90 | 90 | 90 | **18** |

Con 0,1 ya llega desde todas. Los números son diminutos, pero **ordenados**, y para subir una cuesta basta con saber hacia dónde sube. La sorpresa está en la otra punta. Con paciencia **infinita**, se hunde. ¿Por qué? Porque si la espera no cuesta nada, la situación a un paso vale 1, y la que está a diez vale 1. **Todo vale 1.** No hay cuesta. Tiene todo el tiempo del mundo, y se pasa la vida dando vueltas, convencida de que ya llegará.

Conozco a alguno así.

**4. ¿Qué ha cambiado dentro al aprender?**

240 números, que al principio eran cero. Nada de lo que hay ahí se lo ha dicho nadie. Ni que hay que ponerse detrás. Ni que los bordes son una trampa.

**5. ¿Qué ayuda necesita ahora?**

Que no haya que probarlo **todo**. Y una cosa más. *Prueba*: en una situación perdida, sus cuatro opciones valen [0, 0, 0, 0], y elige ↑. Por elegir algo. No sabe pedir ayuda, ni decir «esto no tiene arreglo». Aunque, si lo miras bien, el número ya lo está diciendo.

---

## Parte 9 · Dónde está hoy el aprendizaje

En **dos** sitios, y conviene no mezclarlos nunca. La **tabla de saltos** es lo que sabe **del mundo**: qué pasa si hago esto. Los **valores** son lo que **piensa** de él: qué conviene. Si le cambias la meta, la primera sigue sirviendo. La segunda, no.

**¿Y un cerebro?** En los años noventa, Wolfram Schultz medía unas neuronas de mono, de las que sueltan dopamina. Al principio respondían cuando llegaba el zumo. Al cabo de unos días, ya no. Respondían a la **luz** que lo anunciaba. La noticia había viajado hacia atrás, de la recompensa a lo que la precede. Es la ola de hoy, dentro de una cabeza.

**Dónde falla la comparación.** Nuestra mano ha podido probar las 240 situaciones, una por una, antes de decidir nada. En la vida no hay 240. Con milímetros en vez de casillas serían millones, y ninguna se repetiría. Para eso harán falta redes, que saben de **parecidos**.

---

## Parte 10 · El hito

**El camino más corto desde cualquier casilla.** ¿Y cómo sabes que no hay otro más corto? Buena pregunta, y buena respuesta: lo comprueba **otro método**, que no sabe nada de valores. Un juez que parte de la meta y va apuntando quién puede llegar en un paso, en dos, en tres…

| Meta en… | Con arreglo | La más lejana, a | Caminos que no son el más corto |
|---|---|---|---|
| fila 4, columna 2 | 90 | 10 pasos | **0** |
| fila 4, columna 3 | 90 | 10 | **0** |
| fila 3, columna 3 | 60 | 9 | **0** |

Ni uno. Y después, 40 intentos de verdad, con temblor: **40 de 40**. (La regla que escribimos en P5.3 sacaba 68 de cada 100.)

| Línea | Cómo leerla |
|---|---|
| `valor[SALTOS]` | `SALTOS` tiene 240 × 4 números de situación. Esto los cambia de golpe por sus valores: otra tabla de 240 × 4 |
| `while ... > 0:` | Repite mientras el barrido cambie algo |
| `NUMERO[dedo, cubo]` | De dónde están las dos cosas, al número de la situación. Vale −1 si están en la misma casilla |
| `[::-1, ::-1]` | Da la vuelta a la tabla, para que se vea como en la foto |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Lo nuevo es el bloque de las casillas.

| Orden | Qué hace |
|---|---|
| `SITUACIONES`, `NUMERO` | La lista de las 240 parejas (dedo, cubo), y el camino de vuelta |
| `probar_en_todas(flecha)` | Prepara 240 mesas, prueba la misma flecha en todas, y mira cómo quedan. Las reparte entre los núcleos del procesador |
| `mover_casilla(flecha, azar)` | Un movimiento de 24 milímetros, suave, con medio milímetro de temblor |
| `casilla_de(milimetros)` | La casilla más cercana a un punto |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Todos los valores son 0 | `regla_del_valor` no pone el 1 en la meta. Nadie ve la furgoneta |
| Los valores crecen sin parar | Falta multiplicar por `PACIENCIA` |
| El camino imaginado da vueltas | `elegir` devuelve el valor, y no el puesto. Falta `arg` en `argmax` |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Valor | Lo bien que se puede acabar desde una situación |
| Descuento | Cuánto pierde un premio por cada paso de espera. En los libros, **gamma**, γ |
| Ecuación de Bellman | Lo que vale algo es lo que ganas ahora, más lo que vale, descontado, lo siguiente |
| Barrido | Aplicar esa regla una vez a todas las situaciones |

El valor vuelve en el 5.6, en una red que lo estima. El descuento, en todo lo que queda de etapa. La ecuación de Bellman, en el 5.7, dentro de un algoritmo que se llama SAC. E imaginar el camino, en el 5.11, con un modelo del mundo que habrá aprendido ella.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y dieciséis casillas | Recuadro, Partes 1 y 2 |
| 3. Probarlo todo | Parte 3 |
| 4. Cuánto vale estar aquí | Partes 4 y 5 |
| 5. Decidir es mirar las cuatro vecinas | Parte 6 |
| 6. Ensayar en la cabeza | Parte 6 |
| 7. Lo que ve la mano | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 5.4 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Hora y media, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una cola que sube por la calle de la iglesia, y un crío que, sin ver la furgoneta, dice muy seguro: «Dieciocho».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hay una cosa que debería mosquearte. Al principio, **todos** los de la cola se inventan el número. Cada uno se fía de otro que tampoco sabe nada. ¿Por qué no se engañan entre todos para siempre? En la carta de C5.4 metemos en la cola a un optimista y a un pesimista. Y te cuento lo que me pasaba de niño con los helados. Si hoy algo se te resiste, será que el valor no sea el premio. Piensa en un examen. Estudiar la víspera: premio, cero, y además un rollo. Valor, altísimo.
