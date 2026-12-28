# Carta del cuaderno P4.1

## El camarero que no miraba la bandeja

*Para leer antes de abrir `P4.1_el_camarero.ipynb`. Va después de la carta de C3.11. Aquí empieza la etapa 4.*

---

Querido nieto:

En el bar de la plaza había un camarero, Ramón, que llevaba la bandeja en alto, sobre las puntas de los dedos, sin mirarla **nunca**. Iba hablando con uno, saludando a otro, esquivando niños. Y la bandeja, llena de vasos, flotaba por encima de las cabezas.

Los críos le gastábamos una broma. Cuando pasaba, alguien se ponía de puntillas y le quitaba una aceituna del platillo. **Una** aceituna. Y Ramón, sin volver la cabeza, decía: «La de la izquierda. Devuélvemela».

¿Cómo lo sabía? No lo veía. No lo oía. Se lo decían las yemas de los dedos.

Hasta hoy nuestra mano se ha movido, se ha mirado y se ha reconocido. Pero no siente nada. Si aprieta una pared con todas sus fuerzas, no se entera. Hoy le ponemos **piel**. Y la vamos a poner de camarera.

La carta se lee en una hora larga. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De C1.3:** si una cosa está quieta, las fuerzas que recibe se compensan. Y los newtons: 100 gramos pesan casi 1.
>
> **De C3.7:** los mínimos cuadrados. Tus dos líneas.
>
> **De C3.9:** no importa cuántos datos tienes, sino cuántas cosas **distintas** te cuentan.
>
> **De P3.8:** un sentido puede enseñar a otro.

---

## Parte 1 · El muro

Dos fotos. En las dos, el mismo cubo azul, en el mismo sitio de la bandeja. Uno pesa 30 gramos. El otro, **150**. Cinco veces más. Mira bien. ¿Cuál es el pesado?

![Dos fotos, A y B, de la mano sosteniendo una bandeja de cristal con un cubo azul encima. Son iguales a simple vista](imagenes/P4.1_cual_pesa_mas.png)

Era el A. Si has acertado, ha sido por suerte. El centro del cubo se ve a **un píxel** de diferencia. (Hay un rastro, porque los dedos ceden un poquito con el peso. Pero no lo distingue nadie.)

En P1.3 la mano pesó un cubo mirando, ¿te acuerdas? Pero tuvo que **empujarlo** y ver cómo se aceleraba. Aquí no se mueve nada. Y si nada se mueve, la vista no dice nada del peso.

Todo lo que le has enseñado en tres etapas no le sirve para contestar una pregunta que un niño contesta con los ojos cerrados.

> **¿Qué sentido hace falta para saber cuánto pesa algo que está quieto?**

---

## Parte 2 · La piel

### 2.1 · Un sentido muy pobre

En la última pieza de cada dedo hay ahora un **sensor de presión**. Mide con cuánta fuerza la empujan, en newtons. Y nada más. Ni la forma de lo que toca, ni si está frío, ni si pincha.

Cuatro yemas, cuatro números. Es un tacto pobrísimo. Y vas a ver lo lejos que se llega con él.

| Encima hay | índice | corazón | anular | pulgar | En total |
|---|---|---|---|---|---|
| nada | 0,10 | 0,05 | 0,06 | 0,18 | 0,39 N |
| 50 gramos | 0,13 | 0,22 | 0,17 | 0,37 | 0,88 |
| 100 gramos | 0,18 | 0,35 | 0,29 | 0,55 | 1,37 |

Con la bandeja vacía ya notan algo: la bandeja también pesa. Y al poner más, sube.

### 2.2 · Por qué la suma es el peso

La bandeja está quieta. Y si está quieta, lo que empuja hacia arriba y lo que empuja hacia abajo **se compensan**. Hacia abajo tira el peso. ¿Y hacia arriba? Solo las yemas. No la sostiene nadie más. Así que lo que empujan entre las cuatro **tiene** que ser el peso. Exacto.

No sabes cómo se lo reparten. No hace falta. La suma no puede fallar.

De newtons a gramos, a mano. Las yemas notan 0,5, 0,2, 0,2 y 0,081:

```text
     suma                   0,981 newtons
     entre 9,81             0,1 kilos
     por 1 000              100 gramos
```

*(El «Tu turno 1» es eso: sumar, dividir, multiplicar.)*

