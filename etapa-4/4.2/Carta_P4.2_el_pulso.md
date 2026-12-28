# Carta del cuaderno P4.2

## La casa que cruje de noche

*Para leer antes de abrir `P4.2_el_pulso.ipynb`. Va después de la carta de C4.1.*

---

Querido nieto:

La primera noche que tu abuela y yo dormimos en esta casa, no dormimos. Crujía una viga, y me sentaba en la cama. Goteaba un canalón, y tu abuela me daba un codazo: «¿Has oído?». La nevera arrancó a las tres y casi salgo a la calle en pijama.

Al mes, la casa crujía igual. Las mismas vigas, el mismo canalón, la misma nevera. Y dormíamos como piedras.

Pero una madrugada tu madre, que tenía dos años, tosió en el cuarto del fondo. Una tos. Mucho más floja que la nevera. Y tu abuela estaba de pie antes de que yo abriera un ojo.

¿Te das cuenta de lo raro que es eso? No se había vuelto sorda. Oía **mejor** que la primera noche. Había aprendido cómo suena la casa cuando no pasa nada. Y por eso, lo que no era la casa, la despertaba.

A la piel de nuestra mano le pasa hoy lo de la primera noche. Le vamos a enseñar a dormir.

La carta se lee en hora y cuarto. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P2.5:** la desviación típica. Cuánto se apartan los datos de su media, por lo general.
>
> **De C2.5:** la media de 25 medidas tiembla 5 veces menos. La raíz de 25.
>
> **De C1.5 y C2.3:** un dedo que frena con noticias viejas no se para nunca. El retraso es un freno al revés.
>
> **De P3.9:** la sorpresa es lo que llega menos lo que esperabas.

---

## Parte 1 · El muro

La piel de P4.1 era un regalo del simulador: si encima había 70 gramos, decía 70. Y otra vez 70. Una de verdad dice 70, 63, 78, 71, 59. Y no ha pasado nada. Nadie ha tocado la bandeja. Los cables recogen zumbidos, los circuitos se calientan, la goma se asienta. A eso, a lo que cambia en la lectura **sin que cambie el mundo**, se le llama **ruido**.

Vamos a ponerle a la nuestra un ruido de unos 8 gramos. La lee cien veces por segundo. Y mientras, alguien va cambiando de golpe lo que hay en la bandeja: 30 gramos, 120, 60, 145… Diez pesos en seis segundos. O sea, **nueve cambios**.

![Una línea gris que tiembla sin parar alrededor de una línea a rayas con cuatro escalones](imagenes/P4.2_lo_que_llega_por_el_cable.png)

Tú ves los escalones enseguida, porque te he pintado la línea de rayas y porque ves los tres segundos enteros de un vistazo. La mano no. La mano va por dentro del dibujo, de izquierda a derecha, y en cada instante solo tiene **un número nuevo**.

Le ponemos una regla sencilla: si dos lecturas seguidas se llevan más de 15 gramos, grita «¡ha cambiado algo!».

Ha gritado **125 veces**. Había nueve motivos.

Una mano así suelta el vaso cada dos por tres. Es la primera noche en la casa.

> **¿Cómo se distingue un temblor de una noticia, si las dos cosas llegan por el mismo cable?**

---

## Parte 2 · Conocer tu propio temblor

¿Qué hicimos nosotros durante aquel mes? Nada. Estar tumbados, a oscuras, y escuchar.

Pues eso. La mano se queda quieta dos segundos, nadie toca nada, y apunta sus 200 lecturas. **Todo** lo que cambie ahí dentro es culpa suya. El mundo no se ha movido.

¿Y cómo se resume en un número lo que se mueven 200 lecturas? Con la desviación típica. Una cuenta pequeña, para refrescarla. Dos lecturas, 10 y 14:

```text
     la media                        12
     se apartan de ella              −2   y   +2
     al cuadrado                      4   y    4
     la media de eso                  4
     la raíz                          2      ← tiembla 2 gramos
```

*(El «Tu turno 1» es una palabra que ya conoces de P2.5, pegada a `quieta` con un punto.)*

