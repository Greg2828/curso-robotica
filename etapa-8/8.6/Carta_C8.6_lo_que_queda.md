# Carta del cuaderno C8.6

## Las notas al margen

*Para leer antes de abrir `C8.6_lo_que_queda.ipynb`. Va después de la carta de P8.6. Con esta se acaba la etapa 8.*

---

Querido nieto:

Cuando tu abuela estrenó el horno eléctrico, venía con un **manual**. Un librito gris, con una tabla. «Bizcocho: mando en el 6, cuarenta minutos.»

Tu abuela lo hizo al pie de la letra. Y salió una suela.

Mi suegra le dijo: «Tira ese librito y hazlo a ojo, como toda la vida». Y mi hermana le dijo lo contrario: «El manual lo han escrito ingenieros. Lo estarás haciendo mal tú».

Tu abuela no hizo caso a ninguna de las dos. Cogió un lápiz. Y al lado del bizcocho, en el margen, escribió: **«un pelín menos»**.

La semana siguiente, junto al asado: **«diez minutos más»**. Junto a las magdalenas no escribió nada, porque salían bien.

En un mes tenía el horno dominado. Y mira lo que había hecho. No había escrito un libro de cocina. Había escrito **siete notas**. Lo demás ya venía impreso.

Esas notas al margen tienen nombre. Se llaman **residuo**. Hoy vas a entender por qué son tan baratas. Y cuándo hay que hacer caso a mi suegra y tirar el librito.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De C3.2:** mínimos cuadrados. Los pesos que menos fallan en total.
>
> **De C3.5:** una red con muchos pesos y pocos ejemplos se los aprende de memoria. El remedio es un freno: pesos pequeños, salvo que haya un buen motivo.
>
> **De P8.6:** la red que se suma a las reglas empieza con todos sus pesos a cero.

---

## Parte 1 · El muro

En P8.6, una red con las reglas delante aprendió en dos minutos a coger piezas torcidas. Otra igual, pero sin reglas, con los mismos intentos se quedó a medias.

> **¿Por qué es más fácil aprender lo que falta que aprenderlo todo?**

---

## Parte 2 · Lo que sobra

Tu abuela gira el mando, y mira el termómetro. El manual dice que al 5 le tocan 15 grados. *(Es un horno pequeño, de juguete. Los números son para verlos bien.)* El termómetro dice 15,3. La nota al margen es la resta:

$$\text{residuo} = \text{lo que pasa} - \text{lo que decía la regla}$$

Pasan 10 y decía 9: **+1**. Pasan 12 y decía 13: **−1**.

*(El «Tu turno 1»: `pasa - decia`. En ese orden.)*

Ahora compara los tamaños. Según gires el mando, este horno va de 5 a 25,6 grados. **Veinte** grados de diferencia. ¿Y el residuo? De −1,5 a 1,5. **Tres**.

Aprender el horno entero es aprenderse una cosa de tamaño veinte. Aprender las notas, una de tamaño tres. Y si te equivocas un poco al aprenderlas, te equivocas en un poco de algo pequeño.

---

## Parte 3 · Con pocos ejemplos

### 3.1 · Las dos hermanas

Dos redes iguales, con las mismas medidas. Una se llama **sola**, y tiene que aprender la temperatura entera. La otra, **residual**, y solo aprende las notas. Al contestar, suma lo que dice el manual y lo que dice ella. 25 del manual, −1,5 de la red: **23,5**.

*(El «Tu turno 2»: `regla + red`.)*

El cuaderno las entrena 200 veces con unas pocas medidas, y mira cuánto se equivocan de media:

| Medidas | El manual a secas | Red sola | Manual más red |
|---|---|---|---|
| 3 | 0,93 | **2,12** | 0,83 |
| 5 | 0,93 | 1,65 | 0,71 |
| 8 | 0,93 | 1,20 | 0,55 |
| 15 | 0,93 | 0,51 | 0,28 |
| 40 | 0,93 | 0,12 | 0,10 |

