# Carta del cuaderno Py0.1

## El ayudante que no adivina

*Para leer antes de abrir `Py0.1_python_desde_cero.ipynb`. Va después de la carta de P0.1. No hace falta haber programado nunca.*

---

Querido nieto:

En la carta anterior escribiste `mover("indice", 60)` y una mano te hizo caso. Usaste un idioma sin saber que lo hablabas. Hoy empezamos a aprenderlo desde la primera línea.

El cuaderno Py0.1 no tiene mano, ni vídeos, ni cámara. Solo tú y el ordenador, hablando. Eso lo hace parecer más seco que el anterior, y es una pena, porque dentro lleva escondida la línea más importante de todo el curso. Te aviso cuando lleguemos.

Calcula entre tres cuartos de hora y una hora de lectura. Hay una parada a la mitad, en el mismo sitio en que el cuaderno te propone parar a ti.

---

## Parte 1 · El muro

Imagina que contratas a un ayudante con unas cualidades rarísimas.

- Es **rapidísimo**. Hace millones de cuentas mientras tú parpadeas.
- **No se cansa ni se queja.** Le mandas repetir algo mil veces y lo repite mil veces igual.
- Y **no entiende nada**. No sabe qué quieres. No se imagina lo que has querido decir. Si te comes una coma, no piensa «ah, se le ha olvidado la coma». Se para y te mira.

Con una persona hablas a medias. Le dices «pásame eso», señalas con la barbilla, y te lo pasa. Entre lo que has dicho y lo que querías decir hay un hueco enorme, y lo rellena ella.

Con este ayudante **nadie rellena el hueco**. Lo que no digas, no pasa. Lo que digas mal, pasa mal.

Ese es el muro de hoy: *¿cómo se le habla a alguien que obedece perfectamente y no adivina nada?*

La respuesta es un idioma con muy pocas palabras y unas normas muy estrictas. Se llama **Python**, y es en el que hoy se investiga y se enseña a aprender a los robots. Lo bueno de que sea estricto es que una frase bien escrita solo puede significar una cosa. Nunca tendrás que preguntarte qué ha entendido.

Vamos a aprender cinco cosas, y en este orden: cómo te escucha, cómo te contesta, cómo hace cuentas, cómo recuerda y cómo escribe frases. Con esas cinco se construye todo lo demás.

### Cómo se estudia esto

El cuaderno te da cinco consejos. Los resumo, porque valen para los próximos meses:

1. **Adivina antes de pulsar.** Mira la celda y di en voz alta qué va a salir. Si aciertas, lo has entendido. Si fallas, mejor: acabas de encontrar el sitio exacto donde te faltaba algo. Leer sin adivinar da una sensación de entender que no siempre es verdad.
2. **Haz los ejercicios**, los que llevan el lápiz ✏. Tienen una pista y una solución escondidas. Primero pelea un rato.
3. **Rompe cosas.** Cambia un número, borra una línea. No puedes estropear nada.
4. **Si no entiendes una celda, ponla a cámara lenta.** Hay una herramienta para eso, y te la cuento en la Parte 6.
5. **No memorices.** Quien programa cada día consulta cosas cada día. Hay que saber leer, y saber qué existe. Lo demás se busca.

---

## Parte 2 · Cómo te escucha: la página y la memoria

### 2.1 · Las dos cosas que hay en un cuaderno

En la carta de P0.1 te hablé de un restaurante: la página es la carta, y el kernel es el cocinero que está detrás de la puerta. Hoy hace falta mirar más de cerca a ese cocinero, porque tiene una costumbre que confunde a todo el mundo durante la primera semana.

El cocinero tiene una **pizarra**. En ella va apuntando lo que resulta de cada celda que ejecutas. Eso es la **memoria**. Tú no la ves. Ves la página, que es lo escrito. Y la página y la pizarra **pueden no coincidir**.

Mira este ejemplo, que es el del cuaderno. Hay dos celdas:

```text
      LA PÁGINA (lo que ves)              LA PIZARRA (lo que no ves)

   [1]  angulo = 60          ejecutas ──►   angulo: 60

   [2]  angulo = angulo + 10 ejecutas ──►   angulo: 70
                             otra vez ──►   angulo: 80
                             otra vez ──►   angulo: 90
```

La segunda celda dice «súmale 10 a lo que haya». Si la ejecutas una vez, la pizarra dice 70. Si la ejecutas tres veces, dice 90. Y **en la página no ha cambiado ni una letra**. Quien mire solo la página jurará que el ángulo es 70.

De ahí salen cuatro normas. No las aprendas como normas: mira cómo cada una sale del dibujo.

- **Escribir no es ejecutar.** Si cambias el 60 por un 30 y no pulsas ▶, has cambiado la carta del restaurante, pero nadie ha avisado al cocinero.
- **Manda el orden en que ejecutas**, no el orden en que está escrito. Si ejecutas la segunda celda antes que la primera, el cocinero busca «angulo» en la pizarra y no hay nada.
- **El número entre corchetes cuenta la verdad.** `[1]`, `[2]`, `[3]`… dicen en qué orden se han ejecutado las celdas. Con un asterisco, `[*]`, dice «estoy trabajando».
- **Si te haces un lío, reinicia.** Reiniciar es borrar la pizarra. La página se queda como está. Empiezas de arriba, y vuelve a cuadrar todo.

Esa última es la que más paz da. Cuando algo se comporte de forma rara y no sepas por qué, no te pelees: pizarra limpia y desde arriba.

### 2.2 · Los botones

Están en sitios distintos según dónde abras el cuaderno. Esta tabla es para tenerla cerca, no para aprenderla:

