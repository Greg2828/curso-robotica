# Carta del cuaderno C7.5

## La escopeta de feria

*Para leer antes de abrir `C7.5_calibrar.ipynb`. Va después de la carta de P7.5.*

---

Querido nieto:

En la caseta de tiro de la feria había una muñeca que no se llevaba nadie. Los mozos apuntaban al palillo, tiraban, y el palillo tan tranquilo.

Mi padre pagó cinco perdigones. Y los tres primeros los tiró a la **madera del fondo**. Siempre al mismo nudo.

—¿Qué hace, que ahí no hay premio? —dijo el de la caseta.

Mi padre no contestó. Miró los agujeros. Dos estaban juntos, un palmo a la izquierda del nudo. El tercero, en el techo. «Ese no cuenta», me dijo. «Ese fue un estornudo».

Luego dio un paso atrás y tiró el cuarto. Al mismo nudo. Salió **palmo y medio** a la izquierda.

—La mira no está corrida —dijo—. Está **torcida**.

Con el quinto apuntó a la derecha del palillo, bien a la derecha. La muñeca estuvo años encima de la radio.

En P7.5, la mano calibró su ojo. Hoy vas a ver por qué hizo falta todo lo de mi padre: apuntar a algo quieto, no hacer caso al estornudo y, sobre todo, **dar un paso atrás**.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P2.4:** algo que está el doble de lejos sale la mitad de grande.
>
> **De C3.7:** los mínimos cuadrados buscan los números que hacen más pequeña la suma de los errores al cuadrado.
>
> **La mediana:** los pones en fila, y te quedas con el de en medio. Un disparate en una punta no la mueve.
>
> **De P7.5:** un ojo son siete números. Tres de sitio, tres de giro y el foco.

---

## Parte 1 · El muro

La mano averiguó sus siete números. Y acertaba en la mesa a un milímetro.

Pero al abrir el sobre del secreto, el foco no era ese. Se había pasado cinco píxeles. Y el sitio del ojo, un milímetro largo.

> **¿Cómo se puede acertar con los números mal?**

---

## Parte 2 · Dos ojos, la misma foto

El **foco** dice cuánto aumenta un ojo. Uno de foco grande es como unos prismáticos: todo sale más gordo.

$$\text{píxeles} = \frac{\text{foco} \cdot \text{ancho}}{\text{distancia}}$$

*(Es el «Tu turno 1»: `foco * ancho / distancia`.)*

A mano. Una pegatina de 50 milímetros, a 150, con foco 300: 300 · 50 / 150 = **100** píxeles.

Ahora, un ojo distinto. Aumenta más: foco 360. Pero está más lejos, a 180. 360 · 50 / 180 = **100**.

![Dos ojos distintos mirando la misma pegatina. El que aumenta más está más lejos, y a los dos les sale de cien píxeles](imagenes/C7.5_dos_ojos.png)

La misma foto. **Idéntica**. Si solo tienes esa, no hay manera de saber qué ojo la ha hecho. Puedes mirarla una semana. Puedes entrenar la red más grande del mundo. No lo sabrás, porque **no está ahí**.

Pon ahora otra pegatina igual, 10 centímetros más allá:

| El ojo | La de cerca | La de lejos |
|---|---|---|
| Foco 300, a 150 mm | 100 | 60 |
| Foco 330, a 165 mm | 100 | 62 |
| Foco 360, a 180 mm | 100 | 64 |

Ahora sí se distinguen. Por poco: 60, 62, 64. Pero se distinguen. Y solo porque una cosa está **cerca** y otra **lejos**.

Eso le pasó a la mano. Sus dedos están todos más o menos a la misma distancia del ojo. «Un pelín más de foco» y «un pelín más lejos» le daban casi las mismas fotos. No se equivocó. Es que, desde donde miraba, eran lo mismo.

---

## Parte 3 · Un paso atrás

### 3.1 · Medir sin metro

