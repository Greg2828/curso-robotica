# Carta del cuaderno C1.2

## El contador de la entrada

*Para leer antes de abrir `C1.2_la_integral.ipynb`. Va después de la carta de P1.2.*

---

Querido nieto:

En la entrada de tu casa hay una cajita con unos números que nadie mira. Es el contador de la luz. Lleva años ahí, trabajando día y noche, sin una palabra amable.

¿Qué hace? A cada momento, tu casa gasta electricidad a un **ritmo**. De madrugada, poco: la nevera y poco más. A mediodía, con el horno y la lavadora, mucho. Ese ritmo sube y baja sin parar. Y el contador, en cada instante, coge el ritmo de ese instante, lo multiplica por el ratito que ha durado, y lo **suma** a lo que llevaba. Nunca se cansa. A final de mes, miras el número y sabes cuánto has gastado en total.

Eso que hace la cajita es una **integral**. Se escribe con una ese larguísima, $\int$, y a los estudiantes les da un miedo terrible. Tú vives con una en la entrada.

Y en P1.2 ya escribiste otra. Aquellas pagas que iban cayendo en la hucha, una detrás de otra, eran esto mismo. Hoy vamos a verlo con dibujos.

Una hora de lectura, con parada al final de la Parte 6.

> **Lo que necesitas de antes**
>
> **De C1.1:** la derivada de $4{,}9 \cdot t^2$ es $9{,}8 \cdot t$. El **límite** es el número al que se va acercando una cuenta. Mirar a los dos lados acierta más que mirar a uno.
>
> **De P1.2:** la hucha, la paga y la subida: altura, velocidad y aceleración. Tus dos líneas: primero la velocidad nueva, después la altura con ella. Con el orden cambiado, el cubo acababa a 5,5 centímetros; con el bueno, a 4,6.

---

## Parte 1 · El muro

El cuaderno empieza con tres dibujos. La recta es la velocidad de un cubo que cae durante cuatro décimas de segundo. (Hoy contamos la velocidad hacia abajo como **positiva**, para no arrastrar el signo menos toda la tarde.) Debajo de la recta, tiras:

![La recta de la velocidad, rellena por debajo con 4, 10 y 40 tiras. Suman 58,8, 70,6 y 76,4 centímetros](imagenes/C1.2_tiras.png)

Cada tira tiene un **ancho**, que es un ratito de tiempo, y un **alto**, que es una velocidad. Alguien ha calculado lo que ocupan todas juntas. Con 4 tiras quedan huecos y suman 58,8. Con 10, 70,6. Con 40, 76,4.

¿Y cuánto había caído el cubo en 0,4 segundos? Lo mediste en P1.1: de 100 a 21 centímetros. **79**.

Cuanto mejor rellenas el dibujo de la **velocidad**, más se acerca lo que ocupa a la **distancia** que ha caído. Eso es rarísimo, si lo piensas. Una superficie, algo que se mide pintando, está diciendo cuánto se ha movido una cosa.

> **¿Por qué el hueco debajo de una gráfica de velocidad es una distancia?**

---

## Parte 2 · Pintar es multiplicar

### 2.1 · El coche

Un coche va a 90 kilómetros por hora durante 2 horas. Recorre 180 kilómetros. Eso lo sabías antes de abrir la carta: 90 × 2.

Ahora dibújalo:

![A la izquierda, un rectángulo de 2 horas de ancho y 90 de alto, que son 180 kilómetros. A la derecha, un triángulo de 1 segundo de ancho y 9,8 de alto, que son 4,9 metros](imagenes/C1.2_rectangulo_y_triangulo.png)

La velocidad no cambia, así que la gráfica es una línea plana. Debajo queda un rectángulo. Su ancho, 2. Su alto, 90. Y el área de un rectángulo es ancho por alto: **la misma multiplicación**.

No hay más misterio. Distancia es velocidad por tiempo. Área es alto por ancho. Si el alto es la velocidad y el ancho es el tiempo, son la misma cuenta, y por eso dan el mismo número.

Las unidades lo confirman, como en C0.2: horas × kilómetros/hora. Las horas se van, y quedan kilómetros.

(Y mira el recibo de la luz. La unidad es el *kilovatio hora*. Kilovatios, que es el ritmo, por horas, que es el tiempo. Pagas por áreas.)

