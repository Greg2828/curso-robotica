# Carta del cuaderno P10.2

## Detrás del coche de mi cuñado

*Para leer antes de abrir `P10.2_copiar_sin_mas.ipynb`. Va después de la carta de C10.1.*

---

Querido nieto:

Mi cuñado se sabía el camino a la playa como nadie. Todos los veranos íbamos **detrás** de él. Yo, con los ojos en su matrícula.

A los cinco años de ir detrás, le dije: «Este año voy delante».

—¿Seguro que te lo sabes?

—Pregúntame.

Me examinó en la cocina, con el café.

—Al pasar el silo.

—A la derecha.

—En el puente estrecho.

—Recto, y despacio.

—En la gasolinera vieja.

—La segunda.

Todas. Me puso un diez.

Salí el primero. Silo, derecha. Puente, recto. Iba bordándolo. Y un poco antes de la gasolinera, por mirar una cigüeña, me metí por donde no era.

Nada. Un despiste. Un cruce antes.

Y ahí se acabó. Aquel sitio no lo había visto **nunca**. En cinco años, mi cuñado no se había equivocado ni una vez. Nadie me había enseñado a volver. Seguí adelante, por si acaso, contestando lo que se me ocurría en cada cruce. Cada cruce me sonaba menos que el anterior.

Llegamos a la playa a las siete de la tarde. A **otra**.

El examen de la cocina me lo sabía entero. Todas las preguntas eran de sitios por donde había pasado **él**.

Guárdate esa frase. Hoy le va a pasar a tu red.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 6.

> **Lo que necesitas de antes**
>
> **De P10.1:** en cada instante de una demostración se guarda lo que se ve y se siente **antes** de obedecer, y la orden.
>
> **De P3.5:** a una red se la examina con ejemplos que no ha estudiado.
>
> **De C8.5:** en un trabajo largo, los aciertos de cada paso se multiplican.

---

## Parte 1 · El muro

El robot de P10.1 miraba una vez, elegía una demostración y cerraba los ojos. El de hoy tiene una **red**. Mira **todo el rato**. Diez veces por segundo ve, siente y decide.

Tiene que ser mejor. ¿No?

> **¿Basta con copiar bien a quien lo hace bien?**

---

## Parte 2 · Lo que ve la mano: tres números

Sentir son cuatro números. Dónde está, y cuánto cierra. ¿Y ver? Una foto pequeña, con tres colores, son 9.216 números. Se puede. Pero tarda dos minutos cada vez, y en las pruebas no salía mejor.

Así que se le da la foto **resumida**. Lo que importa es la pieza, y la pieza es azul. ¿Dónde está lo azul, y cuánto hay?

![Seis fotos desde el ojo de la palma durante una demostración. En cada una, una cruz marca el centro de lo azul](imagenes/P10.2_tres_numeros.png)

Un parche azul en las filas 10 a 13 y las columnas 20 a 22. La media de las columnas, 21. La media de las filas, 11,5. Y son 4 por 3, **12** píxeles.

*(El «Tu turno 1»: `[columnas.mean(), filas.mean(), len(filas)]`. En ese orden. El corrector lo mira.)*

Es una **apuesta**. Decidimos nosotros lo que importa mirar. Si mañana la pieza fuera roja, no vería nada.

---

## Parte 3 · Estudiar

La red es como las de la etapa 3. Entran 7 números, tres de ver y cuatro de sentir. Pasan por dos capas de 96 neuronas. Y salen 4, la orden. Cada instante de cada demostración es una pregunta con su respuesta: «cuando el experto veía y sentía **esto**, mandó **esto**».

Estudia 45 demostraciones. Las otras cinco se guardan para el examen. Medio minuto.

A esto se le llama **clonación de conducta**. Es la forma más sencilla de aprender mirando. La primera que prueba todo el mundo. Y yo, detrás de la matrícula.

---

## Parte 4 · El examen de la cocina

Se le enseñan los instantes de las cinco demostraciones que no ha visto, y se compara lo que dice con lo que mandó el experto. ¿Cuántos milímetros se equivoca? La distancia entre los dos sitios. Dice (3, 4, 0), y era (0, 0, 0): **5**.

*(El «Tu turno 2»: `np.linalg.norm(dice[:, :3] - manda[:, :3], axis=1)`.)*

Unos **siete** milímetros. Con una pieza de cinco centímetros de ancho, y una mano que perdona un poco de descuido.

Con esa nota, cualquiera diría que ya sabe hacerlo.

---

## Parte 5 · El examen de verdad

Ahora la red lleva la mano. Mira, siente, manda. Pasa una décima. Y otra vez. Nadie le dice si va bien. Veinticuatro piezas en sitios nuevos:

| Tramo | De 24 |
|---|---|
| La coge | **8** |
| La lleva | 7 |
| La deja bien | **4** |

En el vídeo se ve el primero. La coge, la lleva, la deja a un lado de la marca… y el brazo se marcha **a su aire**.

Y ahora compáralo. El de P10.1, el que repetía con los ojos cerrados, dejaba bien 83 de 96. Más de cuatro de cada cinco. Con este **mismo** archivo.

La red mira, siente, ha estudiado, saca buena nota… y **pierde**.

---

## Parte 6 · ¿Por dónde se pierde?

### 6.1 · Lejos de casa

Vamos a mirar por dónde va la mano, y a compararlo con los sitios por los que pasó **alguna demostración**. Eso es todo lo que la red conoce del mundo.

¿A cuánto está de lo conocido? Las distancias a todos esos sitios, y la **menor**. La mano en (0, 0, 0). Sitios conocidos, (30, 40, 0) y (100, 0, 0). Está a 50 del primero, y a 100 del segundo. **50**.

*(El «Tu turno 3»: `np.linalg.norm(caminos - mano, axis=1).min()`.)*

### 6.2 · La cigüeña

![A la izquierda, la mesa desde arriba: una mancha gris por donde pasó el experto, y ocho caminos rojos de la red, varios saliéndose de ella. A la derecha, lo lejos que está la mano de lo conocido, segundo a segundo. Las rayas van pegadas al suelo segundo y medio, o más. Luego se despegan, y las que se despegan no vuelven](imagenes/P10.2_la_ciguena.png)

Mira la de la derecha. Durante segundo y medio, todas las rayas van pegadas al suelo. Terreno conocido. Silo, puente. Luego, una se **despega**. Y la que se despega **no vuelve**.

Un fallo pequeño la lleva a un sitio un poco raro. Ahí nadie le ha enseñado nada, así que contesta algo un poco peor. Eso la lleva a un sitio más raro todavía.

El cuaderno lo repitió con ocho redes. Se alejaron más de 3 centímetros 178 intentos. ¿Cuántos acabaron bien? **Ninguno.**

En mi ordenador lo miré con 24. Se alejaron 23, y no acabó bien ninguno. El que **no** se alejó, que no pasó nunca de 13 milímetros, es el único que dejó la pieza en su sitio.

¿Y si la raya no está en 3 centímetros, sino en 2, o en 5? Da igual. Salen los **mismos** 23. No hay término medio: o vas por casa, o te has ido.

Y fíjate en **cuándo**. A la mitad ya se les nota a los 1,9 segundos, y la tarea dura casi seis. O sea, que un robot que midiera esto podría pararse cuatro segundos **antes** de estropear nada, y tocar el timbre. A mí me habría bastado con decir «cuñado, que me he perdido».

Y no es culpa de estudiar poco. En las 50 demostraciones no hay ni **una** en la que el experto se pierda y vuelva. Lo hace demasiado bien.

> **El examen de papel pregunta por los sitios del experto. Nunca por los sitios adonde va ella.**

> **Buen sitio para parar.** Con buena nota en el papel, y perdida en la mesa. Un despiste la saca de lo conocido, y fuera de lo conocido no tiene maestro.

---

## Parte 7 · Un maestro constante

Hay otra cosa. El archivo es un **lío**. Hay demostraciones lentas y rápidas, un experto que ve mal y unas manos que dudan. En el mismo sitio y viendo lo mismo, puede que uno mande «avanza 5 milímetros» y otro «avanza 25».

La red no puede contentar a los dos. Como se la castiga con el fallo al cuadrado, lo que mejor le sale es **la media**. 15. Algo que no hizo **nadie**.

Otras 50 demostraciones, de un maestro que ve bien y va siempre al mismo ritmo. Y que al acabar **vuelve a su sitio**, listo para otra.

| | Ante lo mismo, dos órdenes se diferencian en | Una de cada diez veces, en más de |
|---|---|---|
| El archivo de P10.1 | 6,0 mm | 41,6 |
| **El maestro constante** | **0,1** | 6,8 |

En el examen de papel, la red pasa de 7 milímetros a **2**. Es la misma red. Lo que ha cambiado es el maestro.

¿Qué virtud ayuda más, ver bien o ir siempre al mismo ritmo? Lo probaron aparte. Con las dos, dejan bien 56 de 64. Si ve mal, 18. Si cambia de ritmo, 17. **Las dos importan, y mucho.**

---

## Parte 8 · Alargar la tarea

### 8.1 · ¿Hasta dónde llega?

