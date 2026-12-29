# Carta del cuaderno C6.4

## El teléfono escacharrado

*Para leer antes de abrir `C6.4_una_red_que_se_acuerda.ipynb`. Va después de la carta de P6.4.*

---

Querido nieto:

Los días de lluvia, doña Rosario nos ponía en fila y jugábamos al teléfono.

Éramos treinta. Ella le decía una frase al oído al primero. El primero, al segundo. Y así, bajito, hasta el final. Una vez salió de su boca «el lunes no hay leche». Y el último, un crío colorado, se puso de pie y dijo muy serio: «el burro no tiene fecha».

Nos moríamos de risa. Nadie había mentido. Cada uno perdió **un poquito**. Treinta poquitos.

Hasta que un día mi hermano, que hacía el número quince, no susurró nada. Escribió la frase en un papelito y se lo pasó al siguiente. El papel llegó al final como había salido de él. Doña Rosario dijo que eso era trampa.

Era trampa. Y es la idea de hoy. La memoria de una red es una fila de niños. Durante años nadie supo cómo evitar que al final llegara el burro. Hasta que a alguien se le ocurrió lo del papel.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De C1.3:** fuerza es masa por aceleración.
>
> **De C3.4 y C3.5:** una red multiplica, suma y dobla. Y aprende bajando la cuesta del error, que viaja hacia atrás multiplicándose.
>
> **De P6.4:** la mano adivinó el peso porque se acordaba del meneo.

---

## Parte 1 · El muro

Todas tus redes, hasta ayer, vivían en el instante. Les das unos números, contestan y se olvidan. Mañana, los mismos números, la misma respuesta. No tienen ayer.

En P6.4 le pusiste una memoria a la mano. Una línea, una suma. Y funcionó.

> **¿De qué está hecha una memoria? ¿Y por qué se borra?**

---

## Parte 2 · Una pregunta que no cabe en una foto

### 2.1 · La caja sobre hielo

Una caja sobre hielo. Alguien la empuja con fuerzas distintas, diez veces por segundo. Tú ves, ahora mismo, la fuerza (2 newtons) y la velocidad (0,6 metros por segundo). ¿Cuánto pesa?

No se puede saber.

No es que sea difícil. Una caja pesada que ya venía deprisa y una ligera recién empujada dan **la misma foto**. Hace falta ver cómo **cambia** la velocidad con el empujón. Dos miradas.

Con dos, Newton lo hace solo:

$$\text{masa} = \frac{\text{fuerza} \cdot \text{tiempo}}{\text{cambio de velocidad}}$$

A mano. Empujas con 2 newtons durante una décima de segundo, y la velocidad pasa de 0,5 a 0,7:

```text
2 · 0,1 / (0,7 − 0,5) = 0,2 / 0,2 = 1 kilo
```

*(El «Tu turno 1» es esa cuenta. El tiempo se llama `RATO` y vale 0,1. Los paréntesis de abajo, puestos.)*

### 2.2 · Los disparates

La fórmula es exacta. Y mira lo que sale con cinco cajas:

| Pesa de verdad | Con las miradas 1 y 2 | 2 y 3 | 3 y 4 | 4 y 5 |
|---|---|---|---|---|
| 1,0 kg | 0,8 | 0,9 | 0,9 | 0,6 |
| **4,3** kg | 3,8 | **1,0** | 2,6 | **6,3** |
| 0,3 kg | 0,1 | **−0,6** | 0,3 | 0,3 |
| 4,2 kg | 4,4 | 4,7 | 5,0 | 3,8 |
| 0,5 kg | 0,5 | 0,5 | 0,5 | 0,3 |

La de 4,3 sale unas veces de 1 y otras de 6. Y la de 300 gramos, una vez, pesa **menos de nada**.

La culpa no es de Newton. Es del **ojo**, que al medir la velocidad se equivoca un poquito. ¿Y tanto daño hace un poquito? Sí, porque **restas**. Dos velocidades casi iguales, menos una de otra, dan algo muy pequeño. Y el error, que antes ni se notaba, ahora es más grande que lo que buscas.

Es pesar una carta subiéndote a la báscula con ella y sin ella.

Con una pareja de miradas no basta. Hay que juntar **muchas**. Y para juntarlas hay que acordarse.

---

## Parte 3 · Una memoria de un número

### 3.1 · La más pequeña del mundo

Un número, que se guarda de un instante al siguiente. En cada instante pasan dos cosas. Se queda con una **parte** de lo que tenía. Y le suma lo que **llega**.

$$\text{memoria nueva} = \text{guarda} \cdot \text{memoria} + \text{llega}$$

