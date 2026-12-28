# Carta del cuaderno P0.1

## La mano que se mira

*Para leer antes de abrir `P0.1_ver_moverse_la_mano.ipynb`. No hace falta saber nada de antes, ni tener el ordenador encendido.*

---

Querido nieto:

Me dices que abres los cuadernos y notas que las explicaciones dan saltos. Que lees una frase, la entiendes, lees la siguiente, y entre las dos había un escalón que nadie te enseñó. Eso no es torpeza tuya. Es que el cuaderno tiene prisa por ponerte la mano delante, y para correr hay que saltarse cosas.

Así que vamos a hacer un trato. Antes de cada cuaderno, una carta. En la carta no se corre. Aquí cuento lo mismo que hay en el cuaderno, todo, pero parándome en los escalones. Cuando después lo abras, no irás a descubrir nada: irás a **ver moverse** lo que ya tienes en la cabeza.

Tres costumbres para todas las cartas:

- Ninguna palabra rara aparece sin presentación.
- Cada idea llega primero con cosas de casa, y solo después con su nombre y su código.
- Los números que leas están medidos. He puesto en marcha la misma mano del cuaderno y los he apuntado de ahí.

Esta carta es larga porque el primer cuaderno presenta a todos los personajes de golpe. Calcula algo más de una hora de lectura, repartida en dos o tres ratos. Te aviso de los buenos sitios para parar.

---

## Parte 1 · El muro

Cierra los ojos y tócate la punta de la nariz con el dedo índice. *(Hazlo de verdad, son dos segundos.)*

Has acertado. Sin mirar, sin calcular nada, sin saber cuántos grados has doblado el codo. Tu cuerpo sabe dónde está tu dedo y qué tiene que hacer para llevarlo a un sitio.

Ahora imagina una mano de metal y plástico recién sacada de la caja. Tiene dieciséis motores. Le puedes decir a cualquiera de ellos «gira sesenta grados», y girará. Pero esa mano no sabe que tiene un dedo. No sabe dónde está, ni qué aspecto tiene, ni qué pasa en el mundo cuando ese motor gira. Si le pones delante un ojo, una cámara, tampoco le sirve de nada: verá una imagen llena de colores, y nadie le ha dicho que uno de esos colores es ella.

Entonces le pides una cosa que a ti te parece facilísima:

> «Pon la punta de tu dedo aquí, a esta altura de la foto».

Y no puede. No porque le falte fuerza, sino porque tú hablas de **sitios en una foto** y ella solo entiende de **grados de un motor**. Son dos idiomas, y no tiene diccionario.

```text
      LO QUE TÚ PIDES                    LO QUE ELLA SABE HACER

   «ponte a esta altura     ¿ ? ¿ ?      «gira el motor
    de la foto»          ◄──────────►     tantos grados»
```

Ese es el muro. Y todo el curso, los más de cien temas, es la historia de cómo una mano se fabrica ese diccionario ella sola, mirándose. Un bebé hace lo mismo: se pasa semanas observando sus propias manos hasta descubrir que son suyas y qué tiene que hacer para moverlas.

Lo bonito del cuaderno P0.1 es que el muro **cae el primer día**. En pequeño, con un solo dedo y con una regla muy sencilla, pero cae delante de ti. Vamos a prepararlo.

---

## Parte 2 · El papel que hace cosas

### 2.1 · Qué es un cuaderno

Un libro de recetas te dice «bate dos huevos». Tú lees la frase y los huevos siguen en la nevera. Imagina ahora un libro raro en el que, al tocar la frase con el dedo, los huevos se batieran solos y el resultado apareciera en la página, debajo de la frase.

Eso es un **cuaderno**. Una página que mezcla dos tipos de trozos:

- **Texto**, como este, que se lee.
- **Celdas de código**, que son cajas con instrucciones para el ordenador. Al pulsar el triángulo ▶, el ordenador hace lo que pone y escribe el resultado justo debajo.

«Código» es la palabra que se usa para «instrucciones escritas en un idioma que el ordenador entiende». Nada más. El idioma del curso se llama Python, y hoy no tienes que entenderlo: empieza en el cuaderno siguiente, desde la primera línea.

Para poner en marcha una celda tienes dos maneras que hacen lo mismo:

- Pulsar el triángulo ▶, que está a la izquierda de la celda (en Jupyter, arriba).
- Hacer clic dentro de la celda y pulsar a la vez las teclas *Mayúsculas* e *Intro*.

A poner en marcha una celda se le dice **ejecutarla**. Mientras trabaja verás un asterisco entre corchetes, `[*]`, o un círculo que gira. Significa «espera, estoy en ello».

### 2.2 · Por qué el orden importa

El cuaderno te pedirá que ejecutes las celdas de arriba abajo, sin saltarte ninguna. Tiene un motivo.

Cuando montas un mueble, el paso 7 dice «atornilla el estante al lateral». Da por hecho que el lateral ya está montado, porque lo hiciste en el paso 3. Si te saltaste el 3, el paso 7 no está mal escrito: es que habla de algo que no existe todavía.

Las celdas funcionan así. La primera prepara la mano; la segunda la mueve. Si ejecutas la segunda sin la primera, el ordenador te dirá que no sabe de qué mano le hablas. No se rompe nada: vuelves a la primera, la ejecutas y sigues.

### 2.3 · Quién hace el trabajo: el kernel

Aquí hay un escalón que el cuaderno pasa deprisa. La página que ves **no hace nada**. Es papel. Detrás hay un programa que no se ve, que lee la celda, la ejecuta y se acuerda de lo que ha hecho. Se llama **kernel** (se lee «kérnel», y en inglés significa «núcleo», como el hueso de una fruta).

Piensa en un restaurante. La página es la carta. El kernel es el cocinero, que está detrás de la puerta.

```text
      LO QUE VES                          LO QUE NO VES

   ┌───────────────────┐    pides     ┌───────────────────┐
   │  celda 1       ▶  │ ───────────► │                   │
   │                   │              │  el kernel:       │
   │  resultado        │ ◄─────────── │  hace el trabajo  │
   │                   │    sirve     │  y SE ACUERDA     │
   └───────────────────┘              └───────────────────┘
```

De ahí salen dos cosas que, si no las sabes, parecen brujería:

- **Al día siguiente nada funciona.** El texto y los resultados siguen en la página, pero el cocinero se fue a casa y olvidó todo. Hay que empezar otra vez por la primera celda.
- **Hay que elegir cocinero.** En tu Raspberry puede haber varios, uno por cada proyecto, y cada uno conoce unas herramientas distintas. El de este curso se llama «Curso robótica (mano LEAP)». Con otro, la primera celda dará un error largo y feo, y la culpa no será tuya.

Cómo se elige depende de dónde abras el cuaderno:

| Dónde lo abres | Qué haces |
|---|---|
| **VS Code**, en la Raspberry | Arriba a la derecha, «Seleccionar kernel», luego «Kernel de Jupyter», luego **Curso robótica (mano LEAP)** |
| **Jupyter**, en la Raspberry | Nada: ya viene elegido |
| **Google Colab**, por internet | Nada: Google te presta un ordenador ya preparado |

Una última cosa del papel. Cuando abras el cuaderno verás vídeos y cifras que **ya están ahí**. Son de una ejecución de prueba, como la foto del plato que viene en la receta. Al pulsar ▶ se cambian por los tuyos.

---

## Parte 3 · El taller

La primera celda se llama «Preparar el taller». Está plegada, para que no asuste, porque dentro lleva casi trescientas líneas. El cuaderno la llama «la fontanería», y es buena palabra: cuando abres un grifo no piensas en las tuberías, pero alguien las puso.

La primera vez tarda alrededor de un minuto, y ha terminado cuando leas «Taller listo». Te cuento qué ocurre en ese minuto, para que no sea magia.

**Trae el mundo.** Descarga un programa llamado **MuJoCo**. El nombre viene del inglés y quiere decir, más o menos, «cómo se mueven las cosas con muchas articulaciones cuando se tocan». Es un **simulador**: un programa que sabe física. Le describes un objeto, con sus piezas, sus pesos y sus bisagras, y él calcula cómo se mueve.

**Trae el cuerpo.** Descarga la descripción de una mano robótica que existe de verdad, llamada **LEAP**. No es un dibujo de la mano. Es una lista de datos: esta pieza pesa tanto, esta bisagra gira en esta dirección, aquí hay un motor.

**Le pega cuatro pegatinas de color** en las puntas de los dedos. Enseguida verás para qué.