Hay una manera de saber a qué distancia está algo **sin saber el foco**. Míralo. Aléjate un trozo que conozcas. Míralo otra vez.

¿Se ha encogido mucho? Estaba cerca. ¿Casi no ha cambiado? Estaba lejos. La Luna no encoge aunque des diez pasos atrás.

La cuenta sale sola. El foco y el ancho son los mismos en las dos fotos. Así que los píxeles por la distancia dan lo mismo en las dos:

$$\text{cerca} \cdot d = \text{lejos} \cdot (d + \text{paso})$$

Despejas $d$, juntando las $d$ a un lado:

$$d = \frac{\text{lejos} \cdot \text{paso}}{\text{cerca} - \text{lejos}}$$

El foco ha desaparecido. Y el ancho. No hacen falta.

A mano: 100 píxeles, doy 100 milímetros atrás, y ahora son 60. 60 · 100 / (100 − 60) = 6.000 / 40 = **150**. Es verdad, estaba a 150.

*(El «Tu turno 2»: `lejos * paso / (cerca - lejos)`. Con los paréntesis de abajo.)*

### 3.2 · Un pasito no vale

Pero el ojo no mide perfecto. Se equivoca en medio píxel, arriba o abajo. La pegatina está a 150. ¿Qué sale?

| Paso atrás | De cerca y de lejos | Restan | Casi siempre sale entre |
|---|---|---|---|
| 5 mm | 100 y 96,8 | 3,2 | **110 y 240** |
| 20 mm | 100 y 88,2 | 11,8 | 136 y 167 |
| 50 mm | 100 y 75 | 25 | 142 y 159 |
| 100 mm | 100 y 60 | 40 | 144 y 156 |
| 200 mm | 100 y 42,9 | 57,1 | 145 y 156 |

Con un pasito de medio centímetro, la respuesta no vale para nada.

La culpa la tiene la **resta**. 100 menos 96,8 son 3,2. Y en cada número te puedes haber equivocado en medio. De esos tres y pico, buena parte es temblor. Cuando restas dos números casi iguales, se va lo bueno y se queda el ruido. Ya te pasó en C6.4, con las cajas.

Fíjate también en el final de la tabla. De 100 a 200 ya no se gana casi nada. Lo que manda entonces es el medio píxel de la **primera** foto, y ese no lo arregla ningún paso.

(Tú llevas el paso puesto. Tienes dos ojos, separados unos seis centímetros. Dos fotos desde dos sitios, a la vez, sin moverte.)

---

## Parte 4 · Torcida o corrida

El soporte de la cámara se ha llevado un golpe. ¿Qué es peor, que se haya **corrido** un milímetro, o que se haya **torcido** un grado?

Si se corre, todo falla un milímetro. Cerca y lejos.

Si se tuerce, depende de lo lejos que mires. Como el tiro de mi padre: un palmo, y con un paso atrás, palmo y medio.

$$\text{fallo} = \text{distancia} \cdot \tan(\text{grados torcida})$$

*(El «Tu turno 3»: `distancia * np.tan(np.radians(grados))`.)*

La tangente de un grado es 0,0175. O sea, un grado son 17 milímetros y medio **por cada metro**. Apréndete ese número, que te va a servir toda la vida.

| Torcida un grado, mira… | Falla |
|---|---|
| La mesa, desde la mano (20 cm) | 3,5 mm |
| Una caja, desde el techo de la célula (1 m) | **17,5 mm** |
| Un camión, desde un portón (5 m) | **87 mm** |

Un grado no se ve. Lo miras, y juras que está recta. Y a un metro la pinza cierra al lado de la pieza.

Con una **décima** de grado, a un metro, 1,7 milímetros. Hasta la décima cuenta.

Aquí tu mano tiene una ventaja que no habíamos dicho. Lleva el ojo encima. Cuando va a coger, mira **de cerca**. Y de cerca, los grados casi no duelen.

