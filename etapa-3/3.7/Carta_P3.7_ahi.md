# Carta del cuaderno P3.7

## Más arriba, a la izquierda, ahí

*Para leer antes de abrir `P3.7_ahi.ipynb`. Va después de la carta de C3.6.*

---

Querido nieto:

Tu abuela me pide a veces que le rasque la espalda. Y es un espectáculo, porque lo hacemos hablando:

«Más arriba. Más. Un poco a la izquierda. No tanto. Baja… **ahí**. Ahí, ahí, ahí».

Fíjate en lo que **no** dice. No dice «sube el codo quince grados». Ni sabe mis ángulos ni le importan. Ella tiene un **sitio** en la cabeza. Yo pruebo, ella me dice cuánto falta, y corrijo. Tres o cuatro veces, y llego.

Hasta hoy tu mano sabe hacer una cosa: le das ángulos y te dice dónde acaba. Es el camino de ida. Pero cuando tú coges un vaso no piensas «hombro 32, codo 71». Piensas **«ahí»**, y el brazo se apaña.

Hoy la mano aprende el camino de **vuelta**: tú eliges el sitio, y ella encuentra los ángulos. Se llama **cinemática inversa**. Y la vamos a hacer de dos maneras. Pensando, con un modelo de su cuerpo. Y rascando la espalda: sin saber nada de nada, solo mirándose.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 6.

> **Lo que necesitas de antes**
>
> **De P3.6:** la cinemática directa. De los ángulos, al sitio.
>
> **De C1.1:** la derivada con números. Mueves un poquito la entrada, y divides lo que cambia la salida entre lo que has movido.
>
> **De C3.6:** las columnas de una tabla dicen dónde acaba cada cosa.
>
> **De P3.3:** la montaña con niebla. Un paso, volver a tocar el suelo, otro paso.

---

## Parte 1 · El muro

Para ir de los ángulos al sitio hay una receta: girar la yema cuatro veces. Para volver, lo normal sería darle la vuelta a la receta. Despejar, como en una ecuación.

Pruébalo con tu propio dedo y verás el problema. Apoya la yema en la mesa. ¿Qué ángulo tiene tu nudillo? Ahora **súbelo y bájalo sin levantar la yema**. Se puede. Entonces, ¿cuál era «el» ángulo que corresponde a ese sitio? No hay uno. Hay **infinitos**.

Y si señalas un punto en la pared de enfrente, no hay ninguno.

Una ecuación que unas veces tiene infinitas soluciones, y otras ninguna, no se despeja. Para algunos robots, con las piezas puestas de cierta manera, hay fórmula. Para uno cualquiera, no.

> **Si no hay fórmula para ir al revés, ¿cómo llega un dedo a donde quiere?**

---

## Parte 2 · Tocar cada mando

### 2.1 · El primer día en la grúa

Imagina que te sientan en una grúa por primera vez. Cuatro palancas, sin etiquetas. ¿Qué haces? Mueves la primera **un poquito**, miras qué pasa, y la devuelves. Luego la segunda. Y te lo apuntas.

Vamos a hacerlo con el índice. Un grado cada motor, por separado, y miramos cuánto se desplaza la yema:

![El dedo de lado, en reposo. Desde la yema salen tres flechas: la del nudillo, larga, hacia atrás y arriba; la del medio, más corta; y la de la punta, muy corta](imagenes/P3.7_tocar_cada_mando.png)

Cada motor empuja la yema hacia un lado y con una fuerza. Ponlo en una tabla, con una **columna por motor**:

| Milímetros por grado | nudillo | lado | medio | punta |
|---|---|---|---|---|
| hacia delante | −1,50 | −0,02 | −1,09 | −0,57 |
| hacia el lado | 0,00 | 1,17 | 0,00 | 0,00 |
| hacia arriba | 1,31 | −0,01 | 0,48 | 0,12 |

**Por columnas**: el de lado mueve la yema de lado, y casi nada más. Los otros tres no la mueven nada de lado. **Por filas**: si quiero *subir*, el que más ayuda es el nudillo.

Es la derivada de C1.1, con cuatro mandos en vez de uno, y tres resultados en vez de uno. Los libros la llaman **jacobiano**, por un señor apellidado Jacobi. Nosotros la llamaremos **la tabla de efectos**, que dice lo que es.

