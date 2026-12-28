# Carta del cuaderno P2.1

## El cuadro de la luz

*Para leer antes de abrir `P2.1_el_mapa_del_cuerpo.ipynb`. Es la primera carta de la etapa 2.*

---

Querido nieto:

Cuando compramos la casa vieja, en la entrada había un cuadro con dieciséis interruptores y **ni una sola etiqueta**. El dueño anterior se había llevado el secreto. ¿Cuál era el de la cocina? ¿Y el del cuarto del fondo?

Podía haber levantado las paredes para seguir los cables. Hice otra cosa. Encendí todas las luces, bajé el primer interruptor, y me di una vuelta por la casa a ver **qué se había apagado**. Lo apunté. Lo subí, bajé el segundo, y otra vuelta. Una tarde entera de paseos. Al final tenía el mapa de la casa, y no había tocado un ladrillo.

Tu mano está hoy igual. Tiene dieciséis cables y ninguna etiqueta. Sabe tirar de ellos, pero no sabe qué hay al final de cada uno. Hoy va a hacer lo que hice yo: **mover uno, y mirar qué cambia**.

Y tú harás el mapa por el otro lado, leyendo los planos. Los dos mapas tienen que salir iguales.

Una hora de lectura, con la parada al final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P1.4:** `hinge` es una bisagra, y su `axis`, la línea alrededor de la que gira. `np.hypot(a, b)` es la distancia en línea recta.
>
> **De C1.4:** el camino que hace la punta es su distancia a la bisagra por el ángulo, en radianes.
>
> **De P0.2:** la mano reconocía una postura comparándola con las que tenía guardadas, y quedándose con la que menos se diferenciaba.
>
> **De Py0.3:** el `while`, «mientras»; y la cinta con inspector, `[p for p in PIEZAS if …]`.

---

## Parte 1 · El muro

El cuaderno empieza con dieciséis vídeos. En cada uno se mueve **una sola** articulación. En los tres dedos largos se repite el mismo reparto:

![El índice movido por cada una de sus cuatro bisagras. El nudillo levanta el dedo entero, el lado lo aparta, el medio dobla desde la mitad y la punta solo dobla el final](imagenes/P2.1_cuatro_bisagras.png)

- **Nudillo**: dobla el dedo entero desde la palma.
- **Lado**: lo abre y lo cierra, como cuando separas los dedos.
- **Medio**: dobla desde la mitad.
- **Punta**: dobla solo el final.

El pulgar va por libre, como el tuyo. La **base** y el **giro** lo pasean por la palma; el **nudillo** y la **punta** lo doblan.

Mira otra vez las cuatro fotos pensando en otra cosa. El nudillo **arrastra** todo el dedo. La punta, su último trocito. No es casualidad: es cómo está montada.

Tú, si cierras los ojos y alguien te toca un dedo, sabes cuál es. Llevas dentro un mapa de tu cuerpo. Nadie nace con él terminado.

> **¿Cómo se hace una mano su propio mapa, si nadie le ha puesto etiquetas?**

---

## Parte 2 · Quién cuelga de quién

### 2.1 · Un árbol

La mano son diecisiete piezas: una **palma** y cuatro dedos de cuatro. Van numeradas desde la palma hacia la yema:

![La mano con cada dedo de un color y un número sobre cada pieza, del 1, pegado a la palma, al 4, la yema](imagenes/P2.1_las_piezas.png)

(A la pieza 2 del anular no se le ve el número: la tapan las vecinas. Un ojo también tiene que acostumbrarse a eso.)

¿Te acuerdas del XML, de las cajas dentro de cajas? Aquí cada pieza va escrita **dentro** de la que la sujeta:

```text
palma
├── índice 1 ── índice 2 ── índice 3 ── índice 4   (yema)
├── corazón 1 ── corazón 2 ── corazón 3 ── corazón 4
├── anular 1 ── anular 2 ── anular 3 ── anular 4
└── pulgar 1 ── pulgar 2 ── pulgar 3 ── pulgar 4
```

