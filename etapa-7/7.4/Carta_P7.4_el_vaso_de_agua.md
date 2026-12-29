# Carta del cuaderno P7.4

## Agua para mi abuelo

*Para leer antes de abrir `P7.4_el_vaso_de_agua.ipynb`. Va después de la carta de C7.3.*

---

Querido nieto:

Mi abuelo segaba en la tierra de arriba. A media mañana, mi abuela llenaba un vaso en el botijo, me lo ponía en las manos y me decía: «Corre, que se calienta».

Y yo corría.

El primer día llegué con dos dedos de agua. Mi abuelo se los bebió, muy serio. «Fresquísima», dijo.

El segundo día fui pasito a pasito, sin respirar, mirando el borde. No derramé una gota. Tardé tanto que él ya se había ido a beber a la fuente.

El tercero le pedí a mi abuela **medio** vaso. Y corrí. Y llegó entero.

Al cabo de un par de semanas ya no pensaba. Miraba el vaso, y las piernas **sabían**. Lleno, despacio. A medias, a la carrera. Nadie me había dicho la regla.

Lo mejor vino luego. En mayo, en mitad de aquel camino de polvo, salió una raya de hierba verde. Desde casa hasta la tierra de arriba. Toda el agua que derramé mientras aprendía.

Hoy, tu mano lleva un vaso de agua. Lo que hace nadie le ha dicho cómo hacerlo. Va a regar el camino, y va a aprender.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P7.2:** la mano tiene una postura para cada tamaño. Y aprieta unas veinte veces más de lo justo.
>
> **De C7.1:** ir el doble de deprisa pide **cuatro** veces más aceleración.
>
> **De P7.1:** a fuerza de tropezar, una red aprende el **riesgo** de lo que vas a hacer. Entran dos números y sale una probabilidad.
>
> **De P7.3:** con unas cuantas fotos de las que sabes la respuesta, los mínimos cuadrados buscan cómo pasar de la foto al número.

---

## Parte 1 · El muro

Un cilindro de plástico y un vaso de agua, por fuera, son casi lo mismo. Siete centímetros de ancho, catorce de alto. Pero el vaso tiene tres problemas que el cilindro no tiene:

- **Se abolla.** Es de papel. Y tu mano aprieta como si fuera de hierro.
- **No sabes cuánto pesa** hasta que lo levantas. O hasta que lo **miras**. Vacío son 15 gramos. Lleno, casi medio kilo.
- **Lo de dentro se mueve.** Y no cuando tú quieres.

> **¿A qué velocidad hay que llevar un vaso?**

Depende, dirás. Muy bien. ¿**De qué**? ¿Y cuánto?

---

## Parte 2 · Sin abollarlo

### 2.1 · Una parte del camino

Vamos a decir que el vaso se abolla si las cuatro yemas, entre todas, aprietan más de **35 newtons**. La postura de P7.2 pasa de largo.

¿Y si no cerramos del todo? Entre la mano abierta y la mano cogida hay un camino. Nos paramos en una **parte**. Con 0, abierta. Con 1, cogida del todo. Con 0,5, a mitad:

$$\text{dedos} = \text{abierta} + \text{parte} \cdot (\text{cogida} - \text{abierta})$$

Un nudillo que va de 10 a 60 grados, con 0,88: 10 + 0,88 · 50 = 54.

*(Es el «Tu turno 1»: `ABIERTA + parte * (COGIDA[:16] - ABIERTA)`. El `[:16]` coge los 16 motores, y deja fuera el número 17, que es de la muñeca.)*

### 2.2 · La ventana

Se prueban cinco partes, con vasos vacíos, a medias y casi llenos. Yo lo repetí con 24 vasos de cada, y me salió esto:

| Parte | Aprieta | Vacío | A medias | Casi lleno |
|---|---|---|---|---|
| 0,80 | 10 N | se cae | se cae | se cae |
| **0,84** | 18 | **sube** | se cae | se cae |
| **0,88** | 21 | sube | sube | sube |
| 0,92 | 41 | sube, y casi siempre **abollado** | abollado | abollado |
| 1 | 64 | abollado | abollado | abollado |

