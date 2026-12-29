# Carta del cuaderno P6.6

## El pasodoble

*Para leer antes de abrir `P6.6_una_vuelta_entera.ipynb`. Va después de la carta de C6.5.*

---

Querido nieto:

Yo aprendí a bailar para que tu abuela me hiciera caso.

Me enseñó mi hermana, en la cocina, a escondidas. Primero, el **compás**. Un, dos. Un, dos. Sin música y sin pareja, agarrado al respaldo de una silla. Aquello me salía. Cerraba los ojos y contaba.

Luego mi hermana quitó la silla y se puso ella. «Abre los **ojos**», me dijo. Porque contando con los ojos cerrados se va recto contra la alacena. El compás lo llevan los pies. Los ojos están para no pisar.

Y luego fue **alargando**. Media canción. Una entera. Cuando me sabía una de memoria me cambiaba el paso, y volvía a bailar peor que un pato durante una semana. Y luego, mejor que antes.

En la verbena del año 58 bailé tres piezas seguidas con tu abuela. No me caí. No la pisé. El resto ya lo sabes, porque estás aquí.

Hoy la mano va a bailar con un cubo. Compás, ojos, y alargar poco a poco. En ese orden.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C1.4:** el seno de un ángulo que no para de crecer sube y baja, siempre igual.
>
> **De C3.6:** una tabla por una lista da otra lista. Es lo que hace una capa de una red.
>
> **De P5.10:** hay que pedir algo que salga a veces. Y una mano hace trampas si la dejas.
>
> **De P6.1:** la nube prueba muchas, se queda con las mejores y vuelve a probar alrededor.

---

## Parte 1 · El muro

Pon un dado en la palma. Dale una vuelta entera **con los dedos de esa mano**. Sin ayudarte con la otra. *(Hazlo. Un mechero también vale.)*

¿Has visto lo que hacen? Uno empuja mientras otro sujeta. El que empujaba suelta, vuelve por el aire y empuja otra vez. Como cuando se saca un cubo de un pozo: una mano tira de la cuerda mientras la otra sube a buscar más.

Es de lo más difícil que hace una mano. Y aprenderlo tardas, de niño, unos seis años.

> **¿Cómo se le explica eso a dieciséis motores?**

---

## Parte 2 · El compás

### 2.1 · Un vaivén

Los dedos tienen que hacer lo mismo una y otra vez. Así que no buscamos una postura. Buscamos un **vaivén**.

Cada motor tiene tres números:

- `centro`: alrededor de qué ángulo se mueve.
- `seno` y `coseno`: cuánto va y viene, y **cuándo**.

$$\text{orden} = \text{centro} + \text{seno} \cdot \sin(a) + \text{coseno} \cdot \cos(a)$$

El ángulo $a$ da una vuelta entera cada segundo. Un compás, un segundo.

A mano, con centro 40, seno 10 y coseno 5:

```text
al empezar el compás (a = 0):      40 + 10·0 + 5·1    = 45
a un cuarto (a = 90°):             40 + 10·1 + 5·0    = 50
a la mitad (a = 180°):             40 + 10·0 + 5·(−1) = 35
```

*(El «Tu turno 1» es esa línea, y esos tres son los del corrector.)*

### 2.2 · ¿Por qué dos?

Con el seno solo, el dedo está en medio al empezar el compás. Con el coseno solo, está en una punta. Mezclándolos sale **cualquier** momento intermedio.

Eso es lo que importa. Todos van con el mismo ritmo. Lo que cambia es **cuándo** le toca a cada uno. Si los cuatro dedos empujan a la vez, el cubo sale disparado. Uno tira de la cuerda y otro sube a buscar más.

---

## Parte 3 · Los ojos

### 3.1 · La alacena

Un baile a ciegas va siempre igual, pase lo que pase. Si el cubo se va hacia un lado, los dedos siguen a lo suyo. Y se cae.

Vamos a dejarle **mirar**. Diez veces por segundo recibe cuatro números:

| Qué ve | |
|---|---|
| A cuántos centímetros está el cubo, hacia los dedos | 1 número |
| A cuántos, de lado | 1 número |
| Cómo está girado | 2 números: un seno y un coseno |

