# Carta del cuaderno P3.5

## El interruptor del pasillo

*Para leer antes de abrir `P3.5_la_mano_sabe_donde_esta_su_yema.ipynb`. Va después de la carta de C3.4.*

---

Querido nieto:

Cuando me levanto de noche a beber agua, no enciendo la lámpara, para no despertar a tu abuela. Salgo al pasillo a oscuras. Doy tres pasos. Y la mano va **sola** al interruptor. A la primera. No lo busca por la pared. Llega.

Piénsalo un momento, porque es rarísimo. Mis ojos no ven nada. Y sin embargo mi brazo sabe que, si se estira *así* y se dobla *así*, la punta del dedo acabará *allí*. Lo sabe antes de moverse.

La mano del robot no sabe eso. Hasta hoy ha predicho filas y columnas de una foto. Hoy va a aprender **dónde está su yema en el mundo**. En milímetros. Con los ojos cerrados. Le darás una orden, y ella te dirá: «voy a acabar a 89 hacia delante, 7 a este lado y 183 de alto». Y después se moverá, y será verdad.

Y estrenas herramienta. Llevas dos cuadernos lavando a mano. Hoy llega la lavadora.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 6.

> **Lo que necesitas de antes**
>
> **De P3.4:** una neurona multiplica, suma y dobla. La culpa viaja hacia atrás.
>
> **De C3.4:** las dos culpas que sacaste con lápiz, **40 y 8**. Tenlas a mano.
>
> **De P3.3 y C3.3:** entradas y salidas en desviaciones, lotes, y la bola con inercia.
>
> **De P3.2:** la nota que vale es la de los casos que no ha visto.
>
> **De P2.5:** el recuerdo más parecido, que hoy hace de rival.

---

## Parte 1 · El muro

En P3.4 la red tenía **una** entrada, el cierre del dedo, y **una** salida, la fila. Treinta y siete mandos. Y escribir sus culpas te costó un apartado entero.

Lo de hoy pide más:

- Entran **cuatro** números: las órdenes de los cuatro motores del índice.
- Salen **tres**: hacia delante, hacia el lado y hacia arriba.
- En medio, 64 neuronas en vez de 12.

Cuenta los mandos, como en C3.4. Cada neurona tiene un peso por cada entrada, y un sesgo: 64 × (4 + 1) = 320. Cada salida tiene un peso por cada neurona, y un sesgo: 3 × (64 + 1) = 195. En total, **515**.

¿Podrías escribir tú esas culpas? Sí. Son las mismas tres multiplicaciones, con tablas más grandes. Pero en el 3.8 la red tendrá más capas. Y en el 3.10, otras. Y cada vez que cambies algo, a reescribirlo todo, con un `(z > 0)` esperando a que te lo olvides.

> **¿Puede alguien hacer las culpas por mí, sea cual sea la red, y sin equivocarse?**

---

## Parte 2 · La lavadora

### 2.1 · Lo que hace, y lo que no

Mi madre lavaba en el lavadero del pueblo, de rodillas, con jabón y una tabla. Cuando llegó la primera lavadora a casa, se quedó mirando por el cristal la colada entera, dando vueltas. Y al final dijo: «Pues hace lo mismo que yo». Y era verdad. Mojar, frotar, aclarar, escurrir. Ni un secreto.

**PyTorch** es la lavadora. (Se dice «pai-torch».) Es la biblioteca con la que se entrenan la mayoría de las redes del mundo. Y no hace nada que no hayas hecho ya tú: hacer las culpas hacia atrás, y dar un paso. Pero lo hace deprisa, con cualquier red, y no se le olvida nada.

Te voy a decir por qué hemos lavado dos cuadernos a mano. Porque un día la lavadora hará un ruido raro. Y el que nunca ha lavado a mano no sabrá qué le pasa.

### 2.2 · El tique de la compra

¿Cómo puede calcular las culpas de *cualquier* red, si no sabe cuál vas a escribir?

Con el **tique**. Tú vas echando cosas al carro, y la cajera va apuntando cada línea. Al final tienes el total, y además tienes **cómo se llegó a él**.

