# Carta del cuaderno C2.2

## La escoba en la palma

*Para leer antes de abrir `C2.2_el_control_pd.ipynb`. Va después de la carta de P2.2.*

---

Querido nieto:

Coge una escoba y ponla de pie sobre la palma de la mano, con el cepillo arriba. Se puede. Al principio bailas un poco, pero al minuto la tienes ahí, tan tiesa, y te sientes un artista de circo.

Ahora **cierra los ojos**.

Se cae. En dos segundos, sin remedio. Y no te ha faltado fuerza ni habilidad: son los mismos músculos y la misma escoba. Te ha faltado **enterarte**.

Sostener una escoba no es saber un movimiento. Es una conversación: se inclina, la ves, corriges; se inclina, la ves, corriges. Corta la conversación y no queda nada. Esa conversación es la idea que separa a un robot de una caja de música, y hoy vamos a mirarla de cerca. También verás cuándo hace daño insistir. Y un temblor que una cámara jura que no existe.

Una hora de lectura. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P2.2:** el control PD: rigidez por lo que falta, menos freno por velocidad. Si hay peso, se queda un poco corto.
>
> **De C1.5:** el freno justo es $2\sqrt{k \cdot m}$. Y si se actúa demasiado rato sin volver a mirar, todo explota.
>
> **De C1.2:** una integral es ir sumando trocitos, como el contador de la luz.
>
> **De C1.4:** el camino es largo por ángulo.

---

## Parte 1 · El muro

El índice tiene que quedarse a 45 grados. Lo intentan dos:

- El primero ha calculado con muchísimo cuidado la fuerza exacta que aguanta el dedo, y hace **siempre esa**. No mira nada.
- El segundo es el control PD. Mira el ángulo en cada paso, y decide.

A las tres décimas de segundo, alguien le da al dedo un **toquecito**.

![Los dos dedos están igual de quietos hasta el toque. Después, el que no mira se va hasta 128 grados y no vuelve. El que mira se aparta medio grado y regresa](imagenes/C2.2_un_toque.png)

Hasta el toque, son igual de buenos. No sabrías decir cuál es cuál. Después, el primero se va, y se va, y no vuelve. Sigue haciendo su fuerza perfecta, tan tranquilo: nadie le ha dicho que el mundo ha cambiado. El segundo se aparta medio grado, lo nota y regresa.

El primero es una caja de música. Preciosa, y no se entera de nada.

> **¿Qué tiene el segundo que no tenga el primero?**

---

## Parte 2 · El lazo

```text
          orden                    fuerza                    ángulo
   ────────►( − )──► control ─────────────► dedo ───────────────┬──►
              ▲                                                 │
              └───────────────── sensor ◄───────────────────────┘
                         lo que ha pasado de verdad
```

Sigue la línea con el dedo. La orden entra. Se le resta dónde está. El control decide una fuerza. El dedo se mueve. **Y lo que ha pasado vuelve al principio.** Es un círculo. Por eso se llama **lazo**.

El que no mira tiene la línea cortada: *lazo abierto*. El que mira, *lazo cerrado*. En inglés dicen *feedback*. En castellano, **realimentación**.

Estás lleno de lazos. Al coger un vaso no calculas la fuerza: aprietas, notas si resbala, y corriges. Y este curso entero es uno, muy grande: **ordeno, miro qué pasa, corrijo**.

En el mundo real siempre hay toques. Un peso que no esperabas, un roce, un cable que tira. No se trata de calcular mejor. Se trata de no cerrar los ojos.

---

## Parte 3 · La letra que falta

### 3.1 · El que apunta en una libreta

El control PD se queda corto cuando hay peso. Pasa un segundo, pasan diez, pasa una hora, y sigue igual de corto. ¿Por qué no hace nada? Porque solo mira el error de **ahora**. No se acuerda de que lleva una hora sin llegar.

Vamos a darle una libreta. En cada instante apunta lo que le falta y lo **suma** a lo anterior. Cuanto más tiempo lleve sin llegar, mayor es la suma. Y empuja según esa suma. Es una **integral**, y de ahí viene la **I** de *control PID*:

```text
fuerza =  P × error   −   D × velocidad   +   I × error acumulado
           ahora            hacia dónde         todo lo que
           me falta         voy                 llevo de retraso
```

*(El «Tu turno 1» es la línea del PD con un trozo más. Los números son P = 3, D = 0,09 e I = 15.)*

