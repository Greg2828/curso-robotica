# Carta del cuaderno C8.4

## El sillón del barbero

*Para leer antes de abrir `C8.4_inercia_y_gravedad.ipynb`. Va después de la carta de P8.4.*

---

Querido nieto:

¿Te acuerdas de don Damián, el barbero tuerto? Tenía un sillón de hierro y cuero que **giraba**. Los sábados, después de cerrar, nos dejaba subir de uno en uno.

Uno se sentaba. Los demás lo empujaban. Y vueltas.

Un día le tocó a mi hermano. Iba con los brazos abiertos, como un avión, dando vueltas despacito. Se mareó, y se encogió. Se abrazó las rodillas.

Y el sillón se puso a girar como un **demonio**.

Nadie lo había tocado. Estábamos todos con las manos quietas. Salió despedido contra las toallas.

—¿Quién ha empujado? —gritó, desde el suelo.

—Tú —dijo don Damián, sin levantar la vista de la navaja—. Has cerrado los brazos.

Me subí yo, y lo probé. Brazos abiertos, despacio. Brazos cerrados, un remolino. Abiertos, despacio otra vez. Toda la tarde. No entendía nada, y era lo mejor que me había pasado en la vida.

Hoy lo vas a entender. Y con la misma cuenta vas a ver por qué un brazo de robot se cae, y tres maneras de que no se caiga.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De C1.3:** la Tierra tira de cada kilo con 9,81 newtons.
>
> **De C1.1:** el sitio de dentro de un instante es el de ahora, más la velocidad por el tiempo.
>
> **De P8.4:** aguantar un peso cuesta los kilos, por 9,81, por lo que **sube** si giras un poquito.

---

## Parte 1 · El muro

En P8.4, el brazo averiguó cuánto pesa, y dejó de caerse.

> **¿Por qué saber lo que pesas te sujeta?**

---

## Parte 2 · La palanca

### 2.1 · En horizontal

Estira el brazo de lado, con una botella en la mano. A los dos minutos te duele el hombro. Ahora deja caer el brazo, con la misma botella. Podrías estar así toda la tarde. *(Es la maleta de cartón.)*

No cuenta solo el peso. Cuenta lo lejos que está del hombro, medido **en horizontal**. A eso se le llama **par**:

$$\text{par} = \text{masa} \cdot 9{,}81 \cdot \text{distancia en horizontal}$$

Un kilo a un metro: 9,81. Cuatro kilos a 25 centímetros: 4 · 9,81 · 0,25 = **9,81**. Lo mismo. Y cuatro kilos a 25 centímetros por **detrás**: −9,81. El signo dice hacia qué lado tira.

*(El «Tu turno 1»: `masa * 9.81 * horizontal`.)*

### 2.2 · Un mapa de lo que cuesta

![A la izquierda, el mapa de las posturas: cada punto es una postura del brazo, y el color dice lo que empuja el hombro. Hay dos zonas brillantes, con el brazo estirado, y una franja negra que cruza el mapa en diagonal. A la derecha, tres brazos: estirado, 58; recogido, 29; equilibrado, 5](imagenes/C8.4_lo_que_cuesta_estar_asi.png)

Es el mapa de las palancas de Paco. Cada punto, una postura. Aquí el color dice lo que **cuesta** estar en ella.

Lo brillante es el brazo estirado. Y hay una franja **negra** que lo cruza de arriba abajo. Posturas en las que no cuesta **nada**. Lo que cuelga por delante se compensa con lo que cuelga por detrás.

El brazo verde está casi en ella. El rojo empuja **once veces** más, con el mismo cuerpo. Es lo que haces tú cuando llevas una mochila pesada, y te inclinas hacia delante.

---

## Parte 3 · La pereza de girar

### 3.1 · Dos veces la distancia

Quita la gravedad. Estamos en el espacio, y nada pesa. ¿Cuesta girar una barra con dos bolas en las puntas?

Sí. Las bolas quieren seguir como están. Hay que convencerlas. A esa pereza se le llama **inercia**.

Otra vez cuenta la distancia. Pero ahora, **dos veces**. Aleja la bola el doble:

- Tiene que recorrer el doble de camino en el mismo tiempo.
- Y tú la mueves desde el eje, con una palanca el doble de larga en tu contra. Otra vez el doble.

El doble del doble es **cuatro**:

$$\text{inercia} = \text{masa} \cdot \text{distancia}^2$$

Dos kilos a un metro: 2. A dos metros: **8**. A medio metro: 0,5.

*(El «Tu turno 2»: `masa * distancia**2`.)*

### 3.2 · El mismo empujón

El brazo, girando sobre su base. El mismo empujón, medio segundo:

| | Pereza | Acaba girando a |
|---|---|---|
| Estirado | 3,94 | 363 grados por segundo |
| A medias | 2,55 | 563 |
| **Recogido** | **0,99** | **1.453** |

Cuatro veces más deprisa. Por eso en P8.2 y P8.3 salía a cuenta **recogerse** antes de girar.

### 3.3 · Mi hermano

