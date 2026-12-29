# Carta del cuaderno C5.5

## La antena del tejado

*Para leer antes de abrir `C5.5_cuesta_arriba_y_a_ciegas.ipynb`. Va después de la carta de P5.5.*

---

Querido nieto:

Cuando compramos la primera televisión, la antena iba en el tejado. Y con cada vendaval se torcía. Así que, cuando la pantalla se llenaba de nieve, subía yo por la buhardilla, me agarraba a la chimenea y me ponía a girar el palo.

El problema ya lo ves. Desde el tejado **no se ve la televisión**.

Tu abuela se asomaba a la ventana del patio y gritaba. Yo giraba un poco a la izquierda. «¡Un tres!» Volvía al centro, y un poco a la derecha. «¡Un siete!» Pues hacia la derecha. Otra vez: un poco a cada lado, dos gritos, y hacia el que hubiera gritado más.

Nunca supe dónde estaba el repetidor. Nunca vi un mapa. Nadie me dijo jamás «gira doce grados». Y la antena quedaba clavada.

La carta de P5.5 terminaba con una promesa: la red se acerca a lo que probó si salió bien, y se aleja si salió mal, y eso funciona. Hoy vamos a ver **por qué** funciona. Que no es evidente, ni mucho menos.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C3.3:** la pendiente es cuánto cambia algo cuando das un pasito. Con ella se baja una cuesta, paso a paso.
>
> **De C5.1:** el valor esperado es la media de repetirlo muchísimas veces.
>
> **De P5.5:** cada decisión se lleva una nota, que es lo que vino después.
>
> **De C4.6:** la sorpresa de algo es menos el logaritmo de su probabilidad. Cuanto más raro, más sorpresa.

---

## Parte 1 · El muro

En C3.3 bajabas una montaña porque podías **tocar** la cuesta. El error de la red era una cuenta tuya, escrita por ti. Le hacías `backward`, y te daba la pendiente de cada mando.

Aquí la nota no sale de ninguna cuenta tuya. La da **el mundo**. El cubo se ha acercado, o no. Y al mundo no se le puede hacer `backward`. No puedes preguntarle a la mesa: «¿Y si hubiera empujado un pelo más a la izquierda, cuánto habría cambiado?». La mesa solo contesta a lo que has hecho.

> **¿Cómo se saca la pendiente de una cuesta que nadie te deja ver ni tocar?**

---

## Parte 2 · Dos gritos

### 2.1 · Dos que tiran de ti

Vamos a lo más pequeño. Tienes que elegir un número. En alguna parte hay una diana, y cuanto más te acercas, más premio. No sabes dónde está. Tu **idea**, ahora mismo, es el 0.

Pruebas un poco a cada lado. Con el −1 te dan 1 punto. Con el 1 te dan 9.

![Una curva discontinua en forma de colina, que nadie ve. Dos pruebas: en el −1, premio 1, y en el 1, premio 9. Desde la idea, en el 0, salen dos flechas: una corta a la izquierda y otra nueve veces más larga a la derecha](imagenes/C5.5_dos_que_tiran.png)

Ahora imagina que cada prueba te tiene cogido por una manga. La del −1 tira hacia la izquierda, con fuerza 1. La del 1 tira hacia la derecha, con fuerza 9. ¿Hacia dónde te vas?

```text
prueba el −1     te desvías −1     premio 1     −1 × 1 = −1
prueba el  1     te desvías +1     premio 9     +1 × 9 = +9
                                                 media = 4
```

Sale **4**. Positivo: hacia la derecha. Hasta aquí, sentido común.

Lo que no es sentido común es lo siguiente. Si alguien te enseñara la colina, y midieras su pendiente justo en el 0, te saldría… **4**. No «hacia la derecha». Cuatro. El número exacto.

### 2.2 · Por qué sale clavado

Esto el cuaderno te lo hace comprobar, y no te lo explica. Vamos a verlo, que son tres líneas.