**Coloca la cámara**, siempre en el mismo sitio.

**Deja preparadas unas órdenes** con nombres que se entienden: `saludar`, `mover`, `practicar`… Son las que usarás tú.

Al final de la carta, en la Parte 13, abro esa celda y te enseño las tuberías. Déjalo para otro día.

### Los tres personajes

Cuando el taller está listo hay tres personajes en escena, y van a estar ahí todo el curso:

| Personaje | Qué es | En una persona sería |
|---|---|---|
| **La mano** | Tres dedos largos y un pulgar, movidos por 16 motores | El cuerpo |
| **El simulador** | MuJoCo, que calcula cómo se mueve todo según las leyes de la física | El mundo: el peso, el suelo, los golpes |
| **La cámara** | Un ojo que mira la mano y le hace fotos | Los ojos |

Fíjate en que falta alguien. Hay cuerpo, hay mundo y hay ojos. **No hay mente.** Nadie decide nada. Durante la primera mitad del cuaderno, la mente la pones tú: tú das la orden y tú miras la foto. En la segunda mitad te apartas un poco y le dejas el sitio a ella.

---

## Parte 4 · El primer movimiento, y por qué no es un dibujo animado

La segunda celda tiene una sola palabra: `saludar()`. La mano está tumbada con la palma hacia arriba. Levanta los tres dedos largos, uno tras otro, y dobla el pulgar. Luego los devuelve a su sitio en orden contrario. Dura unos tres segundos.

Se ve como unos dibujos animados, y no lo es. La diferencia entre las dos cosas es de las más importantes del curso, así que la miro despacio.

En un **dibujo animado** de una pelota que bota, un dibujante ha decidido dónde está la pelota en cada imagen. Si quiere que se quede flotando, flota. La pelota no pesa: la mano del dibujante la lleva.

En un **simulador**, nadie ha decidido dónde está la pelota. Le has dicho «hay una pelota, pesa tanto, está a esta altura», y la sueltas. Dónde estará dentro de un instante **se calcula**, con su peso y su velocidad. Si bota tres veces, es porque la cuenta ha dado tres botes. A lo mejor tú esperabas dos.

En `saludar()` a cada motor se le ha dado una sola orden: «ve a 70 grados», y más tarde «vuelve a 0». Todo lo que ves entre medias, la subida, el pequeño vaivén al llegar, lo ha calculado el simulador.

Y de aquí sale la razón de que el curso empiece en un simulador y no comprando una mano: **lo que aprenda aquí lo aprenderá de un mundo con reglas**, no de un dibujo hecho a gusto de alguien. Un mundo de números, sí, con pesos y rozamientos aproximados. Pero que no hace trampas a su favor.

---

## Parte 5 · Conocer la mano

La celda `presentar_mano()` hace una foto y le pone letreros. Es esta:

![La mano LEAP vista por la cámara del curso, con letreros](imagenes/P0.1_la_mano.png)

Tómate un minuto con ella, porque la vas a ver cientos de veces.

- **Tres dedos largos**: índice, corazón y anular. No hay meñique. Con tres dedos y un pulgar ya se pueden coger muchísimas cosas, y cada dedo de más son cuatro motores más que pagar, alimentar y controlar.
- **Un pulgar**, a la izquierda de la foto, más separado y con otra manera de moverse. El tuyo también es distinto: es el que se enfrenta a los demás.
- **La palma**, el bloque gris grande.
- **La yema** de cada dedo, que es su punta, con su pegatina: roja en el índice, verde en el corazón, magenta en el anular y amarilla en el pulgar.

Los 16 motores se reparten así: 4 en cada dedo, y 4 dedos contando el pulgar. Cada motor mueve una articulación, que es el sitio por donde algo se dobla. Hoy solo usarás **uno por dedo**, el del nudillo.

### Para qué son las pegatinas

En el cine, cuando quieren que un personaje inventado se mueva como un actor, le pegan al actor bolitas por el cuerpo. La cámara no entiende de codos ni de rodillas, pero encontrar una bolita brillante es fácil. Sabiendo dónde están las bolitas, saben dónde está el cuerpo.

Aquí es el mismo truco. Los cuatro dedos son grises y se parecen mucho. Con un color distinto en cada yema, distinguirlos deja de ser un problema difícil. Es una ayuda, como los ruedines de una bicicleta: en el tema 3.8 se los quitaremos, y tendrá que reconocer sus dedos sin colores.

### Desde dónde mira el ojo

La cámara está delante de la mano, a 42 centímetros, mirando hacia abajo con cierta inclinación. Como si la mano tuviera una cabeza y se mirara su propia palma. Siempre la usaremos desde ese sitio, y conviene que así sea: si el ojo se moviera de un día para otro, lo aprendido ayer no valdría hoy.

> **Buen sitio para parar.** Ya conoces el papel, el taller y a los personajes. Lo siguiente es dar órdenes.

---

## Parte 6 · Dar una orden

### 6.1 · La frase, trozo a trozo

La primera orden del cuaderno es esta:

```python
mover("indice", 60)
```

Parece un jeroglífico durante cinco segundos. Léela como lo que es, una frase:

> «Mueve el índice hasta 60 grados».

El ordenador necesita que la frase vaya siempre con la misma forma, porque no sabe adivinar. Cada signo tiene su trabajo:

| Trozo | Cómo lo dirías en voz alta | Qué trabajo hace |
|---|---|---|
| `mover` | «mueve» | Es el nombre de la acción |
| `(` … `)` | «con estos datos» | Entre los paréntesis va lo que la acción necesita saber |
| `"indice"` | «el índice» | Qué dedo. Las comillas avisan de que es una palabra, escrita tal cual. Va sin tilde |
| `,` | una pausa | Separa un dato del siguiente |
| `60` | «hasta sesenta» | El ángulo. Los números van sin comillas |

Casi todas las órdenes de Python tienen esa forma: **un nombre, y entre paréntesis lo que necesita**. Cuando no necesitan nada, los paréntesis van vacíos, como en `saludar()`. Es como la diferencia entre decirle a alguien «saluda» y decirle «trae»: con «saluda» ya sabe qué hacer; con «trae» falta decir el qué.

**¿Y por qué tanto cuidado con las comillas?** Porque para el ordenador, una palabra sin comillas es el **nombre de algo** que tiene guardado, y una palabra con comillas es **un texto**, letras sin más. Si escribes `mover(indice, 60)`, buscará algo guardado que se llame `indice`, no lo encontrará y protestará. No se ha enfadado. Ha buscado y no hay.

### 6.2 · Qué es un ángulo

Un ángulo dice **cuánto ha girado algo**. No dice lo lejos que está ni lo grande que es, solo cuánto ha girado.

Abre una puerta. Cerrada son 0 grados. Abierta del todo en escuadra, haciendo una L con la pared, son 90. A medio camino, 45. Con 60 está abierta dos tercios de ese recorrido.

En el dedo, la bisagra es el nudillo. A 0 grados está estirado, tumbado como el resto de la mano. A 90 apunta al techo.

```text
        90 grados: apunta al techo
            │
            │    60 grados
            │   ╱
            │  ╱
            │ ╱
   nudillo  ●──────────── 0 grados: estirado
```

En el cuaderno podrás cambiar el número y el dedo tantas veces como quieras: `"indice"`, `"corazon"` y `"anular"` aceptan de 0 a 90; `"pulgar"`, de 0 a 75, porque más allá choca. Si escribes algo que no entiende, la mano no se mueve y te lo dice. No hay manera de romperla.

Un detalle pequeño que ahorra disgustos: en el código los decimales van con **punto**. Cuarenta y cinco y medio es `45.5`. La coma ya tiene trabajo, separar un dato de otro, así que si escribes `45,5` el ordenador cree que le has dado dos números, el 45 y el 5.

---

## Parte 7 · Lo que pides y lo que pasa

Debajo del vídeo de `mover("indice", 60)` salen tres líneas. Mira las dos primeras:

```text
Orden que has escrito:     60,0 grados
Ángulo que mide el sensor: 59,1 grados
```

- La **orden** es lo que has pedido.
- El **sensor** es un aparato que mide. El de este motor dice cuánto ha girado de verdad su articulación.

Has pedido 60 y ha salido 59,1. El cuaderno te dice que no es un error y lo explica en tres frases. Aquí hay un escalón, y lo subimos entero, porque este hueco de casi un grado te va a acompañar hasta la última etapa.

### 7.1 · El motor es una goma

