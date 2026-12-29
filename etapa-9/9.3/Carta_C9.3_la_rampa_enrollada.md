# Carta del cuaderno C9.3

## La escalera del campanario

*Para leer antes de abrir `C9.3_la_rampa_enrollada.ipynb`. Va después de la carta de P9.3.*

---

Querido nieto:

El campanario de mi pueblo tiene una escalera de **caracol**. Ciento doce escalones, dando vueltas a un palo de piedra.

De chico subía a menudo, porque desde arriba se veía el mar, o eso decían. Y siempre me pasaba lo mismo. Subía, subía, daba vueltas y más vueltas, y al asomarme por la aspillera seguía casi a la misma altura.

—Aquí se anda mucho y se sube poco —me quejé un día al sacristán.

—Pues prueba por la soga —me dijo.

Y me señaló la cuerda de la campana, que colgaba por el hueco. Recta. Hasta arriba.

Lo intenté. Me colgué. Subí un metro. Me dolían los brazos como si me los arrancaran. Bajé.

Volví a la escalera. Y por primera vez me di cuenta de lo que era. Era una **cuesta**. Una cuesta larguísima y suavísima. Lo que pasa es que en la torre no cabía estirada. Y alguien la había **enrollado**.

Eso, hijo, es un tornillo. Y es la tapa de un tarro. Hoy lo vas a ver.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C9.2:** el trabajo es la fuerza por el camino. Si algo gira, el par por el ángulo, en radianes.
>
> **De C1.4:** el borde de un círculo mide pi por el diámetro.
>
> **De C9.1:** el roce es lo que aprietas, por $\mu$. Y si tiras torcido de más, la fuerza desaparece de la cuenta.

---

## Parte 1 · El muro

En P9.3, la mano giraba la tapa, y la tapa subía sola. Con dos dedos y un tornillo se levanta un coche.

> **¿Qué lleva dentro una rosca?**

---

## Parte 2 · Girar es subir

Coge un folio y córtalo en diagonal. Te queda una rampa de papel. Enróllala en un lápiz. Mira el borde. Es un tornillo.

![A la izquierda, una hélice que da dos vueltas mientras sube. A la derecha, el mismo camino estirado: una rampa muy larga y casi plana. En una vuelta se andan 113 milímetros y se suben 6](imagenes/C9.3_la_escalera_estirada.png)

A la derecha, la misma línea, estirada y sin exagerar nada. Es casi plana.

Lo que se sube en una vuelta entera se llama **paso**. En el tarro de P9.3, 6 milímetros. Media vuelta, 3. Un cuarto, 1 y medio. Sin sorpresas:

$$\text{sube} = \text{paso} \cdot \frac{\text{grados}}{360}$$

*(El «Tu turno 1»: `paso * grados / 360`.)*

Ahora, una cosa muy bonita. En P9.3, el ojo se equivocaba en un grado al leer el giro. ¿Cuánto es eso en altura? 6 · 1/360 = **0,017** milímetros. Menos de dos centésimas. La cuarta parte de un pelo.

Una cámara que mirara la tapa de lado no vería eso ni soñando. La rosca coge un movimiento tan pequeño que no se ve, y lo convierte en un giro que se ve de sobra.

Los torneros llevan en el bolsillo un aparato para medir centésimas. Se llama **micrómetro**. Es un tornillo que sube medio milímetro por vuelta, con cincuenta rayitas alrededor. Medio milímetro entre cincuenta. Una centésima por raya. Eso es todo lo que lleva.

---

## Parte 3 · Cómo de empinada

Estira **una** vuelta. Queda un triángulo. De alto, el paso. De largo, el borde entero: pi por el diámetro. Con el tarro: 6 de alto, y 3,14 · 36 = 113 de largo.

El ángulo sale con el arco tangente, el de P1.4:

*(El «Tu turno 2»: `np.degrees(np.arctan2(paso, np.pi * diametro))`. El corrector lo prueba con un paso igual que el borde. Tanto de alto como de largo: 45 grados.)*

| Qué | Sube por vuelta | Mide de ancho | Cuesta |
|---|---|---|---|
| Un tornillo de 6 mm | 1 mm | 6 mm | 3 grados |
| Uno de 10 mm | 1,5 | 10 | 2,7 |
| El tapón de una botella de agua | 3 | 27 | 2 |
| El tarro de P9.3 | 6 | 36 | 3 |
| Un tapón que abre de un cuarto de vuelta | **40** | 40 | **17,7** |

La rampa de un garaje tiene unos 9 grados. Por un tornillo se sube con una de 3. El último es un bicho raro. Guárdalo para la Parte 6.

---

## Parte 4 · Dos dedos y un coche

Vuelve la casa de cambio de C9.2. Lo que ganas en fuerza lo pagas en camino. Y aquí el cambio es una locura. Tus dedos dan la vuelta **entera**. La tapa solo sube el paso.

