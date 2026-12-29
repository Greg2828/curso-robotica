# Carta del cuaderno C7.7

## Las huellas en la nieve

*Para leer antes de abrir `C7.7_lo_que_un_maestro_no_ensena.ipynb`. Va después de la carta de P7.7.*

---

Querido nieto:

El año de la nevada grande, mi padre me llevó a la escuela andando delante. Él abría camino, y yo ponía los pies en sus huellas.

—Pisa donde piso yo —me dijo.

Era facilísimo. Hasta que a mitad de la cuesta resbalé. Un palmo. Quedé fuera de la huella, y con el siguiente pie, más fuera. Miré al suelo buscando dónde pisar, y era todo **blanco**. Sus huellas decían cómo se iba por el camino. Ninguna decía cómo se **volvía**. Porque él no se había salido nunca.

Acabé en la acequia hasta la cintura.

Más adelante, sus huellas daban un salto raro. Una zancada enorme, sin venir a cuento. Yo di mi zancada normal. Y metí el pie en un hoyo tapado por la nieve. Él **sabía** que había un hoyo. Yo solo veía una zancada larga.

—¡Haberme avisado! —le dije.

—¡Haber pisado donde pisé!

Hoy va de esto. Copiar a quien sabe parece lo más fácil del mundo. Tiene dos trampas. La primera es la acequia, y la segunda es el hoyo.

La carta se lee en menos de una hora. El sitio para partirla es el final de la Parte 3.

> **Lo que necesitas de antes**
>
> **De C4.1:** si algo sale bien 9 de cada 10 veces y hay que hacerlo dos veces seguidas, salen las dos 81 de cada 100. Se multiplica: 0,9 · 0,9.
>
> **De C7.6:** cuando la misma foto tiene dos respuestas buenas, la red contesta la media.
>
> **De P3.4:** una curva, fuera de donde tiene puntos, se inventa las cosas.
>
> **De P7.7:** una maestra que lo sabe todo enseña a una alumna que solo ve y toca. Mirando no basta. Hace falta que conduzca la alumna.

---

## Parte 1 · El muro

En P7.7, la alumna copiaba a la maestra casi clavado. El error era de 0,005. Y cuando le movían el cilindro, fallaba 31 de cada 100.

> **¿Cómo se puede copiar tan bien, y hacerlo tan mal?**

---

## Parte 2 · Una vez detrás de otra

### 2.1 · Un 98 no es un sobresaliente

Una alumna acierta **98** de cada 100 pasos. Matrícula de honor. Un viaje son 24 pasos.

Pongamos que un solo fallo la manda a la acequia, y que de la acequia no se sale. ¿Cuántos viajes acaba bien?

Tiene que acertar el primero **y** el segundo **y** el tercero… Se multiplica veinticuatro veces:

$$\text{viajes buenos} = \text{acierto}^{\,\text{pasos}}$$

Con dos pasos, 0,98 · 0,98 = 0,96. Con ocho, 0,85. Con veinticuatro, **0,62**.

*(El «Tu turno 1»: `acierto**pasos`. Los dos asteriscos son «elevado a».)*

| Acierta cada paso | En 24 pasos | En 100 |
|---|---|---|
| 999 de cada 1000 | 98 | 90 |
| 99 de cada 100 | 79 | 37 |
| **98 de cada 100** | **62** | **13** |
| 95 de cada 100 | 29 | 1 |

*(Viajes buenos, de cada 100.)*

Con un 98, uno de cada tres viajes acaba mal. Y si el viaje es de cien pasos, casi todos.

¿Y al revés? Si quieres que salgan bien 90 viajes de cada 100, ¿qué nota hace falta en cada paso? En 24 pasos, 99,6. En 100, **99,9**. Eso no lo saca nadie copiando.

> **La nota que saca copiando no te dice cómo conduce.** Por eso, en robótica, no se mira el error de la red. Se la deja hacer el viaje **entero**, y se cuentan los que acaban bien.

### 2.2 · ¿Y si supiera salir de la acequia?

La cuenta de antes es muy negra. Un fallo, y se acabó. El cuaderno lo avisa al final: no siempre es así. Muchas veces se puede volver.

Hice la cuenta. La misma alumna torpe, la del 98. Pero ahora, cuando se sale, en cada paso tiene **3 posibilidades de 10** de volver al camino:

![Los viajes que acaban bien, según los pasos que tengan. Las tres curvas de quien no sabe volver caen, más o menos deprisa. La de rayas, la del 98 que sabe volver, baja un poco al principio y se queda plana en el 94](imagenes/C7.7_paso_a_paso.png)

