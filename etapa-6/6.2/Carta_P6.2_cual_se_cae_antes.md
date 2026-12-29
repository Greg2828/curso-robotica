# Carta del cuaderno P6.2

## La baca del coche

*Para leer antes de abrir `P6.2_cual_se_cae_antes.ipynb`. Va después de la carta de C6.1.*

---

Querido nieto:

Mi padre tardaba una hora en cargar la baca.

Las maletas, el colchón, la bici de mi hermano. Todo atado con cuerdas. Y cuando por fin parecía que nos íbamos, empezaba lo suyo. Agarraba el bulto con las dos manos y lo **zarandeaba**. Hacia delante. Hacia atrás. De lado. Hacia arriba. De las cuatro esquinas. Mi madre, dentro del coche, miraba el reloj.

—¡Si no se mueve, hombre!

—Ahora no. Ahora estamos **parados**.

El vecino del tercero lo hacía de otra manera. Daba tres vueltas de cuerda, ponía un pie en la puerta y tiraba hasta ponerse morado. «A más apretado, menos se cae». Y arrancaba.

Mi padre tenía teoría. El vecino tenía brazos. ¿Quién perdía más maletas?

Hoy vamos a contarlas. Con agarres en vez de bacas. Y te aviso de que el final no es el que a mí me habría gustado.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C6.1:** para que algo esté quieto, las fuerzas suman cero **y** los pares suman cero.
>
> **De P4.4:** un dedo resbala cuando su fuerza se tumba más que el ángulo de su roce.
>
> **De P5.5:** un método listo se compara siempre con lo más tonto que funcione.

---

## Parte 1 · El muro

Dos manos sostienen el mismo cubo, boca abajo. Las fotos se parecen. Le das un golpecito a cada una. Una ni se entera. A la otra se le cae.

En el portal de casa, todas las bacas están bien atadas.

> **¿Se podía saber antes del golpe?**

Es una de las preguntas más viejas de la robótica. Y tiene respuesta de libro. Vamos a ver si es buena.

---

## Parte 2 · La mesa de tortura

### 2.1 · Zarandear

Lo primero es saber **la verdad**. ¿Cuánto aguanta cada agarre, sin teorías?

`coleccion` prueba 256 posturas muy distintas y guarda las que sostienen el cubo boca abajo, hasta 40. Ninguna se ha entrenado. Todas lo sujetan. Todas las bacas, atadas.

`torturar` hace lo de mi padre. Coge cada una y empuja el cubo, cada vez más fuerte, en **14 direcciones**: las seis caras y las ocho esquinas. Y apunta con cuántos newtons se escapa.

Salen 14 números por agarre. ¿Cómo se queda uno con uno solo?

### 2.2 · El eslabón

La cadena no vale lo que su eslabón medio. Vale lo que el **peor**. Una baca que aguanta los baches, los frenazos y las curvas a la derecha, pero no las curvas a la izquierda, pierde la maleta en la primera curva a la izquierda.

```text
            dir. 1   dir. 2   dir. 3      vale
agarre A      9        2        8           2
agarre B      5        5        6           5
```

El A tiene de media más. El B es mejor.

*(El «Tu turno 1» es el menor de cada fila: `aguantes.min(axis=1)`. Con `axis=1` se recorre la fila.)*

### 2.3 · Lo que sale

El cubo pesa 0,6 newtons. Los 40 lo sostienen. Pero al peor lo tumba un empujón de **1,3** newtons. Y al mejor le hacen falta **11**.

![Los dos agarres, vistos por el ojo de la mano y desde fuera, y los conos de cada sitio donde tocan. El primero toca el cubo en dos sitios, con la palma y un dedo. El segundo, en cinco: la palma, tres sitios del índice y el anular](imagenes/P6.2_dos_agarres.png)

El agarre 1 lo sujeta entre un dedo y la palma. Míralo bien. Está sujeto, sí. Como está sujeto un paraguas en un paragüero.

