# Carta del cuaderno P6.1

## La vuelta de la tortilla

*Para leer antes de abrir `P6.1_boca_abajo.ipynb`. Va después de la carta de C5.11, y abre la etapa 6.*

---

Querido nieto:

Tu abuela le da la vuelta a la tortilla **hablando**. Pone el plato encima de la sartén, la mano encima del plato, y mientras te pregunta por los exámenes, zas. Boca abajo. Y sigue hablando.

Yo tardé media vida en atreverme. La primera vez puse el plato, puse la mano, y le di la vuelta con mucho cuidado y muy flojito. Media tortilla se quedó en la sartén. La otra media, en mi manga.

—Es que no has apretado —me dijo.

—¡Si pesa medio kilo!

—La tortilla sí. Pero el plato no lo aprietas para aguantar la tortilla. Lo aprietas para que **no se mueva nada**.

Guárdate esa frase. Hoy la mano va a darle la vuelta a un cubo. Va a descubrir ella sola lo de la tapa. Y cuando midas con cuánta fuerza aprieta, vas a pensar que exagera.

Porque se acabó la etapa 5, y con ella el imán. El cubo está **suelto**. Si la mano no lo sujeta, se cae.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P1.2:** si algo no acelera, las fuerzas que recibe suman cero.
>
> **De C2.3:** un motor de la mano da 0,93 N·m un momento. Si aprieta fuerte mucho rato, se quema.
>
> **De P4.4:** lo que aguanta una cosa entre dos dedos es el roce.
>
> **De P5.2:** al principio conviene probar cosas raras, y al final, afinar.

---

## Parte 1 · El muro

La mano tiene 16 motores. Cada uno puede ponerse en muchos ángulos. ¿Qué postura sujeta un cubo boca abajo?

No hay libro que lo diga. Probémoslas todas, entonces.

Seamos modestos. Solo cinco ángulos por motor. Cinco posibilidades el primero, cinco el segundo… y se multiplican, 16 veces:

$$5^{16} = 152.587.890.625$$

Ciento cincuenta mil millones. Probando una por segundo, sin dormir, unos **4.800 años**. Si hubiera empezado un faraón, aún le quedaba un rato.

> **¿Cómo se busca en un sitio donde no caben las pruebas?**

---

## Parte 2 · ¿Gira la mano, o gira el mundo?

### 2.1 · El truco

Para dar la vuelta a la mano haría falta un brazo. No lo tendremos hasta la etapa 8.

Pero hay un truco, y es de los buenos. Vas en un avión, de noche, con la persiana bajada. Notas que te caes hacia un lado del asiento. ¿Se ha inclinado el avión? ¿O alguien ha movido la gravedad, y ahora tira hacia un lado?

Desde dentro **no se puede saber**. No es que sea difícil. Es que es lo mismo.

Así que dejamos la mano quieta y giramos la gravedad. El cubo no nota la diferencia. Ni los dedos. Ni los motores. Y el ojo, casi tampoco: va atornillado a la palma, y ve siempre la palma.

### 2.2 · A mano

La gravedad es una flecha de tres números. El primero, hacia delante, siempre es 0. Nos quedan dos: el de **lado** y el de **hacia fuera** de la palma.

$$\text{de lado} = 9{,}81 \cdot \sin(\text{giro}) \qquad \text{hacia fuera} = -9{,}81 \cdot \cos(\text{giro})$$

El seno empieza en 0 y sube. El coseno empieza en 1 y baja. Sustituye:

| La mano, girada | De lado | Hacia fuera | Qué quiere decir |
|---|---|---|---|
| 0° | 0 | −9,81 | Aprieta el cubo contra la palma |
| 30° | 4,9 | −8,5 | Empieza a resbalar |
| 90° | 9,81 | 0 | Todo de lado |
| 180° | 0 | 9,81 | Lo arranca de la palma |

*(El «Tu turno 1» son esas dos líneas. `giro` ya viene en radianes. El corrector prueba 0, 90 y 180.)*

![La mano dando la vuelta de 0 a 180 grados. Arriba, abierta: a los 90 grados el cubo ya no está. En medio, cerrada: el cubo sigue dentro. Abajo, lo que ve su ojo: la mano no se mueve, y el fondo tampoco](imagenes/P6.1_dar_la_vuelta.png)

Arriba, la mano abierta. A los 90 grados ya no hay cubo. En medio, cerrada. Y mira la fila de abajo, la de su ojo. De los 45 a los 180 grados, la foto **no cambia**. La mano está del revés, y para ella todo sigue igual. Como tú en el avión.

---

## Parte 3 · La nota

