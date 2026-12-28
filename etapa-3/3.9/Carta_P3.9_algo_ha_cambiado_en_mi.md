# Carta del cuaderno P3.9

## El escalón que no estaba

*Para leer antes de abrir `P3.9_algo_ha_cambiado_en_mi.ipynb`. Va después de la carta de C3.8.*

---

Querido nieto:

Seguro que te ha pasado. Bajas una escalera a oscuras, pensando en otra cosa. Crees que queda un escalón. **Y no queda.**

El pie llega al suelo antes de tiempo, plaf. El corazón te da un vuelco. Te agarras a la barandilla. Y no ha pasado nada: estabas de pie en el suelo, tan tranquilo.

¿Por qué ese susto, si no había ningún peligro? Porque tu cuerpo había **apostado**. Sin decirte nada, había calculado cuándo y dónde iba a notar el suelo. Llevaba haciéndolo toda la escalera, escalón a escalón, y acertando. Por eso no notabas nada. Solo notas cuando falla.

Hoy la mano va a aprender a dar ese respingo.

Alguien le va a hacer una operación **secreta**. Un hueso, de un dedo, un poco más largo o más corto. No se lo dirá a ella. Ni a ti. Y ella sola tiene que hacer tres cosas:

1. **Notarlo.**
2. **Encontrarlo:** qué dedo, qué hueso y cuánto.
3. **Corregirse.**

Es el gran momento de la etapa. Todo lo que llevas hecho era para esto.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P3.6:** con los ángulos y el plano se calcula dónde está la yema.
>
> **De P2.4:** `a_pixel`, para saber en qué píxel se vería. Y que el ojo no ve el centro de la yema, sino la cara que mira hacia él.
>
> **De C2.5:** la media de muchas medidas tiembla menos que una sola. Se divide entre la raíz de cuántas son.
>
> **De C3.1:** a más de tres errores típicos ya no nos creemos que sea casualidad. Y el que busca en mil sitios siempre encuentra algo.

---

## Parte 1 · El muro

La mano tiene dos maneras de saber dónde está su yema. La **calcula**, con sus sensores y su plano. Y la **ve**. Hasta hoy eran dos caminos sueltos. Cuando uno fallaba, el otro no se enteraba.

Y viste lo que pasa en P3.6: con el dedo cambiado, la geometría falla 5 milímetros **para siempre**. Tan convencida. Y la red falla igual, y tampoco dice nada.

Los robots de verdad se desgastan, se golpean, y les cambian piezas. Cada día.

> **¿Cómo puede alguien darse cuenta de que ya no es como creía?**

---

## Parte 2 · La sorpresa

### 2.1 · Lo que espero, menos lo que veo

En cada gesto, la mano puede hacer dos cosas a la vez. **Calcular** en qué píxel tendría que verse su yema. Y **mirar** en qué píxel se ve. La distancia entre las dos es su **sorpresa**.

Un gesto cualquiera del anular, con la mano sana:

```text
        calculado        columna 105,0     fila 170,5
        visto            columna 103,3     fila 170,6
        sorpresa         la distancia:  1,7 píxeles
```

*Sorpresa* parece una palabra de andar por casa, y es de las serias. Un cerebro que predice lo que va a pasar solo necesita prestar atención a lo que **no** esperaba. Todo lo demás, que lo haga el piloto automático. Es lo que hace el tuyo en la escalera.

*(El «Tu turno 1» es la distancia de cada fila: restar, cuadrado, sumar por filas, raíz. Es el `error_en_mm` de P3.5, pero **sin la media** del final. Hoy hace falta la sorpresa de cada gesto, una por una.)*

### 2.2 · Acostumbrarse

La mano se mira 120 gestos, estando sana. La sorpresa media del anular es de 2,8 píxeles. No es cero. Y casi siempre **hacia el mismo lado**: lo ve corrido 2,3 píxeles a la izquierda y 0,9 hacia arriba.

Es lo de P2.4. El plano habla del centro de la yema, y el ojo ve la cara que mira hacia él.

¿Es para alarmarse? En mi cocina hay un reloj que va cinco minutos adelantado. Desde siempre. Y nadie en esta casa llega cinco minutos antes a ningún sitio. Miramos el reloj, restamos cinco, y ni nos damos cuenta de que restamos. **Lo que pasa siempre no sorprende.**

