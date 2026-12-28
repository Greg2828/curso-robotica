# Carta del cuaderno C2.4

## El cuñado que sujeta la torre

*Para leer antes de abrir `C2.4_como_un_punto_acaba_en_un_pixel.ipynb`. Va después de la carta de P2.4.*

---

Querido nieto:

En todas las familias hay una foto en la que alguien **sujeta la torre de Pisa**. Un señor con gorra, los brazos estirados, cara de esfuerzo. Y detrás, a trescientos metros, una torre de catorce mil toneladas, apoyada en sus manos tan campante.

Nos hace gracia porque sabemos que es mentira. Pero piénsalo despacio. ¿La foto miente? No. Cada cosa está exactamente donde la vio la cámara. Ningún píxel está fuera de su sitio. Y aun así, si se la enseñas a alguien que no haya visto nunca una torre, te preguntará de qué está hecha, que pesa tan poco.

Algo se ha quedado por el camino. En la carta anterior aprendiste a calcular dónde cae cada cosa en el cristal. En esta vas a descubrir **qué se pierde** al hacerlo, y las tres maneras que hay de recuperarlo. Una la llevas puesta en la cara.

Una hora de lectura. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P2.4:** píxeles = focal × tamaño / distancia. La focal es lo que hay del ojo al cristal. Las filas se cuentan hacia abajo.
>
> **De C1.4:** el seno es lo que sube un palo de un metro inclinado, y el coseno, lo que avanza. Los ángulos, para NumPy, en radianes.
>
> **De C0.3:** una balanza se despeja.

---

## Parte 1 · El muro

Dos bolas. Mira **solo** la foto de la izquierda, y contesta: ¿cuál es mayor, la roja o la azul?

![A la izquierda, una bola roja y una azul que se ven del mismo tamaño. A la derecha, las mismas bolas vistas desde arriba: la azul es mucho mayor y está mucho más lejos](imagenes/C2.4_dos_bolas.png)

Iguales, ¿no? Ahora mira la de la derecha. Son las mismas, vistas desde el techo. El ojo de antes está abajo, fuera de la foto, mirando hacia arriba. La azul es **cuatro veces más grande**. Y está **cuatro veces más lejos**.

Una cosa tapa a la otra. Y no hay lupa que lo descubra: en la primera foto **no está**. Le pasa a cualquier ojo. También a cada uno de los tuyos, por separado.

> **¿Qué pierde una foto, y quién nos lo devuelve?**

---

## Parte 2 · Una cámara con una caja de zapatos

### 2.1 · Hazla

Coge una caja de zapatos. En un lado corto, un agujerito con un alfiler. En el de enfrente, recorta una ventana y tápala con papel de calcar. Apunta el agujero hacia la calle, métete debajo de una manta para que no entre luz, y mira el papel.

Ahí está **la calle**. En color. Con sus coches moviéndose. Y **boca abajo**.

Sin pilas, sin lente, sin nada. Se conoce desde hace más de dos mil años. Se llama *cámara oscura*, y de ahí viene la palabra cámara: quiere decir habitación.

### 2.2 · Por qué del revés

![La caja oscura vista de lado. Una flecha a la izquierda, un agujerito en la pared de la caja y la imagen de la flecha, más pequeña y boca abajo, en el fondo. Los dos triángulos tienen la misma forma](imagenes/C2.4_la_caja.png)

La luz va en línea recta. La que sale de la punta de la flecha va en todas direcciones, pero solo un hilito acierta con el agujero. Y el que acierta, viniendo de arriba, sigue recto y cae **abajo**. El que viene de abajo cae arriba. Cada punto de fuera tiene **un solo sitio** al que ir en el fondo. Punto a punto, se dibuja la calle.

En la ventana de tu madre no salía del revés, porque el cristal estaba **antes** del ojo. Las líneas aún no se habían cruzado. Aquí el papel está después. Es el mismo dibujo, dado la vuelta.

