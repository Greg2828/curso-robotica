# Carta del cuaderno C6.6

## El sofá por la escalera

*Para leer antes de abrir `C6.6_como_se_dice_que_esta_girado.ipynb`. Va después de la carta de P6.6.*

---

Querido nieto:

Tu abuela y yo nos casamos con un sofá. Un tercero sin ascensor, y una escalera de caracol de las antiguas.

Mi suegro tomó el mando. «Primero de pie, y luego girarlo». Lo pusimos de pie, lo giramos, y se quedó encajado entre la barandilla y el techo como un corcho. Bajamos. Sudamos. Volvimos a empezar.

—Al revés —dijo tu abuela desde arriba—. Primero **girarlo**, y luego de pie.

—¡Si es lo mismo, hija!

No era lo mismo. Entró como una carta en un buzón.

Los mismos dos movimientos. En otro orden. Y el sofá acaba **de otra manera**. Mi suegro se fue a la tumba sin creérselo del todo.

Decir **dónde** está una cosa es fácil. Decir **cómo está girada** tiene trampa. Y la mano de P6.6 se ha pasado media tarde girando un cubo, así que ya toca saber cómo se dice eso con números.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C3.6:** las columnas de una matriz de giro dicen dónde acaban las flechas básicas. Y el producto escalar de dos flechas de largo 1 es el coseno de su ángulo.
>
> **De P5.10:** si un premio no se consigue nunca, no hay de dónde aprender.

---

## Parte 1 · El muro

El cubo está **aquí**: tres números. Muy bien.

¿Y cómo está girado? ¿Cuántos números hacen falta? ¿Y si te digo «gíralo un cuarto hacia atrás y otro a la derecha», lo entiendes igual que yo?

> **¿Cómo se dice «está así»?**

---

## Parte 2 · El orden importa

### 2.1 · Un libro

Hazlo de verdad, ahora. Coge un libro. Túmbalo hacia atrás un cuarto de vuelta. Luego gíralo un cuarto hacia la derecha. Mira cómo queda.

Vuelve a empezar, y hazlo **en el otro orden**.

![Tres dados. El primero, sin girar, con el blanco arriba. El segundo, con el verde arriba. El tercero, con el rojo arriba](imagenes/C6.6_el_orden_importa.png)

Con los pasos no pasa. Dos adelante y uno a la derecha es lo mismo que uno a la derecha y dos adelante. Con los giros, sí.

¿Y cuánto se separan los dos dados? Lo medí: **120 grados**. Casi en contra. Por cambiar el orden.

Aunque hay algo curioso. Si los giros son **pequeños**, casi da igual:

| Dos giros de… | Al cambiar el orden, se separan |
|---|---|
| 90° | 120° |
| 45° | 34° |
| 10° | 1,7° |
| 1° | 0,02° |

Por eso una mano que corrige muchas veces, de poquito en poquito, no se lía. Se lía el que hace dos movimientos enormes. Como mi suegro.

### 2.2 · El primero, a la derecha

Cada giro es una matriz. Hacer uno detrás de otro es **multiplicarlas**. Y el primero se escribe a la **derecha**:

$$\text{total} = \text{segundo} \cdot \text{primero}$$

Parece un capricho. No lo es. Al final, a la derecha del todo, va la flecha del dado. ¿Quién la toca antes? El que está pegado a ella. Es como vestirse: el jersey se escribe a la izquierda de la camisa, porque la camisa está más cerca de ti.

*(El «Tu turno 1» es `segundo @ primero`.)*

---

## Parte 3 · Un solo giro

### 3.1 · Euler, 1775

Aquí viene algo que parece mentira. Gira el dado como quieras. Diez veces. En el orden que te dé la gana.

El resultado se consigue también con **un solo giro**, alrededor de **un solo eje**.

A lo mejor es un eje torcido, que sale por una esquina. Pero uno. Lo demostró Leonhard Euler, que ya estaba casi ciego y dictaba de memoria.

Los dos cuartos de vuelta del sofá, ¿cuáles son? **Uno** solo, de 120 grados, alrededor de la línea que atraviesa el dado de esquina a esquina. Mi suegro podía haber cogido el sofá por la esquina y girarlo una vez. Menos mal que no lo sabía.

### 3.2 · Cuatro números

Así que para decir cómo está un objeto basta con dos cosas: el **eje** y los **grados**. Un **cuaternión** es eso mismo, guardado de una manera cómoda para hacer cuentas:

$$\left(\cos\tfrac{\text{ángulo}}{2},\ \ \sin\tfrac{\text{ángulo}}{2}\cdot\text{eje}\right)$$

Cuatro números. El primero dice cuánto **no** ha girado: 1 es nada. Los otros tres son la flecha del eje, más larga cuanto más gira.

Un cuarto de vuelta alrededor del eje que mira arriba, (0, 0, 1). La mitad de 90 es 45. El coseno de 45 es 0,71, y el seno, también:

```text
(0,71,   0,71 · 0,   0,71 · 0,   0,71 · 1)  =  (0,71, 0, 0, 0,71)
```