### 3.1 · Cuánto aguanta

`intentar` hace la prueba entera, con muchas manos a la vez. Se cierran. Se dan la vuelta en un segundo. Esperan dos más, boca abajo. Y en cada momento se apunta si el cubo **seguía ahí**.

Sale una tabla de síes y noes. Una fila por momento, una columna por mano. ¿Cómo se hace de eso una nota?

Lo fácil sería un 1 para la que llega al final y un 0 para las demás. Pero la que lo suelta en el último suspiro no es tan mala como la que lo suelta nada más girar. Mejor, **qué parte del tiempo aguanta**:

```text
              mano A   mano B
momento 1      sí       sí
momento 2      sí       no
momento 3      sí       no
momento 4      sí       no
nota           4/4=1    1/4=0,25
```

*(El «Tu turno 2» es la media de cada columna. Un sí cuenta como 1 y un no, como 0. Es lo de C0.4 con `axis=0`: hacia abajo.)*

### 3.2 · Cerrar los ojos y probar

El cuaderno prueba 200 posturas **al azar**. Ni una idea detrás. ¿Cuántas llegan al final con el cubo?

Unas 30. A mí, 34.

Me sorprendió. Una mano con cuatro dedos y palma es un invento tan bueno que hasta cerrándose sin ton ni son atrapa cosas.

Pero no te fíes todavía. Cogí esas 34 y les di **cien cubos** a cada una, cada cubo caído un poco más acá o más allá:

| De 100 cubos, sujeta… | Cuántas de las 34 |
|---|---|
| menos de 50 | 9 |
| de 50 a 89 | 13 |
| de 90 a 99 | 10 |
| los 100 | **2** |

Acertar una vez no es saber. Yo también le di la vuelta a la tortilla bien una vez, por casualidad, y la siguiente fue la de la manga.

---

## Parte 4 · La nube que se encoge

### 4.1 · Los níscalos

En octubre íbamos a por níscalos. Doce del pueblo, a un pinar enorme, sin saber dónde habían salido.

El primer domingo nos abríamos mucho. Cada uno por su lado, a cien metros del siguiente. Por la noche se vaciaban las cestas en la mesa del bar de Ramón y se miraba **quién traía**. El segundo domingo nadie volvía a donde no había. Nos juntábamos por donde los que mejor cesta habían traído. Y ya no tan abiertos: a veinte metros. El tercero, íbamos derechos.

Nadie sabía nada de setas. Ni falta que hacía.

La mano va a hacer eso. Con una **nube** de posturas. Una nube tiene dos cosas:

- un **centro**: la postura que ahora mismo parece mejor;
- un **ancho** para cada motor: cuánto se atreve a cambiarlo.

```text
1. Suelta 64 posturas alrededor del centro
2. Pruébalas todas y ponles nota
3. Quédate con las 12 mejores
4. Centro nuevo: la media de esas 12
   Ancho nuevo: lo que se desvían entre ellas
5. Vuelve al 1
```

### 4.2 · Lo bonito está en el paso 4

Hazlo a mano, con dos posturas buenas y dos motores:

```text
               motor 1    motor 2
una buena        10          5
otra buena       30          5
centro           20          5
ancho            10          0
```

En el motor 2 las dos buenas coinciden. Ancho **cero**: «este lo tengo claro». En el motor 1, cada una va por su lado. Ancho 10: «aquí sigo buscando».

Nadie le dice dónde insistir. **Explora donde duda, y donde no, se queda quieta.** Es el lío de explorar o aprovechar de P5.2, resuelto dieciséis veces a la vez, una para cada motor.

Aquí la tienes. Son dos motores del anular, en tres momentos:

![La nube de 64 posturas en la vuelta 1, en la 4 y en la 12. Al principio está muy abierta. Al final es una mancha estrecha de arriba abajo y todavía ancha de lado a lado](imagenes/P6.1_la_nube.png)

Al final la mancha está **aplastada**. De arriba abajo ha encogido mucho: el motor del medio lo tiene claro. De lado a lado sigue abierta: el del nudillo, menos. (Ojo con lo que quiere decir eso. En la Parte 7 nos vamos a llevar un chasco.)

*(El «Tu turno 3» elige a las 12: `np.argsort` ordena los **puestos** de menor a mayor, y el signo menos le da la vuelta. El «Tu turno 4» son las dos líneas del centro y el ancho.)*

Y un seguro. El ancho nunca baja de 3 grados. Si llegara a cero, la mano no volvería a probar nada nuevo en ese motor. Un pueblo entero buscando en la misma piedra.

### 4.3 · Lo que pasa

