# Carta del cuaderno C10.1

## El puñado de mi madre

*Para leer antes de abrir `C10.1_tu_mano_no_es_la_suya.ipynb`. Va después de la carta de P10.1.*

---

Querido nieto:

Mi madre hacía unas rosquillas que venía gente de otros pueblos a probarlas. No tenía receta. Si le preguntabas, te decía:

—Tres puñados de harina, un pellizco de sal, y el aceite que pida.

Cuando se fue haciendo mayor, me empeñé en aprender. Me puse a su lado, y copié cada gesto. Metí la mano en el saco como ella. Cerré los dedos como ella. La saqué como ella. Tres veces.

Salieron **piedras**.

—¡Pero si lo he hecho igual! —protesté.

Mi madre me cogió la mano. Puso la suya encima. La suya le llegaba a la mitad de mis dedos.

—Mira qué manaza —me dijo—. Tú coges el doble que yo.

Había copiado el **gesto**. Y lo que había que copiar era la **harina**.

De eso va hoy. Tu mano y la de tu robot no se parecen. Cuando le enseñes algo, ¿qué tiene que copiar?

La carta se lee en tres cuartos de hora. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C3.6:** el producto escalar de dos flechas, dividido entre los dos largos, es el coseno del ángulo que forman.
>
> **De P8.1:** para poner la mano en un sitio, el robot mira cuánto falta, prueba qué cambia cada motor, y da el paso que más arregla.
>
> **De P10.1:** la persona enseña por dónde y cuándo. Lo demás lo pone la máquina.

---

## Parte 1 · El muro

En P10.1 enseñaste con un ratón. Pero lo natural es enseñar con la mano. Te pones delante de una cámara, coges una moneda, y que él haga lo mismo.

> **¿Qué es «hacer lo mismo» con un cuerpo distinto?**

A pasar un gesto de un cuerpo a otro se le llama **reapuntar**. Está dentro de casi todos los robots con dedos que hoy aprenden de personas.

---

## Parte 2 · Las dos manos, frente a frente

El cuaderno hace una mano humana de palitos, con medidas de adulto. Le falta el meñique, porque la LEAP no tiene. Y las compara:

| | Persona | LEAP | Veces más |
|---|---|---|---|
| Largo del índice | 94 mm | 126 mm | **1,34** |
| Largo del pulgar | 110 | 117 | 1,06 |
| Entre dos nudillos | 22 | 45 | **2,06** |

Su índice es un tercio más largo que el tuyo. Su pulgar, casi igual. Y sus nudillos están al **doble** de distancia.

No es una mano humana grande. Es **otra** mano. No hay ninguna escala que arregle las tres cosas a la vez.

---

## Parte 3 · Primera idea: copiar los ángulos

Es lo primero que se le ocurre a cualquiera. Tu índice tiene tres bisagras. El suyo, también. Si doblas la tuya 40 grados, que él doble la suya 40.

La cámara ve puntos: nudillos y yemas. Entre dos puntos seguidos hay un hueso, que es una flecha. Y el ángulo de una bisagra es el que hay entre el hueso de antes y el de después. Una flecha (45, 0, 0) y otra (0, 0, 26). El producto escalar es 45 · 0 + 0 · 0 + 0 · 26 = 0. El coseno es 0. El ángulo, **90** grados. La bisagra, doblada en escuadra.

*(El «Tu turno 1»: `antes @ despues / (np.linalg.norm(antes) * np.linalg.norm(despues))`.)*

![Nueve fotos en tres filas. Arriba, la mano de la persona con los dedos juntos, a 30 y a 60 milímetros. En medio, la del robot copiando ángulos: el gesto se parece, pero las yemas quedan separadas. Abajo, copiando huecos: las yemas se juntan cuando se juntan las de la persona](imagenes/C10.1_se_parece_mucho.png)

Mira la fila de en medio. El gesto **se parece muchísimo**. A simple vista dirías que está perfecto.

Y mira la primera foto de esa fila. La persona ha juntado los dedos para coger una moneda. Los de la LEAP están a **20 milímetros** uno de otro. La moneda se cae.

Los mismos ángulos, con huesos de otro largo, llevan las yemas a otro sitio. Son mis tres puñados.

