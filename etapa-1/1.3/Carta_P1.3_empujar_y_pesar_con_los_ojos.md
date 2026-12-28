# Carta del cuaderno P1.3

## El cartón de leche

*Para leer antes de abrir `P1.3_empujar_y_pesar_con_los_ojos.ipynb`. Va después de la carta de C1.2.*

---

Querido nieto:

Te ha pasado seguro. Abres la nevera, coges el cartón de leche creyendo que está lleno, y está vacío. El brazo sale disparado hacia arriba. Casi te das con el estante.

Es un accidente tonto y contiene una maravilla. Quiere decir que tu brazo, **antes de tocar el cartón**, ya había decidido cuánta fuerza hacer. Había calculado lo que iba a pesar. Y como el cálculo estaba mal, la fuerza sobró, y salió volando.

Cada vez que coges algo haces esa apuesta. Un vaso, un martillo, un gato dormido. Aciertas casi siempre, y por eso no te enteras. Solo la descubres cuando fallas.

Tu robot tendrá que hacer esa misma apuesta miles de veces. Y hay un problema serio: **cuánto pesa una cosa no se ve**. Un cartón lleno y uno vacío hacen la misma foto. Hoy vas a enseñarle a la mano a averiguarlo. Con los ojos, sin báscula. Tiene truco, y el truco es precioso.

Una hora larga de lectura, con la parada al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C1.2:** si algo sale de parado y su velocidad crece siempre al mismo ritmo $a$, en un tiempo $t$ recorre $\frac{1}{2} \cdot a \cdot t^2$. Es el área del triángulo.
>
> **De P1.2:** la aceleración es cuánto cambia la velocidad en cada segundo. La subida de la paga. Y la mano sabe aprender un número del mundo mirando.
>
> **De P1.1:** un cuerpo de MuJoCo solo se mueve de las maneras que tú le permitas. Una foto no tiene velocidad.
>
> **De C0.4:** proporción directa: el doble de esto, el doble de aquello.

---

## Parte 1 · El muro

El cuaderno se va al espacio. No hay gravedad. Sobre la palma flota un cubo azul de 4 centímetros. El índice recibe una orden, doblarse de golpe hasta 110 grados, y se lleva el cubo por delante. Tres veces. Los tres cubos tienen el mismo tamaño y el mismo color.

![Tres columnas. Arriba, la mano y el cubo azul antes del golpe, idénticas las tres. Abajo, después: el cubo de 20 gramos ya está lejos, el de 100 va por medio camino y el de 500 apenas se ha separado del dedo](imagenes/P1.3_el_mismo_golpe.png)

Mira la fila de arriba. Son tres fotos distintas de tres cubos distintos. Búscales la diferencia. No la hay.

Mira la de abajo. El de 20 gramos ha salido a 7,4 metros por segundo. El de 100, a 3,5. El de medio kilo, a 1,3, y encima ha frenado al dedo.

Y ahora lo raro. Estamos en el espacio: **ahí nada pesa**. Si pusieras el cubo grande encima de una báscula, marcaría cero. Y aun así cuesta muchísimo más moverlo. O sea, que lo que se resiste **no es el peso**. Es otra cosa, que el cubo lleva consigo vaya donde vaya. Se llama **masa**.

*(Letra pequeña. La **orden** ha sido la misma; la fuerza, no. Lo he medido: contra el cubo ligero, el dedo solo consigue empujar unas milésimas antes de que se le escape; con el pesado aprieta más y durante más tiempo. Para entender de verdad qué hace una fuerza hay que ser más limpios. A eso vamos.)*

> **¿Qué le hace exactamente una fuerza a una cosa? ¿Y cómo se averigua una masa si no se ve?**

---

## Parte 2 · Una mesa de *hockey* de aire

### 2.1 · Un solo camino

