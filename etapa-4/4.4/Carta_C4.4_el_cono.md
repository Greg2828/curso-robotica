# Carta del cuaderno C4.4

## El montón de arena

*Para leer antes de abrir `C4.4_el_cono.ipynb`. Va después de la carta de P4.4.*

---

Querido nieto:

Cuando arreglaron la iglesia del pueblo, un camión descargaba arena en la plaza cada mañana. Para nosotros aquello era mejor que el mar.

Nuestra ambición era hacer un monte **alto y puntiagudo**, como los de los dibujos. Echábamos paladas en la punta. Y no había manera. La arena bajaba rodando, y el montón se hacía más grande, sí, pero la cuesta quedaba igual. Echabas un cubo: la misma cuesta. Echaba el camión tres toneladas: la misma cuesta.

El albañil nos miraba y se reía. «Eso no lo decidís vosotros», nos dijo. «Eso lo decide la arena.»

Toda una vida después sigo pensando que es una de las frases más exactas que he oído sobre física. La cuesta de un montón de arena es **un ángulo que está escrito dentro de la arena**. Y es el mismo ángulo al que se le escapó la lámina a nuestra mano en P4.4.

Hoy vas a predecir ese ángulo. Y al darle la vuelta al montón, verás el dibujo que tiene en la cabeza un ingeniero cuando mira unos dedos.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De P4.4:** el coeficiente de rozamiento, μ: cuántos newtons de tirón aguanta por cada newton que aprietas. Y el ángulo de resbalón.
>
> **De C4.1:** en una rampa, el peso hace dos trabajos. Aprieta el peso por el coseno. Arrastra el peso por el seno.
>
> **De C1.3:** si las fuerzas no se compensan, la cosa se acelera: fuerza entre masa.

---

## Parte 1 · La rampa

### 1.1 · Un libro en una bandeja

Pon un libro en una bandeja y ve inclinándola, despacio. Aguanta. Aguanta. Aguanta… y se va.

¿Por qué justo ahí? Porque el peso hace dos trabajos a la vez, y según inclinas, el reparto cambia. Con la bandeja plana, todo el peso **aprieta** y nada **arrastra**. Al inclinar, aprieta cada vez menos y arrastra cada vez más. Hay un momento en que lo que arrastra alcanza a lo que el contacto aguanta. Y lo que aguanta, por P4.4, es μ por lo que aprieta.

$$\text{peso}\cdot\sin\theta \;=\; \mu \cdot \text{peso}\cdot\cos\theta$$

Se lee: *lo que arrastra es igual a mu veces lo que aprieta*. (θ es otra letra griega. Se lee *theta*. Aquí es el ángulo, y ya está.)

### 1.2 · Mira cómo se va el peso

El `peso` está a los dos lados. Multiplicando a los dos. Así que se puede quitar, como cuando en una balanza quitas lo mismo de cada plato:

```text
     peso · seno      =   μ · peso · coseno
     fuera el peso            seno   =   μ · coseno
     entre el coseno          seno / coseno   =   μ
```

Párate en la segunda línea, porque ahí está el albañil. **El peso ha desaparecido.** Un camión y una caja de cerillas, si son del mismo material, resbalan en la misma cuesta. Más peso arrastra más, claro. Pero también aprieta más. Empatan siempre.

A *seno entre coseno* se le llama **tangente**. Es cuánto sube una cuesta por cada metro que avanza. La señal del 12 % de la carretera es una tangente: 0,12. Así que lo que ha salido es:

$$\tan\theta = \mu$$

Y para despejar el ángulo, la marcha atrás de la tangente: el arco tangente.

| μ | Resbala a | Se parece a |
|---|---|---|
| 0,12 | 7 grados | el hielo de P4.4 |
| 0,35 | 19 | la madera |
| 0,55 | 29 | el cartón |
| 0,65 | 33 | la arena seca de la plaza, más o menos |
| 1 | 45 | la goma |

*(El «Tu turno 1» es esa cuenta: el arco tangente de μ, y pasarlo a grados. Con μ = 1 tiene que dar 45.)*

