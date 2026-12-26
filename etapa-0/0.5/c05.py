"""El cuaderno C0.5: funciones, gráficas y la pendiente. Lo monta generar_cuadernos.py."""
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
ROJO, GRIS, AZUL = "#d42020", "#8a949c", "#1f6fd6"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#e3e6e8", "axes.edgecolor": "#8a949c", "font.size": 10, "axes.axisbelow": True})

def yema_con(orden):
    """Mueve el nudillo del índice a esa orden y devuelve [columna, fila] de su yema."""
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", float(orden))
    mujoco.mj_step(modelo, datos, nstep=1000)
    return buscar_yema(foto(), "indice")

def fila_de(orden):
    return yema_con(orden)[1]

def la_curva(cuadro=None):
    """La gráfica de siempre: 15 posturas entre -15 y 125 grados."""
    ordenes = list(range(-15, 126, 10))
    cuadro = cuadro or plt.gca()
    cuadro.plot(ordenes, [fila_de(o) for o in ordenes], color=ROJO, linewidth=2)
    cuadro.set_ylabel("fila de la foto")

def dibujar_rectas(rectas):
    plt.figure(figsize=(6, 4))
    x = np.array([-4, 4])
    for (m, b), color in zip(rectas, [AZUL, ROJO, "#0f8a5f", GRIS]):
        plt.plot(x, m * x + b, color=color, linewidth=2)
        plt.text(4.1, 4 * m + b, "m = " + con_coma(m) + ", b = " + con_coma(b), color="#333", va="center")
    plt.axhline(0, color=GRIS, linewidth=1)
    plt.axvline(0, color=GRIS, linewidth=1)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.show()

def curva_y_pendientes(ordenes, filas, pendientes):
    figura, (arriba, abajo) = plt.subplots(2, 1, figsize=(7, 6.5), sharex=True)
    arriba.plot(ordenes, filas, color=ROJO, linewidth=2, marker="o")
    arriba.invert_yaxis()
    arriba.set_ylabel("fila de la foto")
    arriba.set_title("Dónde se ve la yema")
    for i in range(len(pendientes)):
        abajo.plot([ordenes[i], ordenes[i + 1]], [pendientes[i]] * 2, color=AZUL, linewidth=3)
        abajo.text((ordenes[i] + ordenes[i + 1]) / 2, pendientes[i] + 0.15, con_coma(pendientes[i]), ha="center", fontsize=9,
                   bbox=dict(facecolor="white", edgecolor="none", pad=1))
    abajo.axhline(0, color=GRIS, linewidth=1)
    abajo.set_ylim(-3.6, 1.2)
    abajo.set_ylabel("filas por grado")
    abajo.set_xlabel("orden (grados)")
    abajo.set_title("La pendiente de cada tramo")
    plt.tight_layout()
    plt.show()

print("Taller listo.")
'''

C = [md(r'''
# C0.5 · Funciones, gráficas y pendientes

**Etapa 0, el taller. Cuaderno de ciencia.** Acompaña a P0.5, donde la mano hizo su retrato.

## Qué vas a entender hoy

En P0.5 viste dos dibujos del mismo motor: lo que **siente** era una recta, y lo que **ve**, una curva. Hoy aprendes a leer esos dibujos como los lee un ingeniero:

1. Qué es una **función**, y por qué ya llevas escritas muchas.
2. Qué cuenta una **recta**, con solo dos números.
3. Qué es la **pendiente**, y por qué dice dónde la mano se ve bien a sí misma y dónde casi no se ve.
4. Cómo elegir la **mejor recta** para unos datos. Es, en pequeño, lo que hace una red neuronal al aprender.
5. Cómo **acertar entre dos recuerdos**: lo que le faltaba al retrato de P0.5.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 5 es buen sitio para parar.
'''), recuerda([
    ("Despeja la $x$: $20 = 5 + 3x$.", "Quita el 5: $15 = 3x$. Divide entre 3: $x = 5$."),
    ("¿Por qué los errores se elevan al cuadrado?", "Porque el cuadrado se come el signo: da igual pasarse que quedarse corto. Y además castiga más los errores grandes."),
    ("En el retrato de P0.5, ¿qué motor no se veía moverse?", "El giro del pulgar, con el pulgar recto. El sensor lo notaba; la cámara, no."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + CORRECTOR + EXTRA, True), md(r'''
