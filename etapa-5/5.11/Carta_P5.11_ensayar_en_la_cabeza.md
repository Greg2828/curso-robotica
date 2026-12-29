# Carta del cuaderno P5.11

## El piano de cartón

*Para leer antes de abrir `P5.11_ensayar_en_la_cabeza.ipynb`. Va después de la carta de C5.10. Es la última práctica de la etapa 5.*

---

Querido nieto:

En mi pueblo había un solo piano. Estaba en el casino, tenía dos teclas mudas, y a la hija de Blas, el maestro, le dejaban tocarlo **los sábados, una hora**.

Se llamaba Remedios. Y tocaba que daba gloria. ¿Cómo se puede tocar así con una hora a la semana?

Un día fui a llevarles un recado, y la vi. Estaba sentada a la mesa de la cocina, muy tiesa. Tenía delante un cartón, y en el cartón, **pintado con tinta china**, un teclado entero. Movía los dedos. No sonaba nada. Y ella iba haciendo muecas. De vez en cuando se paraba, arrugaba la nariz, volvía atrás, y lo repetía.

«¿Y cómo sabes que te has equivocado, si no suena?»

«Es que **sí** suena», me dijo.

Un rato después se paró otra vez, y apartó el cartón. «Este trozo no.» ¿Por qué? «Porque no me acuerdo de cómo suena. Y si lo practico aquí, me lo aprendo **mal**.»

Tenía once años, y acababa de explicarme el cuaderno de hoy.

La mano de P5.7 aprovechaba cada intento muchas veces. Pero solo repasaba lo que **había pasado**. Hoy aprende a preguntarse por lo que **podría haber pasado**. Y a hacer lo más difícil: saber cuándo no hacerse caso.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P5.7:** SAC guarda en la memoria lo que vio, lo que hizo, el premio y lo que vio después. Una red puntúa, otra hace, y una copia lenta evita los bandazos.
>
> **De P5.9:** la red que adivina cuántos milímetros se moverá el cubo. Y las tres adivinas que no se ponen de acuerdo.
>
> **De C5.10:** el premio de los centímetros es una subida. Lo que se gana al ir se devuelve al volver.

---

## Parte 1 · El muro

En P5.7, con 800 intentos, la mano llegaba a la marca. Y con una mano de verdad, a tres segundos cada uno, son cuarenta minutos. Está muy bien.

Queremos la mitad.

Pero la mitad de los intentos son la mitad de los recuerdos. Ya los repasa todos, y muchas veces. ¿De dónde van a salir más?

> **¿Se puede aprender de algo que no ha pasado?**

---

## Parte 2 · «¿Y si la meta hubiera estado allí?»

### 2.1 · Un fracaso muy aprovechable

Un recuerdo de verdad. El dedo empujó, y el cubo se fue 6 milímetros a la izquierda. La meta estaba a la derecha. Mal. Premio negativo. A la libreta, como un fracaso.

Pero piénsalo un momento. Si la meta hubiera estado **a la izquierda**, habría sido un acierto. ¿Y habría pasado lo mismo con el cubo? **Exactamente lo mismo.** El cubo no sabe dónde está la meta. La meta no está en la mesa. Está en tu cabeza.

Tirar a la papelera de la derecha y encestar en la de la izquierda es un tiro malísimo. Pero si te lo guardas bien, ya sabes cómo se encesta en la de la izquierda.

Así que de cada recuerdo salen miles, gratis, **cambiando la meta**. Lo único que hay que rehacer es el premio.

### 2.2 · A mano

El cubo estaba en (0, 0), y ahora está en (0, 6). Le ponemos la meta en (0, 20):

```text
faltaban antes      20 mm
faltan después      14 mm
premio              (20 − 14) / 10 = 0,6
```

*(El «Tu turno 1» es esa cuenta, para muchas filas a la vez. `lejos(uno, otro)` ya te da las distancias.)*

Fíjate en qué te has inventado. **Nada.** El movimiento es de verdad: pasó. Solo has cambiado lo que querías. Por eso este ensayo **no puede engañar**. Es Remedios repasando un trozo que se sabe de memoria.

---

## Parte 3 · «¿Y si hubiera movido el dedo hacia el otro lado?»

