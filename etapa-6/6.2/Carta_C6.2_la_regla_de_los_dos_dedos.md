# Carta del cuaderno C6.2

## Pepitas de sandía

*Para leer antes de abrir `C6.2_la_regla_de_los_dos_dedos.ipynb`. Va después de la carta de P6.2.*

---

Querido nieto:

En agosto, después de comer sandía, mi hermano y yo hacíamos concurso de pepitas.

Coges una pepita mojada, la aprietas entre el pulgar y el índice, y sale disparada. Ganaba el que diera al gallinero. Yo apretaba cada vez más. Me ponía rojo. Él, tan fresco, colocaba la pepita **un poco torcida**, hacía un pellizco de nada, y le daba al gallo.

—Tú empujas —me decía—. Yo **apunto**.

Me gané muchas tardes de rabia. Y tenía razón.

Hoy la pregunta es la contraria. No cómo disparar una pepita, sino cómo **no** dispararla. Dos dedos, una cosa en medio. ¿Se queda o sale volando? En P6.2 hacía falta un ordenador para saberlo. Con dos dedos basta **una regla de dibujo**. Es de 1986, la encontró un ingeniero llamado Van-Duc Nguyen, y cabe en una frase.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De C4.4 y P6.2:** el cono de roce son todas las fuerzas que un dedo puede hacer sin resbalar.
>
> **De C6.1:** para estar quieto hacen falta fuerzas que sumen cero y pares que sumen cero.
>
> **De C3.6:** el producto escalar de dos flechas de largo 1 vale 1 si apuntan igual y 0 si están a escuadra.

---

## Parte 1 · El muro

Dos dedos aprietan una caja por los lados. Aguanta.

Los mismos dedos, la misma fuerza, una cuña. Sale disparada.

Aprietas más, para que no se vaya. Y se va **más lejos**.

> **Si apretar no lo arregla, ¿qué lo arregla?**

---

## Parte 2 · El ángulo del cono

### 2.1 · Un triángulo

Aprietas de frente con una fuerza $N$. Gracias al roce, también puedes tirar de lado. ¿Cuánto? Como mucho, `roce` por $N$. Un pelo más, y resbalas.

Dibuja las dos. Hacia delante, $N$. Hacia un lado, `roce` · $N$. Es un triángulo, y la fuerza entera es el lado inclinado. ¿Cuánto se tumba?

$$\text{ángulo} = \arctan(\text{roce})$$

Fíjate en lo que **falta** en la fórmula: la $N$. Aprietes mucho o poco, el triángulo crece entero, y el ángulo es el mismo. Es lo primero que descubrió mi hermano.

### 2.2 · Unos cuantos

| Material | Roce | El cono se abre, a cada lado |
|---|---|---|
| Hielo | 0,05 | 2,9° |
| Plástico | 0,3 | 16,7° |
| Madera | 0,4 | 21,8° |
| Goma | 1,0 | 45° |

En el hielo el cono es casi una raya. Solo puedes empujar de frente, y con mucho tino. En la goma es un embudo: empujes como empujes, agarras.

¿Te suenan esos ángulos? Son los de la cuesta de C4.4. A 21,8 grados resbalaba la caja de madera. Es el mismo número, visto desde el otro lado. Allí se inclinaba el suelo. Aquí se inclina tu empujón.

*(El «Tu turno 1» es `np.degrees(np.arctan(roce))`. Con roce 1, 45 grados.)*

---

## Parte 3 · La pepita

### 3.1 · La recta que los une

Dos dedos, y nada más tocando. Para que la cosa esté quieta, dos ceros (C6.1).

El de las fuerzas dice: los dos empujan **igual de fuerte y en sentidos contrarios**.

El de los pares dice: y además, **a lo largo de la misma recta**. Si no, es el lápiz de ayer, y gira.

Junta las dos cosas. Solo hay una manera: que cada dedo empuje **justo hacia el otro**, por la recta que los une. No es que convenga. Es que no hay más.

Y ahora, la pregunta de cada dedo: ¿puedo empujar en esa dirección sin resbalar? Si la cara está a escuadra con la recta, empuja de frente. Sin problema. Si la cara está inclinada 15 grados, empuja tumbado 15 grados. ¿Le caben en el cono? Si sí, aguanta. Si no, **resbala**.

