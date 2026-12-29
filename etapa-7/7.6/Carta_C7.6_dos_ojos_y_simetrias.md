# Carta del cuaderno C7.6

## El barbero tuerto

*Para leer antes de abrir `C7.6_dos_ojos_y_simetrias.ipynb`. Va después de la carta de P7.6.*

---

Querido nieto:

El barbero de mi pueblo, don Damián, era tuerto. Y afeitaba a navaja.

Los niños lo mirábamos por el cristal, sin respirar. Llenaba la cara de jabón, cogía la navaja y, antes de acercarla, movía la cabeza. Un poquito a un lado. Un poquito al otro. Como una lechuza.

Y entonces bajaba la mano, y se paraba **justo** en la piel.

En cuarenta años no cortó a nadie. Mi madre decía que era un santo. Mi padre, que era un geómetra.

—A ti te sobran ojos —me dijo una vez don Damián—. Tú tienes dos, y sacas las cuentas de golpe. Yo tengo uno. Y tengo que hacerlas en dos veces.

En P7.6, la mano estrenó un ojo que ve distancias. Pareció magia. Hoy vas a construirlo. Y verás que era lo del barbero.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De C7.5:** los píxeles que ocupa algo son foco por ancho entre distancia. Y para medir una distancia sin metro, te mueves un trozo conocido y miras otra vez.
>
> **De P4.2:** una red que se entrena para fallar poco al cuadrado, cuando hay varias respuestas buenas, contesta la **media** de todas.
>
> **De P7.6:** el giro se dice con una flecha, que son dos números: el seno y el coseno. Y ante un taco cuadrado, la flecha sale corta.

---

## Parte 1 · El muro

Cierra un ojo. Coge un bolígrafo con cada mano, e intenta juntar las puntas. *(Hazlo. En serio.)*

Has fallado. Con un ojo sabes **hacia dónde** está cada cosa. No sabes **cómo de lejos**.

> **¿Qué ven dos ojos que no vea uno?**

---

## Parte 2 · Dos ojos

### 2.1 · Lo que salta

Pon un dedo delante de la nariz. Guiña un ojo. Luego el otro. El dedo **salta** de un lado a otro. La pared del fondo, casi nada.

![Dos ojos vistos desde arriba, mirando un dedo cercano y una pared lejana. En la línea de lo que ve cada uno, las dos marcas del dedo están más juntas entre sí y las de la pared casi enfrente de cada ojo](imagenes/C7.6_dos_ojos.png)

Mira la raya gris. Es lo que ve cada ojo, como si pintaran los dos en un cristal. La pared les cae casi enfrente. El dedo, no: al ojo de arriba le cae hacia abajo, y al de abajo, hacia arriba. Cuanto más cerca está el dedo, más bizcos los rayos, y más salta.

Lo que salta se llama **disparidad**, y se mide en píxeles. Lo que hay de un ojo al otro se llama **base**. En las personas son unos 65 milímetros.

### 2.2 · La cuenta

La tienes ya. Es la de C7.5: píxeles, igual a foco por ancho entre distancia. ¿Y qué ancho ponemos? Lo que hay entre tus ojos. El dedo salta lo mismo que ocuparía en la foto una regla de 65 milímetros puesta **ahí**, al lado del dedo.

Dale la vuelta, y sale la distancia:

$$\text{distancia} = \frac{\text{foco} \cdot \text{base}}{\text{salto}}$$

*(El «Tu turno 1»: `foco * base / disparidad`.)*

Una cámara de dos ojos, separados 50 milímetros, con foco 600. Foco por base, 30.000. A partir de ahí es solo dividir:

| Salta | Está a |
|---|---|
| 100 píxeles | 30 cm |
| 60 | 50 cm |
| 30 | 1 metro |
| 10 | 3 metros |
| **5** | **6 metros** |

Mira las dos últimas. De 10 píxeles a 5 hay cinco píxeles. Y en esos cinco píxeles caben **tres metros**.

---

## Parte 3 · De lejos, mal

### 3.1 · Una décima de píxel

El ojo no mide perfecto. Pongamos que se confunde en una **décima** de píxel. Que ya es ver bien.

A un metro, salta 30. Si lee 29,9: 30.000 / 29,9 = 1.003 milímetros. Se ha ido **3**.

A tres metros, salta 10. Si lee 9,9: 30.000 / 9,9 = 3.030. Se ha ido **30**.

El triple de lejos. Y no falla el triple. Falla **nueve** veces más. Tres por tres:

$$\text{fallo} = \frac{\text{distancia}^2 \cdot \text{fallo en píxeles}}{\text{foco} \cdot \text{base}}$$

*(El «Tu turno 2»: `distancia**2 * fallo_pixeles / (foco * base)`.)*

