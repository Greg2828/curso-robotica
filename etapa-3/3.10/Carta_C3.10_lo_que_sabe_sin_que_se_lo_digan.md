# Carta del cuaderno C3.10

## Caras en las nubes

*Para leer antes de abrir `C3.10_lo_que_sabe_sin_que_se_lo_digan.ipynb`. Va después de la carta de P3.10.*

---

Querido nieto:

En verano, después de comer, tu madre y yo nos tumbábamos en la era a mirar las nubes. «Un caballo.» «Un señor con bigote.» «¡Un barco!» Siempre salía algo.

Un día me retó: «Papá, busca una cafetera». Y me puse. Tardé un rato, pero la encontré. Con su asa y todo. Entonces dijo: «Pues ahora un paraguas». Y también.

Cuando el cielo está lleno de nubes, **encuentras lo que vayas a buscar**. Y no es que la cafetera estuviera allí. La cafetera la llevaba yo.

En la carta de ayer leíamos en la cabeza de una red algo que nadie le había enseñado. Era verdad, y lo comprobamos. Hoy vas a ver por qué ahí dentro hay **estructura**, y no una sopa de números. Y al final, cuándo lo que ves son caras en las nubes.

La carta se lee en una hora escasa. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P3.10:** activaciones, sondas y controles.
>
> **De P3.7:** la tabla de efectos. Cuánto mueve la yema cada motor, por grado.
>
> **De C3.4:** con codos se dibuja cualquier cosa. El folio arrugado.
>
> **De C3.7:** `svd` ordena las direcciones, de la que más hace a la que menos.

---

## Parte 1 · Un balón de trocitos planos

### 1.1 · Encendida o apagada

Un balón de fútbol parece redondo. Acércate. Está hecho de piezas de cuero **planas**, cosidas unas con otras. La curva está en las costuras.

Una red con codos es igual. Cada neurona solo puede estar de dos maneras: **encendida**, si lo que suma es mayor que cero, o **apagada**. Mientras ninguna cambie de estado, la red entera es una cuenta de multiplicar y sumar. Nada más. Algo **plano**, como una pieza del balón. Y en cuanto una se enciende o se apaga, se cruza una costura, y la hoja se **dobla**.

*(El «Tu turno 1» es una comparación: la suma, ¿es mayor que cero? Sale una tabla de verdaderos y falsos. La máscara de los primeros cuadernos, la de los que levantan la mano en el estadio.)*

### 1.2 · Contar las piezas

¿Cuántas piezas usa la red para describir un dedo? Con 16 neuronas, cada una encendida o apagada, podría haber 2 × 2 × 2… dieciséis veces: **65 536** combinaciones.

| En las 500 posturas | |
|---|---|
| Combinaciones distintas que salen | **107** |
| La más usada, sirve para | 25 posturas |
| Las que se usan una sola vez | 40 |
| Neuronas encendidas, de media | 9 de 16 |

Unas cien baldosas planas, y entre todas cubren la concha que dibuja la yema. (Le di después doscientas mil posturas, por ver si aparecían más. Aparecieron: 400. De sesenta y cinco mil.)

Y se pueden **ver**. Movemos solo dos motores, el nudillo y el medio, y pintamos de un color cada baldosa:

![Un mapa de polígonos de colores separados por rayas rectas, como una vidriera](imagenes/C3.10_el_poliedro.png)

Una vidriera. **Cada raya es el codo de una neurona.** A un lado está encendida, y al otro, apagada. Y fíjate en que todas las rayas son rectas: porque lo que hace cada neurona, antes del codo, es una recta.

Ahí tienes la red entera. Sin metáforas.

---

## Parte 2 · La tabla escondida

### 2.1 · Lo que dice una cuenta plana

Quédate dentro de una baldosa, sin salirte. Ahí la red es una cuenta plana. ¿Y qué dice una cuenta plana? *«Por cada grado de este motor, la yema se mueve tanto.»*

¡Pero eso es **la tabla de efectos**! La de la grúa. La del jacobiano. La que medimos tocando cada palanca.

