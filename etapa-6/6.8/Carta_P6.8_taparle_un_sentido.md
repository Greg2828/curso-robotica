# Carta del cuaderno P6.8

## La prima Rosa

*Para leer antes de abrir `P6.8_taparle_un_sentido.ipynb`. Va después de la carta de C6.6 (o de la de C6.7, si hiciste los opcionales).*

---

Querido nieto:

Mi prima Rosa tuvo unas fiebres de niña, y se quedó medio sorda. Aprendió a apañarse. Miraba.

A los treinta años le pusieron un aparato, de los buenos. El médico le hizo todas las pruebas y dijo que ya oía **perfectamente**. Y era verdad. Hablabas con ella y te contestaba a todo. Nadie habría dicho nunca que de pequeña no oía.

Una noche, cenando en su casa, se fue la luz. Quince personas a oscuras, riéndonos, charlando. Y Rosa se quedó callada. Le pregunté qué le pasaba.

—Es que no os **oigo** —dijo.

Se había ido la luz. No el sonido.

Veinticinco años con el aparato, y seguía leyendo los labios. Ni ella lo sabía.

Mi hermano, el listo, no se sorprendió nada. «Yo ya lo sabía —me dijo volviendo a casa—. ¿No te has fijado en que siempre se sienta de cara a todo el mundo?»

Hoy vas a apagarle la luz a la mano, para ver en qué se apoya. Y luego vas a hacer lo de mi hermano, que es más difícil: saberlo **antes** de apagarla.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P3.10:** una lesión es apagar una parte y ver qué deja de saber hacer.
>
> **De P6.4:** la mano sopesa el cubo con tres sentidos y una memoria. El peso no está en ninguna mirada. Está entre las miradas.
>
> **De C1.1:** una derivada dice cuánto cambia una cosa cuando otra cambia un poco. La cuesta.

---

## Parte 1 · El muro

La mano de P6.4 dice cuánto pesa el cubo y cuánto resbala. Tiene un ojo, dieciséis motores, cuatro yemas y una libreta.

Acierta. ¿Con qué?

> **¿Cómo se le pregunta en qué se apoya a quien no lo sabe?**

Rosa te habría dicho, tan tranquila, que oía.

---

## Parte 2 · La paciente

Primero, la experiencia. 1.400 cubos sopesados. Con 1.200 aprende, y los 200 últimos son para examinarla. Tarda un minuto largo.

Los números entran **en desviaciones**, como en C3.2. Un 0 quiere decir «lo normal en esa mirada». Un 2, «bastante más de lo normal». Acuérdate de ese 0, que ahora hace falta.

Con todos sus sentidos se equivoca 1,34 veces en el peso y 1,22 en el roce. Recuerda que un 1 sería perfecto.

---

## Parte 3 · Cortar

### 3.1 · Tapar no es poner a cero

¿Cómo se tapa un sentido? Lo primero que se le ocurre a uno: ponerlo a cero grados, a cero newtons.

Pues no. Cero grados **también es una noticia**. Y rara. Es que la mano de repente está abierta de par en par.

Tapar es ponerlo en **lo normal**. Algo que no diga nada, ni a favor ni en contra. Y como los números están en desviaciones, lo normal es, ahora sí, el 0.

Lo comprobé, tapando mal a propósito, con ceros de verdad:

| Se le tapa… | Con lo normal: peso y roce | Con ceros de verdad |
|---|---|---|
| El ojo | 1,40 y 1,41 | **2,09 y 2,56** |
| Los motores | 2,53 y 1,47 | 2,83 y 2,18 |
| La piel | 1,41 y 1,24 | 1,37 y 1,23 |

*(Cuántas veces se equivoca. 1 sería acertar siempre.)*

Con el ojo a cero, dirías que esa mano no puede vivir sin ojo. Y no. Es que un cubo en el píxel cero, en la esquina de la foto, no lo ha visto **nunca**. No le has tapado el ojo. Le has enseñado un fantasma.

