# Carta del cuaderno P8.3

## El sillón que cambió de sitio

*Para leer antes de abrir `P8.3_rodear_la_caja.ipynb`. Va después de la carta de C8.2.*

---

Querido nieto:

Yo voy de la cama a la cocina, de noche, sin encender la luz. Son cuarenta años en la misma casa. Tres pasos, el marco de la puerta, el pasillo con la mano en la pared, y a la izquierda.

No lo pienso. Los pies se lo saben.

Una noche iba yo por el salón, tan confiado, y me di en la espinilla con algo que no tenía que estar ahí.

—¡Has movido el **sillón**! —grité.

—Esta tarde —dijo tu abuela, desde la cama—. Te lo he dicho cenando.

Era verdad. Me lo había dicho. Y yo lo sabía. Pero los pies no le habían preguntado a la cabeza.

La noche siguiente salí del cuarto, y me paré. Cerré los ojos, que a oscuras da igual, y me **imaginé** el salón. Con el sillón en su sitio nuevo. Repasé mi camino de siempre… y vi que me lo comía. Así que tanteé por el otro lado de la mesa.

A la tercera noche ya lo hacían los pies solos.

Acuérdate de las dos cosas. La **memoria** me propone el camino. La **imaginación** lo comprueba. Con una sola, espinilla.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P7.6:** un ojo de profundidad dice, en cada píxel, a cuántos milímetros está lo que se ve.
>
> **De C8.1:** en el mapa de los ángulos, una caja es una mancha negra que no se puede pisar.
>
> **De P8.2:** antes de mover el brazo, ensaya el viaje en su cabeza.

---

## Parte 1 · El muro

La mesa ya no está vacía. Hay **cajas**, y nadie le ha dicho dónde.

Y el brazo mide más de un metro. No basta con que pase la mano. Tienen que pasar el codo, el antebrazo y los cables. Prueba a sacar una escalera de mano de un trastero lleno.

> **¿Cómo se encuentra un camino por donde quepa un brazo entero?**

---

## Parte 2 · Lo que ve la mano: imaginarse las cajas

### 2.1 · Lo que no soy yo

La mano da una vuelta y mira la mesa. Pero en su foto sale de todo. La mesa. Las cajas. Y **ella misma**. Si confunde su pulgar con una caja, no se atreverá a moverse nunca.

¿Cómo sabe qué es suyo? Porque se **conoce**. Sabe cómo tiene colocados los dedos. Así que puede calcular qué vería si no hubiera nada más en el mundo. Su mano, y la mesa vacía.

Lo que no cuadre con eso es **de fuera**.

En tres píxeles. Ve 500, 300 y 120 milímetros. Esperaba 501, 480 y 120. El primero se diferencia en 1: ruido. El tercero, en nada: es su pulgar. El de en medio tendría que estar a 480 y está a 300. Ahí hay **algo**.

*(El «Tu turno 1»: `np.abs(veo - espero) > 8`. Más de 8 milímetros, hacia cualquier lado.)*

En las fotos del cuaderno se ve como un truco de magia. Hay una mano y una caja. Se resta. Y la mano **desaparece**.

### 2.2 · De más

![A la izquierda, la mesa de verdad, con cajas marrones. A la derecha, la mesa que tiene en la cabeza, con cajas azules, un poco más gordas](imagenes/P8.3_las_que_se_imagina.png)

Las azules son las que se imagina. Son más gordas, unos 5 centímetros por cada lado. En parte, porque las apunta en casillas grandes. Y en parte, a propósito. Con las espinillas, más vale pasar lejos.

---

## Parte 3 · Ella también estorba

Quita todas las cajas. Mesa vacía. Coge cien posturas, y gira solo la **segunda muñeca**, dando la vuelta entera. ¿Con qué se da?

Consigo misma. Cuando la muñeca llega a 180 grados, en **tres de cada cuatro** posturas la palma acaba metida en su propio antebrazo. En el mundo de verdad, un golpe y una mano rota.

Entre 0 y 60, no se da nunca.

Quiere decir que esa muñeca no puede dar la vuelta por el lado que le apetezca. Aunque el camino corto pase por 180, tiene que ir por el **largo**.

El cuaderno confiesa que no lo sabían. Había viajes que no salían nunca, por mucho que buscara. Se pasaron un buen rato mirando las cajas. Y no eran las cajas.

> **Antes de esquivar el mundo, hay que saber esquivarse a uno mismo.**

---

## Parte 4 · A tientas

### 4.1 · Un árbol