Hay una ventana, y es estrecha. Con poco, resbala. Con mucho, se abolla.

Mira el **0,84**. El vacío sube. Los otros dos, no. Una mano que solo hubiera practicado con vasos vacíos estaría encantada con su 0,84. Y el primer día de trabajo, al suelo.

Es la canción de P6.3: con lo que practicas, te quedas.

Con **0,88** suben los tres, y las yemas aprietan 21 newtons en vez de 65.

---

## Parte 3 · El borde

### 3.1 · Cuánto se puede inclinar

Al arrancar, el agua se queda atrás y sube por un lado. Si sube más que el papel, se sale.

¿Cuánto se puede inclinar? Imagina el vaso de lado. El agua gira alrededor del centro. De ahí a la pared hay 35 milímetros, el radio. Y en la pared, al agua le falta para el borde lo que no has llenado: 140 menos lo que hay. Es un triángulo. Lo que sube, entre lo que avanza. Eso es una tangente, y el ángulo, su arcotangente:

$$\text{ángulo del borde} = \arctan\left(\frac{140 - \text{lleno}}{35}\right)$$

Con 105 milímetros de agua faltan 35. 35 entre 35 es 1. Y el ángulo cuya tangente es 1 es **45 grados**.

*(El «Tu turno 2»: `np.degrees(np.arctan((140 - lleno) / 35))`. Y 105 es justo lo que prueba el corrector.)*

| Agua | Se sale si se inclina más de… |
|---|---|
| 40 mm | 71 grados |
| 80 mm | 60 |
| 105 mm | 45 |
| 120 mm | 30 |
| 130 mm | **16** |

### 3.2 · La ola

¿Y cuánto se inclina el agua al llevarla? Son 30 centímetros de lado, unas veces deprisa y otras despacio:

| Tarda | El agua se inclina |
|---|---|
| 0,5 s | 50 grados |
| **0,7** | **33** |
| 0,9 | 21 |
| 1,1 | 14 |
| 1,5 | 8 |
| 2 | 5 |

Junta las dos tablas. En siete décimas, el agua se inclina unos 32 grados. Con el vaso a medias no pasa **nada**: el borde está a 60 o 70. Con 120 milímetros, te mojas los zapatos.

La ola es la misma. Lo que cambia es lo **cerca** que está el borde.

> **Buen sitio para parar.** El vaso aguanta una ventana estrecha de fuerza. El agua se inclina según la prisa. Y se derrama según lo lleno que esté.

---

## Parte 4 · A fuerza de derramar

### 4.1 · Ella no conoce tus fórmulas

Ya tienes las dos piezas. Podrías escribirle la regla.

Pero no se la vas a dar. Va a hacer lo que hice yo. Llevar vasos con **cualquier** cantidad de agua, a **cualquier** prisa, y apuntar si se ha derramado.

Son 768 vasos. En la Raspberry, dos minutos y pico. Derrama **19 de cada 100**.

Luego, la red de P7.1. Entran dos números: cuánta agua, y en cuánto tiempo. Sale uno: lo probable que es que se derrame.

![Un mapa con un punto por vaso. A la izquierda, casi vacíos; a la derecha, casi llenos. Abajo, deprisa; arriba, despacio. Los rojos se derramaron. La mancha es lo que cree la red: el rojo llena la esquina de los vasos llenos y rápidos](imagenes/P7.4_a_fuerza_de_derramar.png)

Es la regla del café, y la ha encontrado **ella**. Con poca agua puede correr. A partir de 100 milímetros, la frontera sube como una pared.

### 4.2 · Practicar deprisa, a propósito

Fíjate en que casi todos los vasos van demasiado rápidos. No es un descuido.

