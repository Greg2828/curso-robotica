# Carta del cuaderno C5.2

## Los cinco sitios del río

*Para leer antes de abrir `C5.2_explorar.ipynb`. Va después de la carta de P5.2.*

---

Querido nieto:

De chico pescaba con un amigo, Tomás. En el río había cinco sitios buenos: el puente, el molino, la piedra, el remanso y las raíces. Una tarde daba para echar la caña en uno. ¿En cuál?

Tomás tenía el suyo: el molino. Un día sacó allí una trucha como un brazo, y desde entonces, el molino. Yo iba dando vueltas por los cinco, según me daba. Y nos pasábamos la vida discutiendo.

Un verano, el 30 de agosto, le dije: «Mañana probamos las raíces, que solo hemos ido dos veces». Y Tomás me contestó una cosa que tardé años en entender: «¿**Mañana**? Mañana es el último día. Las raíces se prueban en junio».

Tenía toda la razón. Y llevaba todo el verano equivocado.

El problema de P5.2 es ese río. Los matemáticos lo han disfrazado de otra cosa, una sala con cinco máquinas tragaperras, y le han sacado las tripas. Hoy verás tres. Cuánto **cuesta** no saber. Cuánto conviene probar, según **cuánto te queda**. Y una manera de probar mucho más lista que ir dando vueltas.

La carta se lee en tres cuartos de hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De C5.1:** el valor esperado. Lo que da algo, de media, si lo haces muchísimas veces. Y la duda, que baja con la **raíz** de las veces.
>
> **De P5.2:** explorar y aprovechar. Y aquella mano que se convenció de que el mando no giraba.

---

## Parte 1 · Lo que te pierdes

### 1.1 · La factura

Cinco máquinas. (O cinco sitios del río.) Dan premio 20, 35, 50, 40 y **60** de cada 100 veces. La mejor es la última. Tú no lo sabes. Solo puedes ir tirando, y apuntando.

Si lo supieras, irías siempre a la de 60. Así que cada vez que vas a otra, **te pierdes algo**. En la de 50, diez de cada cien. En la de 20, cuarenta.

```text
     lo que da la mejor          0,60
     lo que da la que elegiste   0,50
     lo que te has perdido       0,10
```

Suma todo lo que te has ido perdiendo, tirada a tirada. A eso se le llama **arrepentimiento**. Suena a confesionario. Yo prefiero llamarlo la **factura**: lo que has pagado por no saber.

*(El «Tu turno 1» es esa resta, para muchas tiradas de golpe. `maquinas[elegidas]` da lo que vale cada máquina que tocaste. Y se la restas a la mejor de todas.)*

Fíjate en una cosa que parece un detalle. No miramos si **tocó** premio. Miramos lo que esa máquina da **de media**. Es a propósito. Un día vas al mejor sitio, y no pica nada. ¿Te arrepientes? No hay de qué: elegiste bien. Otro día vas al peor, y sacas una trucha. Eso sí es para arrepentirse, aunque vuelvas a casa contento. Porque mañana volverás al peor.

> **Perder jugando bien no es para arrepentirse. Ganar jugando mal, sí.**

### 1.2 · La forma de la línea

Cuatrocientas personas juegan mil tiradas cada una. Tres maneras de ser:

![Tres líneas que suben. La gris, de quien siempre explora, es una recta que llega a 190. La roja, de quien nunca explora, va al principio pegada a la azul y luego sigue recta hasta 86. La azul, que explora una de cada diez, se tumba y acaba en 48](imagenes/C5.2_la_factura.png)

| | Factura en mil tiradas | Acaba en la mejor |
|---|---|---|
| Nunca explora (Tomás) | 86 | 48 de cada 100 |
| Explora 1 de cada 10 | **48** | **80** |
| Siempre explora (yo) | 190 | 20 |

No mires solo dónde acaban. Mira la **forma**. Una recta que sube siempre igual es alguien que **no aprende**: hoy pierde lo mismo que ayer. Ese era yo. Una línea que se va tumbando es alguien que cada vez se equivoca menos.