## 2. Qué es una función

### 2.1. Una máquina con entrada y salida

Una **función** es una máquina: metes algo por un lado y sale algo por el otro. Con una condición: **a la misma entrada le toca siempre la misma salida**.

```text
        orden                                    fila
          60    ──►  [  la mano y su cámara  ]  ──►   115
```

Ya las conoces de Python: `def` crea una, los parámetros son la entrada, y `return` da la salida. En matemáticas se escribe más corto:

$$\text{fila} = f(\text{orden})$$

Se lee «la fila es efe de la orden». La $f$ es el nombre de la máquina, y entre paréntesis va lo que le metes. ⚠️ $f(60)$ **no** es «$f$ por 60»: es «lo que sale de la máquina $f$ al meterle 60».

En el taller, esa máquina se llama `fila_de`. Pero no es una cuenta: para contestar, **mueve la mano y la mira**.
'''), code('''print("f(0)  =", fila_de(0))
print("f(60) =", fila_de(60))
print("f(60) =", fila_de(60), " ← misma entrada, misma salida")'''), md(r'''
¿Te suena la regla de C0.1? $s_{t+1} = f(s_t, a_t)$. Ahora se lee entera: una máquina llamada $f$, con **dos** entradas, cómo está el mundo y qué orden das; y una salida, cómo estará después. El simulador es una función.

### 2.2. Tres maneras de contar una función

| Manera | Qué es | Bueno | Malo |
|---|---|---|---|
| **Una tabla** | Unas cuantas parejas de entrada y salida | Son datos de verdad | Solo dice lo que has medido |
| **Una gráfica** | Esas parejas, dibujadas | Se entiende de un vistazo | No es exacta |
| **Una fórmula** | Una cuenta que da la salida | Contesta a cualquier entrada | Hay que encontrarla, y puede ser mentira fuera de su zona |

Aprender, para una mano, es **pasar de la tabla a algo que funcione como una fórmula**: de lo vivido a lo que nunca se ha vivido.

### 2.3. Cómo se dibuja

Cada pareja es un punto. La entrada dice cuánto ir hacia la derecha; la salida, cuánto subir. Se dibujan unos cuantos y se unen:
'''), code('''ordenes = [0, 30, 60, 90]
filas = [fila_de(orden) for orden in ordenes]
print("Las parejas:", list(zip(ordenes, filas)))

plt.figure(figsize=(6, 4))
la_curva()
plt.plot(ordenes, filas, "o", color=ROJO, markersize=9)
for orden, fila in zip(ordenes, filas):
    plt.text(orden + 5, fila + 14, "(" + str(orden) + ", " + str(fila) + ")")
plt.gca().invert_yaxis()
plt.xlabel("orden (grados)")
plt.show()'''), md(r'''
Los cuatro puntos gordos son las cuatro parejas; la línea une otras quince que mide la celda por su cuenta.

⚠️ **Ojo con el eje vertical.** En las matemáticas del colegio, los números crecen hacia **arriba**. En una foto, las filas crecen hacia **abajo**, y por eso aquí el eje está dado la vuelta. En los apartados 3 y 4, los ejes son los del colegio.
'''), md(r'''
## 3. La recta: una función con dos números

### 3.1. El taxi

Un taxi cobra 3 euros por subirte y 2 euros por cada kilómetro. ¿Cuánto cuesta un viaje de $x$ kilómetros?

$$y = 2x + 3$$

Al dibujarla sale una **línea recta**, y sus dos números dicen todo de ella:

| Número | En el taxi | En la gráfica |
|---|---|---|
| El que multiplica a la $x$, $m = 2$ | Lo que cuesta **cada kilómetro más** | La **pendiente**: cuánto sube por cada paso a la derecha |
| El que se suma, $b = 3$ | Lo que cuesta **subirse** | La altura cuando $x = 0$ |