*(El «Tu turno 1» es una línea: `tapadas[:, :, columnas] = 0`. De todos los cubos, de todas las miradas, esas columnas. Trabaja sobre la **copia**. Si tocas la de verdad, le has tapado el sentido para siempre.)*

### 3.2 · Uno a uno

| | El peso | El roce |
|---|---|---|
| Con todo | 1,34 | 1,22 |
| Sin el ojo | 1,40 | **1,41** |
| Sin los motores | **2,53** | 1,47 |
| Sin la piel | 1,41 | 1,24 |
| *Sin nada: decir siempre lo de en medio* | *1,87* | *1,78* |

**Sin los motores**, el peso se le va del todo. Peor que si no supiera nada.

**Sin el ojo**, lo que más pierde es el roce.

**Sin la piel**, casi no se entera.

¿Y cómo puede ser **peor** que no saber nada? Porque no sabe que le falta algo. Sigue contestando con la misma seguridad, con dos sentidos que hablan y uno que dice siempre «todo normal, todo normal». Rosa a oscuras se calló. Esta no se calla.

---

## Parte 4 · Borrarle la memoria

Otro corte, más raro. Le dejamos los tres sentidos. Pero en mitad del meneo, después de una mirada, le **vaciamos** los 32 números de la libreta. Sigue mirando y apuntando desde ahí, y contesta al final.

¿Cuándo le duele más? Apuesta, antes de seguir. ¿Al principio, a la mitad o al final?

![Lo que se equivoca la mano según después de qué mirada se le borra la memoria. En el peso sube poco a poco. En el roce sube mucho hasta la mitad del meneo, más de dos veces, y luego baja un poco](imagenes/P6.8_borrar_la_memoria.png)

En el cuaderno:

| Borrada tras la mirada… | El peso | El roce |
|---|---|---|
| 1 | 1,35 | 1,26 |
| 4 | 1,44 | 1,52 |
| 7 | 1,62 | **2,08** |
| 10 | 1,65 | 2,06 |
| 13 | 1,83 | 1,79 |

Borrarla al principio casi no le hace nada. Le quedan otras trece miradas para enterarse. Cuanto más tarde, peor. Lo bueno ya ha pasado.

Y mira el roce. Borrada **a la mitad** es peor que borrada al final. Y peor que quien no sabe nada, que se equivoca 1,78 veces.

¿Por qué? Al vaciarle la libreta se cree que está **empezando** a menear. Ve un cubo a mitad de camino y lo lee como si fuera el primer instante. Es quien se queda dormido en el cine, se despierta a media película y te explica muy seguro quién es el asesino.

> **Olvidar es malo. No saber que has olvidado es peor.**

> **Buen sitio para parar.** Tapar es poner en lo normal. El peso lo saben los motores, y el roce, el ojo. Y la memoria duele, no por cuándo se borra, sino por lo que ya no se puede volver a mirar.

---

## Parte 5 · Sin cortar

### 5.1 · Lo de mi hermano

Cortar tiene un problema: hay que cortar. En un robot que está trabajando no puedes ir tapándole cosas, a ver si se le cae la pieza. Y a Rosa no le vas a apagar la luz cada vez.

¿Se puede **saber antes**? Mirando cómo está hecha.

Para cada número que entra hay que mirar dos cosas:

- **La cuesta.** Si ese número cambiara un pelín, ¿cuánto cambiaría la respuesta? La calcula PyTorch solo, con la regla de la cadena.
- **Cuánto se aparta de lo normal** en este cubo.

Y se **multiplican**. Hacen falta las dos:

```text
importa mucho (cuesta 3), y hoy está en lo normal (0):     3 · 0   = 0
no le importa a nadie (cuesta 0), y hoy se aparta 5:       0 · 5   = 0
importa (cuesta 2) y se aparta (3):                        2 · 3   = 6
```

La primera fila es la que cuesta tragar. Es un testigo importantísimo que hoy **no tiene nada que decir**. Si lo tapas, no pasa nada.

