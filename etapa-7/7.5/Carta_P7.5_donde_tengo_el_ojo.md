# Carta del cuaderno P7.5

## El día que te sentaste en mis gafas

*Para leer antes de abrir `P7.5_donde_tengo_el_ojo.ipynb`. Va después de la carta de C7.4.*

---

Querido nieto:

Tenías cuatro años y saltaste al sillón. Debajo estaban mis gafas.

Las enderecé como pude, con los dedos. Me las puse. Todo parecía normal. La mesa, la ventana, tu cara de susto. Fui a coger el vaso, y cogí **aire**. Dos dedos a la derecha.

Otra vez. Aire.

Tu abuela decía que llamara a la óptica. Yo hice otra cosa. Levanté la mano y me la miré. Moví el pulgar.

Y ahí estaba la gracia. Dónde tengo el pulgar lo sé sin mirar. Me lo dice el brazo. Pero mis ojos lo veían dos dedos más allá. El pulgar no se había movido de sitio. Eran las gafas.

Estuve un rato así, moviendo la mano delante de la cara como un tonto. Lejos, cerca, a un lado, a otro. Y luego cogí el vaso a la primera. Y el pan. Y a ti, de la nariz.

Nadie me había dicho cuánto estaban torcidas. No había medido nada. Me había **mirado la mano**.

Hoy la tuya hace lo mismo.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P7.1:** para pasar un punto de la mesa a lo que ve la mano, se resta el sitio y se deshace el giro.
>
> **De P2.4:** lo que está el doble de lejos sale la mitad de grande en la foto.
>
> **De P3.7:** para llevar la yema a un píxel, miras cuánto cambia el píxel con cada motor, y resuelves con mínimos cuadrados.

---

## Parte 1 · El muro

Hasta hoy le hemos hecho una trampa a la mano. Sabía, sin averiguarlo, **dónde está su ojo**. A cuántos milímetros de la palma, y hacia dónde mira. Se lo dábamos hecho.

En un robot de verdad, la cámara va en un soporte con cuatro tornillos. Alguien le da un codazo al limpiar. Se tuerce dos grados. Y ya no acierta ni una pieza.

![Una foto desde el ojo de la mano, con sus dedos y una pegatina en la mesa. Está torcido más de tres grados, y no se nota](imagenes/P7.5_no_se_nota_nada.png)

Esto es lo que ve con el ojo torcido. Míralo despacio. ¿Qué le notas?

Nada. **Ese es el problema.**

> **¿Cómo sabes que tu ojo está mal, si solo tienes ese ojo para mirarlo?**

---

## Parte 2 · Un ojo son siete números

`atornillar(1)` le da el codazo. Mueve el ojo unos milímetros, lo tuerce unos grados y le cambia un poco el foco. Cuánto, es un **secreto**, y va en un sobre cerrado.

Son siete números:

- **Tres de sitio.** Cuánto se ha corrido adelante, de lado y arriba.
- **Tres de giro.** Cuánto se ha torcido, en cada una de las tres direcciones.
- **El foco.** Cuánto aumenta.

La mano solo tiene el papel del fabricante, que dice cómo **debería** estar.

¿Cuál de los siete hace más daño? Los moví de uno en uno, y miré cuánto fallaba luego al señalar un sitio en la mesa:

| Le pasa solo esto | Falla en la mesa |
|---|---|
| Corrido 10 mm | entre 5 y 11 mm |
| Torcido 3 grados | entre 4 y **25** mm |
| El foco, un 5 por ciento | 2 mm |

(Depende de hacia dónde se corra y hacia dónde se tuerza. En el peor caso, tres graditos son dos dedos y medio.)

Torcerse es lo malo. Y tres grados son mis gafas.

---

## Parte 3 · Dónde tendría que verse

Cada yema lleva un **lunar** en la punta. De cada lunar sabemos dos cosas. Dónde está en la palma, porque el dedo lo mueve ella. Y en qué píxel sale, porque lo ve.

