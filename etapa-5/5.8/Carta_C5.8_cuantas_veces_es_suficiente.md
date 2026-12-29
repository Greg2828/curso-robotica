# Carta del cuaderno C5.8

## Una suela en cada pie

*Para leer antes de abrir `C5.8_cuantas_veces_es_suficiente.ipynb`. Va después de la carta de P5.8.*

---

Querido nieto:

Cosme, el zapatero, compró un año una goma nueva para las suelas. Le habían jurado que duraba el doble. Y Cosme, que no se fiaba ni de su sombra, quiso comprobarlo.

Le puso la goma nueva a diez críos del pueblo, y la vieja a otros diez. Y a los tres meses los fue llamando y les miró los pies.

Un desastre. Había suelas nuevas gastadas hasta el calcetín, y suelas viejas como recién puestas. ¿Por qué? Porque a uno de la goma nueva, el hijo del cartero, no había quien lo bajara del campo de fútbol. Y una de la goma vieja era la hija del maestro, que leía. Cosme no estaba midiendo la goma. Estaba midiendo a los **críos**.

Se pasó una tarde mirando aquellos veinte pares de zapatos encima del mostrador. Y al otoño siguiente hizo otra cosa. A cada niño le puso una suela nueva en un pie. Y una vieja **en el otro**.

Yo fui uno de ellos. En Navidad nos miró los pies a todos, y lo supo en cinco minutos.

En la carta de P5.8 aprendiste a ponerle un margen de duda a una comparación. En esta vas a ver de dónde sale ese margen, y las cuatro maneras más corrientes de engañarse sin querer. Y al final, por qué lo de Cosme era una genialidad.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De C2.5:** `np.std` dice cuánto se desvían los datos de su media.
>
> **De P5.8:** el intervalo de confianza es el margen en el que seguramente está la verdad, visto lo que has medido.
>
> **De C5.1:** uno menos la probabilidad de que no pase ninguna vez.

---

## Parte 1 · El muro

En P5.8 entrenaste ocho manos con cada receta. ¿Y por qué ocho? ¿Por qué no cuatro, o cuarenta? ¿Quién dijo ocho?

Es la primera pregunta que te hará cualquiera al que le enseñes un resultado. «¿Y cuántas veces lo has repetido?» Y si contestas «muchas», ya has perdido.

Hoy trabajamos con entrenamientos **inventados**. Es a propósito. En la vida real no sabes nunca cuál es la verdad, así que no puedes saber si tu método acierta. Aquí la verdad la ponemos nosotros, y a ver si el método la encuentra.

> **¿Cuántas veces es suficiente?**

---

## Parte 2 · La media también tiembla

### 2.1 · Dos tardes distintas

Una receta da, de media, 160 aciertos de 200. Pero cada mano que sale de ella se desvía unos 15, por arriba o por abajo. Son como los niños de Cosme: ninguna es igual que otra.

Entrenas cuatro, y haces la media. Te sale 167. Otro día, otras cuatro: 155. La receta es **la misma**. Lo que baila es tu media.

Pero baila menos que cada mano suelta. Las que se pasan tapan a las que no llegan. ¿Cuánto menos? Se sabe exactamente:

> error típico = lo que se desvían los datos, partido por la raíz de cuántos son

Con 150, 160, 170 y 160: se desvían 8,16. Son cuatro, y la raíz de 4 es 2. Sale **4,08**.

*(El «Tu turno 1» es esa división. Verás un `ddof=1` dentro de `np.std`. Corrige una trampa pequeña: con muy pocos datos, `np.std` a secas se cree más seguro de lo que está.)*

### 2.2 · El precio de dudar la mitad

El cuaderno hace un lujo que nadie tiene. Repite el estudio **cuatro mil veces** y mira cuánto baila la media de verdad. Y al lado pone lo que dice la fórmula con **un solo** estudio:

| Manos | La media tiembla de verdad | Lo que dice la fórmula |
|---|---|---|
| 2 | 10,5 | 8,5 |
| 4 | 7,5 | 7,0 |
| 8 | 5,3 | 5,1 |
| 16 | 3,7 | 3,7 |
| 32 | 2,7 | 2,6 |

Mira bien lo que está pasando, porque es una maravilla. La fórmula ha visto **un** estudio. Y sabe cuánto habrían bailado otros cuatro mil que nadie ha hecho. ¿Cómo? Mirando cuánto se desvían sus propios datos entre sí. (Con dos manos se queda corta. De dos datos no se puede sacar mucho.)

