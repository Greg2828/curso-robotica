# Carta del cuaderno C2.1

## ¿A tu izquierda o a la mía?

*Para leer antes de abrir `C2.1_grados_de_libertad_y_referencias.ipynb`. Va después de la carta de P2.1.*

---

Querido nieto:

Hay una escena que se repite en todas las mudanzas. Dos personas, un sofá, una escalera. Uno va delante, de espaldas. El otro, detrás. «¡A la izquierda!», grita el de atrás. Y el de delante lo lleva hacia la pared.

«¡A la izquierda, he dicho!». «¡Eso hago!».

Los dos tienen razón, y el sofá, un golpe. Van cara a cara, y la izquierda de uno es la derecha del otro. Nadie ha dicho un dato falso. **Faltaba decir de quién.**

Parece una tontería de mudanza. Pues la mitad de los fallos al montar un robot son esto: números perfectos, dichos desde el sitio equivocado. El robot va con toda su decisión a coger un vaso donde no hay ninguno.

Hoy, dos ideas. **Cuántos** números hacen falta para decir cómo está algo. Y **quién** los dice. Una hora de lectura, y la parada al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P2.1:** un robot es un árbol de piezas. Un grado de libertad es un número que se puede cambiar por separado.
>
> **De P1.4:** un palo de 1 metro tumbado y girado un ángulo tiene la punta a **coseno** de lado y **seno** de alto. El que lo es todo en el 0 es el coseno.
>
> **De P0.1:** en una foto, la fila 0 es la de arriba.

---

## Parte 1 · El muro

El mismo movimiento, grabado a la vez por dos ojos. El de arriba está quieto. El de abajo va **atornillado a la última pieza del índice**, como la cámara del casco de un ciclista.

![Tres momentos del mismo gesto, vistos por dos cámaras. Arriba, el dedo rojo se dobla y la mano está quieta. Abajo, la yema roja está siempre en el mismo sitio, y son la mano y el suelo los que giran](imagenes/C2.1_dos_ojos.png)

Arriba, el dedo se dobla y el mundo está quieto. Abajo, la yema roja **no se mueve ni un píxel**. Son la mano, el suelo y el horizonte los que dan vueltas.

¿Cuál es el de verdad?

Los dos. Te ha pasado en la estación: estás sentado en tu tren, el de al lado arranca, y por un segundo juras que te mueves tú.

> **Si cada uno cuenta una cosa distinta, y todos tienen razón, ¿cómo se entienden?**

---

## Parte 2 · Cuántos números

### 2.1 · Por teléfono

Juega a esto. Tienes algo delante, y un amigo al otro lado del teléfono tiene uno igual. ¿Cuántos **números** tienes que dictarle para que lo coloque exactamente como el tuyo?

| Qué | Números | Cuáles |
|---|---|---|
| Una puerta | 1 | Cuánto está abierta |
| Un cajón | 1 | Cuánto está sacado |
| Una bola de billar | 2 | A lo ancho y a lo largo |
| Un coche en un aparcamiento | 3 | Ancho, largo y hacia dónde mira |
| Un cubo suelto en el aire | **6** | Tres de sitio y tres de giro |

Esos son sus **grados de libertad**. Los tres giros del cubo son los de un avión: subir el morro, inclinar las alas y girar a un lado.

En un robot se cuentan solos. Una bisagra da 1. Un deslizador, 1. Un cuerpo suelto, un `freejoint`, 6. Y una pieza pegada, 0: no hay nada que contar por teléfono.

*(El «Tu turno 1» es esa suma. La celda la compara con MuJoCo, que guarda el total en `modelo.nv`.)*

### 2.2 · Los que mandas y los que no

El último caso de la celda es un puesto de trabajo de verdad: un brazo con 7 bisagras, una mano LEAP con 16, y dos cubos sueltos delante. Total, **35 números**.

¿Cuántos puede cambiar el robot? Los suyos: 23. Los otros **12** son de los cubos. No llevan motor. No hay ningún cable que tirar para que un cubo se mueva tres centímetros a la derecha. Solo puede cambiarlos **tocándolos**.

