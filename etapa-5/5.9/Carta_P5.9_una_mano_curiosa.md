# Carta del cuaderno P5.9

## La caja del tren

*Para leer antes de abrir `P5.9_una_mano_curiosa.ipynb`. Va después de la carta de C5.8.*

---

Querido nieto:

Cuando cumpliste un año te compramos un tren. De madera, precioso, con sus vagones de colores. Costó un dineral. Tu abuela lo envolvió en una caja grande, con papel de seda.

Sacaste el tren. Lo miraste. Lo dejaste a un lado. Y te metiste en **la caja**.

Una hora. Te metías, te salías, la volcabas, te la ponías de sombrero. Golpeabas el fondo, y luego la tapa, y te quedabas escuchando. Rompías un trocito de papel. Otro trocito. Tu madre decía: «Pero si no hace nada». Y yo te miraba, y pensaba que ninguno de los que estábamos allí sabía ya tanto de aquella caja como tú.

Nadie te había pedido nada. Nadie te iba a dar un premio.

Todas nuestras manos, hasta hoy, han hecho **lo que les premiábamos**. Acercar el cubo a la meta, un centímetro, dos. Hoy apagamos los premios. Del todo. Y a cambio le vamos a dar a la mano lo que tenías tú dentro de la caja: **gusto por lo que no se espera**.

Se nos va a quedar embobada delante de una lamparita. Pero de eso también se aprende.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 6.

> **Lo que necesitas de antes**
>
> **De P5.5:** la mano que salía de lejos. Sus primeros roces fueron malos, y aprendió a no acercarse nunca más.
>
> **De P5.6:** PPO mejora la manera de decidir, con los premios que le des.
>
> **De P5.8:** antes de decir «esto es mejor que aquello», varias semillas y un margen.

---

## Parte 1 · El muro

Apaga los premios, y piensa qué hace cualquiera de las manos que hemos entrenado. Nada. Todas las notas son cero. Acercarse, cero. Alejarse, cero. No hay hacia dónde ir. Ya nos pasó con las hermanas de P5.5: donde no hay premio ni castigo, una mano se queda mirando el cubo de lejos para siempre.

Y tú, dentro de la caja, tan contento.

> **¿Qué hace que alguien se mueva, cuando nadie le va a dar nada?**

---

## Parte 2 · La sorpresa

### 2.1 · Las llaves

Cierra los ojos, y deja caer las llaves al suelo. ¿Sabes cómo van a sonar? Claro. Lo sabes antes de que lleguen.

Si sonaran como una campana, te darías la vuelta. Eso es una **sorpresa**: la distancia entre lo que esperabas y lo que ha pasado.

O sea, que para sorprenderse hace falta **esperar algo**. De eso se encarga una red pequeña, a la que llamaremos *la que adivina*. Antes de cada movimiento mira dónde está la yema respecto al cubo, y hacia dónde se va a mover. Y contesta: «el cubo se moverá tantos milímetros hacia delante, y tantos de lado». Luego el cubo se mueve. Y se ve cuánto ha fallado.

### 2.2 · A mano

| Esperaba | Ha pasado | Sorpresa |
|---|---|---|
| 0 y 0 | 3 y 4 | **5** (Pitágoras: 3² + 4² = 5²) |
| 5 y 0 | 5 y 0 | **0** |

*(El «Tu turno 1» es esa distancia, fila a fila. `np.linalg.norm` con `axis=1`.)*

Mira la segunda fila. El cubo se movió 5 milímetros, que es bastante. Sorpresa, ninguna. No cuenta lo grande que sea lo que pasa. Cuenta que **ya lo sabía**.

---

## Parte 3 · Un álbum de cosas que pueden pasar

Si no hay premio, ¿cómo sabremos si a la mano le va bien? Con la meta no, que hoy le da igual. Lo que queremos es que **descubra**. Que haga con el cubo muchas cosas distintas.

Así que llevamos un álbum. Cuadriculamos la mesa en casillas de 6 milímetros, y en cada intento apuntamos cuánto se ha desplazado el cubo desde donde estaba, y en qué casilla cae. Trece milímetros hacia delante son 13 / 6 = 2,2, o sea, dos casillas. «Dos adelante, cero de lado.» Cromo nuevo.

*(El «Tu turno 2» es dividir y redondear.)*

El álbum es un **conjunto**, un `set`: una lista que no admite repetidos. Si mueves el cubo diez veces igual, tienes un cromo. No diez.

---

