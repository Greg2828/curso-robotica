# Carta del cuaderno C6.5

## La moto y el coche de línea

*Para leer antes de abrir `C6.5_coches_y_autobuses.ipynb`. Va después de la carta de P6.5.*

---

Querido nieto:

Para ir del pueblo a la capital había dos maneras.

Una era la **moto** de mi primo. Salía cuando quisieras. Llevaba a uno, a dos si te apretabas, y una vez llevó a tres y una gallina.

La otra era el **coche de línea**. Cincuenta plazas. Salía a las siete, y ni un minuto antes. Y daba igual que fueras tú solo o la banda de música entera: tardaba lo mismo.

Para ir al médico, la moto. Para la feria, el coche de línea. Nadie discutía cuál era **más rápido**. Habríamos mirado raro al que lo preguntara. Dependía de cuántos íbamos.

Pues con los ordenadores se discute todos los días. «Ponlo en la tarjeta gráfica, que va más rápido». A veces sí. A veces va **más lento**. Hoy sabrás cuándo.

La carta se lee en una hora corta. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P5.6 y P6.5:** un procesador con cuatro núcleos hace cuatro trabajos a la vez, si se pueden separar.
>
> **De C0.4:** el error de una media baja con la **raíz**. Cuatro veces más pruebas, la mitad de error.

---

## Parte 1 · El muro

En P6.5, con cuatro núcleos la mano iba 3,6 veces más rápido. No 4.

Parece poca cosa. Con cuatro trabajadores, lo es.

> **¿Y con cuatro mil?**

---

## Parte 2 · Mil pintores

### 2.1 · La hora que no se quita

Pintar una habitación. Una hora de ir a comprar la pintura, y nueve de pintar. Un pintor tarda 10 horas.

¿Y nueve pintores? Pintan en una hora. Pero la pintura hay que ir a comprarla igual. **Dos** horas.

¿Y mil? Pintan en medio minuto. Más la hora de la compra. Una hora y medio minuto. Has contratado a 991 pintores más, y has ganado una hora.

Todo trabajo tiene una parte que **no se reparte** y otra que **sí**:

$$\text{tiempo} = \text{fijo} + \frac{\text{repartible}}{\text{trabajadores}}$$

Es la **ley de Amdahl**, de 1967. Gene Amdahl diseñaba ordenadores, y la contó para enfriarles los ánimos a los que querían arreglarlo todo poniendo más.

*(El «Tu turno 1» es esa línea. Con 1 fija y 9 repartibles, un pintor tarda 10 y nueve tardan 2.)*

### 2.2 · El techo

![Cuántas veces más rápido va un trabajo según los trabajadores, para cuatro tipos de trabajo. Con cuatro trabajadores las cuatro líneas van casi juntas. Con cuatro mil, la que lo reparte todo llega a 4096, la de 1 de cada 100 se para en 98, la de 5 en 20 y la de 20 en 5](imagenes/C6.5_mil_pintores.png)

Mira el lado izquierdo. Con cuatro trabajadores, las cuatro rayas van juntas. No notas la diferencia.

Mira el derecho. Con cuatro mil, la diferencia es **todo**.

Si 5 de cada 100 no se reparten, no pasarás **nunca** de 20 veces. Aunque llenes un edificio de ordenadores. El techo se calcula de cabeza: 100 entre lo que no se reparte. Con 5, veinte. Con 20, cinco.

### 2.3 · La Raspberry

Hice la cuenta al revés. En P6.5, la Raspberry iba 1,9 veces más rápido con dos núcleos y 3,6 con cuatro. ¿Qué parte **no se reparte** ahí?

Sale entre 4 y 5 de cada 100. Preparar los mundos, juntar los resultados. Así que esa mano, así programada, tiene el techo por las 20 o 25 veces. Le pongas lo que le pongas.

> **Antes de comprar trabajadores, mira qué parte no se reparte.**

---

## Parte 3 · La moto y el coche de línea

### 3.1 · Listos y muchos

Un **procesador** tiene pocos núcleos, y muy listos. Cuatro en la Raspberry. Dieciséis en un buen ordenador. Cada uno va por su cuenta, hace lo suyo y no espera a nadie. Es la moto.

Una **tarjeta gráfica** tiene miles de núcleos, y sencillos. Y no van por libre. Van en grupos de 32, y en cada momento los 32 hacen **la misma cuenta**, cada uno con sus números. Es el coche de línea.

Nació para pintar videojuegos: la misma cuenta para millones de puntos de la pantalla. Y un día alguien cayó en que entrenar redes, o simular miles de manos, es exactamente eso. La misma cuenta, muchísimas veces.

### 3.2 · ¿Cuántos viajes?

Cada viaje lleva `plazas` personas y tarda `viaje`. Y antes del primero hay que `preparar`. ¿Cuántos viajes hacen falta?

