# Carta del cuaderno C0.3

## La balanza y el espejo

*Para leer antes de abrir `C0.3_ecuaciones.ipynb`. Necesitas las cartas de C0.1, C0.2 y P0.3.*

---

Querido nieto:

A mucha gente se le cerró una puerta en el colegio el día que aparecieron las letras. Hasta ese día las matemáticas eran números, más o menos simpáticos. Y de pronto alguien escribió una *x* en la pizarra, dijo «hallar x», y media clase pensó: hasta aquí he llegado.

Si fuiste de esa mitad, esta carta es para ti. Y te traigo una noticia: **ya sabes álgebra**. Llevas usándola desde Py0.1. Cada vez que escribes `angulo = 60` estás poniendo un nombre a un número. Cada vez que escribes `total + angulo` haces cuentas con nombres en lugar de con números. Eso eran las letras de la pizarra. Nada más.

Hoy aprenderás a dar la vuelta a una frase para averiguar lo que no sabes. Y con esa sola herramienta tu mano hará algo que me parece de lo más bonito del curso: **mirarse, y saber cuánto ha doblado el dedo**, sin preguntárselo a ningún sensor.

Una hora larga, con una parada en medio.

> **Lo que necesitas de antes**
>
> **De C0.1:** la regla con la que el simulador mueve el dedo en cada paso: *ángulo nuevo = ángulo de antes + velocidad × tiempo del paso*. Un paso son 0,002 segundos.
>
> **De C0.2:** primero se multiplica y se divide; después se suma y se resta. En `28.6 + 90 * 0.34`, lo primero es la multiplicación. Las unidades también se dividen: filas entre segundos son filas por segundo.
>
> **De P0.1:** en una foto, subir es ir hacia filas más **pequeñas**.
>
> **De P0.3:** tu buscador suma las columnas y las filas de los píxeles rojos y reparte. Eso da el centro.

---

## Parte 1 · El muro

Un coche lleva dos horas de viaje a 90 kilómetros por hora. ¿Cuánto ha recorrido? 180 kilómetros. Fácil: multiplicas.

Ahora, la misma historia contada por otro. «Hemos recorrido 180 kilómetros en dos horas». ¿A qué velocidad iban? Has contestado 90 sin pestañear. ¿Pero qué has hecho? Tenías una regla que servía para calcular distancias, y la has usado **del revés**, para calcular velocidades.

Lo has hecho a ojo porque los números eran amables. Tu mano tiene reglas menos amables. Sabe calcular el ángulo nuevo a partir de la velocidad. Pero lo que tiene son ángulos, y lo que quiere es la velocidad. Sabe en qué fila ve su yema, y lo que quiere es el ángulo.

> Tengo una regla que va en un sentido. **¿Cómo se le da la vuelta, sin adivinar?**

---

## Parte 2 · Letras

### 2.1 · Nombres muy cortos

Coge la regla del simulador:

> ángulo nuevo = ángulo de antes + velocidad × tiempo del paso

Escribir eso veinte veces cansa. Así que se abrevia, como cuando apuntas «lech.» en la lista de la compra:

$$n = a + v \cdot t$$

| Letra | Qué guarda | De qué es |
|---|---|---|
| $n$ | el ángulo **n**uevo | grados |
| $a$ | el ángulo de **a**ntes | grados |
| $v$ | la **v**elocidad | grados por segundo |
| $t$ | el **t**iempo de un paso | segundos |

En voz alta: «ene es igual a, más uve por te». No es otro idioma. Es la misma frase, escrita con prisa.

El puntito $\cdot$ es «por». Se usa en lugar del aspa para que nadie la confunda con una equis. Y a veces ni se pone: $vt$, dos letras pegadas, también es $v$ por $t$. Igual que $3x$ es tres veces $x$.

Una letra es **una caja**, como las de Python, con un nombre de una sola letra. En Python, esa línea es `n = a + v * t`.

### 2.2 · Dos avisos

**Las letras cambian de trabajo.** Aquí la $a$ es el ángulo de antes. En C0.1, una $a$ era la orden. No hay un diccionario mundial de letras: cada ecuación trae el suyo, y la buena educación manda escribirlo al lado. Si ves una ecuación sin esa lista, no eres tonto por no entenderla. Falta información. **Pregunta.**

