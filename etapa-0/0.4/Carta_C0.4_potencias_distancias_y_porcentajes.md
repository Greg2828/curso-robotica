# Carta del cuaderno C0.4

## Lo que se dispara, lo que encoge y lo que no cambia

*Para leer antes de abrir `C0.4_potencias_distancias_y_porcentajes.ipynb`. Necesitas las cartas de C0.2, C0.3 y P0.4.*

---

Querido nieto:

Hoy vamos con cuatro herramientas del colegio que a lo mejor te suenan a pizarra y a lunes: potencias, raíces, proporciones y porcentajes. En el colegio te las dieron sueltas, una cada mes, sin decirte para qué. Hoy las cuatro tienen un trabajo:

- Las **potencias** contarán por qué tu mano no puede aprender probándolo todo.
- Las **raíces** medirán cuánto se ha movido un dedo en línea recta.
- Las **proporciones** dirán qué le pasa al tamaño de una yema cuando se aleja.
- Los **porcentajes** te vacunarán contra una de las mentiras más frecuentes de este oficio.

Y con las tres primeras juntas, la mano hará algo que parece imposible: saber **a qué distancia tiene un dedo** con un solo ojo y sin cinta métrica. Contando píxeles.

Hora y cuarto, con una parada en medio.

> **Lo que necesitas de antes**
>
> **De C0.3:** despejar es quitarle la ropa a la letra, de fuera hacia dentro. En $3x + 4 = 19$: fuera el 4, queda $3x = 15$; fuera el 3, queda $x = 5$.
>
> **De C0.2:** un byte llega hasta 255 y, si se pasa, da la vuelta. Restar una deuda es sumar, y menos por menos da más.
>
> **De P0.4:** el buscador roto creía que su piel era la yema verde. El JPG ocupa menos que el PNG porque olvida detalles. Y `with open("diario.json") as archivo:` abre un papel para leerlo y lo cierra solo.

---

## Parte 1 · El muro

Tu mano tiene 16 motores. Una idea muy sensata para que aprenda: **que lo pruebe todo**. Que pase por todas las posturas, mire cuál es la mejor para coger un vaso y se la apunte. Un ordenador es rápido y no se cansa. ¿Por qué no?

Hagamos la cuenta, siendo modestos. Diez posiciones por motor, nada más. Probar una postura y hacerle una foto le cuesta a este ordenador 0,056 segundos.

| Motores | Posturas | Tiempo |
|---|---|---|
| 1 | 10 | medio segundo |
| 2 | 100 | unos 6 segundos |
| 3 | 1 000 | 1 minuto |
| 4 | 10 000 | 9 minutos |
| 6 | 1 000 000 | 16 horas |
| 8 | 100 000 000 | 65 días |
| **16** | **10 000 000 000 000 000** | **más de 17 millones de años** |

Mira cómo empieza, tan mansa. Con cuatro motores es una pausa para el café. Con ocho, un verano entero. Con dieciséis, tendría que haber empezado cuando en el mundo no había personas. Y seguiría sin acabar.

Con miles de manos simuladas a la vez se tardaría mucho menos: **miles** de años.

Ese es el muro, y explica por qué existe este curso. Una mano no puede probarlo todo. Tiene que **sacar una regla de unos pocos ejemplos y usarla donde nunca ha estado**. A eso lo llamamos aprender.

Pero ¿qué ha pasado en esa tabla? ¿Qué clase de cosa empieza en medio segundo y acaba así?

---

## Parte 2 · Potencias

### 2.1 · El folio

Coge un folio y dóblalo por la mitad. Dos capas. Otra vez. Cuatro. Otra. Ocho. *(Hazlo, de verdad. A la sexta o la séptima ya no podrás.)*

Cada doblez no **suma** capas. Las **multiplica** por dos. Tres dobleces son 2 · 2 · 2, ocho capas. Para no escribirlo entero se inventó esto:

$$2 \cdot 2 \cdot 2 = 2^3$$

Se lee «dos elevado a tres». El número grande, la **base**, es lo que se repite. El pequeño, subido al hombro, es el **exponente**: cuántas veces aparece. En Python, `2 ** 3`.

