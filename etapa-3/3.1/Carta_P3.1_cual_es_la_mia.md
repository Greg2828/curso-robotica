# Carta del cuaderno P3.1

## El brazo dormido

*Para leer antes de abrir `P3.1_cual_es_la_mia.ipynb`. Va después de la carta de C2.5, y abre la etapa 3.*

---

Querido nieto:

Una noche me desperté con **el brazo de otro** en la cama.

Estaba ahí, a oscuras, frío y pesado, encima de mi pecho. Lo agarré con la mano izquierda para apartarlo. Pesaba como un jamón. Y tardé un segundo larguísimo, de los que no se olvidan, en comprender que era el mío. Había dormido encima y se me había quedado muerto.

Piensa qué cosa más rara. Era mi brazo de siempre. Con mis pelos y mi cicatriz. ¿Por qué no lo reconocí? Porque le dije «muévete», y no se movió. En cuanto me volvió el hormigueo y los dedos hicieron caso, volvió a ser yo.

Nunca te lo han contado así, pero tú sabes que tu mano es tuya porque **te obedece**. No lo lleva escrito.

Hoy la mano del curso tiene ese problema. En su foto hay **dos manos idénticas**. Solo una está conectada a sus órdenes, y nadie le dice cuál. Lo va a averiguar en menos de cuatro segundos. Y después va a pintar **su propia silueta**, sin que nadie le haya dicho qué es un dedo.

Una hora de lectura. La parada, al final de la Parte 6.

> **Lo que necesitas de antes**
>
> **De P2.5:** el balbuceo: moverse al azar para descubrir qué pasa.
>
> **De C2.5:** la parte de veces que algo ocurre es la media de una máscara. Y las probabilidades de cosas independientes se multiplican.
>
> **De P2.2:** la mano está quieta cuando de una foto a la siguiente no cambia casi ningún píxel.
>
> **De Py0.5a:** una foto es una tabla de filas, columnas y colores. Se recorta con rebanadas.

---

## Parte 1 · El muro

![Dos manos robóticas iguales, una al lado de otra, cada una con los dedos en una postura distinta](imagenes/P3.1_dos_manos.png)

En cada instante, tú decides una cosa: *me muevo* o *me quedo quieta*. La mano que está conectada a ti lo hace. La otra decide por su cuenta.

El cuaderno te enseña un vídeo de ocho instantes y te da el plan: se mueve, quieta, se mueve, se mueve, quieta, quieta, se mueve, quieta. Intenta adivinar cuál obedece. Verás que cuesta horrores. Hay que acordarse del plan y vigilar dos cosas a la vez.

> **Hay dos manos iguales. ¿Cuál es la mía?**

Fíjate en que mirarlas más despacio no ayuda. Ni con una cámara mejor. No hay ninguna diferencia que ver.

En el taller tienes dos órdenes nuevas. `empezar(semilla)` abre una prueba: el mundo sortea cuál de las dos está conectada, **y no te lo dice**. `un_instante(me_muevo)` deja pasar tres décimas de segundo y te devuelve la foto.

---

## Parte 2 · Un diario de coincidencias

### 2.1 · ¿Se ha movido?

Lo que no puede hacer nuestra cabeza lo hace un papel. Apuntemos.

Primero hay que saber si una mano se ha movido. Es el escondite inglés de P2.2: comparo dos fotos seguidas, y cuento los píxeles que han cambiado. Pero ahora hay dos manos, así que se cuentan **por mitades**. La foto tiene 480 columnas:

```text
   cambian[ : , :240 ]        todas las filas  ,  las columnas de la 0 a la 239
   cambian[ : , 240: ]        todas las filas  ,  las columnas de la 240 a la 479
```

Los dos puntos solos quieren decir «todas». Y el 240 no se repite ni se pierde: la primera rebanada se para justo antes, y la segunda empieza justo ahí.

*(El «Tu turno 1» cuenta los síes de cada mitad. `cambian` ya viene hecha: un sí por cada píxel que ha cambiado más de 20.)*

Con una mano que se mueve cambian miles de píxeles: 7 500, 12 000. Con una quieta, 15 o 25. Se pone el listón en mil, y no hay discusión posible.

