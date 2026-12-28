# Carta del cuaderno P2.5

## La niña y el piano

*Para leer antes de abrir `P2.5_balbuceo_motor.ipynb`. Va después de la carta de C2.4.*

---

Querido nieto:

La vecina de abajo compró un piano cuando su nieta tenía tres años. No sé si te puedes imaginar aquella primera semana. La niña lo aporreaba con las dos manos, con los codos, con una zapatilla. Sin ton ni son. A la hora de la siesta.

Al décimo día pasó algo. Estaba yo leyendo, y oí una nota. Una sola. Silencio. Otra, un poco más arriba. Silencio. **Estaba buscando.** Quería la primera nota de una canción, y la encontró.

Nadie le había dado una clase. No sabía leer música ni cómo se llama nada. Pero había aporreado aquel piano de punta a punta, y se le había quedado dentro una cosa: *si le doy aquí, suena así*.

Los bebés hacen lo mismo con los brazos en la cuna. Y con la voz, antes de hablar: *babababa*. Por eso se llama **balbuceo**. No quieren coger nada ni decir nada. Están descubriendo **qué pasa** cuando hacen cosas.

Hoy balbucea tu mano. Dos mil posturas al azar, y de cada una guardará lo que ordenó, lo que sintió y lo que vio. Con ese álbum aprenderá durante toda la etapa 3. Y antes de que acabe la tarde hará su **primer gesto a propósito**.

Una hora larga. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P2.4:** la mano tiene su propio ojo. Para calcular en qué píxel cae una yema hacen falta muchas cosas: dónde está, dónde está el ojo, hacia dónde mira, su focal.
>
> **De P2.2 y P2.3:** antes de hacer la foto hay que esperar a estar quieta, porque el ojo llega tarde. Y con peso, el dedo se queda un poco corto de la orden.
>
> **De P0.5:** una **semilla** es una baraja numerada: con el mismo número, las cartas salen en el mismo orden. Y `np.argmin` dice en qué puesto está el más pequeño.
>
> **De C1.4:** la distancia entre dos puntos, por Pitágoras.

---

## Parte 1 · El muro

En el vídeo que abre el cuaderno, la mano recibe ocho órdenes sin ningún sentido. Un dedo por aquí, otro por allá. Parece que está estropeada.

Pero fíjate en lo que tiene cada una de esas ocho tonterías: una **orden** y una **foto**. *Cuando ordené esto, vi aquello.* Es una frase completa. Es una tecla y su sonido.

Hasta hoy, cada vez que la mano ha sabido algo de sí misma, se lo habíamos preparado nosotros. A partir de hoy la experiencia es suya.

> **¿Se puede aprender algo haciendo las cosas sin ton ni son?**

---

## Parte 2 · Un dado que obedece

### 2.1 · Sortear una postura

`azar.uniform(desde, hasta)` da un número cualquiera entre esos dos, **sin preferencia por ninguno**. *Uniform*, de uniforme: a todos por igual.

Lo bueno es que `desde` y `hasta` pueden ser listas. Si les das dos listas de 16 topes, sale una lista de 16 números de golpe, cada uno entre **sus** límites. Una postura entera en una sola tirada.

¿Y `azar`? Es el dado, y se fabrica con su semilla: `np.random.default_rng(semilla)`. Parece un disparate querer un dado que saque siempre lo mismo. Pero imagina que mañana algo sale raro y quieres repetirlo *exactamente*. O que me cuentas por carta lo que te ha salido. Con la semilla, a los dos nos sale lo mismo.

*(El «Tu turno 1» sortea una postura entre `DESDE` y `HASTA`. Usa el dado que te dan, el `azar` que entra en la función. Si fabricas otro dentro, no te cuadrará con el corrector.)*

### 2.2 · Lo que se tira

De mil posturas sorteadas, en **356** los dedos se tocan, o casi: a menos de 6 milímetros. ¡Más de una de cada tres!

Esas se tiran y se sortea otra. ¿Por qué, si tocarse es de lo más importante que hará una mano en su vida? Porque **hoy la confundiría**. El dedo no llegaría a donde se le manda, y como aún no tiene tacto, no sabría por qué. Apuntaría en su álbum: «mandé 60 y me quedé en 40, cosas que pasan». Cada cosa a su hora. Tocarse será en el 4.6.

Pero que no se te olvide que las hemos tirado. En la carta siguiente eso nos va a dar un susto.

