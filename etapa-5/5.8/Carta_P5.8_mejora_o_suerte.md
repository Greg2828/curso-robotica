# Carta del cuaderno P5.8

## El saco de abono

*Para leer antes de abrir `P5.8_mejora_o_suerte.ipynb`. Va después de la carta de C5.7.*

---

Querido nieto:

Un viajante le vendió a mi padre un saco de abono. Carísimo. Traía un dibujo de un tomate del tamaño de una calabaza.

Mi padre no era tonto, y no lo echó en toda la huerta. Lo echó en **una** mata. A la de al lado, nada. Y esperó. En agosto, la del abono tenía unos tomates como puños. La otra, unos tomates que daba pena.

«¡Pues funciona!», dije yo.

Mi abuelo, que estaba sentado a la sombra, no levantó la vista de la navaja. «Funciona **esa mata**», dijo.

Tardé años en entender lo que había dicho aquel hombre, que no había ido a la escuela. Aquella mata pudo salir de una **semilla** mejor. O tener más sombra, o un topo menos. ¿Cómo sabes que fue el abono? No lo sabes. Has comparado dos matas.

¿Te suena la palabra *semilla*? Pues hoy viene al pelo. Porque cada mano que entrenas nace de una, y en P5.6 dejamos una pregunta en el aire: quitamos la red que opina, y la receta entera ganaba en tres semillas de cuatro. ¿Eso prueba algo? ¿O es como ganar tres de cuatro veces a cara o cruz?

Es la pregunta más importante de este oficio, y la que más gente se salta. Hoy la contestas bien.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 6.

> **Lo que necesitas de antes**
>
> **De P2.5:** una semilla fija el azar. Con la misma, sale exactamente lo mismo.
>
> **De P5.6:** quitar piezas para saber cuál importa. Y el tope de PPO, que era 0,2.
>
> **De P0.4:** un diccionario se guarda en un archivo con `json.dump`.

---

## Parte 1 · La receta

### 1.1 · Todo por escrito

Un entrenamiento es como un guiso: sale según lo que echas. Y si quieres repetirlo, más vale que lo tengas apuntado. **Todo**, en un diccionario, sin ningún número escondido por el código:

```text
tandas 25      cuánto practica: 25 × 32 = 800 intentos
vueltas 10     cuántas veces exprime cada tanda
tope 0,2       cuánto se deja cambiar de una vez
opina sí       ¿hay un Julián en el banco?
```

¿Por qué 25 tandas, y no las 150 de P5.6? A propósito. Con 800 intentos la mano se queda **a medio aprender**. Cuando todas aciertan casi siempre, no se ve cuál aprende mejor. Las tomateras se comparan en junio, no en septiembre.

### 1.2 · Un solo cambio

Tenemos dos ideas:

- **Quitar la que opina.** Una red menos. ¿Se nota?
- **Aflojar el tope**, de 0,2 a 0,3. Dejarla cambiar un poco más deprisa. ¿Aprende antes, o se estropea?

*(El «Tu turno 1» es escribir esas dos recetas. `{**NORMAL, "vueltas": 5}` quiere decir «copia todo lo de NORMAL, y cambia las vueltas a 5».)*

**Un solo cambio** en cada una. ¿Por qué? Porque si cambias dos cosas y mejora, no sabes cuál ha sido. Y peor: si una ayuda y la otra estorba, no notarás nada, y tirarás a la basura una buena idea.

> **¿Cómo se sabe si una receta es mejor, cuando ni la misma receta sale dos veces igual?**

---

## Parte 2 · Una prueba no es una prueba

Haz lo que hace todo el mundo con prisa. Una mano con cada receta. Y luego, otra vez, con otra semilla:

| | Receta normal | Sin la que opina | Conclusión |
|---|---|---|---|
| Semilla 1 | 93 | 77 | ¡La que opina es imprescindible! |
| Semilla 2 | 37 | 49 | ¡La que opina estorba! |

(Aciertos de 200.) Las mismas dos recetas. Dos conclusiones contrarias. Si te hubieras parado en la primera, ahora mismo se lo estarías contando a todo el mundo.

Y nadie ha hecho nada mal. Es que **la semilla pesa más que la receta**. Con qué mandos nace la red, y qué cubos le tocan al principio. Una prueba sola mide las dos cosas juntas, y no hay manera de separarlas.

