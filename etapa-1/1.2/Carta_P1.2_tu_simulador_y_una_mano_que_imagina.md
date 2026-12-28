# Carta del cuaderno P1.2

## Ver con los ojos cerrados

*Para leer antes de abrir `P1.2_tu_simulador_y_una_mano_que_imagina.ipynb`. Va después de la carta de C1.1.*

---

Querido nieto:

Hoy vas a cruzar una calle, como todos los días. Viene un coche. Lo miras un momento, apartas la vista, y cruzas. O no cruzas. ¿Qué has hecho en ese momento?

Has cerrado los ojos por dentro y has dejado que el coche **siguiera viniendo en tu cabeza**. Has visto dónde estaría cuando tú fueras por la mitad. Y has decidido con eso, con un coche que todavía no había llegado a ninguna parte.

Llevas un simulador dentro. Lo usas para cruzar, para echarte agua en un vaso, para coger las llaves que te tiran por el aire. Es tan rápido y tan callado que nunca te lo habías encontrado.

Hoy le vas a poner uno a la mano. Y lo vas a escribir tú: son **dos líneas**.

Una hora larga de lectura, con parada al final de la Parte 5. Es una de mis cartas favoritas.

> **Lo que necesitas de antes**
>
> **De C1.1:** la derivada es la rapidez con la que algo cambia en un instante. En una caída, la velocidad es una recta que baja.
>
> **De P1.1:** la mano sabe dónde está el cubo y a qué velocidad va, pero creía que tardaría casi el triple de lo que tardó. Con dos fotos sale la velocidad **media** del tramo, que es la que llevaba a mitad de camino.
>
> **De C0.1:** posición nueva = posición de antes + velocidad × tiempo del paso.
>
> **De C0.5:** para encontrar la mejor recta, se prueban muchas y se queda uno con la que menos se equivoca. El error se mide elevando al cuadrado las diferencias y haciendo la media.

---

## Parte 1 · El muro

El cuaderno empieza por el final, para que veas adónde vamos. La mano está en un planeta que no conoce. Ha visto caer un cubo **una vez**. Ahora se lo lanzan hacia arriba y le dejan mirar **dos fotos**. Con eso, dibuja cruces en el aire. Y luego llega el cubo y las va pisando, una detrás de otra.

![Quince tiras de foto, una por instante. En las dos primeras solo está el cubo. En las demás hay una cruz blanca, imaginada antes, y el cubo está debajo de ella: sube, se para y baja](imagenes/P1.2_el_futuro.png)

He puesto las fotos en tiras, una junto a otra, como un cómic. En las dos primeras, la mano mira. En todas las demás, las cruces estaban puestas **antes** de que el cubo se moviera.

Compáralo con cómo acabó P1.1. Allí la mano era el navegador del coche: suponía que el cubo seguiría a la misma velocidad, y llegaba tarde. Le faltaba una pieza.

> **¿Qué hay que saber del mundo para poder verlo antes de que ocurra?**

---

## Parte 2 · La hucha y la paga

### 2.1 · Tres cosas que cambian

Déjame que te cuente la caída con dinero, que se entiende mejor que con cubos.

Tienes una **hucha**. Cada semana te doy la **paga**, y va a la hucha. Y soy un abuelo generoso: cada semana te **subo la paga** un euro.

Son tres cosas distintas, y conviene no mezclarlas:

| | En la hucha | En la caída |
|---|---|---|
| Lo que hay | El dinero de la hucha | La **altura** |
| Lo que cambia eso | La paga | La **velocidad** |
| Lo que cambia la paga | La subida, un euro por semana | La **aceleración** |

La paga dice cuánto cambia la hucha. La subida dice cuánto cambia la paga. Cada piso mueve al de encima. Y mira qué curioso: la subida es siempre la misma, un euro. La paga va creciendo como una escalera. Y la hucha crece **cada vez más deprisa**. De un número que no cambia nunca salen dos cosas que no paran de cambiar.

