# Carta del cuaderno C2.3

## Lo que cansa es quedarse quieto

*Para leer antes de abrir `C2.3_dentro_de_un_motor.ipynb`. Va después de la carta de P2.3.*

---

Querido nieto:

Vuelves de la compra con una bolsa en cada mano. En el portal te encuentras a la vecina, y te pones a hablar. Un minuto. Dos. Las bolsas no se han movido ni un centímetro. No las has subido ni bajado. Y te arden los brazos.

Ahora cuélgalas del pomo de la puerta. El pomo hace exactamente lo mismo que hacías tú, sostener cinco kilos sin moverse, y puede estar así **cien años**. No se cansa. No gasta nada.

¿Dónde está la diferencia? El pomo aguanta porque es rígido. Tú aguantas porque algo, dentro del músculo, está **gastando** todo el rato para no ceder. Desde fuera no se ve. Por dentro es un horno.

Los motores de una mano robótica son como tú, no como el pomo. Y una mano se dedica a eso precisamente: a coger cosas y a no soltarlas. Hoy abrimos uno encima de la mesa de la cocina, el **XC330-M288-T**, el que lleva de verdad la mano LEAP, con los números de su fabricante. Vas a ver que con cuatro multiplicaciones se adivina cómo se porta.

Una hora de lectura. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P2.3:** el motor tiene un tope, 0,93 N·m. Y `np.clip` recorta un número entre dos topes.
>
> **De C1.4:** un radián son 57 grados, y una vuelta entera, 2π radianes, unos 6,28.
>
> **De C2.2:** la fuerza de giro se mide en newtons-metro. La inercia es lo que se resiste algo a girar.
>
> **De C0.3:** una balanza se despeja.

---

## Parte 1 · El muro

Un motor de estos, bloqueado y apretando con todas sus ganas, hace un trabajo de **cero**. No se mueve nada.

Y mientras tanto se traga **9 vatios**, y si lo dejas, en un par de minutos está a 70 grados y se apaga solo. Con lo que la mano suelta lo que tuviera.

> **¿En qué se le va la electricidad a un motor que no se mueve?**

Para contestarla hay que recorrer el motor entero, de una punta a la otra.

![El camino: fuente, bobina e imanes, reductora, eje y sensor, tornillos y plástico, y la yema](imagenes/C2.3_del_enchufe_a_la_yema.png)

Este es el camino que sigue la fuerza **del enchufe a la yema**. Es el dibujo con que se abre el cuaderno. Todo eso, menos la fuente y la yema, cabe en una caja del tamaño de una nuez que pesa 23 gramos. Lleva dentro el motor, los engranajes, un sensor y un ordenador pequeñito con el control PD. Una mano LEAP lleva **dieciséis** nueces.

Vamos de izquierda a derecha. Cada caja, una parte de esta carta.

---

## Parte 2 · Electricidad, con agua

No se ve, y por eso asusta. Pero se porta como el agua de un pueblo.

Hay un **depósito** en lo alto. Una tubería baja hasta tu casa. ¿Cuánta agua sale del grifo? Depende de dos cosas. De lo **alto** que esté el depósito: más alto, más empuja. Y de lo **estrecha** que sea la tubería: más estrecha, menos pasa.

| Agua | Electricidad | Se mide en |
|---|---|---|
| La **altura** del depósito, que empuja | **Voltaje** | Voltios, V |
| El **agua que pasa** cada segundo | **Corriente** | Amperios, A |
| Lo **estrecha** que es la tubería | **Resistencia** | Ohmios, Ω |

Fíjate en que el voltaje puede estar ahí sin que pase nada, como el depósito con el grifo cerrado. Un enchufe sin nada conectado tiene voltaje, y corriente cero.

Escrito con una división:

$$\text{corriente} = \frac{\text{voltaje}}{\text{resistencia}}$$

El doble de altura, el doble de agua. El doble de estrecha, la mitad. Se llama **ley de Ohm**.

¿Y la resistencia de nuestro motor? La hoja no la dice, pero da con qué calcularla: a 5 voltios, con el eje bloqueado, pasan 1,80 amperios. Se despeja la balanza: 5 / 1,80 = **2,78 ohmios**.

Lo bonito viene ahora. Ese 2,78 lo has sacado de **una sola medida**. ¿Vale para otras pilas? Con 3,7 voltios, 3,7 / 2,78 son 1,33 amperios. El fabricante lo midió, y dice 1,34. Con 6 voltios calculas 2,16, y él midió 2,15.