*Funciona esa mata.*

---

## Parte 3 · Ocho matas de cada

La solución la sabe cualquier hortelano: **repetir**. Ocho semillas con cada receta. Y las ocho se cuentan **todas**. También las que salen mal.

![Tres filas de puntos. La normal va de 37 a 93, con media 63. Sin la que opina, de 13 a 93, con media 60. Con el tope flojo, de 63 a 124, con media 100](imagenes/P5.8_ocho_de_cada.png)

Mira primero lo **anchas** que son las filas. Dentro de la misma fila, la receta es exactamente la misma. Y una mano acierta más del doble que otra. En la fila de en medio hay una que saca 13, y otra que saca 93.

Ahora, las rayas, que son las medias. Las dos primeras casi coinciden. La tercera va por delante.

¿Hemos acabado? No. Porque las rayas **también tiemblan**. Con otras ocho semillas estarían en otro sitio. ¿En cuál? ¿Un poco más allá? ¿Mucho más allá?

---

## Parte 4 · La bolsa con devolución

### 4.1 · Mil estudios sin hacer ninguno

Lo ideal sería repetir el estudio entero mil veces, y ver cuánto baila la diferencia. Son 16.000 entrenamientos. Casi un día entero. No.

Hay un truco que parece trampa. Vamos despacio, porque el truco es buenísimo.

Mete ocho bolas en una bolsa, cada una con los aciertos de una mano: 93, 37, 42, 63, 76, 71, 44 y 78. Esas ocho son **todo lo que sabes** de la receta. Y ahora:

1. Saca una bola. Apúntala. Y **devuélvela a la bolsa**.
2. Otra. Hasta tener ocho apuntadas. Alguna habrá salido dos veces, y alguna, ninguna.
3. Haz la media. Es la media de «otro estudio que podría haber salido».

Repítelo cinco mil veces, que con números es un suspiro. Y mira cuánto tiembla.

*(El «Tu turno 2» es un estudio inventado. `AZAR.choice(datos, len(datos))` saca y devuelve, tantas veces como datos haya. Y luego, la media.)*

### 4.2 · ¿Y no es trampa?

Es lo que pensé yo. ¿Cómo voy a saber más, sacando bolas de una bolsa que ya conozco?

No sabes **más**. El truco no crea información. Lo que hace es enseñarte la duda que ya había dentro de tus ocho números, y que no veías. Si las ocho bolas fueran casi iguales, dirías «da igual cuáles salgan», y la media no se movería. Como van de 37 a 93, según las que saques cambia mucho. Esa es la noticia.

¿Y por qué devolverla? Prueba a no devolverlas. Sacas las ocho, siempre las mismas ocho, y la media es siempre la misma. No aprendes nada.

A esto se lo llama **remuestrear**. En los libros, *bootstrap*, que son los cordones de las botas. Levantarse uno mismo del suelo, tirando de los cordones.

---

## Parte 5 · El margen

Con la diferencia entre dos recetas se hace lo mismo. Un estudio inventado de cada una, y se restan. Cinco mil veces. Luego se ponen en fila las cinco mil diferencias, se tiran las más raras de cada punta, dos y media de cada cien por abajo y otras tantas por arriba, y queda el tramo donde caen **95 de cada 100**.

Ese tramo es el **intervalo de confianza**.

*(El «Tu turno 3» es una llamada a `np.percentile`, que hace justo eso: le das la lista y las dos puntas, 2,5 y 97,5, y te devuelve los dos extremos.)*

![Dos montones de diferencias. A la izquierda, quitar la que opina: el cero cae en medio del montón. A la derecha, aflojar el tope: el montón entero queda a la derecha del cero](imagenes/P5.8_dos_margenes.png)

La raya blanca es el **cero**: no cambia nada. La franja clara es el margen.

| | Diferencia | Entre… y… |
|---|---|---|
| Quitar la que opina | −3 | **−28** y **19** |
| Aflojar el tope | +37 | **16** y **58** |

A la izquierda, el cero está **dentro**. Quitar a Julián puede costarte 28 aciertos, o darte 19, o nada. A la derecha, el cero está **fuera**. Aflojar el tope ayuda. No sabes exactamente cuánto, pero sabes entre qué y qué.

