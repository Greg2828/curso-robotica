# Carta del cuaderno Py0.3

## Seis líneas que aprenden

*Para leer antes de abrir `Py0.3_decidir_repetir_y_recetas.ipynb`. Va después de la carta de P0.3.*

---

Querido nieto:

En la carta anterior usaste tres herramientas para construir un buscador de yemas: repetir, decidir y poner nombre. Las usaste con mi mano encima de la tuya, como cuando se enseña a alguien a serrar. Hoy suelto yo.

Es el cuaderno de Python más importante de la etapa, y es largo. El cuaderno lo parte en **cuatro ratos**, y yo parto la carta por los mismos sitios. Haz un rato cada día: lees el trozo de carta, abres el cuaderno, haces ese trozo, y hasta mañana. No es pereza. Lo que se aprende en días separados se queda; lo que se aprende de un tirón se va.

Y te guardo un regalo para el final. En la última parte verás un programa de seis líneas que **aprende**. No es una metáfora. Empieza sin saber un número, mira tres ejemplos y lo averigua. Podrás seguirlo entero con lápiz y papel.

> **Lo que necesitas de antes**
>
> **De Py0.1:** *lo nuevo = lo de antes + un cambio*. Un `=` guarda; dos, `==`, preguntan.
>
> **De Py0.2:** en las rebanadas, el último no entra: con `filas = [284, 205, 115, 61]`, `filas[1:3]` da `[205, 115]`. En un diccionario se busca por nombre: `TOPES["pulgar"]`. `True` cuenta como 1 y `False` como 0. `None` es «no hay dato».
>
> **De P0.3:** el bucle es el montón de cartas y el sello. El sangrado es el escalón que dice qué está dentro. Una función es una receta con nombre. Y tu buscador lee la foto como un libro: un bucle recorre las filas y otro, dentro, las columnas.

---

## Parte 1 · El muro

Seguir una receta y escribir una receta son dos oficios distintos. Tú ya sabes seguir programas: los abres, los lees, entiendes por dónde van. Pero delante de la celda en blanco, con el cursor parpadeando, la cosa cambia. ¿Por dónde se empieza?

La buena noticia es que las recetas del mundo entero salen de muy pocos gestos: picar, sofreír, hervir, hornear. Con los programas pasa lo mismo. Hoy vas a ver que casi todos los bucles que te encuentres son **uno de cuatro**, y que casi todas las decisiones tienen la misma forma. Cuando se tienen los gestos, la celda en blanco deja de dar miedo.

Hay otro muro detrás, más alto. Llevo desde la primera carta diciéndote que la mano «aprende». Lo viste: veinte intentos, una regla que se ajustaba sola. ¿Pero **cómo se escribe eso**? ¿Qué línea es la que aprende?

Vamos a llegar a esa línea.

El cuaderno trae dos ayudantes, los de siempre. `comprueba` es el corrector. `%%camara_lenta`, puesta la primera en una celda, te enseña el programa paso a paso, con lo que hay en cada caja. Úsala sin vergüenza. Los que saben también la usan.

---

# Primer rato

## Parte 2 · Preguntar

### 2.1 · Una pregunta es un dato

Escribes `95 > 90` y Python contesta `True`. Ya conoces los signos de P0.3. Aquí se añaden otras, que en inglés se leen como se dicen (*in* es «en», *is* es «es»):

| Escribes | Pregunta |
|---|---|
| `"pulgar" in ["indice", "pulgar"]` | ¿está «pulgar» **en** esta lista? → `True` |
| `"meñique" not in ["indice", "pulgar"]` | ¿**no** está en ella? → `True` |
| `punto is None` | ¿no hay dato? |
| `punto is not None` | ¿sí lo hay? |

`in` sirve con una lista, con un texto y con un diccionario. En el diccionario busca entre los nombres, no entre los valores.

Y una idea pequeña que cambia la manera de escribir: **la respuesta se puede guardar**. Es un dato como otro cualquiera.

```python
diferencia = 0.9
ha_llegado = diferencia < 2
```

Primero se resuelve lo de la derecha, como siempre. ¿Es 0,9 menor que 2? Sí. Ese «sí» se guarda en `ha_llegado`. Dale un buen nombre a la caja y el programa empieza a leerse como una conversación: «si ha llegado…».

### 2.2 · Juntar preguntas

El portero de P0.3: `and` pide las dos cosas, `or` se conforma con una. Y `not` da la vuelta a la respuesta. Con dos preguntas solo hay cuatro situaciones posibles, así que se pueden escribir todas:

| ¿Entrada? | ¿Carné? | Con `and` | Con `or` |
|---|---|---|---|
| Sí | Sí | Pasa | Pasa |
| Sí | No | Fuera | Pasa |
| No | Sí | Fuera | Pasa |
| No | No | Fuera | Fuera |

A esto se le llama **tabla de verdad**. No la memorices. Fíjate solo en la forma: con `and` hay una única manera de pasar; con `or`, una única manera de quedarse fuera.

### 2.3 · Dar la vuelta a una pregunta

Aquí hay un salto, y merece una parada. Tu mano rechaza los ángulos que no valen con esta pregunta:

```python
angulo < 0 or angulo > tope
```

«Es menor que cero **o** es mayor que el tope». Basta una de las dos para que no valga. ¿Y cómo se pregunta lo contrario, si vale?

```python
angulo >= 0 and angulo <= tope
```

Mira qué ha pasado. No solo se han dado la vuelta los signos. **El «o» se ha convertido en «y».** ¿Por qué?

Piénsalo en la puerta de un cine. *No entras* si te falta la entrada **o** eres demasiado joven: con un problema basta. *Entras* si tienes entrada **y** tienes la edad: no puede haber ningún problema. Para que algo falle basta un fallo. Para que algo esté bien tiene que estar bien todo.

Y otro detalle: lo contrario de «menor que 0» no es «mayor que 0». Es «mayor **o igual**». El propio cero tiene que caer en algún lado, y si no lo dices cae en el que no quieres.

