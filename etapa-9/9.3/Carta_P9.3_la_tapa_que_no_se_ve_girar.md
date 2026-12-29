# Carta del cuaderno P9.3

## Cien tarros de membrillo

*Para leer antes de abrir `P9.3_la_tapa_que_no_se_ve_girar.ipynb`. Va después de la carta de C9.2.*

---

Querido nieto:

En octubre, tu abuela hacía dulce de membrillo. Cien tarros. La cocina entera olía a azúcar quemado, y estaba todo pegajoso, hasta los pomos.

Ella llenaba. Yo cerraba.

Una tarde, con las manos perdidas de almíbar, cerré veinte seguidos. Giro, suelto, vuelvo, giro, suelto, vuelvo. Tres giros cada uno. Muy profesional.

Tu abuela cogió el primero, le dio la vuelta para enfriarlo… y se le cayó el membrillo en las zapatillas.

—¿Tú has cerrado esto?

—Tres giros —le dije—. Los he contado.

—Has girado **tú** —me contestó, enseñándome la mano—. La tapa, no.

Me habían resbalado los dedos con el almíbar. Los veinte. Yo había contado mis gestos. Y la tapa no se había enterado de nada.

Desde entonces, tu abuela pintaba una rayita en cada tapa y otra en el tarro. «No me digas lo que has girado —me decía—. Dime dónde está la **raya**.»

Hoy, tu mano abre y cierra tarros. Con rayita.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P9.1:** cuando nota fuerza, la mano se aparta un poco. Hoy también cederá hacia arriba.
>
> **De P9.2:** girar algo sin soltarlo es ir en arco y ladearse a la vez.
>
> **De P7.6:** el resto de dividir entre 360 pone los giros en su sitio, como un reloj.

---

## Parte 1 · El muro

Abre un tarro de mermelada, y mírate la mano. Giras. A media vuelta la muñeca no da más. Sueltas, vuelves atrás, agarras otra vez y sigues.

Hay dos cosas nuevas. **Soltar y volver a agarrar.** Hasta hoy, un gesto se hacía de un tirón. Y la **hélice**. Al girar, la tapa también sube. Van atadas.

> **¿Cómo sabe la mano lo que ha conseguido, y no solo lo que ha intentado?**

---

## Parte 2 · Lo que ve la mano: dos pegatinas

Una tapa redonda y lisa parece siempre igual, gire lo que gire. Por eso lleva encima dos pegatinas, una **roja** y otra **verde**, una a cada lado del centro.

![Cuatro fotos. La tapa con sus dos pegatinas, vista desde el ojo de la mano y desde fuera, antes de cogerla y con los dedos alrededor](imagenes/P9.3_dos_pegatinas.png)

La mano la ve desde detrás de la palma, por encima de sus propios dedos. Con dos puntitos le basta para saber dos cosas.

**El centro.** Está justo en medio de los dos. Se suman y se dividen entre 2. Roja en (10, 20) y verde en (10, 0): centro en **(10, 10)**.

**El giro.** Hacia dónde apunta la flecha que va de la verde a la roja. Aquí es (0, 20), derecha hacia arriba: **90** grados.

*(El «Tu turno 1»: `(roja + verde) / 2`, y `np.degrees(np.arctan2(flecha[1], flecha[0]))`.)*

¿Por qué dos, y no una? Con una sabrías cuánto ha girado, pero solo si ya sabes dónde está el centro. Con dos salen las dos cosas. Acierta el centro al milímetro, y el giro con tres décimas de grado. Y le da igual desde dónde mire.

---

## Parte 3 · Girar, y ver si gira

### 3.1 · Dar la vuelta al reloj

La mano rodea la tapa, aprieta y gira 150 grados de una vez. Más no puede. Mientras gira, va **cediendo hacia arriba**, porque la rosca la empuja.

¿Y la tapa? Que lo diga el ojo, mirando antes y después. Con un cuidado. Si antes marcaba 350 y ahora 10, no ha girado −340. Ha girado **20**. Ha pasado por el cero.

*(El «Tu turno 2»: `(despues - antes) % 360`.)*

### 3.2 · Has girado tú

El mismo gesto, con tapas cada vez más duras:

| Lo dura que va | Gira la mano | Gira la tapa |
|---|---|---|
| 0,1 N·m | 150 grados | 157 |
| 0,3 | 150 | 151 |
| 0,5 | 150 | 135 |
| 0,7 | 150 | 109 |
| 0,8 | 150 | **83** |
| 1 | 150 | **26** |
| 1,2 | 150 | **4** |

