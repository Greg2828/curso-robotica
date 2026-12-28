# Carta del cuaderno C2.5

## El jamón del hueco doce

*Para leer antes de abrir `C2.5_azar_y_buenos_datos.ipynb`. Va después de la carta de P2.5, y cierra la etapa 2.*

---

Querido nieto:

En la feria de mi pueblo había una señora con un tablero de clavos. Le dabas una moneda, te daba una bola, y la soltabas por arriba. La bola iba dando tumbos, *tac, tac, tac*, izquierda, derecha, y caía en uno de los trece huecos de abajo. Cada hueco tenía su premio.

En el del centro, un caramelo. En los de al lado, otro caramelo. Un poco más allá, un llavero. Y en los dos de los extremos, allí al fondo, colgaba **un jamón**.

Me gasté la paga entera. Yo pensaba: hay trece huecos y dos jamones. Dos de trece, no está mal. Me fui a casa con los bolsillos llenos de caramelos y una sospecha.

La señora no hacía trampas. Ni la bola estaba trucada, ni los clavos torcidos. Pero ella sabía una cosa que yo no: que **el azar tiene forma**. Junta mucho azar, y sale un dibujo, siempre el mismo. De ese dibujo viven las ferias, los seguros, las encuestas y la inteligencia artificial.

Una hora de lectura. La parada, al final de la Parte 6.

> **Lo que necesitas de antes**
>
> **De P2.5:** un histograma es repartir en cajones y contar. La mano tímida tenía cajones vacíos. Y tiramos las posturas en las que los dedos se tocaban.
>
> **De P2.3:** al hacer la media, los errores se tapan unos a otros. Cuatro veces más lecturas, la mitad de fallo.
>
> **De C1.2:** el borracho que da pasos a cara o cruz. Y la diferencia entre **temblor** (ruido) y **manía** (sesgo).
>
> **De Py0.5a:** la media de una máscara es la parte de verdaderos.

---

## Parte 1 · El muro

![A la izquierda, un tablero triangular con doce filas de clavos y el camino de tres bolas. A la derecha, dónde han acabado cinco mil: una campana, alta en el centro y casi vacía en los extremos](imagenes/C2.5_el_tablero.png)

Doce filas de clavos. En cada clavo, cara o cruz. De **una** bola no puedes saber nada. ¿Y de cinco mil?

Una campana. Nadie la ha dibujado. No hay en el programa ninguna línea que diga «haz una campana». Cambia la semilla, y sale otra vez. Mira los extremos: en el hueco 12, donde estaba el jamón, de cinco mil bolas no ha caído **ninguna**.

> **¿De dónde sale la forma, si cada clavo es puro azar?**

---

## Parte 2 · Contar caminos

Vamos a hacer el tablero pequeño, de cuatro filas, y a contar **por cuántos caminos** se llega a cada sitio. La regla es muy sencilla. A cada clavo se llega desde los dos de encima. Así que sus caminos son los de uno más los del otro:

```text
                    1
                 1     1
              1     2     1
           1     3     3     1
        1     4     6     4     1
```

Para el hueco de la izquierda del todo hay que caer a la izquierda las cuatro veces: **un** camino. Para el del centro valen seis: izquierda-izquierda-derecha-derecha, izquierda-derecha-izquierda-derecha… cualquier mezcla con dos y dos.

Sigue sumando hasta la fila doce. Al extremo se llega por **1** camino. Al centro, por **924**. Y en total hay 4096.

Así que la bola no prefiere el centro. No tiene preferencias, es una bola. Lo que pasa es que **hay más maneras** de llegar a él. Y la señora de la feria lo tenía muy claro: un jamón cada dos mil bolas. Con lo que sacaba, compraba el jamón y la tienda.

---

## Parte 3 · Probabilidad es contar

### 3.1 · La parte de las veces

La **probabilidad** de algo es la parte de las veces que ocurre, si lo repites muchísimo. Va de 0, nunca, a 1, siempre. Que salga un 4 en un dado, uno de cada seis: 0,167.

