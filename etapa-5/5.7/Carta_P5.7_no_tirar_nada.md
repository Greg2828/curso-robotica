# Carta del cuaderno P5.7

## El cajón de los cordeles

*Para leer antes de abrir `P5.7_no_tirar_nada.ipynb`. Va después de la carta de C5.6.*

---

Querido nieto:

Tu abuela no tira nada. Tiene un cajón con cordeles, corchos, tornillos sueltos, y una cajita que pone, de su puño y letra, *«Llaves que no sé de qué son»*. Llevo cuarenta años riéndome de ese cajón.

Y llevo cuarenta años yendo a él. Se rompe la persiana: un cordel. Cojea la mesa: un corcho. Un día se quedó atascado el trastero, y abrió **una de las llaves de la cajita**.

Yo soy de los otros. Uso, y tiro. Y luego compro.

La mano de P5.6 era como yo. Hacía 32 intentos, los exprimía diez veces, y a la basura. En el simulador da igual, porque allí los intentos salen gratis. Pero echa la cuenta con una mano de verdad. 4.800 intentos, a tres segundos cada uno: **cuatro horas** sin parar. Y un motor quemado.

Hoy la mano se vuelve como tu abuela. Se acuerda de todo, y repasa mientras practica. El algoritmo se llama **SAC**, y es el que se usa cuando cada intento cuesta dinero.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P5.6:** PPO tira los datos porque hablan de lo que la red pensaba *entonces*.
>
> **De C5.4:** las notas Q: lo que vale hacer *esto* estando *aquí*. Se corrigen con el premio, más lo que vale, derretido, lo que viene después.
>
> **De P2.5:** el álbum del balbuceo. Qué hizo, y qué pasó.

---

## Parte 1 · El muro

Pero espera un momento. En P5.6 y en C5.6 te convencí de que los datos viejos son **veneno**. Que era conducir mirando el retrovisor. Te enseñé una red que se iba al garete por exprimirlos. ¿Y ahora quieres guardarlos **todos**? ¿Los del primer día?

> **¿Cómo puede servir hoy lo que hiciste cuando no tenías ni idea?**

---

## Parte 2 · Lo que caduca y lo que no

### 2.1 · Dos frases

Lee estas dos frases:

> «Ese movimiento me salió mejor de lo que suelo hacer.»

> «Con el dedo aquí y el cubo ahí, moví el dedo así, y el cubo se acercó 3 milímetros.»

La primera **caduca**. En cuanto cambie lo que «suelo hacer», ya no es verdad. Es la pregunta de PPO.

¿Y la segunda? ¿Cuándo deja de ser verdad? **Nunca.** Da igual quién lo decidiera, y por qué, y si hoy haría otra cosa. Es un hecho del mundo. No es una opinión sobre la mano.

Un cordel es un cordel.

Pues entonces basta con cambiar la pregunta. En vez de «¿ha salido mejor de lo que suelo hacer?», preguntaremos: **«¿qué vale hacer esto aquí?»**. Esas son las notas Q de C5.4. Entonces cabían en una tabla. Hoy las dará una red a la que le entran **ocho** números, los seis del estado y los dos de la acción, y le sale uno.

### 2.2 · Un recuerdo

Un recuerdo son cuatro cosas: **lo que vio**, **lo que hizo**, **el premio** y **lo que vio después**. Quince números. Caben cien mil, y ocupan 6 megas. Menos que una foto del móvil.

### 2.3 · Repasar salteado

¿Y cómo se repasa? Se cogen 128 recuerdos **sueltos, al azar, de toda la memoria**. Uno de ayer. Uno del primer día. Tres de hace un rato.

*(El «Tu turno 1» es sacar 128 números al azar entre 0 y los que haya guardados. Con `torch.randint`. El tope es `guardados`, y no el tamaño de la tabla: más allá, las filas están vacías.)*

¿Por qué sueltos? Porque los recuerdos seguidos se parecen muchísimo entre sí. Repasar solo los de hoy es estudiar veinte veces la misma página, y olvidar lo de ayer.

