# Carta del cuaderno P4.4

## La cuerda del pozo

*Para leer antes de abrir `P4.4_que_no_se_me_caiga.ipynb`. Va después de la carta de C4.3.*

---

Querido nieto:

En casa de mis padres el agua salía de un pozo. Un cubo, una polea y una cuerda. Mi madre lo subía cantando. Yo tenía siete años y quise probar.

La primera vez apreté poco. El cubo pesaba más que yo, y la cuerda salió corriendo entre mis manos. Aún me acuerdo de la quemadura.

La segunda vez apreté con toda mi alma. La cuerda no se movió ni un pelo. Subí un cubo. Subí dos. Al tercero ya no podía ni cerrar los dedos.

Mi madre se rio y me enseñó sus manos. No apretaba como yo. Apretaba **un poco más de lo justo**. Y las mañanas de helada, con la cuerda mojada, sin que nadie le dijera nada, apretaba más. Nunca supo explicarme cuánto. «Tú la notas, y ella te lo dice.»

Hoy nuestra mano aprende a oír lo que dice la cuerda. Y a diferencia de mi madre, va a saber decirnos el número.

La carta se lee en hora y cuarto. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C4.1:** la fuerza normal, la que empuja de frente, y la tangencial, la que va a lo largo.
>
> **De C1.4:** si sabes el alto y el ancho, el arco tangente te da el ángulo. `np.arctan2(alto, ancho)`.
>
> **De P4.2:** un temblor no es una noticia. Y el truco de buscar *qué ha cambiado*.

---

## Parte 1 · El muro

Coge un vaso. Ya está. No lo has pensado, y acabas de resolver un problema bien difícil. Si aprietas poco, se cae. Si aprietas mucho, y es de plástico, lo aplastas. ¿Cuánto es lo justo?

*Depende de lo que pese*, dirás. Vale. Pero coge ahora el mismo vaso con las manos llenas de jabón. Pesa lo mismo. Y ya no es lo mismo.

Aquí tienes a nuestra mano con una lámina de cristal encima de la yema del índice. La marca azul está pintada en la lámina. Alguien tira de ella hacia un lado, despacito.

![Dos fotos de cerca de la yema roja del índice bajo una lámina transparente con una marca azul. Antes del tirón la marca está en el centro de la yema. Después, se ha ido hacia un lado](imagenes/P4.4_la_lamina_se_va.png)

Se le ha ido. La yema no se ha movido, y la marca sí. ¿Qué tendría que haber hecho? Apretar más. ¿Cuánto más? Con los datos que tiene, no hay manera de saberlo. Nadie le ha dicho de qué está hecha la lámina, y a la vista todas las láminas son iguales.

> **¿Cómo sabe una yema cuánto tiene que apretar una cosa que no ha tocado nunca?**

---

## Parte 2 · Agarrada, y de pronto suelta

### 2.1 · Una piel mejor

La piel de P4.1 solo notaba lo que la empujaba **de frente**. Con eso no hay nada que hacer hoy, porque lo que se escapa, se escapa **de lado**.

Así que la mano estrena otra. Mide las dos cosas:

- **N**, de *normal*: con cuánto aprieta la lámina, de frente.
- **T**, de *tangencial*: con cuánto tira, de lado.

Se llama sensor de tres ejes, y existe. Tiembla un poquito, como todos.

*(Hazlo tú antes de seguir. Aprieta la yema contra la mesa y tira del dedo hacia un lado, muy despacio. Al principio no resbala: la yema se queda pegada y el dedo se tuerce. Sigues, sigues… y de golpe, ¡zas!)*

### 2.2 · Leer la gráfica como un cuento

![Dos líneas. La azul, lo que aprieta, va plana en 1 newton. La naranja, lo que tira, sube en cuesta hasta la raya de 1,3 milímetros. Desde ahí las dos se quedan arriba y pegan saltos](imagenes/P4.4_la_historia_de_un_resbalon.png)

La lámina es de cartón. Aprieta 1 newton, y alguien la arrastra un centímetro por segundo. Lee de izquierda a derecha.

**Primer acto.** La naranja sube en cuesta. La yema se ha agarrado, la lámina se la lleva, el dedo se tuerce, y tira para volver a su sitio. Cuanto más se tuerce, más tira. (No empieza en cero, sino en 0,2, porque la yema es redonda y la lámina se apoya un poco ladeada.)

**Segundo acto.** A los 1,3 milímetros deja de subir. Ha llegado a 0,54 newtons, y ya no hay más. **Ha resbalado.**