Y mira la roja, que engaña. Hasta las doscientas tiradas va pegada a la azul. Dirías que son igual de listas. Y entonces la azul se tumba, y la roja sigue recta, para siempre. Más de la mitad de los Tomases se han casado con una máquina que no era la buena. ¿Por qué? Porque la buena les falló las primeras veces, y no volvieron.

---

## Parte 2 · ¿Cuánto te queda?

Estás de paso en una ciudad. **Una** cena. ¿Pruebas a ciegas, o vuelves al sitio donde has comido bien a mediodía? A mediodía. Ahora imagina que te has **mudado** allí para diez años. ¿Sigues yendo a ese?

La misma pregunta, y dos respuestas. Lo que ha cambiado es el **futuro**. Aquí está en números: lo que se pierde de cada 100 tiradas, según el atrevimiento y según cuánto se juega:

| Si juegas… | 0 | 0,02 | 0,05 | 0,1 | 0,2 | 0,4 | 1 | El mejor |
|---|---|---|---|---|---|---|---|---|
| 10 veces | **16,2** | 16,3 | 16,4 | 16,6 | 16,8 | 17,5 | 19 | 0 |
| 100 | 10,2 | 10,0 | **9,8** | 9,9 | 10,2 | 12,3 | 19 | 0,05 |
| 1.000 | 8,6 | 6,1 | 5,1 | **4,8** | 5,6 | 8,5 | 19 | 0,1 |
| 5.000 | 8,4 | 3,1 | **2,5** | 2,7 | 4,2 | 7,8 | 19 | 0,05 |

*(El «Tu turno 2» busca, en cada columna, la fila que menos pierde. Es un `argmin` hacia abajo, `axis=0`, y con ese puesto se coge el atrevimiento de la lista.)*

Léela por filas, despacio.

- **Diez tiradas.** Lo mejor es no probar nada. No hay tiempo de cobrar lo que aprendas. Es el 31 de agosto.
- **Cien.** Da casi igual lo que hagas, mientras no te pases.
- **Mil.** Uno de cada diez.
- **Cinco mil.** No explorar sale **más del triple de caro**. 8,4 contra 2,5.

¿Y por qué la última prefiere 0,05, y no 0,1? ¿No habíamos quedado en que cuanto más futuro, más explorar? Y explora más. Haz la cuenta: 0,05 de 5.000 son **250** pruebas. 0,1 de 1.000 son 100. Prueba mucho más. Pero la parte es más pequeña, porque llega un momento en que ya **sabes**, y seguir tirando en la de 20 es tirar el dinero.

> **Explorar es una inversión. Cuanto más futuro te queda para cobrarla, más te conviene.**

Por eso el atrevimiento de P5.2 **bajaba**. Al principio quedaban 400 peticiones por delante. Al final, ninguna. Y por eso los niños lo tocan todo, y tu abuelo pide lentejas. No es que yo sea un cobarde. Es que he echado la cuenta. (Tu abuela dice que la he echado mal.)

---

## Parte 3 · Un respiro

> **Buen sitio para parar.** No saber tiene una factura. Quien no aprende la paga siempre igual, y quien nunca prueba se casa con la equivocada. Y cuánto conviene probar depende de cuánto te queda.
>
> Pero hasta ahora hemos probado a voleo. Y eso es bastante tonto.

---

## Parte 4 · Explorar con cabeza

### 4.1 · No es lo mismo malo que desconocido

Has ido al puente doscientas veces, y allí no pica nada. ¿Para qué vas a volver? Y a las raíces has ido **dos**. Las dos, nada. ¿De verdad sabes que son malas?

Un dado no distingue esas dos cosas. Te manda al puente con las mismas ganas que a las raíces. Y son lo contrario. Del puente **sabes que es malo**. De las raíces **no sabes si son buenas**.

Pues a cada sitio, además de su media, súmale un premio por **desconocido**. ¿Cuánto premio? Eso ya lo tienes. Es la duda de C5.1, la que baja con la raíz de las veces:

$$\text{puntos} = \text{media} + \frac{1}{\sqrt{\text{veces}}}$$

A mano, con dos máquinas:

| | Media | Veces | 1 / raíz de las veces | Puntos |
|---|---|---|---|---|
| La conocida | 0,5 | 100 | 0,1 | 0,6 |
| La casi nueva | 0,4 | 4 | 0,5 | **0,9** |

Gana la de 0,4. **No porque sea mejor. Porque podría serlo.** Con cuatro tiradas, ¿quién sabe?

(¿Por qué un 1 arriba? Con notas de 0 y 1, la duda es, como mucho, 0,5 entre la raíz. Aquí se suman **dos** dudas. Es lo más alto que esa máquina podría valer, siendo razonable.)

*(El «Tu turno 3» es esa fórmula, para las cinco de golpe. `np.sqrt` es la raíz.)*

### 4.2 · Se gana en los dos casos

![Dos líneas en cinco mil tiradas. La azul, a voleo, sube sin parar hasta 133. La verde, con optimismo, sube un poco al principio y se queda casi plana en 41](imagenes/C5.2_con_optimismo.png)

De 133 premios perdidos a **41**. La tercera parte. Y sin tirar un dado en toda la partida. Mira a dónde ha ido cada uno:

| | 20 | 35 | 50 | 40 | **60** |
|---|---|---|---|---|---|
| A voleo, 1 de cada 10 | 2 % | 2 | 7 | 3 | 86 |
| Con optimismo | 0 % | 0 | 6 | 1 | **93** |

A las malas de verdad casi ni las toca. Gasta sus pruebas donde tienen sentido: en la de 50, que es la que **se podría confundir** con la buena.

Se llama **optimismo ante la incertidumbre**, y es una de las ideas más bonitas de todo el refuerzo. Piensa en lo que pasa cuando vas a un sitio desconocido con ilusión:

- Si era bueno, **has encontrado algo bueno**.
- Si no lo era, **has aprendido**. Ahora has ido una vez más, tu duda baja, sus puntos bajan, y no vuelves.

Ganas en los dos casos. El pesimista, en cambio, si acierta no se entera, y si se equivoca, tampoco.

Le he buscado las cosquillas al 1 de la fórmula. ¿Cuánto optimismo es el bueno?

| Optimismo | la cuarta parte | la mitad | **1** | el doble | cuatro veces |
|---|---|---|---|---|---|
| Pierde, en 5.000 tiradas | 343 | 159 | **41** | 61 | 176 |

Quedarse corto sale carísimo: con la cuarta parte, vuelves a ser Tomás. Pasarse sale caro, pero menos. Puestos a equivocarse, mejor un poco más ilusionado de la cuenta. Tampoco lo digo solo por las máquinas.

---

## Parte 5 · Saber olvidar

A mitad de la partida, el dueño del local cambia las máquinas. La mejor pasa a ser la peor. O vienen las lluvias, y el remanso se llena de barro. Es el motor desgastado de P5.2.

¿Cuánto tardas en enterarte? Depende de con qué hagas la media:

![Una línea gris que vale 0,6 y en la tirada 300 cae a 0,2. La roja, la media de todas las notas, baja despacísimo y al final va por 0,43. La verde, la media de las últimas 60, baja enseguida y tiembla](imagenes/C5.2_saber_olvidar.png)

La roja hace la media de **toda la vida**. Doscientas tiradas después del cambio, la máquina da 0,2, y ella todavía cree que da **0,43**. Arrastra el pasado como una mochila.

La verde solo mira las **últimas 60**. A las pocas decenas de tiradas ya se ha enterado, y al final dice 0,18. ¿Y qué paga? Que **tiembla**. Sesenta notas dan más duda que quinientas.

*(El «Tu turno 4» es la verde. Los últimos de una lista se cogen contando desde el final: `[-3:]` son los tres últimos.)*

