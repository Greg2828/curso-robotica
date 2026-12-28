# Carta del cuaderno C0.5

## Leer entre dos recuerdos

*Para leer antes de abrir `C0.5_funciones_y_pendientes.ipynb`. Va después de la carta de P0.5.*

---

Querido nieto:

En P0.5 viste dos dibujos del mismo motor. Lo que la mano sentía era una recta. Lo que la mano veía era una curva. Los contaste con palabras: «sube despacio, luego deprisa, luego se para». Está muy bien. Hoy vas a aprender a decir **cuánto** es «despacio» y cuánto es «deprisa», con un número.

Ese número se llama **pendiente**, y te aviso: es la idea más importante de toda la etapa. No exagero. Con ella sabrás en qué posturas la mano se ve bien y en cuáles está casi ciega. En la etapa 1 le cambiaremos el nombre y será el corazón de la física. En la etapa 3 será lo que le diga a una red neuronal hacia dónde corregirse. Y hoy cabe en una cuesta.

Al final, la mano arreglará aquel desastre de fallar por 24 filas. Sin vivir nada nuevo. **Pensando mejor en lo que ya ha vivido.**

Hora y cuarto. La parada está después de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C0.3:** despejar es quitarle la ropa a la letra. En $20 = 5 + 3x$: fuera el 5, queda $15 = 3x$; fuera el 3, queda $x = 5$. Y una velocidad es lo que has avanzado entre lo que has tardado.
>
> **De C0.4:** el cuadrado se come el signo. Por eso los errores se elevan al cuadrado.
>
> **De P0.5:** el retrato del nudillo del índice, diez posturas con su orden y la fila donde se vio. Buscando la más parecida, la mano fallaba por hasta 24 filas.

---

## Parte 1 · El muro

La mano quiere verse en la fila 180. En sus recuerdos hay un día en que se vio en la 204, y otro en que se vio en la 153. Ninguno sirve. Y sin embargo tú sabes la respuesta: «algo entre medias».

¿**Cuánto** entre medias? ¿Y por qué funciona eso? ¿Y cuándo no funciona?

> Diez recuerdos son diez puntos sueltos. **¿Qué hay entre punto y punto?**

---

## Parte 2 · Funciones

### 2.1 · La máquina de refrescos

Hay una máquina de refrescos en la estación. Aprietas el botón B3 y cae una limonada. Vuelves a apretar B3 y cae otra limonada. Siempre. Si un día B3 da limonada y al siguiente da un café, no es una máquina con carácter: está rota.

Eso es una **función**. Metes algo por un lado, sale algo por el otro, y con una sola condición: **a la misma entrada, siempre la misma salida**.

```text
        orden                                    fila
          60    ──►  [  la mano y su cámara  ]  ──►   115
```

Ya has escrito muchas. `def` construye la máquina, los parámetros son los botones y `return` es lo que cae. En matemáticas se escribe más corto:

$$\text{fila} = f(\text{orden})$$

Léelo en voz alta: «la fila es **efe de** la orden». La $f$ es el nombre de la máquina. Entre paréntesis, lo que le metes.

Y cuidado con una cosa que hace tropezar a media humanidad. $f(60)$ **no es $f$ por 60**. Es «lo que sale de la máquina $f$ al meterle 60». Igual que «el precio *de* una barra» no es el precio multiplicado por una barra.

En el taller, esta máquina se llama `fila_de`. Lo curioso es que no hace ninguna cuenta. Para contestarte **mueve la mano y mira**. Le preguntas por el 60 dos veces y contesta 115 las dos.

Y ahora vuelve un momento a la carta de C0.1, a aquella línea que te pedí que pegaras en la nevera: $s_{t+1} = f(s_t, a_t)$. Aquella $f$ que dejamos sin explicar es esto. Una máquina con **dos** ranuras: cómo está el mundo ahora y qué orden das. Por el otro lado cae cómo estará el mundo después. El simulador entero es una función.

### 2.2 · Tres maneras de contarla

¿Cómo le explicas a alguien los trenes de tu pueblo?

