# Carta del cuaderno C7.4

## Empujar a tiempo

*Para leer antes de abrir `C7.4_centro_y_oleaje.ipynb`. Va después de la carta de P7.4.*

---

Querido nieto:

A tu madre, de pequeña, le gustaba un columpio de la plaza que chirriaba. Y siempre quería más alto.

Una tarde la empujaba yo, sentado en un banco, con **un dedo**. Leyendo el periódico. Venía, le daba el toquecito, se iba. Venía, toquecito. Y subía que daba miedo.

Al lado, un padre fortísimo empujaba a su niño con las dos manos. Con todas sus ganas. Y el niño casi no subía. Porque el hombre empujaba **cuando le parecía**. Unas veces el columpio se iba, y sumaba. Otras veces el columpio venía, y se lo frenaba él mismo.

Acabó sudando. Me miró el dedo con odio.

Un vaso de agua lleva dentro un columpio. El papel va donde tú lo llevas. El agua va y viene a **su** ritmo. Hoy vas a saber cuál es, y qué pasa cuando, sin querer, la empujas a tiempo.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C6.1:** un balancín se equilibra más cerca del que más pesa. Y el peso que cae a un lado del apoyo hace un par.
>
> **De C7.2:** si la carga acelera, aguantas el peso y lo que cuesta acelerarla.
>
> **De P1.5:** una masa con un muelle va y viene siempre al mismo ritmo.

---

## Parte 1 · El muro

En P7.4, con prisa, el agua se inclinó 32 grados. La cuenta de C7.1 decía 20.

> **¿De dónde salen los otros doce?**

---

## Parte 2 · El centro de dos cosas

### 2.1 · Una media con peso

Un vaso medio lleno parece una cosa. Son dos. El papel, y el agua.

El **centro de masas** es el punto por el que podrías sostener algo con un dedo sin que se incline. Con dos cosas, está entre las dos, más cerca de la que más pesa. Es una media, y cada una vota según lo que pesa:

$$\text{centro} = \frac{m_1 \cdot h_1 + m_2 \cdot h_2}{m_1 + m_2}$$

El papel son 15 gramos, con su centro a 70 milímetros de la mesa. El agua, con `lleno` milímetros, tiene el suyo a la **mitad**. Quince gramos de agua, 20 milímetros de altura:

```text
(15 · 70 + 15 · 10) / (15 + 15) = 1200 / 30 = 40 mm
```

*(El «Tu turno 1»: `(papel * 70 + agua * lleno / 2) / (papel + agua)`. Los paréntesis de abajo, puestos.)*

### 2.2 · Primero baja

![La altura del centro de un vaso según el agua que tiene. En los dos vasos baja al principio y luego sube. Da la vuelta justo donde el centro se cruza con la superficie del agua](imagenes/C7.4_primero_baja.png)

Vacío, a media altura: 70. Echas un poco de agua, y **baja**. En el de papel, hasta 20. Sigues echando, y vuelve a subir.

Fíjate en **dónde** da la vuelta. Justo donde corta la línea de puntos. Cuando la superficie del agua está a la **misma altura** que el centro.

Tiene su lógica, si lo piensas gota a gota. La gota que cae por debajo del centro lo baja. La que cae por encima, lo sube. Mientras el agua no llegue al centro, todo baja. En cuanto lo pasa, sube.

El vaso más difícil de tumbar no es el lleno, ni el vacío. Es el que lleva **un dedo o dos** de agua. En las terrazas con viento lo saben los camareros.

---

## Parte 3 · Colgado o de puntillas

Coges el vaso por un punto. El centro puede quedar por **debajo** de tus dedos, o por **encima**. Si se inclina un poco, el peso hace un par.

Por debajo, ese par lo **endereza**. Es un columpio. Por encima, lo **tumba** más. Es un palo de escoba de pie en tu mano.

$$\text{par} = \text{masa} \cdot 9{,}81 \cdot \text{brazo} \cdot \sin(\text{inclinación})$$

El `brazo` es cuánto hay de los dedos al centro. Positivo, si el centro está por debajo.

*(El «Tu turno 2»: `masa * 9.81 * brazo * np.sin(np.radians(inclinacion))`.)*

El vaso casi lleno tiene el centro a 60 milímetros. Inclinado 10 grados:

| Los dedos, a… | Par, en milésimas de N·m | |
|---|---|---|
| 120 mm | 48,5 | se endereza solo |
| **85 mm** (nuestra mano) | 20,1 | se endereza solo |
| 60 mm | −0,3 | ni fu ni fa |
| 30 mm | −24,6 | se tumba más |

Cogiéndolo a 85, el propio peso ayuda. Si lo cogiera por la base, tendría que ir corrigiendo todo el rato.

Tú también coges los vasos de la mitad para arriba. Y nadie te lo ha explicado.

