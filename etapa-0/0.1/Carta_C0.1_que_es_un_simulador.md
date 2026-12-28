# Carta del cuaderno C0.1

## El taco de hojas

*Para leer antes de abrir `C0.1_que_es_un_simulador.ipynb`. Necesitas las cartas de P0.1 y Py0.1. De matemáticas, solo sumar y multiplicar.*

---

Querido nieto:

Hay cuadernos en los que se mira y cuadernos en los que se entiende lo que se ha mirado. Los primeros llevan una P, de práctica. Este es el primero que lleva una C, de ciencia.

En P0.1 escribiste una línea, y un dedo subió, se pasó de largo, volvió y se quedó quieto. Te conté que nadie había dibujado ese movimiento, que se calculaba. Lo dije así, de pasada, como quien dice «el pan se hace en el horno». Hoy entramos en el horno.

Y te voy a hacer una promesa concreta. Al final de la Parte 5 habrás hecho **a mano, con una multiplicación y una suma**, la misma cuenta que hace un simulador profesional, y te habrá dado lo mismo que a él. No algo parecido. Lo mismo.

Calcula entre tres cuartos de hora y una hora, con una parada en medio.

> **Lo que necesitas de antes**
>
> **De P0.1:** la orden es lo que pides; el sensor, lo que ha pasado. El motor tira como una goma: mucho si falta mucho, nada si no falta nada. Y si algo sube en la foto, su número de fila baja.
>
> **De P0.1:** la mano, practicando 20 veces, sacó una regla de sus propios intentos y acertó sitios en los que no había estado.
>
> **De Py0.1:** *lo nuevo = lo de antes + un cambio*.

Son justo las tres cosas que te preguntará el cuaderno nada más abrirlo, en un apartado que se llama «¿Te acuerdas?». Contesta de memoria, aunque falles. El esfuerzo de buscar algo en la cabeza lo clava mucho más que volver a leerlo.

---

## Parte 1 · El muro

Suelta un lápiz desde la altura de la mesa. *(Hazlo.)*

Ha caído. No ha tenido que pensar cómo. No ha consultado nada. El mundo real tiene esa suerte: **las cosas ocurren solas**.

Dentro de un ordenador no ocurre nada solo. Si pones un lápiz de números a un metro de altura, ahí se queda, flotando, hasta el fin de los tiempos. No sabe que tiene que caer. Para que caiga, alguien tiene que calcular dónde está un instante después. Y un instante después de ese. Y otro.

Pero ¿cuántos instantes hay en una caída? Aquí está el muro. El tiempo de verdad es **continuo**: entre un momento y otro siempre cabe otro en medio, y entre esos dos, otro más. Son infinitos. Y un ordenador, por rápido que sea, no puede hacer infinitas cuentas.

> ¿Cómo se fabrica un movimiento, que tiene infinitos instantes, con una máquina que solo sabe hacer cuentas de una en una?

La respuesta es una trampa honrada, y es tan sencilla que da un poco de risa.

---

## Parte 2 · El taco de hojas

¿Has tenido de pequeño uno de esos taquitos de papel con un dibujo en cada hoja? En la primera, un muñeco con el pie en el suelo. En la siguiente, el pie un poquito más arriba. Pasas las hojas deprisa con el pulgar y el muñeco anda. Se llaman **folioscopios**.

El muñeco no anda. Hay treinta dibujos quietos. Pero si los cambios de una hoja a la siguiente son pequeños, el ojo rellena los huecos.

Un simulador hace eso. **Corta el tiempo en trocitos y calcula una hoja por trocito.** Renuncia a los infinitos instantes y se conforma con muchos.

Con una diferencia que lo cambia todo. En el taco de papel, un dibujante ha hecho las hojas. En el simulador, **cada hoja se calcula a partir de la anterior**. Tú solo pones la primera. Las demás salen solas, una de otra.

La celda `folioscopio()` te enseña seis hojas del dedo subiendo a 60 grados, una de cada diez:

![Seis fotos de la mano, a los 0, 10, 20, 30, 40 y 50 pasos: el índice sube, se pasa de 60 grados y empieza a volver](imagenes/C0.1_folioscopio.png)

Entre la primera y la última han pasado 50 pasos, una décima de segundo. Menos de lo que tardas en darte cuenta. En ese suspiro, el dedo ha subido como un resorte, se ha pasado de los 60 y ya está volviendo. Es el rebote de P0.1, a cámara lentísima.

---

## Parte 3 · Las tres cosas que hacen falta

Para calcular la hoja siguiente a partir de esta, ¿qué necesito saber? Tres cosas. Vamos a sacarlas una a una, y la primera tiene truco.

### 3.1 · El estado: cómo está todo ahora

