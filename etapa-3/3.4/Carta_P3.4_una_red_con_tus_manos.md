# Carta del cuaderno P3.4

## La regla del carpintero

*Para leer antes de abrir `P3.4_una_red_con_tus_manos.ipynb`. Va después de la carta de C3.3.*

---

Querido nieto:

Mi tío era carpintero, y llevaba en el bolsillo del mono una regla amarilla, de las que se pliegan. Un día le encargaron el pasamanos de una escalera de caracol. Yo pensaba: ¿cómo va a medir *eso*, que es todo curvas, con una regla que es toda recta?

Sacó la regla. La desplegó entera. Y la fue doblando por las articulaciones, clac, clac, hasta que se quedó **tumbada encima de la curva**. No era la curva. Eran trocitos rectos con un codo entre uno y otro. Pero mirabas de lejos, y era la escalera.

«Con más codos, más escalera», me dijo.

No sabía mi tío que me estaba explicando una red neuronal. Y no exagero nada. Hoy vas a construir una. Sin bibliotecas ni cajas cerradas: con multiplicaciones, sumas y un codo. Cuando acabes no te quedará ni una pieza por entender. Eso no lo puede decir casi nadie de los que las usan a diario.

Es la carta más densa de la etapa. Hora y cuarto. Y la parada, al final de la Parte 6, hazla de verdad.

> **Lo que necesitas de antes**
>
> **De P3.3:** la línea. *Mando nuevo = mando − paso × cuesta.* Y que la recta se quedaba atascada, porque el mundo es redondo y ella no se dobla.
>
> **De C3.3:** la culpa de un peso es el **fallo** por la **entrada** que le llegó. Y si un cambio mueve a otro, y ese a otro, se multiplican.
>
> **De P3.2:** entrenar con unos casos y examinar con otros.
>
> **De C1.4:** el dedo gira. Por eso lo que hace la yema es una curva.

---

## Parte 1 · El muro

Vamos a cerrar el índice con **un solo número**, de 0, abierto, a 1, cerrado. Mira solo la yema roja. La raya discontinua marca siempre la misma altura:

![Cinco fotos del dedo índice cerrándose. La yema primero sube un poco por encima de la raya, y después baja mucho](imagenes/P3.4_sube_y_baja.png)

¿Sube o baja? **Las dos cosas.** Primero sube un poco, porque el dedo se levanta hacia el ojo. Después se dobla, y baja muchísimo.

La mano prueba 50 cierres al azar para aprender, y otros 30 que se guardan bajo llave. Y le ponemos la mejor recta que existe:

![Los 50 cierres dibujan una curva que sube un poco y luego cae. La mejor recta la cruza en diagonal, lejos de casi todos los puntos](imagenes/P3.4_la_recta_no_puede.png)

(El eje va al revés, con el 0 arriba, para que se parezca a la foto.)

En los casos nuevos falla **23 píxeles**. Y no es una mala recta. Es la mejor que hay. Puedes entrenarla hasta el día del juicio.

> **¿Qué le falta a una recta para poder seguir una curva?**

---

## Parte 2 · Un codo

### 2.1 · La función más tonta del mundo

Le falta una articulación. Vamos a dársela con una función que da risa de lo simple que es. Si le llega un número positivo, **lo deja pasar**. Si le llega uno negativo, devuelve **cero**:

```text
        entra    −2     −0,5     0     1     3
        sale      0       0      0     1     3
```

Dibújala, y verás el codo: plana hasta el cero, y a partir de ahí, cuesta arriba. En los libros la llaman *ReLU*. Yo la llamo **codo**.

*(El «Tu turno 1» empieza por ella. `np.maximum(z, 0)` compara cada número con el 0 y se queda con el mayor. ¡Maximum, no max! El que va número por número.)*

### 2.2 · La neurona

Y ahora, la neurona. Coge una recta de las de siempre, *peso × x + sesgo*. Y **pásala por el codo**.

Ya está. Eso es una neurona artificial. **Entera.** No hay más dentro.

![Tres neuronas. Dos están calladas hasta 0,3 y luego suben, una más deprisa que la otra. La tercera empieza hablando y se calla en 0,5](imagenes/P3.4_tres_neuronas.png)

Mira tres, para cogerles cariño. La azul y la verde están calladas hasta 0,3, y ahí empiezan a hablar. La verde sube tres veces más deprisa, porque su peso es 3. La naranja va al revés: tiene el peso negativo, así que habla al principio y **se calla** en 0,5.