Entre las dos cosas está el ojo. Si el ojo estuviera como dice el papel, ¿en qué píxel **tendría** que salir? Son dos pasos.

### 3.1 · Pasarlo al ojo

Es la cuenta de P7.1, con el ojo en vez de la mano. Restas dónde está el ojo, y deshaces su giro.

Con un punto solo era `giro.T @ (punto - sitio)`. Ahora hay cien, uno por fila. Con las filas tumbadas, se escribe al revés, y la traspuesta desaparece:

*(El «Tu turno 1»: `(puntos - sitio) @ giro`.)*

El corrector lo prueba con un punto a 10 centímetros **delante** de un ojo que está en el cero, girado un cuarto de vuelta. Sale (0, −0,1, 0): 10 centímetros al **lado**. Tú tampoco te mueves cuando giras la cabeza, y la puerta pasa de estar delante a estar a tu derecha.

### 3.2 · Del ojo a la foto

El ojo da tres números por punto. Cuánto a la derecha, cuánto arriba, y cuánto hacia **atrás**. Hacia atrás, sí. Es manía de las cámaras. Lo que hay hacia delante es ese, cambiado de signo.

Ahora, lo de P2.4. Lo que se aparta del centro es foco por lo que se aparta de verdad, entre lo lejos que está:

$$\text{columna} = 240 + \frac{\text{foco} \cdot \text{derecha}}{\text{delante}} \qquad \text{fila} = 180 - \frac{\text{foco} \cdot \text{arriba}}{\text{delante}}$$

240 y 180 son el centro de la foto. Y la fila **resta**, porque en una foto las filas se cuentan hacia abajo.

A mano. Foco 300, un lunar 10 centímetros a la derecha y a 20 de distancia: 300 · 0,1 / 0,2 = 150. Columna 240 + 150 = **390**. Otro, 10 centímetros arriba: fila 180 − 150 = **30**.

*(El «Tu turno 2» son esas dos líneas. Y esos son los números del corrector.)*

### 3.3 · Las rayas

La mano mueve los dedos a cuarenta posturas, y se mira en cada una. Ve 99 lunares. Aquí están: dónde los **ve**, y dónde los **esperaba**.

![Noventa y nueve lunares. Una raya une dónde esperaba ver cada uno y dónde lo ha visto. Casi todas las rayas van hacia la derecha](imagenes/P7.5_dos_dedos_a_la_derecha.png)

Se equivoca en 25 píxeles, de media.

Pero no mires cuánto. Mira **hacia dónde**. Casi todas las rayas van al mismo lado. A la derecha.

Si fallaran los dedos, cada raya iría por su cuenta. Una arriba, otra abajo, otra de lado. Y van juntas, como la hierba con viento. Lo que está mal es algo **común** a todas. El ojo.

Así supe yo que eran las gafas y no el pulgar.

---

## Parte 4 · Mover los números

### 4.1 · Un poquito de cada

Tenemos siete números equivocados. Queremos los que hagan que las rayas se queden en nada.

Es lo mismo que llevar la yema a un píxel, en P3.7. Allí movías motores. Aquí mueves los números del ojo:

1. Mueve **un poquito** cada número, y mira cuánto cambia cada píxel. Una décima de milímetro. Una décima de grado. Sale una tabla con siete columnas.
2. Busca qué mezcla de esos siete cambios tapa el error.
3. Da ese paso. Y repite, porque la tabla cambia un poco al moverte.

El paso lo busca la cuenta de siempre. *(El «Tu turno 3»: `np.linalg.lstsq(tabla, error, rcond=None)[0]`. Primero la tabla, luego el error.)*

El corrector le pone una fácil. Dos números, tres píxeles. El primer número mueve el primer píxel 1. El segundo mueve el segundo píxel 2. El tercer píxel no lo mueve ninguno. Y falta por tapar 3, 4 y 5:

```text
primer píxel:   1 · a = 3     →   a = 3
segundo píxel:  2 · b = 4     →   b = 2
tercer píxel:   0 = 5         →   qué le vamos a hacer
```

