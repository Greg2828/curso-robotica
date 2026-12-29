# Carta del cuaderno P5.6

## El señor Julián, en su banco

*Para leer antes de abrir `P5.6_la_que_hace_y_la_que_opina.ipynb`. Va después de la carta de C5.5.*

---

Querido nieto:

En la plaza, detrás de la iglesia, se juega a la petanca. Y junto a la pista hay un banco, y en el banco se sienta el señor Julián.

Julián ya no juega. Tiene las rodillas para pocas bromas. Pero lleva cincuenta años mirando bolas, y cuando tú tiras, él abre la boca. Y no dice «bien» o «mal». Dice cosas como estas:

Dejas la bola a un palmo del boliche. «Bah. Desde ahí la dejaba yo con los ojos cerrados.»

Dejas la bola a medio metro, con dos bolas por medio y cuesta abajo. «Vaya, chaval. **Para como estaba eso**, qué tiro.»

Un palmo, y te riñe. Medio metro, y te aplaude. ¿Está chocho? Al revés. No mira dónde ha quedado la bola. Mira dónde ha quedado **comparado con lo que se podía esperar**. Y eso, que parece un detalle, es lo que hace que con Julián en el banco aprendas el doble de rápido.

Hoy le ponemos un Julián a la mano. Y otra cosa más, que también me la enseñó él: que **no hay que cambiarlo todo de golpe**. Con las dos piezas juntas tendrás **PPO**, el algoritmo con el que han aprendido a andar casi todos los robots que has visto en los vídeos. El nombre asusta. Son un viejo en un banco y un consejo.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P5.4:** el valor de una situación es lo bien que se puede acabar desde ella.
>
> **De P5.5:** la red propone, y la mano prueba algo parecido. A cada decisión se le apunta lo que vino después, derretido.
>
> **De C5.5:** una nota no dice nada sola. Hay que compararla con lo normal. Y la fórmula general: nota por menos el logaritmo de la probabilidad de lo que hizo.

---

## Parte 1 · El muro

La red de P5.5 aprendió a empujar mirando. Pero se quedó con dos defectos.

**Uno.** De lado se quedaba corta. Había que llevar el cubo 10 milímetros más a la izquierda, y lo llevaba 4.

**Dos.** Era una manirrota. 32 intentos, cuatro pasos de corrección, y a la basura. Y otros 32.

¿Y por qué no dar **cuarenta** pasos con cada tanda? Prueba, y verás. Se estropea. Esas pruebas hablan de lo que la red pensaba cuando las hizo. A los pocos pasos la red ya es otra, y seguir empujando con noticias viejas es conducir mirando el retrovisor.

> **¿Cómo se le saca más jugo a cada intento, sin estropearse por el camino?**

---

## Parte 2 · Primera pieza: la que opina

### 2.1 · Un 1 que es bueno, y un 1 que es malo

Dos intentos. En uno, el cubo sale a 1 centímetro de la meta. En el otro, a 3. Y en los dos la mano lo acerca 1 centímetro.

¿Lo han hecho igual de bien? No. En el primero no se podía hacer más. En el segundo se ha quedado a un tercio del camino. La misma nota, y no es lo mismo.

En C5.5 restábamos la media de todas. Y ya vimos que eso puede ser muy injusto. Lo suyo es comparar con lo normal **en esa situación**. Pero… ¿«lo bien que se puede acabar desde aquí» no tenía ya un nombre?

El **valor**. De P5.4.

Allí era una lista de 240 números. Aquí no hay casillas, así que lo dirá otra red. Entran los mismos seis números del estado, y sale **uno**: «desde aquí, lo normal es sacar tanto». Al que decide lo llamaremos *la que hace*. A esta, *la que opina*. En los libros son el **actor** y el **crítico**.

### 2.2 · La ventaja

Y lo que dice Julián es una resta. Lo que ha salido, menos lo que se esperaba:

```text
primer intento     ha salido 1     se esperaba 1     ventaja  0
segundo intento    ha salido 1     se esperaba 3     ventaja −2
```

A eso se lo llama **ventaja**.

*(El «Tu turno 1» es esa resta. En ese orden: si la das la vuelta, aplaudes los desastres.)*