Con tres medidas, la que está sola falla más del **doble** que el librito gris. Es el consejo de mi suegra. Ha tirado a la basura lo que ya se sabía.

Míralas con tres medidas:

![Las mismas tres medidas para las dos. A la izquierda, la red sola: pasa por los tres puntos, pero donde no hay medidas se hunde hasta cero. A la derecha, la que se suma al manual: donde no hay medidas, sigue la recta del manual](imagenes/C8.6_tres_medidas.png)

Las dos pasan por los puntos naranjas. La diferencia está donde **no** hay puntos. A la izquierda, abajo, la sola se ha ido a cero. La otra sigue la recta.

### 3.2 · Lo que contesta quien no sabe

¿Por qué a cero? Por el freno. «Pesos pequeños, salvo que haya un buen motivo.» Donde no ha visto nada, no hay motivo. Y con los pesos pequeños, una red contesta **cero**.

Así que las dos, cuando no saben, contestan lo mismo: cero. Pero no **significa** lo mismo.

- Para la sola, cero es «el horno está a cero grados». Un disparate.
- Para la residual, cero es «no tengo nada que añadir. Haz lo que diga el manual».

Es la página de las magdalenas. Tu abuela no escribió nada, y no pasó nada malo.

> **Lo importante no es lo que sabe. Es lo que pasa cuando no sabe.**

### 3.3 · Un pero

El cuaderno dice que la residual **nunca** queda peor que el manual. En la tabla es verdad. Pero esas son las del medio, de 200 redes. Yo miré una por una:

| Medidas | Cuántas redes residuales quedan **peor** que el librito |
|---|---|
| 1 | 82 de cada 100 |
| 2 | 55 |
| 3 | 32 |
| 5 | 10 |
| 8 | 1 |

Con **una** medida, casi siempre estropea. Un poquito, pero estropea. Es natural. Ve que al 6 el horno va un grado más fuerte, y da por hecho que va más fuerte en **todas partes**.

A tu abuela le pasó. Un bizcocho quemado, y una semana entera con todo crudo.

Así que quédate con la idea, que es buena. Pero antes de escribir la primera nota, espera a tener unas cuantas. Cinco, mejor que una.

### 3.4 · Y con muchas

Mira la última fila de la primera tabla. Con 40 medidas ya casi da igual: 0,12 y 0,10. Con 100, empatan.

Mi suegra no era tonta. Quien ha hecho mil bizcochos no necesita librito. El problema es que en robótica casi nunca hay mil bizcochos. Cada medida es una pieza que hay que coger.

> **Buen sitio para parar.** El residuo es pequeño. Quien aprende el residuo, cuando no sabe, hace lo que diga la regla. Y con muchísimos ejemplos, da igual.

---

## Parte 4 · Frío, caliente

### 4.1 · Dos maneras de jugar

El horno te dice **cuánto** te has equivocado. En P8.6 no había termómetro. Nadie le decía a la mano «ladéate 12 grados». Solo veía si la pieza había salido bien.

¿Cuánto más cuesta? El cuaderno lo convierte en un juego. Hay unos números secretos, y hay que adivinarlos.

**Al primero** le dicen, en cada intento, lo que le falta en **cada** número. Con cautela, corrige la mitad. Creía 0 y le faltan 2: pasa a **1**. Creía 4 y le faltan −2: pasa a **3**.

*(El «Tu turno 3»: `creo + 0.5 * falta`.)*

**Al segundo** le dicen solo «frío» o «caliente». Más cerca, o más lejos. Prueba un paso al azar. Si se ha acercado, se lo queda.

| Números secretos | Le dicen cuánto | Frío o caliente |
|---|---|---|
| 1 | 3 intentos | 6 |
| 5 | 5 | 98 |
| 20 | 6 | 437 |
| 100 | **7** | **2.572** |

### 4.2 · Cómo crecen

![Los intentos que hacen falta según los números que haya que adivinar. A quien le dicen frío o caliente le hacen falta más y más, en línea recta, hasta 2.600 con cien números. A quien le dicen cuánto, la línea va pegada al suelo](imagenes/C8.6_frio_caliente.png)

