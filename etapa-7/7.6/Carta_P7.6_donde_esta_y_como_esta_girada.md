# Carta del cuaderno P7.6

## Leer las cartas por detrás

*Para leer antes de abrir `P7.6_donde_esta_y_como_esta_girada.ipynb`. Va después de la carta de C7.5.*

---

Querido nieto:

En el bar de Ramón había una baraja viejísima. Y mi tío Elías la leía **por detrás**.

Ponías una carta boca abajo. La miraba, con la cabeza torcida. «Sota de bastos». Le dabas la vuelta. Sota de bastos.

No era magia. Era una baraja sobada, y cada carta tenía lo suyo. Una esquina doblada, una mancha de café, un arañazo. Lo que yo quería saber era cómo se las había aprendido. ¿Quién le había dicho: «esta mancha, el siete de copas»?

—Nadie —me dijo—. Me las digo **yo**.

Por las noches, en casa. Cogía una carta y la miraba por delante. Ya sabía cuál era. La dejaba en la mesa, boca abajo. Se apartaba. Y miraba cómo se **veía**. Otra. Y otra. Novecientas veces.

Fíjate qué listo. La respuesta la sabía siempre, porque la carta la había puesto **él**.

Hoy la mano hace lo mismo con una pieza. La coge, la deja, se aparta y mira.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P7.5:** un píxel es una dirección, no un sitio. Falta la distancia. Y para pasar un punto de la palma al ojo, `(puntos - sitio) @ giro`.
>
> **De P3.8:** una red convolucional busca formas por zonas de la imagen.
>
> **De P6.6:** un giro se dice con dos números, el seno y el coseno. Porque 359 y 1 están al lado, y como números están lejísimos.
>
> **De P7.3:** la mano deja las cosas con un milímetro de error.

---

## Parte 1 · El muro

Un cilindro es fácil. Se mire por donde se mire, es igual. Una **escuadra** en forma de L, no. Para cogerla hay que saber dónde está **y cómo está girada**.

Es lo que hacen a diario los robots que vacían cajas de piezas. Para que una red lo aprenda hacen falta cientos de fotos con la respuesta apuntada al lado: «está aquí, y girada 35 grados».

> **¿Quién apunta las respuestas?**

En muchas empresas, personas. Una a una, con un ratón. Días y días.

---

## Parte 2 · Un ojo que ve distancias

Hoy el ojo es nuevo. En cada píxel, además del color, apunta **a cuántos milímetros** está lo que se ve. Se llama cámara de profundidad.

![A la izquierda, la foto de siempre: la mano y una pieza naranja en la mesa. A la derecha, la misma foto en distancias. La mano, cerca, se distingue muy bien. La pieza apenas asoma](imagenes/P7.6_colores_y_distancias.png)

A la derecha la pieza casi no se ve. Está casi tan lejos como la mesa que tiene al lado. Parece peor foto.

Y es muchísimo mejor. En P7.5, un píxel era una **dirección**, y había que suponer que la cosa estaba en la mesa. Ahora sales del ojo en esa dirección, y andas **justo lo que dice**. Ya no es una dirección. Es un **punto**.

Para llevarlo a la mesa, lo de P7.5 al revés. Allí restabas y deshacías el giro. Ahora giras, y sumas:

*(El «Tu turno 1»: `sitio + vistos @ giro.T`. Para ir, `@ giro`. Para volver, `@ giro.T`, la traspuesta.)*

Una foto, 180 por 240: **43.200 puntos**, cada uno con su sitio en la mesa, en milímetros. A eso se le llama nube de puntos.

---

## Parte 3 · Quitar la mesa

### 3.1 · Lo que asoma

¿Cuáles de esos 43.200 son de la pieza? Podrías buscar lo naranja. Pero el color cambia con la luz. Y mañana la pieza es azul.