### 2.4 · Python es perezoso, y hace bien

Mira esta línea, porque parece una bomba:

```python
punto = None
print(punto is not None and punto[0] > 300)
```

`punto` es `None`. A `None` no se le puede pedir el cajón 0: eso da error. ¿Explota?

No. Contesta `False` tan tranquilo. Python lee de izquierda a derecha y **se para en cuanto sabe la respuesta**. ¿Hay punto? No. Con un `and`, un solo «no» decide. Así que la segunda pregunta ni la mira, y la bomba se queda sin tocar.

Es lo que haces tú. «¿Hay leche? Y si hay, ¿está caducada?». Si no hay, no hueles un cartón que no existe.

Por eso el orden importa: **primero si hay dato; después, cómo es**. Con las preguntas al revés, explota. Este truco salía en el hito de P0.3 (`tuyo is not None and abs(…) < 2`), y ahora sabes por qué estaba escrito en ese orden.

*(El «Tu turno 1» pregunta si un ángulo está entre 0 y el tope, los dos incluidos. El ángulo de prueba es exactamente el tope. No es casualidad: los fallos viven en las fronteras.)*

> **Para qué te servirá.** Una pregunta de sí o no es lo más pequeño que un programa puede juzgar, y todos los hitos del curso son preguntas. En el tema 4.4 será «¿resbala la yema?», comparando dos fuerzas. En el 7.2, «¿ha cogido el cilindro?». En el 14.3, la parada de emergencia: «¿demasiada fuerza **o** demasiada velocidad?», muchas veces por segundo. Y en Py0.5a verás las **máscaras**, que son una pregunta de estas hecha a todos los píxeles a la vez.

---

## Parte 3 · Decidir

### 3.1 · El cruce, visto desde arriba

```text
            ¿angulo > tope?
             │           │
            sí           no
             ▼           ▼
        lo del if    lo del else
             │           │
             └─────┬─────┘
                   ▼
          la línea siguiente,
          vengas de donde vengas
```

Este dibujo se llama **diagrama de flujo**. Lo que más se olvida de él es la parte de abajo: los dos caminos **se vuelven a juntar**. Lo que está fuera del escalón se hace siempre.

```python
angulo = 120
tope = 90
if angulo > tope:
    print("Me paso: lo dejo en el tope")
    angulo = tope
else:
    print("El ángulo vale")
print("Orden final:", angulo)
```

Con 120, entra en el primer camino, avisa y cambia la caja. Al final escribe 90. Con 45 toma el otro y escribe 45. La última línea ha salido las dos veces.

El `else` es opcional. Si no hay nada que hacer en el caso contrario, no se escribe. «Si llueve, coge el paraguas» no necesita un «y si no llueve, no lo cojas».

*(Eso es el «Tu turno 2»: un ángulo negativo se tiene que quedar en 0. Dos líneas.)*

Cuando hay más de dos caminos, `elif`. Acuérdate del motor a 95 grados que contestaba «templado»: Python se queda con **la primera** que se cumpla. En el cuaderno verás una cadena que elige la regla de color de cada dedo, una pregunta por dedo y un `else` para el pulgar.

### 3.2 · Cajas llenas y cajas vacías

A veces verás un `if` con una caja sola, sin signo ni nada: `if punto:`. ¿Qué pregunta es esa?

Pregunta **«¿hay algo dentro?»**. Para Python, unas cosas cuentan como vacías y todo lo demás como lleno:

| Cuenta como «no» | Cuenta como «sí» |
|---|---|
| `None`, `0`, `""` (un texto sin letras), `[]` (una lista sin datos) | Cualquier otra cosa, como `[336, 284]` |

Por eso el taller puede escribir «si hay punto, dibuja la cruz» con solo dos palabras. Es cómodo. **Y tiene una trampa** que el cuaderno no te cuenta, así que te la cuento yo.

Mira el segundo de la lista: el **cero** cuenta como vacío. Ahora imagina que escribes `if angulo:` para saber si ha llegado una medida del sensor. El dedo está completamente recto. El sensor dice 0. Y tu programa concluye que **no hay medida**.

El cero es un sitio, no un hueco. Lo hablamos en Py0.2. Con puntos y listas, `if punto:` va bien. **Con números, pregunta con todas las letras**: `if angulo is not None:`.

### 3.3 · Dos formas cortas

**Un `if` en una línea.** Para elegir entre dos valores:

```python
estado = "ha llegado" if diferencia < 2 else "se ha quedado lejos"
```

Léelo tal cual: «*ha llegado* si la diferencia es menor que 2; si no, *se ha quedado lejos*». Es como hablamos: «vamos a la playa si hace bueno; si no, al cine». Hace lo mismo que cuatro líneas.

*(El «Tu turno 3» es una frase de esas: «la veo» si hay punto, «no la veo» si no lo hay.)*

**Recortar con `min` y `max`.** Para que un número no se salga de un pasillo entre 0 y 90, sin ningún `if`:

```text
 min(max(angulo, 0), 90)

 con −20:   max(−20, 0) →   0      min(  0, 90) →  0
 con  45:   max( 45, 0) →  45      min( 45, 90) → 45
 con 120:   max(120, 0) → 120      min(120, 90) → 90
```

Se lee de dentro hacia fuera. Y se hace un lío todo el mundo, porque parece del revés: ¿para poner un **mínimo** de 0 se usa `max`? Piénsalo así. «El mayor entre tu número y 0» nunca puede ser menor que 0. Es un **suelo**. Y «el menor entre eso y 90» nunca puede pasar de 90. Es un **techo**. `max` pone el suelo; `min`, el techo.

> **Para qué te servirá.** Un robot hecho solo de `if` hace exactamente lo que alguien previó, y ni una cosa más. Para una mano con 16 motores, nadie puede preverlo todo, y por eso este curso va de aprender. Pero los `if` no se jubilan: guardan la seguridad y sirven para comparar. En el tema 8.5 cogerás piezas con un programa de reglas («si ya he llegado, cierro la mano»). En el 8.6, una red aprenderá a corregirlo. Y en el 13.3 decidirás con datos cuándo gana cada uno.