## Parte 4 · Encender la curiosidad

### 4.1 · Cambiar una línea

Y ahora fíjate en lo poquísimo que hay que hacer. PPO mejora lo que le premies. No pregunta de dónde sale el premio. Ayer era «los centímetros que se acerca el cubo a la meta». Hoy será **la sorpresa**.

Una línea.

*(El «Tu turno 3» es esa línea. Llamar a tu función con lo que esperaba y lo que se ha movido.)*

### 4.2 · Lo que pasa

![Tres gráficas. La curiosa llega a unos trescientos efectos distintos, y la del azar se queda en menos de doscientos. La curiosa acaba tocando el cubo en todos los intentos. Y los sitios donde acaba el cubo llenan toda la mesa, mientras que los del azar se amontonan en el centro](imagenes/P5.9_la_curiosa_y_el_azar.png)

Seiscientos cuarenta intentos, sin un solo premio de fuera. La verde es la curiosa. La gris se mueve al azar.

Mira la del centro. Al principio, la curiosa casi nunca toca el cubo. Lo roza alguna vez, por casualidad. Y las primeras veces que lo roza, la que adivina **falla**. No se lo esperaba. Eso da premio. Así que vuelve. En unas pocas tandas lo toca en todos los intentos.

Nadie le ha dicho que el cubo es interesante.

Ahora la de la derecha: dónde acaba el cubo. Los puntos grises se amontonan en el medio. Los verdes llegan a **todas partes**, y muchos están al fondo, contra el borde. Ha aprendido a **llevárselo lejos**. ¿Por qué lejos? Porque lejos pasaban cosas que aún no conocía.

Y fíjate en el principio de la primera gráfica. Durante los primeros 150 intentos, la curiosa **no va por delante**. La curiosidad también hay que aprender a usarla.

### 4.3 · Un rival más duro

Aquí me puse pesado. ¿Es bueno el rival? La mano del azar cambia de rumbo en **cada** decisión. Un pasito para allá, otro para acá. Así no se llega a ningún sitio: tiembla.

Le busqué un rival con más carácter. Una mano que también elige al azar, pero que es **tozuda**: escoge un rumbo, y lo mantiene cinco decisiones seguidas. No aprende nada. No sabe ni que hay un cubo. Ocho manos de cada clase, con 640 intentos:

| | A mitad de la práctica | Al final |
|---|---|---|
| Al azar, temblando | 135 | 180 |
| Al azar, pero **tozuda** | **236** | 289 |
| Curiosa | 213 | **306** |

¡Vaya con la tozuda! Sin aprender nada, a mitad del camino va por delante. La curiosa acaba ganando, y la diferencia se sostiene (entre 3 y 32 cromos, con la cuenta de P5.8). Pero no es la paliza que parecía.

O sea, que buena parte de lo que gana la curiosa es, simplemente, **ir a alguna parte**. Lo demás, que es lo que llega al final, es saber adónde. Cuando alguien te enseñe a su campeón, pregunta siempre contra quién ha jugado.

---

## Parte 5 · Un premio que se gasta

Hay algo finísimo en este premio, y es que **se acaba**. En cuanto la que adivina aprende lo que pasa en un sitio, ese sitio deja de dar sorpresa. Y la mano se va a otro. Nadie le pone deberes nuevos. Se los busca.

![Tres mapas de la mesa con el cubo en el centro. Al principio solo hay color en el borde de atrás del cubo. Al final, el borde de atrás está pálido, y lo vivo está alrededor y al otro lado](imagenes/P5.9_la_sorpresa_se_gasta.png)

El cuadrado es el cubo. El color, cuánto se sorprendía cuando la yema estaba ahí. Al principio solo hay color **detrás**: es el único sitio que toca. Al final, detrás está pálido. Ya se lo sabe. Y lo vivo está a los lados, y **al otro lado** del cubo, adonde antes ni llegaba.

Y una cosa que no esperabas. La sorpresa media **sube**. De medio milímetro, a casi cuatro. ¿No se gastaba?

Se gasta en cada sitio. Pero cada vez pasa menos rato donde ya se la sabe, y más donde no. Es como un lector que se acaba los libros fáciles. Cada año entiende más. Y cada año lee cosas más difíciles. Si le preguntas, te dirá que cada año entiende menos.

> **La curiosidad es un premio que se gasta al cobrarlo. Por eso empuja siempre hacia lo que aún no se sabe.**

---

## Parte 6 · Un respiro

