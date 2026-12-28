# Carta del cuaderno C3.11

## Un recado por veinte bocas

*Para leer antes de abrir `C3.11_por_que_se_atasca.ipynb`. Va después de la carta de P3.11. Con esta se cierra la etapa 3.*

---

Querido nieto:

En las fiestas del pueblo jugábamos a una cosa. Nos sentábamos veinte en un banco largo. Al primero le decían algo al oído, él se lo decía al segundo, el segundo al tercero… y el último lo gritaba en alto.

Entraba «el alcalde ha perdido el sombrero». Y salía, qué sé yo, «el sábado hay cordero».

Pero lo que yo recuerdo no es el disparate. Es el **volumen**. Había años en que cada uno lo decía un poquito más bajo que el anterior, para que no se oyera, y al llegar al número quince ya nadie movía los labios. Y otros en que cada uno, por si acaso, lo decía un poco más fuerte, y el último daba un berrido que asustaba a las gallinas.

Solo funcionaba si cada uno lo pasaba **igual de fuerte** que le había llegado. Ni más, ni menos.

Durante treinta años, los que hacían redes neuronales se pelearon con eso mismo. Y no sabían qué era.

En P3.11 reconociste cinco averías por su cara. Hoy vas a ver lo que hay debajo, para no tener que aprenderte de memoria ni un número.

La carta se lee en una hora escasa. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P3.11:** las cinco enfermedades, y el tamaño del paso.
>
> **De C3.4:** la culpa va hacia atrás, multiplicándose por lo que hay en el camino. Donde el codo es plano, por cero.
>
> **De C3.3:** cuenco redondo y cañón estrecho.
>
> **De C2.5:** la suma de *n* cosas al azar crece como la raíz de *n*.

---

## Parte 1 · Elegir el paso sin adivinar

¿Es bueno un paso de 0,005? Nadie lo sabe antes de probar. Ni tú, ni yo, ni el que escribió la biblioteca. El truco está en **cómo** se prueba.

Imagina que buscas en la radio una emisora, y no sabes ni en qué banda está. ¿Vas de 98,1 a 98,2 y a 98,3? Te dan las uvas. Primero, saltos grandes, y cuando oyes algo, afinas.

Los pasos se prueban **multiplicando**. Cada prueba, el triple que la anterior: 0,0001, 0,0003, 0,001, 0,003… Con diez pruebas vas de unas cienmilésimas hasta uno entero:

![A la izquierda, el error según el paso: un valle ancho entre 0,003 y 0,03. A la derecha, las neuronas mudas: casi ninguna hasta 0,03, y a partir de ahí se disparan](imagenes/C3.11_el_valle_de_los_pasos.png)

| Paso | 0,00003 | 0,0001 | 0,0003 | 0,001 | 0,003 | 0,01 | 0,03 | 0,1 | 0,3 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|
| Error, mm | 36,5 | 29,4 | 11,8 | 3,6 | 1,8 | 1,2 | **1,1** | 3,9 | 14,3 | 21,0 |
| Mudas, % | 0 | 0 | 0 | 2 | 2 | 3 | 8 | **48** | 73 | 89 |

Un **valle ancho**. Por el centro, varios valen. No hay un número mágico, y quien te diga que sí, te vende algo.

A la izquierda, no le ha dado tiempo. A la derecha se descontrola. Y mira la gráfica de al lado: **mata neuronas**. El campeón, el 0,03, ya ha matado al 8 %. Está asomado al precipicio.

*(El «Tu turno 1» es devolver el paso que dio menos error. `np.argmin` da la **posición**, y tú quieres el **paso** que hay en ella. La trampa de siempre, y espero que ya te dé la risa.)*

Todo esto es con treinta épocas. ¿Y si le dejas doscientas? Lo he probado. El de 0,001 baja a 1,3. Y el de **0,003 baja a 0,7**, y le gana al campeón. El mejor paso depende del rato que tengas. Regla de taller: *prueba por saltos, y quédate un poco a la izquierda del precipicio*.

---

## Parte 2 · Un pozo sin escalera

### 2.1 · La puerta de la culpa

Cuando la culpa viaja hacia atrás y se encuentra un codo, pasa por una puerta. Si la neurona estaba encendida, la puerta está abierta, y la culpa pasa entera: por 1. Si estaba apagada, cerrada: por 0. Y cualquier cosa por cero es cero.

```text
     lo que sumó         −3      2     −0,1     5
     deja pasar           0      1      0       1
```

*(El «Tu turno 2» es esa puerta: una comparación, y convertir los síes en unos.)*

Fíjate en el −0,1. Casi habla. Le ha faltado un suspiro. Da igual: cero. El codo no entiende de «casi».