> **Fin del primer rato.** Cierra la carta y haz los apartados 1 y 2 del cuaderno.

---

# Segundo rato

## Parte 4 · Repetir

### 4.1 · El latido

Ponle el oído a cualquier programa de robots y oirás un bucle. La simulación da pasos: un bucle. El control mira y corrige: un bucle. Aprender es intentar otra vez: un bucle. Cuando te den un programa enorme y no sepas por dónde cogerlo, **busca los bucles**. Son el esqueleto.

El mecanismo ya lo conoces: la mano que coge la carta siguiente del montón.

```text
 for dedo in dedos:   ◄───────────────────┐
     │                                    │
     ├─ queda una carta: a la caja dedo   │
     │        ▼                           │
     │  las líneas del escalón  ──────────┘  y vuelta arriba
     │
     └─ no quedan cartas: sale
              ▼
      la primera línea sin escalón
```

Y el escalón manda. Este programa tiene tres órdenes. ¿Cuántas líneas escribe?

```python
for angulo in [30, 60, 90]:
    print("Orden:", angulo)
    print("Espero a que llegue")
print("Saco una foto")
```

Siete: dos por vuelta en tres vueltas, y la foto. **Una** foto. Si metes la última línea en el escalón, son tres fotos y nueve líneas. El programa es otro, y no ha cambiado ni una letra.

### 4.2 · Recorrer un listín

Si le das un diccionario, el bucle recorre **los nombres**. Con cada nombre, tú buscas el valor. Así pone el taller la pegatina en cada yema:

```python
for dedo in YEMAS:
    print(dedo, "→ en MuJoCo su yema se llama", YEMAS[dedo])
```

Si quieres nombre y valor a la vez, pides las parejas con `.items()` y las repartes en dos cajas:

```python
for dedo, tope in TOPES.items():
```

En cada vuelta sale una pareja del listín. Su primera mitad va a `dedo` y su segunda mitad, a `tope`. Es el reparto de Py0.2, hecho una vez por vuelta.

### 4.3 · Contar vueltas

`range(5)` da 0, 1, 2, 3 y 4. Con dos números dice dónde empezar: `range(2, 6)` da 2, 3, 4 y 5. El último **no entra**, como en las rebanadas. Y por la misma razón que allí: así, para saber cuántos son, basta restar. 6 menos 2, cuatro.

*(El «Tu turno 4» es saber cuántas vueltas da `range(3, 8)` sin ejecutar nada.)*

El cuaderno tiene una cuenta que parece rara: `(n + 1) * 4 * 0.002`. Es la hora a la que se hace cada foto. Vamos por partes. En cada vuelta el simulador avanza 4 pasos de 0,002 segundos, o sea, 0,008 segundos. ¿Y el `+ 1`? La primera vuelta se llama 0. Pero cuando termina la vuelta 0, **ya ha pasado una vuelta entera**. Es como la edad. Durante tu primer año tienes 0, y el día que lo terminas ya has vivido uno. Sin el `+ 1`, dirías que la primera foto se hizo antes de empezar.

*(En el «Tu turno 5» hay que llenar una lista con 0, 15, 30, 45 y 60 usando `range(5)`. Haz una tabla con el número de vuelta a un lado y lo que quieres al otro, y busca qué cuenta lleva de uno a otro.)*

Una costumbre: si no vas a usar el número de vuelta, la caja se llama `_`, un guion bajo. `for _ in range(10):` quiere decir «diez veces, y no me importa por cuál voy».

### 4.4 · ¿Los datos o los cajones?

Lo vimos en P0.3: si basta con el dato, recorre los datos; si hay que mirar en varios muebles por el mismo sitio, recorre los números de cajón, `for i in range(len(orden)):`.

Piensa en una clase con tres listas en la pared: los nombres, las notas del examen y las del trabajo. Para comparar las dos notas de cada alumno, pones el dedo **a la misma altura** en las tres. Esa altura es la `i`. En la vuelta 0 lees el nombre 0, la orden 0 y la medida 0, los tres del mismo motor.

> **Para qué te servirá.** Mandar una postura a 16 motores y comprobarla es un bucle de 16 vueltas. En el tema 2.5 darás 2.000: postura al azar, esperar, foto, guardar. En el 5.3, el bucle será *mirar, decidir, actuar, recibir una nota*. Y desde la etapa 3, entrenar una red es un bucle dentro de otro. Al final de esta carta verás el primero.

---

## Parte 5 · Los cuatro gestos

### 5.1 · Una sola forma

Casi todos los bucles que escribas en tu vida son uno de estos cuatro. Y los cuatro tienen la misma forma: una caja que se **prepara antes**, se **pone al día dentro** y se **usa después**.

| Gesto | La caja, antes | Dentro, en cada vuelta |
|---|---|---|
| **Sumar** | Una hucha vacía: `suma = 0` | Echar la moneda: `suma = suma + dato` |
| **Contar** | Un contador a cero: `cuantos = 0` | Si se cumple, una raya más: `cuantos = cuantos + 1` |
| **Llenar** | Un álbum sin cromos: `lista = []` | Pegar uno: `lista.append(resultado)` |
| **Quedarse con lo mejor** | Un podio desierto: `mejor = None` | Si gana al del podio, sube y echa al otro |

Los tres primeros ya los has usado. **Sumar**, con las filas de la yema: 0, 284, 489, 604, 665; entre cuatro, la media, 166,25. Python trae `sum` para esto, pero conviene saber hacerlo a mano, porque muchas veces lo que se echa en la hucha no es el dato, sino algo calculado con él: un error, por ejemplo. **Contar**, con los motores que se quedaban lejos. **Llenar**, cada vez que grabas fotos.

*(El «Tu turno 6» es contar en cuántas fotos se ve la yema. Pregunta de cada una: ¿hay dato?)*

### 5.2 · El podio

