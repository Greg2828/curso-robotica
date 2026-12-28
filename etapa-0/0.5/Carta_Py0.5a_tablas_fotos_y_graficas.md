# Carta del cuaderno Py0.5a

## Que levante la mano quien sea rojo

*Para leer antes de abrir `Py0.5a_tablas_fotos_y_graficas.ipynb`. Va después de la carta de C0.4 y antes de la de P0.5.*

---

Querido nieto:

En P0.3 escribiste un buscador que recorría la foto con el dedo, renglón a renglón, haciendo 172 800 veces la misma pregunta. Estoy muy orgulloso de aquel buscador. Hoy lo vamos a jubilar.

Imagina un estadio lleno. Quieres saber cuánta gente lleva una camiseta roja. Puedes ir asiento por asiento preguntando. O puedes coger el micrófono y decir: **«¡que levante la mano quien vaya de rojo!»**. Un segundo. Miles de manos en alto. Y ya solo queda contarlas.

Eso es lo que aprendes hoy: a coger el micrófono. La herramienta se llama **NumPy**, y con ella tus programas de visión pasan de quince líneas a tres.

El cuaderno son dos ratos, y la carta también. De regalo, al final, aprenderás a leer gráficas como las lee quien vive de ellas.

> **Lo que necesitas de antes**
>
> **De C0.4:** un buscador que acierta el 99 % de los píxeles puede ser uno que dice siempre que no. Pregunta de qué es el porcentaje.
>
> **De Py0.4:** `import numpy as np` abre la caja de herramientas NumPy y le pone el mote `np`. Lo que tiene un objeto va sin paréntesis; lo que sabe hacer, con ellos.
>
> **De P0.3:** el centro de la yema es la media de las columnas y la media de las filas de sus píxeles.
>
> **De P0.4:** los números de una foto llegan hasta 255 y, si se pasan, dan la vuelta sin decir nada.

---

# Primer rato

## Parte 1 · El muro

Todo en un robot acaba siendo **montones de números**. Una postura, 16. Dos mil posturas, una hoja de 2000 filas por 16 columnas. Una foto, 518 400. Y una red neuronal, por dentro, unas cuantas hojas más.

Con listas y bucles se puede con todo eso. Pero de uno en uno. En la etapa 2 la mano mirará 2000 fotos. A razón de una décima de segundo por foto y por yema, con cuatro yemas, serían más de diez minutos solo de mirar. Y entrenando, se miran miles de veces.

> ¿Se le puede dar una orden **a todo el montón a la vez**?

---

## Parte 2 · Tablas

### 2.1 · Una lista no es una tabla

Dos cosas que se parecen y no se comportan igual:

```python
lista = [10, 20, 30]
tabla = np.array([10, 20, 30])
```

Pídeles a las dos `* 2`:

| | Qué hace | Sale |
|---|---|---|
| `lista * 2` | La **repite** | `[10, 20, 30, 10, 20, 30]` |
| `tabla * 2` | **Multiplica cada número** | `[20 40 60]` |

¿Por qué esa diferencia? Una lista es un mueble con cajones, y en los cajones puede haber cualquier cosa: textos, fotos, otras listas. Multiplicar por dos «un mueble» solo puede querer decir una cosa: poner otro igual al lado. Una tabla de NumPy, en cambio, **promete que dentro solo hay números**, todos de la misma clase. Y con números sí se puede hacer cuentas.

`np.array(…)` convierte una lista en tabla. En inglés se llama *array*, «formación», como la de los soldados. Una seña para distinguirlas en pantalla: la lista lleva comas; la tabla, no.

Y si le sumas un 1 a una tabla, `tabla + 1`, se lo suma a todos. Una sola cosa contra muchas: NumPy la reparte. Guárdalo, que lo usaremos para pintar.

### 2.2 · Dos tablas, codo con codo

Si operas dos tablas igual de largas, cada número se empareja con el que está **en su mismo sitio**:

```text
   sensor        [ 59.1   0.2  39.7  19.9 ]
 - orden         [ 60     0    40    20   ]
                    │     │     │     │
   resta         [ -0.9   0.2  -0.3  -0.1 ]
```

Una cremallera, otra vez. Y como el error nos da igual si es por arriba o por abajo, se le quita el signo a todos con `np.abs`: 0,9, 0,2, 0,3 y 0,1.

En Py0.3 esto era un bucle con posiciones. Ahora es `np.abs(sensor - orden)`. Se lee casi como lo dirías: «el tamaño de la diferencia entre el sensor y la orden».

Una tabla, además, trae sus propias habilidades: `.max()`, la mayor; `.min()`; `.sum()`; `.mean()`, la media; `.round(1)`. La peor diferencia, 0,9. La media, 0,375.

### 2.3 · Filas y columnas

```python
posturas = np.array([[90, 0, 80, 50],
                     [0, 0, 0, 0],
                     [0, -15, 0, 0]])
```

Tres posturas de un dedo con cuatro motores. Es una hoja de cálculo: cada renglón, una postura; cada columna, un motor.

```text
            col 0  col 1  col 2  col 3
  fila 0      90      0     80     50
  fila 1       0      0      0      0
  fila 2       0    -15      0      0
```

- `posturas.shape` te dice su tamaño, `(3, 4)`. Tres filas, cuatro columnas. Es algo que *tiene*, así que va sin paréntesis. **Cuando algo no salga con una tabla, mira su `.shape`.** Es el primer consejo que te daría cualquiera del oficio.
- `posturas[0, 2]` es la casilla de la fila 0, columna 2: 80. **Primero la fila, después la columna**, como siempre, y ahora las dos en el mismo corchete, separadas por una coma.
- `posturas[:, 0]` lleva algo nuevo, dos puntos solos. Quieren decir «**todo**». «Todas las filas, columna 0». El primer motor en las tres posturas: 90, 0, 0.

¿Te suenan los dos puntos? Son los de las rebanadas. `[1:3]` corta de 1 a 3. Si no dices ni dónde empieza ni dónde acaba, no hay corte: te llevas el pan entero.

*(El «Tu turno 2» pide sumar la columna 2. Si te sale −15, has cogido la **fila** 2. Mira el dibujo y pasa el dedo: una columna se recorre hacia abajo.)*

*(Y el «Tu turno 1», la media de las diferencias en una línea, se construye como una cebolla. Desde dentro: resta, tamaño, media, redondeo.)*

### 2.4 · Números con apellido

Cuando sacas un número de una tabla, sigue siendo «de NumPy». Suelto no se nota. Dentro de una lista sale con su apellido: `np.float64(0.37…)`. No es un error. Es un número con el abrigo puesto. `float(…)` e `int(…)` se lo quitan, y por eso los ves tanto en el taller.

En ese ejemplo verás también que la media sale 0,3749999999999993 en vez de 0,375. Son las monedas de Py0.1, que no cuadran del todo con el cambio exacto. Nada grave.

### 2.5 · Grados y radianes

Tú mides los ángulos en grados. MuJoCo, en **radianes**. Ya te hizo sudar en P0.4, con el paciente que callaba. ¿Qué es un radián?

Coge un plato. Mide con un hilo la distancia del centro al borde. Ahora pon ese mismo hilo **sobre el borde**, siguiendo la curva. El ángulo que abarca, visto desde el centro, es un radián. Unos 57 grados. Para dar la vuelta entera al plato hacen falta 6,28 hilos: seis y un poco más.

NumPy traduce en los dos sentidos, y también tablas enteras de golpe: `np.radians(60)` da 1,047; `np.degrees(…)` deshace el camino.

> **Para qué te servirá.** En el tema 1.4, el seno y el coseno hablarán en radianes. En el 2.4 y el 3.6, llevar un punto del espacio a un píxel será una cuenta con tablas pequeñas, las *matrices*. Y en el 3.5 abrirás PyTorch, la caja de las redes neuronales: sus tablas se manejan casi igual que estas. Lo de hoy vale tal cual.