| Manera | En la estación | Lo bueno | Lo malo |
|---|---|---|---|
| **Una tabla** | El horario pegado en la pared | Es de verdad | Solo dice lo que está apuntado |
| **Una gráfica** | El dibujo del horario | Se entiende de un vistazo | No es exacta |
| **Una fórmula** | «Pasa cada veinte minutos» | Contesta a **cualquier** pregunta | Hay que descubrirla, y a las tres de la madrugada es mentira |

La mano, de momento, tiene una tabla: su retrato. Aprender es **pasar de la tabla a algo que se comporte como una fórmula**. De lo que has vivido a lo que no has vivido.

### 2.3 · Cómo se dibuja

Como en los barquitos. Cada pareja, entrada y salida, es una casilla: la entrada dice cuánto ir a la derecha y la salida, cuánto subir. Pones unos cuantos puntos y los unes. El cuaderno pone cuatro, (0, 284), (30, 205), (60, 115) y (90, 61), y pasa por ellos la curva que ya conoces.

Un aviso sobre los ejes. En los libros de matemáticas, los números crecen hacia **arriba**. En una foto crecen hacia **abajo**. Por eso, en las gráficas de filas, el eje está dado la vuelta. En las del taxi, que vienen ahora, no.

---

## Parte 3 · La recta

### 3.1 · El taxi

Un taxi cobra 3 euros por subirte y 2 por cada kilómetro. Si haces $x$ kilómetros, pagas:

$$y = 2x + 3$$

Dibújalo y sale una línea recta. Y lo asombroso es que toda ella, hasta el infinito, cabe en **dos números**:

- El que multiplica a la $x$, que se suele llamar $m$. Aquí, 2. Es lo que cuesta **cada kilómetro más**. En el dibujo, lo empinada que está la línea. Se llama **pendiente**.
- El que se suma, $b$. Aquí, 3. Es lo que cuesta subirse **aunque no te muevas**. En el dibujo, la altura a la que empieza la línea cuando $x$ vale 0.

Toda recta del mundo es $y = m \cdot x + b$. Cambias $m$ y la inclinas. Cambias $b$ y la subes o la bajas entera, sin inclinarla. No hay más mandos.

El cuaderno te dibuja cuatro. Léelas como taxis:

| $m$ | La línea | El taxi |
|---|---|---|
| 1 | Sube | Un euro por kilómetro |
| 2 | Sube el doble de empinada | Dos euros por kilómetro |
| −1 | **Baja** | Te *devuelve* un euro por kilómetro. Cuando una cosa crece, la otra mengua |
| 0 | **Plana** | Tarifa única. Da igual lo que recorras |

### 3.2 · Medir una cuesta

Seguro que has visto en la carretera una señal triangular que dice «12 %». Quiere decir: por cada 100 metros que avanzas, subes 12. **Lo que subes, entre lo que avanzas.** Eso es todo.

$$m = \frac{\text{subida}}{\text{avance}} = \frac{y_2 - y_1}{x_2 - x_1}$$

Los numeritos son apellidos: punto 1 y punto 2. Solo pide una cosa: que el **mismo** punto vaya primero arriba y abajo. Si restas en un orden arriba y en el otro abajo, el signo sale del revés y la cuesta arriba se convierte en cuesta abajo.

Ya has hecho esta cuenta dos veces sin que te dijera su nombre. La **velocidad** de C0.3 era una pendiente: lo que ha cambiado el ángulo entre lo que ha tardado. Y los 0,339 grados por fila, también. Fíjate en que siempre hay un «**por**» en medio: euros *por* kilómetro, grados *por* segundo, grados *por* fila. Donde oigas un «por cada», hay una pendiente.

¿Y la $b$? Una vez tienes $m$, coges un punto que conozcas y despejas: $b = y_1 - m \cdot x_1$. «Lo que pagué, menos lo que fue por kilómetros. Lo que sobra es por subirme».

*(El «Tu turno 1» es un taxi con la tarifa escondida. Diez kilómetros, 19 euros; treinta, 49. ¿Cuántos euros de más, y por cuántos kilómetros de más? Resuélvelo en una servilleta antes que en Python.)*

### 3.3 · Lo que siente la mano, en una línea