### 2.2 · La cuenta, a mano

Con una máquina de juguete de dos mandos. Le das *a* y *b*, y te devuelve dos números: *2a + b*, y *5b*. Con los dos mandos en 1 da (3, 5).

```text
     muevo a, de 1 a 2:   da (5, 5)     ha cambiado  (2, 0)    ← primera columna
     muevo b, de 1 a 2:   da (4, 10)    ha cambiado  (1, 5)    ← segunda columna
```

La tabla: `[[2, 1], [0, 5]]`. No he mirado dentro de la máquina. Solo he tocado.

*(El «Tu turno 1» es una columna: el sitio con ese motor movido, menos el sitio de ahora, entre el `paso`. `funcion` es una caja: cualquier cosa que, dándole ángulos, diga un sitio. No te preguntes todavía qué hay dentro. Hoy cambiará tres veces.)*

---

## Parte 3 · Leerla al revés

### 3.1 · De lo que quiero, a lo que giro

La tabla contesta: *«si giro tanto, ¿cuánto se mueve?»*. Yo quiero lo contrario: *«para moverme tanto, ¿cuánto giro?»*.

Con una tabla fácil, `[[2, 0], [0, 5]]`, y queriendo moverme (4, 5), se hace de cabeza. El primer mando mueve 2 por cada vuelta, y quiero 4: **dos** vueltas. El segundo mueve 5, y quiero 5: **una**.

Con la del índice no es tan fácil. Tres motores empujan hacia atrás a la vez, cada uno a su manera. Y son **tres** condiciones para **cuatro** mandos: sobra uno. NumPy tiene quien lo resuelve, y ya la conoces. Es `np.linalg.lstsq`, la que encontraba las mejores rectas en P3.3. Le das la tabla y lo que quieres, y encuentra los giros. Y si hay varias maneras, te da **la que menos mueve los motores**. La del vago. En C3.7 la abrimos por dentro.

*(El «Tu turno 2» es llamarla. Una línea. Devuelve una lista de cosas, y la que quieres es la primera: de ahí el `[0]` del final.)*

### 3.2 · La tabla caduca

Vamos a pedirle que la yema retroceda. Primero 1 milímetro, luego 10, luego 30:

![Tres pares de flechas: lo que se pide y lo que hace la yema. Con 1 milímetro coinciden. Con 10, se tuerce un poco hacia abajo. Con 30, cae mucho](imagenes/P3.7_la_tabla_caduca.png)

| Pido | Se mueve | Falla |
|---|---|---|
| 1 mm hacia atrás | 1,0 atrás | 0,01 mm |
| 10 | 10,4 atrás y 1,4 abajo | 1,5 |
| 30 | 32,0 atrás y **12,9 abajo** | 13,0 |

Con uno, clavado. Con treinta, retrocede bien y además se cae. ¿Miente la tabla? No. Es que la mediste **aquí**. El dedo recorre un arco, y la tabla cree que el arco es recto. De cerca, un trocito de arco y una recta son lo mismo. De lejos, no. Es la calle plana de C0.5.

Y mira cómo crece el fallo. De 1 a 10, diez veces más lejos, falla **cien** veces más. Dale la vuelta, porque es una noticia estupenda: diez veces más **cerca**, cien veces **mejor**. En un momento nos va a venir de perlas.

---

## Parte 4 · Muchas veces, un poco

### 4.1 · La espalda de tu abuela

La solución la conoces de la montaña con niebla. No des un salto. Da un paso, **vuelve a tocar el suelo**, y da otro.

1. ¿Cuánto falta? La flecha de donde estoy a la meta.
2. Mido la tabla **aquí**. La de antes ha caducado.
3. Calculo los giros. Sin pasarme de 20 grados en ninguno.
4. Los doy, sin salirme de los límites de los motores.
5. Otra vez.

A mano, la primera vuelta. La yema está en (68,9 ; −8,1 ; 204,2). La quiero en (60 ; 10 ; 215). Falta (−8,9 ; 18,1 ; 10,8), que son 22,9 milímetros. La tabla contesta: 10,0 al nudillo, 15,5 al lado, −3,4 al medio, −4,7 a la punta. Los doy. Y ahora está en (57,3 ; 11,0 ; 213,0):