La suma de eso, en todas las columnas y miradas de un sentido, es cuánto se está apoyando en él.

*(El «Tu turno 2»: `(cuesta * entrada)[:, :, columnas].sum(axis=(1, 2))`. Se suman las miradas, que son el eje 1, y las columnas, que son el 2. Queda un número por cubo.)*

### 5.2 · ¿Acierta?

El cuaderno lo compara cubo a cubo: lo que habías predicho contra lo que pasa de verdad al cortar.

| | Lo que predices, de media | Lo que pasa al cortar | ¿Van juntos? |
|---|---|---|---|
| El ojo | 0,18 | 0,21 | 0,58 |
| Los motores | **0,89** | **1,23** | 0,36 |
| La piel | 0,24 | 0,24 | **0,86** |

*(En «van juntos», 1 es clavarlo cubo a cubo, y 0, nada que ver.)*

Las dos primeras columnas dicen lo mismo: lo que manda son los motores, y con mucha diferencia. Ahí aciertas.

La tercera, en cambio… Con la piel, cubo a cubo, casi lo clavas. Con los motores, regular tirando a mal. Y no es un fallo tuyo.

La cuesta solo ve lo que hay **al lado**. Es un paso corto. Y tapar los motores es un salto enorme. Allí la red ya se ha doblado, y la cuesta es otra. Es como mirar la inclinación de la calle delante de tu casa, y querer saber con eso a qué altura está el pueblo de al lado.

Cubo a cubo te da una idea, y no una cifra. Pero para saber **en cuál** se apoya más, basta.

### 5.3 · En cada instante

Con esa misma cuenta se puede ver algo que cortando no se ve: en qué se apoya **en cada mirada**. En vez de sumar las catorce, se dejan separadas.

Lo más fuerte pasa en las **cuatro primeras**. Es la primera inclinación, cuando el cubo carga por primera vez contra los dedos. Para el peso, los motores, y luego los sigue consultando. Para el roce, primero mira dónde está el cubo, luego nota los dedos, y al final vuelve un momento al ojo. ¿Se ha movido?

Ahora entiendes la Parte 4. Allí veías que borrarle la memoria tarde duele. Aquí ves **por qué**. Es que ya no va a volver a mirar con tanta atención.

---

## Parte 6 · Lo que ve la mano

¿Cuándo se fía de su **ojo**?

El cuaderno separa los 200 cubos según lo que el ojo ha visto moverse el azul. Y mira en qué se apoya, para decir el roce:

| El cubo, visto por el ojo | En el ojo | En los motores | En la piel |
|---|---|---|---|
| Casi quieto (1 píxel) | 0,12 | 0,37 | 0,24 |
| Se mueve algo (20) | 0,28 | 0,40 | 0,13 |
| Se pasea (176) | **0,35** | 0,26 | 0,08 |

Para mí, lo más bonito del cuaderno.

Cuando el cubo no se mueve, el ojo no tiene nada que contar, y casi no le hace caso. Cuando el cubo se pasea por la palma, el ojo pasa a ser el **primero**.

Nadie se lo ha enseñado. No hay ninguna línea que diga «si se mueve, fíate del ojo». Lo ha sacado ella de 1.200 cubos. En C4.6 tuviste que escribir tú esa regla.

---

## Parte 7 · La mente del robot: diez infancias

### 7.1 · Diez Rosas

Hasta aquí, una paciente. ¿Son todas las manos iguales por dentro?

Se crían **diez**. El mismo cuerpo, los mismos cubos, la misma red. Solo cambia **cómo estaban sus sentidos** mientras aprendían. Una creció con el ojo empañado. Otra, con los motores holgados. Otra, con la piel dormida.

Después se les devuelven a todas unos sentidos **perfectos**. El aparato de Rosa. Y se les pregunta por el roce. ¿En qué se apoya cada una? Tienes que decirlo **antes** de cortar.

*(El «Tu turno 3»: `max(apoyos, key=apoyos.get)`. De un diccionario, la clave del número más grande. Si pusieras solo `max(apoyos)`, te daría la última por orden alfabético.)*