**El signo `=` vuelve a casa.** En Python, `=` es una orden: «guarda». En una ecuación es lo que era cuando tenías ocho años: **estas dos cosas valen lo mismo**. Por eso en Python puedes escribir `x = x + 1`, y en matemáticas sería un disparate: nadie vale lo mismo que él más uno.

---

## Parte 3 · La balanza

### 3.1 · La caja cerrada

Imagina una balanza antigua, de dos platos, en perfecto equilibrio. En el de la izquierda hay una caja cerrada y 5 pesas de un kilo. En el de la derecha, 12 pesas. ¿Cuánto pesa la caja, sin abrirla?

```text
        [caja] + 5 kg          12 kg
        ─────────────    =    ───────
                    \        /
                     \      /
                       ▲
```

Quitas 5 pesas de la izquierda. La balanza se va hacia la derecha. ¿Cómo la equilibras? Quitando otras 5 de la derecha. Ahora hay equilibrio otra vez: a un lado, la caja sola; al otro, 7 kilos.

La caja pesa 7. Acabas de **despejar**. Escrito con letras:

$$x + 5 = 12$$

$$x + 5 - 5 = 12 - 5$$

$$x = 7$$

A la caja cerrada se la llama **incógnita**, y suele ser una $x$. Despejar es dejarla sola en su plato. Y hay una única ley:

> **Lo que hagas en un plato, hazlo en el otro.**

A lo mejor en el colegio te dijeron que el 5 «pasa al otro lado restando». Es verdad que lo parece. Pero los números no pasean ni se cambian de camisa al cruzar el igual. Has quitado 5 de los dos platos; a la izquierda ya no se ve, y a la derecha sí. Quien aprende el paseo sin la balanza acaba, tarde o temprano, pasando algo que no tocaba.

### 3.2 · Cada cosa tiene su contraria

Para dejar sola a la $x$ hay que deshacer lo que le están haciendo. Cada gesto tiene su contrario, como abrochar y desabrochar:

| A la letra le están… | Se deshace… | Ejemplo |
|---|---|---|
| sumando 5 | restando 5 en los dos platos | $x + 5 = 12$, por tanto $x = 7$ |
| restando 5 | sumando 5 en los dos | $x - 5 = 12$, por tanto $x = 17$ |
| multiplicando por 3 | dividiendo entre 3 los dos | $3x = 12$, por tanto $x = 4$ |
| dividiendo entre 3 | multiplicando por 3 los dos | $x / 3 = 12$, por tanto $x = 36$ |

En el cuaderno, ese «por tanto» es una flecha doble: $\Rightarrow$.

Mira el tercero con pesas. Tres cajas iguales pesan 12 kilos. Repartes cada plato en tres montones y te quedas con uno: una caja, 4 kilos. Dividir también se hace en los dos platos.

### 3.3 · La ropa

¿Y si a la letra le han hecho **dos** cosas?

$$2x + 3 = 11$$

Lee la historia de la $x$: la multiplicaron por 2 y **después** le sumaron 3. ¿Por dónde empiezas a deshacer?

Por la mañana te pones primero la camisa y después el abrigo. Por la noche, lo primero que te quitas es **el abrigo**. No se puede sacar la camisa con el abrigo puesto. Lo último que entró es lo primero que sale.

1. Fuera el abrigo, el +3: $2x = 11 - 3 = 8$.
2. Fuera la camisa, el ×2: $x = 8 / 2 = 4$.

¿Y si empiezas por la camisa? Se puede, pero entonces hay que partir por 2 **todo** el plato, también el 3: $x + 1{,}5 = 5{,}5$. Da lo mismo, 4, con más lío. El error que comete casi todo el mundo es partir solo la $x$ y dejar el 3 entero. Es de los que vienen en la lista del cuaderno.

### 3.4 · El examen se corrige solo

Lo mejor de las ecuaciones: **no necesitas que nadie te diga si está bien**. Coges tu respuesta, la metes en la ecuación del principio y miras la balanza. ¿2 × 4 + 3 son 11? Sí. Ya está. No hace falta profesor.

En Python se pregunta con dos iguales: `2 * x + 3 == 11`, y contesta `True`.

