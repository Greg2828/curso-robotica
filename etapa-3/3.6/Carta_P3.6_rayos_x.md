# Carta del cuaderno P3.6

## El flexo

*Para leer antes de abrir `P3.6_rayos_x.ipynb`. Va después de la carta de C3.5.*

---

Querido nieto:

En mi mesa hay un flexo de los antiguos, de los de brazo articulado. Tres varillas de metal, con una rueda en cada unión, y la bombilla en la punta. Lo tengo hace cuarenta años y le tengo cogido el truco.

Si giro la rueda de **abajo**, la que está pegada a la mesa, se mueve todo. Las tres varillas y la bombilla, de una pieza, como si fuera un palo. Si giro la de **en medio**, la primera varilla ni se entera, y se mueven las otras dos. Y si giro la de **arriba**, solo cabecea la lámpara.

Un dedo es un flexo. Tres huesos y tres ruedas. Más una cuarta, la que lo echa hacia los lados.

La red de P3.5 sabe dónde acaba la yema porque lo ha **vivido** quinientas veces. Hoy vas a saberlo tú **sin mover la mano ni una vez**. Con el plano, un lápiz y una idea que tiene siglos: girar una flecha.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C1.4:** un palo de largo 1, inclinado un ángulo, avanza el **coseno** y sube el **seno**. Es todo lo que hace falta de trigonometría.
>
> **De P2.1:** cada motor arrastra a los que tiene por delante. La rama y las hojas.
>
> **De P2.4:** `a_pixel`, que dice en qué píxel se ve un sitio del mundo.
>
> **De P3.5:** la red que acierta con menos de un milímetro. Hoy tiene rival.

---

## Parte 1 · El muro

La red de P3.5 es estupenda. Y le puedes hacer tres preguntas que la dejan muda.

*¿Por qué está ahí la yema?* No lo sabe. Le sale.

*¿Y el nudillo, dónde está? ¿Y la articulación de en medio?* Ni idea. Solo le enseñaste la yema.

*¿Y si doblo el dedo como no lo he doblado nunca?* Un disparate de siete centímetros, dicho con toda tranquilidad.

El fabricante de la mano, en cambio, no ha balbuceado en su vida. Y sabe dónde está todo. Porque tiene el **plano**.

> **Con el plano y los ángulos, ¿se puede calcular dónde acaba cada cosa, sin haberlo vivido?**

Se puede. Se llama **cinemática directa**: de los ángulos, al sitio. La lleva dentro todo robot industrial que hayas visto soldando un coche.

---

## Parte 2 · Un vector es una flecha

### 2.1 · Hacia dónde, y cuánto

Un **vector** es una flecha. Dice **hacia dónde** y **cuánto**. Y se escribe con un número por cada dirección. `[36, 0, 0]` es «36 milímetros hacia delante, nada de lado y nada hacia arriba».

Con las flechas se hacen tres cosas, y las tres las has hecho andando por la calle:

- **Ir de un sitio a otro.** *El de llegada menos el de salida.* Si estás en el portal 4 y vas al 10, la flecha es 6. Si vas del 10 al 4, es −6: la misma calle, al revés.
- **Seguir una flecha y después otra.** *Se suman.* Tres manzanas al norte y luego dos al este.
- **Saber cuánto mide.** Pitágoras, como en P3.5.

### 2.2 · Los huesos del índice

El plano da los **puntos**: dónde está cada articulación cuando la mano está estirada. Mira dos:

```text
        nudillo     [ −7,0 ,  −23,0 ,  118,7 ]
        medio       [ 46,1 ,  −22,8 ,  119,5 ]
```

¿Qué flecha va del nudillo al medio? Llegada menos salida, número a número:

```text
        46,1 − (−7,0)   =  53,1      hacia delante
       −22,8 − (−23,0)  =   0,2      de lado
       119,5 − 118,7    =   0,8      hacia arriba
```

Fíjate en la primera, que es donde se tropieza: menos por menos. Estaba 7 por detrás del centro de la palma y acaba 46 por delante. Ha recorrido 53. Eso es **el primer hueso**, y mide 53,1 milímetros, porque el 0,2 y el 0,8 casi no pintan nada.