No es una cuenta nueva. Es una abreviatura. Igual que 5 + 5 + 5 se abrevia 3 · 5, pues 5 · 5 · 5 se abrevia $5^3$. Y de ahí viene el error más común del mundo: $5^3$ **no** es 15. Es 5 · 5 · 5, **125**.

Dos potencias tienen nombre propio porque se pueden dibujar. Un cuadrado de 4 de lado tiene 4 filas de 4 casillas: $4^2 = 16$, «cuatro al **cuadrado**». Un dado grande de 4 de lado tiene 4 pisos de 16: $4^3 = 64$, «cuatro al **cubo**».

```text
   4² = 16       ■ ■ ■ ■
                 ■ ■ ■ ■
                 ■ ■ ■ ■
                 ■ ■ ■ ■
```

### 2.2 · Escalera o avalancha

Un folio mide una décima de milímetro. Si pudieras doblarlo sin límite, a los 10 dobleces tendrías 1024 capas: diez centímetros. Vale. ¿Y a los **42**?

Llegaría **más allá de la Luna**.

Eso es multiplicar siempre por lo mismo. Sumar siempre lo mismo es una escalera: subes al mismo paso toda la vida. Multiplicar siempre por lo mismo es una avalancha: durante un buen rato parece que no pasa nada, y de pronto no hay valle. Los motores de tu mano son dobleces. Cada uno que añades multiplica por diez todo lo anterior.

### 2.3 · De dónde sale el 256

En C0.2 te dejé una pregunta a deber. ¿Por qué un byte llega a 255, que es un número tan feo, y no a 100 o a 1000?

La memoria de un ordenador está hecha de interruptores diminutos. Cada uno solo sabe estar **apagado o encendido**. Se llaman **bits**, y sus dos estados se escriben 0 y 1. Con uno puedes distinguir dos cosas. ¿Con dos? Por cada posición del primero, el segundo tiene las suyas:

```text
 1 bit      0   1                                      2
 2 bits     00  01  10  11                             4
 3 bits     000 001 010 011 100 101 110 111            8
```

**Cada interruptor que añades, dobla.** Son dobleces de folio. Un byte son ocho interruptores: $2^8 = 256$. Y como se cuenta empezando por el 0, van del 0 al **255**. No es un número feo. Es un número redondo, para alguien que solo tiene dos dedos.

Ya puedes hacer a mano la autopsia del paciente 3. El rojo de la palma era 167. Su doble, 334, no cabe. Da la vuelta: 334 − 256 = **78**.

*(El «Tu turno 1»: los sensores de muchos robots guardan cada medida en 2 bytes, 16 interruptores. ¿Cuántos valores caben? Escríbelo como potencia. Para que veas lo fino que es eso: repartiendo una vuelta entera entre tantos trocitos, cada uno mide menos de seis milésimas de grado.)*

### 2.4 · Bajar la escalera

¿Qué es $10^0$? ¿Diez multiplicado por sí mismo cero veces? No se entiende. Vamos a llegar por otro camino: bajando de uno en uno y mirando qué pasa.

| Potencia | Vale | |
|---|---|---|
| $10^3$ | 1000 | |
| $10^2$ | 100 | ÷ 10 |
| $10^1$ | 10 | ÷ 10 |
| $10^0$ | **1** | ÷ 10 |
| $10^{-1}$ | 0,1 | ÷ 10 |
| $10^{-2}$ | 0,01 | ÷ 10 |
| $10^{-3}$ | 0,001 | ÷ 10 |

Cada peldaño divide entre 10. Nadie ha *decidido* que $10^0$ sea 1. Es donde caes si sigues bajando.

Y si no te convence, vuelve al folio. **¿Cuántas capas tiene un folio con cero dobleces? Una.** Por eso $2^0 = 1$. Cualquier número elevado a 0 da 1. (Menos el propio 0, que es un caso raro y lo dejamos en paz.)

Si sigues bajando, el exponente se hace negativo. Y aquí tropieza todo el mundo: **el resultado no es negativo. Es pequeño.** El signo menos del exponente no dice «debes». Dice «ve hacia abajo, dividiendo». $10^{-3}$ es una milésima.

