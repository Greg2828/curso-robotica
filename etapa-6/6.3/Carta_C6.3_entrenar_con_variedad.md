# Carta del cuaderno C6.3

## El paraguas

*Para leer antes de abrir `C6.3_entrenar_con_variedad.ipynb`. Va después de la carta de P6.3.*

---

Querido nieto:

En mi casa éramos tres maneras de salir a la calle.

Mi **padre** salía como el día anterior. Si ayer hizo sol, en mangas de camisa. Muchos días iba comodísimo. Y algunos volvía hecho una sopa.

Mi **madre** llevaba paraguas siempre. En agosto. En la feria. «Por si acaso». No se mojó en su vida. Y se pasó la vida cargando con un paraguas.

Y mi **abuela**, que no fue a la escuela, sacaba la mano por la ventana. La dejaba fuera un momento, la miraba, y decidía.

Ya está. Esa es la carta. Mi padre es un especialista, mi madre es una generalista, y mi abuela se **fija**. Lo de hoy es ponerle números a los tres, para ver cuánto gana y cuánto paga cada uno. Con un problema tan pequeño que cabe en una fórmula: con cuánta fuerza apretar una cosa para levantarla con dos dedos.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P3.9:** quien se aprende los ejemplos de memoria falla con los nuevos.
>
> **De P4.4:** cada dedo aguanta, de lado, el roce por lo que aprieta.
>
> **De P6.3:** la mano que practicó con cubos de todas clases sujeta cubos que no había visto.

---

## Parte 1 · El muro

En P6.3 la variedad ganó. Pero en un problema con dieciséis motores, y cubos, y empujones, no se ve **por qué**. Ni qué se ha pagado.

Porque algo se paga. Mi madre iba seca, y con el brazo cansado.

> **¿Cuánto cuesta el «por si acaso»?**

---

## Parte 2 · Mi padre, el especialista

### 2.1 · Lo justo

Dos dedos levantan un vaso. Cada uno aguanta `roce` por lo que aprieta. Entre los dos tienen que aguantar el peso:

$$2 \cdot \text{roce} \cdot \text{aprieta} = \text{peso}$$

Despeja. Pasa el `2 · roce` al otro lado, dividiendo:

$$\text{aprieta} = \frac{\text{peso}}{2 \cdot \text{roce}}$$

A mano, un vaso de 200 gramos con roce 0,5. Los gramos hay que hacerlos newtons: entre 1.000, y por 9,81.

```text
peso:       200 / 1000 · 9,81 = 1,962 newtons
2 · roce:   2 · 0,5           = 1
aprieta:    1,962 / 1         = 1,96 newtons
```

*(El «Tu turno 1» es esa cuenta en un renglón. Cuidado con los paréntesis de abajo: `/ (2 * roce)`. Sin ellos, Python divide entre 2 y luego **multiplica** por el roce.)*

### 2.2 · La nota

Si aprietas menos, se cae. Nota 0.

Si aprietas más, no se cae. Pero cansa, y a lo mejor lo rompes. Así que la nota es 1, menos un poco por cada newton. Con 20 newtons ya no queda nada.

Con 1,96 newtons: 1 − 1,96/20 = **0,90**.

### 2.3 · Mangas de camisa

El especialista solo ha cogido vasos de 200 gramos con roce 0,5. Aprieta **siempre** con 1,96. Mira qué día tiene:

| Qué coge | Le hacían falta | | Nota |
|---|---|---|---|
| Su vaso | 1,96 N | lo levanta | 0,90 |
| Un corcho de 30 g | 0,29 N | lo levanta | 0,90 |
| El vaso **lleno** | 3,92 N | **se le cae** | 0 |
| El vaso **mojado** | 3,27 N | **se le cae** | 0 |
| Una manzana | 1,23 N | la levanta | 0,90 |

Con su vaso es perfecto. Ni un newton de más. Y ese es el problema. Ni un newton **de reserva**.

> **Ser perfecto en un mundo es no tener margen para ningún otro.**

---

## Parte 3 · El sorteo

### 3.1 · La trampa

Para practicar con variedad hay que sortear mundos. Queremos cosas de 30 a 3.000 gramos. Lo natural: `uniform(30, 3000)`. Que salga cualquier número, todos con la misma suerte.

