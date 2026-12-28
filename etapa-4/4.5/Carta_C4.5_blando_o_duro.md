# Carta del cuaderno C4.5

## El remolque y los gritos

*Para leer antes de abrir `C4.5_blando_o_duro.ipynb`. Va después de la carta de P4.5.*

---

Querido nieto:

Tuvimos un remolque. Pequeño, de una rueda a cada lado. Y un garaje en el que cabía justo. Meterlo marcha atrás era cosa de dos: yo al volante, sin ver nada, y tu abuela detrás, dando gritos.

«¡A la derecha!» Yo giraba. El remolque, que es un bicho lento, no hacía nada. «¡**Más** a la derecha!» Yo giraba más. Y entonces, de golpe, hacía caso a las dos órdenes a la vez. «¡Para, para! ¡A la izquierda!» Y otra vez lo mismo, para el otro lado, y peor.

Mi suegro nos miraba desde una silla. Un día se levantó y colgó de la pared del fondo un **neumático viejo**. «Para cuando os peguéis», dijo. Y se volvió a sentar.

Tu abuela y yo no éramos torpes. Gritaba bien, y yo giraba bien. Lo que fallaba era **el rato** que pasaba entre una cosa y la otra. Hoy vas a calcular cuánto daño hace ese rato. Y también cuánto ahorra un neumático.

En P4.5 pasaron cuatro cosas sin explicación. El dedo duro temblaba y el blando no. El blando perdonaba los errores. Seguir algo que se mueve nunca salía clavado. Y al llegar deprisa, golpe. Todas salen de la misma cuenta.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P1.5:** la ley del muelle. Fuerza = rigidez × milímetros.
>
> **De P4.5:** `empuje + ganancia * (quiero - noto)`, cien veces por segundo.
>
> **De P3.3:** bajando una cuesta a pasos, si el paso es demasiado grande te pasas del fondo, y puedes acabar cada vez más lejos.
>
> **De C1.5:** un muelle y una masa dibujan una onda. Cuánto de rápida, lo dice la raíz de `k / m`.

---

## Parte 1 · Dos muelles en fila

### 1.1 · El colchón y el somier

El dedo es un muelle. La esponja, otro. Uno empuja contra el otro:

```text
   donde le mandan ◄──/\/\/\──►●◄──/\/\/\──► pared
                      dedo    yema  esponja
```

¿Cómo de duro es el conjunto? Piensa en una cama: un colchón encima de un somier. Te sientas. Tu peso aprieta el colchón, y el colchón, con el mismo peso, aprieta el somier. **La fuerza es la misma** en los dos, porque si no, el de en medio se movería. Lo que se suma es **lo que ceden**: tú bajas lo que baja el colchón, más lo que baja el somier.

Pues a eso. Con una fuerza F, uno cede F/k₁ milímetros. El otro, F/k₂. En total, la suma. Y la rigidez del conjunto es la fuerza entre lo que ha cedido en total:

$$k = \frac{F}{F/k_1 + F/k_2} = \frac{1}{1/k_1 + 1/k_2}$$

La F se va, como se fue el peso en la rampa. A mano, con dos muelles iguales de 2 newtons por milímetro:

```text
     1/2 + 1/2    =   1
     1 / 1        =   1       el conjunto es la mitad de duro que cada uno
```

*(El «Tu turno 1» es la fórmula de la derecha. Cuenta los paréntesis: hay uno que abraza toda la suma.)*

### 1.2 · Manda el más blando

| Newtons por milímetro | Mesa (20) | Esponja (0,2) | Globo (0,08) |
|---|---|---|---|
| Dedo duro (0,63) | 0,611 | 0,152 | 0,071 |
| Dedo blando (0,16) | 0,159 | 0,089 | 0,053 |

Mira cada columna. Contra la **mesa**, cuenta solo el dedo: 0,61 o 0,16, casi lo que es él. Contra el **globo**, da casi igual qué dedo sea: 0,07 o 0,05. En una fila **manda el más blando**, y el conjunto es más blando todavía que él.

Por eso en P4.5 el dedo duro solo daba problemas con la mesa. Era la única que no ponía nada de su parte. Lo he comprobado: contra la esponja y el globo, el dedo duro va igual de bien que el blando. Entre 0,92 y 1,07. Contra la mesa, entre 0,68 y 1,31.