Doce vueltas de 64. Son 768 intentos.

![Cuántas posturas de cada cien no sueltan el cubo, vuelta a vuelta. Empieza en 20 y en la cuarta vuelta pasa de 80. Otras seis manos hacen lo mismo, algo más despacio, y acaban entre 67 y 94](imagenes/P6.1_aprende.png)

La verde es la del cuaderno. En la primera vuelta aguantan 20 de cada 100. En la cuarta, 83. Al final, 97. Las grises son otras seis que crié yo, con otra suerte. Más lentas, y alguna se queda en 67. Pero todas suben.

Mira el vídeo del cuaderno, porque es para verlo. Ha encontrado lo del plato. El **pulgar de tapa**. Aprieta el cubo contra la palma y contra otro dedo. Nadie le ha dicho lo que es un agarre.

### 4.4 · Lo que toqué yo

El cuaderno toma tres decisiones sin contar mucho por qué. Las quité una a una.

**El puño del principio.** La nube no empieza en cualquier parte. Empieza en un puño flojo, «para empezar por algún sitio». Parece un detalle. La hice empezar con la mano **abierta**, con el mismo ancho. Cuatro intentos, doce vueltas cada uno. Cubos sujetos al final: **ninguno**. Nunca.

Es que si ninguna de las 64 agarra nada, las 12 mejores no enseñan nada. Los del pueblo teníamos una ventaja que no te he contado: alguien dijo «al pinar». Si nos sueltan en la playa, no hay domingo que valga. (Con la mano abierta y el ancho **doble**, sí aprende. Desde la playa también se llega. Pero hay que abrirse mucho más.)

Así que la mano no lo aprendió *todo* sola. Le dimos un empujoncito: «cierra un poco».

**La nota por tiempo.** ¿De verdad hacía falta, o servía el 1 y el 0? Empezando en el puño, sirve igual: 20 de cada 100 aguantan ya en la primera vuelta, y con esas 12 basta. Pero la hice empezar con la mano casi abierta, a un cuarto del puño:

| Desde un cuarto de puño | Tres manos, de 100 cubos |
|---|---|
| La nota por tiempo | 94 · 98 · 99 |
| Todo o nada | **0** · 90 · **0** |

Ahí está. Cuando nadie acierta, el todo o nada pone **cero a todas**, y no hay por dónde tirar. La nota por tiempo ve que una aguantó un pelín más, y tira de ese hilo. El cuaderno tenía razón. Solo que en su ejemplo no se notaba.

**Quedarse con 12.** Con 3 también sale (97, 96 y 93). Con 32, mejor todavía (100, 100 y 100).

### 4.5 · Un respiro

> **Buen sitio para parar.** Girar la mano es lo mismo que girar la gravedad. La nota es cuánto rato aguanta. Y para buscar en dieciséis números a la vez: probar muchas, quedarse con unas pocas y volver a probar alrededor, cada vez más cerca.
>
> Sin red, sin cuestas y sin fórmulas. Para unas decenas de números es difícil de mejorar.

---

## Parte 5 · Lo que lo sostiene

### 5.1 · Una suma

La mano está boca abajo. El cubo no se cae y no se mueve. Newton dice entonces que las fuerzas suman **cero**. ¿Será verdad? En el simulador se puede mirar cada una.

Estas son las de mi mano, en newtons. Las de la tuya serán otras:

| Quién | Adelante | De lado | Hacia el suelo |
|---|---|---|---|
| La palma | 2,06 | 0,36 | 11,01 |
| El corazón | −6,16 | −2,70 | 1,54 |
| El pulgar | 4,10 | 2,34 | −13,14 |
| El peso | 0 | 0 | 0,59 |
| **En total** | **0,00** | **0,00** | **0,00** |

Súmalas tú, de arriba abajo. Cero, cero y cero. A la centésima.

*(El «Tu turno 5» es esa suma: la tabla por columnas, y al final el peso. Si se te olvida el peso, el total da −0,59 en la última. Es la señal.)*

### 5.2 · El plato

Ahora mira los tamaños.

El cubo pesa **0,59** newtons. El pulgar empuja con **13**. Veintidós veces más.

¿Contra quién? Contra la palma, que le devuelve 11. La mano está peleando **contra ella misma**, y el cubo está en medio. De los 13 newtons, solo medio sirve para que no se caiga.

¿Y para qué tanto? Es lo que me dijo tu abuela. Para que **no se mueva nada**. Sin apretar no hay roce. Y si mañana alguien le da un golpe, tiene de sobra.

---

## Parte 6 · Lo que ve la mano

