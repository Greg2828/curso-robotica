# Carta del cuaderno P5.2

## Treinta años de lentejas

*Para leer antes de abrir `P5.2_el_mando.ipynb`. Va después de la carta de C5.1.*

---

Querido nieto:

Durante treinta años he comido los jueves en el bar de Ramón. Y durante treinta años he pedido **lentejas**. Están buenas. Sé que están buenas. ¿Para qué me voy a arriesgar?

Tu abuela, en cambio, pide cada jueves una cosa distinta. Le ha tocado de todo. Un jueves se comió unos callos que todavía los nombra bajito. Y yo, con mis lentejas, tan ancho.

Hasta que un jueves no hubo. «Se han acabado», dijo Ramón. «Hoy, conejo.» Me lo tomé como una ofensa personal. Y era… Bueno. Era lo mejor que he comido en esa casa. Llevaba **treinta años** en la carta. Dos líneas más abajo.

Tu abuela no dijo nada. Ella lo sabía desde el año cuatro.

El timbre de P5.1 tenía una sola respuesta buena, y cuando la encontrabas, a repetir. Hoy hay que decidir cada vez: ¿lo de siempre, o algo nuevo? A lo primero se le llama **aprovechar**. A lo segundo, **explorar**. Verás qué le pasa a una mano que solo come lentejas, qué le pasa a una que nunca repite plato, y cuál es la mezcla.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P5.1:** la recompensa es la nota de un intento, y la única pista. Y un gesto que acertó una vez pudo ser suerte.
>
> **De C5.1:** `1 - (1 - p) ** n`, la probabilidad de acertar alguna vez.
>
> **De P0.4 y siguientes:** `argmin()` y `argmax()` dan el **puesto** del menor y del mayor.

---

## Parte 1 · El muro

Hay un **mando**, como el de una cocina, con una palanca naranja. Al bajarla, el mando gira. Al otro lado, una **aguja azul** dice cuánto.

![Tres fotos. El dedo recogido y la palanca arriba. El dedo estirado, bajando la palanca. El dedo recogido otra vez, la palanca más baja y la aguja azul más arriba](imagenes/P5.2_un_mando_y_una_aguja.png)

Un gesto son cuatro números, como en el timbre. El dedo sale, hace lo que sea, **se aparta**, y mira cómo ha quedado.

Y ahora, lo nuevo. Hoy te lo piden a 30 grados. Luego, a 55. Luego, a 12. No hay un gesto bueno. Hay un gesto bueno **para cada petición**. Con guardarse uno, como en P5.1, no hacemos nada.

Además, la palanca no se deja encontrar. De cada cinco gestos al azar, cuatro ni la rozan.

> **¿Cómo se aprende a contestar bien a mil peticiones distintas, si lo único que puedes hacer es probar?**

---

## Parte 2 · Una nota con más y menos

En el timbre, la nota era luz o no luz. Aquí se puede hacer mejor. Quedarse a 2 grados no es lo mismo que quedarse a 30.

La nota será **el error, con el signo cambiado**:

| Pedían | Se quedó en | Nota |
|---|---|---|
| 40 | 40 | **0**, la mejor posible |
| 40 | 38 | −2 |
| 40 | 70 | −30 |

¿Por qué en negativo? Porque en refuerzo siempre se busca que la nota **suba**. Y así, cuanto menos falles, más alta. El cero es el techo.

*(El «Tu turno 1» es eso. `abs` quita el signo de la resta, y tú le pones un menos delante de todo.)*

A una nota así, que dice **cómo de mal**, y no solo sí o no, se la llama recompensa **densa**. Es la diferencia entre jugar a «frío, frío, templado» y que te digan solo «no».

---

## Parte 3 · Una libreta

### 3.1 · Apuntarlo todo

La mano lleva una **libreta**. Cada intento, un renglón: *hice este gesto, y el mando quedó a tantos grados*. No hace falta más. Cuando le pidan 40, buscará en la libreta un gesto que diera algo cercano a 40.