(El cubo va al revés que tu hucha: cae, así que en cada paso se le **quita** altura. Lo demás es idéntico.)

![Tres gráficas de la misma caída. La aceleración es una línea plana en −9,81. La velocidad es una recta que baja. La altura es una curva que se empina](imagenes/P1.2_tres_pisos.png)

La caída es eso. Mira las tres gráficas de derecha a izquierda. La altura, una curva. La velocidad, una recta. La aceleración, una línea plana: **un solo número**. Debajo de todo aquel jaleo solo había eso.

### 2.2 · Sacar el número

¿Cómo se calcula cuánto te subo la paga, si no te lo digo? Restas la paga de esta semana menos la de la pasada. La cuenta de siempre, *después menos antes, entre el tiempo*, hecha un piso más abajo.

*(El «Tu turno 1» es exactamente eso. En P1.1 dividías lo que cambia la altura, columna 1. Ahora, lo que cambia la **velocidad**, columna 2. La línea es la misma, cambiando un número.)*

Sale −9,81 en todas las páginas. Once veces el mismo número.

### 2.3 · Metros por segundo, por cada segundo

Las unidades asustan: 9,81 m/s². «Metros por segundo al cuadrado». Nadie ha visto nunca un segundo cuadrado.

Léelo despacio y verás que no hay nada raro. La velocidad son *metros por segundo*. La aceleración es cuánta de esa velocidad se gana **en cada segundo**: *metros por segundo, por segundo*. Dos veces «por segundo», y de ahí el cuadradito. Igual que tu paga son «euros por semana», y la subida, «euros por semana, cada semana».

Con palabras: en cada segundo que pasa, el cubo gana 9,81 metros por segundo hacia abajo. Suéltalo y al cabo de un segundo va a unos 35 kilómetros por hora. Al cabo de dos, a 70.

Ese número se llama **gravedad**, se escribe $g$, y cada mundo tiene el suyo. En la Luna, 1,62. En Marte, 3,73. En Júpiter, 24,8: allí tu cubo tarda poco.

> **La velocidad es cuánto cambia la posición. La aceleración, cuánto cambia la velocidad.**

En P1.1 **bajabas** por estos pisos, restando. Hoy vas a **subir**: de la subida a la paga, de la paga a la hucha. Y subir tiene algo que bajar no tiene. Para bajar necesitas el diario de lo que ya pasó. Subiendo, puedes escribir páginas **que todavía no han ocurrido**.

---

## Parte 3 · Dos líneas

### 3.1 · Una semana

¿Qué pasa cada semana en tu hucha? Dos cosas, en este orden. Primero te subo la paga. Después, la paga nueva entra en la hucha.

En la caída, igual:

> 1. **velocidad nueva** = velocidad − gravedad × tiempo del paso
> 2. **altura nueva** = altura + velocidad **nueva** × tiempo del paso

El signo menos está ahí porque la gravedad tira hacia abajo, y hacia abajo es quitar. ¿Y por qué se multiplica por el tiempo del paso? Porque 9,81 es lo que gana en un segundo **entero**. En una milésima gana mil veces menos.

Con números que se hacen de cabeza. El cubo está a 1 metro, va a −2 (bajando), la gravedad es 10 y el paso dura una décima:

```text
 la velocidad cambia en   10 × 0,1  =  1        −2 − 1        =  −3    metros por segundo
 la altura cambia en      −3 × 0,1  =  −0,3      1 + (−0,3)   =   0,7  metros
```

*(Ese es el «Tu turno 2», escrito en Python con las cajas que te dan. Si alguna vez te sale 0,8, has usado la velocidad vieja en la segunda línea.)*

### 3.2 · Todas las semanas

Un simulador es repetir eso muchas veces. El final de un paso es el principio del siguiente, como en el taco de hojas de C0.1.

