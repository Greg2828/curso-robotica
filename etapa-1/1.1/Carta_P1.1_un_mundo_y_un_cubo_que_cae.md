# Carta del cuaderno P1.1

## El primero que no obedece

*Para leer antes de abrir `P1.1_un_mundo_y_un_cubo_que_cae.ipynb`. Es la primera carta de la etapa 1.*

---

Querido nieto:

Durante toda la etapa 0, en el mundo de tu mano solo había una cosa que se moviera: ella. Y se movía porque se lo mandaban. Un mundo muy cómodo. Un mundo sin nadie más.

Hoy aparece alguien. Es pequeño, es rojo, tiene seis caras y **no obedece a nadie**. Le das igual tú, le da igual la mano. Lo sueltas y se cae.

Parece poca cosa, un cubo cayendo. Pero piensa en lo que quieres hacer algún día con esa mano: coger, empujar, sujetar, meter una cosa en otra. Todo eso es tratar con cosas que **no son tuyas** y que van a su aire. Para tratar con alguien así, lo primero es fijarse en qué hace. Y lo primero que hay que saber de algo que se mueve es muy simple: ¿a qué velocidad va?

Hoy fabricarás un mundo escribiéndolo. Medirás esa velocidad de dos maneras. Y descubrirás que mirar tiene un problema que el sensor no tiene, y que no es culpa de la cámara.

En esta etapa ya no hay cuadernos de Python aparte. Lo nuevo te lo explico donde sale. Una hora larga de lectura, con la parada al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C0.3 y C0.5:** velocidad es lo que has avanzado entre lo que has tardado. Es una pendiente, y en ella hay siempre un «por cada».
>
> **De P0.5:** `np.diff(tabla)` da la diferencia entre cada número y el anterior: los huecos entre los postes. De diez postes, nueve huecos.
>
> **De P0.1:** subir en la foto es bajar de número de fila.
>
> **De C0.1:** el simulador avanza a pasos de 0,002 segundos, y en cada uno hace: *posición nueva = posición de antes + velocidad × tiempo del paso*.

---

## Parte 1 · El muro

El cuaderno empieza con una pequeña crueldad. La mano, abierta, con la palma hacia arriba. A treinta centímetros por encima, un cubo de cuatro centímetros. Lo sueltan.

El cubo cae, golpea la palma, rebota y se va al suelo. La mano no ha movido un dedo. No lo esperaba, no sabe qué era y no sabe que se le ha escapado.

Y ahora el dato que duele. Desde que el cubo **asoma en la foto** hasta que la toca pasan **0,07 segundos**. Siete centésimas. Tú tardas unas veinte en reaccionar a algo que ves de pronto. Una mano que espere a notar el golpe para cerrarse, se cierra sobre el aire.

¿Y cómo atrapas tú una pelota? No reaccionas al golpe. Pones la mano **donde va a estar**. La ves venir y sabes, sin saber que lo sabes, por dónde viene y lo deprisa que viene.

> **¿Cómo se saca lo deprisa que va algo de unas imágenes en las que no se mueve nada?**

Atraparla queda lejos, en la etapa 6. Hoy, el primer paso: mirar bien una caída. Y para mirarla sin líos, apartamos la mano un rato y nos vamos a un mundo donde solo haya un suelo y un cubo.

Ese mundo hay que fabricarlo.

---

## Parte 2 · Un mundo es un texto

### 2.1 · La hoja del decorado

Has leído alguna vez una obra de teatro. Antes de que nadie hable, viene una nota: «*Una habitación. Al fondo, una ventana. En el centro, una mesa. Sobre la mesa, un jarrón*». Esa nota no da órdenes a los actores. **Describe lo que hay.**

Los mundos de MuJoCo son eso: una nota de decorado, un archivo de texto. La mano entera, con sus 89 piezas y sus 16 motores, está escrita así. MuJoCo lee la nota y monta el escenario.

El idioma en que se escribe se llama **XML**. No es Python. Python manda; XML describe. Y su gramática cabe en tres frases:

- Cada cosa se nombra con una **etiqueta**, una palabra entre `<` y `>`.
- Lo que se abre con `<nombre>` se cierra con `</nombre>`. Lo que va en medio está **dentro**.
- Si no lleva nada dentro, se abre y se cierra de una vez: `<nombre … />`.