Mira los dos triángulos azules, el de fuera y el de dentro. Uno es grande y el otro pequeño, pero tienen **la misma forma**: son el mismo, visto con distinta lupa. Así que sus lados guardan la misma proporción:

$$\frac{\text{imagen}}{\text{fondo}} = \frac{\text{altura}}{\text{distancia}}$$

*(El «Tu turno 1» despeja la imagen, pasando el fondo al otro lado, y le pone un menos delante. El menos quiere decir «boca abajo».)*

Una persona de 1,70 delante de una caja de 30 centímetros de fondo:

| A… | Mide en el papel |
|---|---|
| 1 metro | 51 cm. No cabe |
| 2 | 25,5 |
| 5 | 10,2 |
| 20 | 2,6 |

¿Reconoces la fórmula? Es la de P2.4, letra por letra. La **focal es el fondo de la caja**. Y tu ojo es una caja también. De fondo tiene unos 17 milímetros. Esa persona, a cinco metros, mide en tu retina menos de **6 milímetros**, y está boca abajo. Tu cerebro nunca se ha quejado, porque no la ha visto de otra manera.

### 2.3 · Por qué se inventaron las lentes

El agujerito tiene un problema: la imagen es **muy oscura**. Entra un hilito de luz. ¿Y si lo hacemos más grande?

Entra más luz. Pero entonces, de cada punto de fuera ya no pasa un hilo. Pasa un **manojo**. Y en el fondo ya no pinta un punto. Pinta una mancha del tamaño del agujero. He echado la cuenta para algo que está a cinco metros:

| Agujero | Luz que entra | Cada punto se vuelve una mancha de |
|---|---|---|
| Alfiler, 0,5 mm | 1 | 0,5 mm |
| 1 mm | 4 veces más | 1,1 mm |
| 3 mm | 36 veces más | 3,2 mm |
| 1 cm | 400 veces más | 1 cm. Ya no se ve nada |

O nítido y a oscuras, o claro y borroso. La **lente** se salta el dilema. Es un agujero grande con un cristal que recoge todo el manojo y lo vuelve a juntar en un punto. Lo paga de dos maneras: solo junta bien lo que está a *cierta* distancia, y por eso hay que **enfocar**; y tuerce un poco los bordes.

---

## Parte 3 · La tangente y el zoom

### 3.1 · La tercera pata

En P2.4 la focal salió **386**, midiendo con una regla. ¿Se puede saber sin medir? El plano dice que el ojo abarca **50 grados** de arriba abajo, y que la foto tiene **360 filas**. Con eso basta.

Parte el abanico por la mitad:

![A la izquierda, cuatro rampas que avanzan un metro: a 10 grados suben 0,18, a 25 suben 0,47, a 45 suben 1 y a 60 suben 1,73. A la derecha, el abanico del ojo: a cada lado del centro, 25 grados y 180 filas](imagenes/C2.4_la_tangente.png)

A la derecha tienes medio abanico: **25 grados** y **180 filas**. Falta saber cuánto hay del ojo a la foto. O sea: *una rampa de 25 grados, ¿cuánto tiene que avanzar para subir 180?*

Necesitamos un número que nos diga lo que sube una rampa **por cada metro que avanza**. Ya tienes el seno, lo que sube un palo inclinado, y el coseno, lo que avanza. Pues lo que sube *por cada* metro que avanza es dividir uno entre otro:

$$\text{tangente} = \frac{\text{seno}}{\text{coseno}}$$

Eso es todo. La **tangente** es una **pendiente**, el porcentaje de la señal de tráfico. Un puerto del 12 % sube 0,12 por cada metro. A 45 grados se sube un metro por metro: tangente 1.

La de 25 grados es **0,466**. Si por cada píxel que avanzo subo 0,466, ¿cuánto avanzo para subir 180? 180 / 0,466 = **386**.

¡El número de la regla! Uno midiendo y otro pensando, y nos encontramos en el mismo sitio.

$$\text{focal} = \frac{\text{alto} / 2}{\tan(\text{apertura} / 2)}$$