La mano hace igual. Apunta cuánto se desvía cada dedo de media, y lo descuenta. Lo que queda es su **temblor normal**:

| Dedo | Sorpresa de siempre | Y varía |
|---|---|---|
| índice | 1,1 píxeles | 1,0 |
| corazón | 1,4 | 0,9 |
| anular | 1,8 | 1,3 |
| pulgar | 1,4 | 0,7 |

---

## Parte 3 · La alarma

### 3.1 · ¿Cuánta sorpresa es demasiada?

Un gesto suelto puede salir raro. La media de muchos, no tanto. ¿Cuánto tiembla una media? Lo que varía cada uno, dividido entre la raíz de cuántos son. Es **un error típico**. Y la alarma cuenta a cuántos errores típicos está la sorpresa de ahora de la de siempre.

A mano. Las sorpresas de siempre: 1 y 3. De media, 2, y varían 1. Las de ahora: 4, 6, 5 y 5. De media, 5.

```text
     un error típico        1 / √4        =   0,5
     se ha apartado         5 − 2         =   3
     alarma                 3 / 0,5       =   6      errores típicos
```

*(El «Tu turno 2» es esa cuenta. Tres trozos: la resta de las medias, el error típico, y la división. Fíjate en de quién es cada cosa: el `std` es de lo **de siempre**, y el `len` es de lo **de ahora**.)*

### 3.2 · El límite

En C3.1 bastaban tres. ¿Ponemos tres?

Aquí se miran **cuatro** dedos a la vez. Y una comprobación, y otra, y otra. Quien busca mucho, encuentra casualidades. Lo he medido: mil comprobaciones con la mano **sana**, de veinte gestos cada una:

| Límite | Suena sin motivo |
|---|---|
| 3 errores típicos | **76 de cada 1 000** |
| 5 errores típicos | 1 de cada 1 000 |

Setenta y seis sustos por nada. En mi calle había una alarma de coche que saltaba cada vez que pasaba un camión. Al mes, cuando sonaba, nadie se asomaba. Un día le robaron el coche, y sonó, y no se asomó nadie. **Una alarma que suena sin motivo es peor que ninguna.**

Pondremos el límite en **cinco**. ¿Y no será demasiado? Vamos a verlo.

---

## Parte 4 · La operación

La celda opera. Hay una variable que se llama `SECRETO`. **No la mires.** La mano sigue creyendo en su plano de siempre. Se mueve cuarenta gestos, y se mira.

| Dedo | Alarma |
|---|---|
| índice | −0,1 |
| corazón | 1,8 |
| **anular** | **52,2** |
| pulgar | 0,0 |

El límite era 5. Ha sonado a **cincuenta y dos**.

![Sorpresa de cada gesto del anular. Los 120 primeros están casi todos por debajo de 3 píxeles. Tras la operación saltan a entre 8 y 15](imagenes/P3.9_la_sorpresa.png)

Mírala. No hace falta ni estadística. Ahí está el respingo.

**Lo ha notado.** Nadie se lo ha dicho. Ha sentido que su dedo no está donde ella creía. Si dibujas el esqueleto que *cree* tener encima de la foto, el punto blanco del final tendría que caer en el centro de la yema. Y se queda a un lado.

### 4.1 · ¿Y si el cambio es pequeñito?

Me quedé con ganas de saber cuál es el cambio más pequeño que nota. Le alargué el segundo hueso del índice, poquito a poco, y le di cuarenta gestos cada vez:

| El hueso crece | Que son | Alarma |
|---|---|---|
| un 2 % | 0,7 mm | −0,6. No se entera |
| un 3 % | 1,1 mm | 1,6 |
| un 5 % | 1,8 mm | **6,9** |
| un 10 % | 3,6 mm | **19,9** |

Por debajo de milímetro y medio, no suena. Quédate con ese dato, que en la Parte 6 trae una sorpresa.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** La sorpresa es lo que esperaba menos lo que veo. Lo que pasa siempre se descuenta. Y la alarma suena cuando la media se aparta demasiado: con el límite alto, para que cuando suene, alguien se asome.
>
> Ya sabe **que** le ha pasado algo. Ahora viene averiguar **qué**.

---

## Parte 6 · El detective

### 6.1 · Imaginarse de otra manera

