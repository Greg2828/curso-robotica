# Carta del cuaderno C3.2

## El planeta perdido

*Para leer antes de abrir `C3.2_por_que_al_cuadrado.ipynb`. Va después de la carta de P3.2.*

---

Querido nieto:

La noche del 1 de enero de 1801, en Palermo, un astrónomo que era cura vio en el cielo un puntito que no venía en sus mapas. La noche siguiente se había movido un pelín. Y la otra, otro pelín. **No era una estrella.** Era algo que daba vueltas al Sol, y nadie lo había visto nunca. Lo llamó Ceres.

Lo siguió unas semanas. Se puso enfermo. Y cuando la noticia llegó al resto de Europa, Ceres se había metido detrás del resplandor del Sol, y no se veía. Pasaron los meses. Todos los telescopios del continente buscaban un punto en un cielo entero. **Se había perdido un planeta.**

Quedaban unas pocas medidas. Cansadas, borrosas, tomadas a mano. Ninguna encajaba del todo con las demás.

Un chico de 24 años, en Brunswick, se sentó con esos números y dijo: *mirad aquí*. La última noche del año miraron. Y allí estaba.

El chico se llamaba Gauss. Una de las herramientas que tenía en la mesa es la que usaste ayer para tu recta. Hoy vas a ver por qué funciona. Y no te la voy a contar. **La vas a deducir.**

Una hora larga. La parada, al final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P3.2:** la recta tiene dos mandos, la inclinación *a* y la altura *b*. La nota es el error típico. Una recta plana saca un cero si se usa la media de los fallos sin más.
>
> **De C1.1:** la derivada es la cuesta. La de *a²* es *2a*. Y en el fondo de un valle la cuesta es cero.
>
> **De C3.1:** la correlación, *r*. Y que una errata sola la puede volver loca.
>
> **De C2.5:** la desviación.

---

## Parte 1 · El muro

![Seis puntos y tres rectas. En cada punto hay un cuadrado azul cuyo lado es lo que falla la recta. Con la recta muy tumbada y la muy de pie los cuadrados son grandes; con la mejor, diminutos](imagenes/C3.2_papel_azul.png)

Seis puntos y una recta. En cada punto se dibuja un **cuadrado de verdad**, de papel azul. Su lado es lo que la recta falla ahí. Se suma el papel de todos.

La muy tumbada gasta 10,1. La muy de pie, 8,6. La mejor, **1,1**. Y ninguna otra recta del mundo gasta menos.

Por eso el método se llama de los **mínimos cuadrados**. El nombre es literal.

Pero yo, la primera vez, me quedé con una mosca detrás de la oreja. Para que los fallos no se tapen basta con quitarles el signo. ¿Por qué complicarse?

> **¿Por qué al cuadrado?**

---

## Parte 2 · Dos maneras de castigar

### 2.1 · Un número para cinco

Vamos a lo más simple. Olvida la recta. Tienes que resumir varios números en **uno solo**. Cinco personas cobran, en miles de euros: 20, 22, 23, 25 y 110. ¿Cuánto cobra «la gente» ahí?

Propones un número. Se mide lo que falla con cada persona, se castiga cada fallo, y se suma. Gana el número con menos castigo. Y hay dos maneras de castigar:

- **Sin signo.** Fallar por 10 es el doble de malo que fallar por 5.
- **Al cuadrado.** Fallar por 10 es **cuatro veces** peor que fallar por 5.

*(El «Tu turno 1» escribe los dos castigos, uno en cada función. `np.abs` quita el signo.)*

Se prueban miles de números, y se dibuja el castigo de cada uno. Los triangulitos de abajo son las cinco personas:

![Dos curvas de castigo. La de sin signo va a tirones, con esquinas, y tiene el fondo en 23. La del cuadrado es suave y tiene el fondo en 40](imagenes/C3.2_dos_castigos.png)

**Cada castigo encuentra un resumen distinto.** Y los dos ya tenían nombre.

- Sin signo sale **23**. Es la **mediana**: los pones en fila y coges al del medio.
- Al cuadrado sale **40**. Es la **media** de siempre.

### 2.2 · Por qué el del medio

