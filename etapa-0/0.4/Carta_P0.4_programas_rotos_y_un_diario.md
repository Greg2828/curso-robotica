# Carta del cuaderno P0.4

## Tres pacientes y un diario

*Para leer antes de abrir `P0.4_programas_rotos_y_un_diario.ipynb`. Necesitas la carta de Py0.4.*

---

Querido nieto:

Hoy no construyes nada. Hoy pasas consulta.

En la sala de espera hay tres programas enfermos. Los han roto a propósito, con las averías que más se repiten en robótica. Uno grita. Otro calla. El tercero susurra. Aprenderás a curarlos, pero sobre todo aprenderás a **no recetar antes de mirar**, que es lo que distingue a un médico de un vecino con buena voluntad.

Y por la tarde, cuando se vayan los pacientes, la mano hará algo que no ha hecho nunca. Hasta hoy, todo lo que vivía se le olvidaba. Hoy empieza un **diario**.

Una hora larga. La parada buena está después del segundo paciente.

> **Lo que necesitas de antes**
>
> **De Py0.4:** un error largo se empieza a leer por la última línea, que dice qué ha pasado; después, la flecha `---->`, que dice dónde. Y contra los que no avisan: un caso del que sepas la respuesta, mirar por dentro, y cambiar una sola cosa.
>
> **De P0.3:** `buscar_yema` contesta `[columna, fila]`, o `None` si la yema no se ve. Arriba en la foto son las filas **pequeñas**.
>
> **De P0.2 y C0.2:** MuJoCo habla en radianes, y un radián son unos 57,3 grados. Los números de una foto llegan hasta 255 y, si se pasan, dan la vuelta como un cuentakilómetros.

---

## Parte 1 · El muro

El cuaderno empieza con una demostración que da un poco de miedo. Dos buscadores de la yema **verde**, la del corazón. Uno está sano. Al otro le falta una sola palabra.

Con la mano abierta, el sano pone la cruz en la yema. El roto la pone en el arranque de los dedos, sobre la chapa gris. Con el puño cerrado, el sano contesta que no la ve, porque no se ve. Y el roto contesta tan campante: «está aquí».

No ha salido ningún error. Ni una letra roja. Si tu robot se fiara de él, estaría convencido de tener el dedo donde no está, y actuaría en consecuencia.

> **¿Cómo se encuentra un fallo que nadie te anuncia?**

---

## Parte 2 · Como un médico

Un buen médico no receta al verte entrar. Hace cuatro cosas, y en este orden:

| Paso | El médico | Tú |
|---|---|---|
| **1. Síntoma** | «¿Qué le duele?» | ¿Qué hace, y qué tendría que hacer? Con un caso del que **ya sepas la respuesta** |
| **2. Mirar por dentro** | Una radiografía | Un `print` en medio, una tabla, un dibujo |
| **3. Sospecha** | «Creo que es esto» | «Si fuera esto, tendría que pasar aquello». Y lo compruebas |
| **4. Un solo cambio** | Un tratamiento cada vez | Tocas **una** cosa y vuelves a mirar |

El paso que nos saltamos todos es el tercero. Del «me duele» al «tómese esto». Cambias una cosa, no va; cambias otra, tampoco; cambias la tercera, y funciona. ¿Qué lo ha curado? No lo sabes. Y lo que no sabes por qué se ha ido, vuelve.

Una sospecha de verdad tiene una forma muy concreta: **«si fuera esto, entonces…»**. Se arriesga. Dice algo que se puede mirar y que podría salir mal. Acuérdate de esa frase, porque hoy la usaremos dos veces y las dos son una delicia.

---

## Parte 3 · El que grita

### 3.1 · Qué tendría que hacer

`yema_mas_alta(postura)` pone la mano en esa postura, la mira y dice qué yema se ve **más arriba** en la foto.

Antes de nada, un caso con respuesta conocida. Con la mano abierta, la cámara ve esto:

