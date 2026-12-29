# Carta del cuaderno C8.1

## La excavadora de Paco

*Para leer antes de abrir `C8.1_dos_barras_y_un_codo.ipynb`. Va después de la carta de P8.1.*

---

Querido nieto:

El verano que trajeron el agua a mi pueblo vino una excavadora. La primera que veíamos. Mi hermano y yo nos pasamos dos semanas sentados en una tapia, mirándola.

La llevaba un hombre que se llamaba Paco. Y era un artista. Con aquel bicho de doce toneladas le quitaba la chapa a un botellín.

Yo le hacía preguntas a gritos.

—¿Por qué no caváis ahí, que está más lejos?

—¡Porque no **llego**!

—¿Y ahí, pegado a las ruedas?

—¡Porque tampoco!

Eso no lo entendí. ¿Cómo no iba a llegar, si estaba al **lado**?

El último día me subió con él. Yo esperaba ver la zanja como desde la tapia, pero mejor. Y Paco casi no la miraba. Tenía dos palancas. Una movía el brazo de arriba, y la otra, el de abajo. «Yo no voy a sitios —me dijo—. Yo voy a **palancas**».

Tardé cincuenta años en entender esa frase. Hoy la vas a entender tú en una hora.

El sitio para partir la carta es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C2.1:** una barra de largo L girada un ángulo a tiene la punta en L · cos(a) a lo ancho, y L · sin(a) a lo alto.
>
> **Pitágoras:** en un triángulo con un ángulo recto, el lado largo al cuadrado es la suma de los otros dos al cuadrado.
>
> **De P8.1:** al brazo le salieron **ocho** posturas para el mismo sitio, y un mapa con forma de anillo.

---

## Parte 1 · El muro

Ocho. No siete, ni cien. Y un anillo, con un agujero en medio.

> **¿Por qué ocho? ¿Y por qué no llega a lo que tiene al lado?**

Ninguna de las dos cosas es casualidad. Las dos salen de un triángulo.

---

## Parte 2 · El anillo

Quita la base, las muñecas y la mano. Quedan dos barras. Del hombro al codo, 425 milímetros. Del codo a la muñeca, 392.

Lo más **lejos**: el brazo estirado. 425 + 392 = **817**.

Lo más **cerca**: el brazo plegado del todo, una barra encima de la otra. No llega a cero. Como no miden lo mismo, la larga asoma. 425 − 392 = **33**.

Todo lo que hay en medio se alcanza. Es un anillo.

*(El «Tu turno 1»: `np.array([abs(una - otra), una + otra])`. El `abs` es por si la corta va primero.)*

![Tres brazos de dos barras que miden lo mismo estirados. El de 425 y 392 llega a casi todo el círculo. El de 600 y 217 tiene un agujero enorme en medio. El de barras iguales no tiene agujero](imagenes/C8.1_el_anillo.png)

Los tres miden lo mismo, estirados. Pero el de en medio, con una barra larga y otra corta, tiene un agujero de casi 40 centímetros. **La excavadora de Paco.**

El de barras iguales no tiene agujero. Mírate el brazo. Del hombro al codo y del codo a la muñeca, casi igual. Por eso te puedes tocar el hombro. *(Tócatelo.)*

(En P8.1 el agujero era más grande que 33 milímetros. Es normal. La mano y la muñeca son gordas, y chocan con la base antes de plegarse del todo.)

---

## Parte 3 · El codo

### 3.1 · Tres lados

La meta está a una distancia $d$. Hombro, codo y meta forman un **triángulo**. Y le conoces los tres lados: 425, 392 y $d$.

Coge tres palitos y haz un triángulo. Ya no se mueve. Con tres lados, los ángulos no pueden ser otros. Los da el **teorema del coseno**, que es Pitágoras con un arreglo para cuando no hay ángulo recto:

$$\cos(\text{codo}) = \frac{d^2 - una^2 - otra^2}{2 \cdot una \cdot otra}$$

Aquí, el codo a cero grados es el brazo **estirado**.

A mano, con barras de 300 y 400 y la meta a 500: 250.000 − 90.000 − 160.000 = **0**. Coseno cero: 90 grados. Claro. 300, 400 y 500 es el triángulo de Pitágoras de toda la vida. Lo que sobra arriba, cuando no es cero, es lo que se aparta del ángulo recto. Ese es el arreglo.

*(El «Tu turno 2»: `np.degrees(np.arccos(coseno))`. La fracción te la dan.)*

### 3.2 · Los últimos milímetros

| Para llegar a… | El codo se dobla |
|---|---|
| 817 mm | 0 grados |
| 800 | **23** |
| 600 | 86 |
| 400 | 122 |
| 200 | 152 |
| 40 | 177 |