El cuarto gesto es nuevo, y es la forma más antigua de aprender que existe: **probar, comparar y quedarse con lo que ha funcionado**.

Un concurso de tortillas. Van pasando de una en una, y tú no puedes ver las que faltan. ¿Cómo sabes al final cuál era la mejor? Con un podio de un solo puesto. Llega una tortilla: si supera a la que está en el podio, sube y la otra baja. Si no, se va. Cuando acaba el desfile, la del podio es la mejor.

```python
notas = {"A": 3.1, "B": 7.4, "C": 5.0, "D": 6.9}
mejor = None
mejor_nota = -1
for postura in notas:
    if notas[postura] > mejor_nota:
        mejor = postura
        mejor_nota = notas[postura]
```

| Llega | Su nota | ¿Supera a la del podio? | Podio al acabar la vuelta |
|---|---|---|---|
| A | 3,1 | 3,1 > −1, sí | A, con 3,1 |
| B | 7,4 | 7,4 > 3,1, sí | B, con 7,4 |
| C | 5,0 | 5,0 > 7,4, no | B, con 7,4 |
| D | 6,9 | 6,9 > 7,4, no | B, con 7,4 |

Hacen falta **dos** cajas: quién está en el podio y con qué nota. Si solo guardas el nombre, no sabes qué hay que superar. Y si cambias el nombre pero olvidas cambiar la nota, dejas subir a cualquiera.

¿Por qué empieza la nota en −1? Para que la primera gane seguro. Con el podio vacío, cualquiera vale.

**Rómpelo conmigo.** En robótica, muchas veces la nota es «menos la distancia al objetivo»: cuanto más lejos, peor. Supón que salen −5, −2 y −9. La mejor es −2. Pero ninguna supera a −1. Nadie sube al podio, y el programa contesta `None` con cara de póquer. El truco del −1 daba por hecho que las notas eran positivas, y no lo decía en ningún sitio. Hay un arreglo que vale siempre: `if mejor is None or nota > mejor_nota`. «Si el podio está vacío, o si gana, sube». Fíjate en el orden de las dos preguntas: es la pereza de la Parte 2, trabajando a favor.

Si lo que buscas es lo más **pequeño**, como el menor error, se le da la vuelta a todo: empiezas con un número enorme y preguntas con `<`.

*(Eso es el «Tu turno 7». El cuaderno te avisa de algo muy serio: con los datos del ejercicio, un programa mal escrito también acertaría. Haz la prueba que propone, cambiar un dato. **Acertar una vez no demuestra que esté bien.**)*

### 5.3 · La hucha que se vacía sola

El fallo típico. Míralo bien, porque no da error:

```python
for fila in [284, 205, 115, 61]:
    suma = 0
    suma = suma + fila
print(suma)
```

Sale 61, y tenía que salir 665. ¿Qué ha hecho? Antes de echar cada moneda, **vacía la hucha**. Al final solo está la última. Un escalón de más, y cuatro datos se convierten en uno.

### 5.4 · Saltarse una vuelta, o marcharse

Estás mirando el correo del buzón. Publicidad: a la basura, y **a la siguiente**. Eso es `continue`: deja esta vuelta y coge la carta que sigue. Aparece la carta que esperabas: **dejas de mirar**. Eso es `break`: sal del bucle del todo.

El cuaderno usa los dos con una lista de puntos donde algunos son `None`. Con `continue` se salta las fotos en las que no se ve la yema. Con `break` se queda con la primera en que se ve.

### 5.5 · Mientras

`for` sirve cuando hay un montón de cartas. A veces no lo hay. «Remueve **mientras** haya grumos»: no sabes cuántas vueltas serán. Para eso está `while`:

```python
angulo = 0
ordenes = 0
while angulo < 60:
    angulo = angulo + 25
    ordenes = ordenes + 1
```

| ¿Es menor que 60? | Entonces |
|---|---|
| 0, sí | sube a 25 |
| 25, sí | sube a 50 |
| 50, sí | sube a 75 |
| 75, no | se acabó: 3 órdenes |

Se ha pasado de 60, y es normal. Pregunta **antes** de cada vuelta, nunca en medio. Con 50 la respuesta era que sí, y dio la vuelta entera.

Tiene un peligro. Si dentro nada cambia la respuesta, remueves para siempre. La celda se queda con el asterisco `[*]`. No has roto nada: botón ■. En el curso casi siempre usaremos `for`.

> **Para qué te servirá.** Los hitos dicen «9 de cada 10»: es contar y dividir. En el tema 5.1 la mano aprenderá a pulsar un botón con el podio. En el 5.8 compararás entrenamientos con medias, y aprenderás a distinguir una mejora de la buena suerte. Y en Py0.5b, la mano buscará una postura así, mirándose.

> **Fin del segundo rato.** Haz los apartados 3 y 4 del cuaderno.

---

# Tercer rato

## Parte 6 · Lo mismo, en una línea

### 6.1 · Leer empezando por el medio

Llenar una lista es tan frecuente que Python tiene una abreviatura. Estas dos cosas son la misma:

```python
dobles = []
for orden in ordenes:
    dobles.append(orden * 2)
```

```python
dobles = [orden * 2 for orden in ordenes]
```

La segunda asusta porque empieza por el final. **Léela empezando por el `for`:**

```text
 [ orden * 2   for orden in ordenes ]
   └───┬───┘   └─────────┬────────┘
       │                 └─ 1.º  para cada orden de la lista…
       └─ 2.º  …guarda su doble
```

Es una cinta de fábrica. Por un lado entran naranjas; en medio, a cada una se le hace algo; por el otro lado sale la bandeja llena. Y se le puede poner un inspector que retire las malas, con un `if` al final:

```python
vistos = [p for p in puntos if p is not None]
```

«Para cada `p` de los puntos, **si** hay dato, guárdalo». Así se quitan de un álbum las fotos en las que no se ve la yema.