![El dedo en tres posturas: la de salida, la de la primera vuelta y la de la segunda, que ya casi coincide con la cruz](imagenes/P3.7_en_tres_vueltas.png)

| Vuelta | Lo que falta |
|---|---|
| al empezar | 22,9 mm |
| 1 | 3,5 |
| 2 | 0,5 |
| 3 | **0,01** |

**Tres vueltas.** (El cuaderno dice cuatro, porque cuenta también la de salida.) La montaña con niebla necesitaba cientos. ¿Por qué aquí tan pocas? Porque la cuesta solo te dice *hacia dónde*. La tabla te dice hacia dónde **y cuánto**. Y porque de cerca acierta muchísimo más: la noticia estupenda de antes.

*(El «Tu turno 3» son dos huecos. Lo que falta: **la meta menos donde estoy**, en ese orden. Al revés, la yema sale corriendo hacia el lado contrario. Y los giros: llamar a tu función de antes con la tabla y lo que falta.)*

> **No hay fórmula para ir al revés. Se busca: medir la tabla, dar un paso corto, volver a medir.**

### 4.2 · ¿Y si la tabla está mal?

Esto no está en el cuaderno, y es de lo más importante que puedes aprender hoy. He estropeado la tabla **a propósito**. En cada vuelta, a cada una de sus doce casillas le cambio el valor al azar, hasta un 30 % arriba o abajo. Y lo repito con cincuenta estropicios distintos:

| La tabla | ¿Llega? |
|---|---|
| Buena | En 3 vueltas |
| Cada casilla mal, hasta un 30 % | **Las 50 veces.** En unas 6 vueltas |
| Hasta un 60 % | 35 de 50 |
| Con el signo de un motor cambiado | **Nunca** |

Con una tabla malísima… ¡llega igual! Tarda el doble y ya está. Porque no se fía de ella: se fía de **volver a mirar cuánto falta**. Yo tampoco sé dónde tiene tu abuela el picor. Me basta con entender si voy mejor o peor.

Eso sí: el **signo** tiene que ir bien. Si cuando ella dice «arriba» yo bajo, podemos estar toda la tarde.

El que mira no necesita saber mucho. El que no mira necesita saberlo todo.

---

## Parte 5 · En la mano de verdad

### 5.1 · Pensar no basta

Hasta aquí todo ha sido pensar. ¿Y al moverse? Se le mandan los ángulos a la mano. Y se queda a **4,7 milímetros** del sitio.

Compara lo que se pidió con lo que marcan los sensores:

```text
        orden      39,7    13,6    20,4    9,7
        sensor     38,2    11,3    20,1    9,7
```

El dedo **pesa**. Los motores son muelles, y se quedan cortos. Es lo de C1.5 y C2.3. Y tiene un arreglo que ya usabas en P2.3: si me he quedado corto, **pido un poco más**. A lo que mandé, le sumo lo que faltó.

A mano, con el nudillo: quería 39,7 y marca 38,2. Han faltado 1,5. La orden nueva es 39,7 + 1,5 = **41,2**. No porque quiera 41,2, sino para que acabe en 39,7. Es el que pone el despertador diez minutos antes porque se conoce.

Con dos correcciones, de 4,7 milímetros a **una décima**. Pensar te lleva cerca. **Medir y corregir** te lleva al sitio.

*(El «Tu turno 4» es esa resta y esa suma. Lo que quería menos lo que marca, sumado a la orden. Ojo con a qué se lo sumas: a la **orden** anterior, y no a lo que querías. La segunda vez ya no son lo mismo.)*

(En el simulador los sensores son perfectos. En un robot de verdad, lo que quede será el error de los sensores.)

### 5.2 · Que dibuje

Un círculo son sesenta metas seguidas, cada una un poco más allá que la anterior:

![Cuatro fotos de la mano mientras la yema del índice va dejando en el aire el rastro de un círculo](imagenes/P3.7_dibuja_un_circulo.png)

Nadie ha escrito «para hacer un círculo, el nudillo así y el medio asá». Le has dado los **puntos**, y ella ha encontrado los ángulos de los cuatro motores.

