# Carta del cuaderno P9.2

## La puerta del corral

*Para leer antes de abrir `P9.2_la_bisagra_que_no_se_ve.ipynb`. Va después de la carta de C9.1.*

---

Querido nieto:

Tendría yo cinco años la noche que mi padre me mandó cerrar el corral. No había luna. No había farola. No se veía ni la mano.

Fui palpando la tapia hasta dar con la puerta. La conocía de toda la vida. Pero de **día**.

Encontré la manilla. ¿Se subía, o se bajaba? Empujé hacia abajo. No iba. Empujé hacia arriba. *Clac.*

Tiré. La puerta se vino hacia mí, y de pronto se me quería ir hacia un lado. Yo tiraba derecho y ella, erre que erre, hacia la izquierda. Me rendí. Dejé que me llevara. Di un paso, y otro, y otro, en **redondo**.

Y entonces, a oscuras, sin haber visto nada, supe dónde estaba la bisagra. Lo habría señalado con el dedo. Estaba en el **centro** del redondel que había hecho andando.

—¿Has cerrado? —me gritó mi padre.

—¡Y sé dónde está el gozne! —le contesté, muy orgulloso.

Se hizo un silencio. Creo que pensó que me había dado un golpe.

Hoy vas a ver a tu mano hacer ese mismo camino.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P9.1:** cuando nota fuerza de lado, la mano se aparta un poco.
>
> **De P8.5:** si ves un trozo de círculo, puedes sacar el centro.
>
> **De C9.1:** una puerta solo deja hacer una cosa. Girar en su bisagra.
>
> **De C1.4:** el sitio de un punto en una circunferencia sale con el seno y el coseno.

---

## Parte 1 · El muro

Abres unas cincuenta puertas al día sin pensarlo. Y hay mucho dentro. Girar la manilla. Tirar un poco. Soltar la manilla. Y dejar que la puerta te lleve la mano en círculo.

> **¿Cómo se sigue un camino curvo que no se ve?**

---

## Parte 2 · Lo que ve la mano

![Cuatro fotos. Dos puertas, una con la bisagra a la izquierda y otra a la derecha, vistas desde el ojo de la mano y desde fuera. Desde el ojo de la mano, las dos son iguales](imagenes/P9.2_dos_puertas.png)

Una tiene la bisagra a la izquierda. La otra, a la derecha. Desde su ojo son **iguales**.

Tampoco sabe hacia qué lado gira la manilla. Dos secretos. Y los dos hay que preguntárselos a la puerta.

El **pestillo** es de verdad. Mientras la manilla esté derecha, la puerta no se abre por mucho que tires.

---

## Parte 3 · Girar sin soltar

La manilla es una barra que gira por abajo. Un muelle la devuelve a su sitio. Para girarla sin soltarla, la mano tiene que ir en **arco**.

La barra mide 100 milímetros, y gira 30 grados. ¿Dónde está la mano? Hacia el lado, 100 por el seno de 30: **50**. De alto, 100 por el coseno de 30: **86,6**. (Contada desde arriba. Por eso el seno va con el lado.)

*(El «Tu turno 1»: `radio * np.sin(angulo), radio * np.cos(angulo)`. Las dos, con una coma.)*

Y además tiene que **ladearse** lo mismo que gira la barra. Si hace solo una de las dos cosas, la barra se le escurre. Pruébalo con la manilla de tu cuarto, muy despacio, mirándote la muñeca.

---

## Parte 4 · ¿Hacia qué lado?

No lo sabe. Así que prueba. Un poco hacia un lado. Y si la muñeca protesta, hacia el otro. Tú haces lo mismo con el grifo de un hotel.

¿Cuándo protesta? Cuando la fuerza pasa de **17** newtons. Si iba hacia el lado 1 y nota 25: al −1. Si nota 8, sigue en el 1. Si iba al −1 y nota 25: al 1.

*(El «Tu turno 2»: `-lado if fuerza > 17 else lado`.)*

¿De dónde sale el 17? El cuaderno probó 350 manillas. Hacia el lado bueno, nunca pasó de 14,5. Hacia el malo, nunca bajó de 19,8. En medio hay sitio para poner la raya.

