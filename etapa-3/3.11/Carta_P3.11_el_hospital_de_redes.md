# Carta del cuaderno P3.11

## La planta mustia

*Para leer antes de abrir `P3.11_el_hospital_de_redes.ipynb`. Va después de la carta de C3.10. Es el último tema de la etapa.*

---

Querido nieto:

Tu abuela tenía un ficus precioso en el recibidor. Un otoño empezó a ponerse mustio. Las hojas caídas, amarillas, sin fuerza. Yo lo vi, y dije lo que habría dicho cualquiera: «Tiene sed». Y lo regué bien regado.

Al día siguiente, peor. Así que lo regué más.

A la semana vino una vecina que entiende. No dijo nada. Metió un dedo en la tierra, hasta el fondo. Lo sacó empapado. Y me miró con mucha pena: «Lo estáis ahogando».

Resulta que una planta con poca agua se pone mustia. Y una planta con **demasiada** agua… se pone mustia. **Igual.** Las mismas hojas, el mismo color. Por fuera no se distinguen. Yo miraba las hojas. Ella metió el dedo.

Hasta hoy tus redes han aprendido a la primera. No por arte de magia, sino porque alguien había probado los ajustes antes. En la vida real, no. Entrenas toda la noche, vuelves por la mañana, y el robot no sabe nada. ¿Más agua?

Hoy vamos a meter el dedo en la tierra.

La carta se lee en una hora escasa. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P3.3 y C3.3:** si el paso es muy grande, saltas de un lado a otro del valle. Y poner en desviaciones es convertir un cañón en un cuenco.
>
> **De P3.5:** el tren, la época, y las dos curvas que se separan cuando memoriza.
>
> **De C3.4:** a una neurona que calla con todos los ejemplos no le llega ninguna culpa.

---

## Parte 1 · El muro

Coges la red de P3.5. La misma. Le estropeas **un solo número**. Y miras el error: 36 milímetros. No baja.

¿Qué le pasa? Pues puede ser que el paso sea tan corto que no le ha dado tiempo ni a salir del portal. O que haya nacido con todas las neuronas calladas. O que las etiquetas estén mal puestas. El error es el mismo. La hoja mustia.

> **Si dos enfermedades dan el mismo síntoma, ¿qué hay que mirar para distinguirlas?**

---

## Parte 2 · Dos aparatos más

El error ya sabes medirlo. Es el termómetro. Hacen falta dos cosas más: una para saber si alguien **habla**, y otra para saber si algo **se mueve**.

### 2.1 · Neuronas mudas

Una neurona con codo dice cero cuando su suma es negativa. No pasa nada: calla en unas posturas y habla en otras. Pero si calla **en todos los ejemplos**, no habla nunca. Y lo peor es que tampoco aprende, porque con el codo plano no le llega culpa.

¿Cómo se la pilla? Con su **máximo**. Si lo más alto que ha dicho en su vida es cero, está muda. A mano, con dos posturas (filas) y cuatro neuronas (columnas):

```text
     postura 1          0     1     0     0
     postura 2          0     0     0     2
     lo más que dijo    0     1     0     2        dos mudas de cuatro:  0,5
```

### 2.2 · El tamaño del paso

¿Cuánto se han movido los mandos en una época, **comparado con lo que miden**? Porque moverse un metro es mucho para una hormiga y nada para un tren.

A mano. Los mandos eran (3, 4), que miden 5. Ahora son (3, 3). Se han movido 1. **1 entre 5: 0,2.** Un veinte por ciento.

*(El «Tu turno 1» son esas dos cuentas. En la primera, máximo por columnas, ¿es cero?, y la media de los síes. En la segunda, el largo de la diferencia entre el largo de los de **antes**.)*

### 2.3 · La cara de lo sano

![Una red sana. El error baja deprisa y luego despacio, con las dos curvas juntas. El tamaño del paso empieza en 0,25 y va bajando](imagenes/P3.11_la_cara_de_lo_sano.png)

El error baja deprisa, y luego despacio. Las dos curvas, juntas. Los pasos empiezan grandes, un cuarto de lo que miden los mandos, y se van haciendo pequeños: el que llega a casa frena. Y casi todas las neuronas hablan. Solo un 3 % de mudas.

**Apréndete esta cara.** El banquero que caza billetes falsos no estudia billetes falsos. Se pasa la vida tocando los buenos. Para reconocer lo raro, hay que conocer lo normal.