Uno se imagina un motor como alguien muy obediente: le dices 60 y se planta en 60. No es así como trabaja este. Trabaja como **una goma elástica**.

Imagina que atas una goma a la punta de un palo. El otro extremo lo sujetas tú, justo en la posición «60 grados». La goma tira del palo hacia tu mano. Y una goma tiene una costumbre:

- Muy estirada, tira **mucho**.
- Poco estirada, tira **poco**.
- Sin estirar, **no tira nada**.

El motor hace exactamente eso. Mira cuánto le falta al dedo para llegar a la orden y tira en proporción. Si le faltan 40 grados, tira con ganas. Si le falta 1, tira cuarenta veces menos. Si no le falta nada, no hace fuerza ninguna.

### 7.2 · El dedo pesa

Ahora súmale una cosa que en los dibujos animados no existe: el dedo pesa. Su peso quiere tumbarlo, todo el rato, sin descanso.

Pregúntate qué pasaría si el dedo llegara justo a 60. La goma estaría sin estirar. No tiraría nada. ¿Y quién sujetaría entonces el peso? Nadie. El dedo empezaría a caer.

Al caer un poquito, la goma se estira un poquito y empieza a tirar. Cae otro poquito, tira otro poquito más. Y llega un punto en que **lo que tira la goma es exactamente lo que pesa el dedo**. Ahí se queda quieto.

```text
                    orden: 60 ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─
                                  ↑ este hueco es lo que
                                  │ tiene que estirarse la goma
                                  ↓ para sujetar el peso
      el dedo se queda aquí: 59,1 ─────────────────
```

Así que ese grado que falta no es que el motor sea malo. **Es el precio de sujetar el peso.** Sin hueco no hay tirón, y sin tirón el dedo se cae.

### 7.3 · La prueba: el hueco cambia con la postura

Si esto es verdad, tiene que notarse en algo más. Vamos a comprobarlo, que es lo que se hace con una explicación bonita antes de creérsela.

Coge una escoba por el extremo del palo y mantenla **horizontal**, con el brazo estirado. A los diez segundos te arde la muñeca. Ahora ponla **vertical**, apuntando al techo. La puedes sostener toda la tarde. Es la misma escoba y pesa lo mismo. Lo que cambia es cuánto se empeña su peso en girarte la muñeca: tumbada, muchísimo; de pie, casi nada.

El dedo es una escoba pequeña. Así que, si la explicación es buena, el hueco tiene que ser **grande con el dedo tumbado y pequeño con el dedo de pie**. Estas son las medidas:

| Orden | Sensor | Hueco | Cómo está el dedo |
|---|---|---|---|
| 0 | −1,5 | 1,5 | tumbado: su peso tira al máximo |
| 30 | 28,6 | 1,4 | casi tumbado |
| 60 | 59,1 | 0,9 | más de pie que tumbado |
| 90 | 89,8 | 0,2 | de pie: casi no hay nada que sujetar |

Sale clavado. El hueco se encoge a medida que el dedo se pone de pie.

De paso se aclara un número que en el cuaderno puede chocarte: ese **−1,5** de la primera fila. El signo menos solo dice «al otro lado del cero», como los grados bajo cero del termómetro. Le pides 0, el peso lo vence un poco, y el dedo cuelga grado y medio **por debajo** de estirado.

Y el pulgar, en cambio, clava los 40 que le pide el cuaderno: orden 40,0 y sensor 40,0. ¿Es un motor mejor? No. En esa postura el pulgar gira **de lado**, como una puerta, y el peso de una puerta no la abre ni la cierra. No hay nada que sujetar, y sin peso no hay hueco.

### 7.4 · El dedo se pasa y vuelve

En el vídeo se ve otra cosa: el dedo no llega a 60 y se para. Sale disparado, **se pasa hasta 71**, retrocede, se queda un pelo corto y por fin se asienta.

Otra vez la goma. Al principio el dedo está a 0 y la orden en 60: goma estiradísima, tirón enorme, y el dedo coge muchísima velocidad. Cuando llega a 60, la goma ya no tira. Pero **el dedo va lanzado**, y algo que va lanzado no se para porque dejen de empujarlo. Un columpio tampoco se detiene al pasar por abajo.

Así que sigue de largo. Al pasarse, la goma se estira hacia el otro lado y empieza a frenarlo, lo para en 71 y lo trae de vuelta. Como vuelve con algo de velocidad, se pasa un poco también por el otro lado, hasta unos 56. Y cada vaivén es más pequeño que el anterior, porque el rozamiento se va comiendo el movimiento.

Todo esto dura unas tres décimas de segundo. El punto más alto llega a las cinco centésimas de empezar: menos que un parpadeo. Por eso el cuaderno te lo enseña después en una gráfica.

> **Lo que te llevas de aquí.** La orden es un deseo. El sensor cuenta lo que ha pasado. Entre los dos siempre hay algo: un peso, un rozamiento, un impulso. Un buen ingeniero de robots nunca da por hecho que lo pedido es lo ocurrido. Lo mide.

> **Buen sitio para parar.** Lo que viene ahora es la vista, y es el corazón del cuaderno.

---

## Parte 8 · Qué ve un ojo de máquina

La tercera línea debajo del vídeo decía:

```text
La cámara ve la yema en:   columna 310 y fila 115
```

Hasta aquí sabías dónde está el dedo de dos maneras: por lo que ordenaste y por lo que mide el sensor. Esta es la tercera, **mirarlo**, y es la que más se parece a cómo aprendemos nosotros. Para entender esa línea hacen falta cuatro ideas pequeñas. Una detrás de otra.

### 8.1 · Una foto es un mosaico

¿Has visto un mosaico romano? De lejos hay un pez. Te acercas y no hay ningún pez: hay piedrecitas cuadradas, cada una de un solo color. El pez lo pones tú.

Una foto digital es eso. Cada piedrecita se llama **píxel**, del inglés *picture element*, «elemento de la imagen». Un píxel no tiene forma ni dibujo: tiene **un color y nada más**.

La celda `mirar_de_cerca()` te lo enseña con una lupa sobre el borde de la yema roja:

![A la izquierda, la foto entera con un recuadro blanco en la yema roja. A la derecha, ese recuadro ampliado: cuadraditos rojos que se encuentran con cuadraditos azules](imagenes/P0.1_la_lupa.png)

Mira el borde. De lejos es una curva suave; de cerca, una escalera. Y fíjate en los cuadraditos del límite, de un rojo oscuro y sucio: ahí cae a la vez un trozo de yema y un trozo de suelo, y como cada piedrecita solo puede tener un color, lleva una mezcla de los dos.

Nuestra foto tiene 480 piedrecitas de ancho y 360 de alto. En total, 480 × 360 = **172 800**. La cámara de un móvil tiene millones, pero con estas nos basta y el ordenador las repasa mucho más deprisa.

### 8.2 · Cada piedrecita tiene una dirección

Si quiero hablarte de una piedrecita concreta, necesito decirte cuál. Con dos números basta, como en el juego de los barcos:

- La **columna**: cuántas hay que contar desde el borde **izquierdo**.
- La **fila**: cuántas hay que contar desde el borde **de arriba**.

```text
   columna 0                        columna 479
      ┌──────────────────────────────────┐  fila 0
      │                                  │
      │          ●  ← columna 200,       │
      │             fila 100             │
      │                                  │
      └──────────────────────────────────┘  fila 359
```

Se empieza a contar en 0, y por eso la última columna es la 479 y no la 480.

Lee otra vez lo de la fila, porque tiene trampa y todo el mundo cae: **se cuenta desde arriba**. En las gráficas del colegio, más arriba era un número más grande. Aquí es al revés. Las pantallas se dibujan empezando por arriba, igual que se lee un libro: la primera línea es la de arriba.

La consecuencia hay que tenerla en los huesos:

> Si algo **sube** en la foto, su número de fila **baja**.

Piensa en los pisos de un edificio en el que el portero numerara desde la azotea: la azotea es el piso 0, y la calle, el 359. Subir es ir hacia números pequeños.

*(En el cuaderno te pedirán que adivines si, al pasar de 60 a 45 grados, la yema saldrá más arriba o más abajo, y con qué clase de número. Con el portero de la azotea ya puedes contestar.)*

### 8.3 · Un color son tres números

El cuaderno dice que la cámara «se queda con los píxeles que son claramente rojos». Ahí está uno de los saltos: ¿cómo sabe un ordenador que algo es rojo, si no ve?

