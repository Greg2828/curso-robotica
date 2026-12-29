# Carta del cuaderno C5.3

## El vecino del rellano

*Para leer antes de abrir `C5.3_lo_que_hace_falta_saber.ipynb`. Va después de la carta de P5.3.*

---

Querido nieto:

Abro la puerta de casa y me encuentro al vecino del tercero parado en el rellano, con la llave en la mano. ¿Entra o sale?

Es importante. Si sale, hay que decir «adiós». Si entra, «hola». Me quedé un segundo dudando, y le dije «hola». Salía. Estuvo raro conmigo toda la semana.

Se lo conté a tu abuela. Me miró como se mira a un caso perdido. «¿Pero no viste que **no llevaba el pan**?» El vecino sale todas las mañanas a por el pan. Si lo lleva, vuelve. Si no lo lleva, se va. No hace falta haber estado espiando la escalera desde las ocho. Está todo ahí, en el rellano. Solo hay que saber **qué mirar**.

Yo había visto la llave. Tu abuela habría visto el pan.

En P5.3 metimos el mundo en seis números y dijimos: «con esto basta». Hoy vamos a ver si llevábamos el pan. También escribiremos un mundo que tiene **azar**, con una tabla. Y aclararemos qué es lo que de verdad se quiere que sea grande, que no es el premio de hoy.

La carta se lee en tres cuartos de hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P5.3:** estado, acción y recompensa. Los tres ingredientes.
>
> **De C0.3:** la línea de la nevera, `s(t+1) = f(s(t), a(t))`. Lo de después sale de lo de ahora, y de lo que haces.
>
> **De C5.1:** el valor esperado. Cada resultado por su probabilidad, y se suma todo.
>
> **De P3.6:** la arroba, `@`, que multiplica tablas.

---

## Parte 1 · ¿Basta con una foto?

### 1.1 · La bola del pasillo

![A la izquierda, una bola naranja en un pasillo, con dos flechas de puntos hacia los dos lados. A la derecha, la misma bola con su sombra de un instante antes, y una flecha firme hacia la derecha](imagenes/C5.3_una_foto_y_dos_fotos.png)

Te enseño una foto de una bola. ¿Dónde estará dentro de un segundo? No puedes saberlo. Puede ir a la derecha, a la izquierda, o estar quieta. La foto es la misma en los tres casos.

Te enseño **dos** fotos seguidas. Ya está. Va hacia allá.

Ahora dilo con cuidado, porque esto es todo el secreto. Un estado **basta** si, sabiéndolo, el pasado ya no te ayuda a adivinar el futuro. Y se puede **comprobar**. Intenta adivinar lo siguiente con el estado. Luego, con el estado **y** con lo de antes. Si mejoras, es que le faltaba algo.

### 1.2 · Una, dos, tres

El cuaderno hace justo eso con cuatrocientas bolas que ruedan y se van frenando. Para adivinar dónde estará cada una en el instante 6:

| Con qué | Se equivoca en |
|---|---|
| Una foto, la del 5 | 1,4 cm |
| Dos, la del 5 y la del 4 | **0,00** |
| Tres, la del 5, la del 4 y la del 3 | 0,00 |

*(El «Tu turno 1» son esas tres cuentas. `ajustar` recibe una **lista** de entradas y una salida. Con una foto, la lista tiene un elemento. Con dos, dos. Los corchetes hacen falta aunque solo haya uno.)*

De una a dos, el mundo. De dos a tres, **nada**. La tercera foto no aporta, porque ya estaba todo dicho. Así que el estado de esta bola son dos números: dónde está, y hacia dónde va.

A eso se le llama **propiedad de Markov**, por el matemático ruso Andréi Márkov. La estudió contando vocales y consonantes en un poema, que hay que tener humor. Dicha en una frase:

> **El futuro depende del presente, no de cómo se llegó a él.**

Suena a filosofía barata, y es una condición muy concreta. Ojo: no dice que el pasado no importe. Dice que, si has mirado bien el presente, el pasado **ya está dentro**. El vecino salió a las nueve, bajó, hizo cola. Todo eso ha pasado. Y todo eso está en el pan.

