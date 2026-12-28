# Carta del cuaderno P0.2

## Dieciséis números y un gesto

*Para leer antes de abrir `P0.2_posturas_con_nombre.ipynb`. Necesitas las tres cartas del tema 0.1.*

---

Querido nieto:

Hasta ahora la mano ha movido un dedo, un motor, un número. Hoy va a cerrar el puño, a señalar y a hacer el signo de la victoria. Y al final hará algo que a mí, la primera vez que lo vi, me hizo levantarme de la silla: se mirará en una foto y dirá ella sola qué gesto está haciendo.

Para llegar ahí hacen falta dos herramientas. Una ya la tienes, las cajas con nombre. La otra es nueva, y es sencillísima: una fila de cajas.

Calcula una hora de lectura, en dos ratos. El corte bueno está después de la Parte 6.

> **Lo que necesitas de antes**
>
> **De Py0.1:** `=` significa «guarda lo de la derecha en la caja de la izquierda». Una caja solo cambia cuando hay un `=` y ella está a la izquierda.
>
> **De P0.1:** la cámara no ve grados, ve colores en sitios. El motor tira como una goma y el dedo pesa como una escoba.
>
> **De P0.1:** lo aprendido solo es de fiar cerca de lo que se ha practicado.

---

## Parte 1 · El muro

Haz el signo de la victoria. *(Hazlo.)* Ahora explícame **por teléfono** cómo se hace, a mí, que no lo he visto nunca.

«Levanta dos dedos». ¿Cuáles? «El índice y el corazón». ¿Juntos? «No, separados». ¿Cuánto? ¿Y los otros? ¿Y el pulgar, dónde lo pongo?

Lo sabes hacer perfectamente y no sabes decirlo. Porque un gesto no es una cosa: son muchas cosas a la vez, y tú las haces todas sin contarlas.

Una mano robótica necesita que se las cuenten. Todas. Tiene 16 motores, y para cada uno hay que decidir un ángulo. Aquí hay dos muros, uno detrás de otro:

> **¿Cómo se guarda un gesto, para poder pedirlo otro día por su nombre?**
>
> Y el de vuelta, que es más hondo: **¿cómo sabe la mano qué gesto está haciendo, si solo puede mirarse?**

El primero se tumba en media hora. El segundo es, en pequeño, la visión por ordenador entera.

---

## Parte 2 · Las cajas, ahora con una mano al otro lado

El cuaderno empieza repasando lo que aprendiste en Py0.1, pero esta vez lo que hay en la caja mueve un dedo. Pasa rápido por lo que ya sabes y párate en tres sitios.

### 2.1 · Donde cabía un número, cabe una caja

```python
angulo = 60
print(angulo)
mover("indice", angulo)
```

La primera línea no enseña nada, y es lo correcto: has guardado, no has pedido ver. La segunda enseña el 60. Y la tercera es la importante. Python lee `angulo`, sin comillas, va a la estantería, encuentra un 60 y **cambia el nombre por lo que hay dentro**. Lo que llega a la mano es `mover("indice", 60)`. Ella no se entera de que había una caja.

### 2.2 · La celda que da un resultado distinto cada vez

```python
angulo = angulo - 20
print(angulo)
mover("indice", angulo)
```

Es *lo nuevo = lo de antes + un cambio*, con un cambio hacia abajo. La primera vez: 60 − 20 = 40, y el dedo va a 40 (se queda en 38,7; ya sabes, la goma y la escoba).

El cuaderno te pide que la ejecutes otra vez. Y otra. El dedo va a 20, luego a 0. A la cuarta, la cuenta da −20 y `mover` contesta que ese ángulo no lo acepta.

Es la pizarra del cocinero, pero ahora **la ves**. La página dice siempre lo mismo y el dedo está cada vez en un sitio. Si te lías, ejecuta la celda de `angulo = 60` y todo vuelve a empezar.

### 2.3 · Tres clases de datos

| Dato | Cómo se escribe | Ejemplo |
|---|---|---|
| Número entero | Tal cual | `60`, `-15` |
| Número con decimales | Con **punto** | `45.5` |
| Texto | Entre comillas | `"corazon"` |

En las explicaciones y en los resultados verás coma, «45,5», porque estamos en España. Dentro del código, siempre punto.

### 2.4 · Dos errores, provocados con cariño

**Uno.** `mover("indice", 45,5)`. La última línea del error dice:

```text
TypeError: mover() takes 2 positional arguments but 3 were given
```

«`mover` quiere 2 datos y le has dado 3». ¿Tres? Cuéntalos como los cuenta el ayudante, que corta por cada coma: `"indice"`, `45`, `5`. Tiene toda la razón. No sabe que en tu país la coma hace otro trabajo.

**Dos.** `print(angulo_del_menique)`.

```text
NameError: name 'angulo_del_menique' is not defined
```

«No hay ninguna caja con esa etiqueta». Cuando lo veas, casi siempre será una de tres: has escrito mal el nombre, no has ejecutado la celda que creaba la caja, o la caja no ha existido nunca. *(Esta mano, por cierto, no tiene meñique.)*