Un dedo empuja de una forma complicada. Para ver claro, el cuaderno construye el experimento más limpio que se puede imaginar: un cubo que solo sabe ir **hacia la derecha o hacia la izquierda**, sin rozar con nada, y una fuerza que eliges tú.

¿Te acuerdas de esas mesas de los recreativos en las que sale aire por agujeritos y el disco flota? Eso. El cubo no toca la barra gris que tiene debajo: hay una rendija de 6 milímetros. Si la tocara, rozaría, y las cuentas de hoy no saldrían. Te lo enseñaré al final, porque tiene mucha miga.

En el texto del mundo hay dos novedades.

**`<joint name="cubo" type="slide" axis="1 0 0"/>`**

En P1.1 había dos opciones: `freejoint`, suelto del todo, o nada, atornillado al mundo. Entre esos dos extremos están las **articulaciones**, que dan permiso para **un** movimiento. *Slide* es deslizar. Un cajón: entra y sale, y nada más. El `axis` dice en qué dirección, con los tres números de siempre, x, y, z. `1 0 0` es «por la x y solo por la x».

**`mass="0.5"`**

La masa, en **kilogramos**. Medio kilo. Si no la pones, MuJoCo la calcula él, como si el cubo fuera de agua. El de P1.1, de diez centímetros de lado, es justo un litro: un kilo.

*(El «Tu turno 1» es un **ascensor**: un cubo de 250 gramos que solo pueda subir y bajar. Dos líneas, copiadas de arriba y cambiadas. Pregúntate cuál de los tres números es «hacia arriba», y cuántos kilos son 250 gramos.)*

### 2.2 · El newton

Una **fuerza** es un empujón o un tirón. Se mide en **newtons**, N. Ponle cara: sostener en la palma una manzana pequeña, de unos 100 gramos, es hacer **un newton**. Un litro de leche, diez.

En MuJoCo, `datos.body("cubo").xfrc_applied[0] = 1`. El nombre es feo como él solo; son iniciales de «fuerza aplicada desde fuera». La posición 0 es la x. Tú usarás una función más amable, `empujar(fuerza, segundos)`, que mantiene la fuerza ese rato y escribe el diario: tiempo, metros recorridos, velocidad.

---

## Parte 3 · Qué hace una fuerza

### 3.1 · No da velocidad

Un newton contra medio kilo, durante medio segundo. Y salen dos gráficas que ya has visto: una curva que se empina y una recta. **Es la caída**, tumbada de lado.

Mira lo que eso significa. La fuerza no ha puesto el cubo «a una velocidad». Mientras empujas, la velocidad **no para de crecer**, siempre al mismo ritmo: 2 metros por segundo más, cada segundo. Lo que da una fuerza es **aceleración**.

En la hucha: la fuerza no es la paga. Es la subida.

### 3.2 · De qué depende

¿Y por qué 2 y no 7? Se prueba. Primero, el mismo cubo con más fuerza. Después, la misma fuerza con más cubo:

![A la izquierda, el mismo cubo con 1, 2 y 3 newtons: la aceleración es 2, 4 y 6, una recta. A la derecha, 1 newton contra 0,25, 0,5, 1 y 2 kilos: la aceleración es 4, 2, 1 y 0,5, una curva que baja](imagenes/P1.3_fuerza_y_masa.png)

**A la izquierda.** Doble de fuerza, doble de aceleración. Triple, triple. Una recta que sale de cero. Proporción **directa**.

**A la derecha.** Doble de masa, **mitad** de aceleración. Cuatro veces más masa, la cuarta parte. Es la otra proporción, la **inversa**: una pizza entre dos, entre cuatro, entre ocho. La pizza es la misma. Cuanta más gente, menos toca.

Una cosa crece con la fuerza y se reparte entre la masa. ¿Qué operación hace eso?

*(El «Tu turno 2» es escribirlo. Compruébalo con la primera fila de la tabla: 1 newton, medio kilo, y tienen que salir 2. Si te sale 0,5, has multiplicado.)*

