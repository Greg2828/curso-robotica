# Carta del cuaderno P7.7

## Dieciocho años de copiloto

*Para leer antes de abrir `P7.7_la_maestra_y_la_alumna.ipynb`. Va después de la carta de C7.6.*

---

Querido nieto:

Tu madre llevaba toda la vida de copiloto. Sabía cuándo se mete segunda. Sabía mirar el espejo antes de adelantar. Me corregía: «Papá, que vas a ochenta».

El día que cumplió dieciocho la llevé al camino de la era, me bajé, di la vuelta y le puse las llaves en la mano.

Arrancó de maravilla. A los diez metros, el coche se fue un pelín a la derecha. Un pelín. Ella lo vio, y no hizo nada. Se fue un poco más.

—¿Y ahora **qué hago**? —gritó.

Acabamos en el trigo.

Dieciocho años mirándome conducir. Y nunca me había visto **corregir**. Es que a mí no se me iba.

La tarde siguiente no toqué el volante. Me senté a su lado, con las manos en las rodillas. «Un poco a la izquierda. Ya. Suelta.» Se salió seis veces. Yo, cada vez, lo mismo: qué habría hecho yo **ahí**.

A la tercera tarde me trajo a casa.

Hoy, una mano que lo sabe todo enseña a otra que solo ve y toca. Y va a pasar exactamente esto. Trigo incluido.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P7.2:** la mano aprendió una postura para 30 milímetros, otra para 50 y otra para 70. Para uno de 40 mezcla las dos de al lado.
>
> **De P3.8:** una red convolucional es buena leyendo imágenes. Busca formas por zonas.
>
> **De P7.6:** las respuestas de las lecciones las puede poner la propia mano, sin que nadie las escriba.
>
> **De P6.8:** para saber qué hace un sentido, se lo tapas.

---

## Parte 1 · El muro

La mano coge cilindros muy bien. Pero siempre le hemos **chivado** algo. Dónde está. Cuánto mide.

En una fábrica no le chiva nadie nada. Tiene que apañarse con lo que ve y lo que toca.

¿Que aprenda desde cero, mirando? Se puede. Son días de ordenador.

> **¿Quién le enseña a una mano que solo ve?**

Otra que lo sabe todo.

Vive en el simulador, y ahí se puede hacer trampa. Es la **maestra**. La **alumna** tiene un ojo y cuatro yemas, y aprende copiándola. Es lo que hacen casi todas las manos robóticas que has visto en vídeos.

---

## Parte 2 · La maestra

La maestra sabe dónde está el cilindro, al milímetro, y lo que mide. Un viaje son 24 miradas, una cada 12 centésimas. En cada una da **cinco órdenes**:

1. Cuánto avanzar.
2. Cuánto ir de lado.
3. Qué tamaño espera.
4. Si cerrar ya.
5. Si subir.

Para acercarse mira cuánto le **falta**. Si falta mucho no va de un salto. Como mucho, 20 milímetros por mirada, adelante o atrás.

Le faltan 70 milímetros: 20. Le faltan 5: 5. Se ha pasado 33: −20.

*(El «Tu turno 1»: `np.clip(falta, -20, 20)`. Y esos tres son los del corrector.)*

Sabiéndolo todo no falla **ni una**. Y si a mitad de camino alguien le mueve el cilindro hasta 7 centímetros, casi siempre rectifica: 91 de cada 100.

Hay una línea suya que parece una tontería. Cierra la mano cuando está a menos de **8 milímetros**. ¿Por qué no a menos de 1, si lo sabe todo?

No te lo digo aún. Pero apúntalo.

---

## Parte 3 · La alumna copia

### 3.1 · Lo que ve ella

La alumna no sabe dónde está nada. Le llega una foto de distancias, pequeñita, de 64 por 48. Y lo que notan sus cuatro yemas. Con eso tiene que dar las **mismas** cinco órdenes.

![Cinco fotos de distancias de un viaje. Una mancha borrosa se va acercando hasta que los dedos la tapan](imagenes/P7.7_todo_lo_que_ve.png)

Esa mancha que se acerca es el cilindro. Es **todo** lo que ella tiene.

### 3.2 · Dieciséis viajes de copiloto

Primero, mira. La maestra hace 16 viajes. En cada mirada se apunta qué se veía y qué hizo ella. Luego la red ajusta sus pesos para parecérsele.

¿Cuánto se aparta? El error al cuadrado de siempre. Si dice (1, 0) y la maestra haría (1, 2): los errores son 0 y 2. Al cuadrado, 0 y 4. De media, **2**.

*(El «Tu turno 2»: `((dice - haria) ** 2).mean()`.)*

