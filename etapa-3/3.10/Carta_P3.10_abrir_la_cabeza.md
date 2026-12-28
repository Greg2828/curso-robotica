# Carta del cuaderno P3.10

## Los hombrecillos de la radio

*Para leer antes de abrir `P3.10_abrir_la_cabeza.ipynb`. Va después de la carta de C3.9.*

---

Querido nieto:

Con seis años desmonté la radio de mi madre. Estaba convencido de que dentro había unos hombrecillos muy pequeños, con sus trompetas y sus guitarras, y quería verlos.

Quité cuatro tornillos. Separé la tapa. Y no había hombrecillos. Había cables, unas lámparas de cristal, una rueda con un hilo. Toqué un cable, y la música **se fue**. Lo volví a poner, y volvió. Toqué otro, y solo se oyó más bajo. Un tercero, y nada: la radio ni se inmutó.

Me cayó una buena. Pero aquella tarde, sin saberlo, hice exactamente lo que vas a hacer tú hoy.

La red de P3.5 sabe dónde acabará la yema, con menos de un milímetro de error. ¿**Cómo** lo sabe? ¿Hay ahí dentro algo parecido a un dedo? ¿Sabe que existe una articulación? Nadie se lo ha dicho nunca. Solo ha visto órdenes y yemas.

Coge el destornillador.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P3.4:** una neurona multiplica, suma y, si sale negativo, se calla.
>
> **De C3.6:** una capa entera es una matriz por una flecha.
>
> **De C3.7:** los mínimos cuadrados con freno.
>
> **De C3.1:** que dos cosas vayan juntas no quiere decir que una cause la otra. Para saberlo hay que **intervenir**.

---

## Parte 1 · Escuchar

### 1.1 · Lo que hay encima de la mesa

Para poder mirarlas una a una, hoy usamos una red **estrecha**: solo 16 neuronas en medio. Falla 1,3 milímetros, un poquito más que la grande. Y abierta encima de la mesa son cuatro tablas de números. No hay más:

| Tabla | Qué es | Tamaño |
|---|---|---|
| `W` | Con qué pesos escucha cada neurona a los 4 motores | 16 × 4 |
| `b` | Sus 16 sesgos | 16 |
| `V` | Cuánto influye cada neurona en los 3 números de salida | 3 × 16 |
| `c` | Los 3 sesgos de la salida | 3 |

Lo que dice una neurona en un momento dado se llama su **activación**. Para saberla, haces la capa de C3.6 y la pasas por el codo.

A mano, con una red de juguete de dos neuronas. La primera escucha solo al primer motor, con peso 1. La segunda, solo al segundo, con peso −1, y tiene un sesgo de 0,5. Llega la postura (2, 3):

```text
     neurona 1:     1 × 2           =   2         codo →  2
     neurona 2:    −1 × 3  +  0,5   =  −2,5       codo →  0
```

*(El «Tu turno 1» es esa capa, con todas las posturas a la vez. Ahora hay una postura **por fila**, así que la tabla va tumbada: `x @ W.T + b`. Es la misma cuenta, vista desde el otro lado de la mesa.)*

### 1.2 · Y no se entiende nada

Movemos cada motor, de punta a punta, y escuchamos a las dieciséis:

![Cuatro gráficas, una por motor, con dieciséis líneas cada una. Unas suben, otras bajan, y varias están en cero hasta cierto ángulo](imagenes/P3.10_escuchar.png)

Unas suben, otras bajan. Muchas se despiertan a partir de cierto ángulo: son los codos. Ninguna lleva un cartel que diga «yema», ni «hueso». A simple vista, **no se entiende nada**.

Es la tapa de la radio. Cables. Hacen falta herramientas.

---

## Parte 2 · Lesiones

### 2.1 · Tocar un cable y escuchar

En el siglo XIX, un médico francés tuvo un paciente que solo sabía decir una sílaba: «tan». Lo entendía todo. Pero no podía hablar. Cuando murió, encontraron el daño en un sitio muy concreto del lado izquierdo del cerebro. Así, de golpe en golpe y de desgracia en desgracia, se empezó a saber para qué servía cada parte.

