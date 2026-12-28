# Carta del cuaderno C3.5

## La errata de la página cuarenta y tres

*Para leer antes de abrir `C3.5_memorizar_no_es_aprender.ipynb`. Va después de la carta de P3.5.*

---

Querido nieto:

En mi clase había un chico que se sabía los libros de memoria. No es una manera de hablar. El maestro decía «página veinte», y él la recitaba con sus puntos y sus comas. Sacaba dieces. Los demás lo mirábamos como a un marciano.

Un día vino un inspector y preguntó: «¿Dónde desemboca el Ebro?». Y el chico, muy serio, contestó: «En el Mediterráneo, provincia de **Tarragoma**».

Con eme. Porque el libro tenía una errata en la página cuarenta y tres. Y él se la había aprendido también.

El inspector le preguntó entonces por el Duero, que no venía en el libro. No supo ni empezar.

Hoy vas a ver a una red hacer exactamente eso, con pelos y señales. La de P3.5 salió casi perfecta. Demasiado fácil. En el simulador las medidas no tienen ni un error. En la vida, todas. Así que hoy se las vamos a estropear a propósito.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P3.5:** época, lote y sobreajuste. Y las dos curvas, que hay que mirar siempre juntas.
>
> **De C2.5:** la media de muchas medidas falla menos que una. Para fallar la mitad, cuatro veces más medidas.
>
> **De C3.1:** el que busca en mil sitios siempre encuentra algo.
>
> **De P3.4:** los codos, y que un peso grande es una cuesta empinada.

---

## Parte 1 · Contar pasos

Antes de nada, tres números que salen en todos los artículos: **datos**, **lote** y **épocas**. Ya los usaste. Ahora vas a hacer con ellos una cuenta de tendero.

¿Cuántos pasos dio la red de P3.5? Tenía 500 datos, en lotes de 32. 500 entre 32 son 15,6. Quince puñados enteros y uno a medias. El que va a medias **también cuenta como un paso**. Así que se redondea hacia arriba: 16. Es lo de las cajas de huevos: si te sobran tres, hace falta otra caja. En Python, `np.ceil`, de *ceiling*, techo.

```text
     500 / 32   =  15,6   →   16 pasos por época
     16 × 150 épocas      =   2 400 pasos
```

*(El «Tu turno 1» es esa cuenta, con letras.)*

Y ahora la misma, con los números de las primeras redes que reconocieron objetos en fotos: un millón de fotos, lotes de 256, 90 vueltas.

```text
     1 000 000 / 256   =  3 906,25   →   3 907 pasos por época
     3 907 × 90                      =   351 630 pasos
```

Si tu ordenador da cien pasos por segundo, una hora. Si da **uno**, cuatro días. Esa es toda la razón de las tarjetas gráficas. No hacen nada distinto. Hacen lo mismo, y no te mueres esperando.

---

## Parte 2 · Un maestro que tiembla

### 2.1 · El experimento

El aparato que mide dónde está la yema, ahora, **tiembla**. Cada medida se va unos 6 milímetros en cada dirección, al azar. Una vez hacia delante, otra hacia atrás. Una se pasa poco, otra mucho. Es la campana de C2.5, con 6 de ancho.

¿Y en línea recta, cuánto falla? Tres temblores de 6, uno por dirección. No se suman, porque no tiran todos hacia el mismo lado: van por Pitágoras. Salen, de media, **9,5 milímetros**. El grosor de un dedo. Apúntatelo, que ese número vuelve al final.

Solo hay **100** balbuceos. La red es grande: dos capas de 128 neuronas, 17 539 mandos. Y la dejamos estudiar mucho rato: 400 épocas.

> **Si le das más tiempo a quien estudia, ¿sabrá más?**

### 2.2 · La curva que sube

![El error en los 100 datos usados baja sin parar. El error en posturas nuevas cae muy deprisa, toca fondo hacia la época 12 y luego sube hasta casi 10 milímetros](imagenes/C3.5_la_curva_que_sube.png)

Mira la naranja. (En el cuaderno es roja.) Cae en picado. Toca fondo. Y luego **sube**. Y sigue subiendo mientras la azul, la de los datos que estudia, baja tan contenta.