Párate en eso, porque es la definición más corta que conozco de tu oficio. **Manipular es cambiar números que no son tuyos.**

Ya sabes lo que cuesta. Un coche tiene 3 números, y tú solo mandas en dos cosas: el volante y el pedal. No hay ningún mando para «muévete medio metro de lado». Por eso aparcar en paralelo, que es justo eso, hace sudar a tanta gente: hay que conseguirlo **dando un rodeo**. Un robot que gira un vaso con los dedos está aparcando en paralelo.

### 2.3 · Por qué los robots tienen seis

Para llevar una yema a cualquier **sitio** hacen falta 3 grados de libertad. Para llevar algo a cualquier sitio y además **mirando hacia donde tú quieras**, 6. Por eso casi todos los brazos de fábrica tienen seis articulaciones: ni una de más.

Los que tienen siete se permiten un lujo. Pueden llegar al mismo sitio con el codo en varias posturas. Tú también: apoya la palma en la mesa y mueve el codo sin mover la mano. Con seis no podrías.

> **Grados de libertad: cuántos números hay que decir para que quede todo dicho.**

---

## Parte 3 · El mismo punto, desde otro sitio

### 3.1 · Solo cambia dónde empiezas a contar

Para dictar números hace falta ponerse de acuerdo en dos cosas. Desde **dónde** se empieza a contar, que se llama **origen**. Y **hacia dónde** se cuenta, que son los **ejes**. Las dos juntas forman un **sistema de referencia**. Es el «de quién» que faltaba en el sofá.

Lo fácil: mismos ejes, otro origen. Mirando de lado, desde la esquina de la mesa un cubo está a 30 centímetros a la derecha y 25 de altura. La palma está a 10 y a 10. ¿Dónde está el cubo **para la palma**?

Si tú estás en el kilómetro 10 de la carretera y la gasolinera en el 30, para ti está a 20. Has **restado** dónde estás tú.

*(El «Tu turno 2» es esa resta, con tablas de NumPy: las dos coordenadas de golpe.)*

Y para volver, se suma. **Restar para ir hacia alguien; sumar para volver de él.** Si nadie está girado, no hay más que aprender.

### 3.2 · Cuando además está girado

Pero la palma casi nunca mira hacia donde mira la mesa. Y entonces «hacia delante» quiere decir cosas distintas:

![Un punto rojo contado desde dos sistemas. En gris, desde la esquina: 3,6 a la derecha y 3,9 hacia arriba. En azul, desde un sistema girado 35 grados: 3 a lo largo y 1,5 a través](imagenes/C2.1_el_mismo_punto.png)

El punto rojo es **uno**. En gris, quien cuenta desde la esquina dice «3,6 a la derecha y 3,9 hacia arriba». En azul, quien está en el punto azul, girado 35 grados, dice «**3 a lo largo y 1,5 a través**». No se parecen en nada. Y señalan el mismo sitio.

Para entenderse, hay que saber hacia dónde apuntan las dos flechas azules. Y eso lo sabes hacer, porque cada una es **un palo de 1 metro, girado**:

- **A lo largo**: el dedo tumbado de P1.4. Con un giro $\theta$ (la letra griega «theta», que se lee «zeta»), su punta está en $[\cos\theta, \; \sin\theta]$.
- **A través**: el mismo palo, un cuarto de vuelta más allá.

¿Y dónde está la punta de ese segundo? El cuaderno te da la respuesta, $[-\sin\theta, \; \cos\theta]$. Vamos a ver de dónde sale. Coge una hoja de papel y pinta en ella una flecha que vaya **3 a la derecha y 1 arriba**. Ahora gira la hoja un cuarto de vuelta, hacia la izquierda. Lo que iba a la derecha va hacia arriba. Lo que iba hacia arriba va hacia la **izquierda**. La flecha ahora va 1 a la izquierda y 3 arriba.

> `[3, 1]` girado un cuarto de vuelta es `[−1, 3]`

Los dos números se cambian de sitio, y el que pasa delante **cambia de signo**. Haz lo mismo con $[\cos\theta, \sin\theta]$ y te sale el otro. No hay que memorizarlo: hay que girar la hoja.

