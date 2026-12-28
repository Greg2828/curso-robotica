# Carta del cuaderno C1.1

## La flecha que estaba quieta

*Para leer antes de abrir `C1.1_velocidad_y_derivada.ipynb`. Va después de la carta de P1.1.*

---

Querido nieto:

Hace casi dos mil quinientos años, un griego que se llamaba Zenón se puso a pensar en una flecha y no dejó dormir a nadie.

Decía así. Mira la flecha mientras vuela. Escoge **un instante**, uno solo. En ese instante, la flecha ocupa un sitio y nada más que ese. No se está moviendo: para moverse hace falta tiempo, y en un instante no lo hay. O sea que en ese instante está quieta. ¿Y en el siguiente? También. ¿Y en el otro? También. Si en todos los instantes está quieta… ¿cuándo se mueve?

Tú sabes que la flecha llega. Zenón también lo sabía. El caso es decir **dónde está la trampa**. Y tardamos más de veinte siglos.

La respuesta se llama **derivada**. Es de las mejores ideas que ha tenido nadie, y te prometo que cabe en el dibujo de un cuadrado. En el colegio la enseñan con reglas para memorizar. Aquí vamos a mirarla hasta que sea evidente.

Una hora y cuarto. La parada está al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C0.5:** la pendiente es lo que cambia la salida por cada paso de la entrada, subida entre avance. Una curva suave, mirada de cerca, parece una recta. Y buscar la mejor recta era bajar al fondo de un valle.
>
> **De P1.1:** la media de un tramo no es la velocidad de ahora. Con el sensor, cuanto más juntas las dos medidas, mejor. Con la cámara, ni muy juntas ni muy separadas: 20 milésimas.
>
> **De Py0.3:** una función se puede prestar, sin paréntesis, como quien presta una ficha.

---

## Parte 1 · El muro

El simulador dice que a los 0,2 segundos el cubo va a −1,96 metros por segundo. Justo a los 0,2. En ese instante.

Con lo que sabes hasta hoy, una velocidad es *lo que ha avanzado entre lo que ha tardado*. Hacen falta dos puntos y un rato entre ellos. Y ahí no hay rato.

El cuaderno empieza con cuatro dibujos. La curva es la altura del cubo. Uno de los puntos está siempre en 0,2. El otro se le va acercando. La recta pasa por los dos:

![Cuatro gráficas de la caída con una recta que pasa por dos puntos cada vez más juntos. La pendiente va cambiando de −2,94 a −2,45, −2,20 y −2,01](imagenes/C1.1_acercarse.png)

En el primero, la recta **corta** la curva, como un cuchillo. En el último, con los puntos casi pegados, la **acaricia**: tiene la misma inclinación que la curva en ese sitio.

Y mira los números, que son las pendientes, es decir, las velocidades: −2,94, −2,45, −2,20, −2,01. Cada vez cambian menos. Van hacia algún lado.

> **¿Hacia dónde van? ¿Y se puede llegar?**

---

## Parte 2 · Una caída cabe en una línea

### 2.1 · El secreto de Galileo

En la foto estroboscópica te dejé a medias. Entre cubo y cubo, en cada décima de segundo, bajaba esto:

> 5,0 · 14,8 · 24,6 · 34,4 centímetros

Divide todos entre el primero. Salen **1, 3, 4,9 y 6,9**. Casi clavados: **1, 3, 5, 7**. Los números impares.

Hace unos cuatrocientos años, Galileo encontró esta misma lista. No tenía cámara ni cronómetro decente. Hizo rodar bolas por una rampa, donde todo va más despacio, y midió con paciencia. Imagínate la cara que puso. Las cosas caen **contando impares**.

¿Y cuánto ha bajado en total? Hay que ir sumándolos:

```text
 tras 1 décima:   1                 =  1  =  1 · 1
 tras 2 décimas:  1 + 3             =  4  =  2 · 2
 tras 3 décimas:  1 + 3 + 5         =  9  =  3 · 3
 tras 4 décimas:  1 + 3 + 5 + 7     = 16  =  4 · 4
```

Salen los cuadrados. Siempre. ¿Por casualidad? El cuaderno te lo enseña y sigue adelante. A mí me gustaría que lo vieras:

![Un cuadrado de cuatro por cuatro hecho de capas en forma de L: una casilla, luego tres, luego cinco y luego siete](imagenes/C1.1_los_impares.png)