Lo pruebas, y resulta que la mano nota siempre **40 gramos de más**. Es la bandeja. Las básculas de cocina tienen un botón para eso. Pones el plato, aprietas, y marca cero. Se llama **tara**: *recuerda lo que hay ahora, y desde ahora réstalo*.

---

## Parte 3 · La piel de verdad

### 3.1 · Euros y yenes

Lo anterior era un sueño. **Ningún sensor del mundo te da newtons.** Lo que sale por el cable es un número pelado, sin unidades. Las llaman **cuentas**. Y cada sensor cuenta a su manera, aunque sean del mismo modelo y de la misma caja:

| | índice | corazón | anular | pulgar |
|---|---|---|---|---|
| Bandeja vacía | 220 | 205 | 161 | 215 |
| Con 100 gramos | 262 | 320 | 232 | 326 |

Hay dos líos, uno encima de otro.

El primero: con la bandeja vacía los números ya son grandes. Y cada uno distinto. Cada sensor tiene su propio **cero**.

El segundo: cada uno sube a su ritmo. Tiene su propio **cambio**, como las monedas. Uno cuenta en euros y otro en yenes. ¿Cuánto son 42 euros más 115 yenes? No son 157 de nada.

### 3.2 · Quitar los ceros

El primer lío se arregla con la tara. Guardas en `CERO` lo que dice la piel con la bandeja vacía, y desde entonces miras solo lo que ha **subido**. De un plumazo te quitas los cuatro ceros y el peso de la bandeja.

*(El «Tu turno 2» es una resta de dos tablas de cuatro números. Lo que dice ahora, menos `CERO`.)*

Pero mira ahora. El **mismo** cubo de 100 gramos, en tres sitios:

![Barras con lo que sube cada yema con el mismo cubo en tres sitios. Entre el corazón y el anular suben esas dos. Junto al índice, sobre todo el índice. Cerca del pulgar, sobre todo el pulgar](imagenes/P4.1_el_mismo_cubo_en_tres_sitios.png)

Suma las barras de cada uno: 330, 429 y 321 cuentas. **Tres pesos distintos para el mismo cubo.** Porque según dónde lo pongas se apoya en yemas que cuentan en monedas distintas.

(¿Y esas barritas por debajo de cero? No es un error. Al poner el cubo junto a los dedos de un lado, la bandeja se apoya un poco **menos** en el de enfrente. Es un balancín.)

---

## Parte 4 · Aprender el cambio

### 4.1 · Ocho pesas

¿Cuántos gramos vale una cuenta de cada yema? Nadie lo sabe. No viene en la caja. Pero la mano puede **aprenderlo**, con unas pocas pesas de las que sí sabe cuánto pesan.

Son cuatro números que no conoces. Cada pesa que pones te da una pista:

```text
     21 × ?   +   40 × ?   +   63 × ?   +   105 × ?    =    61 gramos
     88 × ?   +   31 × ?   +    9 × ?   +    77 × ?    =    58 gramos
     …
```

¿Te suena? Tabla por mandos, igual a lo que quiero. Lo has hecho con rectas, con motores y con huesos. **Mínimos cuadrados.** La misma línea, sin tocar una letra.

*(El «Tu turno 3» es escribirla otra vez. De memoria, a ser posible. La `M` y la `v` de C3.7.)*

Le salen estos cambios: 0,206, 0,272, 0,322 y 0,333 gramos por cuenta. Los de verdad, que el simulador guarda en secreto y yo he ido a mirar, son 0,208, 0,268, 0,326 y 0,334. Y con cubos nuevos:

| Pesa | 54,0 | 98,0 | 55,7 | 76,2 | 145,8 | 65,0 gramos |
|---|---|---|---|---|---|---|
| Dice | 54,2 | 98,0 | 55,9 | 76,0 | 145,9 | 64,9 |

**Una báscula.** Hecha con cuatro sensores tontos, cada uno en su idioma, y ocho pesas. Se llama **calibrar**, y es de lo primero que se hace con cualquier sensor real.

¿Y hacen falta ocho? He probado con menos. Con **tres**, desastre: falla el triple de lo que pesa. Claro: cuatro incógnitas y tres pistas. Con cuatro ya anda por el 1 %. Con ocho, el 0,6. Con quince, 0,6. No mejora más. Las ocho del cuaderno están muy bien puestas.

### 4.2 · Una pereza que sale cara

Mover la pesa de sitio cada vez es un rollo. ¿Y si las ponemos las ocho en el centro?

| Aprendió… | En el centro falla | En el examen falla |
|---|---|---|
| en sitios variados | | un 0,4 % |
| siempre en el centro | un 0,2 % | **un 24,6 %** |

