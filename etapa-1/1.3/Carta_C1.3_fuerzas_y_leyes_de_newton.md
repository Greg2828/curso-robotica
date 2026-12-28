# Carta del cuaderno C1.3

## Tres frases

*Para leer antes de abrir `C1.3_fuerzas_y_leyes_de_newton.ipynb`. Va después de la carta de P1.3.*

---

Querido nieto:

Vas de pie en el autobús, sin agarrarte. El conductor frena. Y sales lanzado hacia delante.

¿Quién te ha empujado?

Mira detrás de ti: no hay nadie. Nadie te ha tocado. Y sin embargo ahí vas, a los brazos de una señora con bolsas. Durante casi dos mil años, las personas más listas del mundo dieron explicaciones muy complicadas para cosas como esta. Hasta que en 1687 un inglés huraño publicó tres frases. **Tres.** Con ellas se calcula cómo cae una manzana, cómo da vueltas la Luna y cómo tienen que moverse los dedos de un robot.

En P1.3 usaste la segunda. Hoy vamos a por las tres, despacio, porque la primera va contra todo lo que has visto en tu vida, y la tercera es la razón de que puedas **sentir** esta carta en las manos.

Una hora de lectura. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P1.3:** aceleración = fuerza / masa. La masa es del cubo y no cambia. El peso es masa por gravedad. El cubo solo nota la suma de las fuerzas, con sus signos.
>
> **De P1.2:** tus dos líneas: velocidad nueva, y con ella, posición nueva.
>
> **De C1.1:** una velocidad se saca de dos fotos. El ojo solo da filas o columnas enteras, y al dividir entre un tiempo pequeño ese redondeo se agranda.
>
> **De C0.3:** despejar es mover la balanza sin desequilibrarla.

---

## Parte 1 · El muro

El cubo del carril está quieto. Lo empujas durante dos décimas de segundo, y después lo **dejas en paz**. Nadie lo toca.

Antes de seguir leyendo, decide. ¿Se para de golpe? ¿Va frenando poco a poco? ¿Sigue?

![La velocidad del cubo. Crece mientras lo empujan, y cuando dejan de empujarlo se queda plana en 0,8 metros por segundo](imagenes/C1.3_empujar_y_soltar.png)

Se queda **como estaba**. No baja ni un poquito. Si el carril no se acabara nunca, seguiría así hasta mañana. Y hasta dentro de mil años.

Casi todo el mundo dice que se para. Es lo más natural: llevas toda la vida viéndolo. Dejas de empujar el carro del súper y se detiene. Aristóteles, que no era ningún tonto, sacó la conclusión evidente: moverse **gasta** fuerza, y si quieres que algo siga, hay que seguir empujando. Se lo creyó todo el mundo.

> **¿Por qué se para el carro, y no el cubo?**

---

## Parte 2 · Primera frase: las cosas siguen a lo suyo

### 2.1 · El culpable escondido

El carro se para porque **alguien lo frena**. Las ruedas rozan, el suelo roza, los ejes chirrían. El roce está siempre ahí, en todo lo que tocas, y como nunca falta, nunca lo habías visto. Es como el ruido de la nevera: lo oyes cuando se calla.

En el carril no hay roce. Por eso se ve lo que había debajo.

> **Si la suma de las fuerzas es cero, la velocidad no cambia.** Lo quieto sigue quieto. Lo que se mueve sigue moviéndose, en línea recta y a la misma velocidad.

La pregunta correcta nunca fue «¿qué hace que las cosas sigan moviéndose?». Era «¿qué hace que **cambien**?».

Y ahora vuelve al autobús. Nadie te ha empujado hacia delante. Ibas a 40 kilómetros por hora, y has seguido yendo a 40, tan tranquilo. El que ha frenado es el autobús.

### 2.2 · Dos cosas que se usan a diario

**Quieto no quiere decir «sin fuerzas».** Quiere decir que **suman cero**. Un vaso encima de la mesa tiene dos: su peso, hacia abajo, y el empujón de la mesa, hacia arriba. Dos personas tirando igual de una cuerda. La cuerda no se mueve, y pregúntale a la cuerda si no pasa nada.

**Si algo cambia de velocidad, hay una fuerza.** Aunque no la veas. Esta es de oro para un robot. Si un dedo iba bajando y de pronto frena, sin que nadie se lo haya ordenado, es que **ha tocado algo**. No hace falta ver qué. La primera ley ha hecho de detective.