Este es un mundo completo:

```text
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>
    <body name="cubo" pos="0 0 1">
      <freejoint name="cubo"/>
      <geom type="box" size="0.05 0.05 0.05" rgba="1 0.05 0.05 1"/>
    </body>
  </worldbody>
</mujoco>
```

Son cajas dentro de cajas, como en una mudanza. La caja grande, `mujoco`. Dentro, `worldbody`, «lo que hay en el mundo». Y dentro de esa, tres cosas: una luz, un suelo y un cuerpo. Los espacios de la izquierda aquí no son gramática, como en Python. Son cortesía, para que se vea qué está dentro de qué.

| Etiqueta | Qué pone en el escenario |
|---|---|
| `light` | Una bombilla. `pos="0 0 3"`: a tres metros de altura |
| `geom` | Una **forma**. La primera es un plano, el suelo. La otra, una caja |
| `body` | Un **cuerpo**: algo con derecho a moverse por su cuenta |
| `freejoint` | «Este cuerpo está **suelto**» |

Lo que va dentro de una etiqueta con un igual y unas comillas, como `pos="0 0 1"`, se llama **atributo**. Es la letra pequeña de la etiqueta. `rgba` ya lo conoces: rojo, verde, azul y cuánto se ve.

¿Por qué hacen falta un `body` y un `geom`? Porque son dos preguntas distintas. El cuerpo es **quién**: alguien que está en un sitio y puede moverse. La forma es **qué aspecto tiene y con qué choca**. El suelo no necesita cuerpo, porque no va a ir a ninguna parte. Un mismo cuerpo puede llevar varias formas pegadas: los dedos de tu mano son así.

En Python, ese texto se guarda entre **tres comillas**, `"""`. Con unas comillas normales el texto tiene que caber en un renglón; con tres, puede tener los que quieras.

### 2.2 · Tres números para un sitio

¿Dónde está el cubo? `pos="0 0 1"`. Tres números, porque el mundo tiene tres direcciones: `x`, a la derecha; `y`, hacia el fondo; `z`, hacia arriba. En metros. «Cero a la derecha, cero al fondo, uno hacia arriba».

Hoy solo nos importa la `z`, porque el cubo cae recto.

Y cuidado con la escritura. Los decimales, con **punto**. Los números, separados con **espacios**. Una coma ahí dentro es una errata.

### 2.3 · La trampa del tamaño

`size="0.05 0.05 0.05"`. Cinco centímetros. ¿Cuánto mide el cubo?

**Diez.** MuJoCo no pregunta por el lado. Pregunta cuánto hay **del centro a la cara**. Es lo que hace un compás con un círculo: no le dices lo ancho que lo quieres, le dices el radio. Y `pos` es también la posición del **centro**, no la de la base.

```text
        ┌───────────────┐
        │       ●───────│     size = 0.05   del centro a la cara
        │    centro     │     lado = 0.10   el doble
        └───────────────┘
```

Es de las equivocaciones más corrientes al empezar. No da error: sale un cubo el doble de grande y nadie dice nada.

*(El «Tu turno 1» es escribir tu mundo, con un cubo de 12 centímetros de lado y el centro a 80 del suelo. Faltan dos líneas, la que abre el cuerpo y la de la forma. Antes de escribir un número, pregúntate dos cosas: ¿está en metros?, ¿es el lado o la mitad?)*

### 2.4 · El que no se cae

El cuaderno quita la línea del `freejoint`, espera un segundo entero y hace una foto. El cubo sigue ahí, clavado en el aire a un metro del suelo.

¿Se ha roto la gravedad? No. Sin esa línea, el cuerpo está **atornillado al mundo**, como una lámpara al techo. MuJoCo ha montado exactamente el escenario que describías. Solo que no era el que querías.

La regla es bonita y vale para todo el curso: **un cuerpo solo se mueve de las maneras que tú le permitas**. Los dedos tienen bisagras, y por eso giran y no salen volando. Este cubo tiene permiso para todo.

### 2.5 · El que sí protesta

Si en cambio escribes mal una etiqueta, `frejoint`, MuJoCo se planta:

```text
XML Error: Schema violation: unrecognized element
Element 'frejoint', line 7
```

La última línea, como siempre. *Unrecognized element*, «etiqueta que no conozco». Cuál, y en qué renglón **del texto**, contando desde el de las tres comillas. Una errata te la dice. Un olvido, no.

---

## Parte 3 · El diario de una caída

### 3.1 · Todo lo que hay que saber de un cubo

Te acuerdas de la palabra **estado**: lo que hay que saber ahora para calcular lo que viene. Dónde está cada cosa y a qué velocidad va. MuJoCo guarda las dos mitades en dos cajas de nombre feo, `qpos` y `qvel`. La `q` es la letra que usan los ingenieros para «cómo está colocado el mecanismo». Lo demás son *position* y *velocity*, recortadas.

De un dedo salía un número en cada una, porque una bisagra solo sabe girar. Del cubo salen más:

```text
 qpos    [ 0.  0.  1.  1.  0.  0.  0. ]
           └─x──y──z┘  └─cómo está girado─┘
 qvel    [ 0.  0.  0.  0.  0.  0. ]
           └─x──y──z┘  └─cómo gira─┘
```

Los del giro son para el tema 6.6. Hoy solo quieres la altura. Contando desde cero, está en la posición **2**: `qpos[2]` es a qué altura está, y `qvel[2]`, a qué velocidad sube o baja.

### 3.2 · La función que apunta

`caida(altura, cada)` suelta el cubo y escribe su diario. Cada tantos pasos, una página con tres datos: qué hora es, a qué altura está y a qué velocidad va.

El bucle es un `while`, el de remover hasta que no haya grumos:

```python
while datos.ncon == 0 and datos.time < 3:
```

`datos.ncon` es el **n**úmero de **con**tactos: en cuántos puntos hay cosas tocándose ahora mismo. Mientras el cubo vuela, cero. Así que se lee: «mientras no toque nada, y como mucho tres segundos».

¿Para qué la segunda parte? Imagina que se te olvidó el `freejoint`. El cubo no caería nunca, no tocaría nada nunca, y el bucle daría vueltas hasta el fin de los tiempos. Los tres segundos son el temporizador de la cocina. **Todo `while` prudente lleva uno.**

*(El «Tu turno 2» son los dos datos que faltan en cada página. Las dos cajas, cada una con su posición.)*

### 3.3 · Dos dibujos de lo mismo

![Dos gráficas. La altura empieza plana y se va empinando hacia abajo. La velocidad es una recta que baja desde cero](imagenes/P1.1_donde_y_a_que_velocidad.png)

Los ejes primero. Abajo, en los dos, el tiempo: 0,44 segundos dura la caída desde un metro. En vertical, a la izquierda, metros; a la derecha, **metros por segundo**.

Ahora cuéntalos.

**Dónde está.** Al principio la línea va casi plana: el cubo se lo piensa. Luego se empina, y al final cae a plomo.

**A qué velocidad va.** Sale por debajo de cero, porque la altura disminuye; el signo dice hacia dónde. Y es una **línea recta**. En cada décima de segundo gana la misma velocidad que en la anterior. Ni un poco más, ni un poco menos. Acaba a 4,3 metros por segundo, unos quince kilómetros por hora.

La de la izquierda es una curva complicada, y la de la derecha es la línea más sencilla que existe. Y cuentan la misma caída. Algo profundo tiene que haber ahí, y lo hay. Te lo guardo para la carta de C1.1.

De momento, la pregunta de hoy: ¿se puede sacar la segunda **a partir de la primera**?

---

## Parte 4 · La velocidad, sin preguntársela a nadie

### 4.1 · Dos alturas y un reloj

Casi todos los sensores baratos del mundo te dicen dónde está algo. Lo deprisa que va, muchos menos. Pero con dos páginas del diario te basta:

$$\text{velocidad} = \frac{\text{altura después} - \text{altura antes}}{\text{tiempo que ha pasado}}$$

Es la cuenta del coche de C0.3. Es la pendiente de C0.5. Llevas ya tres disfraces de la misma idea.

*(El «Tu turno 3» es hacerlo con todas las páginas a la vez, en una línea. `np.diff` de las alturas son todos los «después menos antes». ¿Y entre qué hay que dividir cada uno? La prueba se hace de cabeza: de 10 a 9 en un segundo, y de 9 a 6 en otro.)*