¿Y ahora, cómo se va de aquí a allí? En P8.2 había dos maneras. Derecho, o cada motor a lo suyo. Con una caja en medio, ninguna vale.

Se hace una cosa que parece una tontería. Desde la salida se estira una **rama** hacia un sitio cualquiera. Al azar. Un tirón corto. ¿Choca? Fuera. ¿No choca? Se queda. Otro sitio al azar. De la rama que esté más cerca sale otra. Y otra.

Va creciendo un **árbol**, que se cuela por todos los huecos.

Y mejor todavía, **dos**. Uno desde la salida y otro desde la llegada. Cada vez que uno crece, el otro intenta alcanzarlo. Cuando se tocan, hay camino.

### 4.2 · Un tirón corto

Ningún motor gira más de 15 grados en un tirón. Si falta más, se encoge **todo** el tirón por igual.

Dos motores. Faltan 30 y −60. El que más, 60. Hay que dejarlo en 15, que es la cuarta parte. Al otro también le toca la cuarta parte: **7,5 y −15**. Va en la dirección buena, pero corto. Si faltan 4 y 8, se hacen enteros.

*(El «Tu turno 2»: `desde + giro * min(1, 15 / np.abs(giro).max())`. El `min` con 1 es para que nunca estire de más.)*

### 4.3 · La rama más cercana

¿Lejos, en ángulos, qué es? Lo que tenga que girar su motor **más perezoso**. Todos giran a la vez, así que manda el último.

Se quiere ir a (19, 5). Hay ramas en (0, 0), en (10, 30) y en (20, 0). La primera está a 19. La segunda, a 25. La tercera, a 5. La **tercera**.

*(El «Tu turno 3»: `np.argmin(np.abs(ramas - hacia).max(axis=1))`.)*

### 4.4 · Lo que sale

![La mesa vista desde arriba, con tres cajas. Un árbol verde sale de un lado y uno rojo del otro. Hay muchas ramas que no van a ninguna parte. Una línea une los dos árboles](imagenes/P8.3_dos_arboles.png)

Un centenar de ramas, y casi todas para nada. Pero en cuanto se han tocado las dos, ha aparecido un camino. Es la línea blanca. (La de rayas es de la Parte 5. Ahora voy.)

Fíjate en que la línea pasa **por encima** de una caja. No la atraviesa. El dibujo es desde arriba, y la mano va por alto. Nadie le ha dicho «levanta el brazo». Lo ha encontrado tanteando.

Lo busqué doce veces, con doce suertes:

El camino salió las doce. Pero cuánto costó encontrarlo fue una lotería. La vez con más suerte tuvo que mirar 336 veces si chocaba. La que menos, 1.115. Y los caminos tampoco son iguales: ya con los atajos quitados, unos hacen girar a los motores 124 grados, y otros 259.

Un método que tantea no te da **el** camino. Te da **uno**.

¿Y de verdad hacen falta dos árboles? Probé con uno solo, que sale de la salida y busca la llegada:

En este mismo viaje me llevé un chasco. Uno solo lo encuentra igual de bien. Mirando 571 veces, contra 645. ¿Entonces para qué dos?

Me fui a cuarenta viajes difíciles, de los que hay en el examen de la Parte 6, tres veces cada uno:

| | Lo encuentra, de 100 | Mira si choca, de media |
|---|---|---|
| Un árbol, a ciegas del todo | **0** | 8.681 veces |
| Un árbol que de vez en cuando tira hacia la llegada | 87 | 1.636 |
| **Dos árboles que se buscan** | **97** | **388** |

En un viaje suelto da igual. En cuarenta, no. Los dos árboles no ganan en lo fácil. Ganan en no **atascarse**. Cuando la llegada está metida en un rincón, es más fácil salir del rincón que acertar a entrar.

Dos que se buscan se encuentran antes que uno que busca a otro que está quieto. Si te pierdes en la feria con tu abuela, moveos los dos.

---

## Parte 5 · Atajos

El camino vale. Pero parece el de un **borracho**. No importa. Lo difícil era encontrar uno.

Ahora se arregla. Coge dos puntos cualesquiera del camino. ¿Se puede ir del uno al otro derecho, sin chocar? Pues sobra todo lo de en medio.

El camino es a, b, c, d, e. Del segundo se puede ir directo al último. Quedan **a, b, e**. Contando desde cero, `i` es 1 y `j` es 4.

*(El «Tu turno 4»: `camino[:i + 1] + camino[j:]`. El `+ 1` es para que `b` se quede.)*

Y otra vez, con otros dos. Sesenta veces.

