"""El cuaderno C3.2: mínimos cuadrados, de dónde sale la recta y cuánto explica. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import HECHO, MEMORIA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- J. Lo que usa este cuaderno ---
ordenes, cuerpos, ojos, fotos_pequenas = leer_album()
lado, columna = ordenes[:, 1], ojos[:, 0, 0]

def recta(x, a, b):
    return a * x + b

def error_tipico(prediccion, verdad):
    return np.sqrt(((prediccion - verdad) ** 2).mean())

def curva_de_notas(valores, castigo, titulo, cuadro, color):
    """Prueba muchos números como resumen de 'valores' y dibuja la nota de cada uno. Señala el mejor."""
    candidatos = np.linspace(valores.min() - 1, valores.max() + 1, 2001)
    notas = [castigo(valores - c).mean() for c in candidatos]
    mejor = candidatos[int(np.argmin(notas))]
    cuadro.plot(candidatos, notas, color=color, linewidth=2)
    cuadro.plot(mejor, min(notas), "o", color="#3b444b")
    cuadro.set_title(f"{titulo}: el fondo, en {con_coma(mejor, 2)}", fontsize=10.5)
    cuadro.set_xlabel("número elegido como resumen")
    return mejor

def dibujar_cuadrados(x, y, a, b, cuadro, titulo):
    """La recta y, en cada punto, un cuadrado cuyo lado es el fallo."""
    cuadro.plot([-0.5, 7.5], [recta(-0.5, a, b), recta(7.5, a, b)], color=ROJO, linewidth=2)
    for px, py in zip(x, y):
        fallo = recta(px, a, b) - py
        cuadro.add_patch(plt.Rectangle((px, py), -abs(fallo) if px > 3.5 else abs(fallo), fallo, color=AZUL, alpha=0.25))
    cuadro.plot(x, y, "o", color=AZUL)
    cuadro.set_aspect("equal")
    cuadro.set_xlim(-0.5, 7.5)
    cuadro.set_ylim(-0.5, 7.5)
    cuadro.set_title(titulo, fontsize=10.5)

def padres_e_hijos(cuantos, azar):
    """Estaturas inventadas. La del hijo se parece a la del padre a medias: el resto lo ponen otras mil cosas."""
    padres = azar.normal(172, 7, cuantos)
    hijos = 172 + 0.5 * (padres - 172) + azar.normal(0, 6, cuantos)
    return padres, hijos

def sensor_de_un_taller(azar):
    """Un sensor de giro de verdad no da grados: da voltios. Se pone el dedo en 12 ángulos conocidos y se apunta lo que marca."""
    grados = np.linspace(0, 90, 12)
    voltios = 0.42 + 0.031 * grados + azar.normal(0, 0.02, 12)
    return voltios, grados

print("Taller listo.")
'''

C = [md(r'''
# C3.2 · Por qué al cuadrado

**Etapa 3, se reconoce. Cuaderno de ciencia.** Acompaña a P3.2.

## Qué vas a entender hoy

El 1 de enero de 1801, un astrónomo vio un punto nuevo en el cielo: Ceres. Lo siguió unas semanas y lo perdió detrás del Sol. Con unas pocas medidas, y malas, había que decir dónde volvería a salir. Un joven de 24 años, Gauss, lo calculó, y allí estaba. Una de sus herramientas era la que usaste ayer.

1. Por qué el error se eleva **al cuadrado**, y qué pasaría si no.
2. De dónde salen las dos fórmulas de la mejor recta. Las vas a **deducir**.
3. **Cuánto explica** una recta: por qué una correlación de 0,6 es mucho menos de lo que parece.
4. Por qué un solo dato equivocado puede arruinarlo todo, y qué se hace.

Hay cinco «✏ Tu turno». Calcula hora y tres cuartos; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("¿Cuáles son los dos mandos de una recta?", "La inclinación, a, y la altura, b."),
    ("¿Por qué no sirve de nota la media de los fallos?", "Porque los fallos hacia un lado tapan a los del otro. Una recta plana da cero."),
    ("Con dos recuerdos, la recta tenía error cero. ¿Era buena?", "No. Se los había aprendido de memoria. En los demás fallaba muchísimo."),
]), md('''
## 1. Preparar el taller

El de siempre, con tu álbum.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + MEMORIA + HECHO + CORRECTOR + EXTRA, True), md('''
## 2. Verlo: la recta que gasta menos papel

Seis puntos y una recta. En cada punto dibujamos un **cuadrado de verdad**: su lado es lo que falla la recta ahí. Sumamos el papel azul de todos.
'''), code('''x6 = np.array([0.5, 1.5, 2.6, 4.2, 5.4, 6.5])
y6 = np.array([1.2, 1.4, 3.1, 2.9, 4.6, 4.7])
buena = np.polyfit(x6, y6, 1)
figura, cuadros = plt.subplots(1, 3, figsize=(12.5, 4.2))
for cuadro, (a, b, nombre) in zip(cuadros, [(0.15, 3.2, "muy tumbada"), (1.05, 0.0, "muy de pie"), (*buena, "la mejor")]):
    dibujar_cuadrados(x6, y6, a, b, cuadro, f"{nombre}: {con_coma(((recta(x6, a, b) - y6) ** 2).sum(), 2)} de papel")
plt.show()'''), md('''
**Qué acabas de ver.** Eso es el método de los **mínimos cuadrados**: de todas las rectas del mundo, quedarse con la que gasta menos papel azul. El nombre es literal.

Pero ¿por qué cuadrados? ¿Por qué no medir el fallo y ya está, sin signo?
'''), md('''
## 3. Dos maneras de castigar

Vamos a lo más simple. Olvida la recta: tienes que resumir cinco números en **uno solo**. Mides cada fallo, los castigas y buscas el resumen que recibe menos castigo. Hay dos maneras de castigar:

- **Sin signo**: fallar por 10 es el doble de malo que fallar por 5.
- **Al cuadrado**: fallar por 10 es **cuatro veces** peor que fallar por 5.
'''), *turno('''
Escribe los dos castigos. `np.abs(fallo)` le quita el signo.

La celda busca, con cada uno, el mejor resumen de los sueldos de cinco personas, en miles de euros: 20, 22, 23, 25 y 110.
''', '''def castigo_sin_signo(fallo):
    return ...

def castigo_al_cuadrado(fallo):
    return ...

comprueba([limpio(castigo_sin_signo(np.array([-3, 2]))), limpio(castigo_al_cuadrado(np.array([-3, 2])))], [[3, 2], [9, 4]])
if hecho(castigo_sin_signo, np.array([1])) and hecho(castigo_al_cuadrado, np.array([1])):
    sueldos = np.array([20.0, 22, 23, 25, 110])
    figura, cuadros = plt.subplots(1, 2, figsize=(11, 3.2))
    curva_de_notas(sueldos, castigo_sin_signo, "sin signo", cuadros[0], VERDE)
    curva_de_notas(sueldos, castigo_al_cuadrado, "al cuadrado", cuadros[1], AZUL)
    plt.show()
    print("La media es", con_coma(sueldos.mean()), "y el del medio, la mediana, es", con_coma(np.median(sueldos)))''', [
    '''    return np.abs(fallo)''',
    '''    return fallo ** 2'''],
    "`np.abs(fallo)` y `fallo ** 2`.",
    "¡Cada castigo encuentra un resumen distinto, y los dos ya tenían nombre! Al cuadrado sale la **media**. Sin signo sale la **mediana**, que es el del medio cuando los pones en fila. La media se ha ido a 40, donde no cobra nadie, arrastrada por el de 110.",
    titulo="Cuadrados y valores sin signo"), md('''
Entonces, ¿por qué se usa el cuadrado, si se deja arrastrar? Por tres motivos:

1. **Los fallos grandes importan más.** Para un dedo, fallar diez veces por un milímetro no es nada; fallar una vez por un centímetro es tirar el vaso.
2. **Mira la forma de las curvas.** La azul es suave y tiene un fondo redondo. La verde va a tirones, con esquinas. En una curva suave siempre se puede preguntar «¿hacia dónde se baja?», y de esa pregunta vive todo 3.3.
3. **Tiene fórmula.** Con el cuadrado, el mejor resumen se puede **calcular** sin probar.

> **Para recordar:** el cuadrado persigue los fallos grandes. Es su virtud y su peligro.
'''), md(r'''
## 4. De dónde salen las fórmulas

Ahora, a deducir los dos mandos. Sin prisa y en dos pasos.

### 4.1. El mando b

Imagina que `a` ya está puesto. Para cada recuerdo, `y − a·x` es lo que la recta tendría que sumar para acertar. Son 2.000 números y `b` es **uno solo**: tiene que resumirlos a todos, con castigo al cuadrado. Acabas de ver quién es el mejor resumen: la **media**.

$$b = \text{media de }(y - a x) = \bar y - a \bar x$$

($\bar y$, «y con raya», es la manera corta de escribir la media de $y$.) Ya está el primero. De regalo, dice algo bonito: la mejor recta pasa **siempre** por el punto medio de la nube.

### 4.2. El mando a

Para no arrastrar `b`, ponemos el origen en ese punto medio: $u = x - \bar x$ y $v = y - \bar y$. Ahora la recta es solo $v = a\,u$, y el castigo:

$$\text{media de }(a u - v)^2 = a^2 \cdot \underbrace{\overline{u^2}}_{A} \;-\; 2a \cdot \underbrace{\overline{u v}}_{B} \;+\; \underbrace{\overline{v^2}}_{C}$$

(Es el cuadrado de una resta, del colegio: $(p - q)^2 = p^2 - 2pq + q^2$.)

$A$, $B$ y $C$ son tres números que salen de los datos. Así que el castigo, visto como función de `a`, es una **parábola**: un cuenco. ¿Dónde está el fondo? Donde la cuesta es cero. La derivada (C1.1) de $a^2$ es $2a$, y la de $a$ es 1:

$$2aA - 2B = 0 \quad\Rightarrow\quad a = \frac{B}{A} = \frac{\overline{uv}}{\overline{u^2}}$$
'''), *turno('''
Escríbelo con esos dos pasos: primero `u` y `v`, y luego `a`, que es la media de `u * v` entre la media de `u ** 2`.
''', '''def inclinacion(x, y):
    u = x - x.mean()
    v = y - y.mean()
    return ...

comprueba(limpio(inclinacion(np.array([0, 1, 2, 3]), np.array([5, 7, 9, 11]))), 2.0)
if hecho(inclinacion, np.array([0, 1]), np.array([1, 2])):
    print("Deducida:", con_coma(inclinacion(lado, columna), 4), "| con el atajo de P3.2:", con_coma(np.corrcoef(lado, columna)[0, 1] * columna.std() / lado.std(), 4), "| con NumPy:", con_coma(np.polyfit(lado, columna, 1)[0], 4))
    u, v = lado - lado.mean(), columna - columna.mean()
    varias_a = np.linspace(-5, 2, 60)
    castigos = [((a * u - v) ** 2).mean() for a in varias_a]
    plt.figure(figsize=(6.5, 3.2))
    plt.plot(varias_a, castigos, color=AZUL, linewidth=2)
    plt.plot(inclinacion(lado, columna), ((inclinacion(lado, columna) * u - v) ** 2).mean(), "o", color=ROJO, markersize=9)
    plt.xlabel("mando a")
    plt.ylabel("castigo medio (píxeles²)")
    plt.show()''', [
    '''    return (u * v).mean() / (u ** 2).mean()'''],
    "`(u * v).mean() / (u ** 2).mean()`.",
    "Las tres coinciden hasta el cuarto decimal. La del atajo es la misma fórmula, escrita con desviaciones. La has deducido tú, con un cuadrado del colegio y una derivada.",
    titulo="El fondo del cuenco"), md('''
### 4.3. Y con esto se calibra un robot

Un sensor de giro barato no da grados: da **voltios**. El primer día con un robot nuevo se hace esto: poner cada articulación en unos cuantos ángulos conocidos, apuntar los voltios y ajustar una recta. Desde entonces, el robot sabe leer su sensor.
'''), *turno('''
Tienes doce medidas. La recta que buscas recibe **voltios** y devuelve **grados**, así que `x` son los voltios. Calcula sus dos mandos con tu `inclinacion` y con la fórmula de `b`.
''', '''def calibrar(voltios, grados):
    a = ...
    b = ...
    return a, b

comprueba([n if n is ... else round(float(n), 3) for n in calibrar(np.array([1.0, 2.0, 3.0]), np.array([10.0, 30.0, 50.0]))], [20.0, -10.0])
if hecho(calibrar, np.array([1.0, 2.0]), np.array([3.0, 4.0])):
    voltios, grados = sensor_de_un_taller(np.random.default_rng(4))
    a, b = calibrar(voltios, grados)
    print("grados =", con_coma(a, 2), "× voltios", "+" if b >= 0 else "−", con_coma(abs(b), 2))
    for v in [0.5, 1.8, 3.1]:
        print(f"el sensor marca {con_coma(v)} V: la articulación está a {con_coma(recta(v, a, b))} grados")
    print("error típico en las doce medidas:", con_coma(error_tipico(recta(voltios, a, b), grados), 2), "grados")''', [
    '''    a = inclinacion(voltios, grados)''',
    '''    b = grados.mean() - a * voltios.mean()'''],
    "`inclinacion(voltios, grados)`, y `grados.mean() - a * voltios.mean()`.",
    "Con doce medidas ruidosas, el error queda por debajo de un grado. Es, tal cual, lo que harás con el motor de verdad en 14.6.",
    titulo="Calibrar un sensor"), md('''
**Buen sitio para parar.**
'''), md(r'''
## 5. ¿Cuánto explica la recta?

Antes de tener la recta, tu error era el de contestar siempre la media: la **desviación** de `y`. Con la recta, el error baja. ¿Cuánto? Si metes la `a` que has deducido en el castigo y haces las cuentas, queda algo muy limpio:

$$\text{error con la recta} = \text{desviación de } y \cdot \sqrt{1 - r^2}$$

O sea, que la correlación **dice de antemano** lo buena que será la mejor recta.
'''), *turno('''
Escribe la fórmula: recibe la correlación y la desviación de `y`.

La celda la comprueba con los cuatro motores del índice, y dibuja qué parte del error **se queda** según `r`.
''', '''def error_que_queda(r, desviacion_de_y):
    return ...

comprueba(limpio(error_que_queda(0.6, 10)), 8.0)
if hecho(error_que_queda, 0.6, 10):
    fila_indice = ojos[:, 0, 1]
    for motor, y, que in [(1, columna, "columna"), (0, fila_indice, "fila"), (2, fila_indice, "fila"), (3, fila_indice, "fila")]:
        x = ordenes[:, motor]
        r = np.corrcoef(x, y)[0, 1]
        medido = error_tipico(recta(x, *np.polyfit(x, y, 1)), y)
        print(f"{NOMBRES[motor]:<15} → {que:<8} r = {con_coma(r, 2):>5} | calculado {con_coma(error_que_queda(r, y.std())):>5} | medido {con_coma(medido):>5} | sin recta {con_coma(y.std()):>5}")
    erres = np.linspace(0, 1, 100)
    plt.figure(figsize=(6.5, 3.2))
    plt.plot(erres, 100 * error_que_queda(erres, 1), color=AZUL, linewidth=2)
    plt.xlabel("correlación, r")
    plt.ylabel("% del error que queda")
    plt.show()''', [
    '''    return desviacion_de_y * np.sqrt(1 - r ** 2)'''],
    "`desviacion_de_y * np.sqrt(1 - r ** 2)`.",
    "Mira la curva. Con una correlación de 0,6, que suena a mucho, la recta quita solo el 20 % del error. Para quitar la mitad hace falta 0,87. Cuando leas en el periódico «hay una correlación de 0,3 entre…», acuérdate: conocer una cosa reduce un 5 % tu error sobre la otra.",
    titulo="Lo que queda por explicar"), md('''
A $r^2$ se le llama **la parte explicada**. El motor del lado explica el 90 % de cómo se mueve la columna. El nudillo, solo un tercio de cómo se mueve la fila: el resto lo ponen los otros dos.
'''), md('''
### De dónde viene la palabra «regresión»

A ajustar una recta se le llama en los libros **regresión lineal**. Es un nombre raro, y tiene historia. Hacia 1885, Francis Galton midió a padres e hijos, y vio que los hijos de padres altísimos eran altos, pero **menos** que ellos. Lo llamó «regresión a la media».
'''), code('''padres, hijos = padres_e_hijos(3000, np.random.default_rng(5))
a, b = np.polyfit(padres, hijos, 1)
figura, cuadro = plt.subplots(figsize=(6, 4))
nube(cuadro, padres, hijos, "", AZUL, ("estatura del padre (cm)", "estatura del hijo (cm)"), 2.5)
cuadro.plot([150, 195], [recta(150, a, b), recta(195, a, b)], color=ROJO, linewidth=2.5)
cuadro.plot([150, 195], [150, 195], color=GRIS, linestyle="--")
plt.show()
altos = padres > 185
print("Padres de más de 185: miden de media", con_coma(padres[altos].mean()), "y sus hijos,", con_coma(hijos[altos].mean()))'''), md('''
No es un misterio de la herencia: pasa **siempre** que la correlación no es 1. Quien ha sacado un resultado extraordinario suele tener parte de mérito y parte de suerte, y la suerte no se hereda ni se repite.

En un taller se ve así: pruebas veinte ajustes de un robot, te quedas con el mejor, y al día siguiente va peor. No se ha estropeado nada. Era, en parte, suerte. **Vuelve a medir siempre al ganador.**
'''), md('''
## 6. Lo que ve la mano: un solo recuerdo falso

El ojo confunde una vez la yema con otra cosa roja que pasaba por allí. **Un** recuerdo malo entre treinta. ¿Qué le pasa a la recta?
'''), *turno('''
Hay una defensa sencilla: ajustar, mirar qué recuerdos fallan **muchísimo más de lo normal**, quitarlos y ajustar otra vez.

En el hueco va la condición que se queda con los buenos: que `fallo` sea menor que `veces` por la **mediana** de los fallos. La mediana, `np.median(fallo)`, porque no se deja arrastrar.
''', '''def recta_desconfiada(x, y, veces=6):
    a, b = np.polyfit(x, y, 1)
    fallo = np.abs(recta(x, a, b) - y)
    buenos = ...
    if buenos is ...:
        return ...
    return np.polyfit(x[buenos], y[buenos], 1)

x_prueba = np.arange(12.0)
y_prueba = 2 * x_prueba + 1
y_prueba[2] = 80
ensayo = recta_desconfiada(x_prueba, y_prueba, 4)
comprueba(ensayo if ensayo is ... else [round(float(n), 3) for n in ensayo], [2.0, 1.0])
if hecho(recta_desconfiada, x_prueba, y_prueba, 4):
    x30, y30 = lado[:30].copy(), columna[:30].copy()
    x30[0], y30[0] = 7.5, 420
    limpia, confiada, desconfiada = np.polyfit(lado[1:30], columna[1:30], 1), np.polyfit(x30, y30, 1), recta_desconfiada(x30, y30)
    figura, cuadro = plt.subplots(figsize=(7.5, 3.8))
    nube(cuadro, x30, y30, "", AZUL, ("índice lado (grados)", "columna"), 6)
    for (a, b), color, nombre in [(confiada, ROJO, "confiada"), (desconfiada, VERDE, "desconfiada")]:
        cuadro.plot([-8, 8], [recta(-8, a, b), recta(8, a, b)], color=color, linewidth=2.5, label=nombre)
        print(f"{nombre:<12} a = {con_coma(a, 2):>5} | error en los otros 1.970 recuerdos: {con_coma(error_tipico(recta(lado[30:], a, b), columna[30:]))} píxeles")
    cuadro.legend()
    plt.show()''', {
    "    buenos = ...": "    buenos = fallo < veces * np.median(fallo)"},
    "`fallo < veces * np.median(fallo)`.",
    "Un solo dato entre treinta había girado la recta hasta hacerla subir. Es el precio del cuadrado: ese punto, que fallaba por más de cien píxeles, castigaba más que todos los demás juntos. A un dato así se le llama **atípico** (*outlier*).",
    titulo="Desconfiar"), md('''
⚠️ **Con cuidado.** Quitar los datos que no te gustan es también la manera más fácil de hacer trampa. La regla: decide el criterio **antes** de mirar, aplícaselo a todos y di siempre cuántos has quitado. Y mira qué eran: a veces el dato raro es el único que está diciendo la verdad.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Cambiar `x` por `y` | Sale otra recta, y no es la misma al revés | La recta de «voltios según grados» no es la de «grados según voltios». Pon en `y` lo que quieres predecir |
| Usar la recta fuera de los datos | Predice columnas negativas | Vale donde hay recuerdos |
| Fiarse del error de entrenar | Con dos puntos, siempre sale cero | Casos nuevos |
| «Tiene r = 0,6, casi lo explica» | Quita el 20 % del error | Mira la curva del apartado 5 |
| No dibujar | Una U, un dato loco o dos grupos distintos pueden dar la misma recta | Dibuja la nube y los fallos |

## 8. Qué está simplificado

- **El motivo de fondo para el cuadrado.** Si el ruido tiene forma de campana, la recta de mínimos cuadrados es, además, la **más probable**. Es lo que demostró Gauss, y une este cuaderno con C2.5.
- **Solo hay error en `y`.** Hemos supuesto que la orden se conoce perfectamente. Si `x` también tiene ruido, la recta sale un poco más tumbada de lo que debe.
- **Gauss y Ceres.** No era una recta, sino una órbita, y en 1801 usó varias técnicas. El método lo publicó Legendre antes que él, en 1805, y los dos se pelearon por la idea.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.2. Lo nuevo está en J.

| Orden | Qué hace |
|---|---|
| `curva_de_notas(...)` | Prueba 2.001 resúmenes posibles, pone nota a cada uno y señala el mejor |
| `dibujar_cuadrados(...)` | Pinta en cada punto un cuadrado cuyo lado es el fallo |
| `padres_e_hijos(...)`, `sensor_de_un_taller(...)` | Inventan datos con su ruido |

| En las celdas | Qué es |
|---|---|
| `np.polyfit(x, y, 1)` | La mejor recta, hecha por NumPy: devuelve `a` y `b`. El 1 quiere decir «recta» |
| `(*buena, "la mejor")` | El asterisco abre `buena` en sus dos números |
| `np.median` | El valor del medio, una vez puestos en fila |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Mínimos cuadrados | Elegir los mandos que hacen más pequeña la suma de los fallos al cuadrado |
| Mediana | El del medio, cuando los pones en fila |
| Parábola | La curva con forma de cuenco que dibuja algo al cuadrado |
| Parte explicada ($r^2$) | Cuánto de lo que cambia `y` se sabe conociendo `x` |
| Regresión | El nombre antiguo, y el oficial, de ajustar una fórmula a unos datos |
| Atípico (*outlier*) | Un dato que no se parece a los demás |
| Calibrar | Averiguar la fórmula que pasa de lo que marca un sensor a lo que vale |

**Sigue en P3.3.** La fórmula de hoy solo sirve para rectas. Una red no tiene fórmula: tiene un paisaje de miles de mandos, y hay que bajarlo **a ciegas**, tocando el suelo con el pie.
''')]
