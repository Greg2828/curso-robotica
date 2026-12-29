# Carta del cuaderno P9.5

## «Esto es como un carro»

*Para leer antes de abrir `P9.5_esto_me_suena.ipynb`. Va después de la carta de C9.4.*

---

Querido nieto:

Yo había llevado carros toda mi vida. Mulas, riendas, cuestas. Y un verano fuimos a la costa, y un pescador, amigo del suegro, me dejó llevar la **barca**.

—¿Has llevado alguna? —me preguntó.

—Carros —le dije.

Se rio. Me puso la mano en la caña del timón.

—Pues esto es como un carro.

Era verdad, y era mentira.

Era verdad en casi todo. Que hay que mirar lejos, y no a la proa. Que pesa, y tarda en obedecer. Que se frena mucho antes de llegar. Todo eso ya lo traía puesto. A los dos minutos iba yo tan derecho.

Y entonces quise girar a la derecha. Moví la caña a la derecha. Y la barca se fue a la **izquierda**.

La caña va al revés. Casi nos comemos una boya.

A mi lado iba el hijo del pescador, que tenía cuatro años y no había llevado nada en su vida. A él le habría costado todo el verano aprender a ir derecho. Pero a girar habría aprendido **antes** que yo.

Lo que sabes te lleva muy lejos. Y luego, en un sitio concreto, te lleva derecho a la boya.

Hoy, tu mano se encuentra con algo que no ha visto nunca. Y le vas a decir a qué se parece.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P9.4:** una sola red abre cajones, puertas, manillas y tapas. La respuesta buena se la da el mecanismo, al moverse. Y una libreta con lecciones viejas evita que olvide.
>
> **De C3.6:** el seno y el coseno dicen dónde está la punta de un brazo que gira.
>
> **De P5.8:** una mejora solo te la crees si el intervalo de la diferencia no toca el cero.

---

## Parte 1 · El muro

> **¿Cuánto tarda en aprender algo nuevo quien ya sabe cosas parecidas?**

Se va a contar. En **intentos**.

---

## Parte 2 · La compuerta

Muchas máquinas llevan una. Una pantalla transparente que se aparta para meter o sacar la pieza. Esta cuelga de **dos brazos iguales**, como un columpio. Al abrirla no va recta. **Sale y sube**, siempre de pie.

El brazo mide 100, y gira un cuarto de vuelta desde abajo. Lo que sale es 100 por el seno de 90: 100. Lo que sube es 100 por (coseno de 0, menos coseno de 90): 100 · (1 − 0) = **100**.

*(El «Tu turno 1»: `radio * (np.cos(empieza) - np.cos(ahora))`. Primero el de antes.)*

![Catorce curvas rojas que salen del mismo punto. Unas van casi rectas hacia atrás y luego suben. Otras suben desde el principio. Abajo, una raya azul plana: cualquier cajón, visto de lado](imagenes/P9.5_sale_y_sube.png)

La raya azul son los cajones. No suben nada. Ninguno de los cuatro mecanismos que conoce sale y sube a la vez. **Esto es nuevo de verdad.**

Y fíjate en que no hay dos compuertas iguales. Unas empiezan pegadas a la raya azul. Otras se van hacia arriba enseguida. Guárdate esa diferencia.

---

## Parte 3 · ¿A qué se parece?

La red de P9.4 necesita que le digan qué tiene delante, con una ficha. Cajón, puerta, manilla o tapa. Y no hay ficha de compuerta.

¿Qué le dices? Lo que me dijo el pescador. «Esto es **como** un…»

Se prueban las cuatro mentiras, sin practicar nada. Y se queda con la mejor. Si sacan 10, 80 y 30, la mejor está en el puesto **1**. (Contando desde cero.)

*(El «Tu turno 2»: `np.argmax(notas)`.)*

Creyendo que es un **cajón**, sin haber visto ni una compuerta en su vida, abre **74 de cada 100**. Y la misma cabeza, creyendo que es una tapa, no abre ninguna. Se pone a darle vueltas.

¿Y cuáles son las 26 que no abre?

Probé con 4.000, y las repartí según lo inclinados que tengan los brazos al empezar:

| Al empezar, los brazos están… | Abre, de 100 |
|---|---|
| Colgando rectos, o casi | **100** |
| A unos 17 grados | 95 |
| A unos 28 | 66 |
| **A unos 39** | **14** |

