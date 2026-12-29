# Carta del cuaderno P6.4

## La bombona de butano

*Para leer antes de abrir `P6.4_sopesar.ipynb`. Va después de la carta de C6.3.*

---

Querido nieto:

En casa había dos bombonas de butano, y una estaba siempre en la terraza, de reserva. Naranjas las dos. Iguales las dos.

¿Le queda gas a esta? Mirarla no sirve de nada. Es hierro, no se transparenta. Tu abuela se acercaba, la cogía del asa y le daba **un meneo**. Pequeño. A un lado y al otro. Se quedaba un segundo escuchando con la muñeca. Y decía: «Aguanta hasta el jueves».

Y aguantaba hasta el jueves.

¿Qué hacía cuando dudaba? La cambiaba. Aunque a lo mejor le quedara un culito. Porque una vez no la cambió, y se acabó el gas un domingo, con doce en casa y la paella a medio hacer. Un culito de gas son unas pesetas. Lo de la paella todavía se cuenta.

Todo lo de hoy está en esa terraza. Mirar no basta. Hay que menear. Hay que **acordarse** de lo que se ha notado en el meneo. Y luego hay que decidir, sabiendo que un error es barato y el otro es la paella.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P6.3:** con la mano bien cerrada, ni el ojo ni la piel saben si el cubo pesa 30 gramos o 400.
>
> **De C6.3:** el que se fija gana a todos, pero tiene que acordarse del tirón anterior.
>
> **De C4.6:** para decidir se multiplica lo que ganas o pierdes por lo probable que es.

---

## Parte 1 · El muro

Por una cinta vienen cajas. Iguales, cerradas. Una de cada diez va **vacía**. Si le llega a un cliente, protesta, y con razón.

La cámara no puede ayudar. Por fuera son la misma caja.

> **¿Cuál va vacía, y sin abrirlas todas?**

---

## Parte 2 · Un segundo de meneo

### 2.1 · Lo que siente

`sopesar` hace lo de tu abuela. Cierra la mano **floja**, con el cubo dentro. La inclina 35 grados a un lado y 35 al otro. Y al final **abre**, y el cubo se queda en la palma, como al principio.

Mientras tanto, 14 veces, apunta lo que siente:

| Sentido | Cuántos números | Qué dicen |
|---|---|---|
| El ojo | 2 | En qué píxel está el cubo |
| Los motores | 16 | En qué ángulo está cada uno **de verdad**, que no es donde se le ha mandado |
| La piel | 4 | Cuántos newtons nota cada yema |

Y otros dos que ya sabe: cuánto se ha inclinado, y qué mirada es. Veinticuatro.

Párate en los motores. Le mandas a uno que se ponga a 40 grados. Si no pasa nada, llega. Si algo empuja, se queda en 37. Esos **3 grados que no llega** son noticias. Nadie ha puesto un sensor de peso. Es la muñeca de tu abuela.

### 2.2 · Cinco cubos

Cinco cubos, iguales por fuera:

![Tres gráficas del meneo con cinco cubos. El ojo ve pasearse mucho al pesado y resbaladizo. Los motores ceden entre 1 y 6 grados. La piel casi no nota nada. En la primera mirada y en la última todos dicen casi lo mismo](imagenes/P6.4_el_meneo.png)

Mira primero los **extremos**. En la mirada 1, casi todas las rayas salen del mismo sitio. En la 14, con la mano otra vez abierta, tampoco hay nada que ver en los dedos. Lo interesante está en medio.

**Los motores.** El de 380 gramos que resbala y el de 150 apartan los dedos unos cuantos grados. Los de 40, casi nada.

**El ojo.** El pesado que resbala se pasea de un lado a otro.

**La piel.** Apenas se entera. Con la mano floja, las yemas casi no tocan.

Y hay un tramposo. El azul **claro** pesa 380 gramos, como el otro, y mueve los dedos como si pesara 40. ¿Por qué? Es de goma. Se queda agarrado a la palma, y los dedos no tienen que sujetarlo. El peso solo se nota **si el cubo se mueve**.

No va a ser un examen fácil.

---

## Parte 3 · Una red que se acuerda

### 3.1 · Dos cosas en vez de una

