# Carta del cuaderno P1.5

## La puerta de la cocina

*Para leer antes de abrir `P1.5_un_muelle_con_freno.ipynb`. Va después de la carta de C1.4. Es el último tema de la etapa 1.*

---

Querido nieto:

En el bar de abajo había una puerta de vaivén, la que daba a la cocina. El camarero la empujaba con la cadera, con cuatro platos en los brazos, y la puerta se quedaba bailando detrás de él. Zas, zas, zas, zas. Cada vez menos, pero bailando. Más de uno se llevó un portazo en la nariz por entrar cuando no tocaba.

Un día pusieron otra. La empujabas, pasabas, y volvía a su sitio **sola, sin ruido, y se paraba**. Ni un vaivén de más. Parecía educada.

¿Qué tenían distinto? Las dos llevaban un muelle que las devolvía a su sitio. La segunda llevaba, además, un **freno**.

Pues tu mano tiene la puerta vieja. ¿Te acuerdas del índice de P1.2? Le mandabas ir a 60 grados y se iba a **71** antes de volver. Lo dejamos ahí, con la espina clavada. Hoy se la quitamos. Y lo bonito es que no se lo arreglas tú. **Se lo arregla ella, mirándose.**

Una hora de lectura. La parada, al final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C1.3:** si la suma de las fuerzas es cero, la velocidad **no cambia**. Lo que iba deprisa sigue yendo deprisa.
>
> **De P1.3:** aceleración = fuerza / masa. Los pesados se resisten más.
>
> **De P1.4:** la mano dedujo dónde está su nudillo con dos fotos, y sabe sacar el ángulo de una yema con `arctan2`.
>
> **De Py0.3 y C0.5:** quedarse con lo mejor: probar, puntuar, y guardar el mejor hasta ahora. El podio.

---

## Parte 1 · El muro

Tres cubos iguales. Cada uno atado a la pared por un muelle, los tres muelles idénticos, y los tres quieren llevar su cubo al mismo sitio. Cambia una sola cosa: el freno.

![Tres gráficas de la distancia a la meta. Sin freno, el cubo va y viene sin acabar nunca. Con poco freno, cada vaivén es menor. Con el justo, llega y se queda](imagenes/P1.5_tres_frenos.png)

**Sin freno**, pasa de largo, vuelve, pasa de largo… y así hasta el fin del mundo. **Con poco**, se pasa cada vez menos y acaba por quedarse. **Con el justo**, va directo y se para.

El de la izquierda es un dedo que tiembla. El de la derecha, uno con el que se puede enhebrar una aguja.

> **¿Cuánto freno hay que poner? ¿Y cómo puede averiguarlo la propia mano?**

---

## Parte 2 · El muelle

### 2.1 · Dos palabras en una línea

En MuJoCo no se dibuja el muelle. Es una propiedad de la articulación:

```text
<joint name="cubo" type="slide" axis="1 0 0" stiffness="50" damping="2"/>
```

- **`stiffness`**, la **rigidez**: con cuánta fuerza tira por cada metro que lo apartas. El muelle de un bolígrafo tiene poquísima. El de un coche, muchísima.
- **`damping`**, el **freno**. En los libros, *amortiguamiento*.

El muelle quiere tener la articulación en cero. A ese sitio lo llamaremos su **meta**.

*(El «Tu turno 1» es escribir esa línea con rigidez 80 y freno 5. Con esas dos palabras se describen puertas, suspensiones, colchones y dedos de robot.)*

### 2.2 · Con qué fuerza tira

Se aparta el cubo a varias distancias y se mide:

| Está en… | Fuerza |
|---|---|
| −0,3 m | 15 N |
| −0,1 m | 5 N |
| 0 | 0 |
| 0,1 m | −5 N |
| 0,3 m | −15 N |

Triple de lejos, triple de fuerza. Una proporción, y el número que multiplica es la rigidez, 50. Es lo que notas con una goma: el primer tirón es gratis; el último cuesta.

Y fíjate en los signos. Si está a la izquierda, en negativo, la fuerza es positiva: hacia la derecha. Y al revés. **Siempre hacia la meta.** Las dos cosas caben en una frase:

> fuerza del muelle = rigidez × **lo que falta para la meta**

«Lo que falta» es `meta - posicion`. Si estás en 1 y la meta es 3, te faltan 2. Si estás en 5, te faltan **−2**: hay que ir hacia atrás. El signo sale solo.

### 2.3 · Entonces, ¿por qué no se para?