*(El «Tu turno 1» es $4x - 6 = 30$. Primero en papel. Cuéntate la historia de la $x$ en voz alta, qué le hicieron primero y qué después, y ve quitando ropa. Luego comprueba tú, antes de que lo haga el corrector.)*

---

## Parte 4 · La velocidad del dedo

Volvemos a la mano. La regla decía $n = a + v \cdot t$. Pero ahora sabes el ángulo de antes, el de después y el tiempo. Lo que no sabes es la velocidad. La incógnita ya no se llama $x$: se llama $v$. **Da igual el nombre.** La incógnita es la que no conoces.

La historia de la $v$: la multiplicaron por $t$ y después le sumaron $a$. Fuera el abrigo, fuera la camisa.

1. Quita $a$ de los dos platos: $n - a = v \cdot t$
2. Divide los dos platos entre $t$:

$$v = \frac{n - a}{t}$$

La raya es una división: lo de arriba entre lo de abajo. «Ene menos a, entre te». Y léelo con palabras, porque ya lo conocías: lo que has avanzado, entre lo que has tardado. 180 kilómetros en 2 horas.

Comprobémoslo con el dedo. Está quieto en 0 grados. Le das la orden y dejas pasar un solo paso:

| | |
|---|---|
| Ángulo antes | 0,000000 grados |
| Ángulo después | 1,531183 grados |
| Tiempo | 0,002 segundos |
| 1,531183 entre 0,002 | **765,591421 grados por segundo** |
| La que tenía guardada MuJoCo | **765,591421 grados por segundo** |

*(Si haces la división en la calculadora te saldrá 765,5915. El ordenador lleva más decimales de los que enseña.)*

Es la misma, cifra por cifra. Y piensa en lo que ha pasado. El sensor da **ángulos**. No sabe nada de velocidades. Con dos lecturas y una frase vuelta del revés, has medido algo que ningún aparato te daba. Un robot de verdad hace esto a todas horas.

En Python, cuidado con los paréntesis: `(despues - antes) / 0.002`. La raya de la fracción los lleva escondidos, porque agrupa todo lo de arriba. Al pasarla a una sola línea hay que ponerlos. Sin ellos, Python dividiría primero `antes / 0.002`.

---

## Parte 5 · La cámara también mide velocidades

### 5.1 · La misma frase, otra historia

Ahora quítale el sensor a la mano. Solo tiene ojos. Hace una foto, espera un poco y hace otra.

![Dos fotos de la mano: en la primera, a los 10 pasos, la yema del índice está en la fila 212; en la segunda, a los 20, en la 102](imagenes/C0.3_dos_fotos.png)

En la primera, la yema está en la fila 212. En la segunda, en la 102. Entre las dos han pasado 10 pasos, 0,02 segundos. ¿A qué velocidad va **por la foto**?

$$v_{\text{foto}} = \frac{f_2 - f_1}{t}$$

Esos numeritos de abajo no son cuentas. Son apellidos: $f_1$, «efe uno», es la fila de la primera foto; $f_2$, la de la segunda. Lo que ha avanzado, entre lo que ha tardado:

> (102 − 212) / 0,02 = −110 / 0,02 = **−5500 filas por segundo**

Tres cosas que mirar en ese número.

**El signo.** Es negativo, y el dedo **sube**. No hay error: en la foto, subir es ir hacia filas menores. El signo cuenta hacia dónde.

**Las unidades.** Has dividido filas entre segundos: filas por segundo. No son grados. El sensor, entre esas dos fotos, da 1558 grados por segundo. Son dos descripciones del mismo movimiento, en dos idiomas.

**La frase es la misma.** Antes hablaba de ángulos y ahora habla de filas. Mañana hablará de euros al mes. Una ecuación no sabe de qué trata; es la forma de un razonamiento, y sirve para todo lo que tenga esa forma.

### 5.2 · La velocidad de en medio

Hay una letra pequeña. Entre una foto y otra, el dedo no ha ido siempre igual: arranca, acelera, frena. Lo que has calculado es la velocidad **media**. Si vas de un pueblo a otro a 90 de media, a ratos irías a 120 y a ratos estarías parado en un semáforo.

Lo he probado con las fotos cada vez más separadas, saliendo siempre de la misma primera foto:

| Separación | Lo que ve la cámara | Lo que dice el sensor |
|---|---|---|
| 1 paso | −6500 filas/s | 2007 grados/s |
| 2 pasos | −6750 filas/s | 1977 grados/s |
| 5 pasos | −6700 filas/s | 1852 grados/s |
| **10 pasos** | **−5500 filas/s** | **1558 grados/s** |
| 50 pasos | −890 filas/s | 230 grados/s |

Mira la última. Con las fotos muy separadas, el dedo ya ha llegado y lleva un buen rato quieto. La media cuenta ese descanso, y parece que iba despacísimo. Con las fotos más juntas te acercas a lo que pasaba de verdad en ese momento.

¿Entonces, cuanto más juntas, mejor? Casi. En un solo paso, la yema sube 13 filas. La cámara cuenta filas enteras: si se equivoca en una, ya es un error de más del 7 %. Y cada foto cuesta mucho, como viste en C0.1. **Demasiado separadas, no ves el instante; demasiado juntas, el redondeo se te come la medida.** Este tira y afloja te perseguirá toda la vida en los robots.

Lo importante: la mano puede saber lo deprisa que va **solo mirándose**. Hay robots sin sensor de velocidad, y lo hacen así.

*(El «Tu turno 2» es de columnas: de la 336 a la 310 en 0,1 segundos. Antes de calcular, decide el signo. ¿Hacia dónde va?)*

> **Buen sitio para parar.** Lo que viene es el corazón del cuaderno, y conviene llegar descansado.

---

## Parte 6 · El espejo

### 6.1 · La pregunta

Cierra los ojos y dobla el codo hasta la mitad. Sabes cuánto lo has doblado, sin mirar. Ahora imagina que no lo sintieras. Que tuvieras el brazo dormido y solo pudieras **verlo en un espejo**. ¿Podrías decir cuánto está doblado?

Sí. Más o menos. «Si la mano se ve a la altura del hombro, debe de estar así». Has visto tu brazo toda la vida y sabes qué aspecto tiene cada postura.

Tu robot puede hacer lo mismo. La cámara no ve grados: ve la yema en una **fila**. Lo que hace falta es una regla que convierta filas en grados. En P0.1 la mano sacó una, sola, a base de veinte intentos. En Py0.3 averiguó otra corrigiéndose. Hoy la vas a construir tú, a mano y con dos medidas.

### 6.2 · Dos mojones en el camino

Vas por una carretera antigua. En el mojón del kilómetro 28 hay una fuente, y en el del 59, un molino. Entre la fuente y el molino has contado 90 huecos entre torres de la luz. ¿Cuánto hay de una torre a la siguiente? Lo que hay entre los mojones, repartido entre 90.

De los apuntes de P0.1 cogemos dos mojones:

| Sensor | Fila donde la ve la cámara |
|---|---|
| 28,6 grados | 205 |
| 59,1 grados | 115 |

De uno a otro, el dedo sube 59,1 − 28,6 = **30,5 grados**. Y la yema sube en la foto 205 − 115 = **90 filas**. Fíjate en que la segunda resta se hace al revés, la de abajo menos la de arriba, para que lo que sube salga positivo.

Si 90 filas son 30,5 grados, una fila son 30,5 / 90 = **0,339 grados**.

¿Te suena de algo? En Py0.3 la mano llegó a 0,34 repasando quince veces sus apuntes. Tú has llegado casi al mismo sitio con una resta, otra resta y una división. Dos caminos: el que **tropieza hasta encontrar**, y el que **despeja**. Cuando hay una ecuación limpia, despejar gana de calle. Cuando no la hay, y con una mano entera no la habrá, solo queda tropezar con método.

### 6.3 · La regla

Ya se puede escribir. Primero en palabras, y despacio, porque aquí el cuaderno da un paso largo.

La cámara ve la yema en una fila cualquiera; llámala $f$. ¿Qué ángulo tiene el dedo?

1. Empieza en el primer mojón: allí la fila era 205 y el ángulo, 28,6.
2. ¿Cuántas filas hay desde el mojón hasta donde estás? **205 − $f$**. Si $f$ es 200, has subido 5.
3. Cada fila son 0,339 grados. Así que has subido (205 − $f$) × 0,339 grados.
4. Súmaselo a lo que marcaba el mojón.