Una casilla. Para hacer un cuadrado de 2 por 2, le pones alrededor una L de **3**. Para el de 3 por 3, otra L de **5**. Para el de 4 por 4, de **7**. Cada L tiene dos casillas más que la anterior, una por cada brazo. Los impares **son** las capas de los cuadrados.

Quédate con la forma de esa L: dos brazos y una esquina. Va a volver, y será la clave de todo.

### 2.2 · El número que falta

O sea, que lo que cae va con el **cuadrado** del tiempo. En el doble de tiempo no cae el doble: cae **cuatro** veces más. En el triple, nueve.

> lo que cae = *algún número* × tiempo²

¿Qué número? Divide lo que ha caído entre el tiempo al cuadrado, y sale 5,00, 4,95, 4,94, 4,93. Siempre lo mismo, unos **4,9**. (Un pelín de más, porque el simulador va a pasitos y se adelanta una pizca. En el tema 1.2 verás por qué.)

Y como lo soltamos desde un metro:

$$\text{altura} = 1 - 4{,}9 \cdot t^2$$

Léelo: «empieza en 1, y le vas quitando 4,9 por el tiempo al cuadrado». El cuaderno la compara con el simulador en cinco momentos y se separan 5 milímetros como mucho.

Párate un segundo. Todas las páginas de aquel diario, 221 páginas, en **una línea**. Entender algo es decirlo con menos.

---

## Parte 3 · La velocidad de un tramo

En una gráfica de altura y tiempo, la pendiente entre dos puntos son metros entre segundos. Una velocidad. Así que puedes leer el movimiento en la forma de la línea:

| En la gráfica | En el mundo |
|---|---|
| Muy empinada | Va deprisa |
| Plana | Está quieto |
| Cuesta abajo | Baja |
| Una recta | Va siempre a la misma velocidad |

Los físicos usan metros por segundo. Tu coche, kilómetros por hora. ¿Cómo se pasa de uno a otro? Quien hace un metro cada segundo, en una hora, que son 3600 segundos, hace 3600 metros: 3,6 kilómetros. Un metro por segundo son **3,6 kilómetros por hora**.

*(El «Tu turno 1» es la velocidad media de toda la caída en kilómetros por hora: de 1 metro a 0,05 en 0,44 segundos. Te saldrá la de alguien que corre sin prisa. Y al llegar va justo al doble, a unos 15. No es casualidad: empieza en cero y crece siempre igual, así que la media está a mitad de camino entre el principio y el final.)*

---

## Parte 4 · La velocidad de un instante

### 4.1 · Cero entre cero

Vamos de cabeza al problema. Los dos puntos, en el mismo sitio. Avance: cero. Tiempo: cero.

```text
(altura(0.2) - altura(0.2)) / 0     →  ZeroDivisionError
```

Python se niega, y **tiene razón**. «¿Cuánto toca a cada uno si repartes cero entre nadie?». No es una pregunta difícil: no es una pregunta. En el dibujo se ve igual de claro. Por dos puntos pasa una recta. Por **uno** pasan todas las que quieras, con cualquier inclinación.

Aquí es donde se quedó Zenón. Miró un instante solo, no encontró movimiento, y concluyó que no lo hay.

### 4.2 · Acercarse sin llegar

El truco es negarse a caer en la trampa. **Nunca poner cero.** Coger un trocito de tiempo pequeño, hacer la cuenta y mirar qué sale. Luego uno más pequeño. Y otro.

A ese trocito se le llama $h$. Un punto está en $x$, y el otro, un poco después, en $x + h$:

$$\frac{f(x + h) - f(x)}{h}$$

No te asustes, que la conoces. Arriba, después menos antes. Abajo, lo que ha pasado entre medias. La $f$ es la máquina de refrescos: puede ser la altura del cubo o la fila de la yema.

*(El «Tu turno 2» es escribirla en Python. Recibe una función prestada, `f`, el punto `x` y el trocito `h`. Ojo con los paréntesis: la raya de la fracción agrupa toda la resta.)*

Y ahora, a acercarse a 0,2 segundos:

| $h$ | Velocidad |
|---|---|
| 0,2 | −2,94000 |
| 0,1 | −2,45000 |
| 0,01 | −2,00900 |
| 0,001 | −1,96490 |
| 0,0001 | −1,96049 |
| 0,00001 | −1,96005 |