El cuaderno cuenta una cosa que me gustó mucho. La primera vez que lo hicieron, dejaron practicar a la mano a cualquier ritmo, casi siempre despacio. Derramó solo 11 de cada 100. ¡Qué bien!

Y luego, trabajando, derramaba **27**.

Es que casi no había visto dónde está el límite. Era un niño que va siempre pasito a pasito. Muy limpio. Y el día que tiene prisa, no sabe cuánta se puede permitir.

Quise repetirlo. Crié dos manos, con 768 vasos cada una. La que practica **deprisa** derrama 150. La que practica **despacio**, 72. La mitad, como decía el cuaderno.

Y luego, trabajando… derraman casi lo mismo. 8 de cada 100 la primera, y 7 la segunda.

No me sale el 27. Le he dado vueltas, y creo que ya sé por qué. La mía ha visto **muchos** vasos. Con 72 derramados también le da tiempo a saber dónde está el borde. Lo que hace falta no es ir deprisa. Es haberse mojado unas cuantas veces. Quien va despacio necesita más días para juntarlas.

> **Derrama más quien aprende bien. Y mejor que lo haga aprendiendo que trabajando.**

---

## Parte 5 · La prisa justa

Para no derramar nunca basta con ir siempre muy despacio. Eso no es saber. Es **tener miedo**. Y mi abuelo, en la fuente.

Queremos lo más **rápido** de lo que es seguro. La mano prueba en su cabeza todas las prisas, de 35 centésimas a dos segundos. La red le dice el riesgo de cada una. Tacha las que pasan de 5 de cada 100. Y de las que quedan, la más corta.

Con tres: en 0,5 segundos, riesgo 0,9. En 0,8, riesgo 0,02. En 1,2, riesgo 0,001. Tacha la primera. Quedan 0,8 y 1,2. La más corta: **0,8**.

*(El «Tu turno 3»: `tiempos[riesgos < 0.05].min()`. De dentro afuera: los que tienen poco riesgo, y de esos, el menor.)*

Esto es lo que decide mi mano, según lo lleno que esté:

| Agua | Tarda |
|---|---|
| 20 mm | 0,40 s |
| 60 | 0,45 |
| 90 | 0,50 |
| 110 | 0,65 |
| 120 | 0,75 |
| **130** | **1,10** |

Con el vaso casi vacío, 4 décimas. Con 130 milímetros, más de un segundo. Nadie le ha dicho «despacio si está lleno».

**¿Y por qué 5 de cada 100?** Es una raya puesta a mano, y me picó la curiosidad. La moví:

| Riesgo que acepta | Derrama, de 100 | Tarda, de media |
|---|---|---|
| 50 de cada 100 | 11 | 0,51 s |
| 20 | 9 | 0,51 |
| **5** | 8 | 0,51 |
| 1 | 7 | 0,52 |
| 1 de cada 1.000 | 5 | 0,52 |

Me sorprendió. La muevo de una punta a otra, y casi no cambia **nada**. Es porque el borde es muy de golpe. A medio segundo se derrama siempre, y cinco centésimas después, nunca. Da igual dónde pongas la raya, si todo pasa en el mismo sitio.

Y otra cosa, más incómoda. Le pedí un riesgo de 5, y me salió **8**. Con 1 de cada 1.000, 5. Lo que ella **cree** que se arriesga es menos de lo que se arriesga. Sus cuentas no saben que el ojo se equivoca en un milímetro, ni que hay vasos raros. (Con los vasos del cuaderno sale 2. Los míos eran otros, y más llenos.)

---

## Parte 6 · Lo que ve la mano

### 6.1 · Leer el nivel

Falta lo más importante. ¿Cómo sabe cuánta agua hay? Hasta ahora se lo hemos **dicho**.

Pero el vaso está abierto por arriba. Y su ojo mira desde arriba.

![Cuatro fotos desde el ojo de la mano, con diez, sesenta, noventa y ciento veinte milímetros de agua. Con diez no se ve el agua. Con ciento veinte, está casi en el borde](imagenes/P7.4_mirar_dentro.png)

