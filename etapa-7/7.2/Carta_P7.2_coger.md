# Carta del cuaderno P7.2

## El ojo de la modista

*Para leer antes de abrir `P7.2_coger.ipynb`. Va después de la carta de C7.1.*

---

Querido nieto:

La señora Engracia cosía para medio pueblo, y no usaba metro para empezar.

Entrabas por la puerta, te miraba de arriba abajo, y decía: «Cuarenta y dos de cintura». El metro lo sacaba luego, por educación. Acertaba siempre. Bueno, acertaba **por arriba**. Te sacaba un par de centímetros de más. «Para que respires».

Tenía **tres** patrones de papel, colgados de un clavo. Uno pequeño, uno mediano y uno grande. Nada más. ¿Y los de en medio? Ponía el pequeño y el mediano uno encima del otro, y cortaba por la mitad de los dos. Le salía perfecto.

Un día entró una aprendiza nueva. Le pidieron una falda de una talla de en medio. Cogió un patrón de **falda** y otro de **pantalón**, los puso uno encima del otro, y cortó por la mitad.

La señora Engracia miró aquello un rato largo.

—¿Y esto quién se lo pone, hija?

Hoy la mano va a medir con el ojo, va a aprenderse tres patrones, y va a cortar por la mitad. Y verás cuándo sale una falda y cuándo sale eso otro.

La carta se lee en una hora. El sitio para partirla es el final de la Parte 5.

> **Lo que necesitas de antes**
>
> **De P7.1:** la mano entra sin tocar nada, eligiendo el lado, y arranca y frena poco a poco.
>
> **De P2.4:** una cosa más lejos se ve más pequeña, en proporción a la distancia.
>
> **De P6.1:** la nube que se encoge prueba muchas posturas y se queda con las mejores.
>
> **De C6.7:** dos premios multiplicados piden las dos cosas a la vez.

---

## Parte 1 · El muro

Coge un bolígrafo. Ahora, un bote de tomate. *(Hazlo despacio, y mírate la mano.)*

¿Has visto **cuándo** se ha abierto? No al llegar. Por el camino. Se ha puesto a la medida de cada uno **antes de tocarlo**.

En 1984, Marc Jeannerod filmó a personas alcanzando objetos y midió cuánto separaban los dedos. Siempre abrían un poco más de lo que medía el objeto. Como la señora Engracia.

> **¿Cómo se prepara una mano para algo que aún no ha tocado?**

---

## Parte 2 · Medir mirando

La mano se para a 12 centímetros y mira. ¿Cuánto mide de ancho lo azul? En la foto, unos cuantos píxeles. Para pasarlo a milímetros hace falta saber **a qué distancia** está. Y eso lo sabe: conoce el sitio del vaso y el de su propio ojo.

$$\text{ancho de verdad} = \frac{\text{píxeles} \cdot \text{distancia}}{\text{foco}}$$

El foco es el número de la cámara de P2.4. En la nuestra, 312. Léelo así. A 312 milímetros, un milímetro ocupa un píxel. Al doble de distancia, un píxel son dos milímetros.

```text
50 píxeles, a 300 mm, con un foco de 300:    50 · 300 / 300 = 50 mm
50 píxeles, a 600 mm:                        50 · 600 / 300 = 100 mm
```

*(El «Tu turno 1»: `pixeles * distancia / foco`.)*

Con su foto de verdad, le sale esto:

| Mide | Píxeles | Ella dice |
|---|---|---|
| 30 mm | 29 | 32 |
| 40 | 40 | 44 |
| 50 | 49 | 54 |
| 60 | 59 | 65 |
| 70 | 70 | 77 |

Se pasa siempre un poco, entre 2 y 7 milímetros. La cuenta supone que todo el cilindro está a la misma distancia, y la parte de arriba está más cerca del ojo. ¿Es grave? Depende de lo fina que tenga que ser la mano. «Para que respires».

---

## Parte 3 · La nota, por tercera vez

### 3.1 · El primer sobresaliente

Un intento es: ponerse detrás del cilindro, cerrar los dedos, subir 12 centímetros y aguantar medio segundo. ¿Qué es hacerlo bien? Que **suba**, y que no se **incline**. Pronto llevará agua.

Preparando el cuaderno, la nota era esa. Dos premios. La mano practicó y sacó sobresaliente. Los tres tamaños, arriba y rectos.