---

## Parte 6 · Un respiro

> **Buen sitio para parar.** Se toca cada mando y se apunta qué hace. La tabla se lee al revés para saber cuánto girar. Como caduca, se da un paso y se vuelve a medir. Y al final, se mira cuánto falta y se pide un poco más.
>
> Lo que viene es la parte bonita.

---

## Parte 7 · Le da igual quién se lo diga

Mira bien tu función `buscar`. No sabe geometría. No sabe lo que es un hueso. Solo pregunta una cosa: *«con estos ángulos, ¿dónde estaría?»*.

Así que puede preguntarle a **cualquiera**. Hasta ahora se lo preguntaba al plano de P3.6. Vamos a cambiarle la caja, y ponerle dentro **la red de P3.5**. La que solo ha balbuceado, y no ha visto un plano en su vida.

Veinte puntos, la mano de verdad, y sin corregir: se queda, de media, a **0,8 milímetros**. El peor, a 1,2.

(¿Mejor que el plano, que se quedaba a 4,7? Sí, y ya sabes por qué: lo medimos en la carta de P3.6. La red aprendió de las **órdenes**, y el peso del dedo le venía incluido.)

Párate aquí, que ha pasado algo grande. Esta mano ha aprendido a **llegar** a un sitio sin que nadie le haya enseñado a llegar. No ha practicado llegar. Solo balbuceó, sin querer nada. De ahí sacó cómo es su cuerpo. Y de cómo es su cuerpo, cómo usarlo.

---

## Parte 8 · Llegar mirándose

### 8.1 · Sin nada

Vamos a quitárselo todo. Ni plano, ni red, ni milímetros. Ni siquiera sabe dónde tiene el ojo. Solo la imagen, y una meta: **este píxel**.

¿Se puede? La tabla de efectos era *tocar y mirar*. Pues que toque y mire, con los ojos. Mueve cada motor seis grados y cuenta **cuántos píxeles** se desplaza su yema. La tabla tendrá dos filas, columna y fila de la foto, y cuatro columnas:

| Píxeles por grado | nudillo | lado | medio | punta |
|---|---|---|---|---|
| columna de la foto | 0,08 | **−1,57** | 0,03 | 0,01 |
| fila de la foto | 0,08 | 0,09 | **0,59** | **0,44** |

Cuatro gestos. Un balbuceo pequeñito y con intención. Y ya sabe qué hace cada motor **en su propia imagen**, sin que nadie le haya dicho cuántos huesos tiene.

Mira la columna del nudillo. **Casi cero.** Y es el motor que más mueve la yema: dos milímetros por grado. ¿Dónde se han ido? La mueve **hacia el ojo**. Es el tren que viene de frente, que parece quieto. Para esta manera de mirar, en esta postura, el nudillo no sirve para nada. Guárdatelo para C3.7.

*(El «Tu turno 5» es la misma línea del 1, cambiando la caja: en vez de preguntar a `funcion`, pregunta a `mover_y_mirar`, que mueve el dedo de verdad y te devuelve el píxel. Compruébalo: es la misma idea con otro interlocutor.)*

### 8.2 · Volver a medir

![A la izquierda, midiendo la tabla una sola vez, la yema se acerca, se desvía y se aleja de la cruz. A la derecha, volviendo a medirla, corrige y llega](imagenes/P3.7_llegar_mirandose.png)

El punto blanco es donde empieza la yema. La cruz roja, la meta. A la izquierda mide la tabla **una sola vez**, al principio. Se acerca, y luego se desvía y se va alejando. A la derecha **vuelve a medirla** cada tres gestos. Y llega.

| Lo que falta tras cada gesto | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 12 |
|---|---|---|---|---|---|---|---|---|
| Midiendo una vez | 94,8 | 31,7 | 32,5 | 24,8 | 28,5 | 29,8 | 32,6 | **48,5** |
| Cada tres gestos | 94,8 | 31,7 | 32,5 | 18,5 | 9,2 | 4,2 | 0,0 | **0,0** |

Hasta el tercero son iguales, porque usan la misma tabla. Y del segundo al tercero no avanzan: ya está caducada. En el cuarto, una la renueva y la otra no.