### 2.2 · Tres filas

Ahora, un experimento de doce instantes. En cada uno se apuntan tres cosas: si **yo** me he movido, si se ha movido la de la **izquierda** y si se ha movido la de la **derecha**. Mira solo el primero de estos tres dibujos. Un cuadro lleno es que se movió. Uno vacío, que se quedó quieta.

![Tres experimentos de doce instantes. En el primero, la fila derecha es idéntica a la mía y la izquierda coincide la mitad de las veces. En el segundo, con música, las tres filas son iguales. En el tercero, con la misma música pero moviéndome a cara o cruz, solo la derecha es idéntica a la mía](imagenes/P3.1_yo_y_las_dos.png)

La fila de la derecha es **idéntica** a la mía. La de la izquierda, a veces coincide y a veces no. Lo que en el vídeo era imposible, en el papel se ve de un vistazo.

Falta ponerle número: en qué parte de los instantes hemos coincidido.

*(El «Tu turno 2»: comparas las dos filas con `==`, que da un sí donde son iguales, y haces la media. Es la frecuencia de C2.5.)*

La izquierda, un 50 %. La derecha, un **100**.

Y ojo con una cosa: quedarse quieta **también cuenta**. Que una mano no se mueva cuando tú no te mueves dice tanto como lo contrario. Mi brazo dormido suspendía por no moverse. Una mano que no para nunca suspende igual.

> **Mía es la que hace siempre lo que ordeno, y solo cuando lo ordeno.**

---

## Parte 3 · El baile

Suena música. Las dos manos llevan el compás: se mueven en el instante 1, en el 3, en el 5. Tú también bailas, claro.

Mira el segundo dibujo. Las tres filas, iguales. **Izquierda, 100 %. Derecha, 100 %.**

No es mala suerte. Podrías bailar un año entero, apuntar un millón de instantes, y seguirías exactamente igual. La otra mano no te obedece. Os movéis a la vez porque las dos seguís **la misma música**.

Es uno de los errores más antiguos y más caros que existen. Ver dos cosas que van juntas, y creer que una causa la otra. La carta siguiente va entera de eso.

¿Cómo se sale? Con más datos no, ya lo has visto. Se sale **dejando de bailar**. Haz algo que la música no pueda predecir. Tira una moneda antes de cada instante: cara, me muevo; cruz, me quedo.

Tercer dibujo. La misma música, las mismas manos. La izquierda sigue a lo suyo, un-dos, un-dos, y coincide un 42 %. La derecha **sigue a la moneda**. Y la moneda solo la conoces tú. La única manera de acertarla es estar conectada a ti.

*(El «Tu turno 3» fabrica ese plan. `azar.random(cuantos)` da números entre 0 y 1. ¿Cuáles son caras? Los menores que 0,5: la mitad.)*

¿Te acuerdas de lo tonto que parecía el balbuceo en P2.5? Moverse sin ton ni son. Pues míralo ahora. Es un experimento científico. El bebé que patalea sin compás está haciendo justo lo que hay que hacer. Si pataleara al ritmo de la nana, no se enteraría de nada.

> **Mirar dice qué cosas van juntas. Actuar por sorpresa dice cuál causa cuál.**

---

## Parte 4 · «Ninguna»

Falta un caso, y en un taller de verdad pasa a menudo: **un cable suelto**. Ninguna de las dos te obedece. El brazo dormido.

Una máquina que siempre conteste «la que más coincida» se adjudicaría una ajena con toda la cara. Tiene que poder decir **ninguna**. Y para eso hay que exigir un mínimo. ¿Cuánto?

Una mano que va a su aire coincide contigo la mitad de las veces. ¿Y doce veces seguidas, por casualidad? Se multiplica: ½ × ½ × ½… doce veces. Una entre **4096**. Así que con doce instantes se puede pedir un 100 %, sin miedo a que cuele una cualquiera.

*(El «Tu turno 4» es la decisión completa. Casi todo viene escrito: faltan las dos **condiciones**, que la coincidencia de cada mano sea total. Devuelve `0` si es la izquierda, `1` si es la derecha, y la palabra «ninguna» si no lo es ninguna. El 0 y el 1 son el número de columna de la tabla.)*

