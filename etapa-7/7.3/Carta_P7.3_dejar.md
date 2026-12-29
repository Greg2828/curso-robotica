# Carta del cuaderno P7.3

## El cubo en el pozo

*Para leer antes de abrir `P7.3_dejar.ipynb`. Va después de la carta de C7.2.*

---

Querido nieto:

El pozo de casa era hondo y no se veía el agua. Se bajaba el cubo con una soga, a pulso, y había que saber **cuándo había llegado**.

Mi abuela lo hacía cantando. La soga iba tirante, tirante, y de pronto, floja. «Agua», decía. Y tiraba.

Me tocó a mí. Seis años. Agarré la soga, solté, y en cuanto el cubo empezó a bajar noté que pesaba **menos**. «¡Agua!», grité. Y tiré. Subí un cubo seco.

Otra vez. Solté, la soga aflojó. «¡Agua!» Seco. Mi hermano se moría de risa.

—Es que cuando lo sueltas deprisa **siempre** pesa menos —me dijo mi abuela—. Eso no es el agua. Eso eres tú. Tienes que aprender cuánto pesa bajando. Y luego, cuando note menos que **eso**… agua.

Estuve toda la tarde subiendo y bajando el cubo sin llegar al fondo. Aprendiendo a esperar.

Hoy la mano deja un cilindro en la mesa con los ojos cerrados. Y se va a equivocar exactamente igual que yo.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C7.2:** cada fase de una cogida acaba con un aviso, unas veces de la piel y otras del ojo.
>
> **De P1.5:** un muelle hace más fuerza cuanto más estirado está. La rigidez por lo que falta.
>
> **De P3.9:** la sorpresa es notar algo distinto de lo que esperabas.

---

## Parte 1 · El muro

Deja un vaso en la mesa con los ojos cerrados. *(Hazlo.)*

¿Has medido a qué altura estaba la mesa? No. Te lo ha dicho **ella**.

> **¿Con qué has oído a la mesa?**

---

## Parte 2 · La muñeca es una balanza

### 2.1 · Lo que le falta

El motor de la muñeca es como un muelle. Le ordenas una altura, y tira hacia ella con más fuerza cuanto más le falta. Si lleva algo que pesa, se queda un pelín **por debajo** de lo que le has pedido. Ese pelín, por la rigidez, es el peso:

$$\text{fuerza} = \text{rigidez} \cdot (\text{orden} - \text{sitio})$$

Le ordenas 200 milímetros y está en 199. Le falta 1. La rigidez es de 4.000 newtons por metro. Un milímetro es la milésima parte: **4 newtons**.

*(El «Tu turno 1»: `RIGIDEZ * (orden - sitio) / 1000`. El 1.000 está para pasar los milímetros a metros.)*

### 2.2 · Una balanza que nadie ha comprado

| Le pongo en la mano… | La muñeca dice |
|---|---|
| 50 gramos | 45 |
| 100 | 97 |
| 150 | 152 |
| 300 | 298 |
| 500 | 498 |

No le hemos puesto ninguna balanza. Es el mismo motor que la lleva de un sitio a otro. Medio kilo la baja poco más de **un milímetro**, y con eso le basta.

Es lo de la bombona de P6.4. Unos grados que no llegan son noticias.

---

## Parte 3 · A ciegas

Primero, sin aprovecharlo. La mano **cree** saber a qué altura está la mesa. Va a esa altura, abre y se va. ¿Y si se equivoca un centímetro? En una mesa de verdad pasa siempre. Un mantel. Una bandeja. Una pata coja.

| | De pie, de 100 | Lejos de la marca | Golpe |
|---|---|---|---|
| Acierta la altura | 100 | 11 mm | 6 N |
| La cree 10 mm más **baja** | 100 | 11 mm | **39 N** |
| La cree 10 mm más **alta** | 94 | 8 mm | 12 N |

Si la cree más baja, sigue empujando cuando ya ha llegado. Casi 40 newtons. **Cuatro kilos** encima de un vaso.

Si la cree más alta, abre en el aire. El cilindro cae un centímetro. Casi siempre se queda de pie. Con el vaso lleno, ese centímetro sería un charco.

Y hay otra cosa, en la columna de en medio. Ni acertando la altura lo deja en la **marca**. Se va un centímetro. Eso lo arreglará el ojo.

