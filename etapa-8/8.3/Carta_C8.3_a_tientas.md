# Carta del cuaderno C8.3

## La higuera que encontró el agua

*Para leer antes de abrir `C8.3_a_tientas.ipynb`. Va después de la carta de P8.3.*

---

Querido nieto:

En el patio de casa había un aljibe cerrado, de piedra y cal. Y a unos pasos, una higuera.

Un verano, el agua empezó a bajar. Mi padre pensó que había una grieta, y la buscó con un candil. Dio la vuelta entera. Nada. Todo liso.

Al año siguiente lo vaciaron. Y allí estaba. Por una rendija en la que no entraba ni la hoja de una navaja asomaba una **raíz**. Dentro del agua se había abierto en una melena.

—¿Cómo ha sabido la higuera dónde estaba la rendija? —pregunté.

—No lo ha sabido —dijo mi padre—. Ha tardado seis años.

Excavaron alrededor. Había raíces por **todas** partes. Miles. Hacia el corral, hacia la calle, hacia abajo. Casi todas, para nada. Una había dado con la rendija.

Mi padre, con un candil y mucha cabeza, no la encontró. La higuera, a tientas, sí.

Hoy vas a ver por qué tantear funciona tan bien. Y cuánto tarda, si la rendija es estrecha.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C8.1:** en el mapa de los ángulos, un punto es una postura del brazo **entero**. Y una caja, una mancha que no se puede pisar.
>
> **De C6.5:** si algo sale una de cada cien veces, hay que probar muchas veces para verlo.
>
> **De P8.3:** el árbol elige un sitio al azar, y crece la rama más cercana. Un tirón corto cada vez.

---

## Parte 1 · El muro

En P8.3, el brazo encontraba el camino lanzando ramas **al azar**. Suena a trampa.

> **¿No sería más serio mirar todas las posturas, y elegir la mejor?**

---

## Parte 2 · La explosión

Divide cada motor en casillas de 10 grados. Salen 36. Con un motor, 36 posturas. Con dos, un papel de 36 por 36. Con tres, un cubo.

$$\text{posturas} = 36^{\text{motores}}$$

*(El «Tu turno 1»: `casillas ** motores`. Con 10 casillas y 3 motores, 1.000.)*

A diez mil miradas por segundo, que es ir muy deprisa:

| Motores | Posturas | Tarda |
|---|---|---|
| 2 | 1.296 | una décima de segundo |
| 3 | 46.656 | 5 segundos |
| 4 | 1.679.616 | 3 minutos |
| 5 | 60 millones | hora y media larga |
| **6** | **más de 2.000 millones** | **dos días y medio** |
| 7 | 78.000 millones | tres meses |

Con dos motores, un suspiro. Con los seis del brazo, dos días y medio mirando, sin dormir. Para **una sola** mesa. Mueve una caja, y vuelta a empezar.

Y eso con casillas de 10 grados, que son enormes. Con el brazo estirado son quince centímetros.

¿Y con los 22 motores, los del brazo y los de la mano? Hice la cuenta. Tardaría **cuatro billones de veces** la edad del universo.

En P8.3, el árbol encontraba un camino mirando unos **cientos** de posturas.

A esto se le llama **la maldición de la dimensión**. No es solo cosa de brazos. Cada cosa nueva que añades no suma. **Multiplica**. Es por lo que en P6.6 nadie podía buscar 112 números probándolos todos.

---

## Parte 3 · La ola

### 3.1 · Una piedra en el agua

Con dos motores sí se puede hacer en serio. Llena el mapa de agua y suelta una piedra en la salida.

La ola avanza una casilla cada vez, y no pasa por lo oscuro. En cada casilla apuntas **cuándo** ha llegado. Si a esta llegó en el paso 1, a la de al lado llega en el 2.

*(El «Tu turno 2»: `cuando[casilla] + 1`. No hay más.)*

Y cuando ha llegado a todas partes, te pones en la meta y vas siempre hacia la vecina con el número **menor**. De 113 a 112, de 112 a 111… hasta el cero. Has vuelto a la salida. Dale la vuelta, y ese es el camino más corto. Sin trampa ni suerte.

![El mapa de los ángulos, coloreado según cuándo llega la ola a cada sitio. El camino más corto sale del punto azul, baja pegado a lo gris, rodea la banda por debajo y sube hasta el verde](imagenes/C8.3_la_ola.png)

El brazo se dobla, pasa por debajo de la bola y se levanta por detrás. Mejor no se puede hacer. La ola no se deja ningún camino sin mirar.

### 3.2 · Dos cosas que mirar

**Lo que ha costado.** Para sacar un camino de 113 casillas ha mirado más de **10.000**. Con dos motores da igual. Con seis, son los dos días y medio.