Con los otros dos sale lo mismo: 36,1 del medio a la punta, y 36,6 de la punta a la yema. Cuando no sepas qué es un vector, acuérdate de esto: es **un hueso**.

*(El «Tu turno 1» son esas dos cuentas, en dos líneas. En la primera, cuidado con el orden: lo que va delante de la resta es el sitio al que **llegas**.)*

---

## Parte 3 · Girar una flecha

### 3.1 · Solo hacen falta dos

Mira el índice **de lado**, como en un perfil. Solo hay dos direcciones: hacia delante, y hacia arriba. ¿Qué le pasa a una flecha cuando la giras 30 grados?

Empieza por la más fácil. La que apunta hacia **delante** y mide 1: `[1, 0]`. Es el palo de C1.4. Avanza el coseno y sube el seno. Acaba en `[0,87 ; 0,5]`.

Ahora la que apunta hacia **arriba**: `[0, 1]`. Al girar, **se cae hacia atrás**. ¿Cuánto? Pon la mano como una escuadra, con el pulgar hacia arriba y el índice hacia delante, y gírala. El pulgar hace exactamente lo mismo que el índice, un cuarto de vuelta por delante. Lo que el índice *subía*, el pulgar lo *retrocede*. Lo que el índice *avanzaba*, el pulgar lo *sube*. Acaba en `[−0,5 ; 0,87]`.

![A la izquierda, la flecha hacia delante girada 30 grados: avanza 0,87 y sube 0,5. En el centro, la de arriba: retrocede 0,5 y sube 0,87. A la derecha, la flecha 2, 1: dos de la roja y una de la verde](imagenes/P3.6_girar_dos_flechas.png)

¿Y una flecha cualquiera, la `[2, 1]`? Aquí viene la idea bonita. `[2, 1]` quiere decir «dos pasos hacia delante y uno hacia arriba». Dibújala en un papel de calco, con sus tres pasos marcados, y **gira el papel**. ¿Qué ves? Que sigue siendo dos pasos y uno. Solo que ahora los pasos van torcidos: dos de la roja y uno de la verde.

```text
     2 × [0,87 ; 0,5]  +  1 × [−0,5 ; 0,87]   =   [1,24 ; 1,87]
```

Así que no hace falta aprenderse cómo gira cada flecha del mundo. Basta con saber **dónde acaban esas dos**. Las demás van detrás.

### 3.2 · La tablita

Eso se apunta en una tabla. La primera **columna**, dónde acaba «delante». La segunda, dónde acaba «arriba»:

$$
M = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
$$

(θ se lee «theta». Es una letra griega, la que usa todo el mundo para un ángulo.)

Ya está. Eso es una **matriz de giro**. La palabra asusta. Suena a película de ciencia ficción. Y es una tablita con dos flechas de pie, una al lado de la otra.

Para usarla se escribe `M @ flecha`. La arroba hace la cuenta de antes: *tanto de la primera columna, más tanto de la segunda*.

Una matriz es una **máquina de transformar flechas**. Por un lado entra una, por el otro sale otra. No hay que tenerle más respeto que a una tostadora.

*(El «Tu turno 2» es escribir la tablita. En Python se escribe por **filas**, y tú la has pensado por columnas. Ahí está todo el peligro. Escríbela primero en papel, con las dos columnas de pie, y luego léela de izquierda a derecha, renglón a renglón. La prueba: girar 90 grados la `[2, 1]` tiene que dar `[−1, 2]`.)*

---

## Parte 4 · El flexo entero, de lado

### 4.1 · El detalle que lo decide todo

El dedo son tres flechas en cadena. Y ahora acuérdate de mi flexo. Si giras el **nudillo**, giran las tres. Si giras el **medio**, las dos últimas. Si giras la **punta**, solo la última.

![Cuatro dibujos del dedo de lado. Estirado; al girar el nudillo se mueven los tres huesos; al girar el medio, dos; al girar la punta, uno](imagenes/P3.6_tres_huesos_en_cadena.png)