---

## Parte 4 · Segunda idea: agrandar

Pues copiemos **dónde están las yemas**. Como sus dedos son más largos, primero agrandamos tu mano. ¿Cuánto? 126/94 = **1,34**.

*(El «Tu turno 2»: `del_robot / de_la_persona`.)*

Luego, la LEAP busca la postura que lleva sus yemas a esos sitios. Eso ya sabe hacerlo.

Mucho mejor. Cuando la persona junta los dedos, los de la LEAP se tocan. Hasta de más: se aplastan 6 milímetros.

Pero abre la mano 50 milímetros, como para coger una lata. La LEAP deja **59**. ¿Por qué?

Porque al agrandar la mano has agrandado también **el aire que hay dentro**. Tú rodeas la lata, y la tocas. Ella hace «lo mismo», y ni la roza.

---

## Parte 5 · Lo que importa es el hueco

¿Para qué juntas los dedos? Para coger algo. Y las cosas miden lo mismo para ti que para él. Una moneda no crece porque la coja una mano grande. La rosquilla lleva la harina que lleva.

Así que lo que hay que conservar es **lo que hay entre los dedos**. Se dibuja la flecha que va del pulgar a cada una de las otras yemas, y se copia tal cual, con su largo de verdad:

```text
   persona                   LEAP
    índice                   índice
      o                        O
       \   30 mm                \   30 mm      <- esto se copia tal cual
        o                        O
     pulgar                   pulgar
```

Las yemas vienen en una tabla: índice, corazón, anular y pulgar. Índice en (5, 0, 0) y pulgar en (1, 1, 1): la flecha es **(4, −1, −1)**. Se resta la última fila a las tres primeras.

*(El «Tu turno 3»: `yemas[:3] - yemas[3]`.)*

¿Y el resto de la mano? Que se coloque como pueda. Se le pide que se parezca a la tuya, pero con **poco peso**: 0,15 en vez de 1. Lo importante cuenta más.

![El hueco que deja el robot según el que deja la persona. La raya de puntos es lo perfecto. Copiando ángulos va siempre muy por encima. Agrandando, empieza por debajo y acaba por encima. Copiando huecos, va pegada, un poco por debajo al final](imagenes/C10.1_los_huecos.png)

| Se copia… | Se equivoca de media |
|---|---|
| Los ángulos | 26,5 mm |
| Los sitios, agrandados | 5,9 |
| **Los huecos** | **2,3** |

Al abrir mucho se queda algo corta: 54 donde la persona deja 59. Es el precio del otro deseo, el de parecerse a ti, que tira un poco para su lado. Moví ese peso para verlo. Con **cero** sale peor, 4,5: nadie le dice cómo colocar lo demás, y se retuerce. Con **tres**, manda el parecido, y otra vez aplasta la moneda. Entre 0,05 y 1 va todo bien. No hacía falta ser fino. Hacía falta que lo importante fuera delante.

> **Copiar un gesto obliga a elegir qué se conserva. Y para elegir hay que saber para qué sirve.**

Si es para saludar, conserva los ángulos. Importa que **se parezca**. Si es para coger, conserva los huecos. Importa lo que hay en medio.

> **Buen sitio para parar.** Los ángulos copian el aspecto. Los huecos copian el **para qué**. Con el mismo cuerpo dan igual. Con otro, no.

---

## Parte 6 · Lo que ve la cámara

### 6.1 · El imán

Hasta aquí sabíamos dónde están tus yemas. En la vida real lo dice una red que mira tu foto, y se equivoca unos milímetros en cada punto. Con los dedos separados da igual. ¿Y al juntarlos?

El cuaderno hace 40 pinzas, con cada yema **3 milímetros** mal puesta. Siete de las cuarenta no llegan a tocarse. La persona juntaba los dedos. La cámara vio un poco de aire donde no lo había.

El truco que se usa es un **imán**. Si la persona tiene los dedos **casi** juntos, es que los quiere juntos. Nadie deja 5 milímetros de aire por capricho. Si el hueco es menor de 12, se pone −2: juntos, y apretando un poquito.

*(El «Tu turno 4»: `-2.0 if hueco < 12 else hueco`.)*