Porque dentro de cada piedrecita no hay un color. Hay **tres números**: cuánto rojo, cuánto verde y cuánto azul. Imagina tres lamparitas en cada píxel, una de cada color, con un mando que va de 0 (apagada) a 255 (a tope). Mezclando las tres sale cualquier color.

Estos son píxeles de verdad, sacados de la foto de la mano:

| Qué piedrecita | Rojo | Verde | Azul |
|---|---|---|---|
| Centro de la yema roja | 255 | 19 | 19 |
| La yema roja, cerca del borde, con menos luz | 177 | 9 | 9 |
| La yema magenta del anular | 255 | 18 | 255 |
| La yema amarilla del pulgar | 223 | 189 | 0 |
| La palma gris | 154 | 171 | 199 |
| El suelo azul oscuro | 25 | 51 | 76 |

Así que la pregunta «¿es rojo?» hay que convertirla en una pregunta **sobre tres números**. Y ahora viene lo divertido, porque la primera idea que se te ocurre falla. Vamos a verla fallar.

**Primer intento: «es rojo si tiene mucho rojo».** Pongamos, más de 100. Suena razonable. Mira la tabla: la palma gris tiene 154 de rojo. Pasa. El gris claro lleva mucho de los tres colores a la vez, y mucho de los tres incluye mucho rojo. Aplicado a la foto entera, pasan 19 509 píxeles, y su centro cae en mitad de la mano. No sirve.

**Segundo intento: «mucho rojo, y además el rojo es más del triple que el verde».** El gris ya no pasa, porque 154 no es el triple de 171. El amarillo tampoco, porque lleva 189 de verde. ¿Y el magenta? Rojo 255, verde 18: pasa. Quedan 2 866 píxeles, repartidos entre la yema roja y la magenta. Su centro cae entre las dos, y entre las dos está… la yema **verde** del corazón. Un buscador de rojo que señala el dedo verde. No sirve.

**Tercer intento: «mucho rojo, más del triple que el verde y también más del triple que el azul».** El magenta cae, porque lleva 255 de azul. Quedan 1 509 píxeles, todos de la yema del índice. Ahora sí.

¿Ves lo que ha pasado? Lo que hace rojo al rojo no es **tener mucho rojo**, sino **tener mucho más rojo que de lo demás**. Y comparar los colores entre sí trae un regalo: con sombra, los tres números bajan a la vez, pero la proporción se mantiene. El píxel 177, 9, 9 está más oscuro que el 255, 19, 19, y pasa la prueba igual de bien.

Para el verde, el magenta y el amarillo hay una regla parecida, cada una con sus proporciones.

### 8.4 · De una mancha a un punto

Tenemos 1 509 piedrecitas rojas. Pero yo quiero **un** sitio, no mil quinientos. ¿Cuál elijo?

El de en medio. Y «el de en medio» se calcula con una cuenta que ya conoces, la media: sumas y divides entre cuántos hay. Con una mancha de juguete de solo cinco píxeles:

```text
              columna 10   11   12
      fila 4               ■
      fila 5          ■    ■    ■
      fila 6               ■

   columnas:  11 + 10 + 11 + 12 + 11 = 55     55 / 5 = 11
   filas:      4 +  5 +  5 +  5 +  6 = 25     25 / 5 = 5

   centro de la mancha: columna 11, fila 5
```

Con la yema se hace lo mismo, sumando 1 509 columnas y 1 509 filas. Sale columna 336, fila 284. Ese es el centro del índice con la mano abierta.

Eso es todo el buscador: mirar las 172 800 piedrecitas, quedarse con las rojas y calcular el punto medio. La celda `donde_ve_cada_yema()` lo hace con los cuatro colores y marca cada centro con una cruz blanca. El simulador, que sabe la respuesta exacta porque la calcula por otro camino, confirma que con la mano abierta cada centro sale a menos de un píxel del verdadero.

En el tema 0.3 este buscador lo escribirás tú. Acabas de entender cómo funciona, que es la parte difícil.

---

## Parte 9 · Tres maneras de decir lo mismo

### 9.1 · La tabla de los tres idiomas

La celda `tres_formas([0, 30, 60, 90])` manda el índice a cuatro ángulos y apunta, en cada uno, lo que se pidió, lo que midió el sensor y dónde lo vio la cámara:

| Orden | Sensor | La cámara ve la yema en |
|---|---|---|
| 0 | −1,5 | columna 336, fila 284 |
| 30 | 28,6 | columna 336, fila 205 |
| 60 | 59,1 | columna 310, fila 115 |
| 90 | 89,8 | columna 275, fila 61 |

![Cuatro fotos del índice con órdenes de 0, 30, 60 y 90 grados, con una cruz blanca en la yema y su columna y su fila marcadas](imagenes/P0.1_cuatro_posturas.png)

Mírala como quien mira tres traducciones de un mismo libro. Cada línea es **una sola postura** contada de tres maneras. Y se aprenden tres cosas.

**Una: la cámara no ve grados.** Busca un 60 o un 59,1 en la columna de la cámara. No está. La cámara solo puede decir «hay una mancha roja en la columna 310, fila 115». Que eso signifique «el dedo está a 59 grados» no está escrito en la foto. Tú lo sabes porque tienes el sensor al lado y puedes emparejar una columna con la otra. La mano, al empezar, no lo ha emparejado nunca.

Es como oír una palabra en un idioma que no conoces. Los sonidos te llegan perfectos. El significado hay que aprenderlo, y se aprende juntando muchas veces el sonido con la cosa.

**Dos: al subir el dedo, la fila baja.** De 284 a 61. El portero de la azotea.

**Tres: la relación no es pareja.** Esto merece su propio apartado.

### 9.2 · Por qué un mismo giro no siempre se ve igual

De 0 a 30 grados, la yema sube 284 − 205 = 79 filas. De 60 a 90, que son también 30 grados, sube 115 − 61 = 54. Mismo giro del motor, distinto resultado en la foto. ¿Por qué?

Ten delante un reloj de agujas, o imagínalo, y fíjate solo en **la altura** a la que está la punta del segundero.

- Cuando pasa por las 3, la aguja está tumbada. Cada segundo que avanza cambia mucho la altura de la punta: va casi recta hacia arriba o hacia abajo.
- Cuando pasa por las 12, la aguja está de pie. Avanza lo mismo cada segundo, pero la punta se mueve **de lado**. Su altura apenas cambia.

```text
              12
               │  ← aquí la punta va de lado:
               │     la altura casi no cambia
               │
               ●────────── 3  ← aquí la punta va hacia
                                 arriba: la altura cambia mucho
```

La yema es la punta de una aguja, y el nudillo, el centro del reloj. Tumbado o a media altura, cada grado la hace subir mucho en la foto. Casi de pie, cada grado la mueve más de lado que hacia arriba. Medido de diez en diez grados se ve muy claro:

| Tramo de la orden | Filas que sube la yema |
|---|---|
| de 0 a 10 | 22 |
| de 10 a 20 | 27 |
| de 20 a 30 | 30 |
| de 30 a 40 | 31 |
| de 40 a 50 | 31 |
| de 50 a 60 | 28 |
| de 60 a 70 | 24 |
| de 70 a 80 | 18 |
| de 80 a 90 | 12 |

En nuestra foto no es exactamente el reloj, porque la cámara mira la mano desde arriba y un poco de lado. Por eso el tramo que más sube no es el primero, sino los del centro. Y por eso la columna también cambia: el dedo, visto de medio lado, se inclina hacia la izquierda al levantarse, de la 336 a la 275.

**Guarda esta tabla en la cabeza.** Por el centro, entre 20 y 50, cada diez grados valen unas 30 filas, siempre casi igual. Por arriba, cada vez menos. Dentro de un rato esa diferencia va a hacer tropezar a la mano, y tú sabrás por qué.

### 9.3 · El rebote, contado dos veces

La celda `seguir_con_la_camara()` repite el movimiento a 60 grados y, durante un segundo, apunta 125 veces lo que dice el sensor y lo que ve la cámara. Este es el principio, que es donde pasa todo:

![Dos gráficas: arriba el ángulo del sensor sube hasta 71 y se queda en 59,1; abajo la fila de la yema baja hasta la 83 y se queda en la 115](imagenes/P0.1_el_rebote.png)

Si las gráficas te imponen, se leen así: hacia la derecha pasa el tiempo; la altura de la línea dice cuánto vale el número en ese momento. Pon el dedo en la línea azul y síguela. Sube deprisa, se pasa de la raya de puntos, llega a 71, baja, y se queda plana en 59,1. Es el columpio de la Parte 7.