*(El «Tu turno 2» junta el coseno y la flecha con `np.append`. El número del corrector es ese.)*

¿Y por qué la **mitad** del ángulo? Tiene su motivo, y sale enseguida.

Los inventó William Hamilton en 1843, paseando con su mujer. Se le ocurrió al cruzar un puente de Dublín. No llevaba papel, y grabó la fórmula en la piedra con una navaja. Lo que pensó su mujer no consta.

### 3.3 · Dos nombres

En la tabla del cuaderno hay una fila rara:

```text
nada                 1,00   0   0   0,00
media vuelta         0,00   0   0   1,00
una vuelta entera   −1,00   0   0   0,00
```

Después de una vuelta entera, el dado está **como al principio**. Y el número ha salido con el signo cambiado.

No es un error. Es que cada postura tiene **dos nombres**, uno con cada signo. Como quien se llama Francisco y Paco. Es lo que pasa por usar la mitad del ángulo, y hay que acordarse.

---

## Parte 4 · ¿Cuánto les separa?

La mano tiene que dejar un cubo **así**, y lo ha dejado **asá**. ¿Cuánto le falta?

Con cuaterniones es una línea. Se multiplican número a número y se suman. El producto escalar de C3.6. Si sale 1, están igual. Se quita el **signo**, por lo de Paco. Y de ahí se saca el ángulo:

$$\text{lo que falta} = 2 \cdot \arccos(\text{parecido})$$

El 2 deshace la mitad del principio.

*(El «Tu turno 3»: `2 * np.degrees(np.arccos(parecido))`. El corrector prueba 30, 180 y 360. Con 360 tiene que dar **cero**.)*

Con eso, el cuaderno pregunta algo muy bueno. Suelta dos dados al azar. ¿Cuánto se separan?

De media, **127 grados**. Y ocho de cada diez parejas, más de 90. Dos posturas al azar están casi en contra.

¿Y a menos de 10 grados de la buena? Lo repetí con cien mil parejas. **Tres de cada diez mil**.

Por eso dejar un objeto en una postura exacta es tan difícil. Probando al azar no aciertas nunca. Es el trébol de cuatro hojas, pero de los malos.

> **Una postura en el espacio son cuatro números. Y dos posturas están separadas por un ángulo.**

> **Buen sitio para parar.** El orden de los giros importa. Hagas los que hagas, valen por uno solo. Un cuaternión guarda ese giro en cuatro números, y restar dos posturas da un ángulo.

---

## Parte 5 · Contar vueltas

### 5.1 · El cubo sin cara

Nuestro cubo es azul por los cuatro costados. Girado 90 grados, se ve **igual** que sin girar. El ojo no puede saber si ha dado un cuarto de vuelta o ninguno.

Pero si mira **a menudo**, puede llevar la cuenta.

Antes lo veía a 88 grados. Ahora, a 3. ¿Ha vuelto atrás 85? No. En una décima de segundo no le da tiempo. Ha avanzado **5**: dos para llegar a 90, que se ve como 0, y tres más.

La regla: entre dos miradas, quédate con el camino **más corto**.

$$(\text{ahora} - \text{antes} + 45) \bmod 90 - 45$$

El `mod` es el resto de dividir, `%` en Python: lo que sobra al hacer grupos de 90. A mano, con 88 y 3:

```text
3 − 88         = −85
−85 + 45       = −40
−40 % 90       =  50      (−40 y 50 se ven igual: les separa un cuarto)
50 − 45        =   5      ← avanza 5
```

*(El «Tu turno 4» es esa línea. El corrector prueba también al revés: de 3 a 88 sale −5.)*

### 5.2 · Las ruedas del Oeste

¿Cada cuánto hay que mirar? Un cubo que gira 50 grados por segundo:

![Vueltas que cuenta el ojo según cada cuánto mira. Cada 0,8 segundos va clavado a la verdad. Cada 0,95 segundos cuenta casi dos vueltas y media hacia atrás. Cada segundo y medio, media vuelta hacia atrás](imagenes/C6.6_contar_vueltas.png)

Cada 0,8 segundos, clavado. Cada **0,95**, cuenta casi las mismas vueltas… **hacia atrás**.

No es que cuente un poco mal. Es que lo ve a 0, luego a 47, y como el camino corto hasta 47 es ir 43 hacia atrás, se cree que retrocede. Es lo que les pasa a las ruedas de las diligencias en las películas.

La raya está en **0,9 segundos**. Entre dos miradas no puede girar más de medio cuarto de vuelta: 45 grados. Y 45 entre 50 es 0,9.

Y si mira cada 1,8 segundos, justo un cuarto de vuelta, lo ve **quieto**. Un cubo girando a toda marcha, y el ojo jura que no se ha movido.

---

## Parte 6 · De lo fácil a lo difícil

### 6.1 · La diana de Ramón

En el bar de Ramón había una diana. Quien no había tirado nunca no acertaba ni a la pared. ¿Cómo aprendía la gente?

Los de siempre le ponían la **silla** al novato a dos pasos. Cuando daba la mitad de las veces, un paso atrás. Cuando volvía a dar la mitad, otro.