Míralo antes de fiarte. De cada 100:

![Barras de dos sorteos. Por igual, 2 de cada 100 cubos pesan entre 30 y 100 gramos y 67 pesan más de un kilo. Por multiplicaciones, unos 25 en cada tramo](imagenes/C6.3_dos_sorteos.png)

En rojo, el sorteo por igual. Dos de cada tres cosas pesan **más de un kilo**. Y de las ligeras, las de menos de 100 gramos, salen 2 de cada 100. La mano casi ni las conocería.

¿Y cuántas cosas de tu casa pesan menos de 100 gramos? Casi todas.

### 3.2 · Las monedas y los billetes

¿Qué ha pasado? Que hemos medido con la regla que no era.

De 30 a 60 gramos hay 30 gramos. De 2.030 a 2.060, también. Para la regla, lo mismo. Para la mano, no. De 30 a 60 es **el doble**. De 2.030 a 2.060 no es nada.

Si tu abuela te sube la paga de 30 a 60 euros, das un salto. Si a un notario le suben de 2.030 a 2.060, ni se entera. Para cosas que van de poco a mucho, lo que cuenta es **por cuánto se multiplica**.

Pues sorteemos eso. El truco es sortear el **exponente**. Con dieces se ve muy claro. Quiero números de 1 a 100:

```text
sorteo el exponente, de 0 a 2:     0        1        2
deshago con 10^exponente:          1       10      100
```

El del medio es el 1. Y 10¹ es 10. La mitad de las veces sale entre 1 y 10, y la otra mitad, entre 10 y 100. El mismo sitio para cada «multiplicado por diez».

El ordenador lo hace con otro número en vez de 10, y da igual: `np.log` saca el exponente, y `np.exp` lo deshace. Uno es la vuelta del otro.

*(El «Tu turno 2»: `np.exp(azar.uniform(np.log(menos), np.log(mas), cuantos))`. Léelo de dentro afuera: saca los exponentes de los extremos, sortea entre ellos, deshaz. El corrector sortea cien mil números entre 1 y 100, y mira que el del medio sea 10. Ya sabes por qué.)*

En verde, el resultado. Unas 25 en cada tramo. Todas las cosas tienen su sitio.

> **La variedad que no sale en el sorteo no existe para quien aprende.**

### 3.3 · Un respiro

> **Buen sitio para parar.** El especialista aprieta lo justo para su vaso, y no le queda margen. Para practicar con variedad hay que sortear, y los pesos, los tamaños y las fuerzas se sortean por multiplicaciones.

---

## Parte 4 · Mi madre, la generalista

### 4.1 · El mejor de media

Ahora practicamos con miles de cosas. Para cada fuerza posible, de 0,1 a 20 newtons, se mira qué nota saca con cada cosa. Sale una tabla. Una fila por fuerza, una columna por cosa.

¿Con cuál te quedas? Con la de mejor **media**:

```text
              cosa 1   cosa 2    media
fuerza A       1,0      0,0       0,5
fuerza B       0,7      0,7       0,7   ← esta
fuerza C       0,2      0,2       0,2
```

La A es perfecta en la primera cosa y un desastre en la segunda. Mi padre. La B no es perfecta en ninguna. Mi madre.

*(El «Tu turno 3»: `np.argmax(notas.mean(axis=1))`. `argmax` no te da la nota mayor. Te da **en qué puesto** está. En el ejemplo, 1, porque se cuenta desde cero.)*

### 4.2 · El examen

Cuatro manos, cada una con su escuela. El mismo examen para todas: cosas de 30 a 600 gramos.

| Ha practicado con… | Aprieta | Con **su vaso** | Se le caen, de 100 | Nota en el examen |
|---|---|---|---|---|
| Un solo vaso | 2,0 N | **0,90** | 29 | 0,64 |
| Cosas de 100 a 300 g | 3,4 N | 0,83 | 12 | 0,73 |
| Cosas de 30 a 600 g | 3,7 N | 0,81 | **10** | **0,73** |
| Solo cosas de 2 a 3 **kilos** | 14,9 N | 0,25 | 0 | 0,25 |

Aquí está todo.