Entonces, ¿cuánto está inclinado el último hueso? Lo que le ha girado el nudillo, **más** lo que le ha girado el medio, **más** lo suyo:

| Hueso | Lo que ha girado | Con 30, 40 y 20 |
|---|---|---|
| Del nudillo al medio | nudillo | 30 |
| Del medio a la punta | nudillo + medio | 70 |
| De la punta a la yema | nudillo + medio + punta | 90 |

Si no te crees que haya que sumar, prueba con tu dedo. Estira el índice, apuntando al frente. Levántalo desde el nudillo, sin doblar nada más. La uña, que no ha hecho nada, ya mira a otro sitio.

He probado a olvidarlo, y girar cada hueso **solo** con lo suyo. La yema sale a **57 milímetros** de donde está. Medio dedo.

### 4.2 · A mano

Nudillo a 30, medio a 40, punta a 20. De lado, los huesos son `[53,1 ; 0,8]`, `[36,1 ; 0]` y `[33,6 ; 1,3]`. Se gira cada uno con su suma, y se pone **a continuación** del anterior:

```text
   el nudillo está en                                [ −7,0 ; 118,7 ]
   hueso 1, girado 30   →  [ 45,6 ; 27,2 ]   llega a  [ 38,6 ; 145,9 ]
   hueso 2, girado 70   →  [ 12,3 ; 33,9 ]   llega a  [ 50,9 ; 179,8 ]
   hueso 3, girado 90   →  [ −1,3 ; 33,6 ]   llega a  [ 49,6 ; 213,4 ]   ← la yema
```

Mira el último. Girado 90 grados, el hueso que iba hacia delante va hacia arriba. Y su 1,3 de arriba se ha convertido en 1,3 **hacia atrás**. La flecha verde de antes.

El cuaderno mueve entonces la mano de verdad, mira dónde está la yema según MuJoCo, y compara. Clavado.

*(El «Tu turno 3» son los puntos `p2` y `p3`. El `p1` ya está, y es la plantilla: el punto anterior, más la matriz de su ángulo, por su hueso. Lo único que cambia de uno a otro es **cuántos ángulos sumas** y qué hueso toca.)*

Quinientos balbuceos, cambiados por tres giros y tres sumas. Y la mano no se ha movido **ni una vez** para saberlo.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Un vector es un hueso. Una matriz son dos flechas de pie que dicen dónde acaban «delante» y «arriba». Y en un flexo, cada varilla gira lo suyo más lo de todas las ruedas de abajo.
>
> Con eso ya sabes calcular un brazo robótico de los que trabajan en un plano. Lo que viene es lo mismo, con una dirección más.

---

## Parte 6 · En el espacio

### 6.1 · Tres columnas

De lado ha sido fácil porque las tres ruedas giran alrededor del mismo eje. Pero el índice tiene otro motor, el de **lado**, que gira alrededor de otro. Y en el pulgar, cada rueda mira hacia un sitio.

En el espacio hay tres direcciones: delante (*x*), de lado (*y*) y arriba (*z*). Así que la matriz tiene **tres columnas**: dónde acaba cada una.

Y hay un regalo. Cuando algo gira alrededor de un eje, **el eje no se mueve**. Es la barra del pollo asado, la que atraviesa al pollo: todo da vueltas menos ella. Así que una de las tres flechas se queda como estaba. Y las otras dos giran como de lado:

$$
\text{alrededor de } x: \begin{bmatrix} 1 & 0 & 0 \\ 0 & c & -s \\ 0 & s & c \end{bmatrix} \qquad \text{alrededor de } y: \begin{bmatrix} c & 0 & s \\ 0 & 1 & 0 \\ -s & 0 & c \end{bmatrix}
$$

(*c* es el coseno y *s* el seno, para no escribir tanto.)

Búscale a cada una la columna aburrida, la que solo tiene un 1. En la primera es la primera: gira alrededor de *x*. En la segunda, la de en medio: alrededor de *y*. Así se reconoce de un vistazo de qué eje es una matriz.

### 6.2 · ¿Una errata?