![Tres cogidas con la nota de dos premios. El cilindro fino está encajado entre los nudillos y la palma, y las yemas quedan al aire](imagenes/P7.2_las_viejas.png)

Pero mira el **fino**. Está encajado entre los nudillos y la palma, como quien agarra un martillo. Tres de las cuatro yemas marcan **cero**.

¿Está mal? Según la nota, no. Nadie le había pedido otra cosa. Pero la piel de esta mano está en las yemas. Tiene el cilindro cogido y casi **no lo nota**. El día que resbale, no se va a enterar.

### 3.2 · El tercer premio

Se añade otro, y los tres se **multiplican**:

- lo que sube, de 0 a 1;
- lo derecho que va: 1 si no se inclina nada;
- cuántas **yemas** tocan el cilindro. El premio es 0,4 + 0,6 · yemas. Sin yemas, algo vale. Con las cuatro, todo.

```text
sube entero, recto y con las cuatro yemas:    1 · 1 · (0,4 + 0,6) = 1
sube entero, recto y sin ninguna yema:        1 · 1 · (0,4 + 0)   = 0,4
no sube:                                      0 · …               = 0
```

*(El «Tu turno 2» es el producto de los tres. El `np.exp(-inclinado / 20)` vale 1 cuando no se inclina, y va bajando.)*

¿Por qué no poner directamente `yemas`, y que sin yemas valga cero? Porque al principio casi nadie las usa. Todas sacarían cero, y de ceros no se aprende. El 0,4 es el pie en la puerta.

### 3.3 · La segunda trampa

Y nos volvió a engañar. La primera versión de este premio contaba las yemas que notan **algo**. ¿Adivinas qué hizo?

El índice y el pulgar se **pellizcaban el uno al otro**, por encima del cilindro. Y cobraban.

Por eso ahora solo cuentan las que tocan **el cilindro**.

> **Una nota se escribe así: miras qué ha aprendido, te sorprendes, y la corriges.**

---

## Parte 4 · Tres patrones

Una postura son **17 números**: 16 motores, y cuánto se acerca la palma antes de cerrar. Se lanzan **tres nubes** a la vez, una por tamaño: 30, 50 y 70 milímetros. En la Raspberry, unos dos minutos.

![Tres cogidas con la nota nueva, del cilindro fino, el mediano y el grueso. Ahora las yemas tocan el cilindro](imagenes/P7.2_las_nuevas.png)

En la gráfica del cuaderno, la que empieza la última es la de 30. Es el más difícil. Es fino, y los dedos se cruzan antes de tocarlo. A las seis vueltas, los tres están casi en 100.

¿Y las yemas? Con el de 50 y el de 70, tres o cuatro lo tocan. Con el de 30, solo dos. No caben más.

Tres gestos que nadie le ha enseñado.

---

## Parte 5 · Cortar por la mitad

### 5.1 · El de 40

No ha visto nunca uno de 40. Pero sabe coger uno de 30 y uno de 50, y el de 40 está **a medio camino**. ¿Estará su postura a medio camino también?

$$(1 - \text{parte}) \cdot \text{una} + \text{parte} \cdot \text{otra}$$

Con `parte` 0 sale la primera. Con 1, la segunda. Con 0,5, la mitad de cada:

```text
una (10, 5) y otra (20, 5), con parte 0,25:
   0,75 · 10 + 0,25 · 20 = 12,5
   0,75 · 5  + 0,25 · 5  = 5
```

*(El «Tu turno 3» es esa línea. A eso se le llama **interpolar**.)*

### 5.2 · Falda y pantalón

Le hicieron la prueba a las dos: a las posturas viejas, las del cilindro entre los nudillos, y a las nuevas. Cogen bien, de cada 100:

| Diámetro | 30 | 35 | 40 | 45 | 50 | 55 a 70 |
|---|---|---|---|---|---|---|
| Mezclando las **viejas** | 100 | 100 | **4** | **0** | 100 | 100 |
| Mezclando las **nuevas** | 100 | 100 | 100 | 100 | 100 | 100 |

Las viejas cogían bien el de 30 y el de 50. Y justo **en medio**, casi ni una vez.

¿Cómo pueden dos posturas buenas dar una mala? El cuaderno lo dice con una farola. Rodearla por la izquierda vale. Por la derecha, también. La **media** de las dos te estampa contra la farola.