### 2.2 · El triángulo, y el fin de un misterio

El cubo que cae no va siempre igual. Su velocidad es una recta que sube, $9{,}8 \cdot t$. Lo que queda debajo es un **triángulo**. ¿Cuánto ocupa? Es un rectángulo cortado en diagonal: justo la mitad.

- Ancho: el tiempo, $t$.
- Alto: la velocidad que lleva al final, $9{,}8 \cdot t$.
- Mitad del rectángulo:

$$\frac{1}{2} \cdot t \cdot 9{,}8 \cdot t = 4{,}9 \cdot t^2$$

**Ahí está el 4,9.** En C1.1 nos salió de medir, sin saber de dónde venía. Es la **mitad de la gravedad**. Y esa mitad es la de un triángulo.

También puedes contarlo sin dibujo. El cubo empieza parado y va ganando velocidad siempre al mismo ritmo. Así que su velocidad **media** es la mitad de la final. Caer es como ir a la mitad de la velocidad final, todo el rato. Dos caminos, el mismo ½.

*(El «Tu turno 1» es la Luna: gravedad 1,62, un segundo. Dibuja el triángulo en un papel, ponle el ancho y el alto, y acuérdate de la mitad. Salen 81 centímetros. En casa habrían sido casi cinco metros. Por eso los astronautas parecían saltar a cámara lenta.)*

> **El área debajo de la gráfica de velocidad es la distancia recorrida.**

---

## Parte 3 · Cuando la forma no tiene nombre

### 3.1 · Hacer como si no cambiara

Para un rectángulo hay fórmula, y para un triángulo también. Pero la velocidad de un dedo de verdad sube, tiembla, frena y rebota. No hay fórmula para eso. ¿Cómo se mide el área de algo que no tiene nombre?

Igual que alicatas una pared con una ventana torcida: con piezas pequeñas.

1. Partes el tiempo en trocitos.
2. En cada trocito haces **como si** la velocidad no cambiara. Eso ya es un rectángulo, y los rectángulos sabes medirlos.
3. Los sumas todos.

El paso 2 es una mentira. Pero una mentira pequeña: en un ratito muy corto, la velocidad casi no cambia. Cuanto más corto el ratito, más pequeña la mentira.

Eso es una integral. Se escribe:

$$\text{distancia} = \int v \, dt$$

Vamos a quitarle el miedo letra a letra.

- $\int$ es una **ese** estirada. De **suma**. Nada más. Alguien, hace más de trescientos años, escribía la palabra latina *summa* con la ese larga de la época, y se quedó.
- $v \, dt$ es **una tira**: su alto, $v$, por su ancho, un ratito de tiempo, $dt$. Es la misma *d* de *dz/dt*: una diferencia pequeña.

Se lee «la integral de $v$ respecto al tiempo». Y dice, en castellano: **«suma todas las tiras»**.

*(El «Tu turno 2» es una línea. `inicios` es la lista de los tiempos en que empieza cada tira; `v(inicios)` da todos los altos de golpe. Altos por ancho, y a sumar. La función `v` entra prestada, sin paréntesis. Y si te extraña `90 + 0 * t`: es la manera de contestar «90» por cada tiempo de la lista, y no una sola vez.)*

Con el coche a 90 bastan 4 tiras, porque no hay huecos. Con el cubo, más tiras, más cerca: 0,588, 0,706, 0,776, 0,783… hacia 0,784. Es el **límite** de C1.1. No hace falta llegar para saber adónde va.

### 3.2 · ¿Cuánto falta? Los huecos se pueden apilar

El cuaderno te dice que con más tiras falla menos. ¿**Cuánto** menos? Se puede saber sin ordenador, y es uno de los dibujos que más me gustan:

![A la izquierda, cuatro tiras y cuatro huecos triangulares de colores entre las tiras y la recta. A la derecha, los cuatro huecos apilados dentro de una sola tira: ocupan exactamente la mitad](imagenes/C1.2_los_huecos.png)

Cada tira deja un hueco triangular. Son todos iguales. Córtalos con las tijeras y apílalos a la derecha, en una sola columna. Encajan uno encima de otro, y la columna llega exactamente hasta la velocidad final. Y como cada uno es medio rectángulo, entre todos llenan **la mitad de la última tira**.