Las que cuelgan rectas empiezan saliendo hacia atrás, como un cajón. Las otras empiezan **subiendo**. Y subir es lo que un cajón no hace nunca.

> **Falla justo en lo que es nuevo.**

En girar. Hasta la boya iba derechísimo.

De eso va aprovechar lo que ya sabes. No tienes que aprenderlo entero. Solo la **diferencia**.

Probé también a mezclarle las fichas. Medio cajón y medio otra cosa:

| Le dices… | Abre, sin practicar |
|---|---|
| Es un cajón | 74 |
| Es una puerta | 75 |
| Medio cajón, media puerta | 74 |
| Medio cajón, media manilla | 52 |
| Medio cajón, media tapa | 62 |
| Un cuarto de cada | 64 |
| Es una tapa, o una manilla | **0** |
| **Nada. La ficha en blanco** | **84** |

Mira la última. Callarse gana. Sin ficha, no da nada por hecho, y se fía más de lo que **nota**.

Entonces, ¿mejor no decirle nunca a qué se parece? No tan deprisa. En la Parte 5 se pone a practicar. Y ahí, la que cree que es un cajón aprende en 1,2 intentos, y la de la ficha en blanco, en 1,9. Quien no espera nada empieza mejor. Quien espera algo, aunque sea un poco mentira, **corrige** antes.

---

## Parte 4 · Contar los intentos

Ahora sí, a practicar. De **uno en uno**. Un intento, estudia lo que le ha enseñado, y examen con 200 compuertas que no ha visto. ¿Cuántos necesita para abrir 95 de cada 100?

Las notas tras cada intento son 0, 40, **96**, 90, 97. ¿Cuál es el primer puesto en que llega a 95? El **2**.

*(El «Tu turno 3»: `np.argmax(notas >= meta)`. La comparación da síes y noes, y `argmax` busca el primer sí. Es el truco de C7.2.)*

Tres redes, doce veces cada una:

![La nota media según los intentos. La que cree que es un cajón empieza en 73, y con un intento ya está casi arriba. La que empieza de cero y la que cree que es una tapa salen del suelo, y necesitan cuatro o cinco para alcanzarla](imagenes/P9.5_los_intentos.png)

| | Intentos, de media |
|---|---|
| Sabiendo, «como un cajón» | **3,7** |
| De cero | 4,3 |
| Sabiendo, «como una tapa» | **5,7** |

La roja sabe mucho, y no le sirve. Peor que la que no sabe nada. Hasta que descubre que aquello no gira, lo que sabe le **estorba**.

Pero lo raro es la verde. Sale con toda la ventaja, y tarda 3,7. ¿Casi lo mismo que la de cero? ¿Para eso tanto aprender?

El cuaderno te pide que lo pienses antes de seguir. Te doy la lista. Casi siempre tarda 1 o 2 intentos. Pero dos veces de las doce ha tardado **13 y 15**. Algo le ha pasado en esas dos. La pista está en el hijo de Zacarías.

> **Buen sitio para parar.** «Es como un cajón» la lleva a 74 de golpe. «Es como una tapa» la hunde. Y hay algo raro en la lista.

---

## Parte 5 · Qué sirve, y qué estorba

### 5.1 · Era el olvido

Un intento son lecciones de **una** compuerta. Si solo estudia esas, sus números se van detrás de esa compuerta. Y estropean lo que ya sabía.

El remedio de P9.4: que **repase** la libreta. Mitad y mitad.

### 5.2 · Congelar

Y de paso, se mira qué parte de lo que sabe es la que sirve. La red tiene tres capas. Las dos primeras son lo **de dentro**: resumen lo que nota. La última lo traduce en una flecha.

**Congelar** una capa es que sus números no puedan cambiar al estudiar. Cada grupo tiene un interruptor. Se apaga.

*(El «Tu turno 4»: `False`. Solo eso. En `numeros.requires_grad = False`, que se lee «¿necesita cuesta?».)*

| | Intentos |
|---|---|
| **Todo lo que sabe, y repasa** | **1,2** |
| Lo de dentro congelado, y repasa | 1,5 |
| La última capa, nueva, y repasa | 2,0 |
| Red en blanco, y repasa la libreta | 3,1 |
| De cero | 4,3 |

