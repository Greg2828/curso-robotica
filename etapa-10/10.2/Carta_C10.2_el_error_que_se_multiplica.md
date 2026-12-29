# Carta del cuaderno C10.2

## El surco torcido

*Para leer antes de abrir `C10.2_el_error_que_se_multiplica.ipynb`. Va después de la carta de P10.2.*

---

Querido nieto:

El primer día que mi padre me dejó llevar el arado, me dijo una sola cosa: «Pégate al surco de al lado».

Era fácil. El último surco lo había hecho él, recto como una vela. Yo no tenía más que ir pegado. Y el siguiente, pegado al mío. Y el siguiente, pegado al anterior.

A mitad de la mañana había una piedra. El arado dio un respingo. Me salió una **barriguita** en el surco. Nada. Dos dedos.

El siguiente, pegado a la barriguita, tuvo barriga. Y el otro. Y el otro. Y como yo iba un poco nervioso, cada vez me abría una pizca de más.

A la hora de comer, mi padre se subió al ribazo, y miró.

Aquello parecía un **río**.

—¿Tú a qué mirabas? —me preguntó.

—Al surco de al lado.

—Y yo te lo dije. Culpa mía. —Me puso la mano en el hombro, y me señaló un chopo, al fondo de la linde—. Yo nunca miro el surco. Miro **aquello**.

Se le había olvidado contármelo. Lo hacía tan bien que ni se acordaba de que lo hacía.

Hoy vas a entender tres cosas. Por qué dos dedos acabaron en un río. Por qué un maestro que no se tuerce nunca enseña mal. Y qué es el chopo.

La carta se lee en una hora corta. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C8.5:** si cada paso sale bien 99 veces de cada 100, diez pasos seguidos salen bien 90.
>
> **De P10.2:** el examen de papel pregunta en los sitios donde estuvo el experto. Y los intentos que se alejaban más de 3 centímetros de lo conocido no acababan bien ninguno.
>
> **De P3.3:** mínimos cuadrados. Los números que mejor copian unas respuestas.

---

## Parte 1 · El muro

En P10.2, una red se equivocaba 2 milímetros en el examen de papel. Y no conseguía acabar la tarea.

> **¿Cómo puede un error tan pequeño hacer tanto daño?**

---

## Parte 2 · Equivocarse y perderse

Dos caminantes van por el monte, con niebla. Los dos se despistan igual de poco. En cada paso, una vez de cada cien, pisan fuera del sendero.

- **El primero vuelve.** Lo nota, y al paso siguiente está otra vez en el sendero.
- **El segundo se pierde.** Pisa mal una vez, y ya no lo encuentra. Todos los que quedan los da fuera.

En el examen de papel sacan la misma nota. Noventa y nueve de cada cien, los dos.

Cinco pasos. El despiste, en el tercero: no, no, **sí**, no, no. El primero ha dado 1 paso malo. El segundo, 3. El del despiste, y los dos que quedaban. Contando desde cero, el sitio del primer despiste es el 2. Y 5 − 2 = **3**.

*(El «Tu turno 1»: `len(despistes) - desde`.)*

Veinte mil paseos de cada:

| Pasos del camino | El que vuelve | El que se pierde |
|---|---|---|
| 10 | 0,1 malos | 0,5 |
| 20 | 0,2 | 2,0 |
| 40 | 0,4 | **7,3** |
| 80 | 0,8 | **25,1** |

Dobla el camino. El que vuelve da el doble de pasos malos. El que se pierde, casi **cuatro veces** más.

¿Por qué cuatro? Se juntan dos cosas. En un camino el doble de largo hay el doble de ocasiones de despistarse. **Y** cuando te despistas, te queda el doble de camino por hacer mal. Dos por dos. Crece con el **cuadrado**, como una baldosa a la que le doblas el lado.

Lo demostraron Stéphane Ross y Drew Bagnell en 2010, justo para robots que copian. La red de P10.2 es el segundo caminante.

