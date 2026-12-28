# Carta del cuaderno P4.3

## El brazo que no era de nadie

*Para leer antes de abrir `P4.3_me_toco.ipynb`. Va después de la carta de C4.2.*

---

Querido nieto:

Una noche me desperté de madrugada y había **un brazo** en la cama.

Un brazo. Pesado, templado, blando, metido debajo de la almohada. Lo toqué con la mano derecha y se me paró el corazón. Tu abuela dormía al otro lado. Aquello no era suyo. ¿De quién era?

Era mío. Había dormido encima de él y se me había quedado dormido entero, desde el hombro. Lo toqué otra vez, ya sabiéndolo, y seguía pareciendo de otro. A los dos minutos empezaron las hormigas, y poco a poco el brazo volvió a ser mi brazo.

Le he dado muchas vueltas a aquello. Mi mano derecha notaba exactamente lo mismo que cualquier otro día. ¿Qué faltaba? Faltaba **la otra mitad**. Cuando te tocas, notas dos cosas: que tocas, y que te tocan. Esa noche solo llegaba una. Y con una sola, lo que hay en la cama es un extraño.

Hoy nuestra mano descubre que tiene esa otra mitad. Y va a usarla para arreglarse sola cuando la tuerzan.

La carta se lee en hora y cuarto. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C4.1:** un contacto tiene dos lados, y los dos notan la misma fuerza.
>
> **De C4.2:** a cada opinión, el crédito que se merece. Quien duda el doble vale la cuarta parte.
>
> **De P3.9:** si se mueve el ojo, sorprenden los cuatro dedos a la vez. Si se tuerce un hueso, solo uno.
>
> **De P3.6:** la mano tiene un plano de sus huesos. Con él y con los ángulos, calcula dónde está cada yema.

---

## Parte 1 · El muro

Dos fotos. En las dos, al pulgar lo está tocando algo.

![Dos fotos de la mano desde arriba. En la primera, un lápiz naranja se apoya en la yema amarilla del pulgar. En la segunda, el pulgar se ha doblado hasta tocar la yema roja del índice](imagenes/P4.3_un_lapiz_y_yo_misma.png)

Tú lo ves a la primera: un lápiz, y su propio índice. Ahora cierra los ojos por ella. Lo que le llega del pulgar es **un número**: 0,19 newtons con el lápiz, 0,24 con el índice. ¿Y de ahí tiene que sacar si eso es el mundo o es ella?

Con un número, no se puede. Ninguna fuerza lleva escrito de quién es.

> **¿Cómo sabe una mano ciega si lo que toca es otra cosa, o es ella misma?**

---

## Parte 2 · Las dos mitades

### 2.1 · Mira las cuatro

La trampa del muro era mirar solo el pulgar. La mano tiene cuatro yemas:

| | índice | corazón | anular | pulgar |
|---|---|---|---|---|
| Con el lápiz | 0,00 | 0,00 | 0,00 | **0,19** |
| Conmigo | **0,24** | 0,00 | 0,00 | **0,24** |

Con el lápiz se queja una. Conmigo se quejan **dos**. Y se quejan **de lo mismo**: 0,24 y 0,24.

Es la tercera ley, la del apretón de manos. Todo contacto tiene dos lados. Con el lápiz, uno de los lados es del lápiz, y el lápiz no me cuenta nada. Conmigo, los dos lados son míos.

> **Si lo noto por los dos lados, soy yo.**

Se llama **doble toque**. Es lo que faltaba en mi cama aquella noche. ¿Y te acuerdas de P3.1, cuando la mano tuvo que descubrir en una foto cuál era la suya? Era la que obedecía. Hoy ha contestado la misma pregunta con los ojos cerrados.

### 2.2 · Tres renglones

La regla, en orden:

1. ¿El pulgar nota menos de 0,05 newtons? Entonces, **nadie**.
2. ¿Alguno de los otros tres nota más de 0,05? Entonces, **yo misma**.
3. Si no, **otra cosa**.

