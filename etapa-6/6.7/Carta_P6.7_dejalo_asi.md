# Carta del cuaderno P6.7

## El del tiovivo

*Para leer antes de abrir `P6.7_dejalo_asi.ipynb`. Va después de la carta de C6.6. Es **opcional**: si vas justo de tiempo, sáltalo. Nada de lo que viene lo necesita.*

---

Querido nieto:

El tiovivo de las fiestas lo llevaba un hombre que se llamaba Tino. Era un tiovivo de los de antes, con manivela y freno de mano.

Tino tenía un don. Tú le decías: «Tino, que me pare el caballo blanco delante de aquella chica». Y él, sin mirarte, seguía dándole a la manivela. Y tres caballos antes, **levantaba la mano**. El tiovivo iba cayendo, cayendo… y el caballo blanco se quedaba quieto delante de la chica, moviendo la cola.

Un verano estuvo malo, y puso a su sobrino. El sobrino le daba a la manivela mejor que él. Más fuerte y más seguido. Pero frenaba **cuando ya había llegado**. Los caballos se quedaban clavados de golpe, y los críos salían por encima de las orejas.

La bailarina de P6.6 es el sobrino. Da vueltas al cubo como nadie, y ya está. Casi nunca querrás «gira». Querrás «gíralo **hasta aquí**, y para».

La carta se lee en menos de una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P6.6:** el baile son 112 números: 16 centros, 32 del vaivén y 64 correcciones. Y un cubo liso se ve igual cada 90 grados.
>
> **De C6.5:** la suerte de una media baja con la raíz. Cuatro veces más pruebas, la mitad.
>
> **De P5.5:** un método listo se compara con lo más tonto que funcione.

---

## Parte 1 · El muro

Le pides 30 grados. Pasa por 30, y sigue. Pasa por 60, y sigue.

> **¿Cómo se le enseña a parar a quien solo sabe girar?**

---

## Parte 2 · Lo que falta

La mano solo gira hacia **un** lado. Como el tiovivo. Si le pides 30 grados, le faltan 30.

¿Y si ya se ha pasado 5? Para volver tendría que seguir girando otros 85, casi una vuelta entera de las suyas. Por 5 grados no compensa. Mejor quedarse quieta.

Así que lo que falta va de 0 a 80. Y si se ha pasado menos de 10, sale **negativo**. Se consigue con el truco del resto de C6.6: sumar 10, quitar los cuartos enteros y volver a quitar 10:

```text
meta 30, va por 0:     30 + 10 = 40    40 % 90 = 40    − 10 =  30    le faltan 30
meta 30, va por 35:    −5 + 10 =  5     5 % 90 =  5    − 10 =  −5    se ha pasado 5
meta 100, va por 5:    95 + 10 = 105  105 % 90 = 15    − 10 =   5    ¿5?
```

El tercero parece raro. Le piden 100 y va por 5. ¿Y solo le faltan 5? Sí. Un cubo a 10 grados **se ve igual** que a 100.

*(El «Tu turno 1»: `(meta - girado + 10) % 90 - 10`.)*

---

## Parte 3 · El freno

### 3.1 · Levantar la mano

Tino no frenaba al llegar. Levantaba la mano tres caballos **antes**, y el tiovivo iba cada vez más despacio.

Aquí lo que se frena es el **baile**. Con fuerza 1, baila entera. Con fuerza 0, se queda en el centro, sujetando. Y en medio, cuanto menos falta, menos fuerza:

```text
empieza a frenar 20 grados antes
le faltan 60:    60/20 = 3      → no puede pasar de 1    → 1      a tope
le faltan 10:    10/20 = 0,5                             → 0,5    a media fuerza
se ha pasado 5:  −5/20 = −0,25  → no puede bajar de 0    → 0      quieta
```

*(El «Tu turno 2»: `np.clip(falta / ancho, 0, 1)`.)*

El cuaderno te dibuja una mano con tu freno y otra sin él. Cada tres segundos les pide otra postura. La que no frena pasa por la zona verde y sigue de largo. Si acierta, es de casualidad. La tuya llega, y se queda.

### 3.2 · Metas cumplidas