Toda recta es $y = m \cdot x + b$, con sus propios $m$ y $b$. Mira cuatro:
'''), code('dibujar_rectas([(1, 0), (2, 0), (-1, 0), (0, 6)])'), md(r'''
- $m = 1$ y $m = 2$: las dos suben; la segunda, el doble de deprisa.
- $m = -1$: **baja**. Pendiente negativa significa «cuando una crece, la otra disminuye».
- $m = 0$: **plana**. Metas lo que metas, sale lo mismo.

Cambia los números de la celda y juega un poco. Las cuatro parejas son $(m, b)$.

### 3.2. Calcular la pendiente

Con dos puntos basta. Es lo que sube dividido entre lo que avanza:

$$m = \frac{\text{subida}}{\text{avance}} = \frac{y_2 - y_1}{x_2 - x_1}$$

Los números pequeños solo dicen cuál de los dos puntos es. ¿Te suena la cuenta? Es la de la **velocidad** de C0.3: lo que ha cambiado, dividido entre lo que ha tardado. Y los `grados_por_fila` que calculaste allí también eran una pendiente.

Una vez tienes $m$, la $b$ se despeja metiendo uno de los puntos en la ecuación: $b = y_1 - m \cdot x_1$.
'''), *turno('''
Otro taxi, y no sabes su tarifa. Un viaje de 10 km costó 19 euros, y uno de 30 km, 49. Calcula cuánto cobra por kilómetro, `m`, y por subirte, `b`.
''', '''m = ...
b = ...
comprueba(m, 1.5)
comprueba(b, 4)''', ['''m = (49 - 19) / (30 - 10)''', '''b = 19 - 1.5 * 10'''],
    "La subida son los euros de más; el avance, los kilómetros de más. Para la `b`, coge el primer viaje: 19 = m · 10 + b.",
    "30 euros más por 20 kilómetros más: 1,5 euros por kilómetro. De los 19 euros del primer viaje, 15 son kilómetros; los otros 4, la bajada de bandera.", titulo="La tarifa escondida"), md(r'''
### 3.3. Lo que siente la mano es una recta

En P0.5, la gráfica de orden y sensor era una recta. ¿Qué $m$ y qué $b$ tiene?
'''), code('''yema_con(0)
en_0 = angulo_real("indice")
yema_con(90)
en_90 = angulo_real("indice")

m = (en_90 - en_0) / 90
b = en_0
print("Sensor a 0:", con_coma(en_0), "| sensor a 90:", con_coma(en_90))
print("sensor =", con_coma(m, 3), "· orden", con_coma(b))'''), md(r'''
Casi $m = 1$ y casi $b = 0$. Una mano perfecta tendría justo eso, «sensor = orden». La nuestra se queda un grado y medio corta al principio, porque el dedo pesa, y lo va recuperando a medida que se levanta.

> **Para recordar:** $y = mx + b$. La $m$ es la pendiente, lo que cambia la salida por cada paso de la entrada. La $b$, dónde empieza.
'''), md(r'''
## 4. Lo que ve la mano: la pendiente cambia

### 4.1. Una pendiente para cada tramo

Lo que ve la cámara no es una recta, así que no tiene **una** pendiente. Pero entre cada dos puntos vecinos del retrato sí se puede calcular. Volvemos a hacer el barrido del nudillo del índice, con las mismas 10 órdenes de P0.5:
'''), code('''ordenes = np.linspace(MINIMOS[0], MAXIMOS[0], 10)
filas = np.array([fila_de(orden) for orden in ordenes])
print("órdenes:", ordenes.round(1))
print("filas:  ", filas)'''), *turno('''
Calcula la pendiente del tramo que va de la posición 3 a la posición 4 de la tabla, redondeada a 2 decimales. Antes de ejecutar, decide el **signo**: al aumentar la orden, ¿el número de fila sube o baja?
''', '''pendiente = ...
comprueba(pendiente, round(float(np.diff(filas)[3] / np.diff(ordenes)[3]), 2))''', [
    '''pendiente = round(float((filas[4] - filas[3]) / (ordenes[4] - ordenes[3])), 2)'''],
    "Lo que cambia la fila, entre lo que cambia la orden. Todo dentro de `round(float(...), 2)`.",
    "Sale negativa: la yema sube en la foto, y arriba están los números pequeños. Más de 3 filas por cada grado.", titulo="Un tramo"), md('''