Le salen **8,1 gramos**. Yo le había puesto 8, y no se lo he dicho a nadie. Lo ha medido ella sola, estándose quieta.

Guárdate ese número. En el cuaderno se llama `TEMBLOR`, y todo lo que viene después se apoya en él.

---

## Parte 3 · Juntar unas cuantas

### 3.1 · La media de las últimas

El temblor tiene una debilidad: no se pone de acuerdo consigo mismo. Una vez tira hacia arriba y otra hacia abajo. Si juntas varias lecturas, unas tapan a otras.

Pues que la mano no se crea la última. Que haga la media de las **n** últimas. Con la siguiente lectura, entra una nueva y sale la más vieja. Como la ventana del tren: siempre ves el mismo trozo de paisaje, pero va corriendo. Se llama **media móvil**.

A mano, con las lecturas 0, 4, 8, 0, y juntando de dos en dos:

```text
     lectura 0     solo hay una        0                  →  0
     lectura 1     0 y 4               (0 + 4) / 2        →  2
     lectura 2     4 y 8               (4 + 8) / 2        →  6
     lectura 3     8 y 0               (8 + 0) / 2        →  4
```

La primera es especial: todavía no hay dos. De eso se encarga este trozo tan feo:

```python
lecturas[max(0, i - n + 1):i + 1]
```

Léelo despacio, de derecha a izquierda. Acaba en `i + 1`, porque el final de una rebanada **no** entra, y queremos que la `i` sí. Empieza `n − 1` puestos antes de la `i`. Y si eso da un número negativo, porque estamos al principio, el `max` lo deja en 0. Con `i = 3` y `n = 2`: `lecturas[2:4]`. La 2 y la 3. Con `i = 0`: `lecturas[0:1]`. La que hay.

*(El «Tu turno 2» es sacar la media de ese trozo y apuntarla. El trozo ya te lo dan hecho.)*

### 3.2 · Lo que cuesta

Funciona. Y mira la columna de la derecha:

| Junta las últimas… | Tiembla… | Se entera… |
|---|---|---|
| 1 | igual | al momento |
| 4 | 2,1 veces menos | 17 milésimas tarde |
| 9 | 3,1 | 40 |
| 16 | 4,0 | 72 |
| 36 | 2,9 | **172** |

La de en medio es la raíz de siempre: 4 lecturas, la mitad; 9, la tercera parte; 16, la cuarta. Si ya sabías la raíz de 25, te sabías esta tabla.

(¿Y la de 36? Tendría que ser 6, y sale 2,9. No es que tiemble. Es que es tan lenta que, cuando toca medirla, **todavía está subiendo**. Lo que se cuenta como temblor es que no ha llegado.)

![La verdad a rayas, con dos medias. La azul, de cuatro lecturas, tiembla y llega pronto. La naranja, de treinta y seis, es una cuesta lisa que tarda más de tres décimas en llegar a cada escalón](imagenes/P4.2_tranquila_o_rapida.png)

La naranja es lisa como un plato. Y cada escalón lo cuenta tarde y en cuesta. Normal: cuando el peso acaba de cambiar, en su media hay una lectura nueva y 35 del mundo de antes. Va cambiando de idea a medida que las viejas se marchan.

---

## Parte 4 · El trato injusto

O tranquila y lenta. O rápida y nerviosa. Puedes escoger el sitio, pero no puedes tener las dos cosas.

> **Todo filtro cambia temblor por retraso.** (*Filtro* es cualquier cosa que separe el ruido de la noticia. Como el del café: deja pasar lo que quieres y se queda con los posos.)

Y en un robot el retraso no es una molestia. Ya viste lo que hace un dedo que frena con noticias viejas.

Pero fíjate en una palabra que se nos ha escapado. Es un trato sin salida **si la mano hace siempre lo mismo**. Tu abuela no hacía siempre lo mismo.

> **Buen sitio para parar.** El ruido es lo que cambia sin que cambie el mundo. Se mide estándose quieto. Se quita juntando lecturas, y se paga en retraso.
>
> Lo que viene es el camino de salida. Tiene tres escalones pequeños, y ninguno es difícil por separado.

---

## Parte 5 · Tener una opinión

### 5.1 · Corregirse un poco