La que ha practicado con variedad aprieta casi el doble. Se le caen tres veces menos cosas. Y saca mejor nota.

¿Qué ha pagado? Mira la columna de en medio. Con **el vaso de siempre** ya no es la mejor. 0,81 contra 0,90. El paraguas en agosto.

Y la última fila. No se le cae nada. ¡Nada! Y saca la peor nota de todas. Es el que solo ha visto sacos, y coge un huevo como un saco. La variedad **equivocada**.

> **El generalista no es mejor en nada. Es menos malo en todo.**

### 4.3 · Se le caen diez, y le parece bien

Hay un detalle que el cuaderno no comenta, y a mí me chocó. La generalista deja caer 10 de cada 100. ¿No podía apretar un poco más?

![La nota del examen según la fuerza. Sube deprisa hasta los 4 newtons y luego baja despacio. El especialista está a la izquierda de la cima, el generalista en la cima, y muy por encima de todos, una raya: el que se fija](imagenes/C6.3_cuanto_apretar.png)

Podía. Para que no se le cayera **ninguna** tendría que apretar 9,8 newtons. Y entonces la nota baja a 0,51. Peor que la de mi padre.

Es que cada newton de más se paga en **todas** las cosas, y solo sirve en las pocas que se caían. Llega un momento en que no compensa. Dejar caer diez no es un fallo suyo. Es lo que le hemos **pedido** con esa nota.

Si las cosas fueran bebés, habría que cambiar la nota.

### 4.4 · El mundo medio

Otra idea que parece buena: ¿por qué no practicar solo con la cosa **media**? El peso medio, el roce medio, y un solo mundo.

Lo probé. Se le caen **40** de cada 100. Más que al especialista. La cosa media no es ninguna cosa. Es la talla media de zapato de la familia.

### 4.5 · En la mano

En P6.3 también se pagó. La mano especialista aprieta, entre todos sus toques, unos 39 newtons. Las que han practicado con variedad, unos diez más. Todo el rato. Por si acaso.

---

## Parte 5 · Mi abuela, la que se fija

### 5.1 · Sacar la mano por la ventana

Hay una manera de no pagar.

Antes de levantar la cosa, tira de ella **un poquito**. ¿Resbala? Aprieta algo más y vuelve a tirar. Cuando deje de resbalar, para.

No sabes lo que pesa. No sabes de qué está hecha. Y tienes la fuerza justa. Para esa cosa, y para cualquiera.

A mano, con el vaso de 200 gramos. Empieza en 1 newton, y un 20 % más cada vez:

```text
1,00  resbala
1,20  resbala
1,44  resbala
1,73  resbala
2,07  no resbala. Quieto ahí
```

Hacían falta 1,96. Aprieta 2,07. Cuatro tirones, y nadie le ha dicho el peso.

*(El «Tu turno 4» es un paso de esos: `aprieta * 1.2 if resbala else aprieta`. Es un `if` en un renglón, y se lee como suena: «esto, si pasa aquello; si no, lo otro».)*

### 5.2 · Los tres, juntos

| | Se le caen, de 100 | Aprieta, de media | Nota |
|---|---|---|---|
| El especialista | 29 | 2,0 N | 0,64 |
| El generalista | 10 | 3,7 N | 0,73 |
| **El que se fija** | **0** | **1,8 N** | **0,91** |

No se le cae nada. Y es el que **menos** aprieta de los tres. La nota más alta que se puede sacar, sabiéndolo todo de cada cosa, es 0,92. Se ha quedado a un pelo.

No es más fuerte. No ha practicado más. Tiene algo que los otros no tienen: noticias de **esta** cosa.

### 5.3 · ¿Y qué paga la abuela?

Tirones. Unos diez por cosa. ¿Se puede con menos? Cambié el 20 %:

| Cada vez aprieta… | Tirones | Nota |
|---|---|---|
| un 5 % más | 35 | 0,917 |
| un 20 % más | 10 | 0,912 |
| la mitad más | 5 | 0,900 |
| el doble | 3 | 0,883 |
| el triple | 2 | 0,852 |