Y ahora todos los tramos a la vez, con `np.diff`, que ya conoces de P0.5:
'''), code('''pendientes = np.diff(filas) / np.diff(ordenes)
curva_y_pendientes(ordenes, filas, pendientes)'''), md(r'''
Lee las dos juntas, de izquierda a derecha:

- **Donde la curva está más empinada**, hacia los 40 grados, la pendiente es mayor en tamaño: más de 3 filas por grado.
- **Donde la curva se aplana**, pasados los 100, la pendiente es casi 0.
- **Al final cambia de signo.** La curva ha dado la vuelta: la yema, en vez de subir en la foto, baja.

La pendiente es la respuesta a una pregunta muy concreta: **si muevo el dedo un grado más, ¿cuánto lo noto en la foto?**

### 4.2. Para qué le sirve a la mano

La cámara no distingue menos de un píxel. Así que, si por cada grado la yema se mueve 3 filas, la mano puede notar movimientos de **un tercio de grado**. ¿Y en el tramo donde la pendiente es de solo 0,2 filas por grado?
'''), *turno('''
Escribe la función que dice cuántos grados tiene que moverse el dedo para que la yema cambie **una** fila. La pendiente puede ser negativa, pero los grados que buscamos son siempre positivos.
''', '''def grados_por_pixel(pendiente):
    return ...

comprueba(grados_por_pixel(2), 0.5)
comprueba(grados_por_pixel(-4), 0.25)
if grados_por_pixel(1) is not ...:
    for i in range(9):
        print(f"entre {con_coma(ordenes[i]):>5} y {con_coma(ordenes[i + 1]):>5}: un píxel son {con_coma(grados_por_pixel(pendientes[i]), 2)} grados")''', [
    '''    return 1 / abs(pendiente)'''],
    "Si 2 filas son 1 grado, 1 fila es medio grado: 1 / 2. Y quita el signo con `abs`.",
    "La unidad se da la vuelta: de «filas por grado» a «grados por fila». Es lo que hacías en C0.3.", titulo="¿Qué nota la cámara?"), md(r'''
En el centro, un píxel son unas tres décimas de grado: la mano se ve **muy fina**. Entre 95 y 112 grados, un píxel son más de 5 grados: el dedo puede moverse bastante **sin que la cámara se entere**.

El caso extremo es el «motor invisible» de P0.5: su pendiente es prácticamente cero en todo el recorrido.

Esto no es una curiosidad. Cuando un ingeniero decide dónde poner la cámara de un robot, busca justo eso: que en la zona donde trabaja la mano, **las pendientes sean grandes**. Y cuando la mano aprenda sola, le costará mucho aprender donde la pendiente es casi cero, porque haga lo que haga verá lo mismo.

> **Para recordar:** la pendiente mide cuánto se nota un cambio. Pendiente grande, se ve fino. Pendiente cero, a ciegas.
'''), md(r'''
## 5. De cerca, toda curva parece una recta

Mira la misma curva dos veces: entera, y con una lupa entre 40 y 50 grados.
'''), code('''figura, (entera, lupa_) = plt.subplots(1, 2, figsize=(10, 4))
la_curva(entera)
entera.axvspan(40, 50, color="#cfe0f7")
entera.set_title("La curva entera")
cerca = list(range(40, 51))
lupa_.plot(cerca, [fila_de(o) for o in cerca], color=ROJO, linewidth=2, marker="o")
lupa_.set_title("Con lupa, entre 40 y 50")
for cuadro in [entera, lupa_]:
    cuadro.invert_yaxis()
    cuadro.set_xlabel("orden (grados)")
plt.tight_layout()
plt.show()'''), md(r'''
A la derecha, los puntos están casi en línea recta. Es como la Tierra: es redonda, y tu calle parece plana. **Si te acercas lo suficiente, cualquier curva suave se puede tratar como una recta.** (Los saltitos que quedan son del redondeo: la cámara solo da filas enteras.)

Esta idea sostiene medio curso. En el tema 1.1 le pondremos nombre: la pendiente «de tan cerca que ya no se puede más» se llama **derivada**. Y en la etapa 3 es lo que le dirá a la red en qué dirección corregirse.
'''), md(r'''
## 6. Al revés no siempre se puede

