# Carta del cuaderno P4.5

## La escoba que aprendió a bailar

*Para leer antes de abrir `P4.5_un_newton.ipynb`. Va después de la carta de C4.4.*

---

Querido nieto:

Conocí a tu abuela en la verbena de San Juan. La saqué a bailar. Yo había practicado en casa, en la cocina, con una escoba, contando los pasos: uno, dos, tres, media vuelta. Me los sabía perfectos.

A los diez segundos me dijo: «Oye, ¿tú has bailado alguna vez con alguien que no fuera una escoba?».

Tenía razón. Yo sabía **dónde** tenía que estar mi mano en cada momento. Y la ponía ahí. Si ella estaba medio palmo más cerca, le clavaba la mano en la espalda. Si estaba medio palmo más lejos, bailaba yo solo.

«Afloja», me dijo. «No me lleves a los sitios. **Acompáñame.** La mano en la espalda, siempre con la misma fuerza, poquita. Y si yo me muevo, tú te mueves.»

Tardé un verano. Cuando por fin salió, dejé de saber dónde tenía la mano. Solo sabía cuánto apretaba.

Nuestra mano, hasta hoy, baila con una escoba. Todas sus órdenes son de sitio: *ve ahí*. Con eso se rompe una copa. Hoy aprende la otra clase de orden: *aprieta esto*.

La carta se lee en hora y cuarto. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P1.5:** un muelle tira con una fuerza que es su rigidez por lo que falta para la meta.
>
> **De P2.2:** un motor al que le mandas un ángulo se porta como un muelle con un freno.
>
> **De P4.4:** lo justo, y un poco más. Ya sabemos **cuánto** apretar.
>
> **Un newton** es lo que pesa una manzana pequeña. Toda la carta va de eso: una manzana, ni más ni menos.

---

## Parte 1 · El muro

El dedo índice está doblado, con la yema hacia arriba. Encima hay una balda de cristal. Le mandamos subir **5 milímetros**. No puede, porque está la balda. Así que empuja contra ella.

¿Con cuánta fuerza? Depende. Probamos con la balda a cinco alturas distintas, y la orden **siempre la misma**:

| Le faltan para llegar | 1 mm | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|
| Aprieta | 0,95 N | 2,46 | 3,79 | 4,95 | **5,97** |

De una manzana a seis. Con la misma orden. Y yo no he elegido ninguna de las cinco. **Las ha elegido la balda.**

Es mi mano en la espalda de tu abuela. Cuando solo mandas un sitio, la fuerza sale la que sale.

> **¿Cómo se le manda a un dedo una fuerza, si lo único que entiende son sitios?**

---

## Parte 2 · Un dedo es un muelle

### 2.1 · Duro y blando

Mira otra vez esa tabla. No es un desastre: tiene orden. Cuanto más le falta, más empuja, y casi en línea recta. Es la ley del muelle. El dedo, visto desde fuera, **es** un muelle.

Y a un muelle se le puede cambiar el muelle. Se puede bajar la fuerza de los motores, que es un número. Con los motores flojos, la misma prueba sale así:

![Dos rectas que suben. La del dedo duro llega a 6 newtons. La del dedo blando, a 1,5](imagenes/P4.5_la_misma_orden.png)

Lo que distingue a las dos rectas es la **cuesta**: cuántos newtons cuesta cada milímetro. Se llama **rigidez**. Para medirla te bastan dos puntos: lo que ha crecido la fuerza, entre lo que han crecido los milímetros. Si de 1 a 3 newtons hay 4 milímetros:

```text
     (3 − 1) / 4   =   0,5   newtons por milímetro
```

*(El «Tu turno 1» es esa cuenta. Los paréntesis no son un adorno: sin ellos, Python divide antes de restar.)*

El duro: **0,63**. El blando: **0,16**. Cuatro veces menos. No le hemos cambiado una sola pieza. Tú haces lo mismo al tensar o aflojar los músculos. La escoba y el bailarín tienen el mismo brazo.

### 2.2 · Primer intento: a ciegas

Si es un muelle, y sé su rigidez, echo la cuenta. Quiero 1 newton. ¿Cuántos milímetros por encima de la balda se lo mando? Con una rigidez de 0,25, cada milímetro da un cuarto de newton. Hacen falta **4**.

*(El «Tu turno 2» es despejar los milímetros de `fuerza = rigidez × milímetros`.)*

Funciona si sabes **dónde está la balda**. ¿Y si crees que está a 4 milímetros, y está 3 más arriba o 3 más abajo?