*(El «Tu turno 1» es una caja `giro` con 35, a la que hay que sumarle 20 **usando la propia caja**. Podrías escribir 55 a mano y saldría bien hoy. Pero el día que el 35 cambie, tu 55 seguirá ahí, mintiendo. Que lo calcule ella.)*

---

## Parte 3 · Una estantería con huecos numerados

### 3.1 · Por qué una caja no basta

Una postura son 16 números. Podrías crear 16 cajas: `indice_nudillo`, `indice_lado`… y para la segunda postura, otras 16. Con diez posturas tendrías 160 etiquetas y ganas de llorar.

Mira cómo lo resuelve una ferretería. No hay un armario por tornillo. Hay **un mueble con cajoncitos**, el mueble tiene un nombre, y los cajones, un número. «Tráeme lo que hay en el mueble de tornillos, cajón 3».

Eso es una **lista**:

```python
dedos = ["indice", "corazon", "anular", "pulgar"]
```

```text
            dedos
   ┌──────────┬──────────┬──────────┬──────────┐
   │ "indice" │"corazon" │ "anular" │ "pulgar" │
   └──────────┴──────────┴──────────┴──────────┘
     hueco 0    hueco 1    hueco 2    hueco 3
```

Se escribe entre **corchetes** `[ ]`, con los datos separados por comas. Y para saber cuántos hay, `len(dedos)`, que da 4. Es el mismo `len` que contaba letras.

Para sacar un dato: el nombre del mueble y, entre corchetes, el número del cajón. `dedos[1]` se lee «dedos, hueco uno», y es `"corazon"`.

### 3.2 · Por qué se empieza por el cero

Lo has visto en el dibujo y seguramente te ha molestado: el primer hueco es el 0. A todo el mundo le molesta.

Cámbiale la pregunta y deja de molestar. El número no dice «qué puesto ocupa», como en una carrera. Dice **«cuántos tengo que saltarme para llegar»**. Para llegar al primero no te saltas ninguno: 0. Para llegar al tercero te saltas dos: 2.

Ya vives con ello. En un edificio, la planta baja es la 0, y la primera está subiendo un piso. Y en la foto de P0.1, la primera columna era la 0.

De ahí sale una consecuencia que hay que tener muy presente: **en una lista de 4 cosas, la última está en el hueco 3**. La última posición es siempre la longitud menos uno. Si pides `dedos[4]`:

```text
IndexError: list index out of range
```

«Ese hueco no existe, te has salido del mueble». Es el error más frecuente con listas, y casi siempre es que alguien ha contado empezando por 1.

Hay un atajo simpático: los números **negativos** cuentan desde el final. `dedos[-1]` es el último, `dedos[-2]` el penúltimo. Muy útil cuando no sabes cuántos hay y quieres el último.

Un dato sacado de una lista vale como cualquier otro: `mover(dedos[1], 50)` mueve el corazón a 50.

*(«Tu turno 2» te da las filas que vio la cámara con el dedo a 0, 30, 60 y 90 grados, y te pide la de 60. Cuenta **cuántas te saltas**, no qué puesto ocupa.)*

---

## Parte 4 · Conocer los dieciséis

Ahora ya puedes leer la lista más importante del curso, la de los motores. MuJoCo los cuenta siempre en el mismo orden: cuatro del índice, cuatro del corazón, cuatro del anular, cuatro del pulgar.

![Los 16 motores de la mano, numerados del 0 al 15 sobre la foto](imagenes/P0.2_los_motores.png)

Los puntos marcan por dónde se dobla cada pieza. Mira el índice, de la palma hacia la yema: 0, el nudillo; 1 y 2, que están casi en el mismo sitio; y 3, cerca de la punta. En los tres dedos largos el dibujo se repite:

| Hueco dentro del dedo | Motor | Qué mueve | Con números positivos |
|---|---|---|---|
| 0 | nudillo | El dedo entero, desde la palma | Sube hacia el techo |
| 1 | lado | El dedo entero, hacia un costado | Se aparta del pulgar |
| 2 | medio | El hueso de en medio | Se dobla |
| 3 | punta | El hueso de la yema | Se dobla |

A 0 grados, los cuatro dejan el dedo **recto y estirado**.

Dobla tu propio índice despacio y encuéntralos. *(Hazlo.)* El nudillo, la articulación de en medio, la de la uña. Y además puedes moverlo de lado, separándolo del corazón: ese es el «lado». Los cuatro motores de la mano son los cuatro movimientos de tu dedo.

El pulgar es otro mundo, como el tuyo: su **base** (12) lo levanta sobre la palma, el **giro** (13) lo lleva de un lado a otro, y el **nudillo** (14) y la **punta** (15) lo doblan.

¿Recuerdas los huevos en cajas de cuatro, de Py0.1? El motor 9: `9 // 4` es 2, el anular; `9 % 4` es 1, «lado». Búscalo en la foto.

### Hasta dónde llega cada uno

