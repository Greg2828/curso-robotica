# Carta del cuaderno C6.1

## La romana de Ana

*Para leer antes de abrir `C6.1_que_no_se_caiga_y_que_no_gire.ipynb`. Va después de la carta de P6.1.*

---

Querido nieto:

En la tienda de Ana, colgada de una viga, había una romana.

Era una barra de hierro con un gancho a un lado. Del gancho se colgaba lo que hubiera que pesar. Por el otro lado de la barra corría una pesa, pequeña, redonda, que se llama **pilón**. Pesaba un kilo justo. Ana colgaba un jamón, corría el pilón con un dedo hasta que la barra se quedaba plana, miraba la muesca y cantaba:

—Ocho kilos.

A mí aquello me quitaba el sueño. ¿Cómo podía un kilo aguantar a ocho? Un día se lo pregunté. Ana no me lo explicó. Me dijo que tirara yo de la barra hacia abajo. Primero, por la punta. Bajó con un dedo. Luego, pegado al gancho. Me colgué entero, con los pies en el aire, y casi ni se movió.

—¿Ves? —me dijo—. No es cuánto. Es cuánto **y dónde**.

Hoy va de eso. De la segunda mitad de la frase. En P6.1 sumaste lo **cuánto** y te dio cero. Pero nadie miró el **dónde**.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P1.2 y P6.1:** si las fuerzas suman cero, el objeto no acelera.
>
> **De P2.2:** la fuerza de giro de un motor se mide en newtons-metro (N·m).
>
> **De C4.4:** una caja resbala en una cuesta cuando la cuesta pasa del ángulo de su roce. Da igual lo que pese.

---

## Parte 1 · El muro

Coge un lápiz y déjalo en la mesa.

Empújalo con dos dedos, igual de fuerte, uno contra otro. Los dos por el centro. No pasa nada.

Ahora baja un dedo hacia la goma y sube el otro hacia la punta. Mismos dedos, misma fuerza, sentidos contrarios. Aprieta.

**Gira.**

Haz la suma. Un empujón a la derecha, otro igual a la izquierda. Cero. La suma de P6.1 dice que ahí no pasa nada. Y el lápiz está dando vueltas.

> **¿Qué le falta a la suma?**

---

## Parte 2 · Cuánto y dónde

### 2.1 · El balancín

El cuaderno lo cuenta con un balancín. Una niña de 20 kilos en una punta, a 2 metros del centro. Su padre, de 80, en la otra. Si se sienta también a 2 metros, la niña sale volando.

¿Dónde tiene que ponerse? Pesa cuatro veces más. Pues cuatro veces **más cerca**. A medio metro.

Es la romana. El jamón pesa ocho veces más que el pilón. El pilón se va ocho veces más lejos.

### 2.2 · El par

A «cuánto por dónde» se le llama **par**:

$$\text{par} = \text{distancia} \cdot \text{fuerza}$$

Vamos con la romana, a mano. El gancho está a 5 centímetros del eje. El pilón, a 40:

```text
el jamón:   5 cm · 8 kg = 40
el pilón:  40 cm · 1 kg = 40
```

Iguales. Uno quiere girar la barra hacia un lado, y el otro hacia el contrario. Empatan, y la barra se queda plana.

¿Y con el balancín? Aquí hay que hablar en newtons, así que cada kilo se multiplica por 9,81:

```text
la niña:   2,0 m · 196,2 N = 392,4 N·m
el padre:  0,5 m · 784,8 N = 392,4 N·m
```

Metros por newtons: **newtons-metro**. Los de los motores de la mano. No era una unidad rara. Era «cuánto y dónde», escrito junto.

*(El «Tu turno 1» es esa multiplicación. Con 2 metros y 200 newtons tiene que salir 400. Luego el cuaderno dibuja el par del padre según dónde se siente: una línea que sube. La de la niña es plana. Se cruzan en medio metro.)*

### 2.3 · Ya lo sabías

Una puerta se abre por el picaporte. Prueba hoy a abrir una empujando con un dedo al lado de la bisagra. Se puede. Pero hay que querer.