> **Buen sitio para parar.** El foco y la distancia se tapan uno a otro. Se separan alejándose, y no un pasito. Y estar torcido duele más cuanto más lejos miras.

---

## Parte 5 · El estornudo

### 5.1 · Le hacen demasiado caso

Vamos con algo más sencillo que un ojo. Una regla. Mides veinte cosas de tamaño conocido, apuntas sus píxeles, y buscas la recta que pasa de unos a otros. De verdad son 0,5 milímetros por píxel.

Pero dos de las veinte son un disparate. Un brillo que parecía una pegatina.

![Veinte medidas. Dieciocho van en fila. Dos están muy abajo. La recta hecha con todas se tuerce hacia ellas, y sin las dos pasa por la fila](imagenes/C7.5_las_que_mienten.png)

Con todas, sale **0,336**. Un desastre, por dos puntos de veinte.

Es que los mínimos cuadrados elevan el error al cuadrado. Uno que falla diez veces más pesa **cien** veces más. Es el que más grita en la reunión.

Hay que echarlos. ¿Pero cómo sabes cuáles son, si no sabes la verdad? Mi padre tampoco la sabía. Miró cuál **no se parecía a los demás**.

### 5.2 · Cinco veces lo normal

Quédate con las medidas cuyo error sea menor que **cinco veces la mediana** de los errores.

*(El «Tu turno 4»: `np.abs(errores) < 5 * np.median(np.abs(errores))`.)*

A mano. Errores: 1, 1, 2, 50 y 1. En fila: 1, 1, **1**, 2, 50. La mediana es 1. Cinco veces, 5. El 50, fuera.

¿Por qué la mediana y no la media? La media sería 55 / 5 = 11. Cinco veces, 55. Y el 50 se queda. **El mentiroso ha subido el listón para colarse él.**

Preguntas en el bar cuánto mide la mesa. Uno dice que mil kilómetros. La media se va al espacio. La mediana ni se entera.

Y se hace por **vueltas**. Ajusta, echa, y ajusta otra vez:

| | La recta | Lo normal es fallar | La raya | Los dos malos fallan |
|---|---|---|---|---|
| Primera vuelta | 0,336 | 7,5 | 37 | 44 y 61 |
| Segunda | **0,497** | 0,4 | 2 | 60 y 81 |

Mira la primera. La recta está mal, y muy mal. Pero no tanto como para no ver quién desentona. Los echa por los pelos. Y ya en la segunda vuelta, la recta es buena, y los mentirosos quedan a una legua.

### 5.3 · ¿Y si mienten muchos?

Dos de veinte. Bien. ¿Y si fueran seis? ¿Y si fueran **la mitad**? Lo probé 300 veces con cada cantidad:

| Mienten, de 20 | Con todas | Echando | A dedo |
|---|---|---|---|
| 1 | 54 | **100** | 100 |
| 2 | 29 | **100** | 100 |
| 4 | 12 | 90 | 100 |
| 6 | 4 | 52 | 100 |
| 8 | 3 | 21 | 100 |
| 10 | 1 | 6 | **99** |
| 12 | 0 | 1 | **97** |

*(Cuántas de cada 100 veces sale bien la recta.)*

Echar funciona con uno o dos. Con cuatro empieza a fallar, y con seis es a cara o cruz. Es que la **primera** recta la hacen todos. Si hay muchos mentirosos, sale tan mal que ya no se ve quién desentona.

La tercera columna es otra manera, y no está en el cuaderno. No ajusta con todos. Coge **dos** medidas a dedo, traza la recta que pasa por ellas, y pregunta al resto: «¿quién está de acuerdo?». Apunta cuántos. Coge otras dos. Y otras dos. Sesenta veces. Se queda con la que ha tenido **más gente de acuerdo**.

Aguanta doce mentirosos de veinte. **Más de la mitad.** ¿Cómo puede ser?

Porque cada mentira va por su lado. Uno dice que lo vio en la fuente, otro que en el molino, otro que en la luna. Los que dicen la verdad, dicen **lo mismo**.