---

## Parte 4 · Lo que espera notar

### 4.1 · «¡Agua!»

La idea: bajar poco a poco, y parar cuando la muñeca note **menos peso**. Porque entonces lo está aguantando la mesa.

Suena bien. Es lo que hice yo en el pozo.

Mientras baja, la muñeca va siempre un poco **retrasada** respecto a la orden. Le pides 199 y aún está en 199,5. Le falta menos. Tira menos. Y eso, para ella, es notar menos peso. Sin haber llegado a ningún sitio.

¿Cuánto menos? Que lo aprenda ella. Baja muchas veces en el aire, a distintas velocidades, sin tocar nada. Y apunta. Es mi tarde del cubo.

### 4.2 · Una recta

Pinta los puntos, y salen en fila. Cuanto más deprisa baja, menos nota. Por cada milímetro por segundo de más, 0,044 newtons menos:

$$\text{nota de menos} = 0{,}044 \cdot \text{velocidad}$$

A 20 milímetros por segundo, casi 0,9 newtons. A 60, **2,6**. A 100, 4,4. Quieta, nada.

*(El «Tu turno 2»: `np.polyfit(velocidades, cambios, 1)`. El 1 pide una **recta**. Devuelve dos números: la cuesta y la altura.)*

Mira el de 60, que es a lo que va a bajar. **2,6 newtons** menos. Y el cilindro pesa 1,5.

O sea, que bajando nota **menos que nada**. Si parase al notar menos peso, pararía nada más empezar. Los del cuaderno lo probaron. Soltó el cilindro a **11 centímetros** de la mesa. «¡Agua!».

---

## Parte 5 · La sorpresa

### 5.1 · Menos que eso

Ahora sí. Lo que cuenta no es lo que nota. Es lo que nota **de menos respecto a lo que esperaba**.

Mientras baja en el aire, la sorpresa es cero. En cuanto la mesa empieza a aguantar el cilindro, crece. ¿Cuánta hace falta para decir «agua»? El cuaderno pone **medio cilindro**:

```text
espera −2,1.  El cilindro pesa 1,5.  La raya está en −2,1 − 0,75 = −2,85
nota −2,0:    no pasa la raya        → sigue
nota −3,5:    la pasa                → ha tocado
```

*(El «Tu turno 3»: `nota_ahora < espera - peso / 2`.)*

### 5.2 · Con la mesa donde no es

La mesa está hasta 15 milímetros más arriba o más abajo de lo que cree. **No se cae ninguno**. O casi: en una de las tandas se quedó uno tumbado.

| Baja a… | De pie | Golpe | Sin golpe (menos de 20 N) |
|---|---|---|---|
| 30 mm/s | 98 de cada 100 | **5,6 N** | 98 |
| **60** | 100 | **8,2 N** | 100 |
| 120 | 100 | 17,6 N | 72 |
| 200 | 100 | **47 N** | 2 |

Compáralo con lo de antes. A ciegas, si creía la mesa un centímetro más baja, el golpe era de casi 40. Y ahora no sabe dónde está, y son 8.

Cuanto más despacio baja, menos golpe. En C7.3 verás por qué.

### 5.3 · ¿Por qué medio?

Medio cilindro parece un número sacado del sombrero. Lo moví:

| La raya está a… | De pie | Golpe |
|---|---|---|
| Una décima de cilindro | 100 | 8,0 N |
| Un cuarto | 100 | 7,8 |
| **Medio** | 100 | 8,2 |
| Uno entero | 100 | 8,5 |
| Dos | 100 | 10,2 |

Da casi igual. Y es una noticia estupenda. Quiere decir que la señal está **limpísima**. Una décima antes de tocar, la sorpresa es cero. Al tocar pega un salto de más de 4 newtons. Pongas la raya donde la pongas, la salta.

Cuando te pase eso con un número, no lo afines. Vete a afinar otra cosa.

Lo que sí importa es **esperar**. Le quité la recta, y que comparase con el peso quieto. Se para a 14 milímetros de la mesa, y suelta. Yo, con mi cubo seco.

> **Buen sitio para parar.** El motor de la muñeca pesa lo que lleva. Al bajar nota menos peso, sin haber llegado a nada. Aprende cuánto. Y lo que note de menos **sobre eso** es la mesa.

