# Carta del cuaderno P8.4

## El brazo sin escayola

*Para leer antes de abrir `P8.4_cuanto_peso.ipynb`. Va después de la carta de C8.3.*

---

Querido nieto:

De mozo me rompí el brazo, ya te lo he contado. Seis semanas con una escayola que pesaba como un adoquín.

Las primeras noches no podía ni levantarlo de la almohada. A la semana ya no me daba cuenta. Comía, me rascaba, saludaba. El adoquín, puesto. Y yo, tan normal.

El día que me la quitaron, el médico me dijo: «Mueve el brazo».

Fui a moverlo. Y el brazo **salió volando**. Solo. Hacia arriba. Le di un manotazo a la lámpara.

—¿Qué haces? —dijo el médico.

—No he sido yo.

Y es que no había sido yo. Había sido mi cabeza, que seguía empujando para una escayola que ya no estaba. En seis semanas había aprendido lo que pesaba mi brazo. Y nadie la había avisado de que pesaba menos.

Me duró un par de días. Luego volví a no darme cuenta de nada. Que es como se nota que lo sabes.

Hoy, tu mano aprende cuánto pesa su propio cuerpo.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C8.1:** la tabla de cambios dice cuánto se mueve la mano si cada motor gira un poquito.
>
> **De C1.5:** un motor hace fuerza según lo que le falta para llegar. Si no le falta nada, no hace ninguna.
>
> **De C3.2:** con muchas medidas y pocas incógnitas, mínimos cuadrados. Los números que menos fallan en total.

---

## Parte 1 · El muro

Hasta hoy, el brazo ha hecho trampa. En el taller había una línea que decía «este brazo **no pesa**». La han quitado.

Y pasa lo que tiene que pasar. Se cae.

> **¿Cómo se sujeta un brazo que pesa, si nadie le ha dicho cuánto?**

---

## Parte 2 · Lo que ve la mano: se cae

Le piden seis posturas. Esperan a que se pare. ¿Está donde se le ha pedido?

¿Y ella se entera? Mira la mesa con su ojo de profundidad. Sabe cómo **debería** estar colocada, así que sabe a qué altura tendría que tener el ojo. Si la mesa sale más cerca, es que está más abajo.

| La mano, a… de la base | Se cae de verdad | Según su ojo |
|---|---|---|
| 350 mm | 2,0 mm | 2,1 |
| 539 | 8,2 | 14,1 |
| 680 | 14,3 | 23,7 |
| 800 | 20,8 | 32,1 |
| **906** | **27,5** | **40,3** |

Con la mano cerca, casi nada. Con el brazo estirado, casi **tres centímetros**. Y eso que el motor está empujando.

![Dos fotos del mismo brazo estirado. En la primera, donde tendría que estar. En la segunda, donde se queda: un par de centímetros más abajo](imagenes/P8.4_se_cae.png)

El ojo se da cuenta. Pero **exagera**. Dice la mitad más de lo que es. ¿Por qué? Porque al caerse, el brazo también se **inclina**, y la mano mira un poco más hacia abajo. Ella no lo sabe, y lo achaca todo a que ha bajado.

El ojo le dice que algo va mal. No le dice **qué**. Podría ir corrigiendo a ojo, poquito a poco. Vamos a hacer algo mejor. Que entienda **por qué** se cae.

---

## Parte 3 · ¿Cuánto pesa mi cuerpo?

### 3.1 · Lo que sube

Coge una botella con el brazo estirado. Y luego, pegada al pecho. La botella es la misma. Lo que cuesta, no.

Hay una manera de verlo que vale para cualquier brazo y cualquier motor. Pregúntate: si este motor gira un poquito, **¿cuánto sube el peso?** Si sube mucho, cuesta mucho. Si solo se va de lado, no cuesta nada.

$$\text{cuesta} = \text{masa} \cdot 9{,}81 \cdot \text{lo que sube}$$

Dos kilos que suben medio metro por cada radián: 2 · 9,81 · 0,5 = **9,81**. Si suben 0,1, 1,96. Si no suben, cero.