Mira las dos primeras filas. Son 17 milímetros, y el codo tiene que girar 23 grados. De 600 a 400 hay **doscientos** milímetros, y solo gira 36.

Hice la cuenta de lo que cuesta mover la mano **un** milímetro hacia dentro:

| Estando a… | Un milímetro cuesta |
|---|---|
| 400 mm | 0,16 grados |
| 600 | 0,21 |
| 750 | 0,35 |
| 810 | **1,04** |

Cuando el brazo está casi estirado, un poquito cuesta un mundo. Paco lo sabía. «Estirado, la máquina se vuelve tonta».

Es el problema de 8.2. Ya lo has visto venir.

---

## Parte 4 · Codo arriba, codo abajo

### 4.1 · La página

El arcocoseno te da **un** ángulo. Pero el triángulo se puede dar la vuelta, como una página. El codo a +90 o a −90, y la mano en el mismo sitio.

![Un hombro, una meta y dos brazos que van del uno a la otra. Uno pasa con el codo por arriba y el otro por abajo. Forman una cometa](imagenes/C8.1_codo_arriba_codo_abajo.png)

### 4.2 · El hombro

Ya tienes el codo. Falta el hombro. Si lo apuntas a la meta y doblas el codo, la mano se va hacia un lado. Hay que **descontar** ese desvío:

$$\text{hombro} = \text{dirección de la meta} - \text{desvío}$$

En el dibujo, la meta está a 550 de ancho y 200 de alto. Está en dirección 20 grados, y a 585 milímetros. Codo: 89 grados. Ese codo desvía la mano 42 grados hacia arriba. Así que el hombro apunta a 20 − 42 = **−22**.

Con el codo al revés, −89, el desvío es −42. Y el hombro, 20 + 42 = **62**.

*(El «Tu turno 3»: `direccion - desvio`. Los dos te los dan calculados.)*

Las dos valen. ¿Cuál es mejor? Depende de lo que haya alrededor. Encima de una mesa, la del codo **arriba**. La otra lo mete dentro del tablero.

### 4.3 · Tres monedas

¿Y por qué ocho en el UR5e? Porque pasa lo mismo en **tres** sitios, y no se estorban:

| Dónde | Las dos opciones |
|---|---|
| El hombro | El brazo a un lado o al otro de la base |
| El codo | Arriba o abajo |
| La muñeca | Girada, o vuelta del revés |

Dos por dos por dos, **ocho**. Como tirar tres monedas.

> **Buen sitio para parar.** Un brazo de dos barras llega a un anillo. Con los tres lados del triángulo sale el codo. Y cada triángulo se puede dar la vuelta. Tres vueltas posibles, ocho posturas.

---

## Parte 5 · Contar libertades

¿Por qué seis motores? Cuenta lo que hay que decidir. El **sitio** son tres números. El **giro**, otros tres. Total, seis.

Con menos motores, hay cosas que no puedes pedir. Con más, te **sobran**. Y entonces no hay ocho posturas. Hay infinitas.

Tu brazo tiene **siete**, sin contar la mano. Tres en el hombro, uno en el codo, tres en la muñeca. Pon la mano plana en la mesa y mueve el codo sin moverla. *(Hazlo.)* Esa es la que te sobra.

*(El «Tu turno 4»: `max(0, motores - pide)`. No puede sobrar menos que nada.)*

| | Motores | Pide | |
|---|---|---|---|
| UR5e, colocar la mano del todo | 6 | 6 | Justo |
| UR5e, apuntar un láser a un punto | 6 | 3 | Le sobran 3 |
| SCARA, piezas planas de arriba abajo | 4 | 4 | Justo |
| SCARA, colocar la mano del todo | 4 | 6 | No puede |
| Tu brazo, colocar la mano del todo | 7 | 6 | Le sobra 1 |

Un SCARA es un robot de mesa, con cuatro motores. Es más barato y más rápido que uno de seis. Si solo vas a poner piezas planas en una bandeja, comprar seis motores es tirar el dinero.

> **Cuenta lo que pide la tarea antes de elegir robot.**

---

## Parte 6 · Las dos palancas

### 6.1 · Otro mapa

Un brazo no es un punto. Para saber si choca hay que mirarlo **entero**. El codo, las barras, todo. Es un lío.

Los que planifican tienen un truco, y es el de Paco. No dibujan la calle. Dibujan un mapa donde cada punto es una **postura**. A lo ancho, el ángulo del hombro. A lo alto, el del codo. Una palanca y la otra.

Y si en esa postura el brazo choca, el punto se pinta de oscuro.