### 3.1 · Esto ya es otra cosa

Aquí sí que hay que inventarse qué habría hecho el cubo. Nadie movió el dedo hacia el otro lado.

Para eso está la red que adivina, la de P5.9. A una red así se la llama **modelo del mundo**. Contesta a «¿qué pasará si hago esto?», sin hacerlo.

Primero, a practicar un poco de verdad. 128 intentos, casi al azar. De ellos aprenden **tres** adivinas, cada una por su cuenta.

### 3.2 · Un paso con los ojos cerrados

Dónde estarán las dos cosas después. La yema es fácil, porque la mueve ella: donde estaba, más el paso. Si está en −15 y avanza 8, a −7. El cubo lo tiene que preguntar: donde estaba, más lo que diga la adivina. Si estaba en (0, 0) y dice (3, −1), a (3, −1).

*(El «Tu turno 2» es la mitad del cubo.)*

### 3.3 · ¿Y aciertan?

El cuaderno las examina con otros 128 intentos. Cuando el cubo no se mueve, que es la mayoría de las veces, fallan 0,4 milímetros. Aciertan de sobra: no pasa nada, y lo saben. Pero cuando el cubo **se mueve**, se mueve unos 7 milímetros. Y fallan… **7**.

Eso no es imaginar. Eso es adivinar a voleo.

¿Son malas? En parte. Han visto muy pocos empujones. Pero el cubo tampoco ayuda. Piensa en una pastilla de **jabón mojada**. Si la empujas por detrás, va hacia delante. Si la pisas por un borde, sale disparada, y nadie sabe hacia dónde. Con el cubo pasa igual. Moviéndose al azar, el dedo lo pellizca contra la mesa a menudo, y a veces salta varios centímetros de golpe.

Así que la red a ratos sabe, y a ratos no. Lo que nos falta es que **avise**.

---

## Parte 4 · ¿Me puedo fiar?

Un ensayo equivocado es **peor que no ensayar**. La mano practicaría, con todo su empeño, un mundo que no existe. «Me lo aprendo mal.»

Remedios arrugaba la nariz. ¿Cómo se le pone nariz a una red?

Ya lo sabes, de P5.9. Hay tres adivinas. Si las tres dicen lo mismo, seguramente es así. Si cada una dice una cosa, nadie sabe nada. La **duda** es lo que se desvían entre sí. Si dos adivinas dicen (0, 0) y (2, 0), dudan 1,4 milímetros. Si las dos dicen (1, 1), cero.

*(El «Tu turno 3» son dos llamadas: `.std(dim=0)`, y luego `.norm(dim=1)` para juntar los dos números.)*

Y ahora, lo que hay que comprobar siempre antes de fiarse de un aviso. ¿Avisa cuando toca?

![Seis barras. Cuando las adivinas dudan menos de un cuarto de milímetro, fallan casi nada. Según dudan más, fallan más, hasta más de diez milímetros cuando dudan más de cuatro. Encima de cada barra, cuántas situaciones son](imagenes/P5.11_la_escalera_de_la_duda.png)

Mira la escalera. Cuanto más dudan, más fallan. Y lo mejor está en los números de encima. La inmensa mayoría de las situaciones están en los tres primeros escalones, donde se falla poquísimo. Todo lo malo está en unas pocas. Y esas **llevan la bandera puesta**.

La red no ha mejorado nada. No sabe ni una cosa más que antes. Pero ahora sabes tú **cuándo creerla**.

### ¿Avisa siempre?

No. Y es mejor que lo sepas por mí. ¿Te acuerdas del **perrito** de P5.9, aquella adivina que creía que el cubo seguía al dedo cuando se retiraba? Les hice a estas tres la misma pregunta. La yema, 15 milímetros por detrás del cubo, y se mueve hacia atrás. ¿Qué hace el cubo? Nada, claro.

| | Hacia atrás | De lado |
|---|---|---|
| La primera dice | 0,9 mm | 3,2 |
| La segunda | 0,6 | 1,8 |
| La tercera | 0,7 | 3,5 |
| La verdad | 0 | 0 |

Las tres se inventan unos milímetros de lado. Y lo malo es que se inventan **más o menos los mismos**. La duda sale 0,94. Por debajo del milímetro. Sin bandera.

