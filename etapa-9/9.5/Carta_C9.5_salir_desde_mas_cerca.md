# Carta del cuaderno C9.5

## La carta mojada

*Para leer antes de abrir `C9.5_salir_desde_mas_cerca.ipynb`. Va después de la carta de P9.5. Con esta se acaba la etapa 9.*

---

Querido nieto:

Mi hermano hizo la mili en Melilla. Escribía una vez al mes. Y una de aquellas cartas llegó **mojada**.

El cartero la había dejado en la repisa de la fuente mientras bebía. Media hoja era un borrón azul. Se leía una palabra de cada tres.

«…estoy… no os… el pie… sargento… dinero… el domingo…»

El cartero, abochornado, se la llevó a Blas, el maestro, para que la descifrara. Blas no conocía a mi hermano. Se puso las gafas y dijo: «No se puede leer».

Mi tía la cogió. Mi tía pensaba mal de todo el mundo. Y la leyó de corrido: «Estoy arrestado. No os lo había dicho. Le di una patada al sargento con el pie. Mandadme dinero antes del domingo».

Mi madre se la quitó de las manos. Se sentó junto a la ventana. Y leyó despacio: «Estoy bien. No os preocupéis. Ya tengo mejor el pie. El sargento es de los nuestros. No me hace falta dinero. El domingo os escribo otra vez».

Las tres lecturas encajaban con lo que ponía el papel. **Las tres.** El borrón era el mismo.

Lo que cambiaba era con qué se rellenaba.

La carta de hoy va de eso, y se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C9.4:** una red de dos números es un punto en un mapa. Las que aciertan una lección están todas en una recta. En una de veinte números caben veinte lecciones.
>
> **De P9.5:** congelar es no dejar que algunos números cambien al estudiar.

---

## Parte 1 · El muro

En P9.5, la red que ya sabía de cajones aprendió la compuerta con un intento. La que empezaba de cero necesitó cuatro. Y la que siguió un mal consejo, más todavía.

> **¿Con qué se rellena lo que una lección no dice?**

---

## Parte 2 · Lo que la lección no dice

Una red de dos números. Y **una** sola lección.

Las redes que la aciertan son muchas. Toda una recta. ¿Con cuál se queda? Eso no lo dice la lección. Al estudiar, va derecha a la recta por el camino más corto. Así que depende de **dónde salga**.

Se puede calcular de golpe adónde llega. Es la suma de todos los pasitos de C9.4:

$$\text{llega} = \text{sale} - \frac{\text{fallo}}{\text{entra} \cdot \text{entra}} \, \text{entra}$$

A mano. Sale de (0, 0). Entra (1, 1), y tiene que contestar 4. Contesta 0, así que el fallo es −4. Entra por entra es 1 + 1 = 2. −4/2 = −2. Quitar −2 veces (1, 1) es sumar 2 veces: llega a **(2, 2)**. Y 2 + 2 = 4. Bien.

*(El «Tu turno 1»: `sale - fallo / (entra @ entra) * entra`.)*

Tres redes, y la misma lección:

![Un mapa con una recta azul, donde están todas las redes que aciertan la lección, y una estrella encima de ella, la de verdad. Tres flechas llegan a la recta desde tres sitios. La que sale del cajón acaba junto a la estrella. La que sale de cero, un poco más lejos. La que sale de la tapa, lejísimos](imagenes/C9.5_las_tres_aciertan.png)

Las tres flechas acaban en la raya azul. **Las tres aciertan la lección.** Examínalas con esa pregunta, y sacan un diez las tres.

| Sale… | De la verdad está a | Tras la lección, a |
|---|---|---|
| Desde el cajón (mi madre) | 0,8 | **0,3** |
| De cero (Blas) | 3,0 | 0,9 |
| Desde la tapa (mi tía) | 4,7 | 4,0 |

La lección dice en qué **raya** hay que estar. En qué sitio de la raya lo pone lo que ya traías.

---

## Parte 3 · Pocas lecciones, o muchas

Ahora, una red de veinte números. Se le da una lección, dos, cinco, veinte. Y después de cada una se la examina con preguntas **nuevas**.

El examen es lo que se equivoca de media, sin signo. Contesta `preguntas @ red`. Tendría que contestar `preguntas @ verdad`. Se restan, se les quita el signo y se hace la media. Falla 1 en una, y 3 en otra: **2**.

*(El «Tu turno 2»: `np.abs(preguntas @ red - preguntas @ verdad).mean()`.)*

![Lo que se equivocan tres redes según las lecciones. La que sabe algo parecido empieza en 1. La que no sabe nada, en 3,4. La que sabe otra cosa, en 6,2. Las tres bajan, y llegan a cero justo en veinte lecciones](imagenes/C9.5_pocas_o_muchas.png)

Mira el **final**. Con veinte lecciones, las tres aciertan todo. Da igual de dónde salieran. Es una carta sin manchas. La lee igual mi madre que mi tía.

Mira ahora el **principio**. La que sabía algo parecido **empieza** con una nota que la de cero no alcanza hasta las 18 lecciones.