Tenías 10, guardas la mitad, llegan 3: 0,5 · 10 + 3 = **8**.

*(El «Tu turno 2» es esa línea.)*

### 3.2 · La fila de niños

Ahora ponla en fila. En el instante 3 pasa algo: llega un 1. Después, nada, nunca más. ¿Qué queda, 26 niños más tarde?

| Cada niño pasa… | De aquel 1 queda |
|---|---|
| la mitad (0,5) | 0,00000001 |
| el 90 % (0,9) | 0,065 |
| todo (1) | 1 |
| un poco de más (1,1) | **11,9** |

![Lo que queda de un 1 según lo que pasa cada niño. Si pasa la mitad, se borra enseguida. Si pasa el 90 por ciento, poco a poco. Si pasa todo, se queda. Si pone un poco de más, se dispara](imagenes/C6.4_la_fila.png)

El que pasa la mitad lo ha olvidado en siete u ocho pasos. El que pasa nueve décimos guarda una sombra. Y el del 110 % es el cotilla del pueblo: cada vez que lo cuenta, le pone algo, y de un estornudo ha hecho una pulmonía.

Solo el 1 justo recuerda bien. Y ese tiene otro defecto. No olvida **nunca**, ni lo que ya no sirve.

### 3.3 · El aviso que no llega

Esto tuvo parado el invento durante años. Y no por lo que piensas.

Cuando la red aprende, el error viaja **hacia atrás** (la regla de la cadena de C3.5). Para saber que lo del primer instante importaba, el aviso tiene que volver hasta allí. Y en cada instante se multiplica por el mismo número. Es el teléfono, pero de vuelta.

Con 0,9 y 50 instantes: 0,9 multiplicado por sí mismo 50 veces. Sale 0,005. **Cinco milésimas** del aviso.

La red falla, y no tiene manera de saber por qué. Lo importante pasó al principio, y nadie se lo dice. Lo explicó un estudiante, Sepp Hochreiter, en su trabajo de fin de carrera, en 1991. Lo escribió en alemán y casi nadie se enteró. Yoshua Bengio y otros lo contaron en 1994. Tiene nombre: el **gradiente que se desvanece**.

> **Multiplicar muchas veces por el mismo número acaba en nada, o en una barbaridad.**

### 3.4 · Un respiro

> **Buen sitio para parar.** Hay cosas que no caben en una foto. Una memoria guarda una parte de lo que tenía y suma lo que llega. Si la parte no es 1, tarde o temprano se borra o estalla. Y al aprender pasa lo mismo, hacia atrás.

---

## Parte 4 · La puerta

### 4.1 · El papelito

¿Y si lo que guarda **no fuera siempre lo mismo**? Unas veces conviene conservar. Otras, borrar y escribir lo nuevo.

Eso es una **puerta**. Un número entre 0 y 1, que se decide en cada instante:

$$\text{memoria} = \text{puerta} \cdot \text{vieja} + (1 - \text{puerta}) \cdot \text{nueva}$$

Tenías un 5 y llega un 9:

```text
puerta 1:     1 · 5 + 0 · 9     = 5     se queda la vieja, intacta
puerta 0:     0 · 5 + 1 · 9     = 9     se cambia por la nueva
puerta 0,5:   0,5 · 5 + 0,5 · 9 = 7     mitad y mitad
```

*(El «Tu turno 3» es esa línea. El corrector prueba esas tres.)*

Con la puerta en 1, no se multiplica por nada. Es el papelito de mi hermano. Da igual que haya diez niños o mil.

### 4.2 · La luz

El cuaderno lo dibuja. Llegan cuarenta números, y solo importan los dos de cuando se enciende una luz. La puerta está en 1 todo el rato, y se pone en 0 cuando hay luz.

La memoria coge el primero. Y lo guarda **intacto** hasta que vuelve la luz. Entonces lo suelta y coge el otro.

### 4.3 · ¿Quién abre la puerta?

En el dibujo la abrimos nosotros. En la red, la abre **otra redecilla**. Mira lo que llega y lo que ya se recuerda, y decide un número entre 0 y 1. También se entrena, bajando la cuesta. Nadie le dice qué guardar. Lo descubre, porque guardar lo que importa baja el error.

Eso es una **GRU** (Kyunghyun Cho y otros, 2014). En vez de un número lleva, por ejemplo, 32, cada uno con su puerta. Su hermana mayor es la **LSTM**, de 1997, con tres puertas. ¿De quién? De Hochreiter, el estudiante, y de su profesor, Jürgen Schmidhuber. El que vio el problema trajo el arreglo.

Durante veinte años movieron los traductores y los dictados del móvil.

### 4.4 · ¿Y sin puerta?

