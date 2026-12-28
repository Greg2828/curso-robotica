# Carta del cuaderno C3.1

## El gallo que sacaba el sol

*Para leer antes de abrir `C3.1_correlacion_y_causa.ipynb`. Va después de la carta de P3.1.*

---

Querido nieto:

Había en el pueblo un gallo muy serio. Todas las madrugadas se subía a la tapia, estiraba el cuello, cantaba, y al rato **salía el sol**. Ni un solo día falló. Canto, sol. Canto, sol. Trescientas sesenta y cinco veces al año.

Ponte en su lugar. ¿Qué pensarías tú? Pues eso pensaba él. Se le notaba en los andares.

No era un gallo tonto. Tenía miles de datos, y ni una sola excepción. Muchos estudios que salen en el periódico tienen bastantes menos. Y sin embargo, tú sabes que está equivocado. ¿**Cómo** lo sabes? ¿Qué le dirías para convencerlo?

Hoy va de eso. Primero le pondremos número a «ir juntos», un solo número, y te enseñaré a no fiarte de él. Y luego, cómo se demuestra de verdad que una cosa causa otra. Adelanto: hay que atreverse a dejar al gallo dormido.

Una hora de lectura. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P3.1:** con la música puesta, las dos manos coincidían conmigo al 100 %. Con una moneda, solo la mía. Y el **mando** es cuánto cambia algo cuando actúo, menos cuánto cambia cuando no.
>
> **De C2.5:** la media y la desviación. Las probabilidades de cosas independientes se multiplican.
>
> **De P2.3:** para saber cuánto tarda el ojo, se desliza un diario sobre otro hasta que encajan.

---

## Parte 1 · El muro

En P3.1 todo eran síes y noes: se mueve, no se mueve. Pero casi nada en el mundo es así. Un gesto puede ser enorme, mediano o diminuto.

Ahora la mano hace ochenta gestos **de todos los tamaños**. Cada punto es un gesto. A la derecha, los grandes. Arriba, los que cambian muchos píxeles:

![Dos nubes de puntos. En la mano que obedece, los puntos suben de izquierda a derecha. En la otra, están repartidos sin relación con el tamaño del gesto](imagenes/C3.1_gestos.png)

A la izquierda, la que obedece. Los puntos **suben juntos**. No es una raya perfecta, porque un dedo que se acerca al ojo cambia más píxeles que uno que se aleja. Pero la tendencia salta a la vista. A la derecha, la otra. Unas veces se mueve y otras no, y le da exactamente igual lo que haga yo.

Tu ojo lo ve sin esfuerzo. Una máquina necesita un número.

> **¿Cuánto van juntas dos cosas? Y si van juntas, ¿una causa la otra?**

---

## Parte 2 · Ir juntos, en un número

### 2.1 · La misma escala

Primer problema. Los gestos van de 0 a 18 grados. Los píxeles, de 0 a 14 000. ¿Cómo se comparan peras con camiones?

Con la pregunta de una madre en la consulta del pediatra. «¿Es alto mi hijo?» El médico no contesta «110 centímetros», contesta «está **muy por encima de lo normal** para su edad». Y del peso dice lo mismo. Ya no son centímetros ni kilos. Son dos cosas que se pueden comparar.

Se hace contando **cuántas desviaciones** está cada valor por encima o por debajo de su media:

$$z = \frac{\text{valor} - \text{media}}{\text{desviación}}$$

Un *z* de 0 es «lo normal». De 2, «muy por encima». De −1, «algo por debajo». Con el gesto más grande de los ochenta:

```text
   tamaño     18,3 grados       media 7,2       desviación 4,4      →    z = 2,5
   píxeles    10 908            media 8 426     desviación 3 298    →    z = 0,8
```

Fue un gesto exagerado, y cambió algo más de lo normal. Una frase con las dos cosas, sin grados ni píxeles.

*(El «Tu turno 1» es esa fórmula, para una tabla entera. Los paréntesis de la resta hacen falta.)*