Vamos a hacer lo mismo con dos ventajas enormes: **no le duele**, y la puedes dejar como estaba.

Se apaga una neurona. Diga lo que diga, vale cero. Y se mira cuánto se equivoca la red sin ella.

*(El «Tu turno 2» es una línea: en la copia, la columna `n` entera vale 0. `[:, n]` se lee «todas las filas, columna n». Y fíjate en que se trabaja sobre una **copia**. Si no, la lesión sería para siempre. Alias y copia, de los primeros cuadernos.)*

![A la izquierda, el error al apagar cada neurona: cuatro pasan de 10 milímetros, y varias casi no se notan. A la derecha, a qué motores escucha cada una](imagenes/P3.10_lesiones.png)

No son todas iguales. Sin la 2, el error salta de 1,3 a **17,7 milímetros**. Sin la 0, a 1,5: ni se nota.

Y lo que se pierde cuadra con lo que cada una escuchaba. Mira la tabla de colores. La neurona **10** escucha sobre todo al motor de **lado**. Sin ella, la red falla el triple hacia el lado que hacia arriba. La **2** escucha al medio y a la punta, los que doblan el dedo. Sin ella falla 16 milímetros hacia delante, 7 hacia arriba, y hacia el lado… 0,3. Ni se entera.

### 2.2 · Cuidado con lo que concluyes

Si le quitas una bujía a un coche, no anda. ¿Quiere decir eso que la bujía es la que anda?

Que algo falle al quitar una pieza dice que la pieza **hacía falta**. No dice que lo hiciera ella sola. Y a veces ni eso está claro. Mira lo que me salió al apagar **dos**:

| Apago | Falla |
|---|---|
| la 2 | 17,7 mm |
| la 2 **y además** la 9 | **14,8 mm** |

Le quito otra pieza, ¡y va **mejor**! La 9 llevaba tiempo tirando para un lado para compensar a la 2. Sin la 2, solo estorbaba. Es como dos que empujan un armario, uno por cada lado. Quita a uno, y el otro lo tira al suelo. Quita a los dos, y el armario se queda en su sitio, más o menos.

> **Una lesión dice qué hace falta. No dice cómo se hace.**

### 2.3 · La rehabilitación

Me quedé pensando en el paciente que solo decía «tan». Y se me ocurrió una prueba que no está en el cuaderno. Apagué la neurona 2, la más importante, **para siempre**. Y dejé que la red siguiera practicando con las quince que le quedaban:

![El error tras la lesión: 17,7 milímetros, y tras una época de práctica, 5; tras cinco, 1,5; tras diez, lo mismo que antes de la lesión](imagenes/P3.10_la_rehabilitacion.png)

Una vuelta a los datos: de 17,7 a 5,1. Dos: 2,8. **Diez: 1,3.** Lo mismo que antes. Las demás se han repartido su trabajo.

O sea, que la neurona «imprescindible» no lo era. Era imprescindible **para la red tal como estaba repartida**. En los cerebros también pasa, hasta cierto punto, y mucho más despacio. A eso se dedica la gente de rehabilitación, que son unos héroes.

---

## Parte 3 · Una sonda

### 3.1 · La gran pregunta

Antes de la yema está la articulación de la **punta**. La red no la ha visto jamás. Nadie le ha hablado de ella. Solo se le ha preguntado por la yema.

¿Sabrá, aun así, dónde está?

No se le puede preguntar: no sabe hablar. Pero podemos escuchar a sus dieciséis neuronas, e intentar **leerlo ahí**. Como el que le mira la cara a otro para saber si miente.

Una **sonda** es el lector más tonto del mundo: una mezcla de las 16 activaciones, cada una con su peso, más un número fijo. Los pesos se buscan con mínimos cuadrados, tus dos líneas de C3.7. Y ojo, que esto es lo importante: **a la red no se le toca ni un número**. Solo se la escucha.

Tiene que ser tonta a propósito. Si la sonda fuera muy lista, podría averiguar ella la respuesta, y no sabrías de quién es el mérito.