*(El «Tu turno 1» es esa división, y la celda compara con la hoja.)*

Eso es un **modelo**: mides una vez, y predices lo demás. Es lo mismo que hizo tu mano en P1.2 con la gravedad de un planeta.

---

## Parte 3 · De la corriente a la fuerza

### 3.1 · Un cable y un imán

Coge un cable, hazle pasar corriente, y acércale un imán. El imán **empuja el cable**. No hay truco: el mundo es así.

Eso es un motor. Un cable enrollado muchas veces entre imanes, colocado con maña para que el empujón lo haga girar. Al cable enrollado se le llama **bobina**. El doble de corriente, el doble de empujón. Una regla de tres:

$$\text{fuerza de giro} = 0{,}517 \cdot \text{corriente}$$

El 0,517 es de *este* motor: los N·m que da por cada amperio. Compruébalo: 0,517 × 1,80 = **0,93**. ¡El tope de P2.3! No era un número caído del cielo. Era toda la corriente que cabe por esa tubería con 5 voltios de altura.

Y dale la vuelta, porque vale oro. **Si mides la corriente, sabes con cuánta fuerza aprietas.** Sin ningún sensor de fuerza. El motor lleva ya un medidor de corriente dentro. En la etapa 4, la mano notará así lo que toca.

### 3.2 · El motor que se frena a sí mismo

¿Has llevado una bici con dinamo, de las que rozan la rueda? Pedaleas y se enciende la luz. Ahí no entra electricidad: **sale**. Mueves un imán junto a un cable, y en el cable aparece voltaje. Es lo de antes, al revés.

Pues piensa en un motor girando. Es un cable moviéndose junto a unos imanes. Así que, sin poderlo evitar, hace **las dos cosas a la vez**: gasta electricidad para girar y, por girar, fabrica un poco. Y la que fabrica va **en contra** de la que le llega. Se llama **contravoltaje**, y crece con la velocidad.

En nuestro pueblo sería así: el agua del depósito de arriba cae en otro depósito, y cuanto más deprisa gira el motor, más sube el nivel del segundo. Ya no cuenta la altura del primero. Cuenta **la diferencia entre los dos**.

$$\text{corriente} = \frac{\text{voltaje} - 0{,}59 \cdot \text{velocidad}}{2{,}78}$$

Lo de arriba es la diferencia de alturas. Lo de abajo, la estrechez de siempre. Es la ley de Ohm de la Parte 2, con el nivel del segundo depósito restado.

¿De dónde sale el 0,59? De pensar en el límite. Sin nada que arrastrar, el motor corre y corre hasta que los dos depósitos **se igualan**. Ya no pasa agua, ya no hay empujón, y no puede correr más. La hoja dice que eso ocurre a 81 vueltas por minuto. En radianes por segundo, que es como cuentan las fórmulas:

```text
   81 vueltas por minuto  ×  6,28 radianes por vuelta  /  60 segundos por minuto  =  8,48
```

Y si a 8,48 el contravoltaje vale los 5 voltios enteros, a cada radián por segundo le tocan 5 / 8,48 = **0,59**.

### 3.3 · Fuerza o velocidad

Ahora, tres momentos del mismo motor, a 5 voltios:

| | Velocidad | Contravoltaje | Corriente | Fuerza |
|---|---|---|---|---|
| Parado | 0 | 0 | 5 / 2,78 = 1,80 A | **0,93** |
| A media carrera | 4,24 rad/s | 2,5 V | 2,5 / 2,78 = 0,90 A | 0,46 |
| A tope | 8,48 rad/s | 5 V | 0 | **0** |

*(El «Tu turno 2» son esas dos cuentas, una detrás de otra: primero los amperios, después la fuerza. Cuidado con los paréntesis: primero se resta, y luego se divide.)*

![A la izquierda, la fuerza baja en línea recta desde el máximo, parado, hasta cero a la velocidad máxima, para tres voltajes. A la derecha, el trabajo útil: cero en los dos extremos y máximo a media velocidad](imagenes/C2.3_fuerza_o_velocidad.png)

La gráfica de la izquierda es la que dibuja el cuaderno. Tres pilas, tres rectas. Los puntos gordos son del fabricante, y las rectas pasan por los seis, aunque para calcularlas solo has usado los de 5 voltios. Mucha fuerza parado. Ninguna a toda velocidad. Y en medio, una recta. **Todos** los motores de este tipo son así, del de un coche de juguete al de un robot.