(0,05 newtons son 5 gramos. Es el límite que pusimos en la carta de P4.1, por debajo del cual el tacto ya no sabe lo que dice.)

El orden importa. La tercera no pregunta nada: es lo que queda cuando las otras dos han dicho que no.

*(El «Tu turno 1» es escribir la segunda pregunta. `nota[:3]` son los tres primeros. Y «alguno pasa de 0,05» es lo mismo que decir «**el mayor** pasa de 0,05». Si el más alto de tres hermanos no llega al estante, no llega ninguno.)*

---

## Parte 3 · Despacio, y para

### 3.1 · El interruptor a oscuras

¿Cómo buscas el interruptor de la luz en una habitación a oscuras? No calculas nada. Llevas la mano hacia la pared, despacio, y cuando notas algo, **paras**.

El pulgar hace lo mismo. Sabe más o menos dónde está la otra yema, porque tiene el plano. Se coloca abierto, y se va acercando en 25 pasitos. Después de cada uno pregunta: ¿noto algo? Si sí, se queda ahí. En los libros de robótica lo llaman *movimiento vigilado*, un nombre muy soso para uno de los gestos más útiles que existen.

*(El «Tu turno 2» es esa pregunta: que el pulgar, `newtons()[3]`, note más de 0,05. El `break` que hay debajo es lo de parar.)*

Con el taller sano, se toca **nueve de nueve** citas. (El cuaderno las llama *citas*: sitios donde quedan el pulgar y otro dedo. Me gusta la palabra.)

### 3.2 · Lo que vale ir despacio

El cuaderno dice, muy de pasada, que las que duran un pasito más aprietan más. Me quedé pensando en eso, y probé distintos tamaños de paso.

![Barras con la fuerza del toque. Sin parar, 5 newtons. Con 6 pasitos, 2,2. Con 12, 1. Con 25, 0,30. Con 50, 0,24. Con 100, 0,16](imagenes/P4.3_despacio_y_para.png)

Se toca siempre, vaya como vaya. Pero mira **cómo**. Sin parar al notar, el pulgar se clava con 5 newtons: medio kilo, sobre una yema. Con 25 pasitos, lo que pesan 30 gramos.

¿Por qué aprieta más con pasos grandes? Porque solo pregunta **entre** paso y paso. Si el paso es largo, cuando se entera de que ha llegado ya se ha pasado un buen trozo. Es el mismo problema de siempre con otro abrigo: las noticias llegan tarde. Y mira el final de la tabla: de 25 a 100 pasos ya se gana poco, y se tarda cuatro veces más.

---

## Parte 4 · El golpe

### 4.1 · Un motor que no sabe que miente

Nueve de nueve tiene mérito, pero menos del que parece. El plano es perfecto y los motores también. Así cualquiera.

Vamos a estropearlo. Alguien ha desmontado el pulgar para limpiarlo, y al montarlo lo ha dejado **un poco girado**. Pasa constantemente con motores de verdad. El motor está bien. El sensor está bien. Lo que está mal es el **punto de partida**. Se llama tener el **cero corrido**.

Es un reloj que funciona de maravilla y va diez minutos adelantado. Le pides al motor 30 grados, se pone en 41, y te contesta, tan tranquilo: «30, a sus órdenes».

Y no miente por fastidiar. Es que mide **desde su propio cero**. Mirando solo ese reloj, no hay manera humana de saber que va mal.

En el cuaderno los cuatro motores se corren unos 11 grados cada uno, unos para un lado y otros para otro. ¿Cuántas veces se toca ahora? **Cero de nueve.** Cierra el pulgar en el aire, muy digna, y se queda ahí.

### 4.2 · Un golpe que no se nota

Me dio curiosidad saber cuánto aguanta. Le di el mismo golpe en pequeño, y lo fui subiendo:

![Una curva plana en 27 aciertos hasta los 5 grados, que luego se desploma: 6 aciertos con 8 grados y ninguno con 11](imagenes/P4.3_el_golpe_que_no_se_nota.png)