*(El «Tu turno 8» es una cinta que redondea; ojo, `28.601` sube a 29, porque `round` va al más cercano e `int` corta. El «Tu turno 9» va al revés: deshacer una línea corta en un bucle normal. Si sabes ir en las dos direcciones, ya no hay línea que se te resista.)*

### 6.2 · Preguntar a toda la clase

`all(...)` pregunta: ¿**todos**? `any(...)`: ¿**alguno**? Son el `and` y el `or` para una lista entera.

Con las diferencias 0,9, 0,2, 7,8 y 0,1: ¿todos a menos de 2 grados? No, por el tercero. ¿Alguno a más de 5? Sí, el mismo. ¿Y cuántos a menos de 2? Se suman las respuestas, que valen 1 o 0: tres.

**La rotura de aquí es de las buenas.** ¿Qué contesta `all` si la lista está vacía? Contesta… `True`. «¿Han aprobado todos?». No se ha presentado nadie, así que nadie ha suspendido: sí, todos. Es lógico, y es una trampa. Si un día tu cámara no ve ninguna yema y la lista de errores sale vacía, tu programa dirá que **todos** los errores son pequeños. Un examen sin preguntas lo aprueba cualquiera. Antes de celebrar un «todos», pregunta **cuántos** eran.

### 6.3 · Dos atajos ajenos

Los verás en programas de otros. `enumerate(lista)` te da en cada vuelta el número de cajón **y** lo que hay dentro. `zip(una, otra)` va cogiendo uno de cada lista, como una cremallera que junta los dos lados; de hecho, *zip* es cremallera en inglés. Ahorran la `i`. No hacen nada que no sepas hacer.

¿Cuál usar? La que entiendas mejor. Una línea corta no es más lista: solo es más corta. Si necesitas tres intentos para leerla, escribe el bucle.

> **Para qué te servirá.** Las 16 diferencias de una postura caben en una línea. En el tema 2.5 limpiarás así los datos, y en el 5.8 resumirás montones de entrenamientos. En los programas de aprendizaje automático salen en cada página.

---

## Parte 7 · La página de letras

Este apartado lo tienes ya muy trabajado: es la mesa de juguete de P0.3, con un poco más de mancha. El dibujo es una lista de textos, uno por fila:

```text
            columna
             0 1 2 3 4 5 6 7
           0 . . . . . . . .
           1 . . R R . . . .
     fila  2 . . R R R . . .
           3 . . . R . . A .
           4 . . . . . A A A
           5 . . . . . . . .
```

`dibujo[1][2]` es una `R`: **primero la fila, después la columna**. ¿Por qué hay dos corchetes seguidos? Se leen de izquierda a derecha. `dibujo[1]` abre el cajón 1 del mueble y saca un texto, `"..RR...."`. Y a ese texto se le pide la letra 2. Dos viajes, uno detrás del otro.

El reloj: por cada vuelta del bucle de fuera, el de dentro las da todas. 6 filas por 8 columnas, 48 casillas y 48 preguntas. Las seis `R` echan en la hucha de filas 1, 1, 2, 2, 2 y 3, que suman 11, y en la de columnas, 17. Repartido entre seis: fila 1,83 y columna 2,83. En el centro de la mancha.

Sobre la velocidad, ya sabes: en una foto de verdad hay 172 800 casillas y a Python le cuesta. El cuaderno dice «unas 50 veces más lento que NumPy»; P0.3, en su ejecución guardada, dice 19. Depende del ordenador. La lección es la misma: este método es lento y no esconde nada, y por eso es el mejor para **entender**.

*(El «Tu turno 10» es el centro de la mancha amarilla. Hazlo sin copiar, mirando lo menos posible. El corrector se guarda las espaldas con un `if cuantos > 0`: no reparte entre cero.)*

> **Para qué te servirá.** Detrás de cualquier ordenador que «ve», hasta del más moderno, hay algo que pasa por toda la imagen haciendo la misma pregunta. En el tema 3.8, una red también recorrerá la foto por zonas; lo que cambia es que **la pregunta la aprende ella**. Y en el 5.4 recorrerás una mesa dividida en casillas, para calcular cuánto vale estar en cada una.

> **Fin del tercer rato.** Haz los apartados 5 y 6 del cuaderno.

---

# Cuarto rato

## Parte 8 · Recetas

### 8.1 · Lo que pasa cuando llamas

Una función es una máquina con una boca de entrada y otra de salida:

```text
                    ┌───────────────┐
   60 , 59.1  ───►  │  diferencia   │  ───►  0.9
   lo que entra     └───────────────┘        lo que sale
  (parámetros)                               (return)
```

```python
def diferencia(orden, sensor):
    resta = abs(orden - sensor)
    return round(resta, 1)

error = diferencia(60, 59.1)
```

Sigue el viaje, que es donde se pierde la gente:

1. Python lee el `def` y **solo archiva la ficha**. No calcula nada.
2. Llega a la última línea. Quiere guardar algo en `error`, pero antes tiene que saber qué. Se topa con `diferencia(60, 59.1)`. **Deja la línea a medias**, con el dedo puesto, y se va a buscar la ficha.
3. En la ficha hay dos huecos. El primero, `orden`, recibe el primer número. El segundo, `sensor`, el segundo. Van **por orden**.
4. Hace la resta: 0,9. La redondea.
5. `return`: coge ese 0,9 y **vuelve a donde tenía el dedo**.
6. Termina la línea que dejó a medias: guarda 0,9 en `error`.

Es una llamada de teléfono en medio de una frase. Preguntas, esperas, te contestan, y sigues la frase por donde ibas.

### 8.2 · Los paréntesis dicen «ahora»

`saludo_corto()` cocina. `saludo_corto`, sin paréntesis, es la ficha. Si la imprimes, sale algo como `<function saludo_corto at 0x7f…>`: «esto es una función, guardada en tal estante». El día que veas eso en pantalla sin querer, te faltan unos paréntesis.

Por eso, al ejecutar la celda del taller, la mano no se mueve: solo se archivan fichas. Y por eso `foto()` lleva paréntesis aunque no haya nada dentro. Los paréntesis no son el sitio de los datos. Son el **botón**.

