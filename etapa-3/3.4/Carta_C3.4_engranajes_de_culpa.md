# Carta del cuaderno C3.4

## El reloj por dentro

*Para leer antes de abrir `C3.4_engranajes_de_culpa.ipynb`. Va después de la carta de P3.4.*

---

Querido nieto:

Mi padre tenía un reloj de bolsillo que se le paró. En vez de llevarlo al relojero, lo abrió en la mesa de la cocina, con un cuchillo de untar. Yo tendría ocho años. Dentro había una fila de ruedecitas doradas, cada una mordiendo a la siguiente.

«Mueve esta», me dijo, y me dio un palillo. Empujé la primera, un pelín. La segunda dio un saltito. La tercera, un salto. La última **dio media vuelta**.

Y entonces hizo una cosa que no se me ha olvidado. Señaló la última y me preguntó: «si quiero que *esta* se mueva así, ¿cuánto tengo que tocar cada una de las otras?». Empezó a contar dientes. Pero no desde el principio. **Desde el final hacia atrás.**

Luego encontró la avería. A una de las ruedas de en medio le faltaba un diente. Todo lo que había antes giraba tan contento. Y nada llegaba al otro lado.

Las tres cosas están en la carta de hoy. Por qué las culpas se multiplican. Por qué se cuentan hacia atrás. Y qué pasa cuando a una neurona le falta un diente.

Una hora de lectura. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P3.4:** una neurona es multiplicar, sumar y doblar. La culpa viaja hacia atrás en cuatro pasos. La que estaba callada no tiene culpa.
>
> **De C3.3:** los dos eslabones: si uno mueve a otro, y ese a otro, se multiplican.
>
> **De C2.3:** una reductora multiplica etapa a etapa.
>
> **De C1.1:** una derivada es por cuánto se multiplica una pizca.

---

## Parte 1 · El muro

En P3.4 repartiste la culpa con tres multiplicaciones, y funcionó. Un buen aprendiz se queda ahí. Tú no.

> **¿Por qué son multiplicaciones? ¿Por qué hacia atrás? ¿Y por qué hace falta el dichoso codo?**

Empezamos por el final.

---

## Parte 2 · Sin codo no hay red

### 2.1 · Cambiar de moneda

Vas a viajar. En el banco te cambian euros por dólares: cada euro, 2 dólares, y te regalan 1. Con los dólares vas a otra ventanilla y te dan 3 coronas por dólar, pero te cobran 4 de comisión. ¿Cuántas coronas te dan por *x* euros?

```text
   dólares   =   2·x + 1
   coronas   =   3 · (2·x + 1)  −  4   =   6·x − 1
```

Dos ventanillas, dos comisiones, y al final… **una sola ventanilla** que da 6 coronas por euro y se queda 1. Las otras dos te las podías haber ahorrado.

Pon veinte ventanillas. Da lo mismo. Siempre hay *una* que hace el trabajo de todas. **Recta de recta es recta.**

*(El «Tu turno 1» es hacer esa cuenta con letras: `a2·(a1·x + b1) + b2`. Quítale el paréntesis con lápiz antes de escribir nada. Lo que quede pegado a la *x* es la inclinación, y lo que quede suelto, la altura.)*

Después la celda encadena **cien** capas sin codo, con números al azar. ¿Qué sale? Una recta. Con inclinación −0,000000000000000000000001. Cien capas de trabajo para dibujar una mesa.

### 2.2 · Lo único que importa

Las mismas cuatro neuronas, sin codo y con codo:

![A la izquierda, cuatro neuronas sin codo dibujan una recta. A la derecha, las mismas cuatro con codo dibujan una línea quebrada](imagenes/C3.4_sin_codo_y_con_codo.png)

El codo parece un detalle tonto. Es *la función más tonta del mundo*, te dije. Y es **lo único** que separa una red neuronal de una regla de tres. Todo lo demás son ventanillas de cambio.

> **Apilar rectas da una recta. Los codos son lo que da forma.**