Lo primero que uno diría es «dónde está el dedo». El ángulo. Parece suficiente. Vamos a ver si lo es.

Te enseño la foto de un balón en el aire, a dos metros del suelo. Te pregunto: ¿dónde estará dentro de un segundo?

```text
              ○   ← el balón, a 2 metros

   ───────────────────── suelo
```

No puedes contestar. ¿Lo acaban de chutar y sube? ¿Está cayendo? ¿Va hacia la portería o hacia la grada? La foto es la misma en todos los casos. **Con la posición no basta.** Hace falta saber también **hacia dónde va y cómo de deprisa**: la velocidad.

Con las dos cosas, ya sí. Y no hace falta ninguna más: ni quién lo chutó, ni desde dónde, ni hace cuánto. Todo lo que el pasado tenía que decir sobre el futuro está metido en esos dos datos.

A eso se le llama **estado**: *todo lo que hay que saber de ahora para poder calcular lo que viene*. En nuestra mano son dos números por cada articulación, su ángulo y su velocidad. Con 16 articulaciones, 32 números.

Guárdate la definición, que tiene más fondo del que parece. El estado es la línea de salida. Si te falta algo en él, el futuro se te escapa, como con el balón.

### 3.2 · La orden: lo que se pide

Esta ya la conoces: «índice a 60 grados». Es lo único que viene de fuera.

### 3.3 · La regla: cómo pasa el mundo de una hoja a la otra

La regla es la física, escrita como cuentas. Es una máquina: le metes el estado de ahora y la orden de ahora, y saca el estado de la hoja siguiente.

```text
      estado de ahora ──►┌─────────┐
                         │  regla  │──► estado de la hoja siguiente
      orden de ahora  ──►└─────────┘
```

Y ahora viene lo que hace funcionar el taco entero. Ese estado que sale **vuelve a entrar**:

```text
  estado 0 ──► regla ──► estado 1 ──► regla ──► estado 2 ──► regla ──► …
                 ▲                      ▲                      ▲
               orden                  orden                  orden
```

Una sola regla, siempre la misma, aplicada una y otra vez a su propio resultado. De ahí sale un dedo que sube, rebota y se para. De ahí salen, también, las simulaciones del tiempo que hará mañana.

¿Lo reconoces? *Lo nuevo sale de lo de antes.* Es la línea de la caja, la de `fallos = fallos + 1`, vestida de gala.

---

## Parte 4 · Cómo lo escribe un ingeniero

Todo lo de la Parte 3 cabe en una línea:

```text
   sₜ₊₁ = f( sₜ , aₜ )
```

Asusta más de lo que dice. No es una idea nueva: es la frase que acabas de entender, en taquigrafía. Te presento los símbolos uno a uno, y cómo se pronuncian, que es la mitad del miedo.

**t** · Se lee «te». Es el número de la hoja del taco. Hoja 0, hoja 1, hoja 2. Nada más que eso: un contador.

**sₜ** · Se lee «ese sub te». La **s** viene de *state*, estado en inglés. La letrita de abajo es **una etiqueta**, no una cuenta: dice de qué hoja hablamos. s₀ es el estado en la hoja 0; s₇, en la hoja 7. Como cuando en casa se dice «la tía del pueblo»: «del pueblo» no se suma ni se multiplica, solo aclara cuál.

**aₜ** · Se lee «a sub te». La **a** es de *action*, acción. Es la orden que se da en la hoja t.

**f( … )** · Se lee «efe de…». Es la máquina, la regla. Dentro de los paréntesis va lo que entra. Ya conoces la forma, porque es la de Python: un nombre, y entre paréntesis lo que necesita.

**=** · Aquí sí significa «es igual a»: lo de la izquierda vale lo que sale de la derecha.

**sₜ₊₁** · Se lee «ese sub te más uno». El estado de **la hoja siguiente** a la t. Si t es 7, es s₈.

Ahora léela entera, despacio: *«el estado de la hoja siguiente es lo que sale de la regla cuando le metes el estado de esta hoja y la orden de esta hoja»*.

Ya está. Pega esa línea en la nevera. La vas a ver durante todo el curso, y la verás en cualquier libro serio de robots que aprenden. De momento, la **f** la pone MuJoCo y la **a** la pones tú. Cuando la **a** la ponga la mano, habrá mente.

---

## Parte 5 · Un paso, hecho a mano

### 5.1 · De qué tamaño son las hojas

Coge un segundo y pártelo en mil trozos iguales. Cada uno es una **milésima**. El simulador del curso avanza de **dos en dos milésimas**: cada hoja del taco son 2 milésimas de segundo.

Con decimales, dos milésimas se escriben **0,002**. Detrás de la coma, la primera cifra cuenta décimas; la segunda, centésimas; la tercera, milésimas. Hay un 2 en el sitio de las milésimas: dos milésimas.