La de la derecha es mía. He multiplicado fuerza por velocidad, que es lo que un motor hace de provecho. Parado, mucha fuerza y nada de provecho. A tope, mucha carrera y nada de provecho. **Donde más rinde es en medio.** Lo sabe tu cuerpo desde que montas en bici: ni atrancado en una marcha dura, ni pedaleando en el aire.

### 3.4 · ¿Y se nota en la mano?

Tres motores giran el nudillo 60 grados. El de cuento, sin límites. El del tope de P2.3. Y el que acabas de escribir, con su contravoltaje.

![El nudillo del índice girando 60 grados. El de cuento llega en 60 milésimas, el del tope en 122 y el de verdad en 238](imagenes/C2.3_tres_motores.png)

| Motor | Tarda | Llega a girar a… |
|---|---|---|
| De cuento | 60 milésimas | 273 vueltas por minuto |
| Con tope | 122 | 100 |
| **De verdad** | **238** | **45** |

Doscientas setenta y tres vueltas por minuto, un motor que no pasa de 81. La mano de cuento hacía cosas **imposibles**. Llevas dos temas viendo una película.

> **La corriente da la fuerza. El voltaje, la velocidad. Y no puedes tener el máximo de las dos a la vez.**

Esto no es una curiosidad. Si un robot aprende en un simulador con motores de cuento, aprenderá gestos preciosos que en la mesa no puede hacer. Es de las causas más tontas, y más frecuentes, de que algo funcione en la pantalla y falle de verdad.

---

## Parte 4 · Una cosa que me chirriaba

Mira otra vez esa tabla. El motor puede llegar a 81 vueltas por minuto. ¿Por qué se queda en **45**?

Me puse a buscar quién lo frenaba. Y era… tu freno. En el simulador, el freno de P2.2 está puesto en la articulación, como si fuera miel en la bisagra. Está ahí todo el rato. Y el motor, que ya tiene la fuerza contada, tiene que gastar parte en vencerla. A 45 vueltas, la fuerza que le queda, 0,41, es justo la que se come el freno (0,086 × 4,75 = 0,41). Empate. De ahí no pasa.

En un motor de verdad el freno no es miel. Es una **línea del programa**: rigidez por lo que falta, menos freno por velocidad. Solo cuando el total está hecho se le aplica el tope. Y al principio del viaje, cuando la rigidez pide 3,7, da igual restarle 0,4: sigue pidiendo de sobra, y el motor da todo lo que tiene.

He repetido la prueba con el freno en su sitio, dentro del motor:

| | El cuaderno | Con el freno dentro |
|---|---|---|
| De cuento | 60 milésimas | 64 |
| Con tope | 122 | 71 |
| **De verdad** | **238** | **147**, a 79 vueltas por minuto |

¿Cambia la lección? Al contrario, la afila. El tope de fuerza, por sí solo, casi no se nota: 71 en vez de 64. Lo que manda es la velocidad, y manda muchísimo. Pero el «cuatro veces más lento» del cuaderno es, en realidad, algo más del doble.

Te lo cuento porque a mí también me engañó, y porque te pasará. Cuando un número sale peor de lo que debería, no te conformes con «será así». Pregunta **quién se está llevando la diferencia**.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Agua que baja de un depósito, un imán que empuja un cable, y otro depósito que se llena en contra cuanto más corres.
>
> Queda la caja de cambios, el horno y un secreto entre el sensor y el ojo.

---

## Parte 6 · La primera marcha

### 6.1 · Un motorcito inútil

Te he engañado un poquito. El motor que hay dentro de la nuez, el de verdad, no hace 0,93 N·m. Hace **0,003**. Y no gira a 81 vueltas por minuto. Gira a **23 328**.

Para levantar un dedo por el nudillo hacen falta 0,077 N·m. Le falta más de veinte veces la fuerza que tiene. Y le sobra velocidad para parar un tren. Es un hámster en su rueda.

¿Qué se hace con un hámster? Ponerle **la primera marcha**.

En una cuesta, en la bici, metes el piñón grande. Pedaleas mucho, avanzas poco, y subes lo que sea. No eres más fuerte. Has cambiado velocidad por fuerza. Una caja de engranajes que hace eso se llama **reductora**. La nuestra es de **288 a 1**: el motorcito da 288 vueltas, y el eje da una.