¿Ves hacia dónde va? Mira las cifras, cómo se van **quedando quietas** de izquierda a derecha. Primero el 1. Luego el 9. Luego el 6. No hace falta llegar para saber adónde se dirige: **−1,96**.

Es como acercarte a una pared recorriendo cada vez la mitad de lo que te falta. Nunca la tocas. Pero si alguien te pregunta dónde está la pared, lo sabes perfectamente.

A ese sitio al que se acerca una cuenta, sin necesidad de llegar, se le llama **límite**. Y ya podemos decir la frase:

> **La derivada de una función en un punto es el número al que se acerca su pendiente cuando los dos puntos se juntan.**

### 4.3 · Lo que habría que haberle dicho a Zenón

«Ir a 1,96 metros por segundo **en un instante**» no significa que en ese instante recorra algo. Zenón tenía razón en eso. Significa esto otro: coge un trocito de tiempo alrededor de ese instante, tan pequeño como quieras, y en ese trocito irá prácticamente a 1,96. Más pequeño el trocito, más exacto.

La velocidad de un instante no es algo que ocurra **dentro** del instante. Es algo que dice cómo se lleva ese instante **con sus vecinos**. Por eso una sola foto no la tiene, y dos sí. Lo descubriste en P1.1 con el tren del andén, y es la misma idea. La trampa de la flecha era mirar los instantes de uno en uno.

¿Y qué dice el simulador? `qvel`, a los 0,2 segundos: −1,962. El mismo número.

O sea, que las dos cajas de MuJoCo no son dos datos sueltos. **`qvel` es la derivada de `qpos`.** Una dice dónde está. La otra, a qué ritmo cambia la primera.

---

## Parte 5 · Un respiro

> **La derivada es la rapidez con la que algo cambia, medida en un instante. En una gráfica, es la inclinación de la curva en ese punto.**

> **Buen sitio para parar.** Hasta aquí, el ordenador ha tenido que acercarse a tientas. Lo que viene es encontrar ese número **sin acercarse**, con un lápiz.

---

## Parte 6 · Un cuadrado que crece

### 6.1 · Dos tiras y una esquinita

Tienes un cuadrado de lado $x$. Su área es $x$ por $x$, $x^2$. Le alargas el lado un poquito, $h$. ¿Cuánta área gana?

![Un cuadrado al que se le alarga el lado. Gana dos tiras azules y una esquinita naranja. Al hacer h más pequeño, las tiras adelgazan, y la esquinita casi desaparece](imagenes/C1.1_el_cuadrado_que_crece.png)

Gana la L. La misma de los impares: **dos tiras y una esquinita**. Cada tira mide $x$ de largo y $h$ de ancho, $x \cdot h$. La esquinita, $h$ por $h$. Total:

> lo que ha ganado = 2·$x$·$h$ + $h$·$h$

Ahora, la pendiente: lo que ha ganado, entre $h$. Hay una $h$ en cada tira y dos en la esquinita. Divides, y se va una de cada sitio:

$$\frac{2xh + h^2}{h} = 2x + h$$

Y **ahora** haz $h$ pequeñísimo. ¿Qué queda? $2x$.

¿Has visto lo que ha pasado? El cero entre cero **no ha aparecido**. Al dividir antes de encoger, la $h$ de abajo se ha ido. Ya no hay nada que se rompa.

> **La derivada de $x^2$ es $2x$.**

En el cole te hacen aprendértelo. Míralo en el dibujo y no lo olvidarás. Fíjate en los tres cuadros. Cuando $h$ baja a la mitad, las tiras bajan a la mitad. Pero la esquinita adelgaza **a lo ancho y a lo alto**, y baja a la cuarta parte. Con $h = 1$ se llevaba un buen bocado. Con $h = 0{,}15$ ya es una miga. Lo que manda son las tiras, y hay **dos**, de largo $x$. Dos equis.

Con números. En $x = 3$ y $h = 2$, la pendiente es $2 \cdot 3 + 2 = 8$, lo que daba tu ejercicio. Con $h = 1$, 7. Con 0,1, 6,1. Con 0,001, 6,001. Va al **6**, que es $2 \cdot 3$. La $h$ que sobra es la esquinita, y se va.

¿Y el 7? Vuelve a los impares: de un cuadrado de 3 a uno de 4 se ponía una L de **7**. Dos brazos de 3 y una esquina de 1. Galileo estaba viendo derivadas con la $h$ gorda.

