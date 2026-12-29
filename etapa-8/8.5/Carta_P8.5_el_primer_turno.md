# Carta del cuaderno P8.5

## La hoja de la pared

*Para leer antes de abrir `P8.5_el_primer_turno.ipynb`. Va después de la carta de C8.4.*

---

Querido nieto:

Mi primer verano de fábrica fue en una de tomate en conserva. Entré a las seis de la mañana, muerto de miedo.

El encargado se llamaba Matías, y hablaba lo justo. Me llevó a mi puesto. Había una cinta, y un cartón clavado en la pared con cuatro chinchetas.

—Ahí está todo —dijo. Y se fue.

Lo leí. Decía así:

*Coge la lata. Si pesa, a la caja. Si no pesa, a la cesta, y coge otra. Si no viene ninguna, mira detrás. Si tampoco hay, toca el timbre.*

No decía por qué. Ni falta que hacía. A la media hora iba solo. A la hora ya no miraba el cartón.

A media mañana venía por la cinta, sentado, muy tranquilo… un **gato**.

Miré el cartón. De gatos no ponía nada.

Toqué el timbre.

Matías vino, cogió al gato por el pescuezo, y me miró un rato. «Bien», dijo. Es lo único que me dijo en todo el verano.

Hoy, tu brazo entra a trabajar. Y el cartón se lo vas a escribir tú.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P8.3:** la mano se resta a sí misma de lo que ve. Lo que sobra es de fuera.
>
> **De P8.4:** si los motores empujan de más, es que lleva algo.
>
> **De P7.2:** mezclando las posturas de los tamaños que conoce, coge uno que no ha visto nunca.

---

## Parte 1 · El muro

Llega una pieza. La coge, la lleva a su marca, y a por la siguiente. Como en miles de fábricas.

Y como en casi todas, **sin red**. Con reglas. Tú decides qué se hace en cada momento.

> **¿Cómo se escribe un trabajo para que salga bien también cuando algo sale mal?**

Vale la pena hacerlo bien por dos motivos. Para muchos trabajos no hace falta nada más. Y en 8.6 habrá que saber si una red mejora esto, o solo es más moderna.

---

## Parte 2 · Lo que ve la mano: media luna

### 2.1 · De media luna a círculo

La mano mira, se resta, y le quedan unos puntos. Son de la pieza. Pero solo ve la cara de **delante**. Media luna. ¿Dónde está el centro?

Con tres puntos de una circunferencia ya se sabe cuál es. Aquí hay unos cien, y tiemblan un poco. Se busca la que mejor pasa por todos. Son mínimos cuadrados, y dan tres números: $a$ y $b$, que son el centro, y un tercero, $c$. De los tres sale el radio:

$$\text{radio} = \sqrt{c + a^2 + b^2}$$

Con (0, 0, 25), la raíz de 25: **5**. Con (3, 4, 0), la raíz de 9 + 16: también **5**.

*(El «Tu turno 1»: `np.sqrt(c + a**2 + b**2)`.)*

Medio milímetro de fallo en el centro. Uno, en el grosor. Viendo **solo una cara**.

La de atrás no la ha visto nadie. Se la **imagina**, porque sabe que las piezas son redondas. Si un día le traen una cuadrada, se la imaginará redonda. Y tan contenta.

### 2.2 · ¿La llevo?

Cierra la mano, sube, y… ¿lleva algo? Podría mirar. Hay algo más rápido. **Sopesar.**

`sobra` es lo que el hombro empuja de más. `sube`, los metros que subiría la mano por cada radián. Los kilos salen dividiendo. Sobran 9,81, y sube medio metro: 9,81 / (9,81 · 0,5) = **2** kilos.

*(El «Tu turno 2»: `sobra / (9.81 * sube)`. Con el paréntesis.)*

No es una báscula fina. Falla unos 15 gramos. ¿Hace falta más?

Lo probé sesenta veces, treinta con pieza y treinta sin nada. Las piezas pesan 150 gramos:

| Lleva | Dice, de menos a más |
|---|---|
| Una pieza | de 116 a 181 gramos |
| Nada | de −65 a 36 |

Entre nada y 150 gramos hay mucho sitio. La raya se pone en 70, y no se confunde nunca.