---

## Parte 3 · Vivir una experiencia

### 3.1 · Cuatro cosas

¿Qué hay que apuntar cada vez? Cuatro cosas:

| | Qué es | Forma |
|---|---|---|
| La orden | Lo que pedí | 16 ángulos |
| El cuerpo | Lo que sintieron mis sensores | 16 ángulos |
| El ojo | Dónde vi cada yema | 4 filas: columna y fila |
| La foto | La imagen entera | por si más adelante quiero volver a mirarla |

*(El «Tu turno 2» rellena las tres últimas. `sensores()`, `foto()` y `yemas_de(imagen)`, en ese orden, porque para buscar las yemas hace falta tener ya la foto. No puedes buscar en una foto que no has hecho.)*

Antes de nada, la función llama a `ir_a(postura)`: va **y espera cuatro décimas** a estar quieta. Sabemos de P2.2 que en tres ya suele estarlo. Si disparase por el camino, juntaría una orden con la foto de otra.

Mira la primera experiencia de su vida:

```text
   le pedí al nudillo del índice      25    grados
   y se quedó en                      23,9
   la yema la vi en la columna 250,7 y la fila 69,4
```

Pidió 25 y sintió 23,9. No coinciden. ¿Cuál apuntas? **Los dos.** Es el error en reposo de P2.2: el dedo pesa. Un buen álbum guarda lo que pasó, no lo que debería haber pasado. Quien «arregla» los datos para que queden bonitos borra justo lo que tenían de interesante.

### 3.2 · Dos mil

Ahora, a jugar. La celda larga es un bucle que ya sabrías escribir. Te la cuento por dentro:

```text
   mientras no tenga 2000:
       sortea una postura
       ¿se tocan los dedos?  →  a por otra
       vívela, y apunta las cuatro cosas
       cada 500, di por dónde vas
   guárdalo todo en un archivo
```

En la Raspberry tarda algo menos de un minuto. Es la primera vez que dejas a un robot trabajando solo. Da un poco de cosa.

Tres detalles de esa celda que te pueden frenar:

- **`continue`** salta al principio del bucle. Es el «a por otra» de mi resumen.
- **`imagen[::4, ::4]`** coge una de cada cuatro filas y una de cada cuatro columnas. La foto pasa de 480 × 360 a 120 × 90. Cuatro veces más estrecha y cuatro más baja: ocupa **dieciséis** veces menos.
- **`.copy()`** parece que sobra, y no. Cuando recortas una tabla, NumPy no hace una foto nueva. Por ahorrar, te da **una mirilla** sobre la grande. Y mientras la mirilla exista, la grande no se puede tirar. Dos mil fotos grandes escondidas detrás de dos mil mirillas: un giga entero de memoria. Con `.copy()` te llevas el recorte de verdad, y la grande se va a la basura.

Todo queda en `datos/balbuceo.npz`. Un `.npz` es una caja con varias tablas de NumPy, cada una con su nombre. Y aquí está el álbum, o sus primeras 32 fotos:

![Treinta y dos fotos pequeñas de la mano, cada una con los dedos en una postura distinta](imagenes/P2.5_el_album.png)

Cuando el cuaderno te enseñe los tamaños, léelos en voz alta:

| Tabla | Tamaño | Se lee |
|---|---|---|
| `ordenes` | (2000, 16) | dos mil recuerdos, dieciséis ángulos en cada uno |
| `cuerpos` | (2000, 16) | lo mismo, pero lo que sintió |
| `ojos` | (2000, 4, 2) | dos mil recuerdos, cuatro yemas, dos números por yema |
| `fotos` | (2000, 90, 120, 3) | dos mil fotos, 90 filas, 120 columnas, tres colores |

El primer número es siempre 2000. La fila 731 de una tabla y la fila 731 de otra son **el mismo momento**. Por eso no se pueden barajar por separado: se rompería el álbum.

> **Cada experiencia es una fila. «Hice esto, sentí esto, vi esto.»**

---

## Parte 4 · ¿Es un buen álbum?

### 4.1 · Diez cajones

Tener muchos datos no es tener buenos datos. Lo primero que hace un profesional, antes de entrenar nada, es **mirarlos**. Lo cuento con el piano. Aquella niña le dio a todas las teclas. Imagina otra, más formalita, que se pasa la semana tocando las tres del centro. Ha tocado las mismas veces. ¿Sabe lo mismo?

