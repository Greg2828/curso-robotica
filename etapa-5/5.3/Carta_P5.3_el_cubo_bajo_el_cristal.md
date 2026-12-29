# Carta del cuaderno P5.3

## La era donde aprendí a montar en bici

*Para leer antes de abrir `P5.3_el_cubo_bajo_el_cristal.ipynb`. Va después de la carta de C5.2.*

---

Querido nieto:

Mi padre no me enseñó a montar en bicicleta. Me hizo algo mejor. Me hizo un **sitio**.

En las afueras del pueblo había una era, un redondel empedrado donde se trillaba. Un sábado la barrió entera. Quitó las piedras sueltas. Trazó con cal una raya a un lado y otra al otro. Y me dijo: «De aquí a allí. Los pies, en los pedales. Yo te digo cuánto te has acercado». Se sentó en una banqueta y sacó el periódico.

No me sujetó. No me explicó el equilibrio, que además no sabía explicarlo. Pero lo pensó **todo**: un suelo donde caerse no doliera mucho, una meta que se viera, una norma clara de lo que valía y lo que no, y una voz que decía «mejor» o «peor».

Aprendí en dos tardes. Y tardé cuarenta años en darme cuenta de quién había hecho el trabajo difícil.

Hoy la mano no va a aprender nada. Hoy vas a barrer la era. Vas a construir el sitio donde aprenderá en los próximos ocho temas.

La carta se lee en hora y cuarto. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P5.1:** la recompensa es la nota de lo que acaba de hacer.
>
> **De P3.7:** el jacobiano, la tabla de efectos, convierte «quiero la yema aquí» en ángulos de los motores.
>
> **De P3.11:** las entradas de una red tienen que andar cerca de 1. Si unas son enormes y otras diminutas, se atasca.

---

## Parte 1 · El muro

El timbre y el mando eran de un golpe. Decides, sale como sale, y se acabó. Hoy hay que **empujar un cubo hasta una marca**.

![La mano vista desde arriba con una lámina de cristal encima. Un cubo azul está pegado bajo el cristal, delante de la yema roja del índice. Un poco más allá, medio tapado por el cubo, un círculo naranja](imagenes/P5.3_la_mesa_de_cristal.png)

Encima de la palma hay una mesa de cristal. Por debajo del cristal, pegado con un imán, un **cubo azul**. No se cae. Se queda donde lo dejes, y si lo empujas, se desliza. La yema del índice llega hasta él desde abajo. La **meta** es el círculo naranja. En cada intento, el cubo y la meta salen en sitios distintos.

Prueba a hacerlo de un manotazo, con los ojos cerrados. Empujas un poco. ¿Y ahora? Ahora **tienes que mirar**. Porque lo que toca hacer depende de dónde ha quedado, y dónde ha quedado depende de lo que hiciste.

Cada decisión cambia la situación en la que tomarás la siguiente. En P5.1 no había «siguiente».

> **¿Cómo se le monta a alguien un sitio donde pueda aprender eso él solo?**

---

## Parte 2 · Lo que hace falta saber

### 2.1 · Tres sitios

Antes de cada empujoncito, ¿qué necesita saber la mano? Tres cosas, y cada una le llega por un camino:

| Qué | Cómo lo sabe |
|---|---|
| Dónde está su **yema** | Por sus motores. Es su cuerpo |
| Dónde está el **cubo** | Por el ojo |
| Dónde está la **meta** | Se lo pides tú |

A esa lista se la llama **estado**. Es la foto del momento, reducida a lo que importa. (La servilleta de tu abuela, pero hecha por ti.)

### 2.2 · No da igual cómo se escriba

Tres sitios, dos números cada uno: seis números. Podríamos dárselos tal cual. Pero piensa en el que los recibe. *«El cubo está en 12, y la meta en 20.»* Vale. Resta: faltan 8. ¿Y si se lo damos ya restado? *«Faltan 8.»* Es lo mismo, y le has quitado un trabajo.