| Dedo | `[columna, fila]` |
|---|---|
| índice | `[336, 284]` |
| corazón | `[390, 268]` |
| anular | `[439, 253]` |
| pulgar | `[135, 172]` |

Más arriba es fila más pequeña. Gana el pulgar, con 172. Si el programa no dice «pulgar», está mal. Ya tenemos con qué medirle la fiebre.

### 3.2 · Cómo está hecho

Es un podio al revés, para quedarse con lo **menor**: empieza con un número grande y pregunta con `<`.

```python
def yema_mas_alta(postura):
    imagen = foto_de(posturas)
    mejor_fila = 360
    mejor_dedo = None
    for dedo in dedos:
        punto = buscar_yema(imagen, dedo)
        if punto["fila"] < mejor_fila:
            mejor_fila = punto[1]
            mejor_dedo = dedo
    return mejor_dedo
```

¿Por qué 360? Porque la foto tiene 360 filas, de la 0 a la 359. Cualquier fila de verdad es menor que 360. El primero que se vea sube al podio seguro.

### 3.3 · El primer grito

Lo ejecutas y sale rojo. Lees el final: `NameError: name 'posturas' is not defined`. Lees la flecha de abajo: `foto_de(posturas)`. Miras la línea del `def`: ahí pone `postura`, en singular. **Una letra.**

Lo cambias, ejecutas… y sale otro error distinto. Y al arreglarlo, otro. Es el ejercicio. Te cuento lo que hay detrás de cada uno sin quitarte el gusto de encontrarlos:

- El segundo es una **confusión de muebles**. ¿Qué devuelve `buscar_yema`, una lista o un diccionario? Mira la tabla de arriba, fíjate en los corchetes. A una lista se le pide un número de cajón, no un nombre. ¿En qué cajón está la fila?
- El tercero **no sale con la mano abierta**. Ni con el índice doblado. Las dos pruebas dan ✔, y dan ganas de irse a casa. Sale con el puño. ¿Qué contesta la cámara de una yema escondida? ¿Y qué pasa si a eso le pides un cajón? En Py0.3 aprendiste a preguntar en el orden bueno: primero si hay cartón de leche, después si está caducado.

*(Ese es el «Tu turno 1».)*

### 3.4 · Lo que enseña

Que un programa funcione en dos casos no quiere decir que funcione. Quiere decir que **funciona en dos casos**.

Y en robótica, el caso raro casi siempre es el mismo: *la cámara no ha visto lo que buscabas*. Pruébalo siempre. Que no sea la fábrica quien lo pruebe por ti.

---

## Parte 4 · El que calla

### 4.1 · El síntoma

`poner_mano_rota(postura)` pone la mano en una postura y devuelve lo que marcan los sensores. Le pedimos la victoria, y no hay ni una queja.

![A la izquierda, la postura pedida: índice y corazón estirados y un poco separados. A la derecha, lo que hace el programa roto: los dos dedos abiertos de par en par y el pulgar metido hacia dentro](imagenes/P0.4_lo_pedido_y_lo_hecho.png)

La mano se ha movido. Tiene dos dedos fuera y los otros dentro. Si la miras de pasada, dirías que va bien. Pero los dos dedos se han abierto como un compás y el pulgar ha desaparecido.

¿Y Python? Python está satisfecho. Ha hecho **exactamente** lo que ponía.

### 4.2 · La radiografía

La foto dice que algo va mal. No dice qué. Hacen falta números, motor a motor: qué se pidió, qué marca el sensor y hasta dónde puede girar.