Hasta unos cinco grados, **no pasa nada**. Las yemas son gordas, y aunque vaya torcida acaba rozando. Y luego se cae de golpe.

Me parece una lección de taller. Un robot que se va descolocando poco a poco funciona perfecto… perfecto… perfecto… y un martes no funciona. No se rompió el martes. Llevaba meses torciéndose. Lo que pasa es que nadie le preguntó mientras aún acertaba.

### 4.3 · ¿Quién miente?

Tiene dos pistas de que algo va mal. El **tacto** no nota nada cuando debería notar. Y el **ojo** ve el pulgar donde no tendría que estar. Eso último es una sorpresa, de las de P3.9: lo que ve, menos lo que calcula.

El ojo dice una cosa y el cuerpo, otra. Uno de los dos miente. ¿Cuál? Mira **a cuántos dedos** les pasa.

![Tres grupos de barras. Con el pulgar golpeado, solo sube el pulgar, a 70 píxeles. Con el ojo movido, suben los cuatro a unos 29. Con todo en su sitio, ninguno pasa de 4](imagenes/P4.3_quien_miente.png)

A la izquierda, hoy: tres dedos en su sitio y el pulgar a 70 píxeles. Es el pulgar. En el centro, si alguien hubiera movido el ojo: los cuatro sorprenden, y casi lo mismo. ¿Van a haberse torcido los cuatro a la vez, igual y hacia el mismo lado? Es el ojo.

Un médico te lo contaría así. Si te duele la rodilla cuando te la tocas, el mal está en la rodilla. Pero si te duele la rodilla, y el codo, y la barriga, y la nariz… lo que tienes roto es **el dedo con el que te tocas**.

*(El «Tu turno 3» es la primera pregunta: ¿pasan **los cuatro** del límite? Con una tabla de síes y noes, `.all()` pregunta si lo son todos, y `.any()`, si lo es alguno. La segunda ya la tienes escrita debajo, y te sirve de modelo.)*

> **Buen sitio para parar.** Si lo nota por los dos lados, es ella. Para tocar sin aplastar, despacio y parando al notar. Un cero corrido no se nota desde dentro. Y si solo sorprende un dedo, es ese dedo.
>
> Hasta aquí ha hecho el diagnóstico. Ahora viene la cura.

---

## Parte 5 · Dos testigos

### 5.1 · Lo que sabe cada uno

Es el pulgar. Pero ¿**cuántos grados** se ha corrido cada uno de sus cuatro motores? Hay dos a quien preguntar:

| Testigo | Qué dice | Cuánto se equivoca |
|---|---|---|
| El **ojo** | «Tu pulgar se ve en este píxel» | Con luz, un par de píxeles. A oscuras, muchos más |
| El **tacto** | «Te estás tocando la yema del índice. Así que tu pulgar tiene que estar **ahí**» | Unos milímetros |

El segundo es precioso. Para un momento a mirarlo. El tacto no tiene ni idea de dónde está nada. Pero si el pulgar toca el índice, y del índice **sí** sabemos dónde está, porque a ese no lo ha golpeado nadie, ya sabemos dónde está el pulgar. Está usando **el otro dedo de regla**.

### 5.2 · Una yema no cabe dentro de otra

Con un detalle. Cuando se tocan, los centros de las dos yemas no están en el mismo punto. Hay carne en medio. La mano aprendió esa separación cuando estaba sana, tocándose dieciocho veces:

| El pulgar queda a… | delante | meñique | arriba | Y varía unos |
|---|---|---|---|---|
| del índice | −13 | −16 | 12 mm | 5,0 mm |
| del corazón | −7 | −17 | 17 | 2,8 |
| del anular | −15 | −8 | 17 | 5,0 |

Haz Pitágoras con cualquiera de las tres filas. La primera: 169 + 256 + 144 = 569, y la raíz, 24. Las otras, 25 y 24. Claro: es **el grueso de las dos yemas**, y ese no cambia aunque cambie la dirección.