![Tres piezas apretadas por dos dedos, con el cono de cada dedo dibujado y la recta que los une. Con las caras rectas y con las caras inclinadas 15 grados, la recta pasa por dentro de los dos conos. Con 35 grados se sale de los dos](imagenes/C6.2_dentro_de_los_dos_conos.png)

> **Dos dedos sujetan una cosa si la recta que los une pasa por dentro de los dos conos.**

Esa es la regla. Una regla que se comprueba con una regla.

*(El «Tu turno 2» la escribe: las dos inclinaciones tienen que ser menores que el ángulo del cono. Las **dos**, con `and`. Con 10 y 25 grados y un cono de 20, no vale: basta un dedo que resbale.)*

### 3.2 · ¿Acierta?

El cuaderno monta la prueba en el simulador. Una pieza con las caras inclinadas, sobre una mesa sin roce. Dos bolas que la aprietan. Y mide cuántos milímetros se escapa en un segundo. Yo añadí dos filas:

| Roce | Inclinadas | Cono | La regla dice | Se escapa |
|---|---|---|---|---|
| 0,4 | 0° | 21,8° | aguanta | 0,0 mm |
| 0,4 | 15° | 21,8° | aguanta | 0,1 mm |
| 0,4 | 20° | 21,8° | aguanta | 0,1 mm |
| 0,4 | **21,5°** *(mía)* | 21,8° | aguanta | 0,0 mm |
| 0,4 | **22°** *(mía)* | 21,8° | se escapa | **37 mm** |
| 0,4 | 24° | 21,8° | se escapa | 58 mm |
| 0,4 | 35° | 21,8° | se escapa | 86 mm |
| 1,0 | 35° | 45,0° | aguanta | 0,5 mm |

Mira las dos mías. **Medio grado** más, y pasa de no moverse a volar casi cuatro centímetros.

No hay término medio. Y una cuenta de un renglón, de hace cuarenta años, sabe dónde está la raya. Me sigue pareciendo un milagro pequeño.

La última fila es la misma cuña que la de encima. Con las yemas de goma. Ahora se queda.

### 3.3 · Más fuerte

¿Y lo de apretar? Cogí la cuña de 24 grados, la que se escapa, y fui doblando la fuerza. Luego hice lo mismo con la de 20, la que aguanta:

| Newtons por dedo | La de 24° vuela | La de 20° se mueve |
|---|---|---|
| 0,5 | 37 mm | 0,02 mm |
| 1 | 46 mm | 0,06 mm |
| 2 | 58 mm | 0,06 mm |
| 4 | 75 mm | 0,13 mm |
| 8 | **95 mm** | 0,27 mm |

En el sitio malo, cada vez más lejos. En el bueno, dieciséis veces más fuerza y no llega ni a un tercio de milímetro.

> **Apretar más no arregla un mal sitio. Lo empeora.**

Y tú lo sabes con el jabón de la ducha. Lo sabes, y aprietas.

### 3.4 · Un respiro

> **Buen sitio para parar.** El roce da un ángulo. Dos dedos solo pueden empujar uno hacia el otro. Si esa recta cabe en los dos conos, aguanta. Si no, vuela, y más lejos cuanto más aprietes.

---

## Parte 4 · Por dónde coger esto

### 4.1 · Al revés

Hasta ahora te daban los dedos. En la vida te dan **la cosa**. Un martillo encima de la mesa. ¿Por dónde lo cojo?

Con un ordenador se puede ser bruto. Se ponen 90 puntos en el borde de la silueta. Se prueban **todas las parejas**. Son 4.005 (90 · 89 / 2: cada pareja, una vez). A cada una se le pasa la regla.

De cada punto se sabe dónde está y hacia dónde mira la cara, con una flecha de largo 1 hacia **dentro**. La recta entre los dos puntos es otra flecha. Solo falta el ángulo entre ellas.

### 4.2 · El ángulo entre dos flechas

Eso ya lo tienes, de C3.6. El producto escalar dice cuánto se parecen. Con flechas de largo 1 da el **coseno** del ángulo. Y `arccos` le da la vuelta: le das el coseno y te devuelve el ángulo.