Con esto se entiende P4.4 de golpe. La tabla de la teoría del hito, aquellos 40,2 y 7,6, era esta línea.

### 1.3 · Que lo diga la rampa

El cuaderno no se fía. Pone un cubo en una rampa y la va subiendo de medio en medio grado:

![Cuatro fotos de un cubo rojo en una rampa. Con mu 0,2 se va con la rampa casi plana. Con 0,5, mucho más inclinada. Con diez veces más peso y con un cubo la mitad de ancho, exactamente a la misma inclinación](imagenes/C4.4_la_rampa.png)

| | Se va a | La cuenta dice |
|---|---|---|
| μ = 0,2 | 11,5 grados | 11,3 |
| μ = 0,5 | 27,0 | 26,6 |
| μ = 0,5, y **diez veces más peso** | 27,0 | 26,6 |
| μ = 0,5, y **la cuarta parte de suelo tocando** | 27,0 | 26,6 |

(Se pasa un pelín porque sube a saltos de medio grado. A 11 aguanta, a 11,5 ya no.)

Las dos últimas filas son las que valen. El peso no cambia nada. Y el **tamaño** de lo que toca, tampoco. A mí la segunda me costó más de creer que la primera.

---

## Parte 2 · El cono

### 2.1 · Dale la vuelta al montón

Ahora olvida la rampa. Piensa en un contacto cualquiera: una yema contra un vaso.

La fuerza puede venir recta. O tumbada hacia delante, o hacia atrás, o hacia un lado. Hacia donde sea, aguanta hasta **el mismo ángulo**, porque al material le da igual la dirección. Dibuja todas las flechas que aguanta, una por una, saliendo del punto de contacto. ¿Qué forma tienen, todas juntas?

```text
        \      n      /
         \     ▲     /        dentro del cono: agarra
          \    │    /
    ·      \   │   /     ·    fuera del cono: resbala
            \  │  /
             \ │ /  ) ángulo de resbalón
    ══════════\│/══════════   superficie
```

Un **cono** de helado, con la punta en el contacto. Es el montón de arena, boca abajo. (La `n` es la *normal*: la flecha que sale recta de la superficie.)

![Tres conos vistos de perfil, con la misma flecha blanca algo tumbada. En el hielo, una aguja, la flecha cae fuera. En el cartón y en la goma, cae dentro](imagenes/C4.4_tres_conos.png)

La flecha blanca es la misma en los tres dibujos. Una fuerza un poco tumbada, unos 20 grados. Con el hielo, se escapa. Con el cartón, bien. Con la goma, sobrada. El del hielo es una aguja, y el de la goma, un embudo.

### 2.2 · Dentro o fuera, con números

La pregunta que se hará la mano mil veces de aquí en adelante es esta: *¿esta flecha cae dentro?* Se contesta en tres pasos.

1. **N**, la parte de frente. Es la sombra de la fuerza sobre la normal: `fuerza @ n`.
2. **T**, la parte de lado. Es lo que queda si le quitas la de frente. Su largo.
3. ¿Es T menor o igual que μ·N?

Con una superficie plana, `n` apuntando hacia arriba y μ = 0,5:

| Fuerza | N | T | μ·N | ¿Dentro? |
|---|---|---|---|---|
| (0,4, 0, 1) | 1 | 0,4 | 0,5 | **Sí** |
| (0,4, 0,4, 1) | 1 | 0,57 | 0,5 | No |
| (0, 0, −1) | −1 | 0 | −0,5 | No |

La segunda es la bonita. Por cada lado va igual que la primera, 0,4 y 0,4. Pero las dos **a la vez** son Pitágoras: la raíz de 0,16 + 0,16. Por eso es un cono redondo, y no una pirámide.

La tercera tira **hacia fuera**. No hay nada de lado. Pero un dedo no sabe tirar: solo sabe empujar. Y la misma cuenta lo dice sola, porque 0 no es menor que −0,5. Sin poner una regla aparte.

*(El «Tu turno 2» es el tercer paso. `N` y `T` ya te los dan. Escríbelo dentro de un `bool(...)`, como otras veces.)*