Un paso de MuJoCo, 0,002 segundos, son dos milésimas: $2 \cdot 10^{-3}$. Python lo escribe `2e-3`. Aquella `e` misteriosa que salía en Py0.1 significaba solo esto: «por diez elevado a».

### 2.5 · Contar cuántos hay

$$2^3 \cdot 2^5 = \underbrace{2 \cdot 2 \cdot 2}_{3} \cdot \underbrace{2 \cdot 2 \cdot 2 \cdot 2 \cdot 2}_{5} = 2^{8}$$

¿Regla? «Al multiplicar, los exponentes se suman». ¿Por qué? Porque tres doses y cinco doses son ocho doses. Doblas un folio tres veces, y luego cinco más: lo has doblado ocho. No hay nada que memorizar, si uno se acuerda de lo que es.

Y solo vale si la base es la misma. Tres doses y cinco **sietes** no son ocho de nada.

---

## Parte 3 · Raíces

Tienes 16 azulejos cuadrados y quieres poner un suelo cuadrado. ¿Cuántos por lado? Cuatro, porque 4 · 4 son 16. Acabas de hacer una **raíz cuadrada**. Se escribe $\sqrt{16} = 4$, y pregunta: «¿qué número, multiplicado por sí mismo, da 16?».

Es la operación contraria de elevar al cuadrado. Una más para tu tabla de abrochar y desabrochar:

| Si a la letra le están… | Se deshace… |
|---|---|
| sumando | restando |
| multiplicando | dividiendo |
| **elevando al cuadrado** | **con la raíz cuadrada** |

En Python, `np.sqrt(16)`. El cuaderno dice que también vale `16 ** 0.5`, «elevar a un medio», y pasa de largo. Es un salto, y con lo de antes lo rellenamos en dos líneas. ¿Qué número multiplicado por sí mismo da 16? Llámalo 16 elevado a **algo**. Al multiplicarlo por sí mismo, los exponentes se suman: algo + algo tiene que dar 1. ¿Qué número, sumado consigo mismo, da 1? **Un medio.**

Dos detalles.

**Casi ninguna raíz es bonita.** Con 16 azulejos sale un suelo perfecto. Con 2, no: la raíz de 2 es 1,41421356… y no acaba nunca. Se redondea y a vivir.

**El cuadrado se come el signo.** (−4) · (−4) son 16, igual que 4 · 4. Menos por menos, más. Parece un detalle y es una herramienta. Si quieres medir un **error** y te da igual pasarte que quedarte corto, elévalo al cuadrado: el signo desaparece. Lo verás en todas las etapas.

Cuidado con cómo se lo dices a Python. `(-4) ** 2` da 16. Pero `-4 ** 2`, sin paréntesis, da **−16**: eleva primero, y pone el menos después. De los que no avisan.

---

## Parte 4 · En línea recta

### 4.1 · Dos ideas razonables que no sirven

La yema del índice estaba en `[336, 284]`. Le pides 60 grados y pasa a `[310, 115]`. Se ha movido 26 columnas y 169 filas. ¿Cuánto se ha movido **en total, en línea recta**?

![La mano con el índice doblado. Una línea amarilla une el sitio donde estaba la yema con el sitio donde está ahora. Dos líneas de trazos marcan las 26 columnas y las 169 filas](imagenes/C0.4_en_diagonal.png)

*Primera idea: sumar.* 26 + 169 = 195. Es lo que andaría un taxi en una ciudad de calles rectas: hasta la esquina y luego para arriba. Pero la yema no ha ido por la esquina. Ha atajado. Sale **de más**.

*Segunda idea: quedarse con la mayor.* 169. Entonces, moverse también 26 de lado no ha costado nada. Y si se hubiera movido 169 de lado y 169 de alto, seguiría dando 169. Sale **de menos**.

La respuesta está entre 169 y 195. ¿Dónde?

### 4.2 · El rompecabezas

Mira las líneas de la foto. Las dos de trazos forman una esquina recta, como la de un folio. La amarilla la cierra. Es un **triángulo rectángulo**, que quiere decir eso: triángulo con una esquina recta. Llamemos $a$ y $b$ a los dos lados de la esquina, y $d$ al largo, la diagonal.

