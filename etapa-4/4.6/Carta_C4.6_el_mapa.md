# Carta del cuaderno C4.6

## El mapa en la servilleta

*Para leer antes de abrir `C4.6_el_mapa.ipynb`. Va después de la carta de P4.6. Con él terminas la etapa 4.*

---

Querido nieto:

Cuando alguien viene por primera vez a casa, tu abuela le dibuja un mapa en una servilleta.

Es un desastre de mapa. Una raya para la carretera, recta, cuando la carretera es una culebra. Una fuente enorme, más grande que la iglesia. Una curva con una cruz. Al lado de la cruz pone: *perro*. Y una flecha: *a la izquierda cuando ladre*. No hay distancias. No hay norte. Falta medio pueblo.

En cuarenta años no se ha perdido **nadie**.

Un topógrafo se echaría a llorar. Pero ese mapa contesta, sin sobrarle ni faltarle nada, a la única pregunta que le hacen: *¿qué hago ahora?* Todo lo que no cambia la respuesta lo ha dejado fuera. No por pereza. Porque **estorba**.

En P4.6 una red metió una foto de 3.072 puntos en dos números, y con ellos adivinó el tacto. Dibujó una servilleta. Hoy verás las tres ideas que hay detrás. Cómo se convierte un número en una **probabilidad**. Cómo se mide una **sorpresa**. Y qué hace bueno a un **resumen**: cuántos números, qué guarda y, sobre todo, qué tira.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P4.6:** los ojos resumen, imaginar contesta, y en medio hay un cuello de dos números.
>
> **De P3.5:** una neurona multiplica cada entrada por su peso, lo suma todo y añade un número. Puede salirle cualquier cosa.
>
> **De C2.5:** una moneda sale cara 5 de cada 10 veces. Probabilidad, 0,5.

---

## Parte 1 · De un número cualquiera a una probabilidad

### 1.1 · Aplastar

La última neurona de la red puede sacar −7, 0 o 23. Lo que le salga de sus sumas. Y a nosotros nos hace falta una probabilidad, que va de 0 a 1. No se puede decir «lloverá con probabilidad 23».

Hay que **aplastar**. Que lo muy grande se quede pegado a 1, lo muy negativo, pegado a 0, y lo del medio, en medio. Hay una curva que lo hace. Se llama **sigmoide**, que quiere decir «con forma de S»:

$$p = \frac{1}{1 + e^{-x}}$$

No te asustes de la *e*. Es un número fijo, 2,718…, como π es 3,14. Y `e⁻ˣ` quiere decir *uno, dividido entre e, tantas veces como diga x*. Solo importan tres casos:

| x | e⁻ˣ | 1 / (1 + eso) |
|---|---|---|
| Muy grande | Casi 0: lo has dividido un montón de veces | 1 / 1, casi **1** |
| 0 | 1: no lo has dividido ninguna | 1 / 2, justo la **mitad** |
| Muy negativo | Enorme: al ir al revés, multiplicas | 1 entre algo enorme, casi **0** |

Una a mano. Con x = 1: 1 entre 2,718 es 0,368. Más 1, 1,368. Uno entre eso, **0,731**. Un 73,1 %.

![Una curva en forma de S. A la izquierda va pegada a cero, sube por el centro y se pega a cien. Marcados, 1,8 por ciento en menos 4, 26,9 en menos 1, 73,1 en 1 y 98,2 en 4](imagenes/C4.6_aplastar.png)

*(El «Tu turno 1» es esa fórmula. En Python, `e⁻ˣ` se escribe `np.exp(-x)`. Los paréntesis de abajo son lo único peligroso.)*

Fíjate en la cuesta. En el centro, un empujoncito cambia mucho: de 0 a 1 has pasado del 50 al 73. En las puntas, no cambia casi nada: de 3 a 4, del 95 al 98. Quien ya está muy seguro cuesta mucho de mover. Con la gente es igual.

### 1.2 · ¿Es de fiar?

La red dice «84 %». ¿Y qué? ¿Cómo sabes si ese 84 vale algo?

Pues como al hombre del tiempo. Junta **todos** los días en que dijo «70 % de lluvia». ¿Llovió en 70 de cada 100? Entonces cuando dice 70, quiere decir 70. Está **calibrado**. Fíjate en que no se le puede juzgar por un día. Si dijo 70 y no llovió, no se ha equivocado. Se equivoca si le pasa demasiadas veces.