La de rayas. En 24 pasos, **94**. Y en 100 pasos, **94** también. No baja más.

Míralo bien, que es lo más importante de la carta. La que sabe volver **no nota lo largo que es el viaje**. Con 100 pasos le gana a la que acierta 999 de cada 1.000.

No hace falta no equivocarse. Hace falta saber volver.

Tú, sin ir más lejos, cuando andas por la calle, te sales de la línea recta en cada paso. Y no te has dado cuenta en tu vida.

---

## Parte 3 · Donde la maestra no pisa

### 3.1 · Todo blanco

¿Y por qué no sabe volver? Porque **nunca lo ha visto**. La maestra va siempre por el centro. De cómo se vuelve desde la acequia no hay ni una huella, y precisamente porque ella nunca acaba allí.

Vamos a verlo con la red más pequeña posible: una curva. Entra lo lejos que estás del centro. Sale cuánto corregir. La maestra lo hace fácil: corrige la **mitad**. ¿Estás 4 milímetros a la derecha? Vuelve 2.

La alumna ve 60 ejemplos, y copia:

![Lo que corrigen la maestra y la alumna según dónde estén. En la zona verde, donde hay huellas, van una encima de la otra. Fuera, la de la alumna se dobla](imagenes/C7.7_donde_no_hay_huellas.png)

En lo verde, donde hay huellas, es un **calco**.

Fuera se dobla. Vete a la izquierda, a −7. Habría que corregir 3,5, y ella corrige 1,9. En −8, **cero**. Ni se mueve. Y en −9 ya cambia de signo: está a la izquierda, y se empuja **más** a la izquierda.

Lo peor de todo es que no se entera. Dice su número con la misma cara.

### 3.2 · Cuánto pisa de lo conocido

¿Qué parte de los sitios que pisa la alumna había visto? Se cuentan los que caen entre el más pequeño y el más grande de los vistos:

*(El «Tu turno 2»: `np.mean((pisa > vistos.min()) & (pisa < vistos.max()))`. Cada comparación, en su paréntesis. Y la media de síes y noes es una proporción.)*

| Se desvía, más o menos | Sitios conocidos | Corregir la deja **peor** |
|---|---|---|
| 1 mm | 100 de cada 100 | 1 |
| 4 mm | 77 | 4 |
| 8 mm | 46 | **28** |

Con 8 milímetros de temblor, más de una de cada cuatro veces, **intentar arreglarlo lo empeora**. Y la manda más lejos. Donde sabe todavía menos. Es mi segundo pie.

### 3.3 · ¿Más huellas de mi padre?

Lo primero que se te ocurre: que mire más. El cuaderno dice que no lo arregla, porque caerían todas dentro de lo verde. Quise ver cuánto de verdad hay en eso. Le enseñé más y más ejemplos de la maestra, y conté cuántas veces corregir empeora:

| Ejemplos de la maestra | Empeora |
|---|---|
| 60 | 28 de cada 100 |
| 200 | 43 |
| 600 | 9 |
| 6.000 | 4 |
| 60.000 | 1 |

Con 200 hasta me salió peor: fuera de lo verde, la curva se dobla para donde le da la gana. Pero con muchísimos… **algo** arregla. Esta maestra tiembla un poco, y muy de vez en cuando pisa lejos. Mi padre también habría resbalado, si hubiéramos ido mil inviernos.

Ahora, la otra manera. Conduce **ella**, sesenta pasos. Se tuerce. Y en cada sitio, la maestra le dice: «yo, aquí, habría hecho esto». Estudia con todo junto. Y otra vez:

| Rondas | Ejemplos, en total | Empeora |
|---|---|---|
| Solo mirando | 60 | 34 de cada 100 |
| Conduce una vez | 120 | 9 |
| Dos | 180 | 4 |
| Tres | **240** | **2** |

*(Lo del medio, de 40 alumnas distintas. Las que se pasan los 240 ejemplos mirando se quedan en 17.)*

Con 240 lecciones, conduciendo, sabe más que con 6.000 mirando.

No es que las lecciones sean mejores. La maestra dice lo mismo de siempre: la mitad. Es que caen **donde hacían falta**.

> **Buen sitio para parar.** Un error pequeño lleva a un sitio nuevo, y en un sitio nuevo se falla más. Mirar enseña el camino. Conducir enseña a volver.