```text
(1, 0) con (1, 0):    1·1 + 0·0 = 1    arccos →  0°
(1, 0) con (0, 1):    1·0 + 0·1 = 0    arccos → 90°
(1, 0) con (0,6, 0,8): 0,6             arccos → 53°
```

*(El «Tu turno 3» es solo `np.dot(hacia_dentro, recta)`. Lo demás ya está puesto. El `np.clip` que verás al lado es un seguro: a veces el redondeo da 1,0000001, y `arccos` de eso se queja.)*

### 4.3 · Todas

![Las siluetas de una caja, una cuña, un huevo y un martillo, con una raya verde por cada pareja que cumple la regla. Con roce 0,2 son 348, 83, 106 y 152. Con roce 0,6 son 788, 407, 884 y 305](imagenes/C6.2_todas_las_parejas.png)

Cada raya verde es un agarre que funciona. Arriba, con poco roce. Abajo, con más.

Párate en la **cuña** de arriba. Por los lados inclinados, ni una raya. Se tuercen casi 22 grados, y el cono solo tiene 11. Hay que cogerla de arriba abajo. Con más roce, ya valen los lados.

Y en el **huevo**. Dos manojos: a lo ancho y a lo largo. En los sitios donde las caras se miran de frente. Es como lo coge cualquiera, y nadie se lo ha pensado.

### 4.4 · Con margen

¿Y cuál cojo? Porque una yema nunca cae justo donde se le manda. La buena es la que tiene **más margen**: la que aguantaría aunque te equivoques unos grados.

Si el cono mide 21,8 y la cara está torcida 3, te sobran 18,8. Eso es el margen. Y manda el peor de los dos dedos.

*(El «Tu turno 4» pide la de más margen. `max(lista, key=lambda pareja: pareja[2])`. El `lambda` es una receta de un renglón, sin nombre: «dada una pareja, fíjate en el tercero». Se cuenta desde cero, así que el tercero es el `[2]`.)*

### 4.5 · La mejor no es la mejor

El cuaderno dibuja la mejor de cada figura. Y la del martillo es para reírse. Lo coge por **un pico de la cabeza**, a casi dos centímetros del medio.

¿Por qué? El cuaderno te da una razón, y es buena: la regla solo sabe de resbalones. No sabe del peso.

Pero hay otra, y la encontré contando. Miré cuántas parejas se quedaban a menos de 3 grados de la mejor:

| Figura | Casi tan buenas como la mejor |
|---|---|
| Caja | 105 |
| Cuña | 27 |
| Huevo | 10 |
| Martillo | 28 |

Ciento cinco, casi empatadas. Que gane una es una **lotería**. Gana aquella en la que los 90 puntos han caído, por casualidad, uno justo enfrente del otro.

Así que para elegir hace falta otra pregunta. Y la tienes desde ayer: de las que casi empatan, la que pase **más cerca del centro de gravedad**. En la caja sale la del medio. En la cuña, también.

¿Y en el martillo? Depende de dónde creas que está el peso. Si te fías de la silueta, el centro cae en el mango. Pero la cabeza es de acero y el mango, de madera. Hice el balancín de C6.1 con los pesos de verdad, y el centro se va **a la cabeza**. Y entonces la pareja que sale es la que coge la cabeza por la mitad.

Ahí se lleva muy bien un martillo. Se lleva. ¿Y clavar? Para clavar lo coges por la otra punta, **lo más lejos posible** del peso, a propósito, para que el par trabaje por ti. Cada nota contesta a su pregunta, y ninguna sabe para qué quieres tú el martillo.

El ojo ve la silueta. No ve el acero. Hasta que alguien se lo cuenta.

> **Una nota buena para una cosa no es una nota buena para todo.**

---

## Parte 5 · ¿Cuántos dedos hacen falta?

| | Sin nada de roce | Con roce |
|---|---|---|
| Una cosa plana, en la mesa | 4 | 2 |
| Una cosa en el aire | 7 | 3, o 2 si las yemas son blandas |

Los números de la izquierda los empezó un ingeniero alemán, Franz Reuleaux, en **1876**. No había robots. Había relojes y máquinas de coser, y alguien quería saber cómo se fija una pieza.

¿De dónde salen? En la mesa, una cosa puede moverse de tres maneras: adelante, de lado y girar. En el aire, de seis (los seis ceros de C6.1). Y hace falta **uno más**, porque los dedos empujan y no tiran.

