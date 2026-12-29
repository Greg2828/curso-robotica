# Carta del cuaderno C9.1

## Tres hombres y un cajón

*Para leer antes de abrir `C9.1_lo_que_deja_hacer.ipynb`. Va después de la carta de P9.1.*

---

Querido nieto:

Aquel invierno llovió cuarenta días seguidos. En la cocina de mi madre había un cajón grande, el de los manteles. Se atrancó.

Tiró mi hermano. Nada. Tiró Nicasio, que era como un toro. Nada. Puso un pie en el mueble, y tiró con toda su alma. Se quedó con el **tirador** en la mano, sentado en el suelo.

Tiré yo, del otro tirador. Nada.

Llegó mi madre. Nos miró a los tres, sudando.

—¿Habéis acabado?

Empujó el cajón hacia dentro, dos dedos. Le dio un golpecito a un lado. Pasó un cabo de vela por el canto. Y tiró de él con **una mano**, y derecho.

Se abrió como si nada.

—Al cajón no se le gana —dijo—. Se le pregunta por dónde quiere ir.

Estuve años pensando que mi madre tenía un don. Y lo que tenía era una cuenta. Hoy la vas a hacer tú.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C4.4:** el rozamiento es lo que aprietas, por un número que depende de los materiales, $\mu$. Se lee «mu».
>
> **De C8.1:** para decir dónde está una mano hacen falta seis números. Tres de sitio, y tres de giro.
>
> **De C3.3:** si el paso es demasiado grande, te pasas de largo. Cada vez más lejos.

---

## Parte 1 · El muro

En P9.1, la mano abría cajones **cediendo** un poco. Cediendo mucho, los hacía temblar.

> **¿Por qué ceder un poco lo arregla todo, y ceder mucho lo estropea?**

Para llegar ahí hay que entender antes a Nicasio.

---

## Parte 2 · Contar lo que te deja

Coge un dado y tíralo al aire. ¿Cuántas cosas distintas puede hacer? Ir en tres direcciones, y girar de tres maneras. **Seis**. Se llaman **grados de libertad**.

Ahora ponlo en la mesa. Ya no puede subir ni bajar sin despegarse. Ni volcarse. Le han quitado tres. Le quedan tres: resbalar en dos direcciones, y girar como una peonza.

Cada cosa que te quitan se llama **restricción**. Lo que te queda:

$$\text{libertades} = 6 - \text{restricciones}$$

*(El «Tu turno 1»: `6 - restricciones`.)*

| Qué | Te quita | Te deja |
|---|---|---|
| Un dado en el aire | 0 | 6: todo |
| Un dado en la mesa | 3 | 3 |
| Una bola en su cuenco | 3 | 3: girar, sin irse |
| Un cajón | **5** | **1**: salir y entrar |
| Una puerta | **5** | **1**: girar en la bisagra |
| La tapa de un tarro | **5** | **1**: girar y subir a la vez |
| Algo pegado | 6 | 0 |

Mira cuántos unos. Casi todo lo que hay en una casa te deja hacer **una** sola cosa.

Suena a cárcel, y es un regalo. Con el dado en el aire tienes que decidir seis números. Con el cajón, solo uno: cuánto. El por dónde ya lo ha decidido el carpintero.

¿Y la tapa? Gira **y** sube. ¿No son dos? No, porque no puede hacer una sin la otra. Es una sola cosa, un poco rara. La abrirás en 9.3.

---

## Parte 3 · La fuerza que sirve

Tiras del cajón con 20 newtons. Pero torcido, un ángulo $a$. Tu fuerza se parte en dos, como el peso en una cuesta:

- La que va por la guía: $20 \cos a$. Esa **abre**.
- La que va de lado: $20 \sin a$. Esa **aprieta** el cajón contra la madera.

A mano, con 30 grados. El coseno de 30 es 0,866, y el seno, 0,5. Abren 17,3. Aprietan **10**.

*(El «Tu turno 2»: las dos, separadas por una coma. `fuerza * np.cos(angulo), fuerza * np.sin(angulo)`.)*

| Tiras torcido | Abre con | Aprieta de lado con |
|---|---|---|
| 0 grados | 20 | 0 |
| **10** | **19,7** | **3,5** |
| 30 | 17,3 | 10 |
| 45 | 14,1 | 14,1 |
| 60 | 10 | 17,3 |
| 80 | 3,5 | 19,7 |

Fíjate en la fila de 10. Solo has perdido tres décimas. Ni lo notas. Pero ya estás apretando la madera con 3,5. El error **avisa** por el lado, mucho antes que por delante.

Por eso la mano de P9.1 miraba la fuerza de lado, y no la otra.

---

## Parte 4 · Atrancado

### 4.1 · La cuenta de mi madre

Lo que aprietas de lado, roza. Y roza lo que aprietas, por $\mu$. Para que el cajón se abra, lo que tira tiene que ganar a lo que roza:

$$F \cos a > \mu \, F \sin a$$

Mira esa línea un momento. Hay una $F$ a la izquierda. Y hay una $F$ a la derecha. Tachas las dos:

$$\cos a > \mu \sin a$$

**La fuerza no está.** Se ha ido.

*(El «Tu turno 3»: `np.cos(angulo) > mu * np.sin(angulo)`. Contesta `True` o `False`.)*

Eso es Nicasio, sentado en el suelo con un tirador. Tirar el doble abre el doble. Y también roza el doble. No adelantas nada.

![Lo que queda para abrir según lo torcido que tires. Tres curvas, tirando con diez, veinte y cuarenta. Empiezan a alturas muy distintas, y acaban las tres en el mismo punto, a 63 grados](imagenes/C9.1_tires_lo_que_tires.png)

Con madera vieja, las tres curvas mueren en el **mismo** sitio. Pasados los 63 grados y pico, no hay toro que valga.

| Materiales | $\mu$ | Se atranca desde… |
|---|---|---|
| Guía con ruedas | 0,05 | 88 grados |
| Madera encerada | 0,2 | 79 |
| Madera vieja | 0,5 | 64 |
| Madera hinchada por la humedad | **1** | **46** |

La última fila son mis cuarenta días de lluvia. Y la segunda, el cabo de vela.

No me fié de la cuenta, y construí el cajón en el simulador. Una caja entre dos paredes de madera vieja. Tiré con 10 newtons, con 40 y con 160. Con los tres se abre a 62 grados. Y con ninguno a 64.

A esto los ingenieros lo llaman **autobloqueo**. Y a veces lo buscan. Es lo que impide que el gato del coche se baje solo contigo debajo.

### 4.2 · Los dos tiradores

Me quedaba una espina. Nosotros no tirábamos torcido. Tirábamos **derechos**. Pero cada uno de **su** tirador. ¿Por qué se atrancaba?

Porque si tiras de un lado, el cajón se gira un pelín, y se clava de esquina a esquina. Como cuando metes una regla atravesada en una caja.

Lo probé también. El cajón, con el tirón recto, pero 10 centímetros a un lado:

| El cajón | Se atranca si $\mu$ pasa de… |
|---|---|
| 80 de ancho y 40 de fondo | 0,5 |
| 60 de ancho y 40 de fondo | 0,67 |
| 40 por 40 | 1 |
| 40 de ancho y 60 de fondo | ni con 1,2 |

Es el fondo, dividido entre el ancho. Un número tan limpio que lo repetí, por si me había equivocado. Y otra vez, da igual la fuerza.

El cajón de los manteles era ancho y corto. El peor. Hazle caso a mi madre: tira del **medio**, o de los dos tiradores a la vez.

> **Buen sitio para parar.** Casi todo te deja hacer una sola cosa. Lo que no va por ahí, aprieta. Y si aprietas torcido, más fuerza no abre más.

---

## Parte 5 · Ceder, pero no demasiado

### 5.1 · Un número

Ahora sí, el muro.

La mano quiere ir por un sitio. La guía la aparta 1 milímetro. El brazo, que es duro, empuja para volver. ¿Con cuánto? Depende de lo duro que sea. Lo han medido: **2,2 newtons por milímetro**. Es la **dureza**, $k$.

Faltan $x$ milímetros por ceder. La mano nota una fuerza de $k \cdot x$. Y se aparta $c$ milímetros por cada newton. O sea, $c \cdot k \cdot x$. ¿Cuánto falta ahora?

$$x - c \, k \, x = (1 - c \, k) \, x$$

Faltan 10 milímetros. Dureza 2, y cede 0,25. Nota 20 newtons, y se aparta 5. Faltan **5**. En el paso siguiente, nota 10 y se aparta 2,5. Faltan 2,5. La mitad, cada vez. Y el número es 1 − 0,25 · 2 = **0,5**.

*(El «Tu turno 4»: `1 - cede * dureza`.)*

En cada paso, lo que falta se multiplica por **ese** número. Siempre por el mismo. Todo lo que le va a pasar a la mano está ahí dentro.

### 5.2 · Cuatro mundos

![Cuatro gráficas de lo que falta por ceder, paso a paso. Sin ceder, una línea plana en diez. Cediendo 0,23, baja suave a cero. Cediendo 0,82, salta por encima y por debajo, cada vez menos. Cediendo 1, los saltos son cada vez más grandes](imagenes/C9.1_cuatro_mundos.png)

- **Por 1.** No cede. El error se queda ahí, y la fuerza también. Nicasio.
- **Por 0,5.** Cada paso arregla la mitad. Lo que quieres.
- **Por −0,8.** Negativo: se ha **pasado** al otro lado. Pero un poco menos lejos que antes. Tiembla, y acaba bien.
- **Por −1,2.** Se pasa, y cada vez **más** lejos. Explota.