### 4.2 · No coinciden

MuJoCo sabe la velocidad de verdad. Con una página cada décima de segundo, comparamos:

| Hora | La que calculas | La del simulador |
|---|---|---|
| 0,1 | −0,50 | −0,98 |
| 0,2 | −1,48 | −1,96 |
| 0,3 | −2,46 | −2,94 |
| 0,4 | −3,44 | −3,92 |

Siempre corta. Y siempre por casi lo mismo, medio metro por segundo. ¿Está mal la cuenta?

No. Está bien, y **contesta a otra pregunta**. Has hecho un viaje de 90 kilómetros en una hora. Tu media es 90. ¿Significa que ibas a 90 al llegar? Pudiste salir despacio del pueblo y llegar a 120 por la autopista. La media habla de **todo el tramo**. El velocímetro habla de **ahora**.

![Dos gráficas de velocidad. Con una página cada décima de segundo, la media de cada tramo es un escalón que solo toca la línea verdadera en el centro. Con una página cada dos centésimas, los escalones son diminutos y van pegados a la línea](imagenes/P1.1_media_o_ahora.png)

Mira los escalones de la izquierda. Cada uno es la media de su tramo. Y fíjate en un detalle que no está en el cuaderno: el escalón cruza la línea de verdad **justo por el centro**. La media de un tramo es la velocidad que llevabas **a mitad** del tramo. Lo he comprobado: entre 0,1 y 0,2 calculas 1,48, y el simulador, a los 0,15, dice 1,47.

O sea, que tu cuenta no miente: **llega tarde**. Te da la velocidad de hace un rato, de hace medio tramo. La noticia es buena y es vieja.

¿Cómo se consigue una noticia más fresca? Con tramos más cortos. Los de la derecha.

### 4.3 · ¿Cómo de juntas?

Hay que poner un número a «se equivoca poco». El porcentaje de C0.4: la diferencia, dividida entre la velocidad de verdad, por cien.

| Pasos entre páginas | Peor error |
|---|---|
| 50 | 24,5 % |
| 20 | 15,8 % |
| 10 | 7,5 % |
| 5 | 3,6 % |
| 3 | 1,96 % |
| 2 | 0,96 % |
| 1 | **0,00 %** |

*(El «Tu turno 4» pide la función del porcentaje, y después leer en esta tabla la mayor separación que deja el error por debajo del 1 %.)*

Dos líneas de esa celda merecen un comentario.

**`tabla[1:, 2]`**. ¿Por qué desde la 1? Los postes y los huecos: hay una velocidad **menos** que páginas. La primera velocidad calculada sale de las páginas 0 y 1, y corresponde a la página 1. Así que se comparan con las velocidades del simulador desde la segunda página en adelante.

**`rapido = abs(real) > 1`**. Una máscara, para mirar solo cuando pasa de un metro por segundo. Al arrancar va casi parado, y un error de nada sobre casi nada es un porcentaje enorme. Un euro de más en un café.

### 4.4 · El cero sospechoso

La última fila dice cero. Cero exacto. A estas alturas ya deberías desconfiar de lo perfecto.

¿Qué hace MuJoCo en cada paso? *Posición nueva = posición de antes + velocidad × 0,002*. ¿Y qué has hecho tú con páginas separadas un solo paso? *(Posición nueva − posición de antes) / 0,002*. Has despejado **su** ecuación. Él multiplicó y sumó; tú has restado y dividido. No has medido nada: has desenvuelto el paquete que él había envuelto, y dentro estaba el mismo número.

En el mundo de verdad nadie envuelve nada. No hay pasos. Siempre se pueden juntar un poco más las dos medidas, y nunca se llega del todo. A esa velocidad «con las dos medidas pegadísimas» se la llama **derivada**. Es la puerta de media matemática, y tiene una carta para ella sola, la siguiente.

---

## Parte 5 · La receta del sensor

> **Velocidad = cuánto cambia la posición, entre el tiempo que ha pasado. Cuanto más juntas las dos medidas, más se parece a la de ahora mismo.**