---

## Parte 4 · El hoyo tapado

### 4.1 · Lo que ella sabe y tú no

Segunda trampa. La maestra sabe el peso de la caja, porque se lo hemos chivado. Si pesa 1 kilo, aprieta con 10 newtons. Si pesa 3, con 30.

La alumna solo tiene ojos. Y **por fuera las dos cajas son iguales**. ¿Qué copia?

La media. Si hay una parte $p$ de cajas pesadas:

$$\text{copia} = p \cdot \text{pesada} + (1 - p) \cdot \text{ligera}$$

*(El «Tu turno 3»: `p * pesada + (1 - p) * ligera`.)*

Con una de cada cuatro: 0,25 · 30 + 0,75 · 10 = 15 newtons.

La ligera necesita entre 8 y 14. Con más, se abolla. La pesada, entre 24 y 36. Con menos, se cae:

| Pesan mucho | Aprieta con | Salen bien |
|---|---|---|
| Ninguna | 10 N | 100 |
| 1 de cada 10 | 12 N | 90 |
| **La mitad** | **20 N** | **0** |
| 9 de cada 10 | 28 N | 90 |
| Todas | 30 N | 100 |

Mitad y mitad. **Cero.** Ni una. La ligera, abollada, y la pesada, en el suelo.

Y no ha aprendido mal. Ha copiado **perfectamente** a alguien que decide con un dato que ella no tiene. Es aprender a cocinar mirando a tu abuela sin poder probar la sopa. Unas veces echa sal, y otras no. ¿Por qué? Porque la ha **probado**. Tú, por si acaso, echas media.

### 4.2 · Dos salidas

Una, **averiguarlo**. Levantar un poco y sentir el peso. La bombona de butano de P6.4.

Otra, escoger una maestra que no use nada que la alumna no pueda averiguar. En P7.7 hicimos eso. El sitio y el ancho se **ven**, y el agarre se **siente**.

Y hay que mirarlo con lupa. ¿Te acuerdas de los 8 milímetros? Al principio, la maestra cerraba la mano a menos de 3. La foto de la alumna no distingue 3 de 7. Así que, ante la **misma** foto, unas veces oía «cierra» y otras «no cierres». Copió la media: «cierra un poco». Que no es cerrar. No cogió **ni uno** de 96.

Tres milímetros. Ese era el hoyo.

> **Antes de poner a una red a copiar, pregúntate: con lo que ella ve, ¿se podría saber la respuesta?** Si no, más ejemplos no lo arreglan. Ni un millón.

---

## Parte 5 · La factura

¿Y no sería mejor que aprendiera **sola**, con premios, como en la etapa 5? Sin maestra, sin copiar. Hagamos la cuenta de lo que cuesta:

$$\text{horas} = \frac{\text{intentos} \cdot \text{pasos} \cdot \text{segundos por paso}}{3600}$$

*(El «Tu turno 4»: `intentos * pasos * segundos_por_paso / 3600`.)*

Un paso mirando, con foto, cuesta 16 milésimas de segundo en tu Raspberry. Sin foto, 6.

| Quién aprende | Viajes | Tarda |
|---|---|---|
| Ella sola, mirando | unos 50.000 | **5,3 horas** |
| La maestra, probando sin mirar | 2.000 | 4,8 minutos |
| La alumna, copiándola | 50 | 20 segundos |

(Los 50.000 son una estimación. Puede ser el doble o la mitad.)

Probar es lento. Mirar es caro. Y lo malo es hacer las dos cosas **a la vez**. Repartido, lo lento se hace sin mirar, y lo caro, solo cincuenta veces. Casi todas las manos robóticas que has visto en vídeos se entrenaron así.

---

## Parte 6 · El pulso de cien caminantes

¿Se puede superar a quien te enseña, solo copiando?

No. Como mucho, empatas. Pero hay un caso curioso.

Cien personas cruzan un prado nevado hacia el mismo árbol. Ninguna va recta. Una se va un poco a la derecha, otra a la izquierda. Y el camino que queda, el que han pisado entre todos… va **derecho** al árbol.

Si la maestra **tiembla**, unas veces a un lado y otras al otro, la alumna copia la media. Y en la media, los temblores se anulan:

$$\text{temblor} = \frac{\text{temblor de la maestra}}{\sqrt{n}}$$

*(El «Tu turno 5»: `temblor / np.sqrt(n)`. Es la raíz de siempre, la de C2.5.)*

La maestra debería mandar 10, y tiembla 4:

| Ejemplos | Tiembla la alumna |
|---|---|
| 1 | 4,0 |
| 4 | 2,0 |
| 16 | 1,0 |
| 64 | **0,5** |

Con 64 ejemplos tiene el pulso **ocho veces** más firme que quien la enseñó.

Pero solo se va lo que va a los **dos lados**. Si todos los caminantes tiran un poco hacia la izquierda porque sopla el viento, el camino sale torcido a la izquierda. Y con cien, y con mil. La alumna aprenderá a equivocarse hacia la izquierda, con un pulso perfecto.

---

## Parte 7 · ¿Y la cámara?

La cámara es la **razón** de todo este lío.

Si la mano supiera siempre dónde está cada cosa, con la maestra bastaba. Pero a un robot, en una fábrica, no le chiva nadie nada. Tiene que ver.

La maestra vive en el simulador, donde todo se sabe. La alumna es la que sale al mundo.

---

## Parte 8 · Los tropiezos de siempre

| Tropiezo | Qué pasa | Cómo es |
|---|---|---|
| Dar por buena la red porque su error es pequeño | En el viaje entero, se sale | Déjala conducir, y cuenta |
| Pedir más ejemplos de la maestra, y más | Todos por el mismo camino | Que conduzca la alumna |
| Una maestra que usa lo que la alumna no puede saber | Copia la media, y falla en todo | Quítaselo a la maestra, o dale a la alumna cómo averiguarlo |

---

## Parte 9 · Lo que está simplificado

**No todos los fallos son fatales.** Ya lo has visto en la Parte 2. Si puedes volver, la cuenta sale mucho mejor.

**La alumna copia números.** Se puede hacer que copie también **cuánto duda** la maestra. «Aquí, o por la derecha o por la izquierda, da igual». Así aprende antes.

**La maestra está siempre disponible.** Un programa contesta mil veces por segundo y no se queja. En el tema 10.3 corregirá alguien de verdad. Y cada corrección costará dinero.

---

## Parte 10 · Si algo se atasca

| Qué ves | Qué pasa |
|---|---|
| Los viajes buenos salen por encima de 1 | Has multiplicado por los pasos en vez de elevar. Son **dos** asteriscos |
| En el «Tu turno 2», un error largo sobre `ambiguous` | Entre las dos comparaciones va `&`, no `and` |
| Las horas salen enormes | Falta dividir entre 3.600 |

---

## Parte 11 · Las palabras de hoy

| Palabra | En una frase |
|---|---|
| Destilar una política | Pasar lo que sabe una red a otra, que la copia |
| Información privilegiada | Lo que sabe la maestra porque está en un simulador. El hoyo |
| Error acumulado | Un fallo pequeño lleva a un sitio nuevo, donde se falla más. La acequia |

El hoyo tapado vuelve en P7.8, cuando la mano tenga que **palpar** para saber. Y lo de que conduzca la alumna, en 10.3. Allí la maestra serás tú.

---

## Ahora, abre el cuaderno

| Apartado del cuaderno | En esta carta |
|---|---|
| ¿Te acuerdas? y 1. Taller | Recuadro del principio |
| 2. Una vez detrás de otra | Partes 1 y 2 |
| 3. Donde la maestra no pisa | Parte 3 |
| 4. Lo que la maestra sabe y la alumna no | Parte 4 |
| 5. ¿Y no sería mejor que aprendiera sola? | Parte 5 |
| 6. ¿Se puede superar a la maestra? | Parte 6 |
| 7. Y la cámara | Parte 7 |
| 8 y 9. Errores típicos y lo simplificado | Partes 8 y 9 |
| 10. Palabras nuevas | Parte 11 |

Hora y media, y cinco «Tu turno». El final del apartado 3 es el sitio para partirlo.

La imagen para llevarte: un niño en una acequia, y alrededor, todo blanco.

Despacio y sin miedo.

Un abrazo,<br>
tu abuelo

**P.D.** Al día siguiente, mi padre me puso a mí **delante**. «Abre tú», me dijo. Iba detrás, con las manos en los bolsillos. Me salí cuatro veces. Y las cuatro, sin tocarme: «Más a la derecha. Ahí. Sigue». Al llegar a la escuela sabía ir. Pero sobre todo, sabía **volver**. Si hoy algo se te resiste, será eso de elevar a 24. Coge la calculadora, pon 0,98, y dale al «por 0,98» veinticuatro veces. Se te va de las manos. De eso se trata.