---

## Parte 3 · Una foto es una tabla

### 3.1 · Fabricar una

Para mirar una foto por dentro, mejor una pequeña. El cuaderno coge aquel dibujo de letras de Py0.3 y le pone colores:

```text
             columna 0 1 2 3 4 5 6 7
   fila 0            . . . . . . . .
   fila 1            . . R R . . . .
   fila 2            . . R R R . . .
   fila 3            . . . R . . A .
   fila 4            . . . . . A A A
   fila 5            . . . . . . . .
```

Primero, una foto negra: `np.zeros((6, 8, 3), dtype=np.uint8)`. Se lee: «una tabla de ceros, de 6 filas, 8 columnas y **3** colores; y que cada número sea de la clase `uint8`», la cajita de 0 a 255 de todas las fotos. Cero de rojo, cero de verde, cero de azul. Tres lámparas apagadas.

Después, dos bucles recorren los 48 puntos y a cada letra le ponen su color, buscándolo en un listín: `"R"` es `[250, 20, 20]`; `"A"`, amarillo, `[250, 210, 0]`; y el punto, un azul oscuro, `[40, 60, 100]`.

Para verla, `plt.imshow(mini)`: «enséñame esta tabla como imagen».

### 3.2 · Tres direcciones

Una hoja de cálculo tiene dos direcciones, fila y columna. Una foto tiene **tres**. Imagina tres hojas de papel cebolla, del mismo tamaño, una encima de otra. En la primera está apuntado cuánto rojo hay en cada punto. En la segunda, cuánto verde. En la tercera, cuánto azul.

| Pides | Te da |
|---|---|
| `mini[1, 2]` | Pincha ese punto y atraviesa las tres hojas: `[250 20 20]` |
| `mini[1, 2, 0]` | Ese punto, solo en la primera hoja: 250 de rojo |
| `mini[:, :, 0]` | La primera hoja **entera**: todas las filas, todas las columnas, color 0 |

Mira esa primera hoja, la del rojo, porque tiene una sorpresa:

```text
  40  40  40  40  40  40  40  40
  40  40 250 250  40  40  40  40
  40  40 250 250 250  40  40  40
  40  40  40 250  40  40 250  40
  40  40  40  40  40 250 250 250
  40  40  40  40  40  40  40  40
```

Hay números altos en **las dos** manchas. Claro: el amarillo se hace con rojo y verde. Si preguntas solo «¿hay mucho rojo?», el amarillo también levantará la mano.

### 3.3 · La trampa del orden

Ya la conoces y la repito, porque te va a morder alguna vez:

- Al **hablar** de un punto decimos columna y fila, como en un mapa: «tres a la derecha, dos abajo». `buscar_yema` contesta así.
- Al **pedírselo a NumPy** va primero la fila: `imagen[fila, columna]`.

De ahí esas dos líneas que verás juntas mil veces: `c, f = punto` y, debajo, `imagen[f, c]`.

### 3.4 · Recortar y pintar

Las rebanadas funcionan en cada dirección. `mini[1:4, 2:5]` son las filas 1, 2 y 3 y las columnas 2, 3 y 4: un cuadrado de 3 × 3 con la mancha roja. Has recortado una foto con tijeras.

Y si a una rebanada le **guardas** algo, se pinta entera. `copia[2, :] = 255` pinta de blanco la fila 2, de punta a punta. Un solo número, 255, repartido por todos los huecos: es el `tabla + 1` de antes. Con dos rebanadas finas, una tumbada y otra de pie, se hace una cruz. Así funciona `marcar`.