De 27 posturas a **6**. Y casi un tercio menos de giro. En el vídeo se ve lo que hace. Se aparta, levanta el brazo, pasa por encima y baja al otro lado. No es el mejor camino posible. Es uno bueno, y ha salido en un momento.

> **Buen sitio para parar.** Se resta a sí misma, y lo que queda son cajas. Tantea con dos árboles que se buscan. Y luego quita las vueltas tontas.

---

## Parte 6 · Acordarse

### 6.1 · El cuaderno

Buscar a tientas cuesta. Y tú no buscas cada día el camino a la cocina.

La mano va a **apuntar** cada camino que le ha costado encontrar. Cuando le toque un viaje nuevo, mira los 12 más **parecidos**. Prueba a estirarlos para que encajen. Si alguno no choca, ya está.

¿Parecidos cómo? Se resta, y se mira la diferencia más grande. El viaje de ahora es (0, 0). Tiene apuntados (9, 0), (1, 1) y (0, 4). Las diferencias: 9, 1 y 4. El orden: el **segundo**, el tercero, el primero.

*(El «Tu turno 5»: `np.argsort(np.abs(recuerdos - este).max(axis=1))[:12]`.)*

Y un truco de P8.2. La mesa es redonda para el brazo. Así que no guarda hacia dónde **miraba** la base, sino cuánto **giró**. El mismo camino vale para el otro lado de la mesa.

### 6.2 · Con tres le basta

Se le pone un examen de 40 viajes difíciles, en mesas que no ha visto. Sin recuerdos, no resuelve ninguno de memoria. Con solo **tres** caminos apuntados, ya resuelve la mitad. Al final, siete de cada diez.

¿Cómo van a valer tres caminos para veinte viajes distintos? Porque casi todos los apuros se **parecen**. Hay algo delante, y hay que levantar el brazo para pasar. Quien ha pasado por encima de una caja sabe pasar por encima de otra.

Y mejora mucho al principio, y poco después. Es lo normal. Lo que más se repite se aprende antes.

### 6.3 · Lo que probé yo

**¿Cuánto ahorra acordarse?** Hice 150 viajes con el cuaderno y sin él. A los 108 que salen derechos no les hace falta nada. Miran unas 40 veces, y ya. En los que se complican:

| | Mira si choca | Giran los motores |
|---|---|---|
| Buscando a tientas, sin cuaderno | 605 veces | 180 grados |
| **De memoria** | **138** | **247** |

Cuatro veces menos pensar. Pero mira la última columna. El camino recordado es más **largo**. Es de otro viaje, estirado para que encaje. Es lo que me pasa a mí con el mercado. Voy por donde he ido siempre, sin pensar. Y hay una calle más corta.

Si vas a hacer ese viaje una vez, vale. Si lo vas a hacer diez mil, busca uno mejor.

**¿Y si se cría en una casa fácil?** Practicó las mismas noches, cambiando cuántas cajas hay por la mesa. Y luego, el mismo examen:

| Se ha criado con… | Caminos que ha apuntado | Examen, de 100 |
|---|---|---|
| 1 caja | 4 | 45 |
| 4 cajas | 10 | **70** |
| 6 cajas | **26** | 65 |

Con una caja apenas se le tuerce nada, y apenas apunta. Con cuatro, aprende. Con seis apunta el doble y pico, y no le sirve de más. Los caminos de una casa llenísima son tan retorcidos que no encajan en otra.

A los nietos también. Ni una casa vacía ni una leonera.

---

## Parte 7 · La mente del robot

### 7.1 · El sillón

¿Se acuerda, o entiende? El cuaderno le hace la faena de tu abuela. Coge un viaje que hace de memoria. Y le pone una caja nueva **justo** en medio.

| | Cómo lo resuelve | Mira si choca |
|---|---|---|
| Como siempre | de memoria | 210 veces |
| Con la caja nueva | **a tientas** | **1.394** |
| Y si se lo vuelves a pedir | de memoria | 67 |

Ahí tienes las dos cosas.

- **El recuerdo** le propone por dónde ir. Es rápido. Pero es de otro día, y no sabe nada de la caja nueva.
- **La imaginación** lo comprueba. Recorre el camino con las cajas de **hoy**, ve que se da, y lo tira.

Entonces hace lo que hice yo. Volver a pensar, que cuesta siete veces más. Y apuntarlo.

> Si solo tuviera memoria, se habría estrellado. Si solo tuviera imaginación, cada viaje sería el primero.