> lo que falta = la mitad de una tira que llega hasta la velocidad final

Con 4 tiras: ½ × 0,1 × 3,92 = 19,6 centímetros. Y 58,8 + 19,6 = 78,4. Clavado.

Con diez veces más tiras, la tira es diez veces más fina, y falta diez veces menos. Ahora sabes **cuánto pagas** por ahorrar cuentas.

---

## Parte 4 · Corta, larga y a medias

### 4.1 · ¿Qué alto le pongo?

Mientras dura la tira, la velocidad cambia. Y una tira solo tiene un alto. ¿Cuál? Hay tres candidatos:

![Las mismas cuatro tiras con tres alturas distintas. Con la velocidad del principio quedan huecos, con la del final sobran picos, y con la de en medio lo que falta se compensa con lo que sobra](imagenes/C1.2_corta_larga_y_media.png)

- **La del principio.** Se queda corta: huecos.
- **La del final.** Se pasa: picos.
- **La de en medio.** Le sobra un piquito a un lado y le falta un huequito al otro. Son iguales. Coges el piquito, lo giras y tapa el huequito.

La tercera clava 0,784 con solo cuatro tiras. ¿Te suena la jugada? Es «mirar a los dos lados» de C1.1. Lo que falta aquí sobra allí. Es la misma idea, un piso más arriba.

*(Aquí sale exacta porque la velocidad es una recta. Con una curva sería muy buena, no perfecta.)*

### 4.2 · Dos misterios resueltos

**El de P1.2.** Tus dos líneas usan la velocidad **nueva**, la del final del trocito: picos. Caen una pizca de más. Con el orden cambiado, usan la vieja, la del principio: huecos. Una pizca de menos.

¿Cuánto? Ya lo sabes: media tira. El paso dura 0,002 segundos y la velocidad final es de 4,3 metros por segundo. ½ × 0,002 × 4,3 = 0,0043 metros. Cuatro milímetros por cada lado. La verdad, la de la fórmula, son 5,0 centímetros del suelo. Tu simulador dice 4,6. El otro, 5,5. **La verdad está justo en medio.**

**El de C1.1.** Lo caído entre el tiempo al cuadrado daba 5,00, 4,95, 4,94 y 4,93, y nunca 4,9. Eran los picos de MuJoCo. Al principio de la caída, cuando ha pasado poco tiempo, una pizca de más se nota mucho. Luego se va perdiendo entre lo demás.

### 4.3 · ¿Y por qué MuJoCo escoge una que falla?

Buena pregunta. Para usar la de en medio hay que saber cómo va a cambiar la velocidad **durante** el trocito. En una caída, sí. Pero si a mitad de paso un dedo choca con algo, nadie lo sabe.

Entre las otras dos, la del final tiene una virtud que verás en el tema 1.5, y que vale su peso en oro: cuando hay muelles, **no explota**. La otra, sí. Ya te llevaste un susto con eso en C0.1. A veces, lo que buscas en un método no es que acierte más. Es que falle con buenos modales.

> **Una integral es una suma de tiras. Más finas, más exacta y más cuentas.**

---

## Parte 5 · Ida y vuelta

### 5.1 · Los dos oficios del contador

Del contador de tu casa se pueden sacar dos cosas.

- Si sabes el ritmo a cada momento, **sumando** sabes la lectura.
- Si sabes las lecturas de cada día, **restando** la de hoy menos la de ayer sabes el ritmo.

Una cosa deshace la otra. Son las dos operaciones de hoy:

```text
              derivar:  restar vecinos y dividir entre el tiempo
     posición  ─────────────────────────────────────►  velocidad
               ◄─────────────────────────────────────
              integrar:  multiplicar por el tiempo e ir sumando
```

En NumPy, restar vecinos es `np.diff`. Y para ir sumando hay una orden nueva, **`np.cumsum`**, de *cumulative sum*, suma acumulada. No te da solo el total: te da **cuánto llevas** en cada momento. La lectura del contador, día a día.

```text
 np.cumsum([1, 3, 5, 7])        →   [1, 4, 9, 16]
 np.diff([0, 1, 4, 9, 16])      →   [1, 3, 5, 7]
```

Salúdalos: son los impares y los cuadrados de Galileo, a la ida y a la vuelta.