Fíjate en que apunta lo que **pasó**, no lo que le pedían. Le pidieron 40, y salió 12. Para la petición de 40, un fracaso. Para la libreta, un tesoro: ya sabe cómo se hace un 12. Tu abuela no comió bien aquel jueves de los callos. Pero ya lo sabe.

### 3.2 · Preguntar a los vecinos

Pero cuidado, que de P5.1 sabemos que **un** acierto puede ser un codazo. Habría que repetir cada gesto diez veces. Sale carísimo. ¿Hay algún truco?

Hay uno muy bueno. Los gestos **parecidos** de la libreta hacen de repeticiones. Buscamos un 40, y en la libreta hay tres candidatos. De cada uno miramos lo que dio él y lo que dieron sus dos vecinos más parecidos:

| Gesto | Él dio | Sus vecinos | Notas para un 40 | De media |
|---|---|---|---|---|
| A | **40** | 5 y 80 | 0, −35, −40 | −25 |
| B | 40 | 38 y 43 | 0, −2, −3 | **−1,7** |
| C | 20 | 21 y 19 | −20, −19, −21 | −20 |

El A dio 40 clavados. Y no es el elegido. **Sus vecinos lo delatan.** Haces un gesto casi igual, y sale 5. Haces otro casi igual, y sale 80. Está en la orilla de algo. El B está en una zona tranquila.

*(El «Tu turno 2» es la última columna y quedarse con el puesto del mayor. Las notas ya están calculadas. La media de cada fila es `axis=1`.)*

---

## Parte 4 · ¿Lo de siempre, o algo nuevo?

### 4.1 · Una moneda trucada

Ahora la decisión. Un número, el **atrevimiento**, dice cada cuánto explora. Con 0, nunca: lentejas. Con 1, siempre: tu abuela en un mal día. Con 0,3, tres de cada diez.

¿Cómo se hace «tres de cada diez» en un ordenador? Con una moneda trucada. Pides un número al azar entre 0 y 1. Cae por debajo de 0,3 justo tres de cada diez veces. Pues si cae por debajo, toca explorar.

*(El «Tu turno 3» es esa comparación. Compruébala por las puntas: con atrevimiento 0, ningún número es menor que 0, y no explora nunca. Con 1, lo son todos.)*

### 4.2 · Tres maneras de ser

Se cría una mano de cada clase, y se miran dos cosas distintas. Cuánto falla **mientras practica**. Y cuánto falla después, en un **examen** sin explorar, con la libreta que se ha hecho.

El cuaderno cría una de cada. Yo tenía tiempo y crié seis de cada, con 400 intentos, porque de una sola vida no me fío:

| | Falla practicando | Falla en el examen |
|---|---|---|
| Siempre explora | 33,4 grados | 5,8 |
| Explora 3 de cada 10 | 18,2 | **3,8** |
| Nunca explora, cuatro de las seis | 16,5 | 4,2 |
| Nunca explora, las otras dos | **35,5** | **35,0** |

Mira la primera fila. La que siempre explora practica fatal, claro: no intenta acertar. Y sin embargo, su libreta es buena. Tu abuela comía mal muchos jueves, pero se sabía la carta de memoria.

La mezcla falla la mitad que ella practicando, y se examina mejor.

Y ahora mira las dos últimas. Es la misma mano, con la misma receta. A unas les va estupendamente. Y a otras les pasa algo muy raro.

### 4.3 · La que está convencida

¿Qué les ha pasado a esas dos? Pues que sus primeros gestos, al azar, no movieron la palanca. Ni uno. Y en la libreta quedó escrito: cero, cero, cero.

Le piden 40. Busca en la libreta lo mejor que tenga para un 40. Todo da cero. Pues coge uno cualquiera, y repite más o menos lo mismo. Vuelve a dar cero. Lo apunta. Y ahora tiene **cuatro** renglones que dicen que el mando no gira.