¿Y por qué el codo de la azul está en 0,3? Porque está donde *peso × x + sesgo* vale cero. *1 × 0,3 − 0,3 = 0.* La de la verde: *3 × 0,3 − 0,9 = 0.* También ahí. El **sesgo** es la rueda que mueve el codo de sitio.

¿Y por qué «neurona»? Una de verdad recibe señales de otras. Unas la animan, otras la frenan, y si la suma no llega a un mínimo, se calla. Eso es lo que imita el codo. El parecido se acaba ahí, y no conviene estirarlo.

> **Neurona: multiplicar, sumar y doblar.**

---

## Parte 3 · Montar una red con las manos

Una neurona sola es un codo. **Sumando** varias, cada una con su codo en un sitio, tienes la regla de mi tío.

El cuaderno te da una recta para empezar, *86 − 90 · x*. Acierta en el primer trocito, donde la yema sube, y luego se va por los cerros. Hay que añadirle **dos codos**. Cada codo necesita dos números: **dónde** se dobla, y **cuánto** cambia la inclinación a partir de ahí.

Mira lo que pasa si no aciertas con el sitio:

![A la izquierda, la recta sin codos, que se escapa hacia arriba. En medio, un codo demasiado pronto: baja antes de tiempo. A la derecha, demasiado tarde: cuando se dobla ya está fuera de la curva](imagenes/P3.4_poner_un_codo.png)

Sin codos, se escapa. Con el codo demasiado pronto, baja cuando la yema todavía subía. Demasiado tarde, y cuando quiere doblarse ya está en la luna.

*(El «Tu turno 2» es colocar los dos. No hay fórmula: hay ojo. Busca en la nube por dónde deja de subir la yema y empieza a caer deprisa: ahí va el primero, con un cambio **grande y positivo**, porque las filas crecen hacia abajo. Luego busca por dónde se frena la caída: ahí el segundo, **negativo**. El tamaño del cambio es la diferencia entre la inclinación que traías y la que quieres a partir de ahí. Prueba, mira y corrige, hasta bajar de 10 píxeles.)*

Cuando lo consigas, párate un segundo. Has diseñado una red neuronal de **dos neuronas**, a mano. Y le gana por goleada a la mejor recta del mundo.

Ahora imagina hacerlo con mil neuronas y cuatro entradas. Hace falta que se ajuste **sola**.

---

## Parte 4 · La red entera

### 4.1 · Doce

Le damos **doce** neuronas, y que ella decida dónde poner cada codo. Los datos hacen este camino:

```text
                 ┌── neurona 1 ──┐
                 ├── neurona 2 ──┤
   cierre  ───►  ├── neurona 3 ──┤  ───►  suma  ───►  fila de la yema
                 │      ...      │
                 └── neurona 12 ─┘
           pesos w                pesos v
           sesgos b               sesgo c
```

- Cada neurona tiene su peso **w** y su sesgo **b**. Entre los dos deciden **dónde** está su codo.
- A la salida, cada una se multiplica por un peso **v**: **cuánto caso** se le hace. Se suman todas, más un sesgo **c**.

Doce *w*, doce *b*, doce *v* y un *c*. **37 mandos.** A las doce de en medio las llaman **capa oculta**. Suena a novela de espías. Solo quiere decir que nadie de fuera ve lo que dicen.

### 4.2 · Hacia delante

Vamos a hacer el recorrido a mano con la red de prueba del cuaderno, que tiene **dos** neuronas. La primera con *w = 1, b = 0*. La segunda con *w = −1, b = 1*. A la primera se le hace caso 10; a la segunda, 100. Y *c = 5*. Entra un 2:

| | Neurona 1 | Neurona 2 |
|---|---|---|
| Le llega, *z = w·x + b* | 1 × 2 + 0 = **2** | −1 × 2 + 1 = **−1** |
| Dice, *s = codo(z)* | **2** | **0**. Se calla |
| Se le hace caso | × 10 = 20 | × 100 = 0 |

```text
   salida   =   20  +  0  +  5   =   25
```

Fíjate en la segunda. Tiene un peso enorme, 100. Y no pinta nada, porque **se ha callado**. Con otra entrada hablará ella, y a lo mejor se calla la primera.

*(El «Tu turno 3» son dos líneas: pasar `z` por el codo, y sumar cada columna por su peso. `x[:, None]` pone los cierres de pie, en una columna, para que la tabla salga con una fila por cierre y una columna por neurona.)*

Dos rectas con un codo en medio. No hay más. Las redes famosas hacen esto muchas veces seguidas, con tablas muchísimo más grandes.

---

## Parte 5 · Empezar diciendo tonterías

Al principio los mandos se ponen **al azar**. Así la red dice tonterías, pero cada neurona dice una tontería **distinta**.