Las viejas eran dos gestos **distintos**: el de 30, con los nudillos, y el de 50, con las yemas. Una falda y un pantalón. A medio camino no hay ninguna prenda.

Las nuevas son el **mismo** gesto, más abierto o más cerrado. Porque a las tres les hemos pedido las yemas. El tercer premio, que parecía un capricho, es lo que hace que se puedan mezclar.

Me quedé con la duda de si era siempre así, y crié más manos. Dos con la nota vieja. Una falla con el de 35: 38 de cada 100. La otra… las coge **todas**. Y con la nota nueva, otras dos manos: todas, las dos.

Así que la nota vieja no estropea las mezclas siempre. Las deja en manos de la **suerte**. A veces las dos posturas caen en el mismo gesto, y a veces no. Y lo malo es que mirando solo el examen de 30, 50 y 70 no te enteras de cuál te ha tocado.

> **La media de dos soluciones buenas no siempre es una solución.**

(Eso ya lo habías visto. En P6.1, con la vuelta de la tortilla. Doce posturas buenas, y su media, un desastre. Volverá en la etapa 10, y allí será el malo de la película.)

> **Buen sitio para parar.** El ojo mide con píxeles y distancia. Una nota se corrige mirando lo que ha aprendido. Y entre dos gestos iguales se puede cortar por la mitad. Entre dos distintos, no.

---

## Parte 6 · Lo que ve la mano

Hasta aquí, el diámetro se lo hemos dicho nosotros. Ahora, todo seguido y sola. Mira, mide, prepara la mano, llega, cierra y levanta.

*(El «Tu turno 4» une las dos piezas, una dentro de otra: `postura_para(ancho_de_verdad(pixeles, distancia, foco), posturas)`. Léelo de dentro afuera: primero mide, y con eso pide la postura.)*

Nueve tamaños, 216 intentos. En el cuaderno, las **216** cogidas bien.

Y eso que su ojo mide de más. No le hace falta más puntería. Los dedos cierran hasta que **tocan**, y perdonan ese error.

> **Mirar para prepararse, tocar para rematar.**

Tú haces lo mismo.

---

## Parte 7 · La mente del robot

### 7.1 · Engañarla

¿Cuánto le importa acertar con el tamaño? El cuaderno le miente. Le dice que el cilindro mide una cosa, y le pone otro. Lo hace con tres tamaños. Yo lo hice con los nueve:

![Una cuadrícula de nueve por nueve. Hacia la derecha, lo que cree que mide. Hacia arriba, lo que mide. Casi todo es verde, con cien. Solo es roja la esquina de abajo a la derecha: los cilindros finos, de 30 y 35, cuando cree que miden 55 o más](imagenes/P7.2_enganarla.png)

Hay 81 casillas, y casi todas son cien. Un cilindro de 70 creyendo que mide 30: cien. Solo hay una esquina roja, abajo a la derecha. Los **finos**, cuando los cree gordos. Y se rompe de golpe. Creyendo que el de 30 mide 50, los coge todos. Creyendo que mide 55, **ninguno**.

No le importa igual hacia los dos lados. Si cree que es **más fino** de lo que es, no pasa nada. Cierra de más, los dedos topan antes y aprietan. Si cree que uno fino es grueso, se le escapa. La mano se queda a medio cerrar, y no llega.

O sea, que ante la duda le conviene pensar «es fino». No lo sabe. Porque no sabe que tiene dudas. En 7.8 aprenderá a tenerlas.

### 7.2 · No es la misma, más abierta

Las barras que dibuja el cuaderno son lo que cambia cada motor entre el cilindro fino y el grueso. Si abrir la mano fuera una sola orden, irían todas hacia el mismo lado.

No van. En el cuaderno, el corazón cierra 57 grados **más** con el grueso, y el anular, 59 **menos**. No es la misma cogida más abierta. Los dedos se han cambiado el sitio.

Por eso era tan delicado mezclarlas.

### 7.3 · Las cinco preguntas

| Pregunta | Hoy |
|---|---|
| ¿Qué sabe? | Tres gestos, y cortar por la mitad |
| ¿Qué cree que pasará? | Que el cilindro mide lo que dice su ojo |
| ¿De qué duda? | De nada, y le convendría |
| ¿Qué mira? | El ancho, una vez, a 12 centímetros. Luego cierra a ciegas |
| ¿Dónde lo tiene guardado? | En tres posturas de 17 números |