Al preparar P4.6 le hicieron esa cuenta a la red, con 6.000 preguntas. Yo la he repetido con la mía:

| Cuando decía, más o menos… | …ocurría, en el cuaderno | …y en la mía |
|---|---|---|
| 0 % | 1 de cada 100 | 1 |
| 15 % | 9 | 9 |
| 50 % | 40 | 57 |
| 84 % | 94 | 96 |
| 99 % | 100 | 100 |

No está mal. Cuando duda, es más **prudente** de lo que debería: dice 84, y pasa 95. Dice 15, y pasa 9. (La fila del medio baila porque hay poquísimos casos, un centenar. No te fíes de ella.)

---

## Parte 2 · Medir una sorpresa

### 2.1 · Contar monedas

En P4.6 medimos la sorpresa restando. Hay una manera mejor. Piensa en monedas.

- Tiras una, y sale cara. No es para llamar a nadie. A esa sorpresa la llamamos **1 bit**.
- Dos seguidas. Pasa 1 de cada 4 veces. Son **2 bits**.
- Tres seguidas, 1 de cada 8. **3 bits**.
- Diez seguidas, 1 de cada 1.024. **10 bits**. Ahí ya miras la moneda.

¿Ves la regla? La sorpresa es *cuántas caras seguidas harían falta para algo igual de raro*. Y contar cuántas veces hay que multiplicar por 2 para llegar a un número tiene nombre. Se llama **logaritmo en base 2**. El de 8 es 3, porque 2 × 2 × 2 = 8.

$$\text{sorpresa} = -\log_2(p)$$

(¿Y ese menos? Las probabilidades son menores que 1. El logaritmo de 1/8 es −3. El menos solo lo pone derecho.)

La `p` tiene su aquel. Es la probabilidad que le dabas **a lo que ha pasado**. Si dijiste «70 % de lluvia» y llueve, p es 0,7. Si no llueve, es **0,3**.

*(El «Tu turno 2» es la fórmula, con su menos delante. Las pruebas son 0,5, 0,25 y 0,125: una, dos y tres monedas.)*

### 2.2 · ¿Y por qué monedas, y no restar?

Por dos cosas. La primera es que se **suman** bien. Dos cosas raras a la vez, cada una por su lado: las probabilidades se multiplican, 1/2 × 1/2 = 1/4. Pero las sorpresas se suman: 1 bit y 1 bit, 2 bits. Es lo que uno espera de los sustos.

La segunda está en esta tabla:

| Le dabas a lo que ha pasado | En bits | Restando |
|---|---|---|
| 99 % | 0,01 | 0,01 |
| 90 % | 0,15 | 0,1 |
| 50 % | 1 | 0,5 |
| 10 % | 3,3 | 0,9 |
| 1 % | 6,6 | 0,99 |
| 0,01 % | **13,3** | **1,00** |

![Dos curvas. La naranja, en bits, se dispara hacia arriba cuando la probabilidad se acerca a cero. La gris, restando, no pasa de uno](imagenes/C4.6_la_sorpresa_en_bits.png)

Las dos últimas filas. Uno dijo «no va a pasar, estoy al 99 %», y pasó. Otro dijo «no va a pasar, estoy al 99,99 %», y pasó. Restando, los dos se han equivocado casi lo mismo: 0,99 y 1,00. ¿Te parece justo? El segundo estaba **cien veces** más seguro. En bits, paga el doble.

¿Y el que dijo «es imposible», cero, y pasó? Su sorpresa es **infinita**. No hay castigo bastante grande.

> **Nunca digas 0 %, ni 100 %.**

### 2.3 · El hombre del tiempo

Aquí viene lo que me gusta de verdad. En un pueblo llueve 7 de cada 10 días. Hay tres hombres del tiempo. Cada mañana dicen lo mismo, y a cada uno se le cuentan los bits de sorpresa. ¿Quién se lleva menos, a la larga?

- El **prudente** dice 50 %. Así no se moja nunca.
- El **honrado** dice 70 %. Lo que hay.
- El **exagerado** dice 99 %. Total, casi siempre llueve.