*(El «Tu turno 3» es pintar un cuadrado de 2 × 2 en la esquina de abajo a la derecha. Con 6 filas, las dos últimas son la 4 y la 5; ¿hasta qué número tiene que llegar la rebanada, si el último no entra? El corrector cuenta los píxeles blancos con una línea que da miedo, `(copia == 255).all(axis=2).sum()`. Es el estadio: «que levante la mano cada número que sea 255»; después, «¿la levantan los tres de este punto?»; y a contar.)*

### 3.5 · Dos trampas de las rebanadas

**La primera: es una ventana, no una fotocopia.** Con una lista, cortar una rebanada te daba una lista nueva. Podías mancharla sin tocar la original. **Con NumPy no.** La rebanada es una ventana que da a la misma foto. Si pintas a través de ella, pintas la foto.

Lo hace así para no copiar miles de números sin necesidad. Pero es la trampa de los dos papelitos de P0.2, esperando otra vez. La medicina es la misma: antes de pintar, `.copy()`.

**La segunda: los negativos.** Quieres pintar una cruz alrededor de la yema, dos filas por encima y dos por debajo: `mini[fila - 2:fila + 3]`. Pero la yema está pegada al borde de arriba, en la fila 0. ¿Desde dónde cortas? Desde la −2. Y −2, en Python, es «la penúltima». Le estás pidiendo que corte **desde casi el final hasta el principio**. No hay nada ahí. Te devuelve cero filas y no dice ni mu. Tu cruz no aparece, y no sabes por qué.

Se arregla con el suelo de Py0.3: `max(fila - 2, 0)`. Nunca por debajo de 0.

### 3.6 · La lupa

`np.repeat(tabla, 20, axis=0)` repite cada fila 20 veces. Con `axis=1`, cada columna. Haciendo las dos cosas, cada punto se convierte en un cuadrado de 20 × 20. No se ve más detalle: se ve **más grande**. Es la lupa de P0.1.

Aparece aquí una palabra, `axis`, que quiere decir «eje», «dirección». El 0 va de arriba abajo, por las filas. El 1, de izquierda a derecha, por las columnas. En P0.5 volverá con más importancia, y allí la explico con calma.

> **Para qué te servirá.** Para ti una foto es una mano. Para el programa son números, y todo este curso va del viaje de lo segundo a lo primero. En el tema 2.4 verás cómo un punto del espacio acaba en un píxel concreto. En el 2.5, dos mil fotos juntas serán una tabla con **cuatro** direcciones: foto, fila, columna y color. Y en el 3.8, la red que aprende a verse recibirá exactamente esta tabla.

> **Fin del primer rato.** Haz los apartados 1 y 2 del cuaderno.

---

# Segundo rato

## Parte 4 · Máscaras

Aquí está el corazón del cuaderno. Vamos a encontrar la mancha roja sin un solo bucle.

### 4.1 · El micrófono

Coges la hoja del rojo y preguntas:

```python
rojo > 100
```

Es una pregunta hecha **a la tabla entera**. ¿Qué contesta? No un sí ni un no. Contestan los 48 a la vez, cada uno desde su asiento. El resultado es otra tabla del mismo tamaño, llena de `True` y `False`. Con unos y ceros se ve mejor:

```text
  0 0 0 0 0 0 0 0
  0 0 1 1 0 0 0 0
  0 0 1 1 1 0 0 0
  0 0 0 1 0 0 1 0
  0 0 0 0 0 1 1 1
  0 0 0 0 0 0 0 0
```

Son las manos levantadas. Se llama **máscara**, y el nombre está bien puesto: es una cartulina con agujeros. La pones encima de la foto y solo se ve lo que cae en un agujero.

Las manchas son dos. La amarilla se ha colado, como temíamos.

### 4.2 · Dos preguntas a la vez

Hay que preguntar mejor. La yema roja no solo tiene mucho rojo: tiene **mucho más rojo que verde y que azul**. Son tres preguntas, y se juntan con `&`:

```python
es_rojo = (rojo > 100) & (verde * 3 < rojo) & (azul * 3 < rojo)
```