Con una sola dimensión se ve claro. Una cuenta de collar en un hilo se mueve de una manera: a lo largo. ¿Cuántos dedos para que no se mueva? Uno por delante no basta, se va hacia atrás. **Dos**. Una manera de moverse, y uno más. En la mesa, 3 y uno, 4. En el aire, 6 y uno, 7.

(Las cosas redondas no se dejan. Un disco siempre puede girar sobre sí mismo, le pongas los dedos que le pongas.)

El roce **ahorra dedos**. Por eso las yemas de los robots llevan goma. Y las tuyas, surcos.

¿Y por qué dos dedos duros no bastan en el aire? Porque la cosa gira alrededor de la recta que los une, como un pollo en un asador. Coge un libro por el canto con las puntas de dos lápices. Se vuelca. Ahora con las yemas. Se queda. La yema blanda toca en una mancha, y la mancha frena el giro.

---

## Parte 6 · ¿Y la cámara?

¿De dónde sale la silueta? De **una foto**.

Así trabajan muchas pinzas en las fábricas. Una cámara mira desde arriba. Se saca el borde de la pieza. Se buscan las parejas que cumplen la regla. Y a por la mejor. Hoy has hecho el corazón de ese programa en veinte renglones.

¿Y qué no ve la cámara? El **roce**. Una pieza de acero seca y la misma con aceite tienen la misma silueta. Por eso se pide margen. Y, cuando se puede, se toca antes. Es lo de C4.4.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Apretar más cuando algo se escurre | Sale disparado | Cambia de sitio |
| Buscar el centro de la forma | En una cuña da igual lo centrado que estés | Busca caras a escuadra con la recta |
| Fiarse del roce de una tabla | Con aceite o polvo puede ser la mitad | Pide margen |
| Olvidar el peso | Lo coges por la punta y cabecea | Cerca del centro de gravedad |

---

## Parte 8 · Lo que está simplificado

**Todo plano, y dos dedos.** Con tres o más, la regla no vale, y hay que volver a la cuenta de P6.2.

**Los dedos siempre caben.** Nadie ha mirado si la mano entra por ahí, o si choca con la mesa. En la etapa 7 será la mitad del problema.

**El roce es un número fijo.** En las cosas de verdad cambia con la presión, con la humedad y con lo deprisa que resbale.

---

## Parte 9 · Por dentro, y si algo se atasca

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `apretar_cuna(una, otra, roce)` | Una pieza con las caras inclinadas, sin gravedad, entre dos bolas que empujan con 2 newtons |
| `silueta(nombre)` | 90 puntos del borde, y en cada uno la flecha hacia dentro |
| `for b in range(a)` | Cada pareja, una sola vez |

| Qué ves | Qué pasa |
|---|---|
| La regla dice que aguanta y sale volando | Has puesto `or` en vez de `and` |
| Ninguna raya verde en ninguna figura | Has cambiado una de las dos flechas de sentido. La recta va hacia el otro dedo, y para el segundo hay que darle la vuelta |
| `la_mejor` devuelve un número y no una pareja | Has pedido el `max` del margen, y no de la lista |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Agarre antipodal | Dos dedos enfrentados, cada uno dentro del cono del otro |
| Margen | Cuánto te puedes equivocar sin que falle |

Vuelven en la etapa 7, cuando la mano tenga que elegir por dónde coger cosas que no ha visto nunca.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. El ángulo del cono | Parte 2 |
| 3. La pepita de limón | Partes 1 y 3 |
| 4. Por dónde coger esto | Parte 4 |
| 5. ¿Cuántos dedos hacen falta? | Parte 5 |
| 6. Y la cámara | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 7 y 8 |
| 9 y 10. Por dentro y palabras | Partes 9 y 10 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: una pepita de sandía volando hacia un gallo, y un niño que la había puesto un poco torcida.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Todos los agarres de estos días eran para el mismo cubo. ¿Y si mañana pesa el doble? ¿Y si está mojado? En P6.3 la mano va a entrenar con cubos malos adrede. Si hoy algo se te resiste, será por qué los dos dedos solo pueden empujar por la recta que los une. Coge un boli, apriétalo entre dos dedos por sitios que no estén enfrentados, y verás cómo te lo explica él, girando.