Al llegar a la meta, el muelle no tira nada. Cero newtons. ¿No debería quedarse ahí?

![Dos gráficas, la posición y la velocidad del cubo sin freno. Unas líneas de puntos marcan cuándo pasa por la meta: justo ahí, la velocidad está en lo más alto](imagenes/P1.5_llega_lanzado.png)

Mira las líneas de puntos. Son los momentos en que pasa por la meta. Y mira la velocidad justo ahí abajo: **es la máxima**. Lleva todo el camino acelerando. Llega lanzado.

Y en ese instante la fuerza es cero. ¿Qué dice la primera ley cuando la fuerza es cero? Que las cosas **siguen a lo suyo**. Lo suyo es ir a 3 metros por segundo. Así que pasa de largo, saludando. El muelle solo empezará a tirar de vuelta cuando ya se haya pasado.

Es la bici cuesta abajo. En el fondo del valle ya no hay cuesta. Y es donde más corres.

(Y las curvas, claro: son las olas de C1.4. Donde una está en lo alto, la otra cruza el cero.)

---

## Parte 3 · El freno

### 3.1 · Alguien que mire otra cosa

El muelle es bueno, pero es corto de vista. Solo mira **dónde** está el cubo. No se entera de que viene embalado. Falta alguien que mire **lo deprisa que va**.

Eso es el freno. Mete la mano en la bañera y muévela despacio: no pasa nada. Muévela deprisa: el agua se resiste. Cuanto más corres, más se resiste. Si te quedas quieto, no hace nada.

| Velocidad | Fuerza del freno |
|---|---|
| −2 m/s | 4 N |
| 0 | 0 |
| 2 m/s | −4 N |

Otra proporción, con el signo contrario:

> fuerza del freno = −freno × velocidad

> **El muelle mira dónde estás y tira hacia la meta. El freno mira lo deprisa que vas y tira hacia atrás.**

### 3.2 · Juntos

*(El «Tu turno 2» es la suma de las dos, en una línea: rigidez por lo que falta, **menos** freno por velocidad. La celda la compara con MuJoCo en cuatro situaciones.)*

Fíjate en la segunda de esas situaciones, porque ahí está el secreto de la puerta educada. El cubo está en −0,1 y va hacia la meta a 1,5 metros por segundo. **Todavía no ha llegado.** El muelle tira hacia delante con 5 newtons. El freno, hacia atrás con 7,5. Gana el freno. O sea, que empieza a parar **antes de llegar**. Es lo que haces tú con el coche en un semáforo: no esperas a estar encima de la raya.

Esa línea es la que llevan dentro casi todos los motores de robot del mundo. En el tema 2.2 la verás con su nombre de guerra: *control PD*. La P es de proporcional, por el muelle. La D, de derivada: la velocidad es una derivada, y el freno la necesita.

---

## Parte 4 · Ni poco ni mucho

Si un poco de freno va bien, mucho irá mejor. ¿No?

![La distancia a la meta con cuatro frenos. Con 1 rebota mucho, con 5 un poco, con 9 llega y se queda, y con 40 se arrastra y a los dos segundos todavía no ha llegado](imagenes/P1.5_cuanto_freno.png)

| Freno | Se pasa | Tarda en quedarse |
|---|---|---|
| 1 | 219 mm | más de 3 s |
| 5 | 50 mm | 0,88 s |
| **9** | 0,6 mm | **0,51 s** |
| 20 | 0 | 1,74 s |
| 40 | 0 | más de 3 s |

Con 40, el cubo no rebota nada. Tampoco llega. Se arrastra como si estuviera dentro de un **bote de miel**.

Más freno no es mejor. Hay un **punto justo**: el que va más rápido de todos los que no se pasan. Es un valle, otra vez. Un problema a cada lado, y tú en medio.

> **Buen sitio para parar.** Lo que viene es escribir a quien lo busque. Y después, prestárselo a la mano.

---

## Parte 5 · Elegir

### 5.1 · Dos cosas que mirar, y una manda

Probar, puntuar y guardar el mejor. Lo has hecho varias veces. La novedad es que ahora hay **dos** notas, y no valen lo mismo:

1. Si se pasa 1 milímetro o más, **descartado**. Por rápido que sea.
2. De los que quedan, el que **menos tarde**.

Es como elegir médico: primero, que tenga el título. Y entre los que lo tienen, el que te dé cita antes. No se compensa una cosa con la otra. Un curandero rapidísimo no te interesa.