$$\text{ángulo} = 28{,}6 + (205 - f) \cdot 0{,}339$$

*Lo del mojón, más lo que he andado desde él.* Es otra vez *lo nuevo = lo de antes + un cambio*. Pruébala con el propio mojón: si $f$ es 205, el paréntesis vale 0 y sale 28,6. Con el otro, si $f$ es 115, son 90 filas, 30,5 grados: sale 59,1. En los dos mojones acierta, porque está hecha con ellos.

¿Y si la yema está por debajo del mojón, en la fila 220? El paréntesis da −15, y se restan grados. El signo se encarga solo.

### 6.4 · La prueba

Acertar en los mojones no tiene mérito. Hay que probarla donde no la hemos ayudado. Le pedimos al dedo 45 grados y miramos la foto: la yema está en la fila 158.

> 28,6 + (205 − 158) × 0,339 = 28,6 + 47 × 0,339 = **44,5 grados**

El sensor, que no ha intervenido en la cuenta, dice **43,8**.

Menos de un grado de diferencia. Para un momento en esto. **La mano se ha mirado y ha sabido cómo está.** El sensor solo ha servido para corregir el examen. Ver el cuerpo y sentirlo han dado casi la misma respuesta, y de eso trata todo lo demás.

### 6.5 · Del revés: ¿dónde me veré?

La regla va de fila a ángulo. Dale la vuelta. «Quiero poner el dedo a 50 grados. ¿En qué fila me voy a ver?». Hay que despejar $f$, y está bien abrigada. Vamos prenda a prenda, con el 50 puesto, para que no se pierda nadie:

$$50 = 28{,}6 + (205 - f) \cdot 0{,}339$$

1. Fuera el 28,6, que se sumaba: 50 − 28,6 = 21,4. Son los grados que hay que andar desde el mojón.
2. Fuera el 0,339, que multiplicaba: 21,4 / 0,339 = 63,1. Son las **filas** que hay que subir.
3. Queda 63,1 = 205 − $f$. ¿Qué fila es la que está 63,1 filas por encima de la 205? 205 − 63,1 = **141,9**.

El tercer paso es donde se tropieza todo el mundo, porque la $f$ lleva un menos delante. Hazlo con pesas. Tienes 8 = 205 − $f$. «A 205 le quito algo y me quedan 8». ¿Qué le he quitado? 197, que es 205 − 8. Si quieres verlo en la balanza: suma $f$ en los dos platos, y queda 8 + $f$ = 205; quita 8 de los dos, y $f$ = 197.

Con letras, para cualquier ángulo:

$$f = 205 - \frac{\text{ángulo} - 28{,}6}{0{,}339}$$

La ecuación dice 141,9. La cámara, cuando el dedo llega, dice **143**. A una fila.

Mira lo que has hecho, porque tiene nombre y es enorme. **Antes de moverse, la mano ha dicho dónde se iba a ver.** Eso es una **predicción**. Después ha mirado. Y la diferencia entre lo que esperaba y lo que ha visto es justo la señal con la que, en la etapa 3, aprenderá.

*(El «Tu turno 3» es lo que hacía la mano en P0.1: quiero verme en la fila 150, ¿qué ángulo pongo? ¿Cuál de las dos ecuaciones necesitas? Antes de escribir, piensa qué sabes y qué buscas. Te saldrá algo menos de los 48,0 que eligió ella. No os contradecís: ella hablaba de la orden, y tú del ángulo que marca el sensor, que se queda siempre alrededor de un grado por debajo.)*

---

## Parte 7 · Dónde deja de ser verdad

Una regla con dos mojones y una resta no puede ser perfecta. Vamos a ver dónde falla, con todo el recorrido del dedo:

| Orden | Fila | La regla dice | El sensor dice | Error |
|---|---|---|---|---|
| 0 | 284 | 1,8 | −1,5 | 3,3 |
| 15 | 249 | 13,7 | 13,5 | 0,2 |
| 30 | 205 | 28,6 | 28,6 | 0,0 |
| 45 | 158 | 44,5 | 43,8 | 0,7 |
| 60 | 115 | 59,1 | 59,1 | 0,0 |
| 75 | 82 | 70,3 | 74,4 | −4,1 |
| 90 | 61 | 77,4 | 89,8 | **−12,4** |