A la que sujeta a otra se la llama su **padre**. Y a esta manera de colgar unas de otras, sin que ninguna tenga dos padres, un **árbol**. Es un árbol genealógico en el que cada hijo ha salido de un solo tronco.

El taller lo ha apuntado todo en un diccionario: `PADRE["índice 3"]` contesta `índice 2`.

### 2.2 · Preguntando se llega a la palma

Estás en una aldea y no conoces a nadie. Quieres llegar a la casa del abuelo de todos. Paras al primero: «¿quién es tu padre?». Vas a verlo: «¿y el tuyo?». Y así, puerta a puerta. No necesitas un plano. Te basta con que cada uno sepa **una** cosa: quién va delante.

*(El «Tu turno 1» es escribir ese paseo. El `while` ya está: **mientras** no hayas llegado a la palma. Falta la línea que cambia de casa: `pieza` pasa a ser el padre de `pieza`. Está en el diccionario, entre corchetes.)*

En esa celda hay además `len(recorrido) < 20`. Es el temporizador de la cocina: si algo va mal, el bucle se para igual.

De la yema del pulgar a la palma, cinco nombres. Es lo que hace MuJoCo cada vez que necesita saber dónde está una yema: recorrer el camino entero. En el 3.6 lo harás tú, sumando giros por el camino.

### 2.3 · A quién arrastras

Mueves una rama. ¿Qué hojas se mueven? Todas las que cuelgan de ella. ¿Y cómo sé si una hoja cuelga de esta rama sin mirar el árbol?

Dándole la vuelta a la pregunta. Le digo a la hoja: «ve hacia el tronco». Si en su camino **pasa por esta rama**, cuelga de ella. Si no, no.

*(El «Tu turno 2» es la lista de las piezas que se mueven con una. Una cinta con inspector: pasan todas las piezas, y el inspector pregunta si `pieza` **está en** el camino de esa. Ojo con el orden: si te salen las de arriba en vez de las de abajo, has hecho la pregunta al revés.)*

> **Un robot es un árbol. Al girar una bisagra se mueve su pieza y todo lo que cuelga de ella.**

De ahí salen dos cosas que verás en cualquier fábrica. Un error pequeño en la base se nota muchísimo en la punta, porque lo arrastra todo. Y los motores de la base son siempre los más grandes: cargan con todos los demás.

---

## Parte 3 · Dieciséis números

Cada bisagra se describe con **un** número: su ángulo. Dieciséis bisagras, dieciséis números. Con ellos, y nada más, queda dicho dónde está hasta el último tornillo de la mano.

Es para pararse un momento. Miles de puntos, cada uno con su sitio en el espacio. Y caben en un renglón.

A cada número que puedes cambiar por separado se le llama **grado de libertad**. Esta mano tiene 16. La tuya, contando la muñeca, unos 27.

*(El «Tu turno 3» te enseña tres fotos: en gris, la postura de antes; en color, la de después. Se ha movido una sola articulación. ¿Cuál? Fíjate primero en **qué yema** ha cambiado, por el color, y luego en **cuánto y hacia dónde**. Guarda esas dos pistas: son justo las que va a usar la mano.)*

---

## Parte 4 · Un respiro

Un árbol, y dieciséis números.

> **Buen sitio para parar.** Hasta aquí has leído los planos. Ahora hay que olvidarlos: la mano no los tiene.

---

## Parte 5 · Tirar de un cable y mirar

### 5.1 · Una firma

Olvida el árbol y los nombres. La mano solo tiene dieciséis cables, del 0 al 15, y un ojo.

`firma(motor)` es mi paseo por la casa. Pone la mano en una postura relajada, hace una foto, mueve **ese** motor 15 grados, hace otra, y apunta cuánto ha saltado cada yema:

```text
 el motor 0                              el motor 13
 [[-14 -39]   índice                     [[  0   0]
  [  0   0]   corazón                     [  0   0]
  [  0   0]   anular                      [  0   0]
  [  0   0]]  pulgar                      [  3 -12]]
              columna, fila
```