Mira la segunda otra vez. **El signo menos ha cambiado de sitio.** Está abajo a la izquierda, y no arriba a la derecha. ¿Se han equivocado?

No. Es por el orden de la rueda. Las tres direcciones van en corro, como tres niños cogidos de la mano: *x* → *y* → *z* → y otra vez *x*. Girar alrededor de *z* lleva la *x* hacia la *y*. Girar alrededor de *x* lleva la *y* hacia la *z*. Y girar alrededor de *y* lleva la *z*… hacia la **x**. Es «arriba» la que se echa hacia delante, y «delante» la que se hunde. Por eso el menos le toca a ella.

No te lo aprendas. Sabiendo que las columnas dicen dónde acaba cada flecha, lo sacas cuando quieras con la mano derecha: el pulgar en el eje, y los demás dedos se cierran hacia donde se gira.

*(El «Tu turno 4» es la que falta, la de z. La de lado, tal cual, en la esquina de arriba a la izquierda, y la columna aburrida, y la fila aburrida, al final. Con `[1, 2, 3]` girada 90 grados tiene que salir `[−2, 1, 3]`. Fíjate en el 3: no se ha movido.)*

### 6.3 · Girar alrededor de un sitio que no es el centro

Estas matrices giran las cosas alrededor del **origen**, el punto cero. Y el nudillo no está en el cero. Está donde está.

¿Cómo se gira algo alrededor de otro punto? Como cuando arreglas una bici. No te pones a dar vueltas tú alrededor de la rueda del vecino: te llevas la bici **a tu taller**, la arreglas, y la devuelves a su sitio.

1. **Llévala.** Resta el centro.
2. **Gira.**
3. **Devuélvela.** Suma el centro.

A mano. El punto (3, 1, 0), alrededor de (1, 1, 0), 90 grados, eje *z*. Resto: (2, 0, 0). Giro: lo que iba hacia delante va de lado, (0, 2, 0). Sumo: **(1, 3, 0)**. Dibújalo en un papel cuadriculado y lo verás.

El que se olvida de llevarla al taller, que es lo más corriente del mundo, manda la yema a **19 centímetros**. Fuera de la mano.

### 6.4 · De la última a la primera

Y ahora, la idea grande. Coge la yema con la mano **estirada**, que esa la da el plano. Y ve girándola alrededor de cada articulación. ¿Por cuál empiezas?

Lo natural es empezar por el nudillo. Y está mal. Mira:

![A la izquierda, la yema gira primero alrededor de la punta, luego del medio y luego del nudillo, y acaba en la punta del dedo doblado. A la derecha, en el orden contrario, acaba flotando fuera del dedo](imagenes/P3.6_el_orden_de_los_giros.png)

A la izquierda, de la última a la primera: punta, medio, nudillo. La yema va haciendo sus tres curvitas y acaba en la punta del dedo doblado. A la derecha, al revés. Acaba **flotando en el aire**, a cuatro centímetros.

¿Por qué? Porque tú tienes el plano de la mano **estirada**. Si giras primero el nudillo, el dedo entero se levanta, y la articulación de en medio **ya no está donde dice el plano**. Te pones a girar alrededor de un sitio donde ya no hay nada.

En cambio, si giras primero la punta, solo se ha movido la yema. El medio sigue en su sitio, el nudillo también. Giras el medio: el nudillo sigue en el suyo. Cada vez que vas a usar una articulación, está donde el plano dice. Es fregar el suelo empezando por el fondo, para no pisar lo mojado.

Y es un error traicionero. Si solo se dobla **una** rueda, los dos órdenes dan lo mismo, y tú tan contento. Con dos ya se separan: 19 milímetros en la primera postura que probé. Si pruebas tu código con un solo ángulo, no te enteras.

*(El «Tu turno 5» tiene dos huecos. `girar_alrededor` es el taller de la bici: resta, gira, suma. Y el bucle: `reversed(range(4))` va de 3 a 0, de la última a la primera. En cada vuelta, el `punto` nuevo es el `punto` viejo, girado. Vuelve a guardarse en la misma caja, como la hucha de los primeros cuadernos.)*