Primer escalón. Otra manera de hacer lo mismo, sin guardar ninguna lista.

La mano tiene una **opinión**: «creo que esto pesa 100 gramos». Llega una lectura: 110. La diferencia, 10, es la **sorpresa**. ¿Qué hace?

- Creérselo entero, y decir 110. Entonces tiembla como la piel.
- No hacer caso, y seguir en 100. Entonces no se entera de nada, jamás.
- Moverse **un poco** hacia la lectura.

¿Cuánto es un poco? Una fracción de la sorpresa. La llamamos `k`. Si `k` es 0,2, se cree la quinta parte:

```text
     opinión nueva   =   opinión   +   k   ×   (lectura − opinión)
                          100      +  0,2  ×   (  110   −   100  )
                          100      +  0,2  ×          10
                          100      +          2                       =   102
```

En los libros la llaman **ganancia**. En casa la llamaríamos credulidad. Con `k = 1` se lo cree todo. Con `k = 0`, es una mula.

*(El «Tu turno 3» es la primera línea del recuadro, letra por letra.)*

### 5.2 · El mismo trato, con otra ropa

| `k` | Tiembla… | Se entera… |
|---|---|---|
| 0,5 | 1,7 veces menos | 7 milésimas tarde |
| 0,2 | 3,0 | 28 |
| 0,1 | 4,0 | 59 |
| 0,05 | 1,1 | 121 |

No hemos ganado nada. (La última vuelve a ser de las que no llegan.) Un poco de temblor por un poco de retraso, como antes.

Pero sí ha cambiado algo. Antes había una lista de 36 números. Ahora hay **un solo mando**. Y a un mando se le puede dar la vuelta mientras la cosa está en marcha.

¿Y si `k` no fuera siempre la misma?

---

## Parte 6 · Saber cuánto te fías de ti

### 6.1 · La estación

Segundo escalón. Llegas a una ciudad en la que no has estado nunca, y le preguntas a alguien dónde está la estación. «Por ahí.» Y vas por ahí. Te lo has creído **entero**.

Un mes después, viviendo allí, otro te dice que está al otro lado del río. Y tú: «Se habrá confundido». Ni te mueves.

¿Qué ha cambiado? La segunda persona no es peor que la primera. Lo que ha cambiado eres tú. El primer día no sabías nada. Ahora sabes, y **sabes que sabes**.

Así que la mano va a llevar en la cabeza **dos** números, no uno:

- su **opinión**: «creo que son 70 gramos»;
- su **duda**: «y me puedo equivocar en unos 3».

Los dos en gramos. Y cada vez que llegue una lectura, comparará dos cosas: lo que duda de sí misma, y lo que tiembla su piel.

### 6.2 · La cuenta

$$k = \frac{\text{duda}^2}{\text{duda}^2 + \text{temblor}^2}$$

Se lee: *«mi duda al cuadrado, entre la suma de los dos cuadrados»*. O sea: **de toda la inseguridad que hay aquí, ¿qué parte es mía?** Esa es la parte de la sorpresa que me creo.

Con una duda de 3 y un temblor de 4:

```text
     3²  =  9          4²  =  16          9 / (9 + 16)  =  9 / 25  =  0,36
```

Zarandéala, como hacíamos con las fórmulas. Si mi duda es enorme, arriba y abajo hay casi lo mismo, y `k` se acerca a 1: *«cuéntame, que no sé nada»*. Si mi duda es casi cero, `k` es casi cero: *«ya, ya»*. Si dudo igual que tiembla la piel, 1/2: ni tú ni yo. Se porta bien por las tres puntas.

(¿Por qué cuadrados, y no los números tal cual? Hoy me tienes que fiar esa. En la carta de C4.2 la sacamos desde cero, y sale con una cuesta de las tuyas.)

*(El «Tu turno 4» es escribirla. En Python, «al cuadrado» son dos asteriscos y un 2, y los paréntesis de abajo hacen falta.)*

### 6.3 · Ocho lecturas, de no saber nada a saber algo

La mano empieza con una opinión inventada, 0 gramos, y una duda de **1.000**. O sea: *no tengo ni idea, y lo sé*. Y va escuchando las primeras lecturas de cuando estaba quieta. De verdad hay 70.

