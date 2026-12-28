# Carta del cuaderno P2.2

## Dieciséis músicos

*Para leer antes de abrir `P2.2_dieciseis_motores_sin_temblar.ipynb`. Va después de la carta de C2.1.*

---

Querido nieto:

Un director de orquesta me contó una vez su peor ensayo. Eran dieciséis, buenísimos. Los había oído uno por uno en su despacho, y cada cual tocaba su parte sin un fallo. El primer día los sentó juntos, levantó la batuta, y aquello fue **un horror**. El de la trompa entraba fuerte y arrastraba a los de al lado. La viola se adelantaba por miedo al trombón. Nadie tocaba mal. Se estorbaban.

¿Y qué hizo? Lo que se hace siempre. Tocar juntos, parar, decirle **a uno**: «tú, un poco más suave», y volver a empezar. Y otra vez. Y otra. Al cabo de una semana aquello era música.

Hoy eres el director. En P1.5, un dedo aprendió a no rebotar, él solo: un número, nueve intentos. Ahora son **dieciséis motores**, y vas a descubrir que ensayar a solas no basta.

A este oficio se le llama **ajustar el control**. Es lo primero que se hace con un robot nuevo. Una mano que tiembla no puede aprender nada, porque nunca hace dos veces lo mismo.

Una hora de lectura, y la parada al final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P1.5:** el motor es un muelle con freno, y la orden es su meta. Si falta freno, rebota; si sobra, miel. `elegir_freno` busca el justo. Y un dedo que sostiene peso se queda un poco corto.
>
> **De C1.4:** los ángulos, en radianes, para hacer cuentas.
>
> **De P2.1:** la mano es un árbol. Los motores de la base arrastran a todos los demás.
>
> **De Py0.5a:** una máscara es una tabla de síes y noes, y sumarla es contar los síes.

---

## Parte 1 · El muro

Tres manos reciben la misma orden, cerrarse, en el mismo instante. En realidad son la misma mano. Solo cambian dos números de sus motores: la rigidez y el freno.

![El nudillo del índice con tres ajustes. La mano floja sube despacio y no llega. La nerviosa se pasa hasta casi 90 grados y vuelve. La bien ajustada llega a 70 y se queda](imagenes/P2.2_tres_manos.png)

La **floja** va despacio y no llega. La **nerviosa** llega en un suspiro, se pasa veinte grados, vuelve, se vuelve a pasar. La **bien ajustada** cierra de una vez, y se queda.

Ninguna está rota. En una fábrica, las tres serían el mismo robot antes y después de que alguien le dedicara una tarde.

> **¿Cómo se consigue la tercera, con dieciséis motores a la vez?**

---

## Parte 2 · Una línea para dieciséis

La fuerza de un motor ya la escribiste para un cubo. Rigidez por lo que falta, menos freno por velocidad. Para la mano es **la misma línea**. No dieciséis líneas: una.

¿Cómo puede ser? Es el micrófono del estadio, de Py0.5a. Si `orden`, `angulo`, `velocidad`, `rigidez` y `freno` son listas de dieciséis, NumPy resta, multiplica y suma cada motor con lo suyo, todos de golpe.

*(El «Tu turno 1» es esa línea, con los nombres nuevos: la meta se llama ahora `orden`, y la posición, `angulo`. La celda la compara con lo que hace MuJoCo por dentro, motor a motor. Coincide.)*

Dos detalles. Los ángulos van en **radianes**. Y la fuerza es **de giro**, en newtons-metro, N·m.

Ya te dije en P1.5 su nombre de guerra. **Control PD.** La **P**, de *proporcional*: empuja según lo que falta. La **D**, de *derivada*: el freno mira la velocidad. Esa línea está dentro de los brazos de las fábricas, de los drones y de los perros robot. Acabas de escribir el corazón de todos ellos.

---

## Parte 3 · Por qué nunca llega

### 3.1 · Necesita equivocarse

En P1.5 te enseñé un misterio pequeñito: le pides 0 grados a un dedo, y se queda grado y medio por debajo. Hoy le ponemos números.

Si estuviera **exactamente** en la orden, le faltaría cero, y su fuerza sería cero. Y con fuerza cero, el dedo se cae. Así que baja un poco, hasta que ese poco, por la rigidez, da justo la fuerza que aguanta el peso:

```text
   rigidez × error  =  lo que pesa el dedo (fuerza de giro)
```

Se llama **error en reposo**. Es una balanza de C0.3, y se despeja para lo que quieras.

*(El «Tu turno 2» la despeja para el error. Sale en radianes: pásalo a grados.)*

| Rigidez | Calculas | Se cae |
|---|---|---|
| 1 | 4,41° | 4,35° |
| 3 | 1,47° | 1,46° |
| 10 | 0,44° | 0,44° |