| Motor | Orden | Sensor | Puede girar de… a… | |
|---|---|---|---|---|
| índice nudillo | 0 | −1 | −18 a 128 | |
| **índice lado** | **−15** | **−60** | −60 a 60 | ✘ |
| índice medio | 0 | 0 | −29 a 108 | |
| índice punta | 0 | 0 | −21 a 117 | |
| corazón nudillo | 0 | −2 | −18 a 128 | |
| **corazón lado** | **15** | **60** | −60 a 60 | ✘ |
| corazón medio | 0 | −1 | −29 a 108 | |
| corazón punta | 0 | 0 | −21 a 117 | |
| **anular nudillo** | **90** | **80** | −18 a 128 | ✘ |
| anular lado | 0 | 0 | −60 a 60 | |
| **anular medio** | **80** | **91** | −29 a 108 | ✘ |
| **anular punta** | **50** | **112** | −21 a 117 | ✘ |
| **pulgar base** | **10** | **120** | −20 a 120 | ✘ |
| **pulgar giro** | **80** | **146** | −20 a 120 | ✘ |
| **pulgar nudillo** | **40** | **118** | −27 a 140 | ✘ |
| **pulgar punta** | **40** | **−7** | −77 a 108 | ✘ |

Ahora viene el trabajo de detective. Deja de mirar los que están mal. Mira los que están **bien** y pregúntate qué tienen en común.

Los que tenían orden **cero**. Todos. Y ninguno más.

Segunda pista: ¿en qué se ha quedado el índice lado? En −60, su tope. El corazón lado, en 60, su tope. La base del pulgar, en 120, su tope. Han girado **hasta que no han podido más**. Los otros también iban para allá, pero por el camino se han dado codazos entre ellos y han acabado en cualquier sitio. Alguno, empujado, más allá de su propio tope.

### 4.3 · La sospecha

Detente aquí, que es lo más bonito del cuaderno. ¿Qué clase de avería **respeta el cero** y manda todo lo demás al extremo?

Si el fallo fuera *sumar* algo de más, el cero también se habría movido. No se ha movido. Tiene que ser algo que **multiplique**. Cero por mil sigue siendo cero. Quince por mil es una barbaridad.

¿Y qué hay en este taller que multiplique por un número grande? La sonda de Marte. Las unidades. **Le estamos dando grados a alguien que entiende radianes.**

Ahora, la frase: *si fuera esto, entonces* el −15 del índice lado, leído en radianes, sería −15 × 57,3 = **−859 grados**. Más de dos vueltas enteras. El motor solo puede llegar a −60. Así que se quedaría clavado en −60.

¿Dónde está el índice lado? **En −60.**

Y ahora, y solo ahora, se toca el programa.

### 4.4 · Un fallo debajo de otro

La línea culpable le pasa al motor el número tal cual: `datos.ctrl[i] = postura[i]`. `datos.ctrl` es el buzón donde MuJoCo recibe las 16 órdenes. Falta la conversión, `np.radians(…)`.

La pones, ejecutas y lees la tabla. Quince motores perfectos. Y uno, **el último**, que sigue mal: pediste 40 y su sensor marca casi 0. Como si nadie le hubiera dicho nada.

No te has equivocado. Ese fallo ya estaba. Con la mano entera descontrolada no había forma de verlo. Has bajado la fiebre, y ahora se ve el sarpullido.

*(Ese es el «Tu turno 2». Para el último motor, pregúntate cuántas vueltas da el bucle y qué número tiene el motor que falta. Estuvimos hablando de vallas y postes en la carta anterior.)*

Olvidarse del último, o del primero, es tan corriente que tiene nombre propio: *off by one*, «equivocarse por uno».

### 4.5 · La prueba que no prueba

Una rotura más, que he hecho yo por mi cuenta. ¿Y si en vez de la victoria hubiéramos probado el programa roto con **la mano abierta**?

Todas las órdenes son cero. El programa manda ceros. Cero grados son cero radianes. El motor olvidado no recibe orden, y la que tenía era cero. Lo he ejecutado: **todos los motores quedan a menos de 2 grados de lo pedido. Aprobado con nota.** Con los dos fallos dentro.

La mano abierta es la primera prueba que se le ocurre a cualquiera, porque es la más fácil. Y es justo la que no puede descubrir nada. Un caso de prueba tiene que **poder salir mal**. Si va a dar bien pase lo que pase, no es una prueba: es un adorno.

### 4.6 · Lo que enseña