Ocho veces más aguanta uno que otro. Y en el portal, iguales.

---

## Parte 3 · Primero, la tontería

### 3.1 · El vecino

Antes de sacar la teoría, la idea más simple posible. La del vecino. El que **más aprieta** se cae menos.

Se suman los newtons de los dedos. La palma no cuenta, que ella solo recibe.

### 3.2 · ¿Cómo se sabe si una nota acierta?

Con **parejas**. Coges dos agarres. La nota dice cuál es mejor. La mesa de tortura, también. ¿Coinciden? Acierto.

```text
la nota:       A saca 3, B saca 1    → gana A
la tortura:    A aguanta 9, B, 5     → gana A      acierto
```

Tirando una moneda acertarías 50 de cada 100. Ese es el suelo.

Solo se cuentan las parejas **claras**, las que se llevan más de 3 newtons. Preguntar cuál de dos gemelos es más alto no enseña nada.

*(El «Tu turno 2» es una comparación de comparaciones: `(nota_a > nota_b) == (vale_a > vale_b)`. Los dos paréntesis dan sí o no. El `==` pregunta si dicen **lo mismo**. Que los dos digan que no también es acertar.)*

A mí, la tontería me acertó **85 de cada 100**.

El cuaderno te dice que te apuntes el número. Hazlo de verdad, con lápiz. Es el listón de los libros.

---

## Parte 4 · Los conos

### 4.1 · Lo que puede un dedo

Ahora, la teoría. ¿Qué puede hacer un dedo que toca el cubo?

Empujar de frente. Y un poco **de lado**, por el roce. Pero solo un poco: si se tumba demasiado, resbala. Todas las fuerzas que puede hacer sin resbalar forman un **cono**, con la punta en el sitio del toque. Un cucurucho.

### 4.2 · Una tienda de campaña

Un cono tiene infinitas direcciones, y con infinitas no se echan cuentas. Así que se cambia por algo parecido y con esquinas. Una **pirámide de ocho aristas**. Una tienda de campaña con ocho palos.

Lo bueno de los palos es que se **mezclan**. Un poco de este y un poco de aquel, y sale cualquier fuerza de dentro de la tienda. Con ocho números, uno por palo, lo dices todo.

Cada arista es la flecha de frente más un trozo hacia un lado:

```text
de frente:       (0, 0, 1)
hacia un lado:   (1, 0, 0), y el roce es 0,8
la arista:       (0, 0, 1) + 0,8 · (1, 0, 0) = (0,8, 0, 1)
```

*(El «Tu turno 3» es esa suma: `normal + ROCE * lado`. El cuaderno la repite ocho veces, dando la vuelta.)*

Vuelve a la figura. Cada manojo de rayas es un toque. Todas apuntan hacia **dentro** del cubo. Los dedos empujan. Nunca tiran.

Mira el cubo de arriba a la derecha y pregúntate: ¿hacia dónde se podría escapar sin que nadie lo empuje de vuelta?

> **Buen sitio para parar.** Sabemos la verdad, porque los hemos zarandeado. Sabemos cuánto acierta el que solo mira lo que aprietan. Y tenemos los conos: lo que cada dedo puede hacer sin resbalar.

---

## Parte 5 · ¿Se puede compensar?

### 5.1 · Pagar justo

Llega un empujón. Para que el cubo no se mueva, entre todos los dedos tienen que hacer **justo lo contrario**. ¿Pueden?

Es como pagar justo con las monedas que llevas. Tienes que llegar a un precio exacto. Y hay normas:

- **El total, clavado.** Las fuerzas de los dedos, más el peso, más el empujón: cero. Y los pares, también.
- **No hay monedas negativas.** Cada arista cuenta de cero para arriba, porque un dedo no puede tirar.
- **No puedes poner más de lo que llevas.** Ningún toque hace más fuerza que la que hace ahora.