Al tirar del 0, la yema del índice salta 14 columnas a la izquierda y 39 filas hacia arriba. Las demás, ni se enteran. Al tirar del 13, solo se mueve la del pulgar.

Cada motor deja en la foto un dibujo suyo. Una **firma**. La mano hace las dieciséis:

![Una lupa sobre cada una de las cuatro yemas, con cuatro flechas que muestran hacia dónde la lleva cada motor](imagenes/P2.1_dieciseis_firmas.png)

Los nombres se los he puesto yo, para que nos entendamos. Ella solo tiene las flechas.

La tabla de todas las firmas tiene forma `(16, 4, 2)`: dieciséis motores, cuatro yemas, dos números. Es el álbum de Py0.5a, dieciséis páginas con cuatro renglones cada una.

### 5.2 · Cuántos dedos tengo

Cada motor mueve **mucho** una yema, y las otras nada. Con eso basta para saber de qué dedo es.

*(El «Tu turno 4»: `distancias` tiene cuatro números, lo que se ha movido cada yema en línea recta. Falta decir **cuál** es la mayor. El dorsal, no el tiempo: `argmax`.)*

| Yema | Motores que la mueven | La mueven… (píxeles) |
|---|---|---|
| Índice | 0, 1, 2, 3 | 41, 17, 21, 9 |
| Corazón | 4, 5, 6, 7 | 39, 15, 21, 9 |
| Anular | 8, 9, 10, 11 | 38, 16, 21, 10 |
| Pulgar | 12, 13, 14, 15 | 35, 12, 23, 12 |

**La mano acaba de descubrir que tiene cuatro dedos, con cuatro motores cada uno.** Nadie se lo ha dicho. Es el mismo mapa que has leído tú en los planos.

### 5.3 · Un regalo dentro de la tabla

Mira los que doblan el índice: 41, 21 y 9. Todos han girado lo mismo, 15 grados. ¿Por qué uno lanza la yema tan lejos y otro casi nada?

Lo sabes desde C1.4: **camino = largo × ángulo**. Con el mismo ángulo, el camino solo depende de lo lejos que está la bisagra. Se lo he preguntado al simulador:

| Bisagra | Hasta la yema hay… | Camino con 15 grados | En la foto |
|---|---|---|---|
| Nudillo | 114 mm | 30 mm | 41 píxeles |
| Medio | 68 mm | 18 mm | 21 píxeles |
| Punta | 34 mm | 9 mm | 9 píxeles |

Van de la mano. (No clavados: el ojo mira en diagonal, y no ve igual un movimiento hacia él que uno de lado.)

O sea, que en esas flechas la mano tiene también, sin saberlo, **cómo de largas son sus falanges**. Mover y mirar da para mucho.

### 5.4 · ¿Quién ha sido?

Última prueba. Alguien mueve un motor en secreto. La mano ve el salto en la foto y tiene que decir cuál ha sido. Tiene sus dieciséis firmas guardadas, como un banco guarda la tuya. Busca la que más se parece.

*(El «Tu turno 5» son dos líneas. Primera: cuánto se diferencian lo que ha visto y una firma. Restar las dos tablas, **quitar los signos** y sumarlo todo. Si no quitas los signos, un +5 y un −5 se tapan y parecería que no hay diferencia. Segunda: en qué **posición** de la lista está la menor. `.index(min(…))`.)*

Con 48 movimientos nuevos, y la mano en posturas algo cambiadas, acierta **los 48**. Dieciséis experiencias le han bastado.

En los robots de verdad se hace esto al encenderlos, para saber si alguien ha cambiado dos cables de sitio. Pasa más de lo que nadie reconoce.

---

## Parte 6 · Dónde se rompe

### 6.1 · Dos firmas iguales