La gente entre las plazas, y **hacia arriba**. Que nadie se quede en tierra. Con 50 plazas, para 51 personas hacen falta **dos** coches, y el segundo va casi vacío.

```text
preparar 10, cada viaje 5, 50 plazas:
   1 persona:     10 + 5 · 1 = 15
   50 personas:   10 + 5 · 1 = 15
   51 personas:   10 + 5 · 2 = 20
```

*(El «Tu turno 2»: `preparar + viaje * np.ceil(gente / plazas)`. `ceil` es «techo» en inglés: redondea hacia arriba. Esos tres son los del corrector.)*

![Lo que tarda cada uno según los viajeros. La moto sube desde el principio. El coche de línea es plano hasta 4096 viajeros. Se cruzan entre 64 y 256](imagenes/C6.5_la_moto_y_el_coche_de_linea.png)

Los números del cuaderno son inventados. La **forma** es la de verdad. La azul sube desde el principio. La verde es **plana**. Llevar a uno le cuesta lo mismo que llevar a cuatro mil.

Por eso una tarjeta medio vacía es dinero tirado. Y por eso, para **una** mano, gana tu procesador.

> **El procesador es rápido con poco. La tarjeta es rápida con mucho de lo mismo.**

### 3.3 · Un respiro

> **Buen sitio para parar.** Lo que no se reparte pone el techo. El procesador es una moto y la tarjeta es un coche de línea: cuál gana depende de cuántos vais.

### 3.4 · Las paradas

Hay otra pega. En la moto, vas a tu puerta. En el coche de línea, si uno quiere bajar en la fuente y otro en el cementerio, el coche para en la fuente **y** en el cementerio. Y los dos esperan en los dos sitios.

En las cuentas pasa igual. «Si el cubo toca, haz esto; si no, lo otro». En un grupo de 32 manos, unas tocan y otras no. La tarjeta hace **las dos cosas** para las 32, y luego tira lo que no vale. ¿Te suena el `torch.where` de P6.5? Hacía justo eso.

Los contactos son lo que más le cuesta. Y una mano que sujeta un cubo es todo contactos.

---

## Parte 4 · ¿Cuántas manos hacen falta?

Vale. Puedo tener 4.096 manos. ¿Aprende 64 veces mejor que con 64?

No. La nota media de un montón de intentos se equivoca según la **raíz**:

$$\text{error} = \frac{\text{lo que varía un intento}}{\sqrt{\text{intentos}}}$$

| Manos | La raíz | Error de la nota |
|---|---|---|
| 16 | 4 | 0,10 |
| 64 | 8 | 0,05 |
| 256 | 16 | 0,025 |
| 1.024 | 32 | 0,0125 |
| 4.096 | 64 | 0,006 |

Con 64 manos te equivocas en 5 puntos de cada 100. Para bajar a la mitad, **cuatro** veces más. El cuaderno comprueba la fórmula tirando moneditas, dos mil veces, y clava los cinco números.

*(El «Tu turno 3»: `varia / np.sqrt(intentos)`.)*

Pasar de 1.024 a 4.096 te baja el error de 1,3 puntos a 0,6. ¿A quién le importa? Con tanta mano sobrante hay ideas mejores que afinar la media. Probar más posturas distintas. Más pesos. Más roces.

Y tropezarse con lo raro. Un truco que sale una vez de cada mil, con 64 manos lo ves en 6 de cada 100 vueltas. Con 4.096, en 98.

> **Lo que cambia con miles de manos no es lo bien que mides. Es lo que te atreves a buscar.**

---

## Parte 5 · Un reloj con siete cifras

### 5.1 · Números cortos

Las tarjetas hacen las cuentas con números **más cortos**. Tu procesador usa unas 16 cifras. La tarjeta, 7.

Con siete cifras se mide un campo de fútbol con un error de una centésima de milímetro. Parece de sobra.

Pongamos a prueba un reloj. Suma 4 milésimas de segundo cada vez, como el simulador. Uno con cifras largas y otro con cortas.

*(El «Tu turno 4» es escribir el corto: `np.float32(0.004)`. El 32 son los bits. El largo es `float64`.)*

A la décima de hora, clavados. A la hora, el corto va 26 segundos atrasado. A las diez horas, **13 minutos**.

### 5.2 · Las migas

No es que sume mal. Es que **no le caben**.

Cuando el reloj ya marca 30.000 segundos, gasta cinco cifras en el 30.000. Le quedan dos para los decimales. Y le llega un 0,004. ¿Dónde lo mete? Lo redondea. Pierde una miga. Y son nueve millones de sumas.

Es echar una cucharadita de agua en un pantano y mirar la marca de la pared.

### 5.3 · Lo dejé andando

El cuaderno para a las diez horas. Yo lo dejé dos días. Me picó la curiosidad:

![Lo que marca el reloj de siete cifras contra las horas de verdad. Va casi bien hasta las 18 horas, un poco atrasado. Luego corre casi al doble. A las 28 horas de verdad, marcando 36, se para y ya no vuelve a andar](imagenes/C6.5_el_reloj_que_se_para.png)

Hasta las 18 horas se atrasa. A partir de ahí, de repente, **corre**. Casi al doble. Y a las 28 horas de verdad, cuando él marca las 36 y pico… **se para**. Para siempre. Le sigues sumando 4 milésimas, millones de veces, y no se mueve.

¿Qué ha pasado? Es la regla de los escalones. Con siete cifras, un número grande solo puede dar **saltos**. Hacia las 18 horas, el salto más pequeño que le cabe es de 8 milésimas. Le das 4, y redondea a 8. Corre. Más adelante, el salto más pequeño es de 16. Le das 4, y 4 está más cerca de 0 que de 16. Redondea a **nada**.

Un robot que lleve la hora así funciona perfecto en la demostración. Y a las 28 horas, un martes de madrugada, se queda tieso.

¿La cura? No acumular lo diminuto sobre lo enorme. Se cuentan los **pasos**, que son un número entero, y se multiplica al final. Lo probé con las mismas siete cifras: a las 24 horas, el error es de una centésima de segundo.

### 5.4 · Dos cubos que se separan

En una mano que sujeta un cubo pasa algo parecido, y más deprisa. Dos simulaciones **idénticas**, una con cifras largas y otra con cortas, se separan enseguida. Un contacto llega una millonésima antes, empuja distinto, y ya van por su lado.

Tú esto ya lo has visto. ¿Te acuerdas de que mi mano de P6.1 encontró otro agarre que la del cuaderno, con la misma semilla? Era esto.

¿Está mal una de las dos? No. Las dos son creíbles. No esperes el **mismo resultado**. Espera el **mismo porcentaje** de aciertos.

(Un aviso pequeño. El cuaderno dice que «por eso el hito de P6.5 compara porcentajes». No es así. El hito pide que salga igual **número a número**, y puede pedirlo, porque las dos veces lo hace el mismo procesador con las mismas cifras. Lo que compara porcentajes es el apartado 6, el de la tarjeta.)

---

## Parte 6 · ¿Y la cámara?

Hoy no sale en el cuaderno, y merece una línea. Una foto son miles de puntos, y a todos se les hace la misma cuenta. Es la carga perfecta para el coche de línea. Por eso las tarjetas se llaman **gráficas**. Mover la mano les cuesta, por las paradas. Hacer fotos es lo suyo.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Simular una sola mano en la tarjeta | Va más lento que en tu procesador | Mínimo, cientos a la vez |
| Traer los resultados de vuelta a cada paso | El viaje cuesta más que la cuenta | Tráelos una vez, al final |
| Medir la primera vez | La primera incluye montarlo todo | Mide la segunda |
| Gastar toda la potencia en afinar una media | Se gana con la raíz | Úsala para probar más cosas distintas |

---

## Parte 8 · Lo que está simplificado

**Las tarjetas también tienen niveles**, memorias lentas y rápidas, y muchos detalles que aquí no salen.

**El consumo.** Una tarjeta grande gasta como un radiador. Si la tienes una hora encendida para lo que tu procesador hace en dos, piensa si compensa.

---

## Parte 9 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| En el «Tu turno 2», con 50 personas sale 15 y con 51 sale 15,1 | Falta el `np.ceil`. No existe el 1,02 de un viaje |
| En el «Tu turno 4» dice que es `float64` | Has escrito `np.float64`, o solo `0.004`. Es `np.float32(0.004)` |
| La última celda tarda | Suma nueve millones de veces. Unos segundos |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Núcleo | Cada trabajador de un procesador |
| GPU, tarjeta gráfica | Miles de núcleos sencillos que hacen la misma cuenta a la vez |
| Ley de Amdahl | La parte que no se reparte pone el techo |
| Lote, *batch* | Cuántas cosas van juntas en cada viaje |
| `float32`, `float64` | Números de unas 7 cifras, y de unas 16 |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Mil pintores no pintan en un minuto | Partes 1 y 2 |
| 3. El coche y el autobús | Parte 3 |
| 4. ¿Cuántas manos hacen falta? | Parte 4 |
| 5. Menos decimales | Parte 5 |
| 6 y 7. Errores típicos y lo simplificado | Partes 7 y 8 |
| 8. Palabras nuevas | Parte 10 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: una moto con tres y una gallina, adelantando a un coche de línea vacío.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Se acabaron las cuentas de tiempo. En P6.6 la mano va a hacer algo que lleva toda la etapa deseando: **girar** el cubo entre los dedos, sin que se le caiga. Si hoy algo se te resiste, será la ley de Amdahl. No la mires con ordenadores. Mírala con una cena: puedes poner a diez a pelar patatas, pero el horno tarda lo que tarda.