A mano, el honrado. Siete días de cada diez llueve, y se sorprende 0,51 bits. Los otros tres, no llueve, y se sorprende 1,74:

```text
     0,7 × 0,51   +   0,3 × 1,74    =    0,36  +  0,52    =    0,88 bits al día
```

![Una curva en forma de cuenco muy abierto. El prudente está en 50 con un bit. El honrado, en 70, en el fondo. El exagerado, en 99, muy arriba](imagenes/C4.6_el_hombre_del_tiempo.png)

| Prudente | Honrado | Exagerado |
|---|---|---|
| 1,00 | **0,88** | 2,00 |

El exagerado acierta 7 de cada 10 días casi sin sorpresa. Y los otros tres se lleva un tortazo de 6,6 bits que le arruina la semana.

Pero mira **dónde** está el fondo del cuenco. En el 70. Justo en la verdad. Da igual qué tiempo haga en el pueblo: el fondo cae siempre en lo que de verdad pasa. Eso quiere decir que, con esta nota, hacer trampas no sirve. Ni quedarse corto, ni venirse arriba. **La única manera de sacar la mejor nota es decir lo que de verdad piensas.**

Por eso casi todas las redes que contestan con probabilidades se entrenan para sorprenderse lo menos posible, contando así. También los programas que escriben textos: adivinan la palabra siguiente, y aprenden de cada sorpresa. Esa sorpresa media se llama **entropía cruzada**. Verás el nombre en todas partes, y ya sabes lo que es: bits de susto al día.

(¿Y por qué en P4.6 usaron la resta al cuadrado? El cuaderno lo dice claro: porque ya la conocías, y porque lo midieron, y con tan pocos intentos las dos daban casi lo mismo.)

---

## Parte 3 · Un respiro

> **Buen sitio para parar.** La sigmoide aplasta cualquier número hasta hacerlo probabilidad. La sorpresa se cuenta en monedas. Y con esa cuenta, lo que más renta es ser sincero.
>
> Ahora, la servilleta.

---

## Parte 4 · Un cuadrado en un hilo

### 4.1 · Como ara el buey

La pelota se movía en dos direcciones, y con dos números bastaba. Con **uno**, la red fallaba más, pero se las arreglaba. ¿Cómo se mete un cuadrado en un hilo?

Como aran los bueyes. Llegan al final del campo, dan la vuelta, y hacen el surco siguiente al revés. Ida, vuelta, ida, vuelta. Un solo surco larguísimo, y el campo entero arado. Para decirle a alguien en qué punto del campo estás, le basta **un** número: cuántos pasos lleva el buey.

![Una línea que va y viene en ocho filas. Encima, cuatrocientos puntos coloreados según su número en el hilo, del morado abajo al amarillo arriba](imagenes/C4.6_un_cuadrado_en_un_hilo.png)

*(En el «Tu turno 3», el hilo son 2.000 puntos en orden. Para resumir un sitio, buscas el punto del hilo más cercano, y te quedas con **su puesto**. Es la misma línea que la de la vecina en P4.6. Con `(0,6, 0,6)` y tres puntos en `(0, 0)`, `(0,5, 0,5)` y `(1, 1)`, el más cercano es el del medio: puesto 1.)*

Caber, cabe. ¿Y qué se rompe? Da un paso **siguiendo el surco**. Tu número cambia en unos **13**. Ahora da un paso hasta el surco **de al lado**. Estás casi igual de cerca, y tu número ha cambiado en **226**. Y si te pilla en la otra punta de la vuelta, en **472**.

Dos matas de trigo que se tocan, y en el hilo están a medio campo una de otra. La red tiene que aprenderse de memoria cada una de esas roturas. Y ahí es donde falla.

### 4.2 · Alaska y Siberia

Es el problema de los mapas del mundo. La Tierra es una pelota, y al aplanarla hay que cortar por algún lado. Por eso Alaska y Siberia, que casi se tocan, salen en las dos puntas del papel. Y por eso tanta gente se cree que están lejísimos.

> **Un buen resumen no solo guarda. Deja cerca lo que se parece.**

---

## Parte 5 · Lo que un buen mapa tira

### 5.1 · La servilleta de tu abuela

