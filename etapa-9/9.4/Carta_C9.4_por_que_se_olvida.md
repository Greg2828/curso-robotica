# Carta del cuaderno C9.4

## La manta corta

*Para leer antes de abrir `C9.4_por_que_se_olvida.ipynb`. Va después de la carta de P9.4.*

---

Querido nieto:

De pequeños, mi hermano y yo dormíamos en la misma cama. Y con una sola manta. Era de lana, picaba, y era **corta**.

Si me tapaba los hombros, se me quedaban los pies fuera. Tiraba de ella hacia abajo, y ya tenía los pies calentitos. Y los hombros, helados. Tiraba hacia arriba. Los pies.

Así se me iban las noches de enero. Yo no destapaba los hombros por gusto. Solo estaba tapándome los pies. Pero la manta era **la misma**.

En P9.4, una red que abría cien cajones de cada cien dejó de abrirlos todos, solo porque estaba aprendiendo a girar tapas. Nadie le dijo que olvidara nada.

Hoy vas a ver por qué, con una red tan pequeña que cabe en un papel. Y luego te contaré lo que hizo mi madre con la manta.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C3.3:** una red aprende mirando cuánto falla, y moviendo cada número un poco hacia donde falla menos.
>
> **De C3.6:** el producto escalar de dos flechas dice cuánto se parecen.
>
> **De P9.4:** repasar lecciones viejas mientras se aprende lo nuevo evita el olvido.

---

## Parte 1 · El muro

La red de P9.4 tenía 5.400 números por dentro. Ahí no hay quien mire.

> **¿Por qué aprender lo nuevo estropea lo viejo?**

---

## Parte 2 · Una red de un solo número

La red más pequeña del mundo contesta `mando * entra`. Tiene un mando, y nada más.

Dos lecciones:

- **El cajón.** Cuando entra un 1, contesta 3.
- **La tapa.** Cuando entra un 2, contesta 2.

Un paso de aprendizaje, a mano. El mando está en 0, y toca el cajón. Contesta 0 · 1 = 0. Tenía que contestar 3. El fallo es 0 − 3 = **−3**. El mando se mueve al revés del fallo, un poquito: 0 − 0,1 · (−3) · 1 = **0,3**.

*(El «Tu turno 1»: `fallo = mando * entra - quiere`, y luego `mando - 0.1 * fallo * entra`.)*

Cuarenta pasos de cajón. El mando llega a 2,96. Casi 3. Ya se lo sabe.

Cuarenta pasos de tapa. El mando baja a **1**. Se sabe la tapa de maravilla. ¿Y el cajón? Ahora contesta 1. Falla por 2.

Mira lo que pide cada uno. Para el cajón, el mando tiene que valer 3. Para la tapa, 1. **No puede valer 3 y 1 a la vez.**

Esa es mi manta. Y aquí no hay repaso que lo arregle. No es que la red olvide. Es que no **cabe**.

---

## Parte 3 · Dos números: ahora sí cabe

### 3.1 · El mapa

Dale dos mandos. Contesta `mando_1 * entra_1 + mando_2 * entra_2`. Es el producto escalar.

Y con dos mandos se puede hacer un mapa. Cada punto es una red distinta. Hacia la derecha, más mando 1. Hacia arriba, más mando 2.

¿Qué redes se saben el cajón? Hay muchas. Están todas en una **recta**, la azul. Las que se saben la tapa, en otra, la verde. Y hay un punto donde se cruzan. Ahí vive la única red que se sabe **las dos**.

![Tres mapas con las mismas dos rectas y un círculo en el cruce. En el primero, la red va del cero a la azul, y luego se sale hacia la verde, lejos del cruce. En el segundo va en zigzag de una a otra hasta el cruce. En el tercero baja por la azul, sin salirse, hasta el cruce](imagenes/C9.4_el_cruce.png)

### 3.2 · El camino más corto

Mira el primer mapa. Sale del punto gris, y va derecha a la azul. Se sabe el cajón. Desde ahí practica la tapa, y va derecha a la verde. Se sabe la tapa.

Y se ha **salido de la azul**. En el cajón falla 1,32.

El cruce existe. Está ahí abajo, a dos palmos. Pero ella no lo busca. Solo le han pedido que vaya a la verde, y ha ido por el camino más corto.

> **Se olvida sin que nadie le haya dicho que olvide. Y sin enterarse.**

---

## Parte 4 · Cuánto estropea

Lo bueno es que esto se sabe **antes** de empezar.

Al practicar la tapa, los mandos se mueven hacia donde apunta lo que entra con la tapa. ¿Cuánto cambia eso la respuesta del cajón? Lo que se **parezcan** las dos entradas. Es el producto escalar, dividido entre lo que miden:

$$\text{parecido} = \frac{\text{una} \cdot \text{otra}}{\text{lo que mide una} \cdot \text{lo que mide otra}}$$