| Quiere 1 newton | La balda, 3 mm más arriba | Donde cree | 3 mm más abajo |
|---|---|---|---|
| Dedo **duro** | 0,01 (no llega) | 1,43 | **3,55** |
| Dedo **blando** | 0,68 | 1,15 | 1,53 |

(Que en la columna del medio no salga 1 clavado es porque la recta no era del todo recta.)

Los dos fallan. Pero mira cómo. El duro o no llega, o aprieta el triple y medio. El blando se queda entre 0,7 y 1,5: mal, pero no rompe nada. Y tres milímetros es justo lo que se equivoca el ojo de esta mano.

> **Si no sabes bien dónde está algo, ve blando.** Un error de sitio se convierte en un error de fuerza. Y la rigidez es lo que lo multiplica.

Es lo que haces al buscar a oscuras el interruptor. La mano va floja.

---

## Parte 3 · Corregir con lo que nota

### 3.1 · Un poco más, un poco menos

Ir blando ayuda, pero sigue siendo adivinar. ¿Y por qué adivinar, si tiene tacto?

Cien veces por segundo, la mano puede preguntarse: *¿aprieto menos de lo que quiero? Pues empujo un poco más. ¿Aprieto de más? Pues aflojo.* Se escribe así:

```text
     empuje nuevo   =   empuje de antes   +   ganancia  ×  (quiero − noto)
          11        =         10          +      2      ×  (   1   −  0,5 )
```

Iba por 10 milímetros, quiere 1 newton, nota medio. Le falta medio. Con una **ganancia** de 2, sube un milímetro. La ganancia es *cuánto me muevo por cada newton que me falta*. Lo impulsivo que eres.

*(El «Tu turno 3» es esa línea. El orden de la resta lo es todo. Si pones `noto - quiero`, cuando apriete de más, empujará **más**.)*

Ya no hace falta saber dónde está la balda. Ni lo rígido que es el dedo. Solo notar, y corregir.

### 3.2 · Volantazos

Con la misma ganancia, 1, en los dos dedos:

![A la izquierda, el dedo duro: una mancha naranja que oscila sin parar entre 0,4 y 1,6 newtons. A la derecha, el blando: un pico al principio y luego una línea clavada en 1. En gris, en los dos, una línea lenta](imagenes/P4.5_volantazos.png)

El blando, clavado en la manzana. El duro, una taladradora: una centésima en 0,4, la siguiente en 1,6, la siguiente en 0,4. Cincuenta idas y vueltas por segundo, sin parar nunca.

¿Por qué? Porque en el duro cada milímetro son muchos newtons. Nota que le falta un poco, sube un milímetro… y se ha **pasado**. Baja un milímetro, y se ha pasado para el otro lado. Es quien conduce dando volantazos.

Hay otra solución: bajar la ganancia. Con 0,05 (la línea gris) el duro no tiembla. Pero míralo: tarda más de un segundo en llegar. Y el blando, ni en dos segundos llega.

Fui a buscar el sitio exacto donde empiezan los volantazos, subiendo la ganancia poco a poco:

| | Va bien hasta una ganancia de | Tiembla desde |
|---|---|---|
| Dedo duro | 0,8 | 0,9 |
| Dedo blando | 3 | 3,5 |

El blando aguanta casi **cuatro veces** más. Y es casi cuatro veces menos rígido. Esos dos cuatros no son casualidad. Es la primera pregunta de la carta de C4.5.

> **Blando y atento.** La blandura perdona los errores rápidos. El tacto corrige los lentos.

---

## Parte 4 · Un respiro

> **Buen sitio para parar.** Con una orden de sitio, la fuerza la decide el mundo. Un dedo es un muelle, y se puede ablandar. Blando perdona no saber dónde está la cosa. Y notando y corrigiendo, ya no hace falta saberlo.
>
> Pero todavía le pega un golpe a tu abuela cada vez que se acerca.

---

## Parte 5 · Llegar sin dar un golpe

Mira el pico del dedo blando, a la izquierda del todo. ¿De dónde sale?

Mientras el dedo va por el aire, no nota nada. ¿Y qué entiende? Que le falta **1 newton entero**. Así que acelera. Cada centésima, un milímetro más. Y cuando llega a la balda, va lanzado.

El arreglo es de sentido común. Un **tope**: digas lo que digas, en cada centésima no te muevas más de 0,2 milímetros. Ni para arriba ni para abajo.

