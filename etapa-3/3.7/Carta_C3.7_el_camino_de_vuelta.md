# Carta del cuaderno C3.7

## El camino que hicieron los pies

*Para leer antes de abrir `C3.7_el_camino_de_vuelta.ipynb`. Va después de la carta de P3.7.*

---

Querido nieto:

La casa de mis abuelos estaba en medio del campo. La carretera pasaba a lo lejos, recta como un hilo. Y de la puerta de la casa salía un sendero que cruzaba el trigal y llegaba al asfalto.

Nadie lo había trazado. No lo midió ningún ingeniero. Lo habían hecho los pies, de tanto ir a coger el autobús. Y muchos años después, ya sabiendo un poco de geometría, volví, me puse en el borde de la carretera, miré el sendero, y me entró la risa. Llegaba **perfectamente en ángulo recto**.

Claro que sí. Es el camino más corto. Y los pies de tres generaciones habían encontrado, sin saberlo, la idea que hay dentro de `np.linalg.lstsq`.

Esa orden hizo ayer el trabajo difícil. Es de las más útiles de toda la ingeniería: ajusta rectas, calibra cámaras, mueve robots y corrige satélites. Hoy la abrimos. Son **dos líneas**.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P3.7:** la tabla de efectos. Una columna por motor.
>
> **De C3.6:** el producto escalar es la sombra. Si vale cero, las dos flechas son **perpendiculares**. Y la traspuesta, `M.T`, hace el producto escalar con cada columna.
>
> **De P3.2:** la mejor recta, y sus dos mandos.
>
> **De C3.5:** el freno, que cobra por los números grandes.

---

## Parte 1 · Lo más cerca que se puede

### 1.1 · El perro y el raíl

Un perro está atado a un raíl recto. Puede correr arriba y abajo, y nada más. Hay un hueso fuera del raíl. No puede llegar. ¿Dónde se pone?

![Un raíl inclinado con un perro. El hueso está fuera. La línea del perro al hueso forma ángulo recto con el raíl; las otras dos líneas son más largas](imagenes/C3.7_el_perro_y_el_rail.png)

Donde la línea que lo une al hueso forma **ángulo recto** con el raíl. En cualquier otro sitio está más lejos. ¿Por qué? Porque si no hay ángulo recto, es que el hueso cae **un poco hacia un lado** del raíl. Y si cae hacia un lado, muévete hacia ese lado, que te acercas. Solo dejas de poder mejorar cuando ya no cae hacia ninguno.

A mano. El raíl va en la dirección (2, 1). El hueso está en (1,5 ; 3).

```text
     sombra del hueso sobre el raíl    2 × 1,5 + 1 × 3   =  6
     el raíl consigo mismo             2 × 2 + 1 × 1     =  5
     cuánto hay que avanzar            6 / 5             =  1,2
     el perro se pone en               1,2 × (2, 1)      =  (2,4 ; 1,2)
     lo que sobra                      (1,5 ; 3) − (2,4 ; 1,2)  =  (−0,9 ; 1,8)
```

Y ahora la prueba. ¿Lo que sobra es perpendicular al raíl? 2 × (−0,9) + 1 × 1,8 = −1,8 + 1,8 = **0**. El sendero de mis abuelos.

### 1.2 · Ajustar una recta es lo mismo

¿Y esto qué tiene que ver con una recta que pasa entre 200 puntos?

El hueso son **los datos**: las 200 columnas en las que se vio la yema. El raíl es **todo lo que tus mandos pueden conseguir**. Con dos mandos, *a* y *b*, puedes decir muchas cosas, pero no cualquiera: solo rectas. Y los datos no caen justo en ninguna recta. No llegas. Así que te pones lo más cerca que puedas.

Con un mando es un raíl. Con dos, es como el suelo de una habitación, y el hueso es la bombilla del techo. ¿Qué punto del suelo está más cerca de la bombilla? El que está justo debajo, a plomo. La plomada hace ángulo recto con **todas** las direcciones del suelo a la vez.

Y eso es *la mejor solución* cuando no hay ninguna perfecta: aquella en la que **lo que sobra es perpendicular a cada columna de la tabla**. Dicho de otra manera, y esta es la frase buena: **en lo que sobra ya no queda nada que las columnas puedan aprovechar**.

El cuaderno lo comprueba con los balbuceos de P3.2:

| | Error | Sobra · columna del lado | Sobra · columna de unos |
|---|---|---|---|
| La mejor recta | 2,35 px | **0,00** | **0,00** |
| Otra parecida | 2,59 | −388,5 | −200,9 |

