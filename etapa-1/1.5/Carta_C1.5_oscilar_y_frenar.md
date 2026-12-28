# Carta del cuaderno C1.5

## La nota de la cuerda

*Para leer antes de abrir `C1.5_oscilar_y_frenar.ipynb`. Va después de la carta de P1.5. Con esta se acaba la etapa 1.*

---

Querido nieto:

Pulsa una cuerda de guitarra, muy suave. Suena un la. Ahora púlsala con ganas. Suena más fuerte… y sigue siendo **un la**.

¿No es rarísimo? La has apartado el triple. La cuerda recorre el triple de camino en cada vaivén. Y tarda **exactamente lo mismo**. Si no fuera así, no existiría la música: cada nota dependería de los nervios del guitarrista.

Una cuerda, un muelle, un columpio, un dedo que rebota. Todos llevan dentro el mismo reloj. Hoy vamos a verle la maquinaria. Y con ella en la mano pasarán tres cosas: pesarás un cubo con un cronómetro, verás **explotar** un simulador, y calcularás en una línea el freno que en P1.5 costó nueve golpes.

Una hora larga, con la parada al final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P1.5:** el muelle mira dónde estás: rigidez × lo que falta. El freno mira lo deprisa que vas, y tira hacia atrás.
>
> **De C1.4:** la altura de una rueda que gira es un seno, o un coseno. La derivada del seno es el coseno; la del coseno, menos el seno. En radianes. El periodo, $T$, es lo que tarda en ir y volver.
>
> **De C1.2:** al simular se calcula primero la velocidad nueva, y con ella la posición. Quedó pendiente por qué.
>
> **De P1.2:** la mano sabe imaginar lo que va a pasar, si conoce la regla y el punto de partida.

---

## Parte 1 · El muro

El cuaderno coge el cubo del muelle, sin freno, y dibuja por dónde va. Encima dibuja algo que no tiene nada que ver: la altura de una rueda que gira.

![A la izquierda, una rueda con cuatro puntos marcados. A la derecha, el camino del cubo del muelle en gris y la altura de la rueda en naranja, una línea exactamente encima de la otra](imagenes/C1.5_una_rueda_disfrazada.png)

**Son la misma línea.** El cubo no gira. Va a un lado y a otro, en línea recta, por un carril. Y se mueve exactamente como la sombra de una rueda que da vueltas a 10 radianes por segundo.

> **¿Por qué un muelle se mueve como una rueda? ¿Y de dónde sale ese 10?**

---

## Parte 2 · El reloj del muelle

### 2.1 · Una adivinanza

Pon la segunda ley con lo que tira el muelle. La meta está en 0, y no hay freno:

$$a = -\frac{k}{m} \cdot x$$

$k$ es la rigidez, $m$ la masa y $x$ dónde está. Léelo en castellano: **la aceleración es la propia posición, con el signo cambiado**, y multiplicada por un número.

La aceleración es la derivada de la derivada de la posición. O sea, que esto es una adivinanza:

> ¿Qué función, si la derivas **dos veces**, vuelve a ser ella misma, pero boca abajo?

Piensa en una recta: la derivas y sale un número; otra vez, y sale cero. No es. Un cuadrado: sale una recta, y luego un número. Tampoco. ¿Y las olas de C1.4?

$$\cos \;\xrightarrow{\text{derivar}}\; -\sin \;\xrightarrow{\text{derivar}}\; -\cos$$

**Ahí está.** El coseno, dos veces derivado, es el coseno del revés. El seno hace lo mismo. Por eso *todo* lo que tira hacia un centro, y tira más cuanto más te alejas, se mueve en forma de ola: los muelles, los columpios si no exageras, las cuerdas, los rascacielos cuando hay viento. No es que se parezcan. Es que contestan a la misma adivinanza.

### 2.2 · La rueda a cámara rápida

El coseno pelado da una vuelta en 6,28 segundos. Un radián por segundo. Nuestro muelle va más deprisa. ¿Cuánto?

Imagina que grabas la rueda y pasas la película **diez veces más rápida**. Todas las velocidades se multiplican por 10. ¿Y las aceleraciones? La aceleración es «cuánto cambia la velocidad por segundo». Ahora los cambios son diez veces más grandes, **y además** ocurren en la décima parte de tiempo. Diez por diez: **por 100**.