Tres personas que han leído el mismo periódico se equivocan juntas, y muy tranquilas. La duda te avisa de casi todo. No de todo.

> **Imaginar es fácil. Lo que vale es saber cuándo no hacerse caso.**

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** De un recuerdo salen miles cambiando la meta, y eso no puede fallar. También se le puede preguntar a un modelo del mundo qué habría pasado, y eso sí puede fallar. Tres modelos que no se ponen de acuerdo te avisan de cuándo.
>
> Queda montarlo. Y luego, la pregunta de los honrados.

---

## Parte 6 · Montarlo

### 6.1 · Un puñado de recuerdos

Es SAC, con un paso más. Antes de cada repaso, la mitad de los recuerdos se **retocan**:

```text
un puñado de 128 recuerdos de verdad
   64 se quedan como están
   32: «¿y si la meta hubiera estado allí?»             (no puede fallar)
   32: lo mismo, y además «¿y si hubiera hecho otra cosa?»
        … pero solo si las adivinas dudan menos de 1 milímetro
```

¿Qué «otra cosa»? No cualquiera. Lo que la mano haría **ahora**, con lo que sabe hoy. Ensaya sus ideas nuevas en situaciones viejas.

*(El «Tu turno 4» es una comparación. ¿La duda es menor que el tope? Sale una lista de verdaderos y falsos.)*

Y un detalle más. En P5.7, la que puntúa tenía una copia lenta. Hoy la tiene también **la que hace**. Practica la nerviosa, y al examen va la **serena**. Cambia muy poco a poco, así que un mal repaso de última hora no la estropea. Es no estudiar nada la noche antes.

### 6.2 · Lo que pasa

![Aciertos según los intentos de verdad. Con 192 intentos, las cuatro que ensayan andan entre 99 y 135, y las que no, entre 9 y 99. Con 384, unas y otras se acercan, algo por debajo o por encima de 160](imagenes/P5.11_ensayando_y_sin_ensayar.png)

El cuaderno enseña dos de cada clase. Yo crié cuatro. Aciertos de 200, de media:

| Intentos de verdad | 128 | 192 | 256 | 320 | 384 |
|---|---|---|---|---|---|
| Sin ensayar | 36 | 48 | 115 | 141 | 154 |
| Ensayando | 66 | **116** | 140 | 160 | **172** |

¿Dónde está la diferencia? **Al principio.** Con 192 intentos, las que ensayan aciertan más del doble. Con 384 siguen por delante, pero las otras ya les pisan los talones.

Tiene su lógica. Cuando hay pocos recuerdos, cada uno hay que exprimirlo por todos lados. Cuando hay muchos, sobran. A Remedios, el cartón le sirvió sobre todo el primer año.

Los intentos **de verdad** son los mismos. Lo único que cambia son los recuerdos retocados.

---

## Parte 7 · ¿Qué pieza hace el trabajo?

Y ahora, lo de P5.8. Seis semillas, quitando piezas. Aciertos de 200, con **320** intentos de verdad:

| Qué retoca | Seis semillas | Media |
|---|---|---|
| Nada: SAC de P5.7 | 154 · **1** · 156 · 158 · 142 · 143 | 126 |
| Solo la meta | 177 · 178 · 166 · 149 · 172 · 168 | **168** |
| La meta y la acción, sin mirar la duda | 137 · 140 · 169 · 177 · 162 · 173 | 160 |
| La meta y la acción, si la duda es pequeña | 136 · 159 · 174 · 151 · 188 · 184 | 165 |

Hay que leerla con honradez, aunque duela.

**Cambiar la meta** ayuda mucho. Y nunca deja a una mano tirada, como a la segunda de la primera fila.

**Imaginar otra acción** no añade nada que se pueda medir. 165 y 168 es un empate. Tres adivinas, una duda, una bandera. Todo ese trabajo tan bonito. Y aquí, no se nota.

Me quedó una sospecha. ¿Y si la imaginación ayudara **antes**, cuando hay pocos recuerdos, y al llegar a 320 intentos ya diera igual? Lo repetí. Otras seis manos de cada clase, examinadas por el camino:

| Intentos de verdad | 160 | 192 | 256 | 320 |
|---|---|---|---|---|
| Nada | 61 | 66 | 125 | 146 |
| Solo la meta | 99 | 115 | 145 | 166 |
| La meta y la acción, si la duda es pequeña | 97 | 116 | 139 | 158 |

Tampoco. Mira las dos últimas filas: 99 y 97, 115 y 116. Van cogidas del brazo desde el primer día. La sospecha era razonable, y era falsa. Por eso se mide.

(Y mira la primera fila: 146, donde la otra vez salió 126. Son las mismas órdenes y otra suerte. Con seis manos, veinte aciertos arriba o abajo no son noticia. Cincuenta, sí.)

¿Entonces la red que imagina sobra? Aquí, casi. Un cubo sobre una mesa se deja practicar mucho y barato. Un modelo del mundo se gana el sueldo donde probar es caro, o peligroso. Remedios pintó el cartón porque solo tenía **una hora**. Si el piano hubiera estado en su casa, el cartón habría servido para envolver el bocadillo.

Pero la lección buena es otra. El ensayo que **no puede fallar** ha dado casi todo el beneficio. Antes de montar algo complicado, busca qué se puede saber **gratis**.

---

## Parte 8 · Lo que ve la mano

Decidiendo con el ojo sigue empujando bien: 33 de 40.

Y hay una cosa nueva. Por primera vez comparamos la foto que la mano **se esperaba** con la que le llega. En los empujones se equivoca en unos 4 milímetros, cuando el cubo se mueve algo más de 5. Es mejor que nada, y no es para presumir.

Y aquí la duda distingue poco: 3,6 milímetros cuando lo tenía claro, y 4,0 cuando dudaba. ¿No decíamos que avisaba? Avisa de las situaciones **raras**. Y empujando bien, casi no pasa por ninguna. La nariz de Remedios tampoco se arruga con la escala de do.

---

## Parte 9 · La mente del robot

Nunca habíamos podido mirar esto. Lo que la mano **cree que pasará**. Le preguntamos por el mismo empujón, hacia delante, con el dedo en cada sitio alrededor del cubo:

![Tres mapas alrededor del cubo. En el primero, lo que se mueve de verdad: solo detrás, y sobre todo en las esquinas. En el segundo, lo que imagina: detrás, pero borroso, y algo también a los lados y delante. En el tercero, lo que duda: poco detrás, y más a los lados](imagenes/P5.11_lo_que_cree_que_pasara.png)

En negro, donde el dedo no cabe, porque pisaría el cubo.

**De verdad**, el cubo solo se mueve si el dedo está detrás. En las dos esquinas es donde más salta.

**Lo que imagina** es más fuerte justo detrás, que es donde trabaja. Pero a los lados, y delante, también cree que se movería un poco. Y no es cierto. Es una idea del mundo **borrosa**. Sabe que cerca del cubo pasan cosas.

**Lo que duda** es poco detrás, donde ha empujado cientos de veces. Y más donde casi nunca ha estado, sobre todo a un lado.

No sabe lo que pasa allí. Pero **sabe que no lo sabe**. Eso no lo tenía ninguna de sus redes anteriores. Acuérdate de la política de P5.5, con las flechas tan seguras por delante del cubo. Y de la que puntúa, prometiendo ochenta y seis centímetros. Ninguna tartamudeaba. Esta, sí. Y es la primera de la que me fiaría para algo serio.

---

## Parte 10 · Dónde está hoy el aprendizaje

En **cuatro** sitios: la memoria, la que puntúa, la que hace, y las tres que imaginan. Y son dos clases de saber muy distintas. Las de P5.4.

**Qué conviene** depende de la meta. **Qué pasará** no depende de nada que tú quieras. Si mañana le cambias la tarea, lo primero hay que rehacerlo entero. Lo segundo se aprovecha tal cual.

**¿Y un cerebro?** Cuando imaginas que mueves la mano, se activan buena parte de las zonas que la mueven de verdad. Y ensayar mentalmente mejora los movimientos. Menos que practicar de verdad, y más que no hacer nada. Lo que mejor funciona es **mezclar** las dos cosas. Una hora los sábados, y el cartón entre semana.

**Dónde falla la comparación.** Tú puedes imaginar un partido entero. Remedios, una sonata. Nuestra mano solo imagina **un paso**, de 40 milésimas. ¿Por qué no más? Es la pregunta de la carta de C5.11.