| Lectura | Nota | Se fía un… | Opina | Con una duda de |
|---|---|---|---|---|
| 1 | 60,7 | 100 % | 60,7 | 8,1 |
| 2 | 59,0 | 50 % | 59,9 | 5,7 |
| 3 | 68,1 | 33 % | 62,6 | 4,7 |
| 4 | 88,2 | 25 % | 69,0 | 4,0 |
| 5 | 72,2 | 20 % | 69,6 | 3,6 |
| 6 | 76,1 | 17 % | 70,7 | 3,3 |
| 7 | 71,7 | 14 % | 70,8 | 3,1 |
| 8 | 76,2 | 12 % | 71,5 | 2,9 |

Mira la columna del medio. Entera. La mitad. Un tercio. Un cuarto. Un quinto…

¿Reconoces a quién hace eso? Se lo cree todo de la primera. Con la segunda, mitad y mitad. Con la tercera, le da un tercio, y dos tercios a lo que ya llevaba de las otras dos. **Está haciendo la media de todas.** Comprueba la segunda: la media de 60,7 y 59,0 es 59,85.

Nadie le ha pedido una media. No hay una lista, ni una división entre `n`. Ha salido sola, de comparar dudas.

Y mira la última columna, que es la bonita: la duda **baja** con cada lectura. Después de cuatro, 4,0: la mitad que con una. La raíz, otra vez. Sabe lo que opina, y sabe lo que vale su opinión.

### 6.4 · Y la duda también sube

Si solo bajara, al cabo de un rato la mano estaría segurísima, y no escucharía a nadie nunca más. Una mula con mucha experiencia. Por eso, en cada instante que pasa, la duda **sube** un poquito: puede que el mundo haya cambiado y yo no me haya enterado. En el código es `cambia=0.4`, cuatro décimas de gramo por lectura.

Cada lectura la baja. El tiempo la sube. Es como el hambre: comes, y al rato vuelve.

---

## Parte 7 · La sorpresa

### 7.1 · ¿Temblor, o tos?

Tercer escalón, y el último. La mano lleva un rato tranquila. Opina 30, con poca duda. Y de pronto llega un 121.

Hay dos explicaciones. Que su piel haya temblado 91 gramos de golpe, cuando lo suyo son 8. O que **haya pasado algo**. Tu abuela no tenía ninguna duda de cuál era.

¿Dónde se pone la raya? Lo normal es que la sorpresa ande por aquí:

$$\sqrt{\text{duda}^2 + \text{temblor}^2}$$

Lo que dudo yo y lo que tiembla la piel, juntos. Con 3 y 4, la raíz de 25, que es **5**. (Es Pitágoras. No te extrañes: aparece en todas partes.) Y la raya, a **cuatro veces** eso: 20.

| Sorpresa | ¿Pasa de 20? | Dice |
|---|---|---|
| 19 | No | Temblor |
| −21 | Sí, sin mirar el signo | **Algo ha pasado** |

Que no se te escape la segunda. Quitar peso es tanta noticia como ponerlo. Sin el valor absoluto, la mano sería sorda a la mitad del mundo.

*(El «Tu turno 5» es esa comparación en una línea. Lleva `abs`, lleva `limite`, y el corrector te prueba justo con 19 y con −21.)*

¿Y qué hace cuando salta? No corrige un poco. Hace algo mucho más valiente: **olvida lo que sabía**. Vuelve a poner la duda en 1.000. Y con esa duda, la lectura siguiente se la cree entera, como el primer día en la ciudad.

### 7.2 · Por qué cuatro, y no dos ni ocho

El cuaderno dice cuatro y sigue. Yo he probado otras:

| La raya, a… | Avisos (había 9) | Tiembla… | Se entera… |
|---|---|---|---|
| 2 veces | 45 | 1,5 veces menos | al momento |
| 3 | 12 | 3,8 | al momento |
| **4** | **10** | **6,8** | **al momento** |
| 5 | 9 | 6,9 | 1 milésima tarde |
| 6 | 9 | 6,9 | 1 |
| 8 | 7 | 2,7 | 37 |

