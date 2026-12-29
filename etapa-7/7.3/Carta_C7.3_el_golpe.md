# Carta del cuaderno C7.3

## El concurso de los huevos

*Para leer antes de abrir `C7.3_el_golpe.ipynb`. Va después de la carta de P7.3.*

---

Querido nieto:

En las fiestas de mi pueblo había un concurso de huevos.

Por parejas. Os ponían frente a frente, a dos pasos, con un huevo crudo. Uno lo tiraba y el otro lo cogía. Un paso atrás los dos, y otra vez. Y otro paso. Ganaba la última pareja que siguiera limpia.

El primer año fui con mi hermano. Me tiró el huevo, puse las manos **firmes**, como un campeón, y me lo comí entero. Hasta las orejas.

Ganaron, como siempre, Ana y Blas. Y me fijé en ella. Cuando el huevo llegaba, Ana no lo esperaba. Lo **acompañaba**. Echaba las manos hacia atrás, a la vez que él, como quien coge a un niño que salta de un muro. El huevo llegaba igual de deprisa que el mío. Y se quedaba dormido en sus manos.

El golpe era el mismo. Ella se lo gastaba en medio metro. Yo, en un milímetro de cáscara.

Hoy vas a ponerle números a eso. Hace falta una idea nueva, la **energía**, y es de las que no se te olvidan ya nunca.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C1.2:** lo que cae gana 9,81 metros por segundo, cada segundo.
>
> **De C1.3:** la masa es lo que le cuesta a algo cambiar de velocidad.
>
> **De P1.5 y C1.5:** el freno de un muelle es una fuerza en contra, más grande cuanto más deprisa va. Y hay un freno justo.

---

## Parte 1 · El muro

Dejar un vaso es más difícil que cogerlo. Si lo sueltas un poco antes de tiempo, **cae**. Si bajas un poco de más, lo **aplastas** contra la mesa.

> **¿Cuánto es «un poco»?**

---

## Parte 2 · Una cuenta que no pregunta por el tiempo

### 2.1 · Guardar en la altura

Sube un saco al desván. Te ha costado sudar. ¿Y ese sudor dónde está? No se ha perdido. Está **guardado**. En la altura. Suelta el saco por la ventana, y verás cómo sale todo de golpe.

A eso que se guarda y se convierte se le llama **energía**. Se mide en julios. Tiene dos trajes:

- guardada en la altura: *masa × 9,81 × altura*;
- hecha movimiento: *½ × masa × velocidad²*.

Al caer se cambia de uno a otro. Lo que se pierde de altura se gana de movimiento. Ni una miga de más, ni una de menos:

$$m \cdot 9{,}81 \cdot h = \tfrac{1}{2}\, m\, v^2$$

### 2.2 · La masa se va

Mira los dos lados. La masa está en los dos. Se **tacha**. Un saco y una canica, desde el mismo desván, llegan igual de deprisa.

Y queda la velocidad con la que se llega:

$$v = \sqrt{2 \cdot 9{,}81 \cdot h}$$

Desde 5 centímetros: 2 · 9,81 · 0,05 = 0,981. La raíz, **0,99** metros por segundo.

*(El «Tu turno 1»: `np.sqrt(2 * 9.81 * altura)`, con la altura en **metros**.)*

Fíjate en lo que no hemos preguntado: **cuánto tarda**. En C1.2 había que ir sumando instantes. Aquí se mira solo el principio y el final. Es la gracia de la energía. No le importa el camino.

### 2.3 · Un milímetro

| Desde… | La cuenta dice | El simulador |
|---|---|---|
| **1 mm** | 140 mm por segundo | 135 |
| 5 mm | 313 | 307 |
| 10 mm | 443 | 434 |
| 50 mm | 990 | 983 |

Dos cosas. Desde **un milímetro**, que no es nada, ya llega a 140 milímetros por segundo. Más deprisa de lo que baja la mano.

Y de 10 a 50 milímetros hay cinco veces más altura. Pero la velocidad es solo algo más del doble. Es la **raíz**. Las caídas empiezan muy fuerte, y luego se van moderando.

---

## Parte 3 · Cuánta lleva

Una pluma a un metro por segundo no hace nada. Un camión, sí. La energía junta las dos cosas:

$$\text{energía} = \tfrac{1}{2} \cdot \text{masa} \cdot \text{velocidad}^2$$

Dos kilos a 3 metros por segundo: 0,5 · 2 · 9 = **9 julios**. *(El «Tu turno 2».)*

Ahora, la comparación que importa. En milésimas de julio:

| | Energía | Es como soltar el cilindro desde… |
|---|---|---|
| El cilindro **solo**, cayendo 5 mm | 7,4 | 5 mm |
| La mano y el cilindro, a 60 mm por segundo | **1,6** | **1 mm** |
| … a 120 mm por segundo | 6,5 | 4 mm |
| … a 300 mm por segundo | 40,5 | 28 mm |

(La última columna la he puesto yo. Es la cuenta de arriba, al revés.)

Bajar la mano **entera**, con el cilindro dentro, a 60 milímetros por segundo, golpea menos que soltarlo a 5 milímetros de la mesa. Merece la pena acompañarlo hasta abajo.

Pero mira las otras. El doble de deprisa, **cuatro** veces más. La velocidad va al cuadrado. Acompañarlo solo vale si vas despacio. Ir a 300 acompañándolo es peor que tirarlo.

---

## Parte 4 · Adónde se va

### 4.1 · Un poquito

Al chocar, esa energía tiene que irse a algún lado. La mesa cede un poquito, y va frenando el cilindro **a lo largo de ese poquito**. Y fuerza por recorrido es energía. Dale la vuelta:

$$\text{fuerza media} = \frac{\text{energía}}{\text{recorrido de frenada}}$$

Una centésima de julio, gastada en un milímetro: 0,01 / 0,001 = **10 newtons**. Gastada en diez milímetros, **uno**.

*(El «Tu turno 3»: `julios / recorrido`. En metros.)*

El mismo cilindro, desde un centímetro:

| Cae sobre… | Que cede… | Fuerza media |
|---|---|---|
| Un cristal | 0,05 mm | 294 N |
| Madera | 0,2 mm | 74 N |
| Goma | 2 mm | 7,4 N |
| Una esponja | 10 mm | 1,5 N |

La misma energía. Doscientas veces más fuerza. Lo único que cambia es el **sitio** que tiene para frenar.

### 4.2 · El dibujo

![La fuerza de tres mesas cuando cae el mismo cilindro. La dura da un pico de 35 newtons. La normal, de 15. La blanda, de 5, y mucho más largo](imagenes/C7.3_dura_y_blanda.png)

El pico rojo es mi cara. El verde son las manos de Ana.

Por eso las cajas llevan corcho blanco. Por eso los coches se **arrugan** por delante. Por eso doblas las rodillas al saltar un muro. Prueba a no doblarlas. O mejor, no pruebes.

> **La energía del golpe no la puedes quitar. Lo que puedes elegir es en cuánto recorrido la gastas.**

> **Buen sitio para parar.** La altura se convierte en velocidad, y se calcula sin preguntar por el tiempo. El doble de deprisa son cuatro veces más energía. Y lo blando golpea menos porque da más sitio para frenar.

---

## Parte 5 · Que no rebote

Un muelle **devuelve** lo que le das. Si la mesa fuera solo un muelle, el cilindro volvería a subir hasta donde lo soltaste. Y otra vez. Y otra.

Quien se **queda** la energía es el freno. Una mesa de verdad tiene las dos partes, como el muelle de P1.5:

$$F = -\text{rigidez} \cdot \text{hundido} - \text{freno} \cdot \text{velocidad}$$

La altura es **negativa** cuando se hunde. Menos por menos, más. El muelle empuja hacia arriba. A mano, hundido un milímetro y bajando a 0,1 metros por segundo:

```text
−5000 · (−0,001) = 5       el muelle
  −20 · (−0,1)   = 2       el freno
en total           7 newtons hacia arriba
```

*(El «Tu turno 4» es esa línea, y ese es el número del corrector. El `max` que ya está puesto impide que la mesa **tire** hacia abajo. Las mesas no tienen pegamento.)*

![Tres cilindros que caen desde un centímetro. Sin freno rebota siempre a la misma altura. Con un poco, cada vez menos. Con el freno justo se queda abajo a la primera](imagenes/C7.3_que_no_rebote.png)

Sin freno, vuelve a los 10 milímetros. Para siempre. Con un poco, rebota cada vez menos. Y con **55** se queda abajo a la primera.

Ese 55 no es casualidad. Es el **freno justo** de C1.5: el doble de la raíz de la rigidez por la masa. La raíz de 5.000 · 0,15 es 27,4. El doble, 54,8.

---

## Parte 6 · Cuánto cuesta tumbarlo

### 6.1 · Tumbar es levantar

Un vaso de pie es estable, pero no mucho. Para tumbarlo hay que ponerlo sobre su **borde**. Y en ese momento su centro está más **alto** que al principio.