![Lo que falla la distancia, según lo lejos que esté. Con los ojos separados cinco centímetros sube como un tobogán hasta treinta milímetros a tres metros. Con los ojos separados veinte, falla cuatro veces menos](imagenes/C7.6_de_lejos_mal.png)

A un palmo, dos décimas de milímetro. Una maravilla. A tres metros, tres **centímetros**.

### 3.2 · ¿Y por qué no separar más los ojos?

La verde. Con 20 centímetros entre los ojos falla cuatro veces menos.

Tiene truco. Mírate la punta de la nariz. *(Tranquilo, no se quedan así.)* De muy cerca, cada ojo ve un lado distinto, y no hay nada que comparar.

Así que hay que elegir. Ojos juntos para lo de cerca, y separados para lo de lejos. En una fábrica, cuando te pregunten qué cámara de profundidad es «la buena», contesta con otra pregunta: **¿buena a cuánto?** Hay una buena a cuarenta centímetros, y otra buena a dos metros. Y no es la misma.

> **Buen sitio para parar.** Con dos ojos, lo cercano salta más que lo lejano. De ese salto sale la distancia. Y el fallo crece con el cuadrado.

---

## Parte 4 · ¿Hacia dónde es larga?

### 4.1 · Primero, sin red

Antes de poner una red, pregunta siempre si basta una cuenta. Tienes una mancha de puntos. Es larga en una dirección, y corta en la otra. ¿Hacia dónde es larga?

Lo dice la **covarianza**. Es una tabla de cuatro casillas, y NumPy la hace con `np.cov`. Dentro van tres números:

- **cxx:** cuánto se esparcen los puntos de izquierda a derecha.
- **cyy:** cuánto se esparcen de abajo arriba.
- **cxy:** si van **juntos**. Está dos veces. Es positivo si los de la derecha suelen estar también arriba. Negativo, si suelen estar abajo. Y cero, si da lo mismo.

Hagamos una a mano. Tres puntos: (−2, −1), (0, 0) y (2, 1). El centro es el cero. Se multiplican, se suman, y se divide entre los puntos menos uno:

```text
cxx = ( (−2)·(−2) + 0·0 + 2·2 ) / 2  =  4
cyy = ( (−1)·(−1) + 0·0 + 1·1 ) / 2  =  1
cxy = ( (−2)·(−1) + 0·0 + 2·1 ) / 2  =  2
```

Los de la derecha están arriba: cxy, positivo. Y ahora, el ángulo:

$$\text{giro} = \tfrac{1}{2}\,\text{atan2}(2 \cdot c_{xy},\; c_{xx} - c_{yy})$$

Media de atan2(4, 3). El arcotangente da 53,1. La mitad, **26,6** grados. Y es verdad: esos puntos suben uno por cada dos que avanzan.

*(El «Tu turno 3»: `np.degrees(np.arctan2(2 * c[0, 1], c[0, 0] - c[1, 1])) / 2`. `c[0, 1]` es cxy, `c[0, 0]` es cxx y `c[1, 1]` es cyy.)*

### 4.2 · ¿Por qué la mitad?

Ese ½ suelto da rabia. Tiene su razón.

Coge los tres puntos y dales **media vuelta**. El (2, 1) pasa a ser (−2, −1), y al revés. Son los mismos tres puntos. La tabla sale **igual**.

O sea, cuando la barra ha dado media vuelta, la tabla ya ha dado una entera. Va al doble. Por eso, al final, hay que partir por dos.

Guárdate esto, que es la clave de lo que viene: la covarianza sabe hacia dónde es **larga**. No sabe cuál es la **cabeza**.

### 4.3 · Lo que dice de cuatro manchas

![Cuatro manchas de puntos con la dirección que dice la cuenta. Las dos primeras barras, bien. La tercera está girada 210 y dice 28. La cuarta es un cuadrado, y la raya sale en una dirección cualquiera](imagenes/C7.6_hacia_donde_es_larga.png)

Las dos primeras, bien. Falla un par de grados porque son puntos al azar.

La **tercera** está girada 210, y dice 28. Es 180 menos. Lo que te decía. Ve la barra, y no ve la cabeza.

Y la **cuarta** es un cuadrado. Girado 30. Dice −7.

Un cuadrado no tiene lado largo. La cuenta se agarra a la casualidad de que tres o cuatro puntos hayan caído un poco más allá. Lo repetí con 200 cuadrados de puntos distintos, y cada vez dijo una cosa.

Lo grave no es que falle. Es que lo dice igual de **tranquila** que las otras.

¿Y cuánto de larga tiene que ser? También lo probé. Una mancha de 50 de ancho, con 400 puntos:

| Mide de largo | Falla, de media |
|---|---|
| 80 | 2 grados |
| 60 | 6 |
| 55 | 11 |
| 52 | 24 |
| **50** | 46: a voleo |

No es que con el cuadrado se rompa. Se va rompiendo **poco a poco**, según se va pareciendo a un cuadrado. Una pieza casi cuadrada es la peor de todas. No parece simétrica, y te engaña.

Con una L tampoco basta, tal cual: no distingue la cabeza de la cola. Por eso en P7.6 hizo falta una red. (Aunque con una línea más casi se salva. Te lo conté en la carta de P7.6.)

---

## Parte 5 · La mesa camilla

### 5.1 · Ponla derecha

Cuando nos mudamos, mi madre le pidió a mi padre que pusiera **derecha** la mesa camilla. La giró un poco. «Más», dijo ella. La giró otro poco. «Ahora te has pasado.» Estuvieron así un rato largo. Hasta que mi hermano, que tenía siete años, preguntó: «¿Pero no es redonda?».

Hay preguntas que **no tienen respuesta**. No es que sean difíciles.

Un cuadrado se ve igual en **4** posturas de cada vuelta. Una barra, en 2. Una tuerca, en 6. Un disco, en todas. Una flecha, en ninguna.

### 5.2 · Contar bien el fallo

Entonces el fallo hay que contarlo según la pieza. Si se repite 4 veces, la vuelta entera ya no son 360 grados. Son **90**. Pasados los 90, vuelves a tener la misma pieza.

Es el camino corto de P7.6, con una vuelta más pequeña:

$$\text{vuelta} = \frac{360}{\text{veces}} \qquad \text{fallo} = \left(\text{cree} - \text{es} + \tfrac{\text{vuelta}}{2}\right) \bmod \text{vuelta} - \tfrac{\text{vuelta}}{2}$$

*(El «Tu turno 4»: `(cree - es + vuelta / 2) % vuelta - vuelta / 2`.)*

La red dice 185, y está a 0. Si es un cuadrado, la vuelta son 90. 185 + 45 = 230. Quítale vueltas de 90: quedan 50. Menos 45, **5**.

| Dice 185, y está a 0 | Falla |
|---|---|
| Una flecha | **175** grados |
| Una barra | 5 |
| Un cuadrado | 5 |
| Una tuerca | 5 |

El mismo error. Con la flecha, un desastre. Con la tuerca, nada.

Un día vendrá alguien y te dirá que tu cámara falla 60 grados con las tuercas. Pregúntale cuántos lados tienen.

---

## Parte 6 · ¿Qué contesta, si no hay respuesta?

### 6.1 · La media de cuatro flechas

A la red le enseñaste el taco cuadrado muchas veces. Unas, la mano apuntó «0 grados». Otras, con la **misma** foto, «90». O «180». O «270».

La red contesta la media. ¿Cuál es la media de cuatro flechas que tiran cada una para su lado?

*(El «Tu turno 5»: `flechas.mean(axis=0)`. Media de cada columna.)*

![Cuatro piezas con las flechas de todas las posturas en que se ven igual, y la media en rojo. Con la flecha, la media llega hasta el borde. Con la barra, el cuadrado y el disco, se queda en un punto en el centro](imagenes/C7.6_las_flechas.png)

La roja es la media. Con la primera pieza, llega al borde: mide **1**. Con las demás, las flechas se anulan. Es una soga con cuatro equipos iguales. Se queda en **nada**.

Es lo que viste en P7.6. La red no se había roto. Había hecho la única media posible.

> **Una red que no puede saber no se calla. Contesta la media.** Si miras solo el ángulo, parece una respuesta como otra cualquiera. Mira lo larga que es la flecha.

### 6.2 · Nada, a 130 grados

Aquí me pasó una cosa que tengo que contarte. Calculé la media de las cuatro flechas del cuadrado, y mide cero. Luego le pregunté al ordenador hacia dónde **apunta**.

«**130 grados**», me dijo.

Tan tranquilo. Una flecha que no existe, a 130 grados. Es que el cero no le salió cero del todo. Le salió un número con dieciséis ceros detrás de la coma, de los restos de redondear. Y de ese polvillo sacó un ángulo.

Nunca preguntes hacia dónde apunta una flecha sin mirar antes si **hay** flecha.

¿Y por qué en P7.6 medía 0,20 y no cero? Porque ha visto unos cuantos tacos, no infinitos. Si tiras cuatro flechas al azar, por casualidad no se anulan: la media mide 0,44. Con veinte, 0,19. Con cien, 0,09. Ese 0,20 es la duda, con un poco de casualidad pegada.

### 6.3 · Preguntar mejor