---

## Parte 8 · Dónde está hoy el aprendizaje

En dos sitios. Los tres patrones los ha encontrado **probando**. Lo de en medio lo saca **mezclando**. Lo primero cuesta más de mil intentos. Lo segundo, **ninguno**, y le abre todos los tamaños.

**¿Y una persona?** Un bebé de nueve meses ya abre la mano a la medida de lo que va a coger. Con cinco, todavía no. Llega con la mano abierta de cualquier manera, y la arregla al tocar.

**Dónde falla la comparación.** Tu mano corrige mientras cierra, con el tacto. La nuestra cierra a ciegas hasta el final. Eso empieza a cambiar en 7.3.

---

## Parte 9 · El hito

**9 de cada 10 con cada tamaño, en 200 pruebas.** Mirando ella: nadie le dice el diámetro. Y dos tamaños más, que no ha practicado, con los que tiene que llegar a 8 de cada 10.

Al cuaderno le salen todos a 100.

| Línea | Cómo leerla |
|---|---|
| `np.repeat([0, 4, 8], 40)` | Cuarenta ceros, cuarenta cuatros y cuarenta ochos: qué cilindro de la lista le toca a cada mesa |
| `slice(n * manos, (n + 1) * manos)` | El trozo de la tabla que es de ese tamaño |
| `(diametro - 30) // 20` | La división sin decimales: 0 si está entre 30 y 50, y 1 si está entre 50 y 70 |

---

## Parte 10 · Por dentro, y si algo se atasca

De consulta.

| Orden | Qué hace |
|---|---|
| `mesa_con(cuales, semilla)` | Una mesa por cilindro, con la mano a 12 cm. El cilindro no está justo donde ella cree: hasta 5 mm de error |
| `coger(posturas, cuales, semilla)` | El intento entero. Devuelve cuánto ha subido cada cilindro y cuánto se ha inclinado |
| `medir_en_la_foto(imagen)` | Ancho de lo azul en píxeles, distancia del ojo al cilindro y foco |
| `bien_cogido(sube, inclinado)` | Más de 10 cm arriba y menos de 10 grados torcido |
| `notan(mesas)` | Los newtons que nota cada yema, toque lo que toque |
| `cuantas_lo_tocan(mesas)` | De 0 a 1, qué parte de las cuatro yemas toca **el cilindro** |

| Qué ves | Qué pasa |
|---|---|
| Las tres nubes se quedan bajas | Repasa `nota`. ¿Estás **multiplicando** los tres premios? |
| Con los de en medio falla | En `mezclar`, `parte` multiplica a `otra`, y lo que falta hasta 1, a `una` |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Preparar la mano | Ponerla a la medida del objeto antes de tocarlo. *Preshaping* |
| Interpolar | Sacar lo de en medio a partir de lo que sabes de los lados |
| Cogida de fuerza y cogida de precisión | Contra la palma, como un martillo. Y con las yemas, como un lápiz |

Medir con el ojo y la distancia vuelve en 7.6. Sacar lo que no has visto de lo que sí, en 7.7, con una red. Coger, subir y aguantar, en todo lo que queda de curso.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Medir mirando | Partes 1 y 2 |
| 3. La nota | Parte 3 |
| 4. Tres tamaños, tres nubes | Parte 4 |
| 5. Los de en medio | Parte 5 |
| 6. Lo que ve la mano | Parte 6 |
| 7. La mente del robot | Parte 7 |
| 8. Dónde está el aprendizaje | Parte 8 |
| 9. Hito 7.2 | Parte 9 |
| 10 a 12. Por dentro, problemas y palabras | Partes 10 y 11 |

Dos horas, y cuatro «Tu turno». El cuaderno propone partirlo al final del apartado 4. Yo aguantaría uno más: el 5 es corto, y es lo mejor del día.

La imagen para llevarte: una aprendiza enseñando, muy orgullosa, media falda y medio pantalón.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Coger parece un gesto, y son cinco. En la carta de C7.2 se quema un pajar, y el pueblo entero hace una cadena de cubos. Si hoy algo se te resiste, será por qué la media de dos cosas buenas sale mala. Prueba a ir de tu casa a la plaza por el camino medio entre las dos calles.