Un buen detective no va por la casa con una lupa mirando el suelo. Se sienta en un sillón, y piensa: *«Si hubiera sido el jardinero, ¿cuadraría lo que veo?»*. Y repasa. Las botas, el barro, la hora. No cuadra. *«¿Y si fuera el sobrino?»*

La mano hace eso. *«Si mi primer hueso fuera un 5 % más largo, ¿cuadraría lo que veo?»*

Para eso necesita poder **imaginar otro cuerpo**. Un plano con un hueso cambiado. ¿Qué se mueve si crece un hueso? **Todo lo que va detrás.** Y se mueve en la dirección del hueso, lo que ha crecido.

¿Y cuánto ha crecido? Si el factor es 1,1, es el hueso entero y una décima parte más. El hueso ya estaba. Lo nuevo es la décima: *factor menos uno*, por la flecha del hueso. Con factor 1, nada. Con 0,9, una décima hacia **atrás**.

*(El «Tu turno 3» es esa flecha: `cambio`. Lo de sumársela a quien va detrás ya está escrito. Léelo: si crece el primero, se mueven el medio, la punta y la yema. Si crece el último, solo la yema. La rama y las hojas.)*

Párate aquí un segundo. La mano acaba de imaginarse con un cuerpo que no es el suyo, sin tocar el que tiene. En un robot eso son cuatro sumas. En una persona no sabemos ni por dónde empezar a explicarlo.

### 6.2 · Interrogar a los tres

Ahora prueba. Factores de 0,70 a 1,30, de centésima en centésima, en cada uno de los tres huesos. En cada intento, calcula la sorpresa que le quedaría. Y se queda con la explicación que **menos deja sin explicar**:

![Tres curvas, una por hueso, con lo que queda sin explicar según el factor. Solo la del primer hueso baja, en 0,84, hasta el nivel de la mano sana](imagenes/P3.9_tres_valles.png)

| Si fuera… | Lo mejor sería multiplicarlo por | Y quedaría sin explicar |
|---|---|---|
| el primer hueso | **0,84** | **1,9 píxeles** |
| el segundo | 0,75 | 5,2 |
| el último | 0,87 | 11,1 |
| *(cuando estaba sana)* | | *2,2* |

Tres valles, y solo uno baja hasta el suelo. Los otros dos sospechosos también intentan explicarlo, y se retuercen, y **no les cuadra**. El segundo hueso tendría que ser un 25 % más corto, y aun así le sobran cinco píxeles.

«Creo que me han cambiado el primer hueso del anular. Ahora mide 0,84 veces lo de antes.»

Y entonces, la celda abre el sobre. *El secreto era: anular, primer hueso, por 0,841.*

*(El «Tu turno 4» son dos huecos. En el primero, encadenas: imagina el plano con `con_otro_hueso`, y calcula su sorpresa con `sorprenderse`. En el segundo, quédate con el mejor: `np.argmin` da la **posición**, y tú quieres el **factor** que hay en ella. La trampa de siempre.)*

A esto lo llaman **identificación de parámetros**. Encontrar los números de un modelo que explican lo que has medido. En el 1.2 lo hiciste con la gravedad.

### 6.3 · El detective ve lo que la alarma no oye

¿Te acuerdas del cambio de menos de un milímetro que no hacía sonar la alarma? Le pregunté al detective por su cuenta, sin esperar a que sonara nada:

| El hueso había crecido | La alarma | El detective dice |
|---|---|---|
| un 1 %, cuatro décimas de milímetro | callada | **1,01** |
| un 2 % | callada | **1,02** |
| un 3 % | callada | **1,03** |

Lo clava. ¿Cómo puede ser? Porque la sorpresa es una **distancia**: dice cuánto, y no hacia dónde. Un cambio pequeño se le pierde en medio del temblor. El detective pregunta otra cosa: si *todos* los gestos, cada uno en su postura, se han corrido **justo hacia donde se correrían** si ese hueso hubiera crecido. Cuarenta susurros que dicen lo mismo se oyen mejor que un grito.

Escuchar es una cosa. Saber qué estás escuchando es otra.

---

## Parte 7 · Corregirse

Saberlo no basta. Hay que **usarlo**. La mano cambia su plano, y vuelve a intentar llegar a sitios, como en P3.7:

| | Se queda de donde quiere a |
|---|---|
| Con el plano de antes | 8,5 mm |
| Con el plano corregido | **0,03 mm** |