Se dice que el cerebro hace algo parecido mientras duerme. En ratas se ha visto. Recorren un laberinto por la tarde, y por la noche, dormidas, repiten trozos de aquel recorrido. Desordenados, y a toda velocidad.

---

## Parte 3 · La que puntúa

### 3.1 · Un hecho viejo, valorado hoy

A esta red la llamaremos *la que puntúa*. ¿Cómo aprende cuánto vale mover el dedo así, estando así? Con un paso y una pregunta:

> lo que ha salido = premio + γ · nota de lo que haría **después**

Con un premio de 0,3 y una nota de después de 1: 0,3 + 0,95 × 1 = **1,25**.

*(El «Tu turno 2» es esa línea. Bellman, por enésima vez.)*

Fíjate en un detalle que lo es todo. «Lo que haría después», ¿a quién se le pregunta? No a la mano que vivió aquello, que era una patosa. A la mano **de ahora**. El hecho es viejo. La valoración se rehace con lo que sabe hoy.

Tu abuela guardó aquella llave sin saber lo que abría. El valor se lo puso el trastero, treinta años después.

### 3.2 · Los apuntes que cambian solos

Y aquí hay una trampa. Mira quién contesta a esa pregunta. **La misma red** que se está corrigiendo.

Es como estudiar con unos apuntes que se reescriben solos cada vez que los lees. Si la red se equivoca un poco hacia arriba, ella misma se da una respuesta correcta más alta. Que la sube más. Que le da una respuesta más alta…

El remedio es hacerle las preguntas a otra. A una **copia lenta** de la red, que la va siguiendo de lejos. En cada paso se acerca solo un 2 %. Si la lenta va por 1 y la rápida por 2, la lenta pasa a 1 + 0,02 × (2 − 1) = **1,02**.

*(El «Tu turno 3» es esa línea. La lenta, más un trocito de la diferencia.)*

![Una línea gris que da tumbos, la que aprende, y una azul que la sigue por encima, suave y con retraso](imagenes/P5.7_la_copia_lenta.png)

La copia no se entera de los sustos. Solo de hacia dónde va la cosa. Es el amigo al que le cuentas un disgusto, y te dice: «Llámame el jueves, y si te sigue pareciendo tan grave, hablamos».

---

## Parte 4 · La que hace

### 4.1 · Esta vez la cuesta sí se ve

¿Y quién decide? Otra red, como siempre. Pero ahora lo tiene mucho más fácil.

En P5.5, para saber si una acción era buena, había que **probarla** en el mundo, y esperar el grito desde el patio. Aquí le puede preguntar a la que puntúa. «¿Y si moviera un poco más a la derecha?» «Sube.» La que puntúa es una red, y a una red sí se le puede hacer `backward`. Se camina hacia donde la nota suba. Es la cuesta de C3.3, y esta vez la **ve**.

### 4.2 · El gusto por la sorpresa

Queda un detalle, y es el que da la S de SAC: *soft*, suave.

En P5.5, el atrevimiento lo pusimos nosotros. 0,25, para todo. Después de probar varios. Con 0,6 no aprendía nada. ¿Y si lo decidiera **ella**, en cada situación?

La red dará cuatro números: dos ideas, y dos **anchuras**. Pero hay un peligro. Si la dejas, se hará la cobarde enseguida. Encuentra algo que funciona, pone la anchura a cero, y lentejas para toda la vida. Así que se le da un pequeño **premio por seguir sorprendiéndose** a sí misma. Pequeñito: 0,01 por la sorpresa de lo que hace.

Lo que quiere subir es *la nota, más ese gusto*. Con notas 1 y 2, y sorpresas 100 y 0:

```text
1 + 0,01 × 100 = 2          2 + 0,01 × 0 = 2          media = 2, y como error, −2
```

*(El «Tu turno 4» es eso. El menos es porque los optimizadores bajan.)*