(En la primera gira **más** que la mano. Va tan floja que, cuando la mano se para, ella sigue un poquito sola.)

![Lo que gira la tapa según lo dura que vaya. La mano gira siempre 150 grados, una línea recta. La tapa la sigue mientras va floja, y luego cae: con 0,8 gira la mitad, y con 1,2, casi nada](imagenes/P9.3_has_girado_tu.png)

La mano ha hecho **exactamente lo mismo** todas las veces. Si le preguntaras a ella, diría «150» en todas. Lo que de verdad ha pasado solo lo sabe el ojo.

Es el almíbar.

---

## Parte 4 · Soltar y volver a agarrar

Un agarre no basta. Hay que encadenar varios. ¿Y cuándo parar?

Haz tú la prueba. Das un **tironcito** hacia arriba. Si sigue enroscada, no se mueve. Si ha salido, se viene contigo.

| Lo que cuesta un tirón de 6 milímetros | |
|---|---|
| Enroscada | 23,6 · 25,8 · 23,0 · 23,4 newtons |
| Ya ha salido | 0,4 · 0,3 · 0,2 · 0,1 |

Hay muchísimo hueco entre unas y otras. La raya se pone en 4.

*(El «Tu turno 3»: `tiron < 4`.)*

Y un detalle que les costó un buen rato. Ese número es la **media de todo el tirón**. El brazo tiembla al tirar, y la fuerza sube y baja: 15, 6, 24, 14. Al principio leían un solo instante. Si caía en un valle, la mano creía que la tapa había salido. Y seguía enroscada.

Piensa en lo raro que es este gesto. Para seguir abriendo, la mano tiene que **soltar** lo que estaba haciendo. Irse hacia atrás. Perder medio camino. Todo lo que había aprendido hasta ahora consistía en no soltar.

---

## Parte 5 · Dejarla, y volver a ponerla

### 5.1 · Ni una

Dejarla es fácil. Baja despacio hasta que la mesa empuja, y abre. Lo difícil es **volver a ponerla**. La rosca solo coge si la tapa va derecha y centrada. El cuaderno dice que con 4 milímetros de error ya no entra.

La mano sabe dónde está el tarro. Lo intenta sin más, seis veces. **Cero** de seis.

Y mira los fallos. Siempre lo mismo: unos 5 milímetros hacia delante, y otros 5 hacia un lado.

¿Por qué? Al cerrar los dedos, la **empujan**. Mientras la tapa estaba enroscada no se notaba, porque la sujetaba el tarro. Suelta en la mesa, se coloca donde los dedos quieren. La mano está donde debe estar. La tapa, **dentro** de la mano, no. Y ella no lo nota.

### 5.2 · Lo ve el ojo

Con las dos pegatinas ya sabe dónde está el centro de la tapa mientras la lleva cogida. Solo tiene que correrse lo que falta. De donde la **ve** a donde la **quiere**.

La quiere en (500, −100). La ve en (504, −106). Hay que correrse **(−4, 6)**.

*(El «Tu turno 4»: `quiero - veo`. En ese orden. Es la resta de siempre: lo que quieres menos lo que tienes.)*

De ninguna, a **las seis**. El gesto es el mismo. Lo único que ha cambiado es que ha mirado cómo la llevaba.

¿Y cuánto se puede torcer sin que pase nada? La corrí a propósito, desde el sitio bueno:

| Descentrada | Entran, de 8 |
|---|---|
| Hasta 2 mm | **8** |
| 3 | 5 |
| 4 | 4 |
| 5 | 2 |
| 6 | **0** |

No es un sí o no. Es una cuesta abajo. Y sus dedos la corren unos **7**. Por eso, sin mirar, ni una.

> **Buen sitio para parar.** La mano intenta, y el ojo dice lo que ha pasado. Soltar también es avanzar. Y antes de colocar algo, mira cómo lo llevas.

---

## Parte 6 · Hasta que apriete

Cerrar es abrir al revés. Solo falta saber cuándo parar. Y ahí el ojo ayuda más que la fuerza. Cuando está apretada, la mano gira y **la tapa no**.

*(El «Tu turno 5»: `giro < 20`. Si en ese agarre la tapa ha girado menos de 20 grados, está.)*