---

## Parte 3 · La regla de la cadena

### 3.1 · Ruedas

Tres ruedas dentadas en fila. Si la primera da una vuelta, la segunda da 3. Por cada vuelta de la segunda, la tercera da 2. Mueves la primera **una pizca**. ¿Cuánto se mueve la última?

3 × 2 = **6 pizcas**. No 5. Cada vuelta de la primera son tres de la segunda, y *cada una de esas tres* son dos de la tercera.

Eso es la **regla de la cadena**. Entera. Suena a algo terrible de la universidad, y es contar dientes:

> **Si una cosa mueve a otra, y esa a otra, lo que cambia la última es el producto de lo que cambia cada eslabón.**

### 3.2 · Con funciones

Una derivada es justo eso, por cuánto se multiplica una pizca. Así que cada función es una rueda. El cuaderno pone tres seguidas:

```text
   x  ───►  u = 3·x + 1  ───►  s = codo(u)  ───►  C = (s − 10)²
```

| La rueda | Por cuánto multiplica una pizca |
|---|---|
| *u = 3x + 1* | **3** |
| *s = codo(u)* | **1** si *u* es positivo. **0** si es negativo |
| *C = (s − 10)²* | **2 · (s − 10)**. Lo de siempre: dos veces el fallo |

La del medio es la curiosa. Por encima del cero, el codo deja pasar tal cual: una pizca es una pizca. Por debajo está plano: muevas lo que muevas, sale cero. Es la rueda sin dientes.

Con *x = 5*, a mano. *u* = 16. *s* = 16. Se ha pasado por 6. Las tres ruedas: 3, 1 y 2 × 6 = 12. El producto, **36**. Si subo *x* una pizca, el castigo sube 36.

*(El «Tu turno 2» es ese producto, para cualquier *x*. El del codo es `(u > 0)`, que al multiplicar vale 1 o 0.)*

Prueba ahora con *x = −1*. *u* = −2, el codo dice 0, y la rueda del medio vale **0**. Tres por cero por lo que sea: **cero**. La neurona está callada, y aunque la empujes una pizca, sigue callada. Por ahí no pasa nada. Guárdatelo para la Parte 7.

### 3.3 · ¿Por qué hacia atrás?

El producto es el mismo se cuente por donde se cuente. ¿Por qué mi padre empezaba por el final?

Porque en una red hay **miles** de mandos al principio, y **un solo** número al final. Si vas hacia delante, tienes que hacer el viaje entero *una vez por cada mando*. Si vas hacia atrás, la culpa de la salida la calculas **una vez**, y sirve para todos los de la capa anterior. Y la de cada neurona, una vez, y sirve para todos sus pesos.

Es la diferencia entre averiguar tu árbol genealógico preguntando casa por casa a todo el pueblo si es tu bisabuelo, o preguntarle a tu madre.

Lo he medido, con la función `a_tientas` contra la tuya:

| Mandos de la red | Hacia atrás | Uno por uno | Veces más lento |
|---|---|---|---|
| 37 | 0,02 milésimas | 0,6 | 26 |
| 301 | 0,05 | 9,8 | 210 |
| 3 001 | 0,38 | 703 | **1 844** |

Cuanto más grande la red, más grande la diferencia. Con mil millones de mandos, hacia atrás se tarda *un rato*. Uno por uno, no lo verían tus nietos.

Las matemáticas de esto tienen tres siglos. El truco que ha cambiado el mundo es **el orden**.

---

## Parte 4 · Una red entera, con lápiz

La red más pequeña que puede haber. Una entrada, una neurona, una salida. Y números enteros. Voy a hacer yo una, y el cuaderno te pondrá otra a ti.

```text
   x = 1  ──( w = 2,  b = 1 )──►  z  ──codo──►  s  ──( v = 3,  c = −2 )──►  salida

   la verdad es 5
```

**Hacia delante.**