Lo que decide el próximo empujón no son los sitios. Son las **flechas** entre ellos:

![Un círculo rojo, la yema. Un cuadrado azul, el cubo. Un círculo naranja, la meta. Una flecha marcada con un 1 va del cubo a la yema. Otra, con un 2, del cubo a la meta](imagenes/P5.3_dos_flechas_y_un_sitio.png)

1. De dónde a dónde están la yema y el cubo: `yema − cubo`.
2. Lo que le falta al cubo: `meta − cubo`.
3. Y dónde está el cubo en la mesa, por si anda cerca del borde.

Todo dividido, para que ande cerca de 1. Las dos primeras, entre 20. La tercera, entre 40.

A mano, con la yema en (−30, 0), el cubo en (−10, 20) y la meta en (10, 20):

```text
     yema − cubo     (−30 + 10,   0 − 20)   =   (−20, −20)    entre 20   →   −1,  −1
     meta − cubo     ( 10 + 10,  20 − 20)   =   ( 20,   0)    entre 20   →    1,   0
     cubo                                       (−10,  20)    entre 40   →   −0,25, 0,5
```

*(El «Tu turno 1» es escribir las tres parejas y pegarlas en una tabla de seis con `np.concatenate`. El corrector usa ese ejemplo.)*

No sale el color del cubo. Ni la hora. Ni lo que hizo hace tres pasos. **No hace falta**, y esa es la gracia de un buen estado. Cómo se comprueba que no hace falta es la carta de C5.3.

---

## Parte 3 · Lo que puede hacer, y cómo sabe si va bien

### 3.1 · La acción

¿Qué puede hacer? Mover la yema un poquito. Dos números: cuánto hacia delante y cuánto de lado. Y los dos entre **−1 y 1**. Un 1 quiere decir *todo lo que puedo*, que son 8 milímetros.

¿Por qué no dejar que pida milímetros directamente? Por dos cosas. Para que quien decide no tenga que saber de unidades. Y para que no pueda pedir un **disparate**. Si pide 3, se le da 1.

| Pide | Recortado | En milímetros |
|---|---|---|
| 0,5 | 0,5 | 4 |
| −3 | **−1** | −8 |

*(El «Tu turno 2» es recortar y multiplicar. En ese orden.)*

### 3.2 · La recompensa

Podríamos darle un 1 al final, si el cubo queda en la marca, y un 0 si no. Pero ya sabes lo que pasa: es el campo llano de C5.1. Casi todos los intentos valdrían cero.

Mejor ir dando pistas por el camino. Mi padre no decía «has llegado». Decía «mejor», «peor». Pues eso: **cuánto se ha acercado** el cubo en este paso. En centímetros.

| Faltaban | Faltan | Premio |
|---|---|---|
| 30 mm | 25 | **0,5** |
| 25 | 27 | **−0,2** |

*(El «Tu turno 3» es esa resta, entre 10. Lo que faltaba antes, menos lo que falta después. En ese orden, para que acercarse sea positivo.)*

### 3.3 · Una cosa muy bonita

Suma los premios de todo un intento. Faltaban 30, luego 25, luego 27, luego 10:

```text
     (30 − 25)   +   (25 − 27)   +   (27 − 10)
      30 − 25    +    25 − 27    +    27 − 10       el 25 se va con el 25, el 27 con el 27
      30                                  − 10      =   20
```

Los de en medio **se borran**. Solo queda lo que faltaba al empezar, menos lo que falta al acabar. Y eso quiere decir que no se puede hacer trampa. Si alguien se pone a acercar y alejar el cubo para juntar premios, lo que gana a la ida lo pierde a la vuelta.

No todas las pistas tienen esta propiedad. Cuando no la tienen, pasan cosas muy divertidas, y muy caras. Es el tema 5.10.

