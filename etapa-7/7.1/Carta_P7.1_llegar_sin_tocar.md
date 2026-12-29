# Carta del cuaderno P7.1

## Los rayones del camión

*Para leer antes de abrir `P7.1_llegar_sin_tocar.ipynb`. Va después de la carta de C6.8, y abre la etapa 7.*

---

Querido nieto:

Genaro repartía gaseosas por los pueblos, en un camión pequeño y verde.

En el nuestro había una calleja, la del horno, que era una vergüenza. Dos casas tan juntas que se podían dar la mano por la ventana. Genaro entraba **marcha atrás**, fumando, con un codo fuera. Y pasaba. Le quedaban cuatro dedos a cada lado.

Yo de niño pensaba que lo medía. Un día se lo pregunté. ¿Cuánto mide el camión, Genaro?

—Ni idea —me dijo.

Y me llevó a ver el costado. Estaba lleno de **rayones**. Uno por cada esquina de los diez pueblos.

—Esto es el primer mes —me dijo—. Luego ya no.

No sabía lo que medía el camión. Sabía **por dónde cabe**. Que es lo que hace falta.

Hoy la mano estrena muñeca. Se levanta de la mesa y va a por las cosas. Y le van a salir rayones.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De C3.6:** las columnas de una matriz de giro dicen dónde acaban las flechas básicas. Y para deshacerla se cambian filas por columnas: la traspuesta.
>
> **De C1.1:** la velocidad es lo deprisa que cambia el sitio.
>
> **De P6.5:** la probabilidad de «al menos uno» se calcula al revés, con la de «ninguno».

---

## Parte 1 · El muro

Hay un vaso en la mesa. Y dos vasos más al lado, que estorban.

Tu mano es grande. Con los dedos abiertos ocupa dos palmos. Si entra por el lado que no es, lo tira todo.

> **¿Cómo sabe por dónde cabe?**

---

## Parte 2 · Dos maneras de mirar

### 2.1 · La muñeca

Son seis motores nuevos. Tres la **llevan**: adelante, de lado y arriba. Tres la **giran**. Hoy usarás los tres primeros y un giro, hacia dónde mira la palma.

El ojo también ha cambiado. Ahora la mano viaja, así que mira hacia **donde va**, por encima de su pulgar.

![Cuatro fotos de la mesa con tres vasos. Desde fuera y desde el ojo de la mano, lejos y más cerca](imagenes/P7.1_desde_fuera_y_desde_el_ojo.png)

### 2.2 · El vaso que se mueve sin moverse

El vaso está en su sitio, en la mesa. No se ha movido. Pero **para la mano**, sí. Antes estaba a 25 centímetros por delante. Ahora, a 12.

¿Y si la mano gira? Hazlo. Mira la puerta de tu cuarto. Está delante. Date la vuelta un cuarto, hacia la izquierda. ¿Dónde está la puerta? A tu **derecha**. Nadie ha tocado la puerta.

Para pasar de «dónde está en la mesa» a «dónde está para la mano» hacen falta dos pasos:

1. Ver cuánto hay **de la mano al punto**. Una resta.
2. Deshacer el giro de la mano. Una matriz, traspuesta.

$$\text{visto desde la mano} = R^T\,(\text{punto} - \text{mano})$$

A mano, con el punto en (100, 0) y la mano en el (0, 0):

| La mano, girada… | Ve el punto en… | Es decir |
|---|---|---|
| 0° | (100, 0) | delante |
| 90° a la izquierda | (0, **−100**) | a su derecha |
| 180° | (−100, 0) | detrás |

El segundo número es «hacia su izquierda». Por eso la derecha sale con un menos.

*(El «Tu turno 1»: `matriz.T @ (punto - mano)`. La tabla es la del corrector.)*

---

## Parte 3 · Arrancar y frenar

### 3.1 · Como una persona

Si le mandas ir «a la misma velocidad todo el rato», arranca de golpe y frena de golpe. Y los dedos, que son como muelles, se quedan **temblando**.