La recta del sensor también tiene su $m$ y su $b$. Con la orden a 0, el sensor marca −1,5. Con la orden a 90, 89,8. El avance son 90; la subida, 91,3:

> sensor = 1,014 · orden − 1,5

Una mano perfecta tendría $m = 1$ y $b = 0$: «sensor = orden». La nuestra casi. Y sus dos defectos cuentan una historia. El $b$ dice que empieza grado y medio corta, porque el dedo estirado pesa. El $m$, un pelín mayor que 1, dice que lo va recuperando a medida que se levanta y le pesa menos.

Diez parejas de números han cabido en dos. **Eso es entender algo: decirlo con menos.**

---

## Parte 4 · La pendiente cambia

### 4.1 · Una cuesta de verdad

Una rampa de garaje tiene una pendiente. Un puerto de montaña, no: arranca suave, se pone imposible, arriba se aplana y luego baja. ¿Qué pendiente tiene un puerto? La pregunta está mal hecha. La buena es: **¿qué pendiente tiene *este tramo*?**

La curva de lo que ve la mano es un puerto de montaña. Entre cada dos posturas vecinas, haces la cuenta de siempre. Por ejemplo, el primer tramo va de −18 a −1,8 grados, y la fila pasa de 310 a 288:

> (288 − 310) / (−1,8 − (−18)) = −22 / 16,2 = **−1,4 filas por grado**

¿Por qué negativa, si la yema **sube**? Ya te lo sabes. Arriba están los números pequeños. Negativo quiere decir «cuando la orden crece, el número de fila mengua».

*(El «Tu turno 2» es el tramo del centro. Antes de calcular, di en voz alta el signo que va a salir, y si será más o menos empinado que este.)*

Con `np.diff(filas) / np.diff(ordenes)` salen los nueve tramos de golpe: los huecos de una valla entre los huecos de la otra. Y ahora mira los dos dibujos juntos:

![Arriba, la curva de la fila según la orden. Abajo, la pendiente de cada tramo: 1,4 al principio, más de 3 en el centro, casi 0 hacia los 100 grados y, al final, cambia de signo](imagenes/C0.5_pendientes.png)

El de abajo es el de arriba contado por alguien que solo se fija en el esfuerzo de las piernas:

- Hacia los 40 grados, lo más empinado: más de 3 filas por cada grado.
- Pasados los 95, casi llano: 0,2 filas por grado.
- Al final **cambia de signo**. Ha pasado la cima. La yema empieza a bajar.

### 4.2 · ¿Se nota?

¿Y todo esto para qué? Para contestar a una pregunta muy concreta, y muy de manos: **si muevo el dedo un grado más, ¿lo voy a notar en la foto?**

La cámara no distingue menos de un píxel. Donde un grado son 3 filas, basta mover el dedo **un tercio de grado** para que la yema cambie de fila. La mano se ve finísima. ¿Y donde un grado son 0,2 filas? Hacen falta **cinco grados** para que cambie una sola fila. Puede mover el dedo un buen trecho y la foto sigue igual. No es que vea mal. Es que ahí **no hay nada que ver**.

| Zona del dedo | Pendiente | Para mover un píxel hacen falta |
|---|---|---|
| Hacia 40 grados | −3,1 filas por grado | 0,3 grados |
| Entre 95 y 112 grados | −0,2 filas por grado | 5,4 grados |

*(El «Tu turno 3» es la función que hace esa segunda columna. Si 2 filas son 1 grado, 1 fila es medio grado: se le da la vuelta, 1 entre la pendiente. Y sin signo.)*

El motor invisible de P0.5, el giro del pulgar, es esto llevado al extremo: pendiente cero en todo el recorrido. Haga lo que haga, ve lo mismo.

Dos personas distintas se ganan la vida con esta idea.

**Quien instala un robot** decide dónde poner la cámara buscando que, justo donde va a trabajar la mano, las pendientes sean grandes. Moverla veinte centímetros puede ser la diferencia entre un robot que atina y uno que tantea.

**Quien enseña a un robot** sabe que donde la pendiente es cero, no hay aprendizaje posible. Para corregirse hace falta que hacer las cosas de otra manera **se note**. Si todo da lo mismo, no hay pista.