### 6.2 · Cuatro reglas, y por qué

| Función | Derivada | Por qué |
|---|---|---|
| Un número solo: $7$ | $0$ | Nunca cambia. Su línea es plana |
| Una recta: $5x$ | $5$ | Un taxi a 5 euros el kilómetro cuesta 5 por kilómetro, vayas por donde vayas |
| Un cuadrado: $x^2$ | $2x$ | Las dos tiras |
| Algo por un número: $3 \cdot x^2$ | $3 \cdot 2x$ | Tres cuadrados creciendo a la vez: seis tiras |

Y si hay varias cosas sumadas, cada una por su lado y se suman. Dos grifos llenan la misma bañera: el agua sube a lo que echa uno más lo que echa el otro. Así, la derivada de $x^2 + 5x + 7$ es $2x + 5 + 0$.

El 7 desaparece. ¿Por qué? Porque subir una curva entera siete pisos no la hace más empinada. La escalera de tu casa tiene la misma cuesta en el bajo que en el ático.

### 6.3 · La caída, otra vez

La altura era $1 - 4{,}9 \cdot t^2$. Pieza a pieza:

- El $1$: cero. No importa desde dónde lo sueltes, la velocidad no se entera.
- $4{,}9 \cdot t^2$: el 4,9 por la derivada del cuadrado, $4{,}9 \cdot 2t$, que son $9{,}8 \cdot t$.

$$\text{velocidad} = -9{,}8 \cdot t$$

A los 0,2 segundos, −9,8 × 0,2 = **−1,96**. El mismo número. Sin acercarse a nada, sin ordenador, en una servilleta.

Y resuelve lo que te dejé guardado en la carta de P1.1. ¿Por qué la gráfica de la altura era una curva complicada, y la de la velocidad, una recta sencillísima? Porque la derivada de un cuadrado **es** una recta. Eran la misma cosa, vista desde dos pisos.

*(El «Tu turno 3» es $3x^2 + 5x + 7$ en $x = 2$. En papel, pieza a pieza. Primero la derivada entera, con su $x$; después, y no antes, pones el 2. Si pones el 2 al principio, te queda un número suelto, y la derivada de un número suelto es cero.)*

---

## Parte 7 · Cómo se escribe

La misma idea tiene varios trajes, y te los encontrarás todos:

| Se escribe | Se lee | Quién lo usa |
|---|---|---|
| $dz/dt$ | «de zeta, de te» | Los físicos. Cuánto cambia $z$ cuando cambia $t$ |
| $f'(x)$ | «efe prima de equis» | Los matemáticos |
| *ż* | «zeta punto» | La gente de los robots: el punto es «respecto al tiempo» |
| `qvel` | | MuJoCo: la derivada de `qpos` |

La primera engaña. **No es una división de letras.** No puedes tachar las dos $d$. Es un símbolo entero, un recuerdo de familia: una **d**iferencia pequeña de altura entre una **d**iferencia pequeña de tiempo, cuando ya se han juntado.

Y una derivada **no siempre es una velocidad**. En C0.5 calculaste cuántas filas se mueve la yema por cada grado de la orden, y te dije que era el número que decide si la mano se ve bien o está casi ciega. Eso, con los puntos muy juntos, es «de fila, de orden»: *d fila / d orden*. Ahí no hay ningún reloj. Hay algo que cambia y algo que lo hace cambiar. Con eso basta.

---

## Parte 8 · Donde vale cero

### 8.1 · Lo más alto

Volvemos a la mano. El índice, a 60 grados, y se apunta en cada paso su ángulo y su velocidad:

![Arriba, el ángulo del dedo: sube, se pasa, baja un poco y se queda. Abajo, su velocidad: grande al principio, cruza el cero justo en la cima, es negativa mientras baja y vuelve a cruzar el cero en el valle](imagenes/C1.1_donde_vale_cero.png)

La de abajo es la derivada de la de arriba. Léelas juntas, con un dedo en cada una. Mientras la de arriba **sube**, la de abajo está por encima de cero. Mientras **baja**, por debajo. ¿Y en lo más alto, cuando ha dejado de subir y todavía no baja?

*(El «Tu turno 4»: buscar en qué posición está el ángulo más alto, con `np.argmax`. El dorsal del ganador, no su tiempo.)*