| Quiero… | VS Code | Jupyter | Colab |
|---|---|---|---|
| Ejecutar una celda | ▶ a su izquierda | ▶ arriba | ▶ a su izquierda |
| Borrar los resultados guardados | *Clear All Outputs*, arriba | *Edit → Clear Outputs of All Cells* | *Editar → Borrar todos los resultados* |
| Parar una celda que no acaba | ■ a su izquierda | ■ arriba | ■ a su izquierda |
| Vaciar la pizarra y empezar | *Restart*, arriba | *Kernel → Restart Kernel* | *Entorno de ejecución → Reiniciar sesión* |
| Añadir una celda para probar cosas | *+ Code*, arriba | *+*, arriba | *+ Código*, arriba |
| Ver el índice de apartados | *Outline*, arriba | la lista de la barra izquierda | la lista de la barra izquierda |

También vale siempre *Mayúsculas + Intro* con el cursor dentro de la celda. Y si usas VS Code, acuérdate de elegir el cocinero correcto: **Curso robótica (mano LEAP)**.

El cuaderno te pedirá una cosa al principio que parece tonta: **borra todos los resultados que vienen escritos** (segunda fila de la tabla). Hazle caso. Si el resultado ya está a la vista, no puedes adivinarlo. Es como hacer un crucigrama con las soluciones al lado.

### 2.3 · Los dos ayudantes

Al poco de empezar hay una celda larguísima que parece un jeroglífico. No es para leerla. Prepara dos herramientas y ya está:

**El corrector**, que se llama `comprueba`. Le das tu respuesta y lo que debería salir, y te contesta. Estas son sus frases, para que sepas qué te está diciendo cada una:

| Qué dice | Qué significa |
|---|---|
| «Todavía no: cambia los tres puntos por tu respuesta» | No has tocado el ejercicio |
| «¡Bien!» | Coincide |
| «Sale None, es decir, nada» | Tu respuesta está vacía. Hoy no debería pasarte |
| «Casi… (mira el tipo de dato)» | Parece lo mismo y no lo es. Por ejemplo, el texto `"60"` y el número `60` |
| «Todavía no. Sale… y tiene que salir…» | Te enseña los dos, para que los compares |

**La cámara lenta**, que enseña línea a línea lo que hace Python. La usaremos en la Parte 6.

Usar una herramienta sin saber cómo está hecha es lo normal. Lo haces cada día con el teléfono. Al final de la etapa, en Py0.5b, la abrirás.

> **Para qué te servirá todo esto.** Los cuadernos son tu laboratorio hasta la etapa 13: escribes un poco, ejecutas, miras y cambias algo. Así trabajan también los investigadores. Y que la pizarra se borre al cerrar es la razón de que en el tema 0.4 aprendas a guardar cosas en archivos, y de que en el 2.5, cuando la mano se haga 2.000 fotos, las guardes en disco en vez de repetirlas.

---

## Parte 3 · Cómo te contesta: `print`

### 3.1 · Una ventana en la pared

El ordenador trabaja en silencio. Puede haber calculado algo precioso, que si no le pides que lo enseñe, no te enteras. `print` es la orden de enseñar. En inglés significa «imprimir», y viene de cuando los ordenadores no tenían pantalla y contestaban en papel.

Piensa en una habitación cerrada donde pasan cosas. `print` abre una ventanita. La abres donde quieres, y ves lo que hay en ese momento.

Es la orden más humilde de Python y la que más vas a usar en tu vida. Cuando un programa no haga lo que esperabas, lo primero será poner tres o cuatro ventanitas y ver en cuál deja de verse lo que debería.

### 3.2 · La forma de la frase

```text
   print( "La mano tiene" , 4 , "dedos" )
     │            │         │      │
  la orden     un texto     │   otro texto
                        un número
```

Es la misma forma que `mover("indice", 60)`: **el nombre de la orden y, entre paréntesis, lo que necesita, separado por comas**. Casi todo Python se escribe así. Cuando veas una línea que no conoces, busca primero eso: ¿cuál es el nombre?, ¿qué le están dando?

Si le das varias cosas, las escribe en la misma línea y pone un espacio entre ellas. Tú no tienes que ocuparte de los espacios. Y con los paréntesis vacíos, `print()`, escribe una línea en blanco, que sirve para que el resultado respire.

### 3.3 · Comillas: decirlo o calcularlo

Aquí está el primer escalón serio, y es de los que se quedan para siempre. Mira estas dos líneas:

```python
print("2 + 3")
print(2 + 3)
```

La primera escribe `2 + 3`. La segunda escribe `5`.

La diferencia es la misma que hay entre estas dos peticiones a una persona:

- «Escribe en la pizarra **«dos más tres»**». Y escribe: *dos más tres*.
- «Escribe en la pizarra **dos más tres**». Y escribe: *cinco*.

Las comillas quieren decir **«esto, tal cual, sin pensarlo»**. Lo que va dentro puede ser una cuenta, un nombre, un insulto o una errata. A Python le da igual, porque no lo mira: lo copia.

Sin comillas, Python cree que le has dado algo **que hay que resolver**. Un número se resuelve solo. Una cuenta se calcula. ¿Y una palabra suelta?

### 3.4 · Tu primer error, a propósito

El cuaderno te hace ejecutar esto, avisándote de que va a fallar:

```python
print(Hola)
```

Ponte en el lugar del ayudante. No hay comillas, así que no es un texto que copiar. No es un número. Tiene que ser **el nombre de algo guardado**. Va a la pizarra, busca `Hola`, y no hay nada con ese nombre. Entonces se para y te lo dice:

```text
NameError: name 'Hola' is not defined
```

Traducido: «Problema con un nombre: el nombre *Hola* no está definido».

Verás un bloque de letras de colores que impresiona. No lo leas entero: **ve a la última línea**. Ahí está siempre lo que ha pasado. Lo de arriba solo dice en qué sitio.

Y quiero que cambies la idea que tienes de un error. No es un suspenso. El ayudante estaba haciendo su trabajo, ha llegado a un punto donde no sabía qué querías, y en lugar de inventárselo **te ha preguntado**. El ayudante peligroso sería el que se lo inventa y sigue. De esos errores callados también los hay, y son los malos. Dentro de poco verás uno.

### 3.5 · Notas para personas

Todo lo que va detrás de una almohadilla, `#`, Python no lo lee. Se llama **comentario**:

```python
# Esta línea entera es una nota: no hace nada
print("Esto sí se escribe")   # y esto de aquí tampoco hace nada
```

¿Y para qué escribir algo que el ordenador no va a leer? Para la persona que venga después. Y esa persona, muchas veces, eres tú dentro de un mes, mirando tu propio programa como si lo hubiera escrito un desconocido.

> **Para qué te servirá.** En el tema 0.4, `print` será tu linterna para encontrar el fallo de un programa roto. En el 3.5, mientras una red aprende, escribirás su error cada pocas vueltas para ver si baja. En el 5.8 harás un informe que otra persona pueda repetir, y sin comentarios no podrá.

*(El primer ejercicio, el «Tu turno 1», te pide escribir «En 2 minutos hay 120 segundos» sin escribir tú el 120. Es la idea de las comillas, nada más: una parte se copia, otra se calcula y otra se copia. Tres cosas, separadas por comas. Verás unos puntos suspensivos, `...`, donde va tu respuesta: bórralos y escribe ahí. Si los dejas, saldrá la palabra `Ellipsis`, que es como llama Python a los puntos suspensivos.)*

---

## Parte 4 · Cómo hace cuentas

### 4.1 · Por qué esta parte importa tanto

Un robot, por dentro, es una máquina de hacer cuentas. No es una manera de hablar. Cada dos milésimas de segundo, el simulador calcula dónde estará cada pieza. Lo que decide la fuerza de un motor es una resta y un par de multiplicaciones. Y una red neuronal, esa cosa misteriosa que «piensa», son millones de multiplicaciones y sumas, **las mismas de esta tabla**, repetidas sin parar:

| Se escribe | Se lee | Ejemplo | Resultado |
|---|---|---|---|
| `+` | más | `7 + 2` | `9` |
| `-` | menos | `7 - 2` | `5` |
| `*` | por | `7 * 2` | `14` |
| `/` | dividido entre | `7 / 2` | `3.5` |
| `//` | grupos enteros | `7 // 2` | `3` |
| `%` | lo que sobra | `7 % 2` | `1` |
| `**` | elevado a | `2 ** 3` | `8` |

La multiplicación es un asterisco porque la equis ya es una letra. Y `2 ** 3`, «dos elevado a tres», es 2 × 2 × 2: tres doses multiplicados entre sí.

Dos detalles de imprenta que evitan muchos disgustos:

- **Los decimales van con punto**: `3.5`. La coma ya está ocupada separando cosas.
- **`/` siempre da un número con decimales**, aunque la división salga exacta: `6 / 2` es `3.0`. Python no mira si sobraba algo. Si divides, te da decimales.

### 4.2 · Repartir huevos: `//` y `%`

Estos dos signos asustan y son los más caseros de todos.

Tienes 7 huevos y cajas de 2. ¿Cuántas cajas **llenas** salen? Tres. ¿Cuántos huevos **sobran**? Uno.

```text
   ( ●● )  ( ●● )  ( ●● )   ●
      3 cajas llenas        sobra 1

      7 // 2  →  3          7 % 2  →  1
```

Eso es todo. `//` pregunta «¿cuántos grupos enteros?» y `%` pregunta «¿cuántos sobran?». El signo `%` no tiene nada que ver aquí con los porcentajes. Es una mala suerte del teclado.

¿Y a un robot qué más le dan los huevos? Mira. La mano tiene 16 motores, numerados del 0 al 15 y puestos de cuatro en cuatro: los cuatro primeros son del índice, los cuatro siguientes del corazón, después el anular y después el pulgar.

```text
 motor:       0  1  2  3 │ 4  5  6  7 │ 8  9 10 11 │12 13 14 15
 dedo:          índice   │  corazón   │   anular   │   pulgar
 motor // 4:       0     │     1      │     2      │     3        ← qué dedo
 motor % 4:   0  1  2  3 │ 0  1  2  3 │ 0  1  2  3 │ 0  1  2  3   ← qué puesto en ese dedo
```

Te digo «motor 9» y te pregunto de qué dedo es. Son huevos en cajas de 4: con 9 se llenan **2** cajas y sobra **1**. Dedo número 2, que es el anular (porque empezamos a contar en 0: índice 0, corazón 1, anular 2), y dentro de él, el puesto 1.

La próxima vez que algo vaya en grupos iguales (dedos, semanas, bandejas de tarros), acuérdate: **`//` dice en qué caja estás, y `%`, en qué hueco de la caja.**

*(En «Tu turno 3» te preguntarán por el motor 14. Hazlo primero con huevos, contando con los dedos, y luego escríbelo.)*

Un uso más, que verás mucho: «haz una foto cada 4 pasos». ¿Cómo sabe el programa si en el paso 12 toca foto? Mira si, al repartir 12 en grupos de 4, no sobra nada: `12 % 4` es 0. Toca. En el paso 13 sobra 1. No toca.