Tú no te mueves así. Cuando vas a coger un vaso, tu mano acelera poco a poco, va deprisa por el medio y frena poco a poco. Lo haces aunque estés pensando en otra cosa. En 1985, Tamar Flash y Neville Hogan encontraron la curva que mejor lo describe:

$$10t^3 - 15t^4 + 6t^5$$

$t$ va de 0, cuando sale, a 1, cuando llega. Lo que sale es qué parte del camino lleva hecha. A la mitad del tiempo:

```text
10 · 0,125 − 15 · 0,0625 + 6 · 0,03125 = 1,25 − 0,9375 + 0,1875 = 0,5
```

La mitad del camino. Pero a un **cuarto** del tiempo solo lleva una décima parte. Se lo toma con calma.

*(El «Tu turno 2» es esa línea. ¿De dónde salen el 10, el −15 y el 6? En la carta de C7.1.)*

### 3.2 · Seis veces menos

Las dos maneras hacen 25 centímetros en seis décimas. En el cuaderno:

| | Al llegar, el dedo que más tiembla se va |
|---|---|
| De golpe | 1,2 grados |
| **Suave** | **0,2** grados |

La suave corre casi el doble por el medio. Y al llegar, los dedos se le van **seis veces menos**. Con un vaso lleno en la mano, es la diferencia entre llegar y derramarlo.

> **Buen sitio para parar.** El mismo vaso está en sitios distintos según desde dónde lo mires. Para pasar de uno a otro se resta y se deshace el giro. Y para llegar sin temblar, se arranca y se frena poco a poco.

---

## Parte 4 · A golpes

### 4.1 · Al azar

La mano se acerca en tres tramos. Vuela hasta quedarse a 11 centímetros del vaso. Baja. Y entra. Puede hacerlo desde cualquier lado.

Con dos estorbos y eligiendo el lado al azar, toca algo **67 de cada 100** veces.

Se podría calcular con los planos de la mano. Genaro podía haber cogido un metro. Pero va a aprenderlo ella.

### 4.2 · Los rayones

Practica con **un** estorbo cada vez, puesto en cualquier sitio, y entrando por cualquier lado. Después de cada intento apunta dos cosas: dónde estaba el estorbo **visto desde ella**, y si lo ha tocado.

Son 1.536 intentos. Tropieza en 38 de cada 100. Y con eso, una red pequeña aprende el **riesgo** de cada sitio, de 0 a 1.

![A la izquierda, mil quinientos puntos: en verde los estorbos que no tocó y en rojo los que sí. A la derecha, el mapa que ha aprendido, con los huesos de la mano dibujados encima](imagenes/P7.1_los_rayones.png)

A la izquierda, el costado del camión. A la derecha, lo que ha sacado en limpio.

Fíjate en la **forma** de lo rojo. Por delante está libre: lo que queda más allá del vaso no la estorba. Por detrás, todo rojo. Por ahí **viene** ella. Y por la derecha llega mucho más lejos que por la izquierda. Los huesos te dicen por qué. A la derecha tiene los dedos, estirados. A la izquierda, el pulgar, que mira hacia arriba.

Es la silueta de su propio cuerpo al pasar. La ha dibujado ella. A golpes.

---

## Parte 5 · Elegir por dónde entrar

### 5.1 · Dos estorbos

Practicó con uno, y ahora hay **dos**. ¿Cuál es el riesgo de tocar alguno?

La cuenta del trébol. Se pregunta al revés. ¿Qué tiene que pasar para no tocar **ninguno**? No tocar el primero, **y** no tocar el segundo. Con un riesgo de 0,5 cada uno:

```text
no tocar ninguno:   0,5 · 0,5 = 0,25
tocar alguno:       1 − 0,25  = 0,75
```

*(El «Tu turno 3»: `1 - np.prod(1 - riesgos)`. `np.prod` los multiplica todos.)*

### 5.2 · En la cabeza

Y ahora, lo de Genaro. Parado en la boca de la calleja, con el cigarro. La mano prueba **36** maneras de entrar, de diez en diez grados. Todas en su cabeza. Mira el riesgo de cada una. Y se queda con la de menos.

