# Carta del cuaderno P8.2

## La mula que pasaba cerca

*Para leer antes de abrir `P8.2_sin_latigazos.ipynb`. Va después de la carta de C8.1.*

---

Querido nieto:

Para domar una mula, mi padre se ponía en medio del corral, con una cuerda larga. La mula, en la otra punta. Y él, sin moverse del sitio, la iba siguiendo con la cara y con la cuerda.

Cuando la mula daba vueltas en redondo, mi padre giraba despacito, como la aguja de un reloj.

Un día la mula se cansó de dar vueltas, y cruzó el corral **en línea recta**. Al paso. Tranquilísima. Venía de lejos, y mi padre apenas se movía. Se fue acercando. Y justo cuando le pasó por delante de las narices, mi padre tuvo que dar **media vuelta de golpe**. Se le fueron los pies, y al suelo.

La mula ni se enteró. Había ido todo el rato igual de despacio.

—¿Qué te ha pasado? —le pregunté.

—Que me ha pasado **cerca** —dijo, sacudiéndose.

Hoy, la mano es la mula. Y mi padre es el motor de la base.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P8.1:** la tabla de cambios dice lo que se mueve y gira la mano con un grado de cada motor.
>
> **De P7.1:** la curva `suave` arranca y frena poco a poco.
>
> **De C3.7:** el freno cobra por los giros grandes. Se llega más tarde, y sin locuras.

---

## Parte 1 · El muro

En P8.1 el brazo aparecía en su sitio, como por arte de magia. Hoy tiene que **ir**.

Hay dos maneras. Que cada motor vaya a lo suyo. O que la **mano** vaya derecha.

Derecha es mejor para casi todo. Llevar un vaso. Seguir una junta con pegamento. Meter una pieza en su agujero. Y tiene una trampa.

> **¿Por qué un brazo de veinte kilos da un latigazo, si la mano va despacio?**

---

## Parte 2 · Dos maneras de ir

### 2.1 · Por el medio de qué

Un **lugar** son cuatro números: `x`, `y`, la altura, y hacia dónde mira la palma. Una **postura** son seis: los ángulos de los motores.

Para ir de A a B hay que pasar por el medio. ¿Dónde estás cuando llevas hecha una parte del camino? De 10 a 20, con un cuarto hecho: 10 + 0,25 · 10 = **12,5**.

$$\text{desde} + \text{parte} \cdot (\text{hasta} - \text{desde})$$

*(Es el «Tu turno 1». La has escrito ya con los dedos, en P7.4.)*

Y aquí viene lo bonito. Con la **misma** fórmula puedes ir por el medio de las **posturas**, o por el medio de los **lugares**. Y no sale lo mismo.

![Vistos desde arriba, dos caminos que salen y llegan al mismo sitio. Uno es una línea recta. El otro, un arco que rodea la base del brazo](imagenes/P8.2_dos_caminos.png)

En medio se separan más de quince centímetros. La base solo sabe **girar**. Así que, si cada motor va a lo suyo, la mano dibuja un arco.

Para cruzar una mesa vacía, da igual. Además es lo más cómodo para el brazo. Para echar pegamento, no vale. (Y sube 6 milímetros por el camino, porque sí. Nadie se lo ha pedido.)

En cualquier robot de fábrica son dos órdenes con nombre. `MoveJ`, por los motores. `MoveL`, en línea recta.

### 2.2 · Cómo va derecha

En cada instante, 25 veces por segundo, mira dónde **tendría** que estar en la línea, mira cuánto le falta, y da el paso que la lleva. Con la tabla de cambios. Es la receta de P8.1, muchas veces seguidas y muy pequeñitas.

---

## Parte 3 · Lo deprisa que va

La mano va igual de suave en los dos casos. ¿Y los **motores**?

Cada uno tiene un tope. En el UR5e, 180 grados por segundo. Si le pides más, el brazo se para y salta la alarma. O peor: lo **intenta**.

El cuaderno apunta la rapidez en una tabla. Una fila por instante, una columna por motor. ¿Cuánto llega a correr el que más corre? El mayor de **toda** la tabla.

*(El «Tu turno 2»: `rapidez.max()`. Sin decirle filas ni columnas, mira la tabla entera.)*

Ahora, la mula. Un metro en línea recta, en tres segundos. Cuatro veces. Cada vez, un poco más **cerca** de la base:

![Lo deprisa que va cada motor, en cuatro viajes. Lejos de la base, todos van tranquilos. Cuanto más cerca pasa la línea, más alto es el pico de la base a mitad de camino. En el último casi dobla el tope](imagenes/P8.2_el_latigazo.png)