Eso es **una** mano. Para juntar muchas hace falta una nota que se entienda. «Se aparta 14 grados de media» no dice gran cosa. Mete en el mismo saco el rato de **ir** y el rato de **estar**. Nadie le pone mala nota a Tino porque el caballo pasara primero por la churrería.

Mejor contar **metas cumplidas**. Justo antes de pedirle la siguiente, ¿está a menos de 10 grados?

*(El «Tu turno 3»: `np.mean(lejos[:, 29::30] < 10)`. `29::30` quiere decir «desde la 29, una de cada 30». Son las últimas miradas de cada meta: la 29, la 59, la 89 y la 119.)*

### 3.3 · ¿Desde cuándo?

Lo moví yo, desde no frenar nunca hasta frenar casi desde que sale. Otros cubos y otras metas que los del cuaderno:

| Empieza a frenar… | Metas cumplidas, de 100 | Pierde el cubo |
|---|---|---|
| Nunca | 16 | 13 |
| A 5 grados | 37 | **29** |
| A 15 | 59 | **28** |
| A 30 | 84 | 13 |
| **A 45** | **86** | 7 |
| A 75 | 42 | **4** |

Mira los dos **extremos**. Quien frena tarde, 5 grados antes, para de golpe, y el cubo sale por encima de las orejas. Es el sobrino. Quien frena muy pronto, 75 grados antes, casi no lo pierde. Pero va tan despacio que no llega a tiempo. Lo bueno está en medio.

Y párate en esto. Una línea **tuya**. Sin entrenar nada. Y pasa de cumplir menos de dos metas de cada diez a ocho o nueve.

> **Antes de entrenar nada, prueba lo más tonto que pueda funcionar. Esa es la marca que hay que batir.**

> **Buen sitio para parar.** Lo que falta se cuenta hacia un solo lado. Se frena antes de llegar, cuanto más cerca más despacio. Y se mide si está donde debe **cuando** debe.

---

## Parte 4 · Afinar

### 4.1 · ¿Qué le dejamos tocar?

Queda por ganar un poco. Y viene la pregunta importante.

Lo primero que hicieron los del cuaderno fue lo de P6.6: que afinara los **112** números del baile, y el freno, todos a la vez. Empezó cumpliendo 85 metas de cada 100. Después de quince vueltas, **78**.

Empeoró. Con tantos números y un solo intento por candidata, ganaba la que había tenido **suerte**. No la mejor.

Así que lo contrario. **Tres** números, y veinte intentos para cada candidata:

- desde cuándo **frena**;
- la **prisa** del compás: con 1, un vaivén por segundo;
- la **amplitud** del vaivén: con 1, la de siempre.

Si el tiovivo va mal, no desmontes los caballos. Mira primero la manivela, la velocidad y el freno.

### 4.2 · Dos cosas a la vez

La nota pide estar **cerca** al acabar cada meta, y tener todavía el **cubo** al final. ¿Se suman o se multiplican?

Si las sumas, una mano que no se mueve saca la mitad sin hacer nada. Multiplicadas, hacen falta las dos:

```text
cerca 0,9 y tiene el cubo:      0,9 · 1 = 0,9
cerca 0,9 y lo ha perdido:      0,9 · 0 = 0
cerca 0,4 y tiene el cubo:      0,4 · 1 = 0,4
```

*(El «Tu turno 4»: `cerca * sujeta`. En C6.7 lo miramos despacio.)*

### 4.3 · Lo que encuentra

Tarda unos cuatro minutos. La nota media sube de 0,45 a 0,68. Y lo que cambia es curioso.

El freno lo deja casi donde lo habías puesto tú. La prisa, también. Lo que baja, vuelta tras vuelta, es la **amplitud**. De 1 a 0,8. Movimientos más pequeños.

Tiene sentido. Para dar vueltas sin parar interesaba empujar mucho. Para dejarlo en un sitio, no.

### 4.4 · La misma prueba

Tres manos, las mismas metas, los mismos cubos. Ninguno de los que ha usado para afinar:

| | Metas cumplidas, de 100 | Pierde el cubo |
|---|---|---|
| La de P6.6, tal cual | 17 | 8 |
| Con tu freno | 80 | 18 |
| **La afinada** | **88** | **10** |