Vamos a comprobarlo con el nudillo. Recorre 65 grados, de 10 a 75. Se parten en **diez cajones** iguales, se mete cada postura en el suyo, y se cuenta. Es un **histograma**. Si algún cajón queda vacío, ahí la mano no tiene **ninguna** experiencia.

A mano, con cuatro valores: 1, 1, 5 y 9, y diez cajones de 0 a 10.

```text
   cajón      0-1   1-2   2-3   3-4   4-5   5-6   6-7   7-8   8-9   9-10
   cuántos     0     2     0     0     0     1     0     0     0     1
   parte       0    0,5    0     0     0    0,25   0     0     0    0,25
```

El 1 cae en el cajón que *empieza* en 1. Y la última fila es dividir entre cuatro, que son los valores que hay. Con la parte en vez de la cuenta se pueden comparar dos álbumes de distinto tamaño.

*(El «Tu turno 3» es esa última fila. `np.histogram(…)` devuelve **dos** cosas, los recuentos y los bordes de los cajones. Solo quieres la primera, `[0]`. Y luego, dividir.)*

El cuaderno la prueba con dos manos: la tuya y una **tímida**, que solo se mueve un poquito alrededor de su postura relajada.

![Reparto del nudillo del índice en diez cajones. La mano que se atreve tiene alrededor de un 10 por ciento en cada uno. La tímida amontona casi todo entre 15 y 35 grados y tiene cuatro cajones vacíos](imagenes/P2.5_diez_cajones.png)

Lo ideal sería un 10 % en cada uno. La tuya se acerca: de los 160 cajones que hay, diez por motor, el más vacío tiene un 5,7 %. La tímida tiene cajones a **cero**.

### 4.2 · Hasta dónde llego

Eso, por el lado de las órdenes. Ahora por el del ojo. Pintamos en una sola foto **todos los sitios** donde se ha visto cada yema:

![Las yemas vistas en dos mil posturas. A la izquierda, la mano que se atreve deja largas estelas de puntos que bajan hacia la palma. A la derecha, la tímida deja cuatro manchas pequeñas](imagenes/P2.5_a_donde_llego.png)

La de la izquierda es la tuya. Es **el espacio de la mano**: a dónde llega cada dedo, visto por su propio ojo. Donde no hay puntos no puede ir. Los ingenieros lo calculan con geometría y lo llaman *espacio de trabajo* (será en el 7.1). A ella no se lo ha explicado nadie. Lo ha **recorrido**.

La de la derecha es la tímida, también con dos mil. Míralas juntas. Las dos han trabajado lo mismo.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** El álbum está hecho y guardado. Al volver, ejecuta todo hasta aquí.
>
> Falta lo mejor. Hasta ahora la mano ha hecho cosas y ha mirado qué salía. Ahora le vas a dar la vuelta.

---

## Parte 6 · El primer gesto a propósito

### 6.1 · Quiero esa nota

*Quiero ver mi yema ahí. ¿Qué ordeno?*

Piensa lo difícil que es. En P2.4 hizo falta un cuaderno entero de geometría para la pregunta contraria: sé dónde está, ¿dónde la veo? Y ella no sabe geometría. No sabe qué es una focal.

Pero tiene dos mil recuerdos. Hace lo que la niña del piano: busca **la vez que más se pareció**, y repite lo que hizo entonces.

A mano, con tres recuerdos. Quiere la yema en el píxel (33, 44):

| Recuerdo | La vio en | Resta | Cuadrados, sumados | Raíz: a qué distancia |
|---|---|---|---|---|
| 0 | (0, 0) | −33, −44 | 1089 + 1936 = 3025 | 55 |
| **1** | (30, 40) | −3, −4 | 9 + 16 = 25 | **5** |
| 2 | (100, 100) | 67, 56 | 4489 + 3136 = 7625 | 87 |

El más cercano es el **1**. Se va a la tabla de órdenes, se coge la fila 1, y se repite. Ya está. Eso es todo.

*(El «Tu turno 4» es esa tabla en dos líneas. La primera calcula todas las distancias a la vez. En `.sum(axis=1)` se suma **a lo ancho**, la columna con la fila de cada recuerdo: si se te olvida el `axis`, sumas los dos mil recuerdos en un solo número. La segunda usa `np.argmin`, que da **en qué puesto** está el menor. No `np.min`, que daría cuánto vale. Tú quieres saber qué recuerdo es, no a qué distancia estaba.)*