Y por eso los robots llevan yemas de goma. Metes algo blando en la fila, y ya está ahí para siempre, y sin gastar electricidad. Es el neumático de mi suegro.

---

## Parte 2 · El número que lo decide todo

### 2.1 · Corregir es multiplicar

Vamos con la corrección, vuelta a vuelta. Ahora me falta un poco: *quiero − noto*. A eso lo llamo **error**.

Subo `ganancia × error` milímetros. ¿Cuántos newtons son? La rigidez por los milímetros: `k × ganancia × error`. Así que lo que me falta **después** es lo que me faltaba, menos eso:

```text
     error nuevo   =   error   −   k × ganancia × error
```

El error está en los dos trozos. Sácalo fuera, como quien saca el coche del garaje:

$$\text{error nuevo} = \text{error} \times (1 - k \cdot \text{ganancia})$$

Despacio, que es precioso. **Corregir es multiplicar el error por un número.** Siempre el mismo. Vuelta, multiplicas. Vuelta, multiplicas. No hay nada más.

Con el dedo duro y una ganancia de 0,5: `1 − 0,63 × 0,5` = 0,69. Empieza faltando 1 newton:

```text
     1   →   0,69   →   0,47   →   0,32   →   0,22   →   0,15   →   …
```

### 2.2 · Cuatro destinos

Todo depende de cuánto valga ese número:

![Cuatro gráficas del error vuelta a vuelta. Multiplicando por 0,69, baja en curva. Por menos 0,01, llega a cero a la primera. Por menos 0,76, salta a los dos lados y se va calmando. Por menos 1,14, salta a los dos lados cada vez más lejos](imagenes/C4.5_multiplicar_el_error.png)

| El número | Qué pasa |
|---|---|
| Entre 0 y 1 | El error se encoge poco a poco. Tranquilo |
| 0 | A la primera |
| Entre −1 y 0 | Cambia de lado en cada vuelta, pero se encoge. Tiembla, y se calma |
| Más allá de −1 | Cambia de lado y **crece**. Se descontrola |

¿Qué significa que salga negativo? Que te has **pasado**. Te faltaba 1, y ahora te sobran 0,76. Mientras lo que te sobra sea menos que lo que te faltaba, acabarás bien. Si cada vez te pasas por más, no.

*(El «Tu turno 2» es ese número: uno, menos el producto. Con 0,5 y 3 tiene que salir −0,5.)*

Que el error se encoja vuelta a vuelta tiene un nombre: ser **estable**. Y el límite es −1, que quiere decir `k × ganancia` = **2**. Para el dedo duro, una ganancia de 2 / 0,63 = **3,2**. Para el blando, 2 / 0,16 = **12,5**.

Solo importa el **producto**. Un dedo cuatro veces más blando aguanta una ganancia cuatro veces mayor. Ahí tienes los dos cuatros de P4.5.

Y es la bajada de la montaña de P3.3, con el paso demasiado grande. La misma cuenta. No es casualidad: corregir una fuerza **es** bajar una cuesta.

---

## Parte 3 · Y sin embargo, no cuadra

### 3.1 · ¿Quién miente?

La cuenta dice que el dedo duro aguanta hasta 3,2. Y en P4.5 lo medimos: temblaba **con 0,9**. El blando debería aguantar hasta 12,5, y temblaba con 3,5.

La proporción está bien. Los números, no: se queman casi cuatro veces antes de lo que toca. Falta algo.

Falta el remolque. La cuenta supone que la orden se cumple **al instante**, y ya está. Pero el dedo pesa, y tiene freno. El cuaderno propone esto: que tarda unas centésimas en llegar. Cuando la mano vuelve a preguntar, el dedo todavía va de camino. Y ella, que no lo sabe, corrige **otra vez** lo que ya estaba corregido.

«¡Más a la derecha!»

### 3.2 · Corregir con retraso

Metamos ese rato en la cuenta. El error de ahora no lo arregla lo que acabas de pedir. Lo arregla lo que pediste **hace dos vueltas**.

Los errores hasta ahora son 1, 0,8 y 0,6. El producto `k × ganancia` es 0,5, y el retraso, de 2 vueltas:

```text
     el último error                        0,6
     lo que se corrige: 0,5 por el de
     hace dos vueltas, que era 1            0,5 × 1  =  0,5
     el siguiente                           0,6 − 0,5  =  0,1
```