Lo que sigue lleva el nombre de Pitágoras, aunque en Babilonia ya lo usaban mil años antes de que él naciera. El cuaderno te lo cuenta con cuadraditos:

```text
 cuadrado de 3        cuadrado de 4          cuadrado de 5
   ■ ■ ■                □ □ □ □                ■ ■ ■ □ □
   ■ ■ ■                □ □ □ □                ■ ■ ■ □ □
   ■ ■ ■                □ □ □ □                ■ ■ ■ □ □
                        □ □ □ □                □ □ □ □ □
                                               □ □ □ □ □
     9          +         16           =          25
```

Un triángulo con lados de 3 y 4 tiene una diagonal de 5. Y 9 + 16 = 25. Construyes un cuadrado sobre cada lado, y **los dos pequeños juntos ocupan lo mismo que el grande**.

El cuaderno es honrado y te avisa al final: con un caso no se demuestra nada. A lo mejor es casualidad. Así que quiero enseñarte **por qué es verdad siempre**. No hay cuentas. Es un rompecabezas de niño.

![Dos marcos cuadrados iguales. En el primero caben cuatro triángulos iguales y dos cuadrados, uno de lado a y otro de lado b. En el segundo caben los mismos cuatro triángulos y un solo cuadrado inclinado, de lado d](imagenes/C0.4_pitagoras.png)

Tienes un marco cuadrado y cuatro triángulos **iguales**, de lados $a$, $b$ y $d$. Los metes en el marco de dos maneras.

A la izquierda, los pones por parejas, formando dos rectángulos. Quedan **dos huecos**: un cuadrado de lado $a$ y otro de lado $b$.

A la derecha, coges los **mismos** cuatro y los mandas cada uno a una esquina. Queda **un solo hueco**, inclinado. Sus cuatro lados son las diagonales de los triángulos. Es un cuadrado de lado $d$.

El marco es el mismo. Los triángulos son los mismos. Entonces **el hueco tiene que ser el mismo**. Lo que a la izquierda está repartido en dos trozos, a la derecha está en uno:

$$a^2 + b^2 = d^2$$

No depende de que los lados sean 3 y 4. Vale con los que quieras. *(Recórtalo en papel. Cuatro triángulos y un marco. Cuando muevas las piezas con los dedos, no se te olvidará nunca.)*

### 4.3 · Despejar la diagonal

Sabemos cuánto vale $d$ al cuadrado. Queremos $d$. Se deshace con la raíz:

$$d = \sqrt{a^2 + b^2}$$

Con la yema, paso a paso:

1. Los cuadrados: 26² = 676, y 169² = 28 561.
2. La suma: 29 237.
3. La raíz: **171,0**.

Entre 169 y 195, como tenía que ser. Haz siempre esa comprobación: la diagonal es más larga que cada lado y más corta que los dos juntos. Si no cumple, has metido la pata.

¿Y los signos? En Python las restas salen negativas, −26 y −169, porque la yema va hacia la izquierda y hacia arriba. No importa. El cuadrado se los come. Una distancia no tiene signo.

¿Por qué se ha acercado tanto a 169 y casi nada a 195? Porque casi todo el viaje fue hacia arriba. 26 columnas de lado apenas alargan el camino. Es como cruzar una calle un poco en diagonal.

Esta cuenta la harás cientos de veces. Contesta con **un solo número** a la pregunta más importante que se hace una mano: *¿a qué distancia está mi dedo de donde quiero que esté?* Hacer ese número más pequeño es lo que hará cuando aprenda a alcanzar cosas.

*(El «Tu turno 2» es escribirla como función, para dos puntos cualesquiera. Restar, elevar, sumar, raíz. Y cuidado: la raíz va **al final**, después de sumar. No vale hacer la raíz de cada trozo: $\sqrt{9 + 16}$ es 5, y 3 + 4 son 7. El 7 es el taxi.)*

> **Buen sitio para parar.** Ya tienes la avalancha, los azulejos y el rompecabezas.

---

## Parte 5 · Cosas que cambian juntas

### 5.1 · Las naranjas

Un kilo de naranjas, 2 euros. Dos kilos, 4. Tres, 6. Al doble de una cosa le toca el doble de la otra. Eso es una **proporción directa**.

