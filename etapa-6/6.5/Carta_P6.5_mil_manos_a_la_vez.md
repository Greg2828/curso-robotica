# Carta del cuaderno P6.5

## El trébol de cuatro hojas

*Para leer antes de abrir `P6.5_mil_manos_a_la_vez.ipynb`. Va después de la carta de C6.4.*

---

Querido nieto:

Doña Rosario se jubilaba, y quisimos regalarle un trébol de cuatro hojas.

Mi hermano y yo nos pasamos una tarde entera en el prado, a cuatro patas. Ni uno. Volvimos con las rodillas verdes.

Al día siguiente fuimos **toda la escuela**. Sesenta críos, a la vez, cada uno en su trocito. A los diez minutos, un grito. Lo encontró la hija de Blas.

¿Buscábamos mejor? No. Buscábamos igual de mal. Pero sesenta a la vez se **tropiezan** con lo que uno solo no ve en una semana.

Quédate con lo que habría pasado si el regalo hubiera sido un trébol de **tres** hojas. Sesenta críos en el prado, y a los dos segundos, sesenta tréboles. ¿Para qué habrían ido sesenta? Con uno sobraba.

Hoy van las dos cosas. Cómo se ponen mil manos a trabajar a la vez. Y para qué sirve, y para qué no. La segunda parte es la que casi nadie cuenta.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P5.6:** un procesador tiene varios núcleos, y cada uno puede llevar sus dedos.
>
> **De P6.1:** la nube que se encoge prueba muchas, se queda con unas pocas y vuelve a probar alrededor.
>
> **De P6.3:** el mejor agarre encierra el cubo. Así aguanta aunque resbale.

---

## Parte 1 · El muro

En P6.1 la mano aprendió con 768 intentos. En P6.3, con 1.280.

Las manos que salen en los vídeos han necesitado **miles de millones**. A un intento por segundo, mil millones son 32 años.

> **¿Cómo caben?**

No esperando más. Haciendo muchos a la vez.

---

## Parte 2 · En fila, o a la vez

### 2.1 · Segundos de mano

Un intento dura unos 2 segundos **dentro** del simulador. ¿Cuánto tarda de verdad? Vamos a contar en segundos de mano por cada segundo de reloj. Si sale 100, es que en un segundo tuyo la mano vive cien.

```text
100 manos · 2 segundos cada una = 200 segundos de mano
tardas 4 segundos de reloj
200 / 4 = 50
```

*(El «Tu turno 1» es esa cuenta: `manos * segundos / reloj`.)*

### 2.2 · Repartir

En la Raspberry, según el cuaderno:

| Núcleos | Segundos de mano por segundo |
|---|---|
| 1 | unos 60 |
| 2 | 1,9 veces más |
| 4 | 3,6 veces más |

Ya un núcleo solo es asombroso: vive un minuto en cada segundo. Con cuatro, más de tres minutos y medio.

¿Por qué no 4 veces justas? Porque hay una parte que no se reparte: preparar los mundos, juntar los resultados. En la carta de C6.5 le ponemos nombre.

Pero la línea importante es la última que sale en pantalla. El resultado es **el mismo, número a número**. Repartir no cambia nada de lo que pasa. Solo **cuándo** acaba.

---

## Parte 3 · La misma línea para todos

### 3.1 · El sargento

Una tarjeta gráfica no tiene 4 núcleos. Tiene miles. Pero van en formación: en cada momento, todos hacen **la misma cuenta**, cada uno con sus números.

Para mandarles hay que hablar de otra manera. Un padre dice: «Luis, ponte los zapatos. Ana, ponte los zapatos. Juan, ponte los zapatos». Un sargento dice: «**Zapatos**».

En vez de «para cada una, haz esto», se escribe «haz esto **a todas**».

Eso ya lo sabes hacer. `alturas + 1` le suma 1 a una lista entera. Hoy se escribe así un simulador completo. Pequeño: pelotas que caen y botan.

### 3.2 · Cien mil pelotas

Un paso de física, para todas a la vez. Son las dos líneas de P1.2:

- La gravedad les quita velocidad: `velocidades - 9.81 * PASO`.
- La velocidad les cambia la altura: `alturas + velocidades * PASO`.

A mano, con las dos pelotas del corrector y un paso de 0,002:

```text
                 pelota 1                    pelota 2 (a punto de botar)
velocidad      0 − 0,0196 = −0,02          −2 − 0,0196 = −2,02
altura         1 − 0,00004 = 1,00           0,001 − 0,004 = −0,003
¿bajo tierra?  no                           sí: la altura cambia de signo,
                                            y la velocidad, −0,8 · −2,02 = 1,62
```