*(El «Tu turno 1»: `masa * 9.81 * sube`.)*

El cuaderno lo hace con una pesa de 2 kilos. Al hombro le cuesta el doble con el brazo estirado que recogido. Y la base no hace **nada**. Al girar, la pesa se va de lado, y ni sube ni baja.

### 3.2 · Sentir

Ahora, al revés. Los motores **sienten** lo que empujan. Ella sabe cuánto sube cada trozo de su cuerpo, porque se conoce la forma desde P8.1. Le falta saber cuánto **pesa** cada trozo.

Vamos a hacer como si todo su peso estuviera en tres sitios. El **codo**. La **muñeca**. La **mano**. Tres números.

Se pone en 20 posturas cualquiera, y siente. Cada postura son seis medidas, una por motor. **120 medidas para tres incógnitas.**

El corrector lo prueba con dos pesos. La primera medida es el primer peso, a secas, y da 3. La segunda, el doble del segundo, y da 10. La tercera, el primero más el doble del segundo, y da 13. ¿Cuánto pesan? **3 y 5**. Sale de cabeza. Con 120 y con ruido, no.

*(El «Tu turno 2»: `np.linalg.lstsq(tabla, empujes, rcond=None)[0]`.)*

Con una sola postura ya se acerca. Con 20, los números casi no se mueven. Y nadie se lo ha dicho.

¿Y por qué **tres** sitios? ¿No bastaría con uno? Probé. Que sienta igual, pero apuntándolo todo en menos sitios. Y luego, a sujetarse con eso (es lo que viene en la Parte 4):

| Cree que su peso está en… | Se queda a… | La peor |
|---|---|---|
| La mano, y ya | 4,2 mm | 10 mm |
| El codo y la mano | 2,7 | 7,3 |
| **El codo, la muñeca y la mano** | **0,08** | **0,2** |

Con uno y con dos hace lo que puede. Hincha los kilos para que cuadre de media, y falla en cada postura. Con tres, de golpe, encaja. El brazo se dobla por tres sitios. No sobra ninguno.

### 3.3 · Catorce kilos, o 9,7

Ahora, una sorpresa. Si sumas en el plano del fabricante todo lo que cuelga del hombro, salen **14 kilos**. Y ella dice **9,7**.

¿Se ha equivocado?

No. El brazo de arriba pesa 8,4 kilos, pero los lleva **repartidos**, con el centro a medio camino del codo. Un peso a medio camino cuesta la mitad. Así que ella lo apunta como 4,2 kilos puestos en el codo.

No ha averiguado cuánto **pesa**. Ha averiguado cuánto le **cuesta**.

Y para moverse, es lo que hace falta. Yo tampoco supe nunca lo que pesaba la escayola.

---

## Parte 4 · Empujar antes de caerse

El motor es como un muelle. Empuja según lo que le **falta** para llegar a su orden. Para aguantar un peso tiene que empujar, así que algo le tiene que faltar. Por eso se queda siempre un poco más abajo.

El remedio parece de tramposo. Si sé que me voy a quedar 2 grados corta, **pido 2 grados de más**.

¿Cuántos? Lo que tiene que empujar, entre lo que empuja por cada radián, que es lo duro que es el muelle:

$$\text{pedir} = \text{postura} + \frac{\text{empuje}}{\text{tirón}}$$

*(El «Tu turno 3»: `postura + np.degrees(empuje / TIRON)`. Sale en radianes, y la postura va en grados.)*

En 20 posturas que no ha visto nunca:

| | La mano se queda a… |
|---|---|
| Sin saber lo que pesa | un centímetro largo |
| **Sabiéndolo** | **una décima de milímetro** |

Cien veces menos. Y sin mirar.

Fíjate en qué ha cambiado. Los motores son los mismos, y empujan **lo mismo**. Solo que ahora no esperan a caerse para empujar.

> **Buen sitio para parar.** Lo que cuesta un peso es lo que sube. Sintiendo sus motores en 20 posturas, sabe lo que le cuesta su cuerpo. Y empuja antes de caerse.