| El paso que quería dar | Con el tope en 0,2 |
|---|---|
| 0,05 | 0,05 (cabe) |
| 1 | **0,2** |
| −3 | **−0,2** |

*(El «Tu turno 4» se hace con `np.clip`, que recorta por abajo y por arriba. Va primero el mínimo, y el mínimo es `-tope`. Con el menos.)*

![La línea roja, sin tope, llega pronto y pega un pico de 2,25 newtons. La otra, con tope, llega dos décimas más tarde y no pasa de 1,07](imagenes/P4.5_llegar_sin_golpe.png)

De 2,25 newtons a 1,07. Y cuesta menos de dos décimas de segundo. Cero coma dos milímetros por centésima son dos centímetros por segundo: despacito. Tú haces lo mismo. Tu mano cruza el aire deprisa, y frena justo antes de tocar.

(He probado a pasarme de prudente. Con un tope de 0,05, el golpe es de 1,01. Perfecto. Y tarda casi un segundo en recorrer 4 milímetros. Las dos décimas del cuaderno están muy bien puestas.)

---

## Parte 6 · Bailar

### 6.1 · La fuerza quieta y el sitio moviéndose

Ahora, la prueba de verdad. La balda **sube y baja** 3 milímetros, sin avisar. Y puede ser dura como una mesa, blanda como una esponja, o más blanda aún, como un globo. La mano no sabe cuál le ha tocado.

![A la izquierda, tres líneas de colores casi juntas y casi planas en 1 newton, y una gris que sube y baja mucho. A la derecha, las tres líneas del empuje suben y bajan en olas, cada una a su altura](imagenes/P4.5_la_fuerza_quieta.png)

| | Entre… | y… |
|---|---|---|
| Mesa | 0,92 | 1,08 N |
| Esponja | 0,93 | 1,07 |
| Globo | 0,92 | 1,08 |
| Mesa, **sin corregir** | 0,32 | 1,55 |

Mira las dos gráficas **a la vez**, porque ahí está la carta entera. A la izquierda, la fuerza, casi quieta. A la derecha, el dedo, que no para de moverse.

Con una orden de sitio es justo al revés. El sitio quieto, y la fuerza bailando.

> **No puedes elegir el sitio y la fuerza a la vez, en la misma dirección. Eliges uno, y el otro lo decide el mundo.**

Y fíjate en lo que sube con cada uno. Con la mesa, unos 11 milímetros de media. Con el globo, 22, porque el globo se hunde. Ella no sabe que es un globo. Pero **ha subido lo que hacía falta**.

### 6.2 · Un filtro que estropea

En la carta de P4.2 te dije que filtrar la fuerza volvería aquí. La piel tiembla un poco. ¿Y si, en vez de la última lectura, uso la media de las últimas? Más tranquila, ¿no?

![Con la lectura a pelo, la línea va casi plana en 1. Con la media de 16 lecturas, oscila cada vez más, entre 0,5 y 1,5, y a veces cae a cero](imagenes/P4.5_un_filtro_que_estropea.png)

Con la media de 4 o de 9 lecturas, sale igual que sin nada. Con la de **16**, un desastre: entre 0 y 1,5.

¿Te acuerdas de lo que cuesta una media de 16? Siete centésimas de **retraso**. La mano está corrigiendo con noticias de hace siete centésimas. Ya se ha pasado, y todavía cree que le falta. Hemos quitado un temblor pequeñito, y hemos fabricado uno enorme.

Cuando solo miras, un filtro lento es un estorbo. Cuando **actúas** con lo que miras, es un peligro.

---

## Parte 7 · Lo que ve la mano

### 7.1 · ¿Blando o duro?

Suena a pregunta para el tacto. Pero piénsalo. La mano aprieta con 1 newton. ¿Qué nota la yema? **1 newton.** En la mesa, en la esponja y en el globo. Para eso la hemos entrenado. El tacto solo no lo sabe.

¿Y el ojo? Ve tres baldas de cristal iguales. Tampoco.

Lo saben **entre los dos**. El tacto dice cuánto aprieta **de más**. El ojo dice cuánto **se hunde**.

![Cuatro fotos de la yema bajo la balda, con una marca azul y una raya a rayas de referencia. En la mesa, al apretar más, la marca no se mueve de la raya. En el globo, sube y se separa](imagenes/P4.5_cuanto_se_hunde.png)

La raya blanca no se mueve. Mira el cuadrado azul, que está pintado en la balda. Con la mesa, de 0,3 a 1 newton no se ha movido. Con el globo, ha subido un buen trozo.