### 6.2 · La yema va a la cruz

![Cuatro fotos de la mano. En cada una hay una cruz blanca en un sitio distinto, y la yema roja del índice está justo debajo](imagenes/P2.5_a_la_cruz.png)

Cuatro sitios elegidos por nosotros. Cuatro veces, la yema **va a la cruz**. Con menos de un píxel de fallo.

Quédate un momento en esa foto. Hay una intención detrás del movimiento. Es la primera de todo el curso. Y ha bastado con jugar, guardar y recordar.

---

## Parte 7 · Atreverse

¿Y la tímida? Se le dan **300 recuerdos** a cada una, y se les piden cien sitios a los que se puede llegar.

| Con 300 recuerdos | Fallo medio |
|---|---|
| La que se atreve | 2,1 píxeles |
| **La tímida** | **17,0** |

**Ocho veces más.** Y usa *exactamente la misma función* que la otra. No es más tonta. Ha vivido menos cosas distintas.

Tú podrías decirme: pues que practique más. Lo he probado. Le he dado a la tímida dos mil recuerdos de los suyos, y he dibujado las dos:

![Fallo según el número de recuerdos. La que se atreve baja de 15 a menos de 1 píxel. La tímida baja de 26 a 13 y casi se queda plana](imagenes/P2.5_atreverse_o_repetir.png)

Con dos mil, la tímida falla **13 píxeles**. La que se atreve, con solo **diez** recuerdos, falla 10,7.

Lee eso otra vez. **Diez recuerdos variados valen más que dos mil parecidos.** La tímida no necesita más tardes de práctica. Necesita otras teclas.

> **Un robot aprende de lo que ha vivido. Si no se ha atrevido a ir a un sitio, no sabe volver a él.**

Y no es solo cosa de robots. Cuando un programa de reconocer caras falla con cierta gente, casi siempre es esto. No es que sea malo: es que en sus datos había **cajones vacíos**, y nadie los miró.

---

## Parte 8 · Dónde se rompe

### 8.1 · La media de dos aciertos

El álbum es una lista de sitios sueltos. ¿Y si lo que quiero cae **entre** dos recuerdos? Se me ocurrió una mejora de lo más sensata. En vez de copiar el recuerdo más cercano, coger los **cinco** más cercanos y hacer la media de sus órdenes. La media vence al ruido, lo dijimos en P2.3.

| Se hace la media de… | Fallo medio |
|---|---|
| 1, el más cercano | **0,85** |
| 2 | 2,0 |
| 5 | 2,6 |
| 20 | 3,3 |

**Peor.** Cuantos más, peor. ¿Cómo puede ser? Mira esto:

![La misma yema en el mismo píxel con tres dedos distintos. En la primera, el nudillo está muy doblado y el resto recto. En la segunda, el nudillo recto y el medio doblado. En la tercera, la media de las dos posturas: la yema ya no cae en la cruz](imagenes/P2.5_el_mismo_pixel.png)

Los dos primeros son recuerdos de verdad. La yema se ve en el **mismo píxel**, y el dedo está completamente distinto: en uno, el nudillo a 74 grados y lo demás casi recto; en el otro, el nudillo a 24 y el medio doblado a 65. Son dos maneras buenas de llegar al mismo sitio. La tercera es **la media de las dos**. Y la yema ya no está en la cruz: se ha ido casi diez píxeles.

Hay dos caminos para rodear un árbol, por la izquierda y por la derecha. Los dos son buenos. La media de los dos es **darse contra el árbol**.

Subráyalo. Una red neuronal, cuando no se le explica bien lo que tiene que hacer, contesta *medias*. En la etapa 3 y en la 10 nos vamos a pelear con ese árbol.

### 8.2 · El álbum que miente sin saberlo

Le he girado la cámara tres grados a escondidas. Como un golpe de los de P2.4. La mano no se entera, y sigue consultando su álbum tan tranquila:

| | Fallo al llevar las cuatro yemas |
|---|---|
| Antes del golpe | 0,8 píxeles |
| Después, con su álbum de siempre | **18,9** |
| Después, con 200 recuerdos **nuevos** | **2,7** |