---

## Parte 6 · Tres respuestas, no dos

### 6.1 · La que más cuesta decir

¿Es mejor? Sí. No. Y hay una tercera, que es la que más cuesta decir en voz alta: **no se sabe**.

| Margen | Veredicto |
|---|---|
| de 5 a 30 | Entero por encima de cero: **mejor** |
| de −30 a −5 | Entero por debajo: **peor** |
| de −10 a 12 | El cero dentro: **no se sabe** |

*(El «Tu turno 4» son las dos condiciones. Piensa cuál de los dos extremos tienes que mirar en cada una. Para decir «mejor», hasta el peor de los casos tiene que ser bueno.)*

Ahí tienes la respuesta a la pregunta de P5.6. Con ocho semillas y 800 intentos, **no se sabe** si la que opina sirve de algo aquí. Y eso **no** es lo mismo que «no sirve». Es como cuando tu abuela busca las gafas en el salón y no están. No quiere decir que no haya gafas.

> **Una mejora es un número con su margen. Si te enseñan una sin margen, pregunta cuántas veces lo han repetido.**

### 6.2 · Otras ocho

El que escribió el cuaderno no se fio, y repitió el estudio con otras ocho semillas, de la 9 a la 16:

| | Semillas 1 a 8 | De la 9 a la 16 | Las dieciséis |
|---|---|---|---|
| Quitar la que opina | de −28 a 20 | de −4 a 36 | de −10 a 22: **no se sabe** |
| Aflojar el tope | de 15 a 57: mejor | de −7 a 48: **no se sabe** | de 10 a 48: **mejor** |

Lee la columna de en medio. Lo que habíamos dado por seguro, con otras ocho **no se habría notado**. Ocho son muchas para la paciencia, y pocas para la verdad.

A mí esa tabla me dejó con ganas. Así que seguí. **Cuarenta y ocho** semillas con cada receta, de ocho en ocho. Y mira lo que habría contado cada persona que hubiera hecho solo **una** de las seis tandas de ocho:

| Tanda de ocho | Aflojar el tope: entre… y… | Habría dicho |
|---|---|---|
| 1.ª | 6 y 44 | mejor |
| 2.ª | −24 y 42 | no se sabe |
| 3.ª | −9 y 42 | no se sabe |
| 4.ª | −8 y 51 | no se sabe |
| 5.ª | −13 y 38 | no se sabe |
| 6.ª | 1 y 48 | mejor |
| **Las 48 juntas** | **7 y 29** | **mejor** |

Seis personas honradas, con el mismo método. Dos dicen que sí, y cuatro, que no se sabe. **Nadie miente, y nadie se equivoca.** Ninguna dice «peor», que habría sido lo grave. Y las cuarenta y ocho juntas lo dejan claro.

¿Y Julián, el que opina? Con cuarenta y ocho, quitarlo cambia el resultado en medio acierto. Entre **−10 y 11**. El cero sigue dentro. Pero el margen se ha estrechado, y ahora ya puedo decirte algo más que «no se sabe»: si aquí sirve de algo, será por menos de diez aciertos de doscientos. En **esta** mesa, casi da igual. (No le digas nada al señor Julián.)

### 6.3 · Un respiro

> **Buen sitio para parar.** Una prueba mide la receta y la semilla, todo junto. Ocho dejan ver la receta. La bolsa te dice cuánta duda te queda. Y cuando el cero está dentro, se dice «no se sabe», y uno se va a dormir tan tranquilo.

---

## Parte 7 · Git: poder volver atrás

### 7.1 · El último de verdad

Todos hemos hecho esto. `informe.txt`. `informe_bueno.txt`. `informe_bueno_final.txt`. `informe_bueno_final_ESTE.txt`. Y tres semanas después nadie sabe cuál era.

**Git** es el programa que lo arregla. Vigila una carpeta. Y cuando tú se lo dices, le hace una **foto**: cómo está cada archivo, qué día, y una frase tuya que dice qué ha cambiado. Guarda todas las fotos, en orden. Puedes compararlas, y puedes volver a cualquiera. A cada foto se la llama ***commit***.

Es el álbum de cuando eras pequeño, que tu madre llevaba al día. Cada foto, con su fecha y su frase por detrás: «Primer diente».

### 7.2 · Dos pasos para una foto