Buscar la mejor mezcla que cumple una lista así se llama **programación lineal**. Es de los años cuarenta, y con ella se repartían víveres y barcos. La resuelve `linprog`, al momento. Tú solo le dices las normas.

### 5.2 · A mano

Lo contrario, primero. El peso, boca abajo, tira hacia fuera de la palma: (0, 0, 0,6). Llega un empujón de 2 hacia delante: (2, 0, 0). Los dedos tienen que sumar:

$$-(\text{peso} + \text{empujón}) = (-2,\ 0,\ -0{,}6)$$

*(El «Tu turno 4» es ese signo menos, delante de todo. Si se te olvida, todas las notas salen cero.)*

Y ahora, un caso que se hace de cabeza. Dos dedos, uno a cada lado, apretando con 4 newtons los dos. Empujas el cubo hacia la **derecha**. ¿Cuánto aguantan?

```text
sin empujón:    izquierdo 4 →   ← 4 derecho       empate
empujas 1:      izquierdo 3 →   ← 4 derecho       aguanta
empujas 4:      izquierdo 0 →   ← 4 derecho       aguanta, justo
empujas 5:      el izquierdo tendría que TIRAR.   No puede
```

Aguantan 4. Lo que aprietan.

Dos sorpresas en un ejemplo tan bobo. Una: compensar no es apretar más. Es que un dedo **afloja** y el otro no. Y dos: el que más aprieta, más aguanta. Mira por dónde. El vecino estaba **dentro** de la teoría de mi padre.

### 5.3 · Sostener y sujetar

Ahora quítale la tercera norma. Todas las monedas que quieras. Si a los dedos les sobrara la fuerza, ¿podrían compensar un empujón **desde cualquier lado**?

Si sí, el agarre tiene **cierre de fuerza**. Lo tienen 19 de los 40. Y aguantan más: 5,7 newtons en su peor lado, contra 3,7 los otros.

Pero lo que quiero que te lleves es lo otro. Los 21 restantes **también** tenían el cubo cogido.

> **Sostener es compensar un solo empujón, el del peso. Sujetar es compensarlos todos.**

La baca, en el portal, se sostiene. En la carretera hay que sujetarla.

### 5.4 · La nota

Para cada agarre y cada una de las 14 direcciones, la cuenta dice cuántos newtons podría compensar. La nota de los libros es la **media** de las 14.

*(El «Tu turno 5» es `compensan.mean(axis=1)`.)*

Un momento. ¿La media? ¿No habíamos quedado en que vale el eslabón **peor**? Me lo pregunté, y lo probé en siete colecciones. Con la media acierta 82. Con el peor, 80. ¿Por qué no gana? Porque a esta cuenta le salen ceros por todas partes. El peor lado es cero en casi todos los agarres, y con todos a cero no hay quien los ordene.

---

## Parte 6 · Quién perdía más maletas

### 6.1 · El recuento

| Nota | Aciertos de cada 100 parejas claras |
|---|---|
| Una moneda | 56 |
| Cuántas piezas tocan | 79 |
| **El que más aprieta** (el vecino) | **85** |
| **La de los libros** (mi padre) | **83** |

La teoría funciona. Con papel y lápiz se adivina qué mano soltará el cubo. Más de 80 de cada 100.

Y el vecino, sin papel ni lápiz, **igual o mejor**.

![Dos nubes de puntos. A la izquierda, lo que aguanta cada agarre según lo que aprietan los dedos. A la derecha, según la nota de los libros. Las dos suben, y en la de los libros hay una columna de puntos amontonada en el cero](imagenes/P6.2_la_tonteria_y_los_libros.png)

Por si era cosa de esa colección, lo repetí con otras siete. De media, el vecino **86** y los libros **82**. Ganó el vecino en cinco de siete.

El cuaderno lo dice muy bien. Quien publicara solo la última línea de la tabla no mentiría. Pero **engañaría**.

Las dos notas, además, se parecen mucho: su correlación es de 0,92. Ya sabes por qué. En el ejemplo de los dos dedos eran la misma.