¿Y no hay manera de saber cómo está el taco? Para cogerlo me da igual «0» que «90». Pero no me da igual 0 que **45**. Los dedos entrarían por las esquinas.

La hay. Es la del ½ de antes, al revés. En vez de preguntarle el giro, pregúntale el giro **por cuatro**:

```text
0 · 4 = 0        90 · 4 = 360       180 · 4 = 720      270 · 4 = 1080
```

0, una vuelta, dos vueltas y tres vueltas. ¡Son la **misma** flecha! Las cuatro apuntan arriba. Ya no tiran cada una para su lado. La media mide 1.

Luego divides entre cuatro lo que conteste, y ya está.

Lo probé con la red de P7.6, el mismo ojo y 400 tacos:

| Le pregunto… | Falla | La flecha mide |
|---|---|---|
| El giro | 83 grados | 0,63 |
| **El giro por cuatro** | **1 grado** | **0,99** |

De no tener ni idea, a un grado. Las mismas fotos. La misma red. Sin una sola lección más.

El taco no era un misterio. La pregunta estaba mal hecha.

---

## Parte 7 · ¿Y la cámara?

La mano lleva **un** ojo. Como don Damián. Pero lo lleva encima, y lo puede mover.

Una foto. Un paso al lado, de cinco centímetros. Otra foto. Ya tiene dos ojos.

Y puede hacer algo que tú no puedes: elegir lo separados que los quiere. Un pasito para lo de cerca, y uno grande para lo de lejos.

Tú también mueves la cabeza, no te creas. Cuando vas a encestar un papel en la papelera y no lo tienes claro.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Elegir la cámara por sus megapíxeles | Buena foto y mala distancia | Mira la base, y a qué distancia vas a trabajar |
| Pedir el giro de una pieza redonda | Un número al azar, muy convencido | Si es simétrica, no lo pidas |
| Promediar ángulos en grados | La media de 359 y 1 sale 180. Mirando para atrás | Promedia flechas |
| Fiarse de la profundidad en metal brillante o cristal | Agujeros, o distancias inventadas | Otra luz, otro ángulo, u otro tipo de cámara |

---

## Parte 9 · Lo que está simplificado

**Encontrar la pareja.** Para medir el salto hay que saber qué píxel de un ojo es el mismo que en el otro. Con el dedo es fácil. En una pared blanca, no hay manera: es blanca por todas partes. Por eso muchas cámaras **proyectan** un dibujo de puntitos que no se ven. Le pintan lunares a la pared.

**Hay otros trucos.** Algunas cámaras miden lo que tarda la luz en ir y volver. No necesitan dos ojos, pero de cerca aciertan menos.

**En nuestro simulador la distancia es casi perfecta.** Le hemos puesto un milímetro de error a mano. Las de verdad fallan más en los **bordes** de las piezas. Que es justo donde más falta hace.

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El giro de la mancha sale el doble | Te falta el `/ 2` del final. Va fuera de `np.degrees` |
| La barra de 30 grados dice 15 | Has cambiado de sitio lo que va antes y después de la coma en `arctan2` |
| En el «Tu turno 4» sale 95 en vez de 5 | Has puesto 360 donde iba `vuelta` |
| La media de las flechas es un solo número | Falta el `axis=0` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Disparidad | Los píxeles que salta una cosa de un ojo al otro |
| Base | La separación entre los dos ojos |
| Visión estéreo | Sacar distancias de dos ojos |
| Covarianza | La tabla que dice cuánto se esparcen los puntos en cada dirección, y si las dos van juntas |
| Simetría | Que algo se vea igual después de girarlo |

La flecha corta, el «no lo sé», vuelve en 7.8. Allí la mano la usará para decidir desde dónde mirar otra vez.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Dos ojos | Partes 1 y 2 |
| 3. De cerca, bien; de lejos, mal | Parte 3 |
| 4. El giro de una mancha, sin red | Parte 4 |
| 5. Lo simétrico | Parte 5 |
| 6. ¿Qué contesta una red si no hay respuesta? | Parte 6 |
| 7. Y la cámara | Parte 7 |
| 8 y 9. Errores típicos y lo simplificado | Partes 8 y 9 |
| 10. Palabras nuevas | Parte 11 |

Dos horas, y cinco «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un barbero con un ojo, una navaja, y la cabeza de lado a lado. Como una lechuza.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Las lechuzas lo hacen por lo mismo. No pueden mover los ojos: los tienen fijos, como los faros de un coche. Así que mueven la cabeza, y sacan la cuenta de lo lejos que está el ratón. Yo, de niño, creía que estaban diciendo que no. Si hoy algo se te resiste, será la covarianza. Haz la de los tres puntos con lápiz. Es una tabla de «cuánto» y «si van juntos». No hay más.