En los números del cuaderno hay agarres de en medio que se quedan en 30, 40 o 60 grados. La mano notó más de 27 newtons, y se paró a medio camino por si acaso. Si se fiara solo de la **fuerza**, ahí habría pensado que ya estaba.

Lo probé. Ocho tarros, parando en cuanto la fuerza dijera «para»:

| Tarro | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Fiándose de la fuerza, le faltan… | 240° | 328° | 317° | 350° | 309° | 194° | 240° | 156° |
| Mirando si gira la tapa | 2° | 1° | 1° | 1° | 1° | 1° | 2° | 1° |

Los ocho, a medio cerrar. Al cuarto le falta casi una vuelta entera. Los guardas en la despensa, tan tranquilo, y a la semana hay moho.

> **La fuerza dice «para». Y el ojo dice «¿seguro?».**

---

## Parte 7 · La mente del robot

### 7.1 · Lo que hay dentro de la tapa

Desde fuera, todas las tapas son iguales. Ninguna dice cuántas vueltas tiene su rosca. Pero la mano ha ido apuntando cuánto giraba en cada agarre. 150, 150 y 60: 360 grados. **Una** vuelta.

*(El «Tu turno 6»: `sum(giros) / 360`.)*

Falla en dos centésimas de vuelta. Siempre se queda un pelín corta, porque empieza a contar cuando la rosca ya la ha cogido.

¿Y si contara lo que gira **ella**? Diría dos vueltas en tarros de una.

> **Contar tus gestos no es contar lo que has conseguido.**

### 7.2 · Algo que ha aprendido de sí misma

Mira las correcciones de la Parte 5. Son casi todas **iguales**.

![Cada punto es una corrección, vista desde la mano. Están todos juntos, en un corrillo, lejos del cero](imagenes/P9.3_siempre_el_mismo_sitio.png)

Al cerrar los dedos, la tapa se le coloca siempre en el **mismo sitio** de la mano. Eso no es cosa de la tapa. Es cosa de sus dedos.

Entonces, ¿le hace falta mirar? El cuaderno le tapa el ojo:

| A ciegas | Entran |
|---|---|
| Sin recuerdos | **0** de 6 |
| Con la media de lo que corrigió otras veces | **6** de 6 |

Primero lo **vio**, muchas veces. Ahora lo **sabe**. No ha aprendido nada de las tapas. Ha aprendido algo de su propio cuerpo. Y lo ha aprendido **mirándose**.

### 7.3 · Lo que no habían probado

El cuaderno es honrado: «todas las tapas de hoy miden lo mismo de ancho. Con otra, lo prudente es volver a mirar. No lo hemos probado».

Lo probé yo:

| La tapa mide… | Mirando | A ciegas, con lo que aprendió de las de 55 |
|---|---|---|
| 45 mm | 6 de 6 | **6 de 6** |
| 50 | 6 | **6** |
| 55, la suya | 6 | 6 |
| 60 | 5 | **6** |
| 65 | **0** | **0** |

Lo que aprendió de una vale para las otras. En las de 45 la tapa se le corre un poco menos, y el recuerdo se pasa unos tres milímetros. Pero todavía cae dentro de la cuesta.

La de 65 no cuenta. Me fui a mirar qué pasaba, y ni la **coge**. El brazo no acierta a ponerse alrededor, y la tapa se queda en la mesa, tan tranquila. Ahí el problema es otro. Un cero dice que algo va mal. No dice **qué**. Hay que ir a verlo.

(Otra cosa que probé. ¿Cuántas veces tiene que haberse mirado? **Una**. Con el recuerdo de una sola tapa, a ciegas, entran las seis. Es que siempre se le corre igual. Cuando algo falla siempre de la misma manera, estás de suerte.)

### 7.4 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Cuántas vueltas tiene cada rosca, y que lo que coge se le corre unos milímetros |
| ¿Qué cree que pasará? | Que la tapa se le colocará donde siempre |
| ¿De qué duda? | De nada en voz alta. Pero comprueba: da un tironcito, y mira las pegatinas |
| ¿Qué mira? | Las dos pegatinas, entre agarre y agarre |
| ¿Dónde lo tiene guardado? | En un número por tarro, y una media para todos |

---

## Parte 8 · Dónde está hoy el aprendizaje

En dos sitios. De **cada tarro**, las vueltas que tiene. Y de **su propia mano**, cómo se le colocan las cosas. Lo primero solo sirve para ese tarro. Lo segundo, para todos.

