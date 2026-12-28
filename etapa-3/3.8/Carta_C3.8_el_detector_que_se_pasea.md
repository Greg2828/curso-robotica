# Carta del cuaderno C3.8

## La repasadora de telas

*Para leer antes de abrir `C3.8_el_detector_que_se_pasea.ipynb`. Va después de la carta de P3.8.*

---

Querido nieto:

Una tía mía trabajó treinta años de **repasadora** en una fábrica de telas. Se sentaba delante de una mesa iluminada por debajo, y la tela iba pasando, metros y metros, sin parar. Ella miraba. Y de pronto, zas, ponía el dedo: un nudo. Una mota. Un hilo salido.

Los encontraba en cualquier sitio. En el centro, en la orilla, en la esquina. Y una vez que un aprendiz le preguntó dónde solían salir los fallos, para saber dónde mirar, ella se rio: «Yo no sé **dónde** salen, hijo. Yo sé **cómo son**».

Quédate con esa frase, que es la carta entera.

En P3.8 usaste capas convolucionales porque te lo dije yo. Hoy vas a ver **por qué**. Y empezamos reconociendo una cosa: en aquel cuaderno, una red normal habría acertado casi igual. La diferencia sale en otro sitio, y es enorme.

La carta se lee en una hora escasa. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P3.8:** un filtro es una plantilla que se pasea por la foto, y su mapa dice dónde está lo que busca.
>
> **De C3.4:** contar mandos. Una capa normal tiene *neuronas × (entradas + 1)*.
>
> **De P2.4:** el centro de una mancha.
>
> **De C1.1:** la derivada: cuánto cambia algo de un sitio al de al lado.

---

## Parte 1 · Contar mandos

En una capa normal, **cada** neurona mira **cada** punto de la foto. Coge una foto de móvil: doce millones de puntos y tres colores. Una sola neurona ya tendría **36 millones** de mandos. Una.

Un filtro solo mira un trocito. Y usa **los mismos números** en toda la foto. La foto puede medir lo que quiera, que el filtro no se entera.

Vamos a contar la primera capa de P3.8. Doce filtros de 5 × 5, sobre una foto gris:

```text
     convolucional:   12 filtros × ( 1 mapa × 5 × 5  +  1 sesgo )   =      312
     normal:          12 neuronas × ( 48 × 64 puntos  +  1 sesgo )  =   36 876
```

**Más de cien veces menos.**

¿Y en la segunda capa? Ahí hay una trampa. Le entran doce mapas, y cada filtro los mira **todos a la vez**. No es una plantilla de 3 × 3: es un taco de doce plantillas de 3 × 3, una por mapa. 12 × 9 = 108, más el sesgo, 109. Por 24 filtros: 2 616. El de la tabla de ayer.

*(El «Tu turno 1» son las dos fórmulas. En la convolucional, `tamaño ** 2` por los mapas que entran, más uno. Y todo eso por el número de filtros. El que se olvida de los mapas que entran acierta la primera capa y falla todas las demás.)*

Y el ahorro no es lo mejor. Lo mejor es **cuánto practica cada mando**. En una capa normal, el peso que mira la esquina de arriba solo aprende de lo que pasa en la esquina de arriba. Uno de un filtro aprende de **todos los rincones de todas las fotos**. Mi tía no tenía un par de ojos para cada palmo de tela.

---

## Parte 2 · Dos bucles

Una convolución son dos bucles, uno para las filas y otro para las columnas, y dentro un producto escalar. Escríbela una vez en la vida, y no se te olvidará nunca.

A mano, con una fotito de 3 × 4 y un filtro de 2 × 2:

```text
     foto                  filtro
     0   1   2   3         −1   1
     4   5   6   7         −1   1
     8   9  10  11

     primer sitio:    −0 + 1 − 4 + 5   =  2
     uno a la derecha: −1 + 2 − 5 + 6  =  2
     y otro:          −2 + 3 − 6 + 7   =  2
```