Con 2, un sobresalto cada poco, y cada sobresalto es empezar de cero. Con 8 se queda en siete, y los cambios que se le pasan los cuenta tarde. Entre medias, un rellano cómodo. Cuatro está dentro, y además no es delicado: con cinco o seis iría igual de bien. Cuando un número se deja mover sin que pase nada, puedes confiar en él.

### 7.3 · Tranquila y rápida

![La verdad a rayas. La media de 16, en azul, dobla las esquinas tarde y en cuesta. La opinión con duda y sorpresa, en naranja, dobla con la verdad y luego se queda casi quieta](imagenes/P4.2_tranquila_y_rapida.png)

| | Tiembla… | Se entera… |
|---|---|---|
| Media de 16 | 4,0 veces menos | 72 milésimas tarde |
| Opinión y duda, **sin** sorpresa | 1,0 | 122 |
| Opinión y duda, **con** sorpresa | **6,8** | **0** |

Las dos cosas a la vez. ¿No habíamos dicho que era imposible? Era imposible **haciendo siempre lo mismo**. Y esta no lo hace. Mientras no pasa nada, escucha con un oído. Cuando algo la sorprende, escucha con los dos.

Ha avisado diez veces, y había nueve cambios. Le sobra uno. De 125 a 10, se lo perdonamos.

Mira la fila de en medio, eso sí, porque enseña. Con opinión y duda pero sin permiso para sorprenderse, va peor que una media corriente. Lo listo no era la cuenta. Era **saber cuándo dejar de fiarse de ella**.

### 7.4 · Esto tiene nombre

Acabas de escribir un **filtro de Kalman**. De verdad, no uno de juguete. Lo publicó en 1960 un húngaro que vivía en Estados Unidos, Rudolf Kalman. Pocos años después ayudaba a las naves Apolo a saber por dónde iban camino de la Luna. Hoy va dentro de los aviones, de los móviles y de casi todos los robots. La regla de la sorpresa es un añadido posterior, y muy corriente.

> **Opinión y duda van siempre juntas. Quien solo tiene opinión no sabe cuándo cambiarla.**

Esa frase vale para la mano. Y si un día te la llevas de paseo fuera del cuaderno, también.

### 7.5 · Hay que decir la verdad sobre uno mismo

Una prueba mía. ¿Y si la mano se mide mal el temblor? Le miento:

| Se cree que tiembla… | Avisos | Tiembla… | Se entera… |
|---|---|---|---|
| la mitad de lo que tiembla | 40 | 1,5 veces menos | al momento |
| **lo que tiembla** | **10** | **6,8** | **al momento** |
| el doble | 7 | 1,1 | 62 tarde |
| cuatro veces lo que tiembla | 0 | nada: va peor que la piel | 164 tarde |

Si se cree más firme de lo que es, cualquier crujido la levanta de la cama. Si se cree más torpe, no se levanta ni con la tos. Los dos segundos de estarse quieta, los de la Parte 2, eran lo más importante de la carta. Y parecían un trámite.

---

## Parte 8 · Lo que ve la mano

### 8.1 · Una cruz nerviosa y una tranquila

En P4.1 el tacto adivinaba **dónde** estaba el cubo. Si ahora la piel tiembla, la adivinanza también. Son dos números, columna y fila. Pues dos filtros, uno para cada uno.

En el vídeo del cuaderno la mano tiene el ojo tapado y alguien le va cambiando el cubo de sitio. La cruz **roja** es lo que dice el tacto a pelo, y no para. La **blanca**, lo que opina después de pensarlo. De media, la roja se aparta 5,8 píxeles del cubo. La blanca, 3,5.

¿Solo eso? Me extrañó, y fui a mirar. Le quité el ruido del todo a la piel, cosa que solo se puede hacer en un simulador. Con una piel **perfecta**, la adivinanza se aparta 3,7 píxeles en esos tres sitios. O sea que el filtro ha hecho su trabajo entero: ya no queda temblor que quitar. Lo que queda es que la adivinanza de P4.1 se equivoca un poquito por su cuenta, siempre hacia el mismo lado. Y eso no lo quita ningún filtro. Acuérdate de esta frase en la carta que viene.

