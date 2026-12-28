# Carta del cuaderno C4.2

## El jamón de la feria

*Para leer antes de abrir `C4.2_dos_opiniones.ipynb`. Va después de la carta de P4.2.*

---

Querido nieto:

En la feria del pueblo colgaban un jamón de una cuerda, y por unas monedas podías decir cuánto pesaba. El que más se acercaba se lo llevaba a casa.

Yo no tengo mano para eso. Así que hacía trampa, una trampa legal: me quedaba cerca y escuchaba. Estaba **Ana**, la de la tienda de ultramarinos, que llevaba treinta años cortando y pesando. Fallaba, pero fallaba poco. Y estaba **Blas**, el maestro, que era muy listo para todo menos para los jamones. Fallaba el doble que Ana.

Un año, Ana dijo un número y Blas, otro. ¿Qué escribo yo en el papelito?

La respuesta de todo el mundo es: «Lo que diga Ana, que sabe más». Y suena sensata. Pues está **mal**. Había un número mejor que el de Ana, y para encontrarlo hacía falta Blas.

Hoy vas a calcular ese número. Y al terminar, sin haber cambiado de tema, sabrás de dónde sale la `k` de la carta anterior.

Se lee en una hora. El sitio para partirla es el final de la Parte 4.

> **Lo que necesitas de antes**
>
> **De P4.2:** opinión y duda. Y `k`, qué parte de la sorpresa te crees.
>
> **De C3.2 y C3.3:** en el punto más bajo de una curva, la pendiente es cero. Y cómo se saca la pendiente de un cuadrado.
>
> **De C2.5:** la media de `n` medidas tiembla la raíz de `n` veces menos. Hoy, por fin, por qué.

---

## Parte 1 · Por qué la raíz

### 1.1 · El paseo de la moneda

Llevo desde la etapa 2 diciéndote que cien lecturas tiemblan diez veces menos. ¿Por qué diez, y no cien? Vamos a pasear.

Ponte en mitad de un pasillo larguísimo. Tira una moneda. Cara, un paso a la derecha. Cruz, un paso a la izquierda. Tírala **cien veces**. ¿A qué distancia acabas de donde empezaste?

No a cien pasos: tendrían que salir cien caras. Tampoco a cero, porque sería mucha casualidad que se deshicieran todos justos. A alguna distancia entre medias. El cuaderno lo hace dos mil veces y mide lo típico:

| Pasos | Distancia típica |
|---|---|
| 4 | 2,0 |
| 25 | 5,0 |
| 100 | 10,0 |

![Sesenta caminos grises que salen del mismo punto y se van abriendo. Dos curvas naranjas, la raíz del número de pasos, los envuelven a medias](imagenes/C4.2_el_paseo_de_la_moneda.png)

La raíz. Aparece ella sola, tirando una moneda al aire.

### 1.2 · Con dos pasos, a mano

Con una tabla y dos monedas se ve de dónde viene. Hay cuatro posibilidades, todas igual de fáciles:

| Primera | Segunda | Acabas en | Al cuadrado |
|---|---|---|---|
| +1 | +1 | 2 | 4 |
| +1 | −1 | 0 | 0 |
| −1 | +1 | 0 | 0 |
| −1 | −1 | −2 | 4 |

La media de la última columna: (4 + 0 + 0 + 4) / 4 = **2**. Dos pasos, dos. Hazla con tres monedas, que son ocho posibilidades, y saldrá 3. Con cien, 100. Lo que crece parejo con los pasos no es la distancia. Es la distancia **al cuadrado**. Y si el cuadrado es 100, la distancia es 10.

¿Y por qué se portan tan bien los cuadrados? Por algo que ya sabes del colegio. El cuadrado de una suma son tres trozos:

$$(x + y)^2 = x^2 + y^2 + 2xy$$

