# Carta del cuaderno P2.4

## Dibujar en el cristal

*Para leer antes de abrir `P2.4_un_ojo_en_la_mano.ipynb`. Va después de la carta de C2.3.*

---

Querido nieto:

Tu madre, de pequeña, me pintó una ventana entera con rotulador. La mitad de la culpa fue mía. Le había enseñado un truco para dibujar bien una casa sin saber dibujar.

Te pones delante de la ventana. Cierras un ojo. **No muevas la cabeza.** Y repasas con el rotulador, sobre el cristal, lo que ves: por aquí el tejado, por aquí la chimenea, por aquí el árbol. Cuando te apartas, hay una casa perfecta en el cristal. Con su perspectiva y todo. Lo lejano, chiquitito. Lo cercano, grande.

¿Quién la ha dibujado? Nadie. Tú solo has ido marcando **por dónde cruza el cristal** la línea que va de cada cosa a tu ojo.

Eso es una fotografía. Un cristal, un ojo quieto y un montón de líneas rectas. Y si es solo eso, se puede **calcular**. Hoy vas a decir en qué píxel exacto va a aparecer la yema de un dedo **antes** de hacer la foto. Parece magia, y son cuatro cuentas.

Pero primero hay que hacer otra cosa. Hasta ahora, el ojo miraba la mano desde fuera, como tú miras una tele. Hoy se lo **atornillamos**.

Una hora larga. La parada, al final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C2.1:** un sistema de referencia es un origen y unos ejes. Para cambiar de uno a otro, se resta el origen y se hace un producto escalar con cada eje. El producto escalar dice cuánto avanza una flecha en una dirección: `(flecha * eje).sum()`.
>
> **De P0.5:** una foto se lee por columna y fila. La fila se cuenta **hacia abajo**.
>
> **De C2.3:** el ojo sabe dónde está la yema de verdad. El sensor, dónde debería estar.
>
> **De P2.1:** la mano es un árbol: cada pieza cuelga de otra.

---

## Parte 1 · El muro

*Pon tu mano derecha delante de ti, con la palma hacia arriba. Dobla los dedos.*

Lo que ves ahora mismo es lo que, desde hoy, ve ella:

![La mano robótica vista desde encima de su muñeca. A la izquierda, abierta, con los dedos hacia el fondo. A la derecha, cerrada: las yemas vienen hacia el ojo y se ven más grandes](imagenes/P2.4_mi_propia_mano.png)

Los dedos se doblan **hacia el ojo**. Por eso las yemas crecen al cerrarse. El pulgar queda a la derecha. No es una mano ajena vista por la tele: es la suya, vista por ella. En el cine lo llaman *primera persona*.

Si algún día esta mano va montada en un brazo, el ojo irá con ella. Y ahora viene la pregunta:

> **La yema del pulgar está en un sitio del mundo. ¿En qué píxel de la foto va a caer?**

---

## Parte 2 · ¿Dónde se pone un ojo?

### 2.1 · Una línea en el plano

El plano de la mano es un archivo de texto donde cada pieza va **dentro** de otra, como cajas de mudanza. Si metes una taza en la caja de la cocina y te llevas la caja, la taza va contigo. Así que para que el ojo viaje con la palma basta con escribirlo dentro de la palma:

```xml
<body name="palm">
  ...
  <camera name="ojo" pos="..." xyaxes="..." fovy="50"/>
</body>
```

| Trozo | Qué dice |
|---|---|
| `pos` | Dónde está el ojo |
| `xyaxes` | Hacia dónde queda su **derecha** y hacia dónde su **arriba** |
| `fovy` | Cuántos grados abarca de arriba abajo. Es su **apertura** |

Lo del medio merece un segundo. Dicen dónde tiene la derecha y dónde el arriba, y no dicen hacia dónde mira. ¿No falta algo? Haz la prueba. Extiende los brazos: uno señala tu derecha, el otro tu arriba. ¿Puedes mirar hacia más de un sitio, sin mover los brazos ni girar el cuello? No. Con dos flechas, la tercera ya está decidida.

`montar_ojo(sitio, hacia)` escribe esa línea por ti.

### 2.2 · Media batalla

En una fábrica, elegir mal el sitio de la cámara arruina un proyecto entero. No exagero. Si está cerca, la mano choca con ella, o se sale de la foto. Si está lejos, todo se ve diminuto. Y no hay ningún sitio desde el que se vea todo siempre.

He probado unos cuantos. Aquí tienes cuatro:

![Cuatro sitios para el ojo. A 25 centímetros, encima de la palma, solo se ven los nudillos. A 70, la mano entera, diminuta. A un lado, unos dedos tapan a otros. El del curso, por encima y por detrás de la muñeca, ve las cuatro bolitas](imagenes/P2.4_cuatro_sitios.png)

La celda pone cada sitio a prueba con veinte posturas, y le da tres notas:

| Sitio | Ve las cuatro bolitas (pide 19 de 20) | La yema más cercana (pide 12 cm) | Tamaño de una bolita (pide 7 píxeles) |
|---|---|---|---|
| Encima de la palma, a 25 cm | **0** ✘ | **1,1 cm** ✘ | **1,6** ✘ |
| A 70 cm de alto | 20 ✔ | 46,6 cm ✔ | **5,9** ✘ |
| A un lado | **18** ✘ | 19,9 cm ✔ | 11,1 ✔ |
| El del curso | 20 ✔ | 19,3 cm ✔ | 12,9 ✔ |

Lee las notas una contra otra. Para no estorbar, hay que alejarse. Para ver las bolitas grandes, acercarse. Y para que un dedo no tape a otro, ponerse en el lado bueno. Tiran cada una para un sitio. Elegir es eso.

*(El «Tu turno 1» es tuyo de verdad: eliges tres números, en metros. Cuánto hacia delante, que es hacia donde apuntan los dedos; cuánto hacia la izquierda, y cuánto hacia arriba. Los números negativos son hacia atrás y a la derecha. La palma está a 0.1 de altura. Empieza por el que propone, que es el primero de mi tabla, y mira qué le falta. Piensa en dónde tienes tú los ojos respecto a tu mano. Hay muchas respuestas buenas, y el hito usará la tuya.)*

Las **bolitas** de las puntas son **marcadores**. Son las que se ponen los actores en el cine para que el ordenador copie sus gestos. ¿Dónde está el centro de una yema? No se sabe bien, es una cosa grande y rara. ¿Y el de una bolita? Ese sí.

---

## Parte 3 · Lo lejano, pequeño

### 3.1 · Una regla que se aleja

Lo sabes desde que naciste: cuanto más lejos, más pequeño. Vamos a ponerle un número. Una regla roja de 10 centímetros, cada vez al doble de distancia:

![La misma regla de 10 centímetros a 20, 40, 80 y 160 centímetros del ojo: ocupa 194, 96, 48 y 24 píxeles](imagenes/P2.4_la_regla.png)

| Distancia | Píxeles | píxeles × distancia / largo |
|---|---|---|
| 0,2 m | 194 | 388 |
| 0,4 m | 96 | 384 |
| 0,8 m | 48 | 384 |
| 1,6 m | 24 | 384 |

Al **doble** de distancia, la **mitad** de grande. Siempre.

Y mira la última columna. Coge los píxeles, los multiplica por la distancia y los divide entre lo que mide la regla. Sale siempre casi lo mismo: unos **386**. (Baila un poco porque no se pueden contar medios píxeles.) Cuando algo no cambia mientras todo lo demás cambia, acércate, que ahí hay algo.

¿Qué es ese 386? No es de la regla, que ha estado en cuatro sitios. Es **del ojo**. Se puede leer así: *una cosa de un metro, a un metro de distancia, ocupa 386 píxeles*. Se llama **distancia focal**, o focal a secas.

### 3.2 · Está en la ventana

Vuelve al cristal y piensa qué pasa si te alejas de él. Con la nariz pegada, la casa entera te cabe en una moneda de cristal. Tres pasos atrás, la misma casa ocupa media ventana. La casa es la misma. Lo que cambia es **cuánto hay de tu ojo al cristal**.

Eso es la focal: lo lejos que está el cristal del ojo. Solo que aquí se mide en píxeles, que es la cuadrícula de nuestro cristal.

Y ahora la fórmula se escribe sola. Hay un triángulo grande, del ojo a la cosa. Dentro, uno pequeño con la misma forma, del ojo al cristal. Es una regla de tres:

$$\text{píxeles} = \text{focal} \cdot \frac{\text{tamaño}}{\text{distancia}}$$

Una regla de 6 centímetros, a medio metro: 386 × 0,06 / 0,5 = 46,3. La celda la mide después: **46**.

*(El «Tu turno 2» es esa línea. Las dos medidas, en metros. O las dos en centímetros, da igual: al dividir una entre otra, la unidad se va.)*