> **Estado, acción, recompensa.** Con esas tres palabras se describe desde una partida de ajedrez hasta un coche que conduce solo.

---

## Parte 4 · El formato de todos

### 4.1 · Los mismos tornillos

Hay miles de sitios donde aprender: juegos, brazos, coches, robots que andan. Y docenas de maneras de aprender. Si cada uno los hiciera a su aire, para juntar uno con otro habría que limar piezas. Así que se han puesto de acuerdo en los tornillos. Todos iguales. Ese acuerdo se llama **Gymnasium**.

Un sitio donde aprender es un **entorno**. Y un entorno es una caja con dos botones:

- `reset()`: empieza un intento. Te devuelve el estado, y una nota suelta por si quieres contar algo.
- `step(accion)`: haz esto. Te devuelve **cinco** cosas, siempre en este orden:

| | Nombre | Qué dice |
|---|---|---|
| 1 | observación | El estado de ahora |
| 2 | recompensa | La de este paso |
| 3 | terminado | ¿Se ha acabado la **tarea**? |
| 4 | agotado | ¿Se ha acabado el **tiempo**? |
| 5 | info | Cualquier otra cosa que quieras contar |

### 4.2 · Terminado no es agotado

¿Para qué dos maneras de acabar? Imagínate una partida de ajedrez. Si te dan jaque mate, se acabó. No hay futuro. Eso es **terminado**. Si suena la campana y hay que recoger las piezas, el futuro existía. Lo que pasa es que no lo has visto. Eso es **agotado**.

Parece una manía. Pero para uno que aprende a mirar el futuro, no es lo mismo que no lo haya o que no se lo hayas dejado ver. Contará en el 5.6.

Nuestra tarea no se termina nunca por sí misma. Aunque el cubo llegue, hay que dejarlo ahí. Así que «terminado» es siempre `False`. Lo que se agota es el tiempo: 25 decisiones.

*(El «Tu turno 4» es devolver las cinco cosas en su orden, separadas por comas. La tercera la pones tú.)*

### 4.3 · Un examinador que no es amigo tuyo

Luego viene la caja entera, `MesaDeCristal`, ya escrita. Léela sin prisa, y busca dónde se usa cada función tuya. Están las cuatro.

Y al final, una línea: `check_env(entorno)`. Eso **no lo hemos escrito nosotros**. Lo usa todo el mundo. Comprueba que cada cosa es de su tipo, que con la misma semilla sale lo mismo, que nada se sale de sus límites. No protesta. Y eso quiere decir que tu mesa vale para **cualquier** algoritmo de refuerzo que haya por ahí. También para los que se inventen el año que viene.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** El estado son seis números: dos flechas y un sitio. La acción, dos números entre −1 y 1. La recompensa, cuánto se ha acercado. Y todo metido en una caja con dos botones, con los mismos tornillos que usa el resto del mundo.
>
> La era está barrida. Vamos a probarla.

---

## Parte 6 · Mirar a cada paso

### 6.1 · Una regla de andar por casa

Para probar la mesa hace falta alguien que empuje. Todavía no hay nadie que haya aprendido, así que escribimos una regla **nosotros**:

- Si la yema está lejos del cubo, **acércate** a él.
- Si ya lo toca, **empújalo hacia la meta**, a pasos cortos.
- Si faltan menos de 3 milímetros, quieta.

*(El «Tu turno 5» es la dirección del empujón. El estado ya la lleva dentro: es la segunda pareja, `estado[2:4]`. Solo tienes que deshacer la división.)*

### 6.2 · Tres maneras de hacer lo mismo

El cuaderno hace cien intentos de cada:

| | Deja el cubo a menos de 1 cm, de cada 100 |
|---|---|
| Moviéndose al azar | 4 |
| Una **lista de memoria**, sin mirar | 30 |
| **Mirando** a cada paso | **75** |