| La línea pasa a… de la base | El motor que más corre |
|---|---|
| 700 mm | 73 grados por segundo |
| 600 | 92 |
| 500 | 126 |
| 400 | 206 |
| 350 | **339** |

El **mismo** metro. Los mismos tres segundos. La mano, igual de tranquila. Solo hemos acercado la línea. Y un motor pasa de 73 a 339. Casi el doble de lo que puede.

(Me asomé un poco más, a 320. La cuenta pide **8.572** grados por segundo. Veinticuatro vueltas cada segundo. Veinte kilos de brazo.)

Mira **cuándo**. A mitad de camino. Justo al pasar por delante de la base. La base tiene que dar media vuelta de golpe para seguirla.

(La muñeca 2 corre igual de deprisa, y al revés. Si la base gira de golpe y la palma tiene que seguir mirando al frente, alguien tiene que **deshacer** ese giro.)

---

## Parte 4 · Dos remedios, y lo que cuestan

**El freno.** El de C3.7. Le cobramos por los giros grandes. Prefiere apartarse un poco de la línea antes que dar un latigazo.

*(El «Tu turno 3»: `np.linalg.solve(tabla.T @ tabla + freno * np.eye(6), tabla.T @ falta)`. `np.eye(6)` es la tabla con unos en la diagonal. En P3.7 era de cuatro.)*

**Ir más despacio.** Más tonto.

En la línea mala, la de 350:

| | Corre | Se aparta de la línea |
|---|---|---|
| Sin nada, en 3 segundos | 339 | 3 mm |
| Con freno 0,3 | 287 | 5 |
| Con freno 1 | 231 | 14 |
| Con freno 3 | 220 | 36 |
| Con freno 10 | 191 | **77** |
| **Sin freno, en 6 segundos** | **162** | **0,7** |

El freno hace lo que promete. Corre menos. Pero ni con freno 10 baja del tope. Y para entonces la mano se ha ido **77 milímetros** de la línea. Mal negocio.

Ir en 6 segundos en vez de 3 lo arregla del todo. La mitad de deprisa, y además se aparta menos. En una fábrica, tres segundos por pieza son mucho dinero. Pero un brazo parado por una alarma sale más caro.

¿Entonces el freno no sirve? Sí. Como **cinturón de seguridad**. Si un día alguien pide una barbaridad, el brazo se aparta en vez de pegar un latigazo. Lo que no hay que hacer es contar con el cinturón para ir derecho.

---

## Parte 5 · Siempre con un plan B

Un buen conductor no espera a llegar al atasco.

Antes de moverse, la mano va a **ensayar** el viaje en su cabeza. El mismo cálculo, sin encender un motor. Y si sale limpio, va.

¿Limpio qué es? Tres cosas a la vez: ningún motor pasa del tope, no se aparta 2 milímetros, **y** no toca nada.

*(El «Tu turno 4»: `deprisa <= TOPE and aparta < 2 and not toca`. El corrector prueba cuatro viajes. Solo el primero vale. A los otros les falla una cosa a cada uno.)*

Si no sale limpio:

| Plan | Cómo va |
|---|---|
| A | Derecha |
| B | Por los motores |
| C | Primero a una postura recogida, en alto. Y de allí, a su sitio |

Probó 60 viajes al azar. ¿Cuántos crees que se pueden hacer derechos?

**24**. Menos de la mitad.

¿Y por qué fallan los otros? Lo miré con 200 viajes. Salen limpios 87. De los demás, 71 **chocan**. 21 le piden demasiada prisa a un motor. Y 21 se apartan de la línea.

El gran culpable no es la prisa. Es el propio **cuerpo**. Por seguir la línea, el brazo acaba tocándose a sí mismo, o tocando la mesa. Y contra eso no vale ir despacio. Les di el doble de tiempo, y de 87 solo subí a 92.

Tú tampoco puedes pasar la mano en línea recta de una oreja a la otra. Tienes la cabeza en medio.

Pero con el plan B, y el plan C, no se queda sin hacer **ninguno**.

> **Buen sitio para parar.** Por los motores sale un arco; derecha, una línea. La línea que pasa cerca de la base pide un latigazo. Y antes de moverse, se ensaya. Con plan B.

---

## Parte 6 · Presentir

### 6.1 · Los golpes

Tú no ensayas en la cabeza cada movimiento. Ves una taza detrás del ordenador, y vas por el otro lado. Tienes un **presentimiento**. Y te sale de haberte dado muchos golpes.

Vamos a dárselo. La mano se inventa 4.000 viajes, los ensaya, y apunta si salían limpios. Salen 21 de cada 100. Y una red aprende a contestar **sin ensayar**. Le entran la postura de salida, el lugar de salida y el de llegada.

### 6.2 · La mesa redonda