Dos mil recuerdos viejos no valen nada, y no avisan. Pero mira la última fila. **Cinco segundos** de volver a jugar, y está casi curada. A la fórmula de P2.4 habría que decirle dónde está ahora la cámara. Esta solo necesita que la dejen aporrear el piano otro rato.

---

## Parte 9 · La mente del robot

Desde hoy, todos los cuadernos de práctica llevan esta sección. Siempre las **mismas cinco preguntas**, como un médico. Y las respuestas no salen de impresiones, sino de tres pruebas que hace la celda. Su mente es, por ahora, muy sencilla: un álbum y una manera de buscar en él.

**1. ¿Qué percibe, y qué se le escapa?** Sus 16 ángulos, y dónde ve sus cuatro yemas. Se le escapa muchísimo. *Prueba 1*: el mismo píxel, con dos dedos distintos. Es la foto que acabas de ver. Mirando solo la yema **no puede saber cómo tiene doblado el dedo**. Tampoco ve la distancia (C2.4), ni nota nada al tocar.

**2. ¿Qué cree sobre su cuerpo y su entorno?** Una sola cosa: *si repito lo que hice, veré lo que vi*. *Prueba 2*: repite 30 órdenes antiguas, y acierta siempre, con un fallo de 0,0. Con razón: el simulador repite clavado. Un robot de verdad, con ruido y holgura, ya no tanto. Y es una creencia frágil. Lo has visto en la 8.2. No sabe que hay un mundo. Solo conoce su mano.

**3. ¿Cómo decide?** Al balbucear no decide: tira un dado. Al ir a la cruz, elige lo más parecido. *Prueba 3*: se le pide la yema en una esquina de la foto, a la que no llega ni soñando. Y ella elige el recuerdo 508 y se queda a **197 píxeles**, tan contenta. **No sabe decir «no puedo».**

**4. ¿Qué ha cambiado dentro de la red al aprender?** Todavía no hay red. Ha cambiado la memoria, de 0 a 2000 filas. Aprender, aquí, es **acumular**. No ha entendido nada: no podría decirte qué hace el motor 5.

**5. ¿Qué ayuda necesita ahora?** No más práctica. De mil a dos mil recuerdos solo gana unas décimas. Necesita **resumir**. Guardar dos mil fotos para saber moverse es como aprenderse de memoria todas las sumas en vez de aprender a sumar. Una recta (3.2) y después una red (3.5) harán lo mismo con unos pocos números. Y acertarán **entre** los recuerdos, donde hoy se da contra el árbol.

---

## Parte 10 · Dónde está hoy el aprendizaje

En P2.4 la mano predecía píxeles perfectamente, con una fórmula que **le dimos**. Hoy hace algo un poco peor, con algo que **es suyo**. Ya has visto en qué se nota: el día del golpe.

**¿Y un bebé?** Los movimientos de un recién nacido parecen al azar, y no lo son del todo. Hicieron un experimento precioso. Le ataban un peso pequeñito en la muñeca que tiraba del brazo hacia abajo. Si el bebé **veía** ese brazo, hacía fuerza y lo mantenía arriba. Si no lo veía, el brazo se le iba. (El cuaderno trae el enlace a una [revisión de 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738858).) Con pocas semanas de vida, ver la mano y moverla ya van juntos. Es la idea de este curso.

**Y dónde falla la comparación.** El bebé no tira un dado. Repite lo que le ha gustado, y busca lo que le sorprende. La nieta de la vecina, el día que descubrió los graves, se pasó una hora en los graves. Nuestra mano juega con el mismo interés a todo, incluso a lo que se sabe de memoria. La curiosidad llegará en el 5.9. Y otra cosa: el bebé **crece** mientras aprende. Su álbum se le queda viejo cada mes.

---

## Parte 11 · El hito

**Un álbum completo y repartido por todo el recorrido de los dedos.**

Lo lee del disco, como hará la etapa 3, y pide:

1. Las 2000 experiencias, sin ninguna yema perdida. **Y de verdad**: repite cinco al azar y compara lo que ve con lo que hay apuntado.
2. Los 160 cajones con al menos un **4 %** cada uno. Salió 5,7 en el peor. Y tu `reparto` tiene que **suspender** a la mano tímida, que saca un 0,0.
3. Con tu `recordar`, llevar de verdad las cuatro yemas a 25 sitios nuevos, con menos de **2 píxeles** de fallo medio. Salió 0,76.

El segundo tiene su gracia. No basta con aprobar a la buena: hay que suspender a la mala. Un examen que aprueba a todo el mundo no examina nada.