Con ocho números, la red de P4.6 apenas mejoraba. Le sobraban. Y con dos, no lo guardaba todo, ni de lejos. No guardaba las baldosas del suelo, ni el brillo, ni la forma de los dedos. ¿Cómo decide qué tira?

Con una sola pregunta, la de la servilleta: ***¿cambia en algo lo que va a pasar?*** La iglesia es enorme, y no sale. El perro es pequeñito, y sale. Porque en el perro hay que girar.

Dicho con precisión: dos situaciones son **la misma** para la mano si, haga el gesto que haga, espera sentir lo mismo.

| Foto | Al cerrar a medias | Al cerrar del todo |
|---|---|---|
| Pelota ante el índice, pulgar abierto | nada | índice |
| Pelota ante el índice, pulgar doblado | nada | índice |
| Pelota ante el anular | nada | anular |
| Pelota **detrás** de la mano | nada | nada |
| Sin pelota | nada | nada |

*(El «Tu turno 4» compara dos de esas filas: que **todas** las diferencias, sin signo, sean menores que un margen. `abs`, comparar, y `.all()`. El margen está porque la red no contesta 0 y 1, sino 0,02 y 0,98.)*

Cinco fotos distintas. Y solo **tres** sitios en el mapa. Las dos primeras son la misma, y las dos últimas, también. Detrás de la mano hay una pelota. Pero **para esta tarea** da lo mismo que si no hubiera nada.

### 5.2 · Se lo he preguntado al mapa

¿De verdad tira, o es una manera de hablar? Quise pillarla tirando algo.

Mi primera idea fue el **pulgar**. En P4.6 estaba doblado de una manera distinta en cada intento. Intenté adivinar el pulgar con los dos números del mapa, y nada: ni rastro. ¡Lo ha tirado! Ya tenía escrito el párrafo. Y antes de dártelo por bueno fui a mirar la foto que ve la red, la pequeña. **El pulgar no sale.** De sus 3.072 puntos, le tocan 16. No lo había tirado. Es que no lo había visto. (Te lo cuento porque el error es muy bueno: parecía una prueba, y no probaba nada.)

Así que hice las cosas bien. Pinté en una esquina de cada foto una **lucecita**, cada vez con un brillo al azar. Grande, visible, y que no sirve para nada. Entrené una red nueva con esas 1.200 fotos. Y luego intenté adivinar dos cosas, primero con la foto entera, y después solo con los dos números:

| Adivinar… | Con la foto entera fallo en | Con los dos números | A ciegas |
|---|---|---|---|
| el brillo de la luz, de 0 a 255 | 0,1 | **58** | 66 |
| dónde está la pelota, hacia delante | 1 mm | **7 mm** | 18 mm |
| dónde está la pelota, hacia los lados | 2 mm | **9 mm** | 31 mm |

La primera fila. En la foto, la luz está clarísima. En el mapa, adivinarla es **casi** como tirar un dado. La ha visto 1.200 veces, no le ha servido nunca, y no ha dejado más que una sombra.

Y mira la pelota. Eso sí lo guarda. Pero no con milímetros: **a grandes rasgos**. Lo bastante para saber qué dedo, y cuándo. Lo demás también ha ido a la basura.

> **Un mapa interior no es una foto pequeña. Es una lista de lo que importa.**

### 5.3 · Una virtud y un peligro

Virtud, porque aprender con dos números es mucho más fácil que con 3.072.

Peligro, porque lo que hoy tiras quizá mañana haga falta. Si mañana le dices «coge la pelota con el **pulgar**», este mapa no sirve. No es que sea malo. Es que del pulgar no se guardó nada, y de donde no hay no se puede sacar. La servilleta de tu abuela es perfecta para llegar a casa. Con ella no encuentras la farmacia.

Volverá en el 9.5.

---

## Parte 6 · ¿Hay mapas así en la cabeza?

Dos cosas que se saben bien:

- En la corteza del cerebro hay una franja en la que cada trocito siente una parte del cuerpo, y van **en orden**: el índice al lado del corazón, el corazón al lado del anular. Lo que tiene más tacto, como los labios y las yemas, ocupa muchísimo más sitio del que le tocaría por tamaño. Si dibujas una persona con esas proporciones, sale un hombrecillo de manos gigantes y morros enormes. Se llama **homúnculo**. Es una servilleta del cuerpo.
- En los monos hay neuronas que contestan cuando les tocan la mano, y también cuando ven algo **cerca** de ella. Si la mano se mueve, la zona que vigilan **se mueve con ella**.