Aquí hay un detalle de Python que en el ejercicio anterior no salía. Allí guardabas el resultado en una caja nueva, `velocidad_nueva`. Dentro del bucle, no: guardas **en la misma caja**. `velocidad = velocidad − …`. «Coge lo que hay en la caja, réstale un poco, y vuelve a meterlo». Si no lo haces así, cada vuelta empieza otra vez desde el principio y el cubo no se mueve del sitio. Es como si cada semana te diera la paga y vaciáramos la hucha.

*(El «Tu turno 3» son esas dos líneas, dentro de `mi_caida`. El resto ya está: el bucle da las vueltas, y `paginas.append` apunta la página de cada paso. El `(n + 1)` es porque al terminar la primera vuelta, la 0, ya ha pasado **un** paso.)*

### 3.3 · Contra los profesionales

MuJoCo lo han escrito profesionales durante muchos años. Lo tuyo son dos líneas. El cuaderno los pone a caer juntos y mide la mayor diferencia en toda la caída.

**Cero.**

No «casi cero». Cero. ¿Qué ha pasado? Que no se parecen: **son la misma cuenta**. MuJoCo, por dentro, para un cubo que cae, hace lo que has escrito tú, en el mismo orden. Lo que él añade es todo lo demás, que es muchísimo: choques, bisagras, motores, dedos que se empujan. Pero el corazón que late ahí en medio es el tuyo.

Disfrútalo un rato, porque es verdad. Y luego guárdate esta letra pequeña: que dos cuentas coincidan no quiere decir que coincidan con **el mundo**. Hemos comparado tu cuenta con la suya. No con una caída de verdad. Y ahora vas a ver que las dos se equivocan un poquito.

---

## Parte 4 · El orden importa

¿Y si cambias las dos líneas de sitio? Primero la altura, después la velocidad. Python no protesta. El cubo cae. Todo parece normal.

Y al final está a 5,5 centímetros del suelo, cuando el de MuJoCo está a 4,6.

Vuelve a la hucha. Es la diferencia entre subirte la paga **antes** de dártela o **después**. En cuatro semanas:

```text
 subo y luego pago:    1 + 2 + 3 + 4  =  10 euros
 pago y luego subo:    0 + 1 + 2 + 3  =   6 euros
```

¿En qué se diferencian? En una sola cosa: el primero cobra la última paga, la de 4, y el segundo no llega a cobrarla. Los demás sumandos son los mismos. Compruébalo con el cubo. La última velocidad es de 4,3 metros por segundo, y un paso dura 0,002 segundos: 4,3 × 0,002 = 0,0086 metros. **Casi nueve milímetros.** Justo la diferencia entre 5,5 y 4,6.

¿Y cuál tiene razón? Con pasos de 0,002 cuesta verlo. He repetido la caída con pasos enormes, de una décima:

![La caída verdadera, en gris, entre dos caídas calculadas a pasos grandes. La que usa la velocidad vieja se queda alta, y la que usa la nueva, baja](imagenes/P1.2_el_orden.png)

En gris, la verdad. Con la velocidad vieja, el cubo se queda alto: cada paso usa una velocidad de hace un rato, demasiado lenta. Con la nueva, cae de más: usa durante todo el paso una velocidad que solo tendrá al final. **Ninguno de los dos acierta. Fallan lo mismo, cada uno por su lado.**

O sea, que MuJoCo también cae de más. Con pasos de dos milésimas son cuatro milímetros en toda la caída, y no le importa a nadie. Pero ahí están. De ellos venía aquel 4,95 que en C1.1 debía haber sido 4,9. En la carta de C1.2 lo verás con dibujos, y sabrás por qué MuJoCo prefiere equivocarse por ese lado.

---

## Parte 5 · Soltarlo en la cabeza

Ya puedes contestar lo que P1.1 contestó mal. ¿Cuánto falta para que toque el suelo?

Hay fórmulas para eso. No las necesitas. Haces lo que haces al cruzar la calle: **lo dejas caer en la imaginación, y miras cuándo llega**.