*(El «Tu turno 2» es esa fórmula. Cuidado con dos cosas: `np.tan` quiere radianes, y hay que partir por la mitad **las dos**, el alto y el ángulo.)*

¿Y si no se parten? No da lo mismo. 360 / tan(50°) son 302, no 386. Mira las rampas: de 25 grados a 50, el doble de ángulo, la tangente pasa de 0,47 a 1,19, **más** del doble. Las rampas se disparan. A 89 grados sube 57 metros por metro. A 90 es una pared, y no hay número que valga.

### 3.2 · El zoom

| Apertura | Focal calculada | Midiendo con la regla |
|---|---|---|
| 20 grados | 1021 | 1024 |
| 50 | 386 | 384 |
| 90 | 180 | 176 |

(Las diferencias, otra vez, son de no poder contar medios píxeles.)

![Las mismas dos bolas con tres aperturas. Con 90 grados se ven diminutas y sobra sitio alrededor; con 28, grandes y casi se salen de la foto](imagenes/C2.4_el_zoom.png)

Ángulo abierto, focal corta: se ven muchas cosas, y pequeñas. Se llama *gran angular*. Ángulo cerrado, focal larga: pocas cosas, y grandes. Es el **zoom**. Cuando una cámara hace zoom de verdad, por dentro está alejando la lente del fondo. Está estirando la caja.

> **Focal grande, zoom. Focal pequeña, gran angular. Siempre se cambia ver mucho por ver grande.**

Y mira las dos bolas en las tres fotos. Con zoom o sin él, **siguen pareciendo iguales**. El zoom no arregla el muro.

---

## Parte 4 · Lo que se pierde

### 4.1 · El cuatro que se va

La fórmula de la columna, en P2.4, tenía dentro esta división: *derecha / delante*. La bola roja está a 10 centímetros a un lado y 50 hacia delante. La azul, a 40 y 200:

```text
   roja:   10 /  50   =   0,2
   azul:   40 / 200   =   0,2
```

El cuatro está arriba y está abajo. Al dividir, se va. Con el tamaño pasa lo mismo, 3 / 50 y 12 / 200. Ahí es, exactamente ahí, donde se pierde.

Imagina una línea recta que sale de tu ojo y se va hacia el horizonte. *Todos* los puntos de esa línea caen en el **mismo píxel**. La gorra del cuñado y la piedra de la torre, si están en la misma línea, son vecinas en la foto. Una foto dice **hacia dónde** está algo. No dice **a qué distancia**.

### 4.2 · Primer remedio: saber cuánto mide

¿Por qué a ti no te engaña el cuñado? Porque sabes lo que mide una torre. Si está tan pequeña, tiene que estar **muy lejos**.

Con las bolitas de la mano igual. Miden 8 milímetros. Si una ocupa 13 píxeles, se le da la vuelta a la fórmula: *distancia = focal × tamaño / píxeles*.

*(El «Tu turno 3» la despeja. La distancia y los píxeles se cambian el sitio.)*

| Bolita | Ocupa | Calculas | Está a |
|---|---|---|---|
| Índice | 13,3 píxeles | 23,2 cm | 23,1 cm |
| Anular | 14,8 | 20,9 | 21,0 |
| Pulgar | 13,4 | 23,0 | 23,0 |
| **Corazón** | **6,6** | **46,9** | **35,1** |

Tres clavadas. Y el corazón, fatal: doce centímetros de más. ¿Qué le pasa?

![Las bolitas del índice y del corazón, ampliadas. La del índice se ve entera. A la del corazón su propia yema le tapa la mitad de abajo](imagenes/C2.4_media_bolita.png)

Su propia yema le tapa media bolita. El ojo ve una bolita **más pequeña**. Y como está convencido de que todas miden 8 milímetros, concluye: *está más lejos*. Es el cuñado al revés. Ha usado bien la fórmula, con un dato que ya no era verdad.