### 5.2 · Por qué se deshacen

El cuaderno te lo dice y te lo enseña con esos números. Yo quiero que veas que **no puede ser de otra manera**. Subes una escalera. A cada escalón, apuntas la altura:

> 0, 18, 35, 53, 70

Resta vecinos, para saber cuánto mide cada escalón:

> (18 − 0), (35 − 18), (53 − 35), (70 − 53)

Ahora súmalos todos. Mira lo que pasa con el 18: aparece **sumando** en el primero y **restando** en el segundo. Se va. El 35, igual. El 53, igual. Todos los de en medio se matan entre ellos, y solo quedan el último y el primero: 70 − 0.

Claro. Si sumas lo que mide cada escalón, te sale la altura de la escalera. ¿Qué otra cosa iba a salir?

Con escalones finísimos, eso que acabas de leer se llama *teorema fundamental del cálculo*. Con ese nombre no lo reconoce ni su madre.

*(El «Tu turno 3»: un cubo se mueve por una mesa, a la derecha y a la izquierda. Te dan la velocidad de cada segundo y dónde empezó, en el centímetro 10. `np.cumsum`, y no olvides el 10. Verás que acaba donde empezó: las tiras **por debajo de cero** restan.)*

### 5.3 · Lo que se pierde al bajar

¿Y si en ese ejercicio no te hubieran dicho lo del 10? Sabrías que se ha movido 2, luego 4, luego −1, luego −5. Pero no **dónde está**. Dos cubos que hacen lo mismo en las dos puntas de una mesa tienen exactamente las mismas velocidades.

Es la factura de la luz. Con el ritmo de este mes sé cuánto has gastado este mes. Para saber qué número marca la cajita me hace falta una cosa más: **la lectura anterior**.

En C1.1 viste desaparecer el 7 de $x^2 + 5x + 7$ al derivar. Pues aquí se nota la falta. Al bajar de piso, ese dato se tira. Al volver a subir, alguien tiene que devolvértelo. Se llama **punto de partida**, y en los libros, *condición inicial*.

Por eso tu simulador pedía `altura` y `velocidad` para empezar. Y por eso el **estado** de C0.1 tiene dos cosas, la posición y la velocidad. La física te dice la aceleración. Para subir dos pisos hacen falta dos puntos de partida, uno por piso.

> **La derivada olvida dónde empezaste. La integral te lo pregunta.**

---

## Parte 6 · Un respiro

Bajar, restar. Subir, sumar. El área es la distancia. Y al subir hay que saber de dónde sales.

> **Buen sitio para parar.** Lo que viene son dos cosas: una pregunta trampa en la que cae casi todo el mundo, y un dedo que se pierde.

---

## Parte 7 · Acelerar no es ir deprisa

### 7.1 · Los signos

La aceleración es la derivada de la velocidad. O sea, la derivada **de la derivada** de la posición. Los de los robots la escriben con dos puntitos, *z̈*, «zeta dos puntos». MuJoCo, `qacc`.

En la calle, «acelerar» es ir más deprisa. En física es **cambiar de velocidad**, sea para más o para menos. Pisar el freno es acelerar: hacia atrás.

¿Cómo saber si algo que se mueve va a más o a menos? Mira las dos flechas:

| La velocidad va… | La aceleración va… | Qué pasa | Por ejemplo |
|---|---|---|---|
| Hacia arriba | Hacia arriba | Sube cada vez más deprisa | Un cohete al despegar |
| Hacia arriba | Hacia abajo | Sube **frenando** | Una pelota recién lanzada |
| Hacia abajo | Hacia abajo | Baja cada vez más deprisa | El cubo que cae |
| Hacia abajo | Hacia arriba | Baja **frenando** | Un paracaídas al abrirse |

Las dos flechas juntas, cada vez más deprisa. Enfrentadas, frena. El signo menos, él solo, no dice nada. Es el viento cuando vas en bici: no importa si sopla del norte. Importa si te da de cara.

### 7.2 · La pregunta trampa

Lanzas un cubo hacia arriba. Sube, y en lo más alto, durante un instante, está **parado**.

¿Cuánto vale **ahí** su aceleración?

Piénsalo de verdad antes de seguir leyendo.