### 2.3 · ¿Y quién le enseña a Julián?

Buena pregunta. Un Julián recién nacido no ha visto una bola en su vida.

Pues mirando. Y aquí hay una buena noticia: esto **sí** es aprender con respuestas, como en P3.5. Ve una situación, y dice «yo creo que un 2». El intento acaba, y salió un 1,4. Esa es la respuesta correcta. Se corrige un poco. Y a por la siguiente.

Al cabo de miles, acierta la **media** de lo que suele pasar en sitios parecidos. Medí cuánto acierta, de 0 a 1. En la primera tanda, 0: opina al tuntún. En la tanda 50, casi la mitad. En la 150, **tres cuartos**. Cincuenta años de banco, en veinte segundos.

---

## Parte 3 · Segunda pieza: exprimir, pero con tope

### 3.1 · El consejo de Julián

Una tarde me dio por cambiar. Había metido tres tiros seguidos agarrando la bola más atrás. Pues al siguiente la agarré atrás del todo, doblé las rodillas y tiré por alto. La bola cayó en la fuente.

«**Un poquito**», dijo Julián. «Si te ha ido bien, un poquito más de eso. Y vuelves a tirar, y miramos.»

Tenía razón, y ahora sé decir por qué. Aquellos tres tiros me habían enseñado algo de cómo iban las cosas **cerca** de como yo tiraba. De cómo iban con las rodillas dobladas y por alto no me habían enseñado nada.

### 3.2 · ¿Cuánto he cambiado?

Lo primero es medirlo. Para cada decisión guardada, una pregunta: **¿cuántas veces más probable es ahora que cuando la hice?**

| Entonces | Ahora | Cociente | Se lee |
|---|---|---|---|
| 0,2 | 0,2 | **1** | Piensa lo mismo que entonces |
| 0,2 | 0,3 | **1,5** | La haría un 50 % más a menudo |
| 0,2 | 0,1 | **0,5** | La mitad |

Es una división. Pero lo que tenemos guardado no son las probabilidades, sino sus logaritmos. Y con logaritmos, **dividir se vuelve restar**. (Lo viste en C4.6. Es como pasar de «cuántas veces más grande» a «cuántos pasos más allá».) Así que se restan, y se deshace el logaritmo con `torch.exp`.

*(El «Tu turno 2» es eso. `ahora - entonces`, y `torch.exp` por fuera.)*

### 3.3 · La raya que se queda llana

Ahora, el consejo. Lo que se gana con cada decisión es *cociente por ventaja*. Si la ventaja es buena, conviene subir el cociente. Pero **solo hasta 1,2**. A partir de ahí, ni un premio más. Si es mala, conviene bajarlo. Pero solo hasta 0,8.

Se hacen dos cuentas, la normal y la recortada, y te quedas con **la peor**:

| Cociente | Ventaja | La normal | La recortada | Te quedas con |
|---|---|---|---|---|
| 1,1 | +1 | 1,1 | 1,1 | **1,1** |
| 2 | +1 | 2 | 1,2 | **1,2** |
| 0,3 | −1 | −0,3 | −0,8 | **−0,8** |
| 2 | −1 | −2 | −1,2 | **−2** |

*(El «Tu turno 3» es la última columna. `clamp` recorta, y `torch.min` elige la peor, decisión a decisión.)*

![Dos rayas. La verde, salió mejor de lo esperado, sube hasta el cociente 1,2 y ahí se queda llana. La roja, salió peor, es llana hasta 0,8 y a partir de ahí baja sin parar](imagenes/P5.6_el_tope.png)

La red siempre intenta **subir** por estas rayas. Mira la verde. Sube, sube, y en 1,2 se acaba la cuesta. Ya no hay premio por seguir cambiando. Así que deja de empujar, ella sola. Nadie la ha frenado. Es que ya no gana nada.

La roja, igual por el otro lado: en 0,8 se acaba el premio por huir. ¿Te acuerdas de C5.5, lo de que huir no tiene meta, y una red con suspensos acaba dando manotazos? Pues aquí tienes el freno.