De cerca, cualquier cuesta parece una rampa recta. O sea, que el premio de una prueba es más o menos esto: **lo que ganas donde estás**, más **la pendiente por lo que te has desviado**.

```text
premio = lo de aquí + pendiente × desvío
```

Ahora multiplica por el desvío, que es lo que hacemos nosotros:

```text
desvío × premio = desvío × lo de aquí + pendiente × desvío × desvío
```

Y haz la media de muchas pruebas. El primer trozo **desaparece**: te desvías lo mismo a un lado que al otro, y la media de los desvíos es cero. En el segundo, un desvío por sí mismo siempre es positivo, y no desaparece. Queda la pendiente, multiplicada por el tamaño de los desvíos.

O sea, que el truco hace dos cosas a la vez. Tira a la basura lo que ganas por estar donde estás, y deja solo lo que **cambia**. Eso es una pendiente.

Guárdate ese primer trozo, el que desaparece. En la Parte 4 nos va a dar un disgusto.

### 2.3 · Muchas pruebas

Con una nube de pruebas en vez de dos, la cuenta es la misma: la media de *nota por desvío*. Y luego se divide por el ancho de la nube al cuadrado, que es el tamaño del segundo trozo. (Una nube el doble de ancha da un número cuatro veces mayor, y la cuesta es la misma. Hay que quitárselo.)

Con las pruebas −0,5 y 0,5, notas 1 y 9, y ancho 0,5:

```text
−0,5 × 1 = −0,5      0,5 × 9 = 4,5      media = 2      2 / 0,5² = 2 / 0,25 = 8
```

*(El «Tu turno 1» es esa cuenta. Las notas por los desvíos, la media, y la división. El desvío es `acciones - idea`.)*

Después el cuaderno prueba en cinco sitios, con 400.000 pruebas en cada uno:

| La idea está en… | Con el truco | La pendiente de verdad |
|---|---|---|
| −1 | 6,02 | 6 |
| 0 | 4,02 | 4 |
| 1 | 1,98 | 2 |
| 2 | 0,00 | 0 |
| 3 | −1,97 | −2 |

(Tus decimales bailarán un poco.) La primera columna no sabe **nada** de la colina. Solo ha probado y apuntado gritos. En el 2, que es la diana, da cero: ya no hay hacia dónde subir. Y en el 3 sale negativa: te has pasado, vuelve.

Esto se llama **gradiente de política**. Y desde aquí, el resto ya lo sabes. Es C3.3: un pasito hacia arriba, y vuelta a empezar.

---

## Parte 3 · A trompicones

400.000 pruebas. Muy bonito. Yo en el tejado daba dos.

¿Qué pasa con 20 en cada paso?

![Dos líneas que suben desde −1 hacia la diana, en el 2. La azul, con las notas tal cual, llega pronto y no para de dar bandazos, entre 1,4 y 2,8. La verde, restando la media, sube suave y se queda quieta](imagenes/C5.5_a_trompicones.png)

Mira de momento la línea azul. Llega. Pero va como un borracho, y cuando llega **no se está quieta**. Con 20 pruebas, la pendiente ya no es una medida. Es una **opinión**. Y las opiniones se desvían unas de otras:

| Pruebas | Lo que se desvía cada opinión |
|---|---|
| 20 | 3,8 |
| 200 | 1,1 |
| 2.000 | 0,35 |
| 20.000 | 0,12 |

En el 1, la pendiente verdadera es 2. Una opinión que se desvía 3,8 vale para poco. Y comprar certeza a base de pruebas sale carísimo: **cien veces más pruebas, diez veces menos duda**. Es la ley de C5.1.

Así que lo que queda de cuaderno va de otra cosa. Sacar una opinión **mejor** de las **mismas** pruebas.

---

## Parte 4 · Doña Rosario

### 4.1 · Sobresaliente para todos

Teníamos en la escuela una maestra, doña Rosario, que era una santa. Ponía sobresaliente a todo el mundo. Un 9 a los que no abrían el libro, un 9,5 a los demás. Llegaba yo a casa con un 9, y mi madre preguntaba: «¿Y los otros, qué han sacado?».