*(El «Tu turno 3» completa `elegir_freno`. En el `if`, las dos condiciones con un `and`: se pasa menos de 1, **y** tarda menos que el mejor de momento. Y dentro, apuntar que este es el nuevo mejor.)*

Mira qué recibe esa función: una lista de candidatos y **otra función**, `probar`. No sabe qué es un cubo, ni un muelle. Es una ficha prestada, la de Py0.3. Dentro de un rato le prestaremos otra, y funcionará igual sin tocar una letra.

### 5.2 · Escribir bien lo que quieres

A eso que acabas de escribir, «esto no se permite, y de lo demás, lo más rápido», se le llama **recompensa**: una manera de decirle a una máquina qué es hacerlo bien. En la etapa 5, los robots aprenderán con recompensas. Y es más traicionero de lo que parece. Mira lo que pasa si quitas una de las dos frases.

**Si solo le pides que no se pase.** Gana el freno 200. No se pasa ni un pelo. Y es que casi no se mueve: a los tres segundos sigue de camino. Has pedido un dedo que no se equivoque nunca, y te han dado uno que no hace nada. La máquina ha cumplido.

**Si solo le pides que tarde poco.** Gana 8,5, que tarda 0,44 segundos, menos que el tuyo. Pero se pasa más de 2 milímetros. Con un huevo delante, no es el que quieres.

Una máquina no hace lo que quieres. Hace **lo que has escrito**. Acuérdate de esto en la etapa 5.

---

## Parte 6 · La mano se arregla sola

### 6.1 · Un motor es un muelle disfrazado

Ahora, la sorpresa. Se le da al índice la orden 60, se coloca el dedo en distintos sitios y se mide la fuerza que hace su motor:

| El dedo está en… | Le faltan… | El motor hace |
|---|---|---|
| 0° | 60 | 3,14 |
| 20° | 40 | 2,09 |
| 40° | 20 | 1,05 |
| 60° | 0 | 0 |
| 80° | −20 | −1,05 |

El doble de lo que falta, el doble de fuerza. En la orden, cero. **Es un muelle. Y la orden es su meta.**

Párate en esto, porque cambia la manera de entender la mano. Desde el primer día has escrito `ordenar("indice", 60)`, y parecía que movías el dedo. No lo mueves. **Cambias de sitio la meta de un muelle, y dejas que tire.** Le has puesto la zanahoria en otro lado.

(La fuerza de un motor es de **giro**, se mide en newtons-metro y se llama *par*. Es del tema 6.1. Hoy da igual.)

Como todo muelle, rebota si le falta freno. La fábrica le puso 0,03.

### 6.2 · Un misterio pequeñito

En P1.4 pasó algo, y a lo mejor te diste cuenta. Le dabas la orden 0 y el sensor marcaba **−1,5**. La orden 60, y marcaba 59,1. ¿Por qué no llega nunca?

Ya puedes contestarlo. El dedo pesa. Para aguantar su peso, el motor tiene que hacer fuerza. Y un muelle **solo hace fuerza si falta algo**. En la meta justa haría cero, y el dedo se caería. Así que se queda un poco por debajo: lo justo para que el muelle, estirado ese poquito, sostenga el peso. Es tu maleta en la báscula de mano: el muelle tiene que ceder para poder marcar.

Le he ido poniendo carga en la yema:

| En la yema | Orden 0, se queda en | Orden 60 | Orden 90 |
|---|---|---|---|
| Nada | −1,5° | 59,1° | 89,8° |
| 80 gramos | −3,2° | 58,1° | 89,8° |
| 200 gramos | −5,8° | 56,6° | 89,8° |
| 400 gramos | −9,9° | 53,6° | 89,9° |

Cuanto más pesa, más se queda corto. Salvo en la orden 90. ¿Por qué ahí no? Con el dedo de pie, el peso cae **justo encima del nudillo**, y no lo hace girar. Es tu péndulo colgando recto: el coseno de 90 es cero.

Esto te lo encontrarás en todos los robots de tu vida. Un muelle con freno, él solo, **nunca llega del todo si tiene que sostener algo**.

### 6.3 · Medir el rebote con los ojos

`mirar_el_golpe(freno)` pone ese freno, da la orden de golpe y mira la yema 40 veces mientras se mueve, una cada 8 milésimas. Y una última vez cuando ya está quieta. Sin tocar un solo sensor: saca el ángulo de la foto, con el nudillo que ella misma dedujo en P1.4.

*(El «Tu turno 4» es calcular cuánto se pasa: el ángulo más grande que ha visto, menos el último de la lista.)*