---

## Parte 3 · Segunda frase: cuánto cambian

### 3.1 · Letra a letra

$$F = m \cdot a$$

«Efe igual a eme por a».

- $F$ es **la suma** de todas las fuerzas, con sus signos. No «la fuerza que hago yo». La suma. La mitad de los errores de física del mundo salen de olvidar esa palabra.
- $m$ es la masa, en kilos.
- $a$ es la aceleración que resulta.

Pon las unidades y verás lo que es un newton: kilos por metros por segundo, cada segundo. La fuerza que hace que **un kilo** gane **un metro por segundo en cada segundo**. Ya no es una palabra rara: es una frase.

### 3.2 · Tres preguntas en una

Es una balanza, y se puede despejar para cualquiera de las tres letras. Cada una contesta a una pregunta de la vida:

| Lo que preguntas | Despejada | ¿Quién lo pregunta? |
|---|---|---|
| ¿Cómo va a responder? | $a = F / m$ | Tu simulador |
| ¿Cuánta masa tiene? | $m = F / a$ | La mano que pesaba mirando |
| ¿Cuánto tengo que empujar? | $F = m \cdot a$ | **Un robot, todo el rato** |

La tercera es la suya. Un robot quiere que algo se mueva **de cierta manera**, y tiene que decidir qué fuerza hacer. Lo que tú hacías con el cartón de leche.

*(El «Tu turno 1» es esa pregunta. Un cubo de 0,3 kilos, de parado a 2 metros por segundo, en una décima. Dos pasos: ¿qué aceleración es esa? Gana 2 en una **décima**, así que en un segundo entero ganaría veinte. Y después, por la masa. Sale lo que cuesta sostener poco más de medio kilo en la palma.)*

### 3.3 · El hueco de C0.1, relleno

¿Te acuerdas de la línea de la nevera, $s_{t+1} = f(s_t, a_t)$? «El estado de mañana es una función del de hoy y de lo que hagas». Allí te dije que dentro de esa $f$ había una parte que necesitaba física, y que llegaría en la etapa 1. **Ha llegado.** Un paso de simulador, entero:

1. **Suma** todas las fuerzas.
2. **Aceleración** = suma / masa.
3. Velocidad nueva = velocidad + aceleración × paso.
4. Posición nueva = posición + velocidad nueva × paso.

Los dos últimos los escribiste en P1.2. Los dos primeros son de hoy. No hay más. En los temas que vienen solo va a cambiar **qué fuerzas** entran en el punto 1: un péndulo, un muelle, un motor. El resto no se toca nunca.

---

## Parte 4 · Lo que miente una báscula

### 4.1 · Newtons disfrazados

Súbete a la báscula del baño. ¿Qué mide? No tu masa: no puede verla. Mide **cuánto la aprietas**. Una fuerza, en newtons. Y luego, en la pantalla, pone kilos.

¿Cómo lo hace? Divide entre 9,81. Da por hecho que estás en la Tierra. Es un traductor que solo ha viajado a un país.

*(El «Tu turno 2» se la lleva a la Luna, con una persona de 70 kilos. Primero, con cuántos newtons la aprieta allí. Después, lo que hace la pobre báscula con ese número, sin enterarse de que ha viajado. No ha adelgazado nadie.)*

### 4.2 · En el ascensor

No hace falta ir tan lejos. Métete con la báscula en un ascensor. Esto no está en el cuaderno, y se puede hacer una tarde de lluvia.

Sobre ti hay dos fuerzas: la báscula, que te empuja hacia arriba, y tu peso, hacia abajo. La suma es tu masa por tu aceleración. Despeja lo que empuja la báscula:

> báscula = masa · (g + a)

| El ascensor… | Marca, si tienes 70 kilos |
|---|---|
| está parado | 70,0 |
| **arranca** hacia arriba, a 1 m/s² | 77,1 |
| sube, ya lanzado, **siempre igual** | 70,0 |
| **frena** al llegar arriba | 62,9 |
| se rompe el cable y cae | **0** |

Mira la tercera fila. Subes, y la báscula ni se entera. Primera ley: a velocidad constante no pasa nada. Lo que se nota en la tripa no es la velocidad, es el **cambio**.