A los 0,054 segundos llega a su cima, 71 grados. Un paso antes iba a 190 grados por segundo. En ese paso, a 83. Uno después, a −14. Ha cruzado el cero. No lo pilla justo porque el simulador va a saltitos de dos milésimas, pero ha tenido que pasar por ahí: no se puede ir de subir a bajar sin **pararse un instante**.

> **En una cima y en un valle, la derivada es cero.**

Es fácil de creer. Si todavía subiera, no sería lo más alto.

Y un detalle que descoloca a mucha gente. ¿Cuándo va el dedo **más deprisa**? A los 0,018 segundos, a 2053 grados por segundo, cuando iba por los 30 grados. En lo más alto, va a cero. **Estar arriba y subir deprisa no tienen nada que ver.** El cubo, a un metro de altura, recién soltado, está quieto.

### 8.2 · Por qué esto es media inteligencia artificial

Vuelve al valle con niebla de C0.5. Quieres la mejor recta, y la mejor está en el fondo. No ves el fondo. Solo notas la cuesta bajo los pies. Pues esa cuesta **es la derivada**, en el sitio donde estás:

- **Positiva**: hacia la derecha se sube. El fondo está a la izquierda.
- **Negativa**: hacia la derecha se baja. El fondo está a la derecha.
- **Cero**: estás en llano.

Ese es todo el truco del **descenso de gradiente**, el método con el que aprenden las redes. *Gradiente* es el nombre elegante de «la cuesta, cuando hay muchas direcciones». Lo programarás en el tema 3.3.

### 8.3 · Llano no es fondo

El cuaderno dice: «si es cero, ya has llegado». Para una recta y su error es verdad, porque solo hay un valle. En general, hay que tener cuidado. Mira los tres sitios donde una curva puede estar plana:

![Tres curvas con un punto donde están planas: una cima, un valle y un rellano de escalera](imagenes/C1.1_cima_valle_y_rellano.png)

Una cima. Un valle. Y un **rellano**: vienes subiendo, te quedas un momento en llano y sigues subiendo. Los tres dan derivada cero. Con los pies, a oscuras, no los distingues.

Y hay un cuarto: el motor que gira el pulgar en P0.5. Lo mueves y no se ve nada, ni para un lado ni para otro. Llano **en todas partes**. Ahí la derivada también vale cero, y no has llegado a ningún sitio: es que no hay cuesta que seguir.

Acuérdate cuando, en la etapa 3, una red deje de mejorar. «La derivada es cero» puede querer decir *lo has conseguido*. O puede querer decir *estás en un rellano*.

---

## Parte 9 · Los dos errores de la cámara, con cuentas

### 9.1 · De dónde salen

En P1.1 viste el valle del error: mal con fotos muy separadas, peor con fotos muy juntas. Ahora tienes con qué calcularlo.

**Separadas: es la esquinita.** La pendiente de un cuadrado no da $2x$, da $2x + h$. Esa $h$ que sobra **es el error**. En la caída va multiplicada por 4,9: el error es $4{,}9 \cdot h$. Con fotos separadas una décima, 0,49 metros por segundo. En P1.1 mediste 0,47. Crece al **separar**.

**Juntas: es el redondeo.** Una fila son 0,0037 metros, y se dividen entre $h$. Crece al **juntar**.

Uno es una cuesta arriba. El otro, una cuesta abajo. Sumados, un valle.

### 9.2 · Adivinar el fondo sin buscarlo

En P1.1, la mano encontró las 20 milésimas probando. ¿Se podían **calcular**? Vamos a intentarlo en una servilleta.

Si doblas $h$, un error se dobla y el otro se parte por la mitad. Cuando uno de los dos es mucho mayor, te conviene moverte para aliviar ese. Dejas de ganar cuando **pesan lo mismo**. El fondo está donde se igualan.

El ojo redondea a la fila más cercana, así que en cada foto falla como mucho en **media** fila, unos 0,0018 metros. Pongamos eso:

$$4{,}9 \cdot h = \frac{0{,}0018}{h}$$

Multiplica los dos platos por $h$ y divide entre 4,9: $h^2 = 0{,}0018 / 4{,}9$. Y la raíz: $h = 0{,}019$. **Diecinueve milésimas.** La mano había elegido 20.

¿Y en los otros planetas? En lugar de 4,9, la mitad de lo que tire cada uno:

| | La servilleta | Lo medido en P1.1 |
|---|---|---|
| Tierra | 19 milésimas | 20 |
| Marte | 31 | 30 |
| Luna | 48 | 50 |

Es una cuenta gruesa, con un «pongamos» en medio. Y acierta en tres planetas. Eso hace entender algo: **te deja saber sin probar**.

### 9.3 · Mirar a los dos lados

El primer error tiene arreglo, y es de una elegancia que da gusto. Hasta ahora comparábamos «ahora» con «hace un rato». ¿Y si comparas **un poco antes** con **un poco después**?

![Dos dibujos de la misma curva. Uniendo el instante con uno anterior, la recta sale menos inclinada que la verdadera. Uniendo uno anterior y uno posterior, la recta sale con la misma inclinación que la verdadera](imagenes/C1.1_a_los_dos_lados.png)

La línea de trazos es la inclinación de verdad. A la izquierda, mirando atrás, la recta se queda corta. A la derecha, con un punto a cada lado, sale **paralela**. Los dos puntos están más lejos que antes, y acierta mejor.

$$\frac{f(x + h) - f(x - h)}{2h}$$

Abajo hay $2h$ porque entre los dos puntos hay dos trocitos. ¿Y por qué funciona? Otra vez el cuadrado:

- Al **alargar** el lado, gana dos tiras y una esquinita: $x^2 + 2xh + h^2$.
- Al **encogerlo**, pierde dos tiras… y la esquinita **se suma**: $x^2 - 2xh + h^2$. ¿Por qué se suma, si estás quitando? Porque al arrancar las dos tiras has arrancado la esquina **dos veces**, y hay que devolver una.

Al restar uno de otro, los cuadrados grandes se van. Las esquinitas, también: hay una en cada lado, iguales. Quedan cuatro tiras, $4xh$, entre $2h$: **$2x$**. Exacto. Con $h$ pequeña o con $h$ enorme.

*(El «Tu turno 5» es escribirla. El $2h$ de abajo, entre paréntesis, o Python dividirá entre 2 y multiplicará por $h$.)*

Con la misma grabación de la cámara:

| Separación | Mirando atrás | A los dos lados |
|---|---|---|
| 2 milésimas | 0,61 | 0,37 |
| 10 | 0,14 | 0,08 |
| 20 | 0,10 | 0,04 |
| 40 | 0,18 | 0,03 |
| 100 | **0,47** | **0,02** |

El segundo enemigo ha desaparecido. Ya puedes separar las fotos cuanto quieras, y así el redondeo tampoco molesta.

*(Letra pequeña: «exacto» es solo con cuadrados, y una caída lo es. Con otras curvas queda un resto. Por ejemplo, con $x^3$ en el 2, la derivada es 12; con $h = 1$, mirando a un lado sale 19, y a los dos, 13. No es exacto, pero mira la diferencia.)*

### 9.4 · El precio

¿Y por qué no se hace siempre? Porque para saber la velocidad de **ahora** necesitas la foto de **dentro de un rato**. Y esa foto no existe.

- Para **estudiar** una grabación, míralo a los dos lados. Ya sabes cómo acababa.
- Para **reaccionar**, solo puedes mirar atrás. Y llegas siempre un poco tarde.

Todo lo que se mueve en el mundo vive con ese retraso. Tú también. Lo que ves ahora ha ocurrido hace un poco. La única salida es **predecir**: usar lo que sabes del mundo para rellenar la foto que falta. Es el tema 1.2.

### 9.5 · El metro de costurera del ordenador

Una última rotura. «Con fórmulas, $h$ cuanto más pequeña, mejor». El cuaderno llega hasta 0,00001. Yo he seguido:

![El error según h, en dos casos. Con la cámara, un valle cuyo fondo está en 20 milésimas. Con la fórmula, en el ordenador, otro valle mucho más profundo, con el fondo cerca de la cienmillonésima](imagenes/C1.1_dos_valles.png)

*(Los ejes van en potencias de diez: cada raya vale diez mil veces la anterior.)*

**También es un valle.** El error de la fórmula baja y baja, hasta una $h$ de una cienmillonésima, y entonces… vuelve a subir. Con $h = 10^{-15}$ dice −1,89. Con $10^{-17}$ dice **cero**: que el cubo está quieto.

¿Por qué? ¿Te acuerdas de las monedas de Py0.1? El ordenador no guarda infinitos decimales. Si a 0,2 le sumas algo demasiado pequeño, se queda en 0,2. Los dos puntos son el mismo. **Él también redondea.** Sus «filas» son finísimas, pero son filas.