En el centro, perfecta. En cualquier otro sitio, uno de cada cuatro gramos es mentira.

¿Por qué? Con el cubo siempre en el centro, las cuatro yemas suben y bajan **a la vez**, siempre en la misma proporción. Es el palo de tres trozos de C3.9. Sabe el total, y no sabe a quién se lo debe.

Y no creas que es cosa de laboratorio. Calibra una báscula industrial, de las caras, con la pesa siempre en el centro, y te pasará lo mismo el día que alguien ponga el producto en una esquina.

> **Se calibra como se va a trabajar. Un sensor que solo ha practicado en un sitio solo sabe de ese sitio.**

---

## Parte 5 · Un respiro

> **Buen sitio para parar.** Si algo está quieto, lo que empujan las yemas es su peso. Los sensores de verdad no hablan en newtons: tienen su cero y su cambio. El cero se quita con la tara. El cambio se aprende con unas pesas, y en sitios variados.
>
> Lo que viene es la aceituna de Ramón.

---

## Parte 6 · ¿Dónde está?

### 6.1 · Una huella

Ramón no sabía solo que faltaba peso. Sabía **de dónde**. «La de la izquierda.»

Si el cubo está cerca del pulgar, el pulgar nota más. Así que las cuatro yemas, entre todas, saben dónde está. Pero hay que quitar una cosa de en medio: si el cubo pesa el doble, todas notan el doble. Y el sitio es el mismo.

No importa cuánto. Importa **qué parte se lleva cada una**. Si notan 25, 25, 0 y 50 gramos, el total es 100, y las partes, 0,25, 0,25, 0 y 0,5.

| En el mismo sitio | índice | corazón | anular | pulgar |
|---|---|---|---|---|
| 40 gramos | 0,55 | 0,22 | 0,06 | 0,18 |
| 140 gramos | 0,53 | 0,27 | 0,03 | 0,17 |

Pesan muy distinto, y el reparto casi no cambia. Es una **huella del sitio**.

*(El «Tu turno 4» es dividir los cuatro entre su suma. Lo de pasar a gramos ya está hecho en la línea de arriba. Y tiene que estar: sin el cambio, estarías repartiendo euros y yenes.)*

### 6.2 · El ojo se lo enseña al tacto

Falta traducir esa huella a un sitio. ¿Quién sabe dónde está el cubo? **El ojo.** Que ha estado ahí todo el rato, mirando las ocho pesas de antes. Para cada una, la mano sabe lo que notó, y sabe en qué píxel la vio.

Otra tabla. Por un lado, los repartos. Por otro, la columna y la fila que vio el ojo. Y sirve **la misma receta**, sin tocar una letra.

Lo que sale son cuatro sitios, uno por yema. Los he mirado:

| | índice | corazón | anular | pulgar |
|---|---|---|---|---|
| Columna | 255 | 177 | 89 | 138 |
| Fila | 32 | 26 | 34 | 168 |

El índice a la derecha, el corazón en medio, el anular a la izquierda, y el pulgar, abajo. ¡Es **un mapa de sus yemas**! Nadie le ha dicho dónde las tiene. Ni qué es una bandeja.

Y para adivinar el sitio, se mezclan: *tanto de este, y tanto de aquel*. A mano: si la mitad la lleva una que está en (100, 20) y la otra mitad otra que está en (200, 40), el cubo está en medio: **(150, 30)**.

*(El «Tu turno 5» es esa mezcla: `huella @ SITIOS`. Una matriz por una flecha.)*

### 6.3 · Con los ojos cerrados

![Tres fotos con un cubo azul en sitios distintos. Una cruz blanca, puesta por el tacto, cae en el centro del cubo en las tres](imagenes/P4.1_a_ciegas.png)

La cruz es lo que dice el **tacto**, con el ojo tapado. La foto se hace después, para ver si acertó. He probado con treinta cubos: se equivoca, de media, en **un píxel**. La vez que peor, en tres.

**Un sentido ha enseñado a otro.** El ojo ha hecho de maestro, y ahora el tacto se vale solo. En P3.8 el cuerpo enseñó a los ojos. Hoy los ojos enseñan a la piel. Se van pasando lo que saben, como en una familia.