Parece un detalle. ¿No sería más ordenado empezar con todas iguales? Lo he probado: doce neuronas, las doce con los mismos números. Y la he entrenado igual. Después de tres mil pasos, las doce **siguen siendo idénticas**, hasta el último decimal. Reciben la misma culpa, dan el mismo paso, y siguen iguales para siempre. Doce neuronas que valen por **una**. Falla 4,8 píxeles, en vez de 1.

Y con todos los mandos a **cero** es peor todavía: 71 píxeles. Ninguna habla. A ninguna se le hace caso. Nadie tiene la culpa de nada, y nadie aprende.

Para repartirse el trabajo hace falta ser distintos. Vale para las neuronas y para las familias.

---

## Parte 6 · Un respiro, y va en serio

> **Buen sitio para parar.** Una recta con un codo es una neurona. Varias, sumadas, son una regla de carpintero. Y empiezan distintas, diciendo tonterías.
>
> Lo que viene es lo más importante de la etapa. No es difícil, pero hay que ir con la cabeza fresca. Cierra esto y vete a dar una vuelta.

---

## Parte 7 · Repartir la culpa

### 7.1 · Una queja en el restaurante

La red ha fallado por 30 píxeles. Hay 37 mandos. **¿Quién ha sido?**

Un cliente devuelve el plato: demasiado salado. La queja llega al **jefe de cocina**. ¿Qué hace? No echa a todo el mundo. Pregunta a cada cocinero **qué puso en ese plato**, y cuánto. Al que hizo la salsa, que era medio plato, le toca mucha culpa. Al que puso una hoja de perejil, casi ninguna. Y al que **ese día no tocó el plato**, ninguna, por muy mal que cocine.

Y el de la salsa, a su vez, va a la despensa: «¿qué me diste?».

La queja viaja **hacia atrás**. Del cliente al jefe, del jefe a los cocineros, de los cocineros a la despensa. Y cada uno se queda con su parte.

### 7.2 · Cuatro pasos

```text
   x  ───(w, b)───►  neurona  ───(v)───►  salida  ───►  fallo

      ◄──── 4 ────             ◄── 2 y 3 ──        ◄── 1 ──
```

**Paso 1. La culpa de la salida.** 2 × fallo. Lo de siempre.

**Paso 2. La culpa de cada `v`.** La culpa de la salida, por la entrada que le llegó. ¿Y qué le llegó a *v*? Lo que dijo su neurona, *s*. Es la frase de C3.3, sin cambiar una letra.

**Paso 3. La culpa de cada neurona.** La culpa de la salida, por su *v*. De sentido común: cuanto más caso te hacen, más responsable eres. Y si estaba **callada**, cero. El que no tocó el plato. En código, eso es multiplicar por `(z > 0)`, que vale 1 si habló y 0 si calló.

**Paso 4. La culpa de cada `w`.** La culpa de su neurona, por la entrada que le llegó. ¿Y qué le llegó a *w*? La *x*. **Otra vez la misma frase.**

### 7.3 · A mano

Con la red de prueba y el 2 de antes. Dijo 25. Pongamos que la verdad era 20. Se ha pasado por 5:

| Paso | Neurona 1 | Neurona 2 |
|---|---|---|
| 1. Culpa de la salida | 2 × 5 = **10** | |
| 2. Culpa de *v*: por lo que dijo | 10 × 2 = **20** | 10 × 0 = **0** |
| 3. Culpa de la neurona: por *v*, y si habló | 10 × 10 × 1 = **100** | 10 × 100 × **0** = **0** |
| 4. Culpa de *w*: por la entrada | 100 × 2 = **200** | 0 × 2 = **0** |

La segunda se libra entera. Y eso que tiene el peso más grande de la red. Estaba callada, y ese día no tocó el plato.

Eso es la **retropropagación**. En inglés, *backpropagation*. El algoritmo que ha hecho posible toda la inteligencia artificial de hoy son **tres multiplicaciones**, hechas en el orden bueno.

*(El «Tu turno 4» son los pasos 2, 3 y 4. Tres líneas. El 1 y las medias del final ya vienen. Hazlas mirando la tabla de aquí arriba, y no te saltes el `(z > 0)`.)*

> **La culpa viaja hacia atrás, y cada uno se queda la parte que le corresponde: lo que le hicieron caso, por lo que dijo.**

### 7.4 · No te fíes

El cuaderno trae otra función, `a_tientas`, que calcula las mismas culpas con la bota: toca cada mando un pelín a cada lado y mira. Es lentísima, y no se equivoca. Si las dos listas coinciden, tu retropropagación está bien.