Mira lo bien pensado que está. Donde la nota cambia mucho según lo que hagas, manda la **nota**, y la red se vuelve precisa. Donde da igual, manda el **gusto**, y sigue probando cosas. Atreverse sale gratis justo donde no cuesta nada.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Los hechos no caducan. Lo que caduca es la opinión sobre los hechos. Así que se guardan todos, y se vuelven a valorar cada vez con lo que se sabe hoy. Una red puntúa, otra hace, y una copia lenta evita que se crea sus propias fantasías.
>
> Falta montarlo, y ver si vale la pena.

---

## Parte 6 · Montarlo

En cada paso de las 32 manos: moverse, guardar los recuerdos, y **ocho repasos** de 128 recuerdos sueltos. Al empezar, dos tandas de solo juntar. No se puede repasar una libreta vacía.

![Seis curvas de aciertos según los intentos. Las tres verdes, SAC, suben casi en vertical y pasan de 160 entre los 350 y los 550 intentos. Las tres azules, PPO, tardan entre 1.760 y 2.880](imagenes/P5.7_sac_y_ppo.png)

Tres manos de cada clase. La raya de puntos es la marca de P5.6, 8 de cada 10. Las verdes la tocan con 350, 380 y 540 intentos. Las azules, con 1.760, 2.240 y 2.880. **Cinco o seis veces más.**

Pero ahora mira el **reloj**. En el cuaderno, 800 intentos de SAC tardan 38 segundos. Y 3.200 de PPO, 30. ¡SAC ha tardado **más**, con cuatro veces menos intentos! Porque se pasa el rato pensando.

¿Cuál es mejor? Ninguno. La pregunta buena es otra: **¿qué te sale caro?** En un simulador, los intentos son casi gratis. Gana PPO. Con una mano de verdad, lo caro es el intento, y pensar sale barato. Gana SAC.

Tu abuela y yo no vamos a ponernos nunca de acuerdo sobre el cajón. Pero es que ella creció en la posguerra, y yo al lado de una ferretería.

---

## Parte 7 · Quitar piezas

Lo de siempre. Una pieza fuera, y lo demás igual. Aciertos de 200, con quince tandas:

| | En el cuaderno | Mis cuatro semillas |
|---|---|---|
| Entera | 163 | 180 · 139 · 176 · 153 |
| Olvidando todo menos la última tanda | 149 | 115 · 156 · 118 · 132 |
| **Sin copia lenta** | **3** | 8 · 12 · 23 · 42 |

Sin la copia lenta, se hunde. Sin remedio. Es la pieza que lo sostiene todo, y desde fuera ni se ve. Quise saber qué le pasaba **por dentro**, y miré las notas que ponía. Las de la entera andaban, de media, por el medio centímetro. Las otras, por 0,9, 3,4, 3,9 y **8,6**. Ocho centímetros y medio, de media, en una mesa donde el cubo nunca sale a más de cuatro de su meta. Se había creído sus propias fantasías.

Olvidar también cuesta, aunque menos. Y una vez, la segunda, salió mejor olvidando. Con cuatro semillas no me atrevo a decirte más.

---

## Parte 8 · Lo que ve la mano

Con el ojo, una foto antes de cada decisión: 33 de 40. Como siempre.

Y la cuenta por la que hemos venido. A tres segundos por intento, con una mano de verdad:

| | Intentos | Reloj |
|---|---|---|
| PPO | 4.800 | **cuatro horas** |
| SAC | 800 | **cuarenta minutos** |

Con esa diferencia se decide si un proyecto se puede hacer con un robot de verdad, o no.

---

## Parte 9 · La mente del robot

La que puntúa sabe contestar a algo que ninguna red anterior sabía. No «¿qué hago?». Ni «¿cómo estoy?». Sino **«¿y si hiciera esto otro?»**.

Así que se lo preguntamos. Todas las acciones posibles, en tres situaciones:

![Tres mapas de colores. En cada uno, el eje vertical es mover hacia delante y el horizontal mover de lado; claro es buena nota y oscuro mala. Un punto rojo marca lo que elige. Con la meta delante o a un lado, lo claro está arriba. Con el cubo ya en la meta, lo claro va del centro hacia abajo](imagenes/P5.7_el_abanico.png)