El primero y el segundo son siempre positivos. El tercero, `2xy`, unas veces es positivo, cuando los dos tiran para el mismo lado, y otras negativo. Si cada uno va **a su aire**, a la larga se borra. Y quedan los otros dos, sumados.

> **Los errores que van cada uno por su lado se suman en cuadrado.**

A que dos cosas vayan cada una por su lado se le llama ser **independientes**: saber una no te dice nada de la otra. Y al cuadrado del temblor se le llama **varianza**. Es la que se lleva bien con las sumas.

Guárdate ese tercer trozo, `2xy`. Volverá en la Parte 7, y con malas noticias.

### 1.3 · Y ahora, la media

Cien lecturas que tiemblan 8 cada una:

```text
     cada una, al cuadrado                 8 × 8        =     64
     las cien, sumadas                     100 × 64     =  6 400
     la suma tiembla la raíz de eso                     =     80
     la media es la suma entre cien        80 / 100     =    0,8
```

De 8 a 0,8. Diez veces menos. La suma tiembla **más** que una sola, diez veces más. Pero al hacer la media divides entre cien. Diez para arriba, cien para abajo. Ahí tienes la raíz.

Y por eso en la carta anterior salía por todas partes `duda ** 2 + temblor ** 2`. No era una manía mía.

---

## Parte 2 · Ana y Blas

### 2.1 · Los números

El jamón lo dejamos para la feria. El cuaderno usa algo más pequeño. **Ana**, con una báscula buena, dice **60** gramos, y suele fallar 4. **Blas**, a mano, dice **70**, y suele fallar 8.

Tres ideas razonables:

- **Hacer la media**: 65. Es darles el mismo crédito a los dos. Y no se lo merecen.
- **Hacer caso solo a Ana**: 60. Es tirar a la basura lo que sabe Blas. Que es poco, pero no es nada.
- **Una mezcla**: partir de Ana, y moverse un poco hacia Blas.

La tercera la has escrito ya, con otros nombres:

```text
     mezcla   =   Ana   +   k   ×   (Blas − Ana)
```

Con `k = 0`, solo Ana. Con `k = 1`, solo Blas. Con 0,5, la media. ¿Cuál es la mejor? Pues la que haga que la mezcla **tiemble menos**.

### 2.2 · Lo que tiembla una mezcla

Le das la vuelta a la fórmula y dice lo mismo así: *una parte `1 − k` de Ana, y una parte `k` de Blas*. Si `k` es 0,2, ocho décimas de una y dos décimas del otro.

El temblor de cada uno **se encoge** en esa proporción. Ocho décimas de Ana tiemblan ocho décimas de lo que tiembla Ana. Y como fallan cada uno por su lado, se suman en cuadrado:

$$\sqrt{\big((1-k)\,a\big)^2 + \big(k\,b\big)^2}$$

A mano, mitad y mitad, con unos temblores fáciles, 3 y 4:

```text
     media parte del que tiembla 3        1,5     al cuadrado    2,25
     media parte del que tiembla 4        2       al cuadrado    4
     suman                                                       6,25
     la raíz                                                     2,5
```

Mira ese 2,5. Es **menos que 3 y menos que 4**. Los dos juntos fallan menos que el mejor de los dos.

*(El «Tu turno 1» es copiar esa fórmula del enunciado. Lo que hay que hacer con ella no es escribirla: es leerla. Dos temblores encogidos, sumados en cuadrado.)*

### 2.3 · La sorpresa del día

Ahora con los de verdad, 4 y 8, y probando todas las `k`:

![Una curva en forma de cuenco. En k igual a cero vale 4, baja hasta un punto marcado en 0,2, vuelve a cruzar el 4 en 0,4 y sube hasta 8 en k igual a uno](imagenes/C4.2_la_mejor_mezcla.png)

Ana sola está en el extremo izquierdo: 4. Y la curva, al salir de Ana, **baja**. El fondo está en `k = 0,2`, y ahí la mezcla tiembla **3,58**.