PyTorch guarda los números en **tensores**. Un tensor es una tabla de NumPy con tique: se acuerda de todas las cuentas en las que ha participado. Mira la red pequeñita de C3.4, con *x = 2, w = 3, b = −4, v = 5, c = 1*, y la verdad, 9. Mientras tú escribes la salida y el castigo, él va apuntando:

```text
     1.   w × 2               3 × 2       =    6
     2.   … + b               6 − 4       =    2
     3.   codo                codo de 2   =    2
     4.   v × …               5 × 2       =   10
     5.   … + c               10 + 1      =   11
     6.   … − 9               11 − 9      =    2
     7.   al cuadrado         2 × 2       =    4     ← el castigo
```

Y para repartir la culpa, **lee el tique de abajo arriba**. En cada línea sabe qué cuenta se hizo, y para cada cuenta conoce su engranaje, los de C3.4. Al cuadrado: multiplica por 2 × 2 = 4. La resta y la suma: por 1. Por *v*: a *v* le toca lo que le llegó, 4 × 2 = **8**, y hacia atrás pasa 4 × 5 = 20. El codo está abierto: por 1. Y a *w*, lo que le llegó, 20 × 2 = **40**.

Cuarenta y ocho. Digo, cuarenta **y** ocho. Los tuyos.

### 2.3 · Cuatro palabras

- `torch.tensor(3.0, requires_grad=True)`. Un número, y un aviso: «de este querré saber la culpa». Los que no lleven el aviso, como la *x*, son datos, y nadie les echa la culpa de nada.
- `torch.relu(z)`. El codo.
- `castigo.backward()`. «Reparte la culpa hacia atrás». *Backward* es «hacia atrás». Una sola palabra, y dentro va todo tu cuaderno P3.4.
- `w.grad`. La culpa que le ha tocado a *w*. Viene de *gradient*, la cuesta. Se queda **guardada dentro** del mando. Acuérdate de esto, que en la Parte 5 trae cola.

*(El «Tu turno 1» es escribir la salida de esa red, con las letras y no con los números, y pedir las culpas con `backward()`. Tienen que salir 40 y 8. Si salen, no te asombres de la máquina. Asómbrate de ti, que los sacaste con un lápiz.)*

> **Un tensor es una tabla que recuerda de dónde viene. `backward()` recorre ese recuerdo hacia atrás.**

---

## Parte 3 · Quinientos balbuceos

### 3.1 · Dónde, y no en qué píxel

En P2.5 la mano balbuceaba y se hacía fotos. Hoy balbucea y alguien **mide** dónde ha quedado cada yema. Tres números, en milímetros, desde el centro de la palma:

```text
        delante     hacia donde apuntan los dedos
        lado        hacia el meñique
        arriba      alejándose de la palma
```

En el simulador, `donde_estan()` lo sabe con exactitud: el mundo es suyo. En un taller de verdad lo mediría un aparato con varias cámaras alrededor, como los que graban a los actores que luego se convierten en monstruos de película. Es el estéreo de C2.4, con más de dos ojos.

Hace 500 balbuceos para aprender. Y otros 200, con otra semilla, que se guardan bajo llave. Mira uno: con las órdenes 12, 1, 37 y 5 grados, la yema del índice acaba en 89, −7 y 183 milímetros.

Son cinco segundos para los setecientos. ¿Por qué va tan deprisa, si en P2.5 tardaba minutos? Porque hoy **no hay fotos**. Lo caro era dibujar, y no mover.

### 3.2 · Trozos de concha

Si pones un punto en cada sitio donde ha estado cada yema, sale esto:

![Nube de puntos en tres dimensiones. Los puntos de cada dedo no llenan el espacio: forman una lámina curvada, como un trozo de concha](imagenes/P3.5_trozos_de_concha.png)

No están repartidos de cualquier manera. Cada dedo dibuja una lámina curvada, como un **trozo de concha** de los que se encuentran en la playa. Es la superficie que alcanza. El índice no puede llegar a cualquier punto del aire, igual que tú no puedes tocarte el codo derecho con la mano derecha.