Cuanto más estudia, peor lo hace.

En el cuaderno verás que al final, en los suyos falla **3,7** milímetros, y en los nuevos, **10,1**. A mí me han salido 1,5 y 9,7. No es un error de nadie. Mira cómo salta la azul al final: según en qué salto te pares, sale un número u otro. Y en cada ordenador los decimales se redondean un pelín distinto, y después de miles de pasos los caminos se separan. La **forma** es la misma siempre. Fíate de la forma.

### 2.3 · Qué se está aprendiendo

Al principio la red aprende lo que tienen en común **todas** las medidas: la forma del dedo. Pero llega un momento en que de eso ya no queda. Y el castigo sigue ahí, pidiendo bajar. ¿Qué puede hacer? Solo una cosa: aprenderse **el temblor** de cada medida, una por una. La errata de la página cuarenta y tres.

Y el temblor no se repite. En una postura nueva habrá otro.

Lo he dibujado con una curva sencilla y dieciséis medidas temblorosas:

![Dieciséis puntos alrededor de una curva suave. A la izquierda la red dibuja una curva parecida a la verdadera. A la derecha pasa casi por todos los puntos, y entre dos de ellos se hunde hasta casi cero](imagenes/C3.5_aprenderse_el_temblor.png)

A la izquierda, a los 60 pasos: no pasa por casi ningún punto, y va por donde debe. A la derecha, a los 6 000: pasa por casi todos. ¿Y entre medias? Mira ese pozo. Dos puntos vecinos, uno temblado hacia arriba y otro hacia abajo. Para tocar los dos se ha tenido que lanzar en picado, y ha tardado en volver. Ahí falla **sesenta milímetros**, en un sitio donde no hay ni un dato que lo diga.

### 2.4 · La prueba

Esto no me lo creo yo solo porque suene bien. Se puede medir. En los 100 balbuceos que ha estudiado, sé lo que dijo el aparato, y sé también la verdad. ¿A cuál de los dos se parece más la red?

| | Lejos de lo que dijo el aparato | Lejos de la verdad |
|---|---|---|
| Parando en la época 12 | 8,2 mm | **4,5 mm** |
| En la época 400 | **1,5 mm** | 9,9 mm |
| El propio aparato | 0 | 9,9 mm |

Léela despacio, que es la tabla más bonita de la carta.

En la época 12, la red **no está de acuerdo con su maestro**. Se aparta de él 8 milímetros. Y hace bien, porque está mucho más cerca de la verdad que él.

En la época 400 se ha rendido. Dice casi lo mismo que el aparato, y falla **exactamente igual que el aparato**. Diecisiete mil mandos y cuatrocientas vueltas para acabar siendo una copia de lo que ya tenías.

---

## Parte 3 · Primer remedio: sacarlo del horno

El más barato de todos. Mira la curva de los nuevos, y quédate con la red del momento en que estaba **más abajo**.

El pan no sale mejor cuanto más tiempo lo dejas. Hay un punto. Antes está crudo, y después es carbón. Se llama *early stopping*, **parar a tiempo**.

En la práctica no hace falta adivinar. Cada pocas épocas se guarda una copia de la red y se apunta la nota. Cuando ves que lleva un rato subiendo, paras, y coges la copia buena.

*(El «Tu turno 2» es encontrar ese momento en una tabla de tres columnas: época, error en los suyos, error en los nuevos. Son dos preguntas, una detrás de otra. ¿En qué **fila** está el menor de la columna 2? Eso lo da `argmin()`. ¿Y qué **época** hay en esa fila? Está en la columna 0. Cuidado, que la fila no es la época: si apuntas cada dos épocas, la fila 5 es la época 12.)*

A mí me salió la época 12, con 5,4 milímetros. Al final eran 9,7. Casi la mitad de error, y en una fracción del tiempo.

Y fíjate en lo que marcaba la azul en ese momento: **8,2**. Al final marcaba 1,5. Mirando solo la azul, nadie habría parado. Habrías pensado que estaba cruda.

---

## Parte 4 · Segundo remedio: pagar por el equipaje

### 4.1 · Pesos que pesan

