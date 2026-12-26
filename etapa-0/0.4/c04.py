"""El cuaderno C0.4: potencias, raíces, proporciones y porcentajes. Lo monta generar_cuadernos.py."""
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
abierta = [0] * 16
puno = [90, 0, 80, 50] * 3 + [10, 80, 40, 40]

def foto_de(postura):
    mujoco.mj_resetData(modelo, datos)
    mandar(postura)
    mujoco.mj_step(modelo, datos, nstep=1000)
    return foto()

def contar_pixeles(imagen, dedo):
    return int(es_del_color(imagen, dedo).sum())

def triangulo(imagen, a, b):
    plt.figure(figsize=(7, 5.25))
    plt.imshow(imagen)
    plt.plot([a[0], b[0]], [a[1], a[1]], color="white", linewidth=2, linestyle="--")
    plt.plot([b[0], b[0]], [a[1], b[1]], color="white", linewidth=2, linestyle="--")
    plt.plot([a[0], b[0]], [a[1], b[1]], color="yellow", linewidth=3)
    plt.plot([a[0], b[0]], [a[1], b[1]], "o", color="yellow", markersize=8)
    plt.text(b[0] - 6, (a[1] + b[1]) / 2, str(abs(b[1] - a[1])) + " filas", color="white", ha="right", va="center")
    plt.text((a[0] + b[0]) / 2, a[1] + 8, str(abs(b[0] - a[0])) + " columnas", color="white", ha="center", va="top")
    plt.axis("off")
    plt.show()

def mirar_desde(centimetros, dedo="indice"):
    """Un segundo ojo que mira de frente la yema de ese dedo, puesto a esa distancia de ella."""
    otro = mujoco.MjvCamera()
    otro.lookat = datos.geom(YEMAS[dedo]).xpos
    otro.distance = centimetros / 100
    otro.azimuth = camara.azimuth
    otro.elevation = camara.elevation
    fotografo.update_scene(datos, otro)
    return fotografo.render()

def distancia_de_verdad(dedo):
    fotografo.update_scene(datos, camara)
    ojo = (fotografo.scene.camera[0].pos + fotografo.scene.camera[1].pos) / 2
    return float(np.linalg.norm(ojo - datos.geom(YEMAS[dedo]).xpos)) * 100

print("Taller listo.")
'''

C = [md(r'''
# C0.4 · Potencias, distancias, proporciones y porcentajes

**Etapa 0, el taller. Cuaderno de ciencia.** Acompaña a P0.4, donde curaste tres programas y la mano escribió su diario.

## Qué vas a entender hoy

Cuatro herramientas de matemáticas del colegio, cada una con un trabajo de verdad en la mano:

| Herramienta | La pregunta que contesta hoy |
|---|---|
| **Potencias** | ¿De dónde sale el 255 que engañó al paciente 3? ¿Y por qué una mano no puede aprender probándolo todo? |
| **Raíces** | ¿Cuánto se ha movido una yema en la foto, en línea recta? |
| **Proporciones** | ¿Qué pasa con el tamaño de una yema cuando se aleja? |
| **Porcentajes** | ¿Es bueno acertar el 99 %? (La respuesta te va a sorprender.) |

Y las tres primeras juntas dan algo muy útil: **la mano sabrá a qué distancia tiene un dedo contando los píxeles de su yema**.