Nadie se libra del valle. Ni la cámara, ni la fórmula. Solo cambia dónde está el fondo.

---

## Parte 10 · Los tropiezos de siempre

| El tropiezo | Cómo es |
|---|---|
| «Derivada cero: ahí no hay función» | Hay función, y está plana |
| «Está a un metro, así que va rápido» | Dónde está y a qué velocidad va son dos cosas |
| Poner $h = 0$ | Pequeña, nunca cero |
| La derivada de $x^2$ es $x$ | $2x$. Son **dos** tiras |
| $x^2 + 7$ da $2x + 7$ | $2x$. Un número suelto no cambia |
| Con datos de verdad, una $h$ minúscula | El redondeo se dispara. Ni mucho ni poco |

---

## Parte 11 · Lo que está simplificado

- El **4,9** es de la Tierra y sin aire. En la Luna sería 0,8. En un cubo que cae un metro, el aire casi no se nota. En una pluma, lo es todo. MuJoCo no pone aire si no se lo pides.
- **El suelo del simulador es un poco blando.** El cubo se hunde un par de centímetros antes de rebotar. Hoy da igual, porque solo miramos la caída. Cuando la mano agarre cosas, habrá que cuidarlo.
- **No todo tiene derivada.** Al chocar, la velocidad cambia de golpe y la gráfica hace una esquina. En una esquina no hay una inclinación: hay dos. Es el nudillo del pulgar tropezando.
- **Hay más reglas**: la del seno vendrá en el 1.4, y la de la cadena, en el 3.4.

---

## Parte 12 · Por dentro: el código

De consulta. Los bloques A a G son los de P1.1.

| Orden | Qué hace |
|---|---|
| `primer_mundo`, `altura_de(fila)` | Tu mundo y tu traductor de P1.1 |
| `acercarse()` | Los cuatro dibujos del principio |
| `tirar_del_dedo(orden, pasos)` | Vuelve al mundo de la mano, manda el índice a 60 y apunta tiempo, ángulo y velocidad en cada paso |
| `-np.diff(tabla[:, 1])` | Lo que baja en cada tramo, con el signo cambiado para que salga positivo |
| `{h:<7}` y `{…:.5f}` | Ocupar siete huecos; escribir con cinco decimales |
| `velocidades[pico - 1:pico + 2]` | Tres números: antes, en y después de la cima |
| `vistas[2 * k:] - vistas[:-2 * k]` | La tira deslizada `2k` sitios. La foto de en medio es «ahora» |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Velocidad media | La de un tramo |
| $h$ | El trocito entre los dos puntos |
| Límite | El sitio al que se acerca una cuenta, sin tener que llegar |
| Derivada | El límite de la pendiente: a qué ritmo cambia algo, en un punto |
| $dz/dt$, $f'(x)$, *ż* | La misma idea, con tres trajes |
| Máximo y mínimo | La cima y el valle. La derivada, cero |
| Descenso de gradiente | Bajar a tientas al fondo de un valle |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y dos puntos que se acercan | Recuadro y Parte 1 |
| 3. La caída, en una fórmula | Parte 2 |
| 4. La velocidad de un tramo | Parte 3 |
| 5. La velocidad de un instante | Partes 4 y 5 |
| 6. Derivar a mano, con un dibujo | Parte 6 |
| 7. Cómo se escribe | Parte 7 |
| 8. Donde la derivada vale cero | Parte 8 |
| 9. Los dos errores de la cámara | Parte 9 |
| 10 y 11. Errores típicos y simplificado | Partes 10 y 11 |
| 12 y 13. Por dentro y palabras | Partes 12 y 13 |

Unas dos horas. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: un cuadrado de papel al que le crecen dos tiras finas, una a cada lado, y una miga en la esquina. Las tiras se quedan. La miga se la lleva el viento.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hoy has ido de *dónde está* a *cómo de deprisa va*. En P1.2 harás el camino de vuelta, y con él escribirás un simulador **tuyo**, sin MuJoCo, de unas pocas líneas. La mano cerrará los ojos e imaginará una caída antes de verla. Si la Parte 6 no te ha entrado a la primera, coge unas tijeras y un papel cuadriculado: pasa de un cuadrado de 3 a uno de 4, y cuenta lo que añades.