A cámara 10, por 100. A cámara 3, por 9. La velocidad de la película, al cuadrado.

Pues ahora al revés. En nuestro muelle, el número que multiplica es $k/m = 50 / 0{,}5 = 100$. ¿A qué velocidad va la película? A la raíz: **10**. Ahí está el 10.

A esa velocidad de la película se la llama $\omega$, una letra griega, «omega», que parece una uve doble gordita:

$$\omega = \sqrt{\frac{k}{m}} \qquad\qquad T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{m}{k}}$$

La segunda es el **periodo**. Una vuelta son $2\pi$ radianes, y a $\omega$ radianes por segundo se tarda eso. Compárala con la del péndulo de C1.4. Son hermanas.

Zarandéala. Más masa, más lento. Más rigidez, más rápido: por eso al apretar la clavija la nota sube. Cuatro veces más masa, el doble de tiempo. Y busca lo que **no** aparece: cuánto lo has apartado. Es la cuerda de guitarra. Si lo apartas el triple, tiene el triple de camino, pero el muelle tira el triple. Empate.

*(El «Tu turno 1» es el periodo, en una línea. La celda lo compara con tres cubos del simulador: 0,628 segundos, 1,257 y 0,314.)*

### 2.3 · Una silla para pesar astronautas

En P1.3, la mano pesó cubos empujándolos con una fuerza conocida. Hay otro camino. Ata el cubo a un muelle conocido y **cronometra**. La fórmula, despejada para la masa:

$$m = k \cdot \left(\frac{T}{2\pi}\right)^2$$

*(El «Tu turno 2». Cuidado con los paréntesis: se divide entre **todo** el $2\pi$, y después se eleva al cuadrado.)*

El ojo mira tres cubos que no conoce, yendo y viniendo:

| Tarda | La mano cree | Tiene |
|---|---|---|
| 0,942 s | 1124 g | 1121 g |
| 0,727 s | 670 g | 671 g |
| 0,528 s | 353 g | 354 g |

Es para quitarse el sombrero. Falla tres gramos en más de un kilo. Mejor que empujando. ¿Por qué? Porque no ha tenido que medir **cuánto** se mueve, solo **cuándo** pasa por el centro. Y cuando pasa por el centro va a toda velocidad: en cada foto avanza un montón de columnas, y el redondeo del ojo no pinta nada. Contar tiempo es más fácil que medir distancias.

Así se pesaban los astronautas en las primeras estaciones espaciales: sentados en una silla con muelles, balanceándose, con un cronómetro. Allí una báscula marca cero. El muelle no se deja engañar.

---

## Parte 3 · Cuando un simulador explota

### 3.1 · La promesa de C1.2

Dejé una frase a medias: que calcular primero la velocidad y luego la posición «aguanta mucho mejor los muelles, sin explotar».

*(El «Tu turno 3» es escribir un paso, de memoria. Las dos líneas tienen la misma forma: lo que había, más lo que cambia por segundo, por el paso.)*

El cuaderno suelta el mismo muelle, sin freno, con los dos órdenes. Con el tuyo, llega siempre a 30 centímetros. Con el otro, cada vaivén es **un poco más grande** que el anterior. A los 6 segundos llega a 54. Nadie lo empuja. Ese movimiento sale de la nada.

¿De dónde? El cuaderno dice «de las cuentas mal hechas», y es verdad. Vamos a verlo. Recuerda que el muelle es una rueda disfrazada: si dibujo a la vez **dónde está** y **a qué velocidad va**, el punto da vueltas por un círculo. El simulador intenta seguir ese círculo a pasitos:

![Dos dibujos del mismo círculo. A la izquierda, los pasos calculando primero la posición se van saliendo en espiral. A la derecha, los pasos calculando primero la velocidad se quedan pegados al círculo](imagenes/C1.5_seguir_la_rueda.png)

(He puesto pasos quince veces más largos que los de MuJoCo, para que se vea.)

A la izquierda, el orden malo. En cada paso mira hacia dónde va el círculo **ahora mismo**, y camina en línea recta. Pero el círculo se curva, y él no. Camina recto junto a una rotonda, y verás dónde acabas: **siempre por fuera**. Un poquito cada vez. Nunca por dentro. Y como cada paso empieza donde acabó el anterior, la espiral no perdona.