| Ha mirado | Tranquilo | Si le mueven el cilindro |
|---|---|---|
| 16 viajes | **86** | 53 |
| *La maestra* | *100* | *91* |

Con mirar dieciséis viajes ya coge 86 de cada 100. Con una foto borrosa. Es para quitarse el sombrero.

Pero que nadie toque el cilindro.

---

## Parte 4 · Más de lo mismo

Lo primero que se le ocurre a cualquiera: **que mire más**. Otros 32 viajes. En total, 48.

| Ha mirado | Error al copiar | Tranquilo | Si se lo mueven |
|---|---|---|---|
| 16 viajes | 0,020 | 86 | 53 |
| **48 viajes** | **0,005** | **100** | **69** |

El error ha bajado cuatro veces. Con el cilindro quieto, clava los cien. Cualquiera diría que ha terminado. Que le den el carné.

Y si se lo mueven, 69. Sigue 22 puntos por debajo de la maestra.

No es mala suerte. En el cuaderno lo repitieron con otras tres semillas, y salió 67, 68 y 69.

Es que la maestra va siempre por el camino **bueno**. Otros 32 viajes suyos enseñan otra vez el camino bueno. De cómo se vuelve cuando algo se tuerce, casi nada.

Son mis dieciocho años conduciendo delante de tu madre.

> **Buen sitio para parar.** Copiar mirando enseña el camino bueno, y muy bien. Lo que no enseña es a volver a él.

---

## Parte 5 · El volante, para la alumna

### 5.1 · Las manos en las rodillas

Vamos a cambiar una sola cosa. Conduce **ella**, con lo poco que sabe. La maestra va al lado, y en cada mirada dice: «yo, aquí, habría hecho esto». No toca el volante. Solo lo **apunta**.

La alumna se torcerá. De eso se trata. Así las lecciones caen en los sitios donde ella se mete.

Después estudia con todo. Lo viejo **y** lo nuevo. No se tira nada.

*(El «Tu turno 3»: `np.concatenate([antes, ahora])`. Una lista detrás de otra.)*

Y otra vez. En los libros se llama **DAgger**, y es de 2011.

### 5.2 · Lo que pasó

![Lo que coge la alumna, tranquila y con empujón, según cómo haya aprendido. Con dieciséis viajes mirando, 89 y 50. Con 48 mirando, 100 y 67. Conduciendo dieciséis baja a 53 y 47. Conduciendo treinta y dos, 100 y 88. La maestra, 100 y 91](imagenes/P7.7_el_volante.png)

(Las barras son de mi ordenador. En el tuyo bailarán un par de puntos.)

En el cuaderno, de 69 a **88** cuando le mueven el cilindro. Con los **mismos** 48 viajes: 16 mirando y 32 conduciendo.

Y fíjate en que nadie le ha movido el cilindro mientras practicaba. Ni una vez. Eso se quedaba para el examen. Ha aprendido a rectificar porque se ha torcido ella sola.

El cuaderno cuenta dos sorpresas:

**La primera ronda la empeora.** De 86 baja a 52. Le caen encima lecciones de sitios nuevos, y todavía son pocas para ponerlas de acuerdo con las viejas. Si te paras ahí, dices que el invento no sirve. Tu madre, la segunda tarde, conducía peor que la primera.

**Los 8 milímetros.** Aquí está lo que tenías apuntado. Al principio, la maestra cerraba a menos de **3**. Y la alumna no cogía **ninguno**. Su foto no distingue 3 milímetros de 7. Ante la misma imagen, unas veces le decían «cierra» y otras «no cierres». Se quedaba en medio. Y en medio no se cierra nunca.

> La maestra tiene que mandar cosas que la alumna pueda **ver**.

### 5.3 · Lo que probé yo

Una alumna sola puede haber tenido suerte. Eduqué a tres más, desde cero, cada una con sus viajes. Esto es lo que cogen cuando les **mueven** el cilindro, de cada 100:

| | 16 mirando | Una ronda conduciendo | Dos rondas | 48 mirando |
|---|---|---|---|---|
| La de antes | 50 | 47 | **88** | 67 |
| Otra | 42 | 48 | **92** | 72 |
| Otra | 44 | **0** | **88** | 70 |
| Otra | 44 | **79** | **83** | 70 |

La última columna y la anterior tienen los mismos viajes. Cuatro de cuatro, gana conducir. No fue suerte.

Y lo de la primera ronda es de verdad. No siempre empeora: una pegó un estirón. Pero otra se quedó en **cero**. No cogía ni uno, ni quieto. La misma que, una tarde después, cogía 88. Si llego a pararme ahí, la tiro a la basura.

