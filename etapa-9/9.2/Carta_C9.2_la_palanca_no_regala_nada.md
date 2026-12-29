# Carta del cuaderno C9.2

## El tubo del camionero

*Para leer antes de abrir `C9.2_la_palanca_no_regala_nada.ipynb`. Va después de la carta de P9.2.*

---

Querido nieto:

Una noche de noviembre, tu abuela y yo pinchamos en mitad de un puerto. Llovía. No pasaba un alma.

Saqué el gato. Saqué la llave. La puse en la primera tuerca y tiré. Nada. Tiré con las dos manos. Nada. Me **subí** encima de la llave, y di un saltito. La llave se escurrió, y yo acabé en la cuneta.

A la media hora paró un camión. Se bajó un hombre pequeñito, con gorra, que no levantaba dos palmos. Miró la tuerca. Me miró a mí, lleno de barro. Volvió a su cabina y sacó un **tubo**. Un simple tubo de hierro, de un metro.

Lo metió por el mango de la llave. Puso una mano en la punta. Y empujó hacia abajo, como quien cierra un cajón.

*Croc.*

—¿Y qué lleva ese tubo dentro? —le pregunté.

—Aire —me dijo.

Hoy vas a saber lo que llevaba. Y vas a saber también lo que **cobraba** por el favor, porque no era gratis. Nada lo es.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P9.2:** lo que se anda por un arco es el radio por el ángulo, en radianes.
>
> **De C4.5:** un muelle estirado el doble tira el doble.
>
> **De P8.4:** a lo que hace girar, los motores lo llaman **par**. Se mide en newtons por metro.

---

## Parte 1 · El muro

La manilla de una puerta es larga. El pomo está lejos de la bisagra. Nadie los pone al lado.

> **¿Por qué con una barra larga hace falta menos fuerza? ¿Y dónde está la trampa?**

---

## Parte 2 · Un número que no cambia

### 2.1 · Un dedo

El cuaderno monta una barra sola. Gira por abajo, y un muelle la devuelve a su sitio. Es la manilla de P9.2, sin mano. La empuja con **un dedo**, a varias alturas, hasta aguantarla a 30 grados.

| El dedo, a… del eje | Hace falta |
|---|---|
| 40 mm | 26,2 newtons |
| 60 | 17,5 |
| 80 | 13,1 |
| 120 | 8,7 |
| 200 | **5,2** |

Cerca, mucha. Lejos, poca. Míralo despacio. De 40 a 80 es el doble de lejos. De 26,2 a 13,1, la mitad de fuerza. De 40 a 200, cinco veces más lejos. Cinco veces menos fuerza.

Cuando una cosa sube justo lo que la otra baja, multiplícalas. En metros:

- 26,2 · 0,040 = **1,05**
- 13,1 · 0,080 = **1,05**
- 5,2 · 0,200 = **1,05**

![La fuerza según la distancia al eje: una curva que baja. Tres puntos en ella, y con cada uno un rectángulo que va desde la esquina. Uno alto y estrecho, otro mediano, otro bajo y largo. Los tres ocupan lo mismo](imagenes/C9.2_tres_rectangulos.png)

Siempre el mismo. Es lo que la barra **pide**. Que se lo des con mucha fuerza cerca, o con poca fuerza lejos, le da igual.

Se llama **par**. Ya lo conoces de cuando el brazo averiguó lo que pesaba:

$$\text{par} = \text{fuerza} \cdot \text{distancia al eje}$$

*(El «Tu turno 1»: `fuerza * distancia / 1000`. La distancia viene en milímetros. Entre mil, metros.)*

### 2.2 · La tuerca

Ahora al revés. Una tuerca pide un par. ¿Con qué fuerza hay que empujar? El par, entre la distancia. Pide 2, y tu mano está a 20 centímetros: 2/0,2 = **10** newtons.

*(El «Tu turno 2»: `1000 * par_que_pide / distancia`.)*

| Qué | Pide | A qué distancia | Hace falta |
|---|---|---|---|
| Abrir un tarro, a mano | 4 | 35 mm | 114 N |
| La manilla de una puerta | 1,5 | 110 | 14 |
| La rueda del coche, con los dedos | 110 | 40 | **2.750** |
| Con mi llave corta | 110 | 250 | 440 |
| Con una llave larga | 110 | 500 | 220 |