¿Y por qué menos **el último**, y no menos 60? Lo acabas de leer: el dedo no se queda en 60. Hay que comparar con donde se ha quedado de verdad.

Al ojo le salen 15 grados de rebote. El sensor del nudillo dice 12. ¿Quién miente? Ninguno. El sensor solo se entera de **su** articulación. El ojo ve **la punta**, que tiembla también por las otras dos que tiene en medio. Para coger algo, lo que importa es la punta.

### 6.4 · Nueve intentos

Y ahora se juntan las piezas. `elegir_freno`, la que escribiste para un cubo, recibe otra manera de probar: un golpe del dedo, mirado por el ojo. Nueve frenos en la lista:

| Freno | Se pasa | Tarda |
|---|---|---|
| 0,01 | 31,4° | 224 milésimas |
| 0,03 (el de fábrica) | 15,3° | 136 |
| 0,05 | 6,0° | 96 |
| **0,07** | 0,8° | **64** |
| 0,09 | 0 | 96 |
| 0,16 | 0 | 208 |
| 0,30 | 0 | 320 |

Se queda con **0,07**. Se ha puesto ella misma el freno, después de nueve intentos, sin que nadie le dijera el número. Lo ha sabido mirándose.

![A la izquierda, el dedo con tres frenos: el de fábrica se va a 75 grados, el elegido llega limpio y el de 0,30 se arrastra. A la derecha, con un dedal de 80 gramos: el freno que era justo vuelve a rebotar, y con 0,16 llega bien](imagenes/P1.5_la_yema_y_el_dedal.png)

A la izquierda, la puerta vieja en rojo y la nueva en verde. La espina de P1.2, fuera.

### 6.5 · El dedal

Y ahora le ponemos en la yema un dedal de **80 gramos**, que no se ve en la foto. No tocamos nada más.

Mira la gráfica de la derecha. Con el mismo freno que hace un minuto era perfecto, **vuelve a rebotar**: 12 grados. El muelle es el mismo y el freno también. Pero hay más masa que parar.

Le toca buscar otra vez, y se queda con 0,16. Más del doble.

**Este es uno de los problemas serios de la robótica.** En cuanto una mano coge algo, su cuerpo cambia, y todo lo que estaba bien ajustado deja de estarlo. Hay tres salidas, y las verás todas: volver a aprender, como hoy; **calcular** el freno a partir de la masa, en C1.5; o una red que lo note sola y se adapte sobre la marcha, en el 6.4.

> **El freno justo depende de la masa. Si cambia lo que llevas, cambia el freno.**

---

## Parte 7 · Dónde está hoy el aprendizaje

Hasta hoy, la mano aprendía **cómo es**: dónde está su yema, cuánto pesa un cubo, dónde tiene el nudillo. Hoy, por primera vez, ha aprendido **a moverse mejor**. Ha cambiado algo de sí misma.

El método es el más viejo del mundo: probar, ver qué pasa y quedarse con lo que funciona. Tiene tres piezas, y serán las mismas en la etapa 5:

| Pieza | Hoy | En la etapa 5 |
|---|---|---|
| Lo que puede cambiar | Un número | Miles: los de una red |
| Cómo sabe si va bien | No pasarse, y tardar poco | Una recompensa |
| Cómo elige qué probar | Una lista de nueve | Empieza al azar y se va acercando |

¿Y por qué no probarlo todo siempre? Con un motor y nueve frenos son nueve golpes. Con los dieciséis motores de la mano y nueve frenos cada uno, son nueve por nueve por nueve… dieciséis veces: 1853 **billones** de combinaciones. A dos golpes por segundo, unos **treinta millones de años**. No hay paciencia que lo aguante. Por eso hace falta la derivada, que te dice **hacia dónde** mejorar sin tener que ir a todas partes.

**¿Y el bebé?** Sus primeros intentos de coger algo son a trompicones: se pasa, corrige, se vuelve a pasar. Tarda meses en suavizarlos. Se parece mucho. Pero él no cambia un número: aprende a tensar a la vez los músculos de los dos lados del brazo, y a frenar **antes**, porque ya sabe lo que va a pasar. Eso lo hará tu mano mucho más adelante, en la etapa 7.

---

## Parte 8 · El hito

**Eliges el freno justo para que no rebote, y la mano lo elige mirándose.**

