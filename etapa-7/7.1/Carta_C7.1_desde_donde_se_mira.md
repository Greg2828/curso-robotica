# Carta del cuaderno C7.1

## ¿Tu izquierda o la mía?

*Para leer antes de abrir `C7.1_desde_donde_se_mira.ipynb`. Va después de la carta de P7.1.*

---

Querido nieto:

—¿Dónde están las tijeras?

—En el cajón de la izquierda.

Llevo cincuenta años casado, y esa conversación la he tenido unas cuatro mil veces. Abro el cajón de la izquierda. No están. Lo digo. Y desde la otra punta de la cocina, tu abuela, que está **de frente**, suspira:

—De **mi** izquierda.

Nadie ha mentido. Nadie se ha equivocado de cajón. La frase estaba bien, y le faltaba media. Le faltaba decir **desde dónde**.

En un robot hay muchos «desde dónde»: la mesa, la mano, el ojo, la yema. Cada uno tiene su izquierda. Y la mitad de los disgustos de una fábrica con robots son esa conversación, con una pinza de treinta kilos en vez de un cajón.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P3.6:** para girar un punto alrededor de un centro se resta, se gira y se suma.
>
> **De C6.6:** en dos giros seguidos, el primero se escribe a la derecha.
>
> **De C1.2 y C1.3:** la aceleración es lo deprisa que cambia la velocidad. Y la fuerza va con la aceleración.

---

## Parte 1 · El muro

«El vaso está a 30 por delante».

¿Por delante de quién?

> **¿Cómo se apunta un sitio para que lo entienda cualquiera?**

---

## Parte 2 · Un marco

### 2.1 · Un sitio y tres flechas

Un **marco** es un sitio desde el que se mide, y tres flechas: delante, izquierda y arriba. Tú llevas uno puesto. Cuando te giras, tu izquierda se gira contigo.

La mano tiene el suyo. La mesa, el suyo, y ese no se mueve.

![Tres marcos: la mesa, una mano girada 30 grados y otra girada 110. Cada mano tiene un punto azul cien milímetros por delante. En la mesa son dos puntos muy distintos](imagenes/C7.1_cien_milimetros_delante.png)

Los dos puntos azules son «100 milímetros por delante». Para la mano, **el mismo**. En la mesa, dos sitios distintos: (207, 90) y (226, 214).

### 2.2 · De la mano a la mesa

La mano sabe que el punto está a 100 por delante. ¿Dónde está en la mesa? Primero se **gira**, para ponerlo en las flechas de la mesa. Luego se **suma** el sitio de la mano:

$$\text{en la mesa} = R \cdot \text{punto} + \text{sitio}$$

A mano, con la mano en (200, 50) y girada 90 grados a la izquierda. «Por delante», para ella, es la izquierda de la mesa:

```text
el punto:          (100, 0)
girado 90°:        (0, 100)
más el sitio:      (0 + 200, 100 + 50) = (200, 150)
```

*(El «Tu turno 1»: `giro @ punto + sitio`. Ese es el número del corrector.)*

Es el camino de vuelta de P7.1. Allí ibas de la mesa a la mano: restabas, y deshacías el giro. Aquí giras, y sumas. Al revés, y en el orden contrario. Como los calcetines y los zapatos.

---

## Parte 3 · Todo en una tabla

### 3.1 · El 1 del final

Girar y sumar son dos cuentas. Con un marco, bien. Con cuatro seguidos, un lío.

Hay un truco, y lo usan todos los robots del mundo. Al punto se le añade un **1** al final. Y el giro y el sitio se meten en una sola tabla de 4 × 4:

$$T = \begin{pmatrix} R & \text{sitio} \\ 0\ 0\ 0 & 1 \end{pmatrix}$$

¿Para qué el 1? Es el que coge la columna del sitio. Mira solo la primera fila, con el ejemplo de antes. En la tabla pone (0, −1, 0, **200**), y el punto es (100, 0, 0, **1**):

```text
0·100 + (−1)·0 + 0·0 + 200·1 = 200
```

El giro ha hecho su parte, y el 1 ha **sumado** el 200. Todo de un tirón. Ahora `T @ punto` gira y suma a la vez.

### 3.2 · La dirección del sobre

Para encadenar marcos se multiplican las tablas. ¿En qué orden?

Lee la dirección de una carta. *Puerta B, tercer piso, calle Mayor, número 12, el pueblo*. Cada cosa está dicha **desde** la siguiente. La puerta B… ¿de dónde? Del tercero. El tercero… ¿de dónde? Del número 12.

El ojo está atornillado a la mano: `mano_ojo` dice dónde está **en la mano**. La mano está en la mesa: `mesa_mano`. ¿Y el ojo, en la mesa? Se juntan, y lo de en medio se toca y desaparece:

```text
mesa_mano @ mano_ojo   =   mesa_ojo
     └──────┘
     se tocan
```

*(El «Tu turno 2» es `mesa_mano @ mano_ojo`.)*

### 3.3 · El viaje del ojo

El cuaderno deja la mano quieta en su sitio, y solo la **gira**:

| La mano gira a… | El ojo está en… |
|---|---|
| 0° | (100, 50, 200) |
| 45° | (129, −21, 200) |
| 90° | (200, −50, 200) |

La mano no se ha movido. El ojo ha viajado **14 centímetros**. Pasa con cualquier cosa atornillada en la punta. Haz la prueba con una escoba al hombro en un pasillo.

Y si multiplicas al revés sale (53, 50, 71). El programa **no da error**. Da otro sitio, tan tranquilo. Por eso ayuda poner nombres así. Si lo de en medio no coincide, está mal, y se ve antes de que se mueva nada.

---

## Parte 4 · El camino de vuelta

### 4.1 · Deshacer

El ojo ve el vaso 300 milímetros por delante de él. ¿Dónde está en la mesa? Eso ya lo sabes.

¿Y al revés? Una cosa de la mesa, ¿dónde la ve el ojo? Hay que **deshacer** la tabla. Primero se quita lo sumado, y luego se deshace el giro. Los zapatos antes que los calcetines:

$$T^{-1} = \begin{pmatrix} R^T & -R^T\,\text{sitio} \\ 0\ 0\ 0 & 1 \end{pmatrix}$$

La $R^T$ es la de girar al revés: la misma, con filas y columnas cambiadas. Y el sitio lleva un menos, porque se quita. ¿Por qué va también multiplicado por $R^T$? Porque hay que decir ese «quitar» **con las flechas nuevas**.

*(El «Tu turno 3»: `tabla(giro.T, -giro.T @ sitio)`. El corrector multiplica tu tabla por la de antes, y tiene que salir la que no hace nada: unos en la diagonal y ceros en lo demás.)*

El cuaderno hace la ida y la vuelta con un vaso, y sale el mismo punto. Es una prueba que conviene hacer siempre. Si te vas y no vuelves al mismo sitio, algo está mal.

### 4.2 · Medio grado

Lo que da miedo está en las tres últimas líneas. El ojo está bien puesto, en su sitio, pero **un poco torcido**. Y nadie lo ha apuntado. ¿Cuánto se equivoca la mano?

| El ojo, torcido… | La mano va a parar a… |
|---|---|
| 0,5° | 4 mm de donde está el vaso |
| 1° | 8 mm |
| 2° | 16 mm: ya no lo coge |

Medio grado. Eso no se ve. Ni tú, ni el que lo atornilló.

Comparé qué es peor. Si el ojo está **corrido** 5 milímetros, la mano falla por 5. A cualquier distancia. Si está **torcido** medio grado, falla según lo lejos que mire: 4 milímetros a medio metro, 9 a un metro, 17 a dos metros. Correrse es un error de sastre. Torcerse es un error de artillero.

Por eso existe el tema 7.5. Consiste, entero, en averiguar esa tabla.

> **Un sitio sin decir desde dónde no significa nada.**

> **Buen sitio para parar.** Un marco es un sitio y tres flechas. Una tabla de 4 × 4 gira y suma a la vez. Las tablas se encadenan por lo que se toca. Y se deshacen.

---

## Parte 5 · La curva que arranca y frena

### 5.1 · Seis deseos

En P7.1 usaste $10t^3 - 15t^4 + 6t^5$. ¿De dónde ha salido **eso**?

De pedir. Se le piden seis cosas:

- salir de 0, y llegar a 1;
- que la **velocidad** sea 0 al salir, y al llegar;
- que la **aceleración** sea 0 al salir, y al llegar.

Seis condiciones. Seis números por ajustar. Los tres primeros salen 0, y los otros tres son 10, −15 y 6. No los eligió nadie. Son los únicos que cumplen los seis deseos.

Comprueba uno, el de llegar: en $t = 1$, 10 − 15 + 6 = **1**.

### 5.2 · Lo deprisa que va

Y el de la velocidad. La derivada de `t**3` es `3 * t**2`. El exponente baja y se queda uno menos. Con los tres:

$$30t^2 - 60t^3 + 30t^4$$

En $t = 1$: 30 − 60 + 30 = **0**. Llega parada. En $t = 0{,}5$: 7,5 − 7,5 + 1,875 = **1,875**.

*(El «Tu turno 4» es esa línea, y esos son los números del corrector.)*

![Tres gráficas del mismo viaje, de golpe y suave. En la velocidad, la de golpe es un rectángulo y la suave una campana que llega a 1,9. En la aceleración, la suave sube, baja y vuelve a cero](imagenes/C7.1_la_curva.png)