Hasta hoy, tus redes recibían unos números y contestaban. Esta recibe **dos cosas** en cada mirada: lo que ve ahora, y **lo que ella misma escribió** en la mirada anterior.

```text
   mirada 1            mirada 2            mirada 3
      │                   │                   │
      ▼                   ▼                   ▼
   ┌─────┐   memoria   ┌─────┐   memoria   ┌─────┐
   │ red │ ──────────► │ red │ ──────────► │ red │ ────► …
   └─────┘             └─────┘             └─────┘
      │                   │                   │
      ▼                   ▼                   ▼
  «pesa 200»          «pesa 120»          «pesa 95»
```

¿Qué escribe? Treinta y dos números. Nadie le dice cuáles, ni qué quieren decir. Es la libreta de alguien que apunta con sus propias abreviaturas.

Y ojo a esto, que se entiende mal casi siempre. En el dibujo hay tres redes. **Hay una sola.** Es la misma las catorce veces, con los mismos pesos. Es un señor sentado a una mesa, por la que pasan catorce papeles. Lo único que cambia es lo que lleva apuntado. Se llama **red recurrente**: que recurre, que vuelve sobre sí misma.

### 3.2 · La línea

Todo el invento es una suma:

$$\text{memoria nueva} = \tanh(\text{lo que ve} + \text{lo que recuerda})$$

La tangente la conoces de C3.4. Dobla: por grande que sea lo que entra, sale entre −1 y 1. Así la libreta no se desborda.

```text
ve  0,5  y recuerda  0,5:    tanh(1)  =  0,76
ve −2    y recuerda −3:      tanh(−5) = −1,00    (casi)
```

*(El «Tu turno 1» es esa línea, y esos son los dos números del corrector.)*

### 3.3 · La escuela

Hacen falta ejemplos. 1.200 cubos sorteados, de 30 a 400 gramos y de jabón a goma. La mano los menea todos. Y como es un simulador, sabemos lo que pesaba cada uno. Sale una tabla de 1200 × 14 × 24: cubos, miradas y números.

---

## Parte 4 · ¿Cuánto pesa?

### 4.1 · Equivocarse en veces

¿Cómo se mide si adivina bien? No vale restar. Equivocarse de 30 a 60 gramos es grave. De 330 a 360, no es nada. Es lo de ayer: lo que cuenta es **por cuánto**.

Si dice 60 y eran 30, se ha equivocado **2 veces**. Si dice 100 y eran 200, también 2. Un 1 sería perfecto.

*(El «Tu turno 2»: `np.exp(np.abs(np.log(dice) - np.log(verdad)).mean())`. Con logaritmos, dividir se convierte en restar. El `abs` hace que pasarse y quedarse corto cuenten igual. Y el `exp` deshace el logaritmo.)*

### 4.2 · Con ayer y sin ayer

Se entrenan dos redes con los mismos 1.200 cubos. Son **la misma red**. La única diferencia: a una le borramos los 32 números antes de cada mirada. Le arrancamos la hoja de la libreta.

Se las examina con 200 cubos nuevos, después de cada mirada:

![Cuántas veces se equivoca cada red, mirada a mirada. La que no tiene memoria baja un poco durante el meneo, vuelve a subir y en la última mirada se pone en la raya de no saber nada. La que tiene memoria baja en las cuatro o cinco primeras miradas y ahí se queda](imagenes/P6.4_con_ayer_y_sin_ayer.png)

| Al acabar el meneo se equivoca… | En el peso | En el roce |
|---|---|---|
| Sin memoria | 1,87 veces | 1,61 |
| **Con memoria** | **1,39** | **1,22** |
| *Diciendo siempre lo de en medio* | *1,85* | *1,80* |

Mira la roja. Durante el meneo, algo pilla. Si el cubo se ha escurrido, se ve dónde está. Pero en la mirada 14 la mano **abre**, el cubo vuelve a la palma, y se queda en blanco. Se equivoca lo mismo que si dijera siempre un peso de en medio, sin mirar.

A la verde le da igual. Lo que hacía falta lo apuntó en las primeras miradas, y ahí sigue.

> **El peso no está en ninguna mirada. Está entre las miradas.**

### 4.3 · Lo que probé yo

Dos cosas.