Sale una división de dos letras, y es una de las frases más importantes que se han escrito nunca: la **segunda ley de Newton**. De ella sale casi toda la física de este curso.

> **aceleración = fuerza / masa**

Suele escribirse despejada de otro modo, $F = m \cdot a$. Es la misma balanza de C0.3, movida.

### 3.3 · Verla

![Tres carriles, uno encima de otro. Antes, los tres cubos rojos están alineados. Medio segundo después, el de 200 gramos ha recorrido el doble que el de 400, y ese, el doble que el de 800](imagenes/P1.3_tres_carriles.png)

El mismo newton contra 200, 400 y 800 gramos. El de arriba recorre el doble que el de en medio, y el de en medio, el doble que el de abajo. En la foto de la izquierda, nadie sabría decir cuál es cuál.

La fuerza cambia la velocidad. **La masa se resiste a que cambie.** Es un burro terco: no le duele moverse, le duele cambiar de idea.

---

## Parte 4 · Levantar

### 4.1 · Dos que tiran

Coger algo de una mesa no es empujarlo de lado. Es tirar hacia arriba, y ahí hay **otro que tira hacia abajo**: el planeta. Su tirón se llama **peso**.

¿Cuánto tira? Ya lo sabes sin saberlo. En una caída, la aceleración es $g$. Y fuerza es masa por aceleración. Luego la fuerza que está tirando del cubo es:

$$\text{peso} = \text{masa} \cdot g$$

Un cubo de 0,2 kilos pesa, en la Tierra, 0,2 × 9,81 = 1,96 newtons.

¿Y si tiran dos a la vez? El cubo no lleva una lista. No sabe quién tira ni cuántos son. **Solo nota la suma, con sus signos.** Es la cuerda de un juego de tirar: le da igual quién esté a cada lado, se va hacia donde sobre fuerza.

```text
              ▲  tú: +3 N
              │
           ┌─────┐
           │ 0,2 │           suma:         3 − 1,96  =  1,04 N, hacia arriba
           │ kg  │           aceleración:  1,04 / 0,2 =  5,2 m/s²
           └─────┘
              │
              ▼  el planeta: −1,96 N
```

*(El «Tu turno 3» es esa cuenta para cualquier fuerza, masa y planeta: la suma, entre paréntesis, y después entre la masa. Sin el paréntesis, Python divide solo el peso. La celda predice la Luna, Marte, la Tierra y Júpiter, y después lo comprueba. Vas a adivinar lo que pasa en Júpiter antes de tirar.)*

### 4.2 · Cuando no llega

Y si tiras con **menos** de lo que pesa, ¿qué dice tu fórmula? Tira con 1 newton: (1 − 1,96) / 0,2 = −4,8. Negativo. El cubo debería salir disparado hacia abajo. Pero está apoyado en el suelo, y no se va a ninguna parte.

![La aceleración del cubo según la fuerza con la que tiras. Es cero hasta 1,96 newtons, y a partir de ahí sube en línea recta. Una línea de trazos marca lo que diría la fórmula sin contar el suelo](imagenes/P1.3_levantar.png)

Nada. Nada. Nada. Y al pasar de 1,96, de golpe, se mueve.

¿Se ha equivocado la fórmula? No. Te has olvidado de contar a uno. Hay **tres** que empujan: tú, el planeta y **el suelo**, que empuja hacia arriba justo lo que falta para que el cubo no se hunda. En cuanto despega, el suelo ya no lo toca, y las cuentas vuelven a salir con dos. En la carta de C1.3 conocerás a ese tercero, que es un personaje.

> **Cuando una fórmula correcta falla, casi siempre es que falta alguien en la suma.**

### 4.3 · El instante en que despega

Mira otra vez esa esquina de la gráfica. Ahí hay escondida una báscula.