Hay cinco «✏ Tu turno» con corrector. Calcula entre hora y media y dos horas; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("Despeja la $x$: $3x + 4 = 19$.", "Primero quita el 4: $3x = 15$. Después divide entre 3: $x = 5$."),
    ("¿Qué hace un byte al pasarse de 255?", "Da la vuelta, como un cuentakilómetros, y vuelve a empezar desde 0."),
    ("¿Qué hace `with open(\"diario.json\") as archivo:`?", "Abre ese archivo para leerlo y lo cierra solo al terminar lo sangrado."),
]), md('''
## 1. Preparar el taller

El de siempre, con unas órdenes para medir. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + CORRECTOR + EXTRA, True), md(r'''
## 2. Potencias: multiplicar muchas veces por lo mismo

### 2.1. La idea

Multiplicar es una forma corta de sumar siempre lo mismo: $5 + 5 + 5 = 3 \cdot 5$. Una **potencia** es una forma corta de **multiplicar** siempre por lo mismo:

$$5 \cdot 5 \cdot 5 = 5^3$$

Se lee «cinco elevado a tres». El 5 es la **base**, lo que se repite; el 3 es el **exponente**, cuántas veces aparece. En Python, `5 ** 3`.

⚠️ El error más común: $5^3$ **no** es $5 \cdot 3$. Es $5 \cdot 5 \cdot 5 = 125$.

Dos potencias tienen nombre propio, porque se pueden dibujar. Elevar a 2 es **elevar al cuadrado**: un cuadrado de 4 de lado tiene $4^2 = 16$ casillas. Elevar a 3 es **elevar al cubo**: un cubo de 4 de lado tiene $4^3 = 64$ cubitos.

```text
   4² = 16       ■ ■ ■ ■
                 ■ ■ ■ ■
                 ■ ■ ■ ■
                 ■ ■ ■ ■
```
'''), code('''print(5 ** 3, "no es lo mismo que", 5 * 3)
print(4 ** 2, 4 ** 3)'''), md(r'''
### 2.2. De dónde sale el 256

En C0.2 quedó una pregunta pendiente: ¿por qué un byte admite 256 valores, y no 100 o 1000?

La memoria del ordenador está hecha de interruptores diminutos, que solo pueden estar **apagados o encendidos**. Cada uno se llama **bit**. Con un interruptor hay 2 posibilidades. ¿Y con dos? Por cada posición del primero, el segundo tiene las suyas: 2 × 2 = 4. **Cada interruptor que añades multiplica por dos**:

```text
 1 bit      0   1                                      2 posibilidades
 2 bits     00  01  10  11                             4
 3 bits     000 001 010 011 100 101 110 111            8
```

Un byte son 8 bits, así que admite $2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 2^8$ valores:
'''), code('''for bits in range(1, 9):
    print(bits, "bits →", 2 ** bits, "valores")'''), md(r'''
Ahí está: **256**. Empezando a contar por el 0, van del 0 al 255.

Y ya puedes calcular a mano por qué engañaron al paciente 3. Un píxel de la palma tenía 167 de rojo. El doble es 334, que no cabe en un byte. Da la vuelta: $334 - 256 = 78$. Es justo el número que salió.

### 2.3. Las potencias crecen a lo bestia

Sumar siempre lo mismo crece como una escalera. Multiplicar siempre por lo mismo crece como una avalancha. Y eso tiene una consecuencia enorme para nuestra mano.

Imagina que la mano quisiera aprender **probando todas sus posturas**. Seamos modestos: solo 10 posiciones por motor. Con un motor, 10 posturas. Con dos, 10 × 10 = 100. Con los 16, $10^{16}$. ¿Cuánto tardaría en probarlas todas en este ordenador? La celda mide lo que cuesta una postura y hace la cuenta:
'''), code('''inicio = time.perf_counter()
for _ in range(10):
    foto_de(puno)
segundos_por_postura = (time.perf_counter() - inicio) / 10

posturas = 10 ** 16
segundos_de_un_ano = 60 * 60 * 24 * 365
print("Una postura cuesta", con_coma(segundos_por_postura, 3), "segundos")
print("Posturas por probar:", posturas)
print("Tardaría", round(posturas * segundos_por_postura / segundos_de_un_ano), "años")'''), md(r'''
**Millones de años.** Y con solo 10 posiciones por motor.

Esta cuenta explica por qué existe este curso. Una mano no puede probarlo todo y elegir lo mejor: tiene que **sacar reglas de unos pocos ejemplos y usarlas donde nunca ha estado**. Es lo que hizo en P0.1 con 20 intentos, y es lo que significa aprender.

### 2.4. Las potencias de 10, el cero y los exponentes negativos

Mira qué pasa al bajar el exponente de uno en uno. En cada escalón se **divide entre 10**:

| Potencia | Vale | |
|---|---|---|
| $10^3$ | 1000 | |
| $10^2$ | 100 | ÷ 10 |
| $10^1$ | 10 | ÷ 10 |
| $10^0$ | **1** | ÷ 10 |
| $10^{-1}$ | 0,1 | ÷ 10 |
| $10^{-2}$ | 0,01 | ÷ 10 |
| $10^{-3}$ | 0,001 | ÷ 10 |

- **Cualquier número elevado a 0 da 1**, menos el propio 0, que es un caso aparte. Parece raro, pero es lo que toca si sigues la escalera.
- **Un exponente negativo no da un número negativo**: da uno pequeño. $10^{-3}$ es una milésima.

Un paso de MuJoCo, 0,002 segundos, son 2 milésimas: $2 \cdot 10^{-3}$. Python lo escribe `2e-3`: la `e` de los números raros que viste en Py0.1 es, sencillamente, «por 10 elevado a».

### 2.5. Al multiplicar, los exponentes se suman

$$2^3 \cdot 2^5 = \underbrace{2 \cdot 2 \cdot 2}_{3} \cdot \underbrace{2 \cdot 2 \cdot 2 \cdot 2 \cdot 2}_{5} = 2^{8}$$

No hay que memorizarlo: es contar cuántos doses hay. Solo vale si la **base es la misma**.
'''), code('''print(10 ** 0, 10 ** -3, 2e-3)
print(2 ** 3 * 2 ** 5, 2 ** 8)'''), *turno(r'''
Los sensores de muchos robots de verdad guardan cada medida en **2 bytes**, es decir, 16 bits. ¿Cuántos valores distintos caben? Escríbelo como potencia.
''', '''valores = ...
comprueba(valores, 256 * 256)''', ['''valores = 2 ** 16'''],
    "Cada bit multiplica por dos, y hay 16.",
    r"Son 65 536. Y es lo mismo que $2^8 \cdot 2^8$: los exponentes se suman, 8 + 8 = 16. Con una vuelta entera repartida en 65 536 trocitos, cada uno mide entre 5 y 6 milésimas de grado."), md(r'''
## 3. Raíces: deshacer una potencia

En C0.3 aprendiste que despejar es **deshacer** operaciones. ¿Cómo se deshace un cuadrado? Con la **raíz cuadrada**, $\sqrt{\ }$.

Un cuadrado tiene 16 casillas. ¿Cuánto mide su lado? 4, porque $4^2 = 16$. Se escribe $\sqrt{16} = 4$ y se lee «la raíz cuadrada de 16 es 4».

| Operación | Se deshace con |
|---|---|
| sumar | restar |
| multiplicar | dividir |
| **elevar al cuadrado** | **la raíz cuadrada** |

En Python, `np.sqrt(16)` (*square root*). También vale `16 ** 0.5`: elevar a un medio es otra forma de escribir la raíz.
'''), code('''print(float(np.sqrt(16)), 16 ** 0.5)
print(float(np.sqrt(2)))
print((-4) ** 2)'''), md(r'''
Dos detalles:

- **Casi ninguna raíz es exacta.** La de 2 tiene infinitas cifras decimales. Se redondea y listo.
- **El cuadrado se come el signo**: $(-4)^2$ también es 16, porque menos por menos es más. Por eso, un cuadrado nunca sale negativo, y en este curso se usa mucho para medir errores: da igual equivocarse por arriba que por abajo.
'''), md(r'''
## 4. Lo que ve la mano: medir distancias en la foto

### 4.1. El problema

La yema del índice pasa de un sitio de la foto a otro. ¿Cuánto se ha movido, **en línea recta**? Sabemos cuántas columnas y cuántas filas, pero no se ha movido ni solo de lado ni solo hacia arriba: ha ido en diagonal.
'''), code('''antes = buscar_yema(foto_de(abierta), "indice")
imagen = foto_de([60] + [0] * 15)
despues = buscar_yema(imagen, "indice")
print("Antes:", antes, "| después:", despues)
triangulo(imagen, antes, despues)'''), md(r'''
Mira la figura. Las dos líneas blancas forman una esquina recta, como la de un folio, y la amarilla la cierra. Es un **triángulo rectángulo**: uno con una esquina recta. Los dos lados que forman la esquina miden 26 columnas y 169 filas. Buscamos el lado largo.

### 4.2. El teorema de Pitágoras

Hace más de dos mil quinientos años ya se sabía esto: si dibujas un cuadrado sobre cada lado de un triángulo rectángulo, **los dos cuadrados pequeños juntos ocupan lo mismo que el grande**.

El caso más conocido tiene lados de 3, 4 y 5:

```text
 cuadrado de 3        cuadrado de 4          cuadrado de 5
   ■ ■ ■                □ □ □ □                ■ ■ ■ □ □
   ■ ■ ■                □ □ □ □                ■ ■ ■ □ □
   ■ ■ ■                □ □ □ □                ■ ■ ■ □ □
                        □ □ □ □                □ □ □ □ □
                                               □ □ □ □ □
     9          +         16           =          25
```

Si llamamos $a$ y $b$ a los lados cortos, y $d$ al largo:

$$a^2 + b^2 = d^2$$

Para despejar $d$ se deshace el cuadrado con la raíz:

$$d = \sqrt{a^2 + b^2}$$

Con la yema del índice, $a = 26$ y $b = 169$:
'''), code('''columnas = despues[0] - antes[0]
filas = despues[1] - antes[1]
distancia = float(np.sqrt(columnas ** 2 + filas ** 2))
print("columnas:", columnas, "| filas:", filas)
print("distancia en línea recta:", con_coma(distancia), "píxeles")'''), md(r'''
Unos 171 píxeles. Dos comprobaciones de sentido común, que conviene hacer siempre:

- La diagonal tiene que ser **más larga que cada lado** (171 es más que 169 y que 26) y **más corta que los dos juntos** (195). Cumple.
- Las columnas y las filas salen negativas, pero la distancia no. El cuadrado se ha comido el signo.

Esta cuenta la harás cientos de veces en el curso. Es la forma de responder con **un solo número** a «¿cómo de lejos está mi dedo de donde quiero que esté?», y reducir ese número es lo que hará la mano cuando aprenda a alcanzar cosas.
'''), *turno('''
Escribe la función que mide la distancia entre dos puntos cualesquiera de la foto. Cada punto es una lista `[columna, fila]`.
''', '''def distancia_en_la_foto(a, b):
    return ...

comprueba(distancia_en_la_foto([0, 0], [3, 4]), 5.0)
comprueba(distancia_en_la_foto([336, 284], [336, 205]), 79.0)
comprueba(distancia_en_la_foto([10, 20], [10, 20]), 0.0)''', [
    '''    return float(np.sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2))'''],
    "Resta las columnas, `b[0] - a[0]`, y eleva al cuadrado. Lo mismo con las filas. Suma los dos cuadrados, y la raíz de todo. Los paréntesis importan.",
    "La segunda prueba es un movimiento solo hacia arriba: entonces la distancia es, sin más, la diferencia de filas. La tercera, no moverse."), md(r'''