---

## Parte 3 · Cinco enfermedades

Son las cinco más frecuentes que hay. En cada una, la red y los datos son los mismos, y hay **una sola** cosa mal:

![Cinco historiales. Arriba el error, abajo el tamaño del paso. Sin normalizar empieza en 170. Paso corto y neuronas mudas son casi planas. En memoriza las curvas se separan. Paso largo da pasos enormes al empezar](imagenes/P3.11_cinco_caras.png)

*(Estos pacientes los he estropeado yo, con otra gravedad que los del cuaderno. Los del cuaderno se llaman A, B, C, D y E, y no te voy a decir cuál es cuál.)*

**Sin normalizar.** Los grados y los milímetros han entrado tal cual. Al nacer, la red dice números pequeños, y la verdad anda por los doscientos milímetros. Así que **empieza con un error enorme**: más de 160, cuando las demás empiezan por debajo de 50. Ese es su sello. Y luego baja a trompicones, por el cañón.

**Paso corto.** El paso es cientos de veces menor de lo debido. El error casi no se mueve, y el tamaño del paso está por los suelos. Pero las neuronas **hablan**. Está viva. Va descalza y a pasitos de hormiga.

**Neuronas mudas.** Al nacer, los sesgos eran tan negativos que no habla ninguna. El error, plano. El paso, por los suelos. **Igual que la anterior.** Solo se distinguen en un número: mudas al final, **100 %**. Es el dedo en la tierra.

**Memoriza.** Solo tenía entre 10 y 18 ejemplos. Las curvas **se separan**: la azul en cero, la naranja en diez. A esta ya la conoces.

**Paso largo.** El paso es de 40 a 100 veces mayor de lo debido. El primer paso es **mayor que sus propios mandos**: se han movido cinco veces lo que medían. Luego Adam intenta domarla, y algo aprende, pero mal, a sacudidas. Y mira de propina sus mudas: 77 %. Los saltos las han ido matando. Una enfermedad que provoca otra.

*(El «Tu turno 2» es diagnosticar a los cinco del cuaderno. A ojo, y **antes** de tocar ninguna otra celda. Hazlo por descarte, en este orden: ¿quién empieza altísimo? ¿Quién tiene las curvas separadas? ¿Quién da un primer paso mayor que 1? Quedan dos, casi planos. ¿Cuál de los dos tiene un 100 % de mudas? Te están esperando.)*

> **«No aprende» es un síntoma, no un diagnóstico.**

---

## Parte 4 · El médico automático

Ahora escribe lo que has pensado. Es lo que hacen de verdad los programas que vigilan los entrenamientos que duran semanas:

| Enfermedad | Qué mira | Cuándo salta |
|---|---|---|
| Neuronas mudas | Las mudas, al final | Más de 0,95 |
| Sin normalizar | El **primer** error en los suyos | Más de 100 mm |
| Memoriza | El error en los nuevos, al final | Más del triple que en los suyos |
| Paso corto | El **primer** paso | Menos de 0,001 |
| Paso largo | El **primer** paso | Más de 1 |

*(El «Tu turno 3» son esas cinco comparaciones. `[0]` es el primero y `[-1]` el último. Vuelve a la figura con cada una y pregúntate de dónde sale el número: 100 está entre 50 y 160. 1 está entre 0,25 y 3. Un límite se pone **en medio del hueco**.)*

Y el **orden** importa. ¿Por qué se mira primero si están mudas? Porque la muda también tiene el paso por los suelos. Si preguntaras antes por el paso, dirías «paso corto». Le subirías el paso. Y seguiría muda, claro. Más agua.

Cinco comparaciones. No usa ninguna red. Usa **lo que tú has entendido**. Le he puesto en la sala de espera setenta y dos pacientes nuevos, con gravedades distintas, doce de ellos sanos. Ha acertado los setenta y dos.

Y a los sanos los ha dejado en paz. Eso, en un médico, vale mucho.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Hay que mirar más de un aparato. Cinco enfermedades, cada una con su sello. Y lo que sabes hacer a ojo se puede escribir en cinco líneas.
>
> Un médico que acierta setenta y dos de setenta y dos. ¿Te fías de él? Yo tampoco. En la Parte 7 le he traído un paciente que no conoce.

---

## Parte 6 · Curar