Se lo hemos puesto fácil: los gestos secretos eran casi del mismo tamaño que los practicados. ¿Y si pueden ser de cualquier tamaño, entre 4 y 28 grados? Entonces acierta **38 de 48**. Y mira cómo falla: *corazón punta → dice corazón medio. Pulgar nudillo → dice pulgar punta.* **Nunca se equivoca de dedo.** Se lía dentro del mismo.

Aquí están todos los saltos de la yema del corazón, cada punto un gesto:

![Los saltos de la yema del corazón según el motor. Los del lado van hacia la derecha, aparte. Los del nudillo, el medio y la punta van en la misma dirección y se mezclan](imagenes/P2.1_gestos_que_se_confunden.png)

El lado va por su cuenta, a la derecha: ese no se confunde nunca. Pero el nudillo, el medio y la punta llevan la yema **casi en la misma dirección**. Un gesto pequeño del nudillo cae encima de uno grande de la punta. Es como distinguir a dos hermanos por la sombra.

Al ver esto, yo desconfié de la manera de comparar. ¿Y si restar tablas no es buena idea cuando el tamaño cambia? He probado otra regla, que no mira el tamaño y solo compara la **dirección** del salto. ¿Resultado? **38 de 48.** Los mismos.

Eso es una respuesta muy valiosa. Cuando dos maneras distintas de mirar se atascan en el mismo sitio, el problema no está en cómo miras. **Está en lo que miras.** En la foto de la yema, esos dos gestos son el mismo. Harían falta los demás trozos del dedo, o sentir los motores. Es el tren del andén, en otra estación.

### 6.2 · Un mapa con fecha

Segunda prueba mía. Las firmas se hicieron en la postura relajada. ¿Siguen valiendo si la mano está en otra?

| La mano está cambiada hasta… | Acierta |
|---|---|
| 5 grados en cada motor | 96 de 96 |
| 15 grados | 91 |
| 30 grados | 69 |

Con la mano muy distinta, el mapa envejece. Lógico: si el dedo ya está doblado, el mismo tirón manda la yema hacia otro lado. Es el barrio de C0.5: la firma dice la verdad **cerca de donde se hizo**.

Ni siquiera el mapa de tu propio cuerpo es para siempre y para todas partes. Hay que ir rehaciéndolo. En el tema 3.7 verás que esta tabla de firmas tiene un nombre muy famoso, **jacobiano**, y que los robots la recalculan a cada paso, precisamente por esto.

> **La mano descubre su cuerpo moviendo una cosa cada vez y mirando qué cambia.**

---

## Parte 7 · Dónde está hoy el aprendizaje

Aprender el cuerpo ha costado dieciséis movimientos. Tan barato porque ha hecho **una sola cosa cada vez**. Imagina que hubiera tirado de los dieciséis cables juntos. Lo he hecho: saltan las cuatro yemas a la vez, cada una para un lado, y no hay manera de saber quién es responsable de qué. Es bajar todos los interruptores de golpe y salir a pasear a oscuras.

Es la regla de oro de cualquier experimento, y te servirá con las redes: **cambia una cosa, y mira qué pasa**. En el 3.10 abrirás una red y la estudiarás así, apagando sus neuronas de una en una.

Y hay un detalle que se volverá importante. La mano ha dado por hecho que lo que se mueve en la foto es **suyo**. ¿Y si en la foto hubiera dos manos? Es el tema 3.1.

**¿Y un bebé?** Los de pocos meses se pasan ratos larguísimos mirándose las manos mientras las mueven, y parece que hacen algo así. Pero no pueden mover un músculo cada vez: al principio lo mueven casi todo junto, y separar un dedo de otro les cuesta más de un año. Son yo delante del cuadro de la luz, si los interruptores estuvieran pegados entre sí. Además, nadie les ha pintado las yemas de colores.

---

## Parte 8 · El hito

**Se mueve y se nombra cada una de las 16 articulaciones: tú con el árbol, y la mano con la vista.**

1. Tu árbol tiene que saber qué piezas arrastra **cada una** de las 16. Se comprueba moviéndolas en el simulador.
2. La mano vuelve a aprender sus firmas desde cero y reparte los 16 motores en cuatro dedos.
3. Nombra 32 movimientos nuevos, y acierta **30 como poco**.