Lo claro, buena nota. Lo oscuro, mala. El punto rojo es lo que elige.

**1. ¿Qué percibe, y qué se le escapa?**

Los mismos seis números. Pero además ve el **abanico** de lo que podría hacer, y cuánto se juega en cada cosa.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Mira el tercero. El cubo ya está en la meta. ¿Dónde está lo claro? Abajo: quedarse quieta, o echarse **atrás**. Y ella retrocede. Nadie le ha dicho que se aparte, y apartarse da cero. Lo que ha aprendido es que quedarse pegada al cubo es un **riesgo**.

**3. ¿Cómo decide?**

La que hace no mira el mapa entero. Apunta a la zona clara. No siempre da con el punto más alto, pero cae en la parte buena.

**4. ¿Qué ha cambiado dentro al aprender?**

Mira los atrevimientos. Al nacer eran 0,25 en todo. Estos son los del cuaderno:

| Situación | Hacia delante | De lado |
|---|---|---|
| Detrás del cubo, meta delante | 0,65 | **0,11** |
| Detrás del cubo, meta a un lado | 0,55 | **0,11** |
| El cubo ya en la meta | 0,47 | 0,21 |

Hacia delante, muy atrevida. Da igual pasarse un poco, ya corregirá. De lado, finísima. Un error de lado, y el dedo se sale del cubo.

**Ha descubierto ella sola dónde hay que tener cuidado.** Yo, en P5.5, le puse el mismo número para las dos cosas. Porque no se me ocurrió que pudieran ser distintas.

**5. ¿Qué ayuda necesita ahora?**

Que alguien le compruebe las notas. Son lo que ella **cree**.

Pues lo comprobé. Cuatrocientos cubos nuevos. Antes de empezar, le pregunté a la que puntúa cuánto iba a ganar con cada uno. Y luego dejé que lo jugara. Prometía **1,46** centímetros, de media. Ganó **1,47**. Una red honrada. Pero mira lo que viene ahora.

---

## Parte 10 · Dónde está hoy el aprendizaje

En **tres** sitios: en la que hace, en la que puntúa, y en la **memoria**.

El cuaderno dice una cosa muy fuerte. *Borra las dos redes, y guarda la memoria: podrías volver a entrenarlas sin mover la mano.* Me pareció tan fuerte que lo hice.

Cogí la memoria de la mano entrenada: 20.000 recuerdos. Tiré las redes. Hice nacer otras tres, desde cero, y las puse a repasar aquella memoria. Sin mover el dedo ni una vez. Acertaron **174, 176 y 157** de 200.

Es verdad. La mano entera estaba en la libreta.

Entonces me vine arriba, e hice otra prueba. Una mano patosa, que da **palos de ciego**: empuja más o menos hacia delante, con muchísimo azar, y acierta 10 de 200. Guardé sus 20.000 recuerdos. ¿No decíamos que los hechos no caducan, los haga quien los haga? Pues venga, a repasar:

| Repasos de los recuerdos patosos | Aciertos | Lo que promete ganar | Lo que gana |
|---|---|---|---|
| 400 | **52** | 0,5 cm | 0,6 cm |
| 1.500 | 1 | 11 cm | 0 |
| 4.600 | 1 | **86 cm** | 0 |

Mira la primera fila. ¡Funciona! De una maestra que acierta 10 sale una alumna que acierta 52. Y luego, cuanto más estudia, peor. Hasta prometer ochenta y seis centímetros en una mesa que mide diez.

¿Qué ha pasado? Que la patosa nunca hizo ciertas cosas. Y de esas cosas, la que puntúa no tiene ni un recuerdo. ¿Se calla? No. **Se lo inventa.** Alguna de las fantasías le sale alta. La que hace, que busca la nota más alta, va derecha a ella. Y como nadie mueve el dedo, nunca se lleva el chasco que la habría curado.

Los recuerdos ajenos valen. Pero hay que seguir **pisando el suelo** mientras se repasan. SAC lo hace: un paso, ocho repasos. Tu abuela también. Guarda las llaves, pero las prueba en la cerradura.