2.750 newtons son 280 kilos. Con los dedos, ni Nicasio. Con mi llave, 45 kilos, si no estás en una cuneta con las manos mojadas. ¿Y con el tubo del camionero, a un metro largo? 110 newtons. **Once kilos.** Una mano, y sin arrugarse la gorra.

La tuerca es la misma.

---

## Parte 3 · La trampa

Un griego, Arquímedes, dijo hace más de dos mil años que con una barra lo bastante larga movería el mundo. Suena a que la barra **da** fuerza.

Mira otra vez al camionero. Yo, para girar la tuerca un cuarto de vuelta, habría bajado la mano dos palmos. ¿Y él? De arriba **hasta el suelo**. Metro y medio. Tuvo que agacharse.

Lo que ganas en fuerza lo pagas en **camino**.

La fuerza, por lo que andas empujando, se llama **trabajo**. Se mide en **julios**. Y lo que anda el dedo es un arco: el radio por el ángulo. 10 newtons, a 20 centímetros, un cuarto de vuelta. El cuarto de vuelta son 1,57 radianes. 10 · 0,2 · 1,57 = **3,14 julios**.

*(El «Tu turno 3»: `fuerza * radio / 1000 * np.radians(grados)`.)*

| El dedo, a… | Fuerza | Anda | Trabajo |
|---|---|---|---|
| 40 mm | 26,2 N | 21 mm | 0,55 J |
| 80 | 13,1 | 42 | 0,55 |
| 200 | 5,2 | 105 | **0,55** |

Cinco veces menos fuerza. Cinco veces más camino. El trabajo **no se mueve**.

> **La palanca no da fuerza. La cambia por camino.**

Es una casa de cambio. Le das billetes grandes, y te devuelve calderilla. O al revés. Pero el dinero es el mismo.

Y una vez que lo ves, está por todas partes. El plato pequeño de la bici, en una cuesta: pedaleas flojito, y das cien pedaladas. La rampa del almacén, para subir las bombonas rodando. El destornillador. Y los engranajes que lleva dentro cada dedo de tu mano. El motor da muchas vueltas con poca fuerza. El dedo, pocas vueltas, con mucha.

> **Buen sitio para parar.** Lo que pide un giro es un par: fuerza por distancia. Con más distancia, menos fuerza. Y lo que te ahorras en fuerza lo pagas en camino.

---

## Parte 4 · Adónde va lo que has pagado

### 4.1 · Lo tiene el muelle

Has hecho un trabajo. ¿Dónde está?

Suelta la barra. *¡Zas!* Ahí estaba. En el muelle. Te lo tenía **guardado**.

Un trabajo guardado, que puedes gastar después, se llama **energía**.

### 4.2 · A trocitos

La cuenta de antes tenía un truco. Suponía que el muelle tira siempre igual. Y no. Cuanto más lo giras, más tira. Al empezar pide 0,42. A los 30 grados, 1,05.

¿Qué fuerza se pone en la cuenta? ¿La del principio, o la del final?

Ninguna. Se va **a trocitos**. En cada grado, el par de ese momento, por lo que mide un grado. Y todo sumado. Con pares 1, 2 y 3, y trocitos de 0,5: 0,5 + 1 + 1,5 = **3**.

*(El «Tu turno 4»: `(pares * paso).sum()`.)*

![Treinta barras azules, una por cada grado que gira la manilla. La primera mide 0,43 y la última 1,04. Lo que ocupan todas juntas son 0,38 julios](imagenes/C9.2_a_trocitos.png)

Es la integral de C1.2. Ahí tienes para qué servía.

Lo que has puesto tú, a trocitos: 0,383 julios. Lo que dice la fórmula que tiene guardado el muelle: 0,384.

(La fórmula es $\frac{1}{2} k a^2$: lo duro que es, por lo girado que está dos veces, y entre dos. El cuaderno resta dos, porque el muelle viene ya girado 20 grados de fábrica. Por eso la manilla no baila cuando nadie la toca.)

### 4.3 · ¿Lo devuelve todo?

Me quedé con ganas de cobrarlo. Giré la barra despacio, contando lo que ponía. La solté. Y medí la energía que llevaba al pasar por su sitio, a toda velocidad.

- Puesto: 0,384. Devuelto: **0,382**. Empujando a 4 centímetros del eje, a 10 y a 20. Los tres iguales, hasta el último decimal.
- Luego le eché un poco de óxido en la bisagra. Puesto: 0,436. Devuelto: **0,331**.