Una multiplicación y una división. Toda la perspectiva de los pintores del Renacimiento cabe ahí. Y ellos la buscaron con cristales y con hilos, igual que tu madre.

> **En una foto, todo se divide por la distancia.**

---

## Parte 4 · Un respiro

> **Buen sitio para parar.** Una ventana, un ojo quieto, y la focal: lo que hay del ojo al cristal.
>
> Lo que queda son las cuatro cuentas. Dos para mudarse del mundo al ojo, y dos para pasar del ojo al cristal.

---

## Parte 5 · Del mundo al ojo

Para saber dónde cruza el cristal no basta con lo lejos que está la bolita. Hacen falta tres números, **contados desde el ojo**: cuánto queda a su **derecha**, cuánto hacia su **arriba** y cuánto hacia **delante**.

Es dictarle a alguien por teléfono. «El pulgar está en tal sitio del taller» no le sirve a quien está dentro de la cámara, mirando un poco hacia abajo. Hay que decírselo **a su manera**. Y eso ya lo sabes hacer, es la mudanza de C2.1: **restar el origen, y un producto escalar con cada eje**. Lo único nuevo es que ahora hay tres ejes en vez de dos.

Vamos a hacerlo con el pulgar, a mano. En centímetros.

**La resta.** La bolita del pulgar está en (−3,6, −10,6, 20,0). El ojo, en (−15, 0, 40). La flecha que va del ojo a la bolita:

```text
   bolita       −3,6    −10,6     20,0
   ojo         −15,0      0,0     40,0
   ─────────────────────────────────────
   flecha       11,4    −10,6    −20,0
```

O sea: 11,4 hacia delante de la mano, 10,6 hacia la derecha y 20 hacia abajo. Todavía en el idioma del taller.

**Los tres productos escalares.** El ojo mira hacia delante y hacia abajo a la vez, así que sus flechas están inclinadas. Cada una mide 1:

| La flecha del ojo | | Producto escalar con (11,4, −10,6, −20,0) | Sale |
|---|---|---|---|
| Su derecha | (0, −1, 0) | 0 + 10,6 + 0 | **10,6** |
| Su arriba | (0,85, 0, 0,53) | 9,6 + 0 − 10,6 | **−1,0** |
| Su delante | (0,53, 0, −0,85) | 6,1 + 0 + 16,9 | **23,0** |

Ya está. *A tu derecha, 10,6 centímetros. Un centímetro por debajo de tu mirada. Y a 23 de distancia.* Eso lo entiende cualquiera que esté dentro del ojo.

Fíjate en la primera fila. La derecha del ojo es (0, −1, 0), que en el taller es «hacia la derecha». Coinciden, porque el ojo no está ladeado. Las otras dos no coinciden con nada, porque el ojo cabecea hacia abajo.

*(El «Tu turno 3» son esos tres productos escalares. Las tres líneas son iguales, cada una con su eje. La resta ya te la dan hecha. Con las cuatro bolitas verás que el anular sale con el signo menos: queda a la izquierda.)*

---

## Parte 6 · Del ojo al píxel

### 6.1 · Dónde cruza el cristal

Mira la escena desde el techo:

![Vista desde arriba. Del ojo sale una línea hasta la bolita del pulgar, que está a 23 centímetros hacia delante y 10,6 a la derecha. La línea cruza la foto, que está a 386 píxeles, a 178 píxeles del centro](imagenes/P2.4_del_ojo_al_pixel.png)

La línea va del ojo a la bolita. Por el camino, **cruza la foto**. ¿A cuánto del centro? Dos triángulos con la misma forma, uno dentro de otro. El grande avanza 23 y se abre 10,6. El pequeño avanza 386. Se abrirá:

```text
   386  ×  10,6 / 23,0   =   178 píxeles
```

A 178 píxeles **del centro**. Porque lo que tienes justo delante, sin nada a la derecha ni a la izquierda, cruza por el centro.

¿Y qué columna es el centro? La foto tiene 480 columnas, y se cuentan desde el **cero**: de la 0 a la 479. La mitad de 479 es **239,5**. No es una columna, es la raya entre la 239 y la 240: hay 240 a un lado y 240 al otro. Con las 360 filas pasa igual: el centro es **179,5**.

### 6.2 · El menos

$$\text{columna} = 239{,}5 + \text{focal} \cdot \frac{\text{derecha}}{\text{delante}} \qquad \text{fila} = 179{,}5 - \text{focal} \cdot \frac{\text{arriba}}{\text{delante}}$$