¿Hace falta comprobarlo? Más que en ningún otro sitio. Porque aquí hay un fallo traicionero. Si se te olvida el `(z > 0)`, la red… **aprende de todas formas**. Peor, pero aprende. Lo he probado con ocho semillas:

| | Falla (la típica de ocho) |
|---|---|
| Con el `(z > 0)` | 1,7 píxeles |
| Sin él | 2,8 |

Nada en rojo. Ninguna explosión. Solo una red un poco más torpe de lo que debería, y tú pensando que hacen falta más datos. **Los fallos que no gritan son los peores.**

---

## Parte 8 · Que aprenda

El entrenamiento es el de P3.3, sin tocar una coma. Calcular las culpas, dar un paso, repetir. Entrada y salida, **en desviaciones**. Tres mil veces.

![La red al empezar, a los 20, a los 100 y a los 3000 pasos. Los puntos amarillos son sus codos, que se van colocando sobre la curva](imagenes/P3.4_se_colocan_solos.png)

**Mira los puntos amarillos.** Son los codos de las neuronas. Al principio están en cualquier sitio, y la red dibuja un disparate. A los 20 pasos ya cae. A los 100 ha encontrado la joroba. Y al final están donde hacen falta: **donde la curva se dobla**.

Tú pusiste dos, con tus ojos. Ella ha puesto los suyos. Y nadie le ha dicho que había una curva.

En los 30 cierres que no ha visto falla **1,0 píxeles**. La recta, 23,1.

El cuaderno lo prueba después con el dedo de verdad. Una raya blanca, lo que predice la red. Una naranja, lo que predice la recta. La blanca no se despega de la yema, ni cuando sube ni cuando baja. La naranja va a su aire.

**Y lo que no ve.** La red predice una fila, y nada más. Si el dedo chocara con algo a medio camino, seguiría dibujando su raya donde siempre. Ha aprendido cómo se mueve el dedo **en el aire**.

---

## Parte 9 · La mente del robot

Por primera vez hay una red dentro. Las preguntas se ponen interesantes.

**1. ¿Qué percibe, y qué se le escapa?** Un solo número: lo que se cierra el dedo. Ni la columna, ni los demás dedos.

**2. ¿Qué cree sobre su cuerpo y su entorno?** Que la yema recorre una curva, y la ha dibujado con trozos rectos. Donde no ha vivido, prolonga el último trozo tan tranquila. En la *prueba 1* se le pide un cierre de 1,1: predice la fila 276, y es la 260. La curva se frenaba, y su regla no tenía más codos por ese lado.

**3. ¿Cómo decide?** Cada neurona mira la entrada, y habla o se calla. La respuesta es la suma de las que hablan. Con el dedo abierto hablan unas. Con el dedo cerrado, otras.

**4. ¿Qué ha cambiado dentro al aprender?** Los codos se han mudado. Y ahora lo más raro, la *prueba 2*. Se entrena otra red, igual, pero empezando con otras tonterías. Las dos **hacen lo mismo**: se separan 1,1 píxeles de media. Y por dentro no se parecen en nada. Los tres primeros pesos de una: 0,2, −0,2 y 0,9. De la otra: 0,5, 1,0 y 0,5.

¿Te acuerdas de la recta de P3.3, que empezara donde empezara acababa en los mismos números? Se acabó. **No hay una manera única de saber algo.** Tú y yo sabemos montar en bici, y si nos abrieran la cabeza no encontrarían lo mismo. Por eso mirar un peso suelto casi nunca dice nada. Para entender una red hay que **hacerle pruebas**. Como la 3:

![Cuánto empeora la red al apagar cada neurona. Seis importan, sobre todo la 7, la 8 y la 10. Las otras seis no se notan](imagenes/P3.4_apagar_neuronas.png)

Se apagan las neuronas de una en una, y se mira cuánto empeora. Quitar la 10 cuesta 50 píxeles. Quitar la 1, la 2 o la 4… **nada**. Seis de las doce se pueden echar y no se entera nadie.

**5. ¿Qué ayuda necesita ahora?** Más entradas: los cuatro motores, y no uno solo que los mueva a la vez. Eso son muchos más mandos, y escribir las culpas a mano se vuelve pesado. Para eso existe PyTorch. Es el 3.5.

---

## Parte 10 · Dónde está hoy el aprendizaje

Ni una línea de este cuaderno habla de dedos. `hacia_delante` y `hacia_atras` no saben si predicen una yema o el precio del pan. Lo que la red sabe del dedo está en **37 números que se han colocado solos**.