### 6.5 · El `sentido`

En ese bucle, cada ángulo va multiplicado por su `sentido`, que vale 1 o −1. ¿Qué pinta eso?

Ponte en una acera y mira la rueda de un coche que pasa hacia la derecha: gira como las agujas del reloj. El de la acera de enfrente mira la **misma rueda**, y la ve girar al revés. Ninguno miente. Depende de desde qué lado del eje mires.

Pues el fabricante ha puesto algunos ejes mirando a una acera, y otros a la otra. En el índice, el nudillo, el medio y la punta llevan un −1. El −1 es ponerse de acuerdo.

El resultado: **milésimas de milímetro**. Diferencias que son puro redondeo. Y sirve para los cuatro dedos sin tocar una coma, pulgar incluido, que tiene los ejes cada uno por su lado. Con otro plano, serviría para un brazo de seis metros.

> **Cinemática directa: girar la yema alrededor de cada articulación, de la última a la primera.**

---

## Parte 7 · Los rayos X

Si la geometría sabe dónde está la yema, también sabe dónde está **cada articulación**. A cada una la mueven solo las que tiene por debajo: al medio, el nudillo y el lado; a la punta, esos y el medio. Y `a_pixel` dice en qué píxel se ve cada sitio.

Junta las dos cosas, y dibújalo encima de la foto:

![Cuatro fotos oscurecidas de la mano con su esqueleto dibujado encima: puntos naranjas en las articulaciones y rayas blancas por los huesos. En la última, dos dedos están cerrados y el esqueleto se ve a través de ellos](imagenes/P3.6_rayos_x.png)

Los puntos naranjas son las articulaciones. Nadie las ha buscado en la imagen. Están **calculadas**.

Mira la última foto. El índice y el corazón están cerrados, y tapan sus propios huesos. El ojo no los ve. Y el esqueleto **sigue ahí**. Es la primera vez en todo el curso que la mano sabe dónde está una parte de su cuerpo **que no ve**.

**Y lo que no sabe.** Usa los ángulos de sus sensores, y no la foto. Si un sensor mintiera, pintaría el esqueleto en otro sitio, tan campante, y no notaría que no encaja con la imagen que tiene debajo. Notarlo es el tema 3.9.

---

## Parte 8 · Geometría contra red

### 8.1 · Tres asaltos

Las dos hacen lo mismo: entran cuatro ángulos y sale un sitio. ¿Cuál es mejor? El cuaderno las enfrenta:

| | Geometría | Red |
|---|---|---|
| En 100 posturas nuevas | **0,000 mm** | 0,785 mm |
| Más doblada que nunca | **0,000 mm** | 58,5 mm |
| Con el último hueso 5 mm más largo | 5,000 mm | 4,9 mm |
| …y si se les deja volver a practicar | 5,000 mm | **0,79 mm** |

Los dos primeros asaltos, paliza de la geometría. Y en el tercero, alguien cambia el dedo. Le ponen una yema más larga, y no avisan a nadie. Las dos fallan cinco milímetros. Pero la red vuelve a balbucear, y se corrige. La geometría **no puede**. Seguirá fallando 5,000 milímetros hasta que alguien le lleve el plano nuevo.

¿Y cuánto tiene que practicar? No los quinientos. Con 50 balbuceos ya falla 3,0 milímetros. Con 100, 2,1. Con 250, 1,2.

### 8.2 · El asalto que falta

El cuaderno hace una cosa que conviene saber. A la geometría le da los ángulos de los **sensores**: lo que de verdad se ha doblado el dedo. A la red le da las **órdenes**: lo que se le ha pedido. No es lo mismo. En C1.5 viste que el dedo se queda un poco corto por culpa de su peso.

¿Y si a las dos les damos solo las órdenes? Lo he probado:

| | Falla |
|---|---|
| Geometría, con los sensores | 0,000 mm |
| Geometría, con las órdenes | 1,75 mm |
| Red, con las órdenes | **0,78 mm** |