Quien puso el picaporte lejos de la bisagra sabía de pares. Quien inventó la llave inglesa de mango largo, también. Y tu abuela, que cuando un tarro se le resiste envuelve la tapa con un trapo **gordo**: agarra más, y además empuja desde un poco más lejos.

---

## Parte 3 · Con flechas

### 3.1 · Solo cuenta lo que va de través

Los dedos no empujan siempre bien rectos. ¿Y si la fuerza va torcida?

Vuelve a la puerta. Ábrela a medias, ponte delante del canto y empuja hacia la bisagra, con toda tu alma. No se mueve. Estás lejos de la bisagra, y empujas mucho. Y el par es **cero**.

La fuerza que apunta al eje no hace girar. Solo hace girar la parte que va **de través**.

### 3.2 · El volante

Hay una fórmula que separa sola una parte de la otra. Si tocas en el sitio $(x, y)$, contado desde el eje, y empujas con $(F_x, F_y)$:

$$\text{par} = x \cdot F_y - y \cdot F_x$$

No te la aprendas todavía. Coge un volante.

Pon la mano en el borde **derecho**. Empuja hacia **arriba**. El volante gira a la izquierda, al contrario que las agujas del reloj. A eso le llamamos **más**. Ahí tienes el primer trozo: $x$ es lo lejos que está la mano hacia la derecha, y $F_y$, lo que empuja hacia arriba.

Ahora pon la mano **arriba** del todo. Empuja hacia la **derecha**. El volante gira como las agujas. Eso es **menos**. Es el segundo trozo: $y$ por $F_x$, y con el signo menos delante.

Y ya está. Dos maneras de girar un volante, y cada una hacia su lado.

¿Dónde está lo de «de través»? En lo que **no** sale. Mano a la derecha, empujando hacia la derecha: ni es $x$ con $F_y$, ni es $y$ con $F_x$. No aparece en la cuenta. Es la puerta de canto.

Los dos ejemplos del cuaderno:

```text
toca en (2, 0), empuja (0, 3):   2·3 − 0·0 = 6      de través
toca en (2, 0), empuja (3, 0):   2·0 − 0·3 = 0      de canto
```

*(El «Tu turno 2» es la fórmula. `sitio[0]` es la x, `sitio[1]` la y, y con la fuerza, lo mismo. Ojo al orden: x con y, y con x. Cruzados.)*

### 3.3 · El lápiz, resuelto

El cuaderno dibuja entonces tres maneras de coger un cuadrado. En las tres, las fuerzas suman cero:

![Tres cuadrados. Con dos dedos enfrentados, el par es cero. Con dos dedos cruzados, el par es menos 9,6 y gira. Con un dedo a la izquierda y dos a la derecha, uno arriba y otro abajo, el par vuelve a ser cero](imagenes/C6.1_dos_ceros.png)

Haz conmigo el del medio. El dedo izquierdo toca en (−2, 1,2) y empuja (4, 0). El derecho toca en (2, −1,2) y empuja (−4, 0):

```text
izquierdo:   −2·0 − 1,2·4        = −4,8
derecho:      2·0 − (−1,2)·(−4)  = −4,8
en total                           −9,6
```

Los empujones se restan. Los pares **se suman**. Los dos dedos giran el cuadrado hacia el mismo lado.

¿Es mucho? Se lo pregunté al simulador. Una caja de 4 centímetros y 60 gramos, flotando, y esos dos dedos cruzados, de 4 newtons cada uno. A la décima de segundo, el centro no se ha movido **ni una centésima de milímetro**. Y la caja va a 95 vueltas por segundo.

Ese es el lápiz. No se va a ningún sitio. Da vueltas donde está.

Y mira el tercero, que es el bonito. Los tres dedos no están enfrente de nadie. El de arriba hace +2,4 y el de abajo −2,4. Se anulan entre ellos. Por eso una mano con más de dos dedos es tan cómoda: no hace falta que atine.

> **Para que algo se esté quieto hacen falta dos ceros: el de las fuerzas y el de los pares.**

### 3.4 · Seis ceros

Eso, en un papel. En el mundo, una cosa puede irse por tres caminos: adelante, de lado y arriba. Tres ceros. Y puede girar de tres maneras: como una peonza, como una rueda y como quien da una voltereta de lado. Otros tres.

