# Carta del cuaderno C7.2

## La cadena de cubos

*Para leer antes de abrir `C7.2_las_fases_de_una_cogida.ipynb`. Va después de la carta de P7.2.*

---

Querido nieto:

Una noche de julio se quemó el pajar de los Pardal.

No había bomberos. Había un pozo, y estaba lejos. Salió el pueblo entero y se puso en fila, del pozo al pajar. Veinte personas. Uno llenaba un cubo y lo pasaba. El siguiente, al siguiente. Y el último lo tiraba al fuego.

Al pajar llegaban cubos **medio vacíos**. El alcalde se desesperaba: «¿Quién está tirando el agua?» Nadie. Cada uno derramaba un chorrito. Un chorrito de nada, menos de una décima parte. Pero eran veinte.

Hasta que mi abuela, que iba la séptima, se plantó. Cogió el botijo de casa, y cubo que le llegaba falto, cubo que **rellenaba**, antes de pasarlo. Las de al lado hicieron lo mismo. Y el fuego se apagó.

Coger un vaso parece un gesto. Es una fila. Cinco manos que se pasan un cubo. Hoy vas a ver las cinco, con lo que nota la piel en cada una. Y por qué cinco pasos muy buenos, seguidos, dan un resultado regular.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P4.1:** la piel de la yema mide con cuántos newtons la empujan.
>
> **De P4.4:** un dedo puede tirar de lado, sin resbalar, lo que aprieta por el roce.
>
> **De C7.1:** la mitad de tiempo pide cuatro veces más aceleración.

---

## Parte 1 · El muro

La mano de P7.2 coge el cilindro cien veces de cada cien. Muy bien. ¿Y **qué** hace, exactamente, en ese segundo y medio?

> **Si mañana falla, ¿en qué paso ha fallado?**

---

## Parte 2 · Cuando pasa algo

### 2.1 · El primer sí

Se graba una cogida del cilindro de 50 milímetros. Cada 4 milésimas de segundo se apunta lo que nota cada yema y lo que ha subido el cilindro.

Lo primero es saber **cuándo** pasa cada cosa. Se pregunta: ¿pasa ya del límite? Sale una lista de noes y síes. Y se busca el **primer sí**:

```text
t:          0,1    0,2    0,3    0,4
medida:      0      0      5      9
¿más de 1?   no     no     sí     sí
                           ↑ el primero: 0,3
```

*(El «Tu turno 1»: `t[np.argmax(medida > limite)]`. Es un truco. `argmax` busca el mayor. Y como un sí vale 1 y un no, 0, el «mayor» es el primer sí que encuentra.)*

### 2.2 · La película

![Arriba, lo que nota cada yema durante la cogida. Abajo, lo que sube el cilindro. Entre que toca la primera yema y se despega el cilindro pasan unas cuatro décimas](imagenes/C7.2_la_pelicula.png)

La primera yema toca a los **0,98** segundos. El cilindro se despega de la mesa a los **1,40**. Cuatro décimas de nada. ¿De nada?

Mira la parte de arriba. Es cuando pasa **todo**. Llega el corazón, luego el índice, luego el anular. Entre los tres juntan casi 40 newtons. Todavía no se ha movido nada, y la mano ya ha hecho lo difícil.

Dos cosas más, que se ven y no se esperan. El índice **castañetea** mientras sube: resbala, muerde, resbala, muerde. Y el pulgar, en amarillo, marca **cero** de principio a fin. En esta cogida no pinta nada. El cilindro de 50 está entre tres dedos y la palma.

### 2.3 · Cinco fases

| Fase | Qué hace | Qué la termina | Quién avisa |
|---|---|---|---|
| **Acercarse** | Viaja con la mano abierta | La primera yema toca | La piel |
| **Apretar** | Cierra, y la fuerza crece | Aprieta lo bastante | La piel |
| **Despegar** | Tira hacia arriba | El cilindro deja la mesa | El ojo, y la piel |
| **Llevar** | Sube | Llega a su altura | El ojo |
| **Aguantar** | No se mueve | Tú decides | La piel, si resbala |

Roland Johansson y Göran Westling lo midieron en personas, en los años ochenta, con un objeto lleno de sensores.

Lo importante es la tercera columna. Cada fase tiene **su aviso**. Un programa que solo mira el reloj («cierra medio segundo y sube») no se entera si algo va mal. Pasa el cubo aunque esté vacío. El nuestro, de momento, es de esos.

---

## Parte 3 · El ascensor