> **Lo que ya sabes vale mucho cuando hay pocas lecciones. Y nada, cuando sobran.**

Y un robot, con la mano, siempre tiene pocas. Cada una es un intento. Tiempo, y a veces algo roto.

---

## Parte 4 · Diez veces más cerca

Hasta aquí, estudiaban hasta hartarse. En la vida se va a pasos, y cada paso quita **una parte** de lo que falta. Pongamos, la quinta parte. Falta 10, y pasa a faltar 8. Luego 6,4.

*(El «Tu turno 3»: `0.8 * falta`.)*

¿Cuántos pasos se ahorra por salir más cerca?

| Sale a… | Pasos |
|---|---|
| 1.000 | 42 |
| 100 | 31 |
| 10 | 21 |
| 1 | 11 |

Cada vez que sales **diez veces** más cerca te ahorras los mismos pasos. Unos diez. Salir a mil no cuesta mil veces más que salir a uno. Cuesta cuatro.

Entonces, ¿tanto lío por treinta pasos? No. Los pasos son cuentas del ordenador. Son baratos. Lo caro son las **lecciones**, y ahí el ahorro era de dieciocho. No mezcles las dos cosas. Mucha gente lo hace.

> **Buen sitio para parar.** Una lección deja huecos. Se rellenan con lo que ya traes. Y eso importa muchísimo al principio, y nada al final.

---

## Parte 5 · Mi tía

### 5.1 · La mitad

La que sabía otra cosa iba **peor** que la que no sabía nada. Es el mal consejo de P9.5: «esto es como una tapa».

¿Cuándo conviene hacer caso a lo que sabes? Cuando está más cerca de la verdad que el cero.

*(El «Tu turno 4»: `distancia(sabe, verdad) < distancia(cero, verdad)`.)*

El cuaderno fabrica redes que se parecen a la buena más o menos, y mira cómo les va tras cinco lecciones. De cero, el fallo es 3,0:

| Se parecen | Conviene, de cada 100 | Falla tras 5 lecciones |
|---|---|---|
| 1 | 100 | 0,0 |
| 0,75 | 95 | 2,1 |
| **0,5** | **50** | **2,9** |
| 0,25 | 12 | 3,6 |
| 0 | 2 | 4,2 |
| −0,5 | 0 | 5,2 |

A partir de la **mitad**, se da la vuelta. Por debajo de 0,5, lo que sabe le estorba.

> **Saber de otra cosa no es neutro. O ayuda, o molesta.**

¿Y cómo se sabe el parecido, si no conoces la verdad? No se puede calcular. Se puede **probar**. Es lo que hiciste en P9.5: un examen antes de practicar.

### 5.2 · Fiarse a medias

Me quedé dándole vueltas. ¿Solo se puede creer a mi tía del todo, o nada? ¿Y si se la cree… **un poco**?

Lo probé. En vez de salir de lo que sabe, salir de la **mitad** de lo que sabe. Los mismos números, todos divididos entre dos:

| Se parecen | Hacerle caso del todo | De cero | **A medias** |
|---|---|---|---|
| 0,75 | 2,13 | 3,05 | 2,16 |
| 0,5 | 3,02 | 3,05 | **2,64** |
| 0,25 | 3,71 | 3,05 | **3,05** |
| 0 | 4,30 | 3,05 | 3,42 |

Mira la fila de 0,5. Hacerle caso del todo no servía de nada. Empezar de cero, tampoco. Y a medias, sale **mejor que las dos cosas**. Y con 0,25, donde antes estorbaba, ya no hace daño.

Es que mi tía no se lo inventaba todo. Lo del pie era verdad.

Cuando no sepas cuánto fiarte de alguien, fíate a medias. Te pierdes un poco si tenía razón. Y te libras de casi todo si no la tenía.

---

## Parte 6 · Congelar

### 6.1 · Cuáles

En P9.5, congelar lo de dentro casi no costó nada. ¿Es que siempre sale bien?

Veinte números otra vez. La compuerta es **igual** que lo que ya sabía en dieciséis de ellos, y distinta en **cuatro**. Se congelan dieciséis. Pero hay que acertar cuáles.

Se hace con una lista de unos y ceros. Uno, se puede mover. Cero, está bajo llave. El paso (5, 7, 9), con (1, 0, 1): **(5, 0, 9)**.

*(El «Tu turno 5»: `paso * libres`.)*

![Lo que se equivocan tres redes según las lecciones. Con los cuatro números buenos libres, llega a cero con cuatro lecciones. Con todo libre, llega a cero con veinte. Con otros cuatro libres, no baja nunca, y con cuatro lecciones da un salto hasta trece](imagenes/C9.5_bajo_llave.png)

**La verde** ha dejado libres los cuatro que hacían falta. Con **cuatro** lecciones lo sabe todo. La que lo tiene todo libre necesita veinte. Menos cosas que mover, menos lecciones para dejarlas en su sitio.

**La roja** ha congelado los que no eran. No aprende **nunca**. Lo que tenía que cambiar está bajo llave.