Faltan 0,105. La mitad se fue a la ida, y la otra mitad a la vuelta. Se los ha comido el **roce**, y ahora son calor. No se han perdido. Pero intenta cobrárselos.

Frótate las manos. Ahí los tienes.

---

## Parte 5 · Tirar hacia donde toca

En P9.2, la flecha tenía que torcerse a la vez que la puerta. Con la flecha fija, una puerta llegó a pedir 278 newtons. Ahora ya puedes decir por qué.

![Tres puertas vistas desde arriba, y en las tres se tira hacia abajo. Con la puerta cerrada, la fuerza entera abre. A 45 grados se parte en dos: una parte abre y la otra tira de la bisagra. A 90 grados, toda tira de la bisagra](imagenes/C9.2_tirar_recto.png)

Solo abre la parte de la fuerza que va **por el arco**. Es el coseno, como en C9.1:

$$\text{par} = \text{fuerza} \cdot \text{distancia} \cdot \cos(\text{desvío})$$

Diez newtons, a 30 centímetros, desviado 60 grados. El coseno de 60 es la mitad: 10 · 0,3 · 0,5 = **1,5**.

*(El «Tu turno 5»: `fuerza * distancia / 1000 * np.cos(np.radians(desvio))`.)*

| La puerta va por | Abre con | Se va a la bisagra |
|---|---|---|
| 0 grados | 3,00 N·m | 0 N |
| 20 | 2,82 | 3,4 |
| 45 | 2,12 | 7,1 |
| 70 | 1,03 | 9,4 |
| **90** | **0** | **10** |

A 90 grados, tirar hacia ti no abre **nada**. Solo intentas arrancar la bisagra.

Tú eso lo sabes desde pequeño. Cuando abres una puerta, das un pasito al lado. Fíjate la próxima vez. Lo haces siempre, y nadie te lo ha enseñado.

---

## Parte 6 · ¿Y la cámara?

La cámara ve lo larga que es la manilla, y dónde está el pomo. Y con eso ya se puede elegir **dónde agarrar**. Lejos del eje, menos fuerza. La vista elige el sitio. Y luego la fuerza dice por dónde.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Hablar de fuerza cuando algo gira | Con otra llave, el número no vale | Lo que pide una tuerca es un **par** |
| La distancia en milímetros, y el par en newtons por metro | Mil veces de más | Entre 1.000 |
| «La palanca da fuerza» | Parece magia | La cambia por camino |
| Usar grados en `radio * angulo` | El arco sale 57 veces más largo | Radianes |

---

## Parte 8 · Lo que está simplificado

**El dedo empuja siempre de través.** Una mano de verdad agarra la barra, y también gira con la muñeca. Entonces la fuerza es menor de lo que dice la cuenta. En P9.2, agarrar la manilla a 8 o a 13 centímetros costaba casi lo mismo, unos 5 newtons.

**La barra no pesa.** Han quitado la gravedad para no mezclar dos cosas.

**Los motores de la mano también son palancas.** Cada uno da un par. La fuerza de la yema es ese par, entre lo larga que es la falange. Un dedo largo llega más lejos, y aprieta **menos**. Mírate el meñique.

---

## Parte 9 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El par sale 1.047, y no 1,05 | Falta dividir entre mil |
| Con la llave larga hace falta más fuerza | La distancia va **debajo** de la raya |
| El trabajo sale enorme | Has puesto los grados sin pasar a radianes |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Par, en inglés *torque* | Fuerza por distancia al eje. En newtons por metro |
| Brazo de palanca | Esa distancia |
| Trabajo | Fuerza por camino. En julios |
| Energía | Trabajo guardado, que puedes gastar después |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Un número que no cambia | Partes 1 y 2 |
| 3. ¿Dónde está la trampa? | Parte 3 |
| 4. A dónde va | Parte 4 |
| 5. Tirar hacia donde toca | Parte 5 |
| 6 y 7. Errores típicos y lo simplificado | Partes 7 y 8 |
| 8. Palabras nuevas | Parte 10 |

Hora y media, y cinco «Tu turno», todos de una línea. El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un hombre pequeñito con gorra, bajo la lluvia. Y un tubo lleno de aire.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** En P9.3, la tapa de un tarro. Si hoy algo se te resiste, no busques un papel. Busca una puerta. Ábrela empujando con un dedo, en el borde. Y ahora, con el mismo dedo, a cuatro dedos de la bisagra. Es la misma puerta.