### 6.2 · ¿Para qué tanta cuenta?

El cuaderno da dos razones.

**La primera.** Si dos agarres aprietan **igual**, el vecino no sabe qué decir. Los conos, sí. En C6.2 lo verás clarísimo: dos dedos, la misma fuerza, dos sitios. En uno aguanta y en el otro sale disparado.

Me pareció tan razonable que quise verlo aquí. Cogí solo las parejas que aprietan casi lo mismo, con menos de una cuarta parte de diferencia. En siete colecciones salen 163:

| | Aciertos de cada 100 |
|---|---|
| El vecino | 53 |
| Los libros | 58 |

Una moneda, y otra moneda un poquito cargada. Con **esta** mano, que toca el cubo por varios sitios a la vez, a la nota de los libros también le cuesta desempatar. La razón vale para dos dedos limpios. Para una mano entera, de momento, poco.

**La segunda razón** sí me convence. Para saber cuánto aprieta un agarre hay que haberlo **hecho**. Para poner conos, basta con saber dónde tocarían los dedos. Se hace con la imaginación, antes de mover nada. El cuaderno lo midió: poniéndoles a todos 10 newtons, sin mirar lo que aprietan, acierta unas 79. A mí me salió 78.

El vecino necesita tirar de la cuerda para saber. Mi padre lo sabía mirando los nudos.

> **Compara siempre con la tontería. Y si gana ella, pregúntate en qué casos no puede ganar.**

---

## Parte 7 · Lo que ve la mano

¿Y con una **foto**? Un agarre que envuelve bien el cubo lo tapa. Pongamos la nota más vaga del mundo: cuánto azul **no** se ve.

Acierta 73 de cada 100.

No está mal, para contar píxeles. Pero no llega a la piel. En la foto no sale lo que **aprieta** un dedo. Uno que toca y uno que estruja son la misma foto.

Lo repetiremos toda la etapa. El ojo sabe **dónde**. La piel sabe **cuánto**.

---

## Parte 8 · La mente del robot

### 8.1 · Por dónde cree que se irá

La nota no es un número suelto. Lleva dentro **por dónde** cree que se escapará el cubo. Un número por dirección. Aquí está un agarre del montón, contra lo que pasó en la mesa:

![Un agarre, dirección a dirección. En azul, lo que aguantó de verdad: entre 5 y 15 newtons. En gris, lo que decía la cuenta: cero o casi cero en todas](imagenes/P6.2_por_donde_se_escapa.png)

**Se queda cortísima.** En los 40 agarres, la cuenta dice «cero o casi» en 44 de cada 100 casillas. De verdad, en **ninguna**.

¿Por qué? Porque imagina una mano de **piedra**. Cada dedo hace la fuerza que hacía, y ni una más. La de verdad tiene **muelle**. Empujas el cubo contra un dedo, el motor nota que lo apartan, y empuja más. Es la diferencia entre atar la maleta con cuerda y atarla con **pulpos**, esas gomas con gancho. La cuerda, si se afloja, se aflojó. El pulpo va detrás.

**Y no acierta por dónde.** Le pregunté a cada agarre por qué lado iba a fallar. Acertó en 7 de 40.

La nota sabe decir cuál es mejor entre dos agarres muy distintos. No sabe por qué lado fallará uno. Hay que saber lo que una nota sabe, **y lo que no**.

### 8.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | La mano, nada nuevo. La cuenta sabe comparar agarres sin probarlos |
| ¿Qué cree que pasará? | Que el cubo se escapará mucho antes de lo que se escapa |
| ¿De qué duda? | De nada, y ese es su defecto. Da el número y ya está |
| ¿Qué mira? | Dónde toca cada dedo, hacia dónde y con cuánta fuerza |
| ¿Dónde lo tiene guardado? | En ningún sitio. Lo calcula cada vez |

---

## Parte 9 · Dónde está hoy el aprendizaje