Vuelve al pozo del dibujo. Para tirarse en picado entre dos puntos hace falta una cuesta tremenda. Y una cuesta tremenda pide pesos **grandes**: es lo que vale el peso, la inclinación.

Pues les ponemos precio.

Cuando viajas en avión y cada kilo se cobra, miras la maleta de otra manera. El abrigo, sí, que hace frío. ¿El tercer par de zapatos? Se queda en casa. No es que esté prohibido. Es que **no compensa**.

$$
\text{castigo total} = \text{fallo medio al cuadrado} + \text{freno} \times \text{suma de los pesos al cuadrado}
$$

La red solo hará grande un peso si lo que gana en fallos vale más que lo que paga. La forma del dedo lo vale: la usan los cien datos. El temblor de una medida suelta, no: es mucha maleta para un solo punto.

A mano. Fallos: 1 y 3. Pesos: 2 y −1. Freno: 0,1.

```text
     fallo medio al cuadrado       (1 + 9) / 2      =   5
     suma de pesos al cuadrado      4 + 1           =   5
     castigo total                  5 + 0,1 × 5     =   5,5
```

Al cuadrado, para que dé igual el signo, y para que cobrar por un peso de 10 sea cien veces más caro que por uno de 1. Molestan los enormes. Los pequeños casi viajan gratis.

*(El «Tu turno 3» es esa cuenta. Ojo, que es fácil liarse: los fallos llevan **media**, y los pesos, **suma**.)*

Se llama *weight decay*, y puedes imaginarlo como un muelle que tira de cada mando hacia cero. Suave, todo el rato. El que tenga un motivo aguanta. El que no, se encoge.

### 4.2 · Cuatro frenos

La misma red, los mismos cien datos que tiemblan, y cuatro frenos:

![Error en posturas nuevas con cuatro frenos. Sin freno sube hasta 10. Con 0,3 sube menos. Con 1 se queda entre 6 y 7. Con 8 está siempre alrededor de 9](imagenes/C3.5_cuatro_frenos.png)

Y he mirado además dentro: cuánto suman los pesos, todos al cuadrado, al acabar. Al nacer sumaban 99.

| Freno | Suma de los pesos al cuadrado | Al final falla |
|---|---|---|
| 0 | 413 | 9,7 mm |
| 0,3 | 239 | 8,0 |
| **1** | **114** | **6,8** |
| 8 | 27 | 9,4 |

Sin freno, los pesos se han multiplicado por cuatro. Todo ese equipaje es temblor.

Con el freno en 1, la curva casi no sube. Puedes dejarla estudiando sin miedo e irte a cenar.

Y con el freno en 8, desastre otra vez, por el otro lado. Cobra tanto que la red **no se atreve a doblarse**. No memoriza el temblor, pero tampoco aprende el dedo. Es el que viaja con lo puesto, y en enero.

(PyTorch lo hace de una manera un poco distinta. En vez de sumarlo al castigo, encoge los pesos un pelín en cada paso. La idea es la misma.)

Todos estos trucos para que no memorice tienen un nombre de familia: **regularización**.

---

## Parte 5 · Tercer remedio: más testigos

### 5.1 · El mejor y el más caro

Si hay un solo testigo y se equivoca, te crees el error. Si hay cien, el error de uno lo tapan los demás. Con más balbuceos, el temblor de uno compensa el del vecino, y a la red ya no le sale a cuenta aprenderse ninguno.

![Error según el número de balbuceos, de 40 a 640, con escalas en las que cada raya multiplica. Las dos líneas bajan casi rectas. La de las medidas perfectas va por debajo y cae más deprisa](imagenes/C3.5_doblar_los_datos.png)

Mira los ejes, que tienen truco. Cada raya de abajo es **el doble** que la anterior: 40, 80, 160… Un eje que multiplica en vez de sumar. Lo llaman *logarítmico*, y es como las teclas del piano: de un *do* al siguiente siempre hay los mismos dedos de distancia, y cada vez el sonido va el doble de rápido.

Y dibujado así, sale casi una **recta**. ¿Y qué quiere decir una recta aquí? Que cada vez que **doblas los datos**, el error se multiplica por **lo mismo**.