¿Te suena el trato? Es el de los filtros de P4.2, con otro abrigo. Quieto y tarde, o rápido y nervioso. Aquí se llama memoria. Y tampoco sale gratis.

---

## Parte 6 · Y la cámara, ¿qué pinta aquí?

En P5.2 la libreta se llenaba con lo que **leía el ojo**. Un ojo que tiembla añade su propia duda a cada nota, y las dudas se suman. Hacen falta más repeticiones para estar igual de segura.

Y hay algo más, que es una puerta grande. El optimismo necesita saber **cuántas veces** has probado algo. Con cinco máquinas es fácil: palotes en una libreta. ¿Y con cuatro motores? No hay dos gestos iguales. ¿Y con fotos? No hay dos fotos iguales en toda tu vida. ¿Cuántas veces has visto **esto**, exactamente? Ninguna. Todo es nuevo. Y si todo es nuevo, nada lo es.

No se puede contar. En el 5.9 lo resolveremos de otra manera, muy astuta: si no sabes predecir lo que va a pasar, es que **es nuevo para ti**.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Descartar algo porque falló una vez | Te quedas con lo segundo mejor, para siempre | Darle el beneficio de la duda |
| Explorar siempre igual | Pagas la factura hasta el final | Que baje con el tiempo |
| Medir a una mano mientras explora | Parece peor de lo que es | Examen aparte, sin explorar |
| Promediar toda la vida en un mundo que cambia | Aciertas sobre el pasado | Olvidar |

---

## Parte 8 · Lo que está simplificado

- **La fórmula de los libros** se llama UCB, y lleva dentro de la raíz un trozo que crece muy despacio con las tiradas, para que ninguna máquina quede olvidada del todo. En partidas cortas apenas se nota, y aquí se ha quitado.
- **Las máquinas no se acuerdan.** Tirar de una no cambia las otras. En el río no es así: si pescas todos los días en el molino, en el molino se acaban las truchas. En el mundo de verdad, lo que haces ahora cambia lo que podrás hacer después. Eso empieza en el 5.3.

---

## Parte 9 · Por dentro

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `jugar(puntuar, atrevimiento, …)` | 400 personas a la vez: cada fila de las tablas es una |
| `np.where(condición, a, b)` | Donde se cumple, `a`. Donde no, `b` |
| `premios[filas, elige] += …` | A cada persona le apunta el premio en la máquina que ha elegido |
| `.cumsum()` | La suma que se va acumulando: 1, 2, 3 se convierte en 1, 3, 6 |
| `lambda medias, veces: medias` | Una función de un renglón. Esta dice: *los puntos son la media, y punto*. Es Tomás |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Tragaperras de varios brazos | El nombre del problema de explorar o aprovechar (*multi-armed bandit*) |
| Arrepentimiento | Todo lo que has dejado de ganar por no saber |
| Optimismo ante la incertidumbre | Tratar lo desconocido como si fuera lo mejor que razonablemente puede ser |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y lo que te pierdes | Recuadro y Parte 1 |
| 3. ¿Cuánto te queda? | Partes 2 y 3 |
| 4. Explorar con cabeza | Parte 4 |
| 5. ¿Y si las máquinas cambian? | Parte 5 |
| 6. Y la cámara, ¿qué pinta aquí? | Parte 6 |
| 7. Errores típicos | Parte 7 |
| 8 a 10. Simplificaciones, por dentro y palabras | Partes 8, 9 y 10 |

Hora y cuarto, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: dos críos con cañas en el último día de agosto, y un sitio bajo unas raíces al que solo fueron dos veces.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hasta ahora, un intento era **una** decisión. Un golpe a la radio, un manotazo al mando. Pero hay cosas que no se hacen de un manotazo. En la carta de P5.3 hay que empujar un cubo hasta una marca, y no hay más remedio que mirar, empujar un poco, y volver a mirar. Si hoy algo se te resiste, será que la peor media gane en puntos. Piensa en dos restaurantes. En uno has comido cien veces, y está bien. En el otro, una, y estaba regular. ¿De cuál puedes llevarte una alegría?