Con un truco. La base **gira**. Para el brazo, la mesa es redonda. Ir de aquí allí es lo mismo que hacerlo un cuarto de vuelta más allá.

Si le cuentas los sitios tal cual, tiene que aprender cada cosa muchas veces, una por cada dirección. Así que se lo cuentas todo **visto desde donde está la mano**. «Delante». «A la izquierda».

Es lo de los rayones del camión, en P7.1. Lo probaron de las dos maneras, con los mismos 4.000 viajes. Tal cual, fallaba 10 de cada 100. Así, 7.

### 6.3 · ¿Es de fiar?

En 600 viajes nuevos acierta **91** de cada 100. Quien dijera siempre «no» acertaría 76, así que no te emociones. Lo que importa es otra cosa: de los 60 que ve **más claros**, salen limpios 54.

Me fui a mirar si dice la verdad cuando duda:

| Cuando dice que saldrá limpio con… | Viajes | Salen limpios, de 100 |
|---|---|---|
| Menos de 5 de cada 100 | 1.021 | 1 |
| De 5 a 20 | 97 | 21 |
| De 20 a 50 | 65 | 32 |
| De 50 a 80 | 63 | 56 |
| De 80 a 95 | 77 | 84 |
| **Más de 95** | 177 | **92** |

Es bastante honrada. Cuando dice que **no**, es que no. Cuando duda, es verdad que está a medias. Y peca de una cosa: cuando lo ve clarísimo, uno de cada trece le sale mal.

Un presentimiento no es una prueba. Si te fías de él para mover veinte kilos, de vez en cuando te llevas un disgusto. Por eso no vamos a preguntarle «¿voy?». Le vamos a preguntar «¿**por dónde empiezo** a probar?».

---

## Parte 7 · Lo que ve la mano: por qué lado voy

Seis fichas en la mesa, y nadie le dice dónde. Mira alrededor, las encuentra, y tiene que ir a cada una. Hay doce lados. Sin presentimiento, tendría que ensayarlos uno a uno.

Los ordena, del que ve más claro al que menos:

*(El «Tu turno 5»: `np.argsort(-creencias)`. `argsort` ordena de menor a mayor. El signo menos le da la vuelta.)*

A cuatro va **a la primera**. A ciegas habría ensayado entre 2 y 5 lados. Y en las otras dos dice que ni lo intente, con un cero redondo. Tiene razón. Ha probado los doce lados, y ninguno sale limpio. A esas se va por los motores.

Seis fichas son pocas. Lo repetí con 60 sitios. En 43 había algún lado bueno. En esos:

| | Ensayos hasta dar con uno que vale |
|---|---|
| Yendo a ciegas | 2,6 |
| **Empezando por el que ve más claro** | **1,3** |

La mitad. El presentimiento no le ahorra ensayar. Le ahorra ensayar **tonterías**.

Y hay un detalle al final de cada línea que el cuaderno imprime y que vale oro. El **brazo** acaba a menos de una décima de milímetro de donde quería. Pero de la **ficha** se queda a 2, y a casi 5 en la roja.

El brazo no tiene la culpa. Ha ido clavado a un sitio que el **ojo** le había dicho un poco mal. En una fábrica pasa cada semana. Se culpa al brazo, y el fallo está en la cámara.

---

## Parte 8 · La mente del robot

### 8.1 · La sombra

Ponemos la mano en un sitio, y le preguntamos por **toda** la mesa. «¿Y si fueras derecha hasta aquí? ¿Y hasta aquí?» A la izquierda, lo que siente. A la derecha, lo que pasa de verdad:

![Dos mapas de la mesa. A la izquierda lo que siente la red, a la derecha lo que pasa. Detrás de la base, visto desde donde está la mano, hay una zona roja, como una sombra. La red la dibuja más o menos en su sitio, con el borde borroso](imagenes/P8.2_la_sombra.png)

El punto es la mano, y el cuadrado, la base. Hay una **sombra**. Todo lo que queda detrás de la base, visto desde el punto, está en rojo. Como si la base fuera una farola, y la mano, la luz.

Nadie le ha dicho a la red dónde está la base. Ni que estorba. Lo ha sacado de viajes que salían mal.

Pero lo ha sacado **a su manera**. Una línea inclinada y suave, sin el bocado redondo que hay alrededor de la base. En unos sitios, más miedosa de la cuenta. Coinciden en 84 de cada 100. Una red pequeña, con 4.000 ejemplos, pinta con pincel gordo.

¿Y si fuera más despacio? El cuaderno lo probó con el doble de tiempo, y la sombra sigue **igual**. Ir despacio quita los latigazos. No abre un camino donde no lo hay. Para llegar al otro lado hay que **rodear**.