Ahora sigue la naranja. Es **la misma historia boca abajo**. Cuando el dedo sube, la fila baja. En el instante en que el sensor marca 71, la yema está en la fila 83, la más alta que alcanza. Cuando el sensor se aquieta en 59,1, la yema se aquieta en la 115.

Quédate un momento con eso. Son dos aparatos que no se conocen. Uno está metido en el nudillo y no ve nada. El otro está a 42 centímetros y no sabe lo que es un grado. Y cuentan lo mismo a la vez, porque **miran al mismo dedo**.

En ese acuerdo se apoya todo el curso. Si lo que se siente y lo que se ve van siempre de la mano, entonces se puede aprender a pasar de lo uno a lo otro. El diccionario existe. Falta que ella lo encuentre.

> **Buen sitio para parar.** Tienes ya todo lo necesario. Lo que queda es lo más bonito del cuaderno.

---

## Parte 10 · La mano aprende

### 10.1 · El examen sin haber estudiado

Volvemos al muro. Le vas a pedir: «pon tu yema roja en la fila 130 de tu foto». No le dices cuántos grados, porque eso es justamente lo que tiene que averiguar.

La celda `examinar()` le pide cinco filas: 130, 150, 170, 190 y 220. Como no sabe nada, en cada una elige un ángulo **al azar**, como quien marca casillas en un examen sin haber abierto el libro:

| Le pides la fila | Elige la orden | Se ve en la fila | Fallo |
|---|---|---|---|
| 130 | 38,0 | 180 | 50 |
| 150 | 57,8 | 121 | 29 |
| 170 | 21,5 | 231 | 61 |
| 190 | 57,7 | 121 | 69 |
| 220 | 29,0 | 208 | 12 |

El **fallo** es la distancia entre lo que pediste y lo que salió, sin importar si se pasó o se quedó corta. La media de los cinco es 44,2 filas. Un desastre, como debe ser. Y es importante haberlo medido antes, porque «ha mejorado» no significa nada si no sabes de dónde partía.

### 10.2 · Practicar: moverse y mirarse

Ahora la dejas sola con `practicar(20)`. Hace veinte intentos. En cada uno:

1. Se manda a sí misma una orden al azar, entre 15 y 60 grados.
2. Espera a que el dedo se quede quieto.
3. Se hace una foto y busca su yema roja.
4. Apunta en su memoria dos cosas: **qué ordené** y **en qué fila me vi**.

Los cinco primeros apuntes son estos:

```text
   intento │  ordené  │ me vi en la fila
   ────────┼──────────┼──────────────────
      1    │   38,0   │      181
      2    │   57,8   │      121
      3    │   21,5   │      231
      4    │   57,7   │      121
      5    │   29,0   │      208
```

Fíjate en lo que **no** hay en ese cuaderno de notas. No pone «bien» ni «mal». Nadie la felicita ni la corrige. No está intentando llegar a ningún sitio. Se mueve, se mira y apunta.

Los bebés hacen lo mismo con los brazos en la cuna, y tiene un nombre precioso: **balbuceo motor**. Igual que balbucean sonidos antes de hablar, balbucean movimientos antes de coger. Parece que no sirve para nada, y es lo que hace posible todo lo demás.

*(Si eres de los que se fijan en todo, verás dos cosas raras. Las órdenes al azar de la práctica son las mismas que las del examen: 38,0, 57,8, 21,5… Es a propósito. El azar de un ordenador sale de una lista que empieza en un punto elegido, y aquí se elige siempre el mismo para que a ti te salgan los mismos números que a mí. Y en el examen la orden 38,0 dio la fila 180, mientras que aquí da la 181. Es un redondeo: en el examen la orden era 38,03, y en pantalla solo cabe un decimal. Tres centésimas de grado han bastado para saltar de una piedrecita a la de al lado.)*

### 10.3 · De los apuntes a la regla

Aquí el cuaderno dice: «de esos 20 apuntes la mano saca una regla: cuántos grados hay que girar por cada fila que quiere subir». Y sigue adelante. Ese es el salto más grande de todo P0.1, porque **esa frase es el curso entero**. Vamos a bajarla peldaño a peldaño.

**Primera idea: repetir lo apuntado.** Si le piden la fila 181, busca en sus notas, ve que con 38,0 salió la 181, y ordena 38,0. Perfecto. ¿Y si le piden la 130? No está en las notas. Nunca ha pasado por ahí. Se queda muda. Acordarse no basta: solo sirve para lo que ya ha ocurrido, y lo que ya ha ocurrido no se repite casi nunca.

**Segunda idea: fijarse en cómo cambia una cosa cuando cambia la otra.** Coge solo los dos primeros apuntes:

```text
   ordené 38,0  →  me vi en la 181
   ordené 57,8  →  me vi en la 121

   de uno a otro:   57,8 − 38,0 = 19,8 grados más
                    181 − 121   = 60 filas más arriba

   19,8 grados  repartidos entre  60 filas
        19,8 / 60 = 0,33 grados por cada fila
```

Ahí está. **Subir una fila cuesta un tercio de grado.** Eso ya no es un recuerdo: es una regla, y una regla sirve para sitios donde no has estado.

Es la misma cuenta que haces con el coche. Si con 20 litros has hecho 300 kilómetros, sabes lo que gasta. Y sabes cuánto necesitas para un viaje de 130 kilómetros **aunque nunca hayas hecho ese viaje**.

**Usarla.** Le piden la fila 130. Razona así:

```text
   conozco un sitio: con 38,0 grados me veo en la 181
   quiero la 130:    está 181 − 130 = 51 filas más arriba
   cada fila cuesta 0,33 grados:   51 × 0,33 = 16,8 grados
   así que ordeno:   38,0 + 16,8 = 54,8 grados
```

Se manda 54,8 y se ve en la fila 129. Ha fallado por una piedrecita, en un sitio al que no había ido jamás, y con dos apuntes.

### 10.4 · Entonces, ¿para qué veinte?

Porque hemos tenido suerte con la pareja. Prueba con los apuntes 2 y 4:

```text
   ordené 57,8  →  me vi en la 121
   ordené 57,7  →  me vi en la 121

   de uno a otro:   0,1 grados
                    0 filas
```

Una décima de grado y ninguna fila. De ahí no sale nada: son, a efectos prácticos, **el mismo intento dos veces**. Para saber cómo cambia algo hay que verlo cambiar.

Y aunque los dos sean distintos, cada apunte lleva un pequeño error dentro, porque la cámara solo cuenta piedrecitas enteras. Si te fías de dos, te tragas sus errores. Si pones de acuerdo a veinte, los errores se compensan: uno se pasa, otro se queda corto. Es la razón por la que un carpintero mide dos veces, y por la que tú no juzgas a un restaurante por un solo plato.

Con los veinte, la mano hace dos cosas:

**Se busca un sitio de referencia.** En lugar de partir del primer apunte, parte del centro de todos ellos. La media de sus veinte órdenes es 35,85 grados, y la media de las filas, 187,1. Es como decir: «mi casa está en 35,85 grados, y desde casa me veo en la 187,1».

**Busca el precio de la fila que mejor le va al conjunto.** Le sale **0,327 grados por fila**. Muy cerca del 0,33 que sacaste tú con dos apuntes, pero ahora respaldado por veinte.

Y ya puede contestar a cualquier fila, siempre con la misma cuenta:

```text
   orden  =  35,85  +  0,327 × (187,1 − la fila que me piden)
             └─┬──┘    └─┬─┘    └────────────┬──────────────┘
            desde      precio       cuántas filas tengo
             casa     por fila      que subir desde casa
```

Para la fila 130: tiene que subir 187,1 − 130 = 57,1 filas; a 0,327 cada una, 18,7 grados; más los 35,85 de casa, 54,5 grados. Se ve en la 130. Clavada.

Si le piden una fila más baja que su casa, como la 220, la resta sale negativa, 187,1 − 220 = −32,9, y eso significa «hay que bajar». La misma cuenta sirve para subir y para bajar.

### 10.5 · Cómo encuentra el número: probar y corregir

¿Y de dónde saca ese 0,327? Podría hacer una fórmula, pero lo hace de otra manera, y quiero que la conozcas porque **es la misma con la que aprenden las redes neuronales más grandes del mundo**.