¿Cuánto? Con pasos de 2 milésimas, un 0,02 % por paso. Una nadería. Pero son 3000 pasos, y es interés compuesto: 1,0002 multiplicado por sí mismo 3000 veces da **1,82**. De 30 centímetros a 54,6. Es la misma cuenta que arruina a la gente con las tarjetas de crédito.

A la derecha, el tuyo. Primero cambia la velocidad, y mueve la posición con esa velocidad **ya puesta al día**. Ese pequeño adelanto tuerce el paso hacia dentro. Unas veces va una pizca por fuera, otras una pizca por dentro, y a la vuelta entera se ha compensado. No es exacto. Pero **no se va**. Te lo dije en C1.2: a veces no quieres el que más acierta. Quieres el que falla con buenos modales.

### 3.2 · Pasos demasiado largos

Tu orden aguanta mucho. No lo aguanta todo. Con el mismo muelle y pasos cada vez más largos:

| Paso | Lo más lejos que llega (debería ser 30) |
|---|---|
| 0,002 s | 30 cm |
| 0,1 s | 30 cm |
| 0,19 s | 96 cm |
| **0,21 s** | más de **29 000 kilómetros** |

![Con pasos de 21 centésimas, el cubo salta de un lado a otro de la meta: menos 30, 102, menos 217, 420, menos 795, 1495, menos 2809, 5275 centímetros](imagenes/C1.5_explota.png)

Vamos a hacer el primer salto a mano, que se entiende todo. El cubo está a −30 centímetros. El muelle dice: «hacia la meta, con 30 metros por segundo al cuadrado». Bien. El simulador obedece durante 21 centésimas **sin volver a mirar**:

> velocidad: 30 × 0,21 = 6,3 metros por segundo
>
> camino: 6,3 × 0,21 = 1,32 metros

Sale de −0,30 y aparece en **+1,02**. Se ha pasado la meta de largo y está tres veces más lejos que antes, al otro lado. Ahora el muelle tira **tres veces más fuerte**. Y vuelta a empezar.

Es alguien que conduce mirando la carretera solo una vez cada diez segundos. Ve que se va a la izquierda, y da un volantazo a la derecha. Diez segundos sin mirar. Cuando abre los ojos está en el otro campo. Volantazo, mayor.

El límite tiene una fórmula cortísima: el paso no puede llegar a $2/\omega$. Aquí, 2 / 10 = **0,2 segundos**. Con 0,19 ya va dando tumbos; con 0,21, adiós.

**Cuanto más rígido el muelle, más corto tiene que ser el paso.** Y en un simulador, los contactos son como muelles durísimos: el suelo que empuja, los cubos que chocan. Por eso MuJoCo va de 2 en 2 milésimas, y no de 20 en 20.

> **Si en una simulación algo sale disparado sin razón, sospecha del paso. Prueba con la mitad.**

Guárdalo en el bolsillo. Un día estarás delante de la pantalla, tu mano saldrá volando hacia el infinito, y sabrás qué hacer.

---

## Parte 4 · Un respiro

Un muelle es una rueda disfrazada. Su reloj es una raíz. Y si un simulador mira de tarde en tarde, se vuelve loco.

> **Buen sitio para parar.** Lo que viene es el freno sin probar, y la razón de que los ojos no sirvan para frenar. O sí, si tienen imaginación.

---

## Parte 5 · Cuatro letras

### 5.1 · La fórmula

Tres maneras de llegar a la meta, con sus nombres de gala:

| Nombre | Qué hace |
|---|---|
| **Subamortiguado** | Le falta freno: rebota. La puerta vieja |
| **Crítico** | El justo |
| **Sobreamortiguado** | Le sobra: miel |

Y el justo se puede calcular, sin probar nada:

$$c = 2\sqrt{k \cdot m}$$

De dónde sale pide unas matemáticas que hoy no nos hacen falta. Así que, como con el péndulo, la zarandeamos:

- Más rígido el muelle, más freno. Claro: tira más fuerte y llega más lanzado.
- Más masa, más freno. El dedal.
- Con **cuatro veces** más masa, el **doble** de freno. Es una raíz.