```text
   fuerza fuera      =  fuerza dentro     ×  288
   velocidad fuera   =  velocidad dentro  /  288
```

*(El «Tu turno 3»: una multiplicación y una división, con el mismo número. La función devuelve las dos cosas, separadas por una coma, como hiciste en Py0.3.)*

| Caja | Fuerza | Velocidad | 60 grados le cuestan… |
|---|---|---|---|
| 1 a 1, sin caja | 0,003 | 23 328 | nada, si pudiera con el dedo |
| 50 a 1 | 0,161 | 467 | 0,02 segundos |
| **288 a 1** | **0,93** | **81** | **0,12** |
| 2000 a 1 | 6,458 | 12 | 0,86 |

Con poca caja, una mano rápida y floja. Con mucha, forzuda y lentísima. Quien la diseñó se puso en medio, y eso ya no se cambia con ningún programa. Multiplica en cada fila la fuerza por la velocidad: sale **siempre lo mismo**. La reductora no regala nada. Cambia.

### 6.2 · Lo que cuesta

- **Roce.** Parte de la fuerza se queda entre los dientes.
- **Se vuelve sorda.** Empuja tú el dedo desde fuera. Para que ceda, tienes que hacer girar el motorcito 288 veces más deprisa. Cuesta mucho. Y si a ti te cuesta moverla, a ella le cuesta notar que la tocas.
- **Holgura.** Entre diente y diente siempre queda un huequecito. Es la Parte 8.

Por eso algunos robots modernos hacen lo contrario: motores grandes, con cajas de solo 6 o 10 a 1. Gastan más. Pero se dejan empujar, y notan el contacto.

---

## Parte 7 · El horno

### 7.1 · En qué se va la electricidad

Vuelve el muro. Un motor bloqueado, a 5 voltios. ¿Cuánto gasta?

Lo que da un salto de agua depende de lo alto que cae **y** de cuánta cae. Con la electricidad es igual. **Potencia**, la energía que se va cada segundo, es voltaje por corriente, y se mide en vatios: 5 × 1,80 = **9 vatios**.

¿Y a dónde van? A mover algo, no, porque nada se mueve. La energía no se pierde por el camino. Así que solo le queda una salida: **calor**. Los nueve vatios enteros. Son los roces de la corriente contra la estrechez del cable, igual que se te calientan las manos al frotarlas. En una nuez de 23 gramos.

Ahí está la respuesta del muro. Al motor le cuesta estar quieto porque su fuerza **es** corriente, y la corriente, al pasar, calienta. Mientras apriete, tiene que pasar. El pomo de la puerta no necesita que pase nada.

### 7.2 · Al cuadrado

¿Cuánto calor da apretar con cierta fuerza? Junta las dos fórmulas. Potencia es voltaje por corriente. Y el voltaje, despejando Ohm, es resistencia por corriente. Pon lo segundo dentro de lo primero:

$$\text{calor} = \text{resistencia} \cdot \text{corriente} \cdot \text{corriente} = \text{resistencia} \cdot \text{corriente}^2$$

La corriente aparece **dos veces**. Y como la fuerza va con la corriente, el doble de fuerza son dos veces el doble de calor: **el cuádruple**.

*(El «Tu turno 4»: primero los amperios que hacen falta para esa fuerza, dividiendo entre 0,517. Después, el calor.)*

| Aprieta con | Calor | Tardaría en pasar de 25 a 70 grados |
|---|---|---|
| **0,93** N·m, el tope | 9 vatios | unos **2 minutos** |
| 0,46, la mitad | 2,2 | 8 minutos |
| 0,23, la cuarta parte | 0,55 | más de media hora |

La última columna es una cuenta a ojo, que hace el cuaderno para el tope y yo he alargado: supone que todo el calor se queda dentro. En la realidad parte se escapa al aire. Con la mitad de fuerza se escapa casi tanto como entra, y el motor puede estar así todo el día. Con el tope, no hay aire que valga.

Mira la tabla con ojos de quien tiene que coger algo mil veces en una jornada. Apretar **el doble de lo necesario** no es ser prudente. Es tener el cuádruple de calor, y una mano que a media mañana se apaga. Coger un huevo con la fuerza justa no es solo delicadeza con el huevo.

### 7.3 · Lo que quiere decir en la práctica