¿Y si no sabes calcularla? Con el tablero hemos podido, contando caminos. ¿Pero cuál es la probabilidad de que un robot coja bien un tornillo? No hay caminos que contar. Entonces se cuenta **lo que pasa**. Se prueba muchas veces y se mira.

*(El «Tu turno 1» es contar. `tiradas == cara` es una máscara de síes y noes, y su `.mean()` es la parte de síes.)*

![El porcentaje de cuatros según el número de tiradas. Con 10 sale 20, con 30 sale 10, con cien 19, y a partir de mil se pega a la raya de uno de cada seis](imagenes/C2.5_contar.png)

Con diez tiradas puede salir cualquier cosa. Con treinta, *un 10 %*, que es una barbaridad. Con cien mil, 16,5: casi clavado.

### 3.2 · «Mi robot no falla nunca»

Esto te va a servir más que nada de lo que hay en esta carta. Alguien te enseña un robot. Lo prueba **tres veces**, y las tres coge la pieza. «Cien por cien de acierto», dice.

Pongamos que ese robot, en realidad, acierta el **80 %**. O sea, que falla una de cada cinco. ¿Qué probabilidad hay de que en tres intentos salga todo bien? Es la cuenta de la 3.3: 0,8 × 0,8 × 0,8 = **0,51**. La mitad de las veces, un robot que falla uno de cada cinco te hará una demostración perfecta.

| Intentos | Un robot del 80 % los hace todos bien… |
|---|---|
| 3 | el 51 % de las veces |
| 5 | el 33 % |
| 10 | el 11 % |
| 20 | el 1 % |

Un porcentaje sin decir de cuántos intentos no es un dato. Es publicidad. Se dice «19 de 20», y que cada cual juzgue.

### 3.3 · Varias cosas a la vez

¿Y que salgan **dos** cuatros con dos dados? De cada seis veces que acierta el primero, el segundo acierta una. Uno de cada 6 × 6 = 36. Se **multiplican**. Vale siempre que una cosa no influya en la otra: que sean **independientes**.

*(El «Tu turno 2» multiplica una probabilidad por sí misma varias veces. O sea, una potencia: `p ** cuantas`.)*

Con eso el cuaderno hace una pregunta estupenda. La mano balbucea. ¿Cada cuánto cerrará **mucho** varios motores a la vez? Mucho es en su último cajón de diez, o sea, una de cada diez veces:

| Motores a tope a la vez | Una de cada… |
|---|---|
| 1 | 10 |
| 2 | 100 |
| 4 | 10 000 |
| **12, un puño cerrado** | **un billón** |

Un billón de posturas. A 40 por segundo, unos **ochocientos años** para que salga un puño por casualidad. Con el azar se conoce el cuerpo. **No se encuentran habilidades.** Nadie ha aprendido a tocar una sonata aporreando. Por eso la etapa 5 tendrá que inventar otra manera de buscar.

### 3.4 · Cuando no son independientes

La palabra importante era *independientes*, y es la que todo el mundo se salta. He hecho la prueba con tres dedos que se mueven **casi juntos**, como te pasa a ti con el corazón y el anular. Cada uno cierra mucho una de cada diez veces. ¿Los tres a la vez?

- Multiplicando: 0,1 × 0,1 × 0,1 = una de cada **mil**.
- Contando: el **6 %**. Una de cada diecisiete.

Sesenta veces más de lo que decía la cuenta. Porque si uno se cierra, los otros van detrás. Bancos enteros se han arruinado por esa multiplicación: calcularon lo raro que sería que muchos dejaran de pagar a la vez, y se les olvidó que, cuando uno no paga, suele ser por algo que les pasa a todos.

> **La probabilidad se mide contando, y contando mucho. Las de cosas independientes se multiplican, y enseguida se hacen diminutas.**

---

## Parte 4 · Dos números para resumir mil

### 4.1 · El centro y la anchura

Tienes mil lecturas de un sensor. ¿Cómo se las cuentas a alguien por teléfono? Con dos números. La **media**: por dónde andan. Y la **desviación**: cuánto se suelen apartar.

Con uno solo no basta. «De media, la sopa está templada.» Ya. Medio plato hirviendo y medio helado.