![Tres gráficas del mismo lanzamiento, con una línea vertical en el instante de la cima. La altura está en lo más alto, la velocidad cruza el cero, y la aceleración sigue en −9,81](imagenes/C1.2_arriba_del_todo.png)

Casi todo el mundo dice «cero». Si está parado, no le pasa nada.

Es **−9,81**. Como siempre. Mira la gráfica de en medio, la de la velocidad. Vale cero en ese punto, sí. Pero **sigue bajando** con la misma cuesta de antes y de después. La aceleración es la cuesta. No el valor.

Y si todavía te chirría, dale la vuelta. Supón que ahí arriba la aceleración fuera cero. Entonces la velocidad dejaría de cambiar. Y como en ese instante es cero, **seguiría siendo cero**. El cubo se quedaría flotando ahí para siempre. Que no se quede es la prueba.

En el cuaderno lo lanzas a 3 metros por segundo, lo paras en la cima y se lo preguntas a MuJoCo. Contesta: velocidad 0,00; aceleración −9,81.

*(El «Tu turno 4»: a 5 metros por segundo hacia arriba, ¿cuándo se para? La velocidad es 5 − 9,81·t. Se para cuando eso vale cero. Es una balanza de C0.3, y es la derivada igual a cero de C1.1: la cima, sin dibujar nada. Con palabras: tienes 5, te quitan 9,81 cada segundo, ¿cuánto te duran?)*

---

## Parte 8 · Perderse y encontrarse

### 8.1 · A ciegas por el pasillo

Cierra los ojos y anda por tu casa contando los pasos. Al principio sabes perfectamente dónde estás. Al cabo de un minuto te das con una puerta.

¿Qué error has cometido? Ninguno grande. Cada paso fue un pelín más corto o más largo de lo que creías. Y los has **sumado**.

El cuaderno se lo hace al índice de la mano. Sube y baja despacio durante 12 segundos. Lleva un sensor de velocidad barato, y barato quiere decir dos cosas: marca siempre **1 grado por segundo de más**, y encima **tiembla**. La mano suma tiras, una cada centésima, para saber en qué ángulo está:

![El ángulo de verdad, en gris, y el calculado sumando la velocidad, en azul. Al principio coinciden. Al cabo de 12 segundos se han separado 10 grados](imagenes/C1.2_deriva.png)

Mira la línea azul. Los movimientos los copia **perfectos**: sube cuando sube, baja cuando baja. Pero se va despegando. Al segundo, falla 0,3 grados. A los doce, 10. A eso se le llama **deriva**, como la de un barco al que empuja una corriente. Cada ola, bien navegada. Y el barco, en otro puerto.

Les pasa a los coches en un túnel largo, cuando pierden el GPS y siguen contando vueltas de rueda.

### 8.2 · La manía y el temblor

El sensor falla de dos maneras, y el cuaderno las suma. A mí me gusta separarlas, porque no se parecen en nada:

![El error acumulado durante doce segundos. Fallar siempre un grado de más es una recta que llega a 12. Temblar son cuarenta caminos grises que se quedan casi siempre entre menos dos y dos](imagenes/C1.2_mania_y_temblor.png)

**La manía**, un grado por segundo de más, siempre hacia el mismo lado. En naranja. Una gota que cae en un cubo: 1 grado, 2, 3… A los 12 segundos, 12.

**El temblor**, unas veces de más y otras de menos. He repetido el paseo cuarenta veces, con cuarenta temblores distintos. En gris. Como los fallos van hacia los dos lados, se van tapando unos a otros. No del todo: es como un borracho que da un paso a la izquierda, otro a la derecha, y al cabo de un rato no está donde empezó. Pero casi.

| Tiempo | La manía | El temblor, de media |
|---|---|---|
| 1 s | 1 grado | 0,25 |
| 4 s | 4 grados | 0,46 |
| 12 s | **12 grados** | 0,8 |

Con cuatro veces más tiempo, la manía hace cuatro veces más daño. El temblor, solo el doble. **En una integral, el error peligroso no es el que más se ve: es el que siempre tira hacia el mismo lado.** Aunque sea pequeño.

(En el paseo del cuaderno salen 10 grados y no 12 porque, por casualidad, el temblor de ese día tiró casi 2 grados al revés.)

### 8.3 · El ojo no se pierde

