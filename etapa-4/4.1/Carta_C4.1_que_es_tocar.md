# Carta del cuaderno C4.1

## La mesa coja

*Para leer antes de abrir `C4.1_que_es_tocar.ipynb`. Va después de la carta de P4.1.*

---

Querido nieto:

La mesa del rincón del bar de la plaza cojeaba. Toda la vida. Apoyabas el codo y, clonc, se iba para un lado, y el café al platillo. Ramón lo arreglaba con una servilleta de papel doblada en cuatro debajo de una pata. A los dos días, otra vez.

Al lado, en la barra, había unos taburetes de **tres** patas. Viejísimos, cada pata de su padre y de su madre, una más corta que otra a ojos vistas. **Jamás cojeó ninguno.**

Le pregunté a Ramón por qué. «Porque los hicieron mejor», me dijo. Y no. Los habían hecho peor. Un taburete de tres patas no puede cojear, aunque se empeñe. Hoy vas a saber por qué, y la respuesta no tiene nada que ver con la madera. Tiene que ver con **contar ecuaciones**.

En P4.1 sumaste lo que notaban cuatro yemas y salió el peso. Hoy abrimos el momento en que dos cosas se tocan.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P4.1:** la suma de lo que notan las yemas es el peso, y cada una se lleva una parte.
>
> **De C1.3:** si algo está quieto, las fuerzas se compensan.
>
> **De C1.4:** el palo inclinado: coseno para el ancho, seno para el alto.
>
> **De C3.6:** el producto escalar con una flecha de largo 1 dice cuánto va la otra en esa dirección. La sombra.
>
> **De C2.2:** la fuerza de giro: fuerza por distancia.

---

## Parte 1 · Nadie empuja solo

Pon un dedo en la mesa y aprieta. ¿Quién empuja a quién?

Tú a la mesa, claro. Pero mírate la yema. **Está aplastada.** ¿Quién te la ha aplastado? La mesa. Te está empujando a ti con la misma fuerza, y en sentido contrario.

No es que la mesa «quiera», ni que se defienda. Es que un contacto es **una sola cosa** vista desde dos lados. Como un apretón de manos: no puedes dárselo a alguien sin que te lo dé a ti.

Es la **tercera ley de Newton**, la que nos faltaba en C1.3. Si algo empuja a otra cosa, recibe **lo mismo** de vuelta. Y por eso un sensor en la yema sirve de báscula. La bandeja empuja la yema, y la yema empuja la bandeja. Midas el lado que midas, sale el mismo número.

Un cubo de medio kilo sobre una tabla: pesa 4,91 newtons, y la tabla y el cubo se empujan con 4,90.

---

## Parte 2 · Un peso que hace dos trabajos

### 2.1 · Inclinar la tabla

Ahora inclina la tabla. El peso sigue tirando hacia **abajo**, a plomo, que no sabe hacer otra cosa. Pero la tabla ya no está justo debajo. Así que el peso hace **dos** trabajos a la vez: una parte **aprieta** el cubo contra la tabla, y otra lo **arrastra** cuesta abajo.

![Un cubo en una tabla a 0, 15 y 30 grados. Una flecha gris hacia abajo, el peso, se parte en una azul que aprieta contra la tabla y una naranja que arrastra a lo largo de ella](imagenes/C4.1_partir_el_peso_en_dos.png)

En gris, el peso. No cambia en los tres dibujos. En azul, lo que aprieta. En naranja, lo que arrastra.

| Inclinación | Aprieta | Arrastra |
|---|---|---|
| 0 grados | 4,90 N | 0,00 N |
| 15 | 4,74 | 1,27 |
| 30 | 4,25 | 2,45 |

A la que aprieta la llaman **fuerza normal**. Y no quiere decir corriente. En geometría, *normal* es **perpendicular**. A la otra la llaman **tangencial**: la que va a lo largo de la superficie.

Fíjate en una cosa rara. 4,25 más 2,45 son 6,70. **Más que el peso.** ¿Ha salido fuerza de la nada? No. Las flechas no se suman como los garbanzos. Es Pitágoras: 4,25² + 2,45² = 24, y la raíz, 4,9.

### 2.2 · A mano, a 30 grados

Hace falta la flecha **n**: sale de la tabla, en perpendicular, y mide 1. Con la tabla a 30 grados es (0,5 ; 0,87). Y el peso es (0 ; −4,905), hacia abajo:

```text
     producto escalar     0 × 0,5  +  (−4,905) × 0,87   =   −4,25
     N                    le cambio el signo            =    4,25     aprieta

     la flecha normal     −4,25 × (0,5 ; 0,87)          =   (−2,12 ; −3,68)
     lo que queda         (0 ; −4,905) − (−2,12 ; −3,68) =  ( 2,12 ; −1,23)
     su largo             √(2,12² + 1,23²)              =    2,45     arrastra
```