Es «si pesa, a la caja». Y funciona a oscuras.

---

## Parte 3 · Los trabajos, uno a uno

Se parte el trabajo en pasos cortos. Cada uno hace **una** cosa, y dice si le ha salido bien. A cada paso se le llama **estado**. Es en lo que está el robot en ese momento.

| Estado | Qué hace | ¿Ha ido bien? |
|---|---|---|
| **mirar** | Vuelve al mirador y busca la pieza | Si la ve, y llega hasta ella |
| **buscar** | Si no la ha visto, mira desde otros dos sitios | Lo mismo |
| **coger** | Va, cierra, sube y sopesa | Si lleva algo |
| **soltar** | Abre la mano y se retira | Siempre |
| **llevar** | La lleva encima de la marca | Si **sigue** llevando algo |
| **dejar** | La baja, abre y se retira | Siempre |

Y una libreta, `tarea`. Ahí apunta cada uno lo que ha averiguado, para que lo use el siguiente.

La celda que los escribe es larga, y ya está hecha. Léela una vez, por encima, buscando dónde dice cada uno «bien» o «mal».

---

## Parte 4 · El cartón

Y ahora, lo importante. **Qué viene detrás de qué.** Es una tabla:

| | Si va bien | Si va mal |
|---|---|---|
| mirar | coger | buscar |
| buscar | coger | **avisar** |
| coger | llevar | ¿…? |
| soltar | ¿…? | avisar |
| llevar | dejar | soltar |
| dejar | hecho | avisar |

Hay dos huecos. Piénsalos como si fueras tú.

`coger` ha ido mal. Tienes la mano **cerrada** y vacía, encima de la pieza. ¿Qué es lo primero? Abrirla. `"soltar"`.

Has soltado. ¿Y ahora? La pieza puede haberse movido. Hay que volver a `"mirar"`.

*(El «Tu turno 3»: esas dos palabras, entre comillas.)*

Eso es todo el programa. Un **cartón**. Se puede leer, se puede discutir con quien trabaja en la línea, y se puede cambiar sin miedo. Por eso las fábricas lo adoran.

---

## Parte 5 · El gracioso

El cuaderno mete a uno que hace la gracia. Cuando la mano ya se está acercando, le **mueve la pieza** 12 centímetros. Ella no se entera. Va mirando a otro sitio.

![Siete fotos, una por paso. La mano mira, cierra en el aire, suelta, vuelve a mirar, coge la pieza en su sitio nuevo, la lleva y la deja en la marca](imagenes/P8.5_el_gracioso.png)

```text
mirar → coger ✘ → soltar → mirar → coger → llevar → dejar → hecho
```

Cierra, sube, sopesa… y nota que va de vacío. Suelta, vuelve a mirar, la encuentra y la coge. 13,2 segundos, y la deja a 7 milímetros.

No se ha enfadado. No se ha perdido. El cartón decía qué hacer.

El cuaderno avisa de que no siempre sale. Si la mueve hacia el **otro** lado, los dedos la tiran al cerrar. Quise ver cuánto:

| La mueve… | Acaban bien, de 20 | Las que no |
|---|---|---|
| 12 cm hacia la izquierda, como en el cuaderno | **20** | |
| 8 cm | 14 | 6 veces toca el timbre |
| 4 cm | 5 | **13 dice «hecho», y está mal** |
| **2 cm** | **0** | **17 dice «hecho», y está mal** |
| 2 cm hacia el otro lado | 20 | |
| 4 cm hacia el otro lado | 11 | 9 dice «hecho», y está mal |
| 12 cm hacia el otro lado | 0 | 20 veces toca el timbre |

Vuelve a mirar la fila de 2 centímetros. Es la gracia más **pequeña** de todas, y es la que peor sale.

Cuando la mueve doce, la mano cierra en el aire. Va de vacío, lo nota, y vuelve a empezar. Cuando la mueve dos, **la coge**. Mal cogida, con el centro corrido. Sopesa. «Llevo algo.» La lleva, la deja torcida o fuera de su sitio, y apunta «hecho».

> **Un fallo grande avisa. Uno pequeño se cuela.**

El cartón solo sabe lo que pregunta. Pregunta «¿llevo algo?». Nadie le ha escrito «¿la llevo **bien**?».