La cámara es de otra pasta. Con la regla de C0.3, de la fila al ángulo, falla menos de un grado. Y sobre todo: **no arrastra nada**. Cada foto empieza de cero. Si una sale mal, la siguiente no se entera.

Tiene un defecto. Mirar cuesta trabajo, y aquí solo llega una foto cada 0,4 segundos. Entre una y otra, la mano está ciega.

| | Sumar la velocidad | Mirar |
|---|---|---|
| Cada cuánto llega | Cada centésima | Cada 0,4 segundos |
| Movimientos rápidos | Los sigue de maravilla | Se los pierde |
| Al cabo de un rato | Se ha perdido | Igual de bien que al principio |

Una falla justo donde la otra acierta. ¿Y si…?

### 8.4 · Los dos juntos

Vuelve al pasillo. Con los ojos cerrados, contando pasos. Y cada diez pasos los abres un instante, ves dónde estás, y los cierras. ¿Cuánto te puedes perder? Lo de diez pasos. Nunca más.

La mano suma velocidades, como antes. Y cuando llega una foto nueva, una de cada 40 centésimas, **tira lo que llevaba y se fía de lo que ve**.

*(El «Tu turno 5» es esa línea. Hay una columna, `foto_ultima`, con lo que dijo la última foto en cada momento. Solo tienes que decir en qué posición. Lo de `if n % 40 == 0` ya está: «una de cada cuarenta».)*

![Cuatro segundos del paseo. Sumando solo, la línea va separada. Con la última foto solo, va a escalones. Con las dos juntas, sigue a la verdad](imagenes/C1.2_las_dos_juntas.png)

| | Falla, de media |
|---|---|
| Solo sumar la velocidad | 4,6 grados |
| Solo la última foto | 3,5 grados |
| **Las dos juntas** | **0,5 grados** |

No hemos comprado un sensor mejor. Los dos son los mismos trastos de antes. Lo que ha mejorado es **cómo se escuchan**.

> **El cuerpo dice deprisa cómo se mueve. El ojo dice despacio, pero de verdad, dónde está.**

A esto se le llama **fusión de sensores**. Casi todos los robots que se orientan solos hacen algo parecido. Y tú también. En el oído interno tienes unos canales con líquido que notan cómo giras y cómo te aceleras, rapidísimos, y tus ojos los corrigen. Cuando lees un libro en el coche, el oído dice «nos movemos» y el ojo, fijo en la página, dice «estamos quietos». El mareo es, en buena parte, esa discusión.

### 8.5 · Dónde se rompe

He forzado el invento por dos sitios.

**Si el ojo tarda más.** Con una foto cada 0,4 segundos falla 0,5 grados. Cada 2 segundos, 1,2. Cada 8, 2,3. Entre foto y foto, la manía sigue haciendo de las suyas.

**Si el ojo lleva las gafas torcidas.** Le he puesto a la cámara un error fijo de 5 grados, como si alguien le hubiera dado un golpe. Las dos juntas fallan entonces **5,3 grados**, peor que sumar a ciegas. La mano tira lo que llevaba, que no estaba tan mal, y se fía de una mentira. Con toda su confianza, cada 0,4 segundos.

«Fíate del ojo» solo es buen consejo si el ojo es de fiar. Lo sensato sería fiarse **un poco** de cada uno, según lo que suele fallar. Eso se llama *filtro de Kalman*, y es el tema 4.2.

**Y un regalo.** Fíjate en que el ojo puede hacer algo mejor que corregir a la mano: puede **enseñarla**. Compara cuánto se ha desviado la suma en todo el paseo con lo que dicen la primera foto y la última. Sale una deriva de 0,87 grados por segundo. ¡Es la manía del sensor! La de verdad era 1. Nadie se la había dicho. La próxima vez, la mano podría descontarla **con los ojos cerrados**. Un sentido enseñando a otro a conocerse: es el hilo de todo este curso.

### 8.6 · La pareja, completa

Con C1.1 y esta carta ya tienes las dos mitades:

| | Qué le hace a los errores pequeños |
|---|---|
| **Derivar** | Los **agranda**: divide entre un tiempo muy corto |
| **Integrar** | Al temblor lo alisa. A la manía la **arrastra** para siempre |

Una sufre con lo que tiembla. La otra, con lo que se empeña.

---