Así que este remedio tiene dos pegas. Hay que saber **de antemano** cuánto mide lo que miras. Y hay que verlo **entero**.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Una caja con un agujero, una rampa que dice lo que sube por metro, y un cuatro que se va al dividir.
>
> A la vuelta, el segundo remedio. Para ese no hace falta saber qué estás mirando.

---

## Parte 6 · Segundo remedio: dos ojos

### 6.1 · El dedo que salta

*Pon el pulgar a un palmo de la nariz. Guiña un ojo. Ahora el otro. Ahora el otro.*

El dedo **salta** sobre el fondo. Estira el brazo y repite: salta mucho menos. Mira una casa a lo lejos: no salta nada.

Llevas toda la vida viendo dos fotos distintas del mundo. Nunca te habías dado cuenta, porque tu cerebro no te enseña las dos: te enseña **la distancia**, que la ha sacado de ese salto. El salto se llama **disparidad**.

### 6.2 · Una resta

![Las fotos del ojo izquierdo y del derecho, separados 6 centímetros. En la del ojo derecho, todo aparece corrido hacia la izquierda](imagenes/C2.4_dos_ojos.png)

Dos ojos iguales, mirando en paralelo, separados 6 centímetros, más o menos como los tuyos. En la foto del ojo derecho, todo está **corrido hacia la izquierda**. Claro: si doy un paso a la derecha, lo que tenía delante me queda a la izquierda.

¿Cuánto se corre? Imagina que una bolita está a 10 centímetros a la derecha del punto medio de los dos ojos, y a 23 de distancia. El ojo izquierdo está 3 más allá, así que para él queda a 13. Para el derecho, a 7:

```text
   ojo izquierdo    239,5  +  386 × 13 / 23   =   457,7
   ojo derecho      239,5  +  386 ×  7 / 23   =   357,0
                                               ─────────
   salto                                         100,7
```

Se restan. El 239,5 se va. Y de 13 y 7 queda **6**: la separación. Da igual que la bolita estuviera a 10, a 2 o a 50 centímetros a un lado. Lo único que sobrevive es lo que separa los ojos, y la distancia:

$$\text{salto} = \text{focal} \cdot \frac{\text{separación}}{\text{distancia}}$$

Es *la misma fórmula de siempre*. El salto es lo que ocuparía en la foto una regla de 6 centímetros puesta a esa distancia.

*(El «Tu turno 4» despeja la distancia. El salto ya viene restado: izquierda menos derecha. Si la restas al revés, saldrán distancias negativas.)*

| Bolita | Salta | Calculas | Está a | Por el tamaño salía |
|---|---|---|---|---|
| Índice | 100 píxeles | 23,2 cm | 23,1 cm | 23,2 |
| **Corazón** | 66 | **35,1** | **35,1** | 46,9 |
| Anular | 110 | 21,1 | 21,0 | 20,9 |
| Pulgar | 101 | 22,9 | 23,0 | 23,0 |

Mira el corazón. Con media bolita tapada, los dos ojos lo clavan. No les importa cuánto mide lo que ven. Vale para una bolita, para una piedra o para algo que no has visto en tu vida. Muchos robots llevan dos cámaras por esto. Se llama **visión estéreo**.

### 6.3 · Hasta dónde llegan

Los píxeles se cuentan de uno en uno. ¿Y si al medir el salto te equivocas en **uno solo**?

| Está a | Salta | Con un píxel de menos, calculas |
|---|---|---|
| 25 cm | 92,6 | 25,3 cm |
| 50 cm | 46,3 | 51,1 |
| 1 metro | 23,2 | 104,5 |
| 3 metros | 7,7 | **344,6** |

A 25 centímetros, tres milímetros de error. A tres metros, casi **medio metro**. El mismo despiste, un píxel.

Hay un ritmo ahí, y es feo. De 25 a 50 centímetros la distancia se dobla, y el error pasa de 0,3 a 1,1: **cuatro veces más**. De 50 a 100, otras cuatro. ¿Por qué cuatro y no dos? Porque se juntan dos males. Al doble de distancia, el salto es la mitad, y un píxel es un trozo el doble de grande de ese salto. Y ese trozo se aplica a una distancia que también es el doble. Dos por dos.