¿Cuántas hojas hacen falta para un segundo? Hay 1000 milésimas y las cogemos de 2 en 2: 1000 / 2 = **500**.

| En la vida de la mano | Cuenta | Hojas |
|---|---|---|
| Una foto del vídeo | Hay 25 fotos en cada segundo: 1000 / 25 = 40 milésimas, y 40 / 2 | 20 |
| 1 segundo | 1000 / 2 | 500 |
| 1 minuto | 500 × 60 | 30 000 |
| 1 hora | 30 000 × 60 | 1 800 000 |

La primera fila contesta una pregunta que se quedó abierta en P0.1. Había un ajuste, `PASOS_POR_FOTO = 20`, que parecía elegido a dedo. No lo era. A tu ojo le bastan 25 fotos por segundo para ver un movimiento seguido, y a la física no. Por cada foto que ves hay veinte hojas calculadas que no te enseñan.

*(El primer ejercicio, «Tu turno 1», pregunta cuántas hojas calculó el simulador mientras la mano practicaba en P0.1: 20 intentos de 2 segundos. Encadena dos cuentas: primero cuántos segundos son en total, y luego cuántas hojas hay en esos segundos.)*

### 5.2 · Qué se hace en cada hoja

En cada hoja, la regla hace dos cosas, **en este orden**:

1. **Calcula la velocidad nueva.** Mira todo lo que empuja al dedo (el motor, su peso, el rozamiento) y decide si acelera o frena.
2. **Calcula la posición nueva**, con esa velocidad.

La primera necesita física que llega en la etapa 1, así que hoy le pediremos prestado el resultado a MuJoCo. La segunda la hacemos nosotros.

### 5.3 · El viaje en coche

Vas por la autopista. Pasas por el kilómetro 100 y conduces 2 horas a 90 kilómetros por hora. ¿Dónde acabas?

```text
   avanzas:     90 × 2 = 180 kilómetros
   estabas en:  100
   acabas en:   100 + 180 = 280
```

Lo has hecho sin pensar. Escríbelo en una frase:

> **dónde estarás = dónde estás + velocidad × tiempo**

Es otra vez *lo nuevo = lo de antes + un cambio*. El cambio es lo que avanzas, y lo que avanzas es la velocidad por el tiempo.

Con el dedo es **idéntico**. En lugar de kilómetros, grados. En lugar de 2 horas, 0,002 segundos.

### 5.4 · La primera hoja

El dedo está en 0 grados, quieto. La orden es ir a 60. MuJoCo mira el tirón del motor y nos dice la velocidad nueva: **765,6 grados por segundo**.

Parece un disparate: son más de dos vueltas completas en un segundo. Pero fíjate en la palabra «por segundo». El coche a 90 por hora no recorre 90 kilómetros si solo conduces un minuto. Y nuestro dedo va a mantener esa velocidad **dos milésimas**, no un segundo.

```text
   avanza:      765,6 × 0,002 = 1,531 grados
   estaba en:   0
   acaba en:    0 + 1,531 = 1,531
```

*(Un truco para hacerlo de cabeza. Multiplicar por 0,002 es dividir entre mil y doblar: 765,6 entre mil es 0,7656; el doble, 1,531.)*

¿Y qué dice MuJoCo, el simulador profesional, después de ese paso? **1,531.**

### 5.5 · La segunda, y el taco entero

La segunda hoja empieza donde acabó la primera, en 1,531. La velocidad nueva es 1174,7. Avanza 1174,7 × 0,002 = 2,349. Acaba en 1,531 + 2,349. Y así seguimos. Esta es la tabla del cuaderno:

| Hoja | Ángulo antes | Velocidad | Avanza | Nuestra suma | MuJoCo dice |
|---|---|---|---|---|---|
| 1 | 0,000 | 765,6 | 1,531 | 1,531 | 1,531 |
| 2 | 1,531 | 1174,7 | 2,349 | 3,881 | 3,881 |
| 3 | 3,881 | 1444,1 | 2,888 | 6,769 | 6,769 |
| 4 | 6,769 | 1643,0 | 3,286 | 10,055 | 10,055 |
| 5 | 10,055 | 1795,3 | 3,591 | 13,645 | 13,645 |
| 6 | 13,645 | 1909,4 | 3,819 | 17,464 | 17,464 |

Sigue con el dedo la columna «nuestra suma» y la de «ángulo antes» de la fila de debajo. Son el mismo número. **El final de una hoja es el principio de la siguiente.** Ahí está la cadena.