Siempre 2. ¿Por qué? Porque ese filtro resta la columna de la izquierda a la de la derecha, y en esta foto cada columna es una más que la anterior, en las dos filas. *1 + 1 = 2.* El filtro está diciendo: **aquí el gris sube, y sube a este ritmo**.

¿Te suena? Lo que cambia algo de un sitio al de al lado. **Es la derivada.** La de C1.1, la del cubo que caía. Allí derivabas en el tiempo. Aquí, en la foto:

![A la izquierda, la foto con un renglón marcado. En el centro, el gris de ese renglón, que sube y baja al cruzar cada dedo. A la derecha, lo que dice el filtro: un pico en cada borde](imagenes/C3.8_un_filtro_es_una_derivada.png)

Un **borde** es un sitio donde el gris cambia deprisa. Buscar bordes es derivar. Pico hacia arriba, empieza un dedo. Pico hacia abajo, se acaba. Todo vuelve.

¿Y el tamaño del mapa? De la foto de 3 × 4 sale uno de 2 × 3. La plantilla no puede ponerse a caballo del borde, así que se pierde un poco por cada lado. Por eso existe el `padding`.

*(El «Tu turno 2» es la línea de dentro. El trozo que empieza en `f` y `c`, del tamaño del filtro, por el filtro, y sumado. Es tu `respuesta` de ayer. Lo que cambia es que el trozo te lo recortas tú.)*

La tuya y la de PyTorch dan lo mismo. La suya va muchísimo más deprisa: a mí me ha salido unas 150 veces. No sabe nada que tú no sepas. Solo que tu bucle, en esa foto pequeña, se para en 2 852 sitios, y en cada uno Python se lo piensa.

---

## Parte 3 · El experimento de la media foto

### 3.1 · Las dos aprendices

Fabricamos fotos con una yema suelta, sobre un fondo con ruido, como la tele antigua sin antena. Y hay dos redes que tienen que decir dónde está. Para aprender les damos 500 fotos, y en todas, **la yema sale en la mitad izquierda**.

Nadie se lo dice. Es una casualidad del entrenamiento. De las que pasan todos los días.

Y luego las examinamos en las dos mitades.

Una es una red **normal**. La otra, **convolucional**: pasea ocho filtros, luego otros ocho, y da un mapa que brilla donde cree que hay una yema.

### 3.2 · De un mapa a un sitio

¿Cómo se pasa de un mapa que brilla a «está en la columna 12»? Con el centro de la mancha, el de P2.4. Pero ahora cada punto cuenta **según lo que brilla**. El que brilla mucho tira mucho.

A mano. Cuatro columnas, de la 0 a la 3, y el brillo repartido: nada, un cuarto, la mitad, un cuarto:

```text
     0 × 0   +   1 × 0,25   +   2 × 0,5   +   3 × 0,25     =     2
```

La columna **2**. Es el balancín: ¿dónde lo apoyas para que no se caiga?

*(El «Tu turno 3» es esa suma de productos. Funciona porque el brillo entero suma 1. Si no, habría que dividir.)*

¿Y quién se encarga de que sume 1? Una función que se llama **softmax**. Coge números cualesquiera, los hace positivos y los reparte. Y es muy de «el ganador se lo lleva casi todo». Dale 1, 2 y 5, y te devuelve 0,02, 0,05 y **0,94**. Por eso los mapas que vas a ver son un puntito en medio de la noche.

### 3.3 · El resultado

| | Mandos | En las suyas | Nuevas, a la izquierda | Nuevas, a la **derecha** |
|---|---|---|---|---|
| Normal | 98 498 | 0,10 | 3,1 | **21,5** |
| Convolucional | **1 825** | 0,24 | 0,23 | **0,20** |

(Son puntos de la foto, que mide 48 de ancho.)

Lee la última columna, y vuelve a leerla.