Y ahora mira la roja **a la derecha**. Ahí no hay llano. Sigue bajando, sin fondo. Es la cuarta fila de la tabla. Algo salió mal, y por lo que sea ahora lo haces el doble. Con eso no hay tope que valga. El castigo va entero, hasta que vuelvas.

Por eso se coge la peor de las dos. El tope te quita premio, nunca te quita castigo.

> **PPO no busca el cambio más grande. Busca el más grande del que se puede fiar.**

---

## Parte 4 · Montarlo

Una tanda de PPO son cinco cosas, en orden:

1. Las 32 manos hacen un intento.
2. Se ponen las notas. La que opina dice lo que esperaba. De ahí salen las **ventajas**.
3. Se apunta lo probable que era cada decisión. Ese es el «entonces».
4. **Diez vueltas** a los mismos datos, con el tope puesto.
5. La que opina aprende de las notas nuevas.

*(En el «Tu turno 4» falta el paso 2, que es llamar a tu función. Lo demás está escrito. Léelo despacio, con esta lista al lado: es el algoritmo entero, y te cabe en una pantalla.)*

Cuatro pasos por vuelta y diez vueltas, **cuarenta** correcciones con cada tanda. En P5.5 eran cuatro.

![Dos entrenamientos. El verde, PPO entero, sube hasta casi 1,4 centímetros y se queda ahí. El rojo, sin tope, empieza más deprisa, se hunde hacia la tanda 25, y ya no pasa de 0,75](imagenes/P5.6_con_tope_y_sin_tope.png)

Esa es la mía. La verde. A ti el cuaderno te dirá que, de una red que no sabía nada, ha salido una que acierta **más de nueve de cada diez**. La mejor regla que escribimos a mano en P5.3 se quedaba en siete.

Y mira cómo empuja:

![Ocho fotos. El cubo está a la izquierda y la meta a la derecha. El dedo se corre primero hacia la izquierda, se mete por la esquina del cubo, y desde ahí lo empuja en diagonal hasta la meta. Después se aparta](imagenes/P5.6_empujar_de_lado.png)

El cubo está a la izquierda, y la meta, a la derecha. ¿Hacia dónde va el dedo? **Hacia la izquierda.** Al lado contrario. Se mete por la esquina, y desde ahí empuja en diagonal. En la segunda foto no ha ganado nada. Está dando el pase.

Eso no se lo ha explicado nadie.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Una red hace, y otra opina. La que opina dice si ha salido mejor de lo que se esperaba **desde ahí**. Con eso se exprime cada tanda diez veces, y un tope avisa de cuándo se ha acabado el jugo.
>
> Funciona. Pero ¿funciona **por** esas dos piezas?

---

## Parte 6 · Quitar piezas

### 6.1 · Lo que hacen los honrados

Cuando algo funciona, lo fácil es creer que funciona por lo último que le has puesto. Le echas al coche un aditivo carísimo, y ese día arranca. ¿Fue el aditivo? ¿O es que hacía sol?

Solo hay una manera de saberlo. **Quitas una pieza, dejas lo demás igual, y miras.**

| | Se queda a | A menos de 1 cm | De cada 10 mm de lado, corrige |
|---|---|---|---|
| PPO entero | 4,4 mm | 186 de 200 | 7,8 |
| Sin la que opina | 6,1 | 176 | 6,8 |
| Sin tope | 10,1 | **99** | 4,5 |

Y para que no fuera casualidad, el cuaderno lo repitió con otras cuatro semillas. Aciertos de cada 200:

| Semilla | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| PPO entero | 196 | 184 | 190 | 184 |
| Sin la que opina | 166 | 191 | 185 | 175 |
| Sin tope | 31 | 73 | 23 | **1** |

### 6.2 · El tope es el que manda

Sin tope, un desastre. Me metí a mirar por qué. En cada tanda busqué la decisión que más había cambiado. ¿Cuántas veces más probable se había vuelto? Unas sesenta. En una tanda, **doscientas**. Doscientas veces más, por algo que salió bien **una** vez. Es mi bola en la fuente.

¿Y tiene que ser 0,2? Probé con 0,05 y con 0,5. Salieron 178 y 189. Igual de bien. No es un número mágico. Lo que importa es que **haya** uno.

