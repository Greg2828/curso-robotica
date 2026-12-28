# Carta del cuaderno C4.3

## El juez de paz

*Para leer antes de abrir `C4.3_testigos.ipynb`. Va después de la carta de P4.3.*

---

Querido nieto:

Cuando yo tenía diez años, alguien rompió de un pelotazo el escaparate de la farmacia. (No fui yo. Estaba en la plaza, pero no fui yo.)

En el pueblo no había comisario ni falta que hacía. Había un **juez de paz**, don Evaristo, que entre semana vendía piensos. Sentó a los testigos en el salón del ayuntamiento y los fue llamando.

La señora Remedios era corta de vista. Vio un bulto. Pero oír, oía crecer la hierba: *«Corría hacia la fuente, eso seguro»*. El cartero estaba lejos y lo vio de lado: *«Jersey rojo. Hacia dónde corría, ni idea»*. El tío Bernabé, a gritos, juraba que habían sido los del pueblo de al lado, con una escopeta. Y los dos hermanos de la panadería contaron exactamente lo mismo, con las mismas palabras. Don Evaristo les preguntó si lo habían hablado antes de entrar. Se pusieron colorados.

Con aquello, en media hora, don Evaristo dio con el culpable. Y yo, sentado al fondo, aprendí lo que vas a leer hoy: que a los testigos no se les cree ni se les deja de creer. Se les **pesa**.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De C4.2:** Ana dice 60 y duda 4. Blas dice 70 y duda 8. Juntos, 62. Cuatro votos contra uno.
>
> **De P4.3:** dividir cada queja entre la duda de quien se queja.
>
> **De C2.4:** los puntos de una misma recta que sale del ojo caen en el mismo píxel. Por eso no sabe de distancias.
>
> **De C3.9:** la duda de varios mandos a la vez sale de `tabla.T @ tabla`, de su inversa y de la diagonal.

---

## Parte 1 · El veredicto que menos disgusta

### 1.1 · Empezar por el otro lado

En C4.2 encontramos el 62 buscando la mezcla que **menos tiembla**. Olvídalo. Vamos a llegar por otra puerta.

Ahora el juez soy yo. Tengo que decir un número, `x`, y a Ana y a Blas les va a sentar mejor o peor. ¿Cuánto **disgusto** les doy?

Depende de lo lejos que me quede de lo que dijo cada uno. Pero no en gramos. Si me aparto 4 gramos de Ana, que siempre afina, es una ofensa. Si me aparto 4 de Blas, se encoge de hombros: él tampoco lo tenía muy claro. Así que cuento en **veces su duda**. Y lo elevo al cuadrado, para que alejarse mucho duela muchísimo:

$$\text{disgusto}(x) = \left(\frac{x-60}{4}\right)^2 + \left(\frac{x-70}{8}\right)^2$$

A mano, para cuatro veredictos:

| Si digo… | Disgusto de Ana | Disgusto de Blas | Total |
|---|---|---|---|
| 60 (lo de Ana) | 0 | (−10 / 8)² = 1,56 | 1,56 |
| **62** | (2 / 4)² = 0,25 | (−8 / 8)² = 1 | **1,25** |
| 65 (a medias) | (5 / 4)² = 1,56 | (−5 / 8)² = 0,39 | 1,95 |
| 70 (lo de Blas) | (10 / 4)² = 6,25 | 0 | 6,25 |

*(El «Tu turno 1» es el enfado de **uno**: la resta, entre la duda, al cuadrado. El bucle ya se encarga de ir sumando a los demás. Y cuidado con los paréntesis: primero se divide, y el cuadrado va por fuera de todo.)*

![Tres curvas en forma de cuenco. La azul de Ana, estrecha, con el fondo en 60. La verde de Blas, ancha, con el fondo en 70. La naranja, que es la suma, con el fondo en 62](imagenes/C4.3_el_que_menos_disgusta.png)

Mira las formas. El cuenco de Ana es **estrecho**: en cuanto te sales, se pone de los nervios. El de Blas es ancho y tumbado. La suma de los dos tiene el fondo en **62**.