El cuaderno tira cuatro mil flechas al azar, tumbadas de cualquier manera. El hielo aguanta el **4 %**. El cartón, el **18**. La goma, el **33**.

### 2.3 · Una fuerza que se adapta

Hay un error que comete todo el mundo, y que los libros ayudan a cometer: pensar que «el rozamiento **vale** μN». No. Eso es el **tope**.

Un cubo de medio kilo en una mesa, con μ = 0,5. Pesa 4,9 newtons, así que el tope es 2,45. Empújalo de lado:

| Empujas con | El rozamiento responde con | El cubo |
|---|---|---|
| 0 | **0** | quieto |
| 1 | **1** | quieto |
| 2 | **2** | quieto |
| 3 | 2,45, y no da más | se va |

Si el rozamiento valiera siempre 2,45, un cubo quieto en una mesa saldría disparado él solo. No es una fuerza. Es una **respuesta**. Como la mesa de C1.3, que empuja hacia arriba justo lo que haga falta.

> **El rozamiento es una fuerza que se adapta, hasta un tope. Y el tope lo pones tú, apretando.**

Dentro del cono, todo es gratis: el contacto se encarga solo. Lo que hay que evitar es salirse.

---

## Parte 3 · Un respiro

> **Buen sitio para parar.** El ángulo sale de una cuenta en la que el peso se va. Todas las fuerzas que aguanta un contacto forman un cono, tan abierto como μ. Y el rozamiento no es una fuerza fija: contesta lo que haga falta, hasta un tope.
>
> Con esto, ahora sí, vamos a coger un vaso.

---

## Parte 4 · Uno no puede, dos sí

### 4.1 · El vaso y el dedo

Intenta levantar un vaso con **un** dedo, empujándolo de lado. No hay manera: lo empujas, y se va. Rozamiento tendrías de sobra, si apretaras. Pero no puedes apretar, porque no hay nadie al otro lado.

Pon otro dedo enfrente. Los dos empujones van uno contra otro y **se anulan**. ¿Y qué queda? Los dos rozamientos, hacia arriba:

```text
      ↑ μN            ↑ μN          hacia arriba:  2 μ N
   ──►│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│◄──          hacia abajo:   el peso
    N │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│ N
              │
              ▼ peso
```

Fíjate en lo raro que es. Ningún dedo está empujando hacia arriba. Los dos aprietan **de lado**. Y el vaso sube. Lo que lo sostiene es el rozamiento, que ha contestado.

### 4.2 · Cuánto, como poco

Para que no caiga, lo de arriba tiene que llegar a lo de abajo: `2 × μ × N = peso`. Despeja N. Un cubo que pesa 6 newtons, con μ = 0,5: hacen falta 6 / (2 × 0,5) = **6** por dedo.

*(El «Tu turno 3» es ese despeje. Paréntesis alrededor de lo de abajo, que el 2 y el μ dividen **los dos**.)*

La pinza del cuaderno coge un cubo de 300 gramos, o 2,94 newtons:

| | Hacen falta | Con un 15 % menos | Con un 15 % más |
|---|---|---|---|
| μ = 0,3 | 4,91 N por dedo | se cae | lo sujeta |
| μ = 0,8 | 1,84 | se cae | lo sujeta |

Clavado por arriba y por abajo. Y mira lo caro que sale: con 0,3, cada dedo tiene que apretar **más de lo que pesa la cosa**. Los dos juntos, más del triple. Por eso los robots llevan goma en las yemas. Y por eso tú tienes huellas dactilares, y un poquito de sudor.

### 4.3 · La regla de oro

Del cono sale una regla que vale por media etapa 6. Traza una línea entre los dos puntos donde aprietan los dedos. Si esa línea **cae dentro de los dos conos**, el agarre es bueno, y cuanto más aprietes, más aguanta. Si se sale de uno, da igual lo que aprietes: se escapa, como la pastilla de jabón en la ducha. (Se llama agarre **antipodal**, de antípodas: enfrente justo.)