La segunda es casi igual de buena. Y sin embargo en su sobra todavía queda algo que aprovechar. Los ceros se ven a la legua.

*(El «Tu turno 1» es una resta: lo que quería, menos lo que consigo. Lo que consigo es `tabla @ mandos`. Los ceros los pone la celda.)*

---

## Parte 2 · Dos líneas

Ahora escribe esa frase con letras. La tabla se llama *A*, los mandos *m*, y los datos *y*. Lo que sobra: *y − A m*. Su producto escalar con cada columna tiene que ser cero. Y hacer el producto escalar con **todas las columnas a la vez** es multiplicar por la **traspuesta**. Lo viste en C3.6: la traspuesta pone las columnas de filas, y cada fila pregunta.

$$
A^T (y - A m) = 0 \qquad \text{y de ahí} \qquad (A^T A)\, m = A^T y
$$

El segundo es el primero, repartiendo y pasando al otro lado. Nada más.

¿Y qué es eso que queda? Un sistema de ecuaciones de los del instituto. Con tantas ecuaciones como mandos. Vamos a hacerlo a mano, que con tres puntos se puede. Las *x* son 1, 2 y 3. Las *y*, 3, 5 y 7. La tabla tiene dos columnas: las *x*, y una de unos, para la altura.

```text
     columna de las x consigo misma      1 + 4 + 9          =  14
     columna de las x con la de unos     1 + 2 + 3          =   6
     columna de unos consigo misma       1 + 1 + 1          =   3
     las x con las y                     1·3 + 2·5 + 3·7    =  34
     los unos con las y                  3 + 5 + 7          =  15

        14 a  +  6 b  =  34
         6 a  +  3 b  =  15
```

De la segunda, *b = 5 − 2a*. Lo metes en la primera: *14a + 30 − 12a = 34*. O sea, *2a = 4*. **a = 2, b = 1.** La recta *2x + 1*. Y es verdad: 3, 5, 7.

Fíjate en lo que ha pasado. Con doscientos datos, las cuentas de la izquierda serían más largas. Pero el sistema seguiría teniendo **dos ecuaciones**. Da igual cuántos datos traigas: se aplastan en cuatro números y dos. Se llama **mínimos cuadrados**, porque de todas las sobras posibles, deja la que tiene la suma de cuadrados más pequeña.

*(El «Tu turno 2» son esas dos líneas en una: `np.linalg.solve(M, v)` encuentra la `m` que cumple `M @ m = v`. Piensa cuál es tu `M` y cuál tu `v`. Los tres puntos de aquí arriba son justo la prueba del corrector.)*

La recta de P3.2, el plano de P3.3 y la calibración de cualquier cámara. **Ni un paso cuesta abajo.** De golpe. (`lstsq` va por un camino más delicado con los decimales, pero busca lo mismo.)

> **La mejor solución deja una sobra perpendicular a todo lo que podías usar.**

---

## Parte 3 · El movimiento invisible

### 3.1 · Cuando sobran motores

En la recta había 200 datos y 2 mandos. Faltaban mandos: **no había** solución perfecta. En el dedo pasa lo contrario. Tres condiciones y cuatro motores. Hay **infinitas**.

Y si hay dos maneras distintas de tener la yema en el mismo sitio, es que se puede ir de una a la otra **sin mover la yema**. Es lo de ayer, el dedo en la mesa y el nudillo subiendo y bajando.

Una combinación de giros que mueve los motores y **no** mueve la yema. Vamos a llamarla el **movimiento invisible**. NumPy la encuentra con una orden, `np.linalg.svd`, que ordena las combinaciones de motores de la que más efecto hace a la que menos. La última es la que buscamos:

```text
     nudillo  0,01      lado  0,00      medio  −0,45      punta  0,90
```

El medio se estira un poco, la punta se dobla el doble, y lo uno tapa lo otro. Por la tabla, la yema se mueve 0,000 milímetros.

### 3.2 · Cinco dedos

Dale muchos pasos pequeños, volviendo a calcular la combinación en cada uno:

![Cinco dedos de lado en posturas muy distintas, todos con la yema en el mismo punto](imagenes/C3.7_el_movimiento_invisible.png)

Cinco dedos distintos, **una sola yema**. Han hecho falta 101 pasos de un grado. El medio ha pasado de 75 a 13, y la punta de 0 a 75. Y la yema se ha desplazado **0,17 milímetros**.

¿Y si en vez de cien pasos de un grado das uno de cien? Lo he probado: la yema se va **2 centímetros**. La tabla caduca. Como siempre.