Y piensa lo que significa. Para hacer un trabajo diez veces más largo, al primero le basta con seguir igual. El segundo tendría que ser **cien** veces mejor. No se arregla despistándose menos. Se arregla aprendiendo a **volver**.

---

## Parte 3 · ¿Cuánto queda del error?

Perderse del todo a la primera es una exageración. En la vida uno se tuerce un poco, y luego un poco más, o un poco menos. ¿De qué depende?

Imagina que en cada paso pasan dos cosas. Del desvío que llevabas **queda una parte**. Y se añade un milímetro de fallo nuevo. Llevas 10, y queda 0,6: 6 + 1 = **7**.

*(El «Tu turno 2»: `queda * desvio + 1`.)*

El mismo milímetro en cada paso. Tres vidas:

![Lo que se desvía según los pasos. Si queda 0,6, la línea sube a dos y medio y se queda plana. Si queda 1, sube derecha hasta treinta. Si queda 1,3, se dispara y se sale de la gráfica antes del paso doce](imagenes/C10.2_tres_vidas.png)

| Queda | A los 5 pasos | A los 15 | A los 30 |
|---|---|---|---|
| **0,6** | 2,3 mm | 2,5 | 2,5 |
| **1** | 5 | 15 | 30 |
| **1,3** | 9 | 167 | **8.730** |

Con 0,6 se **planta**. Puedes andar mil pasos. Con 1, suma y sigue: es ir pegado al surco de al lado. Con 1,3, casi nueve metros. Es ir pegado, y además nervioso.

¿Dónde se planta? Hay una cuenta bonita. Uno, entre lo que **no** queda. Con 0,6 no queda 0,4, y 1/0,4 = 2,5. Con 0,9, 10. Con 0,99, 100. Basta con que se quite **algo** en cada paso, por poco que sea, para que un día se plante.

Todo depende de si ese número está por debajo o por encima de **uno**. Y el examen de papel no lo ve. Solo mide el milímetro.

En las redes de P10.2 se midió. Se les mintió: «tu mano está 20 milímetros más allá». De esos 20, en la orden quedaban 15 y 18, de media. Pero en uno de cada diez sitios quedaban **más de 40**. Ahí, un desvío se dobla en una décima de segundo.

---

## Parte 4 · El maestro perfecto

### 4.1 · Dos maestros

¿Y por qué no corrige la red? Porque nadie le enseñó. Se ve mejor con un coche.

La carretera gira un poco en cada instante. El conductor ve dos cosas: la **curva** que viene, y su **desvío**, lo que está fuera del centro. Y mueve el volante. Hay dos maestros:

- **El perfecto.** Gira justo lo que pide la curva. Su desvío es siempre cero.
- **El normalito.** Le tiembla el pulso. Se tuerce un poco, y entonces corrige.

Falta mover el coche. El desvío nuevo es el que llevaba, más lo que mueve el volante, menos lo que gira la carretera, más el viento. Llevas 1, giras 0,5, la carretera gira 0,2, y el viento te da 0,1: 1 + 0,5 − 0,2 + 0,1 = **1,4**.

*(El «Tu turno 3»: `desvio + volante - curva + viento`.)*

El alumno es muy simple. Solo aprende dos números: cuánto caso hacer a la curva, y cuánto al desvío.

### 4.2 · Léelo dos veces

| Aprendió de… | Caso a la curva | Caso al desvío | Falla en el papel | Viajes sin salirse |
|---|---|---|---|---|
| **El perfecto** | 1,00 | **0,00** | **0 cm** | **10 de 50** |
| El normalito | 1,01 | −0,50 | 3,9 | **50 de 50** |

![Ocho viajes de cada alumno. Los del alumno del perfecto se van abriendo, unos hacia un lado y otros hacia el otro, y varios pasan de la cuneta. Los del alumno del normalito son una línea fina en el centro](imagenes/C10.2_dos_alumnos.png)