---

## Parte 5 · Tu calle es plana

La Tierra es una bola. Tu calle es plana. Las dos cosas son verdad. ¿Cómo puede ser? Porque tu calle es un trozo **muy pequeño** de la bola, y en un trozo tan pequeño la curva no tiene sitio para curvarse.

El cuaderno mira la curva con lupa, solo entre 40 y 50 grados. Y sale prácticamente una recta. *(Los saltitos que quedan son del redondeo: la cámara solo da filas enteras.)*

> **Si te acercas lo suficiente, toda curva suave parece una recta.**

De esta frase cuelga medio curso, porque con las rectas sabemos hacer de todo y con las curvas, muy poco. ¿Que hay una curva difícil? Acércate. En cada trocito, trátala como una recta. En el tema 1.1 nos acercaremos tanto que ya no se pueda más, y la pendiente que se ve ahí se llamará **derivada**. No es una cosa nueva. Es esta, mirada de cerquísima.

Fíjate en la palabra **suave**. ¿Te acuerdas del nudillo del pulgar, que subía recto y al chocar con la mano se quedaba plano en 84 grados? Ahí hay una **esquina**. Acércate lo que quieras: seguirá siendo una esquina. En las esquinas esta idea no vale. Y las esquinas de un robot están, justamente, donde toca cosas. Por eso los contactos nos darán tanta guerra.

> **Buen sitio para parar.** Ya sabes leer una cuesta. Ahora la usamos.

---

## Parte 6 · Al revés no siempre se puede

Vuelve a la máquina de refrescos. Con el botón B3 sale limonada. ¿Puede haber **otro** botón, el D1, que también dé limonada? Claro que sí. Hay máquinas con dos filas de lo mismo. No está rota: a cada botón le corresponde una cosa.

Pero ahora te enseño una limonada y te pregunto: **¿qué botón he apretado?** No lo puedes saber. Ha podido ser el B3 o el D1.

Ir de la salida a la entrada se llama la función **inversa**. Y la mano la necesita: «quiero verme en la fila 57, ¿qué orden doy?». Mira lo que pasa:

![La curva de la fila según la orden, con una línea horizontal en la fila 57 que la corta en dos sitios: a los 95 y a los 120 grados](imagenes/C0.5_dos_respuestas.png)

Con 95 grados se ve en la fila 57. Con 120, **también**. La curva ha subido, ha pasado la cima y vuelve a bajar. La línea horizontal la corta dos veces. Dos botones, la misma limonada.

Es lo que descubriste leyendo el diario de P0.4, cuando el 50 % y el 90 % daban casi la misma altura. Ahora tiene nombre. Y tiene dos salidas, que se usan las dos:

1. **No salir de una zona** en la que la curva no dé la vuelta. Entre −18 y 100 grados no hay duda posible. Es lo que hacía la mano en P0.1.
2. **Mirar algo más.** La fila es la misma, 57. La columna, no: 269 en un caso y 246 en el otro. Con las dos, se acabó la duda. Como si, además de la limonada, te enseñara el tique.

Guárdate esto para la etapa 3. Muchas veces dirás «esta red no aprende», y no será torpe. Le estarás enseñando la limonada y preguntándole por el botón.

---

## Parte 7 · La mejor recta

### 7.1 · ¿Mejor, según qué?

Entre 15 y 60 grados la curva es casi recta. Tienes diez puntos medidos y quieres **una** recta que los imite. No pasará por todos. Entonces, ¿cuál es la mejor?

Para decir «mejor» hace falta una **nota**. Y ponerla bien no es tan fácil. Vamos a probar dos maneras razonables.

*Primera: sumar los errores.* En cada punto, lo que dice la recta menos lo que se midió. Se suman todos, y la mejor es la que dé menos. Suena bien. Coge entonces una recta **completamente plana**, a la altura de la media, 181,8. En la mitad de los puntos se queda corta y en la otra mitad se pasa. Suma: **cero**. ¡Nota perfecta! Y es una recta que no se ha enterado de nada: diga lo que diga la orden, ella contesta 181,8. Los errores por arriba le han pagado las deudas a los errores por abajo.