La desviación es una receta de cuatro pasos. Vamos a hacerla con los ocho números del corrector: 2, 4, 4, 4, 5, 5, 7, 9. Su media es 5.

```text
   los números                2    4    4    4    5    5    7    9
   1. les quito la media     −3   −1   −1   −1    0    0    2    4
   2. al cuadrado             9    1    1    1    0    0    4   16
   3. la media de eso         32 / 8  =  4
   4. la raíz                 √4  =  2
```

¿Por qué el paso 2? Prueba a saltártelo. Los del paso 1 suman −3 −1 −1 −1 + 2 + 4 = **0**. Siempre da cero, con cualquier lista: los de arriba tapan a los de abajo. Al cuadrado son todos positivos, y ya no se tapa nadie. El paso 4 deshace el cuadrado para volver a los grados de siempre.

*(El «Tu turno 3» son esos cuatro pasos en una línea, de dentro afuera, como una muñeca rusa. NumPy ya lo trae hecho, `valores.std()`. Pero ahora sabrás qué hay dentro de la muñeca.)*

### 4.2 · La regla del 68 y el 95

Aquí están veinte mil lecturas del sensor de P2.3, que tenía 1 grado de ruido:

![Una campana de lecturas centrada en 45 grados. La franja de 44 a 46 está marcada con el 68 por ciento, y la de 43 a 47, con el 95](imagenes/C2.5_la_campana.png)

La campana otra vez. Y trae una regla que vale **para todas**, sean de lo que sean:

| A menos de… de la media | Caen dentro |
|---|---|
| 1 desviación | el 68 % |
| 2 | el 95 % |
| 3 | el 99,7 % |

¿Para qué quieres saberlo? Para saber **cuándo asustarte**. El sensor tiene 1 grado de desviación. Te marca 2 grados de más. Bah, pasa una de cada veinte veces. Te marca 3: raro. Te marca **5** de más. Eso no es ruido. *Ha pasado algo.* Muchísimas alarmas de las fábricas son esa regla, y nada más.

### 4.3 · Por qué el ruido tiene esa forma

¿Y qué tiene que ver un sensor con un tablero de clavos? El error de un sensor no es una sola cosa. Es un poquito de calor, más una vibración, más un cable que pasa cerca, más… Cada cosita empuja a un lado o a otro. Como los clavos. Y el error es **la suma**.

Lo asombroso es que da igual cómo sea cada cosita. Lo he probado con la menos acampanada que se me ha ocurrido, una caja que reparte **por igual**, sin ninguna preferencia:

![Cuatro histogramas. Un solo azar uniforme es un rectángulo. La suma de dos es un triángulo. La suma de tres ya parece una campana. La suma de doce es una campana](imagenes/C2.5_nace_la_campana.png)

Uno solo, un ladrillo. Sumas **dos**, y sale un tejado. Sumas **tres**, y ya no sabrías decir si es una campana. Con doce lo es. Nadie se lo ha mandado a nadie. Es contar caminos otra vez: para que la suma sea enorme, tienen que ser enormes *todas a la vez*, y de eso hay muy pocas maneras. Para que salga algo intermedio, hay miles.

Es de lo más bonito que hay en las matemáticas. Se llama *teorema central del límite*. A la campana la llaman distribución **normal**, y es la que da `azar.normal(media, desviación)`. La otra que conoces, `azar.uniform`, es el ladrillo.

---

## Parte 5 · De dónde sale la raíz

### 5.1 · El borracho, por fin

En C1.2 te presenté a un borracho que daba pasos a cara o cruz, y te dije que tras cien pasos andaría por el diez. En P2.3 te lo repetí. Y las dos veces te pedí que me creyeras. Ya no hace falta.

![Cuarenta paseos de cien pasos a cara o cruz. Se abren como un abanico, y casi todos quedan cerca de dos curvas que crecen como la raíz del número de pasos](imagenes/C2.5_cuarenta_paseos.png)

Cuarenta borrachos. Se abren en abanico, y las dos curvas claras son la raíz del número de pasos. ¿Por qué la raíz?

