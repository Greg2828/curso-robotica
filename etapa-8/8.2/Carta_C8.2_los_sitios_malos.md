# Carta del cuaderno C8.2

## La maleta de cartón

*Para leer antes de abrir `C8.2_los_sitios_malos.ipynb`. Va después de la carta de P8.2.*

---

Querido nieto:

Mi padre se iba todos los años a la vendimia, a Francia. De casa a la estación había cinco kilómetros. Los hacía a pie, con una maleta de cartón atada con una cuerda.

Yo le acompañaba hasta el puente. Y un año me dejó llevarla.

Me la puse como un hombre: el codo doblado, la maleta pegada a la cintura. Aguanté cincuenta metros. Me ardía el brazo.

—Así no —me dijo—. Estira el brazo del todo. Que cuelgue.

La estiré. Y dejó de pesar. Pesaba **lo mismo**, y no pesaba.

—¿Lo ves? Así no la llevas tú. La llevan los **huesos**. Y los huesos no se cansan.

Luego, en la estación, vi la otra mitad. Había que subirla a la red del vagón. Con el brazo estirado no la movía ni un dedo hacia arriba. Tuvo que doblar los codos, y gruñir.

El mismo brazo. Estirado, aguanta todo el día y no sabe subir. Doblado, sabe ir a cualquier sitio, y se cansa enseguida.

Hoy vas a ver por qué. Sale de una tabla de cuatro números.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P8.1:** la tabla de cambios tiene una columna por motor. Dice lo que se mueve la mano con un grado suyo.
>
> **De C3.7:** `np.linalg.svd` encuentra en una tabla la mezcla de motores que menos efecto tiene.
>
> **De C2.3:** la fuerza de giro son newtons por metros de palanca. N·m.

---

## Parte 1 · El muro

En P8.2, un viaje de lo más tranquilo acababa en latigazo. Solo por pasar más cerca de la base. La mano iba igual de suave. Y un motor se volvía loco.

> **¿Cómo puede un sitio ser malo?**

---

## Parte 2 · Dos flechas

Gira el hombro un grado. La mano se mueve un poco, en una dirección. Gira el codo un grado. Se mueve otro poco, en **otra**. Son dos flechas.

Si apuntan a sitios distintos, mezclándolas llegas a donde quieras. Un poco de esta y dos de aquella.

Si apuntan **igual**, da lo mismo cómo las mezcles. Solo puedes ir por esa raya.

¿Cómo se mide si dos flechas apuntan distinto? Con la **superficie** del cuadrilátero que forman. Cruzadas, mucha superficie. Paralelas, ninguna: el cuadrilátero se cierra como una tijera. Ese número se llama **determinante**:

$$\text{superficie} = a \cdot d - b \cdot c \qquad \text{para la tabla} \begin{pmatrix} a & b \\ c & d \end{pmatrix}$$

En cruz. Con la tabla del corrector, 3 y 1 arriba, 2 y 4 abajo: 3 · 4 − 1 · 2 = **10**.

*(El «Tu turno 1»: `tabla[0, 0] * tabla[1, 1] - tabla[0, 1] * tabla[1, 0]`.)*

| El codo, a… | Superficie |
|---|---|
| 180 grados, plegado del todo | **0** |
| 120 | 44 |
| **90** | **51** |
| 30 | 25 |
| 10 | 9 |
| 0, estirado | **0** |

Con el brazo estirado, las dos flechas apuntan **igual**. Gires lo que gires, la mano solo va de lado. Hacia fuera, nada. Ese es el sitio malo. Se llama **singularidad**.

¿Y el hombro? Da igual. Con el codo a 30, la superficie es 25 con el hombro a 0, a 45 y a 90. Los sitios malos de este brazo dependen **solo del codo**.

---

## Parte 3 · El huevo

### 3.1 · Hacia dónde

La superficie dice *cuánto* de bueno es un sitio. Falta saber **hacia dónde**.

Mueve los dos motores un poquito, con todas las mezclas que sumen un grado en total. En el papel de los motores, eso es un **círculo**. ¿Y en el de la mano?

![Un brazo de dos barras con el codo a 120, 90, 40 y 5 grados. Alrededor de la mano, el dibujo de hasta dónde llega con un grado. A 120 es un huevo casi redondo. A 5 es una raya](imagenes/C8.2_el_huevo.png)

Un círculo aplastado. Un **huevo**. Por el lado largo, la mano corre mucho con poco giro. Por el corto, casi no se mueve.

Los dos largos del huevo te los da `np.linalg.svd(tabla)[1]`. Primero el largo, y después el corto. Se llaman **valores singulares**. ¿Redondo o aplastado? El corto entre el largo. Uno, redondo. Cero, una raya. Con 8 y 2, **0,25**.

*(El «Tu turno 2»: `largos[1] / largos[0]`.)*

### 3.2 · El latigazo, por fin