**¿Y si se olvida de borrar?** Con cada cubo nuevo, la libreta empieza en blanco. Le quité esa línea, y que siguiera escribiendo debajo de lo del cubo anterior. De 1,39 pasa a **1,73**. Casi como no tener memoria. Es el camarero que te cobra los cafés del que se sentó antes.

**¿Y si le doy las 14 miradas de golpe?** Aquí me llevé la sorpresa. Cogí una red **corriente**, sin memoria ninguna, y le puse delante las catorce miradas a la vez, una al lado de otra:

| | En el peso | En el roce |
|---|---|---|
| Con memoria (la del cuaderno) | 1,39 | 1,22 |
| Corriente, con las **3 últimas** miradas | 1,55 | 1,25 |
| Corriente, con 3 bien repartidas | 1,40 | 1,16 |
| Corriente, con las **14** | **1,28** | **1,11** |

Le gana. No es que se acuerde mejor. Es que no le hace falta: lo tiene todo escrito en la mesa.

Entonces, ¿para qué la memoria? Porque eso solo se puede hacer cuando sabes **cuándo acaba**. Aquí el meneo son siempre catorce miradas, y la red contesta una vez, al final. Tu abuela no meneaba la bombona catorce décimas. La meneaba **hasta que lo sabía**. Una mano que trabaja todo el día no puede guardar todas las miradas de su vida en la mesa. Tiene que quedarse con lo que importa y soltar lo demás.

El cuaderno de C6.4 lo dice en una línea: «pruébalo primero, es la tontería con la que hay que comparar». Pues eso. Probado. Y aquí gana la tontería.

### 4.4 · Un respiro

> **Buen sitio para parar.** Para saber lo que pesa una caja cerrada hay que menearla, y acordarse de lo que se ha notado. Una red recurrente mezcla lo que ve con lo que ella misma apuntó. Sin esa libreta, al abrir la mano no sabe nada.

---

## Parte 5 · ¿Va vacía?

### 5.1 · Preguntar a ayer

La mano dice: «80 gramos». ¿Está vacía la caja?

No lo sabes seguro, porque a veces se equivoca. Lo que quieres es una **probabilidad**. Y hay una manera muy honrada de sacarla: mirar qué pasó **ayer**.

Ayer pasaron 400 cajas, y al final del día se abrieron todas. Se sabe la verdad de cada una. Pues busca las **25** que a la mano le parecieron más iguales a esta. ¿Cuántas iban vacías? ¿Veinte? Veinte de 25: **0,8**.

*(El «Tu turno 3» es la media: `vacias_ayer[parecidas].mean()`. Un verdadero vale 1 y un falso, 0. La media de unos y ceros es una proporción.)*

Se lo pregunté a las dos manos. Ayer pasaron 400 cajas, y 38 iban vacías:

| Si la mano dice… | Con memoria, va vacía | Sin memoria |
|---|---|---|
| 60 gramos | **0,80** | 0,04 |
| 100 gramos | 0,08 | 0,04 |
| 200 gramos | 0,00 | 0,12 |

Cuando la que se acuerda dice «60», acierta 8 de cada 10 veces. Es una pista buenísima. Cuando dice «200», ni una vacía. La que no se acuerda dice lo que sea, y la probabilidad casi ni se mueve. Su palabra no vale nada.

Fíjate en lo que no hemos hecho. No nos hemos creído lo que dice la red. Hemos ido a **comprobar** qué pasa cuando dice eso. Si la red fuera una mentirosa, ayer la delataría.

Tu abuela tampoco sabía cuántos kilos quedaban. Sabía que las que se meneaban así duraban hasta el jueves.

### 5.2 · El culito y la paella

Queda decidir.

Abrir una caja para mirar cuesta **1 euro**. Mandar una vacía a un cliente cuesta **10**. ¿Cuándo sale a cuenta abrirla?

Lo que esperas perder si **no** la abres es la probabilidad por lo que cuesta. Con una probabilidad de 0,3:

```text
no abrirla:  0,3 · 10 = 3 euros
abrirla:                1 euro      → ábrela
```

Con 0,05: 0,05 · 10 = 0,5. Medio euro es menos que uno. Déjala pasar.