### 1.3 · Con un ojo que tiembla

La prueba del cuaderno es con fotos perfectas. ¿Y si el ojo se equivoca un poco? Le he puesto dos milímetros de temblor:

| Fotos | 1 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|
| Se equivoca en, cm | 1,47 | 0,44 | 0,31 | 0,25 | 0,19 |

Ahora la tercera **sí** ayuda. Y la cuarta. Y la sexta. ¿Ha cambiado la bola? No. Con el sitio y la velocidad de verdad, sigue bastando. Lo que pasa es que ya no los tienes. Tienes unas fotos borrosas, y necesitas varias para **adivinar** el presente. Cuidado con confundir esas dos cosas. Una es que al mundo le falte algo. Otra, que te falten las gafas.

### 1.4 · ¿Y nuestros seis números?

El cuaderno dice que al cubo de P5.3 le basta una foto, porque el rozamiento lo para en seco. Con una bola, en cambio, se habrían quedado cortos.

He hecho la prueba. Treinta mil pasos de la mesa, y una red que intenta adivinar cuánto se moverá el cubo:

| La red sabe… | Se equivoca en |
|---|---|
| El estado y la acción | 1,71 mm |
| Lo mismo, **más lo de antes** | 1,65 |
| El estado **sin la yema** | 2,92 |

De la primera a la segunda, casi nada: un 3 %. El pasado apenas añade. **Llevábamos el pan.** Y mira la tercera: si le quitas uno de los sitios, se nota muchísimo. Eso es lo que pasa cuando falta algo de verdad.

(¿Y ese 1,7 que queda? Una parte es la yema, que tiembla medio milímetro. Eso no lo sabe nadie de antemano. Un estado puede ser perfecto y el futuro seguir teniendo suerte.)

> **Si tu robot hace cosas raras y no aprende, pregúntate primero si con lo que ve *se puede* decidir bien.** Nadie juega bien al tenis viendo fotos sueltas.

---

## Parte 2 · Un mundo con azar, en una tabla

### 2.1 · Un robot que patina

Un pasillo de cinco casillas. A un robot le patinan las ruedas. Le dices «a la derecha», y 8 de cada 10 veces avanza una casilla. Las otras 2 se queda donde estaba. En la última hay pared.

¿Cómo se escribe un mundo así, que no siempre obedece? Con una tabla. Cada **fila** es la casilla de ahora. Cada **columna**, la siguiente. Y dentro, la probabilidad:

```text
              a la 1   a la 2   a la 3   a la 4   a la 5        suma
     de la 1    0,2      0,8      0        0        0             1
     de la 2    0        0,2      0,8      0        0             1
     de la 3    0        0        0,2      0,8      0             1
     de la 4    0        0        0        0,2      0,8           1
     de la 5    0        0        0        0        1             1
```

Se lee por filas. *«Si estoy en la 2, me quedo con 0,2, y paso a la 3 con 0,8.»* Y cada fila suma 1, siempre, porque **algo** tiene que pasar.

*(El «Tu turno 2» es rellenar esas dos diagonales. `tabla[i, i]` es quedarse. `tabla[i, i + 1]`, avanzar.)*

Fíjate en lo que tienes delante. Esa tabla **es el mundo**. Es la `f` de la nevera, la de `s(t+1) = f(s, a)`, con el azar dentro. Habría una como esta por cada cosa que el robot pudiera hacer.

### 2.2 · ¿Dónde estaré?

Empiezo en la casilla 1, y le digo «a la derecha» cuatro veces. ¿Dónde estará?

En ningún sitio seguro. Lo que hay es un **reparto**. Al principio, `[1, 0, 0, 0, 0]`: seguro que en la primera. Y cada orden lo reparte según la tabla.

Un paso a mano, con dos casillas nada más. Estoy a medias: mitad de probabilidades en cada una.