Y mira la última. Cayendo a la vez que la báscula, no la aprietas. Marca cero. **Flotas.**

Pues eso les pasa a los astronautas de la Estación Espacial. Mucha gente cree que allí arriba no hay gravedad. A esos 400 kilómetros hay 8,7 m/s²: casi la misma que en tu cocina. Flotan porque **están cayendo**, ellos y la nave juntos, todo el día. Van tan deprisa hacia un lado que, mientras caen, la Tierra se curva por debajo, y nunca llegan.

### 4.3 · ¿Y cómo se pesan ellos?

Con la segunda ley. Se atan a un aparato que tira de ellos con una fuerza conocida, y se mide cuánto aceleran. Masa igual a fuerza entre aceleración. **Lo que hizo tu mano con los cubos.** Funciona en la Luna, en Júpiter y flotando.

> **El peso se nota al levantar. La masa, al mover y al frenar.**

---

## Parte 5 · Un respiro

Las cosas siguen a lo suyo. Solo cambian si las empujan. Y cuánto cambian es fuerza entre masa.

> **Buen sitio para parar.** Falta la tercera, que es la más corta de todas y la que peor se entiende.

---

## Parte 6 · Tercera frase: nadie empuja solo

### 6.1 · El suelo, ese personaje

En P1.3 tirabas de un cubo apoyado, con menos fuerza de lo que pesa, y no pasaba nada. Las fuerzas tienen que sumar cero. Así que alguien pone la que falta:

```text
         ▲ tú: 1 N    ▲ el suelo: lo que falte
         │            │
        ┌──────────────┐
        │    0,2 kg    │        1 + suelo − 1,96 = 0     →     suelo = 0,96 N
        └──────────────┘
               │
               ▼ peso: 1,96 N
```

¿Y cómo sabe el suelo **cuánto** tiene que empujar? Tira con 0,5, y pone 1,46. Tira con 1,5, y pone 0,46. ¿Quién se lo dice?

Piensa en un colchón. Te sientas, te hundes, y en un momento dado dejas de hundirte. ¿Por qué ahí? Porque cuanto más se aplasta, más empuja. Te hundes hasta que empuja justo lo que pesas. Si se sube un niño a tu espalda, os hundís un poco más.

Una mesa es lo mismo. Un colchón durísimo. Debajo de tu taza está hundida una pizca que ningún ojo ve. No calcula nada: **se deja aplastar hasta que empata**. (Y el suelo de MuJoCo también cede un poquito, a propósito. Lo has visto en C1.1.)

![Lo que empuja el suelo según tiras del cubo. Baja en línea recta desde 1,96 hasta cero, y después se queda en cero](imagenes/C1.3_lo_que_pone_el_suelo.png)

A esa fuerza se le llama **normal**. No porque las otras sean raras: en geometría, «normal» es «perpendicular». Sale siempre recta de la superficie, hacia fuera.

Y tiene una manía: **empuja, pero nunca tira**. Mira la gráfica: al llegar a cero, se queda en cero. Cuando el cubo se va, el suelo no lo sujeta. No es pegamento.

*(El «Tu turno 3» es escribirlo. Lo que falta es el peso menos tu fuerza, y nunca por debajo de cero. Para eso conoces el truco del suelo y el techo, `max(0, …)`. La celda lo compara con lo que MuJoCo mide en los contactos, y coincide hasta la milésima. Recuerda ese número: es lo que notará la yema de la mano cuando le demos tacto.)*

### 6.2 · Siempre dos

> **Si una cosa empuja a otra, la otra la empuja a ella, con la misma fuerza y hacia el otro lado.**

El cubo aprieta el suelo; el suelo aprieta el cubo. Empujas una pared con patines, y sales hacia atrás: te ha empujado la pared. Un remo empuja el agua hacia atrás, y el agua, a ti hacia delante. En P1.3, el dedo golpeaba el cubo de medio kilo, y **el cubo frenaba al dedo**.

Aquí todo el mundo se hace un lío, y con razón. Si son iguales y contrarias, ¿no se anulan? ¿Cómo se mueve algo entonces?

No se anulan porque **actúan sobre cosas distintas**. Una empuja al cubo. La otra, al dedo. Para saber qué hace el cubo se suman las fuerzas **sobre el cubo**, y ahí solo está la primera. La otra es problema del dedo.