Lo de la mediana se entiende sin una sola cuenta. Ponte en el 23. Tienes a dos personas a tu izquierda y a dos a tu derecha. Da un paso a la derecha: te alejas un paso de tres y te acercas un paso a dos. Pierdes. Da un paso a la izquierda: igual, pierdes. **Solo se está bien donde hay tantos a un lado como al otro.** Y fíjate en que al del 110 le da lo mismo cobrar 110 que 110 000: cuenta como *uno a la derecha*.

La media es otra cosa. Con el cuadrado, los lejanos **tiran más fuerte**. Es un balancín: uno solo, sentado muy lejos, levanta a cuatro. Por eso se ha ido a 40, donde no cobra nadie, arrastrada por el de 110.

### 2.3 · Entonces, ¿por qué el cuadrado?

Si se deja arrastrar, ¿por qué lo usa todo el mundo? Por tres motivos:

1. **Los fallos grandes importan más.** Para un dedo, fallar diez veces por un milímetro no es nada. Fallar una vez por un centímetro es tirar el vaso.
2. **La forma de la curva.** Vuelve a mirarlas. La azul es suave, y tiene un fondo redondo, como un cuenco. La verde va a tirones, con esquinas. En un cuenco, estés donde estés, puedes preguntar con el pie «¿hacia dónde se baja?». Y de esa pregunta vive todo el 3.3.
3. **Tiene fórmula.** El fondo se puede **calcular**, sin probar. Es la Parte 3.

> **El cuadrado persigue los fallos grandes. Es su virtud y su peligro.**

---

## Parte 3 · Deducir los dos mandos

Despacio. Son dos pasos, y ya tienes todo lo que hace falta. Coge papel si quieres.

### 3.1 · El mando b

Imagina que **a** ya está puesto. No me preguntes cómo.

Para cada recuerdo hay una pregunta: *¿qué tendría que sumarle a a·x para acertar justo?* La respuesta es *y − a·x*. Cada recuerdo pide la suya. Son dos mil respuestas distintas, y **b es uno solo**. Tiene que resumirlas a todas, con castigo al cuadrado.

¿Y quién es el mejor resumen, con castigo al cuadrado? Lo acabas de ver. **La media.**

$$b = \text{media de }(y - a \cdot x) = \bar{y} - a \cdot \bar{x}$$

(Esa rayita encima, $\bar{y}$, se lee «y con raya», y es la manera corta de escribir *la media de y*.)

Ya está el primero. Y trae un regalo: la mejor recta pasa **siempre** por el punto medio de la nube. Siempre. Es el clavo del que cuelga. Falta saber cuánto se inclina.

### 3.2 · Mudarse al clavo

Para no arrastrar *b*, cambiamos el origen a ese punto medio. Es una mudanza de las de C2.1. En vez de *x*, contamos **cuánto se aparta x de su media**, y lo llamamos *u*. En vez de *y*, cuánto se aparta *y* de la suya, y lo llamamos *v*:

$$u = x - \bar{x} \qquad\qquad v = y - \bar{y}$$

Desde el clavo, la recta es solo *v = a·u*. Un mando. El fallo de cada recuerdo es *a·u − v*, y el castigo, su cuadrado.

¿Te acuerdas del cuadrado de una resta, del colegio? *El primero al cuadrado, menos el doble del primero por el segundo, más el segundo al cuadrado.*

```text
   (a·u − v)²   =   a²·u²   −   2·a·u·v   +   v²
```

Eso, para cada recuerdo. Ahora se hace la media de los dos mil. Y aquí está la gracia: **a** es el mismo para todos, así que sale fuera. Lo que queda dentro son tres medias, tres números que salen de los datos y ya no cambian:

| | Es la media de… | En tu álbum |
|---|---|---|
| **A** | u² | 17,51 |
| **B** | u · v | −28,95 |
| **C** | v² | 53,56 |

$$\text{castigo} = A \cdot a^2 - 2 B \cdot a + C$$

Los dos mil recuerdos se han convertido en **tres números**. Y el castigo, visto como función de la rueda *a*, es algo al cuadrado, más algo, más algo. Una **parábola**. Un cuenco:

![Una parábola con forma de cuenco. En el fondo, cerca de menos 1,65, hay una raya horizontal que indica que la cuesta es cero](imagenes/C3.2_el_cuenco.png)

### 3.3 · El fondo del cuenco