Sin retraso, habría restado 0,5 × 0,6, que son 0,3. Ha restado de más, porque está corrigiendo **un error que ya no existe**.

*(El «Tu turno 3» es esa resta. El truco está en contar desde el final: `errores[-1]` es el último, `errores[-2]` el de antes. El de hace `retraso` vueltas es `errores[-1 - retraso]`. Con retraso 2, el `[-3]`.)*

### 3.3 · Lo que se come

¿Hasta dónde puede llegar ahora el producto, sin descontrolarse?

![Barras que bajan muy deprisa. Sin retraso, 1,99. Con una centésima, 0,99. Con dos, 0,61. Con tres, 0,44. Con seis, 0,24](imagenes/C4.5_el_retraso_se_come_la_ganancia.png)

| Retraso | El producto llega a | Ganancia del duro | Ganancia del blando |
|---|---|---|---|
| ninguno | 1,99 | 3,2 | 12,4 |
| 1 centésima | 0,99 | 1,6 | 6,2 |
| **2** | **0,61** | **1,0** | **3,8** |
| **3** | **0,44** | **0,7** | **2,8** |
| 4 | 0,34 | 0,5 | 2,1 |

**Una sola** centésima se come la mitad. Con dos, un tercio de lo que había.

Y ahora mira lo que medimos en P4.5: el duro temblaba desde 0,9, y el blando, desde 3,5. Está entre la fila de dos centésimas y la de tres, **en las dos columnas**. Con un solo ingrediente, el retraso, se han arreglado dos dedos distintos.

> **Lo que hace temblar a un robot casi nunca es la falta de fuerza. Es la prisa junto con el retraso.**

Es la ducha del hotel. Giras el grifo, no pasa nada, giras más… y te quemas. Tiene dos remedios. Uno, girar poquito y esperar. El otro, que el agua llegue antes. Por eso los robots industriales corrigen mil veces por segundo, o más. Será el tema 14.5.

### 3.4 · Dos temblores, y cómo distinguirlos

Aquí se queda el cuaderno. Yo me quedé con una mosca detrás de la oreja, y te la cuento, porque es de las que ahorran una mañana de taller.

Un temblor de **retraso** es lento. Como el del remolque: tardas en enterarte, tardas en deshacerlo. Se puede calcular cuánto: con un retraso de 2 vueltas, una ida y vuelta completa dura unas 10. En cambio, el del número «más allá de −1» es rapidísimo. Una vuelta de más, una de menos. Ida y vuelta, **2**.

Fui a contar el del dedo duro de P4.5. Una centésima 0,4, la siguiente 1,6, la siguiente 0,4. **Dos.** No es el ritmo del remolque.

Así que miré qué pasa por dentro. Le di al dedo duro, apoyado en la mesa, un empujoncito de 0,3 milímetros, y apunté la fuerza centésima a centésima. No tardó en llegar. Llegó **entera en la primera centésima, y de más**: como 1,2 newtons por milímetro, cuando al calmarse se queda en 0,9. Y con un empujón algo mayor, la yema **rebota** y se despega un instante. Contra algo duro, el dedo no va tarde. Pega un respingo.

O sea que el retraso acierta el **tamaño** del problema, y no del todo el **culpable**. El cuaderno ya avisa, al final, de que contarlo así es una simplificación.

¿Y hay algún temblor que sí sea del remolque? Sí, y lo fabricamos tú y yo: el del filtro de 16 lecturas. Mete siete centésimas y media de retraso. La cuenta dice que una ida y vuelta debería durar unas 32 centésimas. En la gráfica, unas **30**.

| El temblor es… | Culpable | Qué se toca |
|---|---|---|
| Rapidísimo: una vuelta sí y otra no | Demasiada rigidez × ganancia | Ablandar, o bajar la ganancia |
| Lento, en olas | El retraso | Medir antes, filtrar menos, corregir más a menudo |

> **Antes de tocar nada, escucha el ritmo.**

---

## Parte 4 · Un respiro

> **Buen sitio para parar.** En una fila de muelles manda el más blando. Corregir es multiplicar el error por `1 − k × ganancia`, una y otra vez. Y el retraso se come la ganancia que creías tener.
>
> Quedan dos cuentas cortas: por qué siempre va un poco por detrás, y cuánto pega un golpe.