Hoy la mano **no ha aprendido nada**. Has aprendido tú. A juzgar sin probar.

Le hará falta. En la etapa 7 imaginará cientos de agarres para un objeto que ve por primera vez. No podrá probarlos todos. Necesita una nota.

**¿Y una persona?** Cuando coges una taza ajena no la zarandeas en catorce direcciones. La miras, y ya sabes por dónde. Eso sale de miles de tazas. La nota calculada es una manera de empezar **sin haber cogido ninguna**.

**Dónde falla la comparación.** Tú, además, corriges. Notas que se te va, y aprietas. Los agarres de hoy no corrigen nada. Aprietan lo que aprietan, y que sea lo que Dios quiera.

---

## Parte 10 · El hito

**La nota predice cuáles se caen.** Dos colecciones nuevas, con agarres que no has visto. Se piden dos cosas:

- Que acierte **75 de cada 100** parejas claras.
- Que los **cinco mejores** según la nota aguanten, de verdad, vez y media lo que los demás.

Al cuaderno le salen 82 y 85, y sus cinco elegidos aguantan **el doble**. Hay una comprobación antes: que lo que hacen los dedos, más el peso, más el empujón, sume cero. Caza el signo cambiado.

| Línea | Cómo leerla |
|---|---|
| `linprog(..., A_ub, b_ub, A_eq, b_eq)` | Busca números que cumplan unas sumas **clavadas** (`eq`, de *equal*) y otras con **tope** (`ub`, de *upper bound*), y que hagan lo mayor posible lo que le pidas |
| `np.cross(sitio, fuerza)` | El par en el espacio: tres números |
| `np.delete(valen, elegidos)` | Todos, menos esos |
| `{toque.pieza for toque in …}` | Un conjunto. Cada pieza sale una sola vez, aunque toque tres |

---

## Parte 11 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `coleccion(semilla)` | Prueba 256 posturas y devuelve las que sostienen el cubo (40 como mucho) |
| `torturar(agarres)` | Empuja cada cubo en 14 direcciones, de 0 a 15 newtons en un segundo |
| `toques_de(fisica, ordenes)` | Cada sitio donde la mano toca el cubo: `sitio`, `normal` (hacia dónde mira la cara), `aprieta` y `pieza` |

| Qué ves | Qué pasa |
|---|---|
| Todas las notas salen cero | El signo. Es lo **contrario** de lo que empuja |
| Acierta menos de 50 | Tu comparación está al revés |
| Tarda | Son 560 repartos de monedas por colección. Unos segundos |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Cono de roce | Todas las fuerzas que un toque puede hacer sin resbalar |
| Cierre de fuerza | Cuando los toques pueden compensar un empujón desde cualquier lado. *Force closure* |
| Programación lineal | Buscar la mejor mezcla que cumple una lista de condiciones |
| Calidad de un agarre | Una nota calculada, sin probarlo |

Empujar hasta que se caiga vuelve en 6.3, para entrenar. La nota, en 7.3 y 7.5, para elegir por dónde coger. Lo de compararse con el vecino, siempre.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La mesa de tortura | Partes 1 y 2 |
| 3. Primero, la tontería | Parte 3 |
| 4. Los conos | Parte 4 |
| 5. ¿Se puede compensar? | Parte 5 y 6.1 |
| 6. ¿Y para qué tanta cuenta? | 6.2 |
| 7. Lo que ve la mano | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 6.2 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11 y 12 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un hombre zarandeando una maleta en la baca de un coche parado, y su mujer mirando el reloj.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** ¿Quién perdía más maletas? Mi padre, ninguna. El vecino, una, en veinte años, y fue la de su suegra. En la carta de C6.2 hay un concurso de pepitas de sandía y una regla que se comprueba con una regla. Si hoy algo se te resiste, será lo de compensar. Vuelve al ejemplo de los dos dedos, el de 4 newtons, y hazlo con tus manos y un libro. Que alguien te lo empuje. Fíjate en qué mano afloja.