| De pequeña tuvo mal… | Predices | Al cortar, lo peor |
|---|---|---|
| nada | los motores | el ojo ✗ |
| los motores | el ojo | el ojo |
| el ojo | los motores | los motores |
| el ojo y los motores | la piel | la piel |
| los motores (menos) | el ojo | el ojo |
| los motores y la piel | el ojo | el ojo |
| el ojo y la piel | los motores | los motores |
| el ojo y los motores (menos) | el ojo | la piel ✗ |
| los motores (menos) y la piel | el ojo | el ojo |
| el ojo y los motores (muy poco) | la piel | la piel |

Ocho de diez, y **antes** de cortar. Crie otras veinte, de dos familias distintas, y salieron 10 de 10 y 10 de 10. Las que fallan son las que están casi empatadas. Ahí ni la propia red lo tiene claro.

Lee la primera columna y la última. Las que tuvieron los **motores** mal de pequeñas se apoyan en el **ojo**. Las que tuvieron el ojo empañado, en los motores. Y las que tuvieron mal los dos, en la **piel**, a la que las demás casi no hacen caso.

Ahora tienen los tres sentidos nuevos. Da igual. Siguen leyendo los labios.

### 7.2 · Lo que se ve desde fuera, y lo que no

El cuaderno dice que con los sentidos perfectos contestan parecido, y que la diferencia está dentro, esperando a que se vaya la luz. Con el **roce** es más o menos así: van de 1,23 a 1,71. Pero yo les pregunté también por el **peso**. Todas con los tres sentidos nuevos y sanos:

| De pequeña tuvo… | Se equivoca en el peso |
|---|---|
| Los motores bien | entre 1,36 y 1,40 |
| Los motores mal | entre **1,82 y 1,91** |
| *Quien no sabe nada* | *1,87* |

Le has devuelto los motores. Están perfectos. El peso está **ahí**, en esos dieciséis números, tan claro como para sus hermanas. Y ella sigue sin saber cuánto pesa un cubo. Ni idea. Como quien no toca nada.

Un sentido que llega tarde no sirve de mucho si nadie te enseña a escucharlo. Rosa me lo dijo un día mejor que yo: «El aparato me trae los ruidos. Las palabras las sigo **viendo**».

### 7.3 · La que creció a ratos

Me quedé con mal cuerpo, y crie a una más. A esta, mientras aprendía, le iba tapando un sentido **a ratos**. Un cubo sin ojo. El siguiente sin piel. Otro sin motores. La mitad de las veces, con todo.

| | La paciente: peso y roce | La de los ratos |
|---|---|---|
| Con todo | 1,34 y 1,22 | 1,36 y 1,25 |
| Sin el ojo | 1,40 y 1,41 | 1,38 y **1,28** |
| Sin los motores | **2,53** y 1,47 | **1,81** y 1,33 |
| Sin la piel | 1,41 y 1,24 | 1,37 y 1,24 |

Con todo, casi empatan. No le ha costado nada. Y cuando le falta algo, aguanta mucho mejor. El roce, sin ojo, apenas lo nota. El peso, sin motores, no lo puede saber. Pero ya no dice **barbaridades**. Dice «lo de en medio», que es lo que diría una persona sensata.

Si vas a poner un robot a trabajar años, algún sensor se le estropeará. Que lo haya vivido de pequeño.

### 7.4 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | El peso, con los motores. El roce, según la infancia |
| ¿Qué cree que pasará? | No predice. Hoy el que predice eres **tú** |
| ¿De qué duda? | De nada, y es su peor defecto: con un sentido tapado contesta igual de segura |
| ¿Qué mira? | Las cuatro primeras miradas, sobre todo. Y el ojo, solo cuando tiene algo que contar |
| ¿Dónde lo tiene guardado? | En lo que le funcionó de pequeña |

---

## Parte 8 · Dónde está hoy el aprendizaje