El que saca un **diez** en el papel se sale en 40 viajes de 50. El que falla casi cuatro centímetros, en ninguno.

Mira la columna del desvío. El alumno del perfecto le hace **cero** caso. Y es lógico. En sus lecciones, el desvío valía siempre cero. Nunca vio para qué servía mirarlo. Del desvío le queda 1: lo arrastra entero.

El otro vio al maestro torcerse y corregir, cientos de veces. Aprendió −0,5: si te vas a la derecha, vuelve la mitad. Le queda 0,5, y el error se apaga.

El chopo es la columna del desvío. Mi padre lo miraba sin darse cuenta. Y como no se torcía nunca, yo no vi que lo mirara.

> **De quien no se equivoca no se aprende a volver.**

### 4.3 · ¿Cuánto caso hay que hacer?

Me picó la curiosidad. ¿Hace falta el −0,5 justo? Probé con otros, 200 viajes cada uno:

| Caso al desvío | No se sale, de 100 |
|---|---|
| −0,5 | 100 |
| −0,2 | 100 |
| **−0,05** | **100** |
| −0,01 | 85 |
| 0 | 22 |
| **+0,01** | **0** |

Con corregir una **veinteava** parte en cada instante ya no se sale nunca. No hace falta ser rápido, ni fino. Hace falta hacerle un poco de caso al chopo.

Y mira la última. Un pelito en el sentido contrario, y no acaba ni uno. Entre −0,05 y +0,01 hay seis centésimas, y es la diferencia entre llegar siempre y no llegar jamás.

> **Buen sitio para parar.** Un error que se apaga no hace daño, por grande que sea. Uno que se arrastra, sí, por pequeño que sea. Y a apagarlo solo enseña quien se ha torcido alguna vez.

---

## Parte 5 · Mentir para enseñar

¿Y si solo tienes grabado al perfecto? No puedes pedirle que conduzca peor.

Pero puedes hacer **trampa** con las grabaciones. Coges un instante en el que iba centrado. Finges que iba un poco torcido. Y escribes el volante que habría hecho falta para volver.

¿Cuál? Movió el volante 0,3. Si hubiera estado 0,1 a la derecha, para acabar en el mismo sitio tendría que girar eso de menos: **0,2**.

*(El «Tu turno 4»: `volante - finge`.)*

Lo hizo Dean Pomerleau en 1989, con ALVINN, una furgoneta que aprendía a conducir mirando a una persona. Y en 2016, NVIDIA, con tres cámaras: la del centro, y una a cada lado, que veía la carretera como si el coche fuera torcido.

Las **mismas** grabaciones del maestro perfecto, con esas mentiras. El alumno aprende a hacerle caso al desvío con −1: si estás torcido, vuelve entero. Viajes sin salirse: **50 de 50**.

¿Y cuánto hay que mentir? Pensaba que mucho. Probé con una mentira en una de cada diez lecciones. Y con mentiras de un solo centímetro. Aprende **lo mismo**. Le basta con ver unas pocas veces para qué sirve mirar.

Ahora bien. Me equivoqué a propósito de signo. `volante + finge`. El coche se sale en todos los viajes, y a los pocos segundos está fuera del universo. Hay que **saber cómo cambia la respuesta** cuando cambia la situación. En el coche es fácil. Si no lo sabes, esta trampa no la hagas.

---

## Parte 6 · ¿Y la cámara? El mismo truco, en la mano

En la mano es todavía más fácil, y es muy elegante.

La orden de la mano no es «avanza tanto». Es **un sitio**: «ve ahí». Así que si le mientes sobre **dónde está**, y dejas la orden como estaba, le estás enseñando justo lo que le faltaba. «Desde ahí, ven **aquí**.»

Es el chopo.