Se llama **normalizar**. Apréndetelo bien, porque vas a volver a verlo pronto. En el 3.3 comprobarás que, sin esto, a una red no hay quien la entrene.

### 2.2 · Más por más

Ahora viene lo bonito. Coge los dos *z* de cada gesto y **multiplícalos**. Solo mira el signo:

| El gesto | Tamaño | Píxeles | Producto |
|---|---|---|---|
| Grande, y cambia mucho | + | + | **+** |
| Pequeño, y cambia poco | − | − | **+** |
| Grande, y cambia poco | + | − | **−** |
| Pequeño, y cambia mucho | − | + | **−** |

Las dos primeras son «van juntos». Dan más. Las dos últimas, «van cada uno por su lado». Dan menos. Dibuja los *z*, y la nube queda partida en cuatro cuartos:

![Las nubes en desviaciones, partidas en cuatro cuartos. En la mano que obedece, 70 puntos están en los cuartos positivos y 10 en los negativos. En la otra, 34 y 46](imagenes/C3.1_cuatro_cuartos.png)

En la mano que obedece, 70 productos positivos y 10 negativos. Al hacer la media, ganan los positivos por goleada. En la otra, 34 y 46: tiran unos para cada lado y casi **se anulan**.

Y esa media es el número que buscábamos:

$$r = \text{media de } (z_x \cdot z_y)$$

Se llama **correlación**, y se escribe *r*. Vamos a hacerla a mano una vez en la vida, con cuatro gestos:

```text
   tamaño       2       4       6       8        media 5      desviación 2,24
   píxeles      1       3       2       4        media 2,5    desviación 1,12   (en miles)

   z tamaño   −1,34   −0,45    0,45    1,34
   z píxeles  −1,34    0,45   −0,45    1,34
   producto    1,80   −0,20   −0,20    1,80      suma 3,20   entre 4  =  0,80
```

*(El «Tu turno 2» es eso en una línea, usando dos veces tu función del turno 1.)*

### 2.3 · Cómo se lee

Va siempre de −1 a 1.

| *r* | Qué dice |
|---|---|
| Cerca de 1 | Cuando una sube, la otra también |
| Cerca de −1 | Cuando una sube, la otra **baja**. Van igual de juntas, al revés |
| Cerca de 0 | No hay tendencia recta |

La mano que obedece da **0,87**. La otra, **−0,20**.

¿Y por qué no un cero clavado, si no tienen nada que ver? Porque con ochenta gestos, por pura casualidad, siempre sale algo. Lo he probado cuatro mil veces con números inventados: con ochenta datos, dos cosas sin ninguna relación dan entre −0,22 y 0,22. Y con solo **diez**, entre −0,63 y 0,64. Un 0,6 con diez datos no significa nada. Acuérdate la próxima vez que leas un estudio con doce voluntarios.

---

## Parte 3 · Lo que ese número no ve

### 3.1 · La U

![Cinco nubes con su correlación. Las dos suben, 0,95. Van juntas con ruido, 0,57. Nada que ver, menos 0,06. Una sube y otra baja, menos 0,89. Una U perfecta, menos 0,02](imagenes/C3.1_cinco_nubes.png)

Mira la última. Una **U** perfecta. Sabiendo *x*, sabes *y* con toda exactitud: es *x* al cuadrado. No hay relación más estrecha. ¿Y la correlación? **Casi cero.** Por la izquierda baja, por la derecha sube, y se anulan.

Es que la correlación solo busca **rectas**. Correlación cero no quiere decir «no hay relación». Quiere decir «no hay una relación *recta*». La sal en la sopa es una U del revés: ni sin sal ni con medio paquete. En el 3.4, una red aprenderá lo que este número no ve.

### 3.2 · Una errata

Y otra debilidad, esta de mi cosecha. He cogido la nube de la otra mano, la que da −0,20, y le he añadido **un** punto equivocado. Uno, entre ochenta y uno. Como si alguien, al copiar los datos, hubiera puesto un cero de más: un gesto de 200 grados y 200 000 píxeles.

```text
   sin la errata      −0,20
   con la errata       0,94
```