| Balbuceos | 40 | 80 | 160 | 320 | 640 |
|---|---|---|---|---|---|
| Medidas perfectas | 3,5 | 2,4 | 1,3 | 0,9 | 0,8 mm |
| Medidas que tiemblan | 6,7 | 5,8 | 4,1 | 2,9 | 2,7 mm |

### 5.2 · Hacer un presupuesto

Vamos a sacar ese número. Divide cada error entre el anterior: 5,8 entre 6,7 es 0,87. 4,1 entre 5,8, 0,72. 2,9 entre 4,1, 0,71. Y 2,7 entre 2,9, 0,92. La media: **0,8**. Con medidas perfectas sale 0,69.

*(El «Tu turno 4» es esa media. El truco está en dividir dos listas corridas un puesto: `errores[1:]`, todos menos el primero, entre `errores[:-1]`, todos menos el último. Es la tira de números que deslizabas en P1.1 para sacar la velocidad. Allí restabas vecinos. Aquí los divides.)*

¿Y para qué sirve? Para saber cuánto cuesta mejorar. Si doblar multiplica el error por 0,8:

```text
     doblar una vez       0,8
     doblar dos           0,8 × 0,8          =  0,64
     doblar tres          0,8 × 0,8 × 0,8    =  0,51     ← la mitad
```

Tres veces el doble son 2 × 2 × 2 = **ocho** veces más balbuceos. El cuaderno, con todos los decimales, dirá unas nueve. Eso es lo que cuesta bajar el error a la mitad.

Con esto se hacen **presupuestos**. Antes de pasarte tres semanas recogiendo datos, prueba con 40, con 80 y con 160. Dibuja la recta, prolóngala con una regla, y mira dónde te lleva. Si necesitas medio milímetro y la regla dice dos, no es cuestión de paciencia: es otro camino. Las empresas que entrenan redes gigantes deciden así cuánto gastarse.

> **Buen sitio para parar.** Estudiar de más es aprenderse las erratas. Parar a tiempo es gratis, frenar los pesos es barato, y más datos es lo mejor.
>
> Lo que queda va de honradez. Y de un alumno que supera a su maestro.

---

## Parte 6 · Hacer trampa sin querer

### 6.1 · El examen que se gasta

Vuelve a la Parte 3. ¿Cómo elegimos la mejor época? Mirando el error en los **datos nuevos**.

¿Y qué nota le ponemos ahora a esa red? ¿La de los datos nuevos?

Para, para. Ya no son nuevos. **Los hemos usado para elegir.**

Parece un remilgo. Vamos a exagerarlo para que se vea. El cuaderno coge cien «modelos» que son pura chiripa: contestan sí o no tirando una moneda. Les pone un examen de 20 preguntas. Y se queda con el mejor:

![Cuántos de los cien modelos aciertan cada número de preguntas. La mayoría, entre 8 y 12. Uno, a la derecha del todo, acierta 16](imagenes/C3.5_cien_chiripas.png)

Dieciséis de veinte. ¡El **80 %**! Contratado.

Le hacen mil preguntas más. Acierta el **49 %**. Es una moneda. Siempre fue una moneda.

Nadie ha mentido. Nadie ha copiado. Solo han mirado cien veces y se han quedado con la mejor. Es el que gana la lotería y escribe un libro sobre cómo ganarla, el de C3.1.

### 6.2 · ¿Y con redes de verdad?

Con las monedas es muy descarado. ¿Pasa lo mismo cuando los modelos **sí** saben algo? He entrenado 40 redes iguales, que solo se diferencian en la semilla. Las he examinado con 20 posturas. He elegido la mejor. Y después las he puesto a todas en 340 posturas que no había tocado nadie:

| | En las 20 de elegir | En las 340 nuevas |
|---|---|---|
| La ganadora | 5,2 mm | 5,3 mm |
| La media de las cuarenta | 6,4 | 5,8 |
| Le saca de ventaja | **1,2** | **0,5** |

Presumía de sacar 1,2 milímetros a las demás. Le saca medio. **Más de la mitad de la ventaja era suerte.** Elegir ha servido, porque es mejor que la media. Pero la nota del día que la elegiste no te la creas.

### 6.3 · Tres montones