(¿Y si el gracioso insiste? Moviéndosela dos veces, salen 17 de 20. Tres veces, 4. El cuaderno le deja dar catorce pasos por pieza. Luego, timbre.)

> **Buen sitio para parar.** Pasos cortos, que dicen si les ha ido bien. Y un cartón que dice adónde se va desde cada uno. También cuando sale mal.

---

## Parte 6 · Lo que mira el jefe

En una fábrica nadie pregunta si el robot es **listo**. Preguntan dos cosas. Cuánto tarda en cada pieza. Y cuántas salen mal.

En una hora hay 3.600 segundos. Si tarda 10, caben 360. Si la mitad salen mal, valen 180. Con 7,2 segundos y un 10 por ciento de fallos: 3600/7,2 = 500, por 0,9: **450**.

*(El «Tu turno 4»: `3600 / ciclo * (1 - fallos)`.)*

¿Y si le metemos prisa? El cuaderno lo prueba con 16 piezas por velocidad. Yo, con 60, para que la suerte mande menos:

| Prisa | Segundos por pieza | Salen mal, de 100 | Buenas por hora |
|---|---|---|---|
| La normal | 7,8 | 0 | 465 |
| × 2 | 4,3 | 0 | 842 |
| × 3 | 3,1 | 0 | 1.155 |
| **× 3,5** | **2,8** | 0 | **1.292** |
| × 4 | 3,2 | 8 | 1.026 |
| × 5 | 5,8 | **97** | **21** |

Hasta tres veces y media, todo son ganancias. Y de golpe, un barranco.

Mira la fila del 4. Va más deprisa que la de 3,5, y **tarda más** en cada pieza. ¿Cómo puede ser? Porque empieza a írsele de los dedos. Suelta, mira, y vuelta a coger. Con prisa 5 tiene que cerrar la mano entre tres y cuatro veces por pieza. Y ni así.

Una hora corriendo como un loco, y 21 piezas buenas.

> **Lo más rápido y lo que más produce no son lo mismo. Hay un punto bueno, y no se adivina. Se mide.**

### 6.1 · ¿En qué se va el tiempo?

Antes de correr más, conviene saber **qué** es lo que tarda. El diario es una lista de pasos, con sus segundos. Mirar 1, coger 3, mirar otra vez 1,5. En mirar se han ido **2,5**.

*(El «Tu turno 5»: `sum(segundos for nombre, _, segundos in diario if nombre == estado)`. Léelo así: suma los segundos de los pasos que se llamen como el que busco.)*

`coger` se lleva el **40 por ciento**. Si hay que acelerar algo, es eso. Mirar el doble de rápido ahorra medio segundo largo. Coger el doble de rápido, segundo y medio.

---

## Parte 7 · La mente del robot

### 7.1 · El gato

Hoy la mente se puede leer entera. Es el cartón. No hay nada escondido.

Vamos a mandarle un gato. Una pieza **tumbada**:

```text
mirar ✘ → buscar ✘ → avisar
```

Mira. No ve un cilindro de pie. Busca desde otros dos sitios. Y toca el **timbre**.

No se inventa nada. No intenta cogerla de otra manera, porque nadie le ha escrito otra manera.

- **Lo bueno.** Sabes exactamente lo que va a hacer. Se puede leer, firmar y certificar. Donde hay personas cerca, eso vale oro.
- **Lo malo.** Cada cosa que pase en el mundo tiene que haberla pensado alguien **antes**. Una tumbada. Una mojada. Una con la etiqueta despegada. El cartón crece y crece, y no se acaba nunca.

### 7.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Dónde está la pieza, lo gorda que es, y si la lleva |
| ¿Qué cree que pasará? | Que irá bien. Y si no, lo que diga el cartón |
| ¿De qué duda? | Solo de si lleva algo. Lo comprueba dos veces |
| ¿Qué mira? | La mesa, al empezar cada pieza. Luego sopesa |
| ¿Dónde lo tiene guardado? | En una tabla de seis filas |

---

## Parte 8 · Dónde está hoy el aprendizaje

En **ningún sitio**. Conviene decirlo claro. Este programa no aprende nada. La pieza mil la hará exactamente igual que la primera. Con los mismos fallos.