¿Se arregla? Se puede **separar los ojos**. Lo he calculado con tres separaciones:

![Error en la distancia por equivocarse en un solo píxel. Con los ojos a 2 centímetros crece muy deprisa; a 6, menos; a 12, la mitad que a 6](imagenes/C2.4_un_pixel.png)

Con el doble de separación, la mitad de error. Un barco de guerra antiguo tenía un aparato con dos anteojos separados varios metros para medir a cuánto estaba el enemigo. Pero no es gratis. Con los ojos muy separados, lo que tienes cerca lo ve uno y no el otro. A una mano, que trabaja a un palmo, le conviene tenerlos juntitos.

Y fíjate en quién tiene los dos ojos **delante**: los monos, que agarran ramas, el búho y el gato, que cazan. El conejo los tiene a los lados. No necesita saber a cuánto está la zanahoria. Necesita ver venir al búho.

> **Una foto dice hacia dónde. Para saber a qué distancia hace falta algo más: conocer el tamaño, un segundo ojo, o moverse.**

---

## Parte 7 · ¿Y nosotros, que tenemos un solo ojo?

### 7.1 · Dos medias verdades

La mano del curso lleva **uno**. ¿Está condenada?

No. Tiene algo que la foto no tiene: **sabe lo que ha ordenado a sus motores**. De los ángulos de un dedo sale un único sitio posible para la yema. La foto le dice «está en algún punto de esta línea». Los ángulos le dicen «con esta postura, solo puede estar aquí». Juntas, se completan. Será en el 3.6.

### 7.2 · Tercer remedio: moverse

¿Has visto andar a una paloma? La cabeza se queda quieta en el aire, el cuerpo avanza, y de golpe la cabeza da un salto hacia delante. Quieta, salto. Quieta, salto. Tiene los ojos a los lados, y casi no puede usarlos a la vez. Así que hace dos fotos **con el mismo ojo desde dos sitios**. Si el ojo se desplaza 6 centímetros, ha visto lo mismo que dos ojos. Lo usarás en la etapa 10.

Tiene su letra pequeña, y la he medido. Dos ojos miran **a la vez**. Un ojo que se mueve mira en dos momentos. ¿Y si entre foto y foto la cosa se ha movido? Una bolita que está a 25 centímetros, y se corre solo **5 milímetros** hacia un lado, sale a 27,3. Si se corre hacia el otro, a 23,1. El ojo no puede distinguir si ha saltado porque está cerca, o porque ha dado un saltito. Moverse sirve para medir la mesa. Para medir una mosca, dos ojos.

### 7.3 · Cuánto detalle

Una última cuenta. A cierta distancia, cada píxel tapa un trocito del mundo. Lo que sea más pequeño que ese trocito no existe para el ojo.

¿Cuánto tapa? Es la fórmula del tamaño con **un** píxel: *distancia / focal*. Por mil, para tenerlo en milímetros.

*(El «Tu turno 5» es eso.)*

| Qué mira | A | Cada píxel tapa |
|---|---|---|
| Una yema | 25 cm | 0,65 mm |
| La mesa, desde un brazo | 80 cm | 2,07 mm |
| La otra punta del cuarto | 4 m | 10,36 mm |

Para coger un cubo, sobra. Para enhebrar una aguja, no llega. Antes de comprar una cámara para un robot, esta es la **primera** cuenta que se hace. ¿Qué es lo más pequeño que tengo que ver? ¿A qué distancia? Y de ahí sale la cámara. No al revés.

---

## Parte 8 · Los tropiezos de siempre

| El tropiezo | Qué pasa | Cómo es |
|---|---|---|
| No partir la apertura por la mitad | La focal sale mal | `apertura / 2` y `alto / 2`, los dos |
| Meter grados en `np.tan` | Números absurdos | `np.radians` antes |
| «Con más píxeles sabré la distancia» | Se ve más fino, e igual de plano | Otro ojo, moverse, o conocer el tamaño |
| Restar las columnas al revés | Distancias negativas | Izquierda menos derecha |
| Cambiar la resolución y dejar la misma focal | Todo cae fuera de sitio | La focal va en píxeles: con el doble de píxeles, el doble de focal |