| Motor | Admite, en grados |
|---|---|
| Nudillo de los dedos largos | de −18,0 a 127,8 |
| Lado | de −60,0 a 60,0 |
| Medio | de −29,0 a 108,0 |
| Punta | de −21,0 a 117,0 |
| Pulgar: base y giro | de −20,0 a 120,0 |
| Pulgar: nudillo | de −26,9 a 140,0 |
| Pulgar: punta | de −76,8 a 107,7 |

Algunos aceptan números negativos: ir un poco hacia el otro lado del cero. El tuyo también. Empuja la yema del índice hacia atrás con la otra mano y verás unos cuantos grados en negativo.

---

## Parte 5 · Un gesto es una lista de 16 números

### 5.1 · La primera

La mano abierta, con todo a cero:

```python
abierta = [0, 0, 0, 0,     # índice:  nudillo, lado, medio, punta
           0, 0, 0, 0,     # corazón
           0, 0, 0, 0,     # anular
           0, 0, 0, 0]     # pulgar:  base, giro, nudillo, punta
```

Es una sola lista, aunque ocupe cuatro líneas. Mientras el corchete siga abierto, Python sigue leyendo. Partirla así, **una línea por dedo**, no es para él. Es para ti: de un vistazo ves si falta uno.

Y el puño:

```python
puno = [90, 0, 80, 50,     # índice
        90, 0, 80, 50,     # corazón
        90, 0, 80, 50,     # anular
        10, 80, 40, 40]    # pulgar
```

Léela en voz alta como quien lee una partitura. «Índice: nudillo a 90, sin ladearse, medio a 80, punta a 50. Corazón, igual…» Ciérrate la mano mientras lo lees y nota cómo cada número es una articulación tuya.

Fíjate en lo que acaba de pasar. Lo que no sabías explicarme por teléfono **cabe en 16 números**. Podrías dictármelos, y yo haría tu mismo puño en la otra punta del mundo. Un gesto se ha convertido en algo que se puede guardar, copiar, mandar y modificar.

### 5.2 · `poner` y `comparar`

`poner(puno)` revisa la lista (que tenga 16 números, que cada uno quepa en su motor), la manda, y te enseña el vídeo. Si le das 15, no hace nada raro: «La postura tiene 15 números y hacen falta 16. La mano no se ha movido».

`comparar(puno)` no hace vídeo. Te da la tabla entera, motor a motor: qué pediste, qué marca el sensor y la **diferencia**, que es sensor menos orden. Estas son unas filas del puño:

| Motor | Orden | Sensor | Diferencia |
|---|---|---|---|
| índice nudillo | 90,0 | 90,2 | 0,2 |
| índice medio | 80,0 | 80,4 | 0,4 |
| índice punta | 50,0 | 50,1 | 0,1 |
| pulgar base | 10,0 | 9,1 | −0,9 |

### 5.3 · Un escalón: ¿por qué ahora se pasa?

En P0.1, el dedo siempre se quedaba **corto**. Le pedías 60 y marcaba 59,1, porque el peso tiraba de él. Y aquí el nudillo marca **90,2**: se ha pasado. El cuaderno no se detiene en esto, y tú podrías pensar que la explicación de la goma y la escoba se ha roto.

Es al contrario: la confirma. Mírate el puño. Con el nudillo a 90 y el resto del dedo doblado, los huesos de la punta **cuelgan hacia la palma**. El peso ya no quiere abrir la mano, quiere cerrarla más. La escoba ha pasado de la vertical y ahora se cae hacia el otro lado.

¿Cómo estar seguros? Quitando el peso. En un simulador se puede: apagas la gravedad. Lo he hecho, y entonces el puño marca 90,0 clavados, en los tres dedos. Sin peso no hay hueco, ni hacia un lado ni hacia el otro.

> **Una explicación buena no solo explica lo que ya sabías. También acierta con lo raro.**

---

## Parte 6 · Cambiar un gesto, y la trampa de las dos etiquetas

### 6.1 · Un hueco se cambia como una caja

Para señalar con el índice no hace falta escribir otros 16 números. Es un puño con el índice estirado. Se coge el puño y se cambian tres huecos:

```python
senalar = puno.copy()
senalar[0] = 0       # nudillo del índice
senalar[2] = 0       # medio
senalar[3] = 0       # punta
```

Los tres que doblan el dedo. El hueco 1, «lado», ya estaba a 0.

Y ahora, ese `.copy()`. ¿Qué pinta ahí? ¿No bastaba con `senalar = puno`? Aquí está la trampa que más horas ha hecho perder a programadores con barba, y quiero que caigas en ella hoy, conmigo, para no caer nunca más.

### 6.2 · La trampa

Con cajas de números, copiar es fácil:

```python
a = 5
b = a       # en «b», guarda 5
b = 9       # en «b», guarda 9.  «a» sigue teniendo 5
```

Con listas parece igual:

```python
original = [1, 2, 3]
otra = original
otra[0] = 99
print(original)
```

Y sale `[99, 2, 3]`. **¡Ha cambiado `original`!** Y nadie la ha tocado.