En un ascensor que arranca hacia arriba te notas más pesado. Las rodillas lo saben. Al cilindro le pasa igual. Mientras acelera, la mano aguanta su peso **y** lo que hace falta para acelerarlo:

$$\text{carga} = \text{masa} \cdot (9{,}81 + \text{aceleración})$$

*(El «Tu turno 2» es esa línea. Un kilo que acelera a 2 carga 11,81 newtons.)*

Un cilindro de 150 gramos, 12 centímetros hacia arriba:

| Lo sube en… | Carga | Más que quieto |
|---|---|---|
| 2 s | 1,50 N | 2 % |
| 0,8 s | 1,63 N | 11 % |
| 0,4 s | 2,12 N | 44 % |
| 0,2 s | 4,07 N | **176 %** |

En dos décimas de segundo, la carga es **casi el triple**. Un apretón que sobraba con el cilindro quieto se queda corto justo al arrancar.

Por eso las cosas se escapan al principio, y no a mitad de camino.

> **Buen sitio para parar.** Una cogida son cinco fases, y cada una acaba cuando pasa algo. Y al arrancar, las cosas pesan más.

---

## Parte 4 · El margen

### 4.1 · Cuántas veces de más

El cilindro cuelga del **roce**. Cada dedo que aprieta puede tirar de él hacia arriba, como mucho, su apriete por el roce. Entre todos tienen que poder con la carga. Pueden con más. Y lo que sobra es el **margen**:

$$\text{margen} = \frac{\text{roce} \cdot \text{suma de los aprietes}}{\text{carga}}$$

Dos yemas que aprietan 5 newtons cada una, roce 0,8, carga 4: 0,8 · 10 / 4 = **2**. Podrían con el doble. Con un 1, está a punto de resbalar.

*(El «Tu turno 3»: `roce * np.sum(aprietan) / carga`.)*

Con las cogidas de P7.2, y un cilindro de 150 gramos:

| Cilindro | Aprietan entre todas | Margen |
|---|---|---|
| 30 mm | 41 newtons | **22** |
| 50 | 38 | 21 |
| 70 | 48 | **26** |

Muchísimo más de lo que hace falta. Johansson y Westling midieron en personas un margen de **poco más de 1**. Tú aprietas casi lo justo, y corriges si algo resbala.

Nuestra mano aprieta a lo bruto. Porque la nota de P7.2 no decía nada de apretar poco. Con un cilindro macizo da igual. Un vaso de papel lo hace una bola. Es lo primero que habrá que arreglar en P7.4.

### 4.2 · ¿Y si pesa más?

El cuaderno le va poniendo cilindros cada vez más pesados a la misma postura, sin decírselo:

| Gramos | Margen, en la cuenta | ¿Lo sube? |
|---|---|---|
| 150 | 21,6 | sí |
| 1.000 | 2,9 | sí |
| 2.000 | 1,5 | sí |
| 3.000 | **1,0** | sí |
| 4.000 | **0,8** | ¡sí! |
| 6.000 | 0,5 | no: ni se despega |

Con 3 kilos el margen es 1. Debería estar resbalando. Y con 4 todavía sube. ¿Se equivoca la cuenta?

No. Le falta un dato. Solo suma las **yemas**. La palma también sujeta. Lo que pasa es que la palma no tiene piel, y no dice nada. Es quien te está ayudando a llevar el armario por detrás, y tú pensando «qué poco pesa».

Cuando una cuenta y el mundo no cuadran, no tires la cuenta. Pregunta quién falta.

---

## Parte 5 · Una cadena de aciertos

### 5.1 · Los cubos

Coger tiene cinco fases, y tienen que salir bien **las cinco**. Si cada una sale 9 veces de cada 10, ¿cuántas sale todo?

Haz la fila. De cada 100 intentos, 90 pasan la primera. De esos 90, pasan la segunda 81. De esos 81, 73. Luego 66. Luego **59**.

```text
0,9 · 0,9 · 0,9 · 0,9 · 0,9 = 0,59
```

Se **multiplican**. *(El «Tu turno 4»: `np.prod(aciertos)`.)*

| Cada fase sale… | Con 5 fases | Con 20 |
|---|---|---|
| 90 de cada 100 | **59** | 12 |
| 97 | 86 | 54 |
| 99 | 95 | 82 |
| 99,9 | 99,5 | 98 |

Nueve de cada diez parece mucho. Con cinco pasos seguidos, falla **cuatro de cada diez** veces. Con veinte, casi siempre. Es la razón de que el vídeo de un robot quede tan bien, y una fábrica lo rechace.

### 5.2 · Al revés