**Seis ceros.** Un agarre los cumple todos, o no es un agarre.

En P6.1 comprobaste tres. ¿Y los otros? Los sumé yo. A nuestro cubo, boca abajo, lo tocan en cinco puntos. Uno a uno, los cinco: los tres pares dan 0, 0 y 0. Se cumplían. Es que nadie lo había mirado.

### 3.5 · Un respiro

> **Buen sitio para parar.** El par es la distancia por la fuerza que va de través. Unos pares giran a un lado y otros al otro. Quieto quiere decir seis ceros: tres de fuerza y tres de par.
>
> Si paras aquí, juega un rato con el lápiz.

---

## Parte 4 · Quién carga más

### 4.1 · El cubo y el palo

De niño, mi hermano y yo íbamos a por agua a la fuente. Colgábamos el cubo de un palo, y cada uno cogía una punta.

Salíamos con el cubo en el medio. Y al llegar a casa, yo iba baldado y él silbando. El cubo se había ido corriendo hacia mi lado. «Es la cuesta», decía él.

Tardé años en atar cabos. Hagamos la cuenta que entonces no supe hacer. El cubo lleno, 12 kilos. El palo, 120 centímetros. El cubo, a 30 de mi mano.

Hay dos incógnitas: lo que cargo yo y lo que carga él. Y tenemos dos ceros. Pero hay un truco que ahorra la mitad del trabajo.

### 4.2 · Elige bien el eje

El eje lo pones **donde quieras**. El palo no gira por ningún sitio: está quieto. Así que vale cualquiera.

¿Y cuál conviene? Uno que haga desaparecer algo. Pon el eje **en mi mano**. Mi fuerza está a distancia cero, y su par es cero. Se va de la cuenta. Quedan dos: el cubo, que quiere bajar el palo, y mi hermano, que lo sube:

```text
lo que carga él · 120 = 12 · 30
lo que carga él       = 360 / 120 = 3 kilos
lo que cargo yo       = 12 − 3    = 9 kilos
```

Nueve contra tres. La cuesta.

En el cuaderno es una regla con un peso, sostenida por dos dedos. $L$ es lo que mide la regla y $d$, lo que dista el peso del dedo izquierdo:

$$\text{derecho} = \frac{\text{peso} \cdot d}{L}$$

*(El «Tu turno 3» es esa línea. Con 6 newtons a 10 centímetros, en una regla de 30, el derecho aguanta 2. El izquierdo, los 4 que faltan.)*

| El peso, a… | Dedo izquierdo | Dedo derecho |
|---|---|---|
| 0 cm del izquierdo | 6 N | 0 N |
| 7,5 cm | 4,5 N | 1,5 N |
| 15 cm (en medio) | 3 N | 3 N |
| 30 cm | 0 N | 6 N |

El que está más cerca carga más. Mi hermano lo sabía a los nueve años.

### 4.3 · ¿De verdad vale cualquier eje?

No te lo creas porque lo diga yo. Con el ejemplo de los 6 newtons, cambia el eje de sitio:

```text
eje en el dedo izquierdo:   2 · 30  =  6 · 10      60 = 60
eje en el dedo derecho:     4 · 30  =  6 · 20     120 = 120
eje en el peso:             4 · 10  =  2 · 20      40 = 40
```

Los números cambian. El empate, no. Si está quieto, está quieto mires desde donde mires.

Lo que no vale es cambiar de eje **a mitad de la cuenta**. Es el error más corriente, y no avisa.

### 4.4 · Al revés

Dale la vuelta. Si los dos dedos llevan sensor, y uno nota 4,5 y el otro 1,5, ¿dónde está el peso?

Pesa 6 en total. El derecho aguanta la cuarta parte. Pues está a la cuarta parte del camino. A 7,5 centímetros.

**Sin mirar.** Es lo que hacía la mano con la bandeja en P4.1. Entonces lo aprendió ella a base de probar. Ahora ves lo que había aprendido.

### 4.5 · El truco de la escoba

Un regalo, que no está en el cuaderno.