La red de P6.4 no tenía puerta. Tenía una suma y una tangente. Y le fue bien. ¿Hace falta tanto, entonces?

Hice la prueba de la luz con las dos. La luz se enciende **al principio**, llega un número, y luego ruido y más ruido. Al final se pregunta: ¿qué número era? Si la red dice siempre lo de en medio, se equivoca en 0,5:

| La luz se encendió hace… | Suma y tangente | Puerta |
|---|---|---|
| 10 instantes | lo aprende: falla 0,02 | falla 0,01, en la mitad de tiempo |
| 20 | lo aprende: 0,02 | 0,01, en la mitad de tiempo |
| 30 | casi nunca: 0,50 | **1 de cada 3**: 0,01 |
| 50 | no: 0,50 | **no: 0,50** |

Pues vaya. La puerta gana. Pero a los 50 instantes se rinde también. ¿No habíamos dicho que con la puerta en 1 da igual que haya diez niños o mil?

Y da igual. El problema es otro. La puerta puede guardar para siempre. Pero alguien tiene que **aprender a cerrarla**. Y la red nace con todas las puertas a medio abrir. Con la puerta en 0,5, son niños que pasan la mitad. El aviso de «oye, lo importante era lo del principio» se borra por el camino, y nunca llega nadie a decirle que la cierre.

Así que probé una cosa. La misma GRU, la misma prueba, pero que **nazca** con las puertas casi cerradas. Es cambiar un número al empezar:

| La luz se encendió hace… | Puerta que nace casi cerrada |
|---|---|
| 30 instantes | 3 de 3, en 250 vueltas |
| 50 | 3 de 3, en 250 vueltas |
| **100** | **3 de 3**, en 250 vueltas |

Cien niños en fila, y el papelito llega intacto. A la primera.

No hacía falta un cerebro más grande. Hacía falta que, por defecto, **guardara**. Olvidar se aprende fácil. Recordar, no, porque para darte cuenta de que tenías que recordar… hay que acordarse.

---

## Parte 5 · Con memoria y sin memoria

### 5.1 · Las cajas, otra vez

Dos redes van a adivinar la masa de seis mil cajas. Las dos ven lo mismo, 20 miradas de fuerza y velocidad.

La **sin memoria** contesta en cada instante con lo que ve en ese instante. La **con memoria** lleva una GRU de 32 números.

*(El «Tu turno 4» es la línea que hace que exista el tiempo: `memoria = celda(ve[:, instante], memoria)`. Mira que `memoria` está a los **dos** lados del igual. A la derecha, la vieja. A la izquierda, la nueva. Es el niño que escucha y susurra.)*

![Lo que se equivoca cada red en la masa, según las miradas que lleva. Con una mirada fallan igual, más del doble. La que tiene memoria baja a un 18 por ciento con cinco miradas. La que no, se queda en un 80. La cuenta de Newton con todas las miradas va por debajo de las dos](imagenes/C6.4_las_cajas.png)

Mira la **primera** mirada. Las dos fallan igual, más del doble. No es torpeza. En una foto no está la masa, y ni la mejor memoria del mundo se acuerda de lo que no ha pasado.

Con dos miradas, la que se acuerda ya falla la mitad. Con cinco, un 18 por ciento. Al final, un 12. La otra se queda en 81.

¿Y por qué mejora un poco la que no se acuerda? Tiene su gracia. Al cabo de un rato, las cajas ligeras suelen ir más deprisa. «Va muy deprisa» es una pista. Una pista, no una medida.

### 5.2 · ¿Y Newton?

Me quedé con una duda que el cuaderno no resuelve. La red se equivoca poco. ¿Comparado con qué? Aquí tenemos **la fórmula**. Hay una manera buena de juntar todas las miradas con papel y lápiz: buscar la única masa que explica lo mejor posible todos los cambios de velocidad a la vez. Son los mínimos cuadrados de C4.2.

Es la azul del dibujo. Con dos miradas falla un 34 por ciento, y la red, un 66. Con cinco, un 11, y la red, un 18. Al final, **5** contra **12**.

Newton le gana de principio a fin. Con una sola multiplicación, sin entrenar, y sin haber visto seis mil cajas.

No es una mala noticia. Es la medida justa de la red. Sin saber nada de física, ha llegado a la mitad de camino de lo mejor que se puede hacer. Y lo ha hecho **sola**. Donde haya fórmula, usa la fórmula. La red es para donde no la hay. Para tu mano de P6.4, con dieciséis motores que ceden y un cubo que se escurre, Newton no tiene ni para empezar.

> **La memoria no es para saber lo que pasó. Es para saber lo que hay y no se ve.**

---