De «nada que ver» a «van clavadas», por **un dedazo**. Ese punto está tan lejos que él solo gana la media. ¿Cómo se descubre? No hay número que te avise. Se descubre **dibujando la nube**. Ves ochenta puntos en una esquina, y uno en la otra punta del papel, y se te enciende la bombilla.

> **La correlación es la media de los productos, con cada cosa medida en desviaciones. Y nunca se mira sin mirar antes la nube.**

---

## Parte 4 · ¿Y si es casualidad?

### 4.1 · Partir por la mitad

Con dos gestos, cualquiera coincide. ¿Cuántos hacen falta para fiarse?

Ya sabes hacerlo. Una mano ajena coincide contigo la mitad de las veces. Coincidir en *todas* tiene una probabilidad de ½ × ½ × ½…, una por instante.

*(El «Tu turno 3» busca con cuántos instantes baja la casualidad de un límite. Es un `while`: empieza en 1 y va sumando mientras siga siendo demasiado fácil. En el hueco va la condición. La función se escribe con `lambda`, que ya viste en P2.3: una receta de una línea.)*

| Para que la casualidad sea menor que… | Instantes |
|---|---|
| una de cada 20 | 5 |
| una de cada mil | 10 |
| una de cada **millón** | **20** |

De mil a un millón, solo el doble. Cada moneda nueva corta la casualidad **por la mitad**. Por eso la mano puede estar tan segura en cuatro segundos.

La celda lo comprueba contando. De 100 000 manos ajenas, ¿cuántas coinciden en los doce instantes? La cuenta dice 24. Salen 27.

### 4.2 · El que busca mucho

Doce coincidencias son una entre 4096. ¿Seguro que no puede ser casualidad?

Depende de **en cuántos sitios mires**. La foto tiene 172 800 píxeles. Si cada uno tirase su moneda, unos **cuarenta** coincidirían contigo las doce veces. Sin tener nada que ver.

Es la mano ajena pintada de amarillo de P3.1. Y es el señor que acierta la lotería y escribe un libro con su método. Si un millón de personas compran un número cada una, alguna acierta. Y esa es la única que escribe el libro.

Quien prueba mil cosas y solo cuenta la que funcionó, siempre encuentra algo. ¿El remedio? Volver a probar **solo esa**, con datos nuevos. Si era de verdad, se repite.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Contar en desviaciones, multiplicar, y hacer la media. Y tres avisos: una U no se ve, una errata engaña, y quien mira en muchos sitios siempre encuentra.
>
> A la vuelta despertamos al gallo.

---

## Parte 6 · Los helados y los ahogados

### 6.1 · Una correlación preciosa

Cuatro años en la costa. Cada punto es un día. Cuantos más helados se venden, más rescates hay en la playa. La correlación es de **0,81**. ¿Prohibimos los helados?

El programa que ha inventado estos datos está hecho para que **ni los helados influyan en los rescates, ni al revés**. Y aun así, mira:

![A la izquierda, la nube de helados y rescates, coloreada según el calor: los días fríos abajo a la izquierda, los calurosos arriba a la derecha. A la derecha, solo los días de 28 a 31 grados: una bola sin ninguna tendencia](imagenes/C3.1_los_helados.png)

A la izquierda he pintado cada día según **el calor** que hacía. Azul, frío. Rojo, bochorno. Y se cae el teatro. Con calor se venden helados. Con calor la gente se baña. Las dos cosas suben porque las empuja la misma mano. Es la **música** de P3.1. Se llama **causa común**.

A la derecha, solo los días *igual de calurosos*, de 28 a 31 grados. La correlación baja a **0,09**. Nada. Cuando no hay diferencia de calor, los helados dejan de ahogar a la gente.

Es una manera de descubrir el engaño. **Si se te ocurre pensar en el calor.** ¿Y si no se te ocurre? Ese es el problema de verdad. El gallo no ha oído hablar de la rotación de la Tierra.

### 6.2 · La grasa milagrosa