Con (3, 0) y (1, 1): el producto escalar es 3. Una mide 3, y la otra, 1,41. 3 / 4,24 = **0,71**. Es el coseno del ángulo que forman. Sale 1 si apuntan al mismo sitio, y 0 si no tienen nada que ver.

*(El «Tu turno 2»: `(una @ otra) / (np.linalg.norm(una) * np.linalg.norm(otra))`.)*

Aprende el cajón, que pide un 3, y luego la tapa, que pide un −1:

| Ángulo entre las dos | Parecido | Falla después en el cajón |
|---|---|---|
| 90 grados | 0 | **0** |
| 75 | 0,26 | 0,46 |
| 45 | 0,71 | 2,21 |
| 30 | 0,87 | 3,12 |
| **15** | **0,97** | **3,76** |

Si no tienen nada que ver, no se tocan. Cuanto más se parecen, más se pisan.

¿No es raro? Lo **parecido** es lo que más se estropea.

Es que aquí piden cosas **contrarias**. Parecidas por fuera, y al revés por dentro. A mí me pasó con el coche del cuñado. Un volante igual que el mío, los mismos pedales, y la marcha atrás donde yo tenía la primera. Casi me llevo por delante la fuente. Con un tractor no me habría equivocado.

---

## Parte 5 · Repasar es ir en zigzag

El remedio es el de P9.4. Una vez la tapa, y una vez el cajón. En los pasos pares, lo nuevo. En los impares, lo viejo. Un número es par si al dividirlo entre 2 no sobra nada.

*(El «Tu turno 3»: `nuevo if paso % 2 == 0 else viejo`.)*

Vuelve al mapa de en medio. Un paso hacia la verde. Un paso hacia la azul. Otro hacia la verde. Cada vez se aleja un poco menos. Y el zigzag la va llevando, sin que nadie se lo diga, **hasta el cruce**.

A los 20 pasos, falla menos de una centésima en las dos.

¿Cuánto hay que repasar? Lo probé con menos:

| Repasa el cajón… | Pasos hasta saberse las dos |
|---|---|
| Una vez de cada 2 | 20 |
| Una de cada 5 | 50 |
| Una de cada 10 | 100 |
| Una de cada 20 | 200 |

Siempre llega. Con repasar un poquito basta. Solo que el tiempo se cuenta en **repasos**. Mira: son siempre diez. Lo que manda no es lo que estudias. Es cuántas veces vuelves atrás.

Y otra. Si las dos rectas son casi paralelas, el cruce está lejísimos y el zigzag es eterno. Con 90 grados entre las dos lecciones, 8 pasos. Con 45, 29. Con 15, 255. Con 4 grados, **3.576**. Aprender a la vez dos cosas que se parecen y se contestan distinto cuesta una barbaridad. Pregúntale a quien estudie portugués y español.

> **Buen sitio para parar.** Todo está en los mismos números. Lo nuevo los mueve sin mirar atrás. Y repasar, aunque sea poco, la lleva al sitio donde caben las dos cosas.

---

## Parte 6 · ¿Y si cada uno tuviera su manta?

Sería lo lógico. Una manta para cada uno. Cada cosa, con sus propios números. No se pisarían nunca. ¿Por qué no hacerlo siempre?

El cuaderno lo prueba. La lista tiene cuatro sitios. La cosa 0 va en los dos primeros. La cosa 1, en los dos últimos. Y ceros en lo demás. La cosa 1, con (5, 7): **(0, 0, 5, 7)**.

*(El «Tu turno 4»: `lista[2 * cosa:2 * cosa + 2] = entra`.)*

Y ahora, la pregunta con trampa. Aprende **solo** el cajón. Y le preguntan por una **puerta**, que se le parece mucho y se contesta casi igual:

| | En la puerta, sin haberla visto, falla | Tras aprender la tapa, falla en el cajón |
|---|---|---|
| Los mismos números para todo | **0,04** | 1,32 |
| Cada cosa, los suyos | 2,80 | **0,00** |

La de abajo no olvida nada. Pero de puertas no tiene ni idea. Tenía que contestar 2,8, y falla 2,8. Contesta cero. Saber de cajones no le ha servido de **nada**.

La de arriba olvida. Pero ya sabía abrir una puerta sin haber visto ninguna.

> **Aprovechar y olvidar son la misma cosa. Que los números se comparten.**

Con mi hermano pasaba igual. Con dos mantas no habría habido peleas. Pero en aquella cama, espalda con espalda, uno le daba **calor** al otro. Y eso, con dos mantas y dos camas, no lo tienes.

---

## Parte 7 · Cuántas lecciones caben

Con un mando no cabían dos lecciones. Con dos, sí. ¿Y con veinte?

Cada lección es una **condición**. Cada mando, algo que puedes mover para cumplirla. Si hay más condiciones que mandos, no hay manera.

*(El «Tu turno 5»: `lecciones <= mandos`.)*