*(El «Tu turno 4»: `giros[np.argmin(riesgos)]`. `argmin` te da el **puesto** del más pequeño, y con el puesto se busca el giro.)*

| Las mismas 128 mesas | Toca algo, de 100 |
|---|---|
| Entrando por cualquier lado | 67 |
| **Pensando antes** | **0** |

De 67 a **ninguno**. Con la misma mano y las mismas mesas. Y practicó con un estorbo, no con dos. Como el mapa está visto desde la mano, sirve para los que haga falta.

Hay una última línea que casi nadie lee. Ella **creía** que tocaría en casi ninguna. Y acierta. Sabe lo que sabe.

### 5.3 · Lo que probé yo

1.536 intentos son muchos. ¿Hacían falta tantos? Fui quitando, y la puse a trabajar en 128 mesas nuevas:

| Practica | Toca en… |
|---|---|
| Entrando por donde sea, sin pensar | 64 de cada 100 (en mi ordenador) |
| 32 intentos | menos de 1 |
| 64 | 0 |
| 1.536 | 0 |

Con **32** tropezones ya casi no toca nada. ¡Treinta y dos! Ese camión aprendió la calle en una mañana.

La otra pregunta es si importa mirarlo **desde ella**. Le di los mismos datos, pero dichos desde la mesa: el vaso está aquí, el estorbo allá, y tú vas girada tanto. Está todo, no falta nada. Pues con 256 intentos todavía tocaba 2 de cada 100. Necesitó los 1.536 para llegar a cero.

Desde la mesa, un estorbo a la derecha con la mano mirando al norte, y otro arriba con la mano mirando al oeste, son dos cosas distintas. Hay que aprenderlas las dos. Desde la mano, son **la misma**: «me lo como con los dedos». Quien lo mira desde sí mismo aprende una vez lo que el otro tiene que aprender mil.

---

## Parte 6 · Lo que ve la mano

Un vaso está quieto en la mesa. ¿En qué sitio de la **foto** aparece mientras la mano se acerca?

Si has entendido lo de los dos sitios, lo puedes calcular. Pasas el punto a la mano. De la mano, al ojo. Y del ojo a la foto, con la cuenta de P2.4. Sin mirar la foto en ningún momento.

El cuaderno compara lo que dice la cuenta con lo que ve su ojo, en nueve fotos. Se separan unos **8 píxeles**. El vaso va bajando por la foto y haciéndose grande, y la cuenta lo sigue.

¿Y los 8 que faltan? La cuenta sigue el **centro** del vaso. El ojo lo mira desde arriba, ve la tapa más grande que la base, y su «centro de lo azul» queda un poco más alto. No es un fallo. Son dos cosas distintas con el mismo nombre. Lo arreglarás en 7.6.

---

## Parte 7 · La mente del robot

### 7.1 · ¿Cuánto mides?

Nadie le ha dicho a la red que tiene cuatro dedos, ni lo largos que son. ¿Qué sabe, entonces? Se le pregunta por sitios concretos, y se compara con lo que pasa de verdad:

| Un estorbo… | Cree que lo toca | De verdad |
|---|---|---|
| Donde acaban los dedos (150 mm a la derecha) | 99 | 100 |
| Más allá de los dedos (190 mm) | 3 | 0 |
| Detrás de la palma | 100 | 100 |
| Delante del vaso | 0 | 0 |
| A la izquierda, junto al pulgar | 0 | 0 |
| Delante de los dedos | 0 | 0 |

Acierta en los seis. Sabe que a 150 hay dedos y que a 190 ya no.

Si le preguntas «¿cómo eres de larga?», no te puede contestar. Ni idea, diría Genaro. Pero **actúa** como si lo supiera.

En 3.6 le dimos el plano de su cuerpo. En 3.9 notó que un dedo le había cambiado. Hoy ha aprendido algo distinto. No cómo es. **Cuánto sitio necesita**.

### 7.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Por dónde cabe |
| ¿Qué cree que pasará? | Para 36 entradas, si tocará o no. Es la primera vez que ensaya **antes** de cada movimiento |
| ¿De qué duda? | De los bordes: ahí el mapa no es ni rojo ni verde |
| ¿Qué mira? | Dónde están los estorbos, vistos desde ella |
| ¿Dónde lo tiene guardado? | En los pesos de una red de dos números de entrada |