Después la celda te pone cuatro tramposas delante: una que va a su aire, una que **no para**, una que **te imita**, y el cable suelto.

La que te imita es la más lista. Hace lo mismo que tú, pero **un instante después**. Un espejo con retraso. ¿Cuela? No. Coincidir es coincidir *a la vez*, y corrida un paso, coincide la mitad de las veces, como cualquiera. En la carta de C3.1 la cazaremos con nombre y apellidos.

---

## Parte 5 · Su propia silueta

### 5.1 · Preguntarle a cada píxel

Hasta aquí hemos hecho un poco de trampa. Le hemos dicho nosotros que hay dos mitades, y que en cada una vive una mano. ¿Y si no le decimos **nada**?

Vamos a hacerle la pregunta a cada píxel, uno por uno, a los 172 800. *«Tú, el de la fila 142 y la columna 345. ¿Cambias cuando yo me muevo?»*

Pero hay que preguntarlo bien. Que un píxel cambie mucho no quiere decir que sea mío. Los de la otra mano cambian muchísimo. Lo que importa es la **diferencia**:

```text
   mando  =  cuánto cambia cuando ME MUEVO   −   cuánto cambia cuando ME QUEDO QUIETA
```

He ido a preguntárselo a tres píxeles de la prueba del cuaderno:

| El píxel | Cambia si me muevo | Cambia si no | Mando |
|---|---|---|---|
| Uno del suelo | 0 % | 0 % | **0** |
| Uno de la otra mano | 54 % | 44 % | **0,10** |
| Uno de mi índice | 97 % | 0 % | **0,97** |

El del suelo no cambia nunca: cero menos cero. El de la otra mano cambia mucho, pero **le da igual** lo que haga yo: se anula. El mío, casi uno. Es la resta la que separa.

En el código son dos medias: `cambios[yo]` son los instantes en que me moví, y `cambios[~yo]`, los demás. El rabito `~` le da la vuelta a los síes y los noes.

### 5.2 · Cuatro monedas

Y ya puestos, en vez de una moneda se tiran **cuatro**, una por dedo. En cada instante unos dedos se mueven y otros no, sin ningún orden. Ochenta instantes, menos de medio minuto de su vida. Y se le pregunta a cada píxel cuál de las cuatro monedas manda en él.

![A la izquierda, lo que ve el ojo: dos manos iguales. A la derecha, lo que sabe la mano: la de la izquierda está en gris, y en la de la derecha cada dedo tiene su color](imagenes/P3.1_mi_silueta.png)

**Párate un momento en esta imagen.**

La mano ha separado su cuerpo del resto del mundo. La otra es idéntica, está en la misma foto, y también se movía. Y la ha dejado en gris. Además sabe **qué dedo manda en cada píxel**. El índice en rojo, el corazón en verde, el anular en morado, el pulgar en amarillo.

No ha usado las pegatinas de colores. No sabe que existen los dedos. Ha tirado cuatro monedas ochenta veces.

¿Y si hubiera tirado una sola moneda para los cuatro dedos? El cuaderno te invita a probarlo. La silueta sale igual, pero de un solo color. Sabría **qué** es suyo, y no **de quién** es cada parte. Para distinguir dos cosas hay que haberlas movido por separado.

### 5.3 · La palma

Mira qué ha pasado con la palma. Está gris. Y es **suya**.

No lo sabe, porque no puede moverla: no tiene muñeca. Para ella, su palma es un trozo de suelo. Es mi brazo dormido, para siempre. *Lo que no obedece, no existe como propio.*

---

## Parte 6 · Un respiro

> **Buen sitio para parar.** El cuaderno te propone el descanso un poco antes, al terminar los ejercicios. Llévate el baile: con la música puesta, nadie sabe quién obedece a quién. Con una moneda, sí.

---

## Parte 7 · Dónde se rompe

### 7.1 · Con pocas monedas

¿Por qué ochenta instantes para la silueta, si para saber cuál es la suya bastaban doce? He pintado la misma silueta cortando antes:

![La silueta con 12, 20 y 80 instantes. Con 12 y con 20, la mano pinta como suyos trozos de la mano ajena. Con 80, ninguno](imagenes/P3.1_poco_a_poco.png)

| Instantes | Píxeles de la otra mano que cree suyos |
|---|---|
| 12 | 8 135 |
| 20 | 4 017 |
| 40 | 0 |
| 80 | 0 |

Con doce, se apropia de **media mano ajena**. Antes le hacíamos una pregunta. Ahora son 172 800 preguntas por cuatro dedos, y en tantas, alguna coincide por casualidad. Quien pregunta mucho tiene que exigir más.

### 7.2 · El espejo

Esta es la que me ha quitado el sueño. ¿Y si la otra mano imita **sin retraso**? Un espejo de verdad. O un cable en paralelo: las dos conectadas a la misma orden.

![Las dos manos pintadas de colores, cada dedo con el suyo. La mano cree que las dos son suyas](imagenes/P3.1_el_espejo.png)

Izquierda, 100 %. Derecha, 100 %. Y las dos siluetas pintadas, dedo por dedo. Aquí la moneda no sirve: las dos la conocen. Para esta mano, el reflejo del espejo **es** su cuerpo.

No te rías de ella. A ti te costó casi dos años. Un bebé de un año sonríe al niño del espejo y le ofrece un juguete. ¿Y cómo se sale? Con un sentido que el espejo no tenga. *Tócate la nariz delante de uno.* Tu nariz lo nota. La del espejo se deja tocar, y tú no sientes nada en ella. Hace falta tacto, y la mano no tiene. Lo estrenará en la etapa 4, y en el 4.3 volveremos a esta pregunta.

---

## Parte 8 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?** Percibe **cambios**: qué píxeles son distintos de los de antes. Se le escapa todo lo que está quieto, incluida su palma.

**2. ¿Qué cree sobre su cuerpo y su entorno?** Que es **lo que obedece**. En la *prueba 3* cree suyos 13 926 píxeles, y ni uno solo de la otra mano. Es una idea del cuerpo distinta de la nuestra. Si sujetara un lápiz, el lápiz se movería con ella, y lo pintaría como suyo. Y tampoco es ninguna tontería. Pregúntale a un carpintero dónde acaba su mano cuando clava.

**3. ¿Cómo decide?** Exige coincidencia total. En la *prueba 1* acierta 17 de 20 con dos instantes, 19 con cuatro y 20 con ocho. ¿Sabes que esos números se pueden adivinar? Con dos instantes, la otra coincide de casualidad una de cada cuatro veces. Y entonces la mano elige la izquierda, porque es la primera que mira, y falla la mitad. Uno de cada ocho: de 20, dos y medio. Diecisiete y medio aciertos. Salieron 17. Cuando las dos encajan, **no duda, y debería**.

**4. ¿Qué ha cambiado dentro al aprender?** Una tabla de síes y noes, y un mapa del tamaño de la foto. Sigue sin haber red. Pero hay algo nuevo. Por primera vez, el mapa separa **yo** de **lo demás**.

**5. ¿Qué ayuda necesita ahora?** Moverse. La *prueba 2* es la más seria: no se mueve nunca, y la otra tampoco. Las dos coinciden al 100 %. Contesta siempre «la izquierda» y acierta 5 de 20, las veces que resultaba ser esa. **Sin actuar no se entera de nada.** Y le falta el paso siguiente. Sabe *que* un dedo manda en un píxel. No sabe **hacia dónde** irá la yema si lo mueve. Eso es predecir, y empieza en el 3.2.

---

## Parte 9 · Dónde está hoy el aprendizaje

Nadie ha programado «tu mano es la de la derecha». Lo ha **averiguado**. Y si mañana le cambias los cables, lo averiguará otra vez.