Ahora coge una neurona y ve bajándole el **sesgo**. Quinientas posturas:

| Sesgo | Le llega culpa en |
|---|---|
| 0 | el 53 % de los ejemplos |
| −1 | el 16 % |
| −2 | el 2 % |
| −4 | **ninguno** |
| −12 | ninguno |

Con −4 ya está perdida. No le llega culpa, así que sus mandos no cambian. Y como no cambian, sigue sin llegarle culpa. Y así para siempre. No es que esté triste. Es que está en el fondo de un **pozo sin escalera**.

¿Y quién la empuja? Un **paso largo**. De un salto, el sesgo se va tan abajo que ya no vuelve. Por eso en la gráfica de antes las mudas aparecen con los pasos grandes. Una avería fabrica la otra.

### 2.2 · Una rendija

Hay un remedio que usan muchas redes modernas, y es de una sencillez que da envidia. ¿Que el problema es que la parte plana es plana del todo? Pues que no lo sea. Se le pone una cuestecita **mínima**, del 1 %. Casi plana. Pero no plana:

![A la izquierda, el codo de siempre y otro con una pequeña cuesta en la parte negativa. A la derecha, una red nacida muda: con el codo normal el error no baja de 36; con la rendija, baja a 8 y sigue](imagenes/C3.11_la_rendija.png)

El cuaderno lo cuenta. Yo quise verlo. Cogí a la muda de ayer, la que no se curaba ni en doscientas épocas, y le cambié el codo por uno con rendija:

| Tras… épocas | 10 | 40 | 200 |
|---|---|---|---|
| Con el codo de siempre | 36,2 mm | 36,2 | **36,2** |
| Con una rendija del 1 % | 31,2 | 7,9 | **4,0** |

**Ha resucitado.** No está fina, le queda secuela. Pero ha salido del pozo. Con una rendija por la que entraba un uno por ciento de la culpa.

A veces a la gente también le basta con eso.

> **Neurona que no habla en ningún ejemplo, neurona que no aprende.**

---

## Parte 3 · Un respiro

> **Buen sitio para parar.** El paso se busca multiplicando, y se elige a la izquierda del precipicio. Los pasos largos tiran neuronas a un pozo. Y una rendija del uno por ciento es una escalera.

---

## Parte 4 · El recado

### 4.1 · Veinte capas

Tu red tiene una capa escondida. Las que mueven robots humanoides tienen decenas. Durante años, nadie conseguía entrenar redes así de hondas. Se quedaban ahí, mustias.

Haz la cuenta del banco de las fiestas. Si cada capa deja la señal en la **mitad**, ¿qué queda tras veinte?

```text
     una capa        1/2
     diez            1 / 1 024              una milésima
     veinte          1 / 1 048 576          una millonésima
```

Y si cada una la **dobla**, un millón de veces mayor. Un berrido. Solo funciona si cada capa la pasa **más o menos igual**.

¿Y de qué depende? De los pesos con que **nace** la red.

### 4.2 · De dónde sale la receta

Una neurona suma lo que le llega por 64 cables, cada uno por un peso al azar. ¿Cómo de grande es esa suma? Lo sabes de C2.5, de los borrachos y del tablero de clavos: unas tiran para un lado y otras para otro, y la suma no crece 64 veces, sino como la **raíz**: 8. Así que, para que salga igual que entró, hay que dividir entre 8. *Entre la raíz de las entradas.*

Y luego viene el codo, que tira la **mitad** de lo que hay, la negativa. Hay que compensarlo: por 2, dentro de la raíz. Las dos cosas juntas:

$$
\text{pesos al nacer} = \text{números al azar} \times \sqrt{\frac{2}{\text{entradas}}}
$$

Con 200 entradas: 2 entre 200, 0,01. La raíz, **0,1**. Con 64, 0,18. Cuantos más hablan a la vez, más bajito tiene que hablar cada uno.

*(El «Tu turno 3» es escribirla. Los números al azar ya te los dan hechos con `azar.normal(size=…)`. Cuidado con qué va debajo del 2: las que **entran**, y no las que salen.)*

### 4.3 · Verlo

Una señal que pasa por veinte capas, con cuatro arranques distintos:

![El tamaño de la señal en cada capa. Con la receta va plana. Con un tercio se hunde hasta una milmillonésima. Con vez y media sube a varios miles](imagenes/C3.11_la_senal_que_se_apaga.png)

| Naciendo con… | Tras 20 capas queda |
|---|---|
| un tercio de la receta | 0,0000000005 |
| siete décimas | 0,0005 |
| **la receta** | **0,6** |
| algo más de vez y media | 7 500 |