- Que se mueva no significa que esté bien.
- Si nada avisa, compara lo pedido con lo medido, **uno por uno**, y mira qué tienen en común los que fallan. Y los que no.
- Que quede algo mal después de un arreglo no quiere decir que el arreglo sea malo.

En una mano de metal, el primer fallo habría lanzado los dedos contra sus topes con toda la fuerza. Motores quemados, quizá dedos rotos, quizá los de alguien. Para eso existe el simulador: para estrellarse gratis.

> **Buen sitio para parar.** El tercer paciente pide ojos descansados.

---

## Parte 5 · El que susurra

### 5.1 · El síntoma

Es tu buscador de P0.3, solo para la yema verde, con la regla del color aparte:

```python
def es_verde(rojo, verde, azul):
    return verde > 100 and rojo * 2 < verde and azul * 2 < verde
```

«Bastante verde, y tanto el rojo como el azul, menos de la mitad de ese verde». La regla está bien. Y sin embargo:

| | Con la mano abierta contesta |
|---|---|
| El buscador del curso | `[390, 268]` |
| El roto | `[195, 305]` |

Quizá, además, te salga un recuadro rojizo que habla de `RuntimeWarning: overflow encountered in scalar multiply`. Parece un error, y no lo es. Es un **aviso**:

| | Error | Aviso |
|---|---|---|
| ¿Para el programa? | Sí | No, sigue |
| ¿Hay resultado? | No | Sí, y puede estar mal |
| Qué hacer | Leerlo | **Leerlo igual** |

Es alguien que te toca en el hombro, dice algo bajito y se va. Una vez. Aunque la avería se repita miles de veces, no vuelve a decirlo. Y como el programa sigue y da un número con muy buena pinta, no le haces caso.

¿Qué decía? *Overflow*, «se ha desbordado». *Multiply*, «multiplicar». Una multiplicación no ha cabido. Guárdatelo.

### 5.2 · La radiografía de unos ojos

¿Cómo se mira por dentro a un programa que mira? **Dibujando lo que cree ver.** Coges una copia de la foto y pintas de blanco cada píxel que la regla acepta como verde.

![A la izquierda, la cruz del buscador sano en la yema verde y la del roto en la palma. A la derecha, en claro, todo lo que el roto acepta como verde: la palma, los dedos, el pulgar y las rayas del suelo; la yema de verdad es solo una mancha entre ellas](imagenes/P0.4_radiografia.png)

Ahí está. No hace falta explicar nada. Acepta la palma, los dedos, un trozo del pulgar y hasta las rayas del suelo. Son **15 502 píxeles**, y la yema tiene unos 1400. De cada cien puntos que señala, solo nueve son de la yema. El centro de todo eso cae, claro, en mitad de la mano.

**Está confundiendo su propia piel con la pegatina.**

### 5.3 · La sospecha

La piel es gris azulada. ¿Cómo va a ser verde? Cojamos un solo píxel de la palma y hagamos la cuenta que hace el programa. Tiene 167 de rojo, 185 de verde y 214 de azul.

La regla pregunta: ¿el doble de rojo es menor que el verde? El doble de 167 es 334. ¿334 es menor que 185? No. Rechazado. Fin.

Pero el programa contesta otra cosa. Le pides `pixel[0] * 2` y dice **78**.

¡El doble de 167, setenta y ocho! Es el cuentakilómetros. Esa caja solo llega hasta 255. Al pasarse, da la vuelta: 334 − 256 = 78. Y 78 sí es menor que 185. Con el azul, igual: 214 × 2 = 428, menos 256, **172**. También menor que 185. Las tres condiciones se cumplen. Verde.

*Si fuera esto, entonces…* debería pasarle a **todo lo gris claro**, no solo a ese punto. Y a lo gris oscuro, no, porque su doble sí cabe. Mira la imagen: la chapa clara está aceptada y las rendijas oscuras no. Lo he contado. De los píxeles que tienen más de la mitad de las tres luces, la regla rota acepta el **99,9 %**.