```text
   z       =  2 × 1 + 1     =   3
   s       =  codo(3)       =   3          es positivo, habla
   salida  =  3 × 3 − 2     =   7          y tenía que salir 5: se pasa por 2
```

**Hacia atrás.** Los cuatro pasos del restaurante:

```text
   culpa de la salida    =   2 × 2           =    4
   culpa de v            =   4 × 3 (lo que dijo, s)      =   12
   culpa de la neurona   =   4 × 3 (su v) × 1 (habló)    =   12
   culpa de w            =   12 × 1 (la entrada)         =   12
```

La de *b* es la de la neurona, 12. La de *c*, la de la salida, 4.

**Un paso.** Con un paso de 0,01, cada mando menos su culpa:

```text
   w:  2 − 0,12 = 1,88       b:  1 − 0,12 = 0,88
   v:  3 − 0,12 = 2,88       c: −2 − 0,04 = −2,04
```

¿Ha servido de algo? Vuelve a pasar el 1. *z* = 2,76. *Salida* = 2,88 × 2,76 − 2,04 = **5,91**. Antes decía 7. La verdad es 5. **Ha aprendido.** Delante de tus narices, con un lápiz.

*(El «Tu turno 3» es lo mismo con otros números: siete casillas. Coge papel. No mires la solución hasta tener las siete. Es el ejercicio que más vale de toda la etapa.)*

Quien puede hacer esto a mano entiende las redes. Lo demás es tener más números.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Muchas ventanillas que son una. Ruedas que se multiplican. Contar desde el final. Y una red que ha aprendido con un lápiz.

---

## Parte 6 · Con codos se dibuja cualquier cosa

### 6.1 · Más codos, más escalera

En P3.4, doce neuronas dibujaron la curva del dedo. ¿Es que era una curva fácil? No. Con **suficientes** codos se imita cualquier curva que no dé saltos. Tanto como quieras. Está demostrado, y se llama *teorema de aproximación universal*. Mi tío lo decía con menos palabras.

![La misma curva imitada con 4, 8, 16 y 32 puntos unidos por rectas. Con 4 no se parece en nada, y con 32 no se distingue](imagenes/C3.4_regla_de_carpintero.png)

*(El «Tu turno 4» coloca los codos repartidos entre 0 y 1 con `np.linspace`. La función que une puntos con rectas ya existe: `np.interp`.)*

| Codos | Error |
|---|---|
| 4 | 0,387 |
| 8 | 0,065 |
| 16 | 0,015 |
| 32 | 0,0034 |
| 64 | 0,0008 |

Desde el 8, cada vez que **doblas** los codos, el error se divide más o menos entre **cuatro**. ¿Por qué cuatro? Estira un hilo entre dos puntos de un arco, y mira cuánto se separan en el centro. Coge la mitad del arco. El hilo es la mitad de largo, *y además* el trozo es más plano. Mitad por mitad. Es una ganga: pocas cosas mejoran tan deprisa.

### 6.2 · Lo que el teorema no dice

Aquí se confunde mucha gente, algunos con corbata. El teorema dice que **existe** una red que lo hace. No dice que tu entrenamiento la vaya a encontrar. Y no dice ni una palabra de lo que hará **donde no hay datos**. Que exista una combinación que abre la caja fuerte no quiere decir que la tengas.

### 6.3 · Doblar un papel

¿Y con dos entradas? Entonces lo que se dobla ya no es una línea. Es **un papel**. Cada neurona pone un **doblez** recto, de lado a lado, y la suma es un papel arrugado:

![Tres papeles vistos desde arriba. Con una neurona hay un solo doblez recto; con tres, tres dobleces; con doce, un papel lleno de pliegues](imagenes/C3.4_papel_doblado.png)

El color es la altura del papel. Las rayas, los dobleces. *Coge un folio, arrúgalo en una bola y ábrelo: eso es una red de dos entradas.* Con cuatro, como las de un dedo, no se puede dibujar. Pero es lo mismo: un espacio lleno de dobleces planos.