---

## Parte 5 · En marcha, siempre tarde

Quieta ya sabe. ¿Y mientras se mueve?

Los motores llevan un freno, para no vibrar. Y el freno tira más cuanto más deprisa va. Así que en marcha la mano va siempre **por detrás** de su orden. ¿Cuánto? Que lo descubra ella. Gira solo la base, a cuatro velocidades:

| Gira a… | Va por detrás |
|---|---|
| 20 grados por segundo | 3,9 grados |
| 40 | 7,9 |
| 60 | 11,8 |
| 80 | 15,7 |

El doble de deprisa, el doble de tarde. Divide: 3,9 / 20 = 0,2. 15,7 / 80 = 0,2. Son siempre **dos décimas de segundo**.

Pues entonces, que le pidan dónde tiene que estar **dentro de** dos décimas:

$$\text{orden} = \text{camino} + \text{retraso} \cdot \text{velocidad}$$

Está en 10, va a 50 por segundo: se le pide 10 + 0,2 · 50 = **20**.

*(El «Tu turno 4»: `camino + retraso * velocidad`.)*

Es lo que haces al lanzarle una pelota a alguien que corre. No apuntas a donde está. Apuntas a donde **estará**.

---

## Parte 6 · Acelerar también pesa

Queda una cosa. Cuando el ascensor arranca hacia arriba, durante un momento **pesas más**. No has engordado. Es que, además de aguantarte, el suelo te está acelerando.

A cada kilo de su cuerpo le pasa igual. Quieto, hay que empujarlo hacia arriba con 9,81. Si además acelera, se le suma esa aceleración, vaya hacia donde vaya. Con (1, 0, 2): (1, 0, **11,81**).

*(El «Tu turno 5»: `aceleracion + np.array([0, 0, 9.81])`.)*

Y ahora, todo junto. El mismo viaje, cuatro veces. Cada vez sabe una cosa más:

![Lo que se desvía la mano a lo largo de un viaje, en una escala en la que cada raya es diez veces la de abajo. Sin saber nada va por encima de cien milímetros y acaba a más de diez. Sabiendo lo que pesa, acaba bien pero en marcha sigue lejos. Adelantándose baja a unos diez. Contando la aceleración, a cuatro](imagenes/P8.4_cuatro_viajes.png)

Ojo a la escala: cada raya es **diez veces** la de abajo.

- **Sin saber nada**, en marcha va casi 40 **centímetros** por detrás, y al llegar se queda a centímetro y medio.
- **Sabiendo lo que pesa**, llega bien. Pero por el camino sigue yendo tarde.
- **Adelantándose**, el error cae de golpe a un centímetro.
- **Contando la aceleración**, a **4 milímetros**. Es lo que queda por no saber cómo está repartido el peso de verdad.

De 40 centímetros a 4 milímetros. Con cuatro números.

¿Tanto importa ir tarde, si al final llega? En P8.3, no. Los seis motores iban **igual** de tarde, así que la mano pasaba por el mismo camino, solo que después. Y las cajas estaban quietas. Importa cuando cuenta el **cuándo**. Coger una pieza de una cinta que se mueve. O cruzarse con otro brazo sin chocar.

¿Y hay que clavar las dos décimas? Le mentí:

| Cree que va tarde… | Se desvía, como mucho |
|---|---|
| Nada | 356 mm |
| 0,1 segundos | 172 |
| 0,15 | 84 |
| **0,2** | **3,4** |
| 0,25 | 89 |
| 0,3 | 173 |

Aquí no hay meseta. Es una **aguja**. Media décima de más es tan mala como media de menos. A la velocidad que va, la mano recorre en ese ratito ocho centímetros y pico.

Por eso no se pone a ojo. Se **mide**. (Y las seis acaban a milímetro y medio o menos del sitio. El retraso estropea el viaje. La llegada, no.)

---

## Parte 7 · Y ahora, con peso

Le atan una pesa a la palma. No le dicen cuánto pesa. ¿Cómo lo averigua?