En la columna, un más. En la fila, un **menos**. ¿Por qué?

Porque «arriba» crece hacia el techo, y las filas de una foto **crecen hacia el suelo**. La fila 0 es la de arriba del todo. Cuanto más arriba está una cosa, *menor* es su fila. Van al revés, y el menos las reconcilia. Es el despiste número uno de la visión por ordenador. Si las cruces te salen en espejo, arriba lo de abajo, ya sabes qué signo es.

Terminamos el pulgar:

```text
   columna  =  239,5  +  386 ×  10,6  / 23,0   =   417
   fila     =  179,5  −  386 × (−1,0) / 23,0   =   196
```

Menos por menos, más: queda por debajo del centro. Y ahora sí, se hace la foto y se busca la bolita amarilla. Está en la **(418, 195)**.

![A la izquierda, lo que ve el ojo en una postura al azar. A la derecha, la misma foto con cuatro cruces blancas, cada una en el centro de su bolita](imagenes/P2.4_las_cruces.png)

Las cuatro cruces de la derecha se calcularon **antes de mirar**. Cada una cae en el centro de su bolita, con menos de un píxel de fallo, en una foto que tiene 172 800.

*(El «Tu turno 4» son las dos fórmulas. Cuida dos cosas: el menos de la fila, y que se divide entre `delante`, no se multiplica. Al terminar la celda junta tus dos funciones en `predecir`, con un asterisco: `al_pixel(*desde_el_ojo(…), focal)`. El asterisco abre la lista de tres números y los reparte en los tres primeros huecos.)*

Pasar de un punto del espacio a un píxel se llama **proyectar**. Un videojuego lo hace con cada punto de cada cosa, sesenta veces por segundo.

---

## Parte 7 · Cucú

### 7.1 · Tres maneras de no verte

Ponemos un cartón entre el ojo y los dedos. El ojo deja de ver tres bolitas. ¿Han desaparecido?

Para un bebé de tres meses, casi que sí. Por eso el cucú le parte de risa. La cara se va del mundo, y de pronto **vuelve de la nada**. Meses más tarde le empieza a dar igual. Ha aprendido que detrás de las manos seguías estando tú.

La mano tiene con qué saberlo desde hoy. Tiene **lo que predice** y tiene **lo que ve**. Comparando las dos cosas salen tres casos:

| ¿Dónde cae la predicción? | ¿La ve? | Conclusión |
|---|---|---|
| Da igual | Sí | Está **a la vista** |
| Dentro de la foto | No | Está **tapada** |
| Fuera de la foto | No | Está **fuera de la foto** |

La diferencia entre las dos últimas importa muchísimo. «Tapada» quiere decir *mira detrás de algo*. «Fuera de la foto» quiere decir *gira la cabeza*. Sin predicción no hay manera de distinguirlas: en los dos casos, lo único que tienes es que no la ves.

*(El «Tu turno 5» decide si el píxel cae dentro. La columna, de 0 a menos de 480. La fila, de 0 a menos de 360. En Python se puede escribir como en el cuaderno de matemáticas, `0 <= columna < 480`. Y se unen las dos con `and`: tiene que cumplirse todo.)*

### 7.2 · Detrás del cartón

![A la izquierda, un cartón tapa tres bolitas, y las cruces blancas aparecen pintadas sobre el cartón, donde están las yemas que no se ven. A la derecha, al cerrar la mano, las cuatro bolitas salen a la vista con su cruz encima](imagenes/P2.4_cucu.png)

Mira la foto de la izquierda. Tres cruces **pintadas encima del cartón**. Ahí detrás hay tres yemas que el ojo no ve. Y la mano sabe dónde están. En el vídeo del cuaderno, las cruces siguen a los dedos por detrás del cartón, y cuando asoman están justo donde ella decía.

*Cierra los ojos y tócate la punta de la nariz con el dedo.* Has acertado. No veías ni el dedo ni la nariz. Eso es tener una **imagen del propio cuerpo**. La mano acaba de estrenar algo parecido.

---

## Parte 8 · Dónde se rompe

### 8.1 · Alguien le da un golpe a la cámara

El truco de la ventana pedía una cosa: **no muevas la cabeza**. Nuestras cuatro cuentas suponen que el ojo está donde creemos. ¿Y si alguien, limpiando el polvo, le da un codazo?

He hecho dos pruebas. En una, el ojo está **corrido** 5 milímetros a un lado. En la otra no se ha movido del sitio, pero está **girado** un solo grado. En las dos he predicho como si no hubiera pasado nada.