La celda se lo da a un dedo sencillo que tiene que quedarse a 0. El PD se queda a **1,47 grados**. El PID, a **0,00**. Va subiendo la fuerza poquito a poco hasta que el error es cero. Entonces deja de apuntar en la libreta, y se queda con la suma justa. Ha averiguado cuánto pesa el dedo **sin que nadie se lo diga**.

Parece mejor en todo. ¿Verdad?

### 3.2 · El rencoroso

Ahora el dedo **toca algo**. Le pedimos ir a 45 grados, y a 30 hay un vaso. Al cabo de un segundo, alguien retira el vaso.

![A la izquierda, el dedo parado en 30 grados por el vaso; al quitarlo, el PID sale disparado hasta 112. A la derecha, la fuerza: el PD aprieta siempre igual, 0,8, y el PID cada vez más, hasta casi 5](imagenes/C2.2_el_vaso.png)

El PD aprieta con **0,79** al principio, y con 0,79 al final. Le falta un poco, empuja un poco, y ahí se queda. Sin insistir.

El PID no llega. Lo apunta. Sigue sin llegar. Lo apunta. A cada momento está **más enfadado**: 2,1; 3; 4; 4,85. Aprieta seis veces más que el otro, y si le das otro segundo apretará el doble. Si es un huevo, se acabó el huevo.

Y al quitar el vaso, mira la gráfica de la izquierda: sale disparado hasta **112 grados**, con toda la rabia que traía en la libreta.

Para un brazo que se mueve por el aire, la I es estupenda. Para una mano, cuyo trabajo es **tocar cosas**, es un peligro. Lo que parecía un defecto del PD, quedarse corto y no insistir, es justo lo que la hace blanda y segura.

> **P mira el presente. D, hacia dónde vas. I, todo lo que arrastras. Y para tocar, mejor no guardar rencor.**

### 3.3 · Una libreta de una sola página

¿No hay término medio? El cuaderno lo menciona de pasada, y lo he probado porque es muy bonito. Se le deja la libreta, pero **con tope**: puede apuntar hasta el peso de un dedo y un poquito más, y ni una línea por encima.

Es la línea verde de las gráficas. Sin vaso, llega a 0,00, como el PID. Con vaso, aprieta 0,89 y **no sube**. Y cuando lo quitan, va a su sitio, sin dar un respingo. Se llama *anti-windup*, y casi todos los PID del mundo lo llevan. Acordarse está bien. Acordarse sin límite, no.

Hay otra vía, la que usan los brazos: **calcular el peso** y sumarlo directamente. Llega sin insistir. Pero hay que saber cuánto pesa todo, y por eso espera al 8.4.

---

## Parte 4 · La masa de lo que gira

### 4.1 · El martillo

La fórmula del freno justo pedía la masa. Pero un dedo no va en línea recta: **gira**. ¿Qué se pone ahí?

Coge un martillo por el mango y muévelo a un lado y a otro. Cuesta. Ahora cógelo por la cabeza, con el mango colgando fuera. Pesa lo mismo. Y se mueve muchísimo mejor.

No cuenta solo **cuánto** pesa. Cuenta **dónde** está ese peso. Lejos del eje se nota mucho; cerca, casi nada. Y cuenta al cuadrado:

$$\text{inercia} = \text{suma de} \;\; \text{masa} \cdot \text{distancia}^2$$

¿Por qué al cuadrado? Son dos razones, y cada una pone una distancia:

- Lo que está el **doble de lejos** tiene que correr el **doble** para dar el mismo giro. Camino = largo × ángulo.
- Y empujarlo desde el eje **cuesta el doble**. Abre una puerta empujando junto a los goznes, y luego junto al pomo.

Doble por doble, cuatro.

*(El «Tu turno 2» suma, para las cuatro piezas del índice, masa por distancia al cuadrado. Un bucle en una línea dentro de `sum(…)`.)*

| Pieza | Masa | A… del nudillo | Aporta |
|---|---|---|---|
| 1 | 44 g | 4,1 cm | 73 |
| 2 | 32 g | 4,6 cm | 67 |
| 3 | 37 g | 8,2 cm | **251** |
| 4 | **16 g** | 11,6 cm | **216** |

Mira la última. Es la más ligera de todas, casi tres veces menos que la primera. Y aporta el **triple** que ella. Porque está lejos.

De ahí sale una regla de diseño que verás en cualquier mano de robot: los motores pesados, **cerca de la palma**. O mejor aún, en el antebrazo, con cables. Es lo que haces tú: tócate el antebrazo y mueve los dedos. Los músculos están ahí. En los dedos casi no hay.