Es menos que 4. Blas es peor que Ana. Y haciéndole un poco de caso, sale algo mejor que Ana.

(El cuaderno no se fía de la fórmula, y hace bien. Inventa cien mil pesadas de cada uno, las mezcla, y mide. Sale lo mismo.)

> **Una opinión mala no sobra, si sabes cuánto de mala es.**

Mira también el punto gris. Es la media, a medias entre los dos: 4,47. **Peor** que Ana sola. O sea que Blas ayuda si le haces el caso que se merece, y estorba si le haces más. Repartir por igual, que parece lo justo, era lo peor de las tres ideas.

### 2.4 · ¿Y si Blas es un desastre?

He seguido por mi cuenta. ¿Hasta dónde ayuda Blas?

| Blas falla… | El caso que se merece | Los dos juntos fallan |
|---|---|---|
| 4, como Ana | 0,5 | 2,83 |
| 8 | 0,2 | 3,58 |
| 16 | 0,06 | 3,88 |
| 40 | 0,01 | 3,98 |
| 100 | 0,002 | 3,997 |

Ayuda **siempre**. Cada vez menos, hasta que no se nota. Pero la columna nunca pasa de 4. Con el crédito justo, ninguna opinión estorba. Lo que estorba es el crédito mal puesto.

---

## Parte 3 · La fórmula, deducida

### 3.1 · El fondo del cuenco

Has encontrado el 0,2 probando. Ahora vamos a encontrarlo **sin probar**, y para todas las Anas y todos los Blases a la vez.

La curva tiene un fondo, y en el fondo la pendiente es cero. Eso es todo lo que hace falta.

Primero, un alivio: nos quitamos la raíz de en medio. Si algo es lo más pequeño posible, su cuadrado también. Así que el fondo está en el mismo sitio, y trabajamos con el cuadrado, que se deja mejor:

$$f(k) = (1-k)^2 a^2 + k^2 b^2$$

### 3.2 · La pendiente, trozo a trozo

El segundo trozo es el fácil. La pendiente de `k²` es `2k`, y `b²` es un número que va de acompañante: **2k·b²**.

El primero tiene un detalle. La pendiente de «algo al cuadrado» es «dos veces ese algo». Pero ese algo es `1 − k`, y **va al revés**: cuando `k` sube, él baja. Así que sale con un menos delante: **−2(1−k)·a²**. (Es la regla de la cadena de C3.4: lo de fuera por lo de dentro. Lo de dentro, `1 − k`, tiene pendiente −1.)

$$f'(k) = -2(1-k)\,a^2 + 2k\,b^2$$

Se lee como una balanza. El trozo negativo tira de `k` hacia arriba: *«hazle más caso a Blas, que así tiembla menos lo de Ana»*. El positivo tira hacia abajo: *«no tanto, que Blas también tiembla»*. En el fondo, empatan.

### 3.3 · Despejar, sin saltarse nada

```text
     que empaten                       2k·b²     =   2(1 − k)·a²
     fuera el 2 de los dos lados        k·b²     =    (1 − k)·a²
     abre el paréntesis                 k·b²     =    a²  −  k·a²
     pasa el k·a² sumando       k·b² +  k·a²     =    a²
     saca la k                    k·(b² + a²)    =    a²
     divide                             k        =    a² / (a² + b²)
```

Y ahí está. La de P4.2. Con `a` = lo que dudo yo, y `b` = lo que tiembla la piel. No era un truco, ni una receta. Es **la mejor mezcla posible**, y no hay otra.

Con Ana y Blas: 16 / (16 + 64) = 16 / 80 = **0,2**. El punto de la curva, sin haber dibujado la curva.

### 3.4 · ¿Y cuánto dudo ahora?

El cuaderno te da la duda de la mezcla ya hecha, y dice que sale «de meter esa `k` y simplificar». Es un paso con más miga de lo que parece, así que lo hacemos con números. Con `k = 0,2`:

```text
     lo de Ana       0,8 × 4  =  3,2       al cuadrado    10,24
     lo de Blas      0,2 × 8  =  1,6       al cuadrado     2,56
     suman                                                12,8
```

Y el atajo del cuaderno, `(1 − k) × a²`: 0,8 × 16 = **12,8**. Lo mismo, en una multiplicación. La raíz, 3,58.

Fíjate en lo que dice ese atajo: tu duda al cuadrado se queda en la parte de ti que **no** has cedido. Le has hecho caso a Blas en un 20 %, y tu duda, al cuadrado, baja un 20 %. Y como `1 − k` siempre es menor que 1, **siempre baja**. Ninguna opinión nueva te deja sabiendo menos.

*(El «Tu turno 2» junta las dos cosas en una función: la `k` de arriba, y la corrección que ya escribiste en P4.2, cambiando los nombres. La prueba del corrector es la que ya conoces de 3 y 4: `k` es 0,36, y de 10 a 20 hay 10. O sea, 13,6.)*

---

## Parte 4 · Dos campanas y una

### 4.1 · Dibujar una duda

Una opinión con su duda se puede dibujar. Es una **campana**: el centro es lo que dice, y el ancho, lo que duda. Alta y estrecha, alguien seguro. Baja y ancha, alguien que no lo tiene claro.

![Tres campanas. La azul, de Ana, centrada en 60. La verde, de Blas, más baja y ancha, centrada en 70. La naranja, de las dos juntas, en 62, más alta y estrecha que ninguna](imagenes/C4.2_dos_campanas_y_una.png)

Juntos dicen **62**, con una duda de 3,58. La campana naranja es más alta y más estrecha que las otras dos. Saben más juntos que cada uno por separado.

¿Y si empiezo por Blas y luego le hago caso a Ana? Entonces `k` es 0,8, porque Blas duda mucho. De 70 me muevo ocho décimas del camino hacia 60. Me quedo en 62. **Da igual el orden.** La verdad no depende de a quién le hayas preguntado primero. (Con la gente eso no siempre pasa. Con esta cuenta, sí.)

### 4.2 · Contarlo con votos

Hay una manera de llevártelo en el bolsillo, sin fórmulas. Blas duda el **doble** que Ana. ¿Cuánto crédito se merece? No la mitad. La **cuarta parte**. Porque va con los cuadrados.

O sea: a Ana le das **cuatro votos**, y a Blas, **uno**.

```text
     cuatro votos a 60        240
     un voto a 70              70
     suman                    310
     entre cinco votos         62
```

Sale 62, sin raíces ni letras. Y si llega una tercera, **Carmen**, que duda 8 como Blas y dice 66, es otro voto: 240 + 70 + 66 son 376, entre seis, 62,7. Puedes seguir sumando vecinos toda la tarde.

> **A cada opinión, el crédito que se merece. Quien duda el doble, vale la cuarta parte.**

(En los libros: *el inverso del cuadrado de su duda*. Son los votos, con corbata.)

A esto de juntar varias medidas dando a cada una su crédito se le llama **fusión de sensores**. Te lo prometí en C1.2, cuando vimos que lo sensato era fiarse **un poco** de cada sentido, según lo que suele fallar. Faltaba saber cuánto es «un poco». Pues ya lo sabes calcular.

> **Buen sitio para parar.** Los errores independientes se suman en cuadrado, y de ahí la raíz. Dos opiniones se mezclan según los cuadrados de sus dudas, y la mezcla siempre sabe más que la mejor de las dos.
>
> Lo que viene es darse cuenta de que el filtro de Kalman ya lo tienes hecho. Y luego, romperlo.

---

## Parte 5 · Kalman es Ana y Blas, cien veces por segundo

### 5.1 · La rueda

En el filtro de P4.2 no había vecinos. ¿O sí?