![Fallo de la predicción según la distancia de la bolita. Sin golpe, menos de un píxel y medio. Con el ojo corrido 5 milímetros, 10 píxeles en las bolitas cercanas y 6 en las lejanas. Con el ojo girado un grado, unos 7 a cualquier distancia](imagenes/P2.4_un_golpe.png)

Sin golpe, medio píxel de fallo. Con cinco milímetros, casi diez. Con **un grado**, siete. Son golpes que no verías a simple vista. Una pared entera de cámaras de fábrica se descalibra así, sin que nadie se entere, con las cuentas dando números tan tranquilos.

Pero fíjate en la forma. Con el ojo **corrido**, el fallo depende de la distancia: las cercanas fallan más, las lejanas menos. Con el ojo **girado**, todas fallan más o menos igual. Al asomarte a la ventanilla de un tren pasa lo mismo: los postes de la vía vuelan, y la montaña ni se inmuta. Si en cambio giras la cabeza, se mueve todo a la vez, postes y montaña.

Así que **por la forma de equivocarse se sabe qué ha pasado**. Eso es calibrar una cámara, y lo harás en el 7.5: mirar cómo falla, y deducir el golpe.

(En la carta de P2.1 te conté que una cámara girada falla más cuanto más lejos. ¿En qué quedamos? En las dos cosas. Allí el fallo se medía en centímetros del mundo, y aquí en píxeles. Un píxel es un trocito de *ángulo*, y un mismo ángulo, cuanto más lejos, más centímetros abarca.)

### 8.2 · Lo que tienes a la espalda

Esta la he encontrado enredando, y es de las que se cuelan. Pon una bolita **detrás** del ojo. A la espalda. Dos centímetros a la derecha, uno hacia arriba, y 30 hacia atrás, o sea, *delante = −30*. Las fórmulas no protestan:

```text
   columna  =  239,5  +  386 × 2 / (−30)   =   214
   fila     =  179,5  −  386 × 1 / (−30)   =   192
```

¡La (214, 192)! En pleno centro de la foto. Y `como_esta` diría, muy seria: «tapada». Mandaría a la mano a buscar detrás del cartón algo que tiene en el cogote.

A la mano del curso no le puede pasar, porque sus dedos están siempre delante. Pero en un robot que se pasee por una habitación, hay que hacer una pregunta más antes de proyectar nada: **¿está delante?** La fórmula dice dónde cruza la línea. No dice si la línea sale por la cara o por la nuca.

---

## Parte 9 · Dónde está hoy el aprendizaje

Seamos sinceros. Hoy la mano **no ha aprendido nada**. La geometría se la hemos dado hecha, y encima con dos trampas:

1. **Dónde está la bolita** nos lo ha chivado el simulador. Un robot de verdad solo sabe los ángulos de sus motores. Sacar el sitio desde los ángulos es el 3.6.
2. **Dónde está el ojo** lo sabemos porque lo hemos puesto nosotros. Averiguarlo mirando es el 7.5.

¿Y entonces para qué sirve? Para dos cosas. Es el camino de los ingenieros, y cuando se conoce todo funciona de maravilla. Y nos da la **respuesta correcta**, para corregirle los deberes a la red. Porque en la etapa 3 la red aprenderá este mismo camino **solo mirándose**, sin saber qué es una focal.

**¿Y un bebé?** Tú no has calculado una proyección en tu vida. Tu cerebro aprendió la suya a base de mirarse las manos en la cuna. Y la va retocando. ¿Has estrenado gafas alguna vez? Los primeros días pisas mal los escalones. A la semana ya no. Algo, ahí dentro, ha visto que fallaba y ha corregido la cuenta.

Nuestra fórmula no se retoca. Si alguien le da un codazo a la cámara, fallará siempre, y con toda la seguridad del mundo.

---

## Parte 10 · El hito

**Predecir el píxel de una yema con menos de 2 píxeles de error.**

El hito coge **tu** sitio, le da un golpe a la cámara de hasta 2 centímetros, le cambia la apertura al azar y no te dice la focal. Hay que medirla con la regla. Pide:

1. Que tu regla de los tamaños acierte con la focal nueva. En la prueba del cuaderno salió 352.
2. Diez posturas, cuatro bolitas: de 40 predicciones, al menos **36** a menos de 2 píxeles. Salieron las 40, con un fallo típico de 0,7. (Se perdonan cuatro porque a veces un dedo tapa media bolita. Entonces el ojo ve el centro de *lo que asoma*, que no es el centro de la bolita. Te acordarás de P0.1.)
3. Con un cartón, no confundirse ni una vez entre a la vista, tapada y fuera de la foto.