¿Por qué sale negativo el escalar? Porque el peso apunta hacia abajo y *n* hacia arriba. Van en contra. Por eso se le cambia el signo: queremos saber cuánto *aprieta*.

*(El «Tu turno 1» son esas dos líneas. En la segunda, cuidado con el doble menos: al peso le quitas la flecha normal, que ya es negativa: `peso - (-N * n)`.)*

Y si lo miras con calma, **N es el peso por el coseno** de la inclinación, y T, **el peso por el seno**. El ancho y el alto del palo de C1.4. Siempre el mismo palo.

---

## Parte 3 · Cuándo se equivoca Ramón

El sensor de la yema solo nota la parte **normal**. En P4.1 la bandeja estaba casi plana, a dos grados, y daba igual. Pero si se inclina, parte del peso se va de lado, y la báscula **pesa de menos**. ¿Cuánto?

Nota el peso por el coseno. A 60 grados, el coseno es 0,5: pierde **la mitad**. ¿Y a menos?

![Una curva que empieza plana y se va levantando. A 10 grados se pierde un 1,5 por ciento, a 18 un 5, a 45 casi un 30](imagenes/C4.1_lo_que_se_pierde.png)

Mira lo **plana** que empieza. A 2 grados pierde el 0,06 %. A 5, el 0,4. A 10, el 1,5. No pasa del 5 % hasta los **19 grados**. Y luego se dispara.

*(El «Tu turno 2» es `(1 − coseno) × 100`, con los grados en radianes. Si sale un disparate, ya sabes qué es: los radianes.)*

El coseno perdona los ángulos pequeños y castiga los grandes. Es una suerte, porque nadie lleva la bandeja perfectamente recta. ¿Y el motivo? Que en el cero el coseno está en lo alto de la loma, y en lo alto de una loma el suelo es llano. La derivada es cero.

> **Un sensor de presión no mide el peso. Mide lo que empuja en perpendicular a él. Las dos cosas coinciden cuando la superficie está plana.**

---

## Parte 4 · Un respiro

> **Buen sitio para parar.** Nadie empuja solo. El peso, en una cuesta, hace dos trabajos: apretar y arrastrar. La yema solo se entera del primero. Y por eso la báscula falla al inclinarse, aunque los primeros grados salen gratis.

---

## Parte 5 · Quién se lleva más

### 5.1 · El sofá

Dos personas suben un sofá por la escalera. Si el peso está en medio, mitad y mitad. Si está más cerca de una, esa sufre más. Todo el mundo lo sabe. Sobre todo el que va abajo.

Vamos a ponerle números. Un tablón con dos apoyos, a 40 centímetros del centro cada uno, y un cubo de medio kilo que vamos moviendo:

![Dos rectas que se cruzan. Lo que aguanta el apoyo izquierdo baja al mover el cubo a la derecha, y lo que aguanta el derecho sube](imagenes/C4.1_la_palanca.png)

Dos rectas que se cruzan en el centro. Y en todos los sitios suman lo mismo: 4,91, el peso.

### 5.2 · Por qué

La regla sale de que el tablón **no gira**. Lo que hace girar algo no es la fuerza sola. Es la fuerza **por la distancia** al sitio de giro. Lo sabes de abrir puertas: empujar al lado de las bisagras es un suplicio, y en el pomo, un dedo.

Ponle un clavo imaginario al apoyo izquierdo. El cubo intenta girar el tablón hacia un lado. El apoyo derecho, hacia el otro. Si está quieto, **empatan**:

```text
     peso  ×  distancia del cubo al clavo    =    derecho  ×  distancia entre apoyos
```

A mano. El cubo, 20 centímetros a la derecha del centro. Al apoyo izquierdo hay 60. Entre los dos apoyos, 80:

```text
     4,905 × 60  =  derecho × 80      →      derecho  =  3,68 newtons
```

Tres cuartas partes del camino, tres cuartas partes del peso. Ya está. Y el simulador mide 3,68.

*(El «Tu turno 3» es despejar esa cuenta. El cubo está a `donde + 40` centímetros del clavo.)*

Dale la vuelta, y tienes P4.1. Si sabes **lo que aguanta cada apoyo**, sabes **dónde está el cubo**. La mano lo aprendió con ocho pesas. ¿Y por qué le bastaron ocho, si en la etapa 3 hacían falta cientos? Porque la regla de verdad es así de simple: una mezcla recta. Ni una curva. Cuando el mundo es sencillo, se aprende deprisa.

---

## Parte 6 · Por qué cojean las mesas

### 6.1 · El grosor de un papel