Imagina que la mano agarra el cubo y va tirando **cada vez un poco más**, despacito. No pasa nada, no pasa nada… y en un instante, se mueve. ¿Con qué fuerza estaba tirando justo entonces? Con la que pesa. **Ese instante le dice cuánto pesa.**

Lo he probado, con la cámara vigilando:

![La altura del cubo mientras la fuerza crece. Despega al llegar a 1,96 newtons, pero el ojo no ve la primera fila de movimiento hasta 2,10](imagenes/P1.3_el_instante.png)

El cubo despega con 1,96 newtons. Pero el ojo no lo ve hasta que ha subido una fila entera, y para entonces la mano ya tira con 2,10. Cree que pesa 214 gramos, y son 200.

¿Y si tira con más calma?

| La fuerza crece… | El ojo cree |
|---|---|
| 4 newtons por segundo | 234 gramos |
| 2 | 222 gramos |
| 1 | 214 gramos |
| 0,25 | **205 gramos** |

Cuanto más despacio, mejor. Prueba a levantar algo que no sepas lo que pesa: lo harás igual, sin que nadie te lo haya enseñado. Y tú tienes una ventaja: no esperas a verlo. **Lo notas en los dedos** en el mismo instante. A esta mano todavía le falta eso.

### 4.4 · Entonces, ¿lo pesado cae más deprisa?

Un cubo de 10 kilos pesa cien veces más que uno de 100 gramos. El planeta tira de él con cien veces más fuerza. ¿Cae cien veces más deprisa?

Haz la cuenta de la aceleración: peso entre masa.

> 0,98 / 0,1 = **9,81**     ·     9,81 / 1 = **9,81**     ·     98,1 / 10 = **9,81**

Igual. El planeta tira cien veces más, y el cubo **se resiste** cien veces más. La masa está arriba y abajo en la división, y se va. Por eso en P1.2 la mano aprendió la gravedad sin preguntar cuánto pesaba el cubo: no hacía falta.

En 1971, un astronauta soltó a la vez en la Luna, donde no hay aire, un martillo y una pluma. Llegaron juntos. Aquí la pluma se queda atrás, y ya sabes por culpa de quién: la conociste con el cubo de corcho.

---

## Parte 5 · Masa y peso

> **La masa es del cubo, y no cambia nunca. El peso es cuánto tira de él el planeta en el que esté.**

> **Buen sitio para parar.** Lo que viene es usar todo esto para lo que prometimos: pesar mirando.

---

## Parte 6 · Pesar con los ojos

### 6.1 · Mirar no basta

Delante de la mano hay un cubo rojo, quieto. ¿Cuánto pesa? No está en la foto.

En P1.1 pasó algo parecido con la velocidad, y bastó con mirar **dos veces**. Aquí, no. Mira diez veces, mira cien: el cubo sigue quieto y no dice nada. Es una persona callada. Si quieres saber qué piensa, tendrás que **preguntarle**.

¿Y cómo se le pregunta a un cubo? Con un empujón.

### 6.2 · Del empujón a la masa

El plan es una cadena de tres eslabones, y ya tienes los tres:

```text
 empujo con una       veo cuánto        deduzco su          deduzco
 fuerza conocida  →   avanza        →   aceleración     →   su masa
     (F)                 (d)            a = 2·d / t²        m = F / a
```

**El primero** lo hace el ojo. `empujar_mirando` hace una foto, empuja, hace otra foto, y te dice cuántos **metros ha visto** que avanza y en cuánto tiempo.

**El segundo** es el triángulo de C1.2, al revés. Sabes que $d = \frac{1}{2} \cdot a \cdot t^2$. Conoces $d$ y conoces $t$. Quieres $a$. Se quita el medio multiplicando los dos platos por 2, y se quita el $t^2$ dividiendo:

$$a = \frac{2 \cdot d}{t^2}$$

*(Es el «Tu turno 4». La prueba es una caída en la Tierra: 4,905 metros en 1 segundo tienen que dar 9,81.)*