Coge una escoba y apóyala, tumbada, en tus dos dedos índices, bien separados. Ve juntando los dedos, despacio, con los ojos cerrados. Se encuentran siempre en el mismo sitio, y la escoba **no se cae**.

¿Por qué? El dedo que está más lejos del peso carga menos. Y si carga menos, tiene menos roce (C4.4). Así que resbala él, y el otro no. Se acerca. Al acercarse carga más, se agarra, y entonces resbala el otro. Se van turnando, ellos solos. Y acaban juntos justo debajo del peso.

Ese sitio tiene nombre. Es el de la Parte 5. Y fíjate en que no está en el medio de la escoba.

---

## Parte 5 · Volcar

### 5.1 · El autobús

Una botella llena, de pie en una mesa. Vas inclinando la mesa. Pueden pasar dos cosas. Que **resbale**, y eso es de C4.4. O que **vuelque**.

Para volcar tiene que girar sobre su canto de abajo. ¿Quién la hace girar? El peso.

El peso está repartido por toda la botella. Pero a la hora de hacer cuentas se puede imaginar **junto en un punto**. Es el **centro de gravedad**. Es donde se juntaron tus dedos en la escoba.

Baja una plomada desde ese punto. Si cae **dentro** de la base, el peso tira de la botella hacia atrás y la endereza. Si cae **fuera**, la tumba. Es un balancín, con el eje en el canto.

Lo haces cada vez que montas de pie en un autobús. Abres las piernas: más base. Doblas un poco las rodillas: el centro, más abajo. Nadie te ha dado clase.

### 5.2 · Media base entre la altura

¿A cuántos grados pasa? Justo cuando el centro está encima del canto. Sale un triángulo. Hacia un lado mide **media base**. Hacia arriba, lo alto que está el centro. Y a `arctan2` se le dan las dos medidas y devuelve el ángulo.

Una base de 4 y un centro a 2 de altura: media base es 2. Dos hacia un lado y dos hacia arriba. **45 grados**.

*(El «Tu turno 4» es esa cuenta: `np.degrees(np.arctan2(ancho / 2, altura_del_centro))`. El `/ 2` se olvida con facilidad.)*

El cuaderno la compara con el simulador, que inclina la mesa de medio en medio grado:

| Caja | Tu fórmula | El simulador |
|---|---|---|
| 5 × 5 | 45,0 | 46,0 |
| 5 × 10 | 26,6 | 27,5 |
| 5 × 15 | 18,4 | 19,5 |
| 5 × 15, con plomo **abajo** | 45,0 | 46,0 |
| 5 × 15, con plomo **arriba** (añadida por mí) | 11,3 | 12,5 |

Un grado de más siempre. En el ángulo justo la caja está en el filo, como el lápiz de punta de C5.11. Hay que pasarse un pelo para que se decida.

Mira las tres últimas. Por fuera son **la misma caja**. Una aguanta 46 grados. Otra, 12.

![La curva de la fórmula baja al subir el centro de gravedad: 68 grados con el centro a 1 cm y 11 con el centro a 13. Los puntos medidos en el simulador caen casi encima](imagenes/C6.1_a_cuantos_grados_vuelca.png)

Los barcos llevan el peso en la quilla. Los coches de carreras van pegados al suelo. Y las jirafas, cuando beben, se abren de patas y ponen cara de susto.

### 5.3 · ¿Resbala o vuelca?

El cuaderno pega las cajas con un roce muy grande, de 1,5, para que solo puedan volcar. Yo quise ver las dos cosas pelear:

| Roce | Resbala a los… | 5 × 5 | 5 × 10 | 5 × 15 |
|---|---|---|---|---|
| 0,2 | 11° | resbala | resbala | resbala |
| 0,4 | 22° | resbala | resbala | **vuelca** |
| 0,6 | 31° | resbala | **vuelca** | **vuelca** |
| 1,0 | 45° | **vuelca** | **vuelca** | **vuelca** |

No hay misterio. Cada caja tiene dos ángulos: el de resbalar, que lo pone el suelo, y el de volcar, que lo pone su forma. Pasa **lo que llegue antes**. Un plato resbala. Un vaso alto, vuelca. Y en un suelo de hielo no se vuelca nadie: todos se van al suelo de culo.