La última columna es la duda del testigo. Se tocan unas veces de punta y otras de lado, y por eso baila.

### 5.3 · Sumar píxeles con milímetros

Ahora hay que juntarlos. Y aquí hay un lío que ya conoces de los euros y los yenes. El ojo dice: «No cuadra por **40 píxeles**». El tacto dice: «No cuadra por **6 milímetros**». ¿Quién se queja más?

No se puede saber. Falta un dato: **cuánto se suele equivocar cada uno**. Si es de noche y el ojo falla 20 píxeles por costumbre, 40 no es para tanto. Pues eso. Divide cada queja entre la duda de quien se queja:

```text
     el ojo, a oscuras       40 píxeles   /   20    =   2     veces su duda
     el tacto                 6 milímetros /  12    =   0,5   veces su duda
```

Ya no hay píxeles ni milímetros. Hay **«cuántas veces su duda»**. Eso se puede sumar, comparar, y lo que quieras. Y de regalo pasa algo más: al que duda mucho, dividir entre un número grande **le baja la voz**. Con la luz encendida, el ojo solo duda 3. Los mismos 40 píxeles serían 13 veces su duda. Un escándalo.

*(El «Tu turno 4» son esas dos divisiones. Dos huecos, cada queja entre su duda. El corrector te da la misma queja con una duda de 1 y con otra de 4, y espera que la segunda grite cuatro veces menos.)*

Cuando hay una lista de quejas y cuatro números que ajustar, ya sabes lo que toca: Gauss y Newton, como en C3.9. Prueba a mover un poquito cada motor, mira cómo cambian las quejas, corrige, y otra vez. Seis vueltas.

(Hay un tercer testigo escondido al final de la función: `-np.array(creo) / 12`. Dice: *«un golpe de más de 12 grados me extrañaría»*. Es una pizca de prudencia. Si los otros dos saben de lo que hablan, ni se le oye. Si no saben nada, evita que la mano se invente un golpe de 80 grados.)

### 5.4 · Con luz

Seis citas, mirando. Y sale esto:

| Motor | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Cree que se ha corrido | −12,7 | 13,3 | −11,2 | −7,8 grados |
| Se ha corrido | −12,6 | 12,7 | −10,6 | −9,0 |

Descuenta eso de cada orden, y lo intenta otra vez con nueve citas que no había visto. Antes, 0 de 9. Ahora, **9 de 9**. No ha venido ningún técnico.

Y fíjate en cómo se han repartido el trabajo. Para saber dónde está el pulgar, con luz, el ojo se bastaba. Pero hay una cosa que el ojo no ha dicho en ningún momento, y era la importante: **«ya hemos llegado»**.

---

## Parte 6 · Casi a oscuras

### 6.1 · Aprender a rondas

Ahora se va la luz. El ojo todavía ve el pulgar, pero con 20 píxeles de duda. Es como buscar las gafas sin las gafas.

Y cambia la manera de aprender. No lo hace de golpe, sino **a rondas**: prueba seis citas, se corrige con todo lo que lleva vivido, y vuelve a probar. Se conoce un poco mejor, así que se toca más veces. Se toca más veces, así que aprende más. Y vuelta.

El cuaderno lo prueba con cinco golpes distintos. En milímetros de error, después de tres rondas:

| Golpe | Sin corregir | Solo el ojo | Solo el tacto | **Los dos** |
|---|---|---|---|---|
| 1 | 28,2 | 7,6 | 3,7 | 2,0 |
| 2 | 33,9 | 4,9 | 6,7 | 3,2 |
| 3 | 35,4 | 7,7 | **35,4** | 4,6 |
| 4 | 32,0 | 2,0 | 8,2 | 3,2 |
| 5 | 31,6 | 3,5 | 3,8 | 3,6 |
| De media | 32,2 | 5,1 | 11,5 | **3,3** |