En los institutos esto lo hacen muy bien. Hay **deberes**, hay **simulacros**, y hay **el examen de verdad**.

| Montón | Para qué | Cuántas veces se mira |
|---|---|---|
| **Entrenar**: los deberes | Girar los mandos | Todas las que quieras |
| **Validar**: los simulacros | Elegir: cuándo parar, qué freno, cuántas neuronas | Muchas |
| **Examen** | Poner la nota final | **Una** |

El simulacro se gasta. Para eso está. El examen, en un sobre cerrado, y se abre un día. Si lo abres, no te gusta la nota, cambias algo y lo vuelves a abrir… ya es un simulacro. Y te has quedado sin examen.

*(El «Tu turno 5» es partir una tabla en tres: el 70 % primero, el 15 siguiente y el 15 último. Los dos cortes, `a` y `b`, ya están calculados. Es el cuchillo del pan, y dos tajos dan tres trozos. Con 20 datos: 14, 3 y 3.)*

Una cosa más, y es de las que cuestan dinero de verdad: **¿cómo están ordenados tus datos?** Si van por fecha, por robot o por persona, y cortas sin barajar, el examen será todo del mismo día. Baraja antes. O piénsalo mejor todavía: ¿qué quieres saber? Si el robot tiene que funcionar en una fábrica **nueva**, en el examen tiene que haber una fábrica que no esté en los otros dos montones. Si no, estás preguntando otra cosa.

### 6.4 · Cuando el examen también tiembla

En el cuaderno el examen se corrige con la verdad exacta, porque estamos en un simulador. En un taller, las respuestas del examen las mide **el mismo aparato que tiembla**. ¿Qué pasa entonces?

He partido los cien balbuceos en 80 para entrenar y 20 de simulacro, y he elegido la época mirando solo esos 20. Seis veces, con temblores distintos:

- Según el simulacro, la red falla entre **9 y 11 milímetros**.
- De verdad, entre **5 y 8**.

La red es bastante mejor de lo que dice su nota. Porque la nota tiene dentro dos errores: el de la red, y el del aparato que corrige. Aunque tu red fuera **perfecta**, sacaría un 9,5. No puede bajar de ahí.

Cuando un día una red tuya no baje de cierto número, por más que hagas, pregúntate primero si ese número no es **tu regla**.

---

## Parte 7 · El alumno que supera al maestro

Y ahora, lo mejor. Le damos a una red 640 medidas del aparato tembloroso, y un poco de freno. ¿Quién sabe más, el aparato o la red que ha aprendido de él?

| | Falla de media |
|---|---|
| El maestro: el aparato de medir | 9,5 mm |
| La alumna: la red que solo lo ha visto a él | **2,7 mm** |

Más de tres veces menos. Y no ha visto en su vida **ni una sola medida correcta**.

¿Cómo puede alguien aprender de un mentiroso a decir la verdad?

Imagina una relojería con sesenta relojes en la pared. Todos mal. Uno adelanta cuatro minutos, otro atrasa siete, otro va a su aire. No hay ninguno en hora. Pero te sientas, los miras todos, y haces la media. Y sabes qué hora es, mejor que cualquiera de ellos.

Es la media de C2.5. Cada medida es *la verdad más un temblor*. El temblor va cada vez hacia un lado, y no hay manera de predecirlo. La verdad es lo único que **se repite**. Así que la red, si no la dejas memorizar, se queda con ella.

⚠️ **Con una condición.** Que cada error vaya por su lado. Si al relojero le dieron mal la hora, y puso los sesenta relojes diez minutos adelantados, la media va diez minutos adelantada. Lo he probado: un aparato que no tiembla nada, pero que está mal atornillado y mide siempre **6 milímetros de más**. La red que aprende de él falla… **6,0**. Se ha aprendido el error con todo su cariño.

Es la vieja pareja de C1.2: el **temblor** se cura con más datos. La **manía**, no. A la manía hay que ir con un destornillador.

> **De un maestro que tiembla se puede aprender la verdad. De un maestro torcido, no.**

Por eso esto importa tanto para nuestra mano. Su ojo se equivoca por unos píxeles, cada vez hacia un lado. Y aun así, mirándose muchas veces, podrá acabar sabiendo dónde están sus dedos **mejor de lo que los ve**. Lo harás en el 3.8.