### 6.4 · Contar mandos

¿Cuántos mandos tiene una red? En la capa oculta, cada neurona tiene un peso **por entrada**, más su sesgo. A la salida, cada salida tiene un peso **por neurona**, más su sesgo.

*(El «Tu turno 5» es esa suma de dos productos.)*

| La red | Mandos |
|---|---|
| La de P3.4: 1 entrada, 12 neuronas, 1 salida | 37 |
| Un dedo: 4 motores, 64 neuronas, x, y, z | 515 |
| Una foto entera y 100 neuronas | **51 840 403** |

Mira la última. Enchufar una foto a una red de estas son cincuenta millones de mandos *solo para empezar*. Es un disparate. En el 3.8 verás la idea que lo evita, y es de las más bonitas del curso.

---

## Parte 7 · Neuronas que se mueren

### 7.1 · La rueda sin diente

En P3.4 había neuronas que no servían para nada. Vamos a mirarlas de cerca. El cuaderno entrena la red del **pulgar** con solo cuatro neuronas y seis semillas, y apunta cuánto habla cada una:

| Semilla | Falla | Cuánto habla cada neurona |
|---|---|---|
| **0** | **8,9** | **muerta** · siempre · siempre · siempre |
| 1 | 1,9 | 97 % · 57 % · 20 % · 53 % |
| 2 | 0,9 | siempre · 75 % · 37 % · 53 % |
| 3 | 2,7 | 53 % · 47 % · **muerta** · 43 % |
| 4 | 0,9 | **muerta** · 48 % · 52 % · 25 % |
| 5 | 1,1 | 75 % · 52 % · 12 % · 38 % |

Hay tres clases de neurona:

- **Las que hablan a veces.** Tienen su codo en medio de los datos. Son las **únicas que doblan**.
- **Las que hablan siempre.** Su codo está fuera. Para estos datos, son una recta. Una ventanilla.
- **Las muertas.** No hablan **nunca**. Su *z* es negativa en todos los ejemplos. La rueda del medio vale cero, y no les llega ninguna culpa. Como no les llega culpa, no se mueven. Como no se mueven, siguen muertas. **Para siempre.**

Es una trampa redonda. Nadie les dice que lo hacen mal, porque no hacen nada.

![Las redes de la semilla 0 y la semilla 2. La primera es una recta que cruza la curva del pulgar. La segunda se dobla y la sigue](imagenes/C3.4_la_red_que_no_dobla.png)

Mira la semilla 0. Falla 8,9 píxeles. ¿Y la mejor recta posible? **8,9.** Clavado. Ninguna de sus cuatro neuronas dobla. Ha dejado de ser una red. Puedes entrenarla cien años.

### 7.2 · ¿Pasa mucho?

El cuaderno enseña seis semillas, y me dio curiosidad. He probado **sesenta**, con redes de distinto tamaño, y he contado las que fracasan:

| Neuronas | Fracasan | Muertas | Las que doblan, de media |
|---|---|---|---|
| 2 | **13 de 60** | 17 % | 1,2 |
| 4 | 1 de 60 | 11 % | 3 |
| 8 | 1 de 60 | 16 % | 6 |
| 16 | 0 | 18 % | 12 |
| 32 | 0 | **46 %** | 16 |

Con dos neuronas, una de cada cinco redes nace coja. Con cuatro, solo una de sesenta. Y resulta que es la semilla 0, la primera que prueba el cuaderno. Mira que hay puntería.

Pero fíjate en la última fila. Con 32 neuronas **se muere casi la mitad**. Y no importa nada, porque quedan 16 que doblan. Es la solución de la naturaleza: un roble tira miles de bellotas.

Hay otras dos. Empezar con los codos **repartidos** entre los datos, en vez de donde caigan. O usar un codo **con una gotera**: que por debajo de cero no dé cero, sino un poquito. Así siempre pasa algo de culpa, y ninguna rueda se queda sin dientes del todo. En el 3.11 provocarás la avería a propósito.