### 4.2 · El freno, sin una sola prueba

En P2.2, la mano encontró sus frenos a base de ensayos. Con la inercia se pueden **calcular**. Es la fórmula de C1.5, con la inercia donde iba la masa:

$$c = 2\sqrt{\text{rigidez} \cdot \text{inercia}}$$

*(El «Tu turno 3». La celda calcula los dieciséis, los pone, y mueve la mano entera.)*

Rebota 2,6 grados como mucho. **Sin probar nada.** Para comparar con justicia, lo he repetido con los dedales y la rigidez de P2.2: los frenos calculados rebotan 2,8, y los elegidos a solas, 5,7. ¿Por qué la fórmula lo hace mejor? Porque a ella no la engaña ningún vecino. ¿Te acuerdas de los dos motores de lado que chocaban y creían no necesitar freno? La fórmula no hace el examen: pesa las piezas.

No es perfecta. Lo que se resiste un motor cambia con la postura: con el dedo encogido, la masa está más cerca. Es un punto de partida magnífico, y sale gratis. Lo mejor es lo que hace todo el mundo: **calcular primero, y después ensayar un poco**.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Un lazo que no se corta, una libreta con tope, y la masa que pesa más cuanto más lejos. Queda saber quién lleva el freno, y un fantasma.

---

## Parte 6 · Por qué el freno va dentro del motor

Podrías pensar: ya sé la fórmula del control. La calculo yo en cada paso y le mando la fuerza al motor. Al preparar el cuaderno se intentó. **La mano explotó.**

Es la explosión de C1.5: conducir mirando la carretera de vez en cuando. Con un freno, el paso no puede pasar de **2 × inercia / freno**. Para el nudillo, que tiene mucha inercia, y contando con que las demás piezas ceden un poco, son unas 4 milésimas. Los pasos de MuJoCo son de 2. Cabe. Pero la última pieza del dedo pesa 16 gramos, y a ella le corresponde **menos de 1**.

Cuanto más ligera es una cosa, más deprisa hay que vigilarla. Una pluma se te va antes que un ladrillo.

Por eso el control vive **dentro** del motor, con su propio cerebro pequeñito, dando vueltas miles de veces por segundo. Lo que viaja por el cable no es la fuerza. Es la **orden**. Así será en todo el curso:

| Quién | Cada cuánto | Qué manda |
|---|---|---|
| La mente (una red, desde la etapa 3) | 20 o 50 veces por segundo | 16 órdenes: dónde quiere cada motor |
| El control PD, en cada motor | Miles de veces por segundo | Fuerzas |

El capitán y el timonel.

---

## Parte 7 · El temblor invisible

### 7.1 · Una cámara honrada

El índice, casi sin freno, tiembla. Lo miran dos cámaras. Una hace 11 fotos por segundo. La otra, 60.

![El mismo temblor visto por dos cámaras. La de 11 fotos por segundo dibuja una curva suave que sube despacio. La de 60 dibuja el vaivén entero](imagenes/C2.2_el_temblor_invisible.png)

En gris, lo que pasa de verdad. La de la derecha lo ve todo. ¿Y la de la izquierda? Ve un dedo que **llega despacio, con suavidad, como la seda**.

No está rota. Pon el ojo en sus puntos: **todos** están sobre la línea gris. Ninguna de sus fotos miente. Lo que ocurre es que el dedo va y viene casi 11 veces por segundo, y ella dispara justo a ese ritmo. Lo pilla siempre en el mismo punto del vaivén.

Es como el vecino que sale a tirar la basura todos los días a las ocho. Si tú te asomas siempre a las ocho, jurarás que vive en la calle.

Lo has visto mil veces en el cine: las ruedas de la diligencia que parecen paradas, o que giran hacia atrás.

### 7.2 · Dos por vaivén

¿Cuántas fotos hacen falta para enterarse? Para saber que algo va **y viene**, hay que pillarlo al menos una vez a la ida y otra a la vuelta: **más de dos por vaivén**. Es una regla famosa, la de **Nyquist**, y vale para cualquier sensor, del micrófono al termómetro.

*(El «Tu turno 4»: `periodo` es lo que tarda en ir y volver. ¿Cuántos vaivenes caben en un segundo? Dos fotos por cada uno.)*

El dedo va y viene en 94 milésimas: hacen falta más de **21** por segundo. Una cámara normal, de 30, lo ve por los pelos.

### 7.3 · No es que no lo vea: ve otra cosa