La mesa, en cambio, es **plana**, y está a altura cero. Todo lo que asoma por encima, y no es la mano, es pieza. Más de 5 milímetros. Menos de 45, que por ahí ya empieza la mano:

*(El «Tu turno 2»: `(altura > 5) & (altura < 45)`. Cada comparación, en su paréntesis.)*

Un punto a 0, fuera. A 20, dentro. A 80, fuera.

De 43.200 puntos te quedas con unos **350**. Todos de la pieza. Sin mirar ni un color.

(¿Por qué 5 y no 0? Porque el ojo falla un milímetro. Con cero, la mitad de la mesa «asoma».)

### 3.2 · La cruz en el hueco

![Los puntos de la pieza vistos desde arriba, con el contorno de la L. La cruz roja, el centro de los puntos, cae en el hueco de la L. El punto verde marca por dónde la cogía la mano](imagenes/P7.6_la_cruz_en_el_hueco.png)

Mira la cruz. Es el centro de los puntos. Y **no** está en la pieza. En una L, el centro cae en el **hueco**.

Además, los puntos se amontonan en el lado que mira al ojo, porque el otro no lo ve. Si la mano fuera a la cruz, cerraría los dedos en el aire.

La cruz falla **14 milímetros**, de media. Y del giro no dice nada.

A la red no le damos los puntos sueltos. Le damos un **mapa**: 32 por 32 casillas de 4 milímetros, visto desde arriba, y en cada una lo alto que llega. Centrado en la cruz.

---

## Parte 4 · Lecciones gratis

### 4.1 · Mi tío Elías

La mano deja la pieza 900 veces. Cada vez en un sitio, y con un giro. Se aparta, mira, y apunta dos cosas:

- Cuánto hay **de la cruz** al sitio por donde la tenía cogida. Dos números.
- El **giro**, con su seno y su coseno. Otros dos.

La respuesta la sabe siempre. La ha dejado ella.

*(El «Tu turno 3»: `np.array([np.sin(np.radians(grados)), np.cos(np.radians(grados))])`. Con 90 grados, (1, 0). El seno, **primero**.)*

El cuaderno te avisa de una trampilla. Dejar 900 piezas de verdad en el simulador llevaría más de una hora. Para no esperar, las ponemos nosotros donde ella las habría dejado. Y a sus apuntes les sumamos el milímetro y el grado que se habría equivocado.

Luego, una red pequeña. Entra el mapa. Salen los cuatro números. Y en un minuto o dos, está.

### 4.2 · ¿Y si los apuntes están mal?

Sus apuntes no son perfectos. ¿Importa mucho? Me puse a estropearlos, a ver cuánto aguanta. De dos maneras distintas.

La primera: que **tiemblen**. Unas veces se pasa, y otras se queda corta:

| Los apuntes tiemblan… | La red falla |
|---|---|
| 1 mm y 1 grado | 1,1 mm y 1,8 grados |
| 5 y 5 | **3,2** y **3,2** |
| 10 y 10 | 6,8 y 5,2 |
| 20 y 20 | 14,5 y 7,6 |

Mira la segunda fila. Los apuntes se equivocan en 5 grados, y la red solo en 3. Con apuntes de 20 grados de error, falla 8. **Acierta más que su propio cuaderno.** Los errores van a un lado y a otro, y entre 900 se van tapando.

La segunda: que mienta **siempre igual**. Todo corrido 5 milímetros a la derecha, y 5 grados de más. Ni un temblor. Apuntes limpísimos:

| Los apuntes mienten siempre… | La red falla |
|---|---|
| 5 mm y 5 grados | **4,9** y **5,1** |
| 10 y 10 | 9,9 y 10,1 |

Se lo aprende **entero**. Con toda exactitud.

El que se equivoca a voleo te enseña casi bien. El que se equivoca siempre igual te enseña a equivocarte.

---

## Parte 5 · ¿Cuánto falla?