*(El «Tu turno 3» es un paso: a los ángulos se les suma `cuanto` veces la combinación. Una línea.)*

A esto se le llama **redundancia**. Suena a defecto, y es un regalo. Puedes tocar el botón *y además* esquivar un obstáculo con el codo. Tu brazo tiene siete giros para seis condiciones: tres de sitio y tres de orientación. Por eso, agarrado a un pomo, puedes subir y bajar el codo sin soltarlo. Hazlo ahora. Ese es tu movimiento invisible.

### 3.3 · ¿Y cuál elige lstsq?

Hay infinitas. ¿Cuál te da? **La que menos mueve los motores.** Y mira por qué.

Para retroceder 10 milímetros en esa postura, `lstsq` pide 7,3 al nudillo, −2,0 al medio y −1,1 a la punta. Puesto en una flecha, mide **7,7** grados. Si a eso le sumas 20 grados de movimiento invisible, la yema acaba en el mismo sitio, y la flecha mide **21,4**. Has gastado el triple para nada.

¿Cuándo es lo más corta posible? Cuando no lleva **nada** de movimiento invisible dentro. O sea, cuando es **perpendicular** a él. He hecho el producto escalar: 0,0000. Otra vez el sendero. Otra vez el ángulo recto.

---

## Parte 4 · Un respiro

> **Buen sitio para parar.** El punto más cercano forma un ángulo recto. Escrito con letras, son dos líneas. Si faltan mandos, te quedas lo más cerca que puedes. Si sobran, hay un movimiento que no se ve, y se elige la solución que no lo gasta.
>
> Lo que viene es peligroso. En el buen sentido.

---

## Parte 5 · El latigazo

### 5.1 · El pedal arriba del todo

Súbete a una bici con el pedal **arriba del todo**, en vertical, y aprieta hacia abajo con todas tus fuerzas. No se mueve. Empujas justo en la dirección en la que el pedal **no puede ir**. En cuanto se inclina un poco, ya puedes. Pero en ese punto, nada. Los mecánicos lo llaman punto muerto.

El brazo tiene uno igual. Estíralo del todo hacia una pared. Ahora intenta que la mano avance **un centímetro más**. No hay giro que la lleve. Solo puede ir hacia los lados.

En robótica se llama **singularidad**. Es un nombre de agujero negro, y quiere decir esto: una postura en la que alguna dirección se vuelve imposible.

Justo ahí no pasa nada: no se puede y ya está. Lo peligroso es **cerca**. Cerca sí se puede. Pero hacen falta giros enormes para un movimiento ridículo. Pide siempre lo mismo, 10 milímetros hacia atrás, con el dedo cada vez más estirado:

| Medio y punta, doblados a | `lstsq` pide: nudillo, medio, punta |
|---|---|
| 40 grados | −3, 8, 8 |
| 20 | −13, 17, 19 |
| 10 | −28, 33, 39 |
| 5 | −55, 60, 79 |
| 2 | −112, 109, 185 |
| 1 | −164, 137, **319** |

**Trescientos diecinueve grados** en la punta, para un centímetro. Un robot industrial que obedezca eso da un **latigazo**. Por eso llevan avisos, topes de velocidad y posturas prohibidas. Y por eso no se pone nadie cerca.

### 5.2 · El freno de C3.5

El arreglo ya lo tienes en el bolsillo. Cobrar por la maleta. Queremos acercarnos a lo pedido **y** girar poco:

$$
\text{castigo} = |\text{lo que sobra}|^2 + \text{freno} \times |\text{giros}|^2
$$

Y en las dos líneas de la Parte 2 solo cambia **una cosa**: a $A^T A$ se le suma el freno en la diagonal.

A mano, con una tabla de dos motores: el primero mueve 1 milímetro por grado, y el segundo, 2. Quiero 2 y 5. Con freno 1:

| | Sin freno | Con freno 1 |
|---|---|---|
| Motor 1, que mueve poco | 2 / 1 = **2** | 2 / (1 + 1) = **1** |
| Motor 2, que mueve más | 10 / 4 = **2,5** | 10 / (4 + 1) = **2** |

Mira a quién le duele. Al motor que mueve poco le ha quitado **la mitad**. Al que mueve mucho, solo una quinta parte. El freno castiga sobre todo a **los que mucho giran para poco**. Y eso es exactamente lo que hace un dedo estirado. Por eso le quita el latigazo, y a un dedo doblado casi ni le molesta.

*(El «Tu turno 4» es sumar `freno * np.eye(n)` en el sitio justo de tu `minimos_cuadrados`. `np.eye(n)` es la identidad: unos en la diagonal. Dentro del primer dato del `solve`, y no fuera.)*