¿Cómo se sabe si choca una barra con una bola? Se ponen quince puntos a lo largo de la barra. Si **alguno** está más cerca de la bola que su radio, choca. Con distancias 90, 40 y 70, una bola de radio 50 choca. Una de 30, no.

*(El «Tu turno 5»: `np.any(distancias < radio)`. `any`: con uno basta.)*

### 6.2 · El camino que no se ve

![A la izquierda, la habitación: una bola, el brazo saliendo por la derecha y llegando por la izquierda, y las posturas de en medio encogiéndose para pasar. A la derecha, el mapa de los dos ángulos: la bola es una banda gris que lo cruza. La línea recta la atraviesa. El camino bueno baja, rodea la banda por debajo y vuelve a subir](imagenes/C8.1_las_dos_palancas.png)

A la izquierda, lo que ves desde la tapia. El brazo tiene que pasar de la postura azul a la verde. Y hay una bola en medio.

A la derecha, lo que ve Paco. La bola se ha convertido en una **banda gris** que corta el papel. El brazo entero es **un punto**. Y esquivar es, simplemente, no pisar lo gris.

La línea de puntos es ir derecho. Cruza la banda: más de la cuarta parte del camino, dentro de la bola. Se estampa.

Le pedí al ordenador el camino más corto que no la pise. Es la naranja. Baja. Dobla el codo hasta **109 grados**. Pasa por debajo de la banda. Y vuelve a subir.

Mira ahora las posturas grises de la izquierda. ¿Qué es eso? Es **encoger el brazo**, pasar por delante de la bola, y volver a estirarlo.

Tú lo haces sin pensar, cada vez que coges la sal por delante del vecino. El robot busca un hueco en un dibujo.

> **Un brazo vive en un mapa de ángulos, no en tu habitación.** Con dos motores, el mapa es un papel. Con seis, tiene seis dimensiones, y no hay quien lo dibuje. En 8.3 lo explorarás a tientas.

---

## Parte 7 · ¿Y la cámara?

El anillo dice hasta dónde llega la **mano**. El ojo llega más lejos. Ve una ficha a dos metros, aunque no pueda tocarla.

Y como lo llevas en la mano, elegir desde dónde mirar es la misma cuenta. «¿Qué postura me pone el ojo **ahí**, mirando hacia **allá**?». Con el ojo en vez del hueco de la mano.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Elegir el robot por su alcance máximo | Trabaja siempre estirado: lento y torpe | Que la zona de trabajo caiga en el **centro** del anillo |
| Quedarse con la primera solución | Un día elige otra, y el codo barre la mesa | Pide siempre la más cercana a donde estás |
| Olvidar la herramienta | Llega la brida, y la pinza no cabe | Los cálculos, con la herramienta **puesta** |

---

## Parte 9 · Lo que está simplificado

**El UR5e tiene los ejes un poco desplazados.** Su triángulo no es tan limpio. La fórmula existe igual, con más letras.

**No todos los brazos de seis motores tienen fórmula.** Hace falta que tres ejes se corten en un punto, o que sean paralelos. Los fabricantes los diseñan así a propósito.

**Hemos tratado el brazo como dos rayas.** Los de verdad son gordos.

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El codo sale `nan` | Le has pedido llegar más lejos de 817, o más cerca de 33. No hay triángulo |
| El codo sale 1,57 | Falta el `np.degrees`. Eso son 90 grados, en radianes |
| La mano dibujada no cae en la estrella | El hombro es dirección **menos** desvío |
| El mapa sale entero negro | En `toca`, el radio va a la derecha del `<` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Teorema del coseno | De los tres lados de un triángulo a sus ángulos |
| Redundante | Un brazo con más motores de los que pide la tarea |
| Espacio de configuraciones | El mapa en el que cada punto es una postura. Las palancas de Paco |
| SCARA | Robot de cuatro motores, para trabajo plano |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. El anillo | Partes 1 y 2 |
| 3. El ángulo del codo | Parte 3 |
| 4. Codo arriba, codo abajo | Parte 4 |
| 5. Contar libertades | Parte 5 |
| 6. El mundo en ángulos | Parte 6 |
| 7. Y la cámara | Parte 7 |
| 8 y 9. Errores típicos y lo simplificado | Partes 8 y 9 |
| 10. Palabras nuevas | Parte 11 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: dos críos en una tapia, y un hombre que no mira la zanja. Mira sus palancas.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** El último día, Paco nos dejó los botellines. Le pregunté que cómo hacía para no rozar los cables de la luz. «Me encojo, y paso», me dijo. La naranja del dibujo. Si hoy algo se te resiste, será el mapa de las palancas. Pon el brazo en alto. Mueve solo el hombro: eso es andar hacia un lado del papel. Ahora, solo el codo: hacia arriba. Tu brazo entero, un punto.