El sitio es fácil: la distancia. El giro tiene trampa. Si la red dice 179 grados y son −179, falla **2**. No 358. Hay que ir por el camino corto:

$$\text{fallo} = (\text{cree} - \text{es} + 180) \bmod 360 - 180$$

A mano: 179 + 179 + 180 = 538. Le quitas una vuelta: 178. Menos 180: **−2**.

*(El «Tu turno 4»: `(cree - es + 180) % 360 - 180`. En C6.6 la vuelta era de 90. Aquí, de 360.)*

Con 200 piezas que no ha visto:

| | Sitio | Giro |
|---|---|---|
| La cruz, sin red | 14,1 mm | ni idea |
| 50 lecciones | 2,8 mm | 5,6 grados |
| 200 | 1,7 | 3,2 |
| **900** | **1,0** | **1,7** |

Con cincuenta ya sirve para algo. Con novecientas, **un milímetro y menos de dos grados**.

![Cuatro piezas nuevas. El contorno de verdad y el que dice la red van casi uno encima del otro](imagenes/P7.6_lo_que_dice.png)

El verde es lo que dice la red. Hay que acercarse para verlo separado del gris.

> **Buen sitio para parar.** Con distancias, cada píxel es un punto. La mesa es plana, y lo que asoma es pieza. Y las respuestas de las lecciones las pone la propia mano, porque la pieza la ha dejado ella.

### 5.1 · ¿Y hacía falta una red?

Esto no está en el cuaderno. La carta que viene, C7.6, tiene una cuenta muy bonita, que dice hacia dónde es **larga** una mancha. Sin red. El cuaderno dice que con una L no basta, porque no distingue la cabeza de la cola.

Es verdad. Pero en una L, un lado pesa más que el otro. Así que le añadí una línea: «mira hacia qué lado se va más lejos la mancha, y esa es la cabeza». Y la puse a competir:

| | Giro: lo normal es fallar | Falla menos de 5 grados | Lo dice **al revés** |
|---|---|---|---|
| La red | 1,5 grados | 97 de cada 100 | 0 |
| **La cuenta, con esa línea** | 1,6 | **94** | 2 |

¡Casi empata! Sin una sola lección, o casi: solo para saber cuánto está torcida la dirección larga respecto a la pieza.

¿Por qué la red, entonces? Por esas dos de cada cien. Las dice **al revés**. 180 grados. Son las que el ojo pilla de mala manera, medio tapadas. En una fábrica, dos de cada cien son una pinza rota a la hora.

Pero acuérdate de esto. Antes de poner una red, prueba la cuenta. A veces te sobra. Y si no te sobra, ya sabes **qué** le estás pidiendo a la red.

---

## Parte 6 · Lo que ve la mano: el ojo se tuerce

Alguien le da un codazo al ojo. Se corre unos milímetros y se tuerce grado y medio. Y la mano **no se entera**. Sigue con los números de antes.

| | Sitio | Giro |
|---|---|---|
| Antes del golpe | 1,0 mm | 1,9 grados |
| Después del golpe | **6,4** | 3,9 |
| Sin calibrar, deja 600 piezas y aprende otra vez | **1,6** | 2,2 |

La segunda fila era de esperar. A la red le llegan los puntos corridos, y no tiene culpa.

La tercera es la que tiene miga. No ha arreglado el ojo. **Sigue torcido**. Ha vuelto a dejar piezas y a mirarlas, y acierta otra vez. ¿Cómo puede ser?

Porque las respuestas no salen del ojo. Salen de la **mano**, que sabe dónde ha dejado la pieza. Si el ojo lo ve todo un centímetro a la izquierda, la red aprende también ese centímetro. Aprende a corregirse sin saber que se corrige.

Dale otras gafas a mi tío Elías. Una noche con la baraja, y como nuevo.

Entonces, ¿para qué calibrar? Haz cuentas. En P7.5 bastó con mirarse los dedos **40 veces**, y sirve para todo. Esto han sido 600 piezas. Y solo sirve para **esta**.