### 8.2 · ¿Y el ojo?

El ojo también tiembla. Con poca luz, las fotos salen con grano. El cuaderno ensucia una foto a lo bestia: cada color de cada píxel, 25 arriba o abajo al azar. Busca el cubo en veinte fotos así, y el centro solo baila **un píxel**.

La razón es la raíz de siempre. El centro es la media de muchísimos píxeles, unos 4.300 en la foto limpia. Es como si el ojo llevara el filtro de serie. Y sin retraso, porque no junta lecturas de antes: junta píxeles **de ahora**.

De ahí sale una tabla que vale para casi cualquier robot:

| | Tiembla | Se retrasa |
|---|---|---|
| El **tacto** | Mucho: son cuatro números | Casi nada: cien lecturas por segundo, o más |
| El **ojo** | Poco: cientos de miles de números | Bastante: treinta fotos por segundo, y hay que mirarlas |

Uno, rápido y nervioso. El otro, lento y tranquilo. Como para casarlos. La boda es en el 4.3.

### 8.3 · Una cosa que el cuaderno no mira

Me dio por preguntar otra cosa. El centro baila un píxel, sí. Pero ¿**dónde** baila?

![Dos fotos de la mano con el cubo azul. En la limpia, la cruz cae en el cubo. En la que tiene grano, la cruz cae lejos, junto al dedo de la derecha, y un círculo marca el sitio del cubo](imagenes/P4.2_el_centro_que_se_fue.png)

El círculo es el cubo. La cruz, lo que dice el ojo con grano. Se ha ido **119 píxeles**. Y veinte veces seguidas, al mismo sitio equivocado, sin que le tiemble la voz.

¿Qué ha pasado? El suelo es azul muy oscuro. Limpio, no llega a contar como azul. Pero con el grano, unos nueve mil píxeles del suelo pasan la raya por casualidad. El doble que el cubo entero. Y el centro de «lo azul» se va hacia el centro de la foto. Si el buscador mira solo alrededor del cubo, la cosa vuelve a su sitio: el centro baila siete **centésimas** de píxel. El ojo es todavía mejor de lo que dice el cuaderno. Pero hay que decirle dónde mirar.

Así que lo que cuenta la tabla es verdad, y falta media verdad. Tranquilo no quiere decir acertado. Hay quien se equivoca con un pulso de cirujano. Guárdate esta foto para C4.2, que allí esto tiene nombre.

---

## Parte 9 · La mente del robot

Cuatro situaciones que nadie le ha explicado. La naranja es lo que opina.

![Cuatro gráficas. Con una mosca, casi no se nota. Con arena que sube, la opinión va siempre por debajo. Con un motor que vibra, la opinión sube y baja en ondas. Con un chispazo, pega un salto enorme y vuelve](imagenes/P4.2_cuatro_sorpresas.png)

**1. ¿Qué percibe, y qué se le escapa?**

Los cambios grandes, al instante. *Prueba 1*: se posa una **mosca** de 2 gramos. Cero avisos. Al final dice 74,3, y son 72. No es que haya notado la mosca: es que dos gramos caben de sobra en su temblor. Ha aprendido a no escuchar cosas de ese tamaño, y la mosca era de ese tamaño. Todo filtro tiene su mosca.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que el mundo está **quieto, y a veces da saltos**. Porque es lo que le hemos escrito. *Prueba 2*: alguien vierte **arena**, despacio, 40 gramos por segundo. Eso no es ni estar quieto ni dar un salto. Ninguna lectura, por sí sola, sorprende. Y va siempre por detrás, hasta 12 gramos. Al final, cuando la arena para, la alcanza.

**3. ¿Cómo decide?**

Comparando su duda con su temblor. Y eso se apoya en algo que no hemos dicho en voz alta: que cada temblor va **por su lado**. *Prueba 3*: un **motor vecino vibra**, tres veces por segundo. Esa vibración no va por su lado. Sube unas dieciséis lecturas seguidas, y baja otras dieciséis. Para la mano, dieciséis lecturas de acuerdo son una noticia. La sigue, arriba y abajo, y se equivoca hasta 6,5 gramos.