`cuanto_falta` imagina 1500 pasos, tres segundos enteros. El cubo imaginado atraviesa el suelo y sigue cayendo tan contento, porque en tu simulador no hay suelo. No importa. Tú te fijas en las páginas en las que su centro todavía está por encima de 5 centímetros:

```python
en_el_aire = futuro[:, 1] > 0.05
```

Es una máscara, la cartulina con agujeros de Py0.5a: un sí o un no por página. Con ella pides los tiempos de las páginas que dicen sí, `futuro[en_el_aire, 0]`. Tienes la lista de todos los instantes en que seguía en el aire. ¿Cuál quieres?

*(El «Tu turno 4»: el **último** instante en el aire. Como el tiempo solo crece, el último es también el mayor.)*

| Cuando está a… | En P1.1 creía | Ahora cree | De verdad |
|---|---|---|---|
| 95 cm | 0,92 s | 0,34 s | 0,34 s |
| 80 cm | 0,38 s | 0,24 s | 0,24 s |
| 56 cm | 0,17 s | 0,14 s | 0,14 s |
| 21 cm | 0,04 s | 0,04 s | 0,04 s |

No ha mirado mejor. No tiene más datos. Ve lo mismo que antes, y ha **pensado** mejor.

> **Un simulador sirve para preguntar «¿qué pasaría si…?» sin que pase nada.**

> **Buen sitio para parar.** Hasta aquí, el 9,81 se lo has soplado tú. Lo que viene es quitárselo y que lo encuentre sola.

---

## Parte 6 · Averiguar cuánto tira un mundo

### 6.1 · Un planeta desconocido

`viajar(8)` te lleva a un planeta con una gravedad al azar, entre 3 y 20. Tú no la sabes. La mano, tampoco. Solo se puede hacer una cosa: soltar el cubo y mirar.

Una foto cada 20 milésimas. Veinticuatro fotos. En cada una, la fila donde está el cubo. El traductor de P1.1 las pasa a metros. Y esa lista de 24 alturas es **toda la experiencia** que la mano tiene de ese planeta.

### 6.2 · La zapatería

¿Cómo sacas de ahí la gravedad? Piensa en cómo averiguas tu número de zapato si no lo sabes. Nadie se mide el pie con una fórmula. Te pruebas el 38: aprieta. El 45: bailas dentro. El 41: casi. El 42: este.

La mano se prueba **mundos**:

> «Si aquí la gravedad fuera 5, ¿cómo habría caído?». Lo imagina con su simulador. Lo compara con lo que vio. No se parece. «¿Y si fuera 15?». Tampoco. «¿Y 10?». Mucho mejor.

![A la izquierda, los círculos son lo que vio el ojo, y las líneas, tres mundos imaginados con gravedad 5, 8,6 y 15. Solo el de 8,6 pasa por los círculos. A la derecha, lo que se equivoca cada gravedad: un valle con el fondo en 8,6](imagenes/P1.2_probar_mundos.png)

Los círculos de la izquierda son lo que vio. Las líneas, tres mundos inventados. El de 5 cae con pereza. El de 15 se desploma. Y uno pasa por los círculos.

Hace falta un número que diga cuánto se parece cada uno. Lo tienes desde C0.5: las diferencias, al cuadrado para que las de arriba y las de abajo no se tapen, y la media.

*(El «Tu turno 5» es esa línea. Lo difícil viene hecho, y merece una lectura:)*

```python
pasos = (len(vistas) - 1) * 10
imaginadas = imaginar(vistas[0], 0, gravedad, pasos)[::10, 1]
```

De 24 fotos, 23 huecos. En cada hueco, 10 pasos del simulador. El imaginado tiene 231 páginas, y el ojo solo vio 24, así que hay que quedarse con las mismas: `[::10, 1]` es «una fila de cada diez, y de ella, la columna de las alturas». Ahora sí se pueden restar de una en una.