## Parte 6 · ¿Qué hay escrito ahí dentro?

Son 32 números que nadie ha explicado. Preguntamos como en C3.10, con una **sonda**. Si la masa se puede leer de la memoria con una simple suma, es que está ahí escrita.

| Tras… | La sonda y la masa van juntas |
|---|---|
| 1 mirada | −0,03 (nada) |
| 2 miradas | 0,81 |
| 5 miradas | 0,98 |
| 20 miradas | 0,99 |

En la primera mirada, la masa no está. No puede estar: no cabe en una foto. En la segunda, casi. En la quinta, ya.

Nadie le ha dicho que guarde la masa en ningún sitio. Se le ha pedido que conteste bien. Y para contestar bien, ha tenido que **apuntársela**.

El cuaderno dibuja la memoria de tres cajas. Cada fila es uno de los 32 números, y los de arriba son los que más cuentan en la sonda. En la caja ligera se van tiñendo, y ahí se quedan. En la pesada, pálidos. Las filas de abajo parpadean. Esas llevan otras cosas, como el último empujón.

---

## Parte 7 · ¿Y la cámara?

La cámara es el instante. Una foto es una foto. Todo lo que tenga que ver con **antes** (si va o viene, si pesa, si resbala, si alguien lo empujó) no está en ella.

Está entre dos. Por eso el ojo de la mano, él solo, nunca sabrá si la caja va vacía. Le hace falta alguien detrás que se acuerde.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Darle memoria a todo | Tarda más y aprende más despacio | Solo si lo que hace falta no se ve en una foto |
| Olvidarse de borrarla al empezar | El cubo nuevo «pesa» lo que el anterior | Memoria a cero en cada intento |
| Pegar las tres últimas fotos y llamarlo memoria | A veces basta, y es más sencillo. Pero lo de hace cuatro se perdió | Pruébalo primero: es la tontería con la que hay que comparar |
| Quitarle el tope a la cuesta | Un día el error estalla (el cotilla del 110 %) | `clip_grad_norm_` |

Dos de esos los he medido. Están en la carta de P6.4, en la Parte 4.

---

## Parte 9 · Lo que está simplificado

**Hielo.** Sin roce, la cuenta de Newton es exacta. Con la mano de verdad no hay fórmula. Por eso se entrena.

**Hay otra manera de tener memoria.** Guardar **todas** las miradas, y decidir a cuáles hacer caso. En vez de la fila de niños, la frase escrita en la pared, y que cada uno mire lo que necesite. Se llama **atención**, y es el tema 10.4.

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `nn.GRUCell(2, 32)` | Una celda: entran 2 números y recuerda 32 |
| `torch.stack(todas, dim=1)` | Junta las memorias de todos los instantes en una tabla |
| `meta[unas, None].expand(-1, 20)` | La misma respuesta, repetida para las 20 miradas |
| `0.2 * 25 ** azar.random(...)` | Un sorteo por multiplicaciones, de 0,2 a 5 (C6.3) |

| Qué ves | Qué pasa |
|---|---|
| Las dos redes salen iguales | La línea del «Tu turno 4» no le pasa la memoria a la celda |
| La puerta hace lo contrario | Has cambiado vieja por nueva. Con 1, se queda la **vieja** |
| Tarda | Son dos entrenamientos. Un par de minutos |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Red recurrente | La que recibe lo que llega **y** lo que recordaba. *RNN* |
| Puerta | Un número de 0 a 1 que decide cuánto se conserva |
| GRU, LSTM | Las dos recurrentes con puertas más usadas |
| Gradiente que se desvanece | Cuando el aviso del error se borra al viajar hacia atrás en el tiempo |

La memoria vuelve en 6.7, y en el vaso de agua de 7.4. Y en 6.8 se la quitarás a una mano que ya la tiene, para ver qué deja de saber.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Una pregunta que no cabe en una foto | Partes 1 y 2 |
| 3. Una memoria de un número | Parte 3 |
| 4. La puerta | Parte 4 |
| 5. Con memoria y sin memoria | Parte 5 |
| 6. ¿Y qué hay escrito ahí dentro? | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 8 y 9 |
| 9 y 10. Por dentro y palabras | Partes 10 y 11 |

Dos horas, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: treinta niños en fila, un día de lluvia, y el número quince pasando un papelito.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** En P6.5 vamos a por lo mismo, pero a lo bestia: miles de manos a la vez. Si hoy algo se te resiste, será la puerta. Coge dos vasos, uno con agua y otro vacío. La puerta es cuánta agua vieja dejas en el vaso antes de echar la nueva. Con la puerta en 1 no la tocas. Con la puerta en 0, la tiras entera.