Eso es lo que hay que aprender: la forma de esa concha, y qué orden lleva a cada punto.

### 3.3 · Fallar en milímetros

Si la red dice un sitio y la yema está en otro, ¿cuánto ha fallado? La distancia en línea recta. Pitágoras, con un cateto más.

A mano. La red dice (1, 2, 2) y la verdad es (0, 0, 0). Restas: 1, 2 y 2. Al cuadrado: 1, 4 y 4. Sumas: 9. Raíz: **3 milímetros**. Otra: dice (0, 0, 0) y es (3, 4, 0). 9 + 16 = 25, y la raíz, **5**. La media de las dos, **4**.

¿Por qué funciona Pitágoras con tres? Porque se aplica dos veces. Primero en el suelo, con delante y lado: te da la diagonal del suelo. Y después esa diagonal y la altura hacen otro triángulo, puesto de pie. Los cuadrados se van sumando.

*(El «Tu turno 2» es esa cuenta para una tabla entera, con una fila por postura. El orden es el mismo de aquí arriba: restar, cuadrado, sumar **por filas** con `.sum(axis=1)`, raíz, y al final la media. Un paréntesis para cada cosa. Si te sale otro número, casi siempre es que la raíz ha cogido de más o de menos.)*

### 3.4 · Tres rivales

Antes de entrenar nada, saca a los rivales. En las 200 posturas nuevas fallan esto:

| Rival | Qué hace | Falla |
|---|---|---|
| La media | Contesta siempre lo mismo: el centro de la nube | 39,8 mm |
| Las mejores rectas | Lo de P3.3, con cuatro entradas y tres salidas | 8,7 mm |
| El recuerdo más parecido | Lo de P2.5: busca entre sus 500 y contesta lo que pasó | 6,9 mm |

Siete milímetros. El ancho de medio dedo. Con eso no enciendes la luz del pasillo: rascas la pared.

Poner rivales **siempre, y antes**, es una vacuna. Si entrenas primero, te enamoras de tu red, y cualquier número te parece bonito. Si la red no gana con claridad a un rival tonto, no merece la pena.

---

## Parte 4 · El tren

En PyTorch una red se monta como un tren, enganchando vagones:

- `torch.nn.Linear(4, 64)`. Una capa que recibe 4 números y da 64. Dentro lleva sus pesos y sus sesgos, puestos **al azar**, como en P3.4. *Linear*, porque hace rectas.
- `torch.nn.ReLU()`. El vagón de los codos. No tiene ni un mando: solo dobla.
- `torch.nn.Sequential(a, b, c)`. El tren entero. Lo que sale de un vagón entra en el siguiente. *Sequential*, uno detrás de otro.

```text
   4 órdenes ──►[ Linear 4→64 ]──►[ ReLU ]──►[ Linear 64→3 ]──► 3 milímetros
                   320 mandos       0 mandos      195 mandos          total: 515
```

Hay una regla de ferroviario: **lo que sale de un vagón tiene que caber en el siguiente**. Si el primero da 64, el tercero recibe 64. Si pones 32 en uno y 64 en otro, el enganche no cierra, y sale un mensaje rojo que habla de formas de tablas (*shapes*).

*(El «Tu turno 3» es una función que monta ese tren con las medidas que le des: `entradas`, `neuronas` y `salidas`. Escribe los tres vagones con esos nombres en vez de con números. El corrector le cuenta los mandos: tienen que ser 515.)*

La red ya existe. Con sus 515 números al azar. No sabe absolutamente nada. Es el recién nacido.

---

## Parte 5 · Entrenar

### 5.1 · Un puñado, y otro, y otro

¿Has estudiado alguna vez con tarjetas? Una cara, la pregunta. La otra, la respuesta. Coges un puñado, te preguntas, miras en qué has fallado, corriges. Coges otro puñado. Cuando has pasado por todas, las barajas y vuelta a empezar.