De la foto salen dos números: **cuánta** agua se ve, y a **qué altura** de la imagen. Se añaden sus cuadrados, para que la cuenta se pueda curvar, y un 1, para que pueda empezar donde quiera. Cinco en total.

Con 100 fotos de vasos de los que sabes el nivel, se busca cómo pasar de esos cinco al nivel. Es lo de P7.3, y lo de C3.7:

*(El «Tu turno 4»: `np.linalg.lstsq(vistas, niveles, rcond=None)[0]`. Devuelve varias cosas, y el `[0]` se queda con la primera, que son los cinco números que buscas.)*

Cuando ve el agua, acierta a **un milímetro**.

Con menos de 22 milímetros, no la ve. Se la tapa el propio vaso. ¿Es un problema? Piénsalo.

No. Con tan poca agua puede correr lo que quiera. Lo que no alcanza a ver es **justo** lo que no le hace falta.

### 6.2 · Todo seguido, y sola

Mira. Decide la prisa. Aprieta lo justo. Sube, y lleva.

| | Derrama | Tarda, de media |
|---|---|---|
| **Mirando** | 2 de cada 100 | **0,52 s** |
| Yendo siempre como si estuviera lleno | | 1,00 s |
| Con una **tapa**, que no deja ver el agua | **71** | |

Mirando, tarda la mitad que yendo siempre despacio.

Y con la tapa, un desastre. No ve agua, cree que no hay, y corre. No es que se haya vuelto torpe. Está **segura** de algo que no es verdad.

Un robot prudente, ante una tapa, debería saber que **no sabe**. Eso es el tema 7.8. Pero hoy ya le puedes dar dos consejos, y los probé los dos:

| Con tapa | Derrama, de 100 | Tarda |
|---|---|---|
| Cree que no hay agua | 64 | 0,40 s |
| «Si no ves, ve como si estuviera **lleno**» | **0** | 1,10 |
| «Si no ves, **sopésalo**» | **4** | **0,52** |

El primero es prudente, y lento. El segundo me encanta. La mano tiene otro sentido. Levanta el vaso, nota lo que pesa, le quita lo que pesa el papel, y saca cuánta agua hay. Se equivoca en una décima de milímetro. **Mejor que mirando.** (Aquí el sensor pesa sin temblar. En uno de verdad fallará algo más.)

Tú también lo haces. Coges el cartón de leche de la nevera, y antes de echar ya sabes si queda.

---

## Parte 7 · La mente del robot

### 7.1 · Lo que cree y lo que es

¿Qué tiene en la cabeza? Tú tienes la fórmula del borde. Ella no la ha visto nunca. Solo ha derramado vasos. Compáralos:

![Para cada cantidad de agua, el tiempo por debajo del cual se derrama. La línea de lo que cree ella va casi encima de la de la física, y casi siempre un poco por arriba](imagenes/P7.4_lo_que_cree.png)

Casi clavadas.

La de la física sale de un arcotangente y de una ola. La de ella, de haber derramado ciento cincuenta vasos. Donde se separan, ella pide casi siempre un poco **más** de tiempo. Se ha dejado un margen, porque en esa zona ha visto de todo.

No sabe qué es un arcotangente. Sabe lo que pasa.

¿Y harían falta tantos? Le di solo una parte de los vasos. Con 96, derrama trabajando 9 de cada 100. Con 192, 16. Con 384, 7. Con los 768, 8. No va en orden, y eso ya es la respuesta. A partir de un centenar, lo que cambia es la **suerte** de qué vasos te tocan, y no cuántos.

Le basta con haberse mojado unas veinte veces.

### 7.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | El riesgo de derramar, según lo lleno y la prisa |
| ¿Qué cree que pasará? | Lo prueba en su cabeza antes de moverse, con todas las prisas |
| ¿De qué duda? | De la frontera. Lejos de ella, de nada. Con la tapa, tampoco, y ahí está el fallo |
| ¿Qué mira? | El agua, desde arriba, **una** vez |
| ¿Dónde lo tiene guardado? | En una red pequeña, y en cinco números que leen el nivel |