Este agarre es **ciego**. Aprieta y espera. Pero la mano tiene un ojo y tiene piel. ¿Podrían avisar antes de que se caiga?

El cuaderno estropea la postura a propósito, para que unas manos lo suelten y otras no. Son 24. Doce veces por segundo apunta dos cosas: cuántos píxeles se mueve el azul en la foto, y cuántos newtons notan las cuatro yemas.

Se les cae a 8. ¿Quién avisó en el medio segundo de antes?

| | Avisa de las 8 caídas | Se asusta sin motivo, de las 16 que aguantan |
|---|---|---|
| El **ojo** (el cubo se mueve) | 8 | 6 |
| La **piel** (las yemas ya no aprietan) | 4 | |

Lo de la piel tiene gracia. En la gráfica del cuaderno, cuando el cubo se va, los newtons no bajan. **Suben**. Las yemas aprietan muy a gusto… contra la palma y contra los otros dedos. Notan que aprietan. No notan **qué**.

Es como cuando buscas las llaves en el bolsillo y das con ellas, y al sacarlas son monedas.

El ojo, en cambio, ve el azul irse. Pero también se asusta de más. Un cubo que se recoloca y uno que se marcha, al principio, se parecen mucho.

Hay aviso, entonces, y llega un cuarto de segundo antes. ¿Da tiempo a algo? Es la pregunta de 6.4.

---

## Parte 7 · La mente del robot

### 7.1 · ¿Qué te importa?

Aquí no hay red que abrir. Hay dieciséis números. Pero se le puede preguntar **qué le importa**, y de dos maneras.

Una, mirar el **ancho** con que ha acabado cada motor. Si es estrecho, será que importa. Suena bien.

La otra es más bruta. Tuércele un motor 25 grados y mira cuántas veces se le cae. Y luego otro. Y otro.

En el cuaderno le puedes torcer casi cualquiera, y ni se inmuta. Menos uno: la **punta del pulgar**. La tapa. Con ella torcida se le cae 4 de cada 10 veces.

¿Y qué decía el ancho de ese motor? Que era de los **anchos**. De los que dan igual. Si te hubieras fiado, habrías señalado al revés.

El ancho cuenta por dónde ha estado **probando**. No lo que importa. Es lo de C3.1: mirando no basta. Hay que **tocar** y ver qué pasa.

### 7.2 · ¿Siempre es el pulgar?

El cuaderno dice: «Ahí está el agarre». Quise saber si era ese agarre, o todos. Repetí la prueba con otras manos, cada una aprendida desde cero:

| Mano | Qué motores la tumban si se tuercen 25° (de cada 100, se caen) |
|---|---|
| La mía de antes | Casi nada: el primero del pulgar, 8 |
| Otra | Tercer motor del pulgar 100 · medio del corazón 91 · primero del pulgar 66 |
| Otra | Nudillo del corazón 100 · primero del pulgar 91 · punta del corazón 75 |
| Otra | Casi nada: nudillo del índice 16 · primero del pulgar 16 |
| Otra | Nudillo del anular 66 · punta del corazón 50 · lado del corazón 33 |

Cada mano se apoya en **un sitio distinto**. No hay «el» punto del agarre. Hay el de cada una. Y dos de las cinco no tienen ninguno: les tuerces lo que quieras y siguen.

El pulgar sale mucho, eso sí. En cuatro de cinco.

Y otra cosa. La mía usó la misma semilla que la del cuaderno, las mismas órdenes, y salió otro agarre. ¿Cómo puede ser? Lo más probable: dos ordenadores redondean distinto el último decimal, y aquí hay un cubo que rebota. Son dos lápices de punta que caen hacia lados distintos. Así que en tu pantalla puede salir otro motor, o ninguno. No habrás hecho nada mal.

¿Y el ancho? En mis cinco manos, la correlación entre lo estrecho y lo importante baila alrededor de cero. En eso el cuaderno tiene toda la razón: **no sirve para saberlo**.

### 7.3 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Dieciséis ángulos que atrapan un cubo de 5 centímetros |
| ¿Qué cree que pasará? | Nada. No imagina |
| ¿De qué duda? | El ancho lo parece, pero solo cuenta por dónde ha buscado |
| ¿Qué mira? | Nada. Es un gesto a ciegas |
| ¿Dónde lo tiene guardado? | En el centro de la nube |

---

## Parte 8 · Dónde está hoy el aprendizaje

En **dieciséis números**. El centro de la nube. Nada más. No mira, no nota el cubo, y no se entera si se le está cayendo. Es un gesto aprendido, siempre el mismo.