Sale (3, 2). El tercero se queda como está. Los mínimos cuadrados son así. Arreglan lo que se puede.

### 4.2 · Dos pasos

| Vuelta | Falla |
|---|---|
| Con el papel del fabricante | 14,4 píxeles |
| Después de un paso | 0,8 |
| Después de dos | **0,7** |
| Tres, cuatro, cinco… | 0,7 |

*(Aquí la cuenta mira las columnas y las filas por separado. Por eso dice 14 y no 25.)*

De un manotazo. Ni entrenar toda la noche, ni miles de fotos.

Y no baja de 0,7. Es que, cuando un dedo tapa medio lunar, el centro de lo que ve no es el centro de verdad. Con cien lunares, unos despistes se compensan con otros.

> **Buen sitio para parar.** La mano sabe dónde están sus dedos sin mirarlos. Si los ve en otro sitio, y todos hacia el mismo lado, el que está mal es el ojo. Se mueven los siete números hasta que lo que espera coincida con lo que ve.

---

## Parte 5 · De la foto a la mesa

### 5.1 · Un píxel es una dirección

Ahora, al revés. Ve una pegatina en un píxel. ¿Dónde está en la mesa?

Un píxel **no es un sitio**. Es una dirección: «algo hay por ahí». Una estrella y una farola pueden caer en el mismo píxel.

Pero si sabes que está **en la mesa**, ya está. Sales del ojo en esa dirección, y andas hasta que la altura sea cero.

¿Cuántos pasos? El ojo está a una altura. Cada paso baja un poco. La altura, entre lo que baja en cada paso:

$$\text{sitio} = \text{ojo} - \text{dirección} \cdot \frac{\text{altura del ojo}}{\text{lo que baja la dirección}}$$

El menos está porque la dirección, al bajar, es negativa. Menos entre menos, más.

A mano. El ojo a 0,2 de altura. La dirección avanza 1 y baja 2. Los pasos son 0,2 / 2 = 0,1. En una décima de paso, avanza **0,1**. La pegatina está en (0,1, 0, 0).

*(El «Tu turno 4»: `ojo - direccion * ojo[2] / direccion[2]`. El `[2]` es el tercero, la altura.)*

### 5.2 · Sin tocar la mesa

| | Falla en la mesa |
|---|---|
| Con el papel del fabricante | casi **3 centímetros** |
| Después de mirarse los dedos | **1 milímetro** |

Con el papel, la mano tiraría el vaso.

Y ahora piensa en lo que **no** ha hecho. No ha tocado la mesa. No ha usado un tablero de cuadros, que es lo que usan en las fábricas. Nadie le ha dicho dónde había una sola pegatina.

Se ha mirado los dedos.

---

## Parte 6 · Lo que ve la mano

Para medir **fuera** se ha mirado **dentro**. ¿Cuánto tiene que mirarse? ¿Y vale con un dedo?

| Se mira… | Falla en la mesa |
|---|---|
| 2 veces, los cuatro dedos | 5,2 mm |
| **5 veces, los cuatro** | **1,9** |
| 15 veces, los cuatro | 1,1 |
| 40 veces, los cuatro | 0,7 |
| 40 veces, solo el pulgar | 1,5 |
| **40 veces, solo el índice** | **5,1** |

Con mirarse **dos** veces ya le gana al papel del fabricante, y de largo.

Y mira las dos en negrita. Cuarenta miradas al índice son peores que cinco a los cuatro dedos.

No es cuestión de muchas. Es cuestión de **distintas**. Cerca y lejos, a un lado y al otro. El índice se mueve siempre por el mismo trocito de la foto. Es como querer saber cómo es un pueblo asomándote cuarenta veces a la misma ventana.

Me quedé con una duda. ¿Lo **nota** ella? Quiero decir: cuando se mira solo el índice, ¿le encajan las cuentas?