Piensa en el mueble de la ferretería. Un número es pequeño: cabe en una caja, y al escribir `b = a` metes otro 5 en otra caja. Pero un mueble no cabe en una caja. Lo que hay en la caja `original` no es el mueble: es **un papelito que dice dónde está**. Y al escribir `otra = original`, lo que copias es el papelito.

```text
   original ──┐
              ├──►  [99, 2, 3]     un solo mueble, dos papelitos
   otra ──────┘
```

Tienes dos papelitos que llevan al mismo sitio. Si alguien, siguiendo uno, cambia lo que hay en el cajón 0, quien venga después siguiendo el otro se lo encontrará cambiado. Claro. Es el mismo mueble.

Es como apuntar la dirección de tu casa en dos libretas. Tener dos libretas no es tener dos casas. Si pintas la puerta de rojo, está roja la mires desde la libreta que la mires.

`.copy()` hace lo que creías que hacía el `=`: **construye otro mueble igual**, con los mismos datos, y te da su papelito. Desde ese momento, cada uno por su lado.

> **Para crear una postura a partir de otra, usa siempre `.copy()`.**

El punto ya lo conoces de los textos: «tú, lista, haz una copia de ti». Cada tipo de dato trae sus propias habilidades. Y si algún día una postura «cambia sola», no hay fantasmas en la Raspberry. Hay dos papelitos.

*(En «Tu turno 3» harás una mano que señala con dos dedos, partiendo de `senalar`. Son tres huecos del corazón. Búscalos en la foto de los motores, y recuerda que hay uno de los cuatro que no hace falta tocar.)*

> **Buen sitio para parar.** Ya sabes guardar, pedir y modificar gestos. Lo que viene es la mano mirándose.

---

## Parte 7 · El signo menos

Con el motor «lado» se entiende el signo menos sin una sola fórmula. Con 0, el dedo va recto. Con números positivos se aparta del pulgar. Con negativos se acerca a él.

```text
      hacia el pulgar  ◄───────  0  ───────►  hacia el otro lado
             −25             recto                 +25
```

**El signo dice hacia dónde; el número, cuánto.** Un −25 no es «menos» que un +25 en ningún sentido de los que importan aquí. Es el mismo giro hacia el otro lado.

Con eso se hace un abanico, con el índice a −25 y el anular a +25. Y se hace el signo de la victoria:

```python
victoria = [0, -15, 0, 0,    # índice estirado, hacia el pulgar
            0, 15, 0, 0,     # corazón estirado, hacia el otro lado
            90, 0, 80, 50,   # anular recogido
            10, 80, 40, 40]  # pulgar recogido
```

Aquí tienes, por fin, la respuesta a la llamada de teléfono. «¿Separados cuánto?». Quince grados cada uno.

### Leer bien una diferencia negativa

El cuaderno pide −15 al nudillo del índice, es decir, doblarlo un poco **hacia atrás**, hacia el suelo. El sensor marca −16,3. La diferencia es −16,3 − (−15) = −1,3.

¿Se ha quedado corto o se ha pasado? Dibújalo:

```text
      −16,3   −15         0
   ─────●──────┼──────────┼────────►
        │      │          estirado
        │      lo que pediste
        donde está: MÁS allá, hacia el suelo
```

Se ha **pasado**. Esta vez el peso empuja en la misma dirección que el motor, lo ayuda, y el dedo se va un poco más lejos.

Quédate con el cuidado que hay que tener: una diferencia negativa **no significa «corto»**. Significa «el sensor está a la izquierda de la orden en la recta de los números». Que eso sea corto o largo depende de hacia dónde ibas. En la carta de C0.2 le daremos a la recta de los números el rato que merece.

---

## Parte 8 · Una lista de gestos

Una lista puede guardar cualquier cosa. También listas. `ver_posturas` recibe dos: una con los gestos y otra con sus nombres, **en el mismo orden**, y hace una foto de cada uno:

![Seis posturas: abierta, puño, señalar, abanico, hacia atrás y victoria, con una cruz blanca en cada yema que encuentra la cámara](imagenes/P0.2_posturas.png)

Es un mueble cuyos cajones contienen muebles. Suena a trabalenguas y es de lo más corriente: una carpeta con carpetas dentro.

Cae en la cuenta de algo. Esas fotos no están guardadas en ningún sitio. Están guardados **los 16 números**. Cuando quieras ver el puño, mandas los números a la mano y la mano *vuelve a hacer* el puño. La partitura no es la música, pero con ella se puede volver a tocar siempre.

Y ahora mira las cruces. En la mano abierta hay cuatro. ¿Cuántas hay en el puño?

---

## Parte 9 · Lo que ve la mano

### 9.1 · Una foto por dentro

En P0.1 dijimos que una foto es un mosaico, y en C0.1, que son 518 400 números. Con las listas puedes ver cómo están ordenados. El cuaderno guarda una foto en una caja y le pregunta su forma:

```python
foto_abierta = foto_de(abierta)
print(foto_abierta.shape)        # (360, 480, 3)
```

Se lee de fuera hacia dentro: **360** filas; en cada fila, **480** piedrecitas; en cada piedrecita, **3** números. Un mueble de 360 cajones; en cada cajón, otro mueble de 480; y en cada uno, uno pequeñito de 3.

