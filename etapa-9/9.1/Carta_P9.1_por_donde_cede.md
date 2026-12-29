# Carta del cuaderno P9.1

## La cómoda de mi suegra

*Para leer antes de abrir `P9.1_por_donde_cede.ipynb`. Va después de la carta de C8.6. Con esta empieza la etapa 9.*

---

Querido nieto:

Mi suegra tenía una cómoda de nogal, más vieja que ella. Seis cajones, todos iguales. El mismo tirador de latón, la misma cerradura, el mismo brillo.

Y cada uno se abría a su manera.

El primero, derecho. El segundo había que llevarlo hacia la ventana. El tercero, hacia la puerta, y sin prisa. La madera se había ido torciendo por dentro, cada cajón a su aire. Y por fuera no se notaba **nada**.

La primera vez que me mandó a por una servilleta tiré del segundo, derecho. No salía. Tiré más. Crujió.

—¡Quieto! —me dijo desde la mesa, sin volverse—. No le mandes. Tira un poquito y **déjate llevar**.

Tiré un poquito. Aflojé la mano. Y el cajón, él solo, me la llevó hacia la ventana.

La segunda vez ya no dudé. Fui derecho a la ventana. Mi suegra asintió, y yo creo que ese día me dio permiso para casarme.

Ella tenía dos sabidurías distintas. Sabía abrir **cajones**. Y sabía cómo era **cada uno** de los suyos. Hoy, tu mano aprende las dos.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C1.1:** un newton es lo que pesa, más o menos, un vaso con dos dedos de agua.
>
> **De C2.1:** el producto escalar de dos flechas dice cuánto va una en la dirección de la otra.
>
> **De P4.5:** una mano blanda cede un poco cuando la empujan, como un muelle.

---

## Parte 1 · El muro

Hasta hoy, todo lo que ha cogido la mano estaba **suelto**. Podía llevarlo por donde quisiera. Un cajón, no. Solo se mueve por su guía. Tira hacia otro lado, y no sale. Tira muy fuerte, y se rompe.

> **¿Cómo se abre algo que solo se mueve de una manera, si no sabes de cuál?**

---

## Parte 2 · Lo que ve la mano: todos iguales

Tres cajones. Uno sale recto. Otro, torcido 40 grados a la izquierda. Otro, 40 a la derecha. Esto es lo que ve su ojo **antes** de tirar:

![Tres fotos desde el ojo de la mano. Un tirador y un mueble. Las tres son idénticas](imagenes/P9.1_tres_iguales.png)

No busques las diferencias. El cuaderno las ha restado, punto por punto. Lo más que cambia un punto de una foto a otra: **cero**.

La vista no puede ayudarla. El dato que falta **no está en la foto**. Ni la mejor cámara del mundo. Hay que tocar.

El brazo de verdad trae un sensor en la **muñeca**, que mide la fuerza entre el brazo y la mano. Hoy se estrena.

---

## Parte 3 · Lo que avisa

### 3.1 · Un cuarto de vuelta

La fuerza sola no dice mucho. Tirar de un cajón siempre cuesta algo. Lo que avisa de que vas mal es la fuerza **de lado**, la que no va por donde tiras.

¿Y qué es «de lado»? Tu flecha, girada un cuarto de vuelta. Si tiras hacia (1, 0), de lado es (0, 1). Si tiras hacia (0, 1), de lado es (−1, 0). Se cambian de sitio, y el primero lleva un menos.

*(El «Tu turno 1»: `np.array([-tira[1], tira[0]])`.)*

Fíjate en lo que **no** necesita saber. Por dónde va la guía. Le basta con saber hacia dónde está tirando **ella**. Y eso sí lo sabe.

### 3.2 · Lo que sobra

Ahora, cuánta de la fuerza va de lado. Es el producto escalar.

Tira hacia (−1, 0). De lado es (0, −1). Nota una fuerza de (−6, 4). −6 · 0 + 4 · (−1) = **−4**. Hay 4 newtons empujándola hacia el otro lado. Y si nota (−6, 0): cero. Todo va por donde tira.

*(El «Tu turno 2»: `fuerza @ de_lado(tira)`. El signo dice hacia qué lado.)*

### 3.3 · A lo bruto

Primero, sin ceder nada. Como yo la primera vez:

| La guía se tuerce… | Se abre, de 200 mm | Fuerza más grande |
|---|---|---|
| 0 grados | 174 mm | 6 N |
| 10 | 165 | 21 |
| 20 | 165 | **51**: lo rompe |
| 30 | 159 | **71**: lo rompe |
| 40 | 85 | **69**: lo rompe |

Con la guía recta, una pluma. Con diez grados de torcida, el triple de fuerza, y pasa. A partir de veinte, el cajón se abre… y se rompe.

La fuerza que sobra no abre más. Solo aprieta la madera. El límite del cuaderno está en **30** newtons. Por encima, cruje.

---

## Parte 4 · Déjate llevar

### 4.1 · Apartarse

La mano tira hacia un lado. La guía la obliga a ir por otro. Pelean. ¿Quién tiene que ceder? La guía es de nogal.

En cada paso, la mano avanza 5 milímetros hacia donde tira. **Y además** se aparta un poco de lado, según la fuerza que nota. Tantos milímetros por cada newton. Cede 0,5, y nota 10 newtons: se aparta **5** milímetros.

*(El «Tu turno 3»: `cede * de_lado_nota`. Es la línea más corta del día, y la que lo cambia todo.)*

### 4.2 · El mismo cajón

![La fuerza según lo que se ha movido la mano, con el cajón torcido 40 grados. Sin ceder sube y sube, cruza el límite de treinta y llega a setenta. Cediendo medio milímetro por newton, se queda siempre muy por debajo](imagenes/P9.1_dejate_llevar.png)

| Torcido 40 grados | Fuerza más grande | Se abre |
|---|---|---|
| Sin ceder | **69 N** | a medias |
| Cede 0,5 mm por newton | **14 N** | entero |

(El final de la línea roja no es que haya aprendido. Es que el tirador se le ha **escapado** de los dedos, y ya no tira de nada.)

Cinco veces menos fuerza. Y abre **más**.

Y fíjate en lo que **no** ha hecho. No ha calculado hacia dónde sale la guía. No se lo ha dicho nadie. No lo sabe ni ahora. Solo se ha dejado llevar un poquito en cada paso.

> **Buen sitio para parar.** El ojo no lo ve. La fuerza de lado lo dice. Y la mano, en vez de pelear, se aparta.

---

## Parte 5 · ¿Cuánto hay que ceder?

Le hemos puesto 0,5 porque sí. Que lo averigüe **ella**.

Prueba siete maneras de ser blanda, con diez cajones cada una, y se queda con la que más abra. Y para practicar, el listón más alto: sin pasar de **20** newtons. Quien entrena con 20 llega tranquilo a un examen de 30.

Ha probado 0, 1 y 2. Ha abierto 1, 7 y 3. El mayor es el segundo. Se queda con **1**.

*(El «Tu turno 4»: `cedes[np.argmax(buenos)]`. `argmax` dice en qué puesto está el mayor.)*

| Cede… | Abre bien, de 10 | Fuerza más grande, de media |
|---|---|---|
| Nada | 4 | 22 N |
| 0,1 mm por newton | 5 | 24 |
| 0,25 | 8 | 14 |
| **0,5** | **10** | **8** |
| 1 | 5 | 20 |
| 2 | 3 | 36 |
| 4 | **0** | **84** |

Es una **montaña**. A la izquierda, tan dura que fuerza el cajón. En medio, los abre todos. Y a la derecha, otra vez mal. Pero por otro motivo. Cede tanto que se pasa de largo. Corrige, y se pasa hacia el otro lado. Y **tiembla**, cada vez más.

Quien piensa «cuanto más blanda, mejor» se equivoca igual que quien piensa «cuanto más dura, mejor». En la carta de C9.1 está la cuenta que dice dónde se rompe.

Me quedó una pregunta: ¿es una montaña o una **aguja**? ¿Hay que clavar el 0,5? Lo repasé con pasos más finos y veinte cajones cada vez. No hay que clavar nada. Entre 0,2 y 1 los abre **todos** por debajo de 30 newtons. Y con el listón de 20, entre 0,3 y 0,8, de 16 a 19 de los veinte.

Es una meseta ancha. Buena noticia: si te equivocas un poco al elegir lo blanda que es, no pasa nada.

---