La del medio es la que hay que entender. La regla hace un intento, mirando, y apuntamos todas las acciones que hizo. Y luego las repetimos **exactamente iguales**, con el mismo cubo y la misma meta. Deberían salir igual de bien, ¿no?

Solo ha cambiado una cosa. La yema tiembla **medio milímetro** en cada paso, y esta vez tiembla distinto. Medio milímetro. Pero se va acumulando, y como nadie mira, nadie lo corrige. Es bajar la era con los ojos cerrados, repitiendo de memoria los movimientos que te salieron ayer.

Quise verlo poco a poco. ¿Y si mira solo de vez en cuando?

![Barras. Mirando a cada paso, 75. Cada 2 pasos, 60. Cada 3, 49. Cada 5, 27. Cada 8, 20. Solo al principio, 2](imagenes/P5.3_mirar_a_cada_paso.png)

Saltarse una mirada de cada dos ya cuesta quince aciertos. Mirando cada cinco, pierde casi dos de cada tres.

> **Decidir a cada paso no es un lujo. Es lo que arregla los errores de los pasos anteriores.**

### 6.3 · Un error sin vuelta atrás

![Dos filas de cuatro fotos. En la de arriba, el cubo azul acaba tapando la meta naranja. En la de abajo, el cubo se pasa de largo, y la yema roja se queda empujándolo cada vez más lejos](imagenes/P5.3_uno_bueno_y_el_peor.png)

Mira la fila de abajo. El cubo se ha ido **más allá** de la meta. ¿Qué dice la regla? «Empújalo hacia la meta.» La meta ahora está **detrás**. Así que el dedo retrocede. Se separa del cubo. Lo ve lejos. «Si está lejos, acércate.» Se acerca… y lo empuja todavía más allá.

Desde donde está, el dedo solo puede alejarlo. Tendría que dar un rodeo, y ponerse al otro lado. La regla no lo sabe.

Quédate con esto, porque es la puerta del 5.4. Hay errores que **ya no tienen arreglo**. Y lo inteligente no es arreglarlos. Es **verlos venir**.

---

## Parte 7 · Lo que ve la mano

Hasta aquí, la posición del cubo nos la ha soplado el simulador. Es lo que se hace para practicar deprisa: una foto cuesta unas diez veces más que un paso. Pero de verdad, la mano solo tiene su ojo.

El ojo se equivoca **0,67 milímetros** de media, y 2,8 como mucho, con una foto diminuta de 160 por 120. Y con él, la regla acierta 28 de 40. Sin él, los mismos cuarenta, 33. Se nota, pero se vive.

Y fíjate en lo que nos regala el cristal. Como el dedo va **por debajo**, nunca tapa el cubo. En una mesa normal, tu propia mano te estorba justo cuando más falta te hace ver. Eso volverá, y con ganas, en la etapa 6.

---

## Parte 8 · La mente del robot

Hoy quien decide es una regla nuestra. Pues las preguntas, a la regla.

| | Aciertos de 60 |
|---|---|
| Tal cual | 50 |
| Sin decirle dónde está la meta (cree que está siempre 2 cm más allá del cubo) | 5 |
| Con el ojo desviado 1 cm hacia un lado | 6 |
| Con la mano temblando cuatro veces más | 24 |

**1. ¿Qué percibe, y qué se le escapa?**

Seis números. No percibe si está tocando el cubo, ni con cuánta fuerza. Y tampoco le ha hecho falta.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

**Se lo cree todo.** Si le engañas con la meta, empuja con la misma decisión hacia donde no es. Y un ojo desviado un centímetro la hunde.

Aquí el cuaderno saca una conclusión: que un sensor que miente siempre igual es peor que uno que tiembla, porque el temblor se corrige mirando otra vez. Suena de lo más sensato. Tan sensato, que fui a comprobarlo. Puse dos ojos con el **mismo** error. Uno, siempre hacia el mismo lado. Otro, cada vez hacia uno distinto:

![Dos líneas de aciertos según el error del ojo. La del que miente siempre igual va por encima: 68, 58 y 16. La del que se equivoca cada vez hacia un lado, por debajo: 50, 38 y 10](imagenes/P5.3_mentir_o_temblar.png)

**En esta mesa, sale al revés.** El que tiembla va peor. ¿Por qué?

Piensa en el mentiroso, desviado 5 milímetros. Deja el cubo un poco corrido: normalmente a unos 9 milímetros de la meta, en vez de a 6. Mal… pero a menos de un centímetro. Aprobado por los pelos. El que tiembla, en cambio, empuja un paso hacia la izquierda, y otro hacia la derecha, y otro no sé hacia dónde. Y el cubo se le escurre por un costado. Y esos son los errores sin vuelta atrás.

¿Entonces la frase es falsa? Le falta una pieza. El temblor se corrige mirando otra vez… **si te acuerdas de lo que viste**. Y esta regla no se acuerda de nada. Le di memoria: que haga la media de las tres últimas miradas. Con 10 milímetros de temblor, pasa de 10 aciertos a **24**, y ahí sí gana al mentiroso, que sacaba 16. Pero la memoria tampoco es gratis: con un ojo **perfecto**, hacer la media de tres miradas baja de 72 a 48, porque el cubo ya no está donde estaba.

Ya conoces ese trato. Se llama filtro.

**3. ¿Cómo decide?**

Mira, y aplica la regla. No recuerda lo que hizo antes, ni piensa en lo que vendrá después. Por eso no ve venir que el cubo se le va a pasar.

**4. ¿Qué ha cambiado dentro al aprender?**

**Nada.** No ha aprendido. Si repites el intento mil veces, cometerá mil veces el mismo error.

**5. ¿Qué ayuda necesita ahora?**

Saber qué situaciones son **buenas** y cuáles **malas**, aunque el premio todavía no se note. Que el cubo esté a un lado del dedo, por ejemplo. Hoy no resta nada. Y ya es un desastre. A eso se le llama *valor*, y es el tema 5.4.

---

## Parte 9 · Dónde está hoy el aprendizaje

En ningún sitio. Y conviene decirlo claro. La regla la has escrito tú, y es exactamente lo que este curso **no** quiere hacer. ¿Para qué la hemos escrito?

Para **probar la era**. Si ni una regla sensata mueve el cubo, el fallo está en la mesa, no en el que aprende. Y para tener una **marca que batir**.

El cuaderno cuenta que probaron otras cinco reglas igual de sensatas, y se quedaron entre 23 y 58 aciertos de cada 100. A mí me picó el orgullo. Escribí una con rodeo y todo: que se coloque detrás del cubo, que se centre, que si se pasa dé la vuelta por fuera. Un buen rato dándole vueltas. Sacó **45**. Peor que la tonta.

Qué mal se nos da explicar con palabras lo que nuestras manos hacen solas. En el 5.6, una red que empieza sin saber nada nos ganará a los dos. En esta misma mesa.

**¿Y un bebé?** Hacia los ocho o nueve meses, un bebé **aparta un cojín** para coger un juguete. Hace una cosa *para poder* hacer otra. Jean Piaget lo consideraba la primera conducta inteligente de verdad.

**Dónde falla la comparación.** El bebé decide qué le importa. A nuestra mano, el estado, las acciones y los premios se los hemos dado hechos. Elegirlos bien es la mitad del trabajo. Y ese lo ha hecho el de la banqueta.

---

## Parte 10 · El hito

**Un entorno propio, en el formato que usan todas las herramientas.** Tres pruebas:

1. Que el examinador oficial lo apruebe. **Lo aprueba.**
2. Que los premios **cuenten la verdad**: que su suma sea lo que se ha acercado el cubo de verdad. Se aparta en **0,000**. Es la cuenta que se borraba sola.
3. Que se pueda resolver mejor que al azar. La regla deja el cubo en su sitio **68 de cada 100** veces, y hacían falta 40.