**4. ¿Qué ha cambiado dentro al aprender?**

Un número que ha medido: su temblor. Y dos que cambian cien veces por segundo: lo que opina y lo que duda. Párate un segundo en esto. Hasta hoy la mano veía y contestaba, y cada vez empezaba de cero. Es **la primera vez en el curso que tiene memoria mientras actúa**. Lo que dice ahora depende de lo que pensaba hace un momento.

**5. ¿Qué ayuda necesita ahora?**

*Prueba 4*: un **chispazo** en el cable. Una sola lectura loca, 90 gramos de más, y luego nada. Ella lo olvida todo, se cree el chispazo, y en ese instante se equivoca en 85. A la lectura siguiente se vuelve a sorprender, hacia abajo, y se recupera. Dos avisos, y ninguno tenía motivo.

El cuaderno propone el remedio: no cambiar de opinión hasta tener **dos sorpresas seguidas**. Una tos puede ser la viga. Dos, no. Y dice que costaría una centésima de retraso. Lo he probado:

| | Con el chispazo se equivoca en… | En los seis segundos de antes tiembla… | Se entera… | Avisos |
|---|---|---|---|---|
| A la primera sorpresa | 84,7 gramos | 6,8 veces menos | al momento | 10 |
| A la segunda | **3,4** | 6,7 | 10 milésimas tarde | **9** |

Clavado: diez milésimas. Y de propina desaparece aquel aviso que sobraba. Nueve cambios, nueve avisos.

El otro remedio es para la arena: darle un mundo con más imaginación. Si, además de «cuánto pesa», llevara en la cabeza «a qué ritmo está subiendo»…

![Arena que sube en cuesta. La opinión que imagina un mundo quieto va siempre por debajo. La que imagina que algo puede ir subiendo va montada en la línea](imagenes/P4.2_adelantar_a_la_arena.png)

También lo he probado. Mientras cae la arena, la naranja va 8,6 gramos por detrás, de media. La azul, 2,1. Cree lo mismo de su piel. Lo que ha cambiado es lo que cree **del mundo**. (Fíjate en que al empezar la cuesta también le cuesta: hasta que no lleva un rato, no se lo cree.) Esto vuelve, y a lo grande.

---

## Parte 10 · Dónde está hoy el aprendizaje

En poca cosa. Un número, medido en dos segundos. Pero es de los que cambian a cualquiera: **cuánto fiarse de sí misma**.

**¿Y un bebé?** Los primeros días lo sobresalta cualquier portazo. A las semanas duerme con la tele puesta, y se despierta si le cambia la voz a su madre. Ha aprendido lo de siempre, y desde ahí nota lo que no es de siempre. A ti te pasa ahora mismo. Hasta que has llegado a esta frase, no notabas la ropa. Ahora, sí.

**Dónde falla la comparación.** Tu cerebro no lleva una libreta con dos números. Hay experimentos en los que las personas se comportan **como si** pesaran sus dudas así de bien. Y hay otros en los que no. Cómo se las arreglan las neuronas, no está claro. Y a tu abuela no le hizo falta sacar ninguna raíz.

---

## Parte 11 · El hito

**Reducir el ruido al menos a la mitad, sin añadir más de 50 milésimas de retraso.**

Mira la tabla de la Parte 3 y verás la trampa: con eso, una media de 9 ya aprobaba. Tres veces menos, y 40 milésimas. Así que el cuaderno aprieta: hay que dejarlo en la **cuarta parte**. La media de 16 llega a la cuarta parte, pero con 72 milésimas. Suspensa. Solo pasa quien sepa sorprenderse.

Son **seis manos nuevas**. Cada una tiembla distinto, y no te dicen cuánto. Cada una se queda dos segundos quieta, se escucha, y sale a trabajar.

| Mano | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Se mide un temblor de | 10,6 | 6,4 | 8,5 | 9,6 | 10,0 | 5,5 |
| Era de | 10,4 | 6,3 | 9,3 | 9,2 | 10,2 | 5,6 |
| Tiembla… veces menos | 6,9 | 6,2 | 6,2 | 7,1 | 8,0 | 5,7 |
| Se entera… milésimas tarde | 2 | 0 | 1 | 0 | 1 | 0 |