La mano tiene 500 tarjetas. Una cara, las cuatro órdenes. La otra, los tres milímetros. Los puñados son de 32: los **lotes** de C3.3. Y una vuelta completa a la baraja se llama una **época**.

500 entre 32 son 15 puñados enteros, y uno a medias con las 20 que sobran. O sea, 16 lotes, 16 pasos por época. Le daremos 150 épocas.

### 5.2 · Los cinco pasos

Con cada lote, siempre lo mismo:

| | La orden | Qué hace |
|---|---|---|
| 1 | `optimizador.zero_grad()` | Borra las culpas del lote anterior |
| 2 | `red(zx[lote])` | La red **predice** |
| 3 | `((prediccion − zy[lote]) ** 2).mean()` | El **castigo**: la media de los fallos al cuadrado |
| 4 | `castigo.backward()` | Reparte la **culpa** |
| 5 | `optimizador.step()` | Da un **paso** con todos los mandos |

Son los tuyos de P3.4: hacia delante, castigo, hacia atrás, paso. Solo el primero es nuevo.

Apréndete esta lista como la tabla del siete. Con estas cinco líneas, **las mismas**, se entrena una red de miles de millones de mandos. Cambia lo de alrededor. El corazón es este.

### 5.3 · Borrar la pizarra

¿Por qué hace falta borrar? Porque `backward()` no *pone* la culpa en cada mando. La **suma** a la que hubiera.

En el bar de mi calle apuntan la cuenta de cada mesa en una pizarra. Imagina un camarero que no la borra nunca. A la primera mesa le cobra lo suyo. A la segunda, lo suyo **más lo de la primera**. A la décima le cobra la merienda de todo el barrio.

Lo he probado. La misma red, los mismos datos, y sin la línea del `zero_grad()`:

| | Falla en posturas nuevas |
|---|---|
| Con los cinco pasos | entre 0,8 y 0,9 mm |
| Sin borrar las culpas | entre 48 y 54 mm |
| Contestar siempre la media, sin red ninguna | 39,8 mm |

Una línea. Y la red acaba **peor que no tener red**. No hay mensaje de error, porque para PyTorch sumar culpas es legítimo: a veces se quiere hacer. Cuando un entrenamiento se vuelva loco, mira primero la pizarra.

### 5.4 · El que da los pasos

El **optimizador** es quien decide cómo de grande es cada paso. Usaremos **Adam**, que es el más usado del mundo. Tiene dos ideas dentro. La primera ya la conoces: es la bola con inercia de C3.3, que no hace caso de un lote suelto, sino de por dónde le vienen empujando los últimos.

La segunda es nueva. Imagina una excursión con niños de cinco y de quince años. Si todos dan zancadas iguales, o los pequeños van arrastrados, o los mayores se duermen. Adam le da **a cada mando su zancada**. Se fija en cómo de grandes suelen ser las culpas de ese mando, y divide entre eso.

Un ejemplo. Dos mandos: a uno le llegan culpas de 100, y a otro de 0,01. Con un paso normal de 0,005, el primero se mueve 0,5, y el segundo, 0,00005. Diez mil veces menos: no se entera de la clase. Adam divide cada culpa entre su tamaño habitual: 100 entre 100, y 0,01 entre 0,01. Los dos salen a 1. Y los dos se mueven **0,005**. Importa hacia dónde apunta la culpa, y si es constante. No lo que grita.

Es otra manera de curar el cañón de C3.3, el valle estrecho donde una rueda iba a saltos y otra a paso de tortuga.

*(El «Tu turno 4» son los pasos 2 a 5. Los tienes en la tabla. Fíjate en dos cosas. Los datos se llaman `zx` y `zy`, con zeta, porque ya vienen en desviaciones. Y de los dos hay que coger solo **el lote**: `zx[lote]` y `zy[lote]`. Si en uno se te olvida, comparas 32 predicciones con 500 respuestas.)*

---

## Parte 6 · Menos de un milímetro

### 6.1 · La intendencia

Alrededor de esas cinco líneas falta lo de siempre, y el cuaderno te lo da hecho. Léelo una vez con calma:

1. Pasa entradas y salidas a **desviaciones**. Los grados y los milímetros se quedan en la puerta.
2. Las convierte en tensores.
3. Monta el tren y contrata a Adam.
4. Repite la época 150 veces, y va apuntando dos errores: en los suyos, y en los nuevos.
5. Devuelve… **una función**.

Eso último extraña. `entrenar` no devuelve la respuesta: devuelve `predecir`, que es *cómo contestar*. Es como ir al cerrajero. No te vas con la puerta abierta: te vas con una **llave** que la abre cuando quieras. Esa llave lleva dentro la red, y las medias y desviaciones con las que se entrenó. Le das grados, los traduce, pregunta a la red, y te traduce la respuesta a milímetros.

### 6.2 · El resultado

Unos seis segundos en la Raspberry. En las 200 posturas que no ha visto en su vida falla:

> **0,90 milímetros**

El recuerdo más parecido, 6,9. Las rectas, 8,7. Con los mismos 500 balbuceos. Ni uno más.

Y mira las dos curvas, a la izquierda:

![A la izquierda, con 500 balbuceos, las dos curvas bajan juntas y no se distinguen. A la derecha, con 15, la de los suyos baja a cero y la de los nuevos se queda en 12 milímetros](imagenes/P3.5_dos_curvas.png)

Hay dos. No se distinguen, porque van una encima de la otra. La azul es lo que falla en los balbuceos que ha estudiado. La naranja, en los que no. (En el cuaderno la segunda es roja.) Que vayan juntas quiere decir algo precioso: **lo que cree que sabe, y lo que sabe, es lo mismo**.

> **Buen sitio para parar.** PyTorch lleva el tique de las cuentas y lo lee hacia atrás. La red es un tren. Cinco pasos por lote, y la pizarra se borra. Y la yema, a menos de un milímetro.
>
> Lo que queda es más corto, y trata de cuándo **no** fiarse.

---

## Parte 7 · Saberse el examen del año pasado

### 7.1 · Quince

¿Y si la mano hubiera sido vaga? La misma red, los mismos 515 mandos, y solo **quince** balbuceos. (Con más vueltas, 1 500, para que dé un número parecido de pasos.) Es la gráfica de la derecha, la de aquí arriba.

| | En los suyos | En posturas nuevas |
|---|---|---|
| 15 balbuceos | 0,00 mm | 11,79 mm |
| 500 balbuceos | 0,71 mm | 0,90 mm |

**Cero coma cero cero.** En los suyos es perfecta. Mejor que la hermana de los 500. Y en los nuevos falla más de diez veces más.

¿Te acuerdas de la recta de los dos puntos, en P3.2? Dos datos y dos mandos: pasaba por los dos y no sabía nada. Esto es lo mismo, en grande. Quince ejemplos son 45 números que acertar, y ella tiene 515 mandos. Le sobra sitio para **aprendérselos de memoria**.

Se llama **sobreajuste**. En inglés, *overfitting*. Es el fallo más famoso de la inteligencia artificial, y es saberse el examen del año pasado.

### 7.2 · Cómo se reconoce

La curva azul baja, baja, baja, tan bonita. Y no avisa de nada. Solo se nota mirando la otra. **Cuando las dos se separan, la red está memorizando.** Por eso hay que dibujar siempre las dos. Quien te enseñe solo la azul, o no sabe, o te está vendiendo algo.

> **Mira siempre las dos curvas. Si se separan, la red está memorizando.**

### 7.3 · ¿Y cuántos hacen falta, entonces?

Entre quince y quinientos hay mucho campo. Lo he medido, con el recuerdo más parecido al lado:

![Error según cuántos balbuceos, de 5 a 500. La red empieza peor que el recuerdo con cinco, y a partir de quince le gana cada vez por más](imagenes/P3.5_cuantos_hacen_falta.png)

| Balbuceos | La red | El recuerdo más parecido |
|---|---|---|
| 5 | 30,7 mm | **26,3 mm** |
| 15 | 11,8 | 19,6 |
| 60 | 2,9 | 12,2 |
| 250 | 1,1 | 8,5 |
| 500 | 0,9 | 6,9 |