Y ahora, la mala noticia. De 4 manos a 16, la duda baja a la mitad. Cuatro veces más trabajo, la mitad de duda. Para bajarla **otra** mitad, 64.

Es la raíz. Siempre la raíz. No hay manera de regatearle.

---

## Parte 3 · ¿Se nota o no se nota?

### 3.1 · La regla de las dos veces

Tienes la receta de siempre, y una nueva. ¿Cuándo dices que la nueva es mejor? Hay una regla sencilla, y bastante buena: cuando la diferencia pasa de **dos veces su error típico**.

La duda de una diferencia junta las dos dudas. ¿Sumándolas? No. Raíz de la suma de los cuadrados. Es Pitágoras, el de C0.4. Porque los dos temblores no tiran siempre para el mismo lado.

*(El «Tu turno 2» es la comparación: ¿la diferencia de medias es mayor que dos veces la duda? Devuelve sí o no.)*

### 3.2 · El baño de humildad

El cuaderno inventa cientos de estudios. En unos la receta nueva es mejor de verdad, en 5 aciertos, en 10, en 20. Y mira en cuántos **se nota**. Yo añadí la última columna:

| Mejora de verdad | 3 manos | 5 | 10 | 20 | 50 |
|---|---|---|---|---|---|
| 0 | 6 | 5 | 3 | 2 | 2 |
| 5 | 10 | 11 | 12 | 18 | 37 |
| 10 | 20 | **22** | 32 | 56 | 91 |
| 20 | 41 | 56 | 83 | 98 | 100 |
| 30 | 67 | 85 | 99 | 100 | 100 |

(De cada 100 estudios. Los tuyos bailarán un poco.)

La primera fila son **falsas alarmas**. No hay mejora ninguna, y a veces «se nota». Pocas, menos mal.

Y las demás, un baño de humildad. Una mejora de 10 aciertos de 200, que no es poca cosa, con cinco manos por receta: se nota 22 veces de cada 100. Las otras **78**, haces un buen trabajo, honrado, con sus cinco manos y su margen… y la tiras a la basura. Una buena idea.

Al revés: si lo que buscas es una mejora de 30, con cinco te sobra.

O sea, que «¿cuántas hacen falta?» no tiene respuesta, si no me dices antes **qué tamaño de mejora te importa**. Es como preguntar cuántos aumentos necesita una lupa. ¿Para ver qué?

> **«No se nota» no quiere decir «no hay diferencia». Quiere decir «con estas pruebas no puedo saberlo».**

### 3.3 · Y cuando se nota, engaña

Esto no está en el cuaderno, y me parece de lo más importante que te voy a contar hoy.

Coge la mejora de 10, con cinco manos. Imagina que eres de esos 22 que tienen suerte, y **se te nota**. ¿Qué mejora mides? ¿Diez?

| Manos | Mejora de verdad | La que miden los que la notan |
|---|---|---|
| 5 | 10 | **21** |
| 10 | 10 | 17 |
| 20 | 10 | 13 |

¡El doble! ¿Por qué? Porque con cinco manos, una mejora de 10 no se nota. Solo se nota si **además** ha habido suerte. Los que la ven, la ven hinchada. Es el melón de C5.7, otra vez.

Y ahora piensa en quién publica. El que no notó nada se calla. El que midió 21, lo cuenta. Por eso en la carta de P5.8, cuando sesenta laboratorios repitieron aquello de los bebés, salió bastante menos que lo publicado. Nadie había mentido.

### 3.4 · Un respiro

> **Buen sitio para parar.** La media tiembla menos que los datos, y para dudar la mitad hay que trabajar cuatro veces más. Antes de empezar, pregúntate qué mejora te importa ver. Y desconfía de las mejoras enormes medidas con cinco pruebas. También de las tuyas.

---

## Parte 4 · Los veinte remedios de mi suegra

### 4.1 · Uno siempre funciona

Mi suegra tenía veinte remedios para el hipo. Beber agua boca abajo. Morder un limón. Pensar en siete calvos. Que te dieran un susto, y tu suegro daba unos sustos que se te quitaba el hipo y las ganas de comer. Ninguno servía para nada. Pero siempre había uno que **a ella le había funcionado**.