**El mismo número.** Sin haber usado la fórmula.

### 1.2 · Que no parezca magia

¿Por qué sale lo mismo? Haz lo de siempre: en el fondo, la pendiente es cero. Las dos pendientes, sumadas:

```text
     2(x − 60) / 16   +   2(x − 70) / 64   =   0
     multiplica todo por 32
     4 (x − 60)       +     (x − 70)       =   0
     4x − 240         +      x − 70        =   0
     5x                                    =   310
     x                                     =   62
```

Fíjate en la segunda línea. **Cuatro** veces Ana, y **una** vez Blas. Son los votos de C4.2. No los hemos puesto: han salido del cuadrado de las dudas, al derivar.

Son dos caminos a la misma plaza. *Busca la mezcla que menos tiembla.* O *busca la respuesta que menos contradice a todos*.

### 1.3 · Para qué quiero otro camino

Porque el segundo llega más lejos. En el primero, Ana y Blas tenían que hablar de lo mismo, los dos en gramos. En este, no. Uno puede quejarse en píxeles y otro en milímetros. Y pueden ser cuarenta. Vas sumando disgustos, y luego bajas la cuesta, que eso ya lo sabes hacer.

Es lo que hacía `averiguar_golpe` en P4.3. Y es, por dentro, como un coche que conduce solo se dibuja el mapa de por dónde va: miles de testigos, cada uno con su duda, y el dibujo que menos disgusta a todos.

> **Mínimos cuadrados con pesos: divide cada desacuerdo entre su duda, y después, lo de siempre.**

---

## Parte 2 · Cada testigo sabe de una cosa

### 2.1 · Una pregunta mal hecha

¿Quién es mejor testigo, la señora Remedios o el cartero?

Está mal preguntado. Ella sabía **hacia dónde** corría. Él sabía **de qué color** iba. Ninguno era mejor. Sabían **de cosas distintas**. Y don Evaristo dio con el chaval porque los juntó.

Con el ojo y el tacto pasa igual. Vamos a verlo en milímetros. ¿Cuánto duda cada uno del sitio del pulgar, en cada una de las tres direcciones: a los lados, arriba y abajo, y hacia el fondo?

### 2.2 · La información

Para eso hace falta una palabra. Cuanto más dudas, menos sabes. Pues lo que sabe un testigo se mide con **lo contrario de su duda**, al cuadrado:

$$\text{información} = \frac{1}{\text{duda}^2}$$

Ana: 1/16, o 0,0625. Blas: 1/64, o 0,0156. La cuarta parte. ¿Los reconoces? **Son los votos.** La información son los votos, medidos en serio.

Y tiene una propiedad preciosa. Si dos testigos son independientes, sus informaciones **se suman**, sin más. Comprueba: 0,0625 + 0,0156 = 0,0781. Ahora deshaz el camino: 1 / 0,0781 = 12,8, y la raíz, **3,58**. La duda de los dos juntos, la de C4.2. (No lo confundas con los temblores que se suman en cuadrado. Eso pasa cuando los errores se **amontonan**, paso tras paso, y crecen. Aquí dos personas hablan de la misma cosa, y lo que se amontona es **lo que sabe cada una**. Por eso la duda baja.)

### 2.3 · Con tres direcciones, una tabla

El pulgar no es un número. Está en un sitio, y un sitio son tres. Así que la información deja de ser un número y pasa a ser una tabla de tres por tres. Pero la idea es la misma, y ya la has visto en C3.9:

$$\text{información} = \frac{\text{tabla}^T \, \text{tabla}}{\text{duda}^2}$$

La `tabla` dice **cuánto nota** ese testigo cuando algo se mueve un milímetro en cada dirección. Un caso pequeño, a mano, con dos direcciones. Un testigo que duda 0,5 y tiene esta tabla:

```text
     tabla            [1  0]       si se mueve 1 en la primera,  nota 1
                      [0  2]       si se mueve 1 en la segunda,  nota 2

     tabla.T @ tabla  [1  0]
                      [0  4]

     entre 0,5²       [4  0]       información: 4 de la primera, 16 de la segunda
                      [0 16]

     la duda          1/√4 = 0,5        1/√16 = 0,25
```

De la segunda duda **la mitad**. Lógico: la nota el doble.

*(El «Tu turno 2» tiene dos huecos, y las dos cuentas están escritas en el enunciado. Ese ejemplo es justo el del corrector. La inversa y la diagonal, que asustan un poco, aquí solo hacen lo de la última línea: uno entre cada número, y la raíz.)*

### 2.4 · El ojo y el tacto, retratados

Ahora con los de verdad. Lo que nota el ojo cuando el pulgar se mueve **un milímetro**:

| | a los lados | arriba | hacia el fondo |
|---|---|---|---|
| En la foto se mueve | 1,6 píxeles | 1,6 | **0,0** |

Ese cero es toda la historia. Hacia el fondo puedes mover el pulgar un milímetro o un palmo, que el píxel no se entera.

Con 3 píxeles de duda para el ojo, y 12 milímetros para el tacto:

| Duda, en milímetros | a los lados | arriba | hacia el fondo |
|---|---|---|---|
| Solo el ojo | 1,9 | 1,9 | **200** |
| Solo el tacto | 12 | 12 | 12 |
| **Los dos** | **1,9** | **1,9** | **12** |

![Tres dibujos. El del ojo es una franja muy estrecha y larguísima. El del tacto, un círculo. El de los dos, una figura pequeña, estrecha y corta](imagenes/C4.3_saben_de_cosas_distintas.png)

Cada mancha es *«el pulgar puede estar por aquí»*. La del ojo es una aguja: finísima y sin fin. La del tacto, una moneda. ¿Y dónde pueden estar los dos de acuerdo? **Donde las dos manchas se pisan.** Eso es lo que queda a la derecha.

(El 200 no lo ha medido nadie. Es una pizca de sentido común que añade el cuaderno: *seguro que no está a más de 20 centímetros*. Sin ella, la duda del ojo hacia el fondo sería infinita, y el ordenador se quejaría de `Singular matrix`.)

Ahora entiendes la pregunta de las dos fotos de P4.3. Entre las dos yemas había casi cinco centímetros. Pero iban **a lo largo de la aguja**.

### 2.5 · Más de lo mismo no sirve

Una pregunta de taller. Tienes dinero para mejorar el robot. ¿Compras una cámara cuatro veces mejor, o una segunda cámara corriente, y la pones de lado? He hecho la cuenta:

| | a los lados | arriba | hacia el fondo |
|---|---|---|---|
| Una cámara | 1,9 | 1,9 | 200 |
| La misma, con cuatro fotos | 1,0 | 0,9 | **200** |
| Dos cámaras corrientes, una de frente y otra de lado | 1,9 | 1,3 | **1,9** |

Cuatro fotos afinan lo que ya sabía. De lo que no sabía, sigue sin saber. En cambio, lo que para una cámara es fondo, para la otra es un lado. Tienes dos ojos por algo parecido.

> **Al elegir un sensor nuevo no preguntes solo cuánto falla. Pregunta si sabe lo que los otros no saben.**

---

## Parte 3 · Un respiro

> **Buen sitio para parar.** El mejor veredicto es el que menos contradice a todos, contando cada queja en veces la duda de quien se queja. Lo que sabe cada testigo se suma. Y dos regulares que saben de cosas distintas valen más que dos buenísimos que saben de lo mismo.
>
> Hasta aquí, todos eran gente honrada. Faltan el tío Bernabé y los hermanos.

---

## Parte 4 · El que grita

### 4.1 · Uno contra nueve

Diez medidas de un hueso que mide 40 milímetros. Nueve son normales. En la décima, el buscador confundió una mancha de color con la yema:

```text
     40,4   39,1   40,9   39,7   40,2   38,8   41,1   40,3   39,5   95,0
```