```text
     en la 1 había 0,5.    Se queda 0,2 de eso       0,1
                           pasa a la 2, 0,8 de eso   0,4
     en la 2 había 0,5.    Se queda todo             0,5
     ahora:                en la 1,  0,1       en la 2,  0,4 + 0,5  =  0,9
```

*(El «Tu turno 3» es hacer eso con una arroba: el reparto por la tabla. Es la multiplicación de P3.6. Cada casilla nueva junta lo que le llega de todas las viejas.)*

![Una tabla de nueve filas. En la primera, todo está en la casilla 1. Fila a fila, el color se va corriendo hacia la derecha, hasta que casi todo está en la casilla 5](imagenes/C5.3_el_reparto.png)

Mira cómo se corre la mancha. Y mira la fila del **4**. Cuatro órdenes, para avanzar cuatro casillas. ¿Cuántas veces ha llegado? **41 de cada 100.** Es 0,8 por 0,8 por 0,8 por 0,8.

El cuaderno lo prueba de verdad, cinco mil veces, y sale lo mismo.

Un plan de cuatro pasos, hecho de antemano, con unas ruedas que fallan *solo* una de cada cinco veces, falla más de las que acierta. Por eso en P5.3 la lista de memoria sacaba 30. Y por eso no se conduce mirando el mapa. Se conduce mirando la carretera.

---

## Parte 3 · Un respiro

> **Buen sitio para parar.** Un estado basta si el pasado no añade nada, y eso se puede comprobar. El azar cabe en una tabla, y cada fila suma 1. Y un plan hecho de antemano se deshace enseguida.
>
> Queda lo más importante: qué es lo que se quiere.

---

## Parte 4 · Lo que se quiere que sea grande

### 4.1 · Un nombre que asusta

Estados. Acciones. Una tabla de saltos para cada acción. Una recompensa. A todo eso junto se le llama **proceso de decisión de Markov**. En inglés, por las siglas, MDP.

El nombre da ganas de salir corriendo. Es la mesa de cristal. Es la era de mi padre. Es el parchís.

### 4.2 · Pan para hoy

¿Y qué quiere quien aprende? Aquí se equivoca casi todo el mundo. No quiere la recompensa de **este** paso. Quiere la **suma** de todas las del intento. Se la llama **retorno**:

$$G = r_1 + r_2 + r_3 + \dots + r_T$$

Parece lo mismo. Mira estos dos planes, en la mesa:

| Paso | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **Suma** |
|---|---|---|---|---|---|---|---|---|---|
| **Empujar ya**, torcido, y se le va | 0,4 | 0,3 | 0,1 | −0,2 | −0,4 | −0,4 | 0 | 0 | **−0,2** |
| **Dar un rodeo**, y colocarse | 0 | 0 | 0 | 0,4 | 0,4 | 0,4 | 0,3 | 0 | **1,5** |

![Dos líneas de lo ganado hasta cada paso. La roja, empujar ya, sube enseguida, y luego cae por debajo de cero. La verde, dar un rodeo, se queda en cero tres pasos, y luego sube hasta 1,5](imagenes/C5.3_pan_para_hoy.png)

*(El «Tu turno 4» es una suma. El trabajo está en mirar la gráfica.)*

Tápala con la mano a partir del paso 4. ¿Quién va ganando? El rojo, de calle. El verde lleva tres pasos sin ganar un céntimo. Si preguntas ahí, el del rodeo es un vago.

Quita la mano.

> **Todo el aprendizaje por refuerzo gira en torno a esto: aguantar unos ceros hoy por lo que vendrá mañana.**

Lo decía mi abuela, sin fórmulas: *pan para hoy, y hambre para mañana*.

### 4.3 · La pregunta que falta

Vale. Pero ponte en el paso 2 del verde. Has ganado cero. En el 3 vas a ganar cero. ¿Cómo sabes que ese cero va por **buen** camino? Hay ceros de los que se está colocando, y ceros de los que se ha perdido. Desde fuera son iguales.

Todavía no lo sabemos. Es la pregunta del 5.4. Y la respuesta es de las ideas más bonitas del curso.

---

## Parte 5 · Y la cámara, ¿qué pinta aquí?