¿Cómo se reconoce? Busca **lo que no cambia**. Los kilos cambian, los euros cambian. Pero si divides euros entre kilos, sale siempre 2. Siempre. En una proporción directa, **la división no se mueve**.

Y si algo no se mueve, puedes apoyarte en ello. Mil pasos de simulador son 2 segundos. ¿Cuántos pasos son 5 segundos? Pasos entre segundos tiene que dar siempre lo mismo:

$$\frac{1000}{2} = \frac{x}{5}$$

1000 entre 2 son 500 pasos por segundo. Por 5 segundos, **2500**. A esto en el colegio lo llamaban «regla de tres» y lo enseñaban con una cruz. No hace falta la cruz. Hace falta preguntar cuánto le toca **a uno**.

### 5.2 · El dedo que se aleja

Lo lejano se ve más pequeño. ¿Cuánto más? El cuaderno pone otro ojo delante de la yema del índice, a 20 centímetros, y luego lo aleja al doble, y luego al doble otra vez.

![Tres fotos de la mano, desde 20, 40 y 80 centímetros. La yema roja se ve cada vez más pequeña](imagenes/C0.4_el_doble_de_lejos.png)

Antes de mirar los números, contesta. **Al doble de lejos, ¿cuántos píxeles?** Casi todo el mundo dice «la mitad».

| Distancia | Píxeles de la yema |
|---|---|
| 20 cm | 3303 |
| 40 cm | 811 |
| 80 cm | 197 |

No es la mitad. Es **la cuarta parte**. ¿Por qué?

Porque una mancha no tiene una sola medida. Tiene **ancho y alto**. Al doble de lejos se ve la mitad de ancha. Y *también* la mitad de alta. La mitad de la mitad:

```text
   de cerca          el doble de lejos
   ■ ■ ■ ■              ■ ■
   ■ ■ ■ ■              ■ ■
   ■ ■ ■ ■
   ■ ■ ■ ■
   4 × 4 = 16          2 × 2 = 4
```

¿Al triple de lejos? Tres veces más estrecha y tres más baja: 3 · 3, **nueve** veces menos. Al cuádruple, dieciséis. Reconoces el dibujo: son cuadrados. Si te alejas $k$ veces, los píxeles se dividen entre $k^2$.

El nombre técnico es largo: «los píxeles son **inversamente proporcionales al cuadrado de la distancia**». Despiézalo. *Proporcionales*: van atados. *Inversamente*: cuando una sube, la otra baja. *Al cuadrado*: por el ancho y por el alto.

### 5.3 · Lo que no cambia

Volvamos a la pregunta buena. Aquí cambia todo: la distancia, los píxeles… ¿**Hay algo que no se mueva**? En las naranjas era la división. Aquí, si una se divide entre cuatro cuando la otra se dobla, prueba a **multiplicar** los píxeles por la distancia al cuadrado:

| Distancia | Píxeles | Píxeles × distancia² |
|---|---|---|
| 20 cm | 3303 | 1 321 200 |
| 30 cm | 1461 | 1 314 900 |
| 40 cm | 811 | 1 297 600 |
| 60 cm | 354 | 1 274 400 |
| 80 cm | 197 | 1 260 800 |
| 100 cm | 129 | 1 290 000 |

Los píxeles se han dividido entre veinticinco. Y la última columna, **quieta**, alrededor de un millón trescientos mil. No está quieta del todo porque los píxeles se cuentan enteros y los del borde no se pueden contar a medias. Con 129 píxeles, equivocarse en 5 se nota.

Buscar lo que no cambia en medio de lo que cambia es una de las ideas más hondas de toda la física. Te la encontrarás con otros nombres. Guárdala.

*(El «Tu turno 3»: una pelota ocupa 900 píxeles a 50 cm. ¿Y a 150? Pregúntate cuántas veces más lejos está. Ese número, al cuadrado, es el que divide.)*

---

## Parte 6 · Saber la distancia contando

### 6.1 · Con números

Si algo no cambia, te puedes agarrar a ello. La mano mide **una vez** con una distancia conocida: a 40 centímetros, 811 píxeles. Se lo apunta. Un rato después mira su yema y ve 197. ¿A qué distancia está?