*(El «Tu turno 4» es escribirla. La celda la compara con el freno que se encuentra probando de décima en décima.)*

| Muelle | Masa | Probando, si perdonas 1 mm | Si perdonas 0,01 mm | Fórmula |
|---|---|---|---|---|
| 50 | 0,5 | 8,9 | 9,7 | **10** |
| 200 | 0,5 | 17,9 | 19,5 | **20** |
| 50 | 2 | 17,6 | 19,3 | **20** |

Cuanto menos perdonas, más te acercas. La fórmula es la que no perdona **nada**. En la vida real se suele poner un poco menos que el crítico: a cambio de pasarse un pelo, llega antes. Es lo que hizo la mano en P1.5.

Y dice algo útil para el día que diseñes un robot. Si quieres un dedo **más enérgico** y le subes la rigidez, súbele también el freno. Los dos números van juntos, como el acelerador y los frenos de un coche: nadie pone un motor de carreras en un coche con frenos de bicicleta.

### 5.2 · El dedo, con cronómetro

Esto no está en el cuaderno, y me ha hecho mucha ilusión que saliera. En P1.5, la mano encontró su freno a golpes: nueve intentos cada vez. ¿Podría haberlo **calculado**?

Le falta un dato: cuánto se resiste el dedo a girar. No lo sabe. Pero puede hacer como con los cubos: quitarse el freno un momento, dejarse rebotar, y **cronometrar**. El periodo le da la masa, y la masa le da el freno. Lo he probado:

| En la yema | Un vaivén dura | La fórmula dice* | Lo que eligió probando |
|---|---|---|---|
| Nada | 0,100 s | 0,085 | 0,07 |
| 34 gramos | 0,136 s | 0,12 | 0,12 |
| 80 gramos | 0,175 s | 0,157 | 0,16 |

*(\* Le he restado 0,01, porque el motor ya trae ese poco de freno dentro. La lista de la mano solo tenía nueve números para elegir, y 0,085 no estaba.)*

**Un golpe y un cronómetro, en vez de nueve golpes.** Las dos maneras se dan la mano. Probar no necesita saber nada. Calcular necesita saber la forma, y a cambio te ahorra casi todo el trabajo. Es la tabla de P1.4, otra vez.

---

## Parte 6 · No se frena con los ojos

### 6.1 · Un dato con retraso

En P1.5, el freno iba **dentro** del motor. ¿Y si frenara la mano, mirando? Ve la yema, calcula lo deprisa que va, y ordena una fuerza en contra.

Hay un problema. Entre que se hace la foto, se busca la yema y se da la orden, **pasa un rato**. Cuando la fuerza llega, la velocidad ya es otra.

*(El «Tu turno 5» es un reparto: una cámara normal hace 30 fotos por segundo. ¿Cuántas milésimas hay entre una y la siguiente?)*

La celda le quita el freno al motor y frena desde fuera, con la velocidad de hace unas milésimas:

![Cuatro gráficas del dedo frenado con retraso. Con 0 milésimas llega limpio. Con 10, tiembla un poco. Con 14, cada vaivén es mayor que el anterior. Con 33, se vuelve loco](imagenes/C1.5_frenar_tarde.png)

Con 10 milésimas, llega, aunque titubea. Con **14**, cada vaivén es mayor que el anterior. Con las 33 de una cámara corriente, el dedo de la simulación se vuelve loco y acaba del revés.

Cuatro milésimas separan un dedo que se para de uno que se rompe.

### 6.2 · Un freno que empuja

¿Cómo puede un freno **empeorar** las cosas?

El dedo sube. El freno tira hacia abajo. Bien. El dedo da la vuelta y empieza a bajar. Pero el freno vive en el pasado: a él le consta que el dedo sube. Y **sigue tirando hacia abajo**. Ahora ya no frena: **empuja**, a favor. Y en cada vaivén un poco más.

¿Has empujado un columpio? Si empujas en el momento justo, sube. Si empujas a destiempo, lo paras. Un freno con retraso es un padre que quiere parar el columpio y, por no fijarse en cuándo, lo está empujando.

Y mira qué curioso, es la historia de los 29 000 kilómetros. Actuar demasiado tiempo con una información vieja.