Al cabo de 400 intentos tiene 400 renglones que dicen lo mismo. **Está convencida de que ese mando no gira.** Y no es tonta: tiene muchísimas pruebas. Lo que pasa es que las ha fabricado todas ella.

¿Cuánta mala suerte hace falta? Casi ninguna. De cada diez gestos al azar, ocho no mueven el mando. Que fallen los tres primeros es 0,8 × 0,8 × 0,8. Más o menos, **la mitad de las veces**.

Aquí me entró una duda, y crié catorce más. En total, veinte. **Nueve** acabaron convencidas. Las otras once se libraron. Y algunas de esas once habían empezado con ceros, igual que las otras. ¿Cómo salieron? De pura chiripa. Cuando la mano «repite lo mismo», el dedo le tiembla unos tres grados. Y de temblor en temblor, alguna rozó la palanca sin querer. Una tardó más de doscientos intentos.

O sea, que ni siquiera la que nunca explora deja de explorar del todo. Y lo poco que la salva es, justamente, eso: **su pulso**.

(El cuaderno te enseñará una de las convencidas. Si a ti te sale una de las otras, no has hecho nada mal.)

> **Quien solo hace lo que ya sabe hacer no puede descubrir que estaba equivocado.**

> **Buen sitio para parar.** Hay una respuesta para cada petición, así que se apunta todo. Los vecinos dicen si te puedes fiar. Y en cada intento hay que elegir: aprovechar o explorar.
>
> Queda una pregunta: ¿por qué ser siempre igual de atrevido?

---

## Parte 5 · Atrevida de joven, prudente de mayor

Al principio, la libreta está vacía. ¿Aprovechar qué? Al final está llena, y cada vez que exploras estropeas una petición. No tiene sentido llevar el mismo atrevimiento toda la vida.

Que **baje**. En el intento 0, vale 1. Y va bajando en línea recta, hasta llegar a 0 en el intento 250:

| Intento | n / 250 | 1 menos eso | Atrevimiento |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 125 | 0,5 | 0,5 | 0,5 |
| 250 | 1 | 0 | **0,05** |
| 390 | 1,56 | −0,56 | **0,05** |

Las dos últimas las sujeta un suelo: **nunca menos de 0,05**. Una de cada veinte. Siempre queda un resto de curiosidad.

*(El «Tu turno 4» es esa tabla en una línea. La tercera columna, y un `max` que la sujeta por abajo.)*

![Error según el intento. La gris, siempre explora, no baja de 33. Las seis rojas finas, nunca explora: unas bajan y dos se quedan arriba. La azul, 3 de cada 10, se estanca en 16. La clara, cada vez menos, empieza arriba con la gris y acaba en 8](imagenes/P5.2_cuatro_maneras_de_ser.png)

Seis vidas de cada clase. Las rojas finas son las que nunca exploran, una a una, para que veas el reparto: tres se hunden pronto, una cae tarde, y dos se quedan arriba para siempre.

La clara, «cada vez menos», empieza tan mal como la gris. Durante cien intentos parece que no sirve. Y al final falla unos **8 grados** practicando, cuando la de tres de cada diez se ha quedado en 16. Porque esa sigue estropeando tres peticiones de cada diez, sabiendo ya de sobra cómo se hacen.

La clara ha **invertido**. Errores al principio, a cambio de saber después. (Alguna roja con suerte la alcanza, sí. Pero para eso hay que jugársela a cara o cruz el primer día.)

Un niño lo toca todo, lo chupa todo, lo tira todo. Un adulto que ya sabe abrir la puerta, la abre y punto. Y conviene, créeme, que al adulto le quede ese 0,05. A mí me lo tuvo que poner Ramón a la fuerza.

---

## Parte 6 · Lo que ve la mano

### 6.1 · La esfera

Toda la libreta sale de su ojo. ¿Cómo lee la aguja? Como tú un reloj:

![La pared con la palanca naranja y la aguja azul, de cerca. Una fila de puntos blancos en arco, con los números 0, 20, 40, 60 y 80](imagenes/P5.2_la_esfera.png)