![La recta de la ecuación y la curva de lo que marca el sensor: van pegadas entre los 15 y los 60 grados, y al final la curva se escapa hacia arriba](imagenes/C0.3_la_recta.png)

En medio van tan pegadas que casi no se distinguen. Al final, la verdad se levanta y la regla sigue recta, tan convencida.

¿Por qué? La regla da por hecho que **cada fila son siempre 0,339 grados**. Es el reloj de agujas de la primera carta: cuando la aguja está tumbada, un minuto la hace subir mucho; cuando está casi vertical, un minuto apenas la sube. El dedo, cerca de los 90 grados, se dobla y se dobla y la yema casi no cambia de fila. Allí cada fila vale muchos más grados que 0,339. La regla no lo sabe.

Este dibujo vale por medio curso. Quédate con tres cosas.

**Primera.** Un **modelo** es una ecuación que imita la realidad. La imita bien **en el barrio donde se midió**. Fuera de él no sabe nada, y no te avisa. Contesta con la misma seguridad cuando acierta y cuando falla por 12 grados.

**Segunda.** Un modelo se examina **con casos que no usó para estudiar**. Los errores de 0,0 de la tabla no son un éxito: son los mojones. Presumir de ellos es presumir de haber aprobado un examen cuyas respuestas tenías. Los que cuentan son los otros cinco.

**Tercera.** Para hacerlo mejor, hace falta algo que sepa **doblarse**. En el tema 0.5 dibujarás esta curva tú. En la etapa 2 entenderás de dónde sale su forma. Y en la 3 verás a una red aprenderla sola, a base de ejemplos.

---

## Parte 8 · Cuatro ecuaciones que ya tenías

Todas las cuentas de estas semanas son ecuaciones, y todas se pueden leer en los dos sentidos.

**Pasos y tiempo.** Segundos = pasos × 0,002, o sea, $s = p \cdot 0{,}002$. ¿Cuántos pasos son 3 segundos? Fuera la multiplicación: $p = 3 / 0{,}002 = 1500$.

**Grados y radianes.** $g = r \cdot 57{,}3$. Al revés, $r = g / 57{,}3$. 60 grados son 1,047 radianes. Tu mano hace esta cuenta cada vez que le mandas un ángulo.

**El centro de la yema.** Tu buscador hacía $c = S / k$: la columna del centro es la suma de columnas entre cuántos píxeles hay. Al revés, $S = c \cdot k$. Con centro 336 y 1510 píxeles, la hucha tenía unos 507 360. Es saber, por lo que ha tocado a cada uno, cuánto había en total.

*(Mira la letra $k$. En Py0.3 eran los grados por fila y aquí es cuántos píxeles hay. Te lo dije: cada ecuación trae su lista.)*

**La regla del color.** `verde * 3 < rojo`. Aquí no hay un igual, sino un «menor que». La balanza **no** está equilibrada: está inclinada, y sabes hacia qué lado. Se llama **inecuación**, y se despeja casi igual, porque si haces lo mismo en los dos platos, sigue inclinada hacia el mismo lado. Dividiendo entre 3: el verde es menor que un tercio del rojo. Es lo que veníamos diciendo con palabras.

Casi igual. Hay **una** excepción: si multiplicas o divides los dos lados por un número **negativo**, el signo se da la vuelta. $3 < 5$, pero $-3 > -5$.

Que no se quede en regla. Tener 5 euros es mejor que tener 3. Pero **deber** 5 es peor que deber 3. Al cambiar «tener» por «deber», el que iba ganando pasa a ir perdiendo. En la recta de los números, multiplicar por −1 es ponerle un espejo en el cero: el que estaba más a la derecha queda más a la izquierda.

---

## Parte 9 · Los tropiezos de siempre

| El tropiezo | Cómo se ve | Qué ha pasado |
|---|---|---|
| Tocar un solo plato | De $x + 5 = 12$ a $x = 12$ | Has quitado el 5 de un lado y no del otro |
| Partir solo un trozo | De $2x + 3 = 11$ a $x + 3 = 5{,}5$ | Al dividir se divide **todo** el plato, también el 3 |
| Perder los paréntesis | `n - a / t` | Python divide primero, y solo divide la `a` |
| Perder el signo | De $8 = 205 - f$ a $f = 213$ | Es 205 − 8, 197 |
| Mezclar unidades | Grados por segundo con milésimas | La sonda de Marte. Ponlo todo en lo mismo antes de empezar |