Fíjate en otra cosa. La función usa `vistas`, y `vistas` no le entra por el paréntesis. La lee de **la pizarra de todos**. Es cómodo y tiene truco: si mañana cambias lo que pone en `vistas`, la función trabajará con lo nuevo sin que la toques. El hito se aprovecha de eso para examinarla en otros planetas.

### 6.3 · Trescientos pares de zapatos

Un bucle prueba de 0 a 30, de décima en décima. Trescientos mundos. Se guarda lo que falla cada uno, se busca el dorsal del menor con `np.argmin`, y ese dorsal señala la gravedad ganadora.

Es la figura de la derecha: un **valle**. Aprende **8,6**. La de verdad era 8,56.

Ha visto caer una cosa **una sola vez**, y ya sabe cuánto tira ese mundo.

En ingeniería a esto se le llama **identificar un modelo**: sabes la forma de la regla y te falta un número. Lo encuentras buscando el que mejor explica lo que has visto. Es una de las palabras más útiles de este oficio, y es una zapatería.

### 6.4 · ¿Cuánto hay que mirar?

He hecho una prueba que no está en el cuaderno. ¿Y si le dejo ver solo el principio de la caída?

| Fotos que ve | El cubo ha bajado… | Aprende |
|---|---|---|
| 3 | 7 milímetros | 9,2 |
| 4 | 1,5 centímetros | 8,1 |
| 6 | 4,4 centímetros | 8,7 |
| 10 | 14 centímetros | **8,6** |
| 24 | 91 centímetros | **8,6** |

Con tres fotos se equivoca. No por torpe. En siete milímetros de caída, un planeta de 8,5 y uno de 10 son iguales a los ojos de alguien que ve de cuatro en cuatro milímetros. Todos los zapatos le entran. Con diez fotos, ya clava.

**Para aprender algo del mundo hay que dejarlo hablar un rato.** Y no basta con mirar mucho: hay que mirar donde las respuestas se separan. Recuérdalo cuando elijas los datos para entrenar a un robot.

### 6.5 · El metro que mide de más

Y otra cosa. He repetido el viaje a cuarenta planetas, afinando la búsqueda hasta las centésimas. Aprende muy bien en todos. Pero siempre sale **un pelín alto**, alrededor de medio por ciento. Cuarenta de cuarenta, por encima. (Con saltos de una décima, como en el cuaderno, el redondeo a veces lo tapa.)

Si fuera mala suerte, unas veces saldría alto y otras bajo. Cuando todos los errores van hacia el mismo lado, hay una causa. La he buscado, y no está en la gravedad ni en el simulador. Está en el **ojo**. Aquel traductor que aprendió en P1.1 con dos ejemplos salió con los milímetros un 0,4 % más largos de lo debido, porque las filas vienen redondeadas. Todo lo que ve caer le parece que cae un poquito más. Con un traductor perfecto, el error se queda en una cuarta parte.

Es un error diminuto, y el hito lo perdona de sobra. Pero la lección es grande: **lo que un robot aprende hoy hereda las manías de lo que aprendió ayer**.

---

## Parte 7 · Imaginar con dos fotos

### 7.1 · Poner la noticia al día

Para imaginar el futuro hacen falta tres cosas:

- **Dónde está.** La última foto.
- **Cuánto tira el mundo.** Lo acaba de aprender.
- **A qué velocidad va ahora.** Y aquí está el problema de P1.1.

Con dos fotos sale la velocidad **media**, que es la que llevaba a mitad de camino. Es un periódico atrasado. Pero, ojo, ahora sabes algo que en P1.1 no sabías: **cuánto cambia la velocidad con el tiempo**. Si te llega una noticia de hace media hora y sabes exactamente lo que ha pasado desde entonces, puedes ponerla al día.

```text
   foto 1 ─────────── mitad ─────────── foto 2 (ahora)
                        │                  │
                 velocidad media     la de ahora: la media,
                                     menos lo que ha tirado la gravedad
                                     durante medio tramo
```