**Uno coma dos.** De 4,3.

Sin repasar, ni siquiera podíamos decir que saber ayudara. El cero estaba dentro del intervalo. Repasando, sí, y mucho.

> **Saber no basta. Hay que no perderlo mientras se aprende.**

Y lee la cuarta fila. Los recuerdos solos ayudan menos. No es lo mismo heredar los **apuntes** que la cabeza de quien los escribió.

### 5.3 · Una confesión

Preparando el cuaderno, lo de congelar les salió al revés: 5,4 intentos. Era culpa del **examen**. Algunas compuertas iban tan duras que no daba tiempo a abrirlas ni tirando perfecto. Ninguna red podía pasar de 95 o 96. Llegar era cuestión de suerte.

Cuando una nota choca siempre con el mismo techo, desconfía del examen antes que del alumno.

### 5.4 · El mal consejo, repasando

Me quedaba una pregunta. Si el repaso arregla tanto, ¿arregla también el mal consejo?

| Repasando la libreta… | Intentos |
|---|---|
| «Como un cajón» | **1,2** |
| «Como una tapa» | 4,3 |
| «Como una manilla» | **10** |

Un poco. A la de la tapa la baja de 5,7 a 4,3. Lo mismo que la que no sabe nada. Y la de la manilla ni arranca. El repaso evita que olvides. No te quita una idea equivocada de la cabeza. Al revés. Te la **recuerda**.

(También le recorté la libreta. Con **treinta** lecciones en vez de miles, 1,2 intentos. Igual. La servilleta de P9.4.)

---

## Parte 6 · La mente del robot: ¿dónde cae lo nuevo?

En P9.4 dibujaste lo que pasa dentro. El cajón y la puerta caían en el mismo sitio. ¿Y la compuerta, que no ha visto nunca?

![Dos mapas de puntos. Antes de practicar, los puntos rojos de la compuerta caen encima de los del cajón y la puerta. Después de cuatro intentos se han despegado, y forman un grupo propio pegado al del cajón. La manilla y la tapa siguen lejos](imagenes/P9.5_se_despega.png)

**Antes**, los rojos caen encima de los azules. Para ella, una compuerta **es** un cajón.

**Después**, se han despegado. Tiene su propio sitio. Pero pegado al del cajón, y no en cualquier parte.

Es una de las imágenes más útiles del curso. Aprender algo nuevo, cuando ya sabes cosas, no es abrir un hueco vacío en la cabeza.

> **Es separar un trozo de lo que más se le parece.**

Dos detalles, por ser justos. Cuando la dejan, lo toca **todo**: la segunda capa cambia 37 partes de cada 100. Que pueda aprender con lo de dentro quieto no quiere decir que lo deje quieto. Y el cajón ha bajado de 100 a 96. Comparten ficha, y algo se rozan.

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Cuatro mecanismos, y uno nuevo que era casi uno de ellos |
| ¿Qué cree que pasará? | Que esto es un cajón. Es mentira, pero una mentira útil |
| ¿De qué duda? | No lo dice. Hay que probarle las cuatro fichas |
| ¿Qué mira? | Dónde está el tirador. Luego, la fuerza y hacia dónde se mueve |
| ¿Dónde lo tiene guardado? | En los números que traía, y en la libreta |

---

## Parte 7 · Con la mano

Hasta aquí, todo imaginado. Fallar no cuesta nada. Ahora practica **con la mano**, con la compuerta delante. Y para cuando le salgan **tres seguidas**.

Sí, no, sí, sí: todavía no. No, sí, sí, sí: **ya**.

*(El «Tu turno 5»: `historia[-3:] == [True, True, True]`. Las tres últimas.)*

![Cinco fotos del brazo abriendo la compuerta. La pantalla sale hacia él y sube](imagenes/P9.5_la_primera_vez.png)

La que sabe la abre **a la primera**. Y las tres primeras, seguidas. La de cero, en ocho intentos, ninguna.

Pero no mires los intentos. Mira la **fuerza**. La de cero llegó a dar un golpe de **2.691 newtons**. Más de 270 kilos. En una máquina de verdad habría un tirador arrancado, o una muñeca rota.

El cuaderno lo repitió con más semillas. Sabiendo y repasando, lo consiguieron **las 12**, en 3 a 6 intentos, y el peor golpe fue de 32. De cero, **1 de 10**.