Fíjate en el **cuadrado** de dónde está. Pongamos que va por el sitio 3. Su cuadrado es 9. Da un paso: o acaba en el 4, cuyo cuadrado es 16, o en el 2, cuyo cuadrado es 4. ¿La media de los dos? (16 + 4) / 2 = **10**. Uno más que antes.

Prueba con el 7. Cuadrado, 49. O va al 8, 64; o al 6, 36. La media, **50**. Uno más.

Pasa siempre, esté donde esté. **Cada paso le suma uno al cuadrado.** Así que tras cien pasos, el cuadrado vale, de media, cien. Y la distancia típica es la raíz: **diez**. Ya está. Eso es todo el misterio. He hecho pasear a tres mil: 9,8.

### 5.2 · Y las lecturas

Los errores de tus lecturas son los pasos del borracho. Sumas $n$ lecturas: sus errores no suman $n$, se anulan a medias, y juntos solo valen $\sqrt{n}$. Después, para hacer la media, divides entre $n$:

$$\text{fallo de la media} = \frac{\sqrt{n} \cdot \text{desviación}}{n} = \frac{\text{desviación}}{\sqrt{n}}$$

*(El «Tu turno 4» es la de la derecha.)*

| Lecturas | Raíz | El fallo queda en |
|---|---|---|
| 1 | 1 | 1 |
| 4 | 2 | 0,5 |
| 25 | 5 | 0,2 |
| 100 | 10 | **0,1** |
| 400 | 20 | 0,05 |

Dale la vuelta y dice **lo que cuesta la precisión**. Para fallar diez veces menos hay que medir **cien** veces más. Por eso las encuestas serias preguntan a mil personas, y no a un millón. Mil veces más caro, para mejorar treinta. No compensa.

### 5.3 · Lo que ninguna media arregla

Hay una condición escondida, la misma de la 3.4. Los pasos del borracho son a **cara o cruz**, independientes. ¿Y si cojea? Le he puesto a un sensor, además de su temblor, una manía: está atornillado 2 grados torcido.

| Lecturas | Fallo |
|---|---|
| 1 | 2,0 grados |
| 100 | 2,0 |
| 10 000 | **2,0** |

Diez mil lecturas, y ni una centésima mejor. El temblor se ha ido. **La manía se queda entera.** Es la diferencia entre una balanza que baila y una balanza mal puesta a cero. A la primera le preguntas muchas veces. A la segunda hay que cambiarle el cero.

---

## Parte 6 · Un respiro

> **Buen sitio para parar.** Más caminos al centro que al jamón. La media y la anchura. Y un borracho al que cada paso le suma uno al cuadrado.
>
> Falta lo que más importa para la etapa 3: qué se hace cuando hay más mundo que datos.

---

## Parte 7 · Lo que ve la mano: miles de píxeles mediocres

Una cámara mala, de noche. Cada píxel baila:

![A la izquierda, la mano fotografiada con mucho grano. A la derecha, la yema roja del índice ampliada: cada cuadradito tiene un tono distinto](imagenes/C2.5_de_noche.png)

Se busca la yema en cuarenta fotos de la misma mano quieta. Un píxel suelto baila casi **11** puntos, de 255. ¿Y el sitio donde el ojo dice que está la yema? Baila **0,020 píxeles**. Dos centésimas.

¿Cómo sale algo tan fino de algo tan basto? La mancha roja tiene 1378 píxeles. Y para decir dónde está, la mano hace la **media** de todos. Sus errores se tapan. Es la fórmula que acabas de aprender, trabajando en silencio en cada foto desde el 0.1.

Por eso un ojo con un millón de sensores mediocres gana a un solo sensor excelente. El tuyo tiene más de cien millones.

---

## Parte 8 · Dos mil gotas en el mar

### 8.1 · Los cajones de verdad

En P2.5 llenaste diez cajones por motor. Ciento sesenta, y ninguno vacío. Parecía un álbum completo.

Piénsalo mejor. ¿Has visto el índice cerrado **y** el pulgar abierto **y** el anular a medias? Los cajones de verdad son **todas las combinaciones**. Un candado de una rueda tiene 10. Uno de dos, 100. El de la mano tiene dieciséis ruedas.