$$\text{velocidad de ahora} = \text{velocidad media} - g \cdot \frac{\text{tiempo}}{2}$$

Léelo: «la media, menos lo que quita la gravedad en la mitad del tiempo».

Pruébalo con el ejemplo del ejercicio. Lanzas algo hacia arriba y a los 2 segundos vuelve a pasar por el mismo sitio. ¿Velocidad media? Cero: ni ha subido ni ha bajado. ¿Está quieto? ¡Qué va! Se te viene encima. A mitad de camino, al cabo de 1 segundo, estaba arriba del todo, parado: ahí la media dice la verdad. Y desde entonces la gravedad ha tirado un segundo más. Con gravedad 10: 0 − 10 × 1 = **−10**. Baja a diez metros por segundo.

*(Es el «Tu turno 6». Una línea.)*

### 7.2 · El futuro

Le lanzan el cubo. La mano mira la foto 0 y la foto 3. Entre las dos han pasado 60 milésimas:

```text
 la media de las dos fotos                      1,28   metros por segundo, hacia arriba
 lo que quita la gravedad en 30 milésimas      −0,26   (8,6 × 0,03)
                                               ─────
 a lo que va ahora                              1,02
```

(El simulador, que lo sabe, dice 0,99.)

Con esos números cierra los ojos y deja correr su simulador. Veinticinco fotos que no existen todavía. Las cruces del principio de la carta son esas. El peor fallo en todo el vuelo es de 5 filas, y el cubo ocupa 27.

¿Tanto importa la corrección? Son 0,26 metros por segundo. Una miseria. Mira:

![El error, foto a foto. Con la velocidad media sin corregir crece sin parar hasta 40 filas. Con la velocidad de ahora se queda en 5](imagenes/P1.2_corregir_o_no.png)

Sin corregir, a la novena foto la cruz ya está fuera del cubo. Y al final, a un cubo y medio de distancia. La cuenta sale en una servilleta: un error de 0,26 metros por segundo, durante medio segundo, son 13 centímetros. **Un error en la velocidad se cobra en cada paso.** Es una paga equivocada, que entra en la hucha todas las semanas.

> **Imaginar bien necesita dos cosas: una buena regla del mundo y un buen punto de partida.**

### 7.3 · ¿Por qué la foto 3, y no la 1?

El cuaderno coge la foto 0 y la 3, y no dice por qué. Podía haber cogido la 0 y la 1, que están más juntas. ¿No habíamos aprendido que las separadas dan noticias viejas?

![El error al adivinar, según la separación entre las dos fotos. Sin corregir crece al separarlas. Con la velocidad corregida, baja](imagenes/P1.2_mas_separadas.png)

En azul, sin corregir: cuanto más separadas, peor. Lo de siempre. En naranja, corrigiendo: cuanto más separadas, **mejor**.

Acuérdate de los dos enemigos del valle. Las fotos juntas sufren el redondeo del ojo. Las separadas, el retraso. Al saber cuánto tira el mundo, **el segundo enemigo ha dejado de existir**. Ya no hay valle: solo cuesta abajo. Puedes separar las fotos cuanto quieras y dejar el redondeo en nada.

Con las fotos 0 y 1, equivocarse en una sola fila son 0,18 metros por segundo, y en medio segundo, 9 centímetros: la cruz se sale del cubo. Con la 0 y la 3, tres veces menos. ¿Y por qué no la 0 y la 8? Sería más exacto todavía. Pero mientras miras, el cubo vuela, y te queda menos futuro para adelantarte. Mirar cuesta tiempo, y el tiempo es justo lo que no sobra.

En C1.1 había que elegir entre un error y otro. Aquí, **saber cómo funciona el mundo te quita un error de encima**. Para eso sirve un modelo.

---

## Parte 8 · Dónde se rompe

### 8.1 · El cubo de corcho