![A la izquierda, el giro más grande que se pide según lo doblado que esté el dedo: sin freno se dispara. A la derecha, lo que se queda corto con cada freno: más cuanto más estirado](imagenes/C3.7_el_latigazo_y_el_freno.png)

A la izquierda, la roja se dispara y las otras no. A la derecha, el precio: con el dedo estirado, la que lleva freno se queda corta. Con un freno de 0,1 y el dedo a 1 grado, pide 2 grados en vez de 319. Y de los 10 milímetros no hace ni uno.

### 5.3 · ¿Entonces, no llega?

El cuaderno dice que es un trato justo: mejor llegar tarde que dar un latigazo. Me quedé con la duda de cuánto tarda. Porque «se queda corto» es en **un paso**, y nosotros damos muchos. Con el dedo a 1 grado, y buscando a base de pasos:

| Freno | El giro más grande que pide | Llega en |
|---|---|---|
| Sin freno | **319 grados** | 8 pasos, y acaba con la punta a **325 grados** |
| 0,02 | 23 | 3 pasos |
| 0,1 | 8 | 9 |
| 1 | 1 | 59 |

Sin freno «llega», sí. Con la punta del dedo dada la vuelta entera, atravesándose a sí misma. Con un freno pequeñito, **llega antes** y sin hacer daño a nadie. Primero se despega un poco del punto muerto, y a partir de ahí todo es fácil. Es lo que haces con el pedal: un empujoncito con el pie hasta que se inclina, y luego aprietas.

Así que ni siquiera es un trato. Con el freno justo, el que va despacio en el mal paso llega primero.

Y párate en lo que tienes entre manos. La misma idea sirve para que una **red** no memorice y para que un **robot** no pegue golpes. No es que se parezcan. En matemáticas son **la misma ecuación**. (Otro regalo: con el freno puesto nunca hay infinitas soluciones. Por eso `llegar_mirando` lo llevaba.)

---

## Parte 6 · Por qué tan deprisa

La montaña con niebla también serviría para esto. La cuesta del error, con esta tabla, es *la traspuesta por lo que falta*. Le das un paso en esa dirección, y otro, y otro. Compara:

![Lo que falta según los pasos dados. Cuesta abajo necesita más de cien. Con la tabla y freno, menos de diez. Con la tabla sola, tres](imagenes/C3.7_cuatro_pasos_o_cientos.png)

| | Baja de una décima en |
|---|---|
| Cuesta abajo | **171** pasos |
| Con la tabla y freno 0,1 | 8 |
| Con la tabla, sin freno | **3** |

Le preguntas a uno del pueblo cómo se llega a la fuente. El primero te dice «**por allí**», y señala. Andas un poco, vuelves a preguntar, y otra vez «por allí». El segundo te dice «por allí, **trescientos metros**». El que baja la cuesta solo tiene al primero.

Y encima tiene que adivinar el tamaño del paso. Con 0,3 llega. He probado con 0,45, y no solo no llega: acaba a 53 milímetros, dando tumbos. El cañón de C3.3.

La tabla además corrige que unos motores manden más que otros. Es *normalizar*, como en C3.3, pero perfecto y en cada paso.

*(El «Tu turno 5» es el paso cuesta abajo: los ángulos, más `paso` por la traspuesta por lo que falta. Con un **más**, y no con el menos de P3.3. Aquí «lo que falta» ya apunta hacia donde hay que ir.)*

**¿Y por qué no se entrenan así las redes?** Porque $A^T A$ tiene una fila y una columna por cada mando. Con 4 motores, dieciséis números. Con los 515 de tu red, 265 225. ¿Y con mil millones? Un uno con dieciocho ceros. A cuatro bytes cada uno, harían falta **cuatro millones de discos** de un tera. Para guardar una sola tabla. Que hay que volver a hacer en cada paso. (El cuaderno dice que no cabe en todos los ordenadores del mundo. Caber, cabría. Pero ya me entiendes.)

> **Pocos mandos: mínimos cuadrados. Muchos: cuesta abajo.**

---

## Parte 7 · Lo que un ojo no puede ver

En P3.7, la mano que se mira tenía **dos** condiciones, columna y fila, y cuatro motores. Cuatro menos dos: hay **dos** movimientos invisibles. Los buscamos, y damos diez grados por cada uno:

| | En la foto se mueve | En el espacio |
|---|---|---|
| El primero | 0,5 píxeles | **5,4 mm** |
| El segundo | 0,1 | 2,9 mm |