### 8.3 · Enseñar no es entregar

El camarero y el tique, otra vez, ahora con un experimento. Dos recetas que doblan un número:

```python
def doble_que_enseña(x):
    print(x * 2)

def doble_que_entrega(x):
    return x * 2

a = doble_que_enseña(10)
b = doble_que_entrega(10)
```

La primera escribe 20 en pantalla. Tú lo ves, y juras que funciona. Pero en `a` hay `None`: lo dijo en voz alta y volvió con las manos vacías. En `b` hay 20. **Toda función que no entrega nada, entrega `None`.**

*(En el «Tu turno 11», la media de dos números: cuidado con qué se hace antes, la suma o la división. El «Tu turno 13» es una función que calcula bien y no sirve para nada. Ya sabes qué le falta. Python no avisa de este olvido, y es de los más frecuentes.)*

### 8.4 · `return` cuelga el teléfono

En cuanto llega a un `return`, la función se acaba. Lo de debajo no existe. Sirve para dos cosas.

Una, **pararse a tiempo**. «Si el ángulo es demasiado grande, avisa y déjalo aquí». Un `return` a secas, sin nada detrás.

Otra, **poner varios `if` seguidos sin `elif`**. Si el primero contesta, a los demás ni se llega. Es la forma de `de_que_yema_es`, tu función de los colores.

*(El «Tu turno 12» es `recortar`, el pasillo entre 0 y el tope, ahora como función. Dos casos especiales que contestan y se van, y una última línea para todos los demás.)*

### 8.5 · Lo de siempre, salvo que diga otra cosa

En tu bar pides «un café» y te ponen el de siempre. Si quieres otra cosa, lo dices: «con leche». Una función puede tener también «lo de siempre»:

```python
def con_decimales(numero, decimales=1):
    return round(numero, decimales)
```

`con_decimales(59.1234)` usa 1 decimal y da 59.1. `con_decimales(59.1234, 3)` da 59.123. Y puedes decir a qué hueco va cada cosa, con su nombre: `con_decimales(59.1234, decimales=2)`. Así no hay que recordar el orden, y quien lo lea sabrá qué es ese 2.

Aquí se resuelve una duda vieja. Llevas viendo desde P0.1 cosas como `mediapy.show_video(fotos, fps=25)`. Ese `=` **dentro de unos paréntesis** no crea una caja tuya. Rellena un hueco de la receta por su nombre.

> **Para qué te servirá.** Casi todo lo importante del curso será una función. Un **modelo** recibe una orden y devuelve dónde estará la yema. Una **política** recibe lo que ve el robot y devuelve qué hacer (tema 5.5). Una **recompensa** recibe lo que ha pasado y devuelve una nota (tema 5.10). Y el aprendizaje automático consiste en encontrar funciones que nadie sabría escribir a mano. Una neurona es una función pequeña; una red, funciones dentro de funciones (tema 3.4).

---

## Parte 9 · Recetas que se llaman entre ellas

Un robot es un programa enorme, y no hay cabeza donde quepa entero. Se entiende porque está hecho de piezas pequeñas que se fían unas de otras. Hacen falta cuatro ideas.

### 9.1 · Cada receta tiene su propia pizarra

```python
fotos = 3

def grabar():
    fotos = 100
    return fotos + 1

resultado = grabar()
print(fotos, resultado)
```

¿Qué escribe, `3 101` o `100 101`? Escribe **3 101**.

Cuando una función se pone a trabajar, saca su propia pizarra. Escribe ahí sus cajas y, al terminar, **la borra entera**. La `fotos` de dentro y la de fuera son dos cajas distintas que se llaman igual, como dos personas que se llaman Carmen en dos pueblos. Lo único que sale de dentro es lo que se entrega con `return`.

¿Y por qué es una ventaja? Porque puedes usar la receta de otro sin preguntarte qué nombres usó. No te va a pisar nada.

Mirar hacia fuera, en cambio, sí puede. `foto()` usa la cámara y el mundo del simulador, que se crearon antes que ella.

*(El «Tu turno 15» es esto mismo con una `x` dentro y otra fuera. Haz las dos pizarras en un papel. El que contesta 22 ha usado solo una.)*

### 9.2 · Entregar varias cosas

Con comas: `return mayor, diferencias.index(mayor)`. El camarero vuelve con la bandeja, y tú repartes: `cuanto, donde = peor(…)`. El peor error es 7,8 y está en la posición 2. Lo que viaja en la bandeja es una tupla, la que conociste en Py0.2.

*(El «Tu turno 14» pide el menor y el mayor de una lista, los dos a la vez.)*

### 9.3 · Una llama a otra

`mensaje` llama a `es_valido`. `mover` llama a `buscar_yema`, que llama a `es_del_color`. A cámara lenta lo verás como una escalera: cada llamada baja un peldaño y, al terminar, se sube al anterior.

Y aquí está lo que de verdad importa. Cuando lees `buscar_yema`, no tienes que pensar en cómo se decide si algo es rojo. **Te fías.** Cuando cruzas un puente no repasas los cálculos del ingeniero. Las funciones sirven para eso: para pensar en una sola cosa cada vez.

### 9.4 · Prestar una receta

En P0.3 le prestaste tu buscador a otra función, sin paréntesis. Aquí se ve por dentro, en pequeño:

```python
def aplicar(receta, numeros):
    return [receta(n) for n in numeros]

aplicar(doble, [1, 5, 10])        # [2, 10, 20]
aplicar(cuadrado, [1, 5, 10])     # [1, 25, 100]
```

`receta` es un hueco como cualquier otro. Cuando pones ahí `doble`, dentro de la función `receta` **es** `doble`, y `receta(n)` la pone en marcha. `aplicar` no sabe qué cocina. Solo sabe que hay que cocinarlo con cada número.

¿Para qué tanta vuelta? Imagina un entrenador de robots. Recibe dos fichas: «cómo decide este robot» y «cómo se puntúa». Con ellas entrena. Si cambias la ficha de las notas, el **mismo** entrenador enseña **otra cosa**. Es lo que harás en el tema 5.10.