Un tablero de un kilo. Primero con cuatro patas, y luego con tres. Le recortamos **una** pata la décima parte de un milímetro. Lo que mide de grueso un papel:

![Lo que aguanta cada pata según lo que le falta a una. Con cuatro patas, dos se quedan sin carga y las otras dos se llevan todo. Con tres patas, el reparto no se mueve](imagenes/C4.1_por_que_cojean_las_mesas.png)

| A una pata le falta | Con cuatro patas aguantan | Con tres |
|---|---|---|
| nada | 2,45 · 2,45 · 2,45 · 2,45 | 2,45 · 2,45 · 4,91 |
| un papel, 0,1 mm | 1,87 · **3,04** · 1,87 · **3,04** | igual |
| 0,4 mm | 0,09 · 4,82 · 0,09 · 4,82 | igual |
| un milímetro | **0** · 4,90 · **0** · 4,90 | igual |

Con cuatro, un **papel** ya mueve una cuarta parte de la carga de unas patas a otras. Y con menos de medio milímetro la mesa se apoya en dos esquinas opuestas, y las otras dos ni trabajan. Clonc.

Con tres, le quitas un milímetro a una pata y **no se entera nadie**. El tablero se queda un pelín torcido. Pero no cojea.

### 6.2 · Contar ecuaciones

¿Por qué? Para que un tablero esté quieto se tienen que cumplir **tres** cosas:

1. Que no se caiga.
2. Que no vuelque hacia delante o hacia atrás.
3. Que no vuelque hacia un lado.

Tres ecuaciones. Con **tres** patas hay tres incógnitas: cuánto aguanta cada una. Tres y tres. **Una sola solución.** No hay nada que discutir.

Con **cuatro** patas hay cuatro incógnitas y tres ecuaciones. Sobra una. Hay **infinitos repartos** que la dejan quieta. ¿Y cuál toca? Pues depende de tonterías. Del grosor de un papel. De una baldosa. Las matemáticas dicen «me da igual», y entonces decide la servilleta de Ramón.

A eso lo llaman **indeterminado**: más incógnitas que ecuaciones. ¿No te suena? Es el dedo con cuatro motores y tres condiciones, de C3.7. Allí había un movimiento que no se veía. Aquí, un reparto que no se nota.

### 6.3 · Entonces, tu bandeja cojeaba

Cuatro yemas. Pues claro que cojeaba. ¿Y por qué salió todo bien en P4.1?

Por dos razones. La primera, que los dedos son **blandos**. Cada motor es un muelle. El que lleva mucho cede un poquito, y así los cuatro acaban tocando. Un robot de hierro habría dejado un dedo en el aire.

Y la segunda, que es la que vale para siempre: la **suma**, y el **punto de equilibrio**, no dependen de cómo se repartan. Reparte la carga como te dé la gana. Los dos números que buscábamos salen iguales. Elegimos medir justo lo que la cojera no puede tocar.

> **Para agarrar algo con seguridad hacen falta al menos tres contactos bien puestos. Los que pasan de ahí ayudan, pero nadie sabe de antemano cuánto lleva cada uno.** En la etapa 6 vivirás de esto.

---

## Parte 7 · Fuerza no es presión

Un tacón de aguja deja marca en el parqué, y una bota, no. Y la señora pesa lo mismo con los dos. Lo que marca no es la fuerza. Es la fuerza **repartida en cuánto suelo**.

Eso es la **presión**: fuerza entre superficie. Una persona de 60 kilos pesa 589 newtons:

| | Superficie | Presión |
|---|---|---|
| Una bota | 200 cm² | 3 N por cm² |
| Un tacón de aguja | 1 cm² | **589** |
| Una yema, con 1 newton | 1 cm² | 1 |
| Un alfiler, con 1 newton | 0,0001 cm² | **10 000** |

*(El «Tu turno 4» es una división.)*

Con la **misma fuerza**, el alfiler aprieta diez mil veces más que la yema. Y el sensor de P4.1 no los distingue. Suma todo lo que empuja, y pierde el reparto. Le clavas un alfiler o le pones un dedo, y dice lo mismo: «un newton». Una piel con muchos puntitos, como la tuya, sí lo sabría. Vaya si lo sabría.

---

## Parte 8 · Dentro del simulador: un contacto es un muelle

En el mundo real, al apretar dos cosas, las dos se aplastan un poquito. En MuJoCo son piezas rígidas. No se aplastan. ¿Y cómo hace para que choquen?

Las deja **meterse una en otra** una pizca, y las empuja hacia fuera, más cuanto más se metan. Un muelle con freno. Como los de P1.5.