Se llama RANSAC, y es de 1981. Muchísimos robots con ojos lo llevan dentro. Solo tiene un enemigo: los mentirosos que se ponen de acuerdo. Un brillo que sale **siempre** en el mismo sitio.

> **Cuidado con esto.** Echar datos es peligroso. Si vas echando los que no te gustan hasta que sale lo que querías, no estás midiendo. Estás haciendo trampas al solitario. La regla se pone **antes** de mirar. Y siempre se dice cuántos has echado.

---

## Parte 6 · El tablero que no se mueve

### 6.1 · El nudo de la madera

Así se calibra un robot de fábrica. Pegas un tablero de cuadros en la mesa. En cualquier sitio. **No hace falta saber dónde.**

El robot lo mira desde doce posturas. Y con cada una calcula dónde está el tablero.

El tablero no se ha movido. Si las doce veces te sale en el mismo sitio, tu ojo está bien. Si te sale en doce sitios, tu ojo está mal.

Es el nudo de la madera. A mi padre le daba igual dónde estuviera el nudo. Lo que importaba es que estaba **quieto**.

### 6.2 · La cadena

¿Cómo calcula dónde está? Con tres eslabones. Dónde está la mano. Dónde está el ojo, respecto a la mano. Y a qué distancia ve el ojo el tablero.

Dentro de la mano se suman los dos últimos. Luego se gira todo, porque la mano está girada. Y se le suma el sitio de la mano:

$$\text{sale en} = \text{mano} + \text{giro} \cdot (\text{ojo} + \text{visto})$$

Mirando desde arriba, con dos números en vez de tres. La mano está en (100, 0), girada 90 grados. El ojo, corrido (10, 0). Y ve el tablero a (0, 5):

```text
ojo + visto       (10, 0) + (0, 5)     =  (10, 5)
girado 90 grados  (10, 5)              →  (−5, 10)
más la mano       (100, 0) + (−5, 10)  =  (95, 10)
```

(Girar 90 grados es cambiarlos de sitio y ponerle un menos al primero. Lo viste en C7.1.)

*(El «Tu turno 5»: `mano + giro @ (ojo + visto)`. Primero el paréntesis, luego el giro, luego la mano.)*

### 6.3 · El fallo más caro del oficio

Aquí están los doce resultados, con tres ojos distintos: uno mal, uno casi bien y uno bien.

![A la izquierda, la mano gira. Con el ojo mal, el tablero sale en doce sitios repartidos. Con el casi bien, más juntos. Con el bueno, los doce en la cruz. A la derecha, la mano no gira nunca, y los tres ojos dan doce puntos amontonados, cada uno en un sitio](imagenes/C7.5_el_tablero.png)

A la izquierda, lo que esperabas. El ojo bueno es el que lo **amontona**. Y lo sabes sin saber dónde está el tablero.

Mira ahora la derecha. Mira el **rojo**.

Doce medidas, una encima de otra. No se esparcen ni una décima. Cualquiera diría que está perfecto. Y está a **37 milímetros** de la verdad.

La diferencia es que la mano, a la derecha, se ha movido mucho pero **no ha girado nunca**. Si el ojo está corrido a la izquierda y la mano siempre mira igual, todo sale corrido a la izquierda, siempre lo mismo. No hay desacuerdo. Y sin desacuerdo no hay pista.

Es el mozo que tira cinco veces igual, y las cinco le salen juntas. «¡Qué puntería!» Sí. Y ni un palillo.

### 6.4 · ¿Cuánto hay que girar?

Me quedé con las ganas de saber cuánto es «girar». Le puse al ojo medio milímetro de temblor, y busqué la cuenta que mejor amontona. ¿A cuánto se queda del ojo de verdad?