**El tercero** es Newton, despejado para la masa: $a = F / m$, luego $m = F / a$.

*(El «Tu turno 5». La celda le pone delante tres cubos con masas secretas.)*

Con 1 newton durante 0,6 segundos, esto es lo que le pasa a la mano:

| Cubo | Ve que avanza | Cree que tiene | Tiene |
|---|---|---|---|
| 1 | 31,9 cm | 565 g | 561 g |
| 2 | 53,5 cm | 336 g | 335 g |
| 3 | 102,3 cm | 176 g | 177 g |

Ha pesado tres cubos **sin báscula y sin sensor**. Con un empujón y dos miradas. Ordénalos: el que más avanza es el que menos tiene. A mí esto me sigue pareciendo un truco de magia, y eso que lo he hecho muchas veces.

### 6.3 · Atreverse a empujar

¿Sirve cualquier empujón? El cuaderno pesa el mismo cubo de 800 gramos con fuerzas distintas:

| Fuerza | Avanza | Se equivoca un |
|---|---|---|
| 0,005 N | 0 columnas | No se ha movido: ni idea |
| 0,01 N | 0 columnas | Ni idea |
| 0,02 N | 1 columna | 23 % |
| 0,03 N | 2 columnas | 8 % |
| 0,1 N | 6 columnas | 2 % |
| 1 N | 61 columnas | 1 % |

Con timidez no se aprende nada. Con 0,02 newtons, el cubo ha avanzado de verdad **1,23** columnas. El ojo solo sabe decir 1. Ese cuartito de columna que se pierde es casi una cuarta parte de lo que ha visto. Con un empujón decidido avanza 61,6, dice 61, y medio punto entre sesenta no es nada.

Es la zapatería de P1.2, otra vez: hay que mirar donde las respuestas **se separan**. Allí bastaba con esperar. Aquí eres tú quien hace que se separen.

> **Para aprender de un objeto hay que atreverse a moverlo.**

A elegir qué hacer para averiguar lo que no se sabe se le llama **percepción activa**. En el tema 7.8, la mano elegirá sola cómo tocar.

---

## Parte 7 · Usar lo aprendido

Saber la masa no es para ponerla en una vitrina. Es para **acertar la próxima vez**.

La mano ha dado **un** empujón a un cubo secreto y cree saber su masa. Ahora se le proponen otros tres empujones, con otras fuerzas y otros tiempos, que no ha probado. Antes de darlos, apuesta: «acabará aquí».

*(El «Tu turno 6» junta dos eslabones, ahora hacia delante: la aceleración de ese empujón, fuerza entre masa; y lo que se recorre, medio por aceleración por tiempo al cuadrado.)*

Y acierta. Fíjate en lo que tiene de nuevo. No **recuerda** esos empujones, porque nunca los ha dado. Los ha deducido. En P0.5 tenía un álbum con fotos de posturas y buscaba la más parecida. Eso es memoria. Esto es haber entendido algo del cubo que vale para todo lo que se le haga.

> **Empujar enseña la masa. Y la masa sirve para predecir el siguiente empujón.**

---

## Parte 8 · Dónde se rompe

### 8.1 · Un cubo con dos masas

Todo esto era en la mesa de aire. ¿Y si el cubo **roza**?

He puesto un poco de roce en el carril, como si el cubo fuera por un tablero: 0,3 newtons que siempre van en contra. El cubo tiene 400 gramos. Y se lo doy a pesar a la mano, con varios empujones:

| Empuja con | Cree que tiene |
|---|---|
| 0,2 N | No se mueve |
| 0,5 N | 1023 gramos |
| 1 N | 578 gramos |
| 1,5 N | 498 gramos |
| 2 N | 468 gramos |
| 3 N | 443 gramos |

¡El mismo cubo! Y le salen masas distintas, según lo fuerte que empuje.

