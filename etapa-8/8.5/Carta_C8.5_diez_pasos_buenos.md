# Carta del cuaderno C8.5

## La boda de mi prima Encarna

*Para leer antes de abrir `C8.5_diez_pasos_buenos.ipynb`. Va después de la carta de P8.5.*

---

Querido nieto:

Mi prima Encarna se casó un sábado de mayo. Su madre lo tenía todo pensado.

El cura. Los anillos. El vestido. El coche. Las flores. El cordero. El vino. La banda. El fotógrafo. Y que no lloviera. Diez cosas. Fue preguntando, una por una.

—¿Vendrá la banda?

—Mujer, casi seguro.

—¿Y el cordero?

—Casi seguro.

Diez veces casi seguro. Se fue a dormir tranquila.

El fotógrafo se equivocó de pueblo.

—¡Qué mala suerte! —decía mi tía, llorando—. ¡Con lo bien que estaba todo!

Y mi abuelo, que había ido a muchas bodas, me dijo por lo bajo: «En todas pasa algo. Lo raro sería que no».

Llevaba razón, y no era pesimismo. Era una **multiplicación**. Hoy vas a aprender a hacerla. Y otras cuatro cuentas pequeñas que casi todo el mundo hace mal de cabeza.

La carta se lee en tres cuartos de hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C2.4:** dos seises con dos dados salen una vez de cada 36. Un sexto, por un sexto.
>
> **De C5.8:** con pocas pruebas, manda la suerte.
>
> **De P8.5:** piezas buenas por hora: 3.600 entre lo que tarda una, por la parte que sale bien.

---

## Parte 1 · El muro

En P8.5, tu mano hizo veinte piezas seguidas sin fallar ninguna.

> **¿Puedes llamar al cliente y decirle que no falla nunca?**

---

## Parte 2 · La cadena

### 2.1 · Todo tiene que salir bien

Mirar, acercarse, cerrar, subir, llevar, bajar, abrir. Siete pasos. Si falla **uno**, la pieza está mal. Da igual lo bien que hayan ido los otros seis.

Cuando varias cosas tienen que pasar **todas**, sus probabilidades se multiplican.

Dos monedas, y quieres dos caras. La primera sale cara la mitad de las veces. Y de **esa** mitad, la segunda sale cara la mitad. La mitad de la mitad: 0,5 · 0,5 = **0,25**.

Con muchos pasos iguales, se multiplica por sí misma tantas veces como pasos:

$$\text{sale bien} = p^{\text{pasos}}$$

*(El «Tu turno 1»: `p ** pasos`. En Python, `**` es «elevado a».)*

### 2.2 · La boda, con números

«Casi seguro», digamos, es 95 de cada 100. Diez cosas. 0,95 multiplicado diez veces por sí mismo:

![Cuatro curvas que bajan según se añaden cosas que tienen que salir bien. La de 999 de cada mil casi no baja. La de 99 de cada 100 baja hasta 67 con cuarenta. La de 95 cae a 60 con diez, y ahí está marcada la boda. La de 90 se hunde enseguida](imagenes/C8.5_la_cadena.png)

**60 de cada 100.** En cuatro bodas de cada diez, algo sale mal. Y todos habían dicho «casi seguro», y nadie había mentido.

Ahora, los robots. De cada 100 piezas, salen bien:

| Cada paso sale bien | 3 pasos | 7 pasos | 10 pasos | 30 pasos |
|---|---|---|---|---|
| 90 de cada 100 | 73 | 48 | 35 | 4 |
| 95 | 86 | **70** | 60 | 21 |
| 99 | 97 | 93 | 90 | 74 |
| 99,9 | 100 | 99 | 99 | **97** |

Mira la segunda fila. 95 de cada 100 es un sobresaliente. Con los siete pasos de una pieza corriente, **tres de cada diez** a la basura.

> **El trabajo largo castiga al que es solo bueno.**