*(Hazlo con un libro de pie. Inclínalo despacio. Notarás en el dedo cómo primero hay que empujar, y luego se cae solo. El momento de en medio es la cumbre.)*

O sea: tumbar un vaso es levantarlo un poquito. Y eso cuesta energía. ¿Cuánto sube? De pie, el centro está a media altura. Sobre el borde, a la distancia que da **Pitágoras**.

$$\text{sube} = \sqrt{\text{radio}^2 + \text{medio}^2} - \text{medio}$$

Con radio 3 y media altura 4: la raíz de 25 es 5. Menos 4, sube **1**.

*(El «Tu turno 5»: `masa * 9.81 * (np.hypot(radio, medio) - medio)`. `hypot` es Pitágoras en una palabra.)*

### 6.2 · Milímetro y medio

| Cilindro, de 14 cm de alto | Su centro sube | Le basta con un empujón de… |
|---|---|---|
| 30 mm de ancho | **1,6 mm** | 177 mm por segundo |
| 50 mm | 4,3 mm | 291 |
| 70 mm | 8,3 mm | 403 |

Al fino le basta con que su centro suba milímetro y medio. Un **dedo** que se abre deprisa y lo roza ya le da esos 177.

El gordo aguanta cinco veces más energía. Y la altura cuenta igual: hice la cuenta con uno de 50, la mitad de alto, y pasa de 4,3 a 8.

Por eso, al dejarlo, tan importante como no golpear es **abrir despacio**.

---

## Parte 7 · ¿Y la cámara?

¿Puede avisar el ojo de que el vaso ha tocado la mesa?

Una cámara normal hace 30 fotos por segundo. Una cada 33 milésimas. Un vaso que cae desde un centímetro tarda **45**. Entre que lo sueltas y el golpe hay **una** foto. Con suerte, dos. Cuando el ojo se entera, ya ha pasado.

La muñeca avisa cientos de veces por segundo. Por eso, en P7.3, el ojo dice **dónde** dejarlo, y el «ya está en la mesa» lo da la muñeca.

A ti te pasa igual. Deja un vaso en la mesa con los ojos cerrados. Sale bien. Ahora déjalo mirando, y con un guante gordo. Verás.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| «El doble de alto es el doble de velocidad» | Te asustas de más | La velocidad crece con la **raíz**. La energía, sí, el doble |
| Contar solo la masa del vaso | El golpe es mucho mayor | Si lo llevas agarrado, choca también la mano |
| Poner la mesa durísima en la simulación | La fuerza se dispara, y el simulador también | Un poco blanda, y con freno |

---

## Parte 9 · Lo que está simplificado

**La fuerza media no es la máxima.** La de verdad sube de golpe y baja poco a poco, como en el dibujo. En la mesa dura, la media son 28 newtons, y el pico, 35. En la blanda, 2,3 y casi 5. El doble.

**Parte de la energía se va en ruido y calor.** Aquí se la queda toda el freno. Un huevo que revienta, en cambio, la gasta en la camisa.

**Volcar de golpe.** Un vaso empujado despacio y sin parar se vuelca igual, aunque nunca lleve esa velocidad. La mano le va poniendo la energía, poco a poco.

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La velocidad sale 31 veces mayor | Has puesto la altura en milímetros. Mil veces más altura, y su raíz es 31 |
| El cilindro atraviesa la mesa | El signo del muelle: `-rigidez * altura` |
| Tumbarlo cuesta energía negativa | Has restado al revés: `hypot` **menos** `medio` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Energía | Lo que se guarda al levantar algo y se convierte en movimiento al soltarlo. En julios |
| Impacto | Un choque: mucha fuerza en muy poco tiempo |
| Amortiguar | Gastar la energía del golpe poco a poco, en más recorrido |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Una cuenta que no pregunta por el tiempo | Partes 1 y 2 |
| 3. Cuánta energía lleva | Parte 3 |
| 4. Adónde se va | Parte 4 |
| 5. Que no rebote | Parte 5 |
| 6. Cuánto cuesta tumbarlo | Parte 6 |
| 7. Y la cámara | Parte 7 |
| 8 y 9. Errores típicos y lo simplificado | Partes 8 y 9 |
| 10. Palabras nuevas | Parte 11 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: las manos de Ana, yéndose hacia atrás con el huevo dentro.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** En P7.4 el vaso lleva, por fin, **agua**. Es el tema que has estado esperando desde el principio del curso. Si hoy algo se te resiste, será que la energía no pregunte por el tiempo. Piensa en el saco del desván. ¿Le importa al suelo si lo subiste en un minuto o en una hora?