Si quieres que todo salga una `meta`, ¿cuánto tiene que salir cada fase? Es deshacer una potencia. Una raíz:

$$\text{cada fase} = \text{meta}^{1/\text{fases}}$$

Para que cinco fases salgan 9 de cada 10, cada una tiene que salir **97,9** de cada 100. Para el 99,9, cada una, 99,98. Dos fallos de cada **diez mil**.

*(El «Tu turno 5»: `meta ** (1 / fases)`. Los paréntesis son obligatorios. Sin ellos hace otra cosa.)*

### 5.3 · Mi abuela y el botijo

Hay otra salida. El cuaderno la menciona de pasada, y para mí es lo más importante de la carta. En vez de hacerlo perfecto, **darse cuenta y repetir** esa fase.

¿Cuánto se gana? Si una fase sale 9 de cada 10, fallar dos veces **seguidas** pasa 1 de cada 100. Así que, con un segundo intento, sale 99 de cada 100. Eché las cuentas de la fila entera:

| Cada fase sale… | 5 fases, sin repetir | **Con un segundo intento** | Con dos más |
|---|---|---|---|
| 90 de cada 100 | 59 | **95** | 99,5 |
| 97 | 86 | **99,6** | 100 |

Y con **veinte** fases de 90, de 12 se pasa a **82**. Con dos intentos más, a 98.

Nadie ha mejorado su pulso. Siguen derramando el mismo chorrito. Solo miran el cubo antes de pasarlo.

Es la diferencia entre un robot de vídeo y uno de fábrica. Y es la razón de que cada fase necesite **su aviso**. Quien no nota que ha fallado no puede repetir. Eso empieza en 7.3.

> **Cada fase acaba con un aviso. Y los aciertos se multiplican.**

---

## Parte 6 · ¿Y la cámara?

Mira otra vez la tabla de las fases. El ojo manda **antes** de tocar. Dónde está, cuánto mide, por dónde entro. En cuanto la yema toca, los dedos tapan el vaso, y casi todo lo dice la piel. Cuando el vaso se despega, vuelve el ojo. ¿Sube conmigo?

El ojo y la piel no compiten. Se **turnan**. En 7.7, una red tendrá que aprender ella sola a quién hacer caso en cada momento.

---

## Parte 7 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Calcular el apriete con el peso, quieto | Se escapa al arrancar | Con la carga: peso **y** aceleración |
| «Cada paso va bien, luego todo va bien» | Falla mucho más de lo que creías | Los aciertos se multiplican |
| Pasar de fase por el **reloj** | Sube sin haber cogido | Pasar de fase por el **aviso** |

---

## Parte 8 · Lo que está simplificado

**Las fases no son independientes.** Si la mano llega torcida, apretará peor. El producto es una primera cuenta, y suele quedarse cerca. Y al repetir pasa lo mismo: si ha fallado por algo que sigue ahí, fallará otra vez.

**El roce lo conocemos.** Vale 0,8 porque lo hemos puesto nosotros. La mano no lo sabe.

**Falta la palma.** El margen de verdad es algo mayor que el de tu cuenta.

---

## Parte 9 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Toca a los 0,0 segundos | El límite es demasiado bajo, o la medida nunca lo pasa: si no hay ningún sí, `argmax` da el primer sitio |
| La carga sale de miles | La masa va en **kilos**, no en gramos |
| `meta ** 1 / fases` da un número raro | Faltan los paréntesis: `(1 / fases)` |

---

## Parte 10 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Fase | Un trozo de la tarea que acaba con un aviso |
| Carga | Lo que aguanta la mano: el peso y lo que cuesta acelerarlo |
| Margen | Con cuántas veces más carga podrías |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. ¿Cuándo ha tocado? | Partes 1 y 2 |
| 3. Lo que pesa mientras sube | Parte 3 |
| 4. El margen | Parte 4 |
| 5. Una cadena de aciertos | Parte 5 |
| 6. Y la cámara | Parte 6 |
| 7 y 8. Errores típicos y lo simplificado | Partes 7 y 8 |
| 9. Palabras nuevas | Parte 10 |

Dos horas, y cinco «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: una fila de gente en la noche, y una mujer con un botijo, rellenando.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Coger ya sabe. En P7.3 tiene que hacer algo que parece más fácil y no lo es: **soltar**. De pie, en su sitio, y sin golpe. Si hoy algo se te resiste, será que los aciertos se multipliquen. Coge una moneda. ¿Cuánto cuesta sacar cinco caras seguidas? Pues cada cara es una fase, y a esa mano le ha tocado una moneda bastante mejor que la tuya.