```text
   foto_abierta
   ├── fila 0:    [píxel 0] [píxel 1] [píxel 2] … [píxel 479]
   ├── fila 1:    [píxel 0] [píxel 1] …
   │   …
   └── fila 359:  …
                      │
                      └── cada píxel: [rojo, verde, azul]
```

*(Para ser exactos, no es una lista de Python sino su prima atlética, una **tabla de NumPy**, hecha para guardar muchísimos números y calcular con ellos a toda velocidad. Se usa casi igual. La conocerás bien en el tema 0.5.)*

Una postura es una lista de 16 números. Una foto es una lista de 518 400. **Las dos cosas son listas de números.** Guárdate esa frase: es lo que hará posible que una red convierta la una en la otra.

### 9.2 · La trampa de los dos órdenes

En P0.1 la cámara encontró la yema roja en la columna 336, fila 284. Para mirar esa piedrecita se escribe:

```python
print(foto_abierta[284, 336])     # [255  19  19]
```

¿Ves lo que ha pasado? La cámara dijo **columna, fila**. La tabla pide **fila, columna**. Al revés.

No es un capricho de este curso. Son dos costumbres que chocan. Quien piensa en un dibujo dice primero lo horizontal y luego lo vertical, como en el juego de los barcos. Quien piensa en un mueble va primero al cajón (la fila) y luego al hueco de dentro (la columna). Todos los programas de imagen del mundo viven con las dos a la vez, y confundirlas es un error clásico de profesionales.

La señal de que te ha pasado es muy clara: buscas la yema y te sale suelo, o algo en un sitio absurdo. **Lo primero, comprueba si has dado la vuelta a los números.**

*(«Tu turno 4» es exactamente esto, con la yema del corazón.)*

### 9.3 · Lo que se tapa

La celda `que_ve(puno)` cuenta cuántas piedrecitas de cada color encuentra la cámara:

| Yema | Mano abierta | Puño |
|---|---|---|
| índice | 1510 | 34 |
| corazón | 1423 | 3 |
| anular | 1345 | 0 |
| pulgar | 768 | 904 |

*(El pulgar abierto tiene menos que los demás porque está más lejos de la cámara y se ve más pequeño. Al recogerse se acerca, y crece.)*

En el puño, dos yemas han **desaparecido**. Están metidas hacia la palma, detrás de los propios dedos. A eso se le llama **oclusión**: una cosa tapa a otra.

Párate en lo que significa, porque es de los problemas más serios de la visión. Que la cámara no vea la yema **no quiere decir que no esté**. El sensor del motor sigue diciendo exactamente dónde se encuentra el dedo.

¿Has jugado con un bebé a esconder un juguete debajo de una manta? Hasta cierta edad no lo busca. Para él ha dejado de existir. Tardan meses en descubrir que las cosas siguen ahí cuando no se ven. Nuestra mano está hoy en esa edad. Si solo aprende de lo que ve, tendrá que aprender también a **recordar** y a **imaginar** lo tapado. Por eso el curso junta la vista con los sensores, y más adelante, con el tacto.

---

## Parte 10 · La mano se reconoce

Este es el experimento por el que me levanté de la silla.

### 10.1 · Un álbum de tres fotos

Le damos una memoria: una foto del puño, una de señalar y una de la victoria, cada una con su nombre.

```python
memoria = memorizar([puno, senalar, victoria])
```

Luego le enseñamos una foto que **no ha visto nunca**. Es una victoria, pero con cada uno de los 16 motores movido un poquito al azar, hasta 5 grados arriba o abajo. Es lo justo: tú tampoco haces dos veces la misma victoria.

¿Cómo sabrá cuál es? No puede buscar una foto igual, porque no la hay. Es la misma situación que en P0.1, cuando le pedían una fila que no estaba en la libreta. **Tendrá que buscar la que menos se diferencie.** Y para eso hay que saber medir cuánto se diferencian dos fotos.

### 10.2 · Restar dos fotos

El cuaderno lo cuenta en un párrafo: resta los números uno a uno, quita el signo y hace la media. Cada uno de esos tres pasos tiene su porqué, y con fotos de juguete se ve enseguida. Pongamos fotos de cuatro números:

```text
   foto A:     10   200    50    90
   foto B:     60   150    50    90
```

**Paso 1, restar.** Una con otra, cada número con el que ocupa su mismo sitio:

```text
   A − B:     −50   +50     0     0
```

Donde las fotos coinciden sale 0. Donde no, sale algo.

**Paso 2, quitar el signo.** ¿Hace falta? Vamos a saltárnoslo, a ver qué pasa. Sumamos: −50 + 50 + 0 + 0 = **0**. Diferencia cero. ¡Según esto, son iguales! Y no lo son: las diferencias se han **tapado unas a otras**. Una zona más clara ha compensado a otra más oscura.

Es como decir que un reloj va perfecto porque por la mañana adelanta diez minutos y por la tarde atrasa diez. Así que antes de sumar se quita el signo. No nos importa si una es más clara o más oscura. Nos importa cuánto cambia. Es el `abs` de Py0.1, «¿por cuánto?» sin «¿hacia dónde?»:

```text
   sin signo:  50    50     0     0      suma 100
```

**Paso 3, la media.** 100 / 4 = 25. Con la media, el número no depende del tamaño de la foto, y se entiende: «de media, cada número cambia en 25».

Con las fotos de verdad es lo mismo, 518 400 restas. Dos fotos idénticas dan 0. Cuanto más distintas, más sube.

### 10.3 · Verlo

![Arriba, la foto nueva y las tres del álbum. Debajo, el resultado de restar la foto nueva con cada una: lo negro es lo que coincide](imagenes/P0.2_la_resta.png)

Abajo están las restas, dibujadas. Lo **negro** es donde las dos fotos coinciden; lo que brilla, donde no. Con el puño y con señalar queda mucho encendido. Con la victoria, solo unos bordes. Los números lo confirman:

| Comparada con | Diferencia |
|---|---|
| puño | 9,59 |
| señalar | 8,37 |
| **victoria** | **4,24** |

La más pequeña, la victoria. La mano dice: «creo que es victoria». Y acierta.

No sabe qué es un dedo. No sabe qué es una victoria. Ha hecho restas. Y sin embargo, se ha reconocido.

Una cosa más antes de seguir. ¿Por qué 4,24, si las dos victorias se parecen tanto? ¿No debería ser casi cero? He mirado los números uno a uno: el **87 %** de ellos no cambia nada: casi todos son suelo. Todo el cambio está en el 13 % restante. La media lo reparte entre todos y lo esconde. Es otra vez lo de C0.1: la mayoría de los números de una foto no dicen nada.

---

## Parte 11 · Romperlo

Ya conoces la costumbre. ¿Dónde deja de funcionar?

### 11.1 · No sabe decir «no lo sé»

Enséñale la mano **abierta**, que no está en el álbum:

| Comparada con | Diferencia |
|---|---|
| puño | 14,34 |
| **señalar** | **10,23** |
| victoria | 10,79 |

Contesta «señalar», tan tranquila. Le has pedido la menos distinta, y te da la menos distinta, aunque todas sean muy distintas. Como un examen tipo test sin la casilla de «ninguna de las anteriores».

Y fíjate en que la pista estaba ahí. Cuando acertó, la diferencia era 4. Ahora, la *mejor* es 10. Una persona vería ese 10 y diría «mmm, no me suena». Ella no lo mira. Es el mismo defecto que en P0.1 con la fila 75: **falla con la misma seguridad con la que acierta.**

### 11.2 · ¿Y si se mueve la cámara?

El cuaderno avisa de que, si movieras la cámara o cambiaras la luz, el reconocedor dejaría de acertar, porque compara piedrecita con piedrecita sin entender qué hay en ellas. Me he puesto a comprobarlo, girando la cámara alrededor de la mano sin tocar el álbum:

| La cámara gira | Aciertos con las tres posturas | Qué contesta |
|---|---|---|
| 1 a 5 grados | 3 de 3 | Bien, cada vez con menos ventaja |
| 10 grados hacia un lado | 3 de 3 | Bien, por los pelos: 16,6 contra 17,0 |
| 10 grados hacia el otro | 2 de 3 | Llama «señalar» a la victoria |
| 20 grados, hacia cualquier lado | 1 de 3 | Solo acierta el puño |

Así que aguanta algo más de lo que uno temería, y luego se cae. Y hay un dato que me parece el más revelador. Con la cámara quieta, entre el puño y la victoria hay una diferencia de 8,3. Con la cámara girada 10 grados, entre **la victoria y la propia victoria** hay 18,9.

Es decir: para este reconocedor, *la misma postura vista desde un poco más allá* es más distinta que *dos posturas diferentes*. A ti eso te parece un disparate, porque tú ves una mano. Él ve piedrecitas que han cambiado de sitio.

Con la luz pasa igual: si oscureces la foto hasta dejarla al 40 %, contesta «puño» a todo.

Arreglar esto, **aprender qué importa de una foto y qué no**, es el trabajo de una red neuronal. Llega en la etapa 3. Cuando la veas acertar con otra luz y desde otro sitio, acuérdate de hoy, para saber el mérito que tiene.

---

## Parte 12 · Cuando el cuerpo dice que no

Una última sorpresa. Intenta cerrar el puño **más fuerte**: el medio a 90 en vez de 80, y la punta a 70 en vez de 50. Todos esos números caben en sus motores. `poner` no protesta. Pero mira la tabla:

| Motor | Orden | Sensor | Diferencia |
|---|---|---|---|
| índice nudillo | 90,0 | 82,2 | −7,8 |
| índice medio | 90,0 | 83,2 | −6,8 |
| índice punta | 70,0 | 68,3 | −1,7 |

Casi ocho grados. En el puño normal no llegaba a medio.

¿Será el peso? Ya sabes cómo averiguarlo: se apaga la gravedad. Lo hacemos y sale −7,9. Casi lo mismo. No es el peso.