¿Y se puede sacar de dentro? Multiplicando. Las neuronas apagadas no pintan nada, así que se tachan. Las encendidas pasan lo que oyen, que es *W*, a la salida, que es *V*:

$$
\text{tabla} = (V \text{ sin las apagadas}) \; W
$$

A mano, con dos neuronas, y solo la primera encendida. *V* es `[1, 2]`, y *W*, `[[3, 0], [5, 1]]`:

```text
     V, tachando la apagada:     [ 1 , 0 ]
     por W:                       1 × [3, 0]  +  0 × [5, 1]    =   [ 3 , 0 ]
```

La segunda neurona, con sus pesos tan grandes, no ha dejado ni rastro. Estaba callada.

*(El «Tu turno 2» es eso: `V * quien` tacha las columnas de las apagadas, y luego `@ W`. Con el asterisco se tacha, y con la arroba se pasa. Si los cambias, sale otra cosa y no avisa.)*

### 2.2 · Nadie se la enseñó

Aquí las tienes, en una postura cualquiera. En milímetros por grado:

| La red | nudillo | lado | medio | punta | | La geometría | nudillo | lado | medio | punta |
|---|---|---|---|---|---|---|---|---|---|---|
| delante | −1,85 | −0,39 | −1,28 | −0,60 | | delante | −1,86 | −0,01 | −1,19 | −0,58 |
| lado | 0,02 | 1,07 | 0,04 | 0,03 | | lado | 0,00 | 1,17 | 0,00 | 0,00 |
| arriba | 0,95 | 0,48 | 0,35 | 0,08 | | arriba | 0,73 | −0,01 | 0,09 | −0,07 |

No son idénticas. Pero las grandes están en su sitio, y con su signo. Y a la red **jamás** le hemos hablado de esa tabla. Solo vio posturas sueltas: con estas órdenes, la yema acabó aquí. Con estas otras, allí.

Para acertar **dónde** está la yema ha tenido que aprender **cómo se mueve**. Es la derivada. Y no se la ha enseñado nadie. Por eso en P3.7 podías buscar con la red en vez de con el plano.

> **Quien predice bien una cosa acaba sabiendo cómo cambia. Lo uno trae lo otro.**

### 2.3 · Un control más duro

El cuaderno mide cuánto se parecen las dos tablas, con el coseno, en 200 posturas nuevas:

| | Parecido con la geometría |
|---|---|
| La red entrenada | **0,98** |
| La red recién nacida | −0,01 |

De cero a casi uno. Precioso. Y entonces me acordé del sobrino del zahorí. ¿Y si las tablas de un dedo se parecen **todas** entre sí? Hice un control más duro: una sola tabla, la de una postura de en medio, usada para todas las demás. Sin red ni nada.

| | Parecido | Se equivoca en |
|---|---|---|
| La red entrenada | 0,98 | un 19 % |
| Una tabla **fija**, siempre la misma | **0,92** | un 37 % |

¿Ves? El 0,98 impresiona mucho menos al lado de un 0,92 que se consigue sin hacer nada. ¿Se cae el resultado? No: la red se equivoca **la mitad**. Sabe de verdad que la tabla cambia con la postura. Pero lo que sabe es un «la mitad», y no un «0,98».

Un control flojo hace que todo parezca un milagro.

---

## Parte 3 · Un respiro

> **Buen sitio para parar.** La red es un balón de piezas planas, y las costuras son los codos. En cada pieza lleva escondida la tabla de efectos. Y un parecido de 0,98 no dice nada hasta que no lo comparas con algo.

---

## Parte 4 · Dieciséis que son cuatro

### 4.1 · Muchas voces, pocas ideas

Dieciséis neuronas son dieciséis números por postura. ¿Son dieciséis **cosas distintas**?

No puede ser. A la red solo le entran cuatro. Es como una reunión de vecinos: hablan dieciséis, y al final hay cuatro opiniones. Los demás dicen lo mismo con otras palabras.

¿Cuáles son las cuatro? `np.linalg.svd` busca las **direcciones** en que más varían las activaciones, y las ordena de más a menos. A cada una le pone un número. Y el **cuadrado** de ese número dice cuánta variación recoge.