Un aviso por si coges la calculadora: en la segunda fila, 1,531 + 2,349 te dará 3,880 y no 3,881. No te has equivocado. En la tabla solo se ven tres decimales y el ordenador lleva muchos más guardados; al recortar, a veces baila la última cifra.

El cuaderno no se conforma con seis hojas. En la celda siguiente comprueba **mil**, y la mayor diferencia entre la suma y MuJoCo sale 0,000000000. Coinciden todas.

Párate a saborearlo. Hace media hora un simulador era una caja negra que descargabas de internet. Ahora sabes con exactitud qué hace con la posición: **una multiplicación y una suma, 500 veces por segundo, en cada una de las 16 articulaciones.** Lo promete cualquiera; tú lo has comprobado.

*(«Tu turno 2» es una hoja entera hecha por ti: el dedo está a 20 grados y va a 500 grados por segundo. Es el viaje en coche. En el código, los decimales con punto: `0.002`.)*

### 5.6 · Un escalón que el cuaderno se salta: por qué la velocidad crece cada vez menos

Mira la columna de la velocidad: 765,6… 1174,7… 1444,1… 1643,0. Crece, sí. Pero de la primera a la segunda sube 409, y de la quinta a la sexta, solo 114. ¿Por qué se cansa?

El cuaderno dice que la velocidad crece «porque el motor sigue tirando», y pasa a otra cosa. He mirado dentro del simulador, y en cada hoja hay dos que discuten:

| Hoja | El motor tira | El rozamiento frena | Velocidad nueva |
|---|---|---|---|
| 1 | 3,14 | 0 | 765,6 |
| 2 | 2,93 | 0,40 | 1174,7 |
| 4 | 2,54 | 0,76 | 1643,0 |
| 6 | 2,11 | 0,94 | 1909,4 |
| 10 | 1,23 | 1,08 | 2042,6 |
| 15 | 0,27 | 0,93 | 1661,9 |

*(Las unidades hoy no importan: son fuerza de giro. Quédate con quién gana.)*

El motor es la goma de P0.1. Al principio está muy estirada y tira con 3,14. A medida que el dedo se acerca, se afloja, y tira menos. El rozamiento hace lo contrario: con el dedo quieto no existe, y **cuanto más deprisa va, más frena**. Lo has notado sacando la mano por la ventanilla del coche: a 30 por hora casi no hay aire, y a 120 te la arranca.

Uno baja y el otro sube. Mientras el motor gana, el dedo acelera, cada vez con menos ventaja. Hacia la hoja 10 están casi empatados y la velocidad deja de crecer. A partir de ahí gana el freno. Pero el dedo ya va lanzado a más de 2000 grados por segundo, y con ese impulso se pasa de los 60.

Ahí tienes el rebote entero, visto por dentro.

> **Buen sitio para parar.** Tienes ya el corazón del cuaderno. Lo que viene es qué pasa cuando se rompe, y qué pinta la cámara en todo esto.

---

## Parte 6 · Romperlo: ¿y si las hojas son más gordas?

### 6.1 · La tentación

Con hojas de 2 milésimas hacen falta 500 por segundo. Con hojas de 50 harían falta 20. Veinticinco veces menos trabajo. ¿Por qué no?

Imagina que cruzas una habitación con los ojos cerrados. Te permiten abrirlos un instante, corregir el rumbo y volver a cerrarlos. Si los abres a cada medio paso, llegas bien. Si los abres cada diez pasos, te comes la mesa. No porque camines peor, sino porque entre mirada y mirada **sigues convencido de que nada ha cambiado**.

El simulador hace eso mismo. Durante toda una hoja da por hecho que la velocidad no cambia. En dos milésimas, casi es verdad. En cincuenta, es una mentira enorme.

### 6.2 · Qué pasa de verdad

La celda `probar_pasos` repite el mismo movimiento con hojas de distinto grosor:

| Tamaño de la hoja | Hasta dónde sube el índice | Resultado |
|---|---|---|
| 1 milésima | 70,8 grados | funciona |
| 2 milésimas | 71,1 | funciona |
| 5 milésimas | 72,1 | funciona |
| 10 milésimas | 73,7 | funciona |
| 20 milésimas | 77,4 | funciona |
| 30 milésimas | sin sentido | se rompe |
| 50 milésimas | sin sentido | se rompe |

![A la izquierda, el movimiento con pasos de 2 y de 20 milésimas: el segundo se pasa más. A la derecha, con pasos de 30, el ángulo salta sin control a cientos de grados](imagenes/C0.1_pasos.png)

Con 30 milésimas, el dedo empieza como si nada. Sube a 88, vuelve, duda… y de pronto los ángulos son −178, −355, 414, −602, 579. Unas pocas hojas después pasa de los **dos millones y medio de grados**, hacia atrás. Un dedo. En el oficio se dice que la simulación **ha explotado**, o que es **inestable**. Verás salir unos avisos en rojo que empiezan por `WARNING`; es MuJoCo diciendo lo mismo, y el cuaderno los provoca a propósito.