**¿Y un bebé?** Le hicieron este mismo experimento, en 1985, a bebés de cinco meses. Dos pantallas. En una, **sus propias piernas en directo**. En la otra, unas piernas grabadas. Las distinguían. Incluso sin poder verse las de verdad. ([Bahrick y Watson](https://digitalcommons.fiu.edu/psychology_fac/119).) Y lo más bonito: solían mirar más rato las que **no** eran suyas ([revisión](https://pmc.ncbi.nlm.nih.gov/articles/PMC8651012)). Las propias ya se las sabían.

**Dónde falla la comparación.** El bebé no tira monedas ni cuenta instantes. Y tiene mucho más con qué trabajar: siente sus piernas por dentro, y sabe **cómo** se mueven, no solo si se mueven. Nuestra mano compara síes y noes.

---

## Parte 10 · El hito

**Acertar cuál es la mano propia en 48 de 50 pruebas.**

Doce instantes cada una, y la otra mano intentando despistar: a su aire, sin parar, bailando, imitándote, o con el cable suelto. Diez de cada. El hito usa **tu** plan, **tus** ojos y **tu** decisión. Tarda unos veinte segundos. En la prueba del cuaderno salieron 50 de 50.

| Línea | Cómo leerla |
|---|---|
| `trampas[prueba % 5]` | El resto de dividir entre 5 va dando 0, 1, 2, 3, 4, 0, 1… Recorre las cinco trampas una y otra vez |
| `f"{otra:<10}"` | Escribe el texto y rellena con espacios hasta diez letras. Para que quede en columna |
| `fallos.count(otra)` | Cuántas veces sale esa trampa en la lista de fallos |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de la etapa 2.

| Orden | Qué hace |
|---|---|
| `montar_dos_manos()` | Abre el plano de la mano, le añade una gemela con `attach` y pone un ojo entre las dos |
| `prefix="otra_"` | Dos piezas no pueden llamarse igual: a las de la gemela se les añade `otra_` delante |
| `empezar(semilla, otra)` | Sortea qué mano está conectada y deja las dos relajadas |
| `cambiar_de_postura(mano, dedos)` | Sortea una postura nueva para esos dedos, en la que no se toquen |
| `un_instante(me_muevo)` | Mueve a cada una lo que le toca, deja pasar tres décimas y hace la foto |
| `en_color(…)` | Calcula el mando de cada dedo en cada píxel, y pinta el del que más manda |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| `cuanto_cambia` da lo mismo en los dos lados | Has puesto el mismo recorte dos veces. Una es `:240` y la otra `240:` |
| Falla en «al compás» | Tu plan no es al azar, o usa siempre la misma semilla. Usa el `azar` que recibe |
| Falla en «ninguna» | Tu decisión elige siempre una. Tiene que exigir un 1 |
| La silueta sale con manchas en la otra mano | Pocos instantes: es la 7.1. Sube de 80 a 200 |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Coincidencia | La parte de las veces en que dos cosas hacen lo mismo |
| Causa | Lo que, si lo cambias tú, cambia el resultado |
| Experimento | Actuar a propósito, y por sorpresa, para ver qué cambia. La moneda |
| Mando | Cuánto cambia algo cuando actúo, menos cuánto cambia cuando no |

Actuar al azar para encontrar causas vuelve en el 3.10, para saber qué hace cada neurona: se apaga, y se mira. Moverse, quedarse quieto y restar, en el 4.3. Poder decir «ninguna», en el 5.11, cuando la mano tenga que saber cuándo **no** fiarse de lo que imagina. Y comprobar qué cable mueve qué, en el 14.7: el primer día con la mano de verdad.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y ver el resultado | Recuadro y Parte 1 |
| 3. Lo que hice y lo que vi | Parte 2 |
| 4. El baile | Parte 3 |
| 5. ¿Y si no es ninguna? | Parte 4 |
| 6. Su propia silueta | Partes 5 y 7 |
| 7. La mente del robot | Parte 8 |
| 8. Dónde está el aprendizaje | Parte 9 |
| 9. Hito 3.1 | Parte 10 |
| 10 a 12. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Unas dos horas. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: un hombre en la oscuridad, con un brazo en el pecho, diciéndole por dentro «muévete». Y esperando a ver qué contesta.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C3.1, un gallo que está convencido de que saca el sol todas las mañanas. Y los helados, que matan bañistas, si te fías de una gráfica. Si de hoy se te resiste algo, será la resta del mando. Vuelve a la tabla de los tres píxeles, tapa la última columna con el dedo, y hazla tú.