| La mano gira, como mucho… | El ojo sale mal en |
|---|---|
| nada | 38 mm |
| 2 grados | 9,2 mm |
| 5 grados | 3,6 mm |
| 10 grados | 1,8 mm |
| 30 grados | 0,6 mm |
| 60 grados | **0,3 mm** |

Las mismas doce fotos. El mismo tablero. El mismo ojo. Con 2 grados, un centímetro de error. Con 60, tres décimas.

Es la misma tabla que la del paso atrás. Un pasito no vale.

> **Calibrar no es hacer muchas medidas. Es hacerlas distintas. Lo que no cambias, no lo puedes averiguar.**

---

## Parte 7 · ¿Y la cámara?

Hoy la cámara **es** el tema.

Pero mira lo que hizo tu mano en P7.5. Nadie le pegó un tablero. Usó los **dedos**. Que se mueven, giran, se acercan y se alejan. Su cuerpo es el tablero, y lo lleva siempre encima. Puede calibrarse cada mañana, antes del café.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Calibrar siempre desde la misma postura | El error baja a casi nada, y en la mesa falla. Es el rojo de la derecha | Posturas muy distintas, y con giros |
| Fiarse del error en píxeles | Solo dice lo bien que encajan **esas** fotos | Compruébalo con fotos que no hayas usado |
| Calibrar una vez y olvidarse | Un golpe, y todo se va | Un punto fijo que mirar cada mañana |
| Medir en frío | El metal crece con el calor. Y la cámara también | Déjala encendida media hora antes |

---

## Parte 9 · Lo que está simplificado

**La lente no deforma.** Las de verdad curvan un poco las rectas, sobre todo en los bordes. Has visto fotos de fiestas en las que los de las esquinas salen gordos. Son cuatro o cinco números más, y se averiguan con la misma cuenta.

**El centro de la foto es el centro del ojo.** En una cámara de verdad se desvía unos píxeles.

**El cuerpo se conoce perfecto.** Si los motores mienten medio grado, el ojo carga con la culpa. En una fábrica se calibran las dos cosas a la vez. (En la carta de P7.5 lo probé. Ve a mirar cuánto cuesta.)

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La distancia sale negativa | Has restado al revés. Abajo va `cerca - lejos` |
| El fallo por torcer sale disparatado | Falta el `np.radians`. NumPy no entiende de grados |
| La recta echa a casi todas | Te falta el `np.abs` en algún lado. Tiene que estar **dos** veces |
| El tablero sale en un corro raro, también con el ojo bueno | Has girado antes de sumar. El paréntesis va primero |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Foco, o distancia focal | Cuánto aumenta un ojo. Se mide en píxeles |
| Medida atípica, *outlier* | La que no se parece a las demás, casi siempre porque algo salió mal |
| Ajuste robusto | El que no se deja engañar por unas pocas malas |
| Calibración mano-ojo | Averiguar el eslabón que une la mano y la cámara |

Todo esto lo usas ya en P7.6, para encontrar un objeto y saber cómo está girado.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Dos ojos distintos, la misma foto | Partes 1 y 2 |
| 3. Moverse para saber | Parte 3 |
| 4. Un grado o un milímetro | Parte 4 |
| 5. Una medida que miente | Parte 5 |
| 6. El tablero que no se mueve | Parte 6 |
| 7. Y la cámara | Parte 7 |
| 8 y 9. Errores típicos y lo simplificado | Partes 8 y 9 |
| 10. Palabras nuevas | Parte 11 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: mi padre, en una caseta de feria, tirando a la madera. Y luego, un paso atrás.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** El de la caseta le dijo a mi padre que no volviera. Y mi padre, a mí: «Una escopeta torcida, si sabes **cuánto**, está derecha». Es lo mejor que he oído nunca sobre calibrar. Si hoy algo se te resiste, será la cadena de la Parte 6. Coge una moneda, déjala en la mesa, y cuenta en voz alta: «mi mano está aquí, mi ojo está ahí, y desde el ojo la veo allá». Tres trozos. La moneda, donde estaba.