*Segunda: que no se paguen entre ellos.* Eleva cada error al cuadrado **antes** de juntarlos. El cuadrado se come el signo, así que ya nadie compensa a nadie. Y haz la media. Con esta nota, la recta plana saca 1898. Un desastre, como debe ser.

$$E = \text{media de } (\,m \cdot x + b - y\,)^2$$

Se llama **error cuadrático medio**. Tradúcelo de dentro hacia fuera: $m \cdot x + b$ es lo que dice la recta; menos $y$, lo que se midió: el error; al cuadrado; y la media de todos. Es la nota que se usa casi siempre, desde aquí hasta las redes más grandes del mundo.

Tiene un carácter muy suyo: **le horrorizan los errores grandes**. Fallar por 1 cuesta 1. Fallar por 10 cuesta 100. Prefiere diez fallitos a un batacazo.

![Dos rectas sobre los mismos diez puntos, con una raya que marca el error en cada uno. La primera, con error 79,1, se separa en los extremos. La segunda, con error 0,9, pasa casi por todos](imagenes/C0.5_cuanto_se_equivoca.png)

*(El «Tu turno 4» es escribir esa cuenta en una línea. `x` e `y` son tablas, así que `m * x + b` calcula las diez respuestas de la recta a la vez. El micrófono. El corrector la prueba con $m = 0$ y $b = 0$, la recta que siempre dice cero.)*

### 7.2 · A lo bruto

Ya hay nota. Ahora, a buscar. Lo más simple: **probarlas todas** y quedarse con la mejor. Cuarenta y un valores de $m$, sesenta y uno de $b$: 2501 rectas. Un podio, y a desfilar. Gana esta:

> fila = −3,05 · orden + 296, con un error de 0,88

Para un momento y mira qué has hecho, porque es la definición de aprender que usaremos hasta el final del curso:

1. **Una forma con mandos.** Una recta, y sus dos mandos, $m$ y $b$.
2. **Una nota** que dice cuánto se equivoca.
3. **Una búsqueda** de los mandos con mejor nota.

Una red neuronal es esto. Tiene otra forma y millones de mandos en vez de dos. Nada más. Pero ahí probar a lo bruto no sirve: son las potencias de C0.4, la avalancha.

¿Entonces? Mira qué dibujo sale si dejo quieta la $b$, muevo solo la $m$ y apunto la nota de cada una:

![El error según la m: un valle con el fondo en −3,05. A la izquierda del fondo, para bajar hay que ir a la derecha; a la derecha del fondo, hay que ir a la izquierda](imagenes/C0.5_el_valle.png)

Un **valle**. Y en el fondo, la mejor. Imagina que estás en la ladera, de noche y con niebla. No ves el fondo. ¿Hacia dónde andas? **Cuesta abajo.** Notas en los pies hacia qué lado baja el suelo, y das un paso hacia ahí.

«Hacia qué lado baja el suelo» es una pendiente. La pendiente del error. No hace falta probar 2501 rectas: en cada sitio, el suelo te dice hacia dónde ir. Eso hacían, sin contártelo, las seis líneas de Py0.3 que aprendían. En el tema 3.3 lo verás entero. Hoy ya tienes las dos piezas: la nota y la cuesta.

### 7.3 · Fuera de su barrio

Esa recta tan buena, ¿qué dice si le preguntas por 100 grados, donde nunca ha estado?

> −3,05 × 100 + 296 = **−9**

La fila −9. No existe. La cámara, ahí, ve la 55. La recta no ha dudado ni un instante: ha seguido recta, que es lo único que sabe hacer, hasta salirse de la foto.

---

## Parte 8 · Entre dos recuerdos

### 8.1 · Juntarlo todo

Vuelve al muro. La mano quiere la fila 180. Tiene un recuerdo con la 204 y otro con la 153.

Y ahora sabes tres cosas que en P0.5 no sabías. Que entre dos puntos vecinos hay **una pendiente**. Que en un trozo pequeño la curva es **casi una recta**. Y que con una pendiente y un punto se sabe **toda** la recta. Júntalas: entre los dos recuerdos, traza la recta que los une y lee en ella. Se llama **interpolar**.