*(El «Tu turno 3» es la línea de C3.7, con los nombres cambiados: `T` son las activaciones con su columna de unos, y `sitios`, lo que quieres leer. La prueba del corrector: con entradas 0, 1 y 2, y respuestas 1, 3 y 5, tiene que salir «por 2, más 1».)*

### 3.2 · Está ahí

Ponemos la sonda con 500 posturas, y la examinamos en 200 nuevas:

| | Falla |
|---|---|
| Diciendo siempre la media | 28,0 mm |
| Leyendo sus neuronas | **1,2 mm** |

**Un milímetro.** En una red a la que solo se le ha preguntado por la yema, está escrito dónde queda la articulación de antes.

A mí, la primera vez que lo vi, se me puso la carne de gallina. Así que me fui a dar un paseo antes de creérmelo.

---

## Parte 4 · Un respiro

> **Buen sitio para parar.** Se la escucha, y no se entiende nada. Se apagan piezas, y se sabe cuáles hacen falta. Se le pone un lector tonto, y resulta que dentro está escrito algo que nadie le enseñó.
>
> Es un resultado precioso. Y por eso mismo, lo que toca ahora es intentar **romperlo**.

---

## Parte 5 · El zahorí

### 5.1 · Agua en todas partes

En el pueblo de tu abuela había un zahorí. Un hombre que encontraba agua con una varita de avellano. Se paseaba por tu campo, muy concentrado, y de pronto la varita se inclinaba: «Aquí». Cavaban. Y había agua. **Siempre.** Venían a buscarlo de toda la comarca.

Hasta que un sobrino, con mala idea, cavó en diez sitios donde la varita **no** se había movido. Había agua en los diez. Aquel valle es una esponja. Había agua en todas partes.

El zahorí no mentía. Es que nadie había hecho la prueba que faltaba.

Eso se llama un **control**: repetir el experimento quitando justo lo que crees que importa. Si sale igual, no importaba.

### 5.2 · Tres pozos donde la varita no se movió

¿Y si leer la articulación no tuviera ningún mérito?

- *¿Y si se puede leer directamente en las **órdenes**, sin red ninguna?*
- *¿Y si vale **cualquier** red, aunque no haya aprendido nada?*
- *¿Y si la sonda es tan lista que encuentra lo que sea?* Se le dan las respuestas **barajadas**, sin ton ni son, a ver si también acierta.

![Barras con el error de cada lectura: 1,2 milímetros en la red; 4,9 en las órdenes; 6,0 en una red recién nacida; 30,9 con las respuestas barajadas; 28 diciendo siempre la media](imagenes/P3.10_los_controles.png)

Aguanta. La sonda en la red es **cuatro veces mejor** que el mejor de sus controles.

Pero mira la segunda barra. Leyendo las órdenes, **sin red ninguna**, ya se acierta con 4,9 milímetros. Imagínate a alguien muy contento, contándote en una reunión: «¡Leemos la articulación dentro de la red con solo 5 milímetros de error!». Y no habría descubierto **nada**. Agua en todas partes. El mérito no es el número. Es la **diferencia con los controles**.

*(El «Tu turno 4» es esa división: el control más pequeño, que es el más peligroso, entre el error de la sonda. Con `min`, y no con la media. Hay que ganarle al mejor rival, no a un rival de andar por casa.)*

> **Un resultado bonito sin un control no es un resultado.**

Al aprender dónde acaba la yema, la red ha tenido que construir por el camino algo muy parecido a la articulación. **Nadie se lo pidió.** Le hacía falta.

---

## Parte 6 · El dedo que lleva dentro

Con otra sonda igual se lee la articulación del **medio**: 0,7 milímetros. El nudillo no se mueve de su sitio. Con los tres puntos, y la yema que contesta la red, podemos dibujar encima de la foto **el dedo que hay dentro de la red**:

![Cuatro fotos oscurecidas de la mano con un esqueleto dibujado encima del dedo índice, que encaja en todas las posturas](imagenes/P3.10_el_dedo_que_lleva_dentro.png)