**Ana** es lo que yo creía. **Blas** es la lectura que acaba de llegar. Los junto. Lo que sale es una opinión nueva, mejor que las dos. Pasa a ser la nueva Ana. Y espero al siguiente Blas.

```text
        ┌───────────────────────────────────────────────┐
        ▼                                               │
   lo que creía  ──►  pasa un instante  ──►  lo junto con la lectura
   (con su duda)       (dudo algo más)          (dudo algo menos)
```

Y ya está. Eso que lleva a los aviones es preguntarle a un vecino después de otro, sin olvidarte de lo que ya sabías.

### 5.2 · La vida de una duda

Fíjate ahora solo en la duda. Olvida lo que opina. Cada vuelta, la duda sube un poco y luego baja. Un ciclo a mano, con números cómodos: empiezo sin dudar **nada**, el mundo puede cambiar 3, y la piel tiembla 4.

```text
     pasa un instante       √(0² + 3²)          =   3       dudo más
     llega la lectura       k = 9 / 25          =   0,36
                            √(0,64 × 9)         =   2,4     dudo menos
```

*(El «Tu turno 3» son esas dos líneas. La primera es la suma en cuadrado de siempre. Para la segunda ya tienes `juntar`: le das dos opiniones cualesquiera, dos ceros, y te quedas con su segundo resultado, el `[1]`. A la duda no le importa qué se opina. Solo cuánto se duda.)*

¿Dónde acaba esto, si das muchas vueltas? Dos manos empiezan muy distinto. Una no sabe nada: duda 20. La otra se cree infalible: duda 0.

![Dos curvas. La naranja empieza fuera del dibujo, por arriba, y baja rápido. La azul empieza en cero y sube. A partir de cuarenta lecturas van juntas, un poco por debajo de 2](imagenes/C4.2_la_vida_de_una_duda.png)

**Acaban igual.** En 1,77 gramos las dos. La que no sabía nada, aprende. La que se creía infalible se baja los humos. Las dos llegan a la duda que se **merecen**, con esa piel y ese mundo.

¿Por qué ahí y no en otro sitio? Es una bañera con el grifo abierto y sin tapón. El grifo echa siempre lo mismo: es el tiempo, que sube la duda. El desagüe traga más cuanto más llena está: si dudas mucho, una lectura te enseña mucho. Si está muy llena, baja. Si está casi vacía, sube. Se para donde **entra lo que sale**. A eso, a cuando algo ya no cambia por mucho que esperes, se le llama **régimen permanente**.

Y un detalle que hace gracia: la duda **no mira las lecturas**. Podrías calcular su vida entera la noche antes, sin haber encendido el robot.

### 5.3 · Resuelto un misterio

Si la duda se para, `k` también se para. En **0,049**.

¿Te suena? En P4.2 había una tabla con `k` fija. La de 0,05 temblaba 1,1 veces menos, y llegaba 121 milésimas tarde. Y la de «opinión y duda, **sin** sorpresa», 1,0 y 122. ¡Claro que se parecían! **Eran la misma**. Pasado un rato, un Kalman es una `k` fija. Elegida bien, eso sí, y sin que nadie la eligiera.

Entonces, ¿qué gana? Gana cuando la duda **se mueve**. Al empezar, que se lo cree todo. Y después de una sorpresa, que vuelve a creérselo todo. El resto del tiempo es una `k` pequeña y tranquila. Tu abuela dormida.

---

## Parte 6 · De cuándo habla una media

Nos quedaba el retraso. En P4.2 lo medimos. Ahora se puede calcular en una servilleta.

La media de las nueve últimas lecturas no habla de **ahora**. Mira la edad de cada una: la última tiene 0 lecturas de vieja; la anterior, 1; la otra, 2… hasta la más vieja, que tiene 8. ¿Y la edad media? La de en medio:

```text
     0   1   2   3  [4]  5   6   7   8
```