### 9.5 · El corrector no tiene secretos

Con lo que sabes ya puedes leer entero el código de `comprueba`. Es un `if` con cuatro preguntas encadenadas:

1. ¿Siguen ahí los tres puntos? «Todavía no».
2. ¿Es igual que lo esperado? «¡Bien!».
3. ¿Ha salido `None`? «¿Falta un `return`?».
4. ¿No es igual, pero **se escribe** igual? Entonces es de otra clase, como el texto `"60"` y el número 60. «Casi».
5. Si no es nada de eso, «todavía no».

Hay una palabra nueva, `repr`. Es como `str`, pero enseña las comillas. Con `print`, el texto y el número se ven idénticos; con `repr`, uno sale como `'60'` y el otro como `60`.

Hace unos días, ese código era un jeroglífico. Vuelve a mirarlo.

---

## Parte 10 · Seis líneas que aprenden

Ahora, el regalo. Baja el ritmo. No hay ninguna pieza nueva; solo están juntas por primera vez.

### 10.1 · Lo que la mano no sabe

La mano quiere saber una cosa sobre sí misma: **cuántos grados se dobla mi nudillo por cada fila que sube la yema en la foto**. Nadie se lo dice. Tiene tres apuntes de lo que ha vivido:

| La yema subió | El nudillo se movió |
|---|---|
| 10 filas | 3,4 grados |
| 20 filas | 6,8 grados |
| 40 filas | 13,6 grados |

Tú ves la respuesta de un vistazo: 3,4 entre 10, 0,34 grados por fila. La mano no tiene vistazos. Tiene una **creencia**, un número que se llama `k`, y una manera de usarla:

> grados = `k` × filas

Al nacer, `k` vale 0. Cree que las filas no significan nada. Lo que va a hacer es la ducha del hotel: abres, notas que está fría, giras un poco; notas otra vez, giras un poco. **Predecir, ver cuánto fallas, corregir un poquito.**

### 10.2 · La línea que aprende

```python
k = k - 0.0002 * error * filas
```

Es esta. Llevas desde la primera carta esperándola. Y ya la conoces: *lo nuevo = lo de antes + un cambio*. Vamos a desmontar el cambio, que tiene tres trozos.

**El error, con signo menos delante.** `error` es lo predicho menos lo real. Si la mano predice 0 y eran 3,4, el error es −3,4: se ha quedado corta. Y `k` tiene que **subir**. Por eso se resta: restar un negativo es sumar. Si se hubiera pasado, el error sería positivo, y al restarlo `k` bajaría. El signo menos quiere decir «**muévete en contra de tu error**». La cuenta corrige sola hacia el lado bueno, sin un solo `if`.

**Las filas. ¿Por qué se multiplica también por las filas?** El cuaderno dice que la explicación completa llega en el tema 3.3. Es verdad, pero puedo darte la intuición ya. Pregúntate cuánto **manda** `k` en cada apunte. Si subes `k` una centésima, en el apunte de 10 filas la predicción cambia 0,1 grados. En el de 40 filas, cambia 0,4. `k` tiene cuatro veces más mano en el segundo. Así que, cuando el segundo falla, `k` tiene cuatro veces más culpa, y se corrige más. Las filas son el **reparto de la culpa**.

**El 0,0002** es el tamaño del paso: cuánto giras el grifo cada vez. Es pequeño a propósito.

### 10.3 · La primera vuelta, con lápiz

| Apunte | Predice (`k` × filas) | Error | `k` corregido |
|---|---|---|---|
| 10 filas, 3,4° | 0 × 10 = 0 | 0 − 3,4 = −3,4 | 0 + 0,0002 × 3,4 × 10 = **0,0068** |
| 20 filas, 6,8° | 0,0068 × 20 = 0,136 | −6,664 | 0,0068 + 0,0002 × 6,664 × 20 = **0,0335** |
| 40 filas, 13,6° | 0,0335 × 40 = 1,338 | −12,262 | 0,0335 + 0,0002 × 12,262 × 40 = **0,1316** |

Una lectura de sus tres apuntes, y ha pasado de no saber nada a 0,1316. La respuesta era 0,34. Todavía lejos, y en la dirección buena.

Mira ahora qué hace cada apunte con **lo que falta** para llegar, porque es precioso. El de 10 filas recorre siempre un 2 % de lo que falta. El de 20, un 8 %. El de 40, un 32 %. Entre los tres, al acabar una vuelta queda por recorrer un 61 % de lo que faltaba al empezarla. En la siguiente, el 61 % de ese 61 %. Se acerca siempre, cada vez a pasos más cortos, porque cada vez falta menos.

### 10.4 · Quince vueltas

Aquí están las seis líneas que te prometí:

```python
observaciones = [(10, 3.4), (20, 6.8), (40, 13.6)]
k = 0.0
for vuelta in range(15):
    for filas, grados in observaciones:
        error = k * filas - grados
        k = k - 0.0002 * error * filas
```

Dos bucles, uno dentro de otro. El de fuera, quince repasos. El de dentro, los tres apuntes, cada uno repartido en sus dos cajas. Y en el fondo de todo, dos órdenes: mide cuánto te equivocas y corrígete.

El programa del cuaderno es este con un poco de ropa encima. La predicción, `k * filas`, va en una función, `predecir(k, filas)`: es el **modelo**, lo que la mano cree sobre sí misma. Y añade una hucha con los errores de cada vuelta, para que veas cómo va:

| Vuelta | `k` | Error total de la vuelta |
|---|---|---|
| 0 | 0,1316 | 22,326 |
| 1 | 0,2122 | 13,688 |
| 2 | 0,2616 | 8,392 |
| 5 | 0,3219 | 1,934 |
| 10 | 0,3384 | 0,168 |
| 14 | 0,3398 | 0,024 |

**La mano ha averiguado un número que nadie le ha dicho.** Con una resta, dos multiplicaciones y paciencia.