Ahora en una fábrica, donde esto cuesta dinero. Llega un comercial con una grasa nueva. Un encargado la prueba en algunos robots. Al cabo de un año, los de la grasa nueva tienen **9,6 averías menos** que los otros. Compramos toneladas. ¿No?

*(El «Tu turno 4» es esa cuenta: las averías medias de los que llevan grasa **menos** las de los que no. `averias[grasa]` y `averias[~grasa]`.)*

![Averías según la edad del robot. Cuando reparte el encargado, solo llevan grasa los robots de menos de 4 años, que se averían menos. Cuando reparte una moneda, hay robots con grasa de todas las edades, y las dos medias son iguales](imagenes/C3.1_la_grasa.png)

La grasa **no hace nada**. Mira la figura de la izquierda. El encargado, sin mala intención, se la puso a sus favoritos: los robots nuevos. Y los nuevos se estropean menos por ser nuevos. Los de la grasa tenían 2,1 años de media; los otros, 6,9. (Alguna avería sale negativa porque son robots de mentira, con su ruido.)

Ahora la de la derecha. Los mismos robots, la misma grasa. Pero esta vez no elige nadie: **una moneda por robot**. Diferencia: 0,4. O sea, nada. Se acabó el milagro.

### 6.3 · La magia de la moneda

¿Qué ha hecho la moneda? Repartir las edades. 5,1 años a un lado, 5,0 al otro. Pero fíjate bien, que aquí está lo grande. **También ha repartido todo lo demás.** Los que están al sol y los que están a la sombra. Los que trabajan de noche. Los que llevan un tornillo flojo que nadie ha visto. Todo lo que influye, lo sepas o no, ha quedado mitad y mitad. Así que al restar se anula. Y lo único que distingue a los dos grupos es la grasa.

No hace falta conocer las causas ocultas. **El azar las vence sin conocerlas.**

A eso se le llama **experimento aleatorio**, y es como se prueban los medicamentos. Y ahora mira tu función `efecto`, y mira la función `mando_de` de P3.1. Los que sí menos los que no. Los instantes en que me moví menos los demás. **Son la misma resta.** La mano estaba haciendo un ensayo clínico en cada uno de sus 172 800 píxeles.

¿Y el gallo? Una noche a cara o cruz: si sale cruz, el gallo duerme en el sótano. Al cuarto día, sale el sol sin él. Pobre animal.

> **Para saber si A causa B, cambia A tú, a cara o cruz, y mira B.**

---

## Parte 7 · Cazar al que me imita

En P3.1 había una tramposa que te imitaba con un instante de retraso. La descartamos, porque coincidía poco. Pero ¿podemos **demostrar** que nos imita?

Sí: comparando lo que vi *ahora* con lo que hice *antes*. Es el hombre del martillo, de P2.3. Se deslizan las dos tiras y se mira dónde encajan:

```text
   retraso 1

   yo         sí  no  no  sí  sí  no  ·          le quito el último
   visto       ·  sí  no  no  sí  sí  no         le quito el primero
```

*(El «Tu turno 5» son los dos recortes. `visto[retraso:]` quita los primeros. `yo[:len(yo) - retraso]` quita los últimos. Así las dos tiras miden lo mismo, y cada orden queda enfrente de lo que se vio un rato después.)*

![Correlación de cada mano con mis órdenes según el retraso que se prueba. La mía tiene un pico de 1 en el retraso cero. La que me imita, un pico de 1 en el retraso uno](imagenes/C3.1_dos_picos.png)

Cada una tiene su pico. La mía, en el 0. La imitadora, en el 1. Y **el sitio del pico es el retraso**. Con esto se mide lo que tarda cualquier cosa: el ojo del tema 2.3, el eco de un murciélago, el radar de un coche.

Y ahora un apunte incómodo. La imitadora **sí está causada por ti**. Pásale la prueba de la moneda: si te mueves, ella se moverá. La mandas, y no es tuya. Lo único que separa tu cuerpo de alguien que te sigue el juego es **un instante**.