*(El «Tu turno 5» es una línea, y ya la tienes escrita. ¿Qué función tuya coge un plano y te lo devuelve con un hueso cambiado?)*

![Tres fotos con dos esqueletos cada una. El naranja, el que creía tener, acaba fuera del centro de la yema. El blanco, el corregido, acaba justo dentro](imagenes/P3.9_dos_esqueletos.png)

En naranja, el que creía tener. En blanco, el que cree tener ahora. Vuelve a encajar.

Esto es lo que buscaba el curso desde el primer día. La mano **aprende sobre sí misma viéndose**. Y lo que aprende le sirve para actuar.

¿Y cuánto le ha costado? Cuarenta gestos y **un número**. La red de P3.5 habría necesitado cientos de balbuceos para volver a aprenderlo todo desde el principio. Tener un modelo y corregirlo es la manera más barata de adaptarse… **cuando el modelo tiene el mando que hacía falta**.

Esa coletilla es la Parte 8.

---

## Parte 8 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?**

Percibe la **diferencia** entre lo que espera y lo que ve. Se le escapa todo lo que no altere esa diferencia.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que es como dice su plano, **salvo prueba en contra**. Por primera vez en el curso, su creencia se puede caer.

**3. ¿Cómo decide?**

Compara explicaciones, y se queda con la que deja menos sin explicar. Y ahora, tres engaños:

*Prueba 1.* No ha pasado nada. Alarmas: 0, 4, 1 y 1. No suena. (El corazón, a 4. Con el límite en 3, habría habido un susto.)

*Prueba 2.* Le mueven **el ojo** un centímetro. Alarmas: **90, 95, 65 y 136**. ¡Se sorprenden los cuatro dedos a la vez! Un hueso solo afecta a uno. Si de pronto en tu casa todos los relojes marcan mal, no se han estropeado todos. Es que te has equivocado tú de hora. El **dibujo** de las sorpresas dice dónde está el fallo.

*Prueba 3.* El sensor del medio del índice **miente**: marca 10 grados de más. Alarma en el índice, 76. Y ella interroga a sus huesos, porque es lo único que sabe imaginar. El mejor deja **6,3** píxeles sin explicar. Sana, eran 1,5.

**4. ¿Qué ha cambiado dentro al aprender?**

Un número de su plano. Y puede decir **cuál**, **por qué**, y con **cuánta seguridad**. Ninguna de las redes que has visto puede hacer eso.

**5. ¿Qué ayuda necesita ahora?**

En la prueba 3 elige el menos malo, y si le hiciera caso, **se equivocaría**: se alargaría un hueso que está perfectamente. La pista está ahí, delante: sobran seis píxeles. Lo honrado es decir *«algo pasa, y no es ninguna de las cosas que sé imaginar»*. Un detective que solo conoce tres sospechosos siempre detendrá a uno de los tres.

**Necesita más hipótesis.** El cuaderno lo deja aquí. Yo se las di:

| Lo que pasó | La mejor explicación con huesos deja | Le dejo imaginar también… | Y deja |
|---|---|---|---|
| El ojo, un centímetro corrido | 3,0 | «mi ojo está corrido» | **1,75**. Dice: 10 milímetros |
| El sensor, 10 grados de más | 6,3 | «el sensor de este motor miente» | **1,8**. Dice: el del medio, 10 grados |

Clavados los dos. La misma mano, los mismos datos, el mismo detective. Solo le faltaban **ideas**.

---

## Parte 9 · Dónde está hoy el aprendizaje

Hasta ahora la mano aprendía **desde cero**. Hoy ha hecho algo más adulto: **corregir lo que ya sabía**. Predecir, sorprenderse, buscar la causa, y cambiar lo mínimo.

**¿Y un bebé?** Su cuerpo crece sin parar, y nadie le avisa. Cada mes, el brazo le llega un poco más lejos. Lo va corrigiendo sin darse cuenta. A ti te pasó de adolescente, cuando creciste tan deprisa que ibas tirando vasos: tu plano se había quedado antiguo. Y a mí me pasa cada vez que estreno gafas. Los primeros escalones los calculo mal. Al rato, no.