> **Buen sitio para parar.** Una red espera algo, y falla. La mano cobra por el fallo, y va adonde se falla más. En cuanto deja de fallar, se aburre y se va. Y sin que nadie le premie nada, ha descubierto la mesa entera.
>
> Es un plan estupendo. Tiene un agujero.

---

## Parte 7 · La lamparita

### 7.1 · Piénsalo antes

Ponemos en la mesa una **lamparita**. Está en la esquina de atrás, y parpadea cuando el dedo se acerca. Parpadea sin ton ni son: a cara o cruz. Y la que adivina tiene que adivinar también eso.

¿Qué hará la mano curiosa? Deja la carta un momento. Piénsalo.

…

Se queda **embobada**. Pasa 87 de cada 100 instantes en la esquina de la lamparita. Y el cubo, que era lo interesante, lo toca en 17 de cada 100 intentos.

No está rota. Hace **exactamente** lo que le premiamos: ir donde la que adivina falla. Y con una moneda al aire se falla siempre, por mucho que se estudie. Es una sorpresa que no se gasta nunca. Una hucha sin fondo.

¿Mala suerte? Lo repetí con seis manos distintas. En la esquina, 88, 87, 87, 90, 88 y 87 de cada 100 instantes. **Las seis.** Es la trampa más segura que he visto en todo el curso.

A los investigadores que lo descubrieron les pasó con una televisión sin señal, de las de puntitos. Y se quedó con ese nombre: **la tele con nieve**. Y si has visto alguna vez a un crío delante de una pantalla que no para de hacer cosas sin orden ninguno, ya sabes de lo que hablan.

### 7.2 · Preguntar a varios

¿Cómo se arregla? Hay que separar dos clases de «no lo sé»:

- «No lo sé **todavía**.» Si practico, lo sabré.
- «No se puede saber.» Nadie lo sabrá nunca.

Desde fuera parecen iguales. En las dos fallas. El truco es de lo más astuto: preguntar a **varias** adivinas, cada una con su propia cabeza.

Delante de algo poco practicado, cada una se inventa una cosa. Una dice «se irá a la derecha». Otra, «se quedará quieto». No se ponen de acuerdo.

Delante de la moneda, después de verla un rato, todas acaban diciendo lo mismo: «ni idea, la mitad».

**Fallan las cuatro. Pero están de acuerdo.**

Pues que cobre por eso: no por el fallo, sino por el **desacuerdo**. Si dos adivinas dicen 1 y 3, se desvían 1 de su media. Si dicen 2 y 2, cero.

*(El «Tu turno 4» es medir cuánto se desvían, con `.std(axis=0)`, y sumar los tres números de cada mano.)*

![Dos gráficas. Con el premio de la sorpresa, la mano acaba pegada a la lamparita y casi no toca el cubo. Con el del desacuerdo, se acerca un rato a mirarla, se le pasa, y acaba jugando con el cubo](imagenes/P5.9_la_lamparita.png)

Mira la verde. Al principio también se acerca a la lamparita. Claro: es nueva, y las cuatro dicen cosas distintas. Pero se le pasa. Y se va a jugar con el cubo. En mis otras cinco, lo mismo: un rato de lamparita al principio, y al final, ni la miran.

> **No todo lo que no sabes predecir se puede aprender. La curiosidad buena distingue «aún no lo sé» de «no hay nada que saber».**

---

## Parte 8 · ¿Y sirve para algo?

Muy bonito, dirás. Pero yo quiero que lleve el cubo a la meta.

Volvamos a las hermanas de P5.5, las que salían de lejos y se rendían. ¿Y si a esas mismas les damos el premio de siempre, **más un poco de curiosidad**? Un poco. Y solo al principio. Que empiece con ganas de sorpresas, y se le vayan pasando. A mitad de la práctica ya no le quedan, y solo cuenta la meta.

El cuaderno lo hizo con ocho semillas. Aciertos de 200:

| Premio | Ocho semillas | Media |
|---|---|---|
| Solo la meta | 120 · **13** · 183 · 104 · 178 · 104 · 171 · 141 | 127 |
| La meta, y curiosidad fija | 134 · 98 · 154 · 137 · 158 · **77** · 181 · 161 | 137 |
| La meta, y curiosidad que se apaga | 179 · 177 · 185 · **151** · 176 · 172 · 153 · 169 | **170** |

No mires la media. Mira la **peor** de cada fila. 13, 77 y 151. A las buenas, la curiosidad no las hace mejores. **Salva a las que se habrían rendido.** Las lleva hasta el cubo, y una vez allí, el premio de siempre hace el resto.