## Parte 6 · La mente del robot: por dónde iba

### 6.1 · Lo que le ha enseñado el cajón

Después de abrirlo, la mano sabe una cosa que antes no sabía. Está en el **camino** que ha hecho.

¿Hacia dónde salía? La flecha que va de un punto del principio al último, encogida para que mida 1. Los primeros puntos no valen, porque ahí aún tiraba recto. Se empieza en el que está a un tercio.

Camino: (0, 5), (0, 0), (3, 4) y (6, 8). Son 4 puntos. A un tercio está el segundo, (0, 0). Del (0, 0) al (6, 8), la flecha es (6, 8), y mide 10. Encogida: **(0,6, 0,8)**.

*(El «Tu turno 5»: `flecha = camino[-1] - camino[len(camino) // 3]`, y luego `flecha / np.linalg.norm(flecha)`.)*

![Seis cajones vistos desde arriba. En cada uno, el camino que ha hecho la mano, en verde, y la guía de verdad, a rayas. Van casi pegados. Al principio la mano sale recta y enseguida se tuerce](imagenes/P9.1_los_seis_cajones.png)

El camino de la mano va casi encima de la guía. Se equivoca en **3 grados**, como mucho.

Esa guía está **dentro** del mueble. Ningún ojo la podía ver. Ahora está en la cabeza de la mano. Y la ha metido ahí el propio cajón, al llevarla.

### 6.2 · La segunda vez

La segunda vez ya no tantea. Tira **hacia donde recuerda**, con pasos más largos, y cede solo la mitad:

| Cajón | La primera vez | Cerrarlo | De memoria |
|---|---|---|---|
| 1 | 19 N, 36 pasos | 16 N | **7 N, 23 pasos** |
| 2 | 8 N, 34 | 14 | 11, 23 |
| 3 | 8, 37 | 15 | 7, 23 |
| 4 | 14, 32 | 19 | **10**, 23 |
| 5 | 8, 35 | 16 | 18, 23 |
| 6 | 6, 35 | 13 | 14, 23 |

De unos 35 pasos a 23. Los que costaban 19 y 14 newtons, ahora 7 y 10. (Con los fáciles no gana. Al ir más deprisa, a veces gasta un poco más. También hay que decirlo.)

Y ha aprendido a **cerrarlos** sin haberlo practicado. Cerrar es el mismo camino, al revés. Quien entiende el mecanismo se ahorra media lección.

### 6.3 · Lo que probé yo

¿Y si el recuerdo está **mal**? ¿Si alguien cambia los cajones de sitio? Le di a propósito recuerdos torcidos:

| El recuerdo está torcido… | De memoria, deprisa | Con el mismo recuerdo, pero despacio y blanda |
|---|---|---|
| Nada | **10 de 10**, con 8 N | 10, con 12 N |
| 10 grados | 10, con 13 | 10, con 11 |
| 20 | 9, con 23 | 10, con 12 |
| 30 | **5**, con 23 | 7, con 14 |
| 45 | **1**, con 33 | **9**, con 22 |

Un recuerdo bueno es oro. Uno un poco torcido, todavía sirve. Y uno muy torcido es peor que no tener ninguno. No por estar mal. Por ir **confiada**: a paso largo, y cediendo la mitad.

La última fila lo dice todo. Con el recuerdo igual de mal, pero yendo despacio y blanda, salen nueve. (La de 30 es más floja que la de 45. Son diez cajones: un poco de suerte hay.) En cuanto notes que el cajón no es como lo recordabas, vuelve a abrirlo como la primera vez.

### 6.4 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Cómo de blanda tiene que ser, y por dónde sale cada cajón que ya ha abierto |
| ¿Qué cree que pasará? | La primera vez, nada. La segunda, que saldrá por donde salió |
| ¿De qué duda? | No lo dice. Pero la segunda vez cede la mitad: se fía más |
| ¿Qué mira? | El tirador, para agarrarlo. Después, solo **siente** |
| ¿Dónde lo tiene guardado? | En un número para todos los cajones, y una flecha para cada uno |

---

## Parte 7 · Dónde está hoy el aprendizaje

En dos sitios. Y cada uno va a su ritmo.