| Se ha mirado… | En sus propias fotos falla | En la mesa falla |
|---|---|---|
| **2 veces** | **0,33 píxeles** | 4,4 mm |
| 5 | 0,57 | 1,9 |
| 15 | 0,55 | 1,1 |
| 40 | 0,56 | **0,7** |
| **40, solo el índice** | **0,43** | **6,1** |

Léela despacio, que es de las que dan escalofrío. Las dos que **mejor** le encajan son las dos que **peor** señalan.

Con dos miradas tiene muy pocas rayas que cuadrar, y siete números para cuadrarlas. Le sobra sitio para hacer trampas sin saberlo. Le sale redondo, y está mal. No, no lo nota. No puede.

La única manera de saberlo es preguntarle **otra cosa**. Una pegatina en la mesa, que no haya visto nunca.

---

## Parte 7 · La mente del robot

### 7.1 · Abrir el sobre

¿Ha descubierto los siete números?

| | El secreto | Lo que cree |
|---|---|---|
| Corrido, x | −5,6 mm | −5,9 |
| Corrido, y | −2,3 mm | −1,0 |
| Corrido, z | 9,8 mm | 10,5 |
| Torcido, x | 1,4 grados | 1,1 |
| Torcido, y | 3,3 grados | 3,1 |
| Torcido, z | 1,3 grados | 1,1 |
| Foco | 308,9 | **313,7** |

Casi todo. Sabe que el ojo está corrido un centímetro, y torcido más de tres grados.

Pero no los clava. El foco le sale cinco píxeles largo. El sitio, un milímetro corrido. **¿Y aun así acierta en la mesa?**

Sí. Porque unos errores **tapan** a otros. Un foco un poco más largo se ve casi igual que estar un poco más cerca.

> **Acertar no demuestra que lo de dentro sea verdad.** Guárdate esta frase para toda la vida. Sirve para robots, y para cuñados.

Le atornillé **catorce** ojos distintos, cada uno torcido a su manera. Sin calibrar, señalaban a entre 5 y 36 milímetros de donde era. Después, los catorce a menos de milímetro y medio. De media, 0,8.

¿Y el foco? Le salió largo en **los catorce**. Siempre entre 3 y 5 píxeles, y siempre hacia el mismo lado. No es mala suerte, entonces. Es una manía. No la perjudica en nada, y si solo miras la mesa no te enteras nunca de que la tiene.

### 7.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Dónde están sus dedos, sin mirarlos. Y dónde tiene el ojo, después de mirarlos |
| ¿Qué cree que pasará? | En qué píxel **tendría** que salir cada lunar |
| ¿De qué duda? | De nada, y debería. El foco y la distancia no los distingue, y no lo dice |
| ¿Qué mira? | A sí misma |
| ¿Dónde lo tiene guardado? | En siete números |

---

## Parte 8 · Dónde está hoy el aprendizaje

En siete números. Poquísimos. Y todos **significan** algo. Los lees, y dices: «está torcida tres grados».

Una red de miles de pesos también habría aprendido a pasar de píxeles a milímetros. Habría necesitado miles de fotos. Y con el siguiente codazo, vuelta a empezar.

> Cuando **conoces** la forma del problema, úsala. Y deja que se aprenda solo lo que no sabes.

**¿Y una persona?** Ponte unas gafas de prisma, que lo corren todo a un lado, e intenta tocar un vaso. Fallas por un palmo. A los pocos minutos aciertas. Y basta con que te **veas la mano** mientras lo intentas. Si te la tapan, no aprendes. Lo probó Hermann von Helmholtz hacia 1860.

**¿Y un bebé?** Hacia los tres meses se pasa ratos enteros mirándose la mano. La abre, la cierra, la aleja, la acerca. Parece que está embobado. Está **calibrando**.

**Dónde falla la comparación.** Cuando te quitas las gafas de prisma, fallas hacia el **otro** lado un rato. Tu cerebro no guarda siete números. Corrige la cadena entera, del ojo al hombro.