- Los 0,93 son un máximo **de un momento**. La propia hoja lo avisa. No es lo que puede sostener.
- A **70 grados** el motor puede apagarse para no quemarse. Y la mano suelta lo que tenga.
- Dieciséis motores a tope piden 16 × 1,80 = **29 amperios**. La fuente de alimentación se elige pensando en eso. Será en el 14.2.

> **Sostener también gasta. El doble de fuerza, cuatro veces más calor.**

---

## Parte 8 · El defecto que el cuerpo no puede notar

### 8.1 · El huequecito

Coge el volante de un coche viejo, parado, y muévelo un poco a un lado y a otro. Las ruedas ni se enteran. Tienes que girar un par de dedos antes de que empiecen a obedecer. Y si cambias de sentido, otra vez: un par de dedos en balde. A eso se le llama **holgura**, o juego.

Vuelve al dibujo del principio. El sensor está en **el eje del motor**. Después vienen un tornillo que quizá está flojo y una pieza de plástico que cede. De todo eso, el sensor no sabe nada. El ojo mira la última caja: **la yema**.

Vamos a imaginar que entre el eje y el dedo hay 1,5 grados de juego hacia cada lado. ¿Dónde acaba el dedo? Donde estaba, **a no ser que el eje lo arrastre**. Es un perro con correa corta: mientras hay correa, ni se entera de que andas.

```text
   el eje     el dedo puede estar entre…      el dedo
   sube 60        58,5  y  61,5                58,5      lo lleva a rastras, por detrás
   baja 58        56,5  y  59,5                58,5      hay correa: no se mueve
   baja 56        54,5  y  57,5                57,5      se acabó la correa: arrastrado
```

Lee la fila del medio. El eje ha bajado dos grados enteros. El dedo, **ninguno**.

*(El «Tu turno 5» es una línea: dejar el dedo entre `eje - holgura` y `eje + holgura`. Es el recorte de P2.3, `np.clip`. Lo que se recorta es el dedo.)*

### 8.2 · Un número, dos sitios

La celda sube el eje de 30 a 60 y lo vuelve a bajar. En cada parada apunta lo que dice el sensor y en qué fila de la foto ve el ojo la yema.

![La fila donde el ojo ve la yema según lo que dice el sensor. Al cerrar y al abrir salen dos curvas distintas. En 44 grados, la yema está en la fila 108 al cerrar y en la 102 al abrir](imagenes/C2.3_la_holgura.png)

Ve a los 44 grados. Cerrando, el dedo va a rastras por detrás: está en 42,5. Abriendo, va a rastras por el otro lado: está en 45,5. El sensor dice **44 las dos veces**. Y el ojo ve la yema en la fila 108 una vez, y en la 102 la otra.

El mismo número y dos sitios distintos. Con el sensor solo, este defecto es **invisible**. No es que sea pequeño. Es que no hay manera de verlo desde ahí: a él los números le salen perfectos.

Es la primera vez en el curso que el ojo sabe algo del cuerpo que **el cuerpo no sabe de sí mismo**. Quédate un momento con eso. Es la razón de fondo de que le hayamos puesto un ojo a esta mano. Los sensores dicen dónde *deberían* estar los dedos, si todo encajara. El ojo dice dónde **están**.

Un buen ingeniero no elige. Junta los dos: el sensor, rápido y fino, para el control de cada milésima. El ojo, lento y con grano, para corregir de vez en cuando lo que el sensor no puede saber. Lo harás en el 3.9 y en el 4.2.

### 8.3 · Un truco de tornero

¿Y si no tienes ojo? Un tornero viejo me enseñó lo que hacía con una máquina gastada, con más holgura que un pantalón heredado. Nunca llegaba a la medida por el lado que le pillara. Llegaba **siempre por el mismo**. Si se pasaba, no retrocedía hasta el número: retrocedía de sobra, y volvía a entrar por el lado de siempre.

Pruébalo en la figura. Si para ir a 44 vienes siempre cerrando, la yema acaba **siempre** en la fila 108. El hueco sigue ahí. Pero siempre está del mismo lado, y un error que es siempre igual se resta y ya está. Es lo de tu reloj de P2.3, el que atrasaba cinco minutos.

---

## Parte 9 · Los tropiezos de siempre