El triple de rigidez, un tercio de error. Pero nunca cero, por mucha que pongas. Un muelle más duro cede menos. No cede *nada* solo si no tiene nada encima.

### 3.2 · ¿Y por qué no rigidez mil?

Porque la fuerza que se le pide al motor crece igual. Si el dedo está a 60 grados de su orden, algo más de un radián, con rigidez 3 el motor tiene que hacer unos 3 N·m. Uno de verdad, de una mano LEAP, da **menos de 1**. Con rigidez 1000 le estarías pidiendo mil.

MuJoCo no protesta. Sus motores no tienen límite: son de tebeo. En el tema 2.3 se los cambiaremos por unos reales. Mientras, la norma de un buen ajuste es **la menor rigidez que cumpla**. Ni un euro de más.

El hito pide fallar menos de **0,05 radianes**, unos 3 grados. Y lo pone difícil: con un **dedal de 50 gramos** en cada yema.

*(El «Tu turno 3» despeja la misma balanza, ahora para la rigidez.)*

![La rigidez que necesita cada motor con dedales. Los tres nudillos y la base del pulgar, más de 2; los medios, 1; las puntas, 0,35; los lados, nada](imagenes/P2.2_cuanta_rigidez.png)

Míralo, y verás el árbol de P2.1 **dibujado en fuerzas**. Los nudillos y la base del pulgar sostienen el dedo entero. El medio, medio. La punta, un trocito. ¿Y los de lado? Cero. Mueven el dedo en horizontal, y de lado las cosas no pesan.

> **Un control PD siempre se queda un poco corto si hay peso. Más rigidez, menos error; pero también más fuerza, y más nervio.**

---

## Parte 4 · Un respiro

> **Buen sitio para parar.** Ya sabes la rigidez: 3,5 para todos, un poco más de lo que pide el nudillo. Falta el freno. Y ahí es donde hay que sentar a la orquesta.

---

## Parte 5 · El ensayo

### 5.1 · Cada uno en el despacho

Tienes la herramienta: `elegir_freno`, de P1.5, sin tocar una letra. Se la damos a cada motor **por separado**, con los otros quince quietos y bien sujetos. Once candidatos para cada uno.

Sale lo que esperabas: el nudillo, que arrastra el dedo entero, pide 0,1. La punta, 0,02. Más masa que parar, más freno.

### 5.2 · Todos juntos

Cada motor tiene su freno justo. Ahora se mueven los dieciséis, con cuatro posturas al azar.

Un horror. El peor llega a rebotar **5,7 grados**, y casi todos los de los dedos largos pasan de uno y medio.

¿Qué ha pasado? Que **se empujan unos a otros**. Cuando el nudillo frena de golpe, el resto del dedo quiere seguir a lo suyo (primera ley), y tira de las otras bisagras. A solas, eso no se veía. Se dice que los motores están **acoplados**. Son el de la trompa y la viola.

### 5.3 · Lo que escondía el despacho

Me ha picado la curiosidad por el peor de todos. Es el **lado** del corazón, con 5,7. Le sigue el lado del índice, con 5,2. A solas, los dos habían elegido un freno ridículo, **0,005**, casi nada. El mismo motor, en el dedo anular, había pedido 0,06: doce veces más. ¿Por qué tan distintos, si los tres dedos son iguales?

He mirado qué ocurría en aquel despacho. Al mover solo el índice de lado, el dedo va, y a mitad de camino… **choca contra el corazón**, que está ahí quieto. Y se para en seco. No rebota nada. Así que el examen dice: «perfecto, no necesitas freno». El corazón choca igual contra el anular. El anular no tiene vecino a ese lado, y por eso fue el único que dijo la verdad.

El dedo no sabía frenar. **Lo paraba el vecino.** El día del ensayo, con el vecino en otra parte, se descubrió el pastel.

Quédate con esto, porque te lo encontrarás con máquinas y con personas. Un examen puede salir bien por una razón que no tiene nada que ver con saberse la lección.

### 5.4 · «Tú, un poco más suave»

Probar todas las combinaciones es imposible: treinta millones de años, lo calculamos en P1.5. Pero no hace falta. Se hace lo que el director: tocar juntos, **mirar quién falla, y corregirle solo a él**. Y volver a tocar.

*(El «Tu turno 4» es esa corrección, para los dieciséis en una línea: los que rebotan **más de 1 grado** suben su freno un 20 %; los demás, como estaban. `np.where(pregunta, si_sí, si_no)` es un portero que atiende a los dieciséis a la vez.)*

Vuelta a vuelta, el peor rebote baja: 5,7, 5,6, 5,3, 5,0, 4,6… En la número 13 está por debajo de 1.