Y no sabe nada de lo que haya en la mesa. Si pones una caja en medio, seguirá diciendo que por ahí se va muy bien. Eso es P8.3.

### 8.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Dónde está la sombra de su propio cuerpo |
| ¿Qué cree que pasará? | Si el viaje saldrá limpio. Lo dice antes de ensayarlo |
| ¿De qué duda? | Del borde de la sombra |
| ¿Qué mira? | Las fichas. El camino, no |
| ¿Dónde lo tiene guardado? | El presentimiento, en una red. Ir derecho, en ningún sitio: es una cuenta |

---

## Parte 9 · Dónde está hoy el aprendizaje

Ir derecho es **cuenta**. Ensayar, también. Lo aprendido es el presentimiento: cuándo merece la pena ensayar, y por dónde empezar. No sustituye al ensayo. Lo **ordena**.

En robótica se hace mucho así. La red **propone**, y una cuenta de fiar **comprueba**, antes de mover veinte kilos.

**¿Y una persona?** Prueba a seguir con la nariz un tren que pasa. Si está lejos, el cuello gira despacio. Si pasa a un metro, el cuello pega un latigazo justo cuando lo tienes delante. Mi padre, en el corral.

**Dónde falla la comparación.** Tú, antes de hacerte daño, giras los hombros, das un paso atrás, o dejas de mirar. Tienes motores de **sobra**. El UR5e tiene los seis justos.

---

## Parte 10 · El hito

**Cien viajes sin un latigazo.** Dos partes:

- Cien viajes nuevos, **con motores y física**. En todos acaba a menos de 2 milímetros, sin que ningún motor pase del tope, y sin tocar nada.
- Cuarenta sitios de la mesa. Yendo por el lado que más claro ve, a la primera le sale limpio al menos 20 veces **más** (de cada 100) que yendo por un lado al azar.

Al cuaderno le salen 46 derechos, 51 por los motores y 3 por arriba. Ninguno mal. El que más corre, a 146. Y a la primera, 60 contra 31.

Fíjate en la primera parte. No pide 95 de cada 100. Pide **los cien**. Con veinte kilos en marcha no hay sobresalientes con un fallo.

| Línea | Cómo leerla |
|---|---|
| `[camino[-1]] * 25` | La última postura, repetida: el brazo espera un segundo a pararse del todo |
| `sorted(finales, key=…)` | Ordena una lista por lo que diga esa cuenta |
| `SALIDAS[[azar.integers(6)]]` | Una de las seis salidas, al azar, pero dentro de una lista |

---

## Parte 11 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `posturas_para(lugar)` | Las posturas que ponen la mano ahí sin chocar |
| `vuelta_corta(grados)` | El mismo giro, entre −180 y 180 |
| `mover(camino)` | Da las órdenes a los motores, una cada 0,04 segundos, y simula la física |
| `mirar_alrededor()` | Las fichas que encuentra su ojo |

| Qué ves | Qué pasa |
|---|---|
| Los dos caminos del apartado 2 salen iguales | En `a_medio_camino` tiene que haber una resta **y** una suma |
| Con freno corre lo mismo que sin él | El freno va dentro del primer paréntesis, sumado en la diagonal |
| Casi ningún viaje sale limpio | Repasa `sale_limpio`: `not toca`, con el `not` |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Singularidad | Un sitio donde la mano no puede moverse en alguna dirección, o solo con giros enormes |
| `MoveJ` | Orden de ir por los motores. *Joint*, articulación |
| `MoveL` | Orden de ir en línea recta |
| Trayectoria | El camino, y además cuándo se pasa por cada punto |

Ensayar antes de moverse vuelve en 8.3, con cosas por medio. Y la red que propone con la cuenta que comprueba, en 8.6, y en casi toda la etapa 10.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Dos maneras de ir | Partes 1 y 2 |
| 3. Lo deprisa que va | Parte 3 |
| 4. Dos remedios, y lo que cuestan | Parte 4 |
| 5. Siempre con un plan B | Parte 5 |
| 6. Presentir | Parte 6 |
| 7. Lo que ve la mano: por qué lado voy | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 8.2 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11 y 12 |

Dos horas, y cinco «Tu turno». El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: mi padre en el suelo del corral. Y la mula, al paso, sin enterarse.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Desde aquel día, cuando la mula tiraba recto, mi padre daba dos pasos atrás **antes** de que llegara. No calculaba nada. Lo olía. Eso es presentir. Si hoy algo se te resiste, será por qué una mano tranquila vuelve loco a un motor. Ponte en medio del salón, y que alguien cruce por delante de ti sin parar. Síguelo con la nariz. Primero lejos. Luego, rozándote.