El cuaderno lo dice y sigue. Yo he querido verlo. He puesto los dedos **a distinta altura**, para que la línea quede torcida:

![Cuatro fotos de un cubo rojo entre una bola azul y una verde. Con los dedos enfrentados, recto. Con los dedos torcidos y mucho rozamiento, recto también. Con los mismos dedos y poco rozamiento, el cubo ha girado. Con los dedos muy torcidos, ha girado mucho](imagenes/C4.4_dedos_que_no_se_miran.png)

| La línea va torcida | El cono mide | El cubo |
|---|---|---|
| 22 grados | 27 (μ = 0,5) | ni se inmuta: gira 2 |
| 22 | **11** (μ = 0,2) | **gira 17** |
| 39 | 11 | gira 28 |
| 39, apretando con 300 newtons | 11 | sale **disparado** |

Las dos primeras filas son los mismos dedos, en el mismo sitio, con la misma fuerza. En la primera, la línea cabe en el cono. En la segunda, no. ¿Y qué hace el cubo? **Se gira él, hasta que cabe.** Ha buscado solo una postura en la que la línea caiga dentro.

A veces eso te salva. Otras veces era un vaso lleno. Y si aprietas de más, creyendo que lo arreglas, sale volando. Apretar no arregla un agarre malo. Lo empeora.

---

## Parte 5 · Y cuando ya resbala

El rozamiento no se marcha al resbalar. Sigue frenando, con su tope. Lo que **sobra** es lo que acelera la cosa:

```text
     lo que arrastra            9,81 × seno
     lo que frena           μ × 9,81 × coseno
     lo que sobra               la resta
```

(¿Dónde está la masa? Se ha ido otra vez. Fuerza entre masa, y la masa estaba en todos los trozos.)

A mano, 30 grados y μ = 0,2: el seno es 0,5 y el coseno, 0,866. Arrastra 4,91. Frena 0,2 × 9,81 × 0,866 = 1,70. Sobra **3,21** metros por segundo, cada segundo.

*(El «Tu turno 4» es esa resta. La prueba es bonita: a 90 grados y con cualquier μ tiene que salir 9,81. Una rampa a 90 grados es una pared, el cubo no la aprieta, y cae a plomo.)*

| Rampa | μ | Acelera | En 0,3 s baja | En el simulador |
|---|---|---|---|---|
| 20 grados | 0,2 | 1,51 | 15,9 cm | 15,8 |
| 30 | 0,2 | 3,21 | 33,7 | 33,6 |
| 30 | 0,4 | 1,51 | 15,8 | 15,8 |

(No sale de parado. Se empieza a contar cuando ya lleva dos décimas bajando, y por eso la cuenta del cuaderno lleva un trozo más: lo que ya corría.)

Mira la primera y la última. Una cuesta suave que resbala, y una cuesta fuerte que agarra. El cubo no nota la diferencia. Viendo solo cómo baja, **tú tampoco sabrías en cuál estás**. Es la caída libre de C1.1, rebajada de dos maneras.

---

## Parte 6 · Tres cosas que parecen mentira

**1. El peso no cambia el ángulo.** Ya lo sabes. Arrastra más, y aprieta más.

**2. El tamaño de lo que toca, tampoco.** Un ladrillo resbala igual tumbado que de pie. De pie toca menos, pero lo poco que toca está más apretado. (Con goma blanda no se cumple del todo, porque se mete en los huecos del suelo. Por eso los coches de carreras llevan ruedas anchas.)

**3. Cuesta más empezar que seguir.** El armario que no se mueve, no se mueve, y cuando arranca va mejor. En el mundo real hay **dos** rozamientos: el de estar quieto, o *estático*, y el de moverse, o *dinámico*, que es algo menor. De esa diferencia salen los chirridos, el arco del violín y muchos terremotos: dos trozos de corteza que se agarran cien años, y un día arrancan.

La tercera **no la vas a ver en MuJoCo**. Usa el mismo número para los dos. Apúntatelo para el día que pruebes la mano de verdad.

---

## Parte 7 · Lo que tiene que ver con la mano