| Línea | Cómo leerla |
|---|---|
| `class MesaDeCristal(gymnasium.Env)` | Una caja propia que **es** un entorno de Gymnasium: hereda lo que todos tienen en común |
| `super().reset(seed=seed)` | Antes de lo tuyo, haz lo que haría cualquier entorno: preparar el azar |
| `spaces.Box(-1, 1, (2,))` | «Dos números, cada uno entre −1 y 1.» Así el que llega sabe qué puede pedir |
| `*repartir(...)` | Reparte los dos resultados en los dos primeros huecos de `poner` |
| `*_, info = entorno.step(accion)` | Quédate con el último resultado, y olvida los demás |
| `pendientes.pop(0)` | Saca el primero de la lista, y te lo da |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Lo nuevo es el bloque del cristal.

| Orden | Qué hace |
|---|---|
| `con_cristal(plano)` | El cubo va sobre dos raíles invisibles, con rozamiento |
| `hacer_mapa()` | Con el jacobiano de P3.7, busca la postura del índice para 81 puntos bajo el cristal. Se hace una vez, y luego se mezclan las cuatro más cercanas |
| `poner(cubo, meta)` | Prepara un intento |
| `mover_yema(milimetros, azar)` | Un empujoncito de 40 milésimas de segundo, con medio milímetro de temblor |
| `calibrar_ojo()` | Enseña el cubo en 25 sitios conocidos, y ajusta el paso de píxeles a milímetros |

Dos simplificaciones. El cubo **no gira** sobre sí mismo, porque los raíles no le dejan. Y la simulación da pasos de 4 milésimas en vez de 2. Aquí basta, y va el doble de rápido.

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| `check_env` habla de `dtype` | Algo no es `float32`. Suele ser que `estado` devuelve una lista |
| `check_env` dice que no es determinista | Has usado un azar que no es `self.np_random` |
| La regla no toca el cubo | Mira los signos de `estado`: es yema **menos** cubo |
| Empuja hacia el lado contrario | La segunda pareja es meta **menos** cubo |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Estado | Todo lo que hace falta saber para decidir |
| Acción | Lo que puede hacer en cada paso |
| Entorno | La caja que recibe acciones, y devuelve estados y recompensas |
| Episodio | Un intento entero, desde `reset` hasta que se acaba |
| Gymnasium | El formato común de los entornos |

Esta mesa vuelve en el 5.5, el 5.6, y así hasta el 5.11. Estado, acción y recompensa, en todos los robots que entrenes en tu vida. `reset` y `step`, en cualquier programa de refuerzo que encuentres por ahí. Y premiar el acercarse, en el 5.10: cuándo una pista se vuelve una trampa.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y la mesa de cristal | Recuadro y Parte 1 |
| 3. El estado | Parte 2 |
| 4. La acción y la recompensa | Parte 3 |
| 5. El formato de todos | Partes 4 y 5 |
| 6. Decidir a cada paso, o de una vez | Parte 6 |
| 7. Lo que ve la mano | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 5.3 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Dos horas, y cinco «Tu turno». El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: una era recién barrida, dos rayas de cal, y un hombre en una banqueta que, sin levantar la vista del periódico, dice: «Mejor».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hemos metido el mundo en seis números, y hemos dicho: «Con esto basta». ¿Basta? ¿Cómo se sabe? En la carta de C5.3 hay una foto de una bola en mitad de un pasillo, y una pregunta que no se puede contestar. Si hoy algo se te resiste, será la caja de los dos botones. Piensa en una máquina de escribir de feria, de las de adivinar el futuro. Un botón para empezar. Otro para jugar, y cada vez que lo pulsas salen cinco papelitos, siempre en el mismo orden. No hay nada más dentro.