---

## Parte 6 · ¿Y la cámara?

El ojo ve la **forma**. No ve el **peso**.

La caja con plomo abajo y la caja con plomo arriba dan la misma foto. Ni una sola diferencia. Si la mano la coge por el centro de lo que ve, una de las dos se le tuerce.

¿Tú cómo lo sabes? Al levantarla un poquito, la muñeca se te va. Eso es un **par**, y lo nota la piel. Sueltas y coges un poco más allá.

Pero lo mejor viene luego. Un martillo ya no lo coges por el medio. Ni la primera vez del día. Lo **ves** pesado por la cabeza. ¿Pesado? El ojo no ve el peso. Pero ha visto muchos martillos, y la mano se lo ha contado.

En 6.4, nuestra mano hará lo primero. En la etapa 7, lo segundo.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Mirar solo si las fuerzas suman cero | El objeto gira en la mano | Hay que mirar también los pares |
| Medir una distancia desde un sitio y la siguiente desde otro | Los pares no cuadran | Un solo eje, el que quieras, para toda la cuenta |
| Olvidar el peso | Falta una fuerza | El peso también empuja, y desde el centro de gravedad |
| Coger por el centro de la **forma** | Se tuerce | Se coge cerca del centro del **peso** |

---

## Parte 8 · Lo que está simplificado

**Casi todo es plano.** En el espacio, el par es una flecha con tres números. Cada uno es una fórmula como la del volante, una por cada manera de girar. La hace entera `np.cross(sitio, fuerza)`.

**Los dedos son puntos.** Una yema de verdad es blanda y toca en una mancha. Eso le deja frenar un poco el giro. Por eso puedes coger una moneda con dos dedos sin que se te dé la vuelta.

**La mesa se inclina muy despacio.** De un tirón, vuelca antes. Lo sabe cualquiera que haya llevado una bandeja con vasos.

---

## Parte 9 · Por dentro, y si algo se atasca

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `inclinar(ancho, alto, roce, lastre)` | Inclina la mesa medio grado cada vez y dice cuándo vuelca. Lo que gira es la gravedad, como en P6.1 |
| `mesa.body("caja").xmat[8]` | El coseno de lo tumbada que está la caja: 1 si está de pie |
| `flecha(cuadro, sitio, fuerza, color)` | Dibuja una fuerza |

| Qué ves | Qué pasa |
|---|---|
| En el «Tu turno 2» sale 0 donde debía salir 6 | Has multiplicado x con x e y con y. Van cruzadas |
| Los tres dedos no dan cero | Has puesto un más donde va el menos |
| Todas las cajas vuelcan al doble de lo que dice el simulador, más o menos | Falta el `/ 2` del ancho |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Par | Distancia al eje por la fuerza que va de través. También lo verás como *momento* o *torque* |
| Centro de gravedad | El punto donde se puede imaginar todo el peso junto |
| Equilibrio | Fuerzas que suman cero **y** pares que suman cero |

El par vuelve mañana mismo, en P6.2, metido en la cuenta que dice si un agarre aguantará un empujón. En P7.4 enderezará un vaso de agua. Y en P8.4, cada motor del brazo tendrá que aguantar el par de todo lo que lleva delante.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. El balancín | Partes 1 y 2 |
| 3. Con flechas | Parte 3 |
| 4. Quién carga más | Parte 4 |
| 5. Volcar | Parte 5 |
| 6. Y la cámara | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 7 y 8 |
| 9 y 10. Por dentro y palabras | Partes 9 y 10 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un jamón de ocho kilos, colgado de una barra, y al otro lado un hierro de uno. Quietos los dos.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** En P6.2 hay dos agarres que en la foto parecen gemelos. Uno aguanta un empujón y el otro no. Vas a aprender a distinguirlos **antes** de empujar. Si hoy algo se te resiste, será el signo de la fórmula. No la repitas: coge un plato, ponlo en la mesa como un volante, y gíralo primero desde la derecha y luego desde arriba. La mano lo entiende antes que la cabeza.