Los puntos blancos son la **esfera**: dónde se ve la aguja a cada ángulo. La aprendió antes de empezar, mirando cómo giraba el mando. Leer un ángulo es ver qué punto le queda más cerca. Y falla menos de **medio grado**. Se puede fiar.

### 6.2 · Un problema que resolvió sin enterarse

Aquí hay una cosa preciosa, y el cuaderno la mide. Al **retirar** el dedo, a veces la palanca se engancha y se va detrás. Hasta 49 grados. Haces un 30 perfecto, te apartas, y lo has estropeado.

Miraron 40 gestos cualquiera de la libreta, y ahí estaba el problema. Y miraron 40 gestos **elegidos** por la mano para contestar a peticiones. ¿Cuánto movían la palanca al apartarse? **Cero.** Ni uno.

Nadie le ha hablado del enganche. No sabe que existe. Solo apunta cómo queda el mando **al final**, y esos gestos traicioneros tienen mala nota. Con eso basta. Ha esquivado un charco que no ha visto.

---

## Parte 7 · La mente del robot

Primero, tres peticiones que nunca se le han hecho: 70, 75 y 80 grados. Se equivoca en 6,2 de media. No está mal, para no haberlo hecho jamás.

Después, una avería. El motor del nudillo se **desgasta**, y se queda ocho grados corto. Nadie se lo dice.

| | Error |
|---|---|
| Con el motor desgastado, sin practicar más | 13,8 grados |
| Practica 150 veces más, con toda su libreta | **13,1** |
| La misma práctica, pero **arranca las hojas viejas** | **4,9** |

**1. ¿Qué percibe, y qué se le escapa?**

El resultado: a cuántos grados quedó la aguja. No percibe el **camino**. Ni dónde tocó el dedo, ni si resbaló. Si algo sale raro, no puede saber por qué.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que lo que ayer funcionaba, hoy también. Y mira la segunda fila, que es para enmarcarla. Practica **150 veces más**, y no mejora casi nada. ¿Cómo puede ser? Porque las hojas viejas son muchas, **mienten**, y las sigue consultando. Le piden 40, busca, y encuentra veinte gestos que daban 40… con el motor nuevo.

La tercera fila es la misma práctica, exactamente la misma. Solo que ha tirado lo viejo. Hay cosas que no se arreglan aprendiendo más. Se arreglan **olvidando**.

**3. ¿Cómo decide?**

Tira la moneda. Si toca aprovechar, busca el gesto con mejor pinta, vecinos incluidos. No imagina nada. Solo **recuerda**.

**4. ¿Qué ha cambiado dentro al aprender?**

La libreta. Por eso se defiende con 70 y con 80, que nadie le había pedido: al explorar pasó por ahí, y lo apuntó. Lo que descubres sin buscarlo también cuenta.

**5. ¿Qué ayuda necesita ahora?**

Saber **cuándo** arrancar hojas. Hoy lo hemos decidido tú y yo. Y poder corregir a mitad de camino. Un intento es un manotazo a ciegas. Si la palanca se queda corta, ya no hay remedio. En el 5.3 decidirá paso a paso.

---

## Parte 8 · Dónde está hoy el aprendizaje

En la libreta. Y en saber **cuándo** abrirla. Fíjate en que nadie ha escrito cómo se gira un mando. Hemos escrito cómo se **aprende** a girarlo. La misma receta, sin tocar una coma, valdría para un grifo.

**¿Y un bebé?** Los niños pequeños exploran muchísimo más que los adultos, y no es por torpeza. En un estudio de 2014 les dieron un juguete que funcionaba con una regla rara. Los niños de cuatro y cinco años la descubrieron **mejor que un grupo de universitarios**, que se aferraban a lo que suele funcionar. Una de las autoras, la psicóloga Alison Gopnik, lo compara con una empresa: la infancia es el departamento de investigación.

**Dónde falla la comparación.** Aquí, explorar es tirar un dado. Un niño no toca al azar. Va a por lo que le **sorprende**. Eso llega en el 5.9.