| | ¿Dónde está? | ¿Cuánto pesa? | ¿De qué color? | ¿Y a oscuras? |
|---|---|---|---|---|
| El **ojo** | Sí | No, si nada se mueve | Sí | No |
| El **tacto** | Sí, si lo ha aprendido | Sí | No | Sí |
| El **sensor de cada motor** | No | Un rastro: el dedo cede un poco | No | Sí |

Ninguno sobra. Casi todo lo que viene en el curso trata de juntarlos bien.

---

## Parte 7 · La mente del robot

Vamos a buscarle las cosquillas.

**1. ¿Qué percibe, y qué se le escapa?**

Percibe cuánto empujan en cuatro puntos. De ahí saca un peso y un sitio. Se le escapa todo lo demás: **cuántas** cosas hay, qué forma tienen, y qué empuja y qué tira.

**2. ¿Qué cree sobre su cuerpo y su entorno?**

Que en la bandeja hay **una** cosa, y que todo lo que nota es su peso.

*Prueba 1.* Dos cubos de 60 gramos, uno a cada lado. Dice: «120 gramos, aquí». Y señala justo el centro. **Donde no hay nada.** Es lo que le pasaba al buscador de P0.3 con dos pegatinas rojas.

![Dos fotos con dos cubos azules. En la primera, de 60 gramos cada uno, la cruz del tacto y el círculo del ojo caen en medio. En la segunda, con 100 y 20 gramos, el círculo sigue en medio y la cruz se va hacia el pesado](imagenes/P4.1_dos_cubos.png)

La cruz es el tacto. El círculo, el ojo, que usa el mismo truco y cae en la misma trampa. Pero mira la segunda foto, que es mía. He puesto un cubo de **100** a la izquierda y otro de **20** a la derecha. El ojo sigue diciendo «en medio». El tacto se ha ido hacia el pesado.

¿Se equivoca más? Se equivoca *mejor*. No está diciendo dónde están los cubos. Está diciendo dónde habría que poner **un dedo** para que la bandeja no se cayera. El punto de equilibrio. A Ramón es justo eso lo que le importaba.

*Prueba 2.* Un cubo de 100 gramos, y un hilo invisible que tira de la bandeja hacia arriba con 0,4 newtons, que son 41 gramos. Dice: «59». Las cuentas están bien. Lo que no sabe es que alguien le está ayudando.

**3. ¿Cómo decide?**

Con una multiplicación y una suma. *Prueba 3*: la bandeja **vacía**, tras un golpecito. Peso: −0,2 gramos. Muy bien. Sitio: columna 50, fila 114. ¿Sitio de qué? Está dividiendo casi nada entre casi nada, y contesta un disparate con toda la cara. Le hace falta una regla más: *«si pesa menos de tanto, di que no hay nada»*.

(¿Menos de cuánto? Le puse cubos cada vez más ligeros. De 10 gramos lo sitúa a medio píxel. De 5 y de 2, ya baila cuatro o seis. Yo pondría el límite en 5.)

**4. ¿Qué ha cambiado dentro al aprender?**

Doce números. Cuatro cambios, y cuatro sitios de dos números cada uno. Se pueden leer uno a uno, y **cada uno significa algo**. Después de lo que nos costó abrirle la cabeza a la red, se agradece.

**5. ¿Qué ayuda necesita ahora?**

Mejores sentidos. Una piel con muchos puntos en cada yema notaría la forma. Y saber dudar, que es el tema 4.2.

---

## Parte 8 · Dónde está hoy el aprendizaje

La mano no sabía cuánto vale una cuenta, ni dónde caen sus yemas en la foto. Lo ha sacado de **ocho experiencias**. Con dos maestros: las pesas, que vienen de fuera, y su propio ojo, que va siempre con ella y no se cansa nunca. El segundo es el que interesa.

**¿Y un bebé?** Se pasa meses tocando todo lo que ve y mirando todo lo que toca. De recién nacido ya relaciona algo de los dos sentidos, pero la puntería fina la gana así. Y luego, una noche, busca el chupete a oscuras en la cuna. Y lo encuentra.

**Dónde falla la comparación.** Tu piel tiene miles de sensores, y de varias clases: unos notan la presión, otros la vibración, el calor o el daño. Aquí hay cuatro números. Y tú no resuelves un sistema de ecuaciones para sostener una bandeja. O no te enteras.

---

## Parte 9 · El hito

**Medir el peso de un objeto con menos de un 5 % de error, y decir dónde está, con los ojos cerrados, a menos de 10 píxeles.**

Y para que no valga aprenderse los números de memoria, le ponen **piel nueva**. Cuatro sensores que no conoce de nada. Ocho pesas para volver a aprender, y diez cubos de examen.