1. Lo que no cambia, con la medida conocida: 811 × 40² = 811 × 1600 = 1 297 600.
2. Ahora tiene que dar lo mismo: 197 × distancia² = 1 297 600.
3. Fuera el 197, que multiplica: distancia² = 1 297 600 / 197 = 6587.
4. Fuera el cuadrado: distancia = √6587 = **81,2 centímetros**.

Estaba a 80.

Sin cinta métrica. Con un solo ojo. **Contando.**

### 6.2 · Con letras

Ahora la misma historia, para cualquier caso. $n$ son los píxeles de ahora y $d$ la distancia de ahora. $n_0$ y $d_0$ son los de aquella primera medida; el cero pequeño es un apellido, «los de referencia».

$$n \cdot d^2 = n_0 \cdot d_0^2$$

Fuera la $n$, que multiplica:

$$d^2 = d_0^2 \cdot \frac{n_0}{n}$$

Fuera el cuadrado, con la raíz:

$$d = d_0 \cdot \sqrt{\frac{n_0}{n}}$$

El cuaderno hace ese último paso de golpe, y ahí hay un escalón. ¿Por qué $d_0$ sale de la raíz y la fracción se queda dentro? Porque $d_0$ ya venía al cuadrado, y raíz y cuadrado se deshacen. En una multiplicación se puede hacer por partes: la raíz de 9 × 16 es 3 × 4. (En una suma, no. Acuérdate del taxi.) Compruébalo con los números de antes: 811 / 197 son 4,12. Su raíz, 2,03. Por 40, 81,2. Lo mismo.

Y léela con palabras, porque dice algo muy sencillo. «Está tan lejos como la primera vez, multiplicado por la raíz de cuántas veces ha encogido». Si se ve cuatro veces más pequeña, está a √4, el doble.

*(El «Tu turno 4» es escribirla en Python. El cuaderno la prueba a 25, 55 y 70 centímetros, distancias que la mano no ha usado para aprender. Falla en menos de uno.)*

Tú lo haces todos los días, por cierto. Ves venir un coche y sabes si te da tiempo a cruzar. Nadie te ha dicho los metros. Sabes cómo de grande es un coche, ves cuánto ocupa, y tu cabeza despeja.

### 6.3 · Donde deja de ser verdad

Y ahora, la rotura. Volvamos al ojo de siempre de la mano, el que está quieto a un lado. En lugar de alejar el ojo, movemos el dedo.

| Postura | Píxeles | Deduce | De verdad |
|---|---|---|---|
| Abierta | 1510 | 33,2 cm | 33,2 cm |
| Índice a 45 | 1407 | 34,4 cm | 29,9 cm |
| Índice a 90 | 1357 | 35,1 cm | 35,3 cm |
| Puño | 34 | **221,5 cm** | **43,9 cm** |

En el puño cree que su propio dedo está **a más de dos metros**. Es un disparate, y es un disparate muy bien razonado: «si se ve tan pequeña, tiene que estar lejísimos». No está lejos. Está **tapada**.

Lo de los 45 grados es más sutil, y lo he mirado con más detalle:

![La distancia de verdad baja y vuelve a subir al doblar el dedo. La que deduce contando píxeles casi no se entera, y solo coinciden en algunos sitios](imagenes/C0.4_no_se_entera.png)

Cuando el dedo se dobla, la yema se acerca al ojo y luego se aleja. La deducción casi no se entera. Hace cosas raras: cuando la yema se acerca, dice que se aleja. ¿Por qué? Porque la yema es más larga que ancha. Al girar el dedo, a veces la ves de lado y a veces de punta, y enseña más o menos piel **sin haberse movido de sitio**.

Y fíjate en los 75 y los 90 grados: ahí acierta. **Por casualidad.** Si solo hubieras probado con esos, te habrías ido a casa encantado.

La ecuación no está mal. Lo que falla es lo que **daba por supuesto** sin decirlo:

1. Que la yema se ve **entera**.
2. Que se ve siempre **del mismo lado**.

En el experimento de los 20, 40 y 80 centímetros las dos cosas se cumplían, porque solo se movía el ojo. Al mover el dedo, no.