Y mira la última. Un paso que falla una vez de cada **mil** aguanta treinta seguidos. Por eso en la industria se pelean por los decimales. De 99 a 99,9 parece una tontería. En un trabajo de treinta pasos, es pasar de perder 26 piezas a perder 3.

---

## Parte 3 · Otra oportunidad

### 3.1 · Que fallen los dos

Hacer pasos casi perfectos es carísimo. Hay algo más barato. **Volver a intentarlo.**

Tu mano ya lo hacía. Cerraba, subía, notaba que iba de vacío, y a empezar.

¿Cuánto se gana? No preguntes cuándo sale bien. Pregunta cuándo sale **mal**. Con dos intentos, sale mal solo si fallan **los dos**. Y eso, otra vez, es que pasen dos cosas a la vez. Se multiplican.

Si falla uno de cada diez, los dos fallan uno de cada cien. 0,1 · 0,1 = 0,01. Sale bien 99 de cada 100.

$$\text{sale bien} = 1 - (1 - p)^{\text{intentos}}$$

Con una moneda y dos tiradas: 1 − 0,5 · 0,5 = 0,75. Con 0,9 y tres intentos: 1 − 0,001 = 0,999.

*(El «Tu turno 2»: `1 - (1 - p) ** intentos`.)*

### 3.2 · De 48 a 93

El trabajo de siete pasos, con cada paso al 90:

| Intentos por paso | El paso sale | El trabajo entero |
|---|---|---|
| 1 | 90 de 100 | 48 |
| 2 | 99 | **93** |
| 3 | 99,9 | 99 |

De 48 a **93**. Sin motores nuevos, ni una cámara mejor. ¿Y el tiempo? Un 11 por ciento más, y ya está. Porque casi siempre sale a la primera.

Es la mejor ganga de toda la robótica. Y tiene dos letras pequeñas.

### 3.3 · La letra pequeña

**La primera la dice el cuaderno.** El robot tiene que **enterarse** de que ha fallado. Si no lo nota, no repite. Hice la cuenta. Si de cada diez fallos solo se da cuenta de ocho, el 93 se queda en 82.

Por eso en P8.5 sopesaba al subir. No era un adorno.

**La segunda está al final, en lo simplificado, y me parece la más importante.** El segundo intento no siempre es como el primero. Si falló por mala suerte, a la segunda sale. Si falló porque la pieza está aceitosa, volverá a fallar. Son fallos **tercos**.

¿Cuánto estropea eso la ganga? De cada cien fallos, pongamos que unos cuantos son tercos:

| Fallos tercos | Con 2 intentos | Con 3 |
|---|---|---|
| Ninguno | 93 | 99 |
| Uno de cada cuatro | 79 | 83 |
| La mitad | 67 | 70 |
| Todos | 48 | 48 |

Mira la última columna. Con la mitad de los fallos tercos, el tercer intento sube de 67 a 70. Casi nada. Y con todos, repetir no sirve **para nada**.

Cuando veas un robot que lo intenta tres veces igual, y las tres falla igual, no le des un cuarto intento. Dale **otra manera** de hacerlo.

A las personas nos pasa lo mismo, y nos cuesta mucho más verlo.

---

## Parte 4 · El cuello de la botella

Una botella se vacía a la velocidad de su cuello. Da igual lo ancha que sea la panza.

Tu brazo tarda 7,75 segundos en cada pieza. 1,3 en mirar, 3,15 en coger, 1,7 en llevar, 1,6 en dejar. Son 465 piezas por hora.

Llega un vendedor. Tiene una muñeca carísima que hace **un** paso el doble de rápido. ¿En cuál la pones?

Al total le quitas lo que duraba el paso, y le pones lo que dura ahora. Diez segundos, un paso de 4, el doble de rápido: 10 − 4 + 2 = **8**. Con un paso de 1: 10 − 1 + 0,5 = 9,5.

*(El «Tu turno 3»: `total - paso + paso / veces`.)*