*(El «Tu turno 3» son esos dos ejes. Pruébalos siempre con el 0: el primero tiene que ir a la derecha, `[1, 0]`, y el segundo, hacia arriba, `[0, 1]`.)*

---

## Parte 4 · Ir: de la pieza al mundo

La última pieza del dedo dice: «mi yema está a 33,6 milímetros a lo largo y 1,3 a través». ¿Dónde es eso **en el mundo**?

Es un mapa del tesoro. Sigue las instrucciones al pie de la letra:

1. Ponte en **su origen**.
2. Camina 33,6 en la dirección de su eje **a lo largo**.
3. Gira, y camina 1,3 en la dirección de su eje **a través**.

> punto = origen + tanto · primer eje + tanto · segundo eje

Con el dibujo de antes, a mano. El origen azul está en (2, 1). El eje a lo largo, girado 35 grados, es (0,82, 0,57). El de a través, (−0,57, 0,82):

```text
 derecha:   2  +  3 × 0,82  +  1,5 × (−0,57)  =  2 + 2,46 − 0,86  =  3,6
 arriba:    1  +  3 × 0,57  +  1,5 ×   0,82   =  1 + 1,72 + 1,23  =  3,9
```

El 3,6 y el 3,9 de los grises. **Se han entendido.**

¿Y cuánto está girada la última pieza del dedo? El índice tiene tres bisagras que doblan, una detrás de otra. Cada una gira **todo lo que cuelga de ella**. Así que la última ha recibido los tres giros: nudillo + medio + punta. Se suman.

*(El «Tu turno 4» es la suma de tres trozos. La celda dobla el índice en cinco posturas, muy distintas, y compara tu cuenta con el sitio de verdad. Falla cinco **centésimas** de milímetro.)*

Fíjate en qué tiene de bonito. La yema se pasea por todo el mundo: está a 12 centímetros de altura, luego a 23, luego detrás de la palma. Y los números de su pieza, 33,6 y 1,3, **son siempre los mismos**. Por eso los robots se describen así. Cada pieza guarda lo suyo contado **desde sí misma**, que no cambia jamás, y los giros se ponen al final. Tu mano tiene el mismo largo estés donde estés.

---

## Parte 5 · Un respiro

> **Origen, más tanto por un eje, más tanto por el otro.** Con eso se pasa de cualquier sitio al mundo.

> **Buen sitio para parar.** Queda el camino de vuelta, que tiene una herramienta nueva. La vas a usar el resto de tu vida.

---

## Parte 6 · Volver: del mundo a la pieza

### 6.1 · Una sombra

Ahora al revés. Sé dónde está un cubo en el mundo. Quiero saber cuánto está **a lo largo de mi dedo**.

Primero se resta el origen, como con la gasolinera. Queda una flecha, de la pieza al cubo. Y la pregunta es: de esa flecha, ¿**cuánto va en la dirección de mi eje**?

![Una flecha y un eje que apunta en otra dirección. Desde la punta de la flecha cae una línea en perpendicular sobre el eje. El trozo de eje hasta ahí es la sombra](imagenes/C2.1_la_sombra.png)

Es su **sombra**. Pon una luz perpendicular al eje y mira hasta dónde llega.

Se calcula con una receta que parece un truco: multiplicas los dos números de «derecha», multiplicas los dos de «arriba», y sumas.

$$\text{a lo largo} = \text{flecha}_{\text{derecha}} \cdot \text{eje}_{\text{derecha}} + \text{flecha}_{\text{arriba}} \cdot \text{eje}_{\text{arriba}}$$

El cuaderno te la da hecha. ¿Por qué funciona? Parte la flecha en sus dos trozos: uno que va a la derecha, otro que va hacia arriba. La sombra del total es **la suma de las sombras** de los trozos. ¿Y cuánto mide la sombra de un trozo que va a la derecha? Si midiera 1, su sombra sobre el eje sería el coseno del ángulo, que es justo $\text{eje}_{\text{derecha}}$. Si mide 5, cinco veces eso. Con el de arriba, igual. Sumas, y ya está. Son dos sombras.