**Tercer acto.** Las dos líneas se ponen nerviosas. La yema va dando saltitos: se agarra, se suelta, se agarra, se suelta. Es la tiza cuando chirría en la pizarra. Es el freno del autobús.

Quédate con el segundo acto. Es de lo que va toda la carta.

---

## Parte 3 · El número que no cambia

### 3.1 · Apretar el doble

La mano prueba con madera. El mismo tirón, apretando distinto. (El último renglón es mío.)

| Aprieta | Aguanta un tirón de |
|---|---|
| 0,5 N | 0,18 N |
| 1 | 0,35 |
| 2 | 0,70 |
| 4 | 1,43 |

El doble de apretar, el doble de aguantar. Hay algo que no cambia ahí dentro. ¿Lo ves? Divide: 0,35 entre 1. 0,70 entre 2. 1,43 entre 4. Siempre 0,35 y un poquito.

### 3.2 · Un ángulo

Los ingenieros lo dibujan. La lámina empuja a la yema de frente **y** de lado a la vez. Eso, junto, es una sola flecha **tumbada**. ¿Cuánto de tumbada? Un ángulo, contado desde la perpendicular:

```text
        N                       N
        ▲                       ▲    ↗
        │                       │  ↗   la fuerza entera
        │                       │↗ )  ← este ángulo
   ═════╧═════             ═════╧════▶ T
   solo de frente:          de frente y de lado:
     0 grados                 cada vez más tumbada
```

Es el palo inclinado de C1.4. Uno de los lados mide N, y el otro, T. Con N = 1 y T = 1, sale media escuadra: **45 grados**.

*(El «Tu turno 1» está escrito en el enunciado. Fíjate solo en el orden: en `arctan2` va primero lo de lado y después lo de frente. Si los cambias, el hielo te saldrá a más de 45.)*

Y ahora, la misma prueba de la madera, contada en ángulos:

![Dos gráficas. A la izquierda, el tirón que aguanta la madera, con cuatro líneas a cuatro alturas según lo que se aprieta. A la derecha, el ángulo: las cuatro líneas suben y terminan juntas en 19 grados](imagenes/P4.4_el_angulo_no_cambia.png)

A la izquierda, cuatro líneas distintas. A la derecha, **la misma**. Unas tardan más en llegar, porque hay que torcer más el dedo. Pero todas se rinden a los 19 grados.

> **Mientras la fuerza esté poco tumbada, no resbala, por grande que sea. En cuanto pasa de su ángulo, resbala, por pequeña que sea.**

No depende de cuánto aprietas. Depende del **material**. Es lo que mi madre notaba en la cuerda, y no sabía cómo se llamaba.

---

## Parte 4 · Darse cuenta

Tú lo ves en la gráfica porque la tienes entera delante. Ella está dentro. Le llega una lectura, y otra, y otra. ¿Qué cambia **en ese instante**?

Que el ángulo deja de crecer. Es todo. Subía, subía, subía… y se queda plano.

Pero «deja de crecer» hay que decirlo con cuidado, porque la piel tiembla. Una lectura más baja que la anterior no significa nada. Así que se toman tres precauciones, y cada una es una idea que ya tenías:

1. **No comparar lecturas, sino ratitos.** La media de cinco, contra la media de las cinco siguientes. (La media móvil de P4.2.)
2. **No usar un número fijo**, sino comparar con su propia costumbre. `ritmo` es lo más deprisa que ha subido hasta ahora. Si venía subiendo 4 grados por ratito y de pronto sube 0,5, ha pasado algo.
3. **No hacer caso hasta que haya empezado a subir.** Es ese `ritmo > 1.5`. Si no, al principio, con todo quieto, gritaría «¡ha dejado de subir!» cuando ni siquiera había empezado.

La raya: ha resbalado si sube menos de **la cuarta parte** de su costumbre. Con un ritmo de 4, la raya está en 1:

| Antes | Ahora | Ha subido | ¿Menos de 1? |
|---|---|---|---|
| 10 | 13 | 3 | No. Sigue agarrada |
| 10 | 10,5 | 0,5 | **Sí. Ha resbalado** |

*(El «Tu turno 2» es esa comparación. Una resta a un lado, una división al otro.)*

![Cuatro líneas que suben y se aplanan: el hielo a 7 grados, la madera a 19, el cartón a 29 y la goma a 45. Un punto gordo marca dónde se ha dado cuenta la mano](imagenes/P4.4_cuatro_materiales.png)

Los puntos gordos son el momento en que ella dice «ahora». Están donde los habrías puesto tú con el dedo. El hielo se rinde casi al empezar. La goma aguanta muchísimo.