En el cuaderno verás otra meta en la que la buena primero **se aleja** (16,9… 22,5… 49,4) y luego vuelve y acaba a cero. No te asustes. Entre medición y medición va con una tabla vieja, y a veces se nota. He probado a medirla en **cada** gesto: 94,8 · 23,6 · 1,0 · 0,1. Llega en cuatro. Pero medir cuesta cinco o seis movimientos cada vez. Es el dilema de siempre: mirar mucho, o moverse mucho.

### 8.3 · Le mueven el ojo

La prueba más dura. Alguien le mueve el ojo **tres centímetros**, sin avisar:

| | Pensando, con el plano y la fórmula de la cámara | Mirándose |
|---|---|---|
| El ojo en su sitio | 1,3 píxeles | 0,1 |
| El ojo movido 3 cm | **32,5** | **0,1** |

La que piensa falla, y ni se entera. A la que se mira le da **exactamente igual**. Ni siquiera sabía dónde estaba el ojo antes.

Entonces, ¿para qué queremos pensar?

| | Pensar, con un modelo | Mirarse |
|---|---|---|
| Cuántos movimientos | Uno | Unos veinte |
| Si el modelo está mal | Falla, y no se entera | Le da igual |
| Si no se ve la yema | Funciona | No puede |

Tú usas las dos. Lanzas la mano hacia el vaso **pensando**, de un solo golpe. Y los últimos centímetros los haces **mirando**.

---

## Parte 9 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?**

Cuando piensa, nada: solo hace cuentas. Cuando se mira, su yema y la meta, en píxeles. Y se le escapa la **profundidad**. Dos sitios distintos del espacio pueden caer en el mismo píxel, y ella diría «ya he llegado».

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que, aquí y ahora, cada motor hace **lo que dice su tabla**. Es una creencia pequeña, y caduca enseguida. *Prueba 3*: un grado de nudillo, en reposo, lleva la yema 1,5 atrás y 1,3 **arriba**. Con el dedo cerrado, el mismo grado la lleva 1,1 atrás y 1,1 **abajo**. El mismo gesto hace lo contrario. Por eso vuelve a medir.

**3. ¿Cómo decide?**

Por primera vez en el curso tiene una **meta**. No repite algo que hizo: calcula qué hacer para que pase lo que quiere. Y en la *prueba 2* se ve lo de tu dedo en la mesa:

![Tres dedos en posturas distintas con la yema en el mismo punto exacto](imagenes/P3.7_tres_maneras.png)

La misma yema, tres posturas. Según dónde empiece a buscar, encuentra una u otra: la que le pilla más a mano. Ninguna es «la buena».

**4. ¿Qué ha cambiado dentro al aprender?**

Con el plano, nada. Mirándose, **ocho números**: su tabla. Es aprendizaje, del más breve que existe. Lo usa tres gestos y lo tira.

**5. ¿Qué ayuda necesita ahora?**

Un poco de juicio, para empezar. *Prueba 1*: le piden un punto demasiado lejos. Se queda a 49 milímetros, con el brazo estirado, y **no avisa**. Hay que mirar el error. Y sobre todo, ver mejor. Todo esto depende de una pegatina roja en la yema. Si se la quitas, o si otro dedo la tapa, se queda ciega. Es el tema 3.8.

---

## Parte 10 · Dónde está hoy el aprendizaje

Lo que la mano aprendió **balbuceando, sin querer nada**, le ha servido para hacer algo **a propósito**. No se ha entrenado para llegar a un punto. Llegar le ha salido **gratis**. Es la primera vez que lo ves, y es una de las ideas más hondas del curso: entender cómo eres sirve para todo lo que quieras hacer después.

**¿Y un bebé?** Hacia los cuatro meses, los primeros intentos de coger un juguete van a trompicones. Un trozo, corrige. Otro trozo, corrige. Como tu `llegar_mirando`. Con la práctica, el movimiento sale de un solo tirón. Ya no necesita mirarse tanto, porque **el modelo de dentro** se ha vuelto bueno.

**Dónde falla la comparación.** El bebé no mide su tabla motor a motor, volviendo cada vez al mismo sitio. Lo hace todo mezclado, mientras juega.