En la foto, nada. En el espacio, medio centímetro. ¿Hacia dónde ha ido la yema, que el ojo no la ve moverse?

![Vista de lado: el ojo, su línea de visión, y dos dedos en posturas distintas con la yema sobre esa misma línea, una más lejos que otra](imagenes/C3.7_la_linea_de_vision.png)

(Aquí he exagerado el movimiento el triple, para que se note.)

**Por su propia línea de visión.** Se ha alejado del ojo, sin salirse de la recta. Lo he medido: de los 5,44 milímetros, 5,44 van justo por ahí. Es el tren que viene de frente. Y ahora entiendes la columna de ceros del nudillo, de la carta de ayer.

Lo que un solo ojo no ve, que en P2.4 y C2.4 aprendiste con guiños y con la caja de zapatos, aquí sale de una tabla de números, sin haberlo ido a buscar. **La profundidad es un movimiento invisible.**

Para arreglarlo hace falta una condición más. Otro ojo. O el tacto. O un modelo del cuerpo. La mano ya tiene el tercero.

---

## Parte 8 · Los tropiezos de siempre

| El error | Qué pasa | Cómo es |
|---|---|---|
| Obedecer a `lstsq` cerca de una singularidad | Un latigazo | Freno, y un tope de grados por paso |
| Freno enorme «por seguridad» | Tarda una eternidad | El más pequeño que evite los latigazos |
| `np.linalg.inv(tabla)` | Error: la tabla no es cuadrada | Mínimos cuadrados |
| Medir la tabla una vez | Vale cerca, y miente lejos | Volver a medirla |
| Olvidar la columna de unos al ajustar una recta | La recta pasa por el cero a la fuerza | `np.column_stack([x, np.ones(len(x))])` |

---

## Parte 9 · Lo que está simplificado

- **Los límites de los motores** los hemos puesto recortando: decido, y si me paso, corto. Hay métodos que los tienen en cuenta al decidir, y van mejor cuando estás cerca del tope.
- **El freno** ha sido un número fijo. Los robots buenos lo suben solo cuando se acercan a una singularidad, y lo sueltan al alejarse.
- **La orientación** de la yema no la hemos pedido. Solo el sitio. Con ella son seis condiciones, y llega en la etapa 7.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques anteriores son los de P3.7. Lo nuevo está en el bloque P.

| Orden | Qué hace |
|---|---|
| `tabla_de_efectos(funcion, angulos)` | La de P3.7, con un paso de una centésima de grado |
| `articulaciones(angulos)` | Dónde están los puntos del dedo, vistos de lado, para dibujarlo |

| En las celdas | Qué es |
|---|---|
| `np.linalg.solve(M, v)` | Resuelve un sistema de ecuaciones |
| `np.linalg.svd(T)[2][-1]` | De la tabla, la combinación de motores con menos efecto. La última de la lista |
| `np.geomspace(1, 60, 40)` | 40 números de 1 a 60, cada uno el anterior por lo mismo. Las teclas del piano |
| `1e-9` | 0,000000001. Un freno que es como no llevar |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Mínimos cuadrados | Encontrar los mandos que dejan la sobra más pequeña. El sendero |
| Redundancia | Tener más motores que condiciones |
| Singularidad | Postura en la que alguna dirección se vuelve imposible. El pedal arriba |
| Mínimos cuadrados amortiguados | Con freno para los giros |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro |
| 2. El punto más cercano forma un ángulo recto | Parte 1 |
| 3. Dos líneas | Parte 2 |
| 4. Cuando sobran soluciones | Partes 3 y 4 |
| 5. El dedo estirado | Parte 5 |
| 6. ¿Por qué tan deprisa? | Parte 6 |
| 7. Lo que ve la mano | Parte 7 |
| 8 y 9. Errores típicos y simplificado | Partes 8 y 9 |
| 10 y 11. Por dentro y palabras | Partes 10 y 11 |

Hora y tres cuartos, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un sendero en un trigal. Nadie lo midió. Llega a la carretera en ángulo recto.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Todo lo que la mano ha visto hasta hoy lo ha visto gracias a cuatro pegatinas de colores. En la carta de P3.8 se las quitamos. Tendrá que aprender a reconocer **la forma de un dedo**, como tú. Y para eso aprenderá a mirar por una ventanita muy pequeña, que se pasea por toda la foto. Si hoy se te atraganta algo, será el sistema de ecuaciones de la Parte 2. Hazlo con otros tres puntos que estén en una recta que tú elijas. Cuando te salgan los números que habías pensado, vas a sonreír.