**Con lo que sobra.** Sabe lo que tendrían que empujar los motores con la mano vacía. Si empujan más, eso de más es la pesa. La misma cuenta de antes, con una sola incógnita. Y sirve la función que has escrito.

| Lleva | Cree que lleva | Sin contarla se desvía | Contándola |
|---|---|---|---|
| 0 kg | 0,02 | 3,9 mm | 3,8 |
| 0,5 | 0,51 | 7,2 | 3,9 |
| 1 | 0,96 | 11,2 | 4,2 |
| 2 | 2,00 | 19,7 | 4,1 |
| **3** | **3,03** | **28,4** | **4,1** |

Con unas centésimas de error. Sin báscula. Con su propio **cuerpo**.

Y una vez que lo sabe, le da igual llevar tres kilos que ninguno. Mira la última columna. Cuatro milímetros, cuatro, cuatro, cuatro.

Pero mira la de en medio. Sin contarla, con 3 kilos se desvía siete veces más. No basta con conocerse una vez. Hay que darse cuenta de que **has cogido algo**.

¿Cuánto tarda en enterarse? Le di pesas de 0 a 3 kilos y la dejé probar en pocas posturas, doce veces cada cosa:

| Posturas | Falla, de media | La peor vez |
|---|---|---|
| 1 | 77 gramos | 177 |
| 2 | 48 | 145 |
| **4** | **22** | **41** |
| 10 | 17 | 36 |

Con **cuatro** meneos ya sabe si le has dado un paquete de arroz o un paquete de arroz y un yogur. Es justo lo que haces en el mercado, cuando mueves la bolsa arriba y abajo.

---

## Parte 8 · La mente del robot

### 8.1 · Engañarla

¿Qué pasa si se **equivoca** de peso? Le quitan la pesa, y le dicen que lleva 3 kilos. Y luego, al revés:

| | La mano acaba… |
|---|---|
| Lleva 3, y lo sabe | en su sitio |
| No lleva nada, y cree que lleva 3 | 13,3 mm por **encima** |
| Lleva 3, y cree que no lleva nada | 13,0 mm por debajo |

Seguro que te ha pasado con un cartón de leche. Lo coges creyendo que está lleno, y está vacío. El brazo se te va para arriba. No ha fallado el brazo. Ha fallado lo que tu cabeza **daba por hecho**.

Es mi manotazo a la lámpara.

Y lo bonito es que ese error **dice algo**. Si la mano se va para arriba, es que no llevaba lo que creía. Un robot que se fija en sus sorpresas puede saber que se le ha caído la pieza sin mirarla. Lo medí. Si se le cae medio kilo, la mano sube 2 milímetros. Si se le cae uno, 4. Si se le caen tres, 13. Se nota. Lo usaremos en 8.5.

### 8.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Lo que le cuesta su cuerpo, lo tarde que va, y lo que lleva en la mano |
| ¿Qué cree que pasará? | Que se caería tanto, y que iría tanto de tarde. Y lo arregla **antes** |
| ¿De qué duda? | De nada. Si la engañas, se lo cree |
| ¿Qué mira? | Al principio, la mesa. Luego, nada. **Siente** |
| ¿Dónde lo tiene guardado? | En cuatro números |

---

## Parte 9 · Dónde está hoy el aprendizaje

Tres números, los de `MIS_MASAS`, y uno más, `RETRASO`. Los ha sacado ella. Poniéndose en posturas, moviéndose, y sintiendo. Con esos cuatro sabe qué órdenes dar en un viaje que no ha hecho nunca, con una carga que no ha llevado nunca.

Lo demás es una **ley** que le hemos puesto nosotros. Lo que cuesta es el peso por lo que sube.

En P2.5 aprendió sin leyes, solo con ejemplos, y le hicieron falta cientos. Una ley buena **ahorra mucha experiencia**. Pero solo si es verdad. Si el brazo rozara, o tuviera cables que tiran, estos cuatro números no bastarían.