Y no le hemos dicho a qué ángulo resbala cada uno. Lo ha descubierto **porque algo que subía dejó de subir**.

(¿Y ese pico loco de la goma, que baja a 0 y sube a 90? Es un saltito. La yema se quedó un instante en el aire. Si no aprieta nada, preguntar por el ángulo no tiene sentido, y contesta un disparate. Lo que se hace con él viene ahora.)

> **Buen sitio para parar.** Una fuerza que empuja de frente y de lado es una flecha tumbada. Cada material aguanta hasta su ángulo, y ese ángulo no depende de lo que aprietes. La mano nota el resbalón porque el ángulo deja de crecer.
>
> Lo que viene es para qué sirve.

---

## Parte 5 · Un número para cada material

Para quedarse con el ángulo, mira las lecturas de **después** del resbalón. Y no hace la media, sino que las pone en fila, de menor a mayor, y coge **la de en medio**. Se llama **mediana**.

¿Por qué? Por el pico. Cinco lecturas: 44, 45, 45, 46 y 90. La media es 54, que no es nada. La de en medio, 45. A la mediana le da igual lo lejos que grite el loco. Es prima del crédito de C4.3. (Además, por si acaso, tira las lecturas en que la lámina casi no apoya.)

Luego guarda el ángulo de una forma más cómoda para echar cuentas: su **tangente**. Suena a trigonometría y es una división:

$$\mu = \frac{T}{N}$$

*¿Cuántos newtons de tirón aguanta por cada newton que aprieto?* Es el número que has visto en la tabla de la madera, 0,35. Se llama **coeficiente de rozamiento**, y se escribe con una letra griega, **μ**, que se lee «mu».

A 45 grados, T y N son iguales, y μ vale **1**. Aprietas uno, aguanta uno.

*(El «Tu turno 3» es deshacer lo del primero: del ángulo al número. La tangente de los grados, pasados antes a radianes, que es como los quiere Python.)*

| | Resbala a | μ que aprende | El de verdad |
|---|---|---|---|
| Hielo | 6,8 grados | 0,12 | 0,12 |
| Madera | 19,2 | 0,35 | 0,35 |
| Cartón | 28,5 | 0,54 | 0,55 |
| Goma | 44,8 | 0,99 | 1,00 |

Un tirón de medio segundo por material, y ya se los sabe. Tú haces lo mismo. Cuando coges algo raro le das un tironcito, sin darte cuenta, antes de levantarlo de verdad.

---

## Parte 6 · Un poco más de lo justo

### 6.1 · La cuenta de mi madre

Alguien va a tirar con 0,5 newtons. ¿Cuánto hay que apretar?

Si por cada newton que aprieto aguanto μ, para aguantar T necesito **T / μ**. Eso es **lo justo**. Y por si acaso, un poco más: el **margen**.

A mano, con un tirón de 1, un rozamiento de 0,5 y un margen de la mitad:

```text
     lo justo             1 / 0,5          =   2 newtons
     y la mitad más       2 × (1 + 0,5)    =   3 newtons
```

*(El «Tu turno 4» es eso. Cuidado con el `1 +`: multiplicar por el margen a secas sería apretar menos de lo justo.)*

| Para un tirón de 0,5 N | Lo justo | Un 20 % menos | Un 30 % más |
|---|---|---|---|
| Hielo | 4,21 N | se cae | aguanta |
| Madera | 1,43 | se cae | aguanta |
| Cartón | 0,92 | se cae | aguanta |
| Goma | 0,50 | se cae | aguanta |

Ocho veces separan la primera de la última. Para el mismo tirón. Es la cuerda seca y la cuerda helada.

(Aquí quien aprieta es el simulador, desde arriba. La mano solo dice cuánto. En la etapa 6 lo hará el pulgar.)

### 6.2 · ¿Cuánto es «un poco»?

Las personas usamos entre un 10 y un 40 % de más. ¿Por qué no un 200, y dormimos tranquilos? Porque se cansan las manos, como las mías en el pozo. Y porque hay cosas que se aplastan. Un robot que aprieta por si acaso rompe huevos y gasta motores.

He medido qué compra el margen. Con el cartón, contando con un tirón de 0,5:

| Margen | Aguanta tirones de hasta… |
|---|---|
| nada | 0,50 N |
| un 30 % | 0,65 |
| el doble | 1,1 |

No tiene misterio. El margen es exactamente **lo que te puedes equivocar** en lo que esperabas. Ni un pelo más.

---

## Parte 7 · Lo que ve la mano

El ojo también ve el resbalón, porque la marca azul se separa de la yema roja. ¿Quién se entera antes?