`&` es el «y» de las máscaras. Pone las tres cartulinas una encima de otra y las mira al trasluz: solo pasa la luz donde **las tres** tienen agujero.

```text
  mucho rojo          poco verde          poco azul           las tres
  0 0 1 1 0 0 0 0     0 0 1 1 0 0 0 0     0 0 1 1 0 0 0 0     0 0 1 1 0 0 0 0
  0 0 1 1 1 0 0 0     0 0 1 1 1 0 0 0     0 0 1 1 1 0 0 0     0 0 1 1 1 0 0 0
  0 0 0 1 0 0 1 0     0 0 0 1 0 0 0 0     0 0 0 1 0 0 1 0     0 0 0 1 0 0 0 0
  0 0 0 0 0 1 1 1     0 0 0 0 0 0 0 0     0 0 0 0 0 1 1 1     0 0 0 0 0 0 0 0
```

*(He quitado la primera fila y la última, que son todo ceros.)* Quien echa al amarillo es la segunda pregunta: tiene demasiado verde. Es la regla del portero de P0.1, y es **exactamente** la que usa el taller.

¿Cuántos quedan? `es_rojo.sum()`. Cada `True` vale 1, así que sumar es contar manos. Seis.

### 4.3 · ¿En qué asiento están?

Sabes cuántos han levantado la mano. Ahora quieres saber **dónde están sentados**:

```python
filas, columnas = np.nonzero(es_rojo)
```

`nonzero` quiere decir «los que no son cero». Te da dos listas: en una, la fila de cada uno; en la otra, la columna. Se leen **en vertical**, por parejas:

```text
  filas:      1  1  2  2  2  3
  columnas:   2  3  2  3  4  3
              │
              └─ el primero está en la fila 1, columna 2
```

¿Y el centro? La media de las filas y la media de las columnas: 1,83 y 2,83. **El mismo** que sacaste en Py0.3 con dos bucles y nueve líneas. Aquí han sido tres.

Eso es todo lo que hace `buscar_yema`. No queda ningún secreto.

*(El «Tu turno 4» es escribir esas dos últimas líneas para la mancha amarilla. La regla del amarillo te la dan hecha. Fíjate en el orden de lo que entregas: primero la columna.)*

### 4.4 · El cuentakilómetros, otra vez

Al separar los colores has visto esto: `mini[:, :, 0].astype(int)`. ¿Para qué el `.astype(int)`, «conviértelo a enteros»?

Es el `int(…)` que le faltaba al paciente 3 de P0.4, pero para la foto entera de una vez. El verde del amarillo es 210. Por tres, 630. En la cajita de 255 no cabe: da la vuelta dos veces y se queda en 630 − 256 − 256 = **118**. Y 118 es menor que 250. «Poco verde», dice la regla. El amarillo pasa. En vez de 6 píxeles rojos, salen 10.

Con una foto, esta es la primera línea que se escribe. Siempre. Antes de hacer cuentas, `.astype(int)`.

### 4.5 · `&` y no `and`

Si escribes `and` entre dos máscaras, sale un error muy educado: *The truth value of an array with more than one element is ambiguous*. «El valor de verdad de una tabla con más de un elemento es ambiguo».

Y tiene razón. `and` quiere **una** respuesta. Le has dado 48. Es como preguntarle a un estadio entero «¿eres rojo?». ¿Quién contesta por todos?

Con tablas: `&` para «y», `|` para «o», `~` para «no». Y cada pregunta **entre paréntesis**. No es adorno: Python calcula `&` antes que `>`, y sin paréntesis juntaría lo que no debe.

### 4.6 · Elegir con la cartulina

La máscara también sirve para coger. `mini[es_rojo]` te da solo los píxeles de los agujeros: 6 píxeles con sus 3 colores, `(6, 3)`. Y si guardas algo ahí, `pintada[es_rojo] = [255, 255, 255]`, pintas **solo** la mancha. Es una plantilla de las de pintar letras en una pared.