### 4.3 · Quién va primero

Si escribes `2 + 3 * 4`, sale 14 y no 20. Python hace como en el colegio: primero las potencias, después multiplicaciones y divisiones, y al final sumas y restas. Los **paréntesis** mandan sobre todos: `(2 + 3) * 4` sí es 20.

Y ahora, el error callado que te prometí. El cuaderno te enseña esta línea, que quiere calcular la media de dos ángulos, 28,6 y 59,1:

```python
media = 28.6 + 59.1 / 2
```

La media de dos números tiene que caer **entre** los dos. Aquí sale 58,15, pegadísima al grande. Es un disparate, y **no hay ningún aviso en rojo**. Python ha hecho exactamente lo que le has dicho. Mira en el orden que manda, dividir antes que sumar, y verás qué mitad ha partido por dos y qué mitad no.

Quédate con la moraleja más que con el arreglo, que lo harás tú en «Tu turno 4». Los errores que se quejan son los buenos. **Contra los que no se quejan solo hay una defensa: saber de antemano, aunque sea a ojo, qué número esperas.** Una media que no cae en medio está mal. Un dedo a 4000 grados está mal. Quien no espera nada se lo cree todo.

### 4.4 · Cuatro órdenes pequeñas

Todas salen en el código de P0.1:

| Orden | Qué hace | Ejemplo | Resultado |
|---|---|---|---|
| `round(x)` | Redondea al entero más cercano | `round(9.7)` | `10` |
| `round(x, n)` | Redondea dejando `n` decimales | `round(59.1234, 2)` | `59.12` |
| `abs(x)` | Quita el signo menos | `abs(-1.4)` | `1.4` |
| `max(…)` y `min(…)` | El mayor y el menor | `max(3, 8, 5)` | `8` |

`abs` viene de «valor absoluto» y merece una frase. Contesta a la pregunta **«¿por cuánto?»** sin importarle **«¿hacia dónde?»**. Si pides 60 grados y el dedo se queda en 59,1, le faltan 0,9. Si se pasa a 60,9, le sobran 0,9. Para saber si el motor es preciso, las dos cosas son igual de malas. Por eso todos los hitos del curso llevan un `abs` dentro.

### 4.5 · Cómo se lee una línea larga

Este es el truco que más te va a servir de toda la carta. Apúntatelo en algún sitio.

Las líneas largas asustan porque uno intenta leerlas como una frase, de izquierda a derecha. Y no están hechas para eso. Se leen **como se abre una muñeca rusa, pero al revés**: empezando por la más pequeña, la de dentro del todo.

¿Cuánto le falta a un dedo que está en 59,1 para llegar a 60?

```text
 round(abs(59.1 - 60), 1)
           └───────┘              1.º  la resta, que es lo de más adentro
 round(abs(-0.9), 1)
       └───────┘                  2.º  abs quita el signo menos
 round(0.9, 1)
 └───────────┘                    3.º  round deja un solo decimal
 0.9
```

En cada paso resuelves un trozo pequeñito y lo **cambias por su resultado**. La línea se va encogiendo. Al final queda un número.

Python hace exactamente eso. Y tú puedes hacerlo con un papel y un lápiz, con cualquier línea del curso, por monstruosa que sea. Ninguna es difícil. Solo son largas.

En P0.1 había una que ahora puedes leer: `round(segundos * 25)`. Con 0,4 segundos: primero 0,4 × 25 = 10, y luego se redondea, 10. Es cuántas fotos hay que hacer en 0,4 segundos si se hacen 25 por segundo.

### 4.6 · La rareza: por qué `0.1 + 0.2` no da `0.3`

Al hacer aquella resta, Python no contesta `-0.9`. Contesta `-0.8999999999999986`. Y si le pides `0.1 + 0.2`, contesta `0.30000000000000004`.

El cuaderno dice que los ordenadores guardan los decimales en binario y que muchos no caben exactos. Es verdad, y es un salto. Lo bajamos.

Empieza por algo que conoces. Escribe **un tercio** con decimales: 0,3333… No acaba nunca. Si solo tienes sitio para cuatro cifras, escribes 0,3333, que **casi** es un tercio. Suma tres veces 0,3333 y te da 0,9999, no 1. No te has equivocado sumando. Es que un tercio no cabe en ese sistema de escritura.

El ordenador tiene el mismo problema con otros números. Imagina que solo puede pagar con unas monedas especiales: de medio, de un cuarto, de un octavo, de un dieciseisavo… cada una la mitad de la anterior. Con ellas, medio euro lo paga exacto. Tres cuartos, también: medio y un cuarto. Pero pídele que pague **una décima**, 0,1:

```text
   monedas que caben                 lleva pagado
   0,0625                            0,0625
   0,0625 + 0,03125                  0,09375
   … + 0,00390625                    0,09765625
   … + 0,001953125                   0,099609375
   … + 0,000244140625                0,099853515625
   …                                 cada vez más cerca, y nunca justo
```

Se puede acercar tanto como quiera, y nunca llega. Así que guarda el mejor «casi» que le cabe. El 0,1 que guarda Python es en realidad 0,1000000000000000055… Es un error ridículo. Pero al sumar dos «casis», a veces asoma la cola.

No es un fallo de tu programa ni de Python: pasa en casi todos los lenguajes. Trae dos consecuencias, y la segunda es de las importantes:

- Los resultados **se redondean** al enseñarlos. Para eso está `round`.
- Dos números con decimales **nunca se comparan esperando que sean idénticos**. Si le preguntas a Python si `0.1 + 0.2` es igual a `0.3`, te dice que no. Se pregunta de otra manera: *¿se diferencian en menos de tanto?* Con un margen.