*(El «Tu turno 5»: los cajones, multiplicados por sí mismos tantas veces como motores.)*

| Ruedas | Combinaciones | A 40 por segundo, verlas todas |
|---|---|---|
| 1 | 10 | un cuarto de segundo |
| 2 | 100 | 2 segundos y medio |
| 4, un dedo | 10 000 | 4 minutos |
| **16, la mano** | un 1 con dieciséis ceros | **ocho millones de años** |

Y eso con solo diez cajones por motor. En el oficio lo llaman la **maldición de la dimensión**. Cada motor nuevo no *suma* trabajo: lo multiplica por diez. Tus dos mil recuerdos no son poco. Son **nada**.

### 8.2 · ¿Y entonces cómo acertó?

Porque acertó. Con menos de un píxel. Hay dos motivos, y son la llave de todo lo que viene.

**Partió el problema.** Cada dedo va por su cuenta. No hacen falta las combinaciones de dieciséis ruedas: basta con cuatro candados de cuatro. De ocho millones de años a cuatro minutos. Encontrar **qué no depende de qué** ahorra un mundo.

**El mundo es suave.** Pero ni así salen las cuentas. De los 10 000 cajones de un dedo, con dos mil recuerdos solo has visto el **18 %**. ¿Y el otro ochenta y dos? Si doblas el dedo un poquito más, la yema se mueve un poquito más. No da saltos. Así que no hace falta haber visto *ese* cajón. Vale **el de al lado**.

He ido a contarlo a tu álbum. ¿Cuántos de los 10 000 cajones tienen un recuerdo dentro *o en un cajón vecino*?

```text
   vistos exactamente            18 %
   vistos, o con un vecino visto     99 %
```

El noventa y nueve. Ahí está el milagro. El mar es inmenso, pero cada gota moja a su alrededor.

Una red neuronal es una máquina de aprovechar eso. No guarda las posturas. Aprende **la curva que pasa entre ellas**, y rellena los cajones que nadie ha visto. Se llama **generalizar**, y es la palabra más importante de la etapa 3.

> **Nunca habrá datos de todo. Aprender es acertar donde no hay datos.**

---

## Parte 9 · Los aviones que no volvieron

Pásale el examen a tu álbum, que son cinco preguntas:

| Pregunta | Nuestro álbum |
|---|---|
| ¿Es **variado**? ¿Hay cajones vacíos? | Bien: ninguno por debajo del 4 % |
| ¿Está lo que **pasó**, y no lo que debería haber pasado? | Bien: guardamos la orden y los sensores |
| ¿Van **juntas** las cosas que ocurrieron a la vez? | Bien: esperamos a estar quietos |
| ¿Se puede **repetir**? | Bien: con la semilla 0 sale idéntico |
| ¿Se parece a lo que se encontrará **después**? | Aquí hay trampa |

En la Segunda Guerra Mundial quisieron ponerles más blindaje a los bombarderos. No se podía blindar todo, que no despegaban. Así que miraron dónde traían los agujeros los que volvían. Muchos en las alas. Muchos en la cola. En los motores, casi ninguno. Conclusión: a reforzar las alas.

Un matemático, Abraham Wald, dijo que no. Que reforzasen **los motores**.

Piénsalo. ¿Por qué los aviones que volvían no traían agujeros en el motor? No porque a los motores no les dieran. Porque a los que les daban en el motor **no volvían**. No estaban en la lista. Lo más importante de aquellos datos era lo que faltaba.

Y ahora mira tu álbum. ¿Te acuerdas de lo que hicimos con las posturas en las que los dedos se tocaban? **Las tiramos.** En dos mil experiencias no hay ni un solo roce. La mano que aprenda de ahí creerá, con total convicción, que **los dedos no se chocan nunca**.

No es un error. Lo hicimos a propósito, para ir paso a paso. Pero hay que saberlo, y dejarlo escrito. Los fallos más caros de la inteligencia artificial no vienen de datos malos. Vienen de datos que faltaban y que nadie echó de menos.