Con números, y sin prisa:

| Paso | Qué se hace | Cuenta |
|---|---|---|
| Los dos recuerdos | Con 30,6 grados me vi en la 204; con 46,8, en la 153 | |
| 1. La pendiente del tramo | Subida entre avance | (153 − 204) / (46,8 − 30,6) = **−3,15** filas por grado |
| 2. ¿Cuántas filas me faltan? | De la 204 a la 180 | 180 − 204 = **−24** |
| 3. ¿Cuántos grados son? | Filas entre filas por grado | −24 / −3,15 = **7,6** grados |
| La orden | El primer recuerdo, más lo que falta | 30,6 + 7,6 = **38,2** |

Da la orden 38,2. Se mira. **Fila 180.** En P0.5, con los mismos recuerdos, se veía en la 204.

Con letras es lo mismo. El primer recuerdo es $o_1$, $f_1$; el segundo, $o_2$, $f_2$. La recta que pasa por el primero dice «la fila es la del primer recuerdo, más la pendiente por lo que me he alejado de él»: $\text{meta} = f_1 + m \cdot (\text{orden} - o_1)$. Y al despejar la orden, quitando la ropa de fuera hacia dentro:

$$\text{orden} = o_1 + \frac{\text{meta} - f_1}{m}$$

Compárala con la tabla. Es la última fila.

*(El «Tu turno 5» son esas dos cuentas, el paso 1 y el paso 3. Prueba antes de cabeza el caso del corrector: a 0 grados se ve en la 200; a 10, en la 100. ¿Y la 150?)*

### 8.2 · Tres manos en una

A lo largo de esta etapa, la mano ha tenido tres maneras de decidir. Aquí están las tres, pintadas sobre lo que pasa de verdad:

![Tres gráficas de la orden que da la mano según la fila que quiere. Solo recordando salen escalones. Con una sola recta, acierta en el centro y se separa en las puntas. Entre dos recuerdos, va pegada a la verdad](imagenes/C0.5_tres_maneras.png)

| Quiere la fila | Solo recordar | Una sola recta | Entre dos recuerdos |
|---|---|---|---|
| 70 | 5 | 13 | 2 |
| 100 | 7 | 4 | 1 |
| 150 | 3 | 1 | 1 |
| 180 | **24** | 0 | 0 |
| 230 | **21** | 0 | 0 |
| 270 | **18** | 5 | 1 |
| 300 | 10 | 13 | 2 |

*(Son las filas por las que falla cada una.)*

- **Solo recordar** da una escalera. En cada escalón contesta siempre lo mismo. Si lo que quieres cae en el centro del escalón, bien. Si cae cerca del salto, mal. Suerte.
- **Una sola recta** es la mano de P0.1. En su barrio, estupenda. En las puntas, terca.
- **Entre dos recuerdos** se pega a la verdad en todas partes. Tiene la memoria de la primera y el sentido común de la segunda.

Los fallitos de 2 están donde la curva más se dobla: entre dos recuerdos, la verdad hace un poco de barriga, y la recta la corta por lo derecho.

Diez recuerdos. Los mismos en los tres casos.

> **Aprender no es acumular recuerdos. Es saber moverse entre ellos.**

### 8.3 · Entonces, ¿para qué las redes?

Si esto va tan bien, ¿por qué no lo hacemos con todo?

Porque aquí hay **un** motor. Para leer entre recuerdos hace falta tener uno a cada lado. Con un motor, dos vecinos. Con dos motores ya no es una línea: es un suelo, y necesitas las cuatro esquinas de la baldosa. Con tres, las ocho esquinas de un dado. Cada motor que añades **dobla** las esquinas. Con 16, para cada postura harían falta 65 536 recuerdos alrededor. El folio, otra vez.

Una red neuronal hace algo parecido a leer entre recuerdos, pero en miles de direcciones a la vez y con muchísimos menos ejemplos. No sale gratis: no siempre se sabe bien qué ha hecho entre punto y punto. Pero eso es otra carta.

---

## Parte 9 · Los tropiezos de siempre