Y cada motor tiene cuatro **correcciones**, una por cada cosa que ve. «Por cada centímetro que se vaya de lado, dóblate 3 grados». Dieciséis motores por cuatro cosas: 64 números.

### 3.2 · La tabla por la lista

Con dos motores, a mano:

```text
lo que ve:           (5, 1, 0, 1)
motor 1:  (1,  0, 0, 0)      1·5 + 0·1 + 0·0 + 0·1 = 5
motor 2:  (0, −2, 0, 3)      0·5 − 2·1 + 0·0 + 3·1 = 1
```

*(El «Tu turno 2» es `correcciones @ mirada`.)*

Es la primera red de C3.4, sin doblar nada. No hay más. Dieciséis centros, 32 del vaivén y 64 correcciones: **112 números**. Con números al azar gira el cubo unos grados y se le escapa casi siempre. Nadie sabría ponerlos a mano. Que los busque ella.

---

## Parte 4 · Qué pedir, y cuándo

### 4.1 · La nota

¿Qué premiamos? Girar.

Pero si solo premias girar, aprende a dar un **tortazo**. El cubo sale volando, dando vueltas. Muchas. Lo viste en P5.10 con las ratas. Así que quien lo pierde se queda con **la mitad**.

```text
gira 100 y aguanta:     100
gira 100 y lo pierde:    50
gira 300 y lo pierde:   150
```

*(El «Tu turno 3»: `np.where(aguanta, giro, giro / 2)`.)*

Mira el tercero. Ha perdido el cubo, y saca más nota que el primero. ¿Está mal? Al principio, no. Interesa que se atreva. Cuando ya gire bien, lo único que le quedará por ganar será no perderlo.

### 4.2 · La primera idea, que salió fatal

Una vuelta entera le cuesta unos 9 segundos. Si le pides 12 el primer día, se le cae siempre, y todas las notas son igual de malas. Se empieza por **2**, y se le pide una cuarta parte más cuando esté preparada.

¿Y cómo se sabe que está preparada?

Lo primero que se le ocurre a cualquiera: mirar si **aguanta** el cubo. Los del cuaderno lo probaron. Dio la vuelta 2 de cada 100 veces.

Piensa por qué, antes de seguir.

La manera más fácil de no perder un cubo es **no moverlo**. Aguantaba muy bien. Le pedían más tiempo. Seguía aguantando. Y llegó a los 12 segundos como un campeón, sin haber aprendido a girar. Es el que no rompe nunca un plato porque nunca friega.

Así que se mira otra cosa: a qué **velocidad** gira. Si pasa de 10 grados por segundo, una cuarta parte más. Si no, igual:

```text
le pedía 2 s y giró 40 grados:    20 por segundo   →  2,5 s
le pedía 2 s y giró 10 grados:     5 por segundo   →  2 s
le pedía 11 s y giró 400:         36 por segundo   →  12 s, que es el tope
```

*(El «Tu turno 4»: `min(12, segundos * 1.25) if giro / segundos > 10 else segundos`.)*

---

## Parte 5 · Aprender

### 5.1 · Desde cero

Durante diez vueltas, **nada**. Ni un grado. Luego 10, 23, 36, 67. En un minuto de práctica pasa de 2 segundos a 6.

Pero de la vuelta entera, ninguna de cada 100. Es normal. Le hace falta mucho más rato.

### 5.2 · El hoyo

Para no tenerte esperando, el cuaderno trae un baile **a medias**: el que aprendió la Raspberry después de unos diez minutos. Da la vuelta entera a 20 de cada 100. Y ahí se quedó **atascada**.

¿Por qué? Piensa en la nube. En cada vuelta se queda con los mejores y se hace **más pequeña**. Es lo que queremos, para afinar. Pero si se cierra demasiado pronto, todas las pruebas son casi iguales. Ya no descubre nada. Está en el fondo de un hoyo y solo ve las paredes.

El remedio es el de mi hermana. Cambiar el paso. **Volver a abrir la nube.** Parte de lo que ya sabe, y que vuelva a hacer pruebas atrevidas:

| | Da la vuelta entera, de 100 |
|---|---|
| El baile a medias | 20 |
| Tras abrir la nube una vez | 88 |
| Tras abrirla otra vez, un poco menos | **95** |

Esta es la celda larga. **Once minutos** en la Raspberry. Ve a hacerte un café. (No la interrumpas. Va diciendo cómo va cada cinco vueltas.)

### 5.3 · Peor, para ir mejor

Cuando salga la gráfica, busca el **bajón** de en medio. Es cuando se abre la nube por segunda vez. De repente gira menos y se le cae más. Y a las diez vueltas va más deprisa que nunca.

> **Para mejorar ha tenido que empeorar un rato.**

Una semana bailando como un pato. Quien no sabe eso lo deja el martes.

### 5.4 · ¿De verdad estaba en un hoyo?

Quise comprobarlo. A lo mejor solo le faltaba tiempo. Cogí el mismo baile a medias y le di las mismas vueltas, 40, sin abrir la nube:

| Cuarenta vueltas más, desde el baile a medias | Da la vuelta entera, de 100 |
|---|---|
| Sin abrir la nube | **86** |
| Abriéndola dos veces, al principio y a mitad | 93 |
| Abriéndola una sola vez, y dejándola en paz | **97** |

Pues no. No estaba en un hoyo. Estaba en una **cuesta muy larga**. Sin abrir nada también sale, solo que más despacio.

Abrir la nube ayuda. Pero abrirla **dos** veces no me ganó a abrirla una. La segunda vez, el bajón se lleva unas cuantas vueltas, y hay que recuperarlas.

No te lo cuento para quitarle la razón al cuaderno. El remedio funciona. Te lo cuento porque «está atascado» es lo que decimos siempre cuando algo va lento. Antes de cambiar el paso, pregúntate si le has dado **tiempo**. (Es un solo bailarín por fila, así que no te juegues la casa. Con otra suerte, el orden podría cambiar.)

Y luego, míralo. Es para verlo. El cuaderno te lo enseña desde fuera y desde su ojo. En doce segundos, 1.048 grados. Casi tres vueltas. Le habíamos pedido una. (El de aquí abajo es el mío, que hace 854.)

![La mano girando el cubo, vista desde fuera y desde su ojo, en ocho momentos separados un segundo](imagenes/P6.6_el_pasodoble.png)

> **Buen sitio para parar.** Un vaivén que se repite, unos ojos que corrigen, una nota que perdona al principio, y pedir un poco más cuando coge velocidad. Y cuando se atasca, volver a abrir la nube.

---

## Parte 6 · Lo que ve la mano

### 6.1 · La trampa

Hasta aquí hemos hecho una. Los cuatro números que mira se los da el simulador, exactos. ¿Podría sacarlos de **su foto**?

Hace falta que alguien la enseñe a leer. Se la pone a bailar, y en cada mirada se guardan dos cosas: la foto y la verdad. Con eso, una red como la de P3.8 aprende a pasar de una a otra.

Fíjate de dónde salen las fotos. De **ella misma bailando**, con el baile un poco cambiado cada vez. Aprende a leer justo lo que va a ver.

### 6.2 · Un reloj que corre cuatro veces

El giro lo contesta con un seno y un coseno. Y hay un detalle. El cubo se ve igual cada 90 grados. Así que se usa un reloj que da **cuatro** vueltas por cada una del cubo. Así, dos posturas que se ven igual tienen la misma hora.

Para volver a grados, se deshace: el ángulo, y entre cuatro.

*(El «Tu turno 5»: `np.degrees(np.arctan2(seno, coseno)) / 4`. Con (1, 0), el reloj marca 90, y el cubo, 22,5.)*

Se equivoca en 2 milímetros en el sitio y en unos 5 grados en el giro. No está nada mal, con los dedos tapando medio cubo casi siempre.

### 6.3 · La prueba buena

Que baile mirando por su ojo, sin que nadie le chive nada:

| | Vuelta entera, de 100 | Grados en 12 segundos |
|---|---|---|
| Sabe la verdad | 95 | 1.041 |
| **Mira por su ojo** | **92** | 1.014 |
| Con los ojos cerrados | 28 | 174 |