Es que **la yema ha chocado con la palma**. El dedo no cabe. Los motores siguen empujando contra la propia mano, con la goma estirada casi ocho grados, sin poder pasar. Apriétate tú el puño con todas tus fuerzas: no se cierra más. Se te ponen blancos los nudillos.

Fíjate en el método, que vale más que el dato. Había una explicación cómoda, «será el peso, como siempre». En lugar de creérsela, se ha quitado el peso y se ha mirado si el problema se iba. No se ha ido. Explicación descartada. **Para saber si algo es la causa, quítalo.**

Y la lección de fondo:

- **La orden es un deseo; el sensor cuenta lo que ha pasado.** Ningún programa puede saltarse el cuerpo.
- `poner` comprueba que cada número cabe en su motor **por separado**. No sabe si los dedos se estorbarán entre ellos. Eso solo se descubre probando.

Un bebé aprende hasta dónde se cierra su mano igual: cerrándola.

---

## Parte 13 · El hito

**La mano adopta tres posturas con nombre, y se reconoce en ellas mirándose.** Dos vienen escritas, `garra` y `pulgar_fuera`. **La tercera la inventas tú**, 16 números en lugar de los tres puntos. Este ya no se supera solo con pulsar ▶.

Un consejo: no empieces de cero. Copia un gesto que conozcas, cambia un dedo y pruébalo con `poner`.

La celda comprueba seis cosas. Lee el **porqué** de cada una, que es donde está la enseñanza:

| Qué comprueba | Por qué |
|---|---|
| Un nombre por postura | Son dos listas que van en paralelo. Si una es más corta, los nombres bailan |
| 16 números, y que quepan | Lo que ya hacía `poner` |
| Que las tres sean distintas | Si no, reconocerlas no tendría gracia |
| Que cada motor llegue a menos de 3 grados, saliendo de la mano abierta | Que el cuerpo pueda hacerla sin choques |
| Lo mismo, **saliendo del puño** | Que no haya salido bien solo por el sitio desde el que empezaba |
| Que se reconozca en 9 de cada 10 fotos nuevas | Que sirva para casos que no ha visto |

Si falla la cuarta o la quinta, casi seguro que dos dedos chocan: dobla menos o separa más. Si falla la última, dos de tus posturas **se ven** casi iguales desde la cámara, aunque sus números sean distintos. Haz que se distingan más.

### La celda, contada

Muchas líneas ya las lees. Estas son las palabras nuevas:

| Se escribe | Se lee |
|---|---|
| `==` | «¿es igual a…?» |
| `!=` | «¿es distinto de…?» |
| `or` | «o» |
| `>=` | «mayor o igual que» |
| `for i in range(3):` | «para i valiendo 0, luego 1, luego 2, haz lo de debajo» |
| `continue` | «deja esta y pasa a la siguiente» |

El esqueleto, sin los `print`:

```python
mis_posturas = [garra, pulgar_fuera, mi_postura]
mis_nombres = ["garra", "pulgar fuera", "la mía"]
```

Dos listas en paralelo: el hueco 0 de una va con el hueco 0 de la otra.

```python
if len(mis_nombres) != len(mis_posturas):
```

«Si no hay tantos nombres como posturas…», apunta un fallo. Después pregunta si alguna pareja es igual, con `==`, que con listas compara los 16 números uno a uno.

```python
for i in range(len(mis_posturas)):
    postura = mis_posturas[i]
    if revisar(postura):
        …
        continue
```

Repasa las posturas una a una. `len(mis_posturas)` es 3, así que `i` vale 0, 1 y 2: justo los huecos de la lista. `revisar` devuelve un texto con el problema, o un texto vacío si está todo bien. Un texto vacío cuenta como «no». Si hay problema, lo escribe y salta a la siguiente.

```python
    desde_abierta, motor_1 = llegada(postura, abierta)
    desde_puno, motor_2 = llegada(postura, puno)
```

`llegada` pone la mano en un sitio de partida, manda la postura, espera y devuelve **dos** datos a la vez: la mayor diferencia y en qué motor está. Por eso a la izquierda hay dos cajas separadas por una coma. Cada dato va a la suya.

```python
    memoria = memorizar(mis_posturas)
    …
        for prueba in range(10):
            imagen = foto_de(parecida(mis_posturas[i], 5))
            if reconocer(imagen, memoria, mis_nombres) == mis_nombres[i]:
                aciertos = aciertos + 1
```

Un álbum con una foto de cada una. Luego, diez veces por postura: coge una parecida, con los motores movidos hasta 5 grados, hazle la foto, y si el nombre que dice la mano es el correcto, un acierto más. La línea de `imagen` se lee de dentro hacia fuera, como siempre: primero `parecida`, y a eso, `foto_de`.

---

## Parte 14 · Por dentro: lo nuevo de la celda del taller

De consulta, como en P0.1. Los bloques A a F son los mismos.

**G, los 16 motores**