Se da la vuelta. ¿Y por qué? El nudillo se queda, de media, casi un grado corto. El plano no dice nada de eso. En cambio la red, balbuceando, **ha aprendido también que el dedo pesa**. Nadie se lo ha dicho. Estaba en los datos.

Y al revés: la geometría vale lo que valgan sus sensores. Con sensores que tiemblen un grado, falla 2,3 milímetros.

### 8.3 · Cuál, cuándo

| | Geometría | Red |
|---|---|---|
| Qué necesita | El plano exacto | Experiencia |
| Precisión | Perfecta, si el plano es bueno | Muy buena |
| Fuera de lo vivido | Igual de bien | Un desastre |
| Si el cuerpo cambia | Falla **para siempre** | Vuelve a balbucear |
| Si no hay fórmula: tela, agua, un roce | No sirve | Sirve igual |

No hay ganador. Los robots de verdad llevan **las dos**: geometría para lo que se sabe escribir, y aprendizaje para lo que no. Saber cuál toca es media profesión.

---

## Parte 9 · La mente del robot

**1. ¿Qué percibe, y qué se le escapa?**

Los ángulos de sus sensores. Y nada más. Si un hueso se dobla, o se rompe, no lo sabe.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que es exactamente como dice el plano. Lo cree con **fe ciega**, porque no viene de su experiencia: se lo han dado. Y la fe ciega se paga. *Prueba 1*, un solo grado de error en cada sensor:

| Un grado de error en… | Pone la yema a |
|---|---|
| el nudillo | 2,00 mm |
| el lado | 1,17 mm |
| el medio | 1,19 mm |
| la punta | 0,59 mm |

Es el flexo. Un pelín en la rueda de abajo, y la bombilla se va a la otra punta de la mesa. Los errores de cerca del cuerpo se pagan caros lejos. En C3.6 verás la cuenta exacta.

En la *prueba 2* le dan las órdenes en vez de los sensores, y en esa postura se equivoca 2,46 milímetros. Es lo que acabamos de ver.

**3. ¿Cómo decide?**

Girando flechas. Y al contrario que la red, **puede explicar cada paso**. Aunque explicar no es lo mismo que tener juicio. *Prueba 3*: le dicen que el medio está doblado **300 grados**. Contesta tan tranquila: «la yema está en 82, −8 y 60». Se ha atravesado su propio dedo. Las cuentas están bien. Lo que está mal es el mundo.

**4. ¿Qué ha cambiado dentro al aprender?**

**Nada.** No ha aprendido. Esta es la pregunta que más separa las dos maneras. Aquí todo el saber es del fabricante. Y tuyo.

**5. ¿Qué ayuda necesita ahora?**

Poder **dudar**. Comparar el sitio que calcula con el que ve, y corregir los números del plano cuando no casen. Es el 3.9, y se queda con lo mejor de las dos.

---

## Parte 10 · Dónde está hoy el aprendizaje

Hoy no ha aprendido la mano. **Has aprendido tú.**

Y ha servido para saber lo que vale lo de la red. Quinientos intentos a ciegas, sin plano, sin senos, sin saber lo que es una articulación. Y se quedó a menos de un milímetro de la respuesta exacta. Ahora que sabes lo que cuesta calcularla, a mí me impresiona más.

**¿Y un bebé?** Nadie nace con el plano de su cuerpo. Entre otras cosas, porque cada mes cambia. Lo tiene que construir viviendo, como la red. Y sin embargo tú, de mayor, *sabes* que tienes tres huesos en cada dedo. Tienes las dos cosas: la que se siente y la que se explica. Y para coger un vaso usas la primera.

**Dónde falla la comparación.** Un dedo de verdad no son palos con bisagras perfectas. Hay tendones. La piel de la yema se aplasta. Ningún plano lo describe del todo.

---

## Parte 11 · El hito

**Coincidir con MuJoCo, con 0,1 milímetros de margen.**

Sesenta posturas en los **cuatro dedos**. Treinta como las de siempre, y treinta mucho más forzadas que ninguna del balbuceo. La **peor** de las sesenta no puede separarse más de una décima. Sale esto:

| Dedo | La peor de 60 |
|---|---|
| índice | 0,0008 mm |
| corazón | 0,0006 |
| anular | 0,0007 |
| pulgar | 0,0013 |

Se pide la peor, y no la media. La media esconde los sustos.

Y luego, a ciegas: calcula en qué píxel se verán las yemas, y se compara con la foto. Queda a 1,6 píxeles. Es lo de siempre: el centro de la pieza y el centro de lo que se ve no son el mismo.

| Línea | Cómo leerla |
|---|---|
| `punto[[0, 2]]` | Coge los números de las posiciones 0 y 2: delante y arriba. El perfil |
| `@` | Matriz por flecha, o matriz por matriz |
| `np.linalg.norm(v)` | El largo de una flecha. Tu `largo`, ya hecho |
| `{dedo: [] for dedo in DEDOS}` | Un listín con una lista vacía para cada dedo |
| `[*p["centros"], p["yema"]]` | Los cuatro centros, sacados de su lista, y al final la yema |

---

## Parte 12 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de P3.5.

| Orden | Qué hace |
|---|---|
| `plano_del_fabricante(dedo)` | Pone una **copia** de la mano a cero, y apunta dónde está cada articulación y hacia dónde mira su eje |
| `.xanchor`, `.xaxis` | El punto y la dirección de una bisagra, en el espacio |
| `trazo(…)`, `rayos_x(…)` | Oscurecen la foto y pintan encima los huesos y las articulaciones |
| `entrenar_red_de(dedo)` | Todo P3.5 en una función: balbucear, entrenar y devolver cómo predecir |

---

## Parte 13 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El dedo se dobla al revés | Un signo del seno cambiado de sitio. Has escrito la matriz por columnas donde iban filas |
| Va bien con un ángulo y mal con dos | Has empezado por el nudillo. De la última a la primera |
| Todo sale desplazado | En `girar_alrededor` falta restar o sumar el centro. La bici sigue en el taller |
| `matmul: … mismatch` | Una matriz de 3 por una flecha de 2, o al revés |

---

## Parte 14 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Vector | Una flecha: hacia dónde y cuánto. Un hueso |
| Matriz | Una máquina de transformar flechas. Sus columnas dicen dónde acaba cada flecha básica |
| Matriz de giro | La que solo gira, sin estirar |
| Cinemática directa | De los ángulos, al sitio |

Girar alrededor de cada articulación vuelve en el 3.7, para ir **al revés**: del sitio al ángulo. El esqueleto sobre la foto será en el 3.8 el **maestro** que enseñe a ver a una red. El plano que puede estar mal, en el 3.9. Y las matrices de giro, en el 6.6, el 7.1, el 7.5 y en todo el brazo de la etapa 8.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro y Parte 1 |
| 2. Un vector es una flecha | Parte 2 |
| 3. Girar una flecha | Parte 3 |
| 4. El dedo entero, de lado | Partes 4 y 5 |
| 5. En el espacio | Parte 6 |
| 6. Lo que ve la mano: su esqueleto | Parte 7 |
| 7. Geometría contra red | Parte 8 |
| 8. La mente del robot | Parte 9 |
| 9. Dónde está el aprendizaje | Parte 10 |
| 10. Hito 3.6 | Parte 11 |
| 11 a 13. Por dentro, problemas y palabras | Partes 12, 13 y 14 |

Dos horas, y cinco «Tu turno». El final del apartado 4 es el sitio para partirlo.

La imagen para llevarte: un flexo viejo en una mesa. Mueves la rueda de abajo un pelín, y la luz se va a la otra punta.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hoy has usado las matrices como quien usa un taladro. En la carta de C3.6 lo abrimos: por qué no es lo mismo ponerse los calcetines y luego los zapatos que al revés, cómo se deshace un giro, y una sorpresa que te va a gustar sobre lo que llevaba dentro tu red. Si hoy se te atasca algo, será la Parte 6.4, la del orden. Haz esto: tres palillos y dos bolitas de plastilina. Dobla primero una y luego la otra, y mira cuáles se han movido de sitio. En un minuto lo ves, y ya no se olvida.