> **Por una neurona callada no pasa la culpa. Si calla siempre, no aprende nunca.**

---

## Parte 8 · Los tropiezos de siempre

| El tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Empezar con todos los mandos a cero | Todas reciben la misma culpa y son siempre iguales | Al azar, y distintos |
| Olvidar el codo | La red no pasa de recta, por grande que sea | Un codo después de cada capa, menos en la salida |
| Poner un codo en la salida | Nunca podrá decir un número negativo | La última capa, sin codo |
| «Tiene más mandos, luego es mejor» | Se aprende los datos de memoria | En el 3.5 |
| Buscar qué significa un peso suelto | No significa nada solo | Hazle pruebas a la red entera |

---

## Parte 9 · Lo que está simplificado

- **El codo no es el único.** Durante décadas se usaron curvas suaves en forma de S. Tienen un problema, y ya puedes entenderlo: su rueda multiplica, *como mucho*, por 0,25. Con una capa no pasa nada. Con diez seguidas, 0,25 × 0,25 × … diez veces: a la primera capa le llega **una millonésima** de la culpa. No aprende. El codo deja pasar la culpa **entera**, por un 1. Se impuso hacia 2011, y es una de las razones de que hoy haya redes de cien capas.
- **La derivada del codo justo en el 0** no existe: hay una esquina. En la práctica da igual, y se pone un 0.
- **Una capa basta, en teoría.** En la práctica, varias capas pequeñas dibujan formas complicadas con muchos menos mandos. *Dobla un folio, y sin abrirlo dóblalo otra vez, y otra. Con tres dobleces, al abrirlo, hay siete.*
- **La neurona biológica** no da un número: da chispazos, a su ritmo, y cambia con la química de alrededor.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques anteriores son los de P3.4.

| Orden | Qué hace |
|---|---|
| `entrenar_red(…)` | La red de P3.4 en una sola función, y además devuelve lo que dice cada neurona |
| `papel_doblado(…)` | Suma varios dobleces al azar y pinta la altura del papel |
| `contour(…, levels=[0])` | Dibuja la línea donde algo vale cero: ahí está el doblez |

| En las celdas | Qué es |
|---|---|
| `lambda x: …` | Una función de una línea |
| `(dicen > 0).mean(axis=0)` | De cada neurona, en qué parte de los ejemplos habla |
| `f"{a:.2g}"` | El número con dos cifras, aunque sea enorme o diminuto |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Regla de la cadena | Lo que cambia el final es el producto de lo que cambia cada eslabón. El reloj |
| Función de activación | El codo, o cualquier otra manera de doblar |
| Aproximación universal | Con suficientes codos se imita cualquier curva sin saltos |
| Neurona muerta | La que calla con todos los datos, y por eso no aprende |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro y Parte 1 |
| 2. Sin codo no hay red | Parte 2 |
| 3. La regla de la cadena | Parte 3 |
| 4. Una red entera, a mano | Partes 4 y 5 |
| 5. Con codos se dibuja cualquier cosa | Parte 6 |
| 6. Neuronas que se mueren | Parte 7 |
| 7 y 8. Errores típicos y simplificado | Partes 8 y 9 |
| 9 y 10. Por dentro y palabras | Partes 10 y 11 |

Hora y tres cuartos. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: una mesa de cocina, un reloj abierto con un cuchillo de untar, y un niño con un palillo, empujando la primera rueda. Al otro lado, la última da media vuelta.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Ya sabes todo lo que hay dentro. Todo. Ahora te mereces una herramienta que haga las culpas por ti: en P3.5 llega **PyTorch**, y con ella la mano aprenderá a saber dónde está su yema **en el espacio**, en milímetros, con los ojos cerrados. Si solo haces una cosa de esta carta, que sea la Parte 4 con un lápiz. Y luego la tuya, la del cuaderno. Con esas dos hechas, ya no te asusta nadie.