---

## Parte 8 · Dónde está hoy el aprendizaje

En los pesos de una red pequeñísima. Pero lo importante es **qué** números le hemos dado.

Si le hubiéramos dado el sitio de los vasos **en la mesa**, y el giro, tendría que aprender lo mismo para cada rincón. Al dárselo visto desde la mano, todos los rincones son **el mismo**. Un rayón en un pueblo vale para los diez.

**¿Y una persona?** Un bebé tropieza con todo y tira todos los vasos. Luego sabe, sin pensarlo, por qué hueco cabe su cuerpo. En el cerebro hay neuronas que responden a lo que está **cerca de la mano**. Y si la mano se mueve, lo que las despierta se mueve con ella. Miran el mundo desde la mano. Igual que tu función.

**Dónde falla la comparación.** Al niño le bastan unas decenas de golpes. Y mientras crece, el mapa se le corrige solo. (No siempre. Acuérdate de cuando diste el estirón, y no quedó un vaso sano.)

---

## Parte 9 · El hito

**Llega sin tocar nada, 95 de cada 100 veces.** Son 200 mesas nuevas, con el vaso en cualquier sitio y dos estorbos cerca. Y tiene que llegar de verdad: a menos de 5 milímetros del hueco de la mano. Quedarse lejos para no tocar no vale.

Al cuaderno le salieron 200 de 200.

| Línea | Cómo leerla |
|---|---|
| `for vaso, *estorbos in sitios` | De cada mesa, el primero va a `vaso`, y **todos los demás**, a la lista `estorbos` |
| `np.meshgrid(a, b)` | Todas las parejas de una cuadrícula. Sirve para dibujar un mapa |
| `tocado[:, 0] \| tocado[:, 1]` | Ha tocado lo uno **o** lo otro |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta. El suelo es la mesa. Todo se mide en milímetros desde el centro, y los giros, en grados.

| Orden | Qué hace |
|---|---|
| `montar_mesa(medidas)` | Construye la mano con muñeca, y un vaso por cada (radio, alto, color) |
| `Mesas(sitios, casa)` | Tantas mesas a la vez como quieras, cada una con sus vasos |
| `mesas.mover(muneca, dedos, segundos, camino)` | Lleva la muñeca (x, y, z, giro, cabeceo, balanceo) y los dedos |
| `mesas.vaso(n)` | Dónde está ese vaso, y cuánto está inclinado |

| Qué ves | Qué pasa |
|---|---|
| El mapa sale todo del mismo color | Repasa `desde_la_mano`. Si no deshace el giro, los golpes caen por todas partes |
| Pensando toca lo mismo que al azar | En `el_mas_seguro` es `argmin`, no `argmax` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Marco de referencia | Desde dónde y hacia dónde se mide: la mesa, la mano, el ojo |
| Grados de libertad | De cuántas maneras distintas se puede mover algo. La muñeca, 6 |
| Tirón mínimo | La curva que arranca y frena con más suavidad. *Minimum jerk* |

Pasar de la mesa a la mano se queda para **todo** lo que falta de curso. Arrancar y frenar poco a poco vuelve en 7.3 y 7.4, con un vaso lleno. Y el mapa de lo que ocupa, en 8.5, con el brazo entero.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Dos maneras de mirar | Partes 1 y 2 |
| 3. Arrancar y frenar | Parte 3 |
| 4. A golpes | Parte 4 |
| 5. Elegir por dónde entrar | Parte 5 |
| 6. Lo que ve la mano | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 7.1 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: el costado de un camión verde, lleno de rayones, todos del primer mes.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** ¿Dónde están las tijeras? En el cajón de la izquierda. ¿De **quién**? En la carta de C7.1 te cuento cincuenta años de matrimonio y una tabla de 4 × 4. Si hoy algo se te resiste, será la traspuesta. Olvídate de ella. Ponte de pie, señala la puerta, y gira. El brazo que tienes que mover para seguir señalándola es la cuenta entera.