¿Por qué el golpe no estropea nada aquí, si en la Parte 8 lo estropeaba todo? Porque el hito **te dice el sitio nuevo**. Un golpe solo hace daño si no te enteras.

| Línea | Cómo leerla |
|---|---|
| `azar.uniform(-0.02, 0.02, 3)` | El golpe: hasta 2 centímetros en cada dirección |
| `la_verdad(dedo, con)` | Lo que dice el simulador, sin pasar por tus fórmulas. El solucionario |
| `np.hypot(*(a - b))` | La distancia entre dos puntos de la foto. Pitágoras |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P2.2.

| Orden | Qué hace |
|---|---|
| `mirar_desde(sitio, hacia)` | Las tres flechas del ojo. La de delante va del ojo al punto que mira. La derecha es perpendicular a ella y horizontal. El arriba, perpendicular a las dos: eso lo calcula `np.cross` |
| `montar_ojo(…)` | Abre el plano con `MjSpec`, añade la cámara a la palma con `add_camera` y construye la mano de nuevo. Desde ahí, `foto()` ya usa el ojo nuevo |
| `bolita(dedo)` | `datos.geom(…).xpos`: el sitio exacto de esa pieza en el mundo |
| `probar_sitio(sitio)` | Coloca 20 posturas y apunta las tres notas |
| `medir_regla(distancia)` | Un mundo aparte con una regla roja y nada más. Cuenta los píxeles rojos de la fila 180 |
| `cruces(imagen, puntos)` | Pinta cruces en una copia de la foto |

Un detalle traicionero. En el plano original, la palma está **boca abajo**, y aquí la usamos boca arriba. Lo que para el mundo es «arriba», para la palma es «abajo». Por eso `montar_ojo` les cambia el signo a dos de los tres números antes de escribirlos. Es otra mudanza de sistema, de las que se olvidan.

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El sitio no sirve y la foto sale casi vacía | El ojo está encima de los dedos, o debajo. Sube el tercer número |
| Las cruces salen en espejo, arriba y abajo | La fila es `179.5 -` |
| Las cruces salen todas cerca del centro | Falta multiplicar por la focal |
| Se alejan más cuanto más lejos está el dedo | Multiplicas por `delante` en vez de dividir |
| Salen en cualquier sitio | En `desde_el_ojo` hay un eje repetido |
| «tapada» sale siempre | `dentro` mira solo la columna, o solo la fila |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Apertura, `fovy` | Cuántos grados abarca el ojo de arriba abajo |
| Focal | Lo que hay del ojo al cristal, en píxeles |
| Proyectar | Pasar de un punto del espacio a un píxel |
| Marcador | Una bolita o pegatina para medir bien un punto |
| Primera persona | Ver el cuerpo desde donde lo ve su dueño |

El ojo montado se queda en todos los cuadernos desde hoy. Proyectar vuelve en el 3.6 y el 3.8, para comprobar lo que aprende la red. Predecir y comparar, en el 3.7, para imaginar antes de moverse, y en el 3.9, para notar que algo ha cambiado. Elegir el sitio de la cámara, en el 7.5 y en cualquier instalación de verdad.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y tu mano vista por ti | Recuadro y Parte 1 |
| 3. Dónde se pone un ojo | Parte 2 |
| 4. Cuanto más lejos, más pequeño | Partes 3 y 4 |
| 5. Del mundo al ojo | Parte 5 |
| 6. Del ojo al píxel | Parte 6 |
| 7. Sé que estás ahí | Parte 7 |
| 8. Dónde está el aprendizaje | Partes 8 y 9 |
| 9. Hito 2.4 | Parte 10 |
| 10 a 12. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Unas dos horas. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: una niña con un ojo cerrado, la lengua fuera y un rotulador en la mano, repasando una casa en el cristal. No está dibujando la casa. Está marcando por dónde cruza la luz.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C2.4 hacemos una cámara de verdad con una caja de zapatos y un alfiler, y descubrimos que el cristal de la ventana tiene un secreto: hay algo que se pierde para siempre al dibujar en él. Si de hoy se te resiste algo, será el pulgar de la Parte 5. Cópialo en un papel, con sus nueve números, y hazlo tú. Se entiende con la mano, no con los ojos.