> **Buen sitio para parar.** Con el sensor, la receta es sencilla: cuanto más juntas, mejor. Lo que viene es lo mismo con los ojos. Y con los ojos **no es verdad**.

---

## Parte 6 · Lo que ve la mano

Al cubo no puedes preguntarle su `qpos`. Un vaso, un tornillo o una manzana no llevan sensores dentro. **Lo único que tu mano sabrá de las cosas del mundo es lo que vea y lo que toque.** Por eso esta parte es la importante.

### 6.1 · Cinco instantes en una foto

Los fotógrafos tienen un truco para retratar un movimiento. A oscuras, con la cámara abierta, encienden un destello cada cierto tiempo. En la misma foto queda el objeto repetido. Se llama foto **estroboscópica**.

![Cinco cubos en la misma foto, a los 0, 0,1, 0,2, 0,3 y 0,4 segundos. Los dos primeros se pisan; los últimos están muy separados. Entre uno y otro baja 5, 14,8, 24,6 y 34,4 centímetros](imagenes/P1.1_estroboscopica.png)

Entre cubo y cubo pasa siempre el mismo tiempo, una décima. Lo que cambia es el hueco. Los dos primeros se pisan. Los dos últimos están lejísimos. **La velocidad se ve: es la separación.**

Y mira los números de los huecos: 5, 14,8, 24,6, 34,4. No digo nada más. En la próxima carta verás que ahí hay escondido un secreto que encontró Galileo.

### 6.2 · De filas a metros

El buscador te dice en qué **fila** está el cubo. Está pintado del rojo de la yema del índice, así que sirve el de siempre, sin tocarlo. Pero una fila no es una altura. Hace falta un traductor.

La mano lo aprende con **dos ejemplos**, como en C0.3 con los mojones. Pone el cubo a 0,2 metros y mira: fila 275. Lo pone a 0,9: fila 84. Entre los dos, 0,7 metros y 191 filas. Cada fila son 3,7 milímetros.

*(El «Tu turno 5» es escribir ese traductor. Son dos piezas: cuántos metros cambia la altura por cada fila, y la función que empieza en el primer mojón y le suma lo que toque. Decide antes el signo: si sube, ¿la fila crece o baja?)*

Luego se examina con cinco alturas que no ha visto. La que peor le sale, falla en menos de medio centímetro.

¿No habíamos quedado en que lo que la cámara ve son **curvas**? Eso era con el dedo, que gira, se acerca y se aleja, visto de lado. Aquí el ojo está justo enfrente y el cubo sube y baja sin acercarse ni alejarse. En ese caso particular, una recta basta. Es el barrio donde la recta dice la verdad.

### 6.3 · ¿Cada cuánto hago las fotos?

La receta del sensor era «cuanto más juntas, mejor». Grabas la caída con una foto en cada paso, 221 fotos, y calculas la velocidad emparejando fotos cada vez más separadas: cada una con la siguiente, con la segunda después, con la décima después…

¿Cómo se emparejan sin bucles? Con dos rebanadas y una resta:

```text
 todas:                 a0  a1  a2  a3  a4  a5
 alturas[2:]                    a2  a3  a4  a5        quita las dos primeras
 alturas[:-2]           a0  a1  a2  a3                quita las dos últimas
                       ─────────────────────
 resta                 a2−a0  a3−a1  a4−a2  a5−a3     cada una con la de dos antes
```

Es coger la tira de números, hacer una copia y deslizarla dos sitios.

Y aquí está lo que sale:

![El error de la velocidad vista por la cámara según la separación entre fotos. Es muy alto con fotos muy juntas, baja hasta un mínimo en 20 milésimas y vuelve a subir](imagenes/P1.1_ni_juntas_ni_separadas.png)

**Baja, y vuelve a subir.** Por la derecha es lo de antes: fotos muy separadas, noticia vieja. Pero por la izquierda pasa algo que con el sensor no pasaba. Con las fotos **más juntas que se puede**, el error es el mayor de todos.