### 7.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Cómo es su cuerpo, dónde hay cajas y unos cuantos caminos |
| ¿Qué cree que pasará? | Lo ensaya entero antes de moverse: cabe, o no cabe |
| ¿De qué duda? | De nada. Por eso las cajas las imagina más gordas |
| ¿Qué mira? | La mesa, antes de empezar. Durante el viaje va a ciegas |
| ¿Dónde lo tiene guardado? | En un cuaderno, camino a camino |

---

## Parte 8 · Dónde está hoy el aprendizaje

El árbol **no aprende**. Cada vez empieza de cero. Mañana será igual de torpe.

Lo que aprende es el **cuaderno**. No hay redes, ni pesos, ni castigos. Solo recuerdos, y una manera de decir cuál se parece. También eso es aprender de la experiencia.

**¿Y una persona?** Un taxista novato mira el mapa en cada carrera. Uno viejo, casi nunca. Eleanor Maguire midió el cerebro de los taxistas de Londres en el año 2000. La parte de atrás del hipocampo, donde guardamos los lugares, la tenían mayor que otras personas. Y más, cuantos más años llevaban.

**Dónde falla la comparación.** El taxista **mezcla**. Este trozo de un viaje, y aquel de otro. Nuestra mano recuerda caminos **enteros**. Y si ninguno le vale, vuelve a cero.

---

## Parte 9 · El hito

**Cien viajes entre cajas.** Veinte mesas nuevas, con tres cajas cada una. La mano mira, se las imagina, planea y se mueve **en el mundo de verdad**, con motores. Llegar a menos de 5 milímetros, sin tocar nada. Hacen falta 95.

En el cuaderno, **100 de 100**. Y mira cómo:

| | Viajes |
|---|---|
| Derecho | **77** |
| De memoria | 20 |
| A tientas | 3 |

Tres de cada cuatro no necesitaban nada de esto. Lo primero que hay que probar es siempre lo más fácil.

| Línea | Cómo leerla |
|---|---|
| `max(miradas, key=…)` | De todas las miradas, la que da más en esa cuenta |
| `zip(camino, camino[1:])` | Cada postura con la siguiente |
| `camino[0] is sale` | ¿Es exactamente esa postura, la misma? Para saber si el camino está del derecho |

**Una trampa que el cuaderno dice.** Mientras mira la mesa, la mano salta de un sitio a otro sin recorrer el camino. En una fábrica, esa primera vuelta se hace por un camino comprobado a mano, o con una cámara en el techo.

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `repartir_cajas(semilla)` | Pone cajas de verdad, al azar |
| `poner_caja(n, x, y, ancho, largo, alto)` | Una caja. De la 0 a la 3 son de verdad. De la 4 a la 11, imaginadas |
| `hondura()` | Lo que ve el ojo de profundidad |
| `yo_sola()` | Lo que vería si no hubiera nada en la mesa |
| `cerca_de(postura, final)` | La postura final, contada por el camino corto |

| Qué ves | Qué pasa |
|---|---|
| Se imagina un montón de cajas pegadas a la mano | En `es_de_fuera` falta el valor absoluto, o el 8 |
| El árbol no encuentra nunca | En `un_tiron`, tiene que salir de `desde` |
| Con atajos sale igual de largo | En `saltarse`, el primer trozo acaba en `i + 1`, y el segundo empieza en `j` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Planificador | El que busca un camino antes de moverse |
| Árbol de exploración | Un camino a tientas que se ramifica. RRT, en los libros |
| Mapa de alturas | Una tabla que dice, en cada casilla de la mesa, lo más alto que hay |

Restarse a sí misma vuelve siempre que haya algo que mirar con la mano delante. El árbol, en 11.1, para sacar una pieza de un hueco estrecho. E imaginar un mundo, en 12.1. Con **otro brazo** dentro.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Lo que ve la mano: imaginarse las cajas | Partes 1, 2 y 3 |
| 3. A tientas | Parte 4 |
| 4. Atajos | Parte 5 |
| 5. Acordarse | Parte 6 |
| 6. La mente del robot | Parte 7 |
| 7. Dónde está el aprendizaje | Parte 8 |
| 8. Hito 8.3 | Parte 9 |
| 9 a 11. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas y media, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un hombre en pijama, parado a oscuras en una puerta, con los ojos cerrados. Mirando.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** El sillón volvió a su sitio en primavera. Y me di otra vez. En la carta de C8.3 está la higuera, que explica por qué tantear al azar funciona tan bien. Si hoy algo se te resiste, será el árbol. Ponte de noche en la puerta de una habitación que no conozcas. No enciendas la luz. Y fíjate en lo que hacen tus manos.