### 6.2 · El pico

¿Y ese pico? Con cuatro lecciones, 13,1. Seis veces peor que sin estudiar.

Tiene cuatro números libres, y cuatro lecciones. **Puede** acertarlas todas. Pero solo retorciéndose. Es mi tía, empeñada en que encajen todas las palabras. Lo consigue, y le sale un hijo en el calabozo.

Con más lecciones ya no puede dar gusto a todas, y se calma.

El cuaderno lo deja ahí. Yo probé a ponerle el **freno** de C3.5, el de los pesos pequeños salvo que haya un buen motivo. El 13,1 se queda en **2,6**. No aprende, porque los números buenos siguen bajo llave. Pero deja de decir barbaridades. Quien se retuerce para acertarlo todo necesita que alguien le diga: «no hace falta que encaje cada palabra».

> **Si una red acierta todo lo que ha estudiado, no te fíes. Pregúntale otra cosa.**

En P9.5 salió bien porque lo de dentro resume **lo que se nota**, y eso vale igual para un cajón y para una compuerta. Lo que cambia es **qué hacer** con ello. Y eso está en la última capa, que es la que dejaron libre.

---

## Parte 7 · En la fábrica

Casi nadie empieza de cero. Se baja una red que otros han entrenado con millones de fotos, y se **retoca** con unas pocas propias. Con lo de hoy ya sabes cómo:

| Tienes | Conviene |
|---|---|
| Pocas lecciones, y algo parecido a lo que ya sabe | Congelar lo de dentro, y retocar la última capa |
| Bastantes, y algo parecido | Dejarlo todo libre, y salir de lo que sabe |
| Pocas, y nada parecido | Conseguir más lecciones. No hay atajo |
| Muchísimas | Da casi igual. Pero salir de cerca es más rápido |

Y tres costumbres. **Examina antes de practicar.** Te dice si lo que sabe ayuda o estorba. **Compara siempre con una que empieza de cero.** Si no le ganas, tu red «experta» no te está dando nada. Y si tiene que seguir sabiendo lo de antes, **que repase**.

---

## Parte 8 · ¿Y la cámara?

En P9.5, el ojo no conocía la compuerta. ¿Quién le dijo entonces a la red si aquello se parecía a un cajón o a una tapa? **Un intento.** Tirar un poco, con cada ficha, y ver qué pasaba.

Hay cosas que se ven. Y hay cosas que se parecen por fuera, y no por dentro. Para saber cuál de las dos es, hay que tocar.

---

## Parte 9 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Alguna flecha no acaba en la raya azul | En `adonde_llega` se divide entre `entra @ entra`, y se multiplica por `entra` |
| El examen sale negativo, o casi cero desde el principio | Falta `np.abs`. Los fallos de un lado se comen los del otro |
| Las tres rayas de congelar son iguales | Hay que multiplicar por `libres` |

Y las líneas que pueden despistar:

| Línea | Cómo leerla |
|---|---|
| `entra * libres` | Pone a cero lo que entra por los números congelados. Es como si no estuvieran |
| `np.linalg.lstsq(…)` | De todas las redes que menos fallan, la que está más cerca de donde salió |
| `parecido * verdad + np.sqrt(1 - parecido**2) * otra` | Mezcla dos redes para que el parecido salga el que queremos |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Transferencia | Usar en una cosa lo aprendido en otra |
| Retocar, *fine-tuning* | Salir de una red ya entrenada, y seguir con lecciones nuevas |
| Transferencia negativa | Que lo que sabes te haga ir peor que en blanco |

---

## Parte 11 · Mira hasta dónde has llegado

Se acaba la etapa 9. La mano abre cajones que no sabe hacia dónde salen. Puertas con la bisagra escondida. Tarros. Lo lleva todo en **una sola cabeza**. Y se atreve con lo que no ha visto nunca.

Y fíjate en una cosa. Todo lo que ha hecho desde la etapa 2 lo ha aprendido **probando**. Se equivocaba, y lo volvía a intentar.

En la etapa 10 cambia. Va a aprender como aprendiste tú a atarte los zapatos. **Mirándote a ti.**

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Lo que la lección no dice | Partes 1 y 2 |
| 3. Pocas lecciones, o muchas | Parte 3 |
| 4. Diez veces más cerca | Parte 4 |
| 5. Cuándo saber es peor | Parte 5 |
| 6. Congelar | Parte 6 |
| 7. En la fábrica | Parte 7 |
| 8 y 9. Si algo no sale, y palabras nuevas | Partes 9 y 10 |

Hora y cuarto, y cinco «Tu turno», todos de una línea. El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una mujer junto a la ventana, leyendo de corrido en un borrón azul.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Al mes siguiente llegó otra, seca. Mi madre había acertado en todo menos en una cosa: el sargento no era de los nuestros. Si hoy algo se te resiste, coge un periódico viejo y tacha dos de cada tres palabras de una noticia. Léesela a alguien. Y fíjate en lo que tienes que poner tú.