1. La fuerza de seis situaciones al azar, igual que la de MuJoCo.
2. El freno de tres cubos con muelle y masa al azar: que no se pase ni 1 milímetro, y que tarde como mucho un 10 % más que el mejor posible.
3. La mano, con un dedal **de peso desconocido**, elige su freno mirando. Después se comprueba con el sensor: menos de 2 grados de rebote y menos de dos décimas de segundo.

| Línea | Cómo leerla |
|---|---|
| `probar = lambda freno: probar_freno(freno, muelle, masa)` | Una función de un renglón, sin nombre de pila. «Dame un freno, y pruebo **este** cubo» |
| `min(t for p, t in map(probar, candidatos) if p < 1)` | Prueba todos y quédate con el tiempo más corto de los que no se pasan |
| `mirar=lambda: angulo_real("indice")` | El mismo golpe, medido con el sensor en vez de con el ojo |
| `… or 0` | Si no ha elegido ninguno, quédate con cero |

---

## Parte 9 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P1.1 a P1.4.

| Orden | Qué hace |
|---|---|
| `mundo_con(muelle, freno, masa)` | El texto del mundo con esos tres números cambiados |
| `soltar_muelle(…)` | Simula tres segundos sin fotos y devuelve el diario |
| `probar_freno(freno, muelle, masa)` | Mira en el diario cuánto se pasa y cuándo entra en su sitio para no volver a salir |
| `fuerza_medida(…)` | Lee `qfrc_passive`, donde MuJoCo apunta lo que hacen muelles y frenos |
| `carrera_de_frenos()` | Los tres carriles. La línea azul es un `tendon`, un cable que aquí solo es dibujo. La raya verde no choca con nada: si no, los cubos se pararían contra ella y el experimento sería una trampa |
| `poner_freno(freno)`, `cargar_yema(gramos)` | Cambian el freno del nudillo y el peso de la última pieza del dedo |
| `angulo_de_la_yema()` | De la foto al ángulo |
| `mirar_el_golpe(freno, mirar)` | Da la orden y mira 41 veces. Mira con el ojo, si no le das otra función |
| `tiempo_en_llegar(vistos)` | El último momento en que estaba a más de grado y medio de donde acaba |

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El cubo se aleja cada vez más | El muelle, con el signo contrario. Es `meta - posicion` |
| Rebota cada vez **más** | El freno está sumando, y tiene que restar |
| `elegir_freno` devuelve `None` | Nadie cumple: o la condición está mal, o ninguno frena bastante |
| Devuelve siempre el último | No comparas con el mejor hasta ahora |
| Devuelve uno que rebota | Falta la primera condición |
| El dedo se queda raro después de probar | `poner_freno(FRENO_DE_FABRICA)` y `cargar_yema(0)` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Rigidez, `stiffness` | Lo que tira un muelle por cada metro que lo apartas |
| Freno, `damping` | Lo que tira hacia atrás por cada metro por segundo que llevas |
| Meta | Donde el muelle quiere estar. En un motor, la orden |
| Oscilar | Ir y venir alrededor de un sitio |
| Freno justo, o crítico | El menor que evita el rebote |
| Recompensa | Poner por escrito qué es hacerlo bien |

El muelle y el freno vuelven en el 2.2, para los dieciséis motores, y en el 8.2, para el brazo. Que la orden sea la meta de un muelle, en el 4.5: por eso apretar es pedir **más** de lo que se puede llegar. Y el ajuste que cambia con lo que llevas, en el 6.4 y en el 7.4, con el vaso de agua.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y tres frenos | Recuadro y Parte 1 |
| 3. El muelle | Parte 2 |
| 4. El freno | Partes 3 y 4 |
| 5. Encontrar el freno justo | Parte 5 |
| 6. Su propio rebote | Parte 6 |
| 7. Dónde está el aprendizaje | Parte 7 |
| 8. Hito 1.5 | Parte 8 |
| 9 a 11. Por dentro, problemas y palabras | Partes 9, 10 y 11 |

Unas dos horas. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: una puerta que se cierra sola detrás de ti, sin prisa y sin portazo, y se queda en su sitio como si nunca se hubiera abierto.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hoy la mano ha encontrado su freno probando. En C1.5 lo sacarás con una fórmula de cuatro letras y un cronómetro, y verás que las dos maneras se dan la mano. También verás un simulador explotar, con sus 29 000 kilómetros y todo. Si te has perdido en alguna parte, sospecho de la 6.1: la orden no mueve el dedo, le cambia la meta. Coge una goma, engánchala a una cuchara y muévele la otra punta. Ahí lo tienes.