## Parte 9 · Los tropiezos de siempre

| El tropiezo | Ejemplo | Cómo es |
|---|---|---|
| Velocidad **final** por tiempo | 3,92 × 0,4 = 1,57 m | Eso es el rectángulo entero. El triángulo es la mitad: 0,78 |
| Olvidar el punto de partida | `np.cumsum(v * paso)` a secas | Dice cuánto se ha movido, no dónde está |
| Olvidar el ancho de la tira | `np.cumsum(v)` | Falta multiplicar por lo que dura cada trocito |
| «Parado, luego sin aceleración» | Arriba del todo | Sigue siendo −9,81 |
| «Aceleración negativa es frenar» | | Depende de hacia dónde vaya. Frena si le da de cara |

---

## Parte 10 · Lo que está simplificado

- **La gravedad** se trata como si fuera igual a cualquier altura. A 10 kilómetros, donde vuelan los aviones, es un 0,3 % menor. Para un cubo sobre una mesa, nos vale.
- **El sensor del dedo** es inventado, y su manía es siempre la misma. En los de verdad cambia con el calor y con los años. Por eso no basta con descontarla una vez.
- **El área** la hemos usado sin demostrar que funciona con cualquier curva. Funciona con todas las que verás aquí.
- **«Tirar lo que llevaba»** es una regla bruta. En el 4.2 se hace con más tacto.

---

## Parte 11 · Por dentro: el código

De consulta. Los bloques A a G son los de P1.1.

| Orden | Qué hace |
|---|---|
| `dibujar_tiras(cuantas, hasta)` | Los tres dibujos del principio. `plt.bar` dibuja barras, y `align="edge"` las pega por su borde izquierdo, para que empiecen donde empieza el trocito |
| `pasear_el_dedo(segundos)` | Sube y baja el índice entre 20 y 55 grados cada 4 segundos. Cada centésima apunta cuatro cosas: el tiempo, el ángulo de verdad, la velocidad con sus dos defectos y lo que dijo la última foto |
| `azar.normal(0, 3)` | El temblor: un número al azar que suele caer cerca de 0. El 3 dice cuánto se aparta. Es el tema 2.5 |
| `inicios + parte * ancho` | Dónde se mira la velocidad: al principio (0), al final (1) o en medio (0,5) |
| `sensor * 0.01` | Una tira: velocidad por una centésima |
| `juntando[-1]` | Lo último que creía. De ahí parte la suma siguiente |

El corrector del último ejercicio mira solo el final: la última foto, más lo sumado desde entonces.

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Integral, $\int$ | Una suma de muchísimas tiras finísimas. El contador de la luz |
| Área bajo la curva | Lo que hay entre la gráfica y el eje. Por debajo de cero, resta |
| `np.cumsum` | Cuánto se lleva en cada momento |
| Punto de partida, o condición inicial | La lectura anterior. Sin ella no se puede subir |
| *z̈*, `qacc` | La aceleración: la derivada de la derivada |
| Deriva | Lo que se acumula cuando una medida falla siempre hacia el mismo lado |
| Fusión de sensores | Escuchar a varios que fallan distinto, y acertar más que ninguno |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y rellenar un triángulo | Recuadro y Parte 1 |
| 3. El área es la distancia | Parte 2 |
| 4. Tiras | Partes 3 y 4 |
| 5. Ida y vuelta | Partes 5 y 6 |
| 6. La aceleración, con sus signos | Parte 7 |
| 7. Perderse y encontrarse | Parte 8 |
| 8 y 9. Errores típicos y simplificado | Partes 9 y 10 |
| 10 y 11. Por dentro y palabras | Partes 11 y 12 |

Una hora y tres cuartos. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: alguien que anda por un pasillo con los ojos cerrados, contando pasos, y cada diez los abre un segundo. No necesita ver siempre. Solo lo bastante para no perderse.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Ya sabes **cómo** se mueven las cosas cuando algo las acelera. Falta el **qué**. En P1.3 entra la fuerza. Y con ella, una pregunta que parece tonta: si empujas igual un cubo ligero y uno pesado, ¿por qué no te hacen el mismo caso? Si te has atascado en algún sitio, dime la frase. Y si ha sido en la ese larga, baja a la entrada, mira el contador un minuto entero, y vuelve.