*(El «Tu turno 2» son esas dos líneas, y en ese orden. El bote ya está puesto con `torch.where`. Es un «si esto, aquello» para todas a la vez.)*

### 3.3 · Lo que cuesta llamar al sargento

Mira la primera fila de la tabla que sale. Con **una** pelota, la manera nueva es muchísimo **más lenta**. Encargarle una cuenta a la biblioteca cuesta un rato fijo, sea para una pelota o para diez mil. Con cien, todavía no compensa. Con 10.000, va unas 20 veces más rápido.

Montar una formación para decirle «zapatos» a un crío es una tontería.

> **No se programa «para cada una». Se programa «para todas».**

### 3.4 · Un respiro

> **Buen sitio para parar.** Se cuenta en segundos de mano por segundo de reloj. Repartir entre núcleos no cambia el resultado, solo la espera. Y para mover miles de cosas a la vez se escribe una sola orden para todas.

---

## Parte 4 · ¿Para qué quiero mil?

Vale. Caben mil manos. ¿Aprende mil veces mejor?

El cuaderno repite P6.1 con 64, con 256 y con 1.024 manos por vuelta. Cinco vueltas. De cada vuelta se queda con **una de cada ocho**.

*(El «Tu turno 3»: `np.argsort(-notas)[:len(notas) // 8]`. Las dos barras `//` dividen sin decimales.)*

Lo repetí yo, y salió esto:

| Manos | Aguantan, vuelta a vuelta (de cada 100) | Empatan con un diez, al final | Se queda con |
|---|---|---|---|
| 64 | 47, 62, 77, 92, 95 | 61 | 8 |
| 256 | 54, 62, 72, 79, 88 | 223 | 32 |
| **1.024** | 52, 69, 78, 82, 88 | **903** | 128 |

Con 1.024 tarda **quince veces más** que con 64. Y acaba en el mismo sitio.

¿Por qué? Mira la columna de los **empates**. Este examen es fácil. Más de la mitad saca la nota máxima. De 1.024, hay que elegir a las 128 mejores, y hay cientos con un diez. ¿A cuáles eliges? A ciegas.

Son sesenta críos buscando un trébol de tres hojas. Tener más manos solo te da más empatadas.

> **Antes de pedir más manos, mira si el examen distingue a las buenas de las regulares.**

---

## Parte 5 · Lo raro

### 5.1 · Un examen que casi nadie aprueba

Pongamos uno difícil de verdad. Un cubo de jabón mojado, con roce 0,06. De 400 gramos. Y a empujones de 4 newtons.

Se prueban 1.536 posturas **al azar**. Con el cubo de siempre aguantan más de la mitad. ¿Y con el difícil?

| | Aguantan, de 1.536 | De cada mil |
|---|---|---|
| El de siempre | 879 | 572 |
| El difícil | **41** | **27** |

Veintisiete de cada mil. Ahí están los tréboles de cuatro hojas.

### 5.2 · Al menos una

Si algo sale con probabilidad $p$, ¿qué probabilidad hay de verlo **al menos una vez**, con muchas manos?

Preguntarlo así es un lío. Una, o dos, o tres, o… Se pregunta **al revés**. ¿Qué probabilidad hay de que fallen **todas**? Que falle una es $1 - p$. Que fallen todas, eso multiplicado por sí mismo tantas veces como manos. Y lo contrario es lo que buscas:

$$1 - (1 - p)^{\text{manos}}$$

Con una moneda y dos tiradas: 1 − 0,5 · 0,5 = **0,75**.

*(El «Tu turno 4» es esa línea, y ese es el número del corrector. En Python, la potencia es `**`.)*

Con las 27 de cada mil del cuaderno:

| Manos | Probabilidad de ver aunque sea una |
|---|---|
| 16 | 0,35 |
| 64 | 0,83 |
| 256 | 0,999 |

Con 16 manos, dos de cada tres veces no verías **ninguna**. Y de lo que no se ve, no se aprende. Todas sacan la misma mala nota, y no hay mejores que elegir.

Para eso sirven mil manos. Para **tropezarse** con lo que casi nunca pasa.

### 5.3 · Aprender con lo difícil

Entonces, que aprenda directamente con el cubo difícil. En el cuaderno, con **64** manos y cinco vueltas. Y luego se examina a las cuatro con los dos cubos:

| Aprendió con… | El de siempre | El difícil |
|---|---|---|
| 64 manos, cubo fácil | 100 | 5 |
| 256 manos, cubo fácil | 100 | 9 |
| **1.024** manos, cubo fácil | 100 | **0** |
| 64 manos, cubo **difícil** | 100 | **100** |

Quien mirase solo la primera columna diría que da lo mismo. Cien, cien, cien y cien.

La segunda las separa. Y mira quién saca el cero. La de mil manos.

La que practicó con lo difícil aprueba los dos exámenes. Y ha tardado **4 segundos**, no 60.

### 5.4 · Un momento

¿No habíamos dicho que con 64 manos era fácil no ver ninguna buena? Sí. Y mira cómo empezó: en la primera vuelta, **0** de cada 100.

La salvó la nota. Da puntos por aguantar **un rato**. La que lo sostiene medio segundo gana a la que lo suelta enseguida, y por ahí empieza a subir. Lo viste en P6.1, con el cuarto de puño.

### 5.5 · Lo que probé yo

El cuaderno deja dos preguntas sin contestar. ¿Y **mil** manos con el examen **difícil**? ¿Y si la nota fuera de todo o nada?

Seis niños distintos con cada receta (tres, con mil manos, que tardan lo suyo). Todos practicando con el cubo difícil. Lo que aguanta cada uno al final, de cada 100:

![Cada punto es una mano que ha aprendido. Si puntúa el rato, con 64 y con 256 manos casi todas acaban arriba, y con mil, las tres en cien. Si es todo o nada, las hay que se quedan en cero, en 33 y en 45, y también una con 256 manos](imagenes/P6.5_la_suerte.png)

Las **verdes** contestan a la primera pregunta. Con pocas manos sale bien casi siempre. *Casi.* Hay una que se queda en 59. Con mil, las tres veces, cien. Ahí está para qué sirven: no para hacerlo **mejor**, sino para no depender de la suerte.

Las **rojas** son más serias. Con todo o nada, y 64 manos, a tres de los seis les va fatal. A uno, cero. Y con 256, que casi seguro que ven alguna buena, **todavía** hay uno que se queda en cero.

¿Cómo, si la ha visto? Porque se queda con una de cada ocho: con 32. Si solo aguantaron cuatro, las otras 28 las coge a ojo, entre las que han fallado. Y las cuatro buenas se pierden en el montón. Es encontrar un trébol de cuatro hojas y guardarlo en un saco de hierba.

La nota que da puntos por el rato no tiene ese problema. Hasta entre las malas sabe cuál es la **menos** mala.

---

## Parte 6 · Con tarjeta gráfica

MuJoCo tiene un hermano que corre en las tarjetas de NVIDIA: **MuJoCo Warp**. La misma mano y el mismo cubo, con miles de copias que avanzan a la vez.

La celda solo hace algo si hay tarjeta. En la Raspberry no la hay, y se la salta sola. Y el cuaderno avisa con honradez: está escrita con la documentación delante y **no se ha podido probar**. Si un día la pruebas en Colab y se queja, no es culpa tuya. El hito no la necesita.

Si te asomas a leerla, busca una línea: `wp.ScopedCapture()`. **Graba** un paso de física, y luego lo repite sin volver a prepararlo todo. Es lo de llamar al sargento una vez, y no diez mil.

---

## Parte 7 · Lo que ve la mano

Mover mil manos es una cuenta. ¿Y hacer mil **fotos**?

| | Cuesta |
|---|---|
| Un paso de física | 0,016 milisegundos |
| Una foto del ojo | 11,8 milisegundos |
| Calcular en qué píxel cae el cubo, con la fórmula de P2.4 | 0,066 milisegundos |

Una foto cuesta lo que **757** pasos de física.

Por eso, en 6.4, el ojo de la mano calculaba el píxel con la fórmula, en vez de hacer la foto. Y por eso casi todas las manos que has visto en vídeos aprendieron **a ciegas**, o sabiendo dónde estaba todo. La vista llegó después.

En 7.7 harás justo eso: una mano que lo sabe todo enseña a otra que solo ve.

---

## Parte 8 · La mente del robot

### 8.1 · Dieciséis ángulos

¿Qué hace distinto la que aprendió con lo difícil? No lo dice. Solo hay 16 ángulos. El cuaderno los pone al lado de los de las otras.

En ese dibujo, dobla mucho más el **anular**: 187 grados entre los tres nudillos, contra 119 y 149. ¿Aguanta **por eso**?

Cuidado. Cambian los 16 motores a la vez. Mirar una gráfica no dice cuál importa. Es como ver que los que madrugan ganan más, y comprarse un gallo. Para saberlo hay que tocar **uno** y ver qué pasa. Lo harás en 6.8.