Y hay una trampa escondida en todo esto. Todo se apoya en que los dedos **no mienten**. ¿Y si mienten?

Le puse los dedos mentirosos. Cada motor dice un ángulo, y está en otro:

| Cada motor miente… | En sus fotos falla | En la mesa falla |
|---|---|---|
| Nada | 0,6 píxeles | 0,9 mm |
| Medio grado | 0,9 | 1,2 |
| 1 grado | 1,5 | 2,2 |
| 2 | 2,8 | 4,6 |
| 5 | 6,9 | **12** |

Le echa la culpa al **ojo** de lo que hacen los dedos, y lo calibra mal. Con cinco grados de mentira se queda a más de un centímetro.

Pero mira la columna de en medio. Aquí **sí** hay aviso. Los dedos que mienten no mienten todos igual, así que no hay siete números que lo arreglen, y las fotos ya no encajan. Si un día calibras un robot y le quedan más de un par de píxeles, no toques más el ojo. Mira los motores.

---

## Parte 9 · El hito

**Menos de 2 milímetros de error en la mesa.** Con tres ojos atornillados de otra manera, que no ha visto nunca. Cada vez se mira, se calibra ella sola, y mide 40 pegatinas.

| Ojo | Fallaba | Calibrado |
|---|---|---|
| 7500 | 25,8 mm | 0,61 |
| 7501 | 25,6 mm | 0,69 |
| 7502 | 9,1 mm | 0,91 |

| Línea | Cómo leerla |
|---|---|
| `np.diag(POQUITO)` | Una tabla con los poquitos en la diagonal. Cada fila mueve **un solo** número |
| `.flatten()` | Convierte la tabla de columnas y filas en una lista larga |
| `calibrar(*mirarse(40, semilla))` | `mirarse` devuelve dos cosas, y el asterisco se las pasa por separado |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `atornillar(semilla)` | El codazo. Mueve, tuerce y cambia el foco del ojo. Devuelve el secreto |
| `mirarse(cuantas, semilla, dedos)` | Mueve los dedos, hace fotos y apunta dónde está cada lunar en la palma y en qué píxel sale |
| `el_ojo_segun(numeros)` | De los siete números al sitio, el giro y el foco |
| `la_palma()` | Dónde está la palma en la mesa. Lo sabe por los motores de la muñeca |

| Qué ves | Qué pasa |
|---|---|
| Los píxeles esperados salen fuera de la foto | Los signos de `al_pixel`. La columna **suma** y la fila **resta** |
| El fallo no baja con las vueltas | En `el_paso`, primero la tabla y después el error |
| Las pegatinas salen a metros de distancia | En `hasta_la_mesa` va un **menos** |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Calibrar | Averiguar los números de un aparato comparando lo que mide con algo que sabes seguro |
| Parámetros intrínsecos | Los del ojo por dentro. Aquí, el foco |
| Parámetros extrínsecos | Dónde está el ojo, y hacia dónde mira |
| Calibración mano-ojo | Averiguar dónde está la cámara respecto a la mano |

Del píxel a la mesa lo usarás en 7.6, y en cualquier célula con cámara. Calibrarse mirándose volverá en la etapa 15, con la mano **de verdad**. Y lo de siete números con sentido, o una red, en la etapa 8.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Un ojo torcido | Partes 1 y 2 |
| 3. Dónde tendría que verse | Parte 3 |
| 4. Mover los números | Parte 4 |
| 5. De la foto a la mesa | Parte 5 |
| 6. Lo que ve la mano | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 7.5 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: tu abuelo, con las gafas torcidas, moviendo el pulgar delante de la cara.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** ¿Por qué se confunden justo el foco y la distancia? En la carta de C7.5 hay una escopeta de feria, y mi padre dando un paso atrás. Si hoy algo se te resiste, será lo de «hacia atrás» de la cámara. No le busques la lógica. Alguien lo decidió un martes. Tú, donde ponga `delante`, piensa en delante.