(¿Y con menos de 600? Con 50 lecciones se queda en 3,3 milímetros, y con 150, en 2,2.)

---

## Parte 7 · La mente del robot: la flecha corta

### 7.1 · Una pregunta con cuatro respuestas

¿Y si le ponemos un **taco cuadrado**? Girado 90 grados se ve **igual**. «¿Cómo está girado?» no tiene una respuesta. Tiene cuatro.

Le enseñamos las dos piezas, mezcladas. A la mano le da lo mismo. Del taco también apunta cómo lo ha dejado.

Y ahora mira la **flecha**. Son los dos números del giro, dibujados. Cuando está segura, mide casi 1:

![Las flechas que contesta la red. Con la L, casi todas llegan al borde del círculo. Con el taco cuadrado, todas se quedan cortas, cerca del centro](imagenes/P7.6_la_flecha_corta.png)

| | Sitio | Giro | La flecha mide |
|---|---|---|---|
| La L | 1,6 mm | 4,3 grados | **0,99** |
| El taco | 1,7 mm | **80** grados | **0,20** |

Con el taco falla 80 grados. ¿No ha aprendido?

Sí. Se ha quedado **callada**. Nadie le ha enseñado a dudar. Sale de la media. Unas veces le enseñaron un taco y le dijeron «0». Otras, el mismo dibujo, y «90». O «180». Lo que menos falla con todas a la vez es ponerse **en medio de todas las flechas**. Y en medio está el centro.

Una flecha corta quiere decir: «con lo que veo, no se puede saber».

Si solo miras el ángulo, te da un número tan tranquilo como los demás. Y fíjate en el sitio: 1,7 milímetros. Dónde está sí lo sabe. **Duda solo de lo que no se puede saber.**

### 7.2 · Hasta dónde llega esa duda

Es una maravilla. Y por eso hay que saber dónde se acaba. Le hice tres preguntas más.

**¿Avisa cuando se equivoca?** Con 400 eles nuevas, en 13 falló el giro por más de 5 grados. ¿Tenían la flecha corta? No. Medían entre 0,92 y 1,08. Como las buenas. Esa flecha dice «esta **pregunta** no tiene respuesta». No dice «esta **vez** me he equivocado».

**¿Avisa ante algo que no ha visto nunca?** A la red que solo ha estudiado **eles** le puse delante un taco. Yo esperaba que se inventara un giro, tan ancha. Pues no: la flecha se quedó en **0,15**. El taco se parece un poco a una L vista de cada lado, y las respuestas se le anulan. Esta vez avisa. (Esta vez. No te fíes de que lo haga siempre.)

**¿Y si estudia de más?** Con el taco solo, y 40 vueltas en vez de 15, la flecha **crece** hasta 0,63. Y del giro sigue sin saber nada. Es que se ha puesto a memorizar: «el taco de la mancha de aquí era 90». Estudiando demasiado se le ha quitado la duda. La ignorancia, no.

Hay una manera de que sepa cómo está el taco. No es entrenar más. Es **preguntar** mejor. Te la cuento en la carta de C7.6.

### 7.3 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Cómo se ve una L desde cualquier lado, medio tapándose a sí misma |
| ¿Qué cree que pasará? | Nada |
| ¿De qué duda? | De lo que no se puede saber. Es la primera red del curso que lo dice sin que nadie se lo enseñe |
| ¿Qué mira? | Las distancias. Los colores, ni los usa |
| ¿Dónde lo tiene guardado? | En la red, y en tus dos cuentas |

---

## Parte 8 · Dónde está hoy el aprendizaje

La **cuenta** sabía todo lo que se puede saber. Cómo se pasa del ojo a la mesa. Que la mesa es plana. Eso se lo has escrito tú.

La **red** ha aprendido lo que no sabemos escribir bien. Cómo es una L de lado, medio tapada.