> **Para qué te servirá.** Esto es visión por ordenador de verdad, la más sencilla que hay. Tiene una virtud enorme: puedes leer la regla y saber *por qué* ha contestado lo que ha contestado. Y un defecto enorme: alguien ha tenido que imaginarla, y solo vale para lo que esa persona imaginó. En el tema 3.8, una red aprenderá a encontrar las yemas sin que nadie le dé reglas, y tu máscara será la vara con la que medirla. En el 7.6 separarás así un objeto del fondo.

---

## Parte 5 · Azar y reloj

### 5.1 · Una baraja numerada

Una mano que solo repite lo que sabe no descubre nada. Tiene que probar cosas al azar, como el bebé que agita los brazos. ¿De dónde saca el azar un ordenador, que no sabe hacer nada al azar?

De una baraja que ya viene barajada:

```python
azar = np.random.default_rng(0)
azar.uniform(0, 90)      # un número cualquiera entre 0 y 90
```

Ese **0** no es el resultado. Es el número de la baraja. Se llama **semilla**. Hay una baraja 0, una baraja 1, una baraja 27. Cada una está barajada a su manera, y siempre de la misma manera.

| | Las cinco primeras cartas |
|---|---|
| Baraja 0 | 57,3 · 24,3 · 3,7 · 1,5 · 73,2 |
| Las cinco siguientes | 82,1 · 54,6 · 65,7 · 48,9 · 84,2 |
| **Otra** baraja 0, nueva | 57,3 · 24,3 · 3,7 · 1,5 · 73,2 |

La tercera línea repite la primera. Parece trampa. Es justo lo que necesitamos.

Piensa en una prueba de zapatillas. Corres un día con las viejas y otro con las nuevas, y vas más deprisa. ¿Son las zapatillas? ¿O ese día no hacía viento? Con el azar de verdad, nunca repites el día. Con una semilla, **puedes volver a correr el mismo día**, con el mismo viento, y cambiar solo las zapatillas.

*(El «Tu turno 5» saca diez ángulos al azar y se queda con el que más se acerca a 45. Es el podio, buscando la menor distancia. El cuaderno te dice que esto ya es aprender a base de probar, y es verdad.)*

### 5.2 · Cuánto se parecen dos fotos

Restas las dos, píxel a píxel; quitas el signo; haces la media. Si son idénticas, 0. Cuanto más distintas, más alto. Con esa sola línea se reconocía la mano en P0.2.

El cuaderno compara una foto negra con otra igual que lleva un rectángulo blanco de 40 × 60. Sale 3,54.

**Y ahora rómpelo conmigo.** Coge la foto negra y súbele la luz cuatro puntos a todos los píxeles. Cuatro de 255. No lo notarías ni fijándote. ¿Cuánto da la diferencia? **4.** Más que con el rectángulo.

O sea, que para esta medida, **una luz un pelín más alta es un cambio mayor que un objeto nuevo en medio de la escena**. La media lo mezcla todo: no distingue un cambio grande en un sitio de uno minúsculo en todas partes. Ahora entiendes por qué la mano de P0.2 decía «puño» a todo cuando bajabas la luz. No es que mirara mal. Es que medía mal.

### 5.3 · El reloj

`time.perf_counter()` es un cronómetro. Lo miras antes, lo miras después y restas. El cuaderno cuenta de las dos maneras los píxeles con mucho rojo:

| | Cuenta | Tarda |
|---|---|---|
| Asiento por asiento, con bucles | 36 912 | 55,4 milésimas |
| Con el micrófono, NumPy | 36 912 | 0,8 milésimas |

Sesenta y cinco veces menos. A ti te saldrán otras cifras, y cada vez que ejecutes, otras: el ordenador hace más cosas a la vez.

¿Es magia? No. NumPy **también** recorre los asientos uno a uno. Lo que pasa es que su bucle está escrito en otro idioma, uno mucho más pegado a la máquina, sin un traductor en medio que pare en cada paso.