Te suena, ¿verdad? Es C3.3. La red que bajaba la cuesta a zancadas demasiado largas. No se parece. Es **la misma cuenta**. Una red que corrige de más, y una mano que cede de más, fallan por lo mismo.

También te pasa a ti. Vas por un pasillo estrecho y viene alguien de frente. Te apartas a la izquierda. Él también. Los dos corregís. Los dos os pasáis. Y ahí estáis, bailando.

### 5.3 · Hasta dónde

La frontera está en −1. Y eso es que $c \cdot k$ llegue a 2:

$$c < \frac{2}{k}$$

*(El «Tu turno 5»: `2 / dureza`.)*

Con nuestro brazo: 2/2,2 = **0,91** milímetros por newton.

Vuelve a la montaña de P9.1. La mano probó siete maneras de ser blanda, a ciegas, sin conocer esta cuenta. Con 0,5 abría todos los cajones. Con 1, que ya pasa de 0,91, la mitad. Con 2, casi ninguno.

Y mira qué fino. ¿Cuál es la **mejor** de todas? La que arregla el error de un solo golpe. La que multiplica por **cero**. Eso es $c = 1/k$. Con 2,2, sale 0,45. La mano se había quedado con 0,5. Ella no sabía dividir. Había abierto cajones.

### 5.4 · Contra el metal

| Contra qué | Dureza | Lo más que puede ceder en cada paso |
|---|---|---|
| Una esponja | 0,5 | 4 milímetros por newton |
| Nuestro brazo, con la mano | 2,2 | 0,91 |
| Un brazo con pinza de acero | 20 | 0,1 |
| Metal contra metal | 200 | **0,01** |

Cuanto más duro es el mundo, menos puedes ceder cada vez. Contra metal, una centésima de milímetro. Tardaría una eternidad.

Por eso tienes carne en las yemas. Y por eso a las manos de robot les ponen goma. No es solo para que agarre. Es para que el mundo sea **más blando**, y al cerebro le dé tiempo.

---

## Parte 6 · ¿Y la cámara?

Hoy, casi nada. Y es la gracia de la etapa 9.

La cámara ve el cajón, el mueble y el tirador. Pero la guía está **dentro**. En P9.1, tres cajones que salían hacia tres sitios distintos daban la misma foto, punto por punto.

El ojo le dice dónde agarrar. Por dónde tirar se lo dice el cajón. Con la fuerza.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| «No se abre: tiraré más fuerte» | Si está atrancado, da igual | Tira en otra dirección |
| Empeñarse en una posición contra algo duro | Un milímetro de error son muchos newtons | Cede, según la fuerza |
| Ceder mucho, «para ir seguros» | Tiembla, o explota | Menos de `2 / dureza`, y con margen |
| Olvidarse del cero del sensor | Cree que siempre la empujan | Apúntalo en el aire, antes de tocar |

---

## Parte 8 · Lo que está simplificado

**La cuenta supone que la mano obedece al instante.** Y nuestro brazo llega tarde. ¿Cuánto cambia eso? Mucho. Rehíce la cuenta con una mano que corrige según lo que notó **un paso antes**. El límite baja a la **mitad**. Con dos pasos de retraso, a menos de la tercera parte. Quien se entera tarde tiene que corregir poquito.

**Los cajones de P9.1 no se atrancan.** Su roce es siempre de 6 newtons. Los de verdad rozan más cuanto más aprietas.

**La dureza no es un solo número.** El brazo estirado es más blando que recogido.

---

## Parte 9 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| En el 2, con 30 grados te salen 10 y 17,3 | Los has puesto al revés. Primero el coseno |
| En el 3, todo sale `True` | El ángulo tiene que ir en radianes. En el cuaderno ya viene así: no lo conviertas otra vez |
| En el 4, las cuatro gráficas suben | Falta el `1 -` |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Grado de libertad | Una de las cosas que algo puede hacer. Suelto, seis |
| Restricción | Cada una de las que le quitan |
| Autobloqueo | Cuando, tires lo que tires, gana el roce |
| Dureza, o rigidez | Los newtons que hacen falta para apartar algo un milímetro |
| Inestable | Que cada corrección empeora las cosas |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Contar lo que te deja | Parte 2 |
| 3. La fuerza que sirve | Partes 3 y 4 |
| 4. Ceder, pero no demasiado | Partes 1 y 5 |
| 5 y 6. Errores típicos y lo simplificado | Partes 7 y 8 |
| 7. Palabras nuevas | Parte 10 |

Hora y media, y cinco «Tu turno», todos de una línea. El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: tres hombres sudando, uno con un tirador en la mano. Y una mujer con un cabo de vela.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** En P9.2, una puerta con manilla. Ahí el camino ya no es recto. Si hoy algo se te resiste, será eso de que la fuerza desaparece de la cuenta. Pon un libro en la mesa y empújalo de lado con un dedo. Ahora ve inclinando el dedo, como si quisieras clavarlo en la mesa. Llega un momento en que no se mueve. Empuja más fuerte.