---

## Parte 4 · El ascensor tumbado

El vaso acelera hacia un lado. El agua no se entera, y se queda atrás. Tú lo notas en el coche: arranca, y se te va la cabeza contra el asiento. Nadie te ha empujado. Es que te has quedado.

Visto desde **dentro** del vaso, es como si la gravedad se hubiera **torcido**. Tira hacia abajo, y también hacia atrás. La superficie se pone de través a esa gravedad nueva:

$$\text{inclinación} = \arctan\left(\frac{\text{aceleración}}{9{,}81}\right)$$

Si aceleras lo mismo que la gravedad, 9,81, tira igual hacia abajo que hacia atrás. **45 grados**.

*(El «Tu turno 3»: `np.degrees(np.arctan(aceleracion / 9.81))`.)*

Llevar el vaso 30 centímetros, con la curva suave:

| En… | La cuenta dice | El agua que se balancea llega a |
|---|---|---|
| 2,0 s | 3° | 3° |
| 1,1 s | 8° | 12° |
| 0,9 s | 12° | 18° |
| 0,7 s | 20° | **31°** |
| 0,5 s | 35° | **50°** |

Despacio, la cuenta acierta. Con prisa, el agua llega a **más**.

Es que el agua no se inclina y se queda quieta. Coge carrerilla, se pasa, y vuelve. Tiene un columpio dentro.

> **El truco del camarero** sale de aquí. Al arrancar, **inclina** la bandeja hacia delante, justo ese ángulo. Para el agua, entonces, la gravedad torcida sigue saliendo recta por el fondo del vaso. Y no se entera de nada. Ramón lo hacía con seis cañas, hablando de fútbol.

> **Buen sitio para parar.** El centro de un vaso baja y luego sube al llenarlo. Se coge por encima del centro. Y al acelerar, para el agua, la gravedad se tuerce.

---

## Parte 5 · El ritmo del agua

Dale un golpecito a un vaso. El agua va y viene, siempre al mismo ritmo. No depende de lo fuerte que le des. Como el columpio. Depende del **ancho** del vaso:

$$\text{tiempo de una ola} = 2\pi\sqrt{\frac{\text{radio}}{1{,}841 \cdot 9{,}81}}$$

(El 1,841 sale de unas cuentas que hizo un alemán, Bessel, y que valen también para los tambores. Un tambor y un vaso son redondos los dos.)

*(El «Tu turno 4»: `2 * np.pi * np.sqrt(radio / (1.841 * 9.81))`, con el radio en metros.)*

| | Una ola cada… | Por segundo |
|---|---|---|
| Un vasito de café | 0,23 s | 4,3 |
| **Nuestro vaso** | **0,28 s** | **3,6** |
| Una taza grande | 0,31 s | 3,2 |
| Una olla | 0,51 s | **2,0** |
| Un cubo de fregar | 0,57 s | **1,7** |
| Una piscina redonda | 2,56 s | 0,4 |

Cuanto más ancho, más lento.

Y ahora, mira tus pies. Andando das unos **dos pasos** por segundo. ¿Qué hay en la tabla a ese ritmo? La olla. Y el cubo de fregar. Por eso no se puede cruzar la cocina con un cubo lleno sin mojarse. No es que seas torpe. Es que estás empujando el columpio con un dedo, a cada paso, y clavándolo.

La taza de café tampoco se libra. Dentro de cada paso hay tironcitos más rápidos. Y esos sí llegan a su ritmo.

---

## Parte 6 · Empujar a tiempo

### 6.1 · La resonancia

Si empujas al ritmo del columpio, cada empujón se **suma** al anterior. Eso es la **resonancia**. Si no hay freno, el movimiento crece tantas veces:

$$\text{aumento} = \frac{1}{\left|1 - (f / f_{\text{agua}})^2\right|}$$

$f$ es a qué ritmo la meneas, y $f_{\text{agua}}$, el suyo. Si meneas a la mitad de su ritmo: 1 / (1 − 0,25) = **1,33**. Un tercio más. ¿Y si meneas justo a su ritmo? 1 − 1 = 0. Y dividir entre cero… se va al infinito.

*(El «Tu turno 5»: `1 / np.abs(1 - (f / f_agua)**2)`.)*

![El mismo meneo, a distintos ritmos. El agua se inclina un par de grados, salvo cerca de 3,6 meneos por segundo, donde sube hasta veintiuno. La cuenta sin freno se dispara al infinito](imagenes/C7.4_a_su_ritmo.png)

El **mismo** meneo, que apenas se nota. A un ritmo cualquiera, un par de grados. A 3,6 por segundo, **veintiuno**. Nueve veces más.

La cuenta sin freno dice que crecería sin parar. La de verdad se para en algún sitio, porque el agua se frena un poco en cada ola.