| El codo, a… | Lado largo | Lado corto | 1 cm por el lado corto cuesta |
|---|---|---|---|
| 120 | 8,4 mm por grado | 5,2 | 2 grados |
| 90 | 11,3 | 4,5 | 2 |
| 40 | 14,9 | 2,2 | 5 |
| **5** | **15,8** | **0,28** | **36 grados** |

A 5 grados, de lado, la mano **vuela**. Quince milímetros por grado, más que nunca. Pero hacia **fuera**, para avanzar un solo centímetro, el motor tiene que girar **36 grados**.

Ese es el latigazo. Pedirle que avance por el lado corto.

### 3.3 · ¿Cuál es el mejor sitio?

Depende de a quién preguntes. La superficie dice que el codo a **90**. Busqué dónde es más redondo el huevo. Sale a **133**.

No se contradicen. A 90 el huevo es más **grande**. A 133 es más **redondo**. Si quieres correr, 90. Si no sabes hacia dónde te van a pedir ir, 133. Los libros usan las dos medidas, y muchas veces no dicen cuál.

---

## Parte 4 · Donde es torpe, es fuerte

La maleta de mi padre no es casualidad.

La misma tabla que dice cómo se **mueve** la mano dice, leída al revés, cuánta **fuerza de giro** tiene que hacer cada motor para aguantar un peso:

$$\text{giros} = \text{tabla}^T \cdot \text{fuerza}$$

Es la palanca de C4.1. Si un motor casi no mueve la mano en una dirección, tampoco le cuesta aguantar en ella.

A mano. Con el codo a 90 y el brazo colgando, un grado de codo sube la mano: la palanca mide 0,39 metros. Una maleta de 15 kilos son 150 newtons. 0,39 · 150 = **59** N·m.

*(El «Tu turno 3»: `tabla.T @ fuerza`. La tabla viene ya en metros por radián, para que salga en N·m.)*

![Tres brazos colgando con una maleta. Con el codo doblado, el codo hace 59. Un poco doblado, 10. Estirado, nada](imagenes/C8.2_la_maleta.png)

Doblado, 59. Un poco, 10. Estirado, **cero**. La misma maleta.

No la sujetan los motores. La sujetan los huesos.

Un robot hace lo mismo cuando deja la pieza pesada con el brazo casi estirado hacia abajo. Y tú, al subir una escalera, estiras la pierna en cada peldaño. Para descansar.

**Rápido y débil, o lento y fuerte.** Como las marchas de una bicicleta.

> **Una singularidad no es una avería.** Es un sitio donde el brazo no puede moverse hacia un lado, y por eso mismo no se cansa de aguantar hacia ese lado. Si vas a **pasar** por ahí, evítala. Si vas a **sujetar** algo pesado, puede ser tu amiga.

> **Buen sitio para parar.** Dos flechas cruzadas, bien. Dos paralelas, sitio malo. El huevo dice hacia dónde es torpe la mano. Y donde es torpe, es fuerte.

---

## Parte 5 · El freno por dentro

Quieres mover la mano un milímetro. Por un lado del huevo que mide 5, hace falta 1/5 de grado. Por uno que mide 0,01, hacen falta 1/0,01 = **cien**. Ahí está el latigazo entero. Dividir entre casi nada.

Con freno, la cuenta pasa a ser otra:

$$\text{pide} = \frac{\text{largo}}{\text{largo}^2 + \text{freno}}$$

Con freno 1, y tres largos:

```text
largo 3:      3 / (9 + 1)  =  0,3        (sin freno, 0,33: casi igual)
largo 1:      1 / (1 + 1)  =  0,5        (sin freno, 1)
largo 0:      0 / (0 + 1)  =  0          (sin freno, infinito)
```

*(El «Tu turno 4»: `largo / (largo**2 + freno)`.)*

![Los grados que pide por milímetro según lo ancho que sea el huevo por ese lado. Sin freno, la curva se dispara al acercarse a cero. Con freno sube, da la vuelta y baja a cero](imagenes/C8.2_un_techo.png)

La roja se va al techo. Las otras suben, dan la vuelta, y **bajan**. Es como si dijeran: «por ahí no puedo ir, así que ni lo intento».

Por eso, en P8.2, con freno, la mano se apartaba de la línea. Había dejado de moverse **justo** hacia donde le costaba.

¿Y cuánto mide el techo? Sale una cuenta bonita: 1 partido por dos veces la raíz del freno. Con freno 1, medio grado por milímetro. Con freno 10, 0,16. Si sabes lo que aguanta tu motor, puedes calcular el freno en vez de ponerlo a ojo.

El freno no arregla el sitio malo. Le pone un **techo** a lo que pide.

---

## Parte 6 · Dos tramos sin parar

En P8.2, cuando el camino rozaba la mesa, la mano iba primero **arriba** y después a su sitio. Y arriba se paraba del todo. En una fábrica, parar mil veces al día es dinero.

El truco es empezar el segundo tramo **antes** de acabar el primero. Mientras uno frena, el otro arranca. Lo haces tú en cada curva: no llegas hasta la esquina, paras y giras.

¿Qué parte de un tramo llevas hecha en el segundo `t`? Si empieza en el 2 y dura 4: en el 1, **0**. En el 3, **un cuarto**. En el 9, **1**, porque ya ha acabado.