### 6.3 · Por qué explota en lugar de equivocarse un poco

Esta es la pregunta buena, y el cuaderno la resuelve en una frase: «cada corrección empeora la anterior». ¿Cómo puede una corrección empeorar las cosas? Vamos a verlo con el juguete más pequeño posible.

Estás a 10 metros de una marca pintada en el suelo, con los ojos vendados. Cada vez que te dejan mirar, corriges. ¿Cuánto? Depende de lo largo que sea el tramo que andas a ciegas. Probemos tres casos.

**Corriges la mitad de lo que te falta.** Te faltan 10, andas 5. Te faltan 5, andas 2,5.

```text
   10  →  5  →  2,5  →  1,25  →  0,6  →  0,3        te acercas
```

**Corriges vez y media lo que te falta.** Te faltan 10, andas 15. Te has pasado 5. Te das la vuelta y andas 7,5. Te has pasado 2,5 por el otro lado.

```text
   10  →  −5  →  2,5  →  −1,25  →  0,6  →  −0,3     te pasas cada vez,
                                                     pero te acercas
```

**Corriges dos veces y media lo que te falta.** Te faltan 10, andas 25. Te has pasado **15**. Estás peor que al principio. Te das la vuelta y andas dos veces y media 15, que son 37,5. Te has pasado 22,5.

```text
   10  →  −15  →  22,5  →  −33,8  →  50,6  →  −75,9  →  113,9
```

Mira qué cosa. En los tres casos corriges **en la dirección correcta**. No hay ningún error de sentido. Lo que falla es **cuánto**. Si cada corrección es más del doble de lo que hacía falta, te deja más lejos de lo que estabas. La siguiente parte de más lejos, así que es mayor, y te deja más lejos aún.

Eso es una explosión. No es un error que se acumula poco a poco: es un error que **se alimenta de sí mismo**. Y con hojas gordas ocurre porque el tirón del motor, decidido al principio de la hoja, sigue actuando a ciegas mucho más rato del que debía.

Guárdate este juguete. En P0.1 la mano corregía su regla «un poquito» cada vez, y te dije que el poquito era pequeño para no pasarse. Era por esto. Cuando en la etapa 3 veas una red neuronal que se vuelve loca en mitad del entrenamiento, será **este mismo dibujo**.

### 6.4 · El caso peligroso no es el que explota

Vuelve a la tabla y piensa cuál de esas filas te preocuparía más si tuvieras que entregar un robot.

La de 30 no. Si el dedo está a dos millones de grados, te das cuenta.

La que da miedo es la de 20. Funciona. El vídeo queda precioso. El dedo sube, rebota y se para donde toca. Y se pasa hasta 77,4 cuando lo correcto son 71. Seis grados que **no son física: son error de cálculo**, y nadie los ha visto.

Si una mano aprende ahí, aprenderá a convivir con unos rebotes que en el mundo real no existen. Hará todo bien, en un mundo equivocado.

> **Una simulación rota se descubre sola. Una que falla un poco, no: hay que ir a buscarla.**

¿Y cómo se busca, si no sabes el resultado bueno? Como en la tabla: **haz las hojas la mitad de gordas y mira si cambia algo.** De 2 a 1 milésimas, el dedo pasa de 71,1 a 70,8. Casi nada. Así sabes que con 2 vas bien. De 20 a 10 cambia de 77,4 a 73,7. Mala señal. Un buen profesor de robots hace esta prueba antes de entrenar nada.

Dos milésimas es lo que trae MuJoCo de serie, y aquí es un buen trato: casi tan fino como una, con la mitad de cuentas.

---

## Parte 7 · Y la cámara, ¿qué pinta aquí?

Repasa la línea de la nevera: *el estado siguiente sale de la regla, con el estado y la orden*. Ahí no hay ninguna cámara. Y en P0.1 era la protagonista. ¿Dónde se mete?

### 7.1 · Mirar no empuja

Hacer una foto es **leer** el estado. El fotógrafo coge los ángulos de ahora, calcula cómo se vería la mano desde donde está la cámara y te da la imagen. No toca nada. En la carta de Py0.1 lo dijimos de las cajas: *mirar no es cambiar*.

¿Se puede comprobar? Claro. La celda `mirar_no_empuja()` hace el mismo movimiento dos veces: una sin fotos y otra haciendo una foto en cada una de las 500 hojas.

```text
   sin hacer ninguna foto:       59,053567020679 grados
   con una foto en cada hoja:    59,053567020679 grados
```

Iguales hasta la última cifra.