Lo que sí se ve es otra cosa. No hay **una** manera buena de coger un cubo. Hay muchas. Y con un examen fácil, la nube se queda en cualquiera.

### 8.2 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Lo que le ha pedido el examen. Ni un gramo más |
| ¿Qué cree que pasará? | Nada |
| ¿De qué duda? | De nada. Con un cien en la mano, no hay por qué dudar |
| ¿Qué mira? | Nada |
| ¿Dónde lo tiene guardado? | En 16 números, aunque hayan probado mil manos |

---

## Parte 9 · Dónde está hoy el aprendizaje

Mil manos no son mil mentes. Son **una**, que se entera de mil cosas a la vez. Todas prueban, y las notas de todas mueven el mismo centro.

**¿Y una persona?** Nadie puede vivir mil infancias a la vez. Es la mayor diferencia entre cómo aprende un robot simulado y cómo aprende un niño. El niño saca muchísimo de **muy poco**. Tú tiraste la cuchara al suelo unas doscientas veces, y te sobró para entender la gravedad. (Las recogió tu madre.)

**Dónde falla la comparación.** El robot lo compensa a base de cantidad. Funciona, y no es muy elegante. Lo que viste en 5.11, imaginar, y en 6.4, acordarse, van en la otra dirección: sacar más de cada intento.

---

## Parte 10 · El hito

**Mismo acierto, en menos tiempo.** Se piden tres cosas:

- Las mismas 96 manos, de una en una y repartidas. El resultado tiene que ser **exactamente** el mismo.
- Repartidas tienen que tardar menos de 7 décimas partes. Al cuaderno le sale 0,28: 0,9 segundos contra 3,3.
- Un agarre aprendido con **tu** función y el cubo difícil tiene que sujetar el de siempre 90 de cada 100 veces.

Si tienes un navegador con veinte pestañas abiertas, ciérralo antes. Aquí se mide el tiempo.

| Línea | Cómo leerla |
|---|---|
| `torch.where(toca, a, b)` | Donde `toca` es verdadero, pone `a`. Donde no, `b`. Hace las **dos** cuentas para todos |
| `device=APARATO` | Dónde viven los números: en el procesador o en la tarjeta |
| `rollout.Rollout(nthread=4)` | Reparte los mundos entre 4 núcleos |
| `**DIFICIL` | Reparte el diccionario. Es como escribir `roce=0.06, peso=400, newtons=4` |

---

## Parte 11 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `con_hilos(n)` | A partir de ahí, el trabajo se reparte entre `n` núcleos |
| `sostener(posturas, semilla, roce, peso, newtons)` | El intento de P6.1, en corto. Si no dices nada, el cubo de siempre y sin empujones |
| `de_mil_en_mil(...)` | Lo mismo, en tandas de 256 |

| Qué ves | Qué pasa |
|---|---|
| Repartidas no van más rápido | Hay otro programa ocupando el procesador. Ciérralo y repite |
| En Colab gratis solo hay 2 núcleos | Es normal. Sale algo menos del doble |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Núcleo | Cada trabajador del procesador |
| Vectorizar | Escribir la cuenta para todos a la vez, sin «para cada uno» |
| GPU | Tarjeta gráfica: miles de trabajadores que hacen la misma cuenta |

Repartir entre núcleos se queda ya para siempre. Escribir «para todas» vuelve en las redes, y en la etapa 10. Y mirar si hay empates antes de pedir más pruebas, cada vez que elijas a las mejores.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. En fila, o a la vez | Partes 1 y 2 |
| 3. La misma línea para todos | Parte 3 |
| 4. ¿Para qué quiero mil? | Parte 4 |
| 5. Lo raro | Parte 5 |
| 6. Con tarjeta gráfica | Parte 6 |
| 7. Lo que ve la mano | Parte 7 |
| 8. La mente del robot | Parte 8 |
| 9. Dónde está el aprendizaje | Parte 9 |
| 10. Hito 6.5 | Parte 10 |
| 11 a 13. Por dentro, problemas y palabras | Partes 11 y 12 |

Dos horas, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: sesenta críos a cuatro patas en un prado, y un grito.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** ¿Es más rápida una moto o un autobús? En la carta de C6.5 te cuento por qué en mi pueblo nadie hacía esa pregunta. Si hoy algo se te resiste, será el $1 - (1 - p)$ elevado. Olvida la fórmula. Pregúntate solo esto: ¿qué tendría que pasar para que **nadie** encontrara el trébol?