Equivocarse le cuesta medio segundo y unos 20 newtons. Es barato, si te das cuenta **pronto**.

> **Probar el lado malo no es un error. Insistir en él, sí.**

---

## Parte 5 · Un camino que se curva

### 5.1 · Siete partes y tres

En P9.1, la flecha hacia donde tiraba era siempre la misma. Aquí eso falla. La manilla va en círculo, y la flecha buena cambia **a cada paso**.

¿Cómo va a saber cuál toca, si no sabe dónde está la bisagra? Mirando **por dónde ha ido** en los últimos pasos. La puerta la va llevando.

Mezcla las dos. Siete partes de la flecha de antes, y tres de la que acaba de notar. Iba hacia (1, 0), y la puerta la ha llevado hacia (0, 1): 0,7 · (1, 0) + 0,3 · (0, 1) = (0,7, 0,3). Mide 0,76. Encogida para que mida 1: **(0,919, 0,394)**. Ha empezado a torcerse.

*(El «Tu turno 3»: `nueva = 0.7 * tira + 0.3 * ultima`, y luego `nueva / np.linalg.norm(nueva)`.)*

### 5.2 · Lo que cambia

| Doce puertas | Abre bien | La peor |
|---|---|---|
| Con la flecha fija | 8 | **278 newtons** |
| Torciendo la flecha | **12** | 22 |

Con la flecha fija, la mano tira hacia un lado y la puerta va hacia otro. 278 newtons son 28 kilos, arrancando una bisagra. Yo, a los cinco años, no llegaba a tanto. Por eso me rendí antes.

### 5.3 · Dos confesiones del cuaderno

Me gusta mucho este cuaderno porque cuenta lo que salió mal.

**La mezcla no hace falta.** ¿Por qué siete y tres, y no solo lo último? Lo midieron con 56 puertas, y da **lo mismo**. «Lo último» son ya cuatro pasos juntos, así que un temblor suelto casi no se nota. La mezcla es una prudencia, y aquí no se gana nada con ella. La han dejado, y lo han dicho.

**La línea.** Hay una que parece un detalle: `sitio = la_mano()[0][:2] + avanza * tira`. Cada paso se cuenta desde donde **está** la mano, no desde donde le **mandamos** estar. La primera vez lo hicieron al revés. Si la puerta se retrasaba, las órdenes se iban sumando. Quise verlo:

| Veinticuatro puertas, en mi ordenador | Abre bien | La peor |
|---|---|---|
| Contando desde donde **está** la mano, con la flecha fija | 19 | 40 N |
| Contando desde donde **está**, torciendo la flecha | 20 | 51 N |
| Contando desde lo **mandado**, con la flecha fija | **0** | 74 N |
| Contando desde lo **mandado**, torciendo la flecha | **0** | **152 N** |

Cero de veinticuatro. Con las dos ideas, la tonta y la lista. Una línea.

Y mira otra cosa, que tampoco me la esperaba. En mi ordenador, torcer la flecha casi no abre más puertas: 20 contra 19. Lo que hace es abrirlas más **suave**: 19 newtons en vez de 24, en la del medio. ¿Cómo va a abrir la flecha fija una puerta que gira? Porque, si cuentas desde donde está la mano, la puerta te lleva. El niño a oscuras tampoco sabía que andaba en redondo.

El fallo no estaba en la idea. Estaba en esa línea. Y lo peor es que hacía parecer mala a la **idea**.

> **Buen sitio para parar.** Prueba la manilla, y si protesta, al otro lado. Tira, mira por dónde la han llevado, y tuerce la flecha.

---

## Parte 6 · La prisa que se puede permitir

¿Y cómo de deprisa? Que lo pruebe. Pasos de 3, 5, 7 y 10 milímetros, con ocho puertas cada uno.

`bien` guarda cuántas ha abierto con cada paso: `{1: 3, 2: 7, 5: 4}`. ¿Cuál es el mejor? El **2**, que ha abierto 7.