La red de P4.6 también le reservó un barrio a cada dedo, sin que nadie se lo pidiera. No es que la red sea un cerebro. Es que los dos tienen un problema parecido, y a los dos les sale a cuenta guardar cerca **lo que se siente parecido**.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Creer que 0,9 es «sí» | Una de cada diez veces no lo es | Decidir según lo que cueste equivocarse |
| Probar solo casos fáciles | Parece perfecta | Contar por separado cuando ocurre y cuando no |
| Cuantos más números, mejor | Aprende de memoria, y no ahorra nada | Los justos |
| Leer el mapa como si fuera un plano | Los ejes no significan nada | Mira **quién es vecino de quién** |

El segundo es un traidor. En P4.6, diciendo siempre «no toca», sin mirar siquiera la foto, acertarías 84 de cada 100 yemas. ¡84! Suena de notable, y es no hacer nada. Es el médico que dice «sano» a todo el mundo. Por eso el hito mira las dos cosas por separado.

---

## Parte 8 · Lo que está simplificado

- **«Dos direcciones, dos números»** vale cuando todo cambia suavemente. Si la pelota pudiera además desaparecer, o cambiar de forma, harían falta más.
- **La red no sabe lo que no sabe.** Ante algo distinto de lo que ha vivido, puede contestar «100 %» y equivocarse, como con la pelota más alta. Estar bien calibrada con lo conocido **no la protege de lo nuevo**. El hombre del tiempo del pueblo no sabe nada del tiempo en la Luna, y lo peor es que no lo sabe. Será el tema 5.11.

---

## Parte 9 · Por dentro

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `serpiente(filas)` | Va y viene por el cuadrado: las filas pares, hacia la derecha, y las impares, hacia la izquierda |
| `for … else` | El `else` de un bucle se ejecuta solo si **no** se ha salido con `break`. *Busca un grupo; si no lo has encontrado, haz uno nuevo* |
| `plt.hist(datos, bins=30)` | Reparte los datos en 30 cajones, y dibuja cuántos hay en cada uno |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Sigmoide | La curva que aplasta cualquier número entre 0 y 1 |
| Calibrado | Que cuando dice 70 %, ocurre 70 de cada 100 veces |
| Bit | La sorpresa de una moneda |
| Entropía cruzada | La sorpresa media de una red. La verás con ese nombre en todas partes |
| Dimensión | Cuántas cosas pueden cambiar por separado |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y de un número a una probabilidad | Recuadro y Parte 1 |
| 3. Medir una sorpresa | Partes 2 y 3 |
| 4. ¿Cuántos números hacen falta? | Parte 4 |
| 5. Lo que un buen mapa tira | Parte 5 |
| 6. ¿Hay mapas así en la cabeza? | Parte 6 |
| 7. Errores típicos | Parte 7 |
| 8 a 10. Simplificaciones, por dentro y palabras | Partes 8, 9 y 10 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

---

Y con esto cierras la **etapa 4**. Párate un momento y mírala entera.

Empezó con una mano que tenía ojos, y se conocía, y no sentía nada. Ha estrenado piel y ha pesado una aceituna. Ha aprendido a no asustarse de la casa que cruje. Se ha tocado a sí misma y se ha curado de un golpe. Sabe lo que resbala, y aprieta una manzana justa. Y hoy, antes de tocar, ya sabe lo que va a notar.

Le falta una cosa, y no es pequeña. No **quiere** nada. Tiene un mapa precioso, y no va a ningún sitio.

La imagen para llevarte: una servilleta con una fuente demasiado grande, una curva, una cruz, y una palabra: *perro*.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la etapa 5 la mano tendrá, por primera vez, un **motivo**. Un botón que pulsar, y una nota por cada intento. Nadie le dirá cómo se hace. Solo si lo ha hecho. Empieza en la carta de P5.1. Si hoy algo se te atraganta, serán los logaritmos. No los mires como una tecla de la calculadora. Son una pregunta: *¿cuántas veces tengo que doblar?* Dobla un papel por la mitad, y otra vez, y otra. Ocho capas, tres dobleces. El logaritmo de ocho es tres. Ya está.