Mi madre no sabía de estadística, pero aquella pregunta vale por medio cuaderno.

El cuaderno regala ahora **10 puntos** solo por participar. Las notas rondan el 19 sobre 20. ¿Qué hace nuestra cuenta? Pues tira hacia **todas** las pruebas con una fuerza enorme. Cada una te arranca la manga. A la larga se compensan. Con 20, no.

¿Te acuerdas del primer trozo, el que desaparecía? *Desvío × lo de aquí.* Desaparece **de media**. Pero en un puñado de pruebas no desaparece del todo. Y si «lo de aquí» es 19, lo que sobra es 19 veces algo. Ahí estaba el disgusto.

### 4.2 · Un 18, comparado con qué

El remedio es la pregunta de mi madre. Un 18, ¿es bueno? Si la media es 16, muy bueno. Si es 19, malo. **Resta la media.** Las notas 15, 17 y 22, con media 18, se quedan en −3, −1 y 4. Ahora sí se entienden.

*(El «Tu turno 2» es una resta.)*

¿Y no estaremos haciendo trampa? Si quito puntos, ¿no cambio la pendiente? No. Porque a todas les quito lo mismo, y eso multiplica al desvío, que de media es cero. **Quitar una cantidad por cero no cambia nada.** Solo quita ruido.

![Dos montones de opiniones. El gris, con las notas tal cual, va de −25 a 30. El verde, restando la media, es un pico estrecho alrededor del 2](imagenes/C5.5_dos_montones.png)

Tres mil opiniones de cada clase, con veinte pruebas cada una. La raya es la verdad: 2.

| | De media | Cada opinión se desvía | Señalan al lado contrario |
|---|---|---|---|
| Tal cual | 2,0 | 8,1 | **40 de cada 100** |
| Restando la media | 1,9 | 0,7 | **0** |

Cuarenta de cada cien. Casi una moneda al aire. Y con una resta, ninguna.

Eché la cuenta de cuántas pruebas harían falta para llegar a esa finura sin restar nada. Unas **2.700**, en vez de 20. Esa resta vale por ciento treinta tardes en el tejado.

A lo que se desvían las opiniones entre sí se lo llama **varianza**. Y bajarla es media vida en este oficio.

### 4.3 · ¿Tiene que ser la media?

Me picó la curiosidad. ¿Y si resto otro número cualquiera?

| Resto… | 0 | 10 | 17 | **19** | 21 | 30 |
|---|---|---|---|---|---|---|
| De media sale | 2,1 | 2,0 | 2,0 | 2,0 | 2,0 | 1,9 |
| Cada opinión se desvía | 8,1 | 3,8 | 0,9 | **0,8** | 1,4 | 5,3 |

De media, todos aciertan. Restes lo que restes, la verdad no se mueve. Pero el ruido sí. Y el mejor número es **lo normal**: lo que sueles sacar. Pasarse es tan malo como quedarse corto. Doña Rosario, y su hermana, que suspendía a todos.

Por eso a lo que se resta se lo llama **línea base**. Desde ahí se mide.

### 4.4 · En la mesa de verdad, con cuidado

En P5.5 no restamos nada, ¿te diste cuenta? Allí la nota era «cuánto se ha acercado el cubo», que viene ya con su signo. El cuaderno dice que se probó a restar la media, y que con aquella mesa no se notó.

Yo también lo probé, y me llevé una sorpresa. Ocho entrenamientos, aciertos de cada 200:

| Entrenamiento | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Sin restar nada | 158 | 137 | 157 | 162 | 144 | 153 | 144 | 153 |
| Restando la media de **toda** la tanda | 38 | 30 | 93 | 90 | 59 | 38 | 88 | 73 |
| Restando la media de **ese paso** del intento | 158 | 171 | 162 | 162 | 174 | 130 | 170 | 151 |

¡Peor! Y mucho. ¿No era la resta lo mejor del mundo?

