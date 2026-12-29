# Carta del cuaderno P6.3

## Los dos porteros

*Para leer antes de abrir `P6.3_nunca_dos_cubos_iguales.ipynb`. Va después de la carta de C6.2.*

---

Querido nieto:

Mi pueblo tuvo dos porteros, y se odiaban con educación.

**Julio** entrenaba solo, contra la pared del frontón, con un balón nuevo que le había traído su tío de la capital. Cien paradas de cada cien. Daba gusto verlo.

A **Fermín** lo entrenaba el panadero. Y el panadero le tiraba **de todo**. El balón nuevo, sí. Y el viejo, pinchado. Y uno lleno de trapos. Y melones. Y un día, un saco de harina a medio llenar. Fermín entrenaba fatal. Se le escapaba uno de cada tres. La gente iba a verlo para reírse.

La final fue en noviembre, y **llovió**.

Los balones de entonces eran de cuero. En seco pesaban lo suyo. Mojados, casi el doble, y resbalaban como un pez. A Julio, que no había tocado un balón mojado en su vida, le entraron cuatro.

Fermín salió en la segunda parte. No le entró ninguno. «Pesaba menos que el saco», dijo.

La mano de P6.1 sujeta su cubo cien veces de cada cien. Daba gusto verla. Hoy va a llover.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P6.1:** la nube que se encoge prueba muchas posturas, se queda con unas pocas y vuelve a probar alrededor.
>
> **De P6.2:** un agarre vale lo que aguanta en su peor dirección.
>
> **De C6.2:** un dedo resbala cuando su fuerza se tumba más que el ángulo del roce.
>
> **De P3.9 y C5.8:** quien se aprende los ejemplos falla con los nuevos. Y una mano sola no demuestra nada.

---

## Parte 1 · El muro

Sesenta gramos, siempre el mismo plástico. Eso es todo lo que conoce.

¿Y si pesa el doble? ¿Y si está mojado?

> **¿Qué sabe de verdad, quien solo ha probado una cosa?**

---

## Parte 2 · Julio

### 2.1 · Un cambio pequeño

`aprender` es la nube de P6.1, con un arreglo. Cada postura se prueba **cuatro veces**, y la nota es la media. Así no gana una por suerte.

Solo le falta saber **qué cubos** dar a las manos. Se lo dice una función, que devuelve dos listas: los pesos, en gramos, y los roces.

La de Julio es la más aburrida del mundo. Sesenta, sesenta, sesenta. Y de roce, 0,8, 0,8, 0,8.

### 2.2 · Un empujón, a mano

Le falta otra cosa, para luego: el empujón. Un empujón es una flecha. Sorteamos hacia dónde va, y le damos el **largo** que queramos. ¿Cómo se le cambia el largo a una flecha sin torcerla?

Se divide por su largo, y queda de largo 1. Se multiplica por los newtons, y listo:

```text
la flecha:      (3, 0, 4)
su largo:       √(9 + 0 + 16) = 5
entre 5:        (0,6, 0, 0,8)      largo 1, y apunta igual
por 10:         (6, 0, 8)          largo 10
```

*(El «Tu turno 1» tiene dos huecos: la lista de roces, `np.full(cuantos, 0.8)`, y el empujón, `newtons * flechas / largos`. Ese último ejemplo es el del corrector.)*

### 2.3 · El rincón rojo

Se entrena, y se examina con un **mapa**: cinco pesos por seis roces. En cada casilla, de cada 100 manos, cuántas no sueltan el cubo.

Con su cubo, 100. Y con muchos otros, también: el agarre es bueno. Pero mira el mapa de la izquierda:

![Tres mapas de pesos por roces. La que siempre practica con el mismo cubo tiene en rojo toda la zona resbaladiza, con ceros. La que nunca ve dos iguales y la que además recibe empujones están verdes casi enteras](imagenes/P6.3_tres_mapas.png)

Todo lo que **resbala**, rojo. ¿Por qué?

Porque nadie se lo ha preguntado nunca. A mitad del entrenamiento ya sacaba un 100. Desde ahí, **todas** las posturas le parecían igual de buenas. Un cien es un cien. Y entre las que aguantan un cubo seco, hay algunas que también aguantarían uno mojado. No tenía manera de saber cuáles.

---

## Parte 3 · Fermín

### 3.1 · El bombo

Ahora, a cada mano le toca un cubo sorteado. De 30 a 400 gramos. Con roces de 0,12, que es jabón mojado, a 1,2, que es goma.

Con el sorteo hay un detalle, y en C6.3 te lo cuento despacio. De 30 a 60 gramos hay el doble. De 330 a 360, casi nada. Si sorteas «por igual», salen casi todos pesados. Hay que sortear **por multiplicaciones**, y eso se hace sorteando el exponente.