Cuatro lecturas. Siempre es la mitad del camino: `(n − 1) / 2`. Y si cada lectura son 10 milésimas, **40**.

*(El «Tu turno 4» es esa cuenta, por lo que dura cada lectura.)*

| Junta las últimas… | Calculado | Medido en P4.2 | Tiembla… |
|---|---|---|---|
| 4 | 15 | 17 | 2 veces menos |
| 9 | 40 | 40 | 3 |
| 16 | 75 | 72 | 4 |
| 36 | 175 | 172 | 6 |

Casi clavado. Y ahora viene lo útil. ¿Y si leyeras cada **milésima**, en vez de cada diez? Junta 81 lecturas. Edad media: 40 lecturas, que ahora son 40 milésimas. El **mismo** retraso que antes con nueve. Pero la raíz de 81 es 9.

| | Retraso | Tiembla… |
|---|---|---|
| Lees cada 10 milésimas, juntas 9 | 40 | 3 veces menos |
| Lees cada milésima, juntas 81 | 40 | **9 veces menos** |

El triple de calma, al mismo precio. El trato de P4.2 sigue siendo un trato, pero **leer más deprisa** te lo mejora. Por eso los sensores de fuerza de los robots van a mil lecturas por segundo, o más.

(Con una condición, que es la de toda la carta: que cada lectura tiemble por su lado. Si lees tan deprisa que la siguiente es casi una copia de la anterior, no estás preguntando a más gente. Estás oyendo el eco.)

---

## Parte 7 · Cuando no vale nada de esto

### 7.1 · El mismo periódico

Todo ha salido de una frase: *los temblores van cada uno por su lado*. Vamos a quitársela.

Cien lecturas que tiemblan unos 8 gramos cada una. En un caso, cada una a su aire. En el otro, casi todo el error es **el mismo para las cien**, y solo un poquito es de cada una.

| | La media de cien tiembla |
|---|---|
| Cada una por su lado | **0,79** |
| Con un error compartido | **7,89** |

Cien lecturas, y no ha servido de nada. Es como si hubieras hecho una.

Acuérdate del trozo `2xy`. Se borraba porque unas veces era positivo y otras negativo. Si los dos se equivocan **siempre hacia el mismo lado**, es siempre positivo. No se borra. Se acumula.

Si la báscula está torcida, pesar cien veces el jamón te da cien veces el mismo error. Y preguntarles a cien personas que han leído el mismo periódico es preguntarle a una.

### 7.2 · Temblor y sesgo

Son dos maneras de equivocarse, y conviene no mezclarlas nunca:

- El **temblor** va a los dos lados. Se quita juntando.
- El **sesgo** va siempre al mismo. No se quita juntando. Ni con cien, ni con un millón.

¿Te acuerdas de la foto con grano de P4.2? La cruz bailaba un píxel, y estaba a 119 del cubo. Un temblor de nada, y un sesgo enorme. ¿Y del tacto a ciegas, que por mucho que lo filtraras se quedaba a unos cuatro píxeles? Lo mismo, en pequeño.

El sesgo lo arregla **calibrar**, como en P4.1. ¿Y cómo te enteras de que lo tienes? Ahí está lo peliagudo: desde dentro, no se nota. Todas tus lecturas están de acuerdo. Te sientes segurísimo. Hace falta **otro sentido, que se equivoque de otra manera**.

> **Que todos estén de acuerdo no quiere decir que tengan razón. Pregunta primero si han hablado entre ellos.**

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Sumar temblores tal cual: 3 + 4 = 7 | Sale de más | Al cuadrado, se suman, y la raíz: 5 |
| Tirar la opinión peor | Pierdes lo que sabía | Dale poco crédito, no ninguno |
| Decir que fallas menos de lo que fallas | Los demás te creen de más | Mejor pasarse de humilde que de listo |
| Filtrar un sesgo | Se queda igual, y más convincente | Se calibra |