Hay dos cosas que me gustan de esta tabla.

Con **cinco** gana el recuerdo. Cuando casi no has vivido, más vale repetir lo que pasó que ponerte a sacar teorías.

Y con **quince**, la red que se lo aprende todo de memoria… ya le gana. Está sobreajustada, sí, y aun así entiende más que el que solo recuerda. Sobreajuste no quiere decir «no sirve». Quiere decir que **no sabe tanto como cree**.

---

## Parte 8 · La cruz que espera

Ahora se junta todo. La red dice dónde estará la yema, en milímetros. Y en P2.4 escribiste una fórmula que, dado un sitio del mundo, dice en qué píxel se ve. Una detrás de otra:

```text
   orden ──►[ la red ]──► milímetros ──►[ tu fórmula de P2.4 ]──► píxel de la foto
```

El cuaderno dibuja una cruz en ese píxel **antes de que la mano se mueva**. Y luego la mueve:

![Arriba, tres fotos con una cruz blanca dibujada en el aire, lejos de la yema roja. Abajo, las mismas tres cruces, y la yema roja ha llegado debajo](imagenes/P3.5_la_cruz_espera.png)

Arriba la cruz está sola, en medio de la nada. Abajo ha llegado la yema. **La cruz espera, y la yema va hacia ella.** La mano se está imaginando su propia foto.

De media, la cruz queda a **1,7 píxeles** del centro de la mancha roja. Y ni siquiera esos son culpa de la red. La cruz señala el **centro de la pieza**, y el ojo solo ve la cara que mira hacia él. Es lo que descubriste en P2.4: de una yema gorda, la cámara nunca ve el corazón, solo la piel de este lado.

---

## Parte 9 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?**

Las cuatro **órdenes**. Ojo: lo que se manda, y no lo que pasa. Si el dedo choca con algo a medio camino, ella no se entera. Seguirá diciendo que la yema está donde debería.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Por primera vez, algo que se parece mucho a la verdad. La *prueba 1* mueve cada motor 5 grados, y compara lo que ella espera con lo que pasa:

| Motor del índice | Cree que la yema se mueve | Se mueve |
|---|---|---|
| nudillo | 9,9 mm | 10,1 mm |
| lado | 5,8 | 5,9 |
| medio | 6,3 | 6,0 |
| punta | 3,4 | 2,9 |

Sabe que un grado en el nudillo cunde más que uno en la punta. Y sabe cuánto. Es la caña de pescar: si giras la muñeca, la punta de la caña barre medio río. Si doblas solo el último palmo, casi nada. **Nadie le ha dicho lo que mide un hueso.**

Y en la *prueba 2*, dos cosas que cree y no son verdad.

Cree que está **sola en el mundo**. Si el índice se echa de lado y empuja al corazón, falla 5,6 milímetros. Seis veces más de lo normal. El vecino estorba, y ella no sabe que tiene vecinos.

Y cree que sabe lo que hay **más allá de lo vivido**. Con el dedo más doblado que nunca falla **75,9 milímetros**. Siete centímetros y medio. Y lo dice igual de tranquila. Ni ha visto posturas tan cerradas, ni sabe que ahí el dedo se topa con la mano.

¿Se estropea de golpe, o poco a poco? He ido empujando solo el nudillo, grado a grado, más allá de los 75 que practicó:

![El error se queda en torno a un milímetro dentro de lo vivido y hasta diez grados más allá, y después crece cada vez más deprisa](imagenes/P3.5_fuera_de_lo_vivido.png)

Los primeros diez grados de fuera los salva con nota. Prolonga la concha, y la concha sigue más o menos por ahí. Luego se tuerce: a 20 grados falla 5,8 milímetros, y a 30, trece y medio. **No hay ninguna campana que suene al cruzar la raya.** Los primeros aciertos de fuera son los peligrosos, porque te dan confianza.

**3. ¿Cómo decide?**