*(El «Tu turno 5»: `np.clip((t - empieza) / dura, 0, 1)`. El `clip` es lo que evita que lleves «menos algo» antes de empezar.)*

![A la izquierda, tres caminos que suben en diagonal y tuercen a la derecha. El gris llega a la esquina. El naranja la corta por dentro. A la derecha, lo deprisa que van: el gris baja a cero en medio, y el naranja casi no pierde velocidad](imagenes/C8.2_la_curva.png)

| El segundo empieza… | Tarda | Pasa a… de la esquina | Y allí va a… |
|---|---|---|---|
| Al acabar el primero | 4 s | 0 mm | **0**: se para |
| Medio segundo antes | 3,5 | 7 | 129 mm/s |
| **Un segundo antes** | **3** | **46** | 379 |
| Segundo y medio | 2,5 | 122 | 593 |

Un segundo antes, y te ahorras **uno de cada cuatro**. El precio está en la tercera columna. Corta la esquina.

Si ahí solo había aire, regalado. Si había una caja, no.

(La última fila la añadí yo. A partir de ahí los dos tramos van tan encimados que los motores tienen que empujar más que en el viaje de siempre. Hasta un segundo, el atajo es gratis. Después, se paga.)

---

## Parte 7 · El ojo también tiene un sitio malo

La cámara tiene su propia tabla. ¿Cuántos píxeles se mueve una cosa en la foto cuando se corre un milímetro? Está a 300 milímetros del ojo, casi en el centro:

| Se mueve un milímetro… | En la foto |
|---|---|
| De lado | 1,04 píxeles |
| Hacia el **fondo** | **0,07** |

Quince veces menos. La dirección en la que miras es el lado corto del huevo del ojo.

Por eso una sola foto mide bien a los lados y fatal hacia el fondo. Y por eso el barbero tuerto movía la cabeza. Lo que para un ojo es el lado corto, para otro es el largo.

Un brazo estirado no puede *moverse* hacia un lado. Un ojo no puede *ver moverse* hacia un lado. Es la misma idea.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Probar el camino recto solo una vez, despacio | A velocidad de producción, salta la alarma | Pruébalo a la velocidad final, o calcula el que más corre |
| Subir el freno hasta que no haya latigazos | La mano se aparta, y nadie avisa | Mira también lo que se aparta |
| Creer que unir tramos es gratis | Corta la esquina, y ahí había algo | El recorte cuenta como camino: compruébalo |
| Poner la pieza donde el brazo llega justo | Trabaja siempre al lado de un sitio malo | Acerca la mesa |

---

## Parte 9 · Lo que está simplificado

**El UR5e tiene tres sitios malos, no uno.** El codo estirado, que es el de hoy. La muñeca con dos ejes en línea. Y la mano justo encima, o cerca, del eje de la base: el de P8.2.

**Hemos sumado grados con grados.** En un brazo de seis motores, la tabla mezcla milímetros y grados, y el huevo depende de cómo los compares. Hay que elegirlo, y decirlo.

**El freno ha sido fijo.** Muchos robots lo suben solo cuando el lado corto se hace pequeño.

**Unir tramos sumando dos movimientos** es la versión más sencilla. Los robots de fábrica te dejan decir a cuántos milímetros del punto empieza la curva.

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La superficie sale negativa | No es un error. El signo dice hacia qué lado están cruzadas las flechas. Mira el tamaño |
| Lo redondo sale mayor que 1 | Has dividido al revés. El corto, `largos[1]`, va arriba |
| Los giros salen de miles | La tabla tiene que ir en metros por radián. Aquí ya viene así |
| Al dibujar el freno 0 sale un aviso | A largo cero, sin freno, es infinito. Por eso el dibujo empieza en 0,02 |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Determinante | La superficie que forman las columnas de una tabla. Si es cero, falta una dirección |
| Valores singulares | Los largos del huevo |
| Manipulabilidad | Lo bueno que es un sitio para moverse en cualquier dirección. La superficie es una manera de medirlo |
| Zona, o radio de paso, *blend radius* | A cuánto del punto se puede empezar a girar |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Dos flechas | Partes 1 y 2 |
| 3. El huevo | Parte 3 |
| 4. Donde es torpe, es fuerte | Parte 4 |
| 5. El freno por dentro | Parte 5 |
| 6. Dos tramos sin parar | Parte 6 |
| 7. El ojo también tiene un sitio malo | Parte 7 |
| 8 y 9. Errores típicos y lo simplificado | Partes 8 y 9 |
| 10. Palabras nuevas | Parte 11 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un hombre andando por un camino, con el brazo colgando, y una maleta de cartón que no pesa.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** En P8.3 hay una caja en medio, y toca rodearla. Si hoy algo se te resiste, será el huevo. Estira un brazo hacia delante, del todo, y dibuja en el aire un círculo con el puño. De lado y arriba, fácil. Hacia delante y hacia atrás… no hay círculo. Ahí tienes tu raya.