Piénsalo. ¿Qué es «lo normal» en la decisión 20? Pues cero. El cubo ya está puesto, y no pasa nada. ¿Y en la 2? Ahí se gana casi todo: lo normal es un 0,8. La media de toda la tanda sale 0,1. Y con esa vara, a las veinte últimas decisiones, que no hicieron nada malo, se les pone a todas **un suspenso pequeñito**.

¿Y qué hace una red con un suspenso? Alejarse. ¿Hacia dónde? Esa es la trampa. *Acercarse* tiene un destino: lo que probaste. *Alejarse* no tiene ninguno. Hice la prueba de ponerle a todo un −1. En diez tandas, la red pedía ya movimientos **a tope**, hacia donde fuera. Huir no tiene meta.

Eso le pasaba. Aprendía muy bien durante cincuenta tandas. Y luego los suspensos pequeñitos la habían empujado tanto que iba dando manotazos.

Con la media **de su propio paso**, en cambio, la decisión 20 se compara con las demás decisiones 20. Lo normal es cero, saca cero, y nadie le dice nada. Un 6 con fiebre no es un 6.

Así que la pregunta de mi madre estaba bien hecha: «¿Y los otros, qué han sacado?». Pero hay que elegir bien quiénes son **los otros**. En 5.6 iremos hasta el final: compararemos con lo normal **en esa misma situación**.

> **Una nota no dice nada sola. Dice algo cuando la comparas con lo normal.**

### 4.5 · Un respiro

> **Buen sitio para parar.** Desvío por nota, de media, da la pendiente de una cuesta que no se ve. Con pocas pruebas, da una opinión. Y restar lo normal, si de verdad es lo normal, convierte una opinión de borracho en una de fiar, sin gastar ni una prueba más.

---

## Parte 5 · El pasado no tiene la culpa

Un intento son 25 decisiones. ¿Qué nota le ponemos a la número 20?

Podríamos ponerle el premio de **todo** el intento. Pero piensa en alguien que llega a una mudanza cuando ya han subido el piano. ¿Le aplaudes por el piano? ¿Le echas la culpa del jarrón que se rompió a las nueve? Él llegó a las doce. Lo de antes **no lo pudo cambiar**.

A la larga, esas cosas de antes se compensan, porque para él son azar. A la corta, son ruido. Y ya hemos visto lo que hace el ruido.

Con los premios 1, 2 y 3:

```text
a la primera decisión le apunto    1 + 2 + 3 = 6
a la segunda                           2 + 3 = 5
a la tercera                               3 = 3
```

*(El «Tu turno 3» hace eso sin bucle. `.cumsum()` suma acumulando, pero del principio al final, y la necesitas al revés. Pues das la vuelta a la lista, acumulas, y le das la vuelta otra vez. Como quien mira la cola del revés.)*

| Decisiones por intento | Cada opinión se desvía, con el total | Solo con lo de después |
|---|---|---|
| 1 | 2,95 | 2,95 |
| 5 | 3,03 | 1,98 |
| 25 | 3,04 | 1,67 |
| 100 | 3,02 | 1,58 |

La primera fila es igual, claro. Con una sola decisión no hay pasado. En las demás, quitar el pasado deja el ruido en poco más de la mitad. Gratis.

Fíjate en cómo se parecen los dos remedios. En la Parte 4 quitaste lo que era **igual para todos**. En esta, lo que **ya estaba hecho**. Las dos veces has quitado de la nota algo que esa decisión no pudo cambiar. No hay más truco que ese.

---

## Parte 6 · Tres botones

### 6.1 · No hay «un poco más hacia el B»

Hasta aquí, la política era una idea y una nube alrededor. ¿Y si lo que hay que elegir es entre tres botones, A, B y C? No puedes «acercarte un poco al B». O lo pulsas o no.

Pero sí puedes hacerlo **más probable**.

Y para eso tienes una herramienta de C4.6: la sorpresa. Lo que haces siempre no te sorprende. Lo que haces una vez de cada cien, sí. Pues la receta general es esta:

> error = nota × sorpresa = − nota × logaritmo de la probabilidad de lo que hizo

Léela como lo que es. Entrenar es **bajar** el error. Si la nota fue buena, para bajarlo hay que bajar la sorpresa: que lo que salió bien **deje de sorprenderte**. O sea, que lo hagas más a menudo. Si fue mala, al revés: que la próxima vez sí que sería una sorpresa.

Con probabilidad 0,5 y nota 2 sale 1,386. (En C4.6 el logaritmo iba en monedas, con base 2. Aquí se usa otro, el de los libros: `torch.log`. Es como medir en pulgadas o en centímetros.)

*(El «Tu turno 4» es esa fórmula. El signo menos es lo que más se olvida.)*

### 6.2 · Por qué el logaritmo

¿Y por qué no la probabilidad a secas, que es más simple?

Por justicia. Imagina que el botón A lo pulsas 1 vez de cada 100, y el C, 70. El C recibe setenta correcciones por cada una del A. Aunque el A fuera una maravilla, no tendría ninguna oportunidad de demostrarlo.

El logaritmo tiene una propiedad muy fina: su pendiente es **uno partido por la probabilidad**. Cuanto más raro es lo que has hecho, más fuerte es el empujón:

| Botón | Veces que lo pulsa | Fuerza de cada empujón | Total |
|---|---|---|---|
| A | 1 de cada 100 | 100 | 1 |
| B | 29 de cada 100 | 3,4 | 1 |
| C | 70 de cada 100 | 1,4 | 1 |

Es el hijo que vive lejos y viene una vez al año. Los que están aquí tienen beso todos los días. A él se le dan todos juntos.

### 6.3 · Decidirse

![Tres líneas que salen de 0,33. La del botón C, que acierta 80 de cada 100, sube hasta casi 1. Las de los botones B y A bajan hasta casi cero](imagenes/C5.5_tres_botones.png)

Es el problema de las cinco máquinas de C5.2. ¿Y qué ha pasado con todo lo que inventamos allí? No lleva cuentas de cada botón. Nadie le ha puesto un atrevimiento. Explora **porque todavía duda**: sus probabilidades están repartidas. Y deja de explorar cuando se va convenciendo.

Como una sola vez no prueba nada, la hice empezar cuarenta veces. Las **cuarenta** acabó con el botón bueno.

En la celda hay un `- 0.5` escondido: acertar da 0,5, y fallar, −0,5. Es una línea base. Se lo quité, a ver. Entonces acertar da 1 y fallar da 0. Todo lo que hace le parece bien o le da igual, nunca mal. Treinta y nueve de cuarenta. Una se enamoró del botón B, y con él sigue.

### 6.4 · Y era lo mismo

¿Qué tiene que ver esto con acercarse y alejarse, lo de P5.5?

Que **es esto mismo**. Cuando la política es una nube en forma de campana, el logaritmo de la probabilidad es, quitando constantes, *menos la distancia al cuadrado*. Lo que está lejos del centro es raro, y por eso sorprende. Así que «nota por sorpresa» es «nota por distancia». El cuaderno lo comprueba de las dos maneras:

```text
con la distancia                  −4,08
con el logaritmo de la campana    −4,08
```

Lo que escribiste en P5.5 a ojo, porque parecía razonable, era la fórmula de los libros con ropa de calle.

---

## Parte 7 · ¿Y la cámara?

La cuenta no pregunta **qué hay dentro** de la política. Seis números o una foto entera, le da igual. El empujón entra por la salida de la red, y `backward` lo reparte hacia atrás, capa a capa, hasta los filtros que miran los píxeles.

Párate a pensar lo que significa. Un simple «el cubo se ha acercado» podría enseñarle a un ojo **qué mirar**. Sin que nadie le señalara jamás dónde está el cubo.