> **Toda ecuación tiene letra pequeña.** Antes de fiarte, léela.

¿Cómo lo arreglan los robots de verdad? Con dos ojos, como tú. Con cámaras que miden la distancia directamente. O con una red que aprende a tener en cuenta el giro y lo que está tapado. La geometría de todo esto, en el tema 2.4.

---

## Parte 7 · De cada cien

### 7.1 · El total puesto en cien

¿Quién es mejor, el que acierta 27 de 30 o el que acierta 45 de 50? Así, a pelo, cuesta. Los totales son distintos. Pon los dos sobre **cien** y se ve: 27 / 30 son 0,90, y 45 / 50 también. Los dos aciertan 90 de cada 100. Empate.

$$\text{porcentaje} = \frac{\text{parte}}{\text{total}} \cdot 100$$

*Por ciento* quiere decir eso, «de cada cien». Es una proporción con el total siempre en el mismo sitio, para poder comparar. Al revés, para sacar la parte: el 90 % de 30 es 30 × 0,90 = 27. El JPG de P0.4 ocupaba el 27 % de lo que ocupa el PNG.

### 7.2 · Un grado, ¿es mucho?

El dedo se queda a 1 grado de lo que le pediste. ¿Es grave? **Depende de lo que le pidieras.** Si eran 60, ni se nota. Si eran 2, se ha quedado a la mitad.

- **Error absoluto**: cuánto te has equivocado, en sus unidades. 1 grado.
- **Error relativo**: qué parte es de lo que querías. 1 de 60 es el 1,7 %. 1 de 2, el 50 %.

Un euro de más en un café te enfada. En un coche, ni lo miras.

### 7.3 · Subir y bajar lo mismo

Algo cuesta 100. Sube un 50 %. Luego baja un 50 %. ¿Vuelve a costar 100?

100 sube a 150. Y la mitad de **150** son 75. Ha bajado 75, no 50. El segundo porcentaje no hablaba del mismo total que el primero. Para volver de 150 a 100 tendría que bajar un tercio, el 33,3 %.

> Un porcentaje siempre es **de algo**. Pregunta de qué.

### 7.4 · El buscador maravilloso

Y ahora, la vacuna. Te presento un buscador de yemas nuevo. Lo he probado con la foto entera, píxel a píxel. **Acierta el 99,13 %.** ¿Te lo quedas?

Aquí está su código:

```python
def buscador_maravilloso(rojo, verde, azul):
    return False
```

Dice que no. Siempre. A todo. No encontrará una yema en su vida.

¿Y el 99,13 %? Es verdad. La foto tiene 172 800 píxeles y la yema, 1510. En los otros 171 290, «no» es la respuesta correcta. Acierta en todos. Es el médico que le dice a todo el mundo «está usted sano». Como casi todo el mundo lo está, casi nunca se equivoca. Solo se equivoca con los enfermos.

**Cuando lo que buscas es raro, un acierto altísimo puede no significar nada.** La pregunta no era «¿en cuántos píxeles aciertas?». Era esta: *de los que eran yema, ¿cuántos has encontrado?* Cero.

El cuaderno acaba ahí. Yo quiero enseñarte la otra mitad, porque ya la conoces: es el paciente 3. ¿De los que eran yema, cuántos encontraba él? **Todos.** Perfecto. Pero también señalaba la palma, los dedos y el suelo. Hay una segunda pregunta: *de los que has señalado, ¿cuántos eran yema?*

| | Acierta en… | De la yema, encuentra | De lo que señala, es yema |
|---|---|---|---|
| El que dice siempre que no | el 99 % de los píxeles | el 0 % | no señala nada |
| El paciente 3 | el 92 % de los píxeles | el 100 % | el 9 % |
| El sano | el 100 % | el 100 % | el 100 % |

Uno no ve nada. El otro ve yemas por todas partes. Y los dos presumen de más de un 90 % de acierto. Hacen falta **las dos preguntas**. Con una sola, siempre hay un tramposo que la contesta bien.

El día que alguien te venda un robot con «un 99 % de acierto», pregunta dos cosas: *¿el 99 % de qué?* Y *¿cuánto acertaría uno que dijera siempre lo mismo?*