La máquina $f$ va de la orden a la fila. La mano necesita ir **al revés**: «quiero la fila 57, ¿qué orden doy?». Eso se llama la función **inversa**. ¿Existe?
'''), code('''for orden in [95, 120]:
    print("orden", orden, "→ la yema se ve en [columna, fila] =", yema_con(orden))'''), md(r'''
**La misma fila con dos órdenes distintas.** Si la mano solo mira la fila, la pregunta «¿qué orden da la fila 57?» tiene dos respuestas, y una función no puede tener dos salidas para la misma entrada. En la gráfica se ve enseguida: la curva sube, da la vuelta y baja, así que una línea horizontal la corta dos veces.

Hay dos salidas, y las dos se usan en robótica:

1. **Limitarse a una zona** donde la curva no da la vuelta. Entre −18 y 100 grados no hay duda. Es lo que hacía P0.1.
2. **Mirar más cosas.** Las filas son iguales, pero las **columnas** no: 269 y 246. Con las dos juntas, la mano sí distingue una postura de la otra.

Esto te lo encontrarás a lo grande en el tema 2.5 y en toda la etapa 3: a menudo, a una mano que «no aprende» lo que le pasa es que **le falta un dato** para saber en qué caso está.
'''), md(r'''
## 7. Elegir la mejor recta

### 7.1. Ninguna pasa por todos los puntos

Entre 15 y 60 grados, la curva es casi una recta. ¿Cuál es la que mejor la imita? Ninguna pasará por todos los puntos, así que hace falta una manera de decir **cuánto se equivoca** cada una.

Lo que se hace casi siempre: para cada punto, el error es la diferencia entre lo que dice la recta y lo que se midió. Se **eleva al cuadrado**, para que no importe el signo, y se hace la **media**. Se llama **error cuadrático medio**.

$$E = \text{media de } (\,m \cdot x + b - y\,)^2$$
'''), *turno('''
Escribe esa cuenta. `x` son las órdenes e `y`, las filas que vio la cámara; las dos son tablas de NumPy, así que no hace falta ningún bucle.
''', '''x = np.linspace(15, 60, 10)
y = np.array([fila_de(orden) for orden in x])

def error_de(m, b):
    return ...

comprueba(error_de(0, 0), float((y ** 2).mean()))
if error_de(0, 0) is not ...:
    for m, b in [(-2.5, 280), (-3, 290), (-3, 295)]:
        print("m =", con_coma(m), "| b =", b, "| error:", con_coma(error_de(m, b)))''', {
    '    return ...': '    return float(((m * x + b - y) ** 2).mean())'},
    "`m * x + b` son las filas que dice la recta, todas a la vez. Réstales `y`, eleva al cuadrado, `.mean()`, y todo dentro de `float(...)`.",
    "Con m = 0 y b = 0, la recta dice siempre 0, y el error es la media de las filas al cuadrado: eso comprueba el corrector. De las tres de abajo, la última es claramente la mejor.", titulo="¿Cuánto se equivoca una recta?"), md(r'''
### 7.2. Probar muchas y quedarse con la mejor

Si tenemos una manera de puntuar rectas, podemos buscar la mejor **a lo bruto**: probar miles y quedarse con la de menor error. Es la idea de «quedarse con lo mejor» de Py0.3.
'''), code('''mejor = None
probadas = 0
for m in np.linspace(-4, -2, 41):
    for b in np.linspace(280, 310, 61):
        error = float(((m * x + b - y) ** 2).mean())
        probadas = probadas + 1
        if mejor is None or error < mejor[0]:
            mejor = (error, float(m), float(b))
error, m_mejor, b_mejor = mejor
print("Rectas probadas:", probadas)
print("La mejor: fila =", con_coma(m_mejor, 2), "· orden +", con_coma(b_mejor), "| error:", con_coma(error, 2))'''), md(r'''
**Eso es aprender de unos datos:** una forma con números ajustables ($m$ y $b$), una manera de medir cuánto se equivoca, y una búsqueda de los números que menos se equivocan.