![Cuatro fotos con una yema. Arriba, una cruz roja con lo que dice la red normal: a la izquierda acierta más o menos, y a la derecha la cruz se queda en la mitad izquierda. Abajo, el mapa de la convolucional: un punto brillante justo en la yema](imagenes/C3.8_la_media_foto.png)

La normal **no tiene ni idea**. La yema está a la derecha, a la vista de todos, y la cruz roja sigue en la izquierda. De media dice «columna 13» cuando está en la 33. Los pesos que miran ese lado no han visto una yema en su vida. Para ellos es una mancha rara.

La convolucional **ni nota la diferencia**. Su filtro es el mismo en toda la foto. Lo que aprende en un sitio, **lo sabe en todos**.

Y tiene cincuenta veces menos mandos. La normal es una fábrica con cien repasadoras, cada una mirando siempre el mismo palmo de tela. Si en su palmo nunca ha salido un nudo, no sabe lo que es un nudo. La convolucional es mi tía.

> **Un filtro que se pasea aprende *qué* buscar, y no *dónde*.**

---

## Parte 4 · ¿Y qué busca, exactamente?

Con un 0,20 en la mano, uno se queda muy contento. «Ha aprendido cómo es una yema». ¿Seguro? Me quedé con la duda, y le hice unas preguntas que no vienen en el cuaderno.

En vez de una yema, le puse en la foto **un rectángulo gris, liso**. Sin forma de nada. Del tamaño de una yema, y un poco más claro que el fondo:

![Arriba, tres fotos: una con una yema, otra con un rectángulo liso más claro que el fondo, y otra con un rectángulo del mismo gris que el fondo. Abajo, los mapas: se enciende en la yema y también en el rectángulo claro](imagenes/C3.8_que_busca_de_verdad.png)

| En la foto hay… | La convolucional falla |
|---|---|
| Una yema | 0,25 |
| Un rectángulo liso, más claro que el fondo | **0,19** |
| Un rectángulo liso, igual de claro que el fondo | 25,9 |
| Una yema tumbada | 2,1 |

**Lo encuentra mejor que a las yemas.** La red no sabe cómo es una yema. Sabe cómo es *algo más claro que el fondo*. ¿Se ha equivocado? No. Ha hecho su trabajo a la perfección. Se le pidió que bajara el error, y en aquellas fotos **no había otra cosa clara**. ¿Para qué iba a molestarse en mirar la forma?

Es la gemela del lazo rojo, otra vez.

¿Y cómo se arregla? Como siempre: enseñándole lo que tiene que **no** confundir. Le puse en cada foto, además de la yema, un rectángulo liso de señuelo, y seguí diciéndole dónde estaba la yema. La de antes, con un señuelo delante, fallaba 10 puntos. La nueva, **0,2**. Ahora sí mira la forma. Porque ahora le hace falta.

Apúntatelo donde lo veas: **una red aprende lo más fácil que sirva para aprobar**. Si quieres que aprenda lo difícil, el examen tiene que exigirlo.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Un filtro cuesta poquísimo, y cada mando practica con todos los rincones. Un borde es una derivada. La que se pasea aprende qué, y no dónde. Y lo que ha aprendido a veces es más tonto de lo que crees: hay que preguntárselo.

---

## Parte 6 · Entonces, ¿por qué fallaba P3.8 al mover el ojo?

Buena pregunta. Si un filtro encuentra las cosas en cualquier sitio, ¿por qué medio centímetro de cámara la dejaba tonta?

Acuérdate del tren. Tres capas que se pasean. Y después, un `Flatten` y una capa **normal**, la de los 147 520 mandos, con un peso para cada casilla del mapa. Ahí se pierde lo ganado. Esa capa ha aprendido que un dedo en **este** rincón quiere decir **estos** milímetros.