- `TECNICOS` y `NOMBRES` son dos listas de 16 en paralelo: el nombre que usa MuJoCo (`if_mcp`) y el que usamos nosotros («índice nudillo»). `MINIMOS` y `MAXIMOS`, otras dos, con lo que admite cada uno.
- `MARGEN = 3` son los grados a partir de los cuales el hito da una postura por no alcanzada.
- `revisar(postura)` busca problemas antes de mover nada: que sea una lista (`type(postura) != list`), que tenga 16 datos, que cada dato sea un número entero o con decimales (`int`, `float`) y que quepa en su motor. Devuelve un texto que explica el primero que encuentra.
- `mandar(postura)` pasa cada número a radianes y lo deja en `datos.ctrl`, que es la lista de las 16 órdenes que lee MuJoCo.
- `sensores()` hace el camino contrario: lee los 16 ángulos y los devuelve en grados.
- `peor_diferencia(postura)` calcula las 16 diferencias sin signo, se queda con la mayor (`max`) y busca en qué hueco está (`index`).

**H, las órdenes que usas**

- `azar = np.random.default_rng(0)` es la bolsa de números al azar. El 0 es el punto de la lista por el que empieza, para que te salgan los mismos que a mí.
- `mostrar_motores`, `poner`, `comparar` y `ver_posturas` ya las conoces.
- `encadenar` graba un solo vídeo pasando de un gesto a otro, 1,2 segundos cada uno, **sin volver al principio**. `demostracion()`, la primera celda del cuaderno, es `encadenar` con cuatro gestos escritos dentro.

**I, lo que ve la mano**

- `foto_de(postura)` pone el gesto, espera 2 segundos y devuelve la foto.
- `memorizar(posturas)` hace una foto de cada una y las mete en una lista.
- `diferencia_de_fotos(una, otra)` es la Parte 10.2 en una línea: `np.abs(una.astype(int) - otra.astype(int)).mean()`. De dentro afuera: resta, quita el signo, media. Ese `astype(int)` evita una trampa preciosa de los números de las fotos, que se cuenta en C0.2.
- `reconocer(imagen, memoria, nombres)` recorre el álbum, se queda con el hueco de la menos distinta y devuelve su nombre.
- `parecida(postura, grados)` mueve cada motor un número al azar, sin salirse de lo que admite.

---

## Parte 15 · Si algo se atasca

| Qué ves | Qué te está diciendo | Qué haces |
|---|---|---|
| `NameError: name 'poner' is not defined` | El taller no está preparado | Ejecuta la celda 1 |
| `NameError` con el nombre de un gesto | No has ejecutado la celda que lo crea, o está mal escrito | Búscala más arriba |
| `… takes 2 positional arguments but 3 were given` | Un decimal con coma | `45.5` |
| `IndexError: list index out of range` | Has pedido un hueco que no existe | Se empieza por 0 |
| `SyntaxError` | Falta un corchete, una coma o una comilla | Compara con `abierta` |
| «La postura tiene 15 números…» | Falta uno | Una línea por dedo, cuatro en cada una |
| Un gesto cambia solo | Dos papelitos, un mueble | `.copy()`, y vuelve a escribir el viejo |
| El hito dice que un motor se queda lejos | Un choque | Dobla menos o separa más |
| El hito no reconoce un gesto | Dos se ven casi iguales | Cambia más uno de ellos |
| Un píxel en un sitio absurdo | Fila y columna, del revés | La tabla quiere primero la fila |

---

## Parte 16 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Lista | Un mueble con cajones numerados: `[0, 90, -25]` |
| Posición | Cuántos hay que saltarse para llegar. La primera es la 0 |
| `len` | Cuántos hay |
| `.copy()` | Construye otro mueble igual |
| Postura | Una lista de 16 números, uno por motor |
| `==` | «¿Es igual a…?» |
| `shape` | La forma de una tabla: filas, columnas, números por píxel |
| Oclusión | Cuando una cosa tapa a otra |
| Memoria de fotos | El álbum con el que la mano se compara |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? | Recuadro del principio |
| 1 y 2. Preparar el taller; ver el resultado | Parte 1; por dentro, Parte 14 |
| 3. Variables: cajas con etiqueta | Parte 2 |
| 4. Listas | Parte 3 |
| 5. Los 16 motores | Partes 4 y 5 |
| 6. Cambiar un hueco de la lista | Parte 6 |
| 7. Números negativos | Parte 7 |
| 8. Una lista de posturas | Parte 8 |
| 9. Lo que ve la mano | Partes 9, 10 y 11 |
| 10. Cuando la orden es imposible | Parte 12 |
| 11. Hito 0.2 | Parte 13 |
| 12 a 14. Por dentro, problemas y palabras | Partes 14, 15 y 16 |

La imagen para llevarte: una mano delante de un espejo, con tres fotos suyas en un álbum. Hace un gesto que no es exactamente ninguno de los tres. Se mira. Mira el álbum. Va restando. Y dice: «este».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La siguiente es la de Py0.2, donde los muebles con cajones se aprenden a fondo, y aparece uno nuevo cuyos cajones no llevan número, sino nombre. Si te ha dejado atrás alguna frase, la de los dos papelitos es la que más suele costar. Dímelo y le damos otra vuelta.