¿Recuerdas el hito de P0.1, que admitía 2 grados de diferencia? Ahí el margen era por el peso del dedo. Aquí es por las monedas. Pero la costumbre es la misma, y es la costumbre de cualquiera que mida cosas: **un carpintero no pregunta si dos tablas son iguales, pregunta si son iguales al milímetro.** Verás frases así en todos los hitos: «con un 1 % de margen», «con menos de 5 milímetros de error».

### 4.7 · Números con una `e` en medio

Cuando un número es muy grande o muy pequeño, Python lo abrevia:

| Escribe | Quiere decir | Cómo se lee |
|---|---|---|
| `1e-05` | 0,00001 | un 1 con la coma movida 5 sitios a la izquierda |
| `3e-4` | 0,0003 | un 3 con la coma movida 4 sitios a la izquierda |
| `2.5e6` | 2 500 000 | un 2,5 con la coma movida 6 sitios a la derecha |

La `e` no es una letra perdida. Dice «mueve la coma tantos sitios»: con signo menos, a la izquierda, y sale pequeño; sin él, a la derecha, y sale grande.

La trampa es mirar solo el principio. `1.2e-16` parece «uno coma dos» y es prácticamente **cero**. Acostúmbrate a mirar primero el final. Si te encuentras uno de esos después de una resta, suele ser la cola de las monedas: Python te está diciendo «cero» con mala letra.

En la carta de P0.1 viste un `0.00002`, el tamaño del poquito con que la mano corregía su regla. Escrito así sería `2e-5`. En la etapa 3 verás muchos de esos.

*(«Tu turno 2» pide cuántos pasos de 2 milésimas caben en 3 segundos. Es preguntar cuántas veces cabe una cosa dentro de otra, y eso es una división. En el cuaderno ya está hecha para 1 segundo.)*

> **Buen sitio para parar.** Es el fin del rato 1 del cuaderno. Mañana, lo de más jugo: la memoria.

---

## Parte 5 · Cómo recuerda: cajas con nombre

### 5.1 · Una caja y una etiqueta

Hasta aquí el ayudante calculaba, contestaba y se olvidaba. Para hacer algo útil tiene que **guardar**.

```python
angulo = 60
```

Imagina una estantería llena de cajas. Coges una vacía, le pegas una etiqueta que dice `angulo`, y dentro metes un 60. Eso es una **variable**.

```text
     ┌──────────┐
     │    60    │   ← lo que hay dentro: el dato
     └──────────┘
        angulo      ← la etiqueta: el nombre
```

Desde ese momento, cuando escribas `angulo` **sin comillas**, Python irá a la estantería, buscará la etiqueta y usará lo que haya dentro. Ya sabes por qué fallaba `print(Hola)`: no había ninguna caja con esa etiqueta.

Se llama «variable» porque lo de dentro puede variar. La etiqueta se queda y el contenido cambia.

### 5.2 · El signo que miente

Aquí hay un escalón que ha hecho tropezar a millones de personas, y la culpa es de un signo mal elegido.

En el colegio, `=` significaba «es igual a». Era una afirmación: esto y aquello valen lo mismo.

En Python, `=` es una **orden**: «**guarda** lo de la derecha en la caja de la izquierda». Léelo siempre así, en voz alta, hasta que te salga solo. `angulo = 60` no se lee «ángulo es igual a sesenta». Se lee «**en ángulo, guarda sesenta**». Ojalá se escribiera con una flecha:

```text
   angulo  ◄──  60
```

Y Python lo hace siempre en dos tiempos, sin excepción:

1. Resuelve **toda** la parte derecha, hasta que quede un solo dato.
2. Ese dato lo mete en la caja de la izquierda. Si había algo dentro, lo tira.

Guarda ese orden, primero la derecha y luego la izquierda, porque es la llave de lo que viene.

### 5.3 · La línea más importante del curso

```python
fallos = fallos + 1
```

Si la lees con los ojos del colegio, es una barbaridad. ¿Qué número es igual a sí mismo más uno? Ninguno.

Léela con los ojos nuevos, en dos tiempos. Pongamos que en la caja `fallos` hay un 3:

```text
   1. la derecha:     fallos + 1   →   3 + 1   →   4
   2. a la izquierda: en «fallos», guarda 4   (y tira el 3)
```

«Coge lo que hay en la caja, súmale uno y vuelve a guardarlo en la caja». El `fallos` de la derecha es **el de antes**. El de la izquierda es **el de después**. Es la misma caja en dos momentos distintos. El tiempo ha pasado entre medias, y eso el signo `=` del colegio no lo sabía decir.

En general, su forma es esta:

> **lo nuevo = lo de antes + un cambio**

Y ahora escúchame bien, porque es la promesa del principio. Esa línea **es el curso**.

- Es cómo **se mueve** la mano en el simulador: ángulo nuevo = ángulo de antes + un poquito de giro. Lo verás en la carta siguiente, la de C0.1.
- Es cómo **se cuenta** cualquier cosa: aciertos nuevos = aciertos de antes + 1.
- Es cómo **se acumula** la nota de un intento, en la etapa 5: nota nueva = nota de antes + premio.
- Y es cómo **aprende** la mano. Lo viste ya en P0.1, en la ducha del hotel: precio nuevo = precio de antes, menos un poquito de lo que me he equivocado.

Moverse, contar, puntuar y aprender. Cuatro cosas que no se parecen en nada y que por dentro son la misma línea. Cada vez que te encuentres con una fórmula que asuste, busca primero si no será esta, disfrazada. Lo es muchas más veces de las que imaginas.