Te pongo a prueba. Un cubo quieto en el suelo. Su peso tira hacia abajo, la normal empuja hacia arriba, son iguales y contrarias. ¿Son la pareja de la tercera ley?

**No.** Las dos actúan sobre el mismo cubo. La pareja de la normal es lo que el cubo aprieta al suelo. ¿Y la del peso? El planeta tira del cubo… luego **el cubo tira del planeta**. Hacia arriba. Con 1,96 newtons. La Tierra, con la masa que tiene, ni pestañea. Pero ahí está.

### 6.3 · Un choque

El cubo rojo, de 200 gramos, va a 1 metro por segundo contra el verde, de 600, que está quieto. He grabado por dentro lo que pasa en esas milésimas:

![A la izquierda, la fuerza que nota cada cubo durante el golpe: dos curvas iguales, una hacia arriba y otra hacia abajo, de 15 newtons. A la derecha, las velocidades: la del rojo cae de 1 a 0,17, y la del verde sube de 0 a 0,28](imagenes/C1.3_el_choque.png)

**A la izquierda**, la tercera ley en persona. En cada instante, la fuerza del verde es la del rojo con el signo cambiado. Un espejo. La diferencia más grande en todo el choque está en la decimocuarta cifra decimal. El pequeño **no** recibe más fuerza que el grande. Reciben la misma.

**A la derecha**, lo que hace cada uno con ella. El rojo pierde 0,832 metros por segundo. El verde gana 0,277. El rojo cambia **tres veces más**. ¿Por qué? Porque tiene tres veces menos masa. La segunda ley.

Multiplica cada cambio por su masa:

> rojo: 0,2 × (−0,832) = **−0,166**     ·     verde: 0,6 × 0,277 = **0,166**

El mismo número, con el signo contrario. Tenía que ser. Coge la segunda ley y escribe la aceleración como lo que es, «cambio de velocidad entre tiempo». Pasa el tiempo al otro lado:

$$\text{fuerza} \times \text{tiempo} = \text{masa} \times \text{cambio de velocidad}$$

A los dos los han empujado con la misma fuerza durante el mismo tiempo. El lado izquierdo es igual para los dos. Luego el derecho, también.

Lo bonito es lo que **no** hace falta saber. Cuánta fuerza hubo, cuánto duró el golpe, si crujió: da igual. Lo que pierde uno lo gana el otro. Es como un pago en efectivo: no sé en qué billetes, pero lo que ha salido de un bolsillo ha entrado en el otro. A «masa por velocidad» se le llama **cantidad de movimiento**, y en un choque no se pierde ni un céntimo.

*(El «Tu turno 4» es otro choque: el rojo tiene 0,5 kilos, el verde 0,1, y el rojo ha pasado de 1 a 0,815. Calcula cuánto ha perdido el rojo, dáselo al verde y divídelo entre su masa. El ligero saldrá más deprisa que el pesado que le dio. Por eso una pelota va más rápida que la raqueta.)*

### 6.4 · Por qué esto es el tacto

Apoya un dedo en la mesa. Aprieta. ¿Qué notas?

No notas lo que haces tú. Notas que **la mesa te aprieta**. Si no te devolviera el empujón, no sentirías nada: sería como tocar el aire. Sabes que tienes un vaso en la mano porque el vaso te empuja los dedos.

La tercera ley es la razón de que exista el tacto. Una mano sin él tiene que averiguarlo todo mirando. Vamos a ver qué tal le va.

---

## Parte 7 · Una fuerza casi no se ve

### 7.1 · Tres fotos

Para saber dónde está algo basta **una** foto. Para la velocidad, **dos**. Para la aceleración, que es cuánto cambia la velocidad, hacen falta dos velocidades. Con **tres** fotos sale:

```text
   foto 0        foto 1        foto 2
     x0            x1            x2
      └─ velocidad ─┘└─ velocidad ─┘
         (x1−x0)/h      (x2−x1)/h
              └── aceleración ──┘
```

Restas las dos velocidades y divides entre el tiempo, otra vez:

$$a = \frac{\dfrac{x_2 - x_1}{h} - \dfrac{x_1 - x_0}{h}}{h}$$