Un cubo no puede tener cinco masas. Cuando a la misma pregunta te salen respuestas distintas, no has medido mal: **falta alguien en la suma**. Es lo de la Parte 4.2 otra vez, solo que ahora nadie te avisa de quién es. La mano empuja con 1 newton, pero al cubo solo le llegan 0,7, porque el roce se queda 0,3 por el camino. Ella no lo sabe, y le echa la culpa a la masa.

### 8.2 · Y cómo se arregla, con una recta

¿Se puede salvar? Mira lo que pasa si dibujas los cinco empujones: abajo, la aceleración que ve; en vertical, la fuerza que hizo.

![Dos rectas paralelas. La azul, sin roce, sale de cero. La naranja, con roce, tiene la misma inclinación pero empieza en 0,31 newtons](imagenes/P1.3_con_roce.png)

**Es una recta.** Una recta de C0.5, con su pendiente y su salida:

> fuerza = masa · aceleración + roce

La **pendiente**, cuánta fuerza más hace falta por cada m/s² más, es la masa. Y el sitio donde **empieza**, la fuerza que hay que hacer para que no pase todavía nada, es el roce. Le he pedido a la mano la mejor recta. Le salen **397 gramos** y **0,31 newtons**. Eran 400 y 0,3.

Con un empujón solo, el cubo la engaña. Con varios distintos, se delata: averigua a la vez lo que pesa y lo que roza. Ninguna de las dos cosas se ve en una foto.

Fíjate en qué ha hecho falta: no empujar más veces **igual**, sino empujar **distinto**. Veinte empujones de 1 newton habrían dado veinte veces 578 gramos, y una confianza enorme en un error.

El roce es el tema 4.4. Tú ya sabes cazarlo.

---

## Parte 9 · Dónde está hoy el aprendizaje

En P1.2, la mano aprendió un número **del mundo**. Hoy, uno **de cada objeto**. Pero la diferencia importante está en el cómo:

- Para la gravedad le bastó con **mirar**.
- Para la masa ha tenido que **actuar**.

Es la primera vez en todo el curso que la mano hace algo **para saber**, y no para conseguir algo. Parece un matiz. Es la diferencia entre una cámara de vigilancia y un niño. En el tema 3.1 usará esta misma idea para averiguar cuál de dos manos que ve es la suya: moviéndola.

¿Qué le hemos regalado? La forma de la regla, $a = F/m$. En el tema 6.4, una red con memoria aprenderá a notar el peso de lo que sujeta sin que nadie le haya hablado de Newton. Entonces podrás asomarte dentro y preguntarte si hay algo ahí que se parezca a tu división.

**¿Y el bebé?** También empuja las cosas para ver qué hacen. Pero hay dos diferencias. La primera: él no sabe con cuánta fuerza empuja, y la mano, hoy, sí. Se lo hemos regalado, y un motor de verdad no te lo dice tan claro (tema 2.3). La segunda: él **siente** el objeto en los dedos. A la mano le falta eso, y va siendo hora de echarlo de menos.

---

## Parte 10 · El hito

**Predices la aceleración antes de empujar, y la mano pesa con los ojos cubos que no conoce.**

Con tus cinco funciones, `aceleracion`, `aceleracion_al_levantar`, `aceleracion_vista`, `masa_vista` y `metros_que_avanzara`:

1. Seis predicciones con masas, fuerzas y planetas al azar, tres de lado y tres levantando. Menos del 2 % de error.
2. Pesar mirando cuatro cubos secretos. Menos del 5 %.
3. Apostar dónde acabará cada uno con **otro** empujón, a menos de 5 centímetros, que es medio cubo.

| Línea | Cómo leerla |
|---|---|
| `masa * g * azar.uniform(1.2, 2.5)` | Una fuerza entre 1,2 y 2,5 veces el peso: así siempre despega |
| `[type(o) for o in ojos] != [float, float, float]` | ¿Las tres funciones devuelven números, y no un error ni puntos suspensivos? |
| `visto, segundos = empujar_mirando(…)` | Devuelve también el tiempo, porque un cubo muy ligero llega al final del carril antes de lo previsto y hay que pararlo |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta. Los bloques A a G son los de P1.1.