La media de las nueve buenas: **40,0**. La de las diez: **45,5**. Uno solo ha arrastrado a los otros nueve más de cinco milímetros. El hueso no mide eso según **nadie**.

La culpa es de los cuadrados, que en C3.2 nos parecieron tan buenos. El que está a un milímetro protesta 1. El que está a 55 protesta 55², que son **3.025**. Es el tío Bernabé dando voces en el salón. No tiene más razón. Tiene más pulmones.

### 4.2 · Que nadie grite más de la cuenta

¿Lo echamos? Don Evaristo no lo echó. Es peligroso: si empiezas a echar a quien no te gusta, acabas oyendo lo que querías oír. Lo que hizo fue decirle: *«Bernabé, siga usted. Pero **en el mismo tono que los demás**»*.

Eso, en fórmula. Hasta cierto límite, crédito entero. A partir de ahí, va bajando:

$$\text{crédito} = \min\left(1,\ \frac{\text{límite}}{|\text{desacuerdo}|}\right)$$

Con un límite de 2 milímetros:

| Desacuerdo | Límite entre desacuerdo | Crédito |
|---|---|---|
| 1 | 2 / 1 = 2 | **1** (el máximo) |
| −2 | 2 / 2 = 1 | **1** |
| 8 | 2 / 8 | **0,25** |

*(El «Tu turno 3» es esa columna. Hay un truco para no preguntar si se pasa: `np.maximum(np.abs(desacuerdo), limite)` coge el mayor de los dos. Si el desacuerdo es pequeño, se queda en el límite, y límite entre límite es 1. Si es grande, manda él. Arriba el límite, abajo eso.)*

### 4.3 · Hacen falta un par de vueltas

El crédito depende de lo lejos que estés de la opinión. Y la opinión depende del crédito. ¿Por dónde se empieza? Por la media, aunque sea mala, y se da vueltas:

```text
     se empieza en 45,5.   La medida 40,4 está a 5,1    →   crédito 0,39
                           La loca, a 49,5              →   crédito 0,04
     vuelta 1              con esos créditos, dice          40,8
                           ahora la 40,4 está a 0,4     →   crédito 1
     vuelta 2              dice                             40,2
     vuelta 3              dice                             40,2     ya no se mueve
```

Fíjate en el principio, que es injusto. La loca ha movido tanto la opinión que **todas** parecen lejos. Las nueve honradas entran con un crédito de miseria. Pero ella, menos todavía. En cuanto la opinión vuelve un poco hacia su sitio, los demás recuperan la voz y la loca se queda sola.

![Nueve puntos azules amontonados cerca de 40 y uno solo en 95. La media, una raya roja, cae en 45,5, donde no hay nadie. La otra raya, en 40,2, cae en el montón](imagenes/C4.3_la_medida_loca.png)

Se llama estimación **robusta**. Casi ningún robot serio trabaja sin ella. Y es la vacuna del chispazo de P4.2, aquella lectura que la mano se creyó entera.

### 4.4 · ¿Y si los locos son más?

Lo cambié de sitio, para ver dónde se rompe. Diez medidas, y cada vez más locas, todas gritando 95:

![La media sube en línea recta. La otra se mantiene cerca de 40 hasta cuatro locas, con cinco salta a 68 y con seis dice 94](imagenes/C4.3_cuando_los_locos_son_mayoria.png)

Con una, con dos, con tres, hasta con **cuatro** de diez, aguanta: 41,7. Con cinco, empate, y no sabe qué hacer. Con seis, dice 94, muy convencida.

No es un fallo de la fórmula. Si en un salón la mayoría dice lo mismo, para quien no estaba allí **eso es** lo que pasó. Ninguna cuenta te salva de una mayoría equivocada. Para eso hace falta lo que viene.

---

## Parte 5 · El que miente siempre

### 5.1 · Uno coherente es peor que uno loco