Tiene mala cara, una torre de fracciones. Desmóntala. Las dos de arriba tienen el mismo $h$ debajo: réstalas juntas. $x_2 - x_1$, menos $x_1 - x_0$. El menos cambia los dos signos del paréntesis: $x_2 - x_1 - x_1 + x_0$. Hay dos $x_1$ quitando:

$$a = \frac{x_2 - 2 x_1 + x_0}{h^2}$$

¿Qué dice? «La primera más la última, menos dos veces la de en medio». Si las tres están igual de espaciadas, sale cero: velocidad constante, nada de aceleración. Lo que mide es **cuánto se aparta la de en medio de estar en medio**.

Pruébala con 0, 1 y 4, los cuadrados: 4 − 2 + 0 = 2.

*(El «Tu turno 5» es la fórmula, con el paréntesis abrazando toda la parte de arriba.)*

### 7.2 · Dividir dos veces

Fíjate en el $h^2$ de abajo. En C1.1, el ojo fallaba en media columna, se dividía entre un tiempo pequeño, y el error se agrandaba. Aquí se divide **dos veces**.

La celda lo prueba. Un cubo de medio kilo, empujado con 1 newton. Su aceleración es 2, clavada, todo el rato. Esto es lo que cree ver el ojo:

![Tres gráficas de la aceleración vista. Con fotos cada 10 milésimas salta entre menos 37 y 37. Con fotos cada 20, entre menos 9 y 18. Con fotos cada 200, va pegada al 2](imagenes/C1.3_tres_fotos.png)

| Fotos cada… | Cree que la aceleración va de… a… |
|---|---|
| 2 milésimas | −916 a 916 |
| 10 | −37 a 37 |
| 20 | −9 a 18 |
| 40 | −2 a 7 |
| 200 | 1,8 a 2,1 |

Es para echarse las manos a la cabeza. Con fotos muy seguidas dice **cualquier cosa**. En la segunda gráfica ni siquiera hay términos medios: 0, 9, −9, 18. Son los únicos valores que puede decir un ojo que cuenta columnas enteras.

Separando las fotos dos décimas, acierta. Pero para entonces han pasado cuatro décimas en total, y lo que querías saber ya ocurrió.

| Para saber… | Fotos | El fallo del ojo se divide entre |
|---|---|---|
| dónde está | 1 | nada |
| a qué velocidad va | 2 | $h$ |
| qué fuerza recibe | 3 | $h^2$ |

### 7.3 · Tres golpes

En P1.3 la mano pesó cubos mirando. ¿No era eso ver una fuerza? Hizo un poco de trampa: la fuerza la **ponía ella**, y la mantuvo quieta más de medio segundo. Con tanto tiempo y sin sorpresas, sí.

Pero las fuerzas del mundo no se están quietas. He repetido el choque del rojo contra el verde tres veces, cambiando solo lo duras que son las caras. Goma, lo normal, y casi piedra:

![A la izquierda, la fuerza de los tres golpes. El duro es un pico de 61 newtons que dura 8 milésimas, el normal llega a 15 y el blando a 5. A la derecha, lo que ve la cámara: tres líneas casi iguales](imagenes/C1.3_tres_golpes.png)

A la derecha, lo que ve la cámara. Las tres líneas van una encima de otra. A la izquierda, lo que ha pasado: **5 newtons, 15 y 61**. El tercero, doce veces más fuerte que el primero.

¿Cómo pueden parecer iguales? Por lo de antes: fuerza por tiempo. Poca fuerza durante mucho rato, o muchísima durante un suspiro. Al final, el cubo se va igual. La cámara te puede decir el **total** del pago. No te dice si ha sido en monedas o de un puñetazo. Le he preguntado con tres fotos bien separadas por la fuerza máxima, y en los tres casos contesta lo mismo: «un newton y medio».

Un huevo aguantaría el primer golpe. El tercero, difícilmente. Y en las fotos son el mismo golpe.

### 7.4 · Lo que le falta a esta mano

**La cámara es muy buena para saber dónde están las cosas. Regular para saber cómo se mueven. Y malísima para saber con qué fuerza se tocan.** Y agarrar es, sobre todo, cosa de fuerza.

Por eso, en la etapa 4, la mano tendrá **otro sentido**. El tacto mide la fuerza directamente, sin restar fotos ni dividir entre nada. Y entonces tendrá un problema nuevo y muy interesante: dos sentidos que no siempre están de acuerdo.