| Línea | Cómo leerla |
|---|---|
| `np.load(archivo)` | Abre la caja. Cada tabla se pide por su nombre: `album["ojos"]` |
| `np.concatenate([… for d in range(4)])` | Los cuatro motores del índice salen de un recuerdo, los del corazón de otro, y así. **Pega trozos de recuerdos distintos** |
| `if se_tocan(nueva): continue` | Al pegar trozos puede salir una postura en la que los dedos chocan. Esa se salta |

La segunda línea tiene miga. La mano **nunca había hecho** esas posturas. Las ha compuesto, con el índice de un martes y el pulgar de un jueves. Puede porque cada dedo va por su cuenta. Es la primera vez que hace algo que no había vivido.

---

## Parte 12 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P2.4.

| Orden | Qué hace |
|---|---|
| `carpeta_de_datos()` | Busca la carpeta `datos/` del curso, subiendo desde donde está el cuaderno |
| `yemas_de(imagen)` | El buscador por color de siempre, más rápido y con decimales. Suma los números de fila y columna de cada mancha y divide entre cuántos hay |
| `ir_a(postura)` | Da la orden y espera cuatro décimas |
| `DESDE`, `HASTA` | Los topes del balbuceo. Más estrechos que los de los motores, para que los dedos no se estorben tanto |
| `balbucear_timida(…)` | Suma a la postura relajada números pequeños al azar |
| `tira(fotos)` | Pega fotos una al lado de otra |
| `nubes(vistas, imagen)` | Aclara la foto y pinta un punto por experiencia y dedo |

---

## Parte 13 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| «Primero, los dos ejercicios de arriba» | Falta `sortear` o `una_experiencia` |
| Los números de `sortear` no cuadran | Has fabricado otro dado dentro. Usa el que recibe la función |
| La yema va a sitios absurdos | Falta `axis=1`: has sumado toda la tabla |
| `recordar` devuelve siempre 0 | Es `np.argmin`, no `np.min` |
| El hito no encuentra el álbum | Has reiniciado en Colab, y se ha borrado. Repite el apartado 4.2 |
| Se queda sin memoria | Baja `CUANTAS` para probar, y sube a 2000 para el hito |

---

## Parte 14 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Balbuceo motor | Moverse sin objetivo para descubrir qué pasa. El piano |
| Experiencia | Lo que ordené, lo que sentí y lo que vi, juntos |
| Conjunto de datos, *dataset* | Muchas experiencias con el mismo formato. El álbum |
| Semilla | El número que decide todo el azar de un experimento, para poder repetirlo |
| Histograma | Cuántos valores caen en cada cajón |
| Espacio de trabajo | Todos los sitios a los que llega un dedo |

El álbum vuelve en casi toda la etapa 3. Buscar el recuerdo más parecido, en el 3.5, como **rival**: si la red no lo mejora, no vale la pena. Juntar experiencia sin un objetivo, en el 5.9, con curiosidad, y en el 10.1, copiando a una persona. Y mirar los datos antes de usarlos, siempre. Es la mitad del trabajo.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y la mano juega | Recuadro y Parte 1 |
| 3. Una postura al azar | Parte 2 |
| 4. Vivir una experiencia | Parte 3 |
| 5. ¿Es un buen álbum? | Partes 4 y 5 |
| 6. El primer gesto a propósito | Partes 6, 7 y 8.1 |
| 7. La mente del robot | Parte 9 |
| 8. Dónde está el aprendizaje | Partes 8.2 y 10 |
| 9. Hito 2.5 | Parte 11 |
| 10 a 12. Por dentro, problemas y palabras | Partes 12, 13 y 14 |

Unas dos horas. El final del apartado 5 es buen sitio para partirlo. Cuando llegues a la celda larga, déjala trabajar y levántate a por un vaso de agua. Se lo ha ganado ella, y tú también.

La imagen para llevarte: una casa a la hora de la siesta. Alguien aporrea un piano. Y de pronto, un silencio, y una nota sola.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C2.5 vamos a la feria, a perder dinero en un tablero de clavos, y descubrimos que el azar tiene forma, siempre la misma. También una cuenta que dice que dos mil recuerdos no son nada, y otra que dice por qué, aun así, bastan. Si de hoy te quedas con una sola cosa, que sea el árbol de la Parte 8.1.