**¿Y una persona?** Prueba esto. Ponte de pie y levanta los dos brazos de golpe hacia delante. Unas centésimas **antes** de que se muevan, tus piernas y tu espalda ya se han tensado, para que no te vayas de bruces. Tu cerebro sabe cuánto pesan tus brazos. Y se adelanta.

**Dónde falla la comparación.** A ti te cambia el cuerpo cada año, y sin darte cuenta vuelves a aprender lo que pesa. O en dos días, si te quitan una escayola. Ella solo lo aprende cuando se lo pedimos.

---

## Parte 10 · El hito

**Con carga y sin ella.** Treinta viajes nuevos. En cada uno lleva 0, 1, 2 o 3 kilos, y no se le dice cuántos. Tiene que sopesar, preparar las órdenes y hacer el viaje sin desviarse **nunca** más de 5 milímetros. Ni en marcha, ni al llegar.

| Lleva | En el peor momento del peor viaje |
|---|---|
| 0 kilos | 2,2 mm |
| 1 | 2,4 |
| 2 | 2,0 |
| 3 | 3,1 |

Fíjate en lo que mide. No la media. El **peor** momento del **peor** viaje. Es la nota más dura que se le puede poner a alguien. Y con veinte kilos en marcha, la única honrada.

| Línea | Cómo leerla |
|---|---|
| `tabla[:, 2:]` | Solo la última columna, la de la mano. Pero todavía como tabla |
| `np.einsum("tpej,tpe->tj", …)` | Para cada instante `t` y cada motor `j`, suma en los puntos `p` y en las tres direcciones `e` lo que se mueve por la fuerza |
| `(sitios[2:] - 2 * sitios[1:-1] + sitios[:-2]) / CADA**2` | La aceleración: cuánto cambia la velocidad de un instante al siguiente |

La de en medio asusta. Es una suma. Larga, pero una suma.

---

## Parte 11 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `poner_pesa(kilos)` | Cambia lo que pesa la bola roja |
| `quieta(postura, orden)` | Da la orden, espera a que se pare, y dice dónde ha acabado la mano |
| `cuanto_suben(postura)` | Cuánto sube cada punto por cada radián de cada motor |
| `lo_que_empuja(azar)` | Lo que siente cada motor |
| `seguir(camino, ordenes)` | Hace el camino, y mide a cuántos milímetros va de donde debería |

| Qué ves | Qué pasa |
|---|---|
| Se cae el doble | En `pedir_de_mas`, el signo está al revés |
| Los pesos salen negativos | Con 1 o 2 posturas es normal. Con 20, repasa `lo_que_cuesta` |
| Quieta va bien, pero en marcha no | Repasa `adelantarse`: se **suma**, no se resta |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Par | Lo que empuja un motor al girar. Se mide en newtons por metro |
| Compensar la gravedad | Empujar de antemano lo justo para no caerse |
| Orden anticipada, *feedforward* | Lo que se pide de más porque se sabe lo que va a pasar |
| Identificación | Averiguar los números de un cuerpo moviéndolo y midiendo |

Sopesar lo que lleva vuelve en 8.5: ¿he cogido la pieza, o voy de vacío? «Lo que sobra es de fuera», en 9.1: si empuja más de lo que debería, algo la está frenando. Y una ley con algo aprendido encima, en 8.6.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Lo que ve la mano: se cae | Partes 1 y 2 |
| 3. ¿Cuánto pesa mi cuerpo? | Parte 3 |
| 4. Empujar antes de caerse | Parte 4 |
| 5. En marcha, siempre tarde | Parte 5 |
| 6. Acelerar también pesa | Parte 6 |
| 7. Y ahora, con peso | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 8.4 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11 y 12 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un mozo en la consulta del médico, con cara de no haber sido él. Y la lámpara, bailando.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** ¿Por qué saber lo que pesas te sujeta mejor que hacer más fuerza? En la carta de C8.4 está el sillón del barbero. Si hoy algo se te resiste, será «lo que sube». Coge un paquete de arroz y gira solo la muñeca, con el brazo colgando. No sube, y no pesa. Ahora estira el brazo hacia delante, y gira el hombro un dedo.