**¿Y si conduce más rondas?** Le di dos más. 88, 86, 86. No sube. Ha llegado a donde llega su maestra, que hace 91. Una alumna que solo copia no pasa de quien le enseña.

**¿Y lo de los 3 milímetros?** Le puse a la maestra el listón antiguo. Ella coge lo mismo, 91. La alumna, tras las dos rondas, se queda en 59, en vez de 88. Y con el cilindro **quieto** no pasa de 71, en vez de 100. En el cuaderno fue peor todavía, que no cogía ninguno. Misma maestra, igual de buena. Pero manda por algo que la alumna no ve.

¿Y si le movemos el cilindro a la **maestra**, mientras la alumna mira? También funciona. El cuaderno dice que de 88 a 93. Pero para eso tienes que haber pensado **tú** en esa avería. Cuando conduce ella encuentra sus propios líos. También los que a ti no se te ocurren.

---

## Parte 6 · Lo que ve la mano, y lo que toca

Tiene dos sentidos. ¿Para qué usa cada uno? Se los tapamos, de uno en uno:

| | Coge | Cierra la mano | Sube el brazo |
|---|---|---|---|
| Con los dos | 100 | 100 | 100 |
| Con el **ojo** tapado | 0 | **0** | 0 |
| Con la **piel** dormida | 0 | 100 | **0** |

Las dos veces, cero. Pero mira **dónde** se para.

Con el ojo tapado no cierra ni una vez. No sabe si ha llegado.

Con la piel dormida llega, cierra las cien, y no sube **nunca**. Se queda ahí, con el cilindro en la mano, esperando a notar que lo tiene.

El ojo la **lleva**. La piel le da **permiso**. Nadie se lo ha explicado así. Estaba en las órdenes de la maestra, y lo ha copiado.

---

## Parte 7 · La mente del robot

### 7.1 · ¿Sabe cuánto mide?

La maestra tiene un número que dice «mide 45 milímetros». La alumna no. Tiene una foto. Pero su tercera orden es el **tamaño que espera**. ¿Lo sabe de verdad? ¿Y desde cuándo?

![Lo que falla la alumna al decir el tamaño, mirada a mirada. Empieza por encima de dos milímetros, baja a menos de uno, sube a mitad del viaje y vuelve a bajar](imagenes/P7.7_cuando_lo_sabe.png)

Lo sabe. Y nadie se lo ha dado como dato. En la primera mirada, con el cilindro lejos, falla 2,3 milímetros. En la sexta, menos de 1.

Y hacia la mirada 12 pasa algo raro. **Empeora**. Es que los dedos empiezan a cerrarse, y le tapan el cilindro. No le hace daño, porque el tamaño ya lo decidió antes, con la mano abierta.

### 7.2 · Una sospecha

Al final vuelve a acertar. Con el cilindro **tapado**. ¿Cómo?

La primera versión del cuaderno tenía una sospecha: que lo lee en la postura de sus propios **dedos**. Cuanto más gordo es lo que agarras, más abiertos se quedan. Y decía: «es una sospecha, no lo hemos comprobado. ¿Se te ocurre cómo?».

Se me ocurrió una manera. (Lo que salió ya lo cuenta el cuaderno, en corto. Aquí va despacio.) Le hice **desaparecer** el cilindro de la mano, con los dedos quietos, tal como estaban. Y le volví a preguntar cuánto mide.

![Tres gráficas de lo que cree la alumna según lo que mide el cilindro. Como siempre, los puntos van por la diagonal. Con los dedos de otra mano, siguen casi en la diagonal. Sin cilindro, y con sus dedos quietos, se quedan todos hacia treinta](imagenes/P7.7_la_sospecha.png)

Si lo leyera en los dedos, tendría que darle igual. Y mira la de la derecha. No acierta **nada**. Dice 30 para todos. Falla casi 19 milímetros. Diciendo siempre 50, sin pensar, fallaría 12.

No me fié, porque una mano cerrada sobre la nada es una cosa muy rara, y no la ha visto nunca. Así que hice otra. Le dejé **su** cilindro, y le puse los dedos en la postura de **otra** mano, que agarraba uno de otro tamaño. Los dedos dicen una cosa, y el cilindro, otra. ¿A quién hace caso?

Al **cilindro**. Falla 3,5 milímetros respecto a lo que tiene, y 12 respecto a lo que dicen los dedos.

Así que la sospecha no se cumple. Al menos, en mi alumna. Con la mano cerrada sigue mirando el cilindro, por las **rendijas**. Asoma un trozo por arriba. A mí tampoco se me habría ocurrido.