Una red neuronal es lo mismo con millones de números en lugar de dos. Y ahí, probar a lo bruto es imposible: ya viste en C0.4 cómo se disparan las potencias. Hace falta saber **en qué dirección** mover cada número para que el error baje. ¿Cómo se sabe? Con la pendiente del error. Es el tema 3.3, y ya tienes las dos piezas.
'''), md(r'''
## 8. Lo que ve la mano: acertar entre dos recuerdos

En P0.5, la mano buscaba en su retrato la postura más parecida, y a veces fallaba por más de 20 filas. Solo sabía **recordar**.

Pero acabas de ver que, de cerca, la curva es casi una recta. Entonces, entre dos recuerdos vecinos, puede **trazar la recta que los une** y leer en ella. Se llama **interpolar**.

Quieres la fila `meta`, y sabes que está entre dos puntos del retrato: con la orden $o_1$ se vio en la fila $f_1$, y con $o_2$, en la $f_2$.

1. La pendiente del tramo: $m = \dfrac{f_2 - f_1}{o_2 - o_1}$
2. La recta que pasa por el primer punto: $\text{meta} = f_1 + m \cdot (\text{orden} - o_1)$
3. Se despeja la orden: $\text{orden} = o_1 + \dfrac{\text{meta} - f_1}{m}$
'''), *turno('''
Escribe los pasos 1 y 3. La celda busca por ti entre qué dos recuerdos cae la meta, y después prueba tu orden moviendo la mano.
''', '''def entre_dos(meta, o1, f1, o2, f2):
    m = ...
    return o1 + ...

def elegir_orden(meta):
    i = max(n for n in range(8) if filas[n] >= meta)
    return entre_dos(meta, ordenes[i], filas[i], ordenes[i + 1], filas[i + 1])

try:
    comprueba(round(float(entre_dos(150, 0, 200, 10, 100)), 3), 5)
    for meta in [100, 180, 230, 270]:
        orden = float(elegir_orden(meta))
        print("Quería la fila", meta, "→ orden", con_coma(orden), "→ se ve en la fila", fila_de(orden))
except TypeError:
    print("✏ Todavía no: cambia los tres puntos por tu respuesta")''', [
    '''    m = (f2 - f1) / (o2 - o1)''', '''    return o1 + (meta - f1) / m'''],
    "Son las fórmulas 1 y 3, tal cual. Cuidado con los paréntesis: primero las restas, después la división.",
    "La prueba del corrector se hace de cabeza: si a 0 grados se ve en la 200 y a 10 en la 100, la 150 está justo en medio, a 5 grados.", titulo="Entre dos recuerdos"), md('''
Son las mismas metas de P0.5, y ahora falla por 1 fila como mucho. **Con los mismos 10 recuerdos.** No ha vivido nada nuevo: ha razonado mejor con lo que ya sabía.

Comparemos las tres maneras de decidir que ha tenido la mano en esta etapa:
'''), code('''def recordar(meta):
    return ordenes[int(np.abs(filas - meta).argmin())]

def una_recta(meta):
    return (meta - b_mejor) / m_mejor

def interpolar(meta):
    i = max(n for n in range(8) if filas[n] >= meta)
    return ordenes[i] + (meta - filas[i]) * (ordenes[i + 1] - ordenes[i]) / (filas[i + 1] - filas[i])

print("  meta | solo recordar | una sola recta | entre dos recuerdos")
for meta in [70, 100, 150, 180, 230, 270, 300]:
    fallos = [abs(fila_de(manera(meta)) - meta) for manera in [recordar, una_recta, interpolar]]
    print(f"{meta:>6} | {fallos[0]:>13} | {fallos[1]:>14} | {fallos[2]:>19}")'''), md(r'''
La tabla dice por cuántas filas falla cada una:

- **Solo recordar** (P0.5): depende de la suerte. Acierta si la meta cae cerca de algo vivido.
- **Una sola recta** (P0.1): muy bien en la zona donde aprendió, entre las filas 115 y 250, y mal en los extremos.
- **Entre dos recuerdos:** bien en todas partes.