---

## Parte 9 · El hito

**Error medio menor de 5 grados.** Una mano nueva, con la libreta en blanco, practica 400 veces. Luego, 40 peticiones al azar, y se mide el mando de verdad, no la foto.

Sale **2,6 grados**. ¿Es mucho? ¿Es poco? El cuaderno hace algo que tienes que copiar siempre: compararlo con **no hacer nada listo**. Si dejaras el mando siempre a 35, sin mirar la petición, el error sería de 12,2. Ahora sí sabes lo que vale ese 2,6.

| Línea | Cómo leerla |
|---|---|
| `lambda n: cuanto` | Una función sin nombre. Le da igual `n`: siempre devuelve lo mismo |
| `gestos[:, None] - gestos[None]` | Resta cada gesto con todos los demás, sin escribir ningún bucle. Una tabla de «todos contra todos» |
| `distancias.argsort(axis=1)[:, :3]` | De cada fila, los puestos de los tres más cercanos. El primero es él mismo |
| `np.vstack([gestos, gesto])` | Añade una fila al final de la tabla. Un renglón más en la libreta |
| `**mundo` | Ajustes que se pasan tal cual a `girar_mando`, como el desgaste |

---

## Parte 10 · Por dentro: lo nuevo del taller

De consulta. Lo nuevo es el bloque del mando.

| Orden | Qué hace |
|---|---|
| `con_mando(plano)` | Una bisagra con rozamiento, que se queda donde la dejan. Una palanca. Y una aguja que solo es dibujo |
| `girar_mando(gesto)` | Recoge, sale, vuelve, y lee el ángulo en la foto |
| `aprender_esfera()` | Pone el mando a 0, 1, 2… 95 grados, y apunta dónde ve la aguja |
| `leer_mando(imagen)` | El punto de la esfera más cercano a la aguja |
| `angulo_real()` | El ángulo del simulador. La mano no lo usa: es para el examen |

---

## Parte 11 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El error no baja de 30 | Seguramente no explora nunca. Revisa `toca_explorar` |
| Baja, y se queda en 15 | Explora demasiado al final. Revisa `cada_vez_menos` |
| La que siempre explora sale mejor de lo esperado | En el examen puede pasar: su libreta es buena. Mira cómo **practica** |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Explorar | Hacer algo nuevo para aprender, aunque salga mal |
| Aprovechar | Hacer lo que mejor pinta tiene, según lo que sabes |
| Atrevimiento | Cada cuánto se explora. En los libros se llama **épsilon**, y se escribe ε |
| Recompensa densa | La que dice cómo de bien o de mal, y no solo sí o no |

Explorar o aprovechar vuelve en todo lo que queda de refuerzo. El atrevimiento que baja, en el 5.4, igual que aquí; en el 5.6 y el 5.7 va metido dentro del propio algoritmo. La libreta, en el 5.7, y con un nombre muy serio: memoria de experiencia. Y olvidar lo viejo, en los dos, cada uno a su manera.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller, un mando y una petición | Recuadro, Partes 1 y 2 |
| 3. Una libreta | Parte 3 |
| 4. ¿Lo de siempre o algo nuevo? | Parte 4 |
| 5. Atrevida de joven, prudente de mayor | Parte 5 |
| 6. Lo que ve la mano | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 5.2 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10, 11 y 12 |

Hora y media, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un hombre delante de un plato de conejo, callado, y enfrente una mujer que lo mira y no dice «te lo dije».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** ¿Cuánto cuesta no saber? ¿Y cuándo compensa probar? En la carta de C5.2 nos vamos de pesca con mi amigo Tomás, que tenía una manera de verlo. Verás que se puede explorar mucho mejor que a voleo. Si hoy algo se te resiste, será lo de los vecinos. Piensa en un restaurante con una sola opinión: cinco estrellas. Y en otro con cuarenta opiniones, y casi cinco. ¿A cuál llevas a tus padres?