¿Dónde está el fondo? Donde la cuesta es **cero**. Y la cuesta es la derivada, de C1.1. La de *a²* es *2a*. La de *a* es 1. La de un número suelto, 0, porque no cambia:

```text
   castigo    A · a²    −  2B · a   +   C
   cuesta     A · 2a    −  2B       +   0        =   0

   se despeja:     2A·a = 2B      →      a = B / A
```

Con los números: −28,95 / 17,51 = **−1,653**.

¡El −1,7 de ayer! No lo has buscado probando dos mil quinientas rectas. Lo has **calculado**, con un cuadrado del colegio y una cuesta. Es lo que hizo Gauss, con papel, una pluma y un planeta perdido.

*(El «Tu turno 2» es esa división. `u` y `v` ya vienen hechas. La celda la compara con el atajo de P3.2 y con la que trae NumPy: las tres coinciden hasta el cuarto decimal. Es que son la misma, escrita de tres maneras.)*

---

## Parte 4 · Con esto se calibra un robot

Un sensor de giro barato no da grados. Da **voltios**. ¿Qué quiere decir 1,8 voltios? Nadie lo sabe hasta que alguien se sienta con el robot y hace esto: pone la articulación en doce ángulos conocidos, apunta los voltios de cada uno y ajusta una recta. Desde ese día, el robot sabe leer su sensor.

Cuidado con quién es quién. La recta que buscas **recibe voltios y devuelve grados**. Así que *x* son los voltios, lo que tendrás, e *y* los grados, lo que quieres saber.

*(El «Tu turno 3» son los dos mandos: tu `inclinacion`, y la fórmula de `b`.)*

Con las doce medidas ruidosas del cuaderno sale:

```text
   grados  =  32,14 × voltios  −  13,32

   el sensor marca 1,8 V   →   la articulación está a 44,5 grados
```

Con menos de un grado de error. Tal cual, sin cambiar una coma, es lo que harás con el motor de verdad en el 14.6.

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** El de los 110 que levanta el balancín, un clavo en el centro de la nube, y un cuenco con el fondo en B/A.
>
> Lo que queda va de desconfiar: de las correlaciones, de los campeones y de los datos raros.

---

## Parte 6 · ¿Cuánto explica una recta?

### 6.1 · Lo que se queda

Antes de tener la recta, tu error era el de quien contesta la media: la **desviación** de *y*. Con la recta baja. ¿Cuánto?

Ya puedes saberlo. Has encontrado dónde está el fondo del cuenco. ¿Y a **qué altura** está? Mete *a = B/A* en el castigo, simplifica, y queda *C − B²/A*. Con tus números:

```text
   53,56  −  (28,95 × 28,95) / 17,51   =   53,56 − 47,87   =   5,69
   la raíz de 5,69                     =   2,39 píxeles
```

El 2,4 de ayer. Escrito con la correlación, queda más limpio:

$$\text{error con la recta} = \text{desviación de } y \cdot \sqrt{1 - r^2}$$

Piensa en lo que dice. La correlación te cuenta **de antemano** lo buena que será la mejor recta. Antes de ajustar nada.

*(El «Tu turno 4» escribe esa fórmula. La celda la comprueba con los cuatro motores del índice, calculado contra medido.)*

### 6.2 · Una correlación de 0,6

![El porcentaje de error que queda según la correlación. Baja muy despacio al principio: con 0,3 queda el 95 por ciento, con 0,6 el 80, con 0,87 la mitad, y solo se desploma al final](imagenes/C3.2_lo_que_queda.png)

Mira la curva. No baja casi nada hasta el final. Con una correlación de **0,6**, que suena a mucho, la recta quita solo el **20 %** del error. Para quitar *la mitad* hace falta 0,87.

La próxima vez que el periódico diga «hay una correlación de 0,3 entre…», acuérdate: conociendo una cosa, tu error sobre la otra baja un 5 %.

A *r²* lo llaman **la parte explicada**. El motor de lado, con −0,95, explica el **89 %** de cómo se mueve la columna. El nudillo, con 0,58, solo **un tercio** de cómo se mueve la fila. El resto lo ponen los otros dos motores.

---

## Parte 7 · La vuelta a lo normal

### 7.1 · De dónde viene «regresión»