## 5. Proporciones: cuando dos cosas cambian juntas

### 5.1. Proporción directa: el doble, el doble

Si un kilo de naranjas cuesta 2 euros, dos kilos cuestan 4, y tres, 6. **Al doble de una cosa le toca el doble de la otra.** Eso es una **proporción directa**, y se reconoce porque al dividir una entre otra **sale siempre el mismo número**: 2 euros por kilo.

Ya has usado varias en el curso: segundos y pasos, grados y radianes. Con una proporción, un solo dato da todos los demás. Es la «regla de tres» del colegio: si 1000 pasos son 2 segundos, ¿cuántos pasos son 5 segundos?

$$\frac{1000}{2} = \frac{x}{5} \quad\Rightarrow\quad x = \frac{1000}{2} \cdot 5 = 2500$$

### 5.2. ¿Y el tamaño de una yema al alejarse?

Lo lejano se ve más pequeño. Pero ¿cuánto más? Hagamos el experimento. Un segundo ojo mira de frente la yema del índice desde 20, 40 y 80 centímetros: cada vez, **el doble de lejos**.
'''), code('''foto_de(abierta)
fotos = []
print("distancia | píxeles de la yema")
for centimetros in [20, 40, 80]:
    imagen = mirar_desde(centimetros)
    fotos.append(imagen)
    print(f"{centimetros:>6} cm | {contar_pixeles(imagen, 'indice'):>6}")