### 6.3 · Dos velocidades

La solución es la de casi cualquier robot, y también la de tu cuerpo:

| | Quién | Cada cuánto | Qué decide |
|---|---|---|---|
| **Por dentro** | El motor, con su sensor | Mil veces por segundo | El muelle y el freno |
| **Por fuera** | El ojo y el cerebro | Unas decenas de veces por segundo | **Dónde poner la meta** |

El ojo no frena. Elige **a dónde ir**. Del temblor se encarga alguien más rápido y más tonto. En un barco, el capitán mira el mapa y dice el rumbo; no es él quien corrige el timón a cada ola.

Tú funcionas igual. Si resbalas, los reflejos te sujetan **antes** de que te des cuenta: esa señal ni pasa por la parte del cerebro que ve. Corregir algo con la vista te cuesta unas dos décimas de segundo.

> **Los ojos ponen la meta. El motor pone el freno.**

### 6.4 · Salvo que tengas imaginación

El cuaderno acaba ahí. Pero tú ya no eres el de la etapa 0, y a lo mejor estás pensando lo mismo que yo. «El dato llega tarde». ¿Y qué hacíamos con las noticias atrasadas? **Ponerlas al día.** Era P1.2, y se hacía imaginando.

La mano sabe cómo estaba el dedo hace 33 milésimas. Sabe cómo es su muelle. Sabe cuánto se resiste el dedo, porque lo ha cronometrado. Y sabe qué frenazos ha dado ella misma en ese rato. Con todo eso puede cerrar los ojos, simular esas 33 milésimas en su cabeza, y averiguar cómo está **ahora**. Y frenar con eso. Lo he montado:

![El dedo con 33 milésimas de retraso. En rojo, frenando con el dato viejo, se descontrola. En verde, imaginando lo que ha pasado en ese rato, llega y se para](imagenes/C1.5_imaginar_lo_que_falta.png)

En rojo, el de antes. En verde, el mismo dedo, el mismo retraso, los mismos ojos lentos… **y un simulador dentro**. Llega y se para, como la puerta educada.

Tres cosas de esta etapa, juntas en una línea verde: el bucle de P1.2, la masa sacada de un ritmo, y el muelle con freno.

Se queda un poco corto, en 57 grados y medio. ¿Por qué? Porque su simulador de dentro no sabe que el dedo **pesa**. A cada momento imagina que va un poco más deprisa de lo que va, y frena una pizca de más. *Falta alguien en la suma.* Ya sabes leer esos errores.

Y una advertencia, para no venderte humo: aquí la velocidad vieja era perfecta, leída del simulador. Sacada de fotos temblaría, y habría que tener más cuidado. Pero la idea es buena, y no es mía. Los científicos creen que tu cerebelo, esa bola arrugada que tienes detrás, hace algo muy parecido: adivinar cómo está tu cuerpo ahora, a partir de cómo estaba hace un rato.

---

## Parte 7 · Los tropiezos de siempre

| El tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Más freno «por si acaso» | Miel | Hay un punto justo: $2\sqrt{k \cdot m}$ |
| Subir la rigidez y olvidar el freno | Tiembla | Van juntos |
| Contar medio vaivén como si fuera uno | La masa sale **cuatro** veces menor | Entre dos pasos por el centro hay medio. Cuenta hasta el segundo siguiente |
| Un paso demasiado largo | 29 000 kilómetros | Menos de $2/\omega$, y mejor mucho menos |
| «MuJoCo falla» | | Suele ser un muelle muy duro para ese paso |
| Frenar con un dato viejo | Rebota más | El freno necesita la velocidad de **ahora** |

---

## Parte 8 · Lo que está simplificado

- **El freno de verdad no es tan limpio.** El de hoy crece con la velocidad, como el agua de la bañera. En una bisagra real hay además un roce que no depende de lo deprisa que vas. Lo cazaste en P1.3. Es el 4.4.
- **La fórmula del freno justo** es para un cuerpo solo. En un dedo, lo que se resiste depende de cómo estén las otras articulaciones. Es el 8.4.
- **En el experimento del retraso**, la velocidad la da el simulador. Con fotos sería peor.
- **MuJoCo** tiene un truco para que los frenos no exploten: calcula la velocidad nueva contando ya con lo que el freno va a hacer. Por eso, cuando hay freno, tu simulador y el suyo se separan un par de milímetros.
- **Los reflejos** son bastante más listos que un muelle con freno. La comparación vale para la rapidez.