La cuenta es una división: los píxeles que ha cedido, entre los newtons de más. Si con 0,5 newtons lo ve en la fila 100, y con 1, en la 96:

```text
     (100 − 96) / (1 − 0,5)   =   4 / 0,5   =   8   píxeles por newton
```

(Es 100 menos 96 y no al revés porque en una foto las filas se cuentan desde arriba. Subir es **bajar** de fila.)

*(El «Tu turno 5» es esa cuenta. Una resta entre otra resta, cada una en su paréntesis.)*

| | Mesa | Esponja | Globo |
|---|---|---|---|
| Blandura, píxeles por newton | 0,7 | 5,6 | 13,6 |

### 7.2 · Algo que no estaba

| | ¿Cuánto aprieto? | ¿Cuánto se hunde? | ¿Es blando? |
|---|---|---|---|
| El **ojo** | No lo ve | Sí | Él solo, no |
| El **tacto** | Sí | No lo nota | Él solo, no |
| **Juntos** | Sí | Sí | **Sí** |

Esto es distinto de todo lo que hemos hecho hasta ahora con dos sentidos. En C4.2, Ana y Blas decían cada uno un número, y al juntarlos salía el mismo número, **mejor**. Aquí ninguno de los dos tenía la respuesta. Ni buena ni mala. Al juntarlos, **aparece**.

«Blando» no es algo que se vea, ni algo que se toque. Es una **relación** entre lo que haces, lo que ves y lo que sientes. Si no haces nada, no existe.

---

## Parte 8 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?**

Percibe cuánto aprieta. Se le escapa si **está tocando algo**. Para ella, no notar nada y no apretar bastante son la misma cosa: un cero.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que siempre hay alguien delante. *Prueba 2*: a los tres segundos, le quitan la balda. ¿Qué hace? Nota cero, luego le falta, luego sube. Y sube, y sube. **31 milímetros**, persiguiendo un fantasma. Es el que sigue bailando solo cuando la otra se ha ido a por un refresco.

**3. ¿Cómo decide?**

Con una sola regla: si falta, más. No tiene ni idea de lo que hay por el camino. *Prueba 3*: la balda sube y baja **cinco veces más deprisa**. Aprieta entre 0 y 2 newtons. Unas veces la aplasta, otras la suelta.

Aquí tuve una sospecha. ¿No será culpa del tope, que no la deja correr? La balda va a 31 milímetros por segundo, y el tope solo le permite 20. Le quité el tope. Salió **peor**: entre 0 y 2,75. No es que le falte permiso para correr. Es que se entera **después**. Correr más hacia un sitio donde ya no hay nadie no arregla nada.

**4. ¿Qué ha cambiado dentro al aprender?**

La clase de orden que entiende. Antes obedecía a un sitio. Ahora, también a una fuerza.

**5. ¿Qué ayuda necesita ahora?**

Desconfiar de su propio sensor. *Prueba 1*: se le suelta el cable, y nota siempre 0. Le falta, le falta, le falta… Acaba apretando con **3 newtons**, y no con más porque hay un tope de seguridad: nunca más de 4 centímetros de empuje.

Esta avería es la **más peligrosa** que puede tener un robot de fuerza. Un robot de sitio con el sensor roto se queda donde estaba. Uno de fuerza con el sensor roto aprieta **sin parar**. Por eso en la industria hay siempre un tope que no depende del sensor. Cuando veas uno, no preguntes si hace falta.

---

## Parte 9 · Dónde está hoy el aprendizaje

Hoy no ha aprendido una red, ni una tabla. Ha aprendido una manera de **estar en contacto** con el mundo sin pelearse con él. Los temas que vienen la dan por hecha.

**¿Y un bebé?** Entre los seis y los diez meses, si le pones delante superficies duras y blandas, no las trata igual. A las duras les da más golpes. A las blandas las aprieta más. Ya ha descubierto que cada cosa **responde** de una manera.

**Dónde falla la comparación.** Tus músculos van por parejas, uno a cada lado del hueso. Si tiran los dos a la vez, el brazo se pone duro sin moverse. Y lo hacen **antes** de tocar, según lo que esperas encontrar. Aquí la rigidez la has elegido tú, y no cambia.

---

## Parte 10 · El hito

**Mantener 1 newton, con un margen de 0,2, durante 5 segundos.** Y encima, moviéndole la balda, a una altura que no sabe, contra las tres cosas, y sin dar golpes al llegar. Y otras tres veces con una fuerza elegida al azar.