mediapy.show_images(fotos, titles=["a 20 cm", "a 40 cm", "a 80 cm"], width=300)'''), md(r'''
Adivina la regla antes de seguir. ¿Al doble de lejos, la mitad de píxeles?

No: **la cuarta parte**, más o menos. De unos 3300 a unos 800, y de ahí a unos 200. ¿Por qué cuatro y no dos?

Porque una mancha en la foto tiene **ancho y alto**. Al doble de lejos, se ve la mitad de ancha **y** la mitad de alta. Y la mitad de la mitad es un cuarto:

```text
   de cerca          el doble de lejos
   ■ ■ ■ ■              ■ ■
   ■ ■ ■ ■              ■ ■
   ■ ■ ■ ■
   ■ ■ ■ ■
   4 × 4 = 16          2 × 2 = 4
```

Al triple de lejos, tres veces más estrecha y tres más baja: $3^2 = 9$ veces menos píxeles. En general, al alejarse $k$ veces, los píxeles se dividen entre $k^2$. Se dice que **son inversamente proporcionales al cuadrado de la distancia**. «Inversamente», porque cuando una crece, la otra baja.

¿Hay algo que no cambie, como los «2 euros por kilo»? Sí: **los píxeles multiplicados por la distancia al cuadrado**.
'''), code('''for centimetros in [20, 30, 40, 60, 80, 100]:
    pixeles = contar_pixeles(mirar_desde(centimetros), "indice")
    print(f"{centimetros:>4} cm | {pixeles:>5} píxeles | píxeles × distancia² = {pixeles * centimetros ** 2}")'''), md(r'''