Con su ojo, casi igual que sabiéndolo todo. La diferencia, con 40 cubos, es **uno**. Puede ser suerte.

Y con los ojos cerrados, 28. El compás solo no basta. Cada cubo se va un poco hacia su lado, y si nadie lo corrige acaba en la alacena.

---

## Parte 7 · La mente del robot

### 7.1 · Taparle cosas

Sesenta y cuatro correcciones. ¿Cuáles importan? Se le tapa **una** cosa cada vez:

| | Vuelta entera | Lo pierden |
|---|---|---|
| Lo ve todo | 96 | 6 |
| No ve si se va hacia los dedos | 55 | 16 |
| No ve si se va de lado | 66 | **48** |
| No ve **cómo está girado** | **100** | 1 |

Vuelve a leer la última fila.

Le tapamos el giro… y **no pierde nada**. ¡Y se trata justo de girarlo!

¿Entonces quién gira? El baile. Se repite solo. Los ojos sirven para que el cubo **no se escape**. Lo dijo mi hermana: el compás lo llevan los pies, y los ojos están para no pisar.

### 7.2 · El color fuerte

Debajo sale un dibujo con las 64 correcciones en colores. En las filas del giro hay colores **fuertes**. Si solo hubieras mirado eso, habrías dicho que el giro le importa mucho.

Un número grande no demuestra que haga falta. Para saberlo hay que **quitarlo y ver qué pasa**. Es la tercera vez que te lo digo en esta etapa. En 6.8 lo harás a fondo.

(Que no lo use no quiere decir que no sirva. Para **parar** en una postura exacta sí le hará falta. Eso es 6.7.)

### 7.3 · Lo que probé yo

Crié otra bailarina, igual que la del cuaderno, pero con otra suerte. Da la vuelta 94 veces de cada 100. Y le hice tres perrerías:

**Le cambié el cubo.** Nunca le han dicho lo que pesa, ni lo que resbala:

| El cubo | Vuelta entera, de 100 |
|---|---|
| Como el de siempre: 60 gramos, roce 0,8 | 94 |
| La mitad de peso | 91 |
| Más del triple, 200 gramos | 94 |
| Casi siete veces, 400 | 81 |
| Resbala el doble | 86 |
| Resbala **cuatro** veces más | **33** |
| Se pega una vez y media más | **15** |

El peso casi le da igual. El roce, no. Y mira la última fila, que yo no me la esperaba. Con más agarre va **peor** que con jabón. Su baile consiste en dejar que el cubo resbale un poco en cada vaivén. Si se pega a los dedos, vuelve con ellos, y no avanza.

**La hice mirar menos a menudo.** Mira diez veces por segundo. Con cinco, 88. Con dos, 68. Mirando **una** vez por segundo, 36. Casi como a ciegas. Los ojos que corrigen tienen que ir al paso del baile.

**Y le tapé el giro, como en 7.1.** Y aquí me llevé la sorpresa. A la bailarina del cuaderno le da igual. A **la mía**, no. Baja de 94 a 75.

Es el mismo programa y las mismas lecciones. Solo cambió la suerte al practicar. Una aprendió a girar sin mirar el giro. La otra se apoya en él. Las dos bailan igual de bien, y por dentro no son iguales.

Así que no te lleves «el giro no hace falta» como una ley. Llévate la **pregunta**. A cada una hay que taparle las cosas, y ver qué pasa.

### 7.4 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Un vaivén que gira el cubo, y cómo recogerlo si se va |
| ¿Qué cree que pasará? | Nada. Reacciona |
| ¿De qué duda? | De nada, y no le hace falta: si se equivoca, corrige a la décima siguiente |
| ¿Qué mira? | Dónde está el cubo. Cómo está girado, le da igual |
| ¿Dónde lo tiene guardado? | El giro, en el baile. El no perderlo, en las correcciones |

---

## Parte 8 · Dónde está hoy el aprendizaje

Nadie le ha dicho «empuja con el índice y sujeta con el pulgar». Los 112 números los ha puesto ella.