Se cuenta hasta qué tramo llegó cada intento. 4, 2, 3 y 0. ¿Qué parte llegó **al menos** al 3? El 4 y el 3. Dos de cuatro: **0,5**.

*(El «Tu turno 4»: `np.mean(llega >= tramo)`. La media de los síes.)*

![Lo que le sale, de cada cien, según lo larga que sea la tarea. En rojo, el cuaderno: coger, 72; llevar, 67; dejar, 44; volver, 8. En gris, en mi ordenador: 86, 83, 61 y 0. Las dos se caen igual](imagenes/P10.2_alargar.png)

| Tramo | Segundos | Le sale, de 100 |
|---|---|---|
| Coger | 2,2 | **72** |
| Llevar | 4,6 | 67 |
| Dejar | 5,6 | 44 |
| **Volver** | 7,9 | **8** |

Es la misma red, la misma mano y las mismas piezas. Solo cambia **cuánto le pides antes de darte por contento**.

Si solo mides «coger», funciona bastante bien. Si mides la tarea entera, no funciona. Las dos frases son verdad. Y las dos salen en los folletos.

> **Cuando alguien te enseñe un robot que aprende mirando, pregunta siempre cuánto dura la tarea.**

### 8.2 · Para no engañarnos

**Las tres redes no se parecen.** Han estudiado lo mismo. Solo cambia la semilla. Una coge las doce, y otra, cuatro. Con una sola habrías creído lo que te hubiera tocado.

**No todo es la duración.** Muchas manos vuelven bien, llegan a su sitio… y **se pasan de largo**. El maestro llegaba y se quedaba clavado. Nunca enseñó qué hacer tres centímetros más allá.

### 8.3 · Lo que probé yo

Lo primero que se le ocurre a cualquiera es: «dale más demostraciones». Probé con menos y con más, dos redes de cada, y 24 piezas:

| Ha estudiado… | Coge, de 24 | Lleva | Deja bien | Vuelve |
|---|---|---|---|---|
| 5 demostraciones | 22 | 20 | 10 | **0** |
| 15 | 24 | 24 | 21 | **1** |
| 45 | 23 | 23 | 16 | **0** |

De 5 a 15 se nota. De 15 a 45, nada. (Que baje de 21 a 16 es cosa de la suerte. Son dos redes.) Y la última columna ni se ha movido. El triple de veranos detrás de mi cuñado, y perdido en el mismo cruce.

Más de lo mismo no enseña a volver. En las demostraciones que añades tampoco se pierde **nadie**.

Y luego probé el truco que verás en la carta de C10.2. Que los números le **tiemblen** al estudiar:

| Al estudiar, le tiemblan… | En el papel falla | Coge, de 24 | Deja bien | Vuelve |
|---|---|---|---|---|
| Nada | 1,7 mm | 22 | 14 | **0** |
| **Unos milímetros** | **1,9** | **24** | **24** | **24** |
| Un par de centímetros | 5,3 | 20 | 9 | 9 |

Me quedé mirando la segunda fila un buen rato. Las mismas demostraciones. La misma red. Los mismos minutos. Una línea de programa. Y de **ninguna** a **todas**.

¿Qué ha cambiado? Que al decirle «estás tres milímetros más allá» de donde estaba el maestro, y dejarle la orden del maestro, sin querer le has enseñado a **volver**. Tres milímetros. Con eso ya no llega a perderse.

Mira la primera columna. En el examen de papel, las dos primeras sacan **la misma nota**. Una no acaba nunca la tarea, y la otra la acaba siempre. El papel no se entera de nada.

Y con demasiado temblor ya no sabe ni dónde está. Es como estudiar con las gafas de otro.

El porqué, despacio, en la carta de C10.2.

---

## Parte 9 · La mente del robot

### 9.1 · Memoria contra red

Dos robots, con las mismas 50 del maestro constante. El de P10.1, que mira una vez y repite. Y la red, que mira todo el rato:

| | La coge, de 12 | La deja bien |
|---|---|---|
| Quieta. Memoria | 12 | 11 |
| Quieta. Red | 11 | 10 |
| **Se la mueven.** Memoria | **0** | 0 |
| **Se la mueven.** Red | **11** | **8** |

Con la pieza quieta, empatan. Si alguien se la mueve 8 centímetros cuando la mano ya ha salido, el de memoria no coge ninguna. Y la red las coge **casi todas**.

**Eso** es lo que se gana mirando. Nadie le ha enseñado a perseguir una pieza. Lo hace porque vuelve a preguntarse, en cada décima, qué habría hecho el otro.