A los niños pequeños les encanta que los imiten. Dan un golpe en la mesa, tú das otro, y se parten de risa. Yo creo que están haciendo esta gráfica. Hay algo ahí fuera que responde a lo que hago, pero tarde. No soy yo. Entonces… **hay alguien más**.

---

## Parte 8 · Los tropiezos de siempre

| El tropiezo | Qué pasa | Cómo es |
|---|---|---|
| «Van juntas, luego una causa la otra» | Se compra grasa que no sirve | Puede haber un calor detrás |
| «Correlación cero, luego no hay relación» | Se pierde una U | Solo busca rectas. **Dibuja** la nube |
| Buscar en mil sitios y contar solo el que salió | Maravillas que no se repiten | Prueba otra vez **solo ese**, con datos nuevos |
| Dejar que alguien elija el grupo de prueba | El favorito siempre gana | Que elija una moneda |
| Quedarse con los que terminaron | Los aviones de Wald, de C2.5 | Cuenta también los que se fueron |

---

## Parte 9 · Lo que está simplificado

- **Solo dos cosas a la vez.** Con tres o más hacen falta otras herramientas. La primera, una recta con varias entradas, llega en el 3.3.
- **La moneda no siempre se puede tirar.** No vas a hacer fumar a la mitad de un pueblo para ver qué pasa. Hay toda una ciencia para sacar causas sin experimento, y es difícil.
- **Exigir el 100 %** funciona en un simulador. ¿Y con una cámara de verdad, que se equivoque una de cada veinte veces? He echado la cuenta. Tu propia mano sacaría un 12 de 12 solo el **54 %** de las veces: la mitad de los días dirías «ninguna». Hay que aflojar el listón y alargar la prueba. Pidiendo **18 de 20**, reconoces la tuya el 92 % de las veces, y una ajena solo cuela una de cada cinco mil. Con un ojo peor, más instantes. Nunca menos exigencia a secas.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques anteriores son los de P3.1.

| Orden | Qué hace |
|---|---|
| `gestos_de_distinto_tamano(cuantos, semilla)` | Sortea un destino y hace solo una parte del camino, para que haya gestos de todos los tamaños |
| `verano(dias, azar)` | Inventa un calor por día, y con él, los helados y los rescates, cada uno con su ruido |
| `fabrica(robots, azar, repartir)` | A cada robot, una edad y unas averías que **solo** dependen de la edad |
| `nube(…)` | Un punto por pareja de datos |

| En las celdas | Qué es |
|---|---|
| `(calor > 28) & (calor < 31)` | Las dos cosas a la vez. `&` es «y», entre tablas |
| `plan + 0.0` | Convierte síes y noes en unos y ceros |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Correlación | De −1 a 1: cuánto van juntas dos cosas, en línea recta |
| Normalizar | Contar cada valor en desviaciones respecto a su media. El pediatra |
| Causa común | Una tercera cosa que mueve a las otras dos. La música, el calor |
| Experimento aleatorio | Decidir a cara o cruz quién recibe el cambio |
| Efecto | La media de los que lo reciben, menos la de los que no |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller, gestos grandes y pequeños | Recuadro y Parte 1 |
| 3. La correlación | Partes 2 y 3 |
| 4. ¿Y si es casualidad? | Partes 4 y 5 |
| 5. Los helados y los ahogamientos | Parte 6 |
| 6. Descubrir al que me imita | Parte 7 |
| 7 y 8. Errores típicos y simplificado | Partes 8 y 9 |
| 9 y 10. Por dentro y palabras | Partes 10 y 11 |

Una hora y tres cuartos. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: un gallo en un sótano, a oscuras, con el pico cerrado. Y arriba, por primera vez en su vida, amaneciendo sin él.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La mano ya sabe **que** manda. En P3.2 querrá saber **cuánto**: si doblo este motor diez grados, ¿a qué píxel irá la yema? La respuesta es la máquina de aprender más pequeña que existe. Tiene dos números. Se llama *recta*, y es la abuela de todas las redes. Si algo de hoy no te ha entrado, vuelve a la grasa. En esa historia están la correlación, la causa común y la moneda, las tres.