Al loco se le nota porque está **solo**. ¿Y si el ojo está torcido, y falla siempre 9 milímetros hacia el mismo lado? Ese no grita. Es educado, tranquilo, y siempre cuenta lo mismo. Preguntarle cien veces no sirve de nada: es el sesgo de C4.2.

Con **dos** testigos que no se ponen de acuerdo, tampoco hay nada que hacer. Uno de los dos miente. ¿Cuál? Tira una moneda.

Hacen falta **tres**. Si dos coinciden y el tercero no, ya tienes por dónde tirar. A tener más testigos de los justos, para poder comprobar, se le llama **redundancia**. Suena a que sobra. No sobra.

### 5.2 · El que está más solo

¿Cómo se encuentra al raro, con números? Mide las distancias de cada uno a los demás, y súmalas. Dicen **50**, **41** y **40**:

| Testigo | Sus distancias | Suman |
|---|---|---|
| El ojo: 50 | a 41, 9. A 40, 10 | **19** |
| El tacto: 41 | a 50, 9. A 40, 1 | 10 |
| Los sensores: 40 | a 50, 10. A 41, 1 | 11 |

El ojo.

*(En el «Tu turno 4», esa última columna ya está hecha y se llama `lejania`. Tú buscas **el puesto** del mayor, con `.argmax()`, y con ese puesto coges el nombre de la lista.)*

### 5.3 · Una mentira pequeña se esconde

¿Lo pilla siempre? No. Cada uno tiembla unos 3 milímetros por su cuenta, y a veces el honrado tiembla más que el mentiroso miente:

| Miente… | Lo pilla, de cada 100 |
|---|---|
| 2 mm | 38 |
| 5 mm | 53 |
| 10 mm | 83 |
| 20 mm | 99 |

Señalando al azar, acertarías 33. Así que una mentira de 2 milímetros es casi invisible. Pero, claro, tampoco hace casi daño. Las que hacen daño son las que se ven.

Por esto mismo los aviones llevan **tres** ordenadores de vuelo, o más. Hacen todos la misma cuenta, y votan.

Y en P4.3 había una votación, aunque no lo dijimos. Los testigos eran los **cuatro dedos**. Si se quejaba uno, era él. Si se quejaban los cuatro, era el ojo, que era lo único que tenían en común.

### 5.4 · Los hermanos de la panadería

El cuaderno avisa de una cosa y la deja ahí: si mienten **dos**, y en lo mismo, ganan. Lo he probado. Dos testigos mienten 10 milímetros, igual, y el tercero dice la verdad:

> De cada 100 veces, **83** señala al honrado.

El mismo 83 de antes. La cuenta es la misma, y funciona a la perfección. Solo que ahora trabaja para los mentirosos.

Por eso don Evaristo les preguntó a los hermanos si lo habían hablado antes. No los descartó. Los contó **como uno**. Dos opiniones que salen del mismo sitio son una sola, dicha dos veces. En una fábrica pasa cada día: dos sensores en el mismo cable, dos cámaras con la misma lente sucia. Parecen dos. Es uno.

---

## Parte 6 · ¿Lo hacemos así las personas?

En 2002, Marc Ernst y Martin Banks les pidieron a varias personas que dijeran el grosor de una barra. Podían **verla y tocarla** a la vez. Pero había trampa: lo que veían y lo que tocaban no coincidía del todo.

Con la imagen nítida, casi todos decían lo que decía el ojo. Entonces empezaron a ensuciar la imagen. Un poco. Otro poco. Y la gente, sin que nadie les dijera nada, se fue fiando más de la mano. En la proporción que dice la fórmula de Ana y Blas.

Eso **no** quiere decir que lleves una raíz cuadrada en la cabeza. Quiere decir que, en ese caso, tu cerebro **acaba en el mismo sitio** que la mejor mezcla posible. Cómo llega, es otro cantar. Y en otros experimentos, la gente se aparta de ella.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Sumar píxeles con milímetros | Manda el que use las unidades más pequeñas, porque sus números son más grandes | Antes, dividir cada uno entre su duda |
| Inventarse dudas pequeñas | Ese testigo manda sin merecerlo | Medirlas, y tirar por lo alto |
| Contar dos veces al mismo testigo | Parece que hay acuerdo | Dos opiniones que salen del mismo sitio son una |
| Quitar a mano lo que no gusta | Acabas viendo lo que querías ver | Bajar el crédito con una regla, igual para todos |