Con 64 dobleces. Cada postura enciende unas neuronas y apaga otras, y la respuesta es la suma de las encendidas.

**4. ¿Qué ha cambiado dentro al aprender?**

515 números. Ocupan menos que una foto pequeña de tu álbum. Y con ellos contesta a **infinitas** órdenes, casi todas sin estrenar.

¿Habrá ahí dentro algo parecido a un hueso? ¿Una articulación? Parece pregunta de sobremesa, y es muy seria. En el 3.10 la contestaremos. Con pruebas, no con opiniones.

**5. ¿Qué ayuda necesita ahora?**

Que le partan bien el problema. La *prueba 3* entrena **una sola red** con los 16 motores y las 4 yemas a la vez. En el índice falla 3,5 milímetros, en vez de 0,9.

¿Es porque tiene que aprender más cosas? No solo. He probado a pedirle **nada más que el índice**, y a ir dándole motores que no pintan nada:

| Lo que se le da a la red | Falla en el índice |
|---|---|
| Los 4 motores del índice | 0,9 mm |
| Los del índice y los del corazón, 8 | 1,4 mm |
| Los 16 de la mano | 2,5 mm |

Le he dado **más información**, y lo hace peor. Porque ella no sabe que el pulgar no mueve el índice. Tiene que descubrirlo. Y con 500 ejemplos siempre hay casualidades: tres veces que el pulgar estaba doblado y el índice acabó lejos. Es el gallo que saca el sol, de P3.1.

Es como preguntar el camino en una plaza donde contestan dieciséis personas a la vez, y solo cuatro son del pueblo. **Partir bien el problema es ayudar.** Y vale tanto como tener más datos.

---

## Parte 10 · Dónde está hoy el aprendizaje

En esta etapa has construido tres maneras de saber la misma cosa. Ponlas en fila:

| | Lo que guarda | Con 500 balbuceos falla |
|---|---|---|
| El recuerdo más parecido | Las 500 experiencias, enteras | Casi 7 mm |
| Las mejores rectas | 15 números | Más de 8 mm |
| La red | 515 números | Menos de 1 mm |

El primero lo recuerda todo y no entiende nada. Las segundas resumen tanto que se dejan la curva fuera. La red encuentra **la forma**.

(¿De dónde salen los 15? Tres salidas, y cada una con sus cuatro pesos y su sesgo: 3 × 5.)

**¿Y un bebé?** También pasan una época de sobreajuste. El que ha aprendido a abrir **esa** puerta, la de su cuarto. Lo llevas a casa de los abuelos, le pones delante otra manilla, y se queda mirándola. La cura es la misma que para la red: ver muchas puertas.

**Dónde falla la comparación.** Un niño ve **una** jirafa en el zoo, y ya reconoce jirafas toda la vida. En un cuento, de peluche, de lado y con bufanda. Una red necesita muchísimas. Cómo se aprende tanto de tan poco sigue sin saberse del todo.

---

## Parte 11 · El hito

**Menos de 3 milímetros de error en posturas nuevas, con 500 balbuceos.**

Con tu código se entrena una red para **cada dedo**. Luego se hacen 100 posturas nuevas, recién salidas del horno, y se examina a las cuatro. Pide menos de 3 milímetros en cada una, y menos de la **mitad** que el recuerdo más parecido. Sale esto:

| Dedo | La red falla | El recuerdo más parecido |
|---|---|---|
| índice | 0,88 mm | 7,4 mm |
| corazón | 0,71 | 6,9 |
| anular | 0,69 | 7,0 |
| pulgar | 0,83 | 7,1 |

Mira el pulgar. Es un dedo raro, sus motores están puestos de otra manera y su concha está en otro sitio. A la red le da igual. Nadie le ha avisado de que era un pulgar.

El hito comprueba antes tu `error_en_mm` con (0, 0, 0) y (2, 3, 6). Hazla de cabeza: 4 + 9 + 36 = 49. Siete.

Las líneas que pueden despistar:

| Línea | Cómo leerla |
|---|---|
| `dtype=torch.float32` | Con decimales de tamaño mediano: unas siete cifras. NumPy usa el doble, y a las redes les sobra |
| `torch.randperm(len(zx)).split(32)` | Una baraja de posiciones, partida en puñados de 32 |
| `with torch.no_grad():` | «Ahora solo la uso. No apuntes el tique». Va más deprisa |
| `mandos.numel()` | Cuántos números hay en ese grupo de mandos. *Number of elements* |
| `.detach()` | Arranca el tique y se queda solo con el número, para poder imprimirlo |
| `sitios.reshape(500, 12)` | Los mismos números, en 12 columnas en vez de 4 filas de 3. Cambia el mueble, no la ropa |

---

## Parte 12 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de siempre.

| Orden | Qué hace |
|---|---|
| `try: import torch` | Prueba a cargar PyTorch, y si no está, instala la versión para procesador, que ocupa mucho menos |
| `donde_estan()` | Pregunta al simulador el centro de cada yema y lo pasa a milímetros |
| `balbucear_midiendo(…)` | Como en P2.5, pero sin fotos. Por eso vuela |
| `a_pixel(punto)` | Tu fórmula de P2.4: restar el ojo, medir hacia su derecha, su arriba y su delante, y dividir entre lo lejos que está |
| `el_recuerdo_mas_parecido(…)` | Tu `recordar` de P2.5, para muchas órdenes a la vez |

---

## Parte 13 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El castigo no baja nada | Falta `optimizador.step()`, o el `backward()` |
| Baja un poco y se vuelve loco | Falta `zero_grad()`. La pizarra del bar |
| `expected Float but got Double` | Falta `dtype=torch.float32` al crear el tensor: unos números son medianos y otros grandes |
| La instalación de PyTorch falla | Pide unos 2 GB libres y conexión. Vuelve a ejecutar la celda. La primera vez tarda unos minutos |

---

## Parte 14 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| PyTorch | La biblioteca que hace las culpas y los pasos por ti. La lavadora |
| Tensor | Una tabla que recuerda las cuentas en las que ha participado. El tique |
| Época | Una vuelta completa a todos los datos. La baraja entera |
| Optimizador | El que da los pasos. Adam es el más usado: a cada mando, su zancada |
| Sobreajuste, *overfitting* | Aprenderse los datos de memoria, y fallar en los nuevos |

Tu `una_epoca` vuelve en el 3.8, en el 3.10, en el 3.11, y en cada red de aquí en adelante. Ir de la orden al sitio se da la vuelta en el 3.7: del **sitio que quiero** a la orden. Las dos curvas serán tu fonendoscopio en el 3.11, para diagnosticar redes enfermas. Y el rival tonto antes de entrenar vuelve en el 5.8, cuando haya que saber si un robot ha aprendido de verdad o ha tenido suerte.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro y Parte 1 |
| 2. PyTorch hace las culpas | Parte 2 |
| 3. Los datos: 500 balbuceos | Parte 3 |
| 4. La red | Parte 4 |
| 5. Entrenar | Partes 5 y 6 |
| 6. Sobreajuste | Parte 7 |
| 7. Lo que ve la mano | Parte 8 |
| 8. La mente del robot | Parte 9 |
| 9. Dónde está el aprendizaje | Parte 10 |
| 10. Hito 3.5 | Parte 11 |
| 11 a 13. Por dentro, problemas y palabras | Partes 12, 13 y 14 |

Dos horas, y cuatro «Tu turno». El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: un pasillo a oscuras. Una mano que sale en la oscuridad, sin tantear, y clic. La luz.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hoy la mano ha aprendido con medidas perfectas, y eso en la vida no pasa. En la carta de C3.5 le ponemos un maestro que **tiembla**, y verás a la red aprenderse hasta las erratas del libro. También verás cómo un alumno puede acabar sabiendo más que quien le enseñó. Si hoy algo se te atraganta, serán las cinco líneas de la Parte 5. Cópialas en un papel, a mano, y al lado de cada una escribe qué parte de tu P3.4 es. Cuando las cinco tengan nombre, ya son tuyas.