A ajustar una recta, los libros lo llaman **regresión lineal**. ¿Regresión? ¿A dónde? El nombre tiene historia. Hacia 1885, Francis Galton midió a padres e hijos. Los hijos de padres altísimos eran altos… pero **menos** que sus padres.

![Estaturas de padres e hijos. La mejor recta está más tumbada que la línea de los que miden igual que el padre](imagenes/C3.2_padres_e_hijos.png)

En los datos del cuaderno, los padres de más de 1,85 miden de media 187,5. Sus hijos, 180,1. Galton lo llamó «regresión a la mediocridad», y pensó que era una ley de la herencia. ¿Nos vamos haciendo todos medianos?

He hecho la cuenta al revés. Los **hijos** de más de 1,85 miden de media 187,9. ¿Y sus padres? **180,5.**

¡También más bajitos! Y un padre no puede heredar de su hijo. No es la herencia. No es el tiempo. Es que la correlación no es 1. Quien llega a un extremo llega, casi siempre, con un poco de mérito y otro poco de **suerte**. Y la suerte no viene de familia.

### 7.2 · Vuelve a medir al campeón

En un taller se ve así, y me ha pasado. Pruebas veinte ajustes de un robot. Te quedas con el mejor. Al día siguiente, el campeón va peor. Se revisan los cables, se le echa la culpa al turno de noche.

He hecho la prueba más cruel posible: **veinte ajustes exactamente iguales**. Los veinte valen 80, y lo único que cambia es la suerte de cada día, 4 puntos arriba o abajo. ¿Cuánto saca el campeón?

```text
   el día que ganó        87,5
   al día siguiente       80,0
```

Siete puntos y medio de campeón, y eran todos el mismo. No se ha estropeado nada. Es que lo elegiste *por* tener suerte. **Vuelve a medir siempre al ganador**, y fíate solo de la segunda.

---

## Parte 8 · Un solo recuerdo falso

### 8.1 · El que levanta el balancín

El ojo confunde, una vez, la yema con otra cosa roja que pasaba por allí. **Un** recuerdo malo entre treinta. ¿Qué le pasa a la recta?

![Treinta puntos que bajan suavemente y uno falso muy arriba a la derecha. La recta confiada, roja, sube hacia él. La desconfiada, verde, baja con los demás](imagenes/C3.2_un_recuerdo_falso.png)

La roja **sube**. El dedo va hacia un lado, y la mente dice que hacia el otro. Por uno. Se pasa de fallar 2,4 píxeles a fallar 9,4, que es peor que no saber nada.

Es el de los 110 000 euros otra vez, sentado en la punta del balancín. Ese punto falla él solo por 160 píxeles. Al cuadrado, castiga más que los otros veintinueve juntos: **nueve décimas partes** de todo el papel azul son suyas. Así que la recta se dedica a contentarlo a él.

A un dato así se le llama **atípico**. En inglés, *outlier*: el que duerme fuera.

### 8.2 · Desconfiar

Hay una defensa sencilla. Ajustar. Mirar quién falla **muchísimo más de lo normal**. Quitarlo. Ajustar otra vez.

*(El «Tu turno 5» escribe la condición de los que se quedan: los que fallan menos que `veces` por la **mediana** de los fallos.)*

¿Por qué la mediana, y no la media? Porque la media de los fallos también la ha arrastrado el gamberro. Sería dejar que el sospechoso fije el listón. La mediana ni se ha enterado de él.

La recta verde es la desconfiada. Ha tirado un recuerdo, solo uno, y ha vuelto a su sitio.

### 8.3 · Con cuidado

Quitar los datos que no te gustan es también la manera más fácil del mundo de **hacer trampa**. Así que hay reglas, y son de las que no se negocian. Decide el criterio **antes** de mirar. Aplícaselo a todos. Di siempre cuántos has quitado. Y mira **qué eran**.

Porque a veces el dato raro es el único que está diciendo la verdad. Aquel cura de Palermo tenía miles de puntos en sus mapas que no se movían. Y uno que sí.

---

## Parte 9 · Los tropiezos de siempre

| El tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Cambiar *x* por *y* | Sale **otra** recta | Pon en *y* lo que quieres predecir |
| Usar la recta fuera de los datos | Predice columnas negativas | Vale donde hay recuerdos |
| Fiarse del error de entrenar | Con dos puntos, siempre sale cero | Casos nuevos |
| «Tiene r = 0,6, casi lo explica» | Quita el 20 % del error | La curva de la Parte 6 |
| No dibujar | Una U, un dato loco o dos grupos distintos pueden dar la misma recta | Dibuja la nube **y** los fallos |