La última muerde a todo el mundo alguna vez. El cristal no se ha movido, pero le has puesto una cuadrícula el doble de fina. Contado en cuadritos, está el doble de lejos.

---

## Parte 9 · Lo que está simplificado

- **La cámara de MuJoCo es perfecta**, un agujerito sin lente. Las de verdad curvan las líneas rectas cerca de los bordes. Se mide y se corrige en el 7.5.
- **Los dos ojos miran en paralelo.** Los tuyos se giran un poco hacia dentro para mirar algo cercano, y ese giro también le sirve al cerebro. *Mírate la punta de la nariz y lo notas.*
- **Encontrar la misma bolita en las dos fotos** ha sido fácil, por el color. Con una pared blanca es dificilísimo. ¿Qué punto de una pared blanca es cuál?
- **Tu cerebro usa más pistas**: las sombras, qué tapa a qué, lo que se mueve. Por eso con un ojo tapado no te chocas con los muebles.
- Hay cámaras que miden la distancia de otra forma: lanzan luz y cuentan lo que tarda en volver, o proyectan un dibujo y miran cómo se deforma. Son del 7.6.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques anteriores son los de P2.4.

| Orden | Qué hace |
|---|---|
| `fotografiar_bolas(bolas, ojo, ejes, apertura)` | Un mundo con esas bolas y una cámara, y le hace una foto |
| `medir_regla(distancia, apertura)` | La de P2.4 |
| `desde_un_ojo(movido, postura)` | Mueve el ojo hacia su derecha, **y también el punto que mira**. Así se corre sin girar |
| `distancia_de_verdad(dedo)` | Producto escalar de la flecha ojo-bolita con la dirección en la que mira: el «delante» de P2.4 |
| `dibujar_caja()` | El dibujo de la cámara oscura |

En las celdas hay una cuenta nueva, `2 * np.sqrt(area / np.pi)`. Es el ancho de un círculo a partir de su área. El área es π por el radio al cuadrado; se despeja el radio, y el ancho son dos radios. ¿Por qué no contar los píxeles de una fila y ya está? Porque contando una fila te equivocas en un píxel entero. Contando los ciento cuarenta de la mancha, los errores del borde se tapan unos a otros. Es la media de P2.3, disfrazada.

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Cámara oscura | Una caja con un agujerito que forma una imagen del revés |
| Tangente | Seno entre coseno: la pendiente de un ángulo |
| Gran angular y zoom | Focal pequeña y focal grande |
| Disparidad | Lo que salta una cosa entre lo que ve un ojo y lo que ve el otro |
| Visión estéreo | Medir distancias con dos cámaras |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y ¿cuál es más grande? | Recuadro y Parte 1 |
| 3. La cámara oscura | Parte 2 |
| 4. La tangente y el zoom | Parte 3 |
| 5. Lo que la foto pierde | Partes 4 y 5 |
| 6. Dos ojos | Parte 6 |
| 7. ¿Y nosotros, que solo tenemos un ojo? | Parte 7 |
| 8 y 9. Errores típicos y simplificado | Partes 8 y 9 |
| 10 y 11. Por dentro y palabras | Partes 10 y 11 |

Hora y media. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: una paloma cruzando la plaza. Cabeza quieta, salto. Cabeza quieta, salto. No es que ande raro. Está midiendo.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La mano ya tiene cuerpo, motores de verdad y un ojo propio. Le falta lo único que no se puede atornillar: **experiencia**. En P2.5 se pasará la tarde haciendo posturas al azar y mirándose, dos mil veces, como un bebé en la cuna. Ese álbum es lo que usará para aprender en toda la etapa 3. Si algo de hoy se te atraganta, haz lo del pulgar y los guiños otra vez. La Parte 6 entera está en ese salto.