Piensa en la ducha de un hotel. No sabes cuánto hay que girar el grifo. Lo pones en cualquier sitio y metes la mano. ¿Muy fría? Un poquito hacia el calor. ¿Todavía fría? Otro poquito. ¿Ahora quema? Un pelín atrás. En ningún momento sabes la posición correcta. Solo sabes, cada vez, **hacia qué lado te has equivocado y si por mucho o por poco**. Con eso basta para llegar.

La mano empieza creyendo que cada fila cuesta **cero** grados. Es decir, no sabe nada. Entonces repasa sus apuntes uno a uno. Con cada apunte se pregunta: «si mi número fuera bueno, ¿qué orden habría puesto aquí?». La compara con la que puso de verdad y corrige el número **un poquito**, en la dirección que reduce ese fallo.

Estos son sus primeros pasos, tal como ocurren:

| Momento | Lo que cree que cuesta una fila |
|---|---|
| Antes de empezar | 0 |
| Después de mirar el primer apunte | 0,0003 |
| Después del segundo | 0,029 |
| Tras repasar los 20 una vez | 0,137 |
| Tras repasarlos 2 veces | 0,217 |
| Tras repasarlos 5 veces | 0,305 |
| Tras repasarlos 10 veces | 0,325 |
| Tras repasarlos 200 veces | 0,327 |

Al principio corrige a zancadas, porque se equivoca mucho. Cuanto más cerca está, menos se equivoca y menos corrige, hasta que casi ni se mueve. Como tu mano en el grifo.

¿Por qué el primer apunte la mueve tan poco y el segundo cien veces más? Porque el primero, con la fila 181, está pegado a casa, en la 187,1: enseña poco sobre lo que cuesta un viaje largo. El segundo, en la 121, está lejos, y ahí un precio equivocado se nota mucho. **Los intentos más distintos son los que más enseñan.** Es verdad en esta mano y fuera de ella.

### 10.6 · El mismo examen

Se le hacen otra vez las cinco preguntas. Y ojo, que esto es lo que le da valor: **ninguna de las cinco filas le había salido mientras practicaba**. No puede estar recordando.

| Le pides la fila | Elige la orden | Se ve en la fila | Fallo |
|---|---|---|---|
| 130 | 54,5 | 130 | 0 |
| 150 | 48,0 | 149 | 1 |
| 170 | 41,4 | 169 | 1 |
| 190 | 34,9 | 190 | 0 |
| 220 | 25,1 | 220 | 0 |

De fallar 44,2 filas de media a fallar 0,4. Menos de media piedrecita.

Nadie le ha dicho cuántos grados hacen falta. Nadie le ha dicho ni siquiera que girar el motor hace subir el dedo. Se movió, se miró, apuntó, y de sus propios apuntes sacó una regla que sirve donde no había estado nunca. **Eso es aprender.** Cuando dentro de muchos temas veas una red con miles de números aprendiendo a coger un vaso, debajo habrá esto mismo.

Después, el cuaderno te deja pedirle tú una fila con `llevar_a(180)`. Escribe la que quieras entre 120 y 240. La raya amarilla es lo que le pides; la cruz blanca, dónde se ha puesto.

### 10.7 · Primera manera de estropearlo: practicar una sola vez

Las cosas se entienden del todo cuando las rompes. El cuaderno te propone `practicar(1)` y volver a examinarla. Le pidas lo que le pidas, contesta siempre lo mismo: **38,0 grados**. Fallo medio, 28,2 filas.

Ya sabes por qué. Su casa es su único apunte. No tiene ningún otro con el que compararlo, así que no ha visto cambiar nada, y el precio de la fila se le queda en el cero del principio. Haz su cuenta con ese cero: 38,0 más **cero** por lo que sea, 38,0.

El cuaderno te invita a probar con 2, 3 o 10 intentos y ver a partir de cuántos acierta. Con lo que has hecho a mano en el apartado 10.3 puedes jugarte algo a que lo sabes antes de pulsar.

### 10.8 · Segunda manera de estropearlo: salir de donde ha practicado

Esta es la más importante de las dos, y no se me ocurre una lección mejor para el primer día.

La dejas practicar otra vez sus 20 intentos, siempre entre 15 y 60 grados. Y le pides la **fila 75**, muy arriba, donde nunca se ha acercado. Ella hace su cuenta tan tranquila: subir 187,1 − 75 = 112,1 filas, a 0,327 cada una, más casa. Sale 72,5 grados. Los ordena. Y se ve en la **fila 86**. Ha fallado por 11, cuando antes fallaba, como mucho, por una.

Acuérdate de la tabla que te pedí que guardaras. Entre 20 y 50 grados, cada diez grados valen unas 30 filas. De 60 a 70 ya solo son 24, y de 70 a 80, 18. La mano ha aprendido el precio **de su barrio** y lo ha aplicado en otra ciudad, donde subir una fila sale más caro.

![Gráfica con los 20 intentos en azul, la regla recta en naranja y lo que pasa de verdad en gris. Dentro de la zona practicada coinciden; fuera, se separan](imagenes/P0.1_la_regla.png)

En esta figura está el cuaderno entero. La franja vertical es donde ha practicado. Los puntos azules son sus veinte intentos. La línea naranja es su regla, que es **recta**, porque un precio fijo por fila siempre da una recta. La línea gris es lo que ocurre de verdad, y es **curva**. Dentro de la franja, la recta y la curva van tan pegadas que no se distinguen. Fuera, se separan.

Y ahora lo que de verdad quiero que te lleves. Cuando la mano ordenó esos 72,5 grados, **no dudó**. No avisó. Eligió con la misma seguridad con la que había acertado las demás. La regla no trae una luz roja que se encienda al salir del barrio.

> **Quien aprende solo es de fiar en lo que se parece a lo que ha practicado. Y fuera de ahí, no se entera de que falla.**

Vale para esta mano, vale para un robot de un millón de euros y vale para las personas. Buena parte del oficio consiste en averiguar dónde acaba esa franja antes de que lo averigüe un cliente.

---

## Parte 11 · Qué ha aprendido, y qué no

Seamos justos con lo que hemos visto, ni más ni menos.

**Lo que ha cambiado.** Al principio la orden la decidías tú y el resultado lo mirabas tú. Ahora la orden la decide ella, y el resultado lo mira ella, comparando lo que quería con lo que ve. Entrenar un robot es ese traspaso.

```text
     ANTES                             AHORA

     tú decides la orden               ella decide la orden
     tú miras el resultado             ella mira el resultado
```

**Lo que no ha cambiado.**

- **La meta se la sigues dando tú.** «Ponte en la fila 180» sale de tu cabeza, no de la suya.
- **No es una red neuronal.** Son tres números: los dos de su casa y el precio de la fila. Para un solo dedo, un solo motor y una sola cámara quieta.
- **La forma de la regla también se la dimos.** Esto el cuaderno no lo subraya, y te lo digo yo. Ella encontró el precio de la fila, pero que hubiera que buscar «un precio por fila», una recta, lo decidimos nosotros. Las redes neuronales que verás a partir del tema 3.4 sirven justo para eso: para aprender también curvas, sin que nadie les diga qué forma tienen.

**Y dónde falla la comparación con el bebé.** El bebé tiene tacto, oído, hambre y alguien que le habla. Esta mano tiene 16 motores, 16 sensores de ángulo y una cámara, y no siente nada en el sentido en que lo sientes tú. La comparación nos sirve para ordenar qué se aprende primero. No dice que la mano piense.

### Dónde vive esto en un robot de verdad

En una fábrica, un brazo con una cámara encima tiene este mismo problema el día que lo instalan. La cámara dice «la pieza está en la columna 310, fila 115», y el brazo solo entiende de ángulos de motor. Antes de coger la primera pieza hay que fabricar el diccionario entre los dos. Se llama **calibrar**, y muchas veces se hace como aquí: mover el robot a sitios conocidos, mirar dónde aparece, apuntar y sacar la regla. Tendrás un tema entero, el 7.5, en el que a la mano le tuercen la cámara y se da cuenta ella sola.

Y el aviso del apartado 10.8 también vive allí. Si calibras el robot solo en el centro de la mesa y luego le pones la pieza en una esquina, puede fallar sin avisar. Se calibra donde se va a trabajar.

> **Buen sitio para parar.** Con lo leído hasta aquí ya puedes abrir el cuaderno. Las dos partes siguientes son para mirar el código por dentro, sin prisa.

---

## Parte 12 · El hito, línea a línea

Cada cuaderno de práctica acaba con un **hito**: una prueba con números que dice si se ha conseguido lo que se buscaba. El de hoy es humilde: *el dedo se mueve al ángulo que tú escribes, y la cámara encuentra su yema*.