Y se entiende sin contar. Coge un gris claro cualquiera, por ejemplo 200, 200, 200. El doble, dando la vuelta, es 400 − 256 = 144. Menor que 200. Prueba con 150: 300 − 256 = 44. Menor. Pasa siempre. Para este programa, **cualquier gris claro es verde**.

### 5.4 · La cura, y otro debajo

La medicina la conoces de P0.3: `int(…)`, que saca el número de su cajita de 255 y lo pone en una normal. En tu buscador estaba. Aquí falta. Es **esa** la palabra que le faltaba.

La pones y la respuesta mejora muchísimo: sale `[268, 390]`. Los dos números correctos… ¿y? Léelo como toca, columna y fila. Dice que la yema está en la fila **390**. La foto tiene 360.

Un resultado **imposible** es un regalo. Un número malo pero razonable te engaña durante semanas. Un número imposible te dice: «por aquí».

*(Es el «Tu turno 3». Tres `int` y una cosa más, que ya ves cuál es.)*

Con el puño, tu buscador curado contesta `None`. Ha dejado de ver dedos donde no los hay.

### 5.5 · Lo que enseña

Esta es la frase del cuaderno que me gustaría que recordaras dentro de diez años:

> **Una mano que ve mal no sabe que ve mal.**

El buscador roto contestaba siempre. Con dos números enteros, bien puestos, muy educados. Desde dentro, ver bien y ver mal **se sienten igual**. Hizo falta alguien de fuera que supiera la respuesta.

A nosotros nos pasa lo mismo, por cierto. Nadie va por la vida pensando «me estoy equivocando». Lo descubres después.

Las redes neuronales tienen exactamente este problema: siempre contestan. Por eso todos los hitos del curso comparan con una medida independiente. Y por eso un día aprenderás a pintar **en qué píxeles se está fijando una red**. Es la radiografía de hoy, con otro paciente.

---

## Parte 6 · Guardar

### 6.1 · La pizarra y el papel

Todo lo que metes en cajas vive en la **memoria**. Es la pizarra del cocinero: rapidísima, y al apagar la luz se borra entera.

Un **archivo** es papel. Escribir en él cuesta más, y mañana sigue ahí.

### 6.2 · Escribir y leer

```python
with open("guardado/mis_posturas.json", "w") as archivo:
    json.dump(mis_posturas, archivo)
```

Despacio, que parece un conjuro:

| Trozo | Qué dice |
|---|---|
| `open("guardado/…", "w")` | Abre un cuaderno con este nombre, en la carpeta `guardado`. La `"w"` es de *write*: para escribir |
| `with … as archivo:` | Llámalo `archivo` mientras dure el escalón. **Al salir, ciérralo tú solo** |
| `json.dump(datos, archivo)` | Vuelca estos datos en él |

¿Por qué hay que cerrarlo? Porque el ordenador, para ir más deprisa, a veces guarda lo que escribes en un rincón y lo pasa al papel más tarde. Cerrar es decirle «ahora, de verdad». El `with` es ese amigo que siempre cierra la puerta al salir, aunque haya habido una discusión dentro.

Y `json`, ¿qué es? Una manera de escribir listas y diccionarios **como texto**, con sus corchetes y sus comas. Abre el archivo con cualquier editor: lo entenderás. También lo entienden casi todos los demás lenguajes del mundo.

Para leer, el camino contrario: `open` sin la `"w"`, y `json.load`. El cuaderno guarda dos posturas, las recupera y pregunta si son iguales. `True`.

**Cuidado con esa `"w"`.** Si ya había un archivo con ese nombre, lo borra y empieza en blanco. Sin preguntar. Es el único sitio de esta carta donde puedes perder algo.

Si te equivocas en el nombre al leer, sale uno nuevo de la familia: `FileNotFoundError`, «no encuentro ese archivo». Casi siempre es una letra.

*(Si trabajas en Colab, sus archivos se borran al cerrar la sesión. Descárgalos antes.)*

### 6.3 · Una foto que miente un poco

Las fotos se guardan con `mediapy.write_image` y se leen con `read_image`. Pero hay dos papeles donde guardarlas:

| | Ocupa | ¿Vuelve idéntica? | Yema roja en | Píxeles rojos |
|---|---|---|---|---|
| Antes de guardar | | | `[336, 284]` | 1510 |
| **PNG** | 60 411 bytes | **Sí** | `[336, 284]` | 1510 |
| **JPG** | 16 104 bytes | No | `[337, 284]` | 1464 |

El PNG es una fotocopia perfecta. El JPG es alguien que te cuenta la foto de memoria, muy bien contada, y por eso le cabe en casi cuatro veces menos sitio. Lo que olvida son detalles que tu ojo no echa de menos: sobre todo, los cambios bruscos de color.

¿Y dónde hay un cambio brusco de color? En **el borde de la pegatina**. Lo he mirado: todos los píxeles rojos que se pierden están en el borde, a un paso o dos del límite. El centro sigue rojo. A la vista son iguales. Para quien cuenta píxeles, no.

> **PNG para medir. JPG para enseñar.**

---

## Parte 7 · El diario

### 7.1 · Una página

Hasta hoy, cada vez que la mano se movía y se miraba, la experiencia se perdía. Terminaba, se borraba la pizarra y vuelta a empezar. Imagina vivir así.

El plan: cerrar la mano poco a poco, en 11 pasos, de abierta (0 %) a puño (100 %). En cada paso, una página con dos cosas:

- **Qué sintió**: los 16 sensores.
- **Qué vio**: dónde estaba cada yema, o `None`.

Cada página es un diccionario, porque se busca por nombre. El diario es una lista de páginas, porque hay un orden. Los dos muebles de Py0.2, uno dentro del otro:

```text
diario = [ {"cerrada": 0,   "sensores": [16 números], "yemas": {"indice": [336, 284], …}},
           {"cerrada": 10,  "sensores": [16 números], "yemas": {…}},
           …
           {"cerrada": 100, "sensores": [16 números], "yemas": {…}} ]
```

¿Por qué `range(0, 101, 10)` y no `range(0, 100, 10)`? Porque el último no entra. Con 100 te quedarías sin puño. El tercer número es el tamaño del salto: de 10 en 10.

¿Y cómo se calcula media mano cerrada? Cada ángulo del puño, por el tanto por ciento: `angulo * cerrada / 100`. Con 90 grados y el 50 %, 90 × 50 / 100 = 45. A mitad de camino, la mitad de cada ángulo.

*(El «Tu turno 4» son dos trozos: preguntar dónde se ve cada dedo, y añadir la página. El «Tu turno 5» son dos funciones, `guardar` y `leer`, con una línea cada una. En la segunda, acuérdate del camarero: leer el archivo y no entregárselo a nadie no sirve de nada.)*

### 7.2 · Preguntarle al diario

Y ahora pasa algo nuevo. **La mano ya no necesita moverse para saber lo que le pasó.** Le basta con leer:

| Cerrada | Orden | Sensor | Yema del índice | Yema del corazón |
|---|---|---|---|---|
| 0 % | 0 | −1,5 | `[336, 284]` | `[390, 268]` |
| 10 % | 9 | 7,5 | `[339, 249]` | `[394, 233]` |
| 20 % | 18 | 16,6 | `[334, 206]` | `[390, 192]` |
| 30 % | 27 | 25,7 | `[323, 161]` | `[379, 149]` |
| 40 % | 36 | 34,8 | `[307, 124]` | `[362, 114]` |
| 50 % | 45 | 44,1 | `[290, 98]` | `[343, 90]` |
| 60 % | 54 | 53,3 | `[275, 84]` | `[325, 77]` |
| 70 % | 63 | 62,5 | `[261, 81]` | `[308, 75]` |
| 80 % | 72 | 71,8 | `[251, 88]` | `[296, 81]` |
| 90 % | 81 | 81,0 | `[239, 106]` | `[288, 92]` |
| 100 % | 90 | 90,2 | `[238, 132]` | `None` |