| Línea | Cómo leerla |
|---|---|
| `datos.xmat` | Cómo está girada cada pieza. Aquí solo interesa si ha cambiado; lo de dentro es del 3.6 |
| `antes = datos.xmat.copy()` | Una fotocopia. Sin `.copy()`, `antes` sería otro papelito pegado al mismo mueble, y cambiaría a la vez |
| `movidas = […]` | Los nombres de las piezas que se han girado |

---

## Parte 9 · Por dentro: lo nuevo del taller

De consulta. Los bloques A a G son los de la etapa 0, con los 16 motores, y las piezas de la etapa 1.

| Orden | Qué hace |
|---|---|
| `PIEZAS`, `PADRE`, `MUEVE` | Las 17 piezas, de quién cuelga cada una y cuál mueve cada articulación. El árbol se lee del propio modelo |
| `RELAJADA` | Una postura con los dedos medio doblados, en la que se ven las cuatro yemas |
| `ponerse(postura)` | Empieza de cero, va a la postura y espera seis décimas a que se quede quieta |
| `ver_yemas()` | Las cuatro yemas en una tabla de 4 × 2 |
| `firma(motor, grados, postura)` | Foto, tirón, foto y resta. Si no ve una yema, cuenta como que no se ha movido |
| `mapa_de_piezas()` | Pinta cada pieza y hace además una foto especial, de **segmentación**, en la que cada píxel dice de qué pieza es. Con ella coloca los números |
| `una_a_una()`, `antes_y_despues(…)` | Los vídeos y las fotos misteriosas: 45 % de la de antes, en gris, y 55 % de la de después |
| `casos_nuevos(…)` | Movimientos secretos, con la postura algo cambiada |

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| `KeyError: 'palma'` | Has preguntado por el padre de la palma, que no tiene. El bucle debe parar al llegar |
| `camino` repite la misma pieza | No cambias de casa: falta guardar el padre en `pieza` |
| `arrastra` devuelve las de arriba | La pregunta va al revés: ¿está `pieza` en el camino de `p`? |
| `quien_ha_sido` devuelve un número enorme | Es la diferencia, y se pedía su **posición** |
| Falla mucho y todo parece bien | ¿Has quitado los signos **antes** de sumar? |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Pieza, o cuerpo | Cada trozo rígido de un robot |
| Padre y árbol | De quién cuelga, y la familia entera |
| Grado de libertad | Un número que puedes cambiar por separado |
| Firma | Lo que cambia en la foto al tirar de un cable |
| Esquema corporal | El mapa que un cerebro tiene de su propio cuerpo |

El árbol vuelve en el 3.6. Los nombres de los motores, en todo el curso. Lo de mover una cosa y mirar, en el 2.5 y el 3.10. Y la tabla de firmas, en el 3.7, vestida de gala.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y una a una | Recuadro y Parte 1 |
| 3. Quién cuelga de quién | Parte 2 |
| 4. Dieciséis números | Partes 3 y 4 |
| 5. El mapa, sin que nadie se lo cuente | Partes 5 y 6 |
| 6. Dónde está el aprendizaje | Parte 7 |
| 7. Hito 2.1 | Parte 8 |
| 8 a 10. Por dentro, problemas y palabras | Partes 9, 10 y 11 |

Unas dos horas. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: una casa a oscuras, un hombre delante de un cuadro sin etiquetas, y una libreta. Baja uno. Se da una vuelta. Apunta: «el tercero es la cocina».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C2.1 vamos a cargar un sofá entre dos. «¡A la izquierda!», dice uno. «¿A la tuya o a la mía?», dice el otro. De esa pregunta tan tonta salen la mitad de las averías de un robot. Si hoy te has liado con la función `arrastra`, haz el paseo con el dedo sobre el dibujo del árbol, de la hoja al tronco. Con dos hojas basta.