Y fíjate en que la idea era buena. Tan buena que cualquiera la habría dado por cierta. Menos mal que al lado ponía «no lo hemos comprobado». Es de las frases más honradas que se pueden escribir. Y mira para qué sirvió: para que alguien fuera a mirar.

### 7.3 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Lo que haría la maestra, con lo que ella ve |
| ¿Qué cree que pasará? | Nada. Hace lo que toca ahora |
| ¿De qué duda? | No lo dice. Cuando le tapas el ojo, manda órdenes igual |
| ¿Qué mira? | El cilindro. También cuando se lo tapan los dedos, por las rendijas |
| ¿Dónde lo tiene guardado? | En unos cien mil pesos |

---

## Parte 8 · Dónde está hoy el aprendizaje

En dos sitios.

En la **maestra**, lo que aprendió **probando** en P7.2. Tres posturas, después de 1.728 intentos. En la **alumna**, unos cien mil pesos que han aprendido **copiando**.

La parte lenta se hizo sin mirar. La que mira apenas necesitó 48 viajes. Por eso todo esto cabe en una Raspberry. En la carta de C7.7 está la factura.

**¿Y una persona?** Ya te la he contado. Puedes pasarte un año de copiloto y no saber conducir. Aprendes de **tus** errores, con alguien al lado que sabe qué hacer con ellos.

**Dónde falla la comparación.** Un profesor se cansa, y corrige una vez por minuto. Esta maestra corrige en **cada** mirada, y no se enfada. (Yo tampoco me enfadé. Pregúntale a tu madre.)

---

## Parte 9 · El hito

**Pierde menos de 10 puntos respecto a la maestra.** Con 100 cilindros nuevos. Y otra vez, con 100 a los que alguien da un empujón.

Los puntos que pierde son 100 por la diferencia. Si la maestra saca 0,75 y la alumna 0,5: 100 · 0,25 = **25**.

*(El «Tu turno 4»: `100 * (nota_maestra - nota_alumna)`. Si sale negativo, la alumna ha ganado. Con cien viajes, dos o tres puntos son suerte.)*

| | La maestra | La alumna | Pierde |
|---|---|---|---|
| Tranquilo | 100 | 100 | 0 |
| Le mueven el cilindro | 93 | 91 | **2** |

| Línea | Cómo leerla |
|---|---|
| `viajar(alumna, 16, 773, corrige=maestra)` | **Conduce** la alumna. La maestra solo apunta lo que habría hecho |
| `* ~llega` | La `~` da la vuelta al sí y al no. Si ya ha llegado, no avanza |
| `lecciones_7[2].reshape(MIRADAS, 48, 5)` | Ordena las órdenes: por mirada, por viaje y por orden |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `lo_que_ve(mesas, azar)` | Una foto de distancias de 64 × 48 por mesa |
| `viajar(conduce, cuantos, semilla, …)` | Hace los viajes, de 24 miradas. Devuelve quién lo ha cogido, las lecciones y las mesas |
| `Alumna()` | La red: un ojo, una piel y cinco órdenes |

| Qué ves | Qué pasa |
|---|---|
| La maestra no llega nunca | En `cuanto_avanza` los topes son −20 **y** 20 |
| La alumna no cierra la mano en ningún viaje | Ha visto pocos finales. Sube los viajes mirando de 16 a 24 |
| El hito se queda a uno o dos puntos | Una ronda más. Cambia `[1, 2]` por `[1, 2, 3]` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Maestra y alumna, *teacher-student* | Aprender primero haciendo trampa, y copiar después sin ella |
| Destilar | Pasar lo que sabe una red a otra |
| Información privilegiada | Lo que solo se sabe en un simulador |

La pareja vuelve en las etapas 9 y 11, con tareas largas. Que conduzca la alumna, en 10.3. Allí la maestra serás **tú**. Y examinar el viaje entero, y no el error al copiar… eso, siempre.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La maestra | Partes 1 y 2 |
| 3. La alumna copia | Parte 3 |
| 4. Más de lo mismo | Parte 4 |
| 5. El volante, para la alumna | Parte 5 |
| 6. Lo que ve la mano, y lo que toca | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 7.7 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un coche en mitad del trigo. Al volante, tu madre. Y yo, a su lado, con las manos en las rodillas.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** El dueño del trigo era el padre de los Pardal. Le pagamos la siega. «¿Ha aprendido la chica?», me preguntó. «A la segunda», le dije. «Pues barato». Si hoy algo se te resiste, será eso de que mirar más no basta. En la carta de C7.7 lo verás con mis pies en la nieve. No hay ni una red.