### 6.3 · Y Julián… ¿para qué?

La que opina ayuda, pero menos de lo que esperabas. Mira la semilla 2: sin ella fue **mejor**. Gana en tres de cuatro, y con eso no se puede jurar nada.

¿Ha sido inútil Julián? Aquí, casi. Y tiene explicación. En esta mesa el intento es corto, y el premio llega enseguida. En cuatro decisiones está todo dicho. Si la bola cae delante de tus narices, no necesitas a nadie que te diga cómo va. Cuando el premio **tarde**, y tardará, será al revés.

Me gusta que el cuaderno lo cuente así. Lo fácil era enseñarte solo la fila de arriba.

### 6.4 · ¿Y no será solo que ha practicado más?

Fue lo que pensé yo. En P5.5 hizo 3.200 intentos, y aquí 4.800. A lo mejor no son las piezas. Pues le di los mismos 3.200:

| Con 3.200 intentos | A menos de 1 cm | De cada 10 mm de lado, corrige |
|---|---|---|
| La red de P5.5 | 158 y 137 de 200 | 4,4 y 2,9 |
| PPO | **175 y 185** | **7,0 y 6,8** |

Las mismas dos semillas, los mismos cubos y los mismos mandos. No es que practique más. Es que **aprovecha**.

---

## Parte 7 · Preguntarle a la que opina

La segunda red no mueve un dedo. Pero sabe una cosa que en P5.3 echábamos muchísimo de menos: qué situaciones son buenas y cuáles malas, **aunque el premio aún no se note**. Así que vamos a preguntarle.

Cinco situaciones, y lo que contesta en el cuaderno. Al lado te pongo lo que contestaron las mías, que crié seis:

| Situación | En el cuaderno | Mis seis |
|---|---|---|
| Detrás del cubo, meta a 2 cm | 1,30 cm | entre 1,2 y 1,5 |
| Detrás del cubo, meta a 1 cm | 0,41 | entre 0,3 y 0,6 |
| El cubo ya está en la meta | −0,02 | entre −0,1 y 0,2 |
| El cubo se ha **pasado** 1 cm | −0,22 | entre −0,1 y 0,1 |
| El dedo se ha quedado **a un lado** | 0,34 | entre 0,2 y 0,95 |

Léelas despacio.

Cuanto más lejos está la meta, más espera ganar. Pero no espera los 2 centímetros enteros. Sabe que se suele quedar corta, y que lo que tarda se derrite.

Con el cubo en la meta, no espera nada. Ya está. Es Julián, que se levanta y se va.

Con el cubo pasado, tampoco espera nada. Desde atrás no puede traerlo de vuelta. Aquel callejón sin salida de P5.3, el que tu regla escrita a mano no veía, esta lo **ve**. (La del cuaderno espera incluso perder. En las mías, unas un poquito por encima de cero y otras un poquito por debajo. Yo no leería más que eso: «de aquí no saco nada».)

Y con el dedo a un lado, espera menos que con el dedo detrás. Fíjate: el **premio** de ese momento es el mismo en los dos casos. Cero. La opinión, no.

![Un mapa visto desde arriba, con el cubo azul en el centro y la meta naranja delante. El color dice lo que espera ganar según dónde esté la yema: muy claro justo detrás del cubo, y oscuro en los lados y en las esquinas](imagenes/P5.6_lo_que_opina.png)

Este es el mapa entero. El cubo, en el centro. La meta, delante. En cada punto, lo que espera ganar si el dedo estuviera ahí. Lo más claro, justo **detrás**. A los lados, menos. Nadie le ha dicho que se empuja desde atrás. Lo ha visto pasar.

Y fíjate también en la zona de arriba, entre el cubo y la meta. Es un sitio malísimo para el dedo, y sale medio clarito. ¿Por qué? Por lo de siempre: nunca ha visto un dedo ahí. Julián opina también de deportes que no ha visto jugar.

---

## Parte 8 · Lo que ve la mano

Otra vez sin los números del simulador. Una foto antes de cada decisión. Se queda a 5,5 milímetros, y acierta **38 de 40**. Lo mismo.