¿Y por qué la fija no? Porque estorba. Con la mano ya entrenada, sigue cobrando por hacer cosas raras con el cubo. Sabe llevarlo a la meta, y prefiere darle vueltas.

¿Y cuánto es «un poco»? El cuaderno pone 0,05. Yo probé otras dosis, con ocho semillas cada una, siempre apagándose:

| Curiosidad | Aciertos de 200 | La peor | Media |
|---|---|---|---|
| 0 | 151 · 1 · 102 · 100 · 176 · 1 · 185 · 176 | 1 | 112 |
| 0,01 | 139 · 190 · 99 · 138 · 140 · 154 · 169 · 175 | 99 | 150 |
| **0,05** | 186 · 183 · 183 · 161 · 165 · 132 · 142 · 194 | **132** | **168** |
| 0,2 | 141 · 12 · 182 · 132 · 34 · 22 · 174 · 154 | 12 | 106 |

Una pizca ya salva a las que se rendían. Y con cuatro veces más de lo justo, vuelta a empezar: a tres de las ocho se les va la cabeza jugando, y cuando se acaba el recreo no les queda tiempo de aprender. Es como la sal.

---

## Parte 9 · Lo que ve la mano

Hasta aquí, el simulador nos decía cuánto se había movido el cubo. ¿Podría la mano llevar su propio álbum **mirando**? La curiosidad de un bebé entra por los ojos.

En 40 intentos, el simulador cuenta 27 cromos. El ojo, 28. Estupendo, ¿no?

Pues no. ¿Cuántos están en los **dos** álbumes? **Once.**

El ojo se equivoca en unos 3 milímetros, y las casillas miden 6. Así que muchas veces pega el cromo en la casilla de al lado. Para saber **cuánto** descubre, el ojo basta. Para saber **qué** ha descubierto, no. Dos números casi iguales, y dos álbumes distintos. Acuérdate la próxima vez que alguien te enseñe solo los totales.

Y otra cosa. El fallo del ojo es, para la que adivina, una pequeña tele con nieve. Un ojo que tiembla da sorpresas que no se gastan nunca.

---

## Parte 10 · La mente del robot

**Lo que sabe la que adivina.** Le ponemos la yema 15 milímetros por detrás del cubo, y le preguntamos cuánto se moverá:

| Si el dedo va… | Cree que el cubo se irá | De verdad |
|---|---|---|
| hacia delante | 7,7 adelante | 4,9 adelante |
| hacia **atrás** | **5,1 hacia atrás** | nada |
| hacia el meñique | 10,7 de lado | casi nada |
| hacia el pulgar | 10,3 de lado, al otro | casi nada |

Hacia delante, acierta en lo principal. Pero lee la segunda fila. Cree que si el dedo se **retira**, el cubo se va detrás. Como un perrito.

¿De dónde saca esa tontería? De ninguna parte. Casi nunca lo ha probado. La mano curiosa va siempre **hacia** el cubo, y de retirarse no tiene ejemplos. Y una red, ya lo sabes, no se calla cuando no sabe. Contesta igual, y con la misma cara. En 5.11 esto será un problema serio.

**Lo que hace la mano.** Le ponemos la meta en tres sitios distintos. Y hace **lo mismo** en los tres. Todas las flechas, al cubo. La meta le da igual, y es lógico: nunca ha cobrado por ella. Acierta 0 de 200.

Sabe **jugar** con el cubo. No sabe **para qué**.

Y no creas que es poco. Es exactamente lo que sabías tú de la caja del tren.

---

## Parte 11 · Dónde está hoy el aprendizaje

En la que hace hay costumbres, y hoy valen poco. Solo sabe ir a donde se sorprendía ayer.

Lo bueno está en **la que adivina**. Ha visto 16.000 movimientos, y sabe qué le pasa al cubo cuando lo tocas. Eso no depende de ninguna meta. Así que servirá para **todas**. En 5.11 le sacaremos partido.

**¿Y un bebé?** Hay un experimento precioso, de Aimee Stahl y Lisa Feigenson. A bebés de once meses les enseñaban un coche de juguete que parecía **atravesar una pared**. Luego les dejaban elegir con qué jugar. Preferían ese coche. ¿Y sabes qué hacían con él? Lo golpeaban contra la mesa. Como para comprobar si era sólido. A otros bebés les enseñaban un coche que parecía **flotar** en el aire. Esos lo dejaban caer.