Para los cinco hay la misma medicina: **mete el resultado en la ecuación del principio y mira la balanza.** Con $f = 213$: 205 − 213 son −8, no 8. Pillado en dos segundos.

---

## Parte 10 · Lo que está simplificado

- La velocidad que ve la cámara es una **media** entre dos fotos. Para la de un instante hacen falta las derivadas, en el tema 1.1.
- La regla del ángulo es una **recta con dos puntos**. Enseña la idea. No la uses en serio fuera del barrio de 15 a 60 grados.
- El **57,3** está redondeado. De dónde sale, en el tema 1.4.
- Las **inecuaciones** solo se han saludado.

---

## Parte 11 · Por dentro: el código

De consulta. Los bloques A a G de la celda del taller son los de siempre. Lo nuevo son cuatro órdenes para medir:

| Orden | Qué hace |
|---|---|
| `empezar(orden)` | Pone la mano al principio y manda la orden al índice, sin que corra el tiempo |
| `medir_un_paso()` | Lee el ángulo, da un paso, lo vuelve a leer y mira la velocidad que tenía guardada MuJoCo. Vuelve con **tres** datos en la bandeja, y tú los repartes en tres cajas |
| `dos_fotos()` | Manda el índice a 60, espera 10 pasos, foto, otros 10, foto. Enseña las dos y entrega las dos filas y los dos ángulos |
| `donde_lo_ve(angulo)` | Manda el índice a un ángulo, espera 2 segundos y entrega la fila donde lo ve la cámara y lo que marca el sensor |

Y las dos ecuaciones de la Parte 6, en Python, tal cual:

```python
angulo = 28.6 + (205 - fila) * grados_por_fila
fila   = 205 - (angulo - 28.6) / grados_por_fila
```

Ponlas una encima de la otra y míralas un rato. Son la misma frase, dicha en los dos sentidos.

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Ecuación | Una balanza equilibrada: dos cuentas que valen lo mismo |
| Incógnita | La caja cerrada; la letra que no conoces |
| Despejar | Dejarla sola en su plato, quitándole la ropa de fuera hacia dentro |
| Operación contraria | La que deshace otra: sumar y restar, multiplicar y dividir |
| Comprobar | Meter el resultado al principio y mirar la balanza |
| Velocidad media | Lo avanzado entre lo tardado |
| Modelo | Una ecuación que imita la realidad, en el barrio donde se midió |
| Predicción | Lo que el modelo dice **antes** de mirar |
| Inecuación | Una balanza inclinada: una cuenta es menor que otra |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Preparar el taller | Recuadro del principio |
| 2. Letras que guardan números | Parte 2 |
| 3. Una ecuación es una balanza | Parte 3 |
| 4. La velocidad del dedo, despejada | Parte 4 |
| 5. La cámara también mide velocidades | Parte 5 |
| 6. Deducir el ángulo de una foto | Partes 6 y 7 |
| 7. Más ecuaciones del curso | Parte 8 |
| 8. Errores típicos | Parte 9 |
| 9 a 11. Simplificado, por dentro y palabras | Partes 10, 11 y 12 |

El cuaderno pide entre una hora y hora y media.

La imagen para llevarte son dos. Una balanza antigua, con una caja cerrada en un plato, y tú quitando pesas de los dos lados, sin prisa, hasta que la caja se queda sola. Y una mano delante de un espejo, que mira dónde está su yema y dice, sin que nadie se lo sople: «cuarenta y cuatro y medio».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Con esta se acaba el tema 0.3. En el 0.4 cambiamos el orden: primero va la carta de Python. Trata de los errores, de esos mensajes en rojo que asustan tanto y que, bien leídos, son la nota más amable que te va a dejar nunca un ordenador. Después curaremos tres programas enfermos de la mano. Y si las letras te siguen dando respeto, dime en qué línea. Suele ser siempre la misma, y se arregla con pesas.