A mano, con tres direcciones que valen 3, 4 y 0:

```text
     al cuadrado:        9     16     0          en total, 25
     la primera sola:    9 / 25  =  0,36
     las dos primeras:   25 / 25 =  1            la tercera sobra
```

*(El «Tu turno 3» es esa división: los cuadrados de las primeras, entre los cuadrados de todas.)*

![Barras con lo que recoge cada dirección. Las cuatro primeras, 93 por ciento entre todas; las doce restantes, casi nada](imagenes/C3.10_cuatro_direcciones.png)

Con una dirección se recoge el 42 %. Con dos, el 67. Con tres, el 87. Con **cuatro**, el 93. Los cuatro motores. Lo que queda, ese 7 %, es lo que añaden los codos: las costuras del balón.

Se llama **análisis de componentes principales**, y sirve para resumir cualquier montaña de números. Lo usan los que estudian el ADN, los que miran la bolsa y los que recomiendan canciones.

### 4.2 · El mapa que se ha hecho

Con las dos direcciones más importantes puedes hacer un dibujo. Cada postura, un punto. Si dos puntos están cerca, es que **para la red** esas dos posturas se parecen. Y los colores dicen dónde estaba la yema de verdad:

![Dos nubes de puntos iguales con colores distintos. A la izquierda los colores van en orden, de amarillo a morado. A la derecha están bastante mezclados](imagenes/C3.10_el_mapa.png)

A la izquierda, los colores van **en orden**, de un extremo al otro. La red ha colocado las posturas según dónde queda la yema. Nadie le dijo que ordenara nada. **Es un mapa.**

A la derecha el orden casi no se ve. ¿Es que no sabe nada del lado? Sí lo sabe. Es que el movimiento de lado va en **otra** dirección, y este dibujo solo enseña dos. Es la sombra de una mesa en la pared. Un mapa plano siempre deja algo fuera. Cuando alguien te enseñe una nube de puntos de estas y te diga «mira, no hay orden», pregúntale qué dos direcciones ha elegido.

---

## Parte 5 · La sonda que encuentra lo que sea

### 5.1 · Más nubes

En P3.10 usamos una red **estrecha**, y a propósito. ¿Qué pasa con una ancha? Leamos la articulación de la punta en redes de 8 a 256 neuronas. Entrenadas, y recién nacidas:

![Error de la sonda según el número de neuronas. Leyendo la entrenada baja de 3 a menos de 1 milímetro. Leyendo la recién nacida empieza en 14 y acaba casi igual que la entrenada](imagenes/C3.10_la_sonda_que_encuentra_lo_que_sea.png)

| Neuronas | Leyendo la entrenada | Leyendo la **recién nacida** | Mérito de aprender |
|---|---|---|---|
| 8 | 2,9 mm | 14,3 | **11,4** |
| 16 | 1,4 | 6,0 | 4,6 |
| 64 | 0,7 | 1,4 | 0,7 |
| 256 | 0,6 | **0,8** | 0,2 |

Mira la última fila. Con 256 neuronas puestas **al azar**, que no han aprendido nada en su vida, se lee la articulación con 0,8 milímetros de error. Casi igual que en la entrenada.

¿Cómo es posible? Son 256 mezclas distintas de las cuatro órdenes, cada una con su codo en un sitio. Es un cielo lleno de nubes. Entre tantas, alguna combinación sirve para casi todo. **La cafetera la lleva la sonda.**

Si solo hubieras mirado una red ancha y entrenada, habrías anunciado un descubrimiento que no existe.

*(El «Tu turno 4» es una resta: lo que falla en la recién nacida menos lo que falla en la entrenada. Una resta de primaria, y es lo que separa un hallazgo de una metedura de pata.)*

### 5.2 · Hasta con mentiras

¿Quieres verlo llevado al extremo? Cogí esa red de 256 neuronas sin entrenar. Le di a la sonda 100 posturas con las respuestas **barajadas**: a cada postura, el sitio de otra. No hay nada que aprender ahí. Nada.