Se parece mucho a los rayos X de P3.6, ¿verdad? Pues no tienen nada que ver. Aquellos salían del **plano del fabricante**. Estos salen de una red que no ha visto un plano en su vida. Balbuceó, y se hizo uno.

---

## Parte 7 · ¿Lo sabe, o lo usa?

### 7.1 · Meterle una idea falsa

Una sonda dice que algo **se puede leer**. No dice que la red lo **use** para contestar. A lo mejor está ahí escrito, en un rincón, y ella ni lo mira. ¿Cómo se sabe? Como siempre que hay que separar «van juntas» de «una causa la otra». **Interviniendo.**

Vamos a meterle una idea en la cabeza. Cambiamos un poco lo que dicen sus neuronas, lo justo para que la sonda lea *«la articulación está 10 milímetros más allá»*. Nada más. Y miramos dónde dice ahora que está la yema.

Si la red usa esa idea como tú usas un hueso, la yema tendría que irse detrás. En la vida real, cuando esa articulación avanza 10, la yema avanza unos 16.

| Le hago creer que la articulación está… | La yema que contesta se va | En la vida real se iría |
|---|---|---|
| 10 mm hacia delante | 10 delante, 0 arriba | 16 delante, 4 arriba |
| 10 mm hacia arriba | 6 **hacia atrás**, 5 arriba | 1 delante, 15 arriba |

### 7.2 · A medias

La empujas hacia delante, y te sigue, pero solo dos tercios de lo que tocaría. La empujas hacia arriba, y sube la tercera parte. Y encima se va **hacia atrás**, que no venía a cuento.

¿Conclusión? La información **está**, y se lee con muchísima precisión. Pero la red no la usa como un hueso, con su nombre y su sitio. La lleva repartida, mezclada con otras cosas, a su manera.

Y todavía hay que ser más desconfiado, porque el experimento también tiene su trampa. Miré qué les hacíamos decir a las neuronas con ese empujón. Una de cada tres veces les hacíamos decir un número **negativo**. Y una neurona con codo no puede decir números negativos. Jamás. O sea, que la hemos puesto en un estado en el que ella no se pone nunca. ¿Lo que contesta entonces es lo que piensa, o es como preguntarle a alguien boca abajo?

Mirar dentro casi nunca da un «sí» o un «no» redondos. **Desconfía de quien te lo venda así.**

---

## Parte 8 · La mente del robot

Hoy este apartado es el cuaderno entero.

**1. ¿Qué percibe, y qué se le escapa?**

Las cuatro órdenes. No percibe ninguna articulación.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

**Más de lo que se le ha preguntado.** Dentro está, con un milímetro de margen, dónde quedan la articulación anterior a la yema y la del medio. Lo has *leído*, y ha aguantado los controles.

**3. ¿Cómo decide?**

Con 16 neuronas que se reparten el trabajo de forma muy desigual. Lo sabes porque las has apagado una a una.

**4. ¿Qué ha cambiado dentro al aprender?**

Compárala con la recién nacida. Las mismas piezas, y leyéndola se falla cinco veces más. Lo que ha aparecido al aprender es **orden**. Un mapa del dedo que antes no estaba.

**5. ¿Qué ayuda necesita ahora?**

Ella, ninguna. Quien la necesita **eres tú**. Para fiarte de una red mucho más grande harán falta estas mismas herramientas, y mejores.

---

## Parte 9 · Dónde está hoy el aprendizaje

Al principio del curso nos preguntábamos si un robot puede hacerse una idea de su cuerpo. Aquí tienes una respuesta con pruebas: **sí, si la necesita para predecir lo que le pasa**. Nadie le dio un hueso. Lo encontró porque el mundo está hecho así, y no hay otra manera barata de acertar.

**¿Y un bebé?** Tampoco a él le explica nadie que tiene codo. En el cerebro de todos hay una zona donde está representado el cuerpo entero, dedo a dedo. Y cambia con la práctica: en quien toca el violín, la parte de los dedos de la mano izquierda ocupa más sitio.