---

## Parte 5 · Siempre un poco por detrás

Cuando la balda subía y bajaba, la mano no apretaba 1 exacto. Andaba entre 0,92 y 1,08. No es temblor. Es otra cosa, y es inevitable.

Piénsalo así. Para que el dedo **suba**, tiene que haber algo que le diga «sube». ¿Y qué se lo dice? El error. Si no falta nada, no se mueve. Así que, mientras la balda se esté moviendo, para ir detrás de ella **tiene que faltarle un poco**. Siempre. Es la correa del perro: si el perro tira, la correa va tensa.

¿Cuánto? Cada segundo hay 100 correcciones, y cada una sube `ganancia × error`. Si la balda va a `v` milímetros por segundo, hay que igualarla:

$$v = 100 \cdot \text{ganancia} \cdot \text{error} \quad\Rightarrow\quad \text{error} = \frac{v}{100 \cdot \text{ganancia}}$$

La ola de P4.5 sube 3 milímetros y da una vuelta cada 3 segundos. Lo más deprisa que va son 6,3 milímetros por segundo. Entre 100: **0,063 newtons**. Más el temblor del sensor y el roce de las articulaciones, las ocho centésimas que viste. A eso se le llama **error de seguimiento**.

Y mira lo que **no** está en la fórmula: la rigidez. Mesa, esponja o globo, el mismo error. Por eso las tres líneas de P4.5 iban juntas.

¿Hasta dónde vale? He ido acelerando la ola:

| Una ola cada… | La balda va a | La cuenta dice | Se equivoca en |
|---|---|---|---|
| 6 segundos | 3 mm/s | 0,03 N | 0,06 |
| 3 | 6 | 0,06 | 0,09 |
| 2 | 9 | 0,09 | 0,10 a 0,14 |
| **1** | 19 | 0,19 | **1,0** |

Hasta los dos segundos, va: lo que dice la cuenta, y unas centésimas de propina. Y a la siguiente, se hunde. Un newton de error, queriendo un newton, es que **la suelta**. El retraso ha vuelto a entrar por la puerta de atrás. Toda fórmula tiene un barrio en el que vale, y conviene saber dónde está la última casa.

---

## Parte 6 · El golpe

### 6.1 · De dónde sale

Un cubo llega a un muelle a cierta velocidad. ¿Con cuánta fuerza le pega?

De C1.5: un muelle y una masa hacen una onda, y su ritmo es la raíz de `k / m`. Lo más que se hunde el muelle es la velocidad entre ese ritmo. (Tiene sentido: más deprisa, se hunde más. Un muelle más nervioso lo para antes.) Y la fuerza es la rigidez por lo que se hunde:

$$\text{hundido} = \frac{v}{\sqrt{k/m}} \quad\Rightarrow\quad \text{golpe} = k \cdot \frac{v}{\sqrt{k/m}} = v \cdot \sqrt{k \cdot m}$$

El último paso va rápido. Despacio: dividir entre la raíz de `k/m` es multiplicar por la raíz de `m/k`. Y `k` por la raíz de `m/k` es la raíz de `k·k·m/k`. Una `k` se va, y queda la raíz de `k·m`.

A mano: velocidad 2, rigidez 8, masa 0,5. La raíz de 4 es 2, por 2: **4**.

*(El «Tu turno 4» es esa cuenta.)*

### 6.2 · Frenar o ablandar

| | La cuenta | El simulador | Se hunde |
|---|---|---|---|
| A 10 cm/s, contra algo duro | 6,32 N | 6,33 | 0,32 mm |
| A **5** cm/s, contra lo mismo | 3,16 | 3,16 | 0,16 |
| A 10 cm/s, contra algo **cien veces más blando** | 0,63 | 0,63 | 3,16 |

A mitad de velocidad, mitad de golpe. A cien veces más blando, **diez** veces menos, por la raíz. Las dos cosas sirven.

Pero mira la última columna. ¿Qué ha hecho el blando? Ha dejado que el cubo entre más. Lo ha parado **poco a poco**:

![Dos montes. Uno rojo, altísimo y estrecho: 6,3 newtons en 10 milésimas. Otro azul, bajo y muy ancho: 0,63 newtons en 100 milésimas](imagenes/C4.5_corto_y_fuerte_o_largo_y_flojo.png)