![El camino de la yema del índice en la foto: sube desde abajo, llega a lo más alto con la mano cerrada al 70 por ciento y vuelve a bajar hacia la palma](imagenes/P0.4_el_diario.png)

Tres maneras de saber lo mismo, como siempre. La orden y el sensor van de la mano, a un grado y medio como mucho. La cámara cuenta una historia más rica. La yema sube, sube, llega a lo más alto hacia el 70 % y **vuelve a bajar**: el dedo ya se está enroscando.

Mira las filas del 50 % y del 90 %. 98 y 106. Casi la misma altura. Si la mano solo mirase la fila, como hacía en P0.1 y en C0.3, no sabría si está a medio cerrar o casi en puño. Es como si te dicen que son «las doce»: ¿de la noche o del mediodía? Hace falta otra pista. La tiene: la columna. 290 en un caso, 239 en el otro.

> **Un solo dato puede tener dos explicaciones. Dos datos, casi nunca.**

Esto volverá una y otra vez. En la etapa 3, cuando des ojos a una red, la primera pregunta será siempre: ¿con lo que ve, *se puede* saber?

Y mira la última casilla. En el puño, la yema del corazón es `None`. El dedo está ahí. El sensor lo nota. La cámara no lo ve. **Sentir y ver no son repetirse. Se tapan los huecos.**

---

## Parte 8 · Dónde está hoy el aprendizaje

**En ti.** Predecir qué debía salir, comparar con lo que salía, corregir una cosa. Es lo que hacías hoy con cada paciente. Y es lo que hacía la mano en P0.1 para acertar una fila. Aprender a programar y aprender a mover un dedo son el mismo oficio.

**Y en el diario.** Una red aprende de un archivo como este: páginas y páginas de «hice esto y me vi así». El tuyo tiene 11. En el tema 2.5, el suyo tendrá miles.

¿Y el bebé? Él no guarda copias perfectas. Recuerda a trozos, olvida muchísimo, y cada vez que recuerda vuelve a pintar el cuadro un poco distinto. El diario de la mano no pierde ni un decimal. Parece que gana la mano. Pero el bebé sabe algo que ella no: **qué página importa**. Se acuerda del día que se quemó. Para la mano, las once valen lo mismo.

---

## Parte 9 · El hito

No hay que rellenar nada. El hito coge **tus** cuatro funciones, `yema_mas_alta`, `poner_mano`, `buscar_corazon` y `leer`, y las pone a trabajar con cuatro posturas que no han visto: la garra, los cuernos, el puño con el pulgar fuera y el índice doblado. Comprueba:

1. Que `yema_mas_alta` dice el dedo correcto.
2. Que `poner_mano` deja los 16 motores a menos de 3 grados.
3. Que `buscar_corazon` coincide con el del curso, con 2 píxeles de margen, y que se calla cuando no la ve.
4. Que el diario, **leído del archivo**, tiene 11 páginas. Y que al repetir la página del 50 %, la cámara vuelve a ver lo que estaba escrito.

La última me gusta mucho. Repetir una vivencia y comprobar que el diario decía la verdad. Funciona porque, como viste en C0.1, en el simulador el mismo principio da el mismo final.

Tres líneas nuevas:

- `min(filas, key=filas.get)`. `filas` es un listín: dedo → fila. Lo normal sería que `min` comparase los **nombres**, por orden alfabético. `key=` le dice «no compares eso; compara lo que te dé esta receta». Y la receta es `filas.get`, «busca su valor». Compara las filas, y te entrega el nombre del ganador. Fíjate en que `filas.get` va sin paréntesis: es una ficha prestada, como en Py0.3.
- `respuesta_de(funcion, dato)` llama a tu función y, si explota, no se para: te dice el apellido del error.
- `recordado[5]["yemas"][dedo]`: la página 5, de ella las yemas, de ellas este dedo. Un pasillo, puerta a puerta.

---

## Parte 10 · Por dentro: lo nuevo de la celda del taller

De consulta. Los bloques A a G son los de siempre.