Los píxeles van de más de 3000 a poco más de 100, y la última columna **casi no se mueve**: alrededor de 1 300 000. Las pequeñas diferencias vienen sobre todo de los píxeles del borde, que no se pueden contar a medias.

> **Para recordar:** en una proporción directa, al dividir sale siempre lo mismo. Con el tamaño en una foto, lo que se conserva son los píxeles por la distancia **al cuadrado**.
'''), *turno('''
Una pelota ocupa 900 píxeles cuando está a 50 cm de la cámara. ¿Cuántos ocupará a 150 cm? Escribe la cuenta.
''', '''pixeles = ...
comprueba(pixeles, 100)''', ['''pixeles = 900 / 3 ** 2'''],
    "¿Cuántas veces más lejos está? Ese número, al cuadrado, es entre cuánto se dividen los píxeles.",
    "Está 3 veces más lejos, así que ocupa 9 veces menos: 100. En `900 / 3 ** 2`, la potencia va antes que la división."), md(r'''
## 6. Lo que ve la mano: ¿a qué distancia está mi dedo?

### 6.1. Despejar la distancia

Ahora se juntan las tres herramientas. Si $n$ son los píxeles y $d$ la distancia, acabas de ver que $n \cdot d^2$ es siempre igual. La mano mide una vez, con una distancia conocida: a $d_0$ centímetros vio $n_0$ píxeles. (El cero pequeño solo es parte del nombre: «los de referencia»). Entonces, en cualquier otro momento:

$$n \cdot d^2 = n_0 \cdot d_0^2$$

Queremos la $d$. De fuera hacia dentro, como en C0.3:

1. Divide los dos lados entre $n$: $\quad d^2 = d_0^2 \cdot \dfrac{n_0}{n}$
2. Deshaz el cuadrado con la raíz: $\quad d = d_0 \cdot \sqrt{\dfrac{n_0}{n}}$

**Contando píxeles se sabe la distancia.** Sin cinta métrica y con un solo ojo.
'''), *turno('''
Escribe esa ecuación en Python, redondeada a 1 decimal. La referencia es la distancia de 40 cm. Las tres últimas líneas la prueban con distancias que la mano no ha usado.
''', '''foto_de(abierta)
d0 = 40
n0 = contar_pixeles(mirar_desde(40), "indice")

def distancia_deducida(n):
    return ...

comprueba(distancia_deducida(n0), 40.0)
comprueba(distancia_deducida(n0 / 4), 80.0)
for centimetros in [25, 55, 70]:
    n = contar_pixeles(mirar_desde(centimetros), "indice")
    print("Está a", centimetros, "cm, y la mano deduce:", distancia_deducida(n))''', ['''    return round(d0 * float(np.sqrt(n0 / n)), 1)'''],
    "`np.sqrt(...)` es la raíz, y dentro va una división. Fuera, multiplica `d0`. Y todo eso, dentro de `round(..., 1)`.",
    "La segunda prueba es la del apartado 5: con la cuarta parte de los píxeles, el doble de lejos."), md(r'''
Se equivoca en menos de 1 centímetro. **La mano sabe a qué distancia tiene el dedo con solo mirarlo**, y nadie le ha dado esa distancia: la ha deducido de cuánto ocupa.

Tú también lo haces. Cuando ves venir un coche, nadie te dice a cuántos metros está: sabes el tamaño que tiene un coche, y ves cuánto ocupa.

### 6.2. ⚠️ Dónde falla, y por qué

Ahora con el ojo de siempre de la mano, el fijo, que lo ve todo desde un lado. La referencia será la mano abierta, donde la distancia de verdad entre el ojo y la yema se puede consultar en el simulador. ¿Acertará al mover el dedo?
'''), code('''n0 = contar_pixeles(foto_de(abierta), "indice")
d0 = distancia_de_verdad("indice")
casos = {"abierta": abierta, "índice a 45": [45] + [0] * 15, "índice a 90": [90] + [0] * 15, "puño": puno}
print("       postura | píxeles | distancia deducida | distancia de verdad")
for nombre in casos:
    n = contar_pixeles(foto_de(casos[nombre]), "indice")
    deducida = d0 * float(np.sqrt(n0 / n))
    print(f"{nombre:>14} | {n:>7} | {con_coma(deducida):>15} cm | {con_coma(distancia_de_verdad('indice')):>16} cm")'''), md(r'''
Con el índice a 90 grados casi acierta, y a 45 falla unos cuatro centímetros y medio: con esta ecuación, la mano no puede saber cuál de los dos casos le ha tocado. Y en el puño, el disparate: **cree que su dedo está a más de dos metros**, cuando está a 44 centímetros.

La ecuación no está mal. Lo que falla es lo que **da por supuesto**:

1. **Que se ve la yema entera.** En el puño asoman solo 34 píxeles entre los dedos. La mano razona «si se ve tan pequeña, tiene que estar lejísimos». Pero no está lejos: está **tapada**.
2. **Que la yema se ve siempre del mismo lado.** Es más larga que ancha; al girar el dedo enseña más o menos superficie, sin haberse movido de sitio.

En el experimento del apartado 5 las dos cosas se cumplían, porque solo se movía la cámara. **Toda ecuación tiene letra pequeña**, y hay que saber cuál es antes de fiarse.