*(El «Tu turno 2» escribe los roces igual que están los pesos: `np.exp(azar.uniform(np.log(0.12), np.log(1.2), cuantos))`.)*

### 3.2 · Peores notas

Primero, la gráfica. En el cuaderno, la verde es Fermín. Y va **por debajo** todo el entrenamiento.

Ahora, los mapas. El del medio. No tiene rincón rojo.

El mismo método. Los mismos intentos. El mismo punto de partida.

> **Quien practica con variedad saca peores notas mientras practica, y mejores en el examen.**

Si algún día alguien mide a dos aprendices por las notas del entrenamiento, dile que pregunte por mi pueblo.

### 3.3 · Un respiro

> **Buen sitio para parar.** La que solo conoce un cubo no falla con ese, y se hunde con los que resbalan, porque nadie se lo ha preguntado. La que nunca ve dos iguales practica peor y se examina mejor.

---

## Parte 4 · Empujones

### 4.1 · El mundo empuja

Que no se caiga solo está bien. Pero el mundo choca, tira y roza. Se las examina con empujones de 4 newtons, hacia cualquier lado, cinco seguidos. Y se entrena a una tercera, que **además** de cubos variados recibe esos empujones mientras aprende.

Son los tres mapas de antes. La primera se viene abajo con todo lo que resbala. Las otras dos, casi ni lo notan. ¿Y sirvió de algo practicar con empujones? En esos mapas no se ve.

### 4.2 · Una mano no demuestra nada

El cuaderno repite los tres entrenamientos con **cuatro** semillas. De cada 100 cubos, a empujones, aguantan:

| Practica con… | Cubos de todo tipo | Solo los resbaladizos |
|---|---|---|
| Siempre el mismo | 78 (de 60 a 96) | 47 (de **11** a **92**) |
| Nunca dos iguales | 94 (de 79 a 100) | 81 (de 41 a 99) |
| Variados y con empujones | 97 (de 94 a 99) | 91 (de 79 a 99) |

Los paréntesis cuentan más que los números. La primera es una **lotería**. Con una semilla le salió 11, y con otra, 92. De pura casualidad encontró un agarre que valía para todo. Y no se enteró.

Con variedad y empujones, la **peor** de las cuatro sigue siendo buena. Eso es lo que se compra.

### 4.3 · Lo que probé yo

Primero, un aviso. Volví a entrenar las tres del cuaderno, con la misma semilla, en otro ordenador. Y a mí el mapa de Julio me salió **todo verde**. Cien de cien. Y el de Fermín, peor. ¡Justo al revés!

No está mal el cuaderno. Es la lotería, vista desde dentro. Por eso hay que repetir. Si en tu pantalla salen los mapas cambiados, ya sabes lo que es.

Así que crié seis de cada, y añadí escuelas nuevas:

![Siete escuelas, con seis manos cada una, examinadas con cubos resbaladizos y a empujones. De media: siempre el mismo 38, el mismo con empujones 52, solo cambia el peso 35, solo cambia el roce 62, cambian los dos 45, los dos con empujones 75, siempre el peor cubo 83](imagenes/P6.3_siete_escuelas.png)

Cada punto es una mano. La raya naranja, la media. Lo primero que se ve es lo **desparramados** que están. Con seis manos, diez o quince puntos de diferencia no son noticia. Pero hay cosas que sí:

**Cambiar solo el peso no sirve de nada.** 35, contra 38. A Fermín le daba igual que el balón pesara. Lo que le enseñaba era que **resbalara**. Variar por variar no es variar bien.

**Los empujones ayudan siempre**, incluso con un solo cubo.

**Y la sorpresa.** La mejor escuela no es la de la variedad. Es la del saco de harina. Practicar siempre con el **peor** cubo: 400 gramos y jabón. 83.

Lo pensé un rato largo. ¿No era la variedad lo bueno? Es que aquí hay un cubo que es el peor **en todo**. Quien sujeta ese, sujeta los demás. Con eso te ahorras el bombo.

Pero no siempre hay un peor en todo. Si mañana le dan un **huevo**, esa mano lo hace tortilla. En C6.3 lo verás con números: quien solo ha cogido cosas de tres kilos no tira nada, y saca la peor nota. Cuando las cosas difíciles son difíciles de maneras **contrarias**, hay que volver al bombo.

> **Lo que no se pide en el entrenamiento puede salir bien. Pero solo por suerte.**

---

## Parte 5 · Qué hace distinto

### 5.1 · ¿Aprieta más?

Es lo primero que se le ocurre a cualquiera. Vamos a mirar. ¿Qué piezas tocan el cubo, y con cuánta fuerza? En el cuaderno:

| | Newtons | Quién toca |
|---|---|---|
| Siempre el mismo | 39 | El corazón, y la palma |
| Nunca dos iguales | 46 | El corazón entero, el pulgar por dos sitios, y la palma |
| Y con empujones | 56 | El corazón entero, el pulgar, el índice, y la palma |

Sí, aprietan más. Pero no es eso. Fíjate en **quién** toca.

Julio aplasta el cubo contra la palma con **un solo dedo**. Le bastaba, porque su cubo no resbala. Las otras lo tocan por cinco sitios, y con el pulgar por el otro lado.

### 5.2 · Cuánto roce le hace falta

Ahora la prueba buena. Se le van dando cubos cada vez más resbaladizos, hasta que empieza a fallar. ¿Cuál es el roce más pequeño con el que aguanta 90 de cada 100?

```text
roces:          0,1    0,2    0,3    0,4
aguantan:         0     50     95    100
¿90 o más?       no     no     sí     sí
los que sí:                   0,3    0,4    → el menor, 0,3
```

*(El «Tu turno 3»: `roces[porcentajes >= 90].min()`. Lo de dentro de los corchetes es una lista de síes y noes, y se queda con los roces donde pone sí. De esos, el menor.)*

A la tercera mano del cuaderno le basta un roce de **0,06**. Eso es hielo mojado. El cono de C6.2, con 0,06, se abre 3 grados. Es casi una raya. A base de apretar, ahí no se sujeta **nada**. Es la pepita de sandía.

Entonces, ¿quién sujeta el cubo?

### 5.3 · El puño

**La forma.** Los dedos lo rodean, y no le queda hueco por donde salir.

Coge una canica y **pellízcala** entre dos dedos. Depende del roce. Si está mojada, vuela. Ahora métela en el **puño**. Ya puede estar mojada, aceitada o recién sacada de la sopa. No sale. No la aprietas. La encierras.

Se llama **cierre de forma**. Nadie se lo ha enseñado. Lo ha encontrado ella, porque con cubos de jabón no había otra manera.

Julio nunca lo necesitó. Y lo que no se necesita, no se inventa.

---

## Parte 6 · Lo que ve la mano

Dos cubos iguales por fuera. Uno de 30 gramos y otro de 400. ¿Los distingue su ojo? ¿Y su piel?

El cuaderno sujeta 60 cubos de pesos sorteados, le da la vuelta a la mano, y mira cuánto se mueve el azul y cuánto cambian los newtons de las yemas. Si alguno de los dos supiera el peso, saldría una cuesta.

| | Va junto con el peso |
|---|---|
| El ojo | 0,26 |
| La piel | 0,06 |

Casi nada. Con la mano quieta y bien cerrada, ninguno de los dos se entera.

¿Cómo es posible, con la piel? Porque la piel nota lo que la mano **aprieta**. Y la mano aprieta 50 newtons. El cubo más pesado hace 4. Es querer oír una mosca al lado de una trilladora.

Por eso esta mano aprieta siempre igual. No tiene manera de saber que con el ligero le sobra casi todo.

¿Y tú, cómo sabes si un cartón de leche está lleno? **Lo mueves**. Es la carta de P6.4, y sale tu abuela.

---

## Parte 7 · La mente del robot

### 7.1 · Trasplantes

¿En qué **dedo** está lo que ha aprendido? Hay una manera de saberlo: trasplantar.

Se coge la postura de Julio, y se le cambia un solo dedo por el de la tercera. Y al revés. Y a todas se las examina con cubos que resbalan, a empujones. Sin tocar nada, la de Julio saca 14 y la otra, 88:

| Dedo que se cambia | La de Julio, con ese dedo **nuevo** | La otra, con ese dedo **viejo** |
|---|---|---|
| El índice | 14 | 65 |
| El corazón | **6** | 57 |
| El anular | 39 | 42 |
| El pulgar | 38 | **92** |

Mira la primera columna. Con el anular nuevo, o con el pulgar, pasa de 14 a casi 40. Algo es. Pero **ningún dedo** le trae los 88. Y con el corazón nuevo va **peor**. Ese dedo cuenta con unos compañeros que aquí no están.

La segunda dice lo mismo al revés. Quitarle el anular la hunde. Y cambiarle el pulgar no le hace nada, y eso que en la otra parecía de los que más ayudaban.

Coge al mejor violín de una orquesta y ponlo en la banda de tu pueblo. No suena la orquesta. Lo que ha aprendido no está en un dedo. Está en **cómo se reparten** el cubo entre todos. En 6.8 volverás a esto, con una red.