---

## Parte 8 · Dónde está hoy el aprendizaje

Fíjate en el orden. **Mirar** sirve para **prever**. Y prever, para **decidir**. Cuando notas la ola, ya es tarde. Ya te has mojado.

**¿Y una persona?** Alguna vez has levantado una caja que creías llena, y estaba vacía. El brazo sale disparado hacia arriba. Es que habías preparado la fuerza solo con **mirarla**. Con el café igual: decides la prisa antes de levantarlo.

**Dónde falla la comparación.** Tú, además, miras la taza mientras andas. Y si ves que se mueve, frenas. Tu mano decide **una vez** y ya no cambia. En 7.7 aprenderá a corregir por el camino.

---

## Parte 9 · El hito

**El vaso, vacío, a medias o casi lleno: lo levanta y lo lleva sin inclinarlo más de 10 grados, sin abollarlo y sin derramar, 9 de cada 10 veces.**

Y sin la trampa de ir siempre pasito a pasito. Tiene que tardar, de media, la **cuarta parte menos** que quien va siempre como si estuviera lleno.

Al cuaderno le salen 96 de 100, y un 49 por ciento menos de tiempo.

| Línea | Cómo leerla |
|---|---|
| `tiempos[riesgos < 0.05].min()` | De los tiempos con poco riesgo, el menor |
| `~derrama` | «No derrama». La `~` da la vuelta a una lista de síes y noes |
| `riesgo(lleno, TIEMPOS)` | Le pregunta a la red por **todas** las prisas a la vez, con la misma agua |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `delante(llenos, semilla)` | Un vaso con agua en cada mesa |
| `levantar(mesas, dedos)` | Cierra hasta ahí y sube. Dice cuánto aprieta, y si el vaso sube |
| `llevar(mesas, llenos, tiempos)` | 30 centímetros de lado, cada mano en su tiempo. Dice cuánto se inclina el agua |
| `mirar_vaso(mesas, mesa, lleno)` | La foto, con el agua a su altura |

El agua de verdad es más lista que esta. Salpica, hace remolinos y rompe. Aquí es una **bola con muelles** dentro del vaso, que pesa y se balancea unas tres veces y media por segundo. Es la primera ola, la gorda. Para saber si llega al borde, con esa basta.

| Qué ves | Qué pasa |
|---|---|
| El mapa sale todo verde, o todo rojo | Repasa `angulo_del_borde`. Tiene que **bajar** cuando hay más agua |
| `min()` se queja de una lista vacía | Ningún tiempo tiene riesgo bajo. El mapa está mal. Lo mismo de arriba |
| Derrama mucho mirando, y poco si le dices el nivel | Está leyendo mal. Mira cuánto falla en el apartado 6 |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Oleaje, *sloshing* | Lo que hace un líquido dentro de algo que se mueve |
| Anticiparse | Preparar la acción por lo que ves, antes de notar nada |

Decidir la prisa por lo que ves vuelve en 8.5, y allí se llama tiempo de ciclo, y vale dinero. Una red que te dice el riesgo de lo que **vas** a hacer, en la etapa 11. Y lo de dentro que se mueve, en la carta que viene.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio y Parte 1 |
| 2. Sin abollarlo | Parte 2 |
| 3. El borde | Parte 3 |
| 4. A fuerza de derramar | Parte 4 |
| 5. Tan deprisa como se pueda | Parte 5 |
| 6. Lo que ve la mano | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 7.4 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: una raya de hierba verde, en mitad de un camino de polvo.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** ¿De dónde salen esos 32 grados, si la cuenta de C7.1 dice 20? Hay un columpio dentro del vaso. Es la carta de C7.4, la del dedo y el periódico. Si hoy algo se te resiste, llena un vaso hasta arriba y cruza el pasillo. Luego, a medias. Tus piernas ya saben todo lo que pone aquí.