Se hace, y funciona. Pero necesita muchísimos más intentos, porque con la misma nota tiene que aprender a ver y a mover. Por eso aquí el ojo fue primero a la escuela, en la etapa 3, y ahora le pasa a la mano seis números limpios.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Olvidar el signo menos | Hace más probable lo **malo** | Los optimizadores bajan. Para subir, se cambia el signo |
| Notas todas positivas | Refuerza todo, y va a trompicones | Resta lo normal, pero lo normal **ahí** |
| Apuntar el total del intento | Mucho ruido | Solo lo que vino después |
| Reutilizar pruebas viejas | La cuenta vale para la idea de **entonces** | Pruebas nuevas en cada paso, hasta 5.6 y 5.7 |
| Atrevimiento cero | No hay desvío, y todo se multiplica por cero | Una nube, aunque sea pequeña |

El último tiene un primo menos conocido: el atrevimiento **muy pequeño**. Si apenas giras la antena, tu abuela grita «siete» y «siete», y no hay manera. Lo medí, sin restar la media: con un ancho de 0,5, cada opinión se desvía 3,7. Con 0,05, **39**. El tímido aprende peor que nadie.

---

## Parte 9 · Lo que está simplificado

**La diana tiene una sola cima.** En la mesa del cubo hay sitios donde la cuesta es **llana**: si el dedo no llega a tocarlo, da igual lo que haga. Es lo que le pasó en P5.5 a la hermana que salía de lejos. Cuando desde la ventana solo gritan «cero», «cero», «cero», no hay hacia dónde girar.

**Restar la media de las propias pruebas encoge un pelo.** Con 20 pruebas salen diecinueve veinteavos: 1,9 en vez de 2. Lo habrás visto en la tabla. No importa: el tamaño del paso lo eliges tú.

**Las tres líneas de la Parte 2** valen de cerca, donde la cuesta parece recta. La demostración de los libros vale siempre.

**El descuento** lo hemos quitado, para no mezclar dos ideas.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `probar(idea, cuantas)` | Pruebas alrededor de una idea, y sus premios |
| `torch.exp(ganas) / torch.exp(ganas).sum()` | Convierte tres números cualesquiera en tres probabilidades. Es el *softmax* de C3.8, a mano |
| `AZAR.choice(3, p=...)` | Elige 0, 1 o 2 con esas probabilidades |
| `torch.distributions.Normal(idea, ANCHO)` | Una campana, con su centro y su anchura |
| `.log_prob(accion)` | El logaritmo de lo probable que era esa acción |

---

## Parte 11 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La columna del truco sale con el signo cambiado | El desvío es `acciones - idea`, y no al revés |
| Sale siempre la cuarta parte de lo que debería | Falta dividir por `ANCHO ** 2` |
| El botón que sube es el A, el peor | Falta el signo menos en el error |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Gradiente de política | La pendiente del premio, medida con pruebas: la media de desvío por nota |
| Línea base | Lo que se resta a la nota para compararla con lo normal |
| Varianza | Lo que se desvían entre sí las opiniones |

Las tres vuelven en la próxima carta. La línea base dejará de ser un número y será una red entera, que opina.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Dos pruebas y una cuenta | Partes 2 y 3 |
| 3. Un profesor que pone siempre sobresalientes | Parte 4 |
| 4. El pasado no tiene la culpa | Parte 5 |
| 5. La fórmula para cualquier política | Parte 6 |
| 6. Y la cámara, ¿qué pinta aquí? | Parte 7 |
| 7 y 8. Errores típicos y lo simplificado | Partes 8 y 9 |
| 9 y 10. Por dentro y palabras | Partes 10 y 12 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un hombre agarrado a una chimenea, girando un palo, y una voz que sube del patio y dice un número. Nada más que un número.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de P5.6 la voz del patio se convierte en una segunda red. Una que no mueve nada. Solo mira, y dice: «Para como estaban las cosas, esto ha sido mejor de lo que esperaba». Se llama el **crítico**, y con ella han aprendido a andar casi todos los robots que has visto en los vídeos. Si hoy algo se te resiste, será la Parte 2.2, la de las tres líneas. Hazla con lápiz y con números: pendiente 4, lo de aquí 6, y dos desvíos, −1 y 1.