Se llama **producto escalar**. Pruébalo con un eje que va a la derecha, `[1, 0]`:

| Flecha | Cuenta | Quiere decir |
|---|---|---|
| `[5, 0]` | 5 + 0 = **5** | Va entera en esa dirección |
| `[0, 5]` | 0 + 0 = **0** | No va nada: está en perpendicular |
| `[-5, 2]` | −5 + 0 = **−5** | Va en contra |

*(El «Tu turno 5» son dos de esos: la flecha con cada eje. En NumPy, `(flecha * eje).sum()`.)*

La celda pregunta dónde está la yema para su pieza, y dónde está **la palma** para esa misma pieza. La yema no cambia nunca: 33,6 y 1,3. La palma está a −82, luego a −102, luego a −61 y 73… da vueltas. Es la segunda fila de fotos del principio, contada con números.

### 6.2 · Dos cosas para el bolsillo

**El producto escalar mide cuánto se parecen dos direcciones.** Mucho si van juntas. Cero si son perpendiculares. Negativo si se oponen. Guárdalo bien. En el tema 3.4 te enseñaré una neurona artificial, la famosa, y verás que es esto con un interruptor detrás. Nada más.

**Ir y volver se deshacen.** Coge un punto, pásalo de la pieza al mundo, y devuélvelo. Tiene que salir el del principio. Es la mejor prueba que existe para cazar un signo cambiado. Hazla siempre.

---

## Parte 7 · El idioma del ojo

### 7.1 · Un sistema rarito

La foto también es un sistema de referencia. Con sus manías:

- Su **origen** está en la esquina de arriba a la izquierda.
- Su segundo eje va **hacia abajo**.
- No cuenta en metros. Cuenta en **píxeles**.

Ya le hiciste un cambio de sistema sin saberlo. En P1.4, para sacar el ángulo del dedo, restaste el nudillo a la yema: pusiste el origen en el nudillo. Y le diste la vuelta a la fila.

Ese es el problema de fondo de una mano que mira:

```text
   el ojo ve el cubo          la mano tiene que ir a él
   en la columna 310    →     a 12 cm por delante de la palma
   y la fila 140              y 3 hacia la izquierda

   sistema del ojo   →   sistema del mundo   →   sistema de la palma
```

**Dos** cambios entre lo que ve y lo que hace. Si uno está mal, el robot irá muy seguro de sí mismo a coger el aire. En la industria, medir bien ese paso se llama **calibración mano-ojo**, y es de lo primero que se hace al instalar una cámara.

### 7.2 · Cuánto duele calibrar mal

Me he preguntado cuánto se nota. Hay dos maneras de equivocarse al colocar una cámara: ponerla **corrida**, unos milímetros más allá de donde crees, o ponerla **girada**, un poco torcida.

![El error de la mano según la distancia al cubo. Con la cámara corrida medio centímetro, siempre son 5 milímetros. Con la cámara girada un grado, el error crece con la distancia: 17 milímetros a un metro. Con tres grados, 52](imagenes/C2.1_camara_mal_puesta.png)

**Corrida**: la mano falla siempre lo mismo, medio centímetro, esté el cubo cerca o lejos. Es un error honrado. Se mide una vez, se resta, y listo.

**Girada**: el error **crece con la distancia**. Es otra vez camino = largo × ángulo. Un solo grado, que a simple vista no lo nota nadie, son 5 milímetros a 30 centímetros, y **17 a un metro**. Tres grados, más de 5 centímetros: la mano ni toca el cubo.

Por eso, cuando un robot acierta cerca y falla lejos, no sospeches de los números. Sospecha del ángulo. Es de esas cosas que ahorran una tarde.

Y dentro del propio dedo pasa igual. Un grado de error en el nudillo mueve la yema 1,8 milímetros. En la punta, 0,6. Y un grado en las tres bisagras a la vez, 3,4: los errores, como los giros, **se suman por el camino**.

En el 2.4 harás la mitad de este viaje, del mundo al ojo, con todas las letras. Después, una red tendrá que aprender el camino entero mirando, sin que nadie le diga dónde está la cámara.