Las diez manos tienen la misma forma y han visto los mismos cubos. Lo que se aprende depende de **con qué** se aprende. Y eso, muchas veces, no se ve mirando cómo le va.

**¿Y una persona?** En 1861, un médico francés, Paul Broca, atendió a un hombre que lo entendía todo y solo sabía decir «tan». Al morir, le encontró una lesión en un sitio muy concreto del lado izquierdo del cerebro. Así empezó a saberse qué hace cada parte: por lo que falta cuando se rompe.

Y lo de las infancias también se sabe. En las personas ciegas desde niñas, la zona del cerebro que en los demás **ve** se dedica a otras cosas. Como leer con los dedos.

**Dónde falla la comparación.** A nuestra paciente la podemos cortar, medir y dejar como estaba. Mil veces. Con las personas solo se aprende de lo que ya ha pasado.

---

## Parte 9 · El hito

**Predecir antes de cortar.** Diez manos nuevas, con las mismas diez infancias y otra suerte. Tu predicción tiene que acertar **8 de 10**. Y para que no valga cualquier cosa, tiene que acertar **más** que decir siempre lo mismo.

Esa segunda condición es la del vecino de la baca. Si siete de las diez se apoyaran en el ojo, uno que dijera «el ojo» sin mirar sacaría un siete.

Al cuaderno le salen 10 de 10. Decir siempre lo mismo acertaba 4.

| Línea | Cómo leerla |
|---|---|
| `requires_grad_(True)` | Le pide a PyTorch que calcule cuestas también respecto a la **entrada**, y no solo respecto a los pesos |
| `np.sqrt((... ** 2).mean())` | El tamaño típico, sin que se anulen los de un signo con los del otro |
| `np.median(np.abs(...))` | El cubo de en medio. Así, cuatro cubos raros no deciden por los otros 196 |
| `max(apoyos, key=apoyos.get)` | De un diccionario, la clave que tiene el mayor valor |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `Memoriosa` | La red de P6.4, con la opción de borrarle la memoria a mitad |
| `criar(miradas, respuestas, semilla, estropeado)` | La entrena con los sentidos estropeados que le digas |
| `cuesta_de(red, miradas, columna)` | La cuesta de la respuesta final respecto a cada número de entrada |

| Qué ves | Qué pasa |
|---|---|
| Tapar no cambia nada | `tapar` tiene que cambiar `tapadas`, y no `entrada` |
| Predices siempre los motores | En `apoyo`, ¿has multiplicado por `entrada`, o solo has sumado la cuesta? |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Lesión | Apagar una parte para ver qué deja de saber |
| Apoyo | Cuánto empuja cada entrada a la respuesta: la cuesta por lo que se aparta. *Saliency*, *attribution* |
| Infancia | Aquí, en qué condiciones aprendió una red |

Decir en qué se apoya sin cortar vuelve en la etapa 10, con redes que miran y hablan. Las mismas manos con infancias distintas, en la 13, antes de pasar al robot de verdad. Y saber qué pasa si se avería un sensor, en la 16. Es lo primero que pregunta un cliente.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La paciente | Partes 1 y 2 |
| 3. Cortar | Parte 3 |
| 4. Borrarle la memoria | Parte 4 |
| 5. Sin cortar | 5.1 y 5.2 |
| 6. En cada instante | 5.3 |
| 7. Lo que ve la mano | Parte 6 |
| 8. Diez infancias | Parte 7 |
| 9. Dónde está el aprendizaje | Parte 8 |
| 10. Hito 6.8 | Parte 9 |
| 11 a 13. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y tres «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: quince personas a oscuras, riéndose, y una callada.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** ¿Es de fiar lo que dice un corte? En la carta de C6.8 mi padre y mi tío Eusebio cortan leña, y un patrón echa mal la cuenta. Si hoy algo se te resiste, será la multiplicación de la cuesta por lo que se aparta. Piensa en el tío que más caso le hacéis en casa. ¿Cuánto influye en la cena un día que no abre la boca?