¿Está mal hecha? No. **Tiene que ser así.** Le pedíamos un sitio *en el mundo*. Y si mueves el ojo, la misma foto significa otro sitio. Ningún filtro puede arreglar eso, por listo que sea. Hay que **saber dónde está el ojo**, o calibrarlo, como en la etapa 2.

El cuaderno lo mide con las fotos del índice:

| | En fotos nuevas | Con la foto corrida dos puntos |
|---|---|---|
| Normal | **2,8 mm** | 163,2 mm |
| Convolucional | 3,4 | 63,3 |

Con todo quieto, **empatan**. Hasta gana la normal por un pelo. Y al correr la foto, fallan las dos.

No te creas que lo más moderno gana siempre. Hay que saber **para qué** es cada cosa.

---

## Parte 7 · Cuánta foto ve cada neurona

### 7.1 · El teléfono estropeado

Un filtro de 3 × 3 ve nueve puntos. Con nueve puntos no reconoces un dedo ni tú. ¿Cómo lo hace? Porque se **apilan**. Una neurona de la segunda capa mira a 3 × 3 neuronas de la primera. Y cada una de *esas* miraba su propio trozo. Así que, sin haberla visto, le llegan noticias de un trozo de foto mucho más grande.

Es el jefe de una empresa. Habla con tres encargados. Cada encargado habla con tres empleados. El jefe se entera de lo de nueve, y no ha hablado con ninguno.

Lo que alcanza a ver de la foto original se llama **campo de visión**.

### 7.2 · La cuenta

Se llevan dos números en la cabeza, y los dos empiezan en 1:

- `campo`: cuántos puntos ve de lado.
- `salto`: cuántos puntos de la foto hay entre una neurona y su vecina.

En cada capa, el campo crece *(tamaño − 1) × salto*. Y **después**, el salto se multiplica por la zancada. ¿Por qué *tamaño − 1*? Postes y huecos. Con un filtro de 3, además del sitio donde estabas, alcanzas a dos vecinas más, y cada una está a un `salto`.

Con las tres capas de P3.8:

| Capa | Campo | Salto, después |
|---|---|---|
| al empezar | 1 | 1 |
| 5 × 5, zancada 2 | 1 + 4 × 1 = **5** | 1 × 2 = 2 |
| 3 × 3, zancada 2 | 5 + 2 × 2 = **9** | 2 × 2 = 4 |
| 3 × 3, zancada 2 | 9 + 2 × 4 = **17** | 8 |

![La foto pequeña de la mano con tres cuadrados: 5 puntos, 9 y 17 de lado. El último abarca casi un dedo](imagenes/C3.8_campo_de_vision.png)

En la tercera capa, cada neurona ve 17 puntos de lado: casi un dedo entero.

*(El «Tu turno 4» son esas dos cuentas, en ese orden. Si cambias primero el salto y luego el campo, te sale otra cosa. La prueba: dos capas de 3 sin zancada dan 5.)*

Y mira lo que hace la zancada. Diez capas de 3 × 3 sin zancada ven 21 puntos. Las mismas diez, con zancada 2 en la mitad, **187**.

**¿Para qué quieres saber esto?** Porque si un detector tiene que reconocer algo **más grande** que su campo de visión, no puede. Aunque lo entrenes un año. Es intentar leer un cartel de la autopista con la nariz pegada. Cuando una red no vea algo que está clarísimo, es lo primero que se mira.

---

## Parte 8 · Sus filtros

¿Y cómo son los filtros que ha aprendido la buscadora? Los ocho de la primera capa:

![Ocho cuadrados de cinco por cinco con grises de aspecto desordenado](imagenes/C3.8_ocho_filtros.png)

Pues… nada que tenga nombre. Y eso que el mapa era perfecto. Uno esperaría bordes limpios, como los que dibujaste tú. En redes grandes, entrenadas con millones de fotos, sí aparecen. En una tan pequeña, con una sola tarea, no hace falta. La red no busca lo que tú buscarías. Busca **lo que le baja el error**.