Y ahora, el sillón. El cuaderno lo hace con un patinador de 60 kilos. Gira a una vuelta por segundo, con los brazos estirados. Los cierra. ¿A cuánto gira?

A **cinco** vueltas por segundo. Y nadie lo ha empujado.

Hay una cosa que no cambia si nadie toca nada: la pereza por la velocidad. Si la pereza baja a la quinta parte, la velocidad tiene que subir cinco veces. No le queda otra.

Con esto me quedé pensando. Ir cinco veces más deprisa no puede salir **gratis**. Hice la cuenta de la energía, la de C7.3. Antes, 152 julios. Después, 765. ¿De dónde han salido 600 julios?

De sus **brazos**. Cuesta cerrarlos. Tiran hacia fuera, y hay que hacer fuerza para meterlos. Mi hermano sí había empujado. Se había empujado él, abrazándose. Don Damián tenía razón, como siempre.

Pruébalo en una silla de oficina, con un libro en cada mano. Con cuidado, y sin toallas cerca.

---

## Parte 4 · La ley de lo que gira

Ya tienes las dos piezas. Lo que **empuja** el motor, menos lo que tira el **peso**, menos lo que se come el **roce**, es lo que queda para acelerar. Y cuanta más pereza, menos acelera:

$$\text{aceleración} = \frac{\text{empuje} - \text{peso} - \text{roce}}{\text{inercia}}$$

A mano. Empuja 10, el peso tira 4, el roce se come 1. Quedan 5. Con pereza 5: **1**. Y si no empuja nada, con peso 4 y pereza 2: **−2**. Se cae.

*(El «Tu turno 3»: `(empuje - peso - roce) / inercia_total`. Con el paréntesis.)*

Con esta línea se adivina el **futuro**. Sabes dónde está, y a qué velocidad va. Calculas la aceleración. Das un pasito de una milésima. Y vuelta a empezar. Es lo que hace MuJoCo por dentro, desde el primer cuaderno.

El cuaderno suelta una barra desde la horizontal, con un peso en la punta. Cae. Se pasa de largo, hasta −141 grados. Vuelve. Se vuelve a pasar. Y se va parando, colgando a −90.

Es un **péndulo**. Y nadie ha programado un péndulo. Han escrito lo que pasa en una milésima de segundo, y ha salido solo.

> **Buen sitio para parar.** El peso cuesta según lo lejos que esté, en horizontal. La pereza, según lo lejos que esté, dos veces. Y con lo que sobra, se acelera.

---

## Parte 5 · Tres maneras de no caerse

### 5.1 · El bruto, el cabezota y el que se conoce

La barra tiene que quedarse a 0 grados. ¿Cómo mandas en el motor?

**Ser bruto.** El motor empuja según lo que le falta. Si se cae mucho, que empuje más por cada grado. Un muelle más duro.

**Ser cabezota.** Si un rato después sigue faltando algo, que vaya empujando cada vez más, hasta que no falte. Lleva una cuenta, y en cada instante le suma lo que falta, por lo que dura el instante. Llevaba 1, faltan 0,5 durante una décima: **1,05**. Es la «I» del PID.

*(El «Tu turno 4»: `cuenta + falta * paso`.)*

**Conocerse.** Empujar de entrada lo que pesas. Y que el muelle arregle lo poco que falte.

![Cuatro barras que tendrían que estar a cero grados. La blanda se cae diez y ahí se queda. La dura se cae uno y al principio vibra. La blanda y cabezota se cae casi ocho y en segundo y medio vuelve a cero. La que se conoce ni se mueve](imagenes/C8.4_tres_maneras.png)

- La **blanda** se cae 10 grados, y ahí se queda. Para empujar, algo le tiene que faltar.
- La **dura**, 1 grado. Diez veces más dura, diez veces menos. Nunca cero. Y al principio **vibra**.
- La **cabezota** acaba en cero sin saber nada de su peso. Está en casi todas las máquinas. Pero tarda más de un segundo, y mientras tanto se ha caído 8 grados.
- La que **se conoce** ni se mueve.

No son enemigas. Los robots buenos llevan las dos últimas. Empujan lo que creen que pesan, y una cabezota pequeñita arregla lo que no sabían. Lo probé: una que cree pesar un 30 por ciento menos se cae 3 grados para siempre. Con un poco de cabezota al lado, a los tres segundos está a cero.

### 5.2 · La cabezota se enfada

El cuaderno avisa en una línea de la tabla de errores: «ser cabezota **sin límite**: si algo lo sujeta, la cuenta crece sin parar, y al soltarlo da un latigazo». Quise verlo.

Cogí la barra blanda y cabezota, la bajé a −15 grados, y la sujeté ahí **cinco segundos**. Ella, por dentro, sumando. «Me faltan 15. Me siguen faltando 15. Me siguen faltando…» Y la solté:

![La barra está a cero. Alguien la sujeta cinco segundos a menos quince. Al soltarla, la que no tiene tope sale disparada hasta ciento veintisiete grados. La que tiene tope sube tres y se queda en cero](imagenes/C8.4_la_cabezota_se_enfada.png)