*(El «Tu turno 5» es una mano que coge vasos. De 40 rompe 2. Suena estupendo. Calcula cuántos rompería en una fábrica que mueve 5000 al día, y verás por qué en la industria piden el 99,9 %. El hito del vaso, en el tema 7.4, pide 9 de cada 10. Es un buen comienzo. No es una fábrica.)*

---

## Parte 8 · Los tropiezos de siempre

| El tropiezo | Cómo es |
|---|---|
| $5^3 = 15$ | Es 5 · 5 · 5 = 125 |
| $10^{-3} = -1000$ | Es 0,001. Pequeño, no negativo |
| $\sqrt{9 + 16} = 3 + 4$ | Primero se suma: √25 = 5. El 7 es el taxi |
| «El doble de lejos, la mitad de píxeles» | La cuarta parte: ancho y alto |
| «+50 % y −50 %, se queda igual» | Cada uno es de su total |
| «99 %: perfecto» | ¿De qué? ¿Y uno que dice siempre lo mismo? |

---

## Parte 9 · Lo que está simplificado

- La regla de los píxeles es exacta para algo **pequeño**, visto de frente y en el centro de la foto. Muy cerca o en los bordes se desvía. Por qué, en el tema 2.4.
- También hay raíz **cúbica**, que deshace el cubo. No la necesitamos aún.
- Los millones de años son probando de una en una. Con miles de manos a la vez se va muchísimo más deprisa, y aun así no llega.
- El cuaderno cuenta Pitágoras con un caso. Tú, además, lo has visto con el rompecabezas, que vale para todos.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques A a G son los de siempre. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `contar_pixeles(imagen, dedo)` | Cuántos píxeles son del color de esa yema |
| `triangulo(imagen, a, b)` | Dibuja la esquina y la diagonal sobre la foto |
| `mirar_desde(centimetros, dedo)` | Pone un segundo ojo a esa distancia de la yema. MuJoCo mide en metros; por eso divide entre 100 |
| `distancia_de_verdad(dedo)` | Le pregunta al simulador dónde están el ojo y la yema, y calcula la distancia. Es Pitágoras con tres lados: ancho, alto y **fondo**. `np.linalg.norm` hace esa cuenta |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Potencia | Multiplicar muchas veces por lo mismo: dobleces de un folio |
| Base y exponente | Lo que se repite, y cuántas veces |
| Bit | Un interruptor. Ocho hacen un byte |
| Raíz cuadrada | El lado del suelo, sabiendo los azulejos |
| Triángulo rectángulo | El que tiene una esquina recta |
| Teorema de Pitágoras | $a^2 + b^2 = d^2$: el mismo hueco, repartido o entero |
| Proporción directa | Al doble, el doble. La división no se mueve |
| Inversa al cuadrado | Al doble, la cuarta parte. No se mueve píxeles × distancia² |
| Error absoluto y relativo | Cuánto, y qué parte de lo que querías |
| Porcentaje | De cada cien. Siempre **de algo** |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Preparar el taller | Recuadro del principio |
| 2. Potencias | Partes 1 y 2 |
| 3. Raíces | Parte 3 |
| 4. Medir distancias en la foto | Parte 4 |
| 5. Proporciones | Parte 5 |
| 6. ¿A qué distancia está mi dedo? | Parte 6 |
| 7. Porcentajes | Parte 7 |
| 8 y 9. Errores típicos y simplificado | Partes 8 y 9 |
| 10 y 11. Por dentro y palabras | Partes 10 y 11 |

El cuaderno pide entre hora y media y dos horas. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: una mano mira su propia yema, muy pequeña, y no tiene cinta métrica. Se acuerda de cómo la veía de cerca. «Cuatro veces más pequeña», piensa. Y dice: «el doble de lejos».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Con esta termina el tema 0.4. En el 0.5 llegan las tablas de números y las gráficas, y con ellas la mano hará su primer **retrato completo**: los 16 motores, uno por uno, y qué ve de cada uno. Si de esta carta te ha quedado algo a medias, apuesto por el $d_0$ que sale de la raíz. Dímelo y lo hacemos con naranjas.