![Los frenos de los dieciséis motores. En gris, los elegidos a solas; en color, después de ensayar juntos. Suben los de los dedos largos, sobre todo los de lado del índice y el corazón; el pulgar no cambia](imagenes/P2.2_a_solas_y_juntos.png)

En gris, lo que habían elegido a solas. En color, después de los ensayos. Mira los dos lados mentirosos: han subido **nueve veces**. Y mira el pulgar: no se ha tocado. Tocaba bien.

¿Y no sería más fácil subirles el freno **a todos** y listo? Lo he probado. También deja de rebotar. Pero entonces la mano tarda **542 milésimas** en llegar, en vez de 87. Seis veces más. El que ya tocaba bien no tenía la culpa, y ahora arrastra a los demás. Corregir a todos por el fallo de uno sale carísimo.

### 5.5 · ¿Cuánto se corrige cada vez?

El cuaderno sube un 20 % en cada vuelta. ¿Por qué no un 5? ¿O el triple, y acabamos antes? Los he probado:

![El peor rebote vuelta a vuelta según cuánto se corrige. Con un 5 % casi no baja, con un 20 % tarda trece vueltas, con un 50 % siete, y subiendo al triple, tres](imagenes/P2.2_corregir_mucho_o_poco.png)

| Se sube el freno… | Vueltas | La mano tarda en llegar |
|---|---|---|
| un 5 % | más de 40 | |
| un **20 %** | 13 | **87 milésimas** |
| un 50 % | 7 | 128 |
| al triple | 3 | 306 |

Con pasitos de un 5 % no acabas nunca. Con zancadas, acabas en tres vueltas… **y te pasas**. El freno queda mucho más alto de lo necesario, y la mano, lenta para siempre. Con el 20 % tardas más en llegar, y llegas al sitio bueno.

Subraya esta tabla. En la etapa 3, cuando una red aprenda, habrá un número que decide **cuánto se corrige en cada paso**. Se llama *tasa de aprendizaje*, y es el número que más dolores de cabeza da en toda la inteligencia artificial. Ya lo conoces. Es este.

> **Ajusta por separado, prueba todo junto y corrige a quien falle. En ese orden, y con mesura.**

---

## Parte 6 · «Ya estoy quieta»

En el tema 2.5, la mano hará 2000 fotos de sí misma. Si dispara mientras todavía se mueve, la foto no corresponderá a la orden, y aprenderá mentiras. Tiene que saber **cuándo está quieta**. Con los sensores es fácil. ¿Y mirando?

Piénsalo como en el escondite inglés. ¿Cómo sabes que nadie se ha movido? Miras, vuelves a mirar, y **es la misma imagen**. No necesitas saber dónde está cada uno. Te basta con que nada cambie.

*(El «Tu turno 5» cuenta cuántos píxeles son distintos entre dos fotos. La celda ya calcula cuánto cambia cada uno. Falta contar los que cambian **más de 20**: una máscara, y `.sum()`.)*

¿Por qué más de 20, y no más de 0? Porque una cámara de verdad nunca hace dos fotos idénticas, aunque no se mueva ni el aire. Siempre hay un poco de grano. Si le pides igualdad perfecta, jurará que todo tiembla. A ese número a partir del cual algo cuenta se le llama **umbral**.

![Los píxeles que cambian entre dos fotos seguidas. En la mano ajustada bajan a cero en 200 milésimas. En la nerviosa siguen subiendo y bajando pasadas 600](imagenes/P2.2_ya_estoy_quieta.png)

La ajustada se calma en unas **200 milésimas**. La nerviosa, a las 600, todavía tiene la foto revuelta. Y fíjate en sus picos: suben y bajan. Es el temblor, visto desde fuera, sin mirar un solo dedo.

---

## Parte 7 · Dónde está hoy el aprendizaje

En la Parte 5 la mano se ha ajustado sola con el esquema que mueve toda la inteligencia artificial moderna:

```text
   probar  →  medir el error  →  corregir al culpable  →  repetir
```

Cambia «rebote» por «error al reconocer una foto», y «dieciséis frenos» por «un millón de números», y tienes el entrenamiento de una red. Solo falta una cosa. Aquí era fácil saber a quién echarle la culpa: si rebota el motor 5, es el freno 5. En una red no se ve. ¿Quién de los millones ha fallado? Para repartir la culpa hace falta la derivada. Es la etapa 3.

Y un aviso. La mano se ha ajustado con **cuatro** posturas. ¿Servirá para otras? No se sabe hasta que se prueba con posturas que no ha visto. Al preparar el cuaderno se midió en 18 sorteos: ajustada con 4, en las nuevas rebotaba hasta 2,3 grados. Ajustada con **12**, 1,6. Practicar con más variedad enseña más. Es la diferencia entre aprender y aprenderse el examen. Por eso el hito practica con doce.