Los diez salen. El peor peso, con un error del 0,3 %. El peor sitio, a 4 píxeles.

Eso es lo bonito de aprender en vez de apuntar números. Le cambias la piel, y en ocho pesas está otra vez en marcha.

| Línea | Cómo leerla |
|---|---|
| `zip(DEDOS, nota)` | La cremallera: va cogiendo de dos en dos, un dedo y su número |
| `tabla, pesos, _ = practicar(…)` | Tres resultados. El último no interesa |
| `aprender(repartos, vistos)` | Como `vistos` tiene dos columnas, resuelve las dos a la vez |
| `xfrc_applied[2] = 0.4` | Una fuerza de 0,4 newtons hacia arriba, como en P1.3. El hilo |

---

## Parte 10 · Por dentro: lo nuevo del taller

De consulta. Los bloques anteriores son los de la etapa 3.

| Orden | Qué hace |
|---|---|
| `montar_tacto(cosas)` | Construye la mano con su ojo y le añade una esfera invisible en cada yema. El sensor `mjSENS_TOUCH` suma lo que empujan los contactos que caen dentro |
| `con_bandeja(plano)` | Añade la bandeja y dos cubos azules, que esperan lejos |
| `servir(gramos, sitio)` | Coloca la bandeja y el cubo, y deja pasar 1,2 segundos |
| `sitio_al_azar(azar)` | Un sitio entre las yemas. Más afuera, la bandeja volcaría |
| `newtons()` | Lo que nota cada yema, con unidades. Un lujo de simulador |
| `piel()` | Lo mismo, pasado por un cambio y un cero que no conoces |
| `ver_cubo(imagen)` | El buscador de P0.3, para el azul |

---

## Parte 11 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| El peso sale con 40 gramos de más | Falta la tara, o `CERO` se guardó con algo encima |
| Acierta en unos sitios y falla en otros | Las pesas de aprender estaban todas en el mismo sitio |
| `Singular matrix` | Alguna yema no ha notado nada en ninguna pesa. Pon más, en sitios más variados |
| El sitio sale lejísimos | La bandeja está vacía o casi: el reparto divide entre cero |

---

## Parte 12 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Sensor de presión | El que mide con cuánta fuerza lo empujan |
| Cuentas | Lo que da un sensor sin traducir, sin unidades |
| Tara | Lo que se resta para empezar desde cero |
| Calibrar | Aprender a traducir las cuentas, comparando con algo conocido |

Un sensor en cada yema lo llevará ya hasta el final del curso. Tara y calibración vuelven en el 14.8, con sensores de verdad, y en cualquier báscula industrial. Un sentido que enseña a otro, en el 4.6 y en el 7.6, para coger lo que **no se ve**. El reparto del peso entre los dedos, en el 6.1 y el 6.2, para que no se caiga lo que agarras. Y saber cuánto pesa lo que acabas de coger, en la etapa 13: para descubrir un tarro mal llenado.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas?, 1 y 2. Taller y lo que el ojo no puede saber | Recuadro y Parte 1 |
| 3. La piel | Parte 2 |
| 4. La piel de verdad no habla en newtons | Parte 3 |
| 5. Aprender el cambio | Partes 4 y 5 |
| 6 y 7. ¿Dónde está?, y lo que ve la mano | Parte 6 |
| 8. La mente del robot | Parte 7 |
| 9. Dónde está el aprendizaje | Parte 8 |
| 10. Hito 4.1 | Parte 9 |
| 11 a 13. Por dentro, problemas y palabras | Partes 10, 11 y 12 |

Dos horas, y cinco «Tu turno». El final del apartado 5 es el sitio para partirlo.

La imagen para llevarte: una bandeja que flota por encima de las cabezas, una mano pequeña que roba una aceituna, y una voz que dice, sin volverse: «La de la izquierda».

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** La suma de las cuatro yemas ha dado el peso. ¿Sale siempre? No. En la carta de C4.1 inclinamos la bandeja y verás a Ramón pesar de menos. Y resolvemos de paso un misterio que te ha amargado más de una comida: por qué las mesas de cuatro patas cojean y los taburetes de tres, nunca. Si hoy algo se te resiste, será lo de las monedas de la Parte 3. Coge cuatro monedas de países distintos, o invéntalas, y piensa qué necesitas saber para sumarlas. Dos cosas. Ya las tienes: el cero y el cambio.