En internet la verás escrita `fallos += 1`. Es una abreviatura y hace exactamente lo mismo.

### 5.4 · Mirar no es cambiar

Antes de seguir, una celda del cuaderno que tiene su miga:

```python
angulo = 60
print(angulo)
print(angulo + 10)
print(angulo)
```

Sale 60, 70 y… **60**. ¿No le habíamos sumado 10?

No. `angulo + 10` ha cogido lo que había en la caja, ha hecho una cuenta y la ha enseñado. Nadie ha dicho «guárdalo». Mirar dentro de una caja y pensar «esto más diez serían setenta» no cambia lo que hay dentro.

> **Una caja solo cambia cuando hay un `=` y ella está a la izquierda.**

### 5.5 · La caja guarda el resultado, no la cuenta

La última trampa de las cajas, y la más fina. Adivina qué sale antes de seguir leyendo:

```python
angulo = 30
doble = angulo * 2
angulo = 50
print(doble)
```

Mucha gente dice 100. Si el doble es dos veces el ángulo, y el ángulo ahora es 50…

Vamos línea a línea, en dos tiempos cada una:

```text
   angulo = 30           en «angulo», guarda 30
   doble  = angulo * 2   la derecha:  30 * 2 = 60.   En «doble», guarda 60
   angulo = 50           en «angulo», guarda 50
   print(doble)          ¿qué hay en «doble»?  Un 60
```

Sale 60. En la caja `doble` **no se guardó la frase** «dos veces el ángulo». Se guardó un 60, pelado, sin memoria de dónde venía. Que después cambie `angulo` no le importa, porque ya no tienen nada que ver.

Si has usado una hoja de cálculo, esto choca, porque allí cambias una casilla y las demás se recalculan solas. La hoja de cálculo guarda **recetas**. Las cajas de Python guardan **platos ya cocinados**. Si cambias la receta, el plato que está en la mesa no se entera: hay que volver a cocinar.

*(«Tu turno 5» te pide mover un dedo dos veces con «lo nuevo = lo de antes + un cambio», y «Tu turno 6» te pide adivinar cuánto vale una caja después de cuatro líneas. Para este segundo, el mejor método es el papel: una columna por caja, una fila por línea, y rellenar de arriba abajo. Es lo que acabo de hacer yo.)*

### 5.6 · Cómo poner nombres

- Letras, números y la raya baja, `_`. Sin espacios: `mi_angulo`, no `mi angulo`. Con un espacio, Python vería dos cosas.
- No pueden **empezar** por un número: `postura2` sí, `2postura` no.
- **Mayúsculas y minúsculas son distintas.** `angulo` y `Angulo` son dos cajas.
- Python admite tildes y eñes, pero en el curso no las ponemos en los nombres, para que el código se pueda escribir en cualquier teclado. Por eso `"indice"` iba sin tilde.
- Los nombres en MAYÚSCULAS, como `PASOS_POR_FOTO`, son un aviso entre personas: «esto es un ajuste, no lo cambies a mitad de camino». Python no lo impide.
- **No uses el nombre de una orden.** Si escribes `max = 5`, has pegado la etiqueta `max` en una caja con un 5, y has tapado la orden que buscaba el mayor. La próxima vez que la uses, Python dirá que un 5 no sabe buscar nada. Si te pasa, reinicia la pizarra.

Y elige nombres que se expliquen solos. `angulo_real` se entiende dentro de un mes. `x2`, no.

Si trabajas en VS Code, hay un botón arriba, *Jupyter Variables*, que abre la estantería: una tabla con todas las cajas que hay ahora mismo en la pizarra y lo que llevan dentro. Es ver lo que no se ve. Pruébalo.

---

## Parte 6 · La cámara lenta

Cuando un mecánico quiere saber por qué salta una cadena, la hace girar despacio con la mano. Aquí se puede hacer lo mismo con un programa.

Escribes `%%camara_lenta` en la **primera línea** de una celda, y en lugar de ejecutarla de golpe, el ordenador te da una tabla con lo que ha pasado en cada línea. Con esta celda:

```python
%%camara_lenta
fallos = 0
fallos = fallos + 1
fallos = fallos + 1
print("Fallos contados:", fallos)
```

sale algo así:

| Paso | Línea que se ejecuta | Cómo quedan las cajas | En pantalla |
|---|---|---|---|
| 1 | `fallos = 0` | fallos = **0** | |
| 2 | `fallos = fallos + 1` | fallos = **1** | |
| 3 | `fallos = fallos + 1` | fallos = **2** | |
| 4 | `print("Fallos contados:", fallos)` | fallos = 2 | Fallos contados: 2 |

Las cajas que acaban de cambiar salen en amarillo. En el paso 4 ninguna está en amarillo, porque `print` mira y no toca.

Fíjate en los pasos 2 y 3: **es la misma línea**, letra por letra, y hace cosas distintas, porque la caja ya no contenía lo mismo. Ahí está la pizarra trabajando.

Es la mejor respuesta que existe a «no entiendo qué hace esto». Sirve en este cuaderno y en los otros de Python de esta etapa, también en tus ejercicios. Si la celda da muchísimas vueltas, solo enseña los 60 primeros pasos.

---

## Parte 7 · Cómo escribe frases: los textos

### 7.1 · El pegamento

Los textos parecen lo menos robótico del mundo. Y sin embargo, MuJoCo conoce cada pieza, cada motor y cada sensor **por su nombre**, y un nombre es un texto. Los archivos se llaman con textos. Los resultados que enseñes a otra persona serán textos. Son el pegamento entre los números y la gente.