La raya está en **0,1**. Basta una sospecha de 1 entre 10. No hay que estar seguro de que va vacía. Ni parecido.

*(El «Tu turno 4»: `probabilidad * 10 > 1`.)*

### 5.3 · La jornada

Cuatrocientas cajas nuevas. Cinco maneras de trabajar:

| | Abre | Se le escapan | Se pierden |
|---|---|---|---|
| Mandarlas todas sin mirar | 0 | 37 | 370 € |
| Abrirlas todas | 400 | 0 | 400 € |
| La mano **sin** memoria | 146 | 17 | 316 € |
| La mano **con** memoria | 56 | 5 | **106 €** |
| Quien lo supiera todo | 37 | 0 | 37 € |

La que no se acuerda abre más de la tercera parte de las cajas, y aun así se le escapan 17. Es casi como no mirar.

La otra no es perfecta. Había 37 vacías, y ha abierto 56. Abre **de más**, a propósito. Cambia la bombona aunque quede un culito.

¿Y si fuera más orgullosa, y solo abriera cuando está más segura de que sí que de que no? Lo probé, poniendo la raya en 0,5 en vez de en 0,1. Abre 33. Se le escapan **13**. Y pierde **163** euros. Acierta más veces cuando abre, y sale más caro. Tener razón no es lo mismo que perder menos.

---

## Parte 6 · Lo que ve la mano

¿Con qué sentido adivina? El cuaderno entrena otras tres redes con memoria. Una, solo con el ojo. Otra, solo con los motores. Otra, solo con la piel. Cuántas veces se equivoca cada una, al acabar:

| | El peso | El roce |
|---|---|---|
| Solo el ojo | 1,74 | **1,25** |
| Solo los motores | **1,45** | 1,34 |
| Solo la piel | 1,85 | 1,76 |
| Con todo | 1,39 | 1,22 |
| Diciendo siempre lo de en medio | 1,85 | 1,80 |

Cada sentido sabe **una** cosa.

**El ojo sabe el roce.** Ve si el cubo se escurre, y eso es resbalar. Del peso, poquísimo.

**Los motores saben el peso.** No tienen piel. Notan que se les ha mandado un ángulo y no llegan. Tú tienes un sentido igual, en los músculos y los tendones. Se llama **propiocepción**, y es el que usas para tocarte la nariz con los ojos cerrados. Y el de la bombona.

**La piel no sabe casi nada.** Aquí. Con la mano floja, las yemas casi no tocan. En P4.4 era la que notaba el resbalón, así que no la despidas.

El ojo mira el cubo. La mano **se nota a sí misma**. Ninguno de los dos sabe lo que sabe el otro.

---

## Parte 7 · La mente del robot

### 7.1 · ¿Cuándo cae en la cuenta?

Se le pregunta después de **cada** mirada. ¿Cuánto pesa? ¿Y ahora? ¿Y ahora?

![Lo que cree que pesan cuatro cubos, mirada a mirada, y la verdad en una raya gris. Los cuatro empiezan en unos cien gramos, y en tres o cuatro miradas se separan](imagenes/P6.4_cambia_de_idea.png)

Al principio les dice a todos lo mismo, unos cien gramos. Es lo que se dice cuando no se sabe nada. En tres o cuatro miradas, los separa. Es la **primera** inclinación. Luego casi no se mueve: el resto del meneo solo confirma.

*(El «Tu turno 5» mide eso: cuánto cambia de idea de una mirada a la siguiente. `np.diff` resta cada columna de la siguiente, `np.abs` quita el signo, y `.mean(axis=0)` hace la media de todos los cubos.)*

Mira también cómo falla. Los errores no van a cualquier lado. **Tiran hacia el medio.** Cuando duda, no arriesga. Es que en la escuela le cobraban los errores grandes, y lo barato era no mojarse.

### 7.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Leer un meneo: el peso con los motores y el roce con el ojo |
| ¿Qué cree que pasará? | No dice lo que pasará. Dice lo que **hay** y no se ve |
| ¿De qué duda? | No lo dice ella. Se lo preguntamos a ayer |
| ¿Qué mira? | Casi todo lo saca de las primeras miradas |
| ¿Dónde lo tiene guardado? | Lo aprendido, en los pesos. Lo de **este** cubo, en los 32 números |