![Los grados que faltan hasta la meta, segundo a segundo, la mano de en medio de sesenta. Cada tres segundos la meta cambia. Sin frenar, da tumbos entre quince y treinta grados y no se queda nunca. Con freno y afinada bajan las dos a la zona verde y se quedan](imagenes/P6.7_llegar_y_quedarse.png)

La roja no se queda nunca. Las otras dos llegan casi igual de rápido. La diferencia está en lo que no se ve en la gráfica: el cubo que se cae. Y un cubo perdido son también todas las metas que quedaban.

### 4.5 · ¿Hacía falta entrenar?

Esa pregunta me la hice yo. Si lo único que ha cambiado es la amplitud, ¿no se podía haber movido **a mano**, como el freno?

La moví. El freno, quieto en su sitio. Solo la amplitud:

| Amplitud | Metas cumplidas, de 100 | Pierde el cubo |
|---|---|---|
| 0,4 | 61 | **0** |
| 0,6 | 86 | 7 |
| 0,7 | 90 | 6 |
| **0,8** | **93** | **2** |
| 0,9 | 86 | 17 |
| 1, la de siempre | 84 | 13 |
| 1,2 | 65 | 38 |

El mejor es **0,8**. El mismo que encontró ella en cuatro minutos. (Con esos números, 93, 86 y 84 están cerca unos de otros. Tres o cuatro puntos arriba o abajo son suerte.)

O sea, que no. Con una tabla de siete filas lo habrías sacado tú, a mano, tomando un café.

Hoy eran tres números. Uno importaba, y los otros dos ya estaban bien. Cuando sean ocho, y se estorben entre ellos, no habrá café que valga. Para eso está lo que has montado. Pero antes de poner a una máquina a buscar, mueve los botones **de uno en uno**. Muchas veces se acaba ahí.

Y mira el 0,4. No pierde ni un cubo. Tampoco llega. Es Tino en un día de lluvia.

---

## Parte 5 · Lo que ve la mano

Para frenar a tiempo hay que saber **cómo está girado** el cubo. Hasta ahora se lo ha dicho el simulador, exacto. En P6.6, la red que leía las fotos se equivocaba en unos 5 grados. ¿Basta con eso?

El cuaderno le estropea la vista poco a poco:

| Se equivoca unos… | Metas cumplidas | Pierde el cubo |
|---|---|---|
| 0 grados | 89 | 8 |
| 3 | 82 | 8 |
| **5** (su ojo) | **69** | 15 |
| 8 | 49 | 17 |
| 15 | 29 | 37 |
| 25 | 17 | 37 |

Con el error de su propio ojo baja de 89 a **69**. Se nota mucho.

Y eso que en P6.6, con ese mismo ojo, bailaba casi igual que sabiéndolo todo. ¿Te acuerdas? Le tapabas el giro y ni se inmutaba. Para **dar vueltas** le sobraba. Para **parar en un sitio exacto** se le queda corto.

Quédate con la manera de preguntar. No «¿es buena esta cámara?». Sino «¿es buena **para esto**?».

---

## Parte 6 · La mente del robot

### 6.1 · ¿Para qué sirve cada mando?

Son tres números. Esta vez sí se le puede preguntar uno por uno. Se le devuelve el valor viejo, y a ver qué se estropea:

| | Metas cumplidas | Lo pierde |
|---|---|---|
| La afinada | 91 | 10 |
| Con el **freno** de antes | 92 | 12 |
| Con la **prisa** de antes | 90 | 10 |
| Con la **amplitud** de antes | **82** | **22** |

Uno o dos puntos son suerte. La amplitud, no. De los tres mandos, solo uno importaba.

No lo habríamos sabido mirando los números. El freno **también** se había movido.

Con 112 números esta pregunta no se puede hacer así, de uno en uno. En 6.8 verás qué se hace entonces.

### 6.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Girar, de P6.6. Y parar, porque se lo has puesto tú |
| ¿Qué cree que pasará? | Nada. Pero el freno se comporta como si lo supiera |
| ¿De qué duda? | De nada, y con el ojo malo le sale caro |
| ¿Qué mira? | Ahora sí: cómo está girado el cubo |
| ¿Dónde lo tiene guardado? | En tres sitios: el baile, tu freno y los tres mandos |