Y las respuestas no se las ha dado nadie. Las ha puesto su propio cuerpo. Se llama **autosupervisión**. Es mi tío Elías, de noche, solo, con la baraja.

**¿Y un bebé?** Dale un juguete a uno de ocho meses. Lo suelta. Lo mira. Lo coge, le da la vuelta, y lo vuelve a soltar. Lo recoges tú, y lo vuelve a soltar. Parece que juega. Está haciendo **lecciones**. Sabe cómo lo tenía, porque lo tenía él. Y mira cómo se ve ahora.

**Dónde falla la comparación.** El bebé aprende de paso que la cosa sigue ahí cuando no la ve, que se puede chupar, y que suena. Nuestra red solo sabe de esta L, y de esta mesa.

---

## Parte 9 · El hito

**Menos de 5 milímetros y menos de 5 grados.** Con 200 piezas nuevas. Y no basta con la media. Tienen que cumplirlo **las dos cosas a la vez**, 90 de cada 100.

Al cuaderno le sale 1 milímetro y 1,9 grados, y las dos cosas, 96 de cada 100. (Con 50 lecciones no pasas: 63. Con 200, tampoco: 80. Lo miré.)

| Línea | Cómo leerla |
|---|---|
| `rayos * hondo[:, None]` | Anda por cada dirección lo que dice su píxel |
| `np.maximum.at(mapa, …)` | En cada casilla deja la altura más grande de los puntos que caen dentro |
| `np.hypot(a, b)` | Lo larga que es la flecha. Pitágoras |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `poner_pieza("L")` | Monta la mesa con la escuadra, o con el taco |
| `colocar(muneca, x, y, grados)` | Pone la mano y la pieza donde digas |
| `foto_honda(azar)` | Los milímetros de cada píxel, con un milímetro de error, y la dirección de cada uno |
| `desde_arriba(puntos)` | El mapa de alturas de 32 × 32, centrado en la mancha |

| Qué ves | Qué pasa |
|---|---|
| Los puntos salen desperdigados por el aire | En `a_la_mesa` falta la traspuesta: `giro.T` |
| La «pieza» tiene miles de puntos | En `asoma`, el `> 5`. Con cero entra media mesa |
| Falla 90 o 180 grados | El seno va primero, y el coseno después |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Cámara de profundidad | La que da en cada píxel la distancia, además del color |
| Nube de puntos | Todos los puntos que salen de una foto así |
| Postura de un objeto, *pose* | Dónde está, y cómo está girado |
| Autosupervisión | Aprender con respuestas que pone el propio robot, sin que nadie las escriba |

Las lecciones que se hace ella misma vuelven en 7.7, en 9.6 y, sobre todo, en la etapa 11. Separar la pieza por la altura, en 8.5, con piezas en cadena. Y la flecha corta, el «no lo sé», en 7.8, para decidir dónde mirar.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Un ojo que ve distancias | Partes 1 y 2 |
| 3. Quitar la mesa | Parte 3 |
| 4. Lecciones gratis | Parte 4 |
| 5. ¿Cuánto falla? | Parte 5 |
| 6. Lo que ve la mano: el ojo se tuerce | Parte 6 |
| 7. La mente del robot: la flecha corta | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 7.6 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cuatro «Tu turno». El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: un hombre solo, de noche, dejando cartas boca abajo. Y sabiendo siempre cuál ha dejado.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Un día, Ramón compró una baraja nueva. Mi tío Elías miró la primera carta por detrás. Limpia. Sin una mancha. «No lo sé», dijo. Y no se avergonzó. Por eso me gusta a mí esa flecha corta. Si hoy algo se te resiste, será la traspuesta de la ida y la de la vuelta. Para ir, `@ giro`. Para volver, `@ giro.T`. Escríbelo en un papel, y pégalo al monitor. Yo lo tengo.