**Por dónde va.** Va **rozando** lo gris. Siempre pasa. El más corto es el que apura las esquinas. Por eso en P8.3 las cajas imaginadas eran algo mayores que las de verdad. Ese margen es para que rozar no sea chocar.

---

## Parte 4 · Hambre de vacío

Vuelta al árbol. Cada vez elige un punto al azar del mapa, y crece la rama **más cercana**.

¿Por qué la más cercana? Vamos a compararlo con otra manera, que parece igual de buena. Que crezca una rama **cualquiera**, a suertes.

¿Cuánto mapa ha pisado cada uno? Se divide el mapa en casillas grandes, y se mira qué parte ha tocado. Dos de cuatro, 0,5.

*(El «Tu turno 3»: `np.mean(pisadas)`. La media de síes y noes es una proporción.)*

![Dos árboles con los mismos intentos. En el primero crece la rama más cercana, y se ha extendido por todo el mapa, dando la vuelta a la banda. En el segundo crece una cualquiera, y es un ovillo pegado a la salida](imagenes/C8.3_hambre_de_vacio.png)

Cuatrocientos intentos cada uno. El de la izquierda ha pisado **27** de cada 100 casillas. El de la derecha, **4**. Un ovillo.

¿Por qué? Piénsalo como la higuera.

Un punto elegido al azar cae casi siempre en lo **grande y vacío**. Porque hay más sitio. ¿Y qué rama es la más cercana a lo vacío? Una de las de **fuera**. Así que crece por fuera, hacia lo que no conoce. Sin que nadie se lo haya pedido.

Si crece una cualquiera, casi siempre le toca a una de dentro, que son más. Y pisa lo ya pisado.

> **El azar, solo, da vueltas en el mismo sitio.** Lo que hace listo al árbol es una regla de una línea: que crezca la rama más cercana.

> **Buen sitio para parar.** Mirarlo todo vale con dos motores, y ni soñarlo con seis. La ola da el mejor camino. El árbol da uno, y lo da enseguida, porque tiene hambre de vacío.

---

## Parte 5 · La rendija

### 5.1 · Como sacar un seis

Un paso ancho se encuentra enseguida. ¿Y uno estrecho? Para colarse, un punto al azar tiene que caer en el sitio justo.

Si eso pasa una de cada seis veces, ¿cuántos intentos hacen falta, de media? Seis. Como sacar un seis en el dado. **Uno partido por la probabilidad.**

*(El «Tu turno 4»: `1 / p`. Con 0,25, cuatro.)*

El cuaderno pone una pared con un hueco cada vez más estrecho:

| El hueco mide | Lo encuentra | Intentos |
|---|---|---|
| 40 grados | 8 de 8 | 454 |
| 20 | 8 de 8 | 582 |
| 10 | 8 de 8 | 906 |
| **4** | **4 de 8** | 3.631 |

*(Con 5.000 intentos como mucho. En la última columna, lo normal.)*

De 40 a 20 apenas se nota. Pero con el de 4 grados, la mitad de las veces **se rinde**. Gasta los 5.000, y dice que no lo encuentra.

Y el hueco está ahí. Lo estás viendo.

### 5.2 · ¿Y con más paciencia?

La higuera tuvo seis años. Le di al árbol cuatro veces más intentos. **Veinte mil**. Y lo encontró las ocho de ocho.

> **Que el árbol no encuentre un camino no quiere decir que no lo haya.** Y si no lo hay, nunca te lo dirá. Seguirá buscando.

Eso es lo peor que tiene. ¿Cuándo le dices que pare? «Uno partido por la probabilidad» es la **media**. Pero no es una promesa. Con una entre cien, la media son 100 intentos. Lo tiré cien mil veces. La mitad de las veces bastaban 69. Y una de cada veinte hacían falta más de **300**.

Preparando P8.3 les pasó esto mismo. Había viajes en los que los dos árboles crecían y crecían sin encontrarse. Con el triple de intentos, tampoco. ¿Mala suerte? No. Es que **no había** camino: por ese lado, la mano tenía que atravesar su propio antebrazo. Girando la muñeca al revés, se encontraba enseguida.

---

## Parte 6 · No es el mejor, es uno

Cambiamos la bola de sitio. Ahora su mancha es una **isla**. Se puede rodear por arriba o por abajo.

El árbol se queda con el **primer** camino que encuentra, sea del lado que sea. ¿Y los atajos de P8.3? Lo acortan. Pero no lo cambian de lado. Para eso habría que atravesar lo gris.

![Cuarenta caminos que rodean una isla. Unos pasan por arriba y otros por abajo. En rojo, el más corto](imagenes/C8.3_la_isla.png)

Cuarenta búsquedas. Once se fueron por abajo. El remedio es de los de toda la vida: búscalo varias veces, y quédate con el más corto.