El cuaderno lo pone así. Llevas un mes probando ideas. Veinte. Ninguna sirve, pero no lo sabes. Con cada una haces las cosas bien, y solo te equivocas 5 de cada 100 veces. ¿Qué probabilidad hay de que **alguna** parezca funcionar?

Es el truco de C5.1. Que una inútil no te engañe: 0,95. Que no te engañen dos: 0,95 × 0,95 = 0,90. Luego, que alguna de dos te engañe: 0,098.

*(El «Tu turno 3» es eso con `cuantas`. Uno menos 0,95 elevado a cuantas.)*

![Una curva que sube deprisa. Con 14 ideas inútiles, la probabilidad de que alguna parezca buena pasa de la mitad. Con 20 es 64 de cada 100. Con 60, 95](imagenes/C5.8_veinte_remedios.png)

Con veinte, **64 de cada 100**. Dos de cada tres meses tendrás una «mejora» que contar. Y la contarás de buena fe. Lo único que se te olvidará decir es que era la número diecisiete de veinte.

No hace falta mentir para engañarse.

### 4.2 · El remedio de los remedios

¿Dejamos de probar cosas? No, por Dios. Haz dos cosas:

1. **Cuenta** cuántas ideas has probado. Y dilo.
2. La que parezca funcionar, **repítela de cero**, con semillas nuevas.

Quise ver si la segunda sirve de verdad. Inventé 1.500 meses de estos, con veinte ideas inútiles cada mes, y ocho manos por idea. (Con la regla de las dos veces, que es algo más exigente que el 5 de cada 100, alguna «funcionaba» en la mitad de los meses.) Cogí la ganadora de cada mes, y la repetí:

| | Mejora |
|---|---|
| La ganadora del mes prometía | **16 aciertos** |
| Al repetirla de cero, dio | **0,0** |
| Y volvió a «notarse» | 3 de cada 100 veces |

A la segunda, la suerte ya no engaña. Qué barato, y qué poca gente lo hace.

### 4.3 · «Una más, a ver si sale»

Y otra trampa, prima hermana. Vas entrenando manos y mirando. Con cinco no se nota. «Bueno, una más.» Con seis, tampoco. «Una más.» Con nueve, ¡se nota! Y paras.

Parece de lo más inocente. Lo probé con recetas **idénticas**, mirando después de cada mano, hasta treinta. Si hubieras decidido treinta desde el principio, te equivocarías 2 veces de cada 100. Mirando cada vez, **15**.

Porque el que para cuando sale lo que quiere tiene treinta boletos para la misma rifa. Decide cuántas **antes** de empezar.

---

## Parte 5 · Una suela en cada pie

### 5.1 · Los mismos cubos

Y volvemos a Cosme. Dos manos se examinan. A una le tocan cubos fáciles y a otra difíciles. La diferencia no dice nada: es el hijo del cartero.

Remedio: los **mismos** cubos para las dos. Y no comparar la media de una con la media de la otra, sino restar **cubo a cubo**. Con 5, 9 y 14 en una mano, y 4, 7 y 11 en la otra:

```text
cubo 1      5 − 4  = 1
cubo 2      9 − 7  = 2
cubo 3     14 − 11 = 3          de media, 2, con un error típico de 0,577
```

*(El «Tu turno 4» es restar las dos listas, y pasarle el resultado a la función del «Tu turno 1».)*

![A la izquierda, sesenta cubos con los milímetros a los que quedó cada mano: dos nubes de puntos mezcladas, imposibles de distinguir. A la derecha, la diferencia cubo a cubo: una nube estrecha, con la mayor parte por encima del cero](imagenes/C5.8_una_suela_en_cada_pie.png)

A la izquierda no hay quien vea nada. Hay cubos fáciles y cubos endiablados, y lo son para las dos. A la derecha, al restar, la dificultad **se ha ido**. Y queda la diferencia, limpia, un poquito por encima del cero.

La segunda mano dejaba el cubo 1 milímetro más cerca. Mira las dudas:

| | La diferencia es 1 mm. La duda, |
|---|---|
| Comparando las medias | 0,79 |
| Cubo a cubo | **0,18** |

Con la primera, no se nota. Con la segunda, no hay discusión. Cuatro veces menos duda, y ya sabes lo que costaría conseguir eso a base de repetir: cuatro por cuatro, **dieciséis veces** más trabajo. Cosme lo hizo gratis. Bueno, a cambio de que anduviéramos todos un poco cojos.