### 6.2 · El golpe 3

Mira la fila en negrita. Solo con el tacto, 35,4 antes y 35,4 después. No ha aprendido **nada**. ¿Por qué?

Fui a contar los toques. En la primera ronda, 0 de 6. En la segunda, 0. En la tercera, 0. El pulgar estaba tan desviado que no llegó a rozarse ni una vez. Y **quien no toca, no aprende**. Podrías darle cien rondas.

Con los dos: en la primera ronda, 0 toques también. Pero el ojo, con todo lo mal que ve, lo acerca un poco. En la segunda ronda, 6 de 6. Y ahí el tacto se pone a trabajar.

Me recuerda a las gafas, otra vez. A oscuras, el ojo no te lleva hasta ellas. Pero te lleva **a la mesilla**. Y la mano hace el resto.

### 6.3 · Cinco son pocos

Verás que en la tabla, los días 4 y 5, el ojo solo gana por poco a los dos juntos. ¿Suerte? Con cinco golpes no se sabe. Así que le di otros **quince**:

![Puntos con el error de quince golpes. Solo con el ojo se reparten entre 2 y 15 milímetros. Solo con el tacto casi todos quedan bajos, pero uno se va a 38. Con los dos, ninguno pasa de 5,5](imagenes/P4.3_quince_golpes_a_oscuras.png)

| | De media | El peor día |
|---|---|---|
| Solo el ojo | 6,7 mm | 15,1 |
| Solo el tacto | 6,4 | **37,6** |
| Los dos | **3,8** | **5,5** |

La media está bien. Pero la columna que importa es la segunda. El ojo solo tiene días malos. El tacto solo tiene un día **desastroso**. Juntos, no tienen ninguno. Si un día vas a montar un robot al que nadie va a estar mirando, esa es la columna que tienes que pedir.

Una última cosa. En la cuenta, al tacto le hemos puesto una duda de **12** milímetros. Y habíamos medido 5. ¿Un descuido? No. Ya sabes, por el Blas fanfarrón, que esconder la duda sale caro. En C4.3 está la explicación.

---

## Parte 7 · Lo que ve la mano

¿No podría el ojo decir también si se están tocando? A ver. En una de estas dos fotos el pulgar y el índice **se tocan**. En la otra, no.

![Dos fotos, A y B, con el pulgar amarillo junto a la yema roja del índice. En las dos parecen tocarse](imagenes/P4.3_en_cual_se_tocan.png)

Decide antes de seguir.

Yo habría jurado que en la A. Pues es en la **B**. En la foto las yemas están casi a la misma distancia: 45 píxeles en la A, 42 en la B. Pero en la A hay entre las dos **casi cinco centímetros**. Lo que pasa es que van **hacia el fondo**, y eso, una foto, no lo cuenta. Es la sombra chinesca de C2.4.

Al tacto se lo preguntas y no duda ni un segundo. A: «nadie». B: «yo misma».

| | ¿Dónde está el pulgar? | ¿Se está tocando? |
|---|---|---|
| El **ojo** | Muy bien, con luz | No lo sabe |
| El **tacto** | A bulto, y solo si llega a tocar | Sin ninguna duda |

> **El ojo sirve para ir. El tacto, para saber que has llegado.**

---

## Parte 8 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?**

Percibe que algo la toca, y si es ella. *Prueba 1*: le dan el golpe y se corrige. La sorpresa del pulgar era de 70 píxeles. Descontando lo que ha aprendido, **2**.

*Prueba 2*: un lápiz en el pulgar. «Otra cosa.» Bien. El mismo lápiz en el **índice**, con el pulgar libre. «Nadie.» ¿Cómo que nadie? El índice lo nota perfectamente. Pero la regla empieza preguntando por el pulgar, y si el pulgar no nota nada, no sigue. No es que no lo sienta. Es que **no se le ha ocurrido preguntárselo**.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que los otros tres dedos están sanos. Todo se apoya ahí: el índice es la regla con la que mide el pulgar. ¿Y si la regla también está doblada? El cuaderno dice que corregiría mal y no se enteraría. Lo he probado, corriendo además dos motores del índice 8 grados:

| A oscuras, error medio | Solo el ojo | Solo el tacto | Los dos |
|---|---|---|---|
| Golpe en el pulgar | 5,8 mm | 3,8 | 3,8 |
| Golpe en el pulgar **y en el índice** | 5,7 | **10,3** | 4,2 |

El tacto cae en la trampa, claro. Al ojo le da lo mismo, porque no usa el índice para nada. Y los dos juntos casi ni se enteran.

Lo de no darse cuenta, además, tiene matices. La sorpresa del índice sube a **13** píxeles, y el límite son 12. La pista está encima de la mesa. Pero `quien_miente` señala solo al **peor**, y se calla los demás. Otra vez lo mismo: lo siente, y no lo ha preguntado.

**3. ¿Cómo decide?**

Con tres renglones. *Prueba 3*: dos personas la tocan a la vez, una en el pulgar y otra en el índice. Ella dice: «Yo misma».

Se equivoca, y con razón. Notar por los dos lados es una **buena señal**. No es una prueba. A ti también se te puede engañar. Hay un experimento famoso, el de la **mano de goma**: te esconden la mano detrás de un cartón, te ponen delante una falsa, y te acarician las dos a la vez con dos pinceles. Al rato, muchísima gente siente que la de goma es la suya. Si alguien la amenaza con un martillo, dan un respingo.

**4. ¿Qué ha cambiado dentro al aprender?**

Cuatro números: los grados que cree llevar corridos. Y nueve más, de cuando estaba sana: cómo quedan las yemas al tocarse. Trece, y todos se pueden leer.

**5. ¿Qué ayuda necesita ahora?**

Comprobarse. Se corrige, y se da por curada. Lo prudente sería volver a tocarse después y ver si acierta. Si no acierta, es que la enfermedad era otra.

---

## Parte 9 · Dónde está hoy el aprendizaje

El tacto solo no sabe dónde está nada. El ojo solo no sabe si algo se toca. Y el cuerpo solo no nota que está torcido. Cada uno, por su cuenta, viviría tan contento en su error.

> **La mano aprende donde los tres se contradicen.** Ahí hay siempre algo que corregir.

**¿Y un bebé?** Míralo un rato, cuando se junta las manos y se chupa un pie. Parece que juega. Está haciendo ciencia. Los recién nacidos ya se portan distinto cuando son ellos los que se rozan la mejilla y cuando se la roza otro: en 1997, Philippe Rochat y Susan Hespos lo midieron, contando cuántas veces giraban la cabeza hacia el dedo. El doble toque es de lo primero que tiene un niño para saber dónde acaba él y dónde empieza el mundo.

**Dónde falla la comparación.** Un bebé no nace con el plano del fabricante. Y su piel lo cubre entero. La nuestra son cuatro puntos.

---

## Parte 10 · El hito

**Tocarse las tres yemas, al menos 9 de cada 10 veces cada una.**

Tres manos golpeadas que no has visto. Las dos primeras, con luz. La tercera, casi a oscuras. Cada una practica cuatro rondas, se corrige, y pasa un examen de treinta citas nuevas.

| | Antes, de 30 | Índice | Corazón | Anular |
|---|---|---|---|---|
| Mano 1, con luz | 0 | 10 | 10 | 10 |
| Mano 2, con luz | 2 | 10 | 10 | 10 |
| Mano 3, a oscuras | 7 | 10 | 10 | 10 |

Pleno. Pero he ido a mirar qué cree la tercera, y tiene guasa:

| Motor de la mano 3 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Cree | −8,6 | 8,7 | **−0,5** | **−14,8** |
| De verdad | −6,8 | 8,0 | **−6,2** | **−9,0** |