Lo que metes en una vuelta es el par, por el ángulo. Una vuelta son $2\pi$ radianes. Lo que sale es la fuerza, por el paso. Si no se pierde nada, son iguales:

$$2\pi \cdot \text{par} = \text{fuerza} \cdot \text{paso}$$

Despeja la fuerza, y acuérdate de que el paso va en metros:

*(El «Tu turno 3»: `2 * np.pi * par / (paso / 1000)`.)*

Con lo que hace una mano al cerrar un tarro, 4 newtons por metro, y un paso de 6 milímetros: 2 · 3,14 · 4 / 0,006 = **4.189** newtons.

Son **430 kilos**. Con una mano. Cerrando la mermelada.

De ahí sale el gato del coche. Y la trampa, claro. Para subir el coche 10 centímetros, con un paso de 4 milímetros, hay que dar **25 vueltas**. Aquella noche, en el puerto, me parecieron cincuenta.

La soga, o la escalera. Brazos o piernas. La torre mide lo mismo.

---

## Parte 5 · La mitad de la verdad

El cuaderno avisa: eso era **sin rozamiento**. Y dice que un tornillo de verdad solo aprovecha entre 1 y 3 partes de cada 10. ¡Tan poco!

No me lo creía, y lo medí. Puse una caja en una rampa, en el simulador, y la empujé cuesta arriba hasta que subiera. Con un roce de 0,15, el del metal con un poco de grasa. Y miré qué parte de mi trabajo se quedaba en altura, y qué parte se iba en rozar:

| Cuesta | De cada 100 julios, llegan arriba |
|---|---|
| 3 grados: el tarro, el tornillo | **24** |
| 8,5 | 48 |
| 17,7: el tapón de un cuarto de vuelta | 63 |

El cuaderno tenía razón. Cuanto más suave es la rampa, más te ayuda. Y más te **roba**, porque andas muchísimo, y andas rozando.

(A la tapa de verdad le va aún peor. También roza por debajo, contra el tarro.)

> **Buen sitio para parar.** Una rosca es una cuesta enrollada. Es suavísima, y por eso multiplica la fuerza. Y por eso mismo se deja casi todo por el camino.

---

## Parte 6 · Por qué no se afloja sola

### 6.1 · La caja en la cuesta

Si es una cuesta, ¿por qué el coche no se desliza hacia abajo, y desenrosca el gato? Aquí están dos cajas iguales, en dos cuestas, medio segundo después de soltarlas:

![Dos fotos del simulador. En la cuesta de 8 grados, la caja roja sigue donde estaba, en medio. En la de 20 grados ha resbalado casi hasta el final](imagenes/C9.3_dos_cuestas.png)

La de 8 grados no se ha movido. En una cuesta, el peso se reparte. Una parte aprieta la caja contra el suelo. Otra tira de ella hacia abajo. La que tira, comparada con la que aprieta, es la **tangente** del ángulo. Y el roce aguanta hasta $\mu$ veces lo que aprieta. Así que se queda quieta mientras:

$$\tan(\text{cuesta}) < \mu$$

*(El «Tu turno 4»: `np.tan(np.radians(inclinacion)) < roce`.)*

¿Y el peso? No está. Sale en las dos partes, y se va. Es la misma desaparición del cajón de los manteles.

El cuaderno lo prueba con treinta cuestas. La cuenta acierta las **treinta**.

Con un roce de 0,15, el límite está en 8 grados y medio. Los tornillos, a 3, se quedan donde los dejas. Se llaman roscas **autoblocantes**. El tapón de un cuarto de vuelta, a 17,7, se abre en nada… y si algo empuja desde dentro, se abre **solo**. Por eso esos tapones llevan una pestañita que hay que vencer.

### 6.2 · Una cosa que no esperaba

Puse juntas las dos cuentas, la de lo que se roba el roce y la de cuándo se queda quieta. Y mira:

![Lo que llega arriba de cada cien julios, según lo empinada que sea la rampa. La curva sube desde cero. La zona verde, donde la rosca se queda donde la dejas, acaba justo donde la curva llega a la mitad](imagenes/C9.3_lo_que_se_come_el_roce.png)

La zona verde es donde la rosca no se afloja sola. Y acaba **justo** donde la curva toca la mitad, o un pelo antes. No es casualidad. Probé con otros roces, y siempre pasa.

> **Una rosca que no se afloja sola se come más de la mitad de tu trabajo. Siempre.**

Es el precio de poder irte y que siga ahí. Cuando estés sudando con un tornillo, acuérdate. No trabajas solo para apretarlo. Trabajas para que mañana siga apretado.

---

## Parte 7 · Cuántas veces hay que volver a agarrar

La mano podía girar 150 grados en cada agarre. Y los dedos resbalan, así que parte se pierde.