| Orden | Qué hace |
|---|---|
| `abrir_carril(masa)` | Abre el mundo del carril cambiando la masa en el texto, con `.replace` |
| `empujar(fuerza, segundos)` | Pone la fuerza antes de **cada** paso y escribe el diario |
| `columna()` | La columna donde el ojo ve el cubo. En P1.1 se miraba la fila, porque caía; ahora va de lado |
| `golpe_del_dedo()` | La escena del principio, sin gravedad |
| `ver_carril(texto)` | Monta tu mundo y dice la masa, el tipo de articulación y el eje |
| `carrera(masas, fuerza)` | Escribe un mundo con tres carriles pegando trozos de texto en un bucle |
| `levantar(fuerza, masa, gravedad)` | Deja que el cubo se asiente, tira, y mide cuánto cambia la velocidad en una décima |
| `cubo_secreto(semilla)`, `masa_secreta()` | Una masa al azar entre 100 gramos y 1 kilo, y la respuesta |
| `empujar_mirando(fuerza, segundos)` | Una foto, el empujón, otra foto. Solo mira la posición de verdad para parar antes de salirse del carril |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El cubo no se mueve | Falta el `<joint …/>`, o el eje no es el de la fuerza, o está tocando algo |
| Al levantar salen aceleraciones enormes | Has restado la gravedad sin multiplicarla por la masa, o falta el paréntesis |
| Los ligeros salen pesados, y al revés | Has dividido la aceleración entre la fuerza |
| La masa sale el doble o la mitad | Se te ha perdido el 2 al despejar |
| `ZeroDivisionError` | No ha avanzado ni una columna. Empuja con más ganas |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Fuerza | Un empujón o un tirón. En newtons. Da aceleración |
| Masa | Lo que se resiste a cambiar de velocidad. En kilos. Igual en todas partes |
| Peso | La fuerza con la que tira el planeta: masa por gravedad. En newtons |
| Segunda ley de Newton | $F = m \cdot a$, con la suma de **todas** las fuerzas |
| `slide` | Una articulación de cajón: en línea recta y nada más |
| `xfrc_applied` | En MuJoCo, la fuerza que llega de fuera |
| Percepción activa | Hacer algo para averiguar lo que no se ve |

Newton vuelve en el 2.2, para mover los dedos, y en el 8.4, para mover el brazo con carga. Sumar fuerzas, en el 6.1, para sujetar un cubo boca abajo. Levantar, en el 7.4, con el vaso de agua. Y actuar para saber, en el 3.1, el 6.4 y el 7.8.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y tres cubos | Recuadro y Parte 1 |
| 3. Un carril para empujar | Parte 2.1 |
| 4. Empujar | Partes 2.2 y 3 |
| 5. Levantar | Partes 4 y 5 |
| 6. Pesar con los ojos | Parte 6 |
| 7. Usar lo aprendido | Parte 7 |
| 8. Dónde está el aprendizaje | Partes 8 y 9 |
| 9. Hito 1.3 | Parte 10 |
| 10 a 12. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Unas dos horas. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: una mano delante de una caja cerrada. No la abre, no lee la etiqueta. Le da un empujoncito con el dedo, mira cómo se va, y ya sabe lo que hay que saber.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C1.3 están las tres frases de Newton enteras. La primera dice algo que casi nadie se cree. La tercera explica por qué puedes **sentir** una taza. Y hay tres golpes que el ojo ve iguales y uno de ellos rompe un huevo. Si algo de hoy se te ha resistido, que sospecho del despeje de la Parte 6.2, hazlo con la caída: metros, 4,905; segundos, 1. Tiene que salir un número que ya es amigo tuyo.