> **La vista dice dónde. El tacto dice cuánto.**

---

## Parte 8 · Los tropiezos de siempre

| El tropiezo | Cómo es |
|---|---|
| «Si no lo empujo, se para» | Se para si algo lo frena |
| «Pesa 2 kilos» | En la frutería vale. En una cuenta, 2 kilos es la **masa**. El peso son 19,6 newtons |
| Una sola fuerza en $F = m \cdot a$ | La $F$ es la **suma**. Al levantar, falta restar el peso |
| $6 / 200$, con la masa en gramos | En kilos: $6 / 0{,}2$ |
| «En un choque, el pequeño recibe más» | Reciben lo mismo. El pequeño cambia más, porque tiene menos masa |
| «Acción y reacción se anulan» | Actúan sobre cosas distintas |

---

## Parte 9 · Lo que está simplificado

- **Todo va en una línea**: arriba y abajo, o a un lado y al otro. Para las fuerzas en diagonal hacen falta vectores, en el 3.6.
- **El carril no roza.** Casi todo roza. Es el 4.4, y ya lo has visto venir.
- **Los cubos no giran.** Si empujas una caja por una esquina, además de moverse da vueltas. Es el par, en el 6.1.
- **Los choques de MuJoCo son un poco blandos.** Cuánto rebota algo depende de un ajuste, y en un robot de verdad hay que medirlo. Que lo que pierde uno lo gana el otro, en cambio, se cumple siempre.
- **Las tres frases fallan** con cosas rapidísimas, cerca de la velocidad de la luz, o diminutas, como un átomo. Para una mano son perfectas.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques A a G y los del cubo y el carril son los de P1.3.

| Orden | Qué hace |
|---|---|
| `empujar_y_soltar()` | Fuerza durante 0,2 segundos y después nada. Dibuja la velocidad |
| `empuje_que_mide_el_suelo(fuerza, masa)` | Espera un segundo a que todo se asiente y suma lo que empuja cada contacto. Un cubo apoyado toca en cuatro puntos, sus esquinas |
| `mujoco.mj_contactForce(modelo, datos, i, una)` | Escribe en la tabla `una` la fuerza del contacto número `i`. El primer número es la normal |
| `choque(masa_rojo, masa_verde)` | Un carril con dos cubos. Devuelve las dos velocidades al cabo de 0,8 segundos |
| `grabar_empujon()` | Empuja y hace una foto **en cada paso**: 301 |
| `vistas[:-2 * k]`, `vistas[k:-k]`, `vistas[2 * k:]` | La tira de fotos deslizada: la primera, la de en medio y la última de cada trío, para todos los instantes a la vez |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Primera ley, o inercia | Sin fuerza, la velocidad no cambia |
| Segunda ley | $F = m \cdot a$, con la **suma** |
| Tercera ley | Quien empuja es empujado |
| Newton | La fuerza que hace que 1 kilo gane 1 m/s cada segundo |
| Fuerza normal | Lo que empuja una superficie, recto y hacia fuera. Nunca tira |
| Equilibrio | Las fuerzas suman cero |
| Cantidad de movimiento | Masa por velocidad. En un choque cambia de bolsillo, no se pierde |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y dejar de empujar | Recuadro y Parte 1 |
| 3. Primera ley | Parte 2 |
| 4. Segunda ley | Parte 3 |
| 5. Peso, masa y básculas | Partes 4 y 5 |
| 6. Tercera ley | Parte 6 |
| 7. La fuerza casi no se ve | Parte 7 |
| 8 y 9. Errores típicos y simplificado | Partes 8 y 9 |
| 10 y 11. Por dentro y palabras | Partes 10 y 11 |

Una hora y tres cuartos. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: un dedo apoyado en una mesa. Parece que el dedo aprieta y la mesa aguanta. Se están apretando los dos.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Los cubos de hoy iban en línea recta. Los dedos no saben ir en línea recta: **giran**. En P1.4 colgamos un peso de una varilla y lo dejamos balancearse, que es lo más parecido a un dedo que hay en toda la física, y también a un columpio. Si algo de esta carta te ha dejado con la mosca detrás de la oreja, seguramente es la pareja del peso. Es normal. Dale una vuelta esta noche: el cubo tira de la Tierra.