Y otra cosa, que en una fábrica es lo primero que te preguntan: ¿le da **tiempo**? Mirar y decidir le cuesta 9 milésimas de segundo. Entre decisión y decisión hay 40. Le sobran tres cuartas partes. Y casi todo se va en la foto. La red, que son unas multiplicaciones, ni se nota.

---

## Parte 9 · La mente del robot

| | Se queda a | A menos de 1 cm |
|---|---|---|
| Tal cual | 4,4 mm | 186 de 200 |
| Con el ojo desviado 5 mm | 5,4 | 172 |
| Temblando cuatro veces más | 6,4 | 144 |
| Saliendo 9 mm más lejos, donde nunca ha practicado | 5,1 | 182 |
| Saliendo 1 cm **a un lado** | 11,2 | **92** |

**1. ¿Qué percibe, y qué se le escapa?**

Los seis números. Un ojo que miente medio centímetro le quita algún acierto, pero no la hunde. Corrige sobre la marcha con lo que cree ver, y acaba medio centímetro mal.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Aquí hay **dos** creencias, y viven en redes distintas. Qué conviene hacer. Y qué cabe esperar.

**3. ¿Cómo decide?**

Con una pasada por la red, y ya. No imagina, ni compara. La que opina **no participa**. Solo estaba para enseñar.

**4. ¿Qué ha cambiado dentro al aprender?**

Corrige de lado casi todo lo que hace falta. En P5.5 se quedaba en menos de la mitad. Los mismos mandos y la misma mesa.

**5. ¿Qué ayuda necesita ahora?**

Mira las dos últimas filas. Saliendo de más lejos se apaña, aunque nunca lo había hecho. Saliendo un centímetro **a un lado**, baja a la mitad. ¿Por qué lo uno sí y lo otro no? Porque de lejos, en cuanto avanza un poco, ya pasa por el sitio de siempre. De lado, no. (La puse yo a salir desde más sitios. Desde el costado del cubo, 17 de 200. Desde delante, **una**.)

Y no avisa. No sabe decir «esto no lo he visto nunca». Eso es de 5.11.

### Las que se quedaban mirando

En P5.5 te hablé de unas hermanas que salían nueve milímetros más lejos, y aprendían a **no tocar el cubo jamás**. Cuatro de nueve. Me dieron pena, así que volví a criar a las nueve, saliendo del mismo sitio. Pero con PPO.

No se quedó **ninguna**. Las cuatro que con el método de antes acertaban 1 de 200 acertaron ahora 184, 183, 192 y 182.

¿Y cuál de las piezas las ha salvado? Pues ya sabes cómo se averigua. Se quitan, de una en una:

| Las cuatro que se quedaban mirando | Aciertos de 200 |
|---|---|
| Con PPO entero | 184 · 183 · 192 · 182 |
| Sin la que opina | 136 · 152 · 179 · 164 |
| Con una sola vuelta por tanda, en vez de diez, y cien tandas | 107 · 147 · 161 · 170 |
| **Sin tope** | 15 · 14 · 39 · 20 |

El tope. Otra vez el tope. Y ahora se entiende muy bien. A aquellas pobres los primeros roces les salieron mal, y **huyeron**. Con todas sus fuerzas, y sin freno. Con el tope puesto, huyen también, pero un poquito. Y al día siguiente todavía están lo bastante cerca del cubo como para rozarlo otra vez.

A lo mejor es el mejor consejo que te puedo dar yo, y no va de robots. El primer día que algo te sale mal, no cambies **tanto** que no vuelvas a encontrártelo.

---

## Parte 10 · Dónde está hoy el aprendizaje

En dos redes que se ayudan. La que opina no sabría nada si la otra no se moviera. Y la que hace aprende más fino con alguien en el banco.

Y ahora, lo que más me llamó la atención de todo el cuaderno. Cuando la mano está entrenada, **la que opina se tira**. Solo sirve para aprender. Al robot de verdad va una red de 1.346 mandos. Cabe de sobra en una Raspberry.

El día de la final, Julián no está en la pista. No hace falta. Lo que sabía Julián ya está en tu brazo.