| Contacto | Cubo de 0,1 kg | De 0,5 kg | De 5 kg |
|---|---|---|---|
| Blando: se hunde | 0,108 mm | 0,108 mm | 0,108 mm |
| Duro: se hunde | 0,007 mm | 0,007 mm | 0,007 mm |

El blando se hunde lo que mide de grueso un pelo. El duro, quince veces menos.

Y ahora mira la tabla otra vez, que ahí hay algo **que no pasa en el mundo real**. El cubo de cinco kilos se hunde **lo mismo** que el de cien gramos. ¡Cincuenta veces más peso, y ni una micra más! MuJoCo ajusta la dureza del muelle a la masa de lo que apoya. Lo hace para que la simulación no explote, como vimos en C1.5.

¿Es grave? Depende de lo que le preguntes. La **fuerza** sale bien, y es lo que usamos. Pero si algún día quieres saber cuánto se aplasta una fresa, **este simulador no te lo va a decir**. Y lo peor es que no te avisará.

Un simulador es un mapa. No hay mapa malo por dejarse cosas fuera. Lo malo es no saber cuáles.

---

## Parte 9 · Los tropiezos de siempre

| El error | Qué pasa | Cómo es |
|---|---|---|
| «El sensor mide el peso» | Falla al inclinarse | Mide la fuerza normal |
| Repartir el peso a partes iguales | Casi nunca es así | Depende de la distancia: la palanca |
| Confundir fuerza y presión | Rompes un huevo con «poca fuerza» | Presión es fuerza entre superficie |
| Creerse el reparto entre cuatro apoyos | Un papel lo cambia | Fíate de la suma y del punto de equilibrio |

---

## Parte 10 · Lo que está simplificado

- **La bandeja estaba quieta.** Si la mano sube deprisa, las yemas notan más que el peso, como tú en un ascensor. Haz la cuenta en una servilleta: si la bandeja acelera hacia arriba a 2 metros por segundo cada segundo, el cubo de 100 gramos «pesa» 100 × (9,81 + 2) / 9,81 = **120**. Un camarero con prisa engaña a su propia báscula.
- **El contacto real** entre goma y cristal ocupa una mancha que crece al apretar. Aquí son unos pocos puntos.
- **La superficie de la yema** en la tabla de presiones, un centímetro cuadrado, está puesta a ojo.

---

## Parte 11 · Por dentro: el código

De consulta. Los bloques A a G son los de la etapa 1. Lo nuevo está en el bloque R.

| Orden | Qué hace |
|---|---|
| `abrir_rampa`, `abrir_tablon`, `abrir_mesa` | Escriben el texto de un mundo, lo abren y dejan pasar un rato |
| `contacto(una, otra)` | Recorre los puntos en que se tocan y suma sus fuerzas |
| `mujoco.mj_contactForce(…)` | Las fuerzas de un punto: primero la normal y luego las dos de lado |
| `punto.frame` | Las tres flechas del contacto: la perpendicular y las dos que van por la superficie |
| `punto.dist` | La distancia entre las dos cosas. Si es negativa, se han metido una en otra |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Fuerza normal | La parte de una fuerza que empuja en perpendicular a la superficie |
| Fuerza tangencial | La parte que va a lo largo de la superficie |
| Tercera ley de Newton | Si algo empuja a otra cosa, recibe lo mismo de vuelta. El apretón de manos |
| Presión | Fuerza repartida entre la superficie que toca. El tacón |
| Indeterminado | Que tiene más incógnitas que ecuaciones, y muchas soluciones. La mesa del rincón |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y nadie empuja solo | Recuadro y Parte 1 |
| 3. La parte que empuja de frente | Parte 2 |
| 4. Cuándo se equivoca el camarero | Partes 3 y 4 |
| 5. La palanca | Parte 5 |
| 6. Por qué cojean las mesas | Parte 6 |
| 7. Fuerza no es presión | Parte 7 |
| 8. Dentro del simulador | Parte 8 |
| 9 y 10. Errores típicos y simplificado | Partes 9 y 10 |
| 11 y 12. Por dentro y palabras | Partes 11 y 12 |

Hora y tres cuartos, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una servilleta doblada en cuatro debajo de una pata. Y al lado, un taburete feo, torcido, con tres patas desiguales, que en cincuenta años no se ha movido.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hoy los sensores eran perfectos. Los de verdad **tiemblan** todo el rato, y una mano que se cree cada temblor se vuelve loca. En la carta de P4.2 le enseñamos a no hacer caso de todo lo que siente, sin dejar de sentir. Que es difícil hasta para las personas. Si hoy algo se te atasca, será partir el peso en dos. Coge un libro, ponle una goma de borrar encima, y ve inclinándolo despacio. Hay un momento en que la goma se va. Ahí la flecha naranja le ha ganado a algo. ¿A qué? Eso lo verás muy pronto.