Entonces, ¿para qué hacen falta redes neuronales? Porque aquí hay **una** entrada. Para interpolar hay que tener recuerdos alrededor, y con 16 motores a la vez, rodear cada postura de recuerdos pide aquellos $10^{16}$ de C0.4. Una red hace algo parecido a interpolar, pero en miles de direcciones a la vez y con muchísimos menos ejemplos.

> **Para recordar:** aprender no es solo acumular recuerdos; es saber moverse entre ellos.
'''), md(r'''
## 9. Errores típicos

| Error | Ejemplo mal hecho | Cómo es |
|---|---|---|
| Leer $f(60)$ como una multiplicación | «$f$ por 60» | Lo que sale de $f$ al meterle 60 |
| Dividir al revés | avance entre subida | Subida entre avance |
| Mezclar el orden de los puntos | $(y_2 - y_1) / (x_1 - x_2)$ | El mismo punto va primero arriba y abajo. Si no, cambia el signo |
| Creer que pendiente negativa es «mala» | | Solo dice que una baja cuando la otra sube |
| Usar una recta fuera de su zona | Medirla entre 15 y 60 y usarla a 100 | Ahí nadie ha comprobado nada |
| Mirar la línea antes que los ejes | «Sube» en una gráfica con el eje dado la vuelta | Primero, los ejes |
'''), md(r'''
## 10. Qué está simplificado

- **«A la misma entrada, la misma salida»** se cumple aquí porque el simulador repite siempre igual. Una mano de verdad tiembla y se calienta: la misma orden no da exactamente el mismo resultado. Se trata en los temas 2.3 y 2.5.
- **La mejor recta** es la mejor de las 2501 que hemos probado, no la mejor de todas. Hay una fórmula que da la exacta, y otra manera de llegar, corrigiéndose poco a poco, en los temas 3.2 y 3.3.
- **«De cerca, toda curva parece una recta»** vale para curvas suaves. Si hay una esquina, como cuando un dedo choca, no.
- **La interpolación** se ha hecho con una sola entrada, en la zona donde la curva no da la vuelta.
'''), md(r'''
## 11. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `yema_con(orden)` | Postura inicial, orden al nudillo del índice, 2 segundos de espera, foto, y dónde está la yema |
| `fila_de(orden)` | Lo mismo, pero solo devuelve la fila. Es nuestra función $f$ |
| `la_curva(cuadro)` | Mide 15 posturas y las dibuja unidas |
| `dibujar_rectas(rectas)` | Dibuja las rectas de una lista de parejas $(m, b)$ |
| `curva_y_pendientes(...)` | Las dos gráficas del apartado 4 |

| En las celdas | Qué es |
|---|---|
| `list(zip(ordenes, filas))` | Empareja dos listas: el primero con el primero, el segundo con el segundo… |
| `axvspan(40, 50, ...)` | Sombrea una franja vertical de la gráfica |
| `max(n for n in range(8) if filas[n] >= meta)` | El último recuerdo, contando de izquierda a derecha, que todavía está por debajo de la meta en la foto. El siguiente ya está por encima |
| `mejor is None or error < mejor[0]` | «Si todavía no hay ninguna, o si esta es mejor» |
'''), md(r'''
## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Función | Una máquina: a cada entrada le toca una sola salida |
| $f(x)$ | Lo que sale de la función $f$ al meterle $x$ |
| Recta | La función $y = mx + b$ |
| Pendiente | Cuánto cambia la salida por cada paso de la entrada: subida entre avance |
| Función inversa | La que va de la salida a la entrada. No siempre existe |
| Error cuadrático medio | La media de los errores al cuadrado: puntúa lo mal que lo hace un modelo |
| Interpolar | Calcular lo que hay entre dos puntos medidos |
| Derivada | La pendiente mirada de cerquísima. Llega en el tema 1.1 |

**Has terminado las prácticas y la ciencia de la etapa 0.** Mira lo que ya sabe hacer tu mano: se mueve, se siente, se ve, se reconoce, guarda un diario, conoce su cuerpo motor a motor y decide qué orden dar para verse donde quiere.

**Queda un cuaderno: Py0.5b.** En él abres el taller del primer día y programas **tú, línea a línea**, la mano que aprendía en P0.1. Después empieza la etapa 1: un mundo con física para que esa mano tenga algo que tocar.
''')]