**¿Y un cerebro?** También nosotros parecemos tener dos maneras de recordar. Una rápida, que guarda episodios sueltos casi a la primera: el día que se atascó el trastero. Y otra lenta, que va sacando de ellos las costumbres. Esa idea es de los años noventa, se llama *sistemas de aprendizaje complementarios*, y es una de las que inspiraron esta clase de algoritmos.

**Dónde falla la comparación.** La memoria de la mano es perfecta. Cada recuerdo está intacto, y todos valen igual. La nuestra se inventa trozos, guarda mejor lo que nos asustó, y se reescribe cada vez que la usamos. Lo de la llave del trastero, tu abuela lo cuenta de otra manera.

---

## Parte 11 · El hito

**Igualar a PPO con menos intentos.** La marca de PPO era 8 de cada 10, y le costó 4.800. Una mano nueva, con SAC, tiene que llegar con **800**. Y para que se vea la diferencia, a PPO le dan los mismos 800. Al cuaderno le salieron 186 de 200 y **67**.

| Línea | Cómo leerla |
|---|---|
| `copy.deepcopy(puntua)` | Una copia de verdad, con sus propios mandos |
| `hace(estados).chunk(2, dim=1)` | Parte las cuatro columnas en dos y dos |
| `campana.rsample()` | Un número al azar de la campana, sin cortar el camino de vuelta de `backward` |
| `lambda tanda, decidir: ...` | Una función pequeña, sin nombre. Aquí, «cada cinco tandas, examínala y apunta» |
| `torch.log(1 - accion ** 2 + 1e-6)` | Al pasar por `tanh`, los valores se aprietan cerca de 1 y −1. Esto lo tiene en cuenta en la sorpresa |

---

## Parte 12 · Por dentro, y si algo se atasca

Del taller, lo nuevo es solo el bloque de P5.6, con `ppo(semilla, tandas)` ya montado.

| Qué ves | Qué pasa |
|---|---|
| Se queda en 0 aciertos | Mira la copia lenta. Si se mueve de golpe, las notas se disparan |
| Tarda muchísimo | Son 4.600 repasos. En una Raspberry Pi 5, menos de un minuto. No hace falta GPU |
| Sube, baja y vuelve a subir | Es normal. Las notas van cambiando mientras aprende |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Memoria de experiencia | Todos los recuerdos, para repasarlos salteados. En los libros, *replay buffer* |
| La que puntúa | La red Q: cuánto vale hacer esto estando aquí |
| Copia lenta | *Target network*: a quien se le hacen las preguntas |
| SAC | *Soft actor-critic*: memoria, la que puntúa, la que hace, y el gusto por la sorpresa |

La memoria vuelve en la etapa 7, con objetos que se rompen o se gastan. Aprender con pocos intentos, en el 5.11, con la mitad todavía. Y aprender de los recuerdos de **otro**, cuando la mano vea demostraciones.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro y Parte 1 |
| 2. Un recuerdo que no caduca | Parte 2 |
| 3. La red que pone nota a todo | Parte 3 |
| 4. La que hace: nota alta, y sin volverse previsible | Partes 4 y 5 |
| 5. Montarlo | Parte 6 |
| 6. Quitar piezas | Parte 7 |
| 7. Lo que ve la mano | Parte 8 |
| 8. La mente del robot | Parte 9 |
| 9. Dónde está el aprendizaje | Parte 10 |
| 10. Hito 5.7 | Parte 11 |
| 11 a 13. Por dentro, problemas y palabras | Partes 12 y 13 |

Dos horas, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una cajita de cartón, con una letra muy redonda, que dice «Llaves que no sé de qué son».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** ¿Se puede aprender el camino recto mirando a alguien que va dando tumbos? En la carta de C5.7 te cuento lo de Nicasio, que tardaba dos horas en hacer diez minutos. Y te enseño, en pequeño, cómo se rompe cada pieza que hoy hemos puesto. Si hoy algo se te resiste, será por qué el recuerdo de una patosa sirve. Repite la frase larga de 2.1 en voz alta. Y dime dónde pone que lo hizo bien.