La misma cabeza en seis cuerpos distintos. No hay que ajustarle nada a mano. Solo dejarla escuchar.

| Línea | Cómo leerla |
|---|---|
| `np.diff(lista)` | Cada número menos el anterior. De `[3, 5, 4]` salen `[2, -1]` |
| `for n, lectura in enumerate(lecturas)` | Da dos cosas en cada vuelta: el puesto en la fila y la lectura |
| `salida, avisos = kalman(...)` | La función devuelve dos listas, y se guardan en dos cajas |
| `np.where(condición, a, b)` | Donde se cumple, pone `a`. Donde no, `b` |

---

## Parte 12 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P4.1.

| Orden | Qué hace |
|---|---|
| `vivir(pesos)` | Cambia el peso cada 0,6 segundos, y apunta cada centésima lo que nota la mano, sin ruido. Los dedos ceden y rebotan un poco. Por eso la línea de rayas tiene un pico pequeño en cada esquina |
| `cuanto_tiembla(filtrado, verdad)` | El error típico, mirando solo la segunda mitad de cada tramo, cuando ya no cambia nada |
| `cuanto_se_retrasa(filtrado, verdad)` | Cuánto tarda **de más** en cruzar la mitad de cada salto |
| `dibujar(...)` | La gráfica, con la verdad a rayas |

El ruido se lo pone el cuaderno, con `AZAR.normal(0, 8, ...)`. MuJoCo no lo trae. En los robots de verdad viene gratis.

---

## Parte 13 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La opinión no se mueve nunca | La duda ha bajado a cero: falta sumarle `cambia` en cada instante. La mula |
| Avisa sin parar | El temblor está medido de menos, o `limite` es muy bajo. La primera noche |
| Tarda una eternidad en cada salto | `ha_pasado_algo` siempre dice que no. ¿Falta el `abs`? |
| Tiembla igual que la piel | `k` sale siempre cerca de 1. Mira si has cambiado la duda por el temblor |

---

## Parte 14 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Ruido | Lo que cambia en una lectura sin que cambie el mundo |
| Filtro | Lo que separa el ruido de la noticia |
| Media móvil | La media de las últimas lecturas |
| Filtro de Kalman | Una opinión con su duda, que se corrige según cuánto se fía |
| Ganancia, `k` | Qué parte de la sorpresa se cree |

Juntar dos opiniones según su duda vuelve en el 4.3, con dos sentidos distintos. Filtrar la fuerza sin retrasarla, en el 4.5, para apretar lo justo. Darse cuenta de un cambio brusco, en el 4.4: un resbalón es una sorpresa. Y la pareja opinión y duda, en el 5.9, que trata de la curiosidad. O sea, de ir justo adonde más dudas.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y una mano asustadiza | Recuadro y Parte 1 |
| 3. Conocer tu propio temblor | Parte 2 |
| 4. Hacer la media de lo último | Partes 3 y 4 |
| 5. Una opinión que se corrige | Parte 5 |
| 6. Saber cuánto te fías de ti | Parte 6 |
| 7. La sorpresa | Parte 7 |
| 8. Lo que ve la mano | Parte 8 |
| 9. La mente del robot | Parte 9 |
| 10. Dónde está el aprendizaje | Parte 10 |
| 11. Hito 4.2 | Parte 11 |
| 12 a 14. Por dentro, problemas y palabras | Partes 12, 13 y 14 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una casa que cruje toda la noche, dos que duermen como piedras, y una tos pequeña que pone de pie a uno de los dos.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Te debo de dónde sale la `k`. En la carta de C4.2 hay dos vecinos, Ana y Blas, que calculan a la vez lo que pesa una misma cosa. Ana es buena y Blas, regular. Y vas a ver algo que a mí me sigue pareciendo raro: que hacerle un poco de caso a Blas **mejora** a Ana. Si hoy algo se te atasca, será la tabla de las ocho lecturas. Coge papel y haz las dos primeras a mano: con una duda de 8,1 y un temblor de 8,1, ¿cuánto te fías? Los dos cuadrados son iguales. La mitad. Pues ya la has entendido entera.