---

## Parte 9 · Por dentro: el código

De consulta. Los bloques de los mundos son los de P1.5.

| Orden | Qué hace |
|---|---|
| `sombra_de_una_rueda()` | El dibujo del principio |
| `cubo_en_muelle(semilla)` | Un cubo de masa al azar, entre 200 gramos y 2 kilos, en un muelle de rigidez 50 |
| `cronometrar_mirando()` | Una foto cada centésima. Cuando el cubo cambia de lado, calcula en qué momento **entre las dos fotos** cruzó: si estaba a 3 columnas y ahora está a 1 del otro lado, cruzó a los tres cuartos del rato |
| `simular(un_paso, …)` | El bucle de siempre, con tu función dentro |
| `menor_freno_sin_rebote(…)` | Prueba 0,1, 0,2, 0,3… hasta que deja de pasarse |
| `golpe_con_retraso(milesimas)` | Quita el freno del nudillo, guarda las velocidades en una lista y aplica la de hace un rato |
| `velocidades[-1 - atras]` | Contando desde el final: la de hace `atras` pasos |
| `(diario[:-1, 1] < 0) & (diario[1:, 1] >= 0)` | Compara cada fila con la siguiente: «antes negativo, ahora no». Son los pasos por el centro, de izquierda a derecha |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| $\omega$, omega | A qué velocidad va la película: $\sqrt{k/m}$ |
| Freno crítico | El que llega antes sin pasarse: $2\sqrt{k \cdot m}$ |
| Sub y sobreamortiguado | La puerta vieja, y la miel |
| Inestable | Que en cada vuelta se aleja más, en vez de acercarse |
| Retraso, o latencia | Lo que pasa entre ver algo y poder actuar |

---

## Parte 11 · Has llegado al final de la etapa 1

Mira hacia atrás un momento. En la etapa 0, la mano estaba sola en el mundo y no sabía ni por qué se movía. Ahora:

| Tema | Lo que aprendiste tú | Lo que aprendió ella |
|---|---|---|
| 1.1 | Velocidad y derivada | Que una foto no enseña el movimiento, y dos sí |
| 1.2 | La integral, y escribir un simulador | A imaginar lo que va a pasar |
| 1.3 | Fuerza, masa y las tres leyes | A pesar mirando |
| 1.4 | Seno, coseno y radianes | Dónde tiene un nudillo que no ha visto nunca |
| 1.5 | Muelle, freno y estabilidad | A quitarse un temblor |

Todo con una cámara y un poco de física. No has comprado ni un sensor. Has aprendido a **saber qué estás mirando**.

Estoy muy orgulloso. Y no lo digo por decir: esto que has hecho en diez cartas es un curso de física entero, y hay gente que lo aprueba sin enterarse de que un columpio es una rueda disfrazada.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y una rueda disfrazada | Recuadro y Parte 1 |
| 3. El ritmo de un muelle | Parte 2 |
| 4. Cuando el simulador explota | Partes 3 y 4 |
| 5. La fórmula del freno justo | Parte 5 |
| 6. No se puede frenar con los ojos | Parte 6 |
| 7 y 8. Errores típicos y simplificado | Partes 7 y 8 |
| 9 y 10. Por dentro y palabras | Partes 9 y 10 |
| Has terminado la etapa 1 | Parte 11 |

Una hora y tres cuartos. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: una guitarra en una habitación vacía. Alguien roza una cuerda, y suena un la. Alguien la pulsa con rabia, y suena un la. Dentro de la cuerda hay una rueda que no ha visto nadie.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Un dedo ya lo dominas. En la etapa 2 abrimos el robot por dentro: dieciséis motores, un ojo que hay que colocar en su sitio, y una mano entera que mover a la vez sin que se haga un nudo. Tómate unos días antes. Y si quieres repasar algo, que sea la Parte 6.4: es la primera vez que varias cosas que sabías por separado se han juntado para hacer algo que ninguna podía hacer sola.