Un texto va entre comillas. Da igual dobles, `"así"`, o simples, `'así'`, mientras abras y cierres con las mismas. Los programadores lo llaman *string*, que en inglés quiere decir «cuerda» o «ristra»: una ristra de letras, una detrás de otra.

### 7.2 · Pegar

El signo `+` entre dos textos los **pega**:

```python
titulo = "orden " + str(angulo) + " grados"
```

Con `angulo` valiendo 30, sale `orden 30 grados`.

Hay tres cosas que mirar en esa línea.

**Los espacios los pones tú.** `print` metía espacios entre las cosas; `+` no mete nada. Por eso pone `"orden "`, con un espacio dentro de las comillas, al final. Sin él saldría `orden30grados`.

**¿Qué es ese `str(…)`?** Es la abreviatura de *string*. Convierte un número en texto. ¿Y por qué hace falta? Prueba a ponerte otra vez en el lugar del ayudante. Le dices `"orden " + 30`. El signo `+` sabe hacer dos trabajos: **sumar** números y **pegar** textos. Aquí hay uno de cada. ¿Sumo o pego? No lo sabe. Y como no adivina, se para.

El número 30 y el texto `"30"` son cosas distintas, aunque en pantalla se vean igual. Con uno se hacen cuentas, `3 + 4` son 7. El otro es un dibujo de cifras, y `"3" + "4"` es `"34"`. Con `str` le dices: «trátalo como dibujo».

**`len(titulo)`** dice cuántos caracteres tiene la ristra. Viene de *length*, longitud. Cuenta también los espacios: `orden 30 grados` tiene 15.

En el taller, los nombres de los motores se fabrican pegando: `"if_mcp"` y `"_act"` dan `"if_mcp_act"`, que es como llama MuJoCo al motor del nudillo del índice. *(«Tu turno 7» es fabricar otro: cuatro trozos, y uno de ellos es solo una raya baja.)*

### 7.3 · Órdenes que cuelgan de un punto

Hasta ahora las órdenes se escribían delante: `len(texto)`. Los textos traen además unas órdenes propias que se escriben **detrás, con un punto**:

| Método | Qué hace | Ejemplo | Resultado |
|---|---|---|---|
| `.lower()` | Todo a minúsculas | `"Índice".lower()` | `"índice"` |
| `.upper()` | Todo a mayúsculas | `"pulgar".upper()` | `"PULGAR"` |
| `.strip()` | Quita los espacios de los extremos | `"  pulgar ".strip()` | `"pulgar"` |
| `.replace(a, b)` | Cambia cada `a` por `b` | `"3.5".replace(".", ",")` | `"3,5"` |

Se llaman **métodos**. ¿Por qué con un punto? Porque son cosas que **ese tipo de dato sabe hacer**. Un perro sabe ladrar, un reloj no. Un texto sabe ponerse en mayúsculas; un número, no. El punto se lee «tú, texto, haz esto»: `"pulgar".upper()`, «*pulgar*, ponte en mayúsculas».

Se pueden poner en fila, y cada uno trabaja con lo que le deja el anterior, como en una cadena de montaje:

```text
 "  Índice ".lower().strip().replace("í", "i")

    "  Índice "      entra
    "  índice "      .lower()   : a minúsculas
    "índice"         .strip()   : fuera los espacios
    "indice"         .replace() : la í por una i
```

Esa línea es la primera que ejecuta `mover`, en P0.1. Es la razón de que la mano te entienda igual si escribes «Índice», «índice » o «indice». Alguien pensó en tus despistes antes de que los tuvieras. Fíjate en que el orden importa: si el `.replace` fuera el primero, buscaría una `í` minúscula en «Índice», que la lleva mayúscula, y no cambiaría nada.

Y ahora, el escalón. Los métodos de un texto **no lo cambian**. Te devuelven otro nuevo, y el de antes se queda como estaba:

```python
dedo = "  Índice "
dedo.lower()           # calcula el texto nuevo… y se pierde
dedo = dedo.lower()    # ahora sí: lo guarda encima
```

Te suena, ¿verdad? Es lo de la Parte 5: **una caja solo cambia cuando hay un `=` y ella está a la izquierda.** No es una regla nueva. Es la misma.

### 7.4 · Frases con huecos: las *f-strings*

Pegar con `+` y `str()` cansa enseguida. Hay una manera mejor, que es la del formulario: una frase ya escrita con huecos para rellenar.

```python
print(f"El {dedo} va a {angulo} grados, la mitad de {angulo * 2}")
```

Se pone una `f` pegada a la primera comilla (de *format*, dar formato), y dentro del texto, cada pareja de llaves `{ }` es un hueco. Python mira lo que pone dentro, lo resuelve y escribe el resultado. Con `dedo` valiendo `"pulgar"` y `angulo` valiendo 40:

```text
El pulgar va a 40 grados, la mitad de 80
```

En el último hueco había una **cuenta**, y la ha hecho. Dentro de las llaves cabe cualquier cosa que Python sepa resolver.

Piensa en las llaves como lo contrario de las comillas. Las comillas decían «cópialo sin mirar». Dentro de una *f-string*, las llaves dicen «**esto sí, míralo**».

Los dos despistes clásicos: si te salen las llaves escritas tal cual, se te ha olvidado la `f`. Y si el texto grande va con comillas dobles, los textos de dentro de los huecos van con simples, `'índice'`, para que Python no crea que ahí se acaba la frase.

### 7.5 · Decir cómo quieres verlo

Detrás de lo que pones en el hueco puedes añadir dos puntos y una instrucción de presentación. Es lo que hace que una tabla salga recta en vez de bailando:

| Formato | Qué pide | Ejemplo | Resultado |
|---|---|---|---|
| `{x:.2f}` | Con 2 decimales | `f"{3.14159:.2f}"` | `3.14` |
| `{x:3d}` | Un entero que ocupe 3 sitios | `f"{7:3d}"` | `  7` |
| `{x:>8}` | Que ocupe 8 sitios, pegado a la derecha | `f"{'hola':>8}"` | `    hola` |
| `{x:8s}` | Un texto que ocupe 8, pegado a la izquierda | `f"{'hola':8s}"` | `hola    ` |
| `{x:04d}` | Un entero de 4 cifras, con ceros delante | `f"{7:04d}"` | `0007` |

No los memorices. Quédate con la idea: **delante de los dos puntos, qué; detrás, cómo.** Las letras del final dicen de qué tipo de cosa hablas: `f` para números con decimales, `d` para enteros, `s` para textos.

Mira para qué sirve:

```text
  índice: fila 284
  pulgar: fila  61
```

El 61 lleva un espacio delante porque le hemos dicho que ocupe tres sitios, como el 284. Así las cifras quedan unas debajo de otras y el ojo las compara sin esfuerzo. Una tabla torcida esconde los errores; una recta los enseña.

Los ceros de `0007` tienen otro motivo. Cuando la mano se haga 2.000 fotos en el tema 2.5, se llamarán `balbuceo_0001.png`, `balbuceo_0002.png`… Sin los ceros, el ordenador, que ordena los nombres letra a letra, pondría la foto 10 delante de la 2.

*(«Tu turno 8» es una frase con dos huecos, y a uno de ellos hay que pedirle un solo decimal.)*

> **Para qué te servirá.** En el tema 2.1 recorrerás las 16 articulaciones fabricando sus nombres con textos pegados. En el 5.8 y el 13.1 harás informes con números bien alineados. Y muy al final, en el 10.8, la orden al robot será una frase entera, «coge el cilindro rojo», y habrá que convertirla en movimiento.

---

## Parte 8 · Dónde se rompe

En todas las cartas te enseño dónde deja de funcionar lo que has aprendido. Hoy es corto, porque es una sola idea vista desde cuatro sitios.

| Escribes | Esperabas | Pasa | Por qué |
|---|---|---|---|
| `28.6 + 59.1 / 2` | La media | 58,15, sin avisar | Divide antes de sumar |
| `doble` después de cambiar `angulo` | El doble nuevo | El de antes | Se guardó el resultado, no la cuenta |
| `dedo.lower()` a secas | Que `dedo` cambie | Sigue igual | Nadie lo ha guardado |
| Ejecutar dos veces `angulo = angulo + 10` | 70 | 80 | La pizarra se acuerda; la página, no |

En los cuatro casos **no hay error en rojo**. En los cuatro, el ayudante ha hecho al pie de la letra lo que decía la línea. Lo que fallaba era lo que tú creías que decía.

Programar bien consiste, en buena parte, en acercar esas dos cosas: lo que digo y lo que creo que digo. Por eso el cuaderno insiste tanto en adivinar antes de pulsar. Cada vez que tu predicción y el resultado no coinciden, has pillado un sitio donde se separaban.

---

## Parte 9 · Lo que te llevas

| Escribes | Se lee | Parte |
|---|---|---|
| `print(a, b)` | «Enseña a y b» | 3 |
| `# texto` | Nota para personas | 3 |
| `+ - * / // % **` | Cuentas. `//`, cajas llenas; `%`, lo que sobra | 4 |
| `round(x, 2)`, `abs(x)`, `max(…)`, `min(…)` | Redondear, «¿por cuánto?», el mayor, el menor | 4 |
| `caja = valor` | «En caja, guarda valor» | 5 |
| `x = x + 1`, `x += 1` | «Lo nuevo es lo de antes más un cambio» | 5 |
| `%%camara_lenta` | «Hazlo despacio y enséñame las cajas» | 6 |
| `"a" + "b"`, `str(x)` | Pegar textos; convertir en texto | 7 |
| `texto.lower()`, `.strip()`, `.replace(a, b)` | «Tú, texto, ponte en minúsculas…» | 7 |
| `f"vale {x:.2f}"` | Frase con huecos: qué, y cómo | 7 |

El cuaderno acaba con esta misma chuleta. Nadie se la sabe de memoria. Se mira.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| Qué vas a conseguir, y cómo estudiarlo | Parte 1 |
| 1. Cómo funciona una celda | Parte 2 |
| 2. Escribir en pantalla: `print` | Parte 3 |
| 3. Números y cuentas | Parte 4 |
| 4. Variables: cajas con nombre | Partes 5 y 6 |
| 5. Textos | Parte 7 |
| Chuleta | Parte 9 |

Hazlo en dos ratos, y mejor en dos días. Entre un día y otro, la pizarra se borra, así que al volver ejecuta la celda de los ayudantes y sigue por donde ibas. Lo que se estudia en días distintos se queda; lo que se estudia de un tirón se escurre.

Si solo te quedas con una cosa, que sea una caja con una etiqueta y una mano que saca lo que hay dentro, le añade un poco y lo vuelve a guardar. *Lo nuevo es lo de antes más un cambio.* Dentro de dos páginas de cuaderno contará fallos. Dentro de unos meses será una mano aprendiendo.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Si una frase te ha dejado atrás, dime cuál. La siguiente carta es la de C0.1, y en ella vamos a coger esa línea, la de «lo nuevo es lo de antes más un cambio», y a hacer con ella exactamente lo que hace el simulador. A mano. Y nos va a dar lo mismo que a él, hasta el último decimal.