*(El «Tu turno 5»: `min(largos)`. Con 300, 180 y 240: 180.)*

| Buscando… | Mide, de media |
|---|---|
| Una vez | 218 grados |
| 3 veces, y el más corto | 197 |
| **10** veces | **189** |
| *El mejor posible, el de la ola* | *186* |

Con una, te toca lo que te toque. Con diez, a 3 grados del mejor.

Claro que buscar diez veces cuesta diez veces más. En una fábrica que repite el mismo viaje todo el día, compensa. Para un viaje que se hace una vez, no.

---

## Parte 7 · Lo que el ojo no ha visto

El árbol solo es tan bueno como el mapa. Y el mapa sale de un ojo, que no ve a través de las cajas. Detrás de cada una hay una **sombra**. Puede haber algo, y la mano no lo sabe.

¿Cómo de larga? Es la sombra de una farola. Si el ojo está a 500 milímetros de alto, y a 400 de distancia hay una caja de 200:

$$\text{sombra} = \text{lejos} \cdot \frac{\text{caja}}{\text{ojo} - \text{caja}} = 400 \cdot \frac{200}{300} = 267$$

| El ojo, a… | Tras una caja de 100 | De 200 | De 300 |
|---|---|---|---|
| 250 mm | 267 mm | 1.600 | **todo** |
| 350 | 160 | 533 | 2.400 |
| 500 | 100 | 267 | 600 |
| 800 | 57 | 133 | 240 |

Por eso en P8.3 la mano no miraba una vez, sino desde dos docenas de sitios. Lo que una mirada deja en sombra, lo ve otra. Y por eso las cámaras de las fábricas van en el **techo**.

Queda una pregunta incómoda. ¿Qué hace un robot con un sitio que **no ha visto nadie**?

«Si no lo he visto, está vacío». Es valiente, y acaba en golpe. «Si no lo he visto, está ocupado». Es prudente, y a veces no le deja moverse. En P8.3 usamos la primera, porque no quedaba nada sin ver. En una fábrica se usa la segunda.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Mirar si choca solo al **final** de cada tirón | Atraviesa una pared fina sin enterarse | Mira por el camino, a pasos cortos |
| Dejar correr el árbol sin límite | Si no hay camino, no para nunca | Pon un tope, y di «no sé ir» |
| Pensar que «no lo encuentro» es «no existe» | Se descarta algo que sí se podía | El árbol nunca demuestra que no hay camino |
| Usar el camino sin atajos | El brazo hace eses | Atajos siempre, y varias búsquedas |

---

## Parte 9 · Lo que está simplificado

**La ola que has visto cuenta casillas**, y en diagonal gasta lo mismo que en recto. Hay versiones más finas. Dijkstra. Y A*, que además tira hacia la meta.

**Existe un árbol que sí acaba encontrando el más corto**, si le das tiempo. RRT*. Va cambiando ramas de sitio cuando descubre un atajo.

**También se puede tantear una vez y guardar el mapa** para todos los viajes, si las cajas no se mueven. Es como un mapa de carreteras. PRM.

**Aquí las cajas están quietas.** Si se mueven, hay que volver a planear en cada instante.

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El camino más corto sale de 0 casillas | En `cuando_llega_a_la_vecina` falta el `+ 1`: todo está «a cero» |
| La segunda parte tarda un poco | Son ocho búsquedas por cada hueco. Medio minuto |
| `min()` se queja | `largos` es una lista. `min(largos)`, y no `largos.min()` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Maldición de la dimensión | Cada cosa nueva multiplica las posibilidades |
| Frente de onda | La ola: visitar las casillas por orden de distancia |
| RRT | Árbol aleatorio de exploración rápida. *Rapidly-exploring random tree*. La higuera |
| Completo en probabilidad | Si hay camino, tarde o temprano lo encuentra. Pero no dice cuándo |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La explosión | Partes 1 y 2 |
| 3. La ola | Parte 3 |
| 4. El árbol tiene hambre de vacío | Parte 4 |
| 5. Por el ojo de una aguja | Parte 5 |
| 6. No es el mejor, es uno | Parte 6 |
| 7. Lo que el ojo no ha visto | Parte 7 |
| 8 y 9. Errores típicos y lo simplificado | Partes 8 y 9 |
| 10. Palabras nuevas | Parte 11 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una melena de raíces en el agua, y una rendija por la que no entraba ni una navaja.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Mi padre tapó la rendija con cal. Y le hizo a la higuera un surco desde la fuente. «Seis años buscando —dijo—. Se lo ha ganado». Si hoy algo se te resiste, será por qué el árbol se va hacia fuera. Dibuja un garabato en un papel. Cierra los ojos, y pincha con el lápiz donde caiga. Une ese punto con lo más cercano del garabato. Diez veces. Míralo.