¿Cómo lo resuelven los robots de verdad? Con dos cámaras, como tus dos ojos; con cámaras que miden la distancia directamente; o con una red que aprende a tener en cuenta el giro y lo que está tapado. Todo eso llega en el curso: la geometría de la cámara, en el tema 2.4.
'''), md(r'''
## 7. Porcentajes

### 7.1. De cada cien

Un **porcentaje** es una proporción con el total puesto en 100. «El 25 %» significa «25 de cada 100». Sirve para comparar cosas de tamaños distintos: acertar 27 de 30 y acertar 45 de 50 es lo mismo, el 90 %.

$$\text{porcentaje} = \frac{\text{parte}}{\text{total}} \cdot 100$$

Y al revés, para hallar una parte: el 90 % de 30 es $30 \cdot 0{,}90 = 27$. «Por ciento» quiere decir, literalmente, «dividido entre cien».
'''), code('''print(27 / 30 * 100, 45 / 50 * 100)
print("El JPG de P0.4 ocupaba el", con_coma(16104 / 60411 * 100, 0), "% de lo que ocupa el PNG")'''), md(r'''
### 7.2. Error absoluto y error relativo

El dedo se queda a 1 grado de su orden. ¿Es mucho? **Depende.** Si le pediste 60, casi nada. Si le pediste 2, se ha quedado a medias.

- **Error absoluto:** cuánto te equivocas, en sus unidades. 1 grado.
- **Error relativo:** qué parte es de lo que querías. $1/60$ es el 1,7 %; $1/2$, el 50 %.

Muchos hitos del curso piden un error relativo, como «coincide con un 1 % de margen».

### 7.3. Los porcentajes no se deshacen solos

⚠️ Algo sube un 50 % y después baja un 50 %. ¿Se queda igual?
'''), code('''precio = 100
precio = precio * 1.50
print("Tras subir un 50 %:", precio)
precio = precio * 0.50
print("Tras bajar un 50 %:", precio)'''), md(r'''
No. El segundo 50 % se calcula sobre 150, no sobre 100. **Un porcentaje siempre es «de algo»**: pregunta de qué.

### 7.4. Acertar el 99 % y no servir para nada

Este es el error más importante del cuaderno, y lo cometen profesionales. Te presento un buscador de yemas nuevo. Mira cada píxel y dice si es de la yema roja. Acierta más del 99 % de los píxeles. ¿Te lo quedas?
'''), code('''def buscador_maravilloso(rojo, verde, azul):
    return False

imagen = foto_de(abierta)
de_la_yema = contar_pixeles(imagen, "indice")
total = 360 * 480
aciertos = total - de_la_yema
print("Píxeles de la foto:", total, "| de la yema:", de_la_yema)
print("El buscador acierta el", con_coma(aciertos / total * 100, 2), "% de los píxeles")'''), md(r'''
Es un buscador que dice **siempre que no**. No encontrará una yema jamás. Pero como la yema es menos del 1 % de la foto, al decir «no» acierta en todo lo demás.

**Cuando lo que buscas es raro, un porcentaje de aciertos altísimo puede no significar nada.** La pregunta buena no es «¿qué parte de los píxeles acierta?», sino «**de los que eran yema, ¿cuántos ha encontrado?**». Aquí, cero de unos mil quinientos: el 0 %.

Te lo encontrarás siempre que alguien te venda un robot «con un 99 % de acierto». Pregunta: ¿el 99 % **de qué**? ¿Y qué acertaría uno que dijera siempre lo mismo?
'''), *turno('''
Una mano intenta coger 40 vasos: 38 los coge bien, y 2 se le rompen. En la fábrica pasan 5000 vasos al día. Con ese mismo porcentaje de fallos, ¿cuántos vasos rompería cada día?
''', '''porcentaje_de_fallos = ...
rotos_al_dia = ...
comprueba(porcentaje_de_fallos, 5)
comprueba(rotos_al_dia, 250)''', ['''porcentaje_de_fallos = 2 / 40 * 100''', '''rotos_al_dia = 5000 * porcentaje_de_fallos / 100'''],
    "La parte son los 2 rotos y el total, los 40. Después, ese porcentaje de 5000.",
    "Un 95 % de acierto suena muy bien y son 250 vasos rotos al día. Por eso en la industria se piden cifras como el 99,9 %. El hito del vaso, en el tema 7.4, pide 9 de cada 10: es un buen comienzo, no una fábrica."), md(r'''