En la hucha, el error se echa sin signo, con `abs`. Si lo echaras con signo, un −3 y un +3 darían cero, y el programa creería que no se equivoca nunca.

Una red neuronal aprende exactamente así. No tiene un `k`: tiene miles, o millones. Cada uno se corrige en contra del error y según su parte de culpa. Eso es todo. El día que alguien te hable de inteligencia artificial como si fuera brujería, acuérdate de esta tabla.

### 10.5 · Rómpelo

El cuaderno te pide que cambies 0,0002 por 0,005. ¿Qué más dará? Corregir más deprisa parece buena idea.

![A la izquierda, con un paso bueno, k sube y se posa en 0,34; con uno demasiado pequeño, sube tan despacio que no llega. A la derecha, con un paso demasiado grande, k se va cada vez más lejos, a un lado y a otro](imagenes/Py0.3_aprender.png)

Mira la cuenta de antes, lo que recorre cada apunte **de lo que falta**. Con el paso nuevo, veinticinco veces mayor, ya no son el 2, el 8 y el 32 %. Son el 50 %, el **200 %** y el **800 %**.

- El primero recorre la mitad de lo que falta: `k` sube a 0,17. Bien.
- El segundo recorre el **doble** de lo que falta. Se pasa y acaba igual de lejos, por el otro lado: 0,51.
- El tercero, **ocho veces** lo que falta. Sale despedido hasta −0,85.

Ahora está mucho más lejos que al empezar, y la vuelta siguiente parte de ahí: acaba en −3,8. La otra, en −14. Y así hasta el infinito.

¿Te suena? Es lo mismo que le pasaba al simulador de C0.1 cuando los pasos eran demasiado gordos. Corregir más del doble de lo que falta no es llegar antes: es alejarse en cada intento. La misma avería, en dos sitios que no se parecen en nada. En el tema 3.11 aprenderás a reconocerla en una red.

Y por el lado contrario, con un paso diez veces menor, `k` va bien encaminado y al acabar las quince vueltas solo ha llegado a 0,16. No se equivoca; no llega.

> **Aprender es predecir, medir el error y corregir un poquito. Muchas veces. Y casi todo el arte está en el «poquito».**

Cuando lo rompas, acuérdate de volver a dejar el 0,0002 y ejecutar otra vez. El último ejercicio usa el `k` que haya en la caja.

*(El «Tu turno 16»: la yema ha subido 30 filas; ¿cuántos grados son? La mano nunca ha visto un caso de 30. Y acierta, porque no se ha aprendido tres casos de memoria: ha aprendido una **regla**.)*

> **Dónde volverá a salir.** Medir el error de un modelo, en el tema 3.2. Por qué se multiplica por las filas, en el 3.3. Lo mismo con miles de números a la vez, en el 3.5. Y antes de todo eso, en Py0.5b, escribirás tú la mano que aprendía en P0.1.

---

## Parte 11 · La chuleta

| Escribes | Qué es | La imagen |
|---|---|---|
| `and`, `or`, `not` | Todas, alguna, lo contrario | El portero |
| `x is not None and …` | Primero si hay, después cómo es | El cartón de leche |
| `if`, `elif`, `else` | Decidir; se queda con la primera que se cumpla | El cruce |
| `a if pregunta else b` | Elegir entre dos valores | Playa si hace bueno; si no, cine |
| `min(max(x, 0), 90)` | Recortar | Suelo y techo |
| `for x in lista:` | Repetir con cada uno | El montón de cartas |
| `range(n)`, `range(a, b)` | Números; el último no entra | Las rebanadas |
| `continue`, `break` | A la siguiente; dejar de mirar | El buzón |
| `while pregunta:` | Repetir mientras | Remover hasta que no haya grumos |
| Sumar, contar, llenar, lo mejor | Los cuatro gestos | Hucha, rayas, álbum y podio |
| `[x * 2 for x in lista if x > 0]` | Llenar una lista en una línea | La cinta con inspector |
| `all`, `any` | ¿Todos?, ¿alguno? | Preguntar a la clase |
| `enumerate`, `zip` | Cajón y dato; uno de cada lista | La cremallera |
| `def nombre(a, b=1):` | Archivar una receta, con «lo de siempre» | La ficha y el bar |
| `return x`, `return a, b` | Entregar y acabar | El tique; la bandeja |
| `receta` sin paréntesis | Un dato que se puede prestar | Prestar la ficha |
| `k = k - paso * error * filas` | Aprender | La ducha del hotel |

---

## Ahora, abre el cuaderno

| Rato | Apartado del cuaderno | En esta carta |
|---|---|---|
| | ¿Te acuerdas? y los dos ayudantes | Recuadro del principio y Parte 1 |
| 1 | 1. Preguntas · 2. Decidir | Partes 2 y 3 |
| 2 | 3. Repetir · 4. Los cuatro bucles | Partes 4 y 5 |
| 3 | 5. En una línea · 6. Recorrer un dibujo | Partes 6 y 7 |
| 4 | 7. Funciones · 8. En equipo · 9. Aprender | Partes 8, 9 y 10 |
| | Chuleta | Parte 11 |

Cada rato pide entre tres cuartos de hora y una hora. Si un día vuelves y no recuerdas dónde estabas, ejecuta la celda de los ayudantes y sigue por el apartado que toque: cada uno prepara todo lo que necesita.

La imagen para llevarte: alguien en la ducha de un hotel, con la mano en un grifo que no conoce. Está fría. Gira un poco. Sigue fría, pero menos. Gira otro poco, menos que antes. Nadie le ha explicado ese grifo. Y a la tercera mañana ya no piensa en él.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La próxima es la de C0.3. Si aquí la mano ha averiguado un número a base de tropezar, allí lo vas a sacar tú de un solo golpe, con una balanza. Y si la Parte 10 no se ha dejado a la primera, dime en qué línea te has parado. Es la parte más importante de las que llevamos, y vale la pena dedicarle otra tarde.