**¿Y un cerebro?** Hay quien ve ahí el reparto de los ganglios basales, una zona honda del cerebro. Una parte elige qué hacer, y otra calcula qué cabe esperar. La señal que las une sería la dopamina, aquella campanilla de C5.4, que mide lo mismo que nuestra ventaja: si ha salido mejor o peor de lo previsto. Es una hipótesis con bastante apoyo. No es algo cerrado.

**Dónde falla la comparación.** Nuestra mano ha hecho 4.800 intentos para aprender **una** cosa. Cámbiale el cubo por una taza, y no sabe nada. Un crío de un año aprende a empujar **cosas**.

---

## Parte 11 · El hito

**El cubo a menos de 1 centímetro, 8 de cada 10 veces.** Doscientos intentos, con cubos y metas que no ha visto nadie. Y para que no sea suerte, dos manos: la tuya, y otra que nace ahí mismo, con otra semilla. Hacen falta 160. Al cuaderno le salieron 185 y 185.

| Línea | Cómo leerla |
|---|---|
| `opina(estados)[:, 0]` | La red devuelve una tabla de una sola columna. Esto la convierte en lista |
| `with torch.no_grad():` | Lo que se calcula dentro es un dato fijo. No se corrige a través de ello |
| `torch.tensor(cosa).flatten(0, 1)` | De 25 pasos × 32 manos, a 800 decisiones seguidas |
| `(-ganancia(...).mean()).backward()` | Los optimizadores bajan. Bajar «menos ganancia» es subir la ganancia |

---

## Parte 12 · Por dentro: lo nuevo del taller

De consulta. Lo nuevo es el bloque de P5.5, con tus cuatro funciones ya escritas.

| Orden | Qué hace |
|---|---|
| `red_nueva(semilla)` | Una política recién nacida |
| `capas(6, 1)` | La misma red por dentro, con una sola salida: la que opina |
| `una_tanda(red, manos)` | 32 intentos a la vez. Devuelve lo que vieron, lo que hicieron y los premios |
| `lo_que_vino_despues(premios)` | Las notas de cada decisión |

---

## Parte 13 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El premio baja en vez de subir | Falta el signo menos, o la ventaja está al revés |
| Sube bien, y de golpe se hunde | El tope no actúa. Mira si `ganancia` usa `min`, y no `max` |
| Una semilla se queda en 7 de cada 10 | Pasa. Entrénala con más tandas: `ppo(56, 250)` |

---

## Parte 14 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Ventaja | Lo que ha salido, menos lo que se esperaba desde ahí |
| Actor y crítico | La red que decide, y la que opina |
| Cociente | Cuántas veces más probable es ahora una decisión que cuando se tomó |
| PPO | *Proximal policy optimization*. Mejorar la manera de decidir, sin alejarse mucho de la de antes |

PPO vuelve en el 6.5, con la mano entera. Quitar piezas para saber cuál importa, en el 5.8, hecho con rigor. Y la que opina, en el 5.7, donde deja el banco y se convierte en la protagonista.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro y Parte 1 |
| 2. Primera pieza: la que opina | Parte 2 |
| 3. Segunda pieza: exprimir, pero con tope | Parte 3 |
| 4. Montarlo | Partes 4 y 5 |
| 5. ¿De verdad hacían falta las piezas? | Parte 6 |
| 6. Preguntarle a la que opina | Parte 7 |
| 7. Lo que ve la mano | Parte 8 |
| 8. La mente del robot | Parte 9 |
| 9. Dónde está el aprendizaje | Parte 10 |
| 10. Hito 5.6 | Parte 11 |
| 11 a 13. Por dentro, problemas y palabras | Partes 12, 13 y 14 |

Dos horas, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un viejo en un banco, con las dos manos en el bastón, que mira tu bola y dice: «Para como estaba eso…».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** ¿Cuánto hay que fiarse de Julián? ¿Y si es un exagerado? ¿Y si acaba de llegar al pueblo, y no ha visto una bola? En la carta de C5.6 te hablo de mi padre, de una siembra, y de nueve meses de espera. Si hoy algo se te resiste, será por qué se coge la **peor** de las dos cuentas. Repasa la tabla de 3.3 con un dedo en la última fila. Es la única en la que el tope habría sido una excusa.