Basta con que le **tiemblen** los números al estudiar. Unos milímetros, distintos cada vez. Una línea. Con las 50 demostraciones del maestro constante:

| | Sin temblor | Con temblor |
|---|---|---|
| Dejan bien la pieza, de 32 | 18 | **31** |
| Tarea entera, con vuelta, de 32 | 1 | **31** |
| Cinco piezas seguidas, sin parar | 0 de 48 | **22 de 24** |

De no acabar casi nunca, a no parar. ¿Se ha terminado la etapa, entonces? No. Mira qué pasa si la mano **empieza fuera** de su sitio:

| Empieza… | Con temblor, tarea entera |
|---|---|
| En su sitio | 23 de 24 |
| 5 cm más allá | 20 |
| 10 cm | 15 |
| 20 cm | **9** |

El temblor **ensancha** el sendero. Con eso basta para no salirse solo. Pero si algo te saca, un empujón, alguien que pasa, cuanto más lejos te deja, peor. Y del temblor no se aprende nada de lo que nunca salió en una demostración. Una pieza que se cae, por ejemplo.

Para eso hay que **haber estado allí**. Y es el tema 10.3.

---

## Parte 7 · Lo que está simplificado

**El caminante es un caso extremo.** Entre volver siempre y no volver nunca hay de todo. Los robots de verdad están en medio.

**«Queda» no es un solo número.** En la mano hay siete, y cambia de un sitio a otro. Un sitio malo en medio del camino basta para perderse.

**El coche corrige en línea recta.** Con el doble de desvío, el doble de volante. Coger una pieza no es así. Un centímetro más allá, los dedos chocan.

**Todo esto supone que el robot se entera.** Si no ve su desvío, ni lo siente, no hay maestro que lo arregle. Con niebla no se ve el chopo.

---

## Parte 8 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El que se pierde da menos pasos malos que el que vuelve | Has restado al revés. Son **todos** menos los que dio bien |
| Las tres vidas salen iguales | Falta multiplicar por `queda` |
| Todos los alumnos se salen | En `mueve`, la curva se **resta** |
| Con mentiras se sale siempre | `volante - finge`, con el menos |

---

## Parte 9 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Error acumulado | El que crece porque cada fallo te lleva a un sitio donde fallas más |
| Crecer con el cuadrado | Al doblar una cosa, la otra se hace cuatro veces mayor |
| Aumentar los datos | Fabricar ejemplos nuevos con los que tienes, sabiendo cómo cambia la respuesta |

Y lo que viene. Cuatro defensas, un tema para cada una:

| Defensa | Qué ataca | Dónde |
|---|---|---|
| Preguntar al maestro cuando se pierde | Que nadie enseñó a volver | 10.3 |
| Mirar mejor lo que importa | El fallo de cada paso | 10.4 |
| Decidir muchos pasos de una vez | Menos ocasiones de despistarse | 10.5 |
| No hacer la media de dos maestros | Que las respuestas se contradigan | 10.6 |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Equivocarse y perderse | Partes 1 y 2 |
| 3. ¿Cuánto queda del error? | Parte 3 |
| 4. El maestro perfecto | Parte 4 |
| 5. Mentir para enseñar | Parte 5 |
| 6. El mismo truco, en la mano | Parte 6 |
| 7. Lo que esta cuenta no cuenta | Parte 7 |
| 8 y 9. Para qué te servirá, y palabras | Parte 9 |

Una hora, y cuatro «Tu turno», todos de una línea. Las celdas son instantáneas.

La imagen para llevarte: un campo recién arado que parece un río. Y al fondo, un chopo que nadie te ha dicho que mires.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Mi padre no quiso arreglarlo. Sembró encima. En junio se veía el trigo haciendo curvas desde la carretera, y la gente preguntaba. Si hoy algo se te resiste, coge un folio y dibuja una raya recta a mano. Debajo, otra, copiando la de arriba. Y otra. Haz veinte. Y luego mira la primera y la última.