| El tropiezo | Cómo es |
|---|---|
| Leer $f(60)$ como «$f$ por 60» | Lo que sale de la máquina al meterle 60 |
| Dividir avance entre subida | Subida entre avance |
| $(y_2 - y_1) / (x_1 - x_2)$ | El mismo punto, primero arriba y abajo |
| «Pendiente negativa: algo va mal» | Solo dice que una baja cuando la otra sube |
| Usar una recta fuera de su barrio | A 100 grados contestaba la fila −9 |
| Mirar la línea antes que los ejes | «Sube», en una gráfica con el eje dado la vuelta |

---

## Parte 10 · Lo que está simplificado

- «A la misma entrada, la misma salida» se cumple porque esto es un simulador. Una mano de metal se calienta, tiembla y tiene holgura: con la misma orden, unas veces un poco más y otras un poco menos. Temas 2.3 y 2.5.
- La mejor recta es la mejor **de las 2501 que probamos**. Hay una fórmula que da la mejor de todas, y sale casi idéntica: −3,03 y 295,5. Temas 3.2 y 3.3.
- «De cerca, toda curva parece una recta», si es suave. Con esquinas, no.
- Hemos leído entre recuerdos con una sola entrada, y en la zona donde la curva no da la vuelta.

---

## Parte 11 · Por dentro: el código

De consulta. Los bloques A a G de la celda del taller son los de siempre. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `yema_con(orden)` | Principio, orden al nudillo del índice, 2 segundos, foto, y dónde está la yema |
| `fila_de(orden)` | Lo mismo, pero solo la fila. Es nuestra máquina $f$ |
| `la_curva(cuadro)` | Mide 15 posturas y las dibuja unidas |
| `dibujar_rectas(rectas)` | Dibuja una lista de taxis, parejas $(m, b)$ |
| `curva_y_pendientes(…)` | Las dos gráficas de la Parte 4 |
| `list(zip(ordenes, filas))` | La cremallera: empareja dos listas |
| `axvspan(40, 50, …)` | Sombrea una franja de la gráfica |
| `max(n for n in range(8) if filas[n] >= meta)` | «El último recuerdo que todavía está por debajo de la meta en la foto». El siguiente ya está por encima. Son los dos vecinos |
| `mejor is None or error < mejor[0]` | El podio: «si está vacío, o si gana» |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Función | Una máquina: a cada botón, siempre lo mismo |
| $f(x)$ | Lo que cae al apretar $x$ |
| Recta | $y = mx + b$: un taxi |
| Pendiente | Lo que cambia la salida **por cada** paso de la entrada |
| Función inversa | De la limonada al botón. No siempre se puede |
| Error cuadrático medio | La media de los errores al cuadrado. Teme los grandes |
| Interpolar | Leer entre dos recuerdos |
| Derivada | La pendiente mirada de cerquísima. Llega en el tema 1.1 |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Preparar el taller | Recuadro del principio |
| 2. Qué es una función | Partes 1 y 2 |
| 3. La recta | Parte 3 |
| 4. La pendiente cambia | Parte 4 |
| 5. De cerca, toda curva parece una recta | Parte 5 |
| 6. Al revés no siempre se puede | Parte 6 |
| 7. Elegir la mejor recta | Parte 7 |
| 8. Acertar entre dos recuerdos | Parte 8 |
| 9 y 10. Errores típicos y simplificado | Partes 9 y 10 |
| 11 y 12. Por dentro y palabras | Partes 11 y 12 |

El cuaderno pide unas dos horas, y también propone parar al final del apartado 5.

La imagen para llevarte: es de noche, hay niebla, y estás en la ladera de un valle. No ves nada. Pero notas en la planta de los pies hacia dónde baja el suelo. Das un paso. Vuelves a notar. Das otro. Quien sepa hacer eso no necesita ver el fondo para llegar.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Queda una carta para cerrar la etapa, la de Py0.5b. Abrirás la celda del taller, esa caja que llevas ejecutando desde el primer día sin leerla, y no encontrarás nada que no entiendas. Y después programarás tú, línea a línea, la mano que aprendía en P0.1. Si la palabra «pendiente» no se te ha quedado pegada a una cuesta, dímelo antes de seguir. Es la única que de verdad no se puede quedar atrás.