### 9.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Lo que hizo el experto, en los sitios donde estuvo |
| ¿Qué cree que pasará? | Que está donde estaría él |
| ¿De qué duda? | De nada. Contesta igual de segura en su casa que perdida |
| ¿Qué mira? | Tres números de ver y cuatro de sentir, diez veces por segundo |
| ¿Dónde lo tiene guardado? | En unos diez mil pesos. No guarda ni una foto. Guarda una **costumbre** |

Le hace falta que alguien le enseñe qué hacer cuando **ya se ha equivocado**. Pero ¿en qué sitios? Tú no lo sabes de antemano. Lo sabe ella, cuando se pierde. En 10.3 le dejaremos preguntar.

---

## Parte 10 · Dónde está hoy el aprendizaje

En P3.5, una red estudiaba su propio balbuceo. Los sitios de los que aprendía eran **los suyos**. Hoy ha estudiado los de otro.

Ha aprendido de verdad, y lo ves en que persigue una pieza que se mueve. Pero lo ha aprendido solo a lo largo del camino de otro. Lo que le falta no son más demostraciones perfectas. Le faltan las suyas. Con sus propios fallos.

**¿Y una persona?** Sigues una receta de vídeo, copiando cada gesto. Mientras todo va igual que en el vídeo, sale. El día que se te quema un poco la cebolla, el vídeo no dice nada. En él **nunca se quema**.

**Dónde falla la comparación.** Tú, con la cebolla quemada, te das cuenta. Paras, y llamas a tu madre. Yo, en aquel cruce, también lo sabía. Lo que pasa es que no lo dije.

---

## Parte 11 · El hito

**Medir cuánto cae el acierto al alargar la tarea.** Las tres redes, con otras 12 piezas cada una. Coger, al menos 40 de cada 100. Y que la caída entre coger y volver sea de verdad: su intervalo, como en P5.8, no puede tocar el cero.

Es un hito raro. Se supera demostrando que algo **falla**. En el cuaderno: 75, 69, 56 y 6. La caída, entre 56 y 83 puntos.

| Línea | Cómo leerla |
|---|---|
| `(sabe - CENTRO) / ANCHO` | Pone todos los números a la misma escala. Sin esto, los milímetros taparían al cierre, que va de 0 a 1 |
| `sabe[demo < 45]` | Los instantes de las 45 primeras demostraciones |
| `torch.randperm(…).reshape(lotes, lote)` | Baraja las preguntas y las reparte en montones de 64 |
| `np.clip(orden, […], […])` | Un tope de seguridad: ninguna orden sale de la mesa |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La red no coge casi ninguna en el apartado 7 | Repasa `lo_azul`. Si cambias el orden de los tres números, estudia una cosa y luego mira otra |
| Tarda muchísimo | Un minuto por red es normal. Si son más de tres, cierra otros cuadernos |
| Una de las tres redes es mucho peor | Pasa, y es parte de la lección |
| Tus números del apartado 4 no son estos | Si has puesto tus trazos, es lo normal. Los del 7 sí deberían parecerse |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Clonación de conducta | Aprender a contestar lo mismo que el experto en cada situación |
| Examen de papel | Preguntar por situaciones del experto. No lleva la mano |
| Salirse de lo conocido | Llegar a una situación que no está en ninguna demostración |

La red que copia es la **rival** de toda la etapa. En 10.3, 10.4, 10.5 y 10.6 habrá que mejorarla. Y examinar en papel y examinar de verdad, en cualquier robot que pongas a trabajar. Que nadie te venda solo lo primero.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Lo que ve la mano: tres números | Partes 1 y 2 |
| 3. Estudiar | Partes 3 y 4 |
| 4. El examen de verdad | Parte 5 |
| 5. ¿Por dónde se pierde? | Parte 6 |
| 6. Un maestro constante | Parte 7 |
| 7. Alargar la tarea | Parte 8 |
| 8. La mente del robot | Parte 9 |
| 9. Dónde está el aprendizaje | Parte 10 |
| 10. Hito 10.2 | Parte 11 |
| 11 a 13. Por dentro, problemas y palabras | Partes 12 y 13 |

Dos horas, y cuatro «Tu turno». Hay celdas de un par de minutos: es la red, estudiando. El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: un hombre al volante, muy digno, contestando «derecha» en un cruce que no ha visto en su vida. Y detrás, en el retrovisor, su cuñado haciéndole señas.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Era una playa preciosa. Volvimos todos los veranos. Pero yo ya no iba delante. En la carta de C10.2 hay un surco torcido. Si hoy algo se te resiste, será por qué la buena nota no sirve. Pídele a alguien que te pregunte el camino a su casa, cruce a cruce. Y luego pídele que te deje, con los ojos tapados, en la calle de al lado.