La mano ha aprendido cuánto vale la gravedad. Pero **la forma de la regla**, «la velocidad cambia siempre lo mismo», se la hemos dado nosotros. ¿Y si no fuera verdad?

He hecho un mundo tramposo. Un cubo igual de grande, de corcho blanco, de esos que protegen los televisores en su caja: 20 gramos. Y he llenado el mundo de **aire**, que MuJoCo no pone si no se lo pides. La gravedad, la de casa: 9,81. ¿Qué aprende la mano?

![A la izquierda, la caída con la que aprende: la línea pasa cerca de los círculos, pero no por ellos. A la derecha, el cubo de corcho lanzado hacia arriba: la línea imaginada se separa de lo que pasa](imagenes/P1.2_el_corcho.png)

Aprende **9,2**. Y se queda tan tranquila. El aire frena el corcho, y como en su cabeza no hay sitio para el aire, le echa la culpa a lo único que conoce. Ha encontrado el mejor zapato de una tienda que no tiene su número.

Luego se lo lanzan. Con el cubo de siempre, todas las cruces habían caído dentro. Con el corcho, solo **15 de 23**.

¿Podía haberse dado cuenta? Sí, y esto es lo que quiero que te lleves. Mira el **fondo** del valle, no solo dónde está. Con el cubo normal, el mejor mundo falla unos 2 milímetros, menos de lo que mide una fila. Es lo que se equivoca el ojo: no se puede pedir más. Con el corcho, el mejor mundo falla **9 milímetros**. Más de dos filas. Eso ya no es el ojo.

> **Si el mejor de tus mundos falla más que tu propio ojo, no te falta buscar más: te falta una regla mejor.**

Para muchas cosas nadie sabe la regla: un trapo, una bolsa, un cubo que empujas con tres dedos. En el tema 5.11 la mano aprenderá también **la forma**, con una red. Y tú ya sabrás mirar el fondo del valle.

---

## Parte 9 · Dónde está hoy el aprendizaje

A un simulador que se lleva dentro, para ensayar antes de actuar, se le llama **modelo del mundo**. La mano ya tiene uno, diminuto. Conviene repartir bien el mérito:

| Se lo hemos dado | Lo ha aprendido ella |
|---|---|
| La forma de la regla: la gravedad no cambia | Cuánto vale aquí |
| Cómo se puntúa: el error al cuadrado | Cuál de los 300 mundos se parece al que ve |
| El ojo que encuentra el rojo | El traductor de filas a metros, en P1.1 |

¿Y un bebé? Hay experimentos preciosos en los que a un bebé de pocos meses se le enseña una escena imposible: algo que se queda flotando cuando debería caer. Y se queda mirando más rato. Algo esperaba, así que algo imaginaba. **Cómo** lo hace por dentro no lo sabe nadie con seguridad, y sigue en discusión. Lo que sí sabemos es que no se prueba 300 gravedades en fila.

---

## Parte 10 · El hito

**Tu simulador coincide con MuJoCo, y la mano aprende un mundo nuevo mirándolo.**

Tres planetas que no has visto. En cada uno, con tus funciones `mi_caida`, `desacuerdo` y `velocidad_ahora`:

1. Tu simulador, sabiendo la gravedad, falla menos del 1 % respecto a lo que cae el cubo.
2. La mano aprende la gravedad con una sola caída, con menos del 3 % de error.
3. Con dos fotos de otro lanzamiento, las cruces caen dentro del cubo en 95 de cada 100 fotos, contando los tres planetas.

Al cuaderno le sale 19,1 donde era 19,04; 5,7 donde era 5,72; 8,3 donde era 8,32. Y todas las cruces dentro.