Siete décimas no parece ningún disparate, ¿verdad? «Un poquito más bajo.» Pues se queda en media milésima. Y con vez y media, siete mil quinientos. **Los errores pequeños, repetidos, son enormes.** Es el interés compuesto de C1.5.

Y ahora lo peor. La **culpa**, al volver hacia atrás, pasa por las mismas multiplicaciones. Si la señal se apaga a la ida, la culpa se apaga a la vuelta. A las primeras capas no les llega ni una noticia. Están despiertas, dispuestas a aprender, y nadie les dice nada.

Esa raíz cuadrada se publicó en **2015**. Fue una de las llaves que abrieron las redes profundas. Una raíz y un dos.

### 4.4 · ¿Y se nota al entrenar?

El cuaderno lo prueba con la red de P3.5, con **doce** capas:

| | Falla |
|---|---|
| Doce capas, un tercio de la receta | 10,7 mm |
| Doce capas, la receta | **4,1** |
| Una sola capa, un tercio de la receta | 4,1 |

Más del doble. Y eso que Adam ayuda a recuperarse. ¿Y cuanto más honda, peor? He probado con seis y con veinte. Con **seis** no se nota: 2,8 y 3,3. Con **veinte**, 15,0 frente a 4,9. Y naciendo con vez y media, doce capas fallan 55 milímetros. **Peor que decir siempre la media.** El berrido es más dañino que el susurro.

Y mira la última fila de la tabla. Para una tarea tan sencilla, doce capas no mejoran a **una**. Más hondo no siempre es mejor. Hay quien pone doce capas como quien pone doce cerraduras en la puerta del gallinero.

---

## Parte 5 · Lo estrecho que es el valle

¿Cuánto daño hace no normalizar? En C3.3 lo viste con dibujos: un cuenco se baja en línea recta, y un cañón, a trompicones. Vamos a ponerle un número.

Lo **estrecho** que es un valle es lo cerrada que es la cuesta en la peor dirección, entre lo cerrada que es en la más suave. En un cuenco redondo son iguales: **1**. NumPy te da la lista con `np.linalg.eigvalsh`, ordenada de menos a más.

*(El «Tu turno 4» es la última entre la primera. Una división.)*

| | Estrechez |
|---|---|
| Con los grados tal cual | **48 465** |
| Puestos en desviaciones | **1,3** |

De un cañón a un cuenco casi redondo. **Con una resta y una división.**

¿Y eso cuánto es en pasos? El cuaderno dice que los pasos crecen con la estrechez. Lo he contado, con la bajada sencilla de P3.3, sin Adam, y dándole el mejor paso a cada una. Para quitarse el 99 % del error:

| | Pasos |
|---|---|
| Con los grados tal cual | **114 070** |
| Puestos en desviaciones | **36** |

Ciento catorce mil contra treinta y seis. La misma red, los mismos datos. Es el mejor negocio de todo el aprendizaje automático, y se hace en una línea.

---

## Parte 6 · La lista del ingeniero

Antes de culpar a la idea, se descarta la avería. Este es el orden, de lo más barato a lo más caro. Cópialo y pégalo en la pared:

| | Qué se mira | Cuánto cuesta |
|---|---|---|
| 1 | Una foto y su etiqueta, con tus ojos. ¿Están bien emparejadas? | Un minuto |
| 2 | ¿Están los datos en desviaciones? | Un minuto |
| 3 | ¿Puede la red **memorizar** diez ejemplos? Si no puede, hay un error en el código | Segundos |
| 4 | El paso, por saltos | Minutos |
| 5 | Mudas y tamaño del paso | Minutos |
| 6 | Las dos curvas: ¿memoriza? | Lo que tarde en entrenar |
| 7 | Recoger más datos | **Días** |

El número **3** es el más útil de todos, y casi nadie lo hace. Aquí memorizar es **bueno**. Le das diez ejemplos a una red de 515 mandos. Tiene sitio de sobra. Si no se los aprende enteros, es que hay algo roto en el código: ni el paso, ni los datos, ni la luna. En la prueba del cuaderno los clava: 0,00.

Y el número **1**, el sexto paciente de ayer. Con las etiquetas desemparejadas falla 34,2 en los suyos y 38,2 en los nuevos. Decir siempre la media, 36,2. Parece una red que «no puede». Y lo que está mal son **los datos**.

No creas que hace falta un gamberro que baraje. Una mano robot entrena con fotos de su cámara y ángulos de sus motores. La cámara va una décima de segundo retrasada. Cada foto lleva pegado el ángulo de **un poco después**. Pasa justo esto, en pequeño, y no avisa nadie. Por eso el paso 1 es mirar. Con los ojos. Una foto y su etiqueta.

---

## Parte 7 · Los tropiezos de siempre