---

## Parte 6 · Lo que ve la mano

### 6.1 · Torcido

De pie, sin golpe… y a un centímetro de la marca.

La mano se ha puesto justo encima. Pero el cilindro **no está en el centro de la mano**. Está donde quedó al cerrar, y eso depende de su tamaño.

El ojo lo está viendo. ¿Cómo aprende a leerlo? De sus **errores**. Coge un cilindro, le hace una foto, lo deja sin corregir, se aparta, y mira cuánto se ha ido. Después de unas cuantas veces sabe qué fotos acaban en qué error.

### 6.2 · Cuatro números y un error

Cada foto se resume en cuatro números: la columna de lo azul, la fila, el tamaño, y un 1. El error son dos: milímetros hacia delante y milímetros de lado.

Hay que encontrar la tabla que pasa de los cuatro a los dos. La mejor, con mínimos cuadrados. Es la herramienta de P3.7.

*(El «Tu turno 4»: `np.linalg.lstsq(vistas, errores, rcond=None)[0]`. Son ocho números. El `[0]` está porque devuelve varias cosas, y solo quieres la primera.)*

Con 54 cilindros mal puestos ya sabe, con solo mirar lo que lleva en la mano, hacia dónde se va a ir. Falla en **milímetro y medio**, cuando el error era de once.

Nadie le ha dicho dónde está su ojo. Ni cuánto mide un píxel.

### 6.3 · Ponerse al otro lado

Si sabe que se va a ir 8 milímetros a la derecha, que se ponga 8 a la **izquierda**. La mano va a la marca **menos** el error que espera.

*(El «Tu turno 5»: `marca - error_que_espera`. Con el signo cambiado se iría el doble.)*

![Dónde quedan los cilindros respecto a la marca. En rojo, sin corregir, en una fila a un centímetro. En verde, corrigiendo, casi todos encima de la marca](imagenes/P7.3_a_su_sitio.png)

De 11 milímetros a **uno**.

Fíjate en que los rojos van en **fila**. No es casualidad. En un extremo están los finos, y en el otro, los gordos. Cada tamaño se queda en un sitio distinto de la mano. El ojo lo ve, y la mano se pone al otro lado.

### 6.4 · ¿Cuántos hay que dejar mal?

El cuaderno usa 54. ¿Hacen falta tantos?

| Deja mal… | Luego se va | A menos de 1 cm |
|---|---|---|
| 0 | 10,9 mm | |
| **4** | 5,4 | 80 de cada 100 |
| **6** | **1,4** | 100 |
| 9 | 2,0 | 96 |
| 18 | 1,9 | 96 |
| 54 | 1,5 | 98 |

Con **seis**. Seis cilindros mal puestos, y ya sabe tanto como con cincuenta y cuatro.

¿Por qué con cuatro no? Porque está buscando cuatro números para cada dirección. Con cuatro ejemplos los encuentra **exactos**, y se aprende también los despistes. Con dos más, ya no puede contentarlos a todos, y tiene que quedarse con lo que tienen en común.

---

## Parte 7 · La mente del robot

### 7.1 · Una bajada, por dentro

![A la izquierda, lo que la muñeca nota y lo que espera: dos líneas pegadas, hasta que al final una cae. A la derecha, la sorpresa: un poco al arrancar, luego cero, y de pronto un salto](imagenes/P7.3_la_sorpresa.png)

A la izquierda, lo que nota va **pegado** a lo que espera. A la derecha, lo que queda al restar. Un poco de sorpresa al principio. Luego, cero. No pasa de dos centésimas de newton. Y de pronto, la mesa.

¿Y esa sorpresa del principio? La recta que aprendió vale para cuando ya va a velocidad fija. El **arranque** no lo ha aprendido. Por eso el programa no hace caso de los ocho primeros trozos. Es una trampilla nuestra. En 8.4 lo aprenderá ella.

### 7.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Cuánto nota por moverse ella misma. Y dónde queda cada cilindro en su mano |
| ¿Qué cree que pasará? | Lo que va a notar en cada momento. Es una predicción, y la usa |
| ¿De qué duda? | De nada. Pero **se sorprende**, que es el primer paso |
| ¿Qué mira? | Lo que lleva en la mano, una vez. Luego, escucha con la muñeca |
| ¿Dónde lo tiene guardado? | En diez números: dos de la recta y ocho de la foto |