Del segundo hay una historia. En P4.3 habíamos medido que el tacto varía unos 5 milímetros, y luego le pusimos una duda de **12**. ¿Por qué? El cuaderno cuenta que, preparándolo, con un 5 los dos juntos salían **peor** que el ojo solo.

Con mis quince golpes a oscuras he ido cambiando ese número:

| Duda que le pongo al tacto | 3 | 5 | 8 | 12 | 20 | 40 |
|---|---|---|---|---|---|---|
| Error de los dos juntos, mm | 4,7 | 4,0 | 3,6 | 3,8 | 4,6 | 5,8 |

(El ojo solo, 6,7.) A mí no me ha salido tan dramático: con 5 siguen ganando los dos. Pero la dirección es la misma. El mejor sitio no está en los 5 que medimos, sino más arriba.

La explicación es buena. La mano, al tocar, toca **siempre de la misma manera**. Así que no falla unas veces por aquí y otras por allá. Falla siempre hacia el mismo lado. Diez toques suyos no son diez testigos. Son los hermanos de la panadería. Contarlos con la duda pequeña sería creerles diez veces. Subirles la duda es una manera rápida, un poco a ojo, de contarlos por lo que valen.

---

## Parte 8 · Lo que está simplificado

- **La información del ojo** está calculada en un solo punto. Con el pulgar en otro sitio, los números cambian un poco. La aguja sigue siendo una aguja.
- **La votación** supone que miente uno. Si son dos, y en lo mismo, ganan ellos. Ya lo has visto.

---

## Parte 9 · Por dentro

De consulta. Los bloques anteriores son los de la etapa 3.

| Orden | Qué hace |
|---|---|
| `tabla_del_ojo(punto)` | Mueve el punto medio milímetro a cada lado, en las tres direcciones, y mira cuántos píxeles cambia |
| `tabla @ direcciones` | La misma tabla, contada en las direcciones del ojo en vez de las del mundo. Así «el fondo» es el fondo de verdad |
| `np.subtract.outer(a, a)` | Todas las restas posibles, cada uno con cada uno |
| `np.maximum(a, b)` | El mayor de los dos, número a número |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Mínimos cuadrados ponderados | Los de siempre, dividiendo cada desacuerdo entre su duda |
| Información | Lo contrario de la duda. La que se suma cuando hay varios testigos |
| Estimación robusta | La que aguanta unas cuantas medidas locas |
| Redundancia | Tener más testigos de los justos, para poder comprobar |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y una cuesta con dos dueños | Recuadro y Parte 1 |
| 3. Cada testigo sabe de una cosa | Partes 2 y 3 |
| 4. El testigo que se vuelve loco | Parte 4 |
| 5. El testigo que miente siempre | Parte 5 |
| 6. ¿Lo hacemos así las personas? | Parte 6 |
| 7. Errores típicos | Parte 7 |
| 8 a 10. Simplificaciones, por dentro y palabras | Partes 8, 9 y 10 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un salón de ayuntamiento, una que oye, otro que ve de lejos, uno que grita, dos que se ponen colorados, y un vendedor de piensos que los escucha a todos y no le da la razón entera a ninguno.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** El sensor de la yema nota lo que le empujan **de frente**. De lo que se le escurre **de lado** no dice ni pío. Y de eso depende que se te caiga el vaso. En la carta de P4.4 la mano aprende a notar que algo se le está yendo, antes de que se le vaya. Si hoy algo se te atasca, será la tabla de la información. Quédate con el dibujo de las tres manchas: una aguja, una moneda, y el trocito donde las dos se pisan. La tabla no dice nada más que eso.