| | El tacto avisa a los… | El ojo ve que se separan 2 píxeles a los… |
|---|---|---|
| Madera | **0,9 mm** | 1,4 |
| Goma | **2,4** | 2,8 |

Gana el tacto. Por medio milímetro, que a esa velocidad es **media décima de segundo**. Parece nada. Pero piensa en por qué. El ojo solo puede ver el resbalón **cuando ya ha pasado**, porque necesita que las cosas se hayan separado. El tacto lo nota en las fuerzas, en el momento en que pasa. No es que el ojo sea lento. Es que mira las consecuencias.

Y hay otra pregunta en la que el ojo ni compite. Pones la lámina de hielo y haces una foto. Pones la de goma y haces otra. De una a otra, cada píxel cambia, de media, **0,27 sobre 255**. Son la misma foto. Si dos cosas se ven iguales, ningún ojo del mundo puede saber cuál resbala.

| | ¿Qué material es? | ¿Está resbalando? |
|---|---|---|
| El **ojo** | Aquí, ni idea | Sí, un poco tarde |
| El **tacto** | Lo descubre con un tironcito | Sí, en el momento |

---

## Parte 8 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?**

Percibe hacia dónde la empujan, con mucha finura. Se le escapa el material, hasta que tira de él. *Prueba 2* del cuaderno: tira de la goma **un milímetro** nada más. ¿Ha resbalado? No. El ángulo se ha quedado en 20 grados, y resbala a 45. Así que lo único que ha aprendido es *«por lo menos hasta aquí, aguanta»*. Un tirón tímido no enseña dónde está el borde. Enseña dónde **no** está.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que el cartón es siempre cartón. *Prueba 1*: lo aprende en seco, 0,54. Se moja, y ahora vale 0,25. Aprieta lo que sabía. **Se le cae.** No se le ha ocurrido volver a probar. Mi madre, las mañanas de helada, no se fiaba de la cuerda de ayer. Lo que sabes de un material **caduca**.

**3. ¿Cómo decide?**

Con una división y un margen. El margen es su único seguro contra lo que no sabe. *Prueba 3*: le dicen que el tirón será de 0,5, y es de 0,8. Un 60 % más. Llevaba un seguro del 30. **Se le cae.**

**4. ¿Qué ha cambiado dentro al aprender?**

Un número por material. Y ha descubierto algo más hondo, que no es un número: que ese número **no depende** de cuánto aprieta. Eso le ahorra aprenderlo otra vez para cada peso. Aprender que algo **no importa** es de lo mejor que se puede aprender.

**5. ¿Qué ayuda necesita ahora?**

Un **reflejo**. El cuaderno lo dice y lo deja para más adelante: no fiarse solo de lo que sabía, sino vigilar el ángulo todo el rato, y apretar más **mientras** se acerca al límite.

No me he podido aguantar, y le he puesto uno de andar por casa. Cada centésima mira el ángulo. Si pasa del 80 % del que ella sabe, aprieta un 15 % más.

![Dos líneas con lo que se va la lámina. Sin mirar, la roja se dispara a los dos décimas de segundo. Vigilando el ángulo, la otra se queda quieta en 1,3 milímetros](imagenes/P4.4_un_reflejo.png)

Es la prueba 3, la del tirón de 0,8. Sin reflejo, adiós. Con reflejo, se va **1,3 milímetros** y se queda. Ha acabado apretando 1,8 newtons en vez de 1,2, sin que nadie le avisara.

¿Y con el cartón **mojado**? Ahí me llevé un chasco. Lo acaba parando, sí, pero después de irse **más de dos centímetros**. ¿Por qué tan tarde? Porque vigila un ángulo equivocado. Ella espera que resbale a los 28, y tiene la alarma puesta a los 23. El mojado se va a los 14. La alarma no suena cuando toca. Probé con otra, que salta cuando el ángulo deja de subir, y también dos centímetros: la lámina pesa 50 gramos, y en la décima de segundo que se tarda en estar segura, ya va lanzada.

La moraleja es buena. Un reflejo te salva de un **tirón** inesperado. De un **mundo** inesperado, a medias.

---

## Parte 9 · Dónde está hoy el aprendizaje

La mano ha pasado de *«se me ha caído»* a *«se me va a caer»*. Parece una diferencia de gramática, y es un abismo. Lo primero es un sensor. Lo segundo, una **predicción**.

**¿Y un bebé?** Hasta el año, más o menos, lo agarra todo con demasiada fuerza, resbale o no resbale. (Prueba a quitarle unas gafas.) Tarda varios años en apretar lo justo **antes** de levantar, según lo que ve y lo que recuerda. Y hasta los ocho, aproximadamente, no lo hace como un adulto. Yo, con siete, estaba en ello.