En la vida real, mirarte la mano tampoco la mueve. Con los robots hay que tener más cuidado: uno que gira la cabeza para ver mejor **sí** cambia algo, porque se ha movido. Eso queda lejos. Por ahora nuestra cámara está quieta y solo observa.

### 7.2 · La segunda línea de la nevera

Como la cámara depende del estado pero no lo cambia, se escribe aparte:

```text
   oₜ = g( sₜ )
```

**oₜ** · Se lee «o sub te». La **o** es de *observation*, observación: lo que se ve en la hoja t. Aquí, la foto.

**g( … )** · «ge de…». Otra máquina: la regla de la cámara. Le metes el estado y saca cómo se ve desde ahí. Se llama g porque la f ya estaba cogida; no hay más misterio.

Entera: *«lo que se ve ahora sale de pasar el estado de ahora por la cámara»*.

Pon las dos juntas y verás, dibujado, el problema de este curso:

```text
                 aₜ (orden)
                    │
   sₜ ──────────► f ──────────► sₜ₊₁         ← el mundo: lo que pasa
    │                            │
    ▼                            ▼
    g                            g            ← el ojo
    │                            │
    ▼                            ▼
   oₜ (foto)                   oₜ₊₁ (foto)   ← lo que la mano ve
```

La fila de en medio es la verdad: ángulos y velocidades. La fila de abajo es **lo único que verá la mano** cuando aprenda. Fotos. No le vamos a enseñar la de en medio, salvo para corregirle los exámenes.

Tendrá que descubrir qué pasa arriba mirando solo abajo. Como quien adivina la forma de un objeto por la sombra que hace en la pared.

### 7.3 · Muchísimos números que no dicen nada

El estado de la mano son 32 números. ¿Y una foto?

Tiene 480 × 360 = 172 800 piedrecitas, y en cada una hay tres números, el rojo, el verde y el azul. 172 800 × 3 = **518 400 números**. Unas dieciséis mil veces más que el estado.

Parecería que la foto lo sabe todo y el estado casi nada. Es al revés, y merece que te pares a pensarlo.

La inmensa mayoría de esos 518 400 números son **suelo azul**, el mismo en todas las fotos. No informan de nada. Y los que sí importan, los del dedo, no dicen «59 grados» en ningún sitio. Dicen «aquí hay rojo». El ángulo está ahí dentro, porque si cambia el ángulo cambia la foto. Pero está **repartido y escondido** entre miles de piedrecitas.

Es la diferencia entre que te digan «son las siete y diez» y que te enseñen una foto de la calle. En la foto está la hora: en la luz, en las sombras, en las tiendas cerradas. Pero hay que saber sacarla.

Por eso la visión por ordenador es difícil. **Ver no es tener muchos números. Es convertir muchos números en los pocos que importan.** En P0.1 viste el primer resumen de todos, el más humilde: de 518 400 números a 2, la columna y la fila de una mancha roja. Los del final del curso los hará una red, y nadie sabrá escribirlos a mano.

### 7.4 · Mirar es caro

La celda `cuanto_cuesta_ver()` pone un cronómetro:

```text
   Un paso de física:     23 millonésimas de segundo
   Una foto:          11 518 millonésimas de segundo
   Una foto cuesta lo mismo que 494 pasos de física
```

Tiene sentido si te acuerdas de lo que hace cada uno. Calcular una hoja son unas pocas cuentas por articulación. Hacer una foto es decidir el color de 172 800 piedrecitas.

A ti te saldrán otras cifras, porque dependen del ordenador y de lo ocupado que esté en ese momento. En la Raspberry del curso, una foto cuesta entre 350 y 500 hojas. Es decir: **una sola foto cuesta tanto como simular medio segundo largo o un segundo entero de la vida de la mano.**

De ahí salen tres decisiones del curso que, si no, parecerían manías:

- El vídeo hace una foto cada 20 hojas, no en todas. Tardaría veinte veces más.
- Las fotos son pequeñas. Una el doble de ancha y el doble de alta tiene **cuatro** veces más piedrecitas, no dos.
- Cuando la mano aprenda mirando, irá mucho más despacio que cuando aprenda con sus sensores. Por eso algún entrenamiento se hará en Colab, con un ordenador prestado y una buena tarjeta gráfica, que es la pieza especializada en hacer fotos.

---

## Parte 8 · El reloj de la mano no es el tuyo

Dentro del simulador, el tiempo es un número que se va sumando: 0,002… 0,004… 0,006… No está enchufado a ningún reloj. «Ha pasado un minuto» significa «he calculado 30 000 hojas», y nada más. Si el ordenador las calcula en medio segundo, la mano ha vivido un minuto en medio segundo.