*(El «Tu turno 4»: `max(bien, key=bien.get)`. Es «el mayor, pero comparando lo que hay guardado en cada uno». Si dos empatan, se queda con el primero, que es el más lento.)*

| Paso | Bien, de 8 |
|---|---|
| **3 mm** | 8 |
| 5 | 8 |
| 7 | 4 |
| 10 | **1**, y llega a 120 newtons |

Al ir deprisa, la flecha se queda **vieja** antes de que le dé tiempo a torcerla.

Tú también abres con cuidado una puerta que no conoces. Y de un tirón, la de tu casa.

---

## Parte 7 · La mente del robot: la bisagra que no ha visto

### 7.1 · El centro del redondel

La mano ha hecho un trozo de círculo. Y ya sabes sacar un centro de un trozo de círculo. Es la misma cuenta que la media luna de P8.5.

![Cuatro puertas vistas desde arriba. El camino que ha hecho la mano, en verde, es un arco. Una cruz roja marca dónde cree que está la bisagra, y un punto gris, dónde está. Caen una encima de otro](imagenes/P9.2_el_centro_del_redondel.png)

Con las cuatro puertas del cuaderno acierta el lado siempre. Y la distancia, con **un centímetro** de error como mucho.

Nunca ha visto la bisagra. La ha sacado de por dónde la **dejaba ir** la puerta.

### 7.2 · Cuánto ha girado

Si sabe el radio, y sabe cuánto ha andado por el arco, sabe cuánto ha girado la puerta. Sin mirarla. Es recorrido entre radio, en radianes. Ha andado 314 milímetros, con un radio de 200: 1,57 radianes. **90** grados.

*(El «Tu turno 5»: `np.degrees(recorrido / radio)`.)*

A las cuatro del cuaderno les salen unos 8 grados de menos. Y tiene explicación. Empieza a contar con la puerta ya entreabierta 4 centímetros. Y con esas puertas, 4 centímetros son justo unos 8 grados. Un error que sale **siempre igual** no es un error. Es algo que no te han contado.

(Cuando lo pases tú, puede que no te salga tan limpio. En mi ordenador, con doce puertas, el lado lo acierta las doce. Pero la bisagra la pone a unos 4 centímetros de donde está, y a 7 en la peor. Y los grados bailan: unas veces 10 de menos y otras 10 de más. Sesenta grados son un trozo corto de redondel. Un temblor de nada en el arco, y el centro se va lejos.)

### 7.3 · ¿Cuánto hay que andar?

Yo dije lo del gozne cuando ya había dado la vuelta entera. ¿Lo habría sabido antes? Le corté el camino a la mano, y le pregunté por la bisagra con solo un trocito:

| La puerta ha girado… | Acierta el lado | Falla el sitio de la bisagra |
|---|---|---|
| **8 grados** | **12 de 12** | 148 mm |
| 12 | 12 | 96 |
| **16** | 12 | **35** |
| 20 | 12 | 34 |
| 30 | 12 | 40 |
| 60 | 12 | 36 |

El **lado** lo sabe enseguida. Con ocho grados, una rendija, ya no falla nunca.

El **sitio**, con dieciséis. Y a partir de ahí, seguir andando no le enseña nada nuevo. Lo que le queda de error no es por falta de camino. Me parece a mí que es que la barra le baila un poco entre los dedos.

O sea, que podría haber dicho lo del gozne con la puerta casi cerrada. Yo di la vuelta entera. Pero yo tenía cinco años.

### 7.4 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Hacia dónde gira cada manilla, y dónde está cada bisagra |
| ¿Qué cree que pasará? | Que la puerta seguirá yendo por donde iba |
| ¿De qué duda? | De la manilla, al principio. Prueba un lado con cuidado |
| ¿Qué mira? | La manilla, para agarrarla. Luego, por dónde la llevan |
| ¿Dónde lo tiene guardado? | En dos datos por puerta. Un lado, y un centro |

---

## Parte 8 · Dónde está hoy el aprendizaje

En lo que se lleva de cada puerta. Dos cosas que no se ven, y que ha sacado de notar por dónde podía ir y por dónde no.