**Dónde falla la comparación.** Aquí puedes ver las 16 neuronas a la vez, apagarlas y volver a encenderlas. En un cerebro hay unos 86 000 millones, y se mira por una rendija. Y no sabemos si esta red «siente» algo parecido a tener un dedo. No hay ninguna razón para pensarlo. **Que haya un mapa no quiere decir que haya alguien mirándolo.** Ni hombrecillos con trompetas.

---

## Parte 10 · El hito

**Localizar dentro de la red la articulación anterior a la yema, con menos de 5 milímetros de error.** Y como ya sabes que 5 milímetros solos no prueban nada, además tiene que ser **el doble de buena** que el mejor control.

El hito balbucea otra vez, y usa tus funciones con **otra** red, nacida de otra semilla:

| | |
|---|---|
| En la red | 1,07 mm |
| En las órdenes | 4,72 |
| En la red recién nacida | 3,14 |
| Su neurona más importante | la 8. Sin ella falla 21,9 mm |

Fíjate: en la primera red la importante era la 2, y en esta es la 8. Y mira la recién nacida: 3,14. En la otra eran 6,0. Hay recién nacidas con más suerte que otras. Guárdate eso para C3.10.

| Línea | Cómo leerla |
|---|---|
| `np.argsort(-lesiones)[:4]` | Las posiciones de los cuatro mayores, de más a menos |
| `[None]` | Convierte una postura suelta en una tabla de una sola fila |
| `sonda[:-1]` | Todos los pesos menos el último, que es el número fijo |
| `np.linalg.pinv(…)` | La *pseudoinversa*: mínimos cuadrados en una sola palabra |
| `cmap="RdBu"` | Colores de rojo a azul: rojo, peso negativo; azul, positivo |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P3.7.

| Orden | Qué hace |
|---|---|
| `balbucear_con_huesos(…)` | Como en P3.5, y además apunta dónde están dos articulaciones. La red **no** las ve |
| `red_del_dedo(…)` | Entrena la red y devuelve sus números sueltos, y los que tenía antes de aprender |
| `contestar(red, h)` | La segunda mitad de la red, para usarla con las activaciones que tú quieras |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Todas las lesiones dan lo mismo | `apagar` no cambia la copia, o devuelve la original |
| La red falla mucho desde el principio | Falta el codo, o la traspuesta de `W` |
| La sonda acierta con las respuestas barajadas | Se ha examinado con los mismos datos con que se puso |
| `Singular matrix` | El freno es cero, y alguna neurona no habla nunca |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Activación | Lo que dice una neurona en un momento dado |
| Lesión, *ablation* | Apagar una pieza para ver qué se pierde. El cable de la radio |
| Sonda, *probe* | Un lector sencillo que busca algo en las activaciones, sin tocar la red |
| Control | Repetir el experimento quitando lo que crees que importa. El sobrino del zahorí |
| Interpretabilidad | La rama que estudia qué hay dentro de las redes |

Las sondas vuelven en el 4.6, para ver el mapa interior de vista y tacto. Las lesiones, en el 6.8: qué sentido usa la mano en cada instante. Meter una idea falsa, en el 9.5, para explicar por qué falla un modelo enorme. Y los controles, siempre. En cualquier cosa que quieras creerte.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y escuchar | Recuadro y Parte 1 |
| 3. Lesiones | Parte 2 |
| 4. Una sonda | Partes 3 y 4 |
| 5. No tan deprisa: los controles | Parte 5 |
| 6. El esqueleto que tiene en la cabeza | Parte 6 |
| 7. ¿Lo sabe, o lo usa? | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 3.10 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Hora y tres cuartos, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un niño de seis años, cuatro tornillos encima de la mesa, y la música que se va y vuelve cuando toca un cable.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C3.10 verás que la red es un balón hecho de trocitos planos, y que en cada trocito lleva escondida la tabla de efectos de P3.7. Tampoco se la enseñó nadie. Y verás algo que da un poco de miedo: que con una red bastante grande, una sonda encuentra **lo que tú quieras**. Si hoy se te atraganta algo, será la diferencia entre saberlo y usarlo, la Parte 7. Piénsalo con esto: tú sabes de qué color es la puerta de tu dentista. ¿Lo usas para algo?