¿Por qué? Piensa en medir cuánto crece un niño con un metro de costurera que solo marca centímetros enteros. Si lo mides en enero y en diciembre, ha crecido 6 centímetros, y te has equivocado en uno como mucho. Bien. Ahora mídelo hoy y **mañana**. ¿Cuánto ha crecido? O 0, o 1 centímetro. Si te sale 1, dirás: «¡un centímetro al día, más de tres metros y medio al año!». El niño no ha hecho nada raro. Tu metro redondea, y al dividir entre un tiempo tan pequeño has convertido una pequeñez en un disparate.

Al ojo le pasa eso. Solo da filas enteras, y una fila son 3,7 milímetros:

$$\frac{0{,}0037 \text{ metros}}{0{,}002 \text{ segundos}} = 1{,}8 \text{ metros por segundo}$$

Equivocarse en **una** fila, con fotos separadas dos milésimas, cambia la velocidad en 1,8 metros por segundo. Con fotos separadas veinte milésimas, la misma fila cuesta diez veces menos: 0,18.

| Fotos… | Quién manda |
|---|---|
| muy juntas | El redondeo del ojo, que se agranda al dividir |
| muy separadas | El retraso: la velocidad ya es otra |

Dos enemigos tirando en direcciones contrarias. Esto le pasa a **todos los robots del mundo**, con cualquier sensor de verdad, por bueno y caro que sea. Con uno mejor, el valle se mueve. No desaparece.

*(El «Tu turno 6»: que elija la mano. El dorsal del error más pequeño, `np.argmin`, y ese dorsal en la otra lista.)*

Le salen fotos cada 20 milésimas, 50 por segundo. Muchas cámaras de robot trabajan por ahí, entre 30 y 60. Ahora ya sabes que no es un capricho del fabricante.

### 6.4 · Esa elección, ¿vale en todas partes?

La mano ha probado, ha medido y se ha quedado con lo mejor. ¿Y si se la lleva a otro sitio? He repetido la prueba en Marte y en la Luna, donde las cosas caen más despacio:

![Las curvas del error en la Tierra, en Marte y en la Luna. Los mejores valores son 20, 30 y 50 milésimas](imagenes/P1.1_en_otros_planetas.png)

En la Tierra, lo mejor son 20 milésimas. En Marte, **30**. En la Luna, **50**.

La mano eligió bien, y su elección tenía letra pequeña: *para cosas que caen como en la Tierra*. ¿Por qué cambia? Porque uno de los dos enemigos se ha debilitado. En la Luna la velocidad cambia despacio, y una noticia de hace un rato sigue siendo buena. Te puedes permitir esperar más entre foto y foto, y así el redondeo molesta menos.

No es para preocuparse: con sus 20 milésimas, en la Luna falla incluso menos que en casa. Pero acuérdate de este dibujo cuando un robot ajustado en un sitio lo lleven a otro. **No existe «la mejor manera de mirar». Existe la mejor para lo que estás mirando.**

### 6.5 · Una foto no tiene velocidad

Ahora, la prueba que te pido que no olvides nunca. El cuaderno lanza el cubo hacia arriba. Sube, se para y vuelve a caer. Hace una foto a 40 centímetros cuando sube, y otra a la misma altura cuando baja.

![Un cubo rojo en el aire, a 40 centímetros del suelo](imagenes/P1.1_sube_o_baja.png)

Esta es una de las dos. ¿Sube o baja?

No puedes saberlo. Y no es que te falte vista. El cuaderno compara las dos fotos número a número, los 518 400. **Son idénticas.** En una el cubo va a 2,94 metros por segundo hacia el techo. En la otra se te viene encima a 2,92.

Es la foto de un tren parado en el andén con las puertas abiertas. ¿Acaba de llegar o está a punto de irse? Mírala un año entero, con lupa, con el mejor ordenador del mundo. **La respuesta no está en la foto.**

¿Y con **dos** fotos? He hecho la prueba. Subiendo: fila 221, y veinte milésimas después, 206. Bajando: fila 221, y veinte milésimas después, 237. Resuelto. Un niño lo sabría.

Por eso, a las redes que mueven robots se les da siempre una de estas dos cosas: varias fotos seguidas, o una **memoria** de lo que acaban de ver. Lo encontrarás en el tema 5.3 y en el 6.4, donde una red con memoria adivinará lo que pesa un objeto. Y el día que una mano tuya «no aprenda», antes de cambiarle la red, antes de entrenarla más tiempo, hazte esta pregunta:

> **¿Lo que necesita saber está en lo que ve?**

---

## Parte 7 · ¿Cuándo va a llegar?

Ya sabes dónde está y a qué velocidad viene. ¿Cuánto falta para que toque el suelo? Si quedan 30 centímetros y viene a 3 metros por segundo, 0,3 / 3 = 0,1 segundos. Distancia entre velocidad.

(La distancia no es la altura del centro. Hay que quitarle los 5 centímetros que hay hasta la cara de abajo.)

| Cuando está a… | y va a… | cree que falta | falta de verdad |
|---|---|---|---|
| 95 cm | 1,0 m/s | 0,92 s | 0,34 s |
| 80 cm | 2,0 m/s | 0,38 s | 0,24 s |
| 56 cm | 2,9 m/s | 0,17 s | 0,14 s |
| 21 cm | 3,9 m/s | 0,04 s | 0,04 s |

Al final acierta. Al principio, un desastre. Cree que tiene casi un segundo, y tiene un tercio. Llegaría tarde, y tan tranquila.

Es el navegador del coche. «Faltan dos horas». Lo dice suponiendo que sigues a **esta** velocidad. Si estás en un atasco y dentro de un momento se despeja, se equivoca. La mano ha supuesto que el cubo seguirá como va. Y el cubo va **cada vez más deprisa**.

Sabe dónde está. Sabe cómo cambia dónde está. Lo que no sabe es **cómo cambia ese cambio**. Eso se llama **aceleración**, y es el tema 1.2. Te adelanto que con esa pieza la tabla sale clavada: he hecho la cuenta, y da 0,34, 0,24, 0,14 y 0,04.

---

## Parte 8 · Dónde está hoy el aprendizaje

En dos sitios pequeños.

- **El ojo ha aprendido un traductor con dos ejemplos.** Nadie le ha explicado cómo funciona una cámara.
- **La mano ha elegido su manera de mirar.** Ha probado diez, ha medido, y se ha quedado con la mejor.

Y en un sitio, nada. **No sabe nada del mundo.** No sabe por qué cae el cubo, ni que el próximo también caerá.

¿Y el bebé? También sigue con los ojos lo que se cae. Y luego lo tira otra vez al suelo, y otra, y te mira. Él no resta filas ni divide entre milésimas. Lo que comparten los dos es el problema: sacar un movimiento de unas imágenes que, de una en una, están quietas.

---

## Parte 9 · El hito

**La velocidad que calculas coincide con la del simulador, en mundos donde nunca la has probado.**

Usa cinco cosas tuyas: `mi_mundo`, `caida`, `velocidad`, `cada` y, para el ojo, `altura_de` y `separacion`. Abre **tu** mundo, suelta el cubo desde alturas al azar, y se lo lleva de viaje: la Tierra, Marte y la Luna. Pide:

1. Que tu cubo mida lo que debe y caiga.
2. Con el sensor, fallar menos del 1 % siempre que vaya a más de un metro por segundo.
3. Con la cámara, fallar menos de 0,2 metros por segundo de media.

Al cuaderno le salen errores más pequeños cuanto menos tira el planeta. Ya sabes por qué: es la Parte 6.4.

| Línea | Cómo leerla |
|---|---|
| `modelo.opt.gravity[2] = -gravedad` | Cambia lo que tira el planeta. La posición 2 es la `z`; el menos, hacia abajo. De dónde sale el 9,81, en el tema 1.2 |
| `type(diario) != str and diario.dtype == float` | ¿Me has devuelto una tabla de números, y no un error ni unos puntos suspensivos? |
| `[rapido]` y `.max()` | El peor, contando solo cuando va deprisa |
| `"…" if peor is None else "…"` | Playa si hace bueno; si no, cine |

---

## Parte 10 · Por dentro: lo nuevo de la celda del taller

De consulta. Los bloques A a F son los de la etapa 0. El G es nuevo y te acompañará toda la etapa.