```text
   carpeta  ──►  add: quién sale en la foto  ──►  commit: clic, con una frase
```

¿Por qué dos? Por lo mismo que en una boda. Primero colocas a la gente: «tú, y tú, y la tía Paca». Y luego, clic. Con `add` eliges quién sale. Con `commit`, disparas.

Git no es de Python. Es otro programa. En un cuaderno, las órdenes para otros programas empiezan por `!`:

| Orden | Qué hace |
|---|---|
| `git -C carpeta ...` | «Hazlo en esa carpeta» |
| `init -b main` | Empieza a vigilarla. `main` es el nombre de la línea principal de fotos |
| `config user.name ...` | Quién firma las fotos. Hoy firma la mano, con un correo inventado |
| `add .` | «En la próxima foto salen todos». El punto quiere decir «todo lo de aquí» |
| `commit -m "frase"` | Clic. La frase dice **qué ha cambiado** |
| `log --oneline` | El álbum: una línea por foto. Los siete caracteres raros del principio son la matrícula. `HEAD -> main` quiere decir «estás aquí» |

### 7.3 · Una frase que sirva

*(El «Tu turno 5» es la frase de la segunda foto. Por lo menos cuatro palabras, y sin comillas dobles dentro.)*

«Cambios» no vale. **Todas** las fotos son cambios. Imagina el álbum de tu madre con una sola palabra detrás de cada una: «Niño». «Niño». «Niño». Escribe lo que querrás saber dentro de un año.

### 7.4 · Estropearlo a propósito

Y ahora, lo que hace que valga la pena. El cuaderno coge el archivo de resultados y lo **machaca**. Escribe encima una tontería. Un minuto y medio de entrenamientos, a la basura.

Con `status`, Git te dice que ese archivo ya no es el de la foto: sale una **M**, de *modificado*. Y con `checkout -- resultados.json` lo deja **como en la última foto**. Vuelve.

Lo que no hayas fotografiado, no vuelve. Por eso se hacen muchas fotos pequeñas, y no una grande el domingo.

¿Y GitHub? Es donde guardas el álbum en internet, y donde otros se lo pueden copiar entero. Esta carta te ha llegado por ahí.

---

## Parte 8 · El informe

Una persona que no te conoce tiene que poder leerlo en un minuto, saber qué hiciste, y **repetirlo**. Hacen falta siete cosas:

1. La pregunta.
2. Las recetas.
3. Las semillas.
4. Los resultados. **Todos.**
5. El margen.
6. El veredicto.
7. Con qué versiones de los programas.

El cuaderno lo escribe solo, con tus números. Fíjate en lo que **no** hace. No esconde las manos malas: el 13 está ahí, a la vista. No dice «mucho mejor» sin un número al lado. Y no se calla que una de las dos ideas no se sabe si sirve.

---

## Parte 9 · Lo que ve la mano

La misma pregunta honrada, para el ojo. Examinada con el simulador, la mano sabe exactamente dónde está el cubo. Examinada con fotos, no. ¿Se pierde algo al mirar?

Los **mismos** cuarenta cubos, dos veces. Y como son los mismos, se puede restar cubo a cubo:

| | |
|---|---|
| Mirando | 15 de 40 |
| Sabiéndolo | 16 de 40 |
| Mirando, el cubo queda de media… | 0,2 mm más lejos. Entre **−1,0** y **1,3** |

También tiene el cero dentro. ¿Otro «no se sabe»? Sí. Pero mira qué distinto. Este margen es **estrecho**. Si mirar cuesta algo, es cosa de un milímetro. Un margen estrecho alrededor del cero es la manera honrada de decir **«da igual»**. Un margen ancho alrededor del cero es la manera honrada de decir «ni idea».

(Quince de cuarenta es poco, sí. Es una mano a medio aprender.)

Ha salido tan estrecho por restar cubo a cubo. En la carta de C5.8, un zapatero te contará por qué.

---

## Parte 10 · La mente del robot

Tienes ocho manos entrenadas con la misma receta. ¿Han aprendido **lo mismo**?

**1. ¿Qué percibe, y qué se le escapa?**

Las ocho reciben los mismos seis números. Lo que las diferencia no es lo que ven.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