Averiguar qué significa cada cosa ahí dentro es todo un oficio. Es el tema 3.10.

---

## Parte 9 · Los tropiezos de siempre

| El error | Qué pasa | Cómo es |
|---|---|---|
| Entrenar con el objeto siempre centrado | Una red normal solo lo ve en el centro | Moverlo, o usar una que se pasee |
| Creer que una convolucional aguanta giros | Un dedo tumbado es otra forma para sus filtros. En mi prueba, diez veces peor | Enseñarle dedos en todas las posturas |
| Campo de visión pequeño | Ve bordes, y no ve el objeto | Más capas, o zancadas |
| Reducir la foto demasiado | El objeto cabe en dos puntos | Que ocupe al menos quince o veinte |
| Usar la más moderna porque sí | Más lenta, e igual de buena | Compararla con la sencilla |

---

## Parte 10 · Lo que está simplificado

- **En los libros de matemáticas** esta operación se llama *correlación cruzada*. La convolución de verdad le da antes la vuelta al filtro. En inteligencia artificial todo el mundo dice convolución. Como el filtro se aprende, da igual hacia dónde esté puesto.
- **Las redes de visión de hoy** tienen decenas de capas, y muchas usan otra idea, la *atención*, que llegará en la etapa 9.
- **La yema suelta sobre ruido** es un juguete. Está hecha así para que se vea una sola cosa. Y ya has visto en la Parte 4 lo que pasa por ser un juguete.

---

## Parte 11 · Por dentro: el código

De consulta. Los bloques anteriores son los de P3.8. Lo nuevo está en el bloque Q.

| Orden | Qué hace |
|---|---|
| `RECORTES` | Cuarenta trocitos de foto con una yema en el centro |
| `fotos_de_una_yema(…)` | Pega un recorte en un sitio al azar, sobre un fondo con ruido |
| `ajustar(red, x, y, epocas, paso)` | El bucle de entrenar de siempre |

| En las celdas | Qué es |
|---|---|
| `class Buscadora(torch.nn.Module)` | Una red hecha a medida. `__init__` crea las capas, y `forward` dice cómo se usan |
| `torch.softmax(…)` | Convierte números cualesquiera en positivos que suman 1. Los grandes se llevan casi todo |
| `np.roll(fotos, 2, axis=2)` | Corre las fotos dos puntos a la derecha. Lo que se sale entra por el otro lado, como en un rodillo |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Convolución | Pasear un filtro por la foto |
| Pesos compartidos | Usar los mismos números en todos los sitios. La repasadora |
| Mapa de calor | Un mapa que brilla donde está lo que se busca |
| Campo de visión, *receptive field* | Cuántos puntos de la foto influyen en una neurona. El jefe y los encargados |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro |
| 2. La cuenta de los mandos | Parte 1 |
| 3. Dos bucles | Parte 2 |
| 4. El experimento de la media foto | Partes 3, 4 y 5 |
| 5. Entonces, ¿por qué fallaba P3.8 al mover el ojo? | Parte 6 |
| 6. Cuánta foto ve cada neurona | Parte 7 |
| 7. Lo que ve la mano: sus filtros | Parte 8 |
| 8 y 9. Errores típicos y simplificado | Partes 9 y 10 |
| 10 y 11. Por dentro y palabras | Partes 11 y 12 |

Hora y media, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una mesa con luz por debajo, metros y metros de tela que pasan, y un dedo que se posa. «Yo no sé dónde salen. Yo sé cómo son».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La mano ya sabe dónde está su yema de **dos** maneras. Porque lo calcula, y porque lo ve. En la carta de P3.9 alguien le cambia un dedo mientras duerme, y no le dice nada. ¿Se dará cuenta? ¿Sabrá cuál es? Si hoy algo se te atraganta, será la tabla del campo de visión, la de la Parte 7.2. Hazla con un lápiz para cuatro capas de 3 × 3, todas con zancada 2. Tiene que salir 31.