No jugaban más, sin más. Probaban **justo lo que no les cuadraba**.

**Dónde falla la comparación.** Nuestra mano no se pregunta por qué. Vuelve donde falló, y ya está. El bebé hace una prueba distinta según cuál haya sido la sorpresa. Golpea lo que atraviesa. Suelta lo que flota. Once meses tiene.

---

## Parte 12 · El hito

**Descubrir más efectos distintos que el azar, con los mismos intentos.** Tres curiosas y tres al azar, todas nuevas, con 640 intentos cada una. Y para que no sea suerte, la curiosa que **menos** descubra tiene que superar a la del azar que **más**:

```text
curiosas     293   289   322
al azar      188   197   177
```

La peor, 289. El mejor, 197.

| Línea | Cómo leerla |
|---|---|
| `album = set()` y `album.add(cosa)` | Un conjunto: como una lista, pero sin repetidos ni orden |
| `de_verdad & vistos` | Lo que está en los dos conjuntos |
| `for lista, cosa in zip([...], [...])` | Añade cada cosa a su lista, por orden |
| `np.histogram2d(x, y, bins=...)` | Cuenta cuántos puntos caen en cada cuadrado de una cuadrícula |
| `esperan.std(axis=0)` | Cuánto se desvían entre sí las adivinas, para cada mano y cada número |

---

## Parte 13 · Por dentro: lo nuevo del taller

De consulta. Lo nuevo son los dos últimos bloques.

| Orden | Qué hace |
|---|---|
| `Aprendiz(semilla)` | El PPO de P5.6, con el tope a 0,3 que probaste en P5.8 |
| `aprendiz.atreverse(estados, azar)` | Decide, y le suma el azar para probar cosas |
| `aprendiz.mejorar(estados, acciones, premios)` | Una tanda de PPO, con **los premios que tú le des** |
| `Adivina(entran, salen)` | Una red pequeña que predice, con su memoria |
| `adivina.espera(...)` y `adivina.estudiar(...)` | Lo que cree que va a pasar, y aprender de lo que pasó |

---

## Parte 14 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La curiosa descubre muy poco | Le estás premiando otra cosa. El premio es la sorpresa, no el acierto |
| La sorpresa no baja nunca | O la que adivina no estudia, o hay algo que no se puede predecir |
| La curiosa no acierta con la meta | Es lo normal. Nadie le ha dicho que haya una meta |

---

## Parte 15 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Recompensa interna | Un premio que se da la mano a sí misma. En los libros, *motivación intrínseca* |
| Sorpresa | La distancia entre lo que esperaba y lo que ha pasado |
| La tele con nieve | *Noisy TV*: algo imposible de predecir, que atrapa a una curiosidad ingenua |
| Desacuerdo | Lo que se desvían entre sí varias redes que adivinan lo mismo |

La red que adivina vuelve en el 5.11, para imaginar antes de actuar. El desacuerdo, allí mismo, para saber cuándo no fiarse. Explorar sin premio, en el 7.8, palpando objetos. Y contar lo que hace la mano, y no solo su nota, en la próxima, en el 5.10.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro y Parte 1 |
| 2. La sorpresa | Parte 2 |
| 3. Contar lo que descubre | Parte 3 |
| 4. La mano curiosa | Parte 4 |
| 5. La sorpresa se gasta | Partes 5 y 6 |
| 6. La tele con nieve | Parte 7 |
| 7. ¿Y sirve para algo? | Parte 8 |
| 8. Lo que ve la mano | Parte 9 |
| 9. La mente del robot | Parte 10 |
| 10. Dónde está el aprendizaje | Parte 11 |
| 11. Hito 5.9 | Parte 12 |
| 12 a 14. Por dentro, problemas y palabras | Partes 13, 14 y 15 |

Dos horas, y cuatro «Tu turno». El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: un tren carísimo en el suelo, sin estrenar. Y una caja de cartón que se mueve sola por el pasillo.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** ¿Se puede **medir** una sorpresa? Sí. Tiene hasta unidad. En la carta de C5.9 te cuento lo que pagaba mi abuela por un telegrama, y por qué aburrirse es de listos. Si hoy algo se te resiste, será cómo distinguir las dos clases de «no lo sé». Pregunta en la mesa, a la hora de comer: «¿Cuántos habitantes tiene Lugo?». Y luego: «¿Saldrá cara, o cruz?». Fíjate en quién discute, y en cuál.