---

## Parte 8 · Dónde está hoy el aprendizaje

En dos sitios muy pequeños. En la muñeca, **dos** números. En el ojo, **ocho**. Ninguno lo hemos escrito nosotros. Los primeros salen de bajar en el aire. Los segundos, de 54 cilindros mal puestos.

**¿Y una persona?** Hazte cosquillas. No funciona. Tu cerebro sabe lo que vas a notar, porque el dedo es tuyo, y lo **resta**. Cuando te las hace otro no puede restar nada. La muñeca hace lo mismo. Resta lo que provoca ella misma, y así lo único que queda es la mesa.

Un niño de un año suelta las cosas a dos dedos de la mesa. Todavía no sabe qué esperar. Está en su tarde del cubo.

**Dónde falla la comparación.** Tú también lo notas en las **yemas**, que resbalan una pizca cuando el vaso toca. Nuestra mano todavía no lo usa.

---

## Parte 9 · El hito

**De pie, a menos de 1 cm de la marca y sin golpe, 9 de cada 10 veces.** Cien cilindros de cualquier tamaño, y una mesa que no está donde ella cree: falla hasta 15 milímetros. «Sin golpe» quiere decir menos de 20 newtons. La mitad de lo que apretaba a ciegas.

Son tres cosas a la vez. Ya sabes, de la cadena de cubos, lo que cuesta eso. Al cuaderno le salen 98.

| Línea | Cómo leerla |
|---|---|
| `np.outer(~parada * velocidad * TROZO, [0, 0, 1, 0, 0, 0])` | Cuánto baja cada mano en este trozo. Solo la altura, y solo las que **no** han parado (`~` es «no») |
| `parada \| ha_tocado(...)` | La que ya había parado **o** la que acaba de tocar |
| `resumir_foto(foto) @ lo_que_sabe` | De cuatro números de la foto a dos milímetros: el error que espera |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `traer(cuales, semilla, sitio_mano)` | Coge un cilindro por mesa y lo pone encima de la marca |
| `ir(mesas, sitios, alto, segundos)` | Lleva las manos a esos sitios y a esa altura |
| `soltar_y_mirar(mesas, cuales)` | Abre, se aparta, y dice cómo ha quedado y el mayor golpe que ha notado la mesa |
| `mesas.golpe` | Lo que nota la mesa en cada paso. Solo sirve para medir. La mano no lo sabe |

El cuaderno confiesa una trampa pequeña: el sitio donde ha quedado el cilindro se lo pedimos al simulador. En 7.6 lo sacará ella de la foto.

| Qué ves | Qué pasa |
|---|---|
| Para en cuanto empieza a bajar | En `ha_tocado`, compara con `espera`, no con `peso`. Es lo mío, en el pozo |
| Aplasta el cilindro contra la mesa | El signo de `fuerza_muneca`: es la orden **menos** el sitio |
| Al corregir se va el doble | En `donde_poner_la_mano` va un menos |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Copia de la orden | Lo que el cerebro usa para saber qué va a notar por moverse él mismo. En los libros, copia eferente |
| Retraso de seguimiento | Lo que va por detrás un motor de lo que le ordenas |

La sorpresa, notar menos esperar, vuelve en 7.4, con agua moviéndose, y en 8.4. Aprender del error que ves después, en 7.5, para calibrar el ojo. Y bajar hasta notar, en 12.1, para encajar piezas.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La muñeca es una balanza | Partes 1 y 2 |
| 3. A ciegas | Parte 3 |
| 4. Lo que espera notar | Parte 4 |
| 5. La sorpresa | Parte 5 |
| 6. Lo que ve la mano | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 7.3 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cinco «Tu turno». El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: un crío de seis años en un pozo, gritando «¡agua!» con un cubo seco.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** ¿Por qué despacio golpea menos? ¿Y cuánto menos? En la carta de C7.3 hay un concurso de huevos y una camisa perdida. Si hoy algo se te resiste, será que bajando pese menos. Pon una bolsa de la compra colgando de un dedo y baja la mano de golpe. Ahí está. No has llegado a ningún sitio.