### 7.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Un agarre que encierra, y que vale para casi todo |
| ¿Qué cree que pasará? | Nada. Sigue sin imaginar |
| ¿De qué duda? | De nada. Ni sabe que hay cubos distintos |
| ¿Qué mira? | Nada. Aprieta igual con todos |
| ¿Dónde lo tiene guardado? | En 16 números, y en ninguno en particular |

---

## Parte 8 · Dónde está hoy el aprendizaje

Son 16 números en los tres casos. El método es el mismo. Los intentos, también: 1.280. Lo único que ha cambiado es **con qué ha practicado**.

A lo de sortear el mundo en cada intento se le llama **aleatorización de dominio**. Es una palabra muy larga para los melones del panadero.

**¿Y una persona?** El niño que ha cogido cubos de madera, tazas, pan y barro, luego coge cualquier cosa. En los estudios se ha visto muchas veces: practicar mezclado da peores resultados ese día, y mejores a la semana siguiente. Y a quien practica le **parece** que va peor. Por eso casi nadie lo hace.

**Dónde falla la comparación.** El niño nota que esto pesa, y aprieta más. Nuestra mano hace **exactamente lo mismo** con todos los cubos. No se adapta. Ha encontrado algo que vale para todos, que no es lo mismo.

---

## Parte 9 · El hito

**Aguanta empujones con pesos y roces que no ha visto.** Dos exámenes, de 200 cubos nuevos y cinco empujones de 3 newtons. Tiene que aguantar **90 de cada 100** en los dos. En el segundo, la mano aprende desde cero, delante de ti, con tus funciones y otro azar.

Antes se mira que tu sorteo saque de verdad cubos distintos. La mitad de los roces tienen que ser menores que 0,38, más o menos. ¿Por qué ese número? Porque es el del medio **por multiplicaciones**: 0,12 por 3,16 es 0,38, y por 3,16 otra vez, 1,2.

Al cuaderno le salieron 98 y 100.

| Línea | Cómo leerla |
|---|---|
| `aprender(cubos_variados, 2)` | Le pasas una **función** a otra función, sin paréntesis. No la llamas tú. Ya la llamará ella cuando le haga falta |
| `*cubos(azar, 128)` | El asterisco reparte las dos listas en dos huecos |
| `30 * (400 / 30) ** azar.random(200)` | Otra manera de sortear por multiplicaciones, de 30 a 400 |
| `slice(4 * n, 4 * n + 4)` | «Del tanto al tanto». Los cuatro motores del dedo `n` |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `Variadas(pesos, roces, semilla)` | Como `Palmas`, pero cada mano vive en su propio mundo, con su cubo |
| `manos.mover(..., empujon=...)` | Una flecha en newtons para cada cubo, todo el rato que dura el movimiento |
| `ensayar(posturas, pesos, roces, semilla, newtons)` | El intento entero: cerrar, dar la vuelta, cinco empujones |
| `aprender(cubos, semilla, newtons)` | La nube de P6.1 |

Y un detalle de taller que cuesta caro. Si cambias el peso de una pieza de MuJoCo a mano, hay que llamar después a `mj_setConst`, que rehace los números que dependen del peso. Sin esa línea, los cubos salían volando.

| Qué ves | Qué pasa |
|---|---|
| Los mapas salen iguales | ¿Has puesto los roces **sorteados** en `cubos_variados`? |
| Los mapas salen al revés | Puede que no sea nada. Mira 4.3 |
| Tarda | Son 1.280 intentos por mano, y hoy entrenas cuatro. Un par de minutos |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Aleatorización de dominio | Sortear el mundo en cada intento. *Domain randomization* |
| Robusto | Que sigue funcionando cuando las cosas no son como esperaba |
| Cierre de forma | Cuando los dedos rodean el objeto y no puede salir, aunque no haya roce. *Form closure* |

Sortear el mundo vuelve en todas las etapas que quedan. Los empujones, en 6.6 y en 13.5. Y buscar agarres que necesiten poco roce, en 7.3, al elegir por dónde coger.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La mano que solo conoce un cubo | Partes 1 y 2 |
| 3. Nunca dos cubos iguales | Parte 3 |
| 4. Empujones | Parte 4 |
| 5. Qué hace distinto | Parte 5 |
| 6. Lo que ve la mano | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 6.3 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y tres «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un panadero tirándole melones a un portero, y la gente riéndose.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** La variedad no sale gratis. En la carta de C6.3, mi padre, mi madre y mi abuela salen a la calle, cada uno a su manera, y echamos la cuenta de quién paga qué. Si hoy algo se te resiste, será el cierre de forma. Ve a la cocina, moja una aceituna y pellízcala. Luego métela en el puño. Ya está.