Los dos montes tienen **la misma superficie**. El cubo traía un movimiento, y hay que quitárselo entero, cueste lo que cueste. Lo que eliges es si se lo quitas de un tortazo o poniéndole una mano en el hombro.

De ahí salen el airbag, las zapatillas, las cajas con bolitas de corcho, y doblar las rodillas al saltar. Y un neumático viejo colgado en la pared del fondo.

---

## Parte 7 · Tres maneras de mandar

| | Mandar un **sitio** | Mandar una **fuerza** | Mandar cómo de **blando** ser |
|---|---|---|---|
| Tú eliges | Dónde | Cuánto aprietas | La relación entre los dos |
| El mundo decide | La fuerza | El sitio | Los dos |
| Va bien para | Moverse por el aire | Sujetar, pulir, seguir una superficie | **Llegar** a algo que no sabes bien dónde está |
| Va mal para | Tocar cosas duras | Moverse por el aire: persigue fantasmas | La precisión, si no se corrige |

La tercera se llama **impedancia**. Es la que más se parece a ti cuando buscas el interruptor.

Y en una misma tarea se mezclan, por **direcciones**. Al limpiar una mesa con un trapo, a lo largo de la mesa mandas el sitio: quieres pasar por todas partes. Hacia abajo mandas la fuerza: ni acariciarla ni rayarla. Las dos a la vez, y sin pelearse, porque van por caminos distintos.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Subir la ganancia para que «responda mejor» | Tiembla | Mirar rigidez × ganancia, y el retraso |
| Ajustarlo con la esponja y usarlo en la mesa | Con la mesa se descontrola | Ajustar siempre con lo **más duro** que vaya a tocar |
| Pensar que «blando» es «débil» | Puede empujar lo mismo | Solo necesita recorrer más milímetros |
| Fiarse solo del sensor | Un cable suelto, y aprieta sin parar | Un tope que no dependa de él |

El segundo es de los que se pagan. En el taller, con la pieza de espuma, todo va de seda. El primer día que toca acero, se pone a dar martillazos.

---

## Parte 9 · Lo que está simplificado

- **El retraso** del dedo no es un número fijo de centésimas. El dedo se va moviendo poco a poco. Contarlo como un retraso da la idea y el tamaño, no el límite exacto, ni el ritmo.
- **La rigidez del dedo** cambia con la postura. En P4.5 la recta no era del todo recta.
- **El golpe** está calculado sin freno, y con una sola masa. Un dedo tiene tres trozos.

---

## Parte 10 · Por dentro

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `choque(velocidad, muelle)` | Un cubo sin peso ni roce, atado a un muelle. Se queda con la fuerza mayor |
| `m ** vuelta` | `m` multiplicado por sí mismo tantas veces como vueltas |
| `errores[-1 - retraso]` | Contando desde el final de la lista |
| `[1.0] * (retraso + 1)` | Una lista con ese número de unos. Con las listas, `*` no multiplica: repite |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| En serie, o en fila | Dos muelles que aguantan la misma fuerza y suman lo que ceden |
| Estable | Que el error se encoge vuelta a vuelta |
| Retraso | Lo que tarda en notarse una orden |
| Error de seguimiento | Lo que siempre falta cuando la meta no para de moverse |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y dos muelles en fila | Recuadro y Parte 1 |
| 3. El número que lo decide todo | Partes 2, 3 y 4 |
| 4. Siempre un poco por detrás | Parte 5 |
| 5. El golpe | Parte 6 |
| 6. Las dos maneras de mandar | Parte 7 |
| 7. Errores típicos | Parte 8 |
| 8 a 10. Simplificaciones, por dentro y palabras | Partes 9, 10 y 11 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un remolque cruzado en la puerta de un garaje, dos que se gritan, y un señor en una silla que ya había colgado el neumático.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Con la carta de P4.6 se acaba la etapa. La mano ya siente. Lo que le falta es saber qué va a sentir **antes** de tocar. Como cuando ves una taza que humea, y la coges por el asa. Si hoy algo se te atraganta, será eso de multiplicar el error. Hazlo con dinero. Debes 100 euros, y cada mes pagas la mitad de lo que debes: 50, 25, 12,50… Te vas acercando a cero. Ahora paga cada mes el triple de lo que debes. Al primer mes te deben a ti 200. Al segundo, tú debes 400. Ese es el dedo duro.