| El tropiezo | Qué pasa | Cómo es |
|---|---|---|
| «Más voltaje, más fuerza sostenida» | Se quema | La fuerza la da la corriente. El voltaje deja correr más |
| Usar el máximo de la hoja como si fuera lo normal | Motores que se apagan a media tarea | El máximo es para un instante |
| Olvidar los paréntesis | La fuerza sale mal, o negativa | Primero la resta: `(voltaje - contravoltaje) / resistencia` |
| Mezclar vueltas por minuto y radianes por segundo | Todo falla unas 10 veces | Una vuelta por minuto son 0,105 rad/s |
| Fiarse solo del sensor del eje | La holgura no se ve | Mira la yema |

Ese 0,105 es 6,28 entre 60. Una vuelta, repartida en los segundos de un minuto.

---

## Parte 10 · Lo que está simplificado

- **La recta** fuerza-velocidad es un modelo. En la hoja, la curva real se tuerce un poco, por el roce de los engranajes y porque la resistencia sube al calentarse.
- **El 0,59 y el 0,517** deberían ser el mismo número. ¿Por qué? Porque lo que el contravoltaje le quita a la electricidad es justo lo que sale convertido en movimiento, y la energía no se pierde. En un motor perfecto serían idénticos. La diferencia, un 12 %, es lo que se queda por el camino en roces.
- **La holgura** de 1,5 grados es inventada, para que se vea. La hoja no la da. Y en la mano real el peso del dedo suele tenerlo apoyado siempre del mismo lado del hueco. La gravedad le hace el truco del tornero, gratis.
- **El motorcito no pesa nada** aquí. En la realidad pesa, y mucho. Visto desde el dedo, a través de la reductora, su inercia se multiplica por 288 **al cuadrado**: más de ochenta mil. El motorcito es una pluma; visto desde la yema, es un yunque.
- **El freno** está puesto en la bisagra, y no en el programa del motor. Te lo conté en la Parte 4.
- **El ruido** de P2.3 lo sacábamos de una caja que da números casi siempre pequeños, y rara vez grandes. Esa caja tiene nombre, y forma de campana. Es del 2.5.

---

## Parte 11 · Por dentro: el código

De consulta. Los bloques anteriores son los de P2.3.

| Orden | Qué hace |
|---|---|
| `HOJA_DE_DATOS` | Los números del fabricante a 3,7, 5 y 6 voltios: fuerza, amperios, vueltas |
| `girar_60_grados(motor)` | En cada paso le pregunta a **tu** función qué fuerza queda a esa velocidad, y la pone de tope |
| `lo_que_tarda(angulos)` | Hasta la última vez que está a más de 1,5 grados del final |
| `fila_de_la_yema(angulo)` | Coloca el dedo exacto, sin motores, y busca el centro del rojo en la foto |

| En las celdas | Qué es |
|---|---|
| `tras_la_reductora(*dentro, relacion)` | El asterisco abre la pareja y reparte: el primero al primer hueco, el segundo al segundo |
| `camino[::-1]` | La lista, del revés. Bajar por donde se subió |
| `dict(subida)[44]` | Convierte la lista de parejas en un listín, y busca el 44 |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Voltaje | La altura del depósito. Voltios |
| Corriente | El agua que pasa. Amperios |
| Resistencia | Lo estrecho de la tubería. Ohmios |
| Contravoltaje | El que fabrica un motor al girar, en contra del que recibe. La dinamo |
| Reductora | Engranajes que cambian velocidad por fuerza. La primera marcha |
| Potencia | La energía que se va cada segundo. Vatios |
| Holgura | El juego entre piezas que deberían ir juntas |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller, del enchufe a la yema | Recuadro y Parte 1 |
| 3. Electricidad, con agua | Parte 2 |
| 4. De la corriente a la fuerza | Partes 3, 4 y 5 |
| 5. La reductora | Parte 6 |
| 6. Calor | Parte 7 |
| 7. El defecto que el sensor no nota | Parte 8 |
| 8 y 9. Errores típicos y simplificado | Partes 9 y 10 |
| 10 y 11. Por dentro y palabras | Partes 11 y 12 |

Una hora y tres cuartos. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: tú en el portal, con una bolsa en cada mano, quieto, sudando. Y al lado, un pomo de puerta que te mira como si no fuera con él.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hasta ahora, la mano se miraba con una cámara prestada, puesta ahí fuera. En P2.4 le vas a dar **su propio ojo**, y vas a calcular en qué píxel caerá cada yema *antes* de mirar. Si hoy algo se te ha atragantado, será lo del contravoltaje. Piensa en los dos depósitos: no importa lo alto que esté uno, importa lo que se llevan.