![Cuatro mapas de flechas alrededor del cubo, con la meta arriba a un lado. Las tres primeras semillas mueven el dedo cada una a su manera, una hacia la derecha y otra hacia la izquierda. En el cuarto, la media de las ocho, las flechas casi han desaparecido](imagenes/P5.8_costumbres_contrarias.png)

La misma situación, la misma receta, y costumbres **contrarias**. La primera echa el dedo a la derecha y hacia delante. La tercera, a la izquierda. Y las dos aciertan más o menos lo mismo. Cada una se quedó con lo que le funcionó con sus primeros cubos. (Estas las crié yo. Las tuyas tendrán sus propias manías.)

**3. ¿Cómo decide?**

Aquí viene la sorpresa. Tienes ocho manos. ¿No sería mejor preguntar a las ocho, y hacer la **media**? Ocho ojos ven más que dos.

Pues acierta **22 de 200**. La peor de las ocho, ella sola, acertaba 37.

¿Cómo puede ser? Vas en bici, y delante hay un árbol. Un amigo te grita: «¡Por la izquierda!». Otro: «¡Por la derecha!». Los dos tienen razón. Y la media de los dos buenos consejos es… el **árbol**.

Mira el cuarto dibujo. No hay flechas. Se han **anulado**.

(Yo crié mis propias ocho, y la media sacó 27. Probé otras maneras de mandar entre ocho. Escuchar cada vez a una distinta, a suertes: 29. Elegir a **una** al principio de cada cubo, y hacerle caso hasta el final: 52. No es que ocho cabezas sean malas. Es que hay que acabar el camino con la misma.)

Guárdate esta idea. En la etapa 10, cuando la mano aprenda viendo a varias personas, será **el** problema.

**4. ¿Qué ha cambiado dentro al aprender?**

En cada una, algo distinto. Las semillas 5 y 8 sacan casi la misma nota: 76 y 78. ¿Los mismos cubos? No. Solo coinciden en 48. La nota te dice **cuánto** sabe una red. No te dice **qué**.

**5. ¿Qué ayuda necesita ahora?**

Ella, más práctica. Y tú, una advertencia. Cuando digas «mi red hace esto», di **cuál**. Con otra semilla, a lo mejor hace lo contrario.

---

## Parte 11 · Dónde está hoy el aprendizaje

En las redes, como siempre. Pero hoy ha aprendido alguien más. **Tú**, sobre la receta. Y eso no está en ninguna red. Está en la carpeta del informe: qué se probó, qué salió, y qué no se sabe. Si la borras, dentro de un mes volverás a probar lo mismo. Mi padre volvió a comprar aquel abono. Dos veces.

**¿Y un bebé?** Los que estudian a los bebés tienen este problema multiplicado. Cada bebé es una semilla, no hay dos iguales, y es dificilísimo juntar a muchos. Hace unos años, más de sesenta laboratorios se pusieron de acuerdo para repetir **el mismo** experimento, con más de dos mil bebés. Querían saber si prefieren que les hablen con esa voz cantarina que ponemos todos delante de una cuna. Pues la prefieren. Pero la diferencia salió **bastante más pequeña** que en los estudios publicados antes. Con pocos bebés, lo que se acaba publicando es lo que tuvo suerte.

**Dónde falla la comparación.** A nuestras manos se les puede borrar la memoria y empezar otra vez con la misma semilla. A un bebé, no.

---

## Parte 12 · El hito

**Un informe que otra persona puede repetir.** Son tres exámenes:

**Que tu método no se engañe.** Cien estudios inventados en los que no hay ninguna diferencia: tiene que decir «no se sabe» 80 veces por lo menos. Dice 90. Y cien en los que hay una grande, para que la vea. La ve.

¿Y por qué 90, y no 95, si el margen era del 95? Buen ojo. Con solo ocho bolas en la bolsa, remuestrear se queda un poco corto de prudencia. Lo medí con más estudios: con tres bolas acierta 80 de cada 100. Con ocho, 89. Con dieciséis o más, 94. Una bolsa con tres bolas no sabe lo que no sabe.

**Que la carpeta esté completa**, y todo fotografiado.

**Que otra persona pueda.** El cuaderno se hace pasar por ella. Copia el álbum con `git clone`, lee **solo** lo que hay dentro, vuelve a entrenar dos manos, y le tiene que salir lo mismo. El informe decía 42, y le salen 42. Decía 88, y le salen 88.