---

## Parte 7 · Dónde está hoy el aprendizaje

En tres sitios distintos, y conviene no mezclarlos. El **baile** lo aprendió ella, en P6.6. El **freno** lo has puesto tú, con una línea. Y los **tres mandos** los ha vuelto a ajustar ella, con un premio de dos cosas.

**¿Y una persona?** Un niño aprende antes a tirar la pelota que a tirarla **a un sitio**. Primero sale el movimiento. La puntería llega después, afinando lo que ya había. Y no la afina músculo a músculo. Cambia cosas grandes: más fuerte, más despacio.

**Dónde falla la comparación.** El niño, si se pasa, vuelve atrás. Esta mano solo sabe girar hacia un lado. Los del cuaderno probaron a ponerle el baile marcha atrás, y apenas gira el cubo. Un tiovivo es un tiovivo.

---

## Parte 8 · El hito

**Supera con claridad a la de P6.6 en la misma prueba.** Cien manos y cuatro metas cada una, nuevas. Se piden tres cosas:

- Que cumpla **85** metas de cada 100.
- Que le saque por lo menos **40** a la de P6.6 tal cual.
- Que no quede por debajo de tu freno puesto a ojo.

Al cuaderno le salen 90, contra 17 y 76.

La tercera condición es la que tiene mala intención. Si después de cuatro minutos entrenando no le ganas a una línea escrita a mano, tira el entrenamiento.

| Línea | Cómo leerla |
|---|---|
| `lejos[:, 29::30]` | De todas las manos, la columna 29 y luego una de cada 30 |
| `np.repeat(pruebas, intentos, axis=0)` | Repite cada candidata 20 veces seguidas |
| `.reshape(candidatas, intentos).mean(axis=1)` | Junta las 20 notas de cada candidata y saca la media |

---

## Parte 9 · Por dentro, y si algo se atasca

De consulta. La celda del taller trae una bailarina ya entrenada, para que no esperes otra vez.

| Orden | Qué hace |
|---|---|
| `BAILARINA` | Los 112 números de una bailarina de P6.6 |
| `pedir(mandos, segundos, semilla)` | Como `bailar`, pero cada 3 segundos pide otra postura. Devuelve a cuántos grados está y si sigue en la palma |
| `cree` | Cómo **cree** la mano que está girado el cubo, para poder engañarla |

| Qué ves | Qué pasa |
|---|---|
| Se pasa siempre | Repasa `frenar`. Con `falta` 0 tiene que dar 0 |
| No se mueve | Repasa `lo_que_falta`. Con meta 30 y girado 0 tiene que dar 30 |
| El hito se queda cerca | Aprender tiene su suerte. Prueba `afinar(2)`, y elige con **otros** cubos, no con los del hito |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Meta | La postura pedida. *Goal* |
| Referencia | Lo más sencillo que funciona, y con lo que hay que compararse. *Baseline* |
| Afinar | Seguir ajustando algo que ya sabe hacer otra cosa parecida. *Fine-tuning* |

Medir primero lo más tonto vuelve en 8.6, donde una red corrige un programa de reglas. Y afinar pocos mandos en vez de todos, siempre que cada intento salga caro, como en un robot de verdad.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Lo que falta | Partes 1 y 2 |
| 3. Un freno, a mano | Parte 3 |
| 4. Dos cosas a la vez | 4.1 a 4.3 |
| 5. La misma prueba | 4.4 |
| 6. Lo que ve la mano | Parte 5 |
| 7. La mente del robot | Parte 6 |
| 8. Dónde está el aprendizaje | Parte 7 |
| 9. Hito 6.7 | Parte 8 |
| 10 a 12. Por dentro, problemas y palabras | Partes 9 y 10 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un hombre que levanta la mano de la manivela tres caballos antes.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** La chica subió al caballo blanco. Era tu abuela, y yo no era el que lo había pedido. Pero eso es otra historia. En la carta de C6.7 mi padre quiere comprar una mula fuerte y barata. Si hoy algo se te resiste, será el resto de dividir entre 90. Usa un reloj de pared: si son las 11 y sumas 3, no son las 14, son las 2. Aquí el reloj tiene 90 en vez de 12.