> **Pregúntate siempre qué es lo que no está en tus datos.**

---

## Parte 10 · Los tropiezos de siempre

| El tropiezo | Qué pasa | Cómo es |
|---|---|---|
| «Han salido cinco caras; ahora toca cruz» | Se pierde la paga | La moneda no tiene memoria. Cada tirada es nueva |
| Multiplicar cosas que se influyen | Sale demasiado pequeño | Solo si son independientes |
| Un porcentaje sin decir de cuántos | Engaña, a veces sin querer | «19 de 20» |
| La media sola | La sopa templada | Media **y** desviación |
| «Con más datos se arregla» | Con 300 recuerdos cada una, la tímida fallaba ocho veces más | Primero, variados. Después, muchos |

---

## Parte 11 · Lo que está simplificado

- **El azar del ordenador** no es azar. Es una cuenta muy enrevesada que lo parece. Por eso existe la semilla.
- **El 68 y el 95** valen para campanas. El ladrillo y el tejado tienen otras cifras.
- **El ruido de los sensores de verdad** no siempre es una campana limpia. A veces da saltos, o se va torciendo con el calor. Es del 4.2.
- **La raíz de n** pide que cada error vaya por su cuenta. Es la Parte 5.3.

---

## Parte 12 · Por dentro: el código

De consulta. Los bloques anteriores son los de P2.5.

| Orden | Qué hace |
|---|---|
| `tablero_de_clavos(bolas, filas, azar)` | Un 0 o un 1 por clavo, y la suma dice el hueco |
| `leer_un_sensor(cuantas, azar)` | 45 más un número de `azar.normal(0, 1)` |
| `foto_con_mucho_ruido(azar)` | La foto más un número al azar en cada casilla, recortada entre 0 y 255 |
| `en_palabras(segundos)` | Elige la unidad de tiempo que mejor se entiende |

| En las celdas | Qué es |
|---|---|
| `.all(axis=1)` | Verdadero si **todos** los de la fila lo son |
| `azar.choice([-1, 1], (3000, 100))` | Una tabla de 3000 por 100, eligiendo entre esos dos: tres mil borrachos, cien pasos cada uno |
| `.std()` | La desviación, ya hecha |

Fíjate en la primera. El tablero de la feria entero cabe en una línea: ceros y unos al azar, y sumarlos. El hueco **es** la suma. Por eso sale una campana.

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Probabilidad | La parte de las veces que algo ocurre, repitiendo muchísimo |
| Independientes | Que una cosa no influye en la otra |
| Desviación, o desviación típica | Cuánto se suelen apartar los valores de su media |
| Distribución | Cómo se reparten: por igual, en campana… |
| Normal | La que tiene forma de campana |
| Generalizar | Acertar en casos que no se han visto |
| Sesgo | Que en los datos falte algo siempre del mismo lado |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y tablero de clavos | Recuadro y Partes 1 y 2 |
| 3. Probabilidad es contar | Parte 3 |
| 4. Dos números para resumir mil | Parte 4 |
| 5. De dónde sale la raíz | Partes 5 y 6 |
| 6. Una media de miles de píxeles | Parte 7 |
| 7. Dos mil gotas en el mar | Parte 8 |
| 8. Cómo es un buen conjunto de datos | Parte 9 |
| 9 y 10. Errores típicos y simplificado | Partes 10 y 11 |
| 11 y 12. Por dentro y palabras | Partes 12 y 13 |

Una hora y tres cuartos. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: un niño en una feria, con los bolsillos llenos de caramelos, mirando un jamón colgado en una esquina. Todavía no sabe contar caminos. Pero ya ha empezado a sospechar.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Has terminado la etapa 2. Mira lo que tienes encima de la mesa: una mano que se mueve sin temblar, que conoce los defectos de sus motores, que lleva un ojo suyo y que guarda dos mil recuerdos propios. Lo que no tiene es **ni una sola idea**. Sabe repetir, y nada más. En la etapa 3 empieza a aprender de verdad. Y empieza por la pregunta más rara de todas. En la foto hay dos manos. **¿Cuál es la mía?**