Cuando vi ese segundo 42 me emocioné un poco, qué quieres. Alguien que no estaba allí ha hecho lo mismo y le ha salido lo mismo. Eso es la ciencia. Lo demás son matas.

| Línea | Cómo leerla |
|---|---|
| `{**NORMAL, "tope": 0.3}` | Un diccionario nuevo, con todo lo de `NORMAL` y ese cambio |
| `entrenar_varias(receta, semillas)` | Reparte los entrenamientos entre los núcleos. Devuelve los aciertos y las redes |
| `shutil.rmtree(carpeta)` | Borra una carpeta con todo lo que tiene dentro. **Ojo**: no pasa por la papelera |
| `subprocess.run([...], ...).stdout` | Lo mismo que `!`, pero guardando en una variable lo que contesta el programa |
| `", ".join(lista)` | Junta los textos de una lista, con una coma entre cada dos |

---

## Parte 13 · Por dentro: lo nuevo del taller

De consulta. Lo nuevo es el último bloque.

| Orden | Qué hace |
|---|---|
| `entrenar(receta, semilla)` | El `ppo` de P5.6, leyendo cada ajuste de la receta |
| `multiprocessing...Pool(NUCLEOS)` | Un equipo de ayudantes. Cada uno es una copia del programa, con su propio núcleo |
| `starmap(una_mano, tareas)` | Reparte las tareas y recoge las respuestas, en orden |

Los ayudantes no se hablan entre ellos, y cada uno tiene su semilla. Por eso sale lo mismo que entrenando de una en una. Solo que antes.

---

## Parte 14 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| `nothing to commit` | No ha cambiado nada desde la última foto. No es un error |
| `Author identity unknown` | Git no sabe quién firma. Ejecuta la celda del apartado 7 desde el principio |
| `git: command not found` | No está instalado. En la Raspberry y en Colab viene puesto |
| A la otra persona le salen números distintos | Cambiaste algo de `entrenar`, o las semillas, después de guardar. Repite desde el apartado 4 |

---

## Parte 15 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Receta | Todos los ajustes de un entrenamiento, juntos. En los libros, *hiperparámetros* |
| Remuestrear | Inventar otros estudios posibles, sacando datos de los tuyos con devolución. *Bootstrap* |
| Intervalo de confianza | El tramo en el que seguramente está la verdad, visto lo que has medido |
| Estudio de ablación | Quitar piezas de una en una, para saber cuál importa |
| Git, *commit* | El programa que guarda versiones, y cada una de sus fotos |

Las ocho semillas y su margen vuelven en cada comparación que queda de curso. «No se sabe», en el 13.4, el día que tengas que prometerle un número a un cliente. Y Git, en la etapa 14.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y la receta | Recuadro y Parte 1 |
| 3. Una prueba no es una prueba | Parte 2 |
| 4. Ocho manos por receta | Parte 3 |
| 5. ¿Y si lo hubiera repetido todo? | Partes 4 y 5 |
| 6. El veredicto | Parte 6 |
| 7. Git: poder volver atrás | Parte 7 |
| 8. El informe | Parte 8 |
| 9. Lo que ve la mano | Parte 9 |
| 10. La mente del robot | Parte 10 |
| 11. Dónde está el aprendizaje | Parte 11 |
| 12. Hito 5.8 | Parte 12 |
| 13 a 15. Por dentro, problemas y palabras | Partes 13, 14 y 15 |

Dos horas, y cinco «Tu turno». El final del apartado 6 es el sitio para partirlo. Deja Git para otro día sin remordimientos: es otra cosa, y se merece la cabeza fresca.

La imagen para llevarte: dos tomateras, una enorme y una triste. Y mi abuelo, a la sombra, sin levantar la vista: «Funciona esa mata».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** ¿Cuántas matas hacen falta? ¿Por qué ocho? En la carta de C5.8, Cosme el zapatero le pone a cada crío una suela distinta en cada pie, y te cuento los veinte remedios de mi suegra para el hipo. Si hoy algo se te resiste, será la bolsa. Hazla de verdad. Ocho papelitos, un gorro, y tres estudios inventados. Con el tercero ya lo habrás entendido mejor que leyéndome a mí.