- **`CEDE`: cómo de blanda ser.** Lo aprende una vez, probando, y le vale para **todos** los cajones del mundo.
- **`RECUERDOS`: por dónde sale cada uno.** Lo aprende en cinco segundos, abriéndolo, y vale solo para **ese**.

**¿Y una persona?** Tú también tienes las dos. Sabes abrir puertas en general. Y además sabes que la del baño hay que levantarla un poco. Si te cambian la puerta del baño, el primer día te peleas con ella.

**Dónde falla la comparación.** Tú notas también el ruido, el temblor y el calor. Mi suegra sabía cuál era el cajón por el **chirrido**. Ella solo tiene tres números por instante.

---

## Parte 8 · El hito

**Diez cajones nuevos.** Abrir cada uno, cerrarlo, y volver a abrirlo de memoria, a paso largo. Valen los que salgan bien las tres veces, sin pasar **nunca** de 30 newtons. Hacen falta 9.

En el cuaderno salen 9 justos. El primero se cierra con 30 clavados, y no vale. Va al límite, y me escamó. Lo repetí con otras tandas de cajones:

Con tres tandas nuevas salen 9, 9 y **8**. Así que uno de cada tres exámenes lo habría suspendido, y sin haber hecho nada mal. Si te toca, no toques el programa. Prueba otra tanda.

Y mira **dónde** falla. Los cuatro que se tuercen se pasan de fuerza al **cerrar**. Ni uno al abrir. Es lo que no había practicado.

| Línea | Cómo leerla |
|---|---|
| `**mas` | Recoge lo que le pasen de más, `tira=…` o `paso=…`, y se lo da tal cual a `tirar` |
| `.T[::-1]` | Cambia x por y, para dibujar el mapa con el brazo arriba |
| `global CERO` | Guarda el cero de la muñeca fuera de la función, para usarlo luego al cerrar |

---

## Parte 9 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `poner_cajon(x, y, mira, sale)` | Pone el mueble, cerrado. `sale` son los grados que se tuerce la guía |
| `agarrar_tirador(…)` | Va a la barra y la agarra. Devuelve el **cero** de la muñeca |
| `lo_que_siente(azar)` | Los newtons que nota la muñeca, con ruido |
| `llevar_la_mano_a(x, y)` | Un pasito de 8 centésimas de segundo |

**¿Por qué el cero?** El sensor nota también lo que pesa la mano. Se apunta lo que marca en el aire, y se resta. Es poner la báscula a cero con el plato encima.

| Qué ves | Qué pasa |
|---|---|
| Cuanto más cede, peor, desde el principio | Se aparta hacia el lado contrario. Repasa el signo de `de_lado` |
| Tiembla cada vez más | Cede demasiado |
| Abre, pero de memoria falla | En `por_donde_iba`, la flecha tiene que medir 1 |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Restricción | Lo que un mecanismo no deja hacer. Un cajón solo deja una cosa |
| Sensor de fuerza en la muñeca | Mide cuánto empuja la mano contra el mundo |
| Ceder, *compliance* | Apartarse según la fuerza que notas |
| Admitancia | Cuántos milímetros cede por cada newton. Lo contrario de dureza |

Ceder de lado y mandar por delante vuelve en 9.2 y en 9.3, con puertas, palancas y tarros. Que la fuerza diga lo que la vista no ve, en 11.2, al meter una pieza en su agujero. Y el límite de fuerza, en cualquier robot que trabaje con personas.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Lo que ve la mano: todos iguales | Partes 1, 2 y 3 |
| 3. Ceder | Parte 4 |
| 4. ¿Cuánto hay que ceder? | Parte 5 |
| 5. La mente del robot: por dónde iba | Parte 6 |
| 6. Dónde está el aprendizaje | Parte 7 |
| 7. Hito 9.1 | Parte 8 |
| 8 a 10. Por dentro, problemas y palabras | Partes 9 y 10 |

Dos horas, y cinco «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: seis tiradores de latón, idénticos. Y una mano que afloja para que la lleven.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** La cómoda está ahora en casa. Cada vez que viene alguien le pido que saque una servilleta del segundo cajón, y me siento a mirar. En la carta de C9.1, tres hombres no pueden con uno. Si hoy algo se te resiste, busca en tu casa la puerta que se abre rara. Ábrela con los ojos cerrados. Y fíjate en quién lleva a quién.