**¿Y un bebé?** Ponle un dedo en la palma a uno de tres meses. Cierra la mano **entera**, siempre igual. Se llama prensión palmar. No ajusta los dedos a la forma. Eso llega después, cuando la mano y los ojos empiezan a hablarse. Tu madre me agarró así el índice y no me lo devolvió en toda la tarde.

**Dónde falla la comparación.** El bebé no hizo 768 pruebas boca abajo. Nace con el gesto puesto. Lo afinaron millones de años de antepasados que, si se soltaban del pelo de su madre, se caían del árbol. Nuestra mano empieza de cero. Y en un rato lo tiene.

---

## Parte 9 · El hito

**Lo sujeta 9 de cada 10 veces, boca abajo.** Cien cubos en sitios que no ha probado. Y con dos manos: la que acabas de entrenar y otra que aprende delante de ti, desde cero. Las dos tienen que pasar de 90. Además, la nube tiene que haberse encogido a la mitad por lo menos.

Al cuaderno le salieron **100 y 100**. La nube pasó de 23 grados a 6.

Quise saber si eso le sale a cualquiera. Crié seis más, cada una con su suerte. De 100 cubos: 100 · 100 · 100 · 93 · 91 y… **52**.

¿Cincuenta y dos? En su última vuelta, 92 de cada 100 posturas de esa nube sujetaban el cubo. ¿Cómo puede fallar justo el **centro**?

Probé una a una las 12 mejores de esa vuelta. Diez pasaban de 95. Y su **media**, 52.

Piénsalo. Unos dan la vuelta a la tortilla con la muñeca y otros con el codo. Los dos lo hacen bien. Prueba a hacerlo medio con la muñeca y medio con el codo. La media de doce maneras buenas **no tiene por qué ser buena**. (El centro de la vuelta anterior sacaba 100. El de la anterior a esa, 95. Va dando saltos.)

Así que, si a tu mano nueva el hito le da 80, no has escrito nada mal. Te ha tocado una media tonta. Vuelve a entrenar, o quédate con la mejor de las 12 en vez de con el centro.

| Línea | Cómo leerla |
|---|---|
| `np.clip(posturas, *LIMITES.T)` | Que ningún motor pase de sus topes |
| `np.tile(postura, (100, 1))` | La misma postura, copiada en cien filas |
| `posturas[las_mejores(notas)]` | De la tabla de posturas, solo las filas de las mejores |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `montar_palma()` | La mano con ojo y tacto, un cubo de 5 cm y 60 gramos suelto en la palma, y los motores con un tope de 0,5 N·m: lo que aguantan un buen rato sin quemarse |
| `Palmas(cuantas, semilla)` | Tantas manos como pidas, cada una con su cubo un poco movido y girado |
| `.mover(ordenes, segundos, grados)` | Lleva los motores ahí, con la mano girada esos grados |
| `.mirar(cual, desde, grados)` | Una foto, desde el ojo o desde fuera |
| `quien_aprieta(manos)` | Todas las fuerzas que recibe el cubo |

| Qué ves | Qué pasa |
|---|---|
| No mejora de una vuelta a otra | Te quedas con las **peores**. Falta el signo menos en `las_mejores` |
| Mejora y se estanca abajo | La nube se ha encogido demasiado pronto. Prueba con más manos por vuelta |
| El total no da cero | Falta el peso, o has sumado por filas |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Agarre | Una postura de la mano que sujeta algo |
| La nube que se encoge | Probar muchas, quedarse con unas pocas, repetir alrededor. En los libros, *método de la entropía cruzada*, o CEM |
| Equilibrio | Cuando todas las fuerzas suman cero |

La nube vuelve en 6.2 y en la etapa 7, para buscar agarres. El gesto ciego de hoy será el listón de 6.3: ¿cuánto aguanta si cambian el peso y el roce? Y a la suma que da cero le falta una mitad. Es lo de mañana.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. ¿Gira la mano, o gira el mundo? | Partes 1 y 2 |
| 3. La nota | Parte 3 |
| 4. La nube que se encoge | Parte 4 |
| 5. Lo que lo sostiene | Parte 5 |
| 6. Lo que ve la mano | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 6.1 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una mano encima de un plato, apretando mucho más de lo que pesa la tortilla.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Las fuerzas suman cero, sí. Pero coge un lápiz, empújalo con dos dedos por los extremos, uno hacia cada lado, y verás que también suman cero… y gira. En la carta de C6.1 te lo cuenta Ana, la de la tienda, con un jamón. Si hoy algo se te resiste, será el ancho de la nube. Piensa en las cestas de níscalos: si todos los que traen han ido al mismo sitio, ¿para qué abrirse?