Mira la verde. Con cien números tarda casi lo mismo que con uno. Los corrige **todos a la vez**.

La roja sube derecha. Repetí el juego con más tamaños, y sale una cuenta redonda: unos **veinticinco** intentos por cada número. Es que, de cada «frío», solo aprende una cosa. Y tiene cien que averiguar.

Ahí está la explicación de P8.6. La mano jugaba a la roja. Por eso necesitó casi mil intentos para veinte pesos. Y por eso su red tenía 20 pesos, y no 20.000.

> **Si puedes medir cuánto te has equivocado, mídelo. Probar a ciegas es lo último.**

Y si te toca enseñar a alguien, acuérdate de esto. «Está mal» es frío o caliente. «Te sobra un dedo por la izquierda» es la otra. Cuesta lo mismo decirlo.

---

## Parte 5 · El tope

En P8.6, dijera lo que dijera la red, no podía mover la mano más de 3 centímetros. ¿Para qué?

Esta red ha practicado con el mando entre 0 y 10. Un día alguien lo pone al 14. O se estropea el sensor, y llega un 30. ¿Qué contesta?

![Entre cero y diez, las tres curvas van juntas. Pasado el diez, la red sin tope se tira por un precipicio. La que lleva tope sigue de lejos lo que pasa de verdad](imagenes/C8.6_el_precipicio.png)

| Mando | De verdad | El manual | Con la red | Con la red y tope de 3 |
|---|---|---|---|---|
| 4 | 11,7 | 13 | **11,9** | 11,9 |
| 9 | 21,9 | 23 | **21,9** | 21,9 |
| 11 | 28,5 | 27 | 16,5 | 24 |
| 14 | 32,1 | 33 | **−954,8** | 30 |
| 30 | 66,4 | 65 | **−2.357.575** | 62 |

A 14, dice 954 grados bajo cero. No hay sitio en el universo tan frío. Y a 30, dos millones.

¿De dónde sale? Por dentro, esta red multiplica $x$ por sí misma hasta siete veces. Entre 0 y 10, esas potencias se compensan unas a otras. Un paso más allá, la más grande se come a las demás. Lo repetí con otras cuatro tandas de medidas. Las cinco se tiran por el mismo precipicio.

Lo malo no es que falle. Lo malo es que lo dice **igual de tranquila**.

El tope recorta. 1 se queda en 1. 50 se queda en 3. −50, en −3.

*(El «Tu turno 4»: `np.clip(red, -tope, tope)`. Con el menos en el primero.)*

> **El tope no la hace más lista. Hace que sus errores sean pequeños.**

Tu abuela lo tenía también. En los márgenes ponía «un pelín menos», «un pelín más». Nunca escribió «mando al 400».

---

## Parte 6 · Cuando el librito estorba

¿Y si el manual fuera de **otro horno**? De uno que calienta cuando este enfría. Entonces hay que aprender dos cosas: a deshacer el manual, y luego lo de verdad.

¿Cómo se sabe si un librito sirve? Compáralo con no tener ninguno. Quien no tiene librito, lo más sensato que puede decir es siempre la temperatura del medio. Si el librito falla **menos** que eso, sirve. Falla 1 frente a 5: sí. Falla 8 frente a 5: no.

*(El «Tu turno 5»: `falla_regla < falla_media`.)*

Con cinco medidas:

| Librito | Falla él solo | ¿Sirve? | Red sola | Librito más red |
|---|---|---|---|---|
| El suyo | 0,93 | sí | 1,65 | **0,71** |
| De un horno parecido | 1,34 | sí | 1,65 | **0,97** |
| De **otro** horno | 10,06 | no | **1,65** | 5,67 |

El de en medio es el importante. No hace falta que el manual sea **bueno**. Basta con que sea mejor que nada. Con el tercero, falla el triple que si lo hubiera tirado. Ahí tenía razón mi suegra.

Le di más medidas, a ver si se le pasaba:

| Medidas | Red sola | Con el librito de otro horno |
|---|---|---|
| 5 | 1,65 | 5,67 |
| 15 | 0,51 | 1,70 |
| 40 | 0,12 | 0,26 |
| 100 | 0,06 | 0,10 |

Se le pasa, pero siempre va por detrás. Un mal consejo cuesta de olvidar.

---

## Parte 7 · ¿Y la cámara?

Hoy no ha salido, y conviene decir dónde está.

En P8.6, las notas al margen dependían de **cuánto se inclinaba** la pieza. Y eso lo había visto la mano con su ojo. Sin ojo, la red solo podría poner la misma nota en todas las páginas: «un poco a la izquierda, siempre». Con ojo, puede escribir una distinta para cada caso.

La regla dice lo que es igual todos los días. La cámara, lo que hoy es diferente. Y la red aprende a convertir lo uno en lo otro.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Empezar la red residual con pesos al azar | El primer día estropea lo que iba bien | A cero |
| Darle a la red todo el poder | Un número raro, y una barbaridad | Un tope |
| Hacer una regla «casi buena» y no mirar si ayuda | Puede estorbar | Compárala con no tenerla |
| Probar a ciegas cuando podías medir el error | Miles de intentos para nada | Si sabes cuánto, mínimos cuadrados |

---

## Parte 9 · Lo que está simplificado

**La red de P8.6 no tiene capa escondida.** Le bastaba con sumas y productos. Si la corrección tuviera curvas, haría falta una como la de C3.6.

**Aquí la red corrige una vez, antes de moverse.** Muchas políticas residuales corrigen a cada instante, mirando. Es el copiloto de P7.7, encima de lo de hoy.

**Las reglas también se pueden aprender.** En la etapa 10, lo de debajo no será un programa escrito. Será una red que ha aprendido imitando. Y encima se pondrá otra, que la mejore.

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La residual sale peor que el manual, y por mucho | El residuo está al revés. Es lo que pasa, menos lo que decía |
| En el 3, el juego no acaba nunca | Le estás restando la mitad de lo que falta. Se **suma** |
| Con tope, todo sale 3 | En `np.clip` van primero el número, luego el de abajo, luego el de arriba |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Residuo | Lo que pasa, menos lo que decía la regla |
| Conocimiento previo | Lo que traes sabido antes del primer ejemplo |
| Señal de error | Saber cuánto te has equivocado, y hacia dónde |
| Señal de premio | Saber solo si ha salido bien o mal |

---

## Parte 12 · Mira lo que ya sabe hacer

Se acaba la etapa 8. Vuelve la vista atrás un momento.

En P8.1, una mano que flotaba se despertó con un brazo, y no sabía ni hasta dónde llegaba. Ahora lo sabe. Sabe ir por donde quiere sin dar latigazos. Sabe rodear lo que hay en medio, y acordarse del camino. Sabe lo que pesa su cuerpo, y lo que lleva en la mano. Trabaja en cadena, y si falla, lo nota y repite. Y cuando la bandeja se tuerce, escribe una nota al margen.

En la etapa 9 le espera otra cosa. El mundo está lleno de objetos que solo se mueven **de una manera**. Cajones. Palancas. Tapas. Tornillos. Con ellos no vale decidir adónde va la mano. Hay que dejarse llevar.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Lo que sobra | Partes 1 y 2 |
| 3. Con pocos ejemplos | Parte 3 |
| 4. Saber cuánto, o saber solo si | Parte 4 |
| 5. El tope | Parte 5 |
| 6. Cuando las reglas estorban | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 8 y 9 |
| 9 y 10. Palabras nuevas y fin de la etapa | Partes 11 y 12 |

Hora y media, y cinco «Tu turno», todos de una línea. El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un librito gris, manchado de harina. Y en el margen, a lápiz: «un pelín menos».

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Todavía lo tengo. Si hoy algo se te resiste, será por qué «no saber» sale barato. Piensa en la página de las magdalenas. No tiene ninguna nota. ¿Qué hizo tu abuela el día que tocaban magdalenas?