He calculado qué cree ver cada cámara delante de ese mismo dedo, que tiembla 10,6 veces por segundo:

| Fotos por segundo | Cree ver un temblor de… |
|---|---|
| 60 | 10,6 veces por segundo ✔ |
| 30 | 10,6 ✔ |
| 24 | 10,6 ✔ |
| 20 | 9,4 |
| 15 | 4,4 |
| 12 | 1,4 |
| 11 | 0,4 |

De 22 para arriba, todas dicen la verdad. De ahí para abajo, **cada una se inventa un temblor distinto**, y todas con la misma seguridad. Un sensor lento no te dice «no lo sé». Te cuenta otra película.

A eso se le llama *aliasing*, y ha arruinado muchos experimentos. Cuando un sensor te diga que todo va bien, pregúntate una cosa: ¿mira lo bastante deprisa como para poder decirme lo contrario?

> **Lo que se mueve más deprisa que la mitad de tus fotos, tu ojo no solo no lo ve: ve otra cosa.**

---

## Parte 8 · Los tropiezos de siempre

| El tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Subir la P para quitar el error, y nada más | Tiembla | El freno sube con la raíz de la rigidez |
| Usar la I al tocar cosas | Aprieta cada vez más | PD, o una libreta con tope |
| Poner la masa en vez de la inercia | El freno sale cientos de veces mayor | Masa × distancia² |
| Fiarse de un sensor lento | Ves otra película | Más de dos medidas por vaivén |
| «Lazo cerrado siempre es mejor» | Con retraso, se vuelve loco | Cerrado, **y rápido** |

---

## Parte 9 · Lo que está simplificado

- **El dedo del vaso** es una sola bisagra, con los números del nudillo del índice estirado.
- **La inercia cambia** con la postura, y los motores se notan unos a otros. MuJoCo lo guarda todo en una tabla de 16 × 16, la *matriz de masas*. Aquí solo hemos usado su diagonal: lo que nota cada uno de sí mismo.
- **El PID de verdad** lleva casi siempre tope.
- **La regla de las dos fotos** es para vaivenes limpios. Con ruido hacen falta bastantes más.

---

## Parte 10 · Por dentro: el código

De consulta. Los bloques anteriores son los de P2.2.

| Orden | Qué hace |
|---|---|
| `con_un_empujon(cerrado)` | Con el lazo abierto, quita la rigidez del nudillo y aplica una fuerza fija, la justa para sostenerlo a 45 grados |
| `dedo_de_mentira(control, …)` | Tu simulador de siempre, con pasos de media milésima y una pared que se puede quitar |
| `acumulado + error * paso` | La libreta: una suma de trocitos, la integral de C1.2 |
| `piezas_del_indice()` | La masa de cada pieza y la distancia de su centro al nudillo |
| `inercias_de_verdad()` | La diagonal de la matriz de masas |
| `temblor()` | El ángulo cada 2 milésimas; `np.interp` rellena las de en medio |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Lazo abierto | Hacer algo sin mirar el resultado. La caja de música |
| Lazo cerrado, realimentación | Usar lo que ha pasado para decidir lo siguiente |
| Control PID | P, el error de ahora. I, la libreta. D, la velocidad |
| Inercia | Lo que se resiste algo a girar: masa × distancia², sumándolo todo |
| Frecuencia | Cuántas veces por segundo. En hercios, Hz |
| Regla de Nyquist | Más de dos medidas por vaivén |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y ojos cerrados | Recuadro y Parte 1 |
| 3. El lazo cerrado | Parte 2 |
| 4. La letra que falta: la I | Parte 3 |
| 5. La inercia | Partes 4 y 5 |
| 6. Por qué el freno va dentro del motor | Parte 6 |
| 7. Un temblor invisible | Parte 7 |
| 8 y 9. Errores típicos y simplificado | Partes 8 y 9 |
| 10 y 11. Por dentro y palabras | Partes 10 y 11 |

Hora y media larga. El final del apartado 5 es buen sitio para partirlo.

La imagen para llevarte: alguien en medio del salón con una escoba de pie en la palma. No está quieto. Está corrigiendo todo el rato. Y por eso, desde fuera, parece que no hace nada.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Tu mano se mueve ya como la de un anuncio. Demasiado bien: motores con fuerza infinita, sensores perfectos, cero retraso. En P2.3 se los cambiamos por unos de verdad, y vas a ver qué disgusto. Y qué interesante. Si algo se te ha atascado, prueba lo de la escoba. En serio. La primera mitad de la carta está ahí.