---

## Parte 11 · El hito

**La mitad de intentos de verdad que en P5.7.** Allí hacían falta 800 para pasar de 160 aciertos de 200. Una mano nueva, ensayando, tiene que llegar con **384**. Con tres semillas que no has visto, y cuenta la media. Al cuaderno le salieron 181, 148 y 183. Media, 171.

Antes hay tres comprobaciones, y me gustan más que el hito. Que tu premio con otra meta coincida con el de verdad cuando la meta **no** se cambia. Que la duda avise: cuando no se fía, el fallo tiene que ser al menos tres veces mayor, y sale 6,2. Y que **no** avise cuando las tres están de acuerdo.

Es como se prueba una alarma. Que suene cuando hay humo. Y que no suene cuando no lo hay.

| Línea | Cómo leerla |
|---|---|
| `hizo[:32][vale] = haria[vale]` | De los 32 primeros, cambia solo los que tienen `vale` a verdadero |
| `dicen[torch.randint(0, 3, (32,)), torch.arange(32)]` | De cada una de las 32 filas, lo que dice una adivina elegida a suertes |
| `**como` | Recoge los ajustes sueltos que le pases, y se los da a `ensayar` |
| `~claras` | Al revés: verdadero donde era falso |

---

## Parte 12 · Por dentro, y si algo se atasca

| Orden | Qué hace |
|---|---|
| `AprendizSac(semilla)` y `.repasar(...)` | Lo de P5.7, corrigiendo con los recuerdos que le des, sean de verdad o ensayados |
| `Adivinas(3)`, `.dicen(...)` y `.estudiar(memoria)` | Tres modelos del mundo, lo que contestan, y su repaso |
| `desmontar` y `montar` | De los seis números a milímetros, y al revés |

| Qué ves | Qué pasa |
|---|---|
| Ensayando va peor que sin ensayar | Se está fiando de todo. Mira `me_fio` |
| La duda sale siempre cero | Las tres adivinas son la misma. Cada una tiene que nacer y estudiar por su cuenta |
| Tarda mucho | Son 4.000 repasos por mano. En una Raspberry Pi 5, cerca de un minuto |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Modelo del mundo | Una red que contesta «¿qué pasará si hago esto?» |
| Cambiar la meta de un recuerdo | Hacer como si hubieras querido otra cosa. En los libros, *hindsight relabeling* |
| Duda | Lo que se desvían entre sí varios modelos del mundo |
| Ensayar | Practicar con recuerdos retocados. En los libros, *Dyna*, o aprendizaje *basado en modelo* |

El modelo del mundo vuelve en la etapa 7, con objetos que no se pueden romper cien veces. Cambiar la meta, en el 9.4, con una sola red para muchas metas. Y la duda, en el 7.8, para tocar justo donde menos se sabe, y en la etapa 15, para parar antes de hacer una tontería.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro y Parte 1 |
| 2. «¿Y si la meta hubiera estado allí?» | Parte 2 |
| 3. «¿Y si hubiera movido el dedo hacia el otro lado?» | Parte 3 |
| 4. ¿Me puedo fiar? | Partes 4 y 5 |
| 5. Montarlo | Parte 6 |
| 6. ¿Qué pieza hace el trabajo? | Parte 7 |
| 7. Lo que ve la mano | Parte 8 |
| 8. La mente del robot | Parte 9 |
| 9. Dónde está el aprendizaje | Parte 10 |
| 10. Hito 5.11 | Parte 11 |
| 11 a 13. Por dentro, problemas y palabras | Partes 12 y 13 |

Dos horas, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una niña muy tiesa, en una cocina en silencio, tocando un piano de cartón. Y de pronto arruga la nariz.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** ¿Por qué imagina solo un paso? Si sabe uno, que haga veinticinco. En la carta de C5.11 te cuento cómo voy yo al baño por las noches, sin encender la luz, y lo que me enseñó una cómoda. Si hoy algo se te resiste, será por qué cambiar la meta no es hacer trampa. Coge un papel, haz una bola, y tírala sin apuntar. Donde caiga, pon la papelera. ¿Es mentira que ese tiro entra?