Mira la penúltima. Doblando cada vez, **tres** tirones, y todavía le saca mucho a la generalista. Los primeros tirones lo cuentan casi todo. Es lo que hace tu mano al levantar una caja, que tantea una vez, o dos, y arriba. No hace falta saberlo exacto. Hace falta saber **por dónde va**.

### 5.4 · Lo que casi no se ve

Para fijarse hace falta una cosa más. Tan evidente que cuesta verla.

**Acordarse.** Si en el segundo tirón se te ha olvidado el primero, vuelves a empezar. En el programa es una caja que se llama `aprieta`, y guarda lo último que probaste. Parece una tontería. Es una **memoria**. Y la mano de P6.3 no tiene ninguna.

> **La variedad enseña a no fiarse. La memoria enseña en qué mundo estás.**

---

## Parte 6 · Historias de verdad

**2017.** Un equipo de OpenAI y Berkeley, con Josh Tobin, enseña a una red a encontrar objetos con imágenes de simulador. Nada realistas. Al revés: colores y luces **absurdos**, sorteados. Mesas a cuadros moradas. Luego le ponen fotos de verdad. Y acierta. Para la red, la realidad es un sorteo más, y no el más raro.

**2018.** OpenAI enseña a una mano de cinco dedos a girar un cubo. Todo en simulador, sorteando pesos, roces, tamaños y retrasos. Y le ponen **memoria**. Sin ella, en la mano de verdad, funciona bastante peor. Mi abuela tenía razón.

**2019.** La misma mano, con un cubo de Rubik. No fijan cuánta variedad hay. La van **subiendo** según aprende. Lo harás tú en 6.6.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Entrenar en el mundo medio | Falla en casi la mitad de los de verdad | Sortea |
| Sortear los pesos «por igual» | Casi todos salen pesados | Por multiplicaciones |
| Variar por variar | Mediocre en todas partes | Varía lo que no sabes, y solo lo que haga falta |
| Mirar la nota del entrenamiento | La del generalista es **peor**, y él es mejor | Examina a los dos en los mismos mundos nuevos |

---

## Parte 8 · Lo que está simplificado

**Un solo número.** Aquí se elige una fuerza y se acabó. La mano elige 16, y muchas veces por segundo.

**Sorteamos lo que se nos ha ocurrido.** Si el mundo de verdad se diferencia en algo que no estaba en el bombo, no hay garantía ninguna. Mi madre llevaba paraguas, y un día le cayó una teja. En la etapa 13 lo probaremos a mala idea.

---

## Parte 9 · Por dentro, y si algo se atasca

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `FUERZAS[:, None]`, `pesos[None]` | Pone las fuerzas de pie y los pesos tumbados, y sale una tabla: cada fuerza con cada cosa |
| `np.log`, `np.exp` | El exponente, y deshacerlo |

| Qué ves | Qué pasa |
|---|---|
| En el «Tu turno 1» sale 0,49 | Faltan los paréntesis de `(2 * roce)` |
| En el «Tu turno 2» sale 50 y no 10 | Has sorteado por igual. Faltan los `np.log` |
| El que se fija no acaba nunca | El `if` está al revés: sube cuando **no** resbala |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Aleatorización de dominio | Sortear cómo es el mundo en cada intento de entrenamiento. *Domain randomization*. «Dominio» es una palabra pomposa para «mundo» |
| Especialista | Quien solo ha practicado en un mundo |
| Generalista | Quien hace lo que menos falla por término medio |

Sortear el mundo ya no se va: vuelve en todas las etapas que quedan. Y la memoria, mañana.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. El especialista | Parte 2 |
| 3. El sorteo | Parte 3 |
| 4. El precio de la variedad | Parte 4 |
| 5. Quien se fija | Parte 5 |
| 6. Historias de verdad | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 7 y 8 |
| 9 y 10. Por dentro y palabras | Partes 9 y 10 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: una mano de vieja, por la ventana, con la palma hacia arriba.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** En P6.4 la mano va a sacar la suya por la ventana. Una red pequeña, con memoria, que tantea el cubo y decide. Si hoy algo se te resiste, será el sorteo por multiplicaciones. Haz esto: escribe 1, 10, 100 y 1.000 en una regla, a la misma distancia unos de otros. Cierra los ojos y pon el dedo. Eso es.