Es la primera celda con más de una línea que te enseñan abierta. No tienes que saber escribirla. Quiero que, al verla, la leas como se lee una lista de instrucciones. Cuatro palabras hacen casi todo el trabajo:

| Palabra | Cómo leerla |
|---|---|
| `=` | «Guarda esto en…». `mi_angulo = 45` guarda un 45 en una caja con la etiqueta `mi_angulo` |
| `print` | «Escribe en pantalla» |
| `for … in …:` | «Para cada uno de estos, haz lo de debajo» |
| `if …:` | «Si pasa esto, haz lo de debajo» |

Y una norma de aspecto: las líneas **metidas hacia la derecha** pertenecen a la línea de arriba que acaba en dos puntos. Como en una lista de la compra, donde debajo de «Fruta:» pones, un poco más adentro, manzanas y peras.

La celda, contada:

```python
mi_angulo = 45
mover("indice", mi_angulo)
```

Guarda tu número en una caja y mueve el índice con lo que haya dentro. Escribir `mi_angulo` en lugar de `45` parece un rodeo, pero así el número está en un solo sitio: lo cambias arriba y cambia en todas partes.

```python
fallos = 0
for orden in [mi_angulo, 25, 50, 80]:
```

Prepara un contador a cero. Luego: «para cada uno de estos cuatro ángulos, el tuyo, 25, 50 y 80, haz lo que sigue». ¿Por qué otros tres? Porque acertar una vez puede ser casualidad.

```python
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=1000)
```

Devuelve la mano a la postura inicial, para que cada prueba empiece igual. Da la orden. Deja pasar 1000 pasos de simulador. Cada paso son 2 milésimas de segundo, así que 1000 pasos son 2 segundos, tiempo de sobra para que se acabe el rebote. Por qué el tiempo va a pasitos es el tema del cuaderno C0.1.

```python
    diferencia = abs(angulo_real("indice") - orden)
    punto = buscar_yema(foto(), "indice")
```

Resta lo medido y lo pedido. `abs` quita el signo menos: da igual pasarse que quedarse corto, importa cuánto. Después hace una foto y busca en ella la yema roja. Léelo de dentro hacia fuera: primero `foto()`, y con esa foto en la mano, `buscar_yema`.

```python
    if diferencia >= 2 or orden < 0 or orden > 90:
        fallos = fallos + 1
    if punto is None:
        fallos = fallos + 1
```

Si se ha alejado 2 grados **o más**, o la orden no valía, apunta un fallo. `>=` se lee «mayor o igual que», y `or` es «o». Si la cámara no ha encontrado la yema, otro fallo: `None` es la palabra de Python para «nada». Y `fallos = fallos + 1` se lee de derecha a izquierda: «coge lo que hay en la caja, súmale uno y guárdalo otra vez en la caja».

¿Por qué se permiten 2 grados? Porque ya sabes que el hueco del peso llega a 1,5. Exigir cero sería suspender a la mano por pesar.

```python
if fallos == 0:
    print("HITO 0.1 SUPERADO")
else:
    print("Hito sin superar: comprueba que mi_angulo está entre 0 y 90")
```

Con **dos** iguales se pregunta: «¿hay cero fallos?». Con **uno** se guarda. Es una diferencia pequeña que confunde a todo el mundo la primera semana. `else` es «y si no».

Junto a cada prueba saldrá algo como `[321, 143]`. Son la columna y la fila donde la cámara ve la yema, en ese orden. Verás que cada ángulo da un sitio distinto de la foto. El diccionario otra vez.

---

## Parte 13 · Las tuberías: la celda del taller

El cuaderno dice que esto se puede saltar, y es verdad: en Py0.5b abrirás esta celda despacio y programarás tú la mano que aprende. Te la cuento aquí para que no te quede ninguna puerta cerrada. No intentes memorizarla. Quédate con **qué hace cada bloque y por qué hace falta**. Las líneas que empiezan por `#` son notas para personas, y el ordenador no las lee.

### Bloque A · Traer las herramientas

Un taller vacío no sirve. Las líneas que empiezan por `!` no son para Python, sino para el ordenador en general, como si se las dictaras a su ventana de órdenes.

- `import sys` abre la herramienta que sabe **qué cocinero** está trabajando. Hace falta para instalar las cosas en su cocina y no en la del vecino.
- `!{sys.executable} -m pip install …` instala el simulador (`mujoco`) y el programa que enseña los vídeos (`mediapy`). `pip` es el repartidor de herramientas de Python. El `-q` le pide que lo haga en silencio. Y pide versiones exactas, `mujoco==4.2.0` y `mediapy==1.2.7`, por lo mismo que apuntas la referencia del recambio y no solo «una bombilla»: para que dentro de un año salga lo mismo que hoy.
- `!test -d menagerie || git clone …` pregunta «¿está ya la carpeta de los robots?», y solo si no está, la descarga. Las dos rayas verticales significan «y si no». Se llama `menagerie`, «casa de fieras», porque es una colección pública de robots.
- `!cd menagerie && git sparse-checkout …` entra en la carpeta y pide solo la mano LEAP, no todo el zoo. El código largo del final identifica una versión concreta, otra vez para que nada cambie por sorpresa. Ese `2>/dev/null` tira a la papelera los avisos de la descarga, que son muchos y no dicen nada útil.

### Bloque B · Sacarlas de la caja

Instalar es comprar la herramienta. `import` es sacarla de la caja y ponerla en la mesa.

- `os` habla con el ordenador. Con ella se le dice a MuJoCo, en `os.environ["MUJOCO_GL"] = "egl"`, que dibuje **sin necesitar una pantalla**: las fotos se hacen por dentro.
- `time` es el reloj, `mujoco` el simulador y `mediapy` el de los vídeos.
- `numpy as np` es una calculadora de tablas enteras de números. El `as np` es un apodo, por no escribir el nombre largo. Una foto es una de esas tablas, y por eso va a salir tanto.
- `matplotlib.pyplot as plt` dibuja gráficas y fotos con letreros.

### Bloque C · Construir la mano y pegar las pegatinas

Aquí nacen dos cosas que verás en todos los cuadernos, y la diferencia entre ellas es de las que ordenan la cabeza:

- `modelo` es **lo que no cambia**: las piezas, los pesos, las bisagras, los motores. El plano de la mano.
- `datos` es **lo que cambia a cada instante**: los ángulos de ahora, las velocidades de ahora, las órdenes de ahora. La situación.

Un tablero de ajedrez y la partida. Las casillas y las reglas son el `modelo`. Dónde está cada pieza en este momento son los `datos`.

Luego viene la pintura. `modelo.mat("black").rgba = …` aclara la mano, que es negra y se vería mal. Sus cuatro números son cantidad de rojo, de verde, de azul y opacidad. Aquí van de 0 a 1 en lugar de 0 a 255; es la misma idea con otra regla de medir.

`COLORES` guarda el color de la pegatina de cada dedo, y `YEMAS`, el nombre técnico de la pieza de cada yema: la del índice se llama `if_tip`, de *index finger tip*, «punta del dedo índice». El `for` recorre los cuatro dedos y a cada uno le quita el color que traía (`matid = -1`) y le pone el suyo.

### Bloque D · Colocar el ojo

`fotografo` es quien hace las fotos, de 480 por 360. Las dos líneas de `flags` apagan sombras y reflejos, para ir más deprisa. `camara` es el sitio desde donde se mira, y se coloca con cuatro datos, como si se los dieras por teléfono a alguien que sujeta una cámara:

- `lookat`: a qué punto mira.
- `distance`: a qué distancia está de él, 0,42 metros.
- `azimuth`: cuánto camina alrededor de la mano. Con 160 grados la ve de frente.
- `elevation`: cuánto inclina la cabeza. −35 es «35 grados hacia abajo».

### Bloque E · Las órdenes básicas

`MOTORES` traduce «indice» al nombre técnico de su motor, `if_mcp`. Es un **diccionario**, y así se llaman de verdad en Python: buscas por una palabra y te da otra cosa. `TOPES` guarda el ángulo máximo de cada dedo.

`PASOS_POR_FOTO = 20` dice que se hace una foto cada 20 pasos de física. Con 2 milésimas por paso son 40 milésimas entre foto y foto: 25 fotos por segundo, suficientes para que el ojo vea un movimiento seguido.

La palabra `def` sirve para **enseñarle una orden nueva** al ordenador. Le das un nombre, dices qué pasos lleva dentro, y desde entonces la usas como si hubiera existido siempre:

- `con_coma` escribe los decimales con coma, a la española, y se ocupa de que un cero no salga como `-0,0`.
- `foto` mira la mano tal como está y devuelve la imagen.
- `angulo_real` lee el sensor. MuJoCo mide los ángulos en otra unidad, los **radianes**, que es como medir en millas en vez de en kilómetros: el mismo giro con otro número. Esta orden lo pasa a grados. Los radianes llegan en el tema 1.4.
- `ordenar` hace el camino contrario: coge tus grados, los pasa a radianes y los deja escritos como orden del motor.
- `dejar_pasar` avanza el tiempo y va haciendo fotos. Dentro está la línea más importante de todas: `mujoco.mj_step(…)`. **Es la que hace vivir a la mano.** Todo lo demás prepara o mira; esa es la que hace pasar el tiempo.

### Bloque F · Lo que ve el ojo

Es la Parte 8 de esta carta, escrita en código.

- `es_del_color` separa la foto en tres tablas, la del rojo, la del verde y la del azul, y pregunta a todos los píxeles a la vez si cumplen la regla. La del rojo es esta, y ya la sabes leer: `(rojo > 100) & (verde * 3 < rojo) & (azul * 3 < rojo)`. El signo `&` es «y además». Es nuestro tercer intento, el bueno.
- `buscar_yema` se queda con los píxeles que han pasado y calcula la media de sus columnas y la de sus filas. Si hay menos de 5 devuelve `None`: la yema no se ve, y es más honrado decir «nada» que inventarse un sitio.
- `marcar` copia la foto y pinta una cruz blanca en el centro de cada yema. Copia, y no pinta encima, para no estropear la original.
- `lupa` recorta 16 × 16 píxeles, agranda cada uno 20 veces y dibuja la rejilla.

### Bloque G · Las órdenes que usas tú

| Orden | Qué hace por dentro |
|---|---|
| `saludar()` | Sube cada dedo a 70 grados, los baja en orden contrario y enseña el vídeo |
| `presentar_mano()` | Hace una foto y le pone letreros. Usa el buscador de yemas para saber dónde va cada flecha |
| `mover(dedo, angulo)` | Acepta mayúsculas, espacios y tildes. Comprueba que el dedo existe y el ángulo vale, graba casi medio segundo quieta y 2 segundos desde la orden, y escribe las tres líneas: orden, sensor y cámara |
| `mirar_de_cerca()` | La foto entera, y la lupa sobre el borde de abajo de la yema roja |
| `donde_ve_cada_yema()` | La foto con las cuatro cruces, y la columna y la fila de cada una |
| `tres_formas(angulos)` | La tabla de los tres idiomas, con una foto pequeña de cada postura |
| `seguir_con_la_camara()` | Manda el índice a 60 y, cada 4 pasos, apunta el tiempo, el sensor y la fila. Después dibuja las dos gráficas |

### Bloque H · La mano aprende

Es la Parte 10 de esta carta.

- `experiencia` es su libreta: una lista vacía al empezar, donde irá guardando parejas de orden y fila.
- `probar(orden)` es un intento: da la orden, espera 2 segundos, se mira y devuelve la fila.
- `practicar(intentos)` vacía la libreta, hace los intentos con órdenes al azar entre 15 y 60 grados y los apunta.
- `sacar_la_regla()` es la ducha del hotel. Calcula la casa, que son las dos medias, y arranca con `k = 0`. **`k` es el precio de la fila.** Da 200 vueltas a la libreta y en cada apunte lo corrige un poquito. La línea que lo corrige es esta:

  ```python
  k = k - 0.00002 * error * subida
  ```

  Se lee: «el número nuevo es el de antes, menos un poquito de lo que me he equivocado». Ese `0.00002` es el tamaño del poquito, y es pequeño para no pasarse de frenada. Volverás a ver esta misma línea, vestida de etiqueta, en el tema 3.3.
- `elegir_orden(meta, azar)` decide. Si la libreta está vacía, elige al azar. Si no, usa la regla, y nunca ordena menos de 0 ni más de 90.
- `examinar()` pide las cinco filas y mide los fallos. `llevar_a(meta)` pide una sola y la dibuja en amarillo.

---

## Parte 14 · Si algo se atasca

Va a pasar, y no significa que lo hagas mal. Los mensajes de error asustan porque son largos y vienen en inglés, pero casi todos dicen algo sencillo. Mira siempre **la última línea**.

| Qué ves | Qué te está diciendo | Qué haces |
|---|---|---|
| `NameError: name 'mover' is not defined` | «No conozco esa orden». El cocinero no ha preparado el taller | Ejecuta la celda 1 |
| `NameError: name 'indice' is not defined` | «Has escrito una palabra sin comillas y creía que era algo guardado» | `mover("indice", 60)` |
| `TypeError: mover() takes 2 positional arguments but 3 were given` | «Me has dado tres datos y quería dos». Has escrito el decimal con coma | `45.5` en lugar de `45,5` |
| `ModuleNotFoundError`, o un error largo en la celda 1 | «No encuentro esa herramienta». Casi siempre has elegido el cocinero de otro proyecto | Elige «Curso robótica (mano LEAP)» |
| Vuelves otro día y nada funciona | El cocinero lo olvidó todo al cerrar | Ejecuta otra vez la celda 1 |
| `Error opening file 'menagerie/…` | La descarga de la mano se cortó a la mitad | Ejecuta otra vez la celda 1 |
| `SyntaxError` | «Esta frase está mal escrita»: falta una comilla, una coma o un paréntesis | Compárala con `mover("indice", 60)` |
| «La cámara no ve la yema» | Algo la tapa, o ha salido de la foto. Con un solo dedo y de 0 a 90 no debería pasar | Vuelve a un ángulo dentro del tope |
| Más de dos minutos con el asterisco | Se ha quedado colgado | Menú *Kernel* en Jupyter, o *Entorno de ejecución* en Colab; reinicia y empieza por la celda 1 |

---

## Parte 15 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Cuaderno | Una página que mezcla texto y celdas que hacen cosas |
| Celda | Una caja con instrucciones; se ejecuta con ▶ |
| Kernel | El cocinero: ejecuta las celdas y recuerda lo que han hecho |
| Simulador | Un programa que calcula cómo se mueven las cosas. El nuestro, MuJoCo |
| Motor | Lo que hace girar una articulación. Esta mano tiene 16 |
| Orden | El ángulo que le pides a un motor. Un deseo |
| Sensor | Lo que mide el ángulo de verdad. Un hecho |
| Cámara | El ojo de la mano. Da colores en sitios, no ángulos |
| Píxel | Una piedrecita del mosaico: un solo color, tres números |
| Columna y fila | La dirección del píxel, contando desde la izquierda y desde arriba |
| Yema | La punta del dedo, con su pegatina |
| Balbuceo motor | Moverse al azar y mirarse, para descubrir qué hace cada orden |
| Aprender | Sacar de la experiencia una regla que sirve para casos nuevos |

---

## Ahora, abre el cuaderno

Cuando lo hagas, esto es lo que encontrarás y dónde lo hemos hablado:

| Apartado del cuaderno | En esta carta |
|---|---|
| Cómo funciona esta página | Parte 2 |
| 1. Preparar el taller | Parte 3, y por dentro, Parte 13 |
| 2. Ver el resultado | Parte 4 |
| 3. Conoce la mano | Parte 5 |
| 4. Tu primera orden | Parte 6 |
| 5. La orden y el sensor no coinciden del todo | Parte 7 |
| 6. Lo que ve la mano | Partes 8 y 9 |
| 7. La mano aprende por primera vez | Partes 10 y 11 |
| 8. Hito 0.1 | Parte 12 |
| 9. Antes de cerrar | Las respuestas están repartidas por las Partes 7, 9 y 10 |
| 10. Por dentro: la celda del taller | Parte 13 |
| 11 y 12. Si algo no sale, y palabras nuevas | Partes 14 y 15 |

Si tuvieras que quedarte con una sola imagen de toda la carta, que sea esta: una mano que no sabe que es una mano, moviendo un dedo sin ton ni son delante de un espejo, y apuntando en una libreta lo que ve. A los veinte garabatos, le pides algo que no ha hecho nunca. Y lo hace.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Si en algún sitio te has perdido, apunta la parte y la frase exacta. Una carta que no se entiende es culpa de quien la escribe, y se reescribe. La siguiente es la del cuaderno Py0.1, y trata de cajas con nombre.