> **Un número sin sistema de referencia no quiere decir nada. Pregunta siempre: ¿visto desde dónde?**

---

## Parte 8 · Los tropiezos de siempre

| El tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Sumar el origen al volver | El punto sale al otro lado | Al mundo se **suma**; desde el mundo se **resta** |
| Restar el origen **después** de girar | Solo sale bien si no hay giro | Primero restar; luego, las sombras |
| Olvidar el menos del segundo eje | Todo en espejo | Gira la hoja: `[-seno, coseno]` |
| Contar solo los motores | Se olvidan los objetos | Un cubo suelto suma 6, y ningún motor lo mueve |
| «A la izquierda», a secas | Un golpe en el sofá | A la izquierda **de la palma**, o **en la foto** |

---

## Parte 9 · Lo que está simplificado

- **Todo va en un plano**, visto de lado. En el espacio hay tres ejes en vez de dos. La receta es la misma: origen, y tanto por cada eje.
- **Los giros seguidos se suman** solo porque las tres bisagras que doblan el dedo son paralelas. Con bisagras en direcciones distintas, como las del pulgar, **el orden importa**. Coge un libro. Gíralo un cuarto de vuelta hacia ti y luego otro a la derecha. Ahora empieza de nuevo y hazlo al revés. No acaba igual. Eso se resuelve con matrices, en el 3.6.
- **El «lado» del índice está a cero.** Si no, el dedo se sale del plano.
- Un cuerpo suelto tiene 6 grados de libertad, y MuJoCo guarda **7** números para describirlo: aquel `[0 0 1 1 0 0 0]` de P1.1. El séptimo se explica en el 6.6, con los cuaterniones.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques anteriores son los de P2.1.

| Orden | Qué hace |
|---|---|
| `doblar(nudillo, medio, punta)` | Escribe los ángulos directamente en `datos.qpos`, sin motores. Exacto, y tramposo: en un robot real no se puede |
| `yema_en_el_mundo()`, `origen_de_la_pieza()` | Leen el simulador y se quedan con la x y la z, que es lo que se ve de lado |
| `desde_dos_sitios()` | Construye otra mano con dos cámaras, una pegada a la palma y otra a la última pieza del índice |
| `libertad_en_mujoco(…)` | Fabrica un robot de juguete con esas articulaciones y lee `modelo.nv` |
| `origen + largo * a_lo_largo` | Un número multiplica la tabla entera; dos tablas se suman casilla a casilla |
| `grados_de_libertad(*robot)` | El asterisco reparte los tres números entre los tres huecos |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Grados de libertad | Los números que hay que dictar por teléfono |
| Sistema de referencia | Desde dónde se cuenta, y hacia dónde. El «de quién» |
| Origen | Donde todos los números son cero |
| Eje | Una dirección en la que se cuenta. Un palo de largo 1 |
| Producto escalar | Multiplicar uno a uno y sumar. La sombra de una flecha sobre otra |
| Calibración mano-ojo | Medir cómo se pasa de lo que ve la cámara a donde va la mano |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y ¿quién se mueve? | Recuadro y Parte 1 |
| 3. Grados de libertad | Parte 2 |
| 4. El mismo punto, desde otro sitio | Parte 3 |
| 5. De la pieza al mundo | Partes 4 y 5 |
| 6. Del mundo a la pieza | Parte 6 |
| 7. El idioma del ojo | Parte 7 |
| 8 y 9. Errores típicos y simplificado | Partes 8 y 9 |
| 10 y 11. Por dentro y palabras | Partes 10 y 11 |

Una hora y tres cuartos. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: dos personas y un sofá en una escalera. Una dice «a la izquierda». La otra se para, sonríe, y pregunta: «¿a la tuya o a la mía?». Y el sofá llega entero.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Ya conoces el cuerpo entero, y sabes hablar de él sin que nadie se dé un golpe. En P2.2 ponemos los dieciséis muelles en marcha **a la vez**, y habrá que conseguir que la mano llegue sin temblar. Si algo se te ha atragantado, apuesto por el segundo eje, el del menos. No lo razones: coge la hoja, pinta la flecha, y gírala.