Lo que sí lleva dentro es lo que la mano aprendió **antes**. Las posturas de P7.2, que descubrió ella solita en una mano que flotaba. Las hemos atornillado a un brazo, y sirven. Las reglas solo ponen orden.

**¿Y una persona?** Un cocinero nuevo sigue la receta paso a paso. Es nuestra máquina. El que lleva veinte años ya no la mira. Nota que hoy la masa está más seca, y cambia la mano sin pensarlo.

**Dónde falla la comparación.** Hasta el cocinero nuevo aprende algo cada día, aunque no quiera. Yo a la hora ya no miraba el cartón. Ella lo mirará siempre.

---

## Parte 9 · El hito

**Veinte piezas seguidas.** Y a una de cada cuatro, el gracioso se la mueve. Tienen que acabar todas en su marca, de pie y a menos de 2 centímetros.

En el cuaderno: 20 de 20. 9,6 segundos por pieza. Le movieron 6, y volvió a intentarlo 6 veces.

En la tabla de después hay una línea que parece un detalle, `# se retira subiendo`. Léela despacio. Al principio la mano se retiraba a ras de mesa. Al volver a por la siguiente, los dedos rozaban una esquina y tiraban unas **7 piezas de cada 1.000**. Lo descubrieron porque un hito de 20 se quedó en 19.

Alguien podría haber dicho «mala suerte», y repetirlo. **Un fallo raro también tiene un motivo.** Es la frase del día para quien quiera trabajar en esto.

| Línea | Cómo leerla |
|---|---|
| `HACE[estado](tarea)` | Busca en la tabla la función de ese estado, y la llama |
| `lambda: None` | Una función que no hace nada: el día en que no hay gracioso |
| `for PRISA in […]` | Cambia la prisa de todos los estados a la vez |

**Dos trampas que el cuaderno dice.** Cuando una pieza queda hecha, desaparece. En la fábrica se la llevaría una cinta. Y cuando la máquina avisa, el brazo vuelve a su sitio como por arte de magia. Ahí iría una persona. Ahí iría Matías.

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `montar_puesto()` | El brazo, la mano y las ocho piezas |
| `poner_pieza(cual, x, y)` | Pone una pieza y aparta las demás |
| `la_pieza(cual)` | Dónde está de verdad. Solo para corregir |
| `posturas_por(lugares)` | Las posturas para ir pasando por esos lugares |
| `ir(postura, dedos, segundos)` | Mueve a la vez el brazo y los dedos |
| `lo_de_fuera(azar)` | Mira, se resta a sí misma, y da los puntos que sobran |

| Qué ves | Qué pasa |
|---|---|
| Se queda dando vueltas entre dos estados | Repasa los dos huecos de `SIGUIENTE` |
| Siempre cree que va de vacío | En `kilos_en_la_mano` se divide por `9.81 * sube`, las dos cosas juntas |
| No encuentra ninguna pieza | En `el_radio` falta la raíz cuadrada |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Máquina de estados | Una tabla que dice qué toca hacer según lo que acaba de pasar |
| Tiempo de ciclo | Lo que se tarda en una pieza, de principio a fin |
| Tasa de fallos | De cada 100 piezas, cuántas salen mal |
| Coger y colocar, *pick and place* | El trabajo más corriente de un robot |

Las piezas buenas por hora son la vara de medir desde aquí hasta la etapa 16. La máquina de estados vuelve en 9.1, en 11.5 y en 13.2. Y en 16.5, dentro de un autómata.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Lo que ve la mano: medio cilindro | Partes 1 y 2 |
| 3. ¿La llevo? | Parte 2 |
| 4. Los trabajos, uno a uno | Parte 3 |
| 5. La máquina de estados | Partes 4 y 5 |
| 6. Lo que mira el jefe | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 8.5 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cinco «Tu turno». El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: un gato sentado en una cinta de botes de tomate, mirando al frente. Y un muchacho con el dedo en el timbre.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Al día siguiente, el cartón tenía una línea más, escrita a lápiz: *«Si viene el gato, timbre»*. En la carta de C8.5 se casa mi prima Encarna. Si hoy algo se te resiste, será el cartón. Escribe el tuyo, para hacerte un café. Con su columna de «si va mal». Y que no se te olvide la fila de «no hay café».