Una tapa de una vuelta. Agarres de 120 grados, sin perder nada. 360/120: **3**.

¿Y si salen 3,1? Son **4**. Medio agarre no existe. Hay que redondear hacia arriba. En Python, `np.ceil`, que en inglés viene de «techo».

*(El «Tu turno 5»: `np.ceil(360 * vueltas / (arco * (1 - pierde)))`. Cuenta los paréntesis: son cuatro que abren y cuatro que cierran.)*

Para una tapa de 1,3 vueltas:

| Se pierde | Girando 60 | Girando 100 | Girando 150 | Sin soltar nunca |
|---|---|---|---|---|
| Nada | 8 | 5 | 4 | 1 |
| 10 % | 9 | 6 | 4 | 1 |
| 45 % | 15 | 9 | 6 | 1 |
| 90 % | **79** | 47 | 32 | 1 |

La última columna es lo que hacen las fábricas. Las máquinas de cerrar botellas no tienen muñeca. Tienen un cabezal que da vueltas sin fin, y no sueltan nunca. Van a toda velocidad. Y no saben hacer **otra cosa**.

---

## Parte 8 · Tres que eran uno

Pon en fila los tres mecanismos de la etapa. Un cajón solo **avanza**. Una puerta solo **gira**. Una tapa hace las dos, pero **atadas**.

Ahora imagínate que tienes una rosca, y puedes cambiarle el paso con un mando.

- **Bájalo a cero.** Da vueltas, y no sube nunca. Es una **puerta**.
- **Súbelo a unos milímetros.** Es una **tapa**.
- **Súbelo sin parar.** Cada vez sube más, y gira menos. Cuando es infinito, sube sin girar. Es un **cajón**.

Son la misma cosa, con el mando en tres sitios. La bisagra en una punta, el cajón en la otra, y en medio todos los tornillos del mundo.

En 9.4, **una sola red** va a aprender los tres. Y ahora ya sabes por qué no es una locura intentarlo.

---

## Parte 9 · ¿Y la cámara?

Hoy es la que mide. La mano gira 150 grados, y la tapa puede haber girado 80. Los dedos no se enteran de que resbalan. Lo dice el ojo, mirando dos pegatinas. Y como la rosca convierte altura en giro, ese ojo, que ve grados, mide **centésimas de milímetro**.

---

## Parte 10 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Confundir paso con diámetro | Las alturas salen enormes | El paso es lo que **sube** en una vuelta |
| Olvidarse de pasar el paso a metros | La fuerza sale mil veces más pequeña | Entre 1.000 |
| «Si pesa más, resbala antes» | Roscas más finas de la cuenta | El peso no pinta nada. Mandan el ángulo y el roce |
| Contar lo que gira la mano, y no la tapa | Salen vueltas de más | Mira la tapa |

---

## Parte 11 · Lo que está simplificado

**Las roscas de este cuaderno no rozan.** Las de verdad, ya has visto cuánto. En 11.4 lo medirás con una tuerca.

**Son de una sola entrada.** El tapón de un cuarto de vuelta lleva en realidad varias rampas a la vez, una al lado de otra. Como esas escaleras dobles de algunos castillos, donde uno sube y otro baja sin encontrarse.

**El roce de 0,15 es un valor corriente.** Cambia mucho con la grasa, el óxido o la mermelada seca. Por eso se atascan los tarros.

---

## Parte 12 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| En el 2 te salen radianes | Falta `np.degrees` por fuera |
| En el 3, la fuerza sale 4, y no 4.189 | El paso, sin dividir entre mil |
| En el 5 te sale 3,12 | Falta el `np.ceil` |

---

## Parte 13 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Hélice | Una rampa enrollada en un cilindro |
| Paso | Lo que sube en una vuelta |
| Autoblocante | Que no se afloja sola, porque la rampa es más suave que el roce |
| Micrómetro | Un tornillo muy fino que sirve para medir |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Girar es subir | Partes 1 y 2 |
| 3. Cómo de empinada | Parte 3 |
| 4. Dos dedos y un coche | Partes 4 y 5 |
| 5. Por qué no se afloja sola | Parte 6 |
| 6. Cuántas veces hay que volver a agarrar | Parte 7 |
| 7. Tres mecanismos que eran uno | Parte 8 |
| 8 y 9. Errores típicos y lo simplificado | Partes 10 y 11 |
| 10. Palabras nuevas | Parte 13 |

Hora y media, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un chico subiendo una escalera de caracol. Y por el hueco, la soga, muy recta, riéndose de él.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** El mar no se veía. Se veían los olivos de Nicasio. Si hoy algo se te resiste, haz lo del folio y el lápiz. Luego corta otra rampa más empinada, y enróllala también. ¿Cuál de las dos da más vueltas para llegar al mismo sitio?