**127 grados.** Casi media vuelta. Con cuatro kilos y medio en la punta.

La verde lleva un tope en la cuenta. Sube 3 grados, y ya está.

Quédate con esto si un día trabajas al lado de una máquina atascada. Lo peligroso no es el atasco. Es el momento de **desatascarla**. Lleva un rato acumulando ganas.

---

## Parte 6 · ¿Y por qué no el muelle duro?

El muelle duro casi no se cae, y no hace falta aprender nada. ¿Para qué complicarse?

Porque un brazo duro es un brazo **peligroso**. Si algo se le pone delante, un dedo tuyo, por ejemplo, empuja con todo. El par es la fuerza del muelle por lo que le falta. Y en la punta, eso dividido entre el largo.

Con un muelle de 200, 0,1 radianes y 80 centímetros: 200 · 0,1 / 0,8 = **25** newtons.

*(El «Tu turno 5»: `fuerza * radianes / largo`.)*

Si se le cruza algo 5 grados antes de llegar:

| | Aprieta con |
|---|---|
| Muelle blando | 22 newtons: un pellizco |
| Diez veces más duro | **218**: 22 kilos encima del dedo |

Por eso los robots que trabajan al lado de personas son blandos. Y por eso **tienen** que saber lo que pesan. Si no, la única manera de no caerse sería ser duros.

> **Quien se conoce puede permitirse ser blando.**

Escríbelo en algún sitio. No solo vale para robots.

---

## Parte 7 · Si se equivoca un poco

Nadie se conoce del todo. ¿Y si cree que pesa un 10 por ciento más, o un 30 por ciento menos?

| Cree que pesa… | Se queda a |
|---|---|
| Nada: no sabe | −10 grados |
| El 70 % | −3 |
| El 90 % | −1 |
| Lo que pesa | 0 |
| El 130 % | +3 |
| El **200** % | **+10** |

Aunque se equivoque en un 30 por ciento, se cae la **tercera parte** que si no supiera nada. Saber algo, aunque sea mal, ayuda mucho. El muelle se encarga del resto.

La última fila es mía. ¿Cuándo deja de ayudar? Cuando crees que pesas el **doble**. Ahí te vas hacia arriba tanto como te caías. A partir de ahí, mejor no saber nada. Es muchísimo margen.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Medir la distancia a lo largo del brazo | Con el brazo colgando sale que cuesta mucho | La distancia es en **horizontal** |
| Olvidar el cuadrado en la inercia | El brazo estirado parece fácil de girar | La distancia cuenta dos veces |
| Ser cabezota sin límite | El latigazo de 127 grados | Pon un tope a la cuenta |
| Arreglarlo todo con un muelle duro | Vibra, y hace daño | Blando, y que se conozca |

---

## Parte 9 · Lo que está simplificado

**Las masas no son puntos.** El brazo de arriba es un tubo de 8 kilos. Repartirlo entre sus extremos da bien el peso, pero solo aproxima la inercia.

**Con varios motores a la vez, unos se empujan a otros.** Si giras la base con el codo doblado, el antebrazo quiere salirse hacia fuera, como en un tiovivo. Son las fuerzas de Coriolis y la centrífuga. En P8.4 iban incluidas, porque mirábamos la aceleración de cada **punto**, y no la de cada motor.

**El roce de verdad es peor.** Los engranajes se pegan un poco antes de arrancar. En la etapa 14 habrá que medirlo.

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Al estirarse, la pereza baja | Te falta el cuadrado, o lo has puesto en la masa |
| La barra sube en vez de caer | En la ley, el peso y el roce **restan** los dos |
| La barra se vuelve loca y sale `nan` | Falta el paréntesis de arriba: solo divides el roce |
| La cabezota no llega a cero | En `sumar_lo_que_falta` se suma a la `cuenta`. No la sustituyas |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Par | Fuerza por distancia. Lo que hace girar |
| Momento de inercia | Lo que cuesta cambiar un giro. La pereza |
| Dinámica | La parte de la física que va de las fuerzas al movimiento |
| Dinámica inversa | Al revés: del movimiento que quieres, a las fuerzas que hacen falta. Lo de P8.4 |
| Término integral | La cuenta de la cabezota |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. La palanca | Partes 1 y 2 |
| 3. La pereza de girar | Parte 3 |
| 4. La ley de lo que gira | Parte 4 |
| 5. Tres maneras de no caerse | Parte 5 |
| 6. ¿Y por qué no el muelle duro? | Parte 6 |
| 7. Si se equivoca un poco | Parte 7 |
| 8 y 9. Errores típicos y lo simplificado | Partes 8 y 9 |
| 10. Palabras nuevas | Parte 11 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un sillón de barbero dando vueltas como un demonio, y nadie que lo haya empujado.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** En P8.5, el brazo entra a trabajar. Si hoy algo se te resiste, será el cuadrado de la pereza. Coge una escoba por el centro, y gírala deprisa a un lado y a otro. Ahora ponle una zapatilla en cada punta. Pesa casi lo mismo. Gírala.