| | Falla |
|---|---|
| En esas 100 posturas | **0,0006 mm** |
| En 200 posturas nuevas | 41 mm |
| Decir siempre la media | 28 mm |

**Seis diezmilésimas de milímetro.** Leyendo mentiras. Una sonda con 257 mandos y 100 ejemplos se aprende lo que le eches, como el chico de la errata. Y fuera de ahí es peor que no decir nada.

Por eso la sonda, además de tener sus controles, se examina **siempre** en posturas que no ha visto.

> **Lo que se lee con una sonda es mérito de la red *y* de la sonda. Solo la comparación los separa.**

---

## Parte 6 · Los tropiezos de siempre

| El error | Qué pasa | Cómo es |
|---|---|---|
| «Lo leo, luego lo usa» | Puede estar ahí y no servir para nada. La puerta del dentista | Intervenir, como en P3.10 |
| Sonda muy potente | Aprende ella la respuesta | La más simple que funcione |
| Olvidar la red recién nacida | Se celebra lo que ya estaba al nacer | Siempre como control |
| Examinar la sonda con sus propios datos | Con muchas neuronas acierta siempre, hasta mentiras | Posturas nuevas |
| Ponerle nombre a una neurona por un ejemplo | La siguiente postura lo desmiente | Mirar cientos de casos |

---

## Parte 7 · Lo que está simplificado

- **Una capa y 16 neuronas** se pueden mirar enteras. En un modelo grande hay decenas de capas con miles de neuronas cada una, y cada neurona suele participar en muchas ideas a la vez.
- **Las sondas buscan mezclas rectas.** Si la información está enroscada, no la ven. Y eso no demuestra que falte.
- **Es un campo joven.** Las herramientas de hoy se quedan cortas para los modelos más grandes. Hay mucho por hacer, y mucha gente haciéndose estas mismas preguntas ahora mismo.

---

## Parte 8 · Por dentro: el código

De consulta. Los bloques anteriores son los de P3.10. Lo nuevo está en el bloque T.

| Orden | Qué hace |
|---|---|
| `sumas(red, x)` | Lo que suma cada neurona antes del codo |
| `error_de_la_sonda(…)` | Pone una sonda y la examina en posturas nuevas |
| `tabla_con_geometria(angulos)` | La tabla de efectos sacada del plano |

| En las celdas | Qué es |
|---|---|
| `np.unique(tabla, axis=0, return_counts=True)` | Las filas distintas, y cuántas veces sale cada una |
| `np.meshgrid(…)` | Todas las parejas de dos listas: una cuadrícula |
| `DESV_Y[:, None] / DESV_X` | Deshace las desviaciones, para volver a milímetros por grado |

---

## Parte 9 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Lineal a trozos | Hecho de piezas planas unidas por dobleces. El balón |
| Componentes principales | Las direcciones en que más varían unos datos |
| Representación interna | La manera en que la red coloca por dentro lo que recibe. Su mapa |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y un poliedro | Recuadro y Parte 1 |
| 3. La tabla escondida | Partes 2 y 3 |
| 4. Cuántas direcciones usa | Parte 4.1 |
| 5. Lo que ve la mano: ¿quién se parece a quién? | Parte 4.2 |
| 6. La sonda que encuentra lo que sea | Parte 5 |
| 7 y 8. Errores típicos y simplificado | Partes 6 y 7 |
| 9 y 10. Por dentro y palabras | Partes 8 y 9 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: dos personas tumbadas en la hierba, un cielo lleno de nubes, y una cafetera con su asa. Que la llevaba yo.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Llevas toda la etapa viendo redes que aprenden bien. En la carta de P3.11, la última, vamos a **estropearlas** a propósito. De cinco maneras, una detrás de otra, y a aprender a reconocer cada avería por los síntomas, como un médico. Es el cuaderno que más dolores de cabeza te va a ahorrar en la vida. Si hoy algo se te resiste, será la tabla escondida. Haz la cuenta de la Parte 2.1 otra vez, pero con las **dos** neuronas encendidas. Tiene que salir `[13, 2]`.