El primero sorprende a todo el mundo, y lo he medido. Con el nudillo y la fila de la yema. Pregunta cuánto baja la fila por cada grado: **1,04**. Ahora ajusta la recta al revés, los grados según la fila, y dale la vuelta a mano: **3,09**. ¿Cuál es la buena? Las dos. Contestan preguntas distintas. Una dice «si sé los grados, ¿qué fila espero?». La otra, «si sé la fila, ¿qué grados espero?». Solo coinciden si la correlación es 1. Es Galton: cada una se tumba hacia su propia media.

---

## Parte 10 · Lo que está simplificado

- **El motivo de fondo para el cuadrado.** Si el ruido tiene forma de campana, la recta de mínimos cuadrados es, además, la **más probable** de todas. Es lo que demostró Gauss, y une este cuaderno con C2.5.
- **Solo hay error en *y*.** Hemos supuesto que la orden se conoce perfectamente. Si *x* también baila, la recta sale más tumbada de lo que debe. Le he puesto a la orden 2 grados de ruido, y la pendiente se ha quedado en −1,33 en vez de −1,65.
- **Gauss y Ceres.** No era una recta, era una órbita, y en 1801 usó varias técnicas. El método lo publicó antes un francés, Legendre, en 1805. Gauss dijo que él lo usaba desde hacía diez años. Se llevaron fatal el resto de su vida.

---

## Parte 11 · Por dentro: el código

De consulta. Los bloques anteriores son los de P3.2.

| Orden | Qué hace |
|---|---|
| `curva_de_notas(…)` | Prueba 2 001 resúmenes posibles, pone nota a cada uno y señala el mejor |
| `dibujar_cuadrados(…)` | Pinta en cada punto un cuadrado cuyo lado es el fallo |
| `padres_e_hijos(…)`, `sensor_de_un_taller(…)` | Inventan datos, con su ruido |

| En las celdas | Qué es |
|---|---|
| `np.polyfit(x, y, 1)` | La mejor recta, hecha por NumPy: devuelve *a* y *b*. El 1 quiere decir «recta» |
| `(*buena, "la mejor")` | El asterisco abre `buena` en sus dos números |
| `np.median` | El del medio, una vez puestos en fila |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Mínimos cuadrados | Los mandos que gastan menos papel azul |
| Mediana | El del medio, cuando los pones en fila |
| Parábola | La curva con forma de cuenco que dibuja algo al cuadrado |
| Parte explicada, *r²* | Cuánto de lo que cambia *y* se sabe conociendo *x* |
| Regresión | El nombre antiguo, y el oficial, de ajustar una fórmula a unos datos |
| Atípico, *outlier* | Un dato que no se parece a los demás |
| Calibrar | Averiguar la fórmula que pasa de lo que marca un sensor a lo que vale |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y el papel azul | Recuadro y Parte 1 |
| 3. Dos maneras de castigar | Parte 2 |
| 4. De dónde salen las fórmulas | Partes 3, 4 y 5 |
| 5. ¿Cuánto explica la recta? | Partes 6 y 7 |
| 6. Un solo recuerdo falso | Parte 8 |
| 7 y 8. Errores típicos y simplificado | Partes 9 y 10 |
| 9 y 10. Por dentro y palabras | Partes 11 y 12 |

Una hora y tres cuartos. El final del apartado 4 es buen sitio para partirlo.

La imagen para llevarte: la última noche de 1801. Un telescopio apuntando a un trozo de cielo vacío, donde un chaval ha dicho que habría algo. Y lo hay.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La fórmula de hoy solo sirve para rectas. Una red no tiene fórmula. Tiene un paisaje de miles de mandos, y hay que bajarlo **de noche**, sin ver nada, tocando el suelo con el pie. Es P3.3, y es el corazón de toda la inteligencia artificial. Si la Parte 3 se te ha hecho cuesta arriba, haz una cosa: coge tres puntos cualesquiera, los que quieras, y calcula A, B y *a* a mano. Con tres puntos se tarda cinco minutos, y no se olvida.