> **Los bucles, para entender. NumPy, para trabajar.** Y quien ha hecho las dos cosas sabe lo que está pidiendo.

---

## Parte 6 · Dibujar

### 6.1 · Una hoja a la que vas añadiendo

`matplotlib` dibuja. Funciona como una hoja en blanco sobre la que vas poniendo cosas, y al final la enseñas:

| Orden | Qué pone en la hoja |
|---|---|
| `plt.figure(figsize=(6, 3))` | Una hoja nueva |
| `plt.plot(x, y)` | Una línea. El primer dato de `x` con el primero de `y`, el segundo con el segundo… Por eso tienen que ser igual de largas |
| `marker="o"`, `color=…`, `linestyle="--"` | Un punto en cada dato, el color, la línea a trazos |
| `plt.axhline(60)` | Una raya horizontal a la altura 60 |
| `plt.xlabel`, `plt.ylabel`, `plt.title` | Los rótulos |
| `label=…` y `plt.legend()` | El nombre de cada línea, y el cuadrito que los enseña |
| `plt.imshow(imagen)`, `plt.axis("off")` | Una foto; sin los números de alrededor |
| `plt.annotate(texto, xy=…, xytext=…)` | Un letrero, en `xytext`, con una flecha hacia `xy` |
| `plt.show()` | «Ya está. Enséñala» |

¿Quieres saber qué hace una línea? **Bórrala y mira qué falta.** Es el mejor manual que existe.

Si le das una sola lista, `plt.plot([5, 9, 2, 7])`, numera los datos él solo: 0, 1, 2 y 3. *(Ahí está el «Tu turno 6»: en qué número cae el más alto.)*

Con `plt.subplots(2, 1)` tienes dos cuadros en la misma hoja, uno encima de otro. Te entrega la hoja y los cuadros, y tú los repartes en cajas, `arriba` y `abajo`. A partir de ahí, las órdenes se le dan a cada cuadro: `arriba.plot(…)`. Alguna cambia de nombre, `set_ylabel` en vez de `plt.ylabel`. `sharex=True` hace que compartan el eje de abajo, y `plt.tight_layout()` los separa para que no se pisen.

En ese ejemplo, el ángulo sube y la fila baja. No está mal: la yema sube en la foto, y arriba están los números pequeños.

### 6.2 · Los ejes, primero los ejes

Aquí tienes dos gráficas. Un dedo que ha recibido la orden de ponerse a 60 grados.

![Dos gráficas. En la de la izquierda la línea sube, se pasa, rebota y se calma, en un dibujo muy movido. En la de la derecha la línea es casi plana](imagenes/Py0.5a_los_ejes.png)

La de la izquierda parece un dedo nervioso. La de la derecha, una estatua. ¿Cuál es el dedo bueno?

**Es el mismo dedo.** Son los mismos datos, medidos en el simulador, punto por punto. Solo cambia el eje vertical. A la izquierda va de 57 a 60. A la derecha, de 0 a 90.

Ninguna de las dos miente. Quien miente es quien mira la línea antes que los números. Así que, siempre, en este orden:

1. **Los ejes.** ¿Qué se mide? ¿En qué unidad? ¿Entre qué valores?
2. **La línea**, de izquierda a derecha.
3. **Cuéntalo con palabras.** «El dedo sube deprisa, se pasa medio grado, rebota y en dos décimas está quieto». Si no puedes contarlo, aún no la has leído.

En los periódicos hay gráficas de la izquierda todos los días. Ya no te engañarán.

### 6.3 · Tres diagnósticos

¿Te acuerdas de las seis líneas que aprendían, en Py0.3? Se corregían un poquito en cada vuelta, y rompimos el programa cambiando el tamaño del paso. Aquí se dibuja el **error de cada vuelta** con tres pasos distintos:

![Tres curvas del error según las vueltas. Una baja y se aplana cerca de cero. Otra baja muy despacio. La tercera sube y se sale del dibujo](imagenes/Py0.5a_tres_curvas.png)

A esto se le llama **curva de aprendizaje**. Es el electrocardiograma de un robot que aprende. No hace falta ver el programa. Miras la línea y sabes qué le pasa:

- **Baja y se aplana cerca de cero.** Está aprendiendo.
- **Baja tan despacio que no llega.** El paso es demasiado pequeño.
- **Sube y se dispara.** El paso es demasiado grande.

Fíjate en un detalle malicioso: en la primera vuelta, la que se dispara es **la que menos error tiene**. Si hubieras parado ahí, la habrías elegido. Un solo punto no es una curva.

Hay una orden que corta el dibujo por arriba, `plt.ylim(0, 60)`. Hace falta: en la vuelta quince, la descontrolada va por 136 000. Sin cortar, las otras dos serían dos rayas pegadas al suelo.

En el tema 3.11 te pondrán delante cinco entrenamientos enfermos y tendrás que decir qué les pasa **solo por la curva**. Ya sabes tres enfermedades.

> **Para qué te servirá.** En el tema 2.2 mirarás en una gráfica cómo llega un dedo a su meta: derecho, lento o temblando. En el 5.8 compararás entrenamientos. Y antes que nada, en P0.5, dibujarás a tu propia mano.

---

## Parte 7 · La chuleta

| Escribes | Significa | La imagen |
|---|---|---|
| `np.array`, `.shape` | Una tabla, y su tamaño | La hoja de cálculo |
| `tabla[fila, columna]`, `tabla[:, 0]` | Una casilla; una columna entera | «:» es el pan entero |
| `np.abs`, `.max()`, `.mean()`, `.sum()` | Cuentas con todos | El micrófono |
| `np.radians`, `np.degrees` | Traducir ángulos | El hilo sobre el plato |
| `np.zeros((360, 480, 3), dtype=np.uint8)` | Una foto negra | Tres hojas de papel cebolla |
| `imagen[:, :, 0].astype(int)` | El rojo de toda la foto, sin cuentakilómetros | |
| `(a > 1) & (b < 2)` | Dos preguntas a todos | Cartulinas al trasluz |
| `np.nonzero(mascara)` | Dónde están los que dicen sí | El asiento de cada uno |
| `np.random.default_rng(0)`, `azar.uniform(a, b)` | Azar que se repite | La baraja número 0 |
| `time.perf_counter()` | El cronómetro | |
| `plt.plot`, `plt.imshow`, `plt.show()` | Dibujar | La hoja que vas llenando |

---

## Ahora, abre el cuaderno

| Rato | Apartado del cuaderno | En esta carta |
|---|---|---|
| | ¿Te acuerdas? y los dos ayudantes | Recuadro del principio |
| 1 | 1. NumPy | Partes 1 y 2 |
| 1 | 2. Una foto es una tabla de números | Parte 3 |
| 2 | 3. Máscaras | Parte 4 |
| 2 | 4. Azar que se repite, y medir el tiempo | Parte 5 |
| 2 | 5. Dibujar gráficas | Parte 6 |
| | Chuleta | Parte 7 |

Entre tres cuartos de hora y una hora cada rato. Mejor en dos días.

La imagen para llevarte: un estadio lleno, y tú en el centro del campo con un micrófono. «Que levanten la mano los que tengan mucho rojo». Se alzan miles. «Que la bajen los que tengan verde». Se bajan casi todas. «Y ahora los que tengan azul». Quedan unas pocas, muy juntas, en una esquina de la grada. Ahí está tu dedo.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La siguiente es la de P0.5. La mano moverá sus 16 motores, uno por uno, mirándose, y hará su autorretrato. En él hay un motor que da media vuelta y **no se ve**. Si las tres hojas de papel cebolla no te han quedado claras, dímelo: es lo que más se usa de toda esta carta.