- `abrir(texto)` monta el mundo que describe el texto, le añade la pared y la regla, y pone el ojo enfrente. Dentro verás la palabra **`global`**. ¿Recuerdas que cada función tiene su propia pizarra, y que la borra al salir? `global modelo, datos, camara` dice: «con estas tres, no; estas las escribo en la pizarra de todos». Así, a partir de ahí, `foto()` y `buscar_yema` trabajan en el mundo nuevo sin enterarse del cambio.
- `mujoco.MjSpec.from_string(texto)` lee la nota del decorado, pero deja retocarla antes de montar. `.compile()` es «ahora, móntalo».
- `contype=0, conaffinity=0`: las rayas de la regla no chocan con nada. Son un dibujo en el aire.
- `foto()` lleva un `mj_forward` delante. Al dar un paso, MuJoCo calcula dónde va cada pieza, pero no la recoloca hasta el siguiente. Sin esa línea, cada foto enseñaría el mundo de dos milésimas antes. Con un cubo a cuatro metros por segundo, son ocho milímetros.
- `colocar(altura, velocidad)` pone el reloj a cero y escribe directamente en `qpos` y `qvel`. Es el tramoyista: entre función y función, coge el cubo y lo deja donde quiere, ya en marcha si hace falta.
- `donde_lo_ve()`, `con_regla(imagen)`, `tabla_de_caida(…)` (tu `caida`, resuelta), `fotografiar_caida(…)` (el diario del ojo) y `limpio(…)` (prepara resultados para el corrector).
- En el bloque H, `cubo_sobre_la_mano()`, `medidas(texto)`, que monta tu mundo y lo mide, `estroboscopica(…)` y `respuesta_de(…)`.

---

## Parte 11 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| `XML Error: … line 8` | Una errata en ese renglón del texto, contando desde el de las tres comillas |
| `XML_ERROR_MISMATCHED_ELEMENT` | Una caja sin cerrar: falta un `</body>` o la barra de `/>` |
| `bad format in attribute 'pos'` | Una coma decimal. Ahí dentro, punto |
| «No es un cubo» | Los tres números de `size` no son iguales |
| El cubo no cae | Falta el `freejoint`. Está atornillado |
| `KeyError: … 'cubo'` | El cuerpo o su `freejoint` no se llaman `cubo`. Hay que nombrar los dos |
| `operands could not be broadcast together` | Restas dos tablas de distinto largo. Postes y huecos: compara con `tabla[1:, 2]` |
| Velocidades positivas al caer | Has restado al revés. Es después menos antes |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| XML | La nota del decorado. Describe, no manda |
| Etiqueta y atributo | `<body pos="0 0 1">`: la cosa, y su letra pequeña |
| Cuerpo y forma | Quién es, y qué aspecto tiene |
| `freejoint` | El permiso para ir a donde quiera |
| `qpos` y `qvel` | Dónde está y a qué velocidad va: el estado |
| Contacto | Un punto donde dos cosas se tocan |
| Velocidad media | La de todo el tramo. Coincide con la de la mitad |
| Derivada | La velocidad con las dos medidas pegadísimas |
| Estroboscópica | Varios instantes en una sola foto |

Todo esto vuelve: el XML, para montarle el ojo a la mano (2.4) y el tacto (4.1); la velocidad, como freno para que el dedo no se pase (2.2); el valle de la cámara, al limpiar sensores (4.2); y las dos fotos, en el 5.3 y el 6.4.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y demostración | Recuadro y Parte 1; por dentro, Parte 10 |
| 3. Un mundo es un texto | Parte 2 |
| 4. Dejarlo caer, y apuntarlo todo | Parte 3 |
| 5. La velocidad, sin preguntársela a nadie | Partes 4 y 5 |
| 6. La velocidad con los ojos | Parte 6 |
| 7. Adelantarse | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 1.1 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10, 11 y 12 |

Unas dos horas. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: una foto de un tren en una estación, con las puertas abiertas. Alguien te pregunta si llega o si se va. Y tú, en vez de mirar más fuerte, contestas: «enséñame la siguiente».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La siguiente es la de C1.1, y va de una pregunta que tuvo a la gente rascándose la cabeza muchos siglos: si en un instante no pasa tiempo, ¿cómo puede algo ir deprisa **en un instante**? Se contesta con un dibujo de un cuadrado que crece. Si algo de esta carta te ha hecho frenar, apuesto por las dos rebanadas que se restan. Hazlo con seis números en un papel, y se acabó el misterio.