> **Lo que se gana de verdad al salir de lo que ya sabes no es aprender antes. Es no romper nada mientras aprendes.**

El niño de cuatro años habría aprendido a girar antes que yo. Pero alguien tendría que haber pagado la barca.

---

## Parte 8 · Dónde está hoy el aprendizaje

En dos sitios. En los números que ya traía, y en la libreta. Con los dos, un intento. Con uno solo, tres o cuatro.

Lo que hemos puesto nosotros es la pregunta. «¿A qué se parece?»

**¿Y una persona?** El cuaderno habla de un coche de alquiler. Lo que sabes te hace conducir a los cinco minutos. Y lo que sabes te hace poner el **limpiaparabrisas** cuando querías girar.

**Dónde falla la comparación.** Tú te das cuenta de a qué se parece algo con solo mirarlo. Ella necesita probar las cuatro fichas, o que se lo digan. Y a ti no se te olvida tu coche por conducir otro una tarde.

---

## Parte 9 · El hito

**Aprender un mecanismo nuevo con la mitad de intentos que empezando de cero.** Y hay cuatro pruebas. Con 24 semillas nuevas en la imaginación. Con la mano, sin un golpe de más de 50 newtons, y luego 8 de 10 compuertas nuevas. Que tus compuertas imaginadas se muevan como las del simulador. Y que siga sabiendo lo de antes.

«La mitad» no es una manera de hablar. El «Tu turno 6» pide que la **mitad** de los intentos de cero siga siendo más que los de la que sabe. Y no de casualidad: hasta en el extremo de abajo del intervalo.

*(`intervalo(de_cero / 2, sabiendo)[0] > 0`.)*

Diez intentos frente a seis o siete: mejor, pero **no** el doble. Decir «aprende antes» es fácil. Decir «con la mitad» es una promesa con un número. Y se puede comprobar.

En el cuaderno: 4,0 frente a 1,2.

| Línea | Cómo leerla |
|---|---|
| `nueva.load_state_dict(red.state_dict())` | Copia todos los números de una red en otra |
| `[numeros for numeros in red.parameters() if numeros.requires_grad]` | Al que estudia solo se le dan los números que no están congelados |
| `red[4]` | La última capa. `red[0]` y `red[2]` son las de dentro |
| `mundo=Compuertas` | La misma práctica, pero con compuertas |

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Las compuertas bajan en vez de subir | En `arco`, primero el coseno de `empieza` |
| Con la ficha del cajón no abre ninguna | `argmax`, y no `argmin` |
| Todas tardan lo mismo, congeladas o no | No has apagado nada. Es `False` |
| Para a la primera, sin tres seguidas | Los corchetes: `[-3:]` son las tres últimas |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Transferencia | Usar en una cosa lo aprendido en otra |
| Congelar | No dejar que algunos números cambien al estudiar |
| Salir de lo que ya sabe | Empezar a estudiar desde una red entrenada, y no desde el azar |

Salir de lo que ya sabe vuelve en 10.7, donde saldrá de lo que ha copiado de **ti**. Y en 10.8, con redes que han entrenado otros. Practicar sin romper nada, en la etapa 15, con la mano de verdad. Y examinar antes de practicar… siempre que alguien te venda una red «ya entrenada».

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La compuerta | Partes 1 y 2 |
| 3. ¿A qué se parece? | Parte 3 |
| 4. Contar los intentos | Parte 4 |
| 5. Qué sirve, y qué estorba | Parte 5 |
| 6. La mente del robot: ¿dónde cae lo nuevo? | Parte 6 |
| 7. Lo que ve la mano: practicar de verdad | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 9.5 | Parte 9 |
| Lo demás: por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y seis «Tu turno». La celda del taller tarda más que otras veces: vuelve a entrenar la red de P9.4. El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un hombre de tierra adentro, muy serio, empujando la caña a la derecha. Y una boya que se acerca por la izquierda.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** El pescador no me quitó la caña. Me dijo: «Al revés». Una palabra. Todo lo demás ya lo traía. En la carta de C9.5, mi madre lee una carta mojada. Si hoy algo se te resiste, coge la mano con la que no escribes, y escribe tu nombre. Fíjate en todo lo que **no** has tenido que aprender.