---

## Parte 11 · El hito

**Error medio menor de 5 milímetros en 100 puntos.** Medido en la mano, y no en la cabeza. Y además, sin plano.

Son 25 puntos por dedo, pulgar incluido. Con tu corrección, sale **0,00** en los cuatro.

Después, le mueven el ojo, y a cada dedo se le señala **un píxel** de la foto. Tiene que llegar a menos de 3 píxeles, mirándose. Sale 0,0 en los cuatro.

| Línea | Cómo leerla |
|---|---|
| `np.column_stack(columnas)` | Pone varias listas de pie, una al lado de otra |
| `np.clip(giros, -20, 20)` | Recorta: nada por debajo de −20 ni por encima de 20. Suelo y techo |
| `*limites("indice")` | Mete los dos resultados, mínimos y máximos, como dos datos seguidos |
| `lambda a: a_pixel(dedo(a))` | Una función de usar y tirar: del ángulo al sitio, y del sitio al píxel |
| `rcond=None` | Un ajuste de `lstsq`. Si no lo pones, protesta |

---

## Parte 12 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P3.6.

| Orden | Qué hace |
|---|---|
| `yema_con_geometria(plano, angulos)` | Lo que escribiste en P3.6 |
| `limites(cual)` | Hasta dónde gira cada motor de ese dedo |
| `con_este_dedo(cual, angulos)` | Las 16 órdenes: un dedo donde tú digas, y el resto en reposo |
| `mover_y_mirar(cual, angulos)` | Manda la orden, deja pasar 0,6 segundos de simulación y busca la yema en la foto |

---

## Parte 13 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El error crece en cada vuelta | `falta` está al revés. Es la meta menos donde estás |
| Va dando bandazos y no acaba | Pasos demasiado largos para la tabla. Recorta más los giros |
| Se queda lejos y quieto | La meta está fuera de su alcance, o un motor ha llegado a su tope |
| `SVD did not converge` | Hay un `nan`: el ojo no ha visto la yema. Prueba otra meta |

---

## Parte 14 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Cinemática inversa | Del sitio que quieres, a los ángulos |
| Jacobiano | La tabla de efectos: cuánto mueve cada motor en cada dirección |
| Guiado visual, *visual servoing* | Llegar a un sitio corrigiendo con lo que ve la cámara. La espalda de tu abuela |
| Bucle cerrado | Actuar, medir, corregir. *Abierto* es actuar sin mirar |

Tu `buscar` vuelve en el 7.5, para llevar la mano entera, y en la etapa 8, con el brazo. La tabla de efectos, en el 3.9, para descubrir **qué hueso ha cambiado**. Llegar mirándose, en el 7.4: los últimos centímetros hasta el vaso. Y pensar y luego corregir, en todo robot que funcione.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro y Parte 1 |
| 2. Una tabla: qué hace cada motor | Parte 2 |
| 3. Leer la tabla al revés | Parte 3 |
| 4. Muchas veces, un poco | Parte 4 |
| 5. En la mano de verdad | Partes 5 y 6 |
| 6. Le da igual quién le diga dónde está | Parte 7 |
| 7. Lo que ve la mano: llegar mirándose | Parte 8 |
| 8. La mente del robot | Parte 9 |
| 9. Dónde está el aprendizaje | Parte 10 |
| 10. Hito 3.7 | Parte 11 |
| 11 a 13. Por dentro, problemas y palabras | Partes 12, 13 y 14 |

Dos horas, y cinco «Tu turno». El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: una espalda, una mano que no sabe nada, y una voz que dice «más arriba… a la izquierda… **ahí**».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C3.7 abrimos `lstsq`, que es de las cosas más útiles que ha inventado nadie, y resulta que son dos líneas. Verás por qué el camino más corto llega siempre en ángulo recto, cómo mover los motores sin que la yema se entere, y por qué un dedo estirado vuelve locos a los robots. Si hoy algo se te resiste, será la tabla de efectos de la Parte 2. Haz la de juguete, la de *2a + b* y *5b*, con otros números. Dos minutos. Cuando te salga, sabes lo que es un jacobiano, y eso no lo dice mucha gente.