| El error | Qué pasa | Cómo es |
|---|---|---|
| Cambiar tres ajustes a la vez | Si mejora, no sabes por qué. Y si empeora, tampoco | De uno en uno |
| Probar pasos parecidos: 0,004, 0,005, 0,006 | No aprendes nada | Por saltos, el triple cada vez |
| Normalizar los datos nuevos con **su** media | La red recibe otra cosa. Es cambiarle la regla al que mide | Siempre con la media de entrenar |
| Iniciar todos los pesos a cero | Todas las neuronas son iguales, y lo serán siempre. Lo vimos en P3.4 | Al azar, con la receta |
| Culpar a la red sin mirar los datos | Días perdidos | La lista, en orden |

---

## Parte 8 · Lo que está simplificado

- **La receta de la raíz** supone que cada neurona va a su aire. Al entrenar dejan de hacerlo. Por eso las redes grandes añaden capas que **vuelven a normalizar** la señal por el camino, y atajos que se saltan capas: uno del banco que se levanta y le dice el recado directamente al de cinco puestos más allá.
- **Adam** ya corrige parte de la escala por su cuenta. Con la bajada sencilla de P3.3, no normalizar es muchísimo peor. Ya has visto cuánto.
- **El paso bueno cambia** durante el entrenamiento. Lo normal es empezar largo y acabar corto, como en P3.8.

---

## Parte 9 · Por dentro: el código

De consulta. Los bloques anteriores son los de P3.11. Lo nuevo está en el bloque U.

| Orden | Qué hace |
|---|---|
| `entrenar(**ajustes)` | La de P3.11 |
| `entrenar_profunda(capas, fuerza)` | Una red con tantas capas como quieras, naciendo con pesos más o menos grandes |

| En las celdas | Qué es |
|---|---|
| `3e-5` | 0,00003 |
| `np.linalg.eigvalsh(M)` | Los *valores propios*: lo cerrada que es la cuesta en cada dirección |
| `np.hstack([x, unos])` | Pega una columna de unos |
| `f"{numero:.1e}"` | Escribe el número con su potencia de diez: `2,1e-07` es 0,00000021 |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Barrido de ajustes | Probar varios valores en orden, por saltos |
| Señal que se apaga o explota | Que se encoge o crece en cada capa, hasta no servir. El recado |
| Arranque de He | Los pesos al nacer con la receta de la raíz de 2 entre las entradas |
| Número de condición | Lo estrecho que es el valle |

---

## Parte 11 · Echa la vista atrás

Has terminado la etapa 3. Siéntate un momento.

¿Te acuerdas de cómo empezó? Había dos manos en la foto, y la nuestra no sabía **cuál era la suya**. Movía los dedos y miraba.

Ahora se **reconoce**. Se **predice**, con una red que has construido tú, codo a codo. Se **explica**, con la geometría. **Llega** a donde quiere, hasta sin saber nada de sí misma, solo mirándose. Se **ve** sin pegatinas, porque su cuerpo enseñó a sus ojos. **Nota** que le han cambiado un hueso, lo encuentra y se corrige. Y tú sabes **abrirle la cabeza**, y **curarla**.

Y mira lo que has aprendido tú por el camino. La cuesta y la culpa. Los codos. PyTorch. Vectores y matrices. Los mínimos cuadrados. Convoluciones. Dudas, controles y diagnósticos. Eso no es «saber un poco de redes». Hay gente que cobra por saber eso, y no sabe por qué funciona. Tú sí.

Yo empecé a escribirte estas cartas pensando que te ayudaba. Ya no estoy tan seguro de quién ayuda a quién.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y elegir el paso | Recuadro y Parte 1 |
| 3. Por qué no resucitan | Partes 2 y 3 |
| 4. La señal que se apaga | Parte 4 |
| 5. La escala, en un número | Parte 5 |
| 6. La lista del ingeniero | Parte 6 |
| 7 y 8. Errores típicos y simplificado | Partes 7 y 8 |
| 9 y 10. Por dentro y palabras | Partes 9 y 10 |
| Has terminado la etapa 3 | Parte 11 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: veinte críos en un banco, una noche de fiestas. El recado va de oreja a oreja. Ni más fuerte, ni más flojo.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hasta aquí la mano ha vivido en un mundo vacío. Se mira, se mueve, se conoce. Y no ha tocado **nada**. En la etapa 4 le ponemos piel. En la carta de P4.1 hace de camarero: sostiene una bandeja con los ojos cerrados, y descubre algo que los ojos no le habían contado nunca. Cuánto **pesan** las cosas. Tómate un descanso antes. Una semana, si hace falta. Te lo has ganado, y las cosas aprendidas también necesitan dormir.