La tercera la he comprobado, porque una frase tan bonita hay que mirarla con lupa. Blas falla 8 de verdad. ¿Qué pasa si miente sobre sí mismo?

| Blas dice que falla… | Le haces caso en… | La mezcla falla de verdad |
|---|---|---|
| 2 (un fanfarrón) | 0,8 | **6,45** |
| 4 | 0,5 | 4,47 |
| **8 (la verdad)** | **0,2** | **3,58** |
| 16 (se pasa de humilde) | 0,06 | 3,79 |

Si presume, la mezcla sale peor que Ana sola. Si se pasa de humilde el doble, **sigue ayudando**. Exagerar la duda cuesta poco. Esconderla sale carísimo.

Y me parece a mí que esto no va solo de sensores.

---

## Parte 9 · Lo que está simplificado

- **Un solo número.** La mano llevaba una opinión y una duda. Con muchos a la vez, como en un avión, que lleva posición, velocidad y giro, la duda es una **tabla**, y donde aquí dividimos, allí hay matrices inversas. La idea no cambia: es Ana y Blas.
- **El mundo se está quieto.** Aquí «pasa un instante» solo significaba dudar un poco más. Lo normal es darle un modelo de cómo se mueve el mundo, el `s = f(s, a)` que conoces desde la etapa 0. Entonces, además de recordar, **predice**. Es lo que probé con la arena en la carta de P4.2.
- **La regla de la sorpresa** no es de Kalman. La han ido añadiendo otros después.
- **Las campanas** describen bien el ruido de muchos sensores. Los chispazos, no. Una campana de ancho 8 no da un salto de 90 ni en toda la vida del universo.

---

## Parte 10 · Por dentro

De consulta. Los bloques del taller, de la A a la G, son los de siempre. En las celdas hay cuatro cosas:

| Orden | Qué hace |
|---|---|
| `AZAR.choice([-1, 1], size=(2000, 100))` | Una tabla de monedas: 2.000 paseos de 100 pasos |
| `.cumsum(axis=1)` | La suma que se va acumulando. De los pasos 1, −1, 1, 1 salen los sitios 1, 0, 1, 2 |
| `.T` | Le da la vuelta a la tabla, para que cada paseo sea una línea del dibujo |
| `campana(...)` | Dibuja una opinión: el centro es lo que dice, y el ancho, lo que duda |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Varianza | La desviación típica al cuadrado. La que se suma bien |
| Independientes | Que saber uno no te dice nada del otro |
| Fusión de sensores | Juntar varias medidas, dando a cada una su crédito |
| Sesgo | Un error que sale siempre hacia el mismo lado |
| Régimen permanente | Cuando algo deja de cambiar por mucho que esperes |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y por qué la raíz | Recuadro y Parte 1 |
| 3. Una buena opinión y una mala | Parte 2 |
| 4. La fórmula, deducida | Partes 3 y 4 |
| 5. Kalman es Ana y Blas, cien veces por segundo | Parte 5 |
| 6. Por qué retrasa una media | Parte 6 |
| 7. Cuándo no vale nada de esto | Parte 7 |
| 8. Errores típicos | Parte 8 |
| 9 a 11. Simplificaciones, por dentro y palabras | Partes 9, 10 y 11 |

Hora y media, y cuatro «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un jamón colgado de una cuerda, cuatro votos para Ana, uno para Blas, y un papelito con un número que no ha dicho ninguno de los dos.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** En la carta de P4.3, Ana y Blas van a llamarse **ojo** y **tacto**. Y no se van a poner de acuerdo: uno dirá un sitio, y el otro, otro. Con la luz encendida y casi a oscuras, que no es lo mismo. Si hoy algo se te atraganta, será despejar la `k`. Hazlo con números en vez de letras: pon 16 donde pone a², pon 64 donde pone b², y sigue las seis líneas. Llegarás a 0,2. Luego vuelve a las letras: son las mismas seis líneas, con la ropa de los domingos.