---

## Parte 8 · Los tropiezos de siempre

| El error | Qué pasa | Cómo es |
|---|---|---|
| Presumir del error de entrenar | Puede ser cero y no saber nada. El chico de la errata | El del examen |
| Entrenar «un poco más, por si acaso» | La curva sube. El pan se quema | Parar, o poner un freno |
| Elegir con el examen | La nota sale mejor de lo que es | Tres montones |
| Casi los mismos datos en los dos montones | Dos fotos seguidas de un vídeo son la misma pregunta. Es examinar con los deberes | Cortar por sesiones, y no por fotos |
| Red pequeña «para que no memorice» | A veces no le llega ni para aprender | Mejor grande, y con freno |

El último sorprende a todo el mundo. Parece de cajón que, si el problema es que le sobran mandos, haya que quitárselos. Pero una red grande con freno puede doblarse **donde haga falta**, y una pequeña no llega. Más vale un coche potente con buenos frenos que un cochecito al que no le hacen falta porque no sube la cuesta.

---

## Parte 9 · Lo que está simplificado

- **Las redes gigantes** tienen muchísimos más mandos que datos, y a veces no se sobreajustan como dirían estas curvas. Por qué ocurre es un tema de investigación abierto. Quien te diga que está resuelto, exagera.
- **El factor al doblar** no vale para siempre. Si las medidas tienen un límite, la recta se aplana. Se empieza a ver en la tabla de la Parte 5: el último tramo ya baja menos.
- **El freno y la parada** se eligen probando. No hay ninguna fórmula que te diga el bueno antes de empezar. Para eso está el montón de en medio.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques anteriores son los de P3.5. Lo nuevo está en el bloque N.

| Orden | Qué hace |
|---|---|
| `entrenar(x, y, capas, epocas, freno, …)` | La de P3.5, y admite varias capas: `(128, 128)` son dos de 128 |
| `torch.optim.AdamW(…, weight_decay=freno)` | Adam, con el freno para los pesos. La W es de *weight* |
| `torch.nn.Sequential(*vagones, …)` | El asterisco saca los vagones de la lista y los pone sueltos, uno a uno |

| En las celdas | Qué es |
|---|---|
| `plt.xscale("log")` | El eje del piano: cada raya multiplica en vez de sumar |
| `100000 // n` | Con menos datos, más vueltas, para dar un número parecido de pasos. Si no, no sería justo comparar |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Parar a tiempo, *early stopping* | Quedarse con la red de cuando mejor lo hacía en datos no vistos. El pan |
| Freno de los pesos, *weight decay* | Cobrar por cada peso grande. La maleta |
| Regularización | Cualquier truco para que no memorice |
| Validación | El montón que se usa para elegir. El simulacro |
| Ruido en las etiquetas | Que las respuestas con las que se aprende tengan errores |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y contar pasos | Recuadro y Parte 1 |
| 3. Un maestro que se equivoca | Parte 2 |
| 4.1. Parar a tiempo | Parte 3 |
| 4.2. Un freno para los pesos | Parte 4 |
| 4.3. Más datos | Parte 5 |
| 5. Hacer trampa sin querer | Parte 6 |
| 6. El alumno que supera al maestro | Parte 7 |
| 7 y 8. Errores típicos y simplificado | Partes 8 y 9 |
| 9 y 10. Por dentro y palabras | Partes 10 y 11 |

Hora y tres cuartos, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una pared con sesenta relojes, todos mal, cada uno a su manera. Y alguien sentado enfrente que sabe qué hora es.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La red ya sabe dónde está su yema. Pregúntale por qué, y se encogerá de hombros. En la carta de P3.6 viene a verla una señora de dos mil años que nunca ha hecho un balbuceo y también lo sabe: **la geometría**. Las vamos a poner frente a frente, y no gana siempre la misma. Si hoy algo se te resiste, será la Parte 6, la del examen que se gasta. No tiene ni una cuenta difícil, y es donde se equivocan los que llevan años en esto. Vuelve a leer lo de las cien monedas, y cuéntaselo a alguien.