Un diagnóstico sin tratamiento sirve de poco. Los ajustes de una red sana son cuatro: `paso=0.005`, `arranque=None`, `normalizar=True` y `cuantos=500`. A cada enferma le han cambiado uno. Se lo devuelves.

*(El «Tu turno 4» es rellenar qué valor hay que poner en cada caso. Es fácil, y está bien que lo sea: lo difícil era saber **cuál** tocar.)*

Todas curadas. De 37 milímetros a 1,4. De 11 a 1,2.

Y fíjate en una cosa que en la vida real es media vida. Cuatro de las cinco curas son **cambiar un número**. Un segundo. La quinta, la de la que memoriza, es **más datos**: mandar al robot a balbucear otra semana. Por eso se descartan antes las baratas. He visto a gente muy lista mandar al robot a balbucear una semana entera, y lo que pasaba es que el paso era corto.

---

## Parte 7 · El sexto paciente

Esto no está en el cuaderno. Me presenté en la consulta con un historial nuevo:

![Un historial en el que el error no baja de 35 milímetros, el tamaño del paso es normal y no hay ninguna neurona muda](imagenes/P3.11_el_sexto_paciente.png)

El error en los nuevos, **38 milímetros**. No sabe absolutamente nada. Y el médico, muy serio, después de mirar sus cinco casillas:

> «Ninguna avería. Está usted sanísima.»

¿Qué le había hecho? Le había **barajado las etiquetas**. A cada postura, el sitio de otra. El paso, perfecto. Las neuronas, habladoras. Las curvas, casi juntas, porque falla igual en los suyos que en los nuevos. Normalizada. Pasa las cinco pruebas. Y no sabe dónde tiene la yema.

Le traje otra. Una que había aprendido con los ángulos en **radianes**, y a la que luego le preguntaban en **grados**. Fallaba 6,7 **metros**. El médico: «memoriza». Le habría recetado una semana más de datos.

Y una tercera con **dos** enfermedades: nacida muda, y además con quince ejemplos. «Neuronas mudas», dijo. Bien. La curo. Vuelve a los dos días: «memoriza». Una tapaba a la otra.

No es que el médico sea malo. Es que conoce cinco enfermedades. Es el detective de los tres sospechosos, el de P3.9. Un «no tiene nada de lo que yo conozco» **no es** un «está sana».

¿Y cómo lo cazarías tú? Con la pregunta más tonta de todas, que no está entre las cinco: *¿falla menos que decir siempre la media?* 38 contra 36. No. Entonces no está sana, digan lo que digan los aparatos. El rival tonto de P3.5. Tráetelo siempre a la consulta.

---

## Parte 8 · ¿Dónde creen que está su yema?

Todas estas redes contestan. Siempre, y sin dudar. Les preguntamos a las seis dónde estará la yema del índice, en tres posturas: abierto, a medias y cerrado.

![Tres fotos de la mano con marcas de colores. La cruz blanca de la sana está siempre sobre la yema. La muda y la del paso corto señalan casi el mismo sitio en las tres](imagenes/P3.11_donde_creen_que_esta.png)

La cruz blanca es la sana. Clavada en las tres. Mira ahora la rosa, la muda, y la amarilla, la del paso corto. **Señalan casi el mismo sitio en las tres fotos.** El dedo se ha cerrado entero, y ellas ahí siguen, señalando al aire. Han aprendido, como mucho, la respuesta de siempre.

---

## Parte 9 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?**

La muda no percibe **nada**. Ninguna orden llega a la salida. *Prueba 1*: le cambias la orden doscientas veces, y su respuesta no varía ni un milímetro. La yema, de verdad, se mueve 41.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

La que memoriza cree que el mundo son sus quince ejemplos. La que da saltos cree cada vez una cosa. La muda, que su yema está siempre en el mismo sitio.

**3. ¿Cómo decide?**

Todas contestan con el mismo aplomo. **Una red no sabe que está enferma.** Y si la conectas a un motor, el motor obedece.

**4. ¿Qué ha cambiado dentro al aprender?**

En la muda y en la del paso corto, casi nada. Por eso el tamaño del paso es tan buen termómetro. *Prueba 2*: ¿se cura la muda si la dejamos más rato? Doscientas épocas. Falla 36,2, y sigue con el 100 % de mudas. **Esperar no cura.** Sin culpa que le llegue, no hay nada que la mueva.

**5. ¿Qué ayuda necesita ahora?**