![Lo que falla una red de veinte números según las lecciones que tenga que saberse. Con 2, 5, 10, 15, 18 y 20, falla cero. Con 22, un cuarto. Y a partir de ahí, cada vez más](imagenes/C9.4_cuantas_caben.png)

Hasta 20, las clava todas. Con 22, ya no puede. Y a partir de ahí, peor.

No es que estudie poco. Es que no **caben**. Y el repaso no lo arregla. Reparte el fallo entre todas.

Entonces, ¿cómo cupieron un millón de lecciones en los 5.400 números de P9.4? Porque se **parecían**. Lo comprobé con la red de veinte números. Le di mil lecciones, pero todas mezclas de solo tres cosas distintas. Las aprendió **todas**, sin un fallo. Le di mil sin nada que ver unas con otras, y se quedó como si no hubiera estudiado.

Mil cajones no son mil lecciones. Son una, contada mil veces.

---

## Parte 8 · En la fábrica

Un robot lleva meses poniendo tapas. El cliente quiere que ponga también tapones. Lo fácil es enseñarle los tapones, y encenderlo otra vez. Ya sabes lo que puede pasar con las tapas.

| Qué se hace | Se gana | Se paga |
|---|---|---|
| **Repasar** | No olvida, y aprovecha lo que sabe | Hay que haber **guardado** lecciones de las tapas |
| **Una red aparte** | Lo viejo no se toca | Empieza de cero, y hay que saber cuál usar |
| **Congelar** parte de los números | Lo viejo casi no cambia | Queda menos sitio para lo nuevo |

Me picaba una cuarta salida, y la probé. Vuelve al primer mapa. ¿Y si aprende la tapa, pero **sin salirse de la azul**? A cada paso, le quitas la parte que estropearía el cajón, y das solo la que queda. Es el tercer mapa. Baja por la azul como por una barandilla, y llega al cruce en **10 pasos**, sin fallar el cajón ni un momento.

Es precioso. Y no hace falta guardar las lecciones. Solo hacia dónde apuntaban. Existe, y se investiga. El problema es que cada cosa que sabes te pone una barandilla más. Con dos mandos y dos barandillas, ya no te puedes mover.

De todo esto salen dos costumbres baratas:

- **Guarda siempre lecciones** de lo que ya sabe hacer. Aunque hoy no hagan falta.
- Después de enseñarle algo, **vuelve a examinarlo de lo de antes**. En P9.4, quien solo mirara la tapa habría dicho que todo iba perfecto.

---

## Parte 9 · ¿Y la cámara?

La red de P9.4 tenía una ventaja que estas no tienen. Le decían **qué tenía delante**. Eso lo dice el ojo.

Y ya ves para qué sirve. Dos lecciones que se parecen por dentro, y piden cosas contrarias, se pisan. Si el ojo añade un dato que las distinga, «esto es una tapa», dejan de parecerse tanto. El ángulo se abre. **Ver bien ayuda a no olvidar.**

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El fallo crece sin parar | En `un_paso`, el mando se mueve al revés del fallo: con un **menos** |
| `parecido` da más de 1 | Falta dividir entre lo que miden las dos |
| La lista sale toda a ceros | Faltan los dos puntos: `lista[2 * cosa:2 * cosa + 2]` |

Y las líneas que pueden despistar:

| Línea | Cómo leerla |
|---|---|
| `lecciones[paso % len(lecciones)]` | Va cogiendo las lecciones por turnos. Al acabar, vuelve a la primera |
| `una @ otra` | El producto escalar |
| `np.linalg.lstsq(entra, quiere)` | La red que menos falla, de una vez, en lugar de paso a paso |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Olvido catastrófico | Al aprender lo nuevo se mueven los mismos números, y se pierde lo viejo |
| Interferencia | Que una lección estropee otra. La mide el parecido de lo que entra |
| Capacidad | Cuántas lecciones distintas caben |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Una red de un solo número | Partes 1 y 2 |
| 3. Dos números: ahora sí cabe | Partes 3 y 4 |
| 4. Repasar es ir en zigzag | Parte 5 |
| 5. ¿Y si cada cosa tuviera sus propios números? | Parte 6 |
| 6. ¿Cuántas lecciones caben? | Parte 7 |
| 7. En la fábrica | Parte 8 |
| 8 y 9. Si algo no sale, y palabras nuevas | Partes 10 y 11 |

Hora y cuarto, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una cama, dos hermanos, y una manta de lana que no llega.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Lo que hizo mi madre fue ponerla **atravesada**. Se había cansado de oírnos. Era más larga que ancha, y nadie lo había mirado. Si hoy algo se te resiste, será el mapa de las rectas. Pon el dedo en cualquier punto de la azul. Esa red se sabe el cajón. Muévelo por la azul, despacio, hasta el cruce. ¿Ha dejado de saberse el cajón en algún momento?