![Cuatro barras de piezas por hora. En gris, lo de ahora, 465. En color, lo que se gana si ese paso va el doble de rápido: 42 en mirar, 118 en coger, 57 en llevar, 53 en dejar. Una raya marca el techo de cada uno, lo que se haría si no tardara nada](imagenes/C8.5_el_techo.png)

En `mirar`, 42 piezas más por hora. En `coger`, **118**. El mismo dinero.

Y fíjate en las rayas. Son el **techo** de cada paso. Lo que harías si no tardara nada. Si `mirar` fuera instantáneo, por arte de magia, llegarías a 558. Ni una más. Porque lo otro sigue tardando lo suyo.

> **Antes de gastar en un paso, mira su techo.**

Es la cuenta que nadie hace. Todos quieren acelerar lo que es **fácil** de acelerar. Yo también lo hacía. Afilaba la navaja media hora, y luego me pasaba la tarde buscando el esparto.

> **Buen sitio para parar.** Lo que tiene que salir todo, se multiplica. Un segundo intento es barato, si te enteras de que has fallado y el fallo no es terco. Y se acelera lo que más tarda.

---

## Parte 5 · ¿Cuánto puedes prometer?

### 5.1 · Veinte seguidas

Vuelve el muro. Veinte piezas, ni un fallo. ¿No falla nunca?

Imagina un robot que falla **una de cada diez**. ¿Puede hacer veinte seguidas sin fallar? Claro. Con suerte. El cuaderno lo prueba 20.000 veces con cada robot:

| Si de verdad falla… | Hace 20 seguidas sin fallar |
|---|---|
| 1 de cada 100 | 82 de cada 100 veces |
| 5 | 35 |
| **10** | **12** |
| 15 | 4 |
| 30 | 0,1 |

El de una de cada diez te engaña una vez de cada **ocho**. Y tú, llamando al cliente.

### 5.2 · La regla del tres

Hay una regla de bolsillo preciosa, y casi nadie la conoce. Has hecho $n$ pruebas, y no ha fallado **ninguna**. ¿Cuánto puedes prometer?

$$\text{falla menos de } \frac{3}{n}$$

Con 30 pruebas: 3/30, una de cada diez. Con 300, una de cada cien.

*(El «Tu turno 4»: `3 / n`.)*

¿Y por qué **tres**? Porque se busca un robot que te engañaría solo 5 veces de cada 100. Ese es el peor que aún podría ser el tuyo. Y al hacer la cuenta, el número que sale es 2,996. Lo miré. Es una casualidad feliz que esté tan cerca de 3.

| Sin un fallo | Tiempo de trabajo | Puedes prometer que falla menos de… |
|---|---|---|
| 20 piezas | 2 minutos y medio | **15** de cada 100 |
| 100 | 12 minutos y medio | 3 |
| 300 | 37 minutos y medio | 1 |
| 1.000 | 2 horas | 0,3 |
| 10.000 | casi un día | 0,03 |

Con el hito de P8.5 solo puedes prometer un 15 por ciento. ¡Y no había fallado ninguna!

Por eso las pruebas para aceptar una máquina duran **días**. Y por eso el proyecto de la etapa 13 pide una hora entera sin ayuda.

### 5.3 · ¿Y si falla una?

Me preguntaba qué pasa si de 300 falla **una**. ¿Se tira la prueba? No. Solo hay que cambiar el 3:

| Han fallado… | En vez de 3, pon… |
|---|---|
| Ninguna | 3 |
| 1 | 4,7 |
| 2 | 6,3 |
| 3 | 7,8 |

Con un fallo en 300: 4,7/300, un 1,6 por ciento. En vez de un 1. Peor, pero honrado.

Lo que **no** vale es decir «esa no cuenta, que había una mosca». Las moscas también van a trabajar el lunes.

---

## Parte 6 · Lo que cuesta pararse

Queda lo peor. A veces el robot no falla una pieza. Se **para**. Y alguien tiene que soltar lo que está haciendo, venir, mirar y arrancarlo.

La parte del tiempo que trabaja de verdad se llama **disponibilidad**. Aguanta 90 minutos, y se tarda 10 en arreglarlo. De cada 100 minutos trabaja 90: **0,9**.