- `import json` abre la caja que lee y escribe archivos. Viene con Python.
- `os.makedirs("guardado", exist_ok=True)` crea la carpeta, y si ya existe, no protesta.
- `foto_de(postura)` es la de P0.3: principio, orden, 2 segundos y foto.
- `poner_cruz(imagen, punto)` dibuja la cruz en una copia. Si el punto es `None`, no dibuja nada.
- `demostracion()` lleva dentro el buscador roto, escrito con tablas en vez de con bucles.
- `respuesta_de` usa `try` y `except`: «**inténtalo**, y **si falla**, haz esto otro».

Sobre `try` y `except`, un consejo de viejo. Son útiles y son peligrosos. Un programa que se traga sus errores es alguien que esconde las facturas en un cajón. No ha dejado de deber. Es un paciente de los que callan, fabricado a propósito. Por eso en este curso se usan muy poco.

---

## Parte 11 · Si algo se atasca

| Qué ves | Qué te está diciendo |
|---|---|
| `TypeError: list indices must be integers or slices, not str` | Le pides a una lista un cajón con un nombre. Segundo error del paciente 1 |
| `TypeError: 'NoneType' object is not subscriptable` | Una yema no se ve y le pides la fila igual. El tercero |
| `NameError: name 'comparar' is not defined` | No has ejecutado la celda que crea la tabla del paciente 2 |
| `NameError: name 'buscar_corazon' is not defined` | Falta ejecutar tu cura del paciente 3 |
| `FileNotFoundError` | El nombre está mal, o aún no lo has guardado |
| `JSONDecodeError` | El archivo está vacío o a medias. Guárdalo otra vez |
| `Object of type … is not JSON serializable` | `json` solo sabe escribir números normales, textos, listas y diccionarios. Los de una foto, pásalos antes por `int(…)` o `float(…)` |
| Lo has arreglado y sigue igual | ¿Has vuelto a ejecutar la celda? Cambiar la ficha no cambia lo que está en la pizarra |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Depurar (*debug*) | Buscar y quitar los fallos de un programa |
| Síntoma | Lo que se ve mal. No siempre está donde está la causa |
| Fallo silencioso | El que da un mal resultado sin avisar |
| Aviso (*warning*) | Te toca en el hombro y se va. Léelo |
| Desbordarse (*overflow*) | El cuentakilómetros dando la vuelta |
| *Off by one* | Equivocarse por uno: el primero o el último |
| Memoria | La pizarra. Se borra |
| Archivo | El papel. Se queda |
| JSON | Listas y diccionarios escritos como texto |
| PNG y JPG | La fotocopia exacta, y el que te la cuenta de memoria |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y demostración | Recuadro y Parte 1; por dentro, Parte 10 |
| 3. El método | Parte 2 |
| 4. Paciente 1 | Parte 3 |
| 5. Paciente 2 | Parte 4 |
| 6. Paciente 3 | Parte 5 |
| 7. Guardar el trabajo | Parte 6 |
| 8. El primer diario | Parte 7 |
| 9. Dónde está el aprendizaje | Parte 8 |
| 10. Hito 0.4 | Parte 9 |
| 11 a 13. Por dentro, problemas y palabras | Partes 10, 11 y 12 |

El cuaderno pide unas dos horas. El final del paciente 2 es buen sitio para partirlo.

La imagen para llevarte: es de noche, y una mano de robot escribe en un cuaderno. «Hoy me he cerrado despacio. Sentí noventa grados en el nudillo. Me vi arriba, y luego un poco más abajo. Al final, el dedo corazón ya no lo veía, pero sabía que estaba». Mañana, cuando se encienda, lo leerá.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La siguiente es la de C0.4. Sabrás de dónde sale ese 255 que engañó al paciente 3, y la mano aprenderá a calcular a qué distancia tiene un dedo **contando sus píxeles**. Si alguno de los tres pacientes se te ha quedado a medio curar, dime cuál y en qué paso del médico te has perdido. Casi siempre es la sospecha.