| | Quiere | Durante 5 segundos | Al llegar |
|---|---|---|---|
| Mesa | 1,00 N | de 0,92 a 1,09 | 1,08 |
| Esponja | 1,00 | de 0,95 a 1,05 | 1,01 |
| Globo | 1,00 | de 0,94 a 1,06 | 1,02 |
| Mesa | 1,05 | de 0,98 a 1,12 | 1,15 |
| Esponja | 1,32 | de 1,26 a 1,38 | 1,37 |
| Globo | 1,32 | de 1,24 a 1,39 | 1,37 |

Las seis. Con la misma ganancia, el mismo tope y el mismo dedo.

| Línea | Cómo leerla |
|---|---|
| `mueve=lambda t: 0.0` | Una función de un renglón: para cualquier `t`, cero. La balda no se mueve |
| `corregir(...) - empuje` | El paso que quería dar. Se separa para poder ponerle el tope |
| `np.argmax(diario[:, 0] > 0.05)` | La primera centésima en que se cumple |
| `prueba.empujar(5) or prueba.noto()` | `empujar` no devuelve nada, así que se queda con lo que nota después |
| `list(COSAS)[caso % 3]` | Va rotando: mesa, esponja, globo, mesa… |

---

## Parte 11 · Por dentro: lo nuevo del taller

De consulta.

| Orden | Qué hace |
|---|---|
| `preparar(rigidez)` | Mira dónde descansa el dedo con esos motores (uno blando cuelga un poco) y qué giros suben la yema |
| `Prueba(rigidez, cosa, alto, mueve)` | Coloca la balda a esos milímetros de la yema, con la dureza de esa cosa |
| `.empujar(empuje)` | Da la orden, y deja pasar una centésima |
| `.noto()` | Los newtons de la yema, con su temblor |
| `mj_jacGeom` | La tabla de efectos de P3.7, calculada por MuJoCo |

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| La fuerza se dispara | Has puesto `noto - quiero`. Cuando nota de más, empuja más |
| Se queda siempre en 0 | La corrección no se está sumando al empuje de antes |
| El hito falla «al llegar» | El tope no frena. Mira el signo de `-tope` |
| Tiembla | Demasiada ganancia para lo duro que es el dedo |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Rigidez | Los newtons que cuesta cada milímetro |
| Control de posición | Mandar un sitio, y que la fuerza sea la que salga |
| Control de fuerza | Mandar una fuerza, y que el sitio sea el que salga |
| Impedancia | Cómo responde algo cuando lo empujas: como un muelle duro, blando, con más o menos freno |

Apretar con la fuerza elegida vuelve en la etapa 6, con dos dedos y un cubo en medio. Blando y atento, en el 7.3, para posar un objeto sin golpe. Seguir lo que se mueve, en el 9.1: un cajón que manda por dónde ir. Empujar hasta notar, en el 11.3, para encajar una pieza a tientas. Y la blandura, que vive entre el ojo y el tacto, en el 7.8, para reconocer cosas palpando.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller, y la misma orden | Recuadro, Partes 1 y 2 |
| 3. Primer intento: a ciegas | Parte 2 |
| 4. Segundo intento: corregir con lo que nota | Partes 3 y 4 |
| 5. Llegar sin dar un golpe | Parte 5 |
| 6. Contra algo que se mueve | Parte 6 |
| 7. Lo que ve la mano | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 4.5 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11, 12 y 13 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

*(Antes de abrirlo, busca a alguien. Palma contra palma. Que mueva la suya despacio, y tú, a seguirla: ni apretar, ni separarte. Medio minuto. Y luego, cambiad.)*

La imagen para llevarte: una verbena, un chaval tieso como una escoba, y una muchacha que le dice: «No me lleves. Acompáñame».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Te he enseñado que el duro tiembla con una ganancia de 0,9 y el blando con 3,5. En la carta de C4.5 lo vas a **calcular**, con una sola multiplicación. Verás que la cuenta sale mal, y que lo que falta es algo que ya te he dicho hoy de pasada. Si algo se te resiste, será eso de no poder elegir el sitio y la fuerza a la vez. Prueba con una puerta que alguien sujeta por el otro lado. Puedes decidir empujar flojito, y entonces la puerta va donde quiera él. O puedes decidir que quede abierta un palmo, y entonces apretarás lo que haga falta. Las dos, no.