**¿Y un bebé?** Al nacer hay muchísimas conexiones en el cerebro. Con la experiencia, unas se refuerzan y otras se pierden. También aquí unas neuronas acaban siendo importantísimas, y otras no sirven para nada.

**Dónde falla la comparación.** Un cerebro no manda la culpa hacia atrás por los mismos cables. Que se sepa, no hay ningún mecanismo biológico que haga exactamente esto. Cómo se las arregla es una de las grandes preguntas abiertas. Y a él no le hacen falta tres mil repeticiones de cada cosa.

---

## Parte 11 · El hito

**La red aprende una curva que la recta no puede.**

Con los **cuatro dedos**, que hacen curvas distintas. Para cada uno, 50 cierres, una red desde cero, y 30 cierres nuevos en vivo. Pide:

1. Que tus culpas coincidan con las medidas a tientas, en los 37 mandos de una red cualquiera.
2. Que la red falle menos de **5 píxeles** en cada dedo, y menos de la **mitad** que la mejor recta.

| Dedo | La red falla | La mejor recta |
|---|---|---|
| índice | 1,2 | 27,2 |
| corazón | 1,9 | 21,2 |
| anular | 1,7 | 23,2 |
| pulgar | 0,9 | 6,8 |

| Línea | Cómo leerla |
|---|---|
| `x[:, None] * w + b` | `x` puesto de pie, por cada peso: sale una tabla de ejemplos por neuronas |
| `zip(red, culpas)` | Una cremallera: recorre las dos listas a la vez, cada grupo de mandos con su culpa |
| `red = [un_paso(m, c, paso) for …]` | Un paso para los cuatro grupos |
| `np.atleast_1d(…)` | Si le das un número suelto, lo mete en una tabla de uno |

---

## Parte 12 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P3.3.

| Orden | Qué hace |
|---|---|
| `cerrar(dedo, cuanto)` | Pone el dedo a medio camino entre abierto y cerrado, y hace la foto |
| `probar_cierres(dedo, cierres)` | Lo repite para una lista de cierres y apunta la fila de la yema |
| `fotograma(…)` | Dibuja una gráfica y la convierte en imagen, para hacer el vídeo |
| `lineas(imagen, …)` | Pinta rayas horizontales en la foto |

---

## Parte 13 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Las culpas de `v` coinciden y las de `w` no | Falta el `(z > 0)`, o has usado `s` en vez de `v` en el paso 3 |
| La red se queda en una recta | Muchas neuronas calladas. Prueba otra semilla. Es la avería del 3.11 |
| `operands could not be broadcast` | Falta algún `[:, None]`: una tabla no encaja con otra |
| El error sale `nan` | Paso demasiado grande |

---

## Parte 14 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Neurona artificial | Multiplicar, sumar y doblar |
| ReLU | El codo: deja pasar lo positivo y convierte lo negativo en cero |
| Sesgo, *bias* | El número que se suma. Mueve el codo de sitio |
| Capa oculta | Las neuronas de en medio |
| Retropropagación, *backpropagation* | Repartir la culpa del error hacia atrás, capa a capa. La queja en el restaurante |

La neurona, la capa y el codo se quedan contigo hasta el final del curso. Repartir la culpa hacia atrás lo hará PyTorch desde el 3.5, y tú serás de los que saben qué está haciendo. Apagar neuronas para entender, en el 3.10. Y una red que predice lo que verá, en el 5.11, para imaginar antes de actuar.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y ver el problema | Recuadro y Parte 1 |
| 3. Una neurona es una recta con un codo | Parte 2 |
| 4. Montar una red a mano | Parte 3 |
| 5. La red entera | Partes 4, 5 y 6 |
| 6. Repartir la culpa | Parte 7 |
| 7 y 8. Que aprenda, y lo que ve la mano | Parte 8 |
| 9. La mente del robot | Parte 9 |
| 10. Dónde está el aprendizaje | Parte 10 |
| 11. Hito 3.4 | Parte 11 |
| 12 a 14. Por dentro, problemas y palabras | Partes 12, 13 y 14 |

Dos horas y media. Pártelo sin remordimientos al final del apartado 5. Y si hace falta, en tres días.

La imagen para llevarte: una regla amarilla, tumbada sobre el pasamanos de una escalera de caracol. Clac. Clac. Con más codos, más escalera.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C3.4 abrimos un reloj para ver por qué las culpas se multiplican, y visitamos a unas neuronas que se han muerto y no lo saben. Si hoy algo se te resiste, será la tabla de la Parte 7.3. Cópiala en un papel, cambia el 2 por un 3, y rehazla entera. Son ocho cuentas. El que puede hacer eso con lápiz, entiende las redes.