$$\text{disponibilidad} = \frac{\text{aguanta}}{\text{aguanta} + \text{arreglo}}$$

*(El «Tu turno 5»: `aguanta / (aguanta + arreglo)`. Con el paréntesis.)*

Tres robots:

| | Piezas por hora |
|---|---|
| Rápido y delicado: se para cada 20 minutos, y tardan 10 en venir | **320** |
| El mismo, con alguien al lado que tarda 1 | 457 |
| Un 20 % más **lento**, y se para una vez por turno | 376 |

El rápido, en el papel, hace 480. Y pierde un tercio del día esperando a que venga alguien. El lento, que nadie quería comprar, lo **adelanta**.

Es la liebre y la tortuga. Con la diferencia de que aquí la liebre no se duerme por vaga. Se duerme porque nadie la despierta.

Fíjate también en el segundo. El **mismo** robot, y pasa de 320 a 457. No se ha tocado el robot. Se ha tocado lo que tardan en venir. A veces lo que hay que mejorar no es la máquina. Es el pasillo.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Sumar las probabilidades de los pasos | Sale más de 100 | Si tienen que pasar **todas**, se multiplican |
| Acelerar el paso más fácil de acelerar | Un dineral para ganar un segundo | Mide, y ve al que más tarda |
| Prometer con 20 pruebas | El primer lunes malo te deja mal | La regla del tres |
| Contar solo las piezas malas | Se te escapan las paradas | Las buenas por hora del turno **entero** |

---

## Parte 8 · Lo que está simplificado

**Los fallos casi nunca van cada uno por su cuenta.** Si se va una nube y entra el sol por la ventana, fallan **todas** las de la tarde. Multiplicar supone que cada paso tira su propio dado.

**El segundo intento no siempre es como el primero.** Los tercos, de la Parte 3.

**La regla del tres es una aproximación.** Con 20 piezas dice 15 de cada 100. La cuenta exacta, 14. Desde unas 30, ni se nota.

**En las fábricas, las tres cuentas se multiplican en una sola.** Lo que está en marcha, lo rápido que va y lo que sale bien. Se llama **OEE**, y un 85 por ciento se considera muy bueno. ¿Parece poco? Un 95 en cada una de las tres: 0,95 · 0,95 · 0,95 = **0,86**. Otra vez la boda.

---

## Parte 9 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| En el 1, con (0,5 y 2) te sale 1 | Has multiplicado por los pasos. Es **elevado**, con dos asteriscos |
| En el 2, más intentos dan peor resultado | Falta alguno de los dos `1 -` |
| En el 3, el ciclo sale más largo que antes | Se **quita** el paso, y se pone el paso partido por las veces |
| En el 5 sale más de 1 | Falta el paréntesis de abajo |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Fiabilidad | La probabilidad de que salga bien |
| Cuello de botella | El paso que marca el ritmo de todos |
| Regla del tres | Sin fallos en $n$ pruebas, falla menos de $3/n$ |
| Disponibilidad | La parte del tiempo que está en marcha |
| MTBF y MTTR | En inglés: lo que aguanta sin pararse, y lo que se tarda en arreglarlo |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La cadena | Partes 1 y 2 |
| 3. Otra oportunidad | Parte 3 |
| 4. El cuello de botella | Parte 4 |
| 5. ¿Cuánto puedes prometer? | Parte 5 |
| 6. Lo que cuesta pararse | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 7 y 8 |
| 9. Palabras nuevas | Parte 10 |

Hora y media, y cinco «Tu turno», todos de una línea. El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: una boda con todo preparado. Y un fotógrafo, con su trípode, en la plaza de otro pueblo.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** En P8.6, una red aprende justo lo que a las reglas les falta. Si hoy algo se te resiste, será la segunda cuenta, la de los `1 -`. Coge una moneda y tírala dos veces. Escribe las cuatro cosas que pueden pasar. Tacha las que tienen alguna cara. ¿Cuántas quedan?