Pero le hemos dado una **ayuda** grande, y conviene decirlo. El compás de un segundo lo hemos elegido nosotros. Los ojos, también. Y pedirle un poco más cada vez. En 5.6, la red decidía cada paso sin que nadie le hablara de compases. Aquí, eso habría pedido una tarjeta gráfica y horas.

**¿Y una persona?** Andar, masticar y nadar también son vaivenes. Y tampoco los calculas paso a paso. En la médula, en la espalda, hay grupos de neuronas que marcan el compás **sin ayuda del cerebro**. El cerebro corrige con lo que ve. Un gato puede mover las patas al paso con la médula sola. Es el mismo reparto: baile y correcciones.

**Dónde falla la comparación.** El gato cambia de compás. Al paso, al trote, al galope. Nuestra mano tiene uno, y es el que le pusimos.

---

## Parte 9 · El hito

**Una vuelta completa, 8 de cada 10 veces.** Cien cubos nuevos, colocados de cualquier manera, y 12 segundos. Cuenta si da la vuelta entera **antes** de escaparse o volcarse. Al cuaderno le salieron 97.

Antes comprueba que tu `cuanto_pedir` sube cuando toca, y solo entonces.

Si se te queda en 70 y pico, no has hecho nada mal. Aprender tiene su suerte. Abre la nube una tercera vez, y mira si mejora con **otros** cubos. Elegir con los cubos del examen sería hacer trampa.

| Línea | Cómo leerla |
|---|---|
| `[bailarina] * 100` | Una lista con el mismo baile cien veces: cien manos iguales |
| `pruebas[np.argsort(-notas)[:16]]` | Los 16 bailes con mejor nota |
| `al_mirar=apuntar` | Una función que se llama en cada mirada, para guardar la foto |
| `0.3 * centro + 0.7 * mejores.mean(axis=0)` | No salta del todo al sitio nuevo. Se queda con un poco del viejo, para no dar bandazos |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `Baile(numeros)` | Reparte los 112 números: centro, seno, coseno y correcciones |
| `bailar(bailes, segundos, semilla)` | Una mano por baile. Devuelve los grados girados y si sigue en la palma, mirada a mirada |
| `como_esta(manos)` | Dónde está el cubo, cuánto ha girado y cuánto está inclinado |
| `OjoQueLee` | La red que pasa de la foto a los cuatro números |

| Qué ves | Qué pasa |
|---|---|
| Se queda en 2 segundos | Repasa `cuanto_pedir`. Tiene que crecer si giran a **más** de 10 grados por segundo |
| Aguanta, pero no gira | Repasa `nota`. ¿Estás premiando `giro`? |
| Diez vueltas y no pasa nada | Es lo normal. Espera |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Manipulación en la mano | Mover un objeto dentro de la mano, sin apoyarlo. *In-hand manipulation* |
| Generador de compás | Algo que marca un vaivén por sí solo. En los animales, en la médula |
| Dificultad creciente | Pedir un poco más cuando ya sale. *Curriculum* |

Pedir un poco más cada vez vuelve en 7.2, en 8.4 y en casi todos los entrenamientos largos. Una red que lee la foto y otra que decide, en 7.7. Y taparle cosas para ver en qué se apoya, en 6.8.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Un baile | Partes 1 y 2 |
| 3. Con los ojos abiertos | Parte 3 |
| 4. La nota | 4.1 |
| 5. Un poco más cada vez, y el hoyo | 4.2 y Parte 5 |
| 6. Lo que ve la mano | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 6.6 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas y media, y cinco «Tu turno». El final del apartado 5 es el sitio para partirlo. Y ten el café a mano para la celda larga.

La imagen para llevarte: un muchacho en una cocina, bailando con una silla, un, dos, un, dos.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** ¿Cómo se dice con números que algo está **girado**? En la carta de C6.6 hay un sofá, una escalera y tu abuela con razón. Si hoy algo se te resiste, será el seno y el coseno mezclados. No los pienses. Ponte de pie, balancéate, y da una palmada. Ahora da la palmada un poco antes. Y un poco después. El balanceo es el mismo. Eso es lo que cambia.