**Dónde falla la comparación.** Tu cerebro no prueba factores de 0,70 a 1,30, ni sabe que tiene «un segundo hueso». Cómo decide a quién echarle la culpa, si a los ojos, al brazo o al suelo, se sigue investigando.

---

## Parte 10 · El hito

**Recuperar el valor cambiado con menos de un 5 % de error.**

Cuatro operaciones secretas, y una **falsa** en la que el cirujano no hace nada. En cada una hay que decir si ha pasado algo, qué dedo, qué hueso y cuánto:

| Caso | Dice | Era |
|---|---|---|
| 1 | primer hueso del índice, por 1,16 | 1,155 |
| 2 | **no me pasa nada** | no se tocó nada |
| 3 | primer hueso del pulgar, por 0,88 | 0,891 |
| 4 | segundo hueso del anular, por 0,87 | 0,881 |
| 5 | último hueso del corazón, por 0,85 | 0,851 |

El que más me gusta es el 2. Saber decir «no me pasa nada» es tan difícil como encontrar una avería.

| Línea | Cómo leerla |
|---|---|
| `np.nanmean(…)` | La media, saltándose los `nan`: los gestos en que no se vio la yema |
| `max(alarmas, key=alarmas.get)` | El **nombre** del dedo con la alarma más alta, y no la alarma |
| `{**plano, "yema": …}` | Una copia del diccionario, con una cosa cambiada |
| `min(explicaciones)` | De una lista de grupos, el que tiene el primer número más pequeño |
| `_, culpable, cuanto = …` | Tres resultados. El primero no interesa: se llama `_` |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P3.7.

| Orden | Qué hace |
|---|---|
| `huesos(plano)` | Las tres flechas de un dedo |
| `cirugia(dedo, hueso, factor)` | Desplaza la pieza siguiente en la mano simulada |
| `cirugia_secreta(semilla)` | Elige al azar entre los cuatro dedos y los tres huesos, de un 10 a un 20 % más largo o más corto |
| `gestos(cuantos, semilla)` | Se mueve, y en cada gesto apunta los sensores y lo que ve |
| `calcular_pixeles(plano, dedo, sentido)` | P3.6 y P2.4 seguidas: de los ángulos al sitio, y del sitio al píxel |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La alarma suena con la mano sana | Falta descontar la costumbre, o el error típico no lleva la raíz |
| La sorpresa sale `nan` | En algún gesto no se ve la yema. `sorprenderse` ya los quita: no uses `visto` a pelo |
| El mejor factor es 0,70 o 1,30 | Está en el borde: el cambio es mayor de lo que pruebas, o ese no es el hueso |
| Los tres huesos explican igual de mal | No es un hueso. Es la prueba 3 |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Sorpresa, o error de predicción | Lo que se ve menos lo que se esperaba. El escalón |
| Identificación de parámetros | Encontrar los números de un modelo que explican lo medido |
| Falsa alarma | Avisar cuando no pasa nada. El camión |
| Residuo | Lo que queda sin explicar con la mejor explicación |

La sorpresa vuelve en el 4.6, con el tacto, y en el 5.11. La alarma con el límite bien puesto, en la etapa 13, para avisar de una avería **antes** de que pase. Imaginar otro cuerpo y ver si cuadra, en el 7.2 y en la etapa 14, para que el simulador se parezca al robot. Y «no es nada de lo que sé imaginar», en la seguridad de cualquier robot que trabaje al lado de una persona.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro y Parte 1 |
| 2. La sorpresa | Parte 2 |
| 3. La alarma | Parte 3 |
| 4. La operación | Partes 4 y 5 |
| 5. ¿Qué me ha pasado? | Parte 6 |
| 6 y 7. Corregirse, y lo que ve la mano | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 3.9 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una escalera a oscuras, y un pie que se encuentra el suelo un escalón antes de lo que esperaba.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hoy había cambiado **un** hueso, y lo encontró probando. ¿Y si cambian los tres a la vez? Habría que probar más de doscientas mil combinaciones. En la carta de C3.9 lo hacemos en dos pasos. Y conocerás a un médico de pueblo que con tres preguntas sabía más que otros con veinte pruebas. Si hoy se te atasca algo, será la alarma de la Parte 3. Rehaz la cuenta de 1 y 3, y de 4, 6, 5 y 5. Luego cambia el 5 por un 50, y mira qué le pasa a la alarma. Así se le coge el tacto.