| La persona deja… | Se tocan sin imán | Con imán |
|---|---|---|
| Nada | 33 de 40 | **40** |
| 10 mm, **a propósito** | 2 | **25** |
| 20 mm | 0 | 2 |

No es gratis. Mira la fila de en medio. La persona deja diez milímetros porque quiere sujetar un lápiz. Y el imán le cierra los dedos 25 veces de 40.

El 12 es una decisión. Probé otros. Con 8 cierra 97 de cada 100 monedas y aplasta 33 lápices. Con 16, todas las monedas, y 97 lápices. Lo que ganas en un sitio lo pierdes en el otro.

### 6.2 · Mirar nueve veces

Y me quedé pensando. ¿De verdad no hay manera de distinguir una moneda de un lápiz?

La hay. El imán **adivina**. ¿Y si en vez de adivinar miramos **más veces**? Una cámara hace treinta fotos por segundo. Si la persona aguanta el gesto un momento, la red dice nueve sitios un poco distintos, y se hace la media. Sin imán:

| Fotos | Cierra la moneda | Aplasta el lápiz |
|---|---|---|
| 1 | 67 de cada 100 | 3 |
| 4 | 90 | 0 |
| **9** | **100** | **0** |

Un tercio de segundo. Y las dos cosas bien.

Con una pega, y es gorda. Eso funciona porque aquí cada foto se equivoca **a su aire**. Una cámara de verdad se equivoca muchas veces **hacia el mismo lado**. Si tu dedo le tapa el pulgar, se lo tapa en las nueve. Y nueve veces el mismo error, de media, es el mismo error.

Así que prueba primero a mirar más. Y si no basta, el imán.

---

## Parte 7 · Lo que está simplificado

**La fuerza.** La cámara ve dónde están tus dedos, y no cuánto aprietan. Por eso el imán pide −2, que es «querer pasarse un poco». Para lo demás existen los guantes con sensores.

**El meñique.** Lo hemos tirado. Hay gestos tuyos que lo necesitan, y la LEAP no los puede hacer.

**La cámara, de verdad.** El error de 3 milímetros es inventado, y es el mismo en todas las direcciones. A una cámara sola se le escapa la profundidad, así que ahí falla más. Y con un dedo tapado, ni te cuento.

**La mano humana es de palitos.** Las medidas son de un adulto cualquiera. Y los siete gestos los ha buscado un programa, no una persona.

**El pulgar.** Sus bisagras no se corresponden con las tuyas. Al copiar ángulos se han emparejado a ojo. Con otra pareja, los números rojos cambiarían.

---

## Parte 8 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El ángulo sale 0 donde tenía que salir 90 | Falta dividir, o has puesto `*` en vez de `@` |
| La escala sale 0,75 | La has puesto al revés. Es lo del robot **entre** lo de la persona |
| Las flechas salen con los signos cambiados | Van **del** pulgar **a** los otros. Se resta el pulgar |
| Con imán, no se junta nunca nada | El `if` va con «menor que» |

---

## Parte 9 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Reapuntar, *retargeting* | Pasar un gesto de un cuerpo a otro que no es igual |
| Conservar | Lo que se copia tal cual, aunque lo demás cambie |
| Imán | La regla que convierte «casi juntos» en «juntos» |

Decidir qué se conserva vuelve en 10.2. La red también copia, y también puede copiar lo que no importa.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Las dos manos, frente a frente | Partes 1 y 2 |
| 3. Primera idea: copiar los ángulos | Parte 3 |
| 4. Segunda idea: agrandar | Parte 4 |
| 5. Lo que importa es el hueco | Parte 5 |
| 6. Lo que ve la cámara | Parte 6 |
| 7. Lo que esta cuenta no cuenta | Parte 7 |
| 8 y 9. Para qué te servirá, y palabras | Parte 9 |

Una hora, y cuatro «Tu turno». Es de los cortos.

La imagen para llevarte: una mano pequeña y arrugada, encima de una manaza llena de harina.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** La siguiente tanda la hice con dos puñados de los míos, y salieron buenas. No como las suyas. Si hoy algo se te resiste, ponte delante de un niño pequeño. Dile que haga lo que tú. Coge una pelota de tenis con una mano. Y mira cómo la coge él.