Un médico. Que eres tú. Y desde hoy, tu función.

---

## Parte 10 · Dónde está hoy el aprendizaje

Has aprendido a mirar un aprendizaje **desde fuera** y decir si va bien. Vale para una red de 515 mandos y para una de mil millones. Las gráficas son las mismas.

**¿Y un bebé?** También en él importa el tamaño del paso. Si una cosa es demasiado fácil, se aburre y no aprende. Si es demasiado difícil, tampoco. Y los padres ajustan la dificultad sin saber que lo hacen: primero le acercan el juguete, y luego un poquito más lejos.

**Dónde falla la comparación.** Un bebé que no progresa casi nunca tiene «un número mal puesto». Y además **se queja**: llora, se aburre, busca otra cosa. La red sigue entrenando toda la noche sin decir ni pío.

---

## Parte 11 · El hito

**Identificar la avería de 5 entrenamientos mirando solo sus gráficas.** Tu diagnóstico a ojo tiene que estar completo. Y tu médico automático pasa consulta a **doce pacientes nuevos**, con otras semillas y otra gravedad. Dos son redes sanas. Tiene que acertar, por lo menos, once.

Sale doce de doce. Y con él, se acaba la etapa.

| Línea | Cómo leerla |
|---|---|
| `h["suyos"][0]` y `[-1]` | El primero y el último de la lista |
| `{**ajustes, **cura}` | Junta dos diccionarios. Si coinciden en algo, manda el segundo. La cura, encima de la enfermedad |
| `lambda **ajustes: …` | Una función que acepta cualquier ajuste por su nombre y lo pasa tal cual |
| `4e-6` | 0,000004 |

---

## Parte 12 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P3.5.

| Orden | Qué hace |
|---|---|
| `entrenar_apuntando(…)` | El `entrenar` de P3.5, con ajustes que se pueden estropear, y un historial de cuatro medidas |
| `paciente(averia, azar)` | Elige los ajustes de una avería, con una gravedad al azar |
| `historia_clinica(…)` | Dibuja las gráficas de varios entrenamientos |

---

## Parte 13 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El médico dice «memoriza» a la sana | Has comparado con `suyos` y `nuevos` al revés, o sin el triple |
| Dice «paso corto» a la muda | Las mudas se miran antes: el orden de los `if` importa |
| Una red tuya no se parece a ninguno de los cinco | Pasa. Prueba a entrenarla con **diez** ejemplos: si no logra ni memorizarlos, hay un error en el código |
| Todo son `nan` | Paso larguísimo. Divídelo entre diez, y otra vez |

---

## Parte 14 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Paso, *learning rate* | Cuánto se mueven los mandos en cada corrección |
| Neurona muda o muerta, *dead ReLU* | La que no habla en ningún ejemplo, y ya no puede aprender |
| Ajustes, *hiperparámetros* | Los números que eliges tú, y que la red no aprende |
| Historial | Las medidas de un entrenamiento, época a época |

`diagnosticar` se viene contigo a cada red que entrenes desde aquí. Mirar algo más que el error vuelve en el 5.10, con un robot que hace **trampas**. Las mudas, en la etapa 9, con redes profundas. Y conocer la cara de lo sano, en la etapa 13, con motores en vez de neuronas.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller e instrumentos | Recuadro y Partes 1 y 2 |
| 3. Cinco pacientes | Parte 3 |
| 4. El médico automático | Partes 4 y 5 |
| 5. Curar | Parte 6 |
| 6. ¿Dónde creen que está su yema? | Parte 8 |
| 7. La mente del robot | Parte 9 |
| 8. Dónde está el aprendizaje | Parte 10 |
| 9. Hito 3.11 | Parte 11 |
| 10 a 12. Por dentro, problemas y palabras | Partes 12, 13 y 14 |

Hora y media, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un ficus mustio, y una vecina que, antes de decir nada, mete el dedo en la tierra.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** El ficus se salvó. Lleva doce años en el recibidor, y ahora lo riega tu abuela. En la carta de C3.11, la última de la etapa, verás **por qué** pasa cada una de estas cosas: por qué una muda no resucita, cómo se elige el paso sin adivinar, y qué le ocurre a un recado que pasa por veinte bocas. Si hoy algo se te atasca, serán las dos planas, la muda y la del paso corto. Tápalas con la mano y mira solo el tamaño del paso y las mudas. Una de las dos está hablando.