---

## Parte 6 · ¿Y la cámara?

Llevas desde P5.3 leyendo cosas como «con el ojo, 28 de 40; con el simulador, 33 de 40». ¿Es peor el ojo?

Ya sabes contestar tú. Con 40 intentos, la duda anda por los 3 aciertos en cada lado. Una diferencia de 5 no se nota.

Pero son los **mismos** cuarenta cubos. Se puede restar cubo a cubo. Es lo que hiciste en P5.8, y salió un margen de poco más de un milímetro a cada lado del cero. Contando aciertos no sabíamos nada. Restando milímetros, sabemos que, si mirar cuesta algo, es cosa de un milímetro. En la etapa 6, cuando haya que elegir entre dos maneras de ver, las examinaremos con **las mismas fotos**.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| «Con mi semilla va mejor» | Una prueba no es una comparación | Cinco como poco. Diez, mejor |
| Parar de repetir cuando sale lo que quieres | Tarde o temprano sale | Decide cuántas antes de empezar |
| Contar los 200 intentos de una mano como 200 pruebas | Mides muy bien **una** mano, no la receta | Lo que cuenta son las manos entrenadas |
| Dar la media sin la duda | Nadie sabe si creérsela | Siempre las dos cosas |
| Tirar las semillas que «salieron mal» | La media sube sola | Se cuentan todas, y se dice cuántas fallaron |

La tercera es la más fina, y en la que cae más gente seria. Doscientos intentos de una mano son mirarle doscientas veces los zapatos al hijo del cartero.

---

## Parte 8 · Lo que está simplificado

**La regla de las dos veces** supone que las medias se reparten en forma de campana. Con tres o cuatro datos se queda corta. Lo viste en la tabla: con 3 manos, 6 falsas alarmas. Con 20, 2.

**Qué significa el 95.** No es «hay un 95 % de probabilidad de que la verdad esté aquí dentro», aunque todo el mundo lo diga así, y yo también cuando no me oyes. Es: si hicieras cien estudios, unos 95 márgenes contendrían la verdad.

**Notar no es importar.** Con mil manos se nota una mejora de medio acierto. ¿Y a quién le importa medio acierto?

---

## Parte 9 · Por dentro: el código

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `entrenar_manos(media, cuantas, veces)` | Aciertos inventados: una fila por estudio, una columna por mano |
| `np.std(datos, ddof=1)` | Lo que se desvían, corregido para pocos datos |
| `AZAR.gamma(2.0, 3.0, 60)` | 60 números positivos: casi todos pequeños, y alguno grande |
| `zip(nuevas, viejas)` | Recorre las dos listas a la vez |

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El error típico del ejemplo sale 3,5 y no 4,08 | Falta el `ddof=1` |
| La primera fila de la tabla sale por las nubes | Falta el 2, o la duda está sumada sin Pitágoras |
| `alguna_por_suerte(2)` sale 0,9025 | Falta el «uno menos». Eso es la probabilidad de que no te engañe **ninguna** |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Error típico de la media | Cuánto temblaría la media si repitieras todo el estudio |
| Potencia | De cada 100 estudios, en cuántos se nota una mejora que existe |
| Comparaciones múltiples | Probar muchas cosas, y que alguna parezca buena por suerte |
| Por parejas | Examinar a las dos con los mismos casos, y mirar las diferencias |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La media también tiembla | Partes 1 y 2 |
| 3. ¿Cuántas hacen falta? | Parte 3 |
| 4. Veinte cambios que no sirven para nada | Parte 4 |
| 5. Comparar por parejas | Parte 5 |
| 6. Y la cámara, ¿qué pinta aquí? | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 7 y 8 |
| 9 y 10. Por dentro y palabras | Partes 9 y 11 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: diez críos en fila, descalzos, y un zapatero de rodillas con un zapato en cada mano, comparando.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hasta ahora la mano ha hecho lo que le premiábamos. ¿Y si no hay nadie que premie? ¿Se queda quieta? En la carta de P5.9 le damos algo que tú tenías a kilos con tres años: **curiosidad**. Si hoy algo se te resiste, será por qué los que notan la mejora la ven hinchada. Piensa en una tapia de dos metros. Si te dicen que ayer unos cuantos críos la saltaron, ¿cómo crees que eran de altos esos críos?