**Dónde falla la comparación.** En tu piel hay sensores especiales para el resbalón, que notan vibraciones finísimas. Con ellos corriges en menos de una décima de segundo, sin enterarte. Aquí hay dos números, y una regla que has escrito tú.

---

## Parte 10 · El hito

**El ángulo de resbalón coincide con la teoría, con un grado de margen.** Y además tiene que servir para algo: con lo aprendido, sujetar la lámina ante un tirón, y sin pasarse de vez y media lo necesario. Ni soltar, ni estrujar.

Seis materiales que no ha tocado nunca, cada uno apretado con una fuerza distinta:

| Material | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Resbala a | 40,2 | 40,2 | 7,6 | 39,0 | 25,1 | 40,7 |
| La teoría dice | 40,2 | 40,6 | 7,6 | 39,2 | 25,0 | 41,1 |
| Aprieta… veces lo necesario | 1,30 | 1,32 | 1,31 | 1,31 | 1,29 | 1,32 |

Y los seis aguantan. (La *teoría* es una línea con un arco tangente. De dónde sale es la carta de C4.4.)

| Línea | Cómo leerla |
|---|---|
| `diario, fotos = tirar(..., con_fotos=True)` | Con fotos, la función devuelve dos cosas, y van a dos cajas |
| `media = lambda n: angulos[n:n + 5].mean()` | Una función de un renglón: la media de cinco lecturas, desde la `n` |
| `np.median(...)` | La de en medio, cuando las pones en fila |
| `diario[apoyada, 1]` | La columna 1, y solo de las filas en que la yema está tocando |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P4.1.

| Orden | Qué hace |
|---|---|
| `con_lamina(plano)` | Una lámina que solo puede ir de lado y arriba y abajo, con un motor que la arrastra |
| `poner_lamina(roce, aprieta)` | La deja sobre la yema, con ese rozamiento y esa fuerza |
| `tirar(roce, aprieta)` | La arrastra un centímetro por segundo, y apunta N y T cada centésima |
| `aguanta(roce, aprieta, tiron)` | Tira con una fuerza fija, y mira si la lámina se ha ido más de 12 milímetros |

El rozamiento que cuenta es el de la lámina: es lo que hace `priority=2`. Si no, MuJoCo cogería el mayor de los dos, el de la yema o el de la lámina, y todo resbalaría igual.

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El hielo resbala a más de 45 grados | Has cambiado N por T |
| `cuando_resbala` da siempre 5 | La condición se cumple desde el principio. Repasa la cuarta parte |
| Se cae todo | ¿Has multiplicado por el rozamiento, en vez de dividir? |
| El ángulo sale bajo | Se están contando lecturas de antes de resbalar |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Rozamiento, o fricción | Lo que se resiste a resbalar |
| Coeficiente de rozamiento, μ | Newtons de tirón que aguanta por cada newton que aprietas |
| Ángulo de resbalón | Lo más tumbada que puede estar la fuerza sin resbalar |
| Margen | Lo que se aprieta de más, por si acaso |

El ángulo de resbalón vuelve en el 6.1 y el 6.2, para saber si un agarre es firme. Notar que algo deja de subir, en el 5.3, empujando un cubo. Apretar lo justo, con margen, en el 4.5, el 6.4 y el 7.4, que es **el vaso de agua**. Y tirar un poquito para saber, en el 7.8: explorar con las manos.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller, y algo se resiste | Recuadro, Partes 1 y 2 |
| 3. El número que no cambia | Parte 3 |
| 4. Notar el resbalón | Parte 4 |
| 5. Aprender un material | Parte 5 |
| 6. Apretar lo justo | Parte 6 |
| 7. Lo que ve la mano | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 4.4 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Dos horas, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una mujer que sube un cubo cantando, con una cuerda que esta mañana está helada, y unas manos que ya lo saben.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** ¿Has visto un montón de arena en una obra? Siempre tiene la misma forma. Le echas otra carretilla y crece, pero la cuesta no se pone más empinada. Ese ángulo es el de hoy. En la carta de C4.4 empezamos por ahí, y terminamos sabiendo por qué con un dedo no se levanta un vaso, y con dos sí. Si hoy algo se te resiste, será eso de que el ángulo no dependa de lo que aprietas. Frótate las manos flojito, y luego fuerte. Fuerte cuesta más. ¿Cuánto más? Justo lo que has apretado de más. Por eso se va de la cuenta.