Y mira la parte de la derecha. Si la meneas **muy** deprisa, casi ni se entera. No le da tiempo. Es el padre fortísimo.

> **Tan importante como la fuerza con que lo mueves es cuándo.**

### 6.2 · Llegar a tiempo

Esto me llevó a una pregunta que no está en el cuaderno. Si el agua tiene su ritmo, ¿habrá maneras de llegar que la dejen **quieta**? Fui probando duraciones del viaje, de centésima en centésima. Y miré cuánto seguía moviéndose el agua **después** de llegar:

![Lo que se inclina el agua según lo que dura el viaje. Lo más que se inclina baja siempre al ir más despacio. Lo que sigue moviéndose al llegar sube y baja: tiene hoyos en 0,51, 0,80 y 1,09 segundos](imagenes/C7.4_llegar_a_tiempo.png)

La gris es lo que esperabas. Más despacio, menos ola.

La azul tiene **hoyos**. En 0,51 segundos, el agua se queda moviéndose 11 grados. En **0,62**, yendo **más despacio**, 25. El doble y pico. Y en 0,80, solo 4.

¿Qué hay en 0,51, en 0,80 y en 1,09? Están a la misma distancia unos de otros: 0,29. Un poquito más que una ola, que dura 0,28. En esos viajes, el frenazo del final le llega al agua justo **a contratiempo**. Lo que empujó al salir, se lo quita al llegar. Es parar el columpio con el mismo dedo.

Lo hacen las grúas de los puertos, con contenedores de veinte toneladas colgados de un cable. Parece magia. Es llegar a tiempo.

(Ojo. Por el camino se inclina igual. Esto no sirve para no derramar. Sirve para dejarlo quieto y poder soltarlo **ya**.)

---

## Parte 7 · ¿Y la cámara?

El ritmo del agua se puede **ver**. Con una foto cada tres centésimas de segundo, en una ola caben ocho o nueve. Bastan para contar cuánto tarda en ir y volver. Y de ahí sale lo ancho que es el vaso **por dentro**, sin medirlo.

Y al revés. Si sabes el ancho y las olas no cuadran, lo de dentro **no es agua**. La miel no hace olas. Se frena antes.

Es la idea de P1.3, cuando la mano pesaba cubos mirando cómo respondían. Para saber lo que hay dentro de algo, muévelo y mira.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Tratar el vaso lleno como un cilindro macizo que pesa lo mismo | Calculas bien la fuerza y mal la ola | Una parte va con el vaso, y otra se balancea |
| «Más despacio siempre es mejor» | Si vas y vienes al ritmo del agua, derramas yendo despacio | Mira también el **ritmo** |
| Coger por debajo del centro | Hay que corregir sin parar | Los dedos, por encima |

---

## Parte 9 · Lo que está simplificado

**Solo la primera ola.** Hay más, más pequeñas y rápidas.

**Olas pequeñas.** Con mucha inclinación el agua salpica, rompe y gira, y la cuenta deja de valer.

**El freno lo hemos puesto a ojo.** Un 4 por ciento, que es lo normal en vasos pequeños de agua. La sopa tiene más. Por eso la sopa se derrama menos que el caldo. (Compruébalo tú, que a mí ya me han reñido.)

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El centro del vaso vacío sale 35 y no 70 | Has dividido entre 2 también el papel. El `/ 2` es solo del agua |
| El par sale enorme | El brazo va en **metros** |
| En el «Tu turno 5» sale un aviso de dividir entre cero | Justo a su ritmo, sin freno, es infinito. Es verdad, y no un error |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Centro de masas | El punto por el que se sostiene en equilibrio. Una media con peso |
| Ritmo propio | Las veces por segundo que algo va y viene si lo dejas solo. En los libros, frecuencia natural |
| Resonancia | Lo que crece un movimiento cuando lo empujas a su ritmo |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. El centro de dos cosas | Partes 1 y 2 |
| 3. Colgado o de puntillas | Parte 3 |
| 4. El ascensor tumbado | Parte 4 |
| 5. El ritmo del agua | Parte 5 |
| 6. Empujar a tiempo | Parte 6 |
| 7. Y la cámara | Parte 7 |
| 8 y 9. Errores típicos y lo simplificado | Partes 8 y 9 |
| 10. Palabras nuevas | Parte 11 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un dedo, un periódico, y tu madre por las nubes.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Hay una cosa que le hemos regalado a la mano desde el principio, y toca quitársela: saber dónde tiene puesto el **ojo**. En P7.5 lo va a averiguar ella. Si hoy algo se te resiste, será la gravedad torcida. Ponte un vaso medio lleno entre las piernas, en el asiento de al lado de un coche, y que alguien arranque. Con cuidado. Y con toalla.