**¿Y una persona?** Un bebé de un año pasa horas abriendo y cerrando la misma puerta de un armario. No está jugando a nada. Está haciendo **esto**. Mueve, nota, y se hace un mapa de lo que hay detrás. Déjale.

**Dónde falla la comparación.** El bebé, con las semanas, aprende algo más grande. Que las puertas **en general** giran. A nuestra mano eso se lo hemos dado hecho, con la fórmula del círculo. En 9.4 lo aprenderá una red, sin que nadie le diga lo que es una puerta.

---

## Parte 9 · El hito

**Diez puertas nuevas.** Cada una, abierta 60 grados sin pasar nunca de 30 newtons. Y diciendo, sin mirarla, de qué lado está la bisagra y cuánto se ha abierto. Hacen falta 9. Y al final, las que ha abierto, otra vez de memoria, con la manilla **a la primera**.

En el cuaderno, 10 de 10. Y de memoria, 10 de 10.

| Línea | Cómo leerla |
|---|---|
| `np.linspace(desde, hasta, …)[1:]` | Los grados por los que va pasando, sin el primero, que es donde ya está |
| `np.diff(camino, axis=0)` | De cada punto al siguiente: los pasitos |
| `camino[-5]` | Donde estaba la mano hace cuatro pasos |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `poner_puerta(x, y, mira, ancho, bisagra, manilla)` | Pone la puerta, cerrada, con el pestillo echado |
| `pasito(x, y, alto, mira, ladeo)` | Lleva la mano un poquito, ladeándola si hace falta |
| `como_esta_la_puerta()` | Lo que ha girado de verdad la puerta, y la manilla. Es para corregir |

**Tres cosas que probaron y salieron mal.** Seguir tirando con la manilla girada: el muelle se lleva la mano. Girar la mano a la vez que la puerta: más fuerza, no menos, porque la barra es redonda y ya gira sola dentro de la mano. Y aflojar los dedos para hacer gancho: la barra baila.

| Qué ves | Qué pasa |
|---|---|
| La manilla gira, pero la puerta no se abre | El pestillo sigue echado. La manilla no ha llegado a 25 grados. Repasa `sitio_en_el_arco` |
| Cambia de lado siempre, o nunca | Repasa `que_lado` |
| Se atasca a medio abrir | La flecha no se tuerce, o no mide 1. Repasa `torcer_la_flecha` |
| Con la puerta ancha no dice 14 grados | La división está al revés. Repasa `cuanto_ha_girado` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Palanca | Una barra que gira sobre un punto fijo. La manilla es una |
| Arco | Un trozo de circunferencia |
| Pestillo | La pieza que impide abrir hasta que giras la manilla |

Moverse en arco sin soltar vuelve en 9.3 y en 11.4, al girar tapas y tuercas. Seguir lo que nota en los últimos pasos, en 9.4, con una sola red para todo. Y hacerlo **por partes**, girar, entreabrir, soltar y seguir, en la etapa 10, donde esas partes se aprenden mirando.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Lo que ve la mano | Partes 1 y 2 |
| 3. Girar sin soltar | Parte 3 |
| 4. ¿Hacia qué lado? | Parte 4 |
| 5. Un camino que se curva | Partes 5 y 6 |
| 6. La mente del robot: la bisagra que no ha visto | Parte 7 |
| 7. Dónde está el aprendizaje | Parte 8 |
| 8. Hito 9.2 | Parte 9 |
| 9 a 11. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cinco «Tu turno». El sitio para partirlo es antes de «La prisa que se puede permitir».

La imagen para llevarte: un niño en lo negro, agarrado a una puerta, andando en redondo. Y señalando un sitio que no ve.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** A la mañana siguiente fui corriendo a mirar. Estaba donde yo decía. En la carta de C9.2 hay un camionero con un tubo. Si hoy algo se te resiste, cierra los ojos y abre una puerta de tu casa, muy despacio, sin soltar la manilla. Cuando la tengas abierta, señala la bisagra. Y abre los ojos.