La suave corre casi el **doble** en medio del camino. Es lo que paga. El tiempo que pierde al salir y al llegar lo tiene que recuperar por algún sitio. A la cuarta parte del tiempo, solo ha hecho **una décima** del camino.

---

## Parte 6 · El doble de prisa

«Hazlo en la mitad de tiempo». ¿Qué cuesta?

La velocidad se dobla, claro. ¿Y la fuerza? La fuerza va con la **aceleración**. Y ahí el tiempo entra **al cuadrado**:

$$\text{aceleración máxima} = 5{,}77 \cdot \frac{\text{distancia}}{\text{tiempo}^2}$$

¿Por qué al cuadrado? Porque pasan dos cosas a la vez. Tienes que llegar al **doble** de velocidad, y tienes la **mitad** de tiempo para hacerlo. Dos por dos.

Una mano de 750 gramos, a medio metro, con un vaso lleno:

| En… | Aceleración | Fuerza | El agua, dentro del vaso, se inclina |
|---|---|---|---|
| 2 s | 0,7 m/s² | 0,5 N | 4° |
| 1 s | 2,9 | 2,2 N | 16° |
| 0,5 s | 11,5 | 8,7 N | **50°** |
| 0,25 s | 46,2 | 34,6 N | 78° |

*(El «Tu turno 5»: `5.77 * distancia / tiempo**2`, con la distancia en **metros**.)*

De un segundo a medio, cuatro veces más fuerza. De uno a un cuarto, **dieciséis**.

Y mira la última columna. A medio segundo, el agua se pone a 50 grados dentro del vaso. Al suelo. En una fábrica, el tiempo no lo suele poner el motor. Lo pone **lo que llevas en la mano**.

Con sopa se va despacio. Eso tu abuela me lo explicó sin fórmulas.

---

## Parte 7 · ¿Y la cámara?

El ojo es un marco más. Y de los traicioneros. Ve el vaso «300 milímetros por delante», y eso **solo** vale para él. Si la mano gira mientras el ojo mira, el vaso, en la foto, sale corriendo. Y no se ha movido.

Tu cerebro hace esta cuenta cada vez que mueves los ojos. El mundo entero se desplaza por tu retina, y tú lo ves quieto. (Empújate un ojo con el dedo, con cuidado, por fuera del párpado. Esta vez no le has avisado. Y el mundo se mueve.)

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Un sitio sin decir en qué marco | Dos programas se entienden mal, y la mano va a otro lado | Ponlo en el nombre: `vaso_en_la_mesa` |
| Multiplicar las tablas al revés | Sale un sitio, y no es | Lo de en medio se toca |
| Olvidar el 1 del final | No suma el sitio | Punto de **4** números |
| Mezclar metros y milímetros | Mil veces más lejos | Elige uno. MuJoCo usa metros |

---

## Parte 9 · Lo que está simplificado

**La curva es solo una de muchas.** Los brazos industriales suelen acelerar a tope un rato, ir a velocidad fija y frenar a tope. Se llama trapecio. ¿Por qué lo prefieren? Eché la cuenta: con la misma fuerza máxima, repartido en tercios, tarda un **12 por ciento menos**. En mil piezas al día, eso se nota. A cambio, da un tironcito en cada esquina.

**Un tramo cada vez.** Entre tramo y tramo, P7.1 se para. En 8.2 los tramos se unirán sin parar.

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| «matmul: Input operand 1 has a mismatch…» | Le has dado un punto de 3 números a una tabla de 4. Falta el 1 |
| La ida y la vuelta no dan el mismo punto | En el «Tu turno 3», falta el `giro.T` delante del sitio, o el menos |
| Las aceleraciones salen de miles | Le has dado la distancia en milímetros |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Marco | Un sitio y tres flechas desde los que se mide |
| Transformación homogénea | La tabla de 4 × 4 que gira y suma a la vez |
| Encadenar | Multiplicar tablas: de la mesa a la mano, de la mano al ojo |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Un marco | Partes 1 y 2 |
| 3. Todo en una tabla | Parte 3 |
| 4. El camino de vuelta | Parte 4 |
| 5. La curva que arranca y frena | Parte 5 |
| 6. El doble de prisa | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 8 y 9 |
| 9. Palabras nuevas | Parte 11 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: dos personas en una cocina, frente a frente, y un cajón a la izquierda de las dos.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** En P7.2, por fin, la mano cierra los dedos y **levanta** algo. Si hoy algo se te resiste, será el orden de las tablas. No lo memorices. Escribe la dirección de tu casa en un sobre, de la puerta al país, y luego dale la vuelta. Y si no encuentras las tijeras, pregunta de quién es la izquierda.