**¿Y un bebé?** A él nadie le da un muelle y un freno listos. Sus músculos **solo tiran**; nunca empujan. Para estar firme tiene que tensar dos a la vez, uno contra otro. Por eso cansa tanto estar tenso. Y por eso, cuando aprendes algo nuevo, a patinar, a conducir, vas agarrotado: pones rigidez de sobra, por si acaso, hasta que sabes frenar bien.

---

## Parte 8 · El hito

**La mano llega a donde se le pide, con menos de 0,05 radianes de error y sin oscilar.**

El hito quita todos los ajustes, pone dedales **de otro peso, al azar**, y pide:

1. Que tu control haga la misma fuerza que MuJoCo en cinco situaciones.
2. Que la mano elija su rigidez con tu función y se ajuste los frenos ella sola, con doce posturas de práctica y 25 vueltas como mucho.
3. Y con **diez posturas que no ha visto**: menos de 0,05 radianes de error, menos de 2 grados de rebote, y que el ojo la vea quieta antes de 450 milésimas.

| Línea | Cómo leerla |
|---|---|
| `rigidez_minima(…, 0.045)` | Se le pide un poco menos de 0,05, para tener margen |
| `next((n for n in … if …), 60)` | El primero que cumple. Si no hay ninguno, 60 |
| `max(cambios) < 100` | ¿Ha visto movimiento alguna vez? Un detector que siempre dice «quieta» es el médico que dice «sano» a todos |

---

## Parte 9 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P2.1.

| Orden | Qué hace |
|---|---|
| `ajustar_motores(rigidez, frenos)` | Escribe los números en el modelo |
| `poner_dedales(gramos)` | Suma masa a la última pieza de cada dedo |
| `posturas_al_azar(cuantas, azar)` | Sortea posturas y tira las que hacen que los dedos se toquen. Para saberlo usa una copia de la mano con 3 milímetros de más por todas partes |
| `moverse(postura)` | Desde la relajada, da la orden y apunta los 16 ángulos cada 4 milésimas |
| `examinar(posturas)` | Lo peor de cada motor: cuánto se pasa y a qué distancia de la orden se queda |
| `peso_que_aguantan()` | La fuerza que necesita cada articulación para que la mano no se caiga, con los dedos en horizontal |
| `probar_motor(motor, rigidez)` | Devuelve **una función**, lista para prestársela a `elegir_freno` |
| `barras(valores, titulo)` | La gráfica de dieciséis barras |

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El control sale con el signo cambiado | Es `orden - angulo` |
| El error en reposo sale 57 veces menor | Está en radianes. ¿Te suena el 57? |
| El rebote no baja vuelta a vuelta | `corregir` devuelve los frenos igual, o los baja |
| Baja, pero la mano va lentísima | Estás subiendo el freno a todos |
| El ojo dice que se mueve cuando está quieta | El umbral es demasiado bajo |
| Todo sale raro después de un experimento | `poner_dedales(0)`, y otra vez `ajustar_motores` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Control PD | Rigidez por lo que falta, menos freno por velocidad |
| Ajustar, *tuning* | Buscar los números de un control |
| Error en reposo | Lo que le falta para llegar cuando ya está quieto, por culpa del peso |
| Par, o fuerza de giro | La que hace girar. En newtons-metro. Es del 6.1 |
| Acoplados | Que lo que hace uno lo notan los demás |
| Umbral | El número a partir del cual algo cuenta |

El control PD se queda dentro de la mano desde hoy. El quedarse corto volverá en el 4.5, convertido en virtud. Medir, corregir y repetir, en el 3.3. Y saber cuándo está quieta, en el 2.5.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y tres manos | Recuadro y Parte 1 |
| 3. El control, en una línea | Parte 2 |
| 4. Por qué nunca llega del todo | Partes 3 y 4 |
| 5. Un freno para cada motor | Parte 5 |
| 6. «Ya estoy quieta» | Parte 6 |
| 7. Dónde está el aprendizaje | Parte 7 |
| 8. Hito 2.2 | Parte 8 |
| 9 a 11. Por dentro, problemas y palabras | Partes 9, 10 y 11 |

Unas dos horas. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: una sala de ensayo, dieciséis músicos y un señor con una batuta que se inclina hacia uno solo y le dice bajito: «tú, un poco más suave. Los demás, igual. Otra vez, desde el principio».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de C2.2, una escoba en equilibrio sobre la palma, un motor rencoroso que rompe un vaso, y un temblor que la cámara jura que no existe. Si de hoy te llevas solo una cosa, que sea la tabla de la Parte 5.5.