El cuaderno hace eso en pequeño. Un tirador con ocho articulaciones, y una diana de 4 grados. Solo le dicen «dentro» o «fuera». Al empezar está a 60 grados. Tres escuelas:

![Grados hasta el centro, vuelta a vuelta. La que tira siempre a la diana difícil se queda en 60. La que tira siempre a una fácil baja a 45 y se para. La que la va encogiendo llega al centro en unas 25 vueltas](imagenes/C6.6_la_diana.png)

**Difícil desde el principio.** Una raya plana. No acierta ni una vez, y de lo que no acierta no puede copiar nada.

**Siempre fácil.** Aprende un poco y se para. Como casi todo le vale, no afina.

**Cada vez más difícil.** Al centro, **20 de 20 veces**. Con los mismos tiros que las otras. No ha tirado más. Ha tirado siempre a algo que le salía a medias.

### 6.2 · Subir de nivel

¿Cuándo se sube? Cuando ya acierta la **mitad**.

*(El «Tu turno 5»: `nivel + 1 if acierto > 0.5 else nivel`.)*

¿Por qué la mitad? Lo moví:

| Sube cuando acierta más de… | Llega al centro | Tarda, en vueltas |
|---|---|---|
| 1 de cada 10 | 20 de 20 | 12 |
| 5 de cada 10 | 20 de 20 | 20 |
| 8 de cada 10 | 20 de 20 | 28 |
| 95 de cada 100 | **8** de 20 | 58 |

Esperar a que salga **perfecto** es lo peor de la tabla. El que no pasa de página hasta sabérsela de memoria no acaba el libro. Ojo con eso, que te conozco.

¿Y el tamaño del escalón? El cuaderno encoge la diana una quinta parte cada vez. Con escalones de casi la mitad, llegan 18 de 20. Con escalones de más de la mitad, **ninguno**. Se pasa de una diana que sale a una que no sale nunca, y ahí se queda.

### 6.3 · ¿Y con cien veces más tiros?

La tentación de P6.5. A la escuela difícil le di 20.000 tiros por vuelta en vez de 200.

**Cero** de 20. Los mismos 60 grados del primer día.

Cien veces más esfuerzo en algo que no sale nunca sigue siendo nada. Un escalón bien puesto lo arregla con los tiros de siempre.

> **Se aprende en la frontera: ni lo que sale siempre, ni lo que no sale nunca.**

En P6.6 la dificultad era el **tiempo**. Primero, girar bien dos segundos. Luego, cuatro. Luego, seis.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Restar dos ángulos sin más | De 359 a 1 salen 358 grados | Quédate con el camino corto |
| Multiplicar los giros al revés | El sofá no entra | El primero, a la derecha |
| Olvidar que q y −q son lo mismo | Dos posturas iguales parecen opuestas | El producto, sin signo |
| Mezclar el orden de los cuatro números | Todo gira raro | MuJoCo pone el coseno **primero**. Otros programas, el último |

---

## Parte 8 · Lo que está simplificado

**Con tres ángulos también se puede.** Cabeceo, alabeo y guiñada, como en los aviones. Pero hay posturas donde dos de los tres giran alrededor del mismo eje, y se pierde uno. Los astronautas del Apolo tenían que esquivar esas posturas con su nave, pintadas en rojo en una bola del panel. Con cuaterniones no ocurre.

**La dificultad del ejemplo es un solo número.** En una mano de verdad son muchos a la vez: tiempo, empujones, pesos, roces.

---

## Parte 9 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| En el «Tu turno 1» sale una columna rara | Has puesto `primero @ segundo` |
| En el «Tu turno 2» dice que las formas no encajan | A `np.append` se le pasan dos cosas: el número y la flecha. Y `eje` va dentro de `np.array(...)` |
| En el «Tu turno 4» sale 95 donde debía salir 5 | Falta el `- 45` del final, o hay un paréntesis de menos |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Orientación | Cómo está girado algo |
| Cuaternión | Cuatro números que dicen alrededor de qué eje y cuánto |
| Simetría | Que algo se vea igual después de girarlo |
| Dificultad creciente, *curriculum* | Empezar por lo fácil y subir cuando ya sale |

El ángulo que separa dos posturas es lo que mide P6.7. Los escalones vuelven en 7.2, en 8.4 y en casi todos los entrenamientos largos.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. El orden importa | Partes 1 y 2 |
| 3. Un solo giro | Parte 3 |
| 4. ¿Cuánto les separa? | Parte 4 |
| 5. Contar vueltas | Parte 5 |
| 6. De lo fácil a lo difícil | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 7 y 8 |
| 9. Palabras nuevas | Parte 10 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un sofá encajado en una escalera, y tu abuela, desde arriba, diciendo «al revés».

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** El cuaderno siguiente, P6.7, es **opcional**: llevar el cubo a una postura pedida. Si no te apetece, salta a P6.8 sin remordimientos. Si hoy algo se te resiste, serán los cuaterniones. No intentes *verlos*. Nadie los ve. Quédate con que son un eje y un ángulo, bien doblados para que quepan en el bolsillo.