Hay dos cosas que hasta ahora hemos mezclado, y en los libros van separadas:

- El **estado** es cómo está el mundo **de verdad**.
- La **observación** es lo que tú **alcanzas a ver**.

El vecino salía. Eso era el estado. Yo vi una llave. Eso era mi observación.

Con el simulador, coinciden. Con un ojo, casi nunca. Una foto no dice la velocidad. No dice lo que pesa el cubo. Y de lo que queda tapado, no dice nada. Cuando la observación no llega, hay tres remedios, y los verás los tres:

| Remedio | Ejemplo | Dónde |
|---|---|---|
| Mirar varias fotos seguidas | La bola de hoy | Etapa 6 |
| Añadir otro sentido | Los motores dicen dónde está la yema, aunque no se vea | P5.3, etapa 7 |
| Tener memoria | Recordar dónde estaba el cubo antes de taparlo | Etapa 8 |

---

## Parte 6 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Meter en el estado todo lo que se pueda | Más números, más difícil de aprender | Solo lo que cambia la decisión |
| Olvidar algo que sí la cambia | Situaciones distintas que parecen iguales. Hace lo mismo en las dos | Buscar qué añade el pasado |
| Mirar la recompensa del paso | Nunca dará un rodeo | Mirar la suma |
| Filas de la tabla que no suman 1 | Probabilidad que se pierde, o que sale de la nada | Sumar cada fila |

---

## Parte 7 · Lo que está simplificado

- **La prueba de las fotos usa rectas.** Si la relación fuera curva, una recta podría no ver que falta algo. Con una red se ve mejor, y por eso la usé para el cubo.
- **El temblor de la mesa** es azar que no se puede predecir, y no pasa nada. Un estado basta aunque el futuro tenga suerte. Lo que no puede haber es *información* útil en el pasado que falte en el presente.
- **La tabla de saltos de la mesa de cristal** no se puede escribir. Tendría infinitas filas, porque el cubo puede estar en cualquier milímetro. En el 5.4 la haremos de casillas, para que quepa.

---

## Parte 8 · Por dentro

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `rodar()` | 400 bolas con velocidades distintas, que pierden un 5 % en cada paso |
| `ajustar(entradas, salida)` | Mínimos cuadrados con la mitad de los datos, y el error, con la otra mitad |
| `np.column_stack([...])` | Pone varias listas una al lado de otra, como columnas |
| `AZAR.choice(5, p=fila)` | Elige una casilla del 0 al 4, cada una con su probabilidad |

---

## Parte 9 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Propiedad de Markov | Que el presente baste: el pasado no añade nada |
| Tabla de saltos | La probabilidad de ir de cada estado a cada otro. En los libros, *matriz de transición* |
| Proceso de decisión de Markov (MDP) | Estados, acciones, saltos y recompensas |
| Retorno | La suma de las recompensas de un intento |
| Observación | Lo que se ve del estado, que puede no ser todo |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y ¿basta con una foto? | Recuadro y Parte 1 |
| 3. Un mundo con azar, en una tabla | Partes 2 y 3 |
| 4. Lo que se quiere que sea grande | Parte 4 |
| 5. Y la cámara, ¿qué pinta aquí? | Parte 5 |
| 6. Errores típicos | Parte 6 |
| 7 a 9. Simplificaciones, por dentro y palabras | Partes 7, 8 y 9 |

Hora y cuarto, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un vecino en un rellano, una llave en la mano, y ningún pan.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** ¿Cómo se sabe si un sitio es bueno, cuando el premio todavía no se ve? En la carta de P5.4 la mesa se vuelve de casillas, y cada casilla tendrá un número. Nadie se los dirá. Los descubrirá ella, y le irán llegando **hacia atrás**, desde la meta, como un chisme por una calle. Si hoy algo se te atraganta, será la arroba del reparto. Hazlo con garbanzos. Pon diez en la primera casilla de un papel. En cada orden, de cada montón, deja dos de cada diez y pasa los otros a la siguiente. A la cuarta ronda, cuenta los de la última.