**¿Y una persona?** Un niño pequeño gira el tapón con toda la mano, y se pone de lado cuando la muñeca no le da más. Los he visto acabar tumbados en el suelo. Tarda en descubrir que puede **soltar**. Es un paso grande. Hay que deshacer algo para poder seguir.

**Dónde falla la comparación.** El niño lo descubre solo. A nuestra mano, el orden (coge, gira, suelta, vuelve) se lo hemos dado escrito. Lo que ha averiguado son las medidas.

---

## Parte 9 · El hito

**Diez tarros nuevos.** De cada uno: quitar la tapa, dejarla de pie en la mesa, volver a ponerla y apretarla, sin pasar nunca de 50 newtons. Y decir cuántas vueltas tiene, con menos de una décima de error. Hacen falta 8. En el cuaderno, 9.

Cuéntalo tú. Son cuatro cosas seguidas, y tienen que salir las cuatro. Acuérdate de la boda.

| Línea | Cómo leerla |
|---|---|
| `x, y, paso, vueltas, dureza = tarro` | Saca de una vez las cinco cosas del tarro, cada una a su nombre |
| `return *azar.uniform(…), azar.uniform(4, 8)` | El asterisco desparrama los dos primeros números, para que salgan todos en fila |
| `ver_pegatinas = lambda alto: None` | Cambia el ojo por uno que nunca ve nada. Luego se vuelve a poner el bueno |
| `giro_entre(despues, antes)` | Al cerrar, la tapa gira al revés. Basta con cambiar el orden |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `poner_tarro(tarro, abierto)` | Pone un tarro, cerrado o con la tapa al lado |
| `mano_a(sitio, hacia, alto, lejos, corre)` | Lleva la mano alrededor de ese sitio |
| `girar_mano(sitio, desde, hasta, …)` | Gira sin soltar, cediendo de lado y hacia arriba |
| `dar_un_tiron(…)` | Tira 6 milímetros hacia arriba, y dice cuánto ha costado |
| `ver_pegatinas(alto)` | Dónde ve la roja y la verde |
| `como_esta_la_tapa()` | La verdad. Es para corregir |

**La rosca está simplificada.** No tiene hilo de verdad. Son dos movimientos atados, girar y subir. Al volver a ponerla la coge en cualquier posición. Una de verdad solo coge en unas pocas, y por eso a veces giras un poco hacia **atrás** hasta notar un «clic». Y va más floja que la de un tarro recién comprado, que pide unos 4 newtons por metro. La mano LEAP no puede con eso.

| Qué ves | Qué pasa |
|---|---|
| Quita la tapa cuando aún está enroscada, o no para nunca de girar | Repasa `ha_salido` |
| La tapa no entra ninguna vez | La corrige hacia el lado contrario. Repasa `cuanto_corregir` |
| Deja la tapa a medio cerrar | Cree que ya está apretada. Repasa `esta_apretada` |
| Las vueltas salen fatal | Repasa `giro_entre` y `centro_y_giro` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Rosca | Un canal enrollado que obliga a girar para avanzar |
| Hélice | La curva que hace ese canal: girar y subir a la vez |
| Paso de rosca | Lo que sube en una vuelta entera |
| Reagarrar | Soltar, recolocar la mano y volver a coger |

Soltar, volver y agarrar otra vez vuelve en 11.4, con una tuerca, y en la etapa 12, con dos manos. Mirar cómo ha quedado la pieza en la mano antes de colocarla, en la etapa 11, donde el hueco es de décimas. En las fábricas se hace en casi todos los montajes.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Lo que ve la mano | Partes 1 y 2 |
| 3. Girar, y ver si gira | Parte 3 |
| 4. Soltar y volver a agarrar | Parte 4 |
| 5. Dejarla, y volver a ponerla | Parte 5 |
| 6. Hasta que apriete | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 9.3 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas y media, y seis «Tu turno». El cuaderno propone partirlo al final del apartado 4. Yo aguantaría hasta el 5: es lo mejor del día.

La imagen para llevarte: unas zapatillas llenas de membrillo. Y una rayita en cada tapa.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Todavía cierro los tarros mirando la raya. En la carta de C9.3 se sube a un campanario. Si hoy algo se te resiste, será la diferencia entre lo que gira la mano y lo que gira la tapa. Mójate los dedos con jabón, y cierra un bote. Cuenta tus giros. Y ahora, sécate y ábrelo.