El tercero y el cuarto están fatal. ¡Y acierta treinta de treinta! Súmalos. Cree 15,3 entre los dos. De verdad son 15,2. Sabe el **total**, y se ha equivocado en el **reparto**. Esos dos nudillos doblan hacia el mismo lado, uno detrás de otro, y a la yema casi le da igual cuál de los dos haya girado.

Es el palo de tres trozos, otra vez. No sabe la verdad. Sabe **lo que le hace falta**. Para tocarse, basta. Para decirte qué motor hay que cambiar, no me fiaría.

| Línea | Cómo leerla |
|---|---|
| `for cuanto in np.linspace(0, 1, 25)` | Veinticinco pasitos, de abierto (0) a encima (1) |
| `(sorpresas > limite).all()` | ¿Se cumple en todos? |
| `resultados.count("yo misma")` | Cuántas veces sale eso en la lista |
| `creo + 0.1 * np.eye(4)[m]` | Lo mismo que cree, con el motor `m` una décima de grado más corrido |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de la etapa 3 y P4.1.

| Orden | Qué hace |
|---|---|
| `dar_un_golpe(semilla)` | Sortea cuántos grados se corre cada motor del pulgar. Sin semilla, lo cura |
| `llevar(postura)` y `lo_que_siento()` | Mandar y leer, con los ceros corridos. Los dos mienten **lo mismo**, y por eso no se nota |
| `citas(cuantas, semilla)` | Mueve un dedo al azar, calcula dónde queda su yema y busca los ángulos que llevan allí el pulgar |
| `acercarse(cita, creo, cuanto)` | Un pasito del pulgar. `creo` es el golpe que la mano cree llevar, y lo descuenta |
| `pinchar(dedo)` | Baja el lápiz hasta que esa yema nota algo |

La oscuridad es de mentira: un número al azar sumado al píxel del pulgar. Una foto oscura de verdad daría errores parecidos, pero menos limpios. Acuérdate del suelo que se volvía azul en P4.2.

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Se toca 0 de 9 aunque se haya corregido | Quizá has dividido al revés: la duda entre la queja |
| Todo es «yo misma» | La segunda condición de `quien_me_toca` se cumple siempre |
| El pulgar se clava en el dedo | No para al notar. Mira la condición de `tocar` |
| `Singular matrix` | No hay ninguna experiencia de la que aprender |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Doble toque | Notar el mismo contacto por los dos lados |
| Movimiento vigilado | Avanzar despacio, y parar al notar |
| Cero corrido | El motor está bien. Su punto de partida, no |
| Residuo ponderado | Una queja dividida entre la duda de quien se queja |

Cerrar hasta notar vuelve en el 5.1, para pulsar un botón, y en el 7.2, para agarrar algo que no se ve. Dividir entre la duda, en cualquier robot con varios sensores: 7.6 y 14.8. Preguntarse quién miente, en las etapas 13 y 14, para saber qué pieza ha fallado. Y los ceros corridos, en el 14.7: el primer día que montes la mano de verdad, y no va a hacer falta que nadie le dé un golpe.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y tocar no es tocarse | Recuadro, Partes 1 y 2 |
| 3. Cerrar hasta notar | Parte 3 |
| 4. El golpe | Parte 4 |
| 5. Dos testigos | Parte 5 |
| 6. Casi a oscuras | Parte 6 |
| 7. Lo que ve la mano | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 4.3 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Dos horas, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un hombre sentado en la cama, de madrugada, agarrado a un brazo que no era de nadie, esperando a que lleguen las hormigas.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C4.3 hay un cristal roto, un juez de paz y varios testigos: uno corto de vista, uno que grita, y dos que se han puesto de acuerdo antes de entrar. Si hoy algo se te resiste, será lo de sumar píxeles con milímetros. Piénsalo así: si tu amigo el puntual llega diez minutos tarde, te preocupas. Si llega diez minutos tarde el que siempre llega media hora tarde, le das la enhorabuena. Son los mismos diez minutos. Has dividido entre la costumbre de cada uno.