- En P4.1 la bandeja del camarero iba a 2 grados. El rozamiento era 0,5. ¿Hasta cuánto podía inclinarla sin que se fuera el cubo? Ahora lo sabes sin probarlo: **26 grados y medio**.
- En P4.3 las yemas se tocaban de lado, y a veces se escurrían. La flecha caía fuera del cono.
- Una **cámara** no ve el rozamiento. Pero ve si algo es mate o brillante, de metal o de cartón. Y con experiencia se aprende a **adivinarlo**. Tú ves el suelo mojado y pisas distinto, antes de pisar. El ojo propone, y la yema comprueba.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| «El rozamiento vale μN» | Solo en el límite | Vale lo que haga falta, **hasta** μN |
| Apretar más porque pesa más, sin mirar el material | Con goma rompes, con hielo se cae | `peso / (2μ)` |
| Tomar μ por un ángulo | μ = 0,5 no son 0,5 grados. Son 26,6 | El ángulo es el arco tangente |
| Dos dedos que no están enfrentados | La cosa gira, o sale disparada | La línea entre ellos, dentro de los dos conos |

---

## Parte 9 · Lo que está simplificado

- **μ no es del material. Es de la pareja.** Goma con cristal es una cosa. Goma con cristal mojado, otra. La arena de la plaza, después de llover, sí que hacía castillos.
- **La regla del cono** es de un francés, Coulomb, y tiene más de doscientos años. Es una buena aproximación con cosas duras y secas. Con goma, piel o líquidos, flojea.
- **Los dedos de verdad tocan en una mancha**, no en un punto. Y una mancha también se resiste a que la **giren**. Coge un lápiz con dos dedos por una punta: no se cae girando. Con dos puntos, se caería. En la etapa 6 lo echarás de menos.

---

## Parte 10 · Por dentro

De consulta. Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `abrir_rampa(grados, roce)` | Un mundo con la rampa y el cubo arriba |
| `angulo_de_la_rampa(roce)` | Va probando inclinaciones hasta que se va más de un centímetro |
| `pinza(aprieta, roce)` | Dos cápsulas que aprietan un cubo. Al principio lo sostiene alguien por debajo, y luego se quita |
| `cone="elliptic"` | Le pide a MuJoCo un cono redondo. Por defecto usa una pirámide, más rápida y menos exacta |
| `flechas[~bien]` | Las filas donde `bien` es **falso**. La `~` es «lo contrario» |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Tangente | El seno entre el coseno: cuánto sube una cuesta por cada metro que avanza |
| Cono de rozamiento | Todas las fuerzas que un contacto aguanta sin resbalar |
| Agarre antipodal | Dos dedos enfrentados, con la línea que los une dentro de los dos conos |
| Rozamiento estático y dinámico | El de estar quieto y el de moverse |

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y la rampa que se levanta | Recuadro y Parte 1 |
| 3. El cono | Partes 2 y 3 |
| 4. Uno no puede, dos sí | Parte 4 |
| 5. Y cuando ya resbala | Parte 5 |
| 6. Tres cosas que parecen mentira | Parte 6 |
| 7. Lo que tiene que ver con la mano | Parte 7 |
| 8. Errores típicos | Parte 8 |
| 9 a 11. Simplificaciones, por dentro y palabras | Partes 9, 10 y 11 |

Hora y media, y cuatro «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: tres críos echando paladas en la punta de un montón que no se deja, y un albañil que dice: «Eso lo decide la arena».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Ya sabes cuánto hay que apretar. Falta lo más tonto y lo más difícil: **apretar eso**, y no otra cosa. Los motores de nuestra mano obedecen ángulos, no fuerzas. Les dices «ponte en 30», y se ponen en 30 aunque haya un huevo en medio. En la carta de P4.5 les enseñamos modales. Si hoy algo se te atraganta, será el cono. Coge un cucurucho de helado vacío, ponlo de punta sobre la mesa, y mete dentro un lápiz con la punta en el fondo. Muévelo sin que toque el borde. Todo eso, agarra. En cuanto toca el borde, resbala. No hay más.