La celda `cronometrar(30000)` lo mide. En la ejecución guardada, el minuto entero se calculó en 0,68 segundos: la mano vivió **88 veces más deprisa** que nosotros. A ti te saldrá otra cifra. Y es sin fotos, claro, que ya sabes lo que cuestan.

¿Por qué importa? Un bebé necesita meses de manotazos al aire para aprender a controlar los brazos. Nadie se los puede ahorrar. Un robot de verdad que aprendiera igual tardaría meses, y además se desgastaría y rompería cosas. En el simulador, esa infancia se puede **acelerar, repetir y volver a empezar**.

Esa es la razón de que el curso empiece aquí y no comprando una mano.

---

## Parte 9 · Mismo principio, mismo final

La regla no tiene dados dentro. Son cuentas. Si pones el mismo estado de salida y das las mismas órdenes, en el mismo ordenador y con la misma versión del programa, sale lo mismo. No parecido: **lo mismo, hasta el último decimal**. Y como la cámara es otra regla sin dados, la foto también es idéntica, píxel a píxel. La celda `repetir()` lo comprueba comparando los 518 400 números de dos fotos.

Se llama ser **determinista**. Tirar una moneda no lo es. Sumar 2 y 2, sí.

No es un detalle técnico: es un regalo. Si un robot real hace una cosa rara un martes a las cinco, es muy posible que no la vuelvas a ver nunca, y te quedes sin saber por qué. Aquí puedes repetirla exactamente igual, cien veces, y mirarla hoja a hoja hasta entenderla.

¿Y el azar de la práctica de P0.1, las órdenes al tuntún? Lo pusimos nosotros a propósito, y sabemos de dónde sale. Por eso a ti te salieron los mismos números que a mí.

---

## Parte 10 · Lo que un simulador no es

Conviene acabar poniéndole límites, porque después de ver tantas cifras clavadas uno se enamora.

- **No es la realidad.** Es una regla escrita por personas, con pesos y rozamientos aproximados. Un dedo de verdad tiene cables, holguras y motores que se calientan. Que nuestra suma coincida con MuJoCo demuestra que entendemos a MuJoCo. No demuestra que MuJoCo entienda el mundo.
- **Su cámara no es una cámara.** No tiene ruido, ni desenfoque, ni reflejos, ni una nube que pasa y cambia la luz. Llevar lo aprendido con fotos perfectas a fotos de verdad es uno de los grandes retos del final del curso.
- **No entiende nada.** Suma y multiplica muy deprisa. No sabe qué es un dedo.
- **No es la mente del robot.** Y esta es la que más se confunde.

En esta historia hay tres personajes, y tener claro quién es quién te ahorrará muchos líos:

| Personaje | En la fórmula | Qué hace |
|---|---|---|
| **El mundo** | f | Decide qué pasa. Es el simulador |
| **El ojo** | g | Decide qué se ve de lo que pasa. Es la cámara |
| **La mente** | quien mira oₜ y elige aₜ | Decide qué hacer. Será una red neuronal |

El mundo y el ojo ya los tienes. La mente es la que falta. En P0.1 viste su primer garabato: tres números sacados de veinte intentos. El resto del curso es hacerla crecer.

### Dónde vive esto en un robot de verdad

En la industria, antes de montar una línea se simula. Y muchos robots llevan **dentro** un pequeño simulador de sí mismos, con el que se preguntan «si doy esta orden, ¿dónde estaré dentro de un momento?» antes de darla. Es la misma línea, sₜ₊₁ = f(sₜ, aₜ), usada para imaginar. Tu mano lo hará en el tema 5.11, que se llama «Ensayar en la cabeza». Y el aviso de la Parte 6 irá con ella: quien imagina con un modelo un poco equivocado, y encadena muchas hojas, se aleja de la verdad sin enterarse.

---

## Parte 11 · Por dentro: el código

El cuaderno lo da como consulta, y así te lo doy yo. Los bloques A a F de la celda del taller son los de P0.1, contados en su carta. Aquí está lo nuevo. Con la carta de Py0.1 leída, muchas de estas líneas ya las puedes leer tú.

**Las dos piezas pequeñas**

- `empezar(orden)` vuelve a la postura inicial, manda la orden al índice y llama a `mj_forward`, que **coloca las piezas en su sitio sin que pase el tiempo**. Es la hoja 0 del taco.
- `velocidad_real()` lee la velocidad del nudillo del índice y la pasa a grados por segundo.

**`folioscopio`.** Empieza un álbum con una foto. Luego, cinco veces, avanza 10 hojas con `mujoco.mj_step(…, nstep=10)`, hace otra foto y la añade al álbum con su letrero (`append` es «añade al final»). Al acabar, enseña las seis en tres columnas.

**`tabla_de_pasos`.** Es la Parte 5 de esta carta:

```python
antes = angulo_real("indice")
mujoco.mj_step(modelo, datos)
avance = velocidad_real() * 0.002
```

Apunta el ángulo de antes. Da **un** paso: aplica la f una vez. Calcula lo que avanza, velocidad por tiempo. Y escribe la fila con `antes + avance` al lado de lo que marca MuJoCo. Los `>12` que verás dentro del `print` son para que las columnas salgan rectas.

**`comprobar_la_regla`** hace lo mismo mil veces, sin escribirlo, y se queda con el peor caso: `peor = max(peor, abs(…))`. Léela con los ojos de Py0.1: en «peor», guarda el mayor entre lo que ya había y la diferencia de esta hoja. Es *lo nuevo sale de lo de antes*, una vez más.

**`probar_pasos`**

| Línea | Qué hace |
|---|---|
| `modelo.opt.timestep = milesimas / 1000` | Cambia el grosor de las hojas |
| `for n in range(round(1000 / milesimas)):` | Da las hojas que caben en un segundo |
| `roto = …` | La da por rota si MuJoCo ha avisado de números imposibles, o si el dedo ha pasado de 180 grados, que su bisagra no permite |
| `modelo.opt.timestep = 0.002` | Deja el grosor como estaba. Quien toca un ajuste, lo devuelve a su sitio |

**La cámara**

| Línea | Qué hace |
|---|---|
| `foto()` a solas, dentro del bucle | Hace una foto y no la guarda: solo interesa saber si mirar cambia algo |
| `alto, ancho, colores = imagen.shape` | `shape` es la forma de la tabla: filas, columnas y números por píxel. Cada uno va a su caja, los tres de una vez |
| `un_paso = (… - inicio) / 2000` | Mide 2000 hojas y divide entre 2000. Una sola es tan rápida que el cronómetro no la pilla bien |
| `una_foto = (… - inicio) / 50` | Lo mismo con 50 fotos |
| `round(una_foto / un_paso)` | Cuántas hojas caben en el tiempo de una foto |

**El reloj y la repetición**

| Línea | Qué hace |
|---|---|
| `inicio = time.perf_counter()` | Mira el reloj |
| `reloj = time.perf_counter() - inicio` | Lo mira otra vez y resta |
| `vivido = pasos * 0.002` | Lo que ha vivido la mano |
| `primera == segunda` | Con **dos** iguales se pregunta; con uno se guarda |
| `np.array_equal(foto_primera, foto_segunda)` | Compara las dos fotos número a número |

*(En Py0.1 te dije que dos decimales no se comparan esperando que sean idénticos. Y aquí `repetir` pregunta con `==`, sin margen. No es un descuido. Es justo lo que quiere demostrar: que no son parecidos, sino iguales de verdad.)*

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Paso | Una hoja del taco: 0,002 segundos |
| Estado (sₜ) | Todo lo que hay que saber de ahora para calcular lo que viene |
| Regla (f) | Cómo pasa el mundo de una hoja a la siguiente. La pone MuJoCo |
| Inestable | Que se rompe porque cada corrección empeora la anterior |
| Observación (oₜ) | Lo que se ve: una foto |
| Regla de la cámara (g) | Cómo se ve un estado desde donde está el ojo |
| Determinista | Que con lo mismo de partida da siempre exactamente lo mismo |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? | Recuadro del principio |
| 1 y 2. Preparar el taller; el movimiento es un taco de fotos | Parte 2 |
| 3. La idea: estado, orden, regla | Partes 3 y 4 |
| 4. Cuánto son 2 milésimas de segundo | Parte 5.1 |
| 5. Un paso, hecho a mano | Partes 5.2 a 5.6 |
| 6. Por qué pasos tan pequeños | Parte 6 |
| 7. Y la cámara, ¿qué hace? | Parte 7 |
| 8. El tiempo de la mano no es tu tiempo | Parte 8 |
| 9. Mismo principio, mismo final | Parte 9 |
| 10. Lo que un simulador no es | Parte 10 |
| 11 y 12. El código, y palabras nuevas | Partes 11 y 12 |

La imagen para llevarte: un taco de papel del que solo has dibujado la primera hoja. Aplicas una regla y sale la segunda. La misma regla, y sale la tercera. No hay nadie dibujando. Y cuando pasas el pulgar por el canto, un dedo se levanta.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Con esta carta acaba el tema 0.1. El cuaderno te aconseja un día de descanso antes de seguir, y es buen consejo: lo aprendido necesita dormir una noche. La siguiente es la de P0.2, donde la mano deja de mover un dedo y empieza a poner **posturas** enteras, y a reconocerlas en una foto. Si alguna frase de hoy te ha dejado atrás, dime cuál.