| Línea | Cómo leerla |
|---|---|
| `fallos = fallos + (error >= 1)` | Una pregunta vale 1 si es verdad y 0 si no. Suma un fallo solo si el error es grande |
| `print(…, end=" \| ")` | No saltes de renglón al terminar: lo siguiente va a continuación |
| `continue` | Deja esta vuelta y pasa al planeta siguiente |
| `(abs(…) < 13).sum()` | Cuántas cruces caen a menos de 13 filas del centro: medio cubo |
| `vistas = altura_de(grabar(altura)[1])` | Cambia lo que pone en la pizarra de todos. Desde ahí, `desacuerdo` trabaja con el planeta nuevo |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Los bloques A a G son los de P1.1. Detrás van tu mundo, `primer_mundo`, el traductor `altura_de` y su contrario, `fila_de`, que pasa de metros a filas para poder dibujar las cruces.

| Orden | Qué hace |
|---|---|
| `viajar(semilla)` | Abre el mundo del cubo con una gravedad al azar entre 3 y 20. La misma semilla lleva siempre al mismo planeta: es la baraja numerada |
| `gravedad_secreta()` | La verdad. Solo para corregir |
| `grabar(altura, velocidad, cada)` | Suelta o lanza el cubo, hace una foto cada 10 pasos hasta que toca el suelo, y devuelve las fotos y las filas |
| `imaginar(…)` | Tu `mi_caida`, resuelta |
| `cruz` y `poner_cruces` | Pintan las cruces. Son números cambiados en la tabla de la foto |
| `demostracion()` | La escena del principio: todo el cuaderno, seguido |
| `respuesta_de(funcion, …)` | Llama a tu función con red debajo: si falla, dice cómo |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El cubo imaginado **sube** | El signo. La gravedad quita |
| La diferencia con MuJoCo es de casi un centímetro | Las dos líneas están al revés: pagas y luego subes |
| Todas las filas de la tabla son iguales | Has guardado en cajas nuevas dentro del bucle, y cada vuelta empieza de cero |
| `NameError: name 'aprendida'` | Falta ejecutar el apartado 6 |
| Aprende 0 o 29,9 | `desacuerdo` devuelve siempre lo mismo, o le falta el cuadrado |
| Las cruces se van alejando | `velocidad_ahora` no corrige, o corrige al revés |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Aceleración | Cuánto cambia la velocidad en cada segundo. La subida de la paga |
| Gravedad, $g$ | La aceleración de lo que cae. En casa, 9,81 m/s² |
| Integrar | Subir de piso: de la aceleración a la velocidad, y de ella a la posición |
| Identificar un modelo | Probarse mundos hasta dar con el número que explica lo visto |
| Modelo del mundo | Un simulador que se lleva dentro, para ensayar antes de actuar |

El bucle vuelve en los temas 1.3, 1.4 y 1.5, con otras fuerzas. Buscar el número que mejor explica lo visto, en el 3.2, el 3.3 y el 3.9. Poner al día una medida atrasada, en el 4.2. E imaginar antes de actuar, en el 5.11 y el 8.3.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y dibujar el futuro | Recuadro y Parte 1 |
| 3. La velocidad también cambia | Parte 2 |
| 4. Tu simulador | Partes 3 y 4 |
| 5. ¿Cuánto falta? | Parte 5 |
| 6. Aprender cuánto tira un mundo | Parte 6 |
| 7. Imaginar con dos fotos | Parte 7 |
| 8. Dónde está el aprendizaje | Partes 8 y 9 |
| 9. Hito 1.2 | Parte 10 |
| 10 a 12. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Unas dos horas y cuarto. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: una mano que mira dos fotos, cierra los ojos y pone cruces en el aire. Y un cubo que llega después y las va pisando, como quien camina por unas piedras que alguien dejó en el río.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C1.2 te cuento qué has hecho en realidad al sumar pagas: se llama **integral**, se escribe con una ese larguísima, y tu casa tiene en la entrada una máquina que lleva años haciéndolas sin que nadie se lo agradezca. Si algo de hoy no te ha quedado firme, que sea lo que sea menos la Parte 2. Coge monedas de verdad y juega cuatro semanas conmigo: sube la paga, y a la hucha.