---

## Parte 8 · Dónde está hoy el aprendizaje

En dos sitios. Y conviene no confundirlos.

**El lento**, en los pesos de la red. Ha costado 1.200 cubos, y ya no cambia.

**El rápido**, en la memoria. Dura un segundo, y empieza de cero con cada cubo.

El lento ha aprendido **a aprender deprisa**. Así funcionan hoy muchas manos robóticas: miles de mundos en el simulador, y una red con memoria que averigua en marcha en cuál de ellos ha caído.

**¿Y una persona?** Antes de levantar algo, tus dedos ya han elegido la fuerza por el **aspecto**. En cuanto despega, corrigen, en una décima de segundo. Lo midieron Roland Johansson y Göran Westling en los años ochenta. Por eso una maleta vacía que creías llena sale volando, y tú detrás.

**¿Y para apretar lo justo?** Era la idea primera, ¿verdad? Si sabe lo que pesa, que apriete lo que hace falta. Los del cuaderno lo midieron, y con esta mano **no compensa**. Ni sabiendo el peso y el roce exactos mejora apenas. Con dedos que ceden y un cubo que se coloca a su manera, pesa más la suerte de cómo ha caído. Saber algo solo vale si cambia lo que te conviene hacer.

**Dónde falla la comparación.** Tu abuela se acordaba también de la bombona del mes pasado. Nuestra mano, no. Cada cubo es el primero de su vida.

---

## Parte 9 · El hito

**La memoria ahorra dinero.** Dos días nuevos, de 400 cajas cada uno. Se piden dos cosas:

- Que la mano con memoria pierda **menos de la mitad** de euros que la misma mano sin ella.
- Que se le escape, como mucho, **una de cada cinco** vacías.

Al cuaderno le sale así, sumando los dos días: con memoria, 175 euros. Sin ella, 594. Y se le escapan 7 vacías de 69.

| Línea | Cómo leerla |
|---|---|
| `np.argsort(np.abs(...))[:25]` | Los puestos de los 25 más parecidos |
| `vacias & ~abre` | Vacías **y** sin abrir: las que se escapan. `~` le da la vuelta a un sí y un no |
| `redes[red].decir(sentido_hoy)[:, -1, 0]` | De todas las cajas, lo que cree tras la **última** mirada (`-1`), y de eso, el peso (`0`) |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `sopesar(pesos, roces, semilla)` | Un segundo de meneo. Devuelve las manos y lo que han sentido |
| `cinta(semilla)` | 400 cajas. Una de cada diez vacía, de 40 a 70 gramos. Las demás, de 150 a 350 |
| `Red` | La recurrente. Usa **tu** `memoria_nueva` |
| `Adivina` | Entrena una `Red` para que diga el peso y el roce |

| Qué ves | Qué pasa |
|---|---|
| Las dos redes salen iguales | ¿Tu `memoria_nueva` suma las **dos** cosas? |
| La abre siempre, o nunca | Repasa `merece_abrirla`. Se compara con 1 euro, y no con 10 |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Red recurrente | La que recibe también lo que ella escribió en el instante anterior. *RNN* |
| Memoria, o estado oculto | Esos números que se pasa a sí misma |
| Adaptarse | Cambiar lo que haces según lo que acabas de notar, **sin** cambiar los pesos de la red |

La red con memoria vuelve en 6.7, en 7.4 y en 7.7. Sopesar antes de actuar, en 7.8, donde la mano elegirá **cómo** palpar. Y lo del error barato y el error caro, en 13.4.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Un segundo de meneo | Parte 2 |
| 3. Una red que se acuerda | Parte 3 |
| 4. ¿Cuánto pesa? | Parte 4 |
| 5. ¿Va vacía? | Parte 5 |
| 6. Lo que ve la mano | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 6.4 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas y media, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: tu abuela en la terraza, con una bombona del asa, quieta un segundo, escuchando con la muñeca.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** ¿Por qué se borra una memoria? En la carta de C6.4 hay treinta niños jugando al teléfono, y un papelito. Si hoy algo se te resiste, será que «la misma red» salga catorce veces en el dibujo. No hay catorce señores en la mesa. Hay uno, y catorce papeles.