## 8. Errores típicos

| Error | Ejemplo mal hecho | Cómo es |
|---|---|---|
| Confundir potencia con multiplicación | $5^3 = 15$ | $5 \cdot 5 \cdot 5 = 125$ |
| Creer que un exponente negativo da negativo | $10^{-3} = -1000$ | $0{,}001$ |
| Repartir la raíz en una suma | $\sqrt{9 + 16} = 3 + 4 = 7$ | Primero se suma: $\sqrt{25} = 5$ |
| Olvidar el cuadrado con los tamaños | «El doble de lejos, la mitad de píxeles» | La cuarta parte |
| Sumar porcentajes de cosas distintas | «+50 % y −50 %, igual» | Cada uno es de su total |
| Fiarse de un acierto alto | «99 %: perfecto» | ¿De qué? ¿Y cuánto acierta uno que dice siempre lo mismo? |
'''), md(r'''
## 9. Qué está simplificado

- **La regla de los píxeles y la distancia** es exacta para algo pequeño y visto de frente en el centro de la foto. Cerca de los bordes, o muy de cerca, se desvía un poco. La razón se ve en el tema 2.4.
- **Las raíces** se han usado solo para el cuadrado. También hay raíz cúbica, que deshace el cubo.
- **Los años que tardaría la mano** suponen que prueba las posturas de una en una en este ordenador. Con miles de manos simuladas a la vez se va muchísimo más deprisa, y aun así no se acerca.
- **Pitágoras** se ha contado con un dibujo, no se ha demostrado. Con un caso, 3, 4 y 5, no se demuestra nada: solo se ilustra.
'''), md(r'''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `contar_pixeles(imagen, dedo)` | Cuántos píxeles son del color de esa yema, con la misma regla de siempre |
| `triangulo(imagen, a, b)` | Dibuja sobre la foto los dos lados y la diagonal entre dos puntos |
| `mirar_desde(centimetros, dedo)` | Crea un segundo ojo a esa distancia de la yema, mirándola de frente, y devuelve su foto. MuJoCo mide en metros: por eso divide entre 100 |
| `distancia_de_verdad(dedo)` | Pregunta al simulador dónde está el ojo y dónde está la yema, y calcula la distancia con Pitágoras, pero con tres lados en lugar de dos: ancho, alto y fondo. `np.linalg.norm` hace esa cuenta |
'''), md(r'''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Potencia | Multiplicar un número por sí mismo varias veces: $2^3 = 2 \cdot 2 \cdot 2$ |
| Base y exponente | Lo que se multiplica, y cuántas veces aparece |
| Bit | Un interruptor de la memoria: 0 o 1. Ocho hacen un byte |
| Raíz cuadrada | Lo que deshace un cuadrado: $\sqrt{16} = 4$ |
| Triángulo rectángulo | El que tiene una esquina recta |
| Teorema de Pitágoras | $a^2 + b^2 = d^2$: da la distancia en línea recta |
| Proporción directa | Al doble de una cosa, el doble de la otra |
| Proporción inversa al cuadrado | Al doble de una, la cuarta parte de la otra |
| Error absoluto y relativo | Cuánto te equivocas, y qué parte es de lo que querías |
| Porcentaje | Una parte de cada cien, siempre **de algo** |

**Has terminado el tema 0.4.** **Sigue en Py0.5a**: tablas de números, fotos y gráficas. Con ellas, en P0.5, la mano hará su primer retrato completo: los 16 motores, y qué ve la cámara de cada uno.
''')]
