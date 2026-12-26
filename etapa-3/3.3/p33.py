"""El cuaderno P3.3: que la recta se ajuste sola, paso a paso. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import HECHO, MEMORIA, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- L. Lo que usa este cuaderno ---
ordenes, cuerpos, ojos, fotos_pequenas = leer_album()
montar_ojo()
lado, columna = ordenes[:, 1], ojos[:, 0, 0]
dedo, fila = ordenes[:, :4], ojos[:, 0, 1]             # los cuatro motores del índice, y la fila de su yema

def bajada(cuadro, castigo, recorrido, titulo):
    """El cuenco del castigo, y los sitios por los que ha pasado el mando."""
    recorrido = np.array(recorrido, float)
    tope = min(max(np.abs(recorrido + 1.65).max() * 1.15, 2.5), 12)
    todas = np.linspace(-1.65 - tope, -1.65 + tope, 200)
    cuadro.plot(todas, [castigo(a) for a in todas], color=GRIS, linewidth=1.5)
    dentro = recorrido[np.abs(recorrido + 1.65) <= tope]
    cuadro.plot(dentro, [castigo(a) for a in dentro], "o-", color=ROJO, markersize=4, linewidth=0.8)
    cuadro.set_title(titulo, fontsize=10.5)
    cuadro.set_xlabel("mando a")

def aprender_en_directo(cuantas, paso, azar, pesos=None, b=None, con_fotos=False):
    """La mano predice dónde verá la yema del índice, hace el gesto, mira y corrige sus mandos con ese único caso. Y otra vez."""
    pesos = np.zeros((2, 4)) if pesos is None else pesos.copy()
    b = np.array([240.0, 180.0]) if b is None else b.copy()        # sin saber nada, dice «el centro de la foto»
    centro, ancho = ((DESDE + HASTA) / 2)[:4], ((HASTA - DESDE) / np.sqrt(12))[:4]
    fallos, imagenes = [], []
    for _ in range(cuantas):
        postura = posturas_al_azar(1, azar)[0]
        z = (np.array(postura[:4]) - centro) / ancho
        prediccion = pesos @ z + b
        ir_a(postura)
        imagen = foto()
        fallo = prediccion - yemas_de(imagen)[0]
        pesos -= paso * 2 * np.outer(fallo, z)
        b -= paso * 2 * fallo
        fallos.append(np.hypot(*fallo))
        if con_fotos:
            imagenes += [cruz(imagen, prediccion)] * 3
    return np.array(fallos), pesos, b, imagenes

print("Taller listo. Hoy los mandos se giran solos.")
'''

P = [md(r'''
# P3.3 · Bajar la montaña con niebla

**Etapa 3, se reconoce. Cuaderno de práctica.** Va después de C3.2.

## Qué vas a hacer hoy

Estás en lo alto de una montaña y hay una niebla espesa. No ves el valle. ¿Cómo bajas? Tocas el suelo con el pie, notas **hacia dónde cae** y das un paso hacia ahí. Y otra vez.

Ese es el algoritmo. **Entero.** Se llama *descenso de gradiente*, y con él se ha entrenado prácticamente toda red neuronal que hayas visto funcionar: la que traduce, la que reconoce caras y la que conduce. Hoy lo escribes tú, en tres líneas.

Al terminar:

- Los mandos se girarán **solos**, sin fórmula y sin probarlo todo.
- Sabrás elegir el tamaño del paso, y qué pasa si te equivocas. Es la causa número uno de que una red no aprenda.
- La mano aprenderá **mientras vive**: predice, mira, corrige. Y si le mueves el ojo, se adaptará.

Hay seis «✏ Tu turno». Calcula unas dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué representa cada punto del paisaje del error?", "Una recta distinta: una pareja de mandos. La altura es lo mal que lo hace."),
    ("¿Qué es una derivada?", "La cuesta de una curva en un punto: cuánto cambia el resultado si muevo un poquito la entrada."),
    ("¿Por qué el cuadrado es mejor que el valor sin signo para bajar una cuesta?", "Porque su curva es suave, sin esquinas, y siempre se sabe hacia dónde baja."),
]), md('''
## 1. Preparar el taller

El de siempre, con tu álbum y las funciones que escribiste en 3.1 y 3.2.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + MEMORIA + HECHO + RECTAS + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado: aprender en directo

La cruz blanca es lo que la mano **predice** antes de moverse: «mi yema del índice aparecerá ahí». Después hace el gesto, mira dónde está de verdad y corrige sus mandos **un poquito**. Empieza sin saber nada. Fíjate en la cruz y en la yema roja:
'''), code('''ponerse(RELAJADA)
fallos, _, _, imagenes = aprender_en_directo(60, 0.04, np.random.default_rng(1), con_fotos=True)
mediapy.show_video(imagenes, fps=9, width=480)
print("Fallo medio en los 10 primeros gestos:", con_coma(fallos[:10].mean(), 0), "píxeles | en los 20 últimos:", con_coma(fallos[-20:].mean(), 0))'''), md('''
**Qué acabas de ver.** Al principio la cruz está en cualquier sitio. Al cabo de un rato, persigue a la yema. No ha usado el álbum, ni ha guardado nada. Cada experiencia le ha servido **una vez**, y la ha olvidado.
'''), md('''
## 3. Tocar el suelo con el pie

Empezamos con **un solo mando**, el `a` de la recta de ayer. Dejamos `b` quieto en 252. El castigo de cada `a` es la media de los fallos al cuadrado:
'''), code('''def castigo(a):
    return ((recta(lado, a, 252) - columna) ** 2).mean()

for a in [0, -1, -2, -3]:
    print("a =", a, "| castigo:", con_coma(castigo(a)))'''), md(r'''
Imagina que no ves esa lista entera, solo el sitio donde estás. Para saber hacia dónde baja, tocas un poquito a la derecha, un poquito a la izquierda, y comparas:

$$\text{cuesta} \approx \frac{\text{castigo}(a + h) - \text{castigo}(a - h)}{2h}$$

Es la derivada de C1.1, medida a mano con un $h$ pequeñito.
'''), *turno('''
Escríbela. `funcion` es cualquier función de un número, y `donde`, el sitio en el que tocas.
''', '''def cuesta_a_tientas(funcion, donde, h=0.001):
    return ...

comprueba(limpio(cuesta_a_tientas(lambda x: x ** 2, 3)), 6.0)
if hecho(cuesta_a_tientas, castigo, 0):
    for a in [0, -1, -1.65, -3]:
        c = cuesta_a_tientas(castigo, a)
        print(f"en a = {con_coma(a, 2)} la cuesta es {con_coma(c)}: ", "sube hacia la derecha, luego hay que ir a la izquierda" if c > 2 else "baja hacia la derecha, luego hay que ir a la derecha" if c < -2 else "casi llano. Has llegado")''', [
    '''    return (funcion(donde + h) - funcion(donde - h)) / (2 * h)'''],
    "`(funcion(donde + h) - funcion(donde - h)) / (2 * h)`. El paréntesis de `(2 * h)` hace falta.",
    "El signo dice **hacia dónde**. El tamaño dice **cuánta prisa hay**: lejos del fondo la cuesta es fuerte, y cerca casi no se nota.",
    titulo="La cuesta, a tientas"), md('''
## 4. Dar el paso

La cuesta señala hacia **arriba**. Nosotros queremos bajar, así que vamos **en contra**: se resta. Y no la cuesta entera, sino una parte, el **paso**.

> mando nuevo = mando − paso × cuesta

Esa línea es el corazón del aprendizaje automático. Apréndetela.
'''), *turno('''
Escribe la línea. La celda la repite 25 veces, con cuatro tamaños de paso.
''', '''def un_paso(mando, cuesta, paso):
    return ...

comprueba(limpio(un_paso(5.0, 20.0, 0.1)), 3.0)
if hecho(un_paso, 5.0, 20.0, 0.1) and hecho(cuesta_a_tientas, castigo, 0):
    figura, cuadros = plt.subplots(1, 4, figsize=(14.5, 3.2))
    for cuadro, (paso, nombre) in zip(cuadros, [(0.0005, "enano"), (0.02, "bueno"), (0.054, "grande"), (0.06, "demasiado")]):
        a, recorrido = 0.0, [0.0]
        for _ in range(25):
            a = un_paso(a, cuesta_a_tientas(castigo, a), paso)
            recorrido.append(a)
        bajada(cuadro, castigo, recorrido, f"paso {nombre}: {str(paso).replace('.', ',')}")
        print(f"paso {nombre:<10} empieza en 0 y sigue por", [con_coma(r) for r in recorrido[1:5]], "y acaba en", con_coma(recorrido[-1], 2))
    plt.show()''', [
    '''    return mando - paso * cuesta'''],
    "`mando - paso * cuesta`. Es una resta: vamos en contra de la cuesta.",
    "El **enano** va bien encaminado, pero no llegará nunca. El **bueno** baja en cinco pasos. El **grande** se pasa de largo y rebota de lado a lado, aunque acaba llegando. Y el **demasiado** rebota cada vez **más lejos**: explota. ¿Te suena? Es lo mismo que le pasaba al simulador en C1.5 con un paso de tiempo demasiado largo. No es una casualidad: son las mismas matemáticas, y lo verás en C3.3.",
    titulo="La línea más importante"), md('''
> **Para recordar:** se baja restando paso × cuesta. Si el paso es corto, no llegas; si es largo, sales disparado.
'''), md(r'''
## 5. Muchos mandos a la vez

### 5.1. La cuesta de cada mando

Con dos mandos se hace lo mismo **con cada uno**: la cuesta de `a` si dejo quieto `b`, y la de `b` si dejo quieto `a`. El conjunto de todas las cuestas se llama **gradiente**.

Tocar con el pie a los dos lados de cada mando funciona, pero hay que calcular el castigo dos veces por mando. Con un millón de mandos sería una locura. Por suerte, derivando salen dos fórmulas exactas (en C3.3 verás de dónde):

$$\text{cuesta de } a = 2 \cdot \text{media de }(\text{fallo} \cdot x) \qquad \text{cuesta de } b = 2 \cdot \text{media de }(\text{fallo})$$

donde fallo = predicción − verdad. Léelas despacio, porque tienen sentido: si la recta se pasa por arriba, el fallo es positivo y hay que **bajar** `b`. Y a `a` se le echa la culpa **en proporción a lo grande que era la entrada**.
'''), *turno('''
Escribe las dos cuestas. La celda las compara con las que salen a tientas.
''', '''def cuestas(x, y, a, b):
    fallo = recta(x, a, b) - y
    cuesta_a = ...
    cuesta_b = ...
    return cuesta_a, cuesta_b

comprueba([n if n is ... else round(float(n), 3) for n in cuestas(np.array([1.0, 3.0]), np.array([0.0, 2.0]), 1, 1)], [8.0, 4.0])
if hecho(cuestas, lado, columna, 0, 252) and hecho(cuesta_a_tientas, castigo, 0):
    print("con la fórmula, en a = 0:", con_coma(cuestas(lado, columna, 0, 252)[0], 3), "| a tientas:", con_coma(cuesta_a_tientas(castigo, 0), 3))''', [
    '''    cuesta_a = 2 * (fallo * x).mean()''',
    '''    cuesta_b = 2 * fallo.mean()'''],
    "`2 * (fallo * x).mean()` y `2 * fallo.mean()`.",
    "Coinciden. Comparar la fórmula con la medida a tientas es lo primero que hace un profesional cuando escribe una red desde cero: es la mejor manera de encontrar un signo mal puesto.",
    titulo="Las dos cuestas"), md('''
### 5.2. El bucle entero

Ya tienes todas las piezas. Un entrenamiento es: calcular las cuestas, dar un paso con cada mando, y repetir.
'''), *turno('''
Completa el bucle con tus funciones: `un_paso` para cada mando, con su cuesta.
''', '''def entrenar_recta(x, y, pasos, paso):
    a, b = 0.0, 0.0
    camino = [(a, b)]
    for _ in range(pasos):
        cuesta_a, cuesta_b = cuestas(x, y, a, b)
        a = ...
        b = ...
        if a is ... or b is ...: return ...
        camino.append((a, b))
    return a, b, camino

ensayo = respuesta_de(entrenar_recta, np.array([0.0, 1.0, 2.0]), np.array([1.0, 3.0, 5.0]), 2000, 0.1)
comprueba(numeros(ensayo[:2] if type(ensayo) == tuple else ensayo), [2.0, 1.0])
if type(ensayo) == tuple:
    a, b, camino = entrenar_recta(lado, columna, 400, 0.02)
    mejor = np.polyfit(lado, columna, 1)
    print("Bajando a ciegas:       a =", con_coma(a, 3), "| b =", con_coma(b, 2), "| error", con_coma(error_tipico(recta(lado, a, b), columna), 3))
    print("La mejor recta posible: a =", con_coma(mejor[0], 3), "| b =", con_coma(mejor[1], 2), "| error", con_coma(error_tipico(recta(lado, *mejor), columna), 3))
    figura, cuadros = plt.subplots(1, 2, figsize=(11.5, 3.6))
    nube(cuadros[0], lado, columna, "la recta, después de 0, 10, 25 y 400 pasos", AZUL, ("índice lado (grados)", "columna"), 2)
    for n, fuerza in [(0, 0.25), (10, 0.45), (25, 0.7), (400, 1)]:
        cuadros[0].plot([-8, 8], [recta(-8, *camino[n]), recta(8, *camino[n])], color=ROJO, alpha=fuerza, linewidth=2)
    errores = [error_tipico(recta(lado, *mandos), columna) for mandos in camino[:200]]
    cuadros[1].plot(errores, color=ROJO, linewidth=2)
    cuadros[1].set_title("la curva de aprendizaje", fontsize=10.5)
    cuadros[1].set_xlabel("pasos")
    cuadros[1].set_ylabel("error típico (píxeles)")
    plt.show()''', [
    '''        a = un_paso(a, cuesta_a, paso)''',
    '''        b = un_paso(b, cuesta_b, paso)'''],
    "`un_paso(a, cuesta_a, paso)` y `un_paso(b, cuesta_b, paso)`.",
    "Ha llegado al mismo sitio que la fórmula exacta, sin fórmula. Solo con «¿hacia dónde baja?» repetido 400 veces. La curva de la derecha es **la gráfica más mirada del mundo** en inteligencia artificial: la *curva de aprendizaje*. Baja deprisa al principio y luego se aplana.",
    titulo="El entrenamiento"), md('''
**Buen sitio para parar.**
'''), md('''
## 6. Cuatro entradas

Ayer se nos quedó una espina: la **fila** de la yema. Con un motor, la mejor recta fallaba 26 píxeles, porque dependía de tres a la vez. Ahora podemos darle los cuatro motores del dedo:

> predicción = p₀·nudillo + p₁·lado + p₂·medio + p₃·punta + b

Cuatro mandos que multiplican, que se llaman **pesos**, y uno que suma. Hazte la cuenta: cada motor aporta lo suyo, y se suman las aportaciones.

En NumPy, con una tabla de cuatro columnas: `(entradas * pesos).sum(axis=1) + b`. Cada columna se multiplica por su peso, y se suma cada fila.
'''), code('''def predecir(entradas, pesos, b):
    return (entradas * pesos).sum(axis=1) + b

def entrenar(entradas, y, pasos, paso):
    """Lo mismo que tu entrenar_recta, con un peso por columna. Devuelve los pesos, b y la curva de aprendizaje."""
    pesos, b, curva = np.zeros(entradas.shape[1]), 0.0, []
    for _ in range(pasos):
        fallo = predecir(entradas, pesos, b) - y
        curva.append(np.sqrt((fallo ** 2).mean()))
        if curva[-1] > 1e9:                       # ha explotado: no hace falta seguir
            break
        pesos = un_paso(pesos, 2 * (entradas * fallo[:, None]).mean(axis=0), paso)
        b = un_paso(b, 2 * fallo.mean(), paso)
    return pesos, b, np.array(curva)

# ⚠️ Con los datos tal cual
if hecho(un_paso, 5.0, 20.0, 0.1):
    for paso in [0.001, 0.0002]:
        pesos, b, curva = entrenar(dedo, ojos[:, 0, 0], 2000, paso)
        final = "explota" if curva[-1] > 1e6 else "el error de la columna es " + con_coma(curva[-1])
        print(f"paso {str(paso).replace('.', ',')}: tras {len(curva)} pasos,", final)'''), md('''
**Un desastre.** Con un paso normal explota. Con uno pequeño no explota, pero tras dos mil pasos sigue fallando unos 67 píxeles, cuando la recta de ayer, con **un** motor, fallaba 2,4.

¿Qué pasa? Que las entradas son muy distintas: el nudillo anda entre 10 y 75, y el lado, entre −8 y 8. El valle no es un cuenco redondo, sino un **cañón** larguísimo y estrecho. Un paso que va bien a lo largo se sale por los lados.

La solución ya la escribiste en C3.1, y entonces te dije que no era un detalle: contar cada entrada **en desviaciones**. El cañón se vuelve cuenco.
'''), *turno('''
Prepara las entradas con `en_desviaciones(...)`, que ya sirve para una tabla: trabaja columna a columna. Con ella, `entrenar` hace el resto.
''', '''def preparar(entradas):
    return ...

comprueba(limpio(preparar(np.array([[1.0, 100.0], [3.0, 300.0]]))), [[-1.0, -1.0], [1.0, 1.0]])
if hecho(preparar, dedo) and hecho(un_paso, 5.0, 20.0, 0.1):
    figura, cuadros = plt.subplots(1, 2, figsize=(11.5, 3.3))
    for y, que, color in [(columna, "columna", AZUL), (fila, "fila", ROJO)]:
        pesos, b, curva = entrenar(preparar(dedo), y, 60, 0.1)
        print(f"{que}: tras 60 pasos falla {con_coma(curva[-1])} píxeles | pesos:", [con_coma(p) for p in pesos], "| b =", con_coma(b, 0))
        cuadros[0].plot(curva, color=color, linewidth=2, label=que)
    cuadros[0].set_xlabel("pasos")
    cuadros[0].set_ylabel("error típico (píxeles)")
    cuadros[0].legend()
    cuadros[1].bar(["nudillo", "lado", "medio", "punta"], pesos, color=ROJO)
    cuadros[1].set_title("lo que pesa cada motor en la fila", fontsize=10.5)
    plt.show()''', [
    '''    return en_desviaciones(entradas)'''],
    "`en_desviaciones(entradas)`.",
    "De explotar, a llegar al fondo en **cincuenta** pasos. Con los mismos datos y el mismo algoritmo. Y la fila baja de 26 píxeles a 15. Ahora mira las barras: la mano ha descubierto **qué motores levantan y bajan la yema**, y que el del lado no pinta nada ahí. Los pesos se pueden **leer**.",
    titulo="Del cañón al cuenco"), md('''
> **Para recordar:** antes de entrenar nada, pon todas las entradas en la misma escala.
'''), md('''
## 7. Lo que ve la mano: aprender mientras vive

En el apartado 5, cada paso miraba los 2.000 recuerdos. En el vídeo del principio, la mano hacía otra cosa: miraba **uno**, el que acababa de vivir, y daba un pasito. Con un solo caso la cuesta sale temblorosa, a veces equivocada. Pero de media apunta hacia abajo, y es baratísima.

Y tiene una ventaja que no tiene nadie más: **no para nunca**. Vamos a hacerle una faena. Cuando ya sabe, le movemos el ojo **tres centímetros**:
'''), code('''montar_ojo()
azar = np.random.default_rng(7)
antes, pesos, b, _ = aprender_en_directo(200, 0.04, azar)
montar_ojo([-0.15, 0.03, 0.40], [0.02, 0.02, 0.13])                    # alguien ha dado un golpe a la cámara
despues, pesos_nuevos, b_nuevo, _ = aprender_en_directo(100, 0.04, azar, pesos, b)
montar_ojo([-0.15, 0.03, 0.40], [0.02, 0.02, 0.13])
terca, _, _, _ = aprender_en_directo(100, 0.0, azar, pesos, b)        # la misma mano, con paso cero: ya no aprende
montar_ojo()

suave = lambda fallos: np.convolve(fallos, np.ones(15) / 15, mode="valid")      # media de 15 en 15, para ver la tendencia
plt.figure(figsize=(9, 3.4))
plt.plot(np.arange(len(suave(antes))) + 7, suave(antes), color=AZUL, linewidth=2)
plt.plot(np.arange(len(suave(despues))) + 207, suave(despues), color=AZUL, linewidth=2, label="sigue aprendiendo")
plt.plot(np.arange(len(suave(terca))) + 207, suave(terca), color=ROJO, linewidth=2, label="dejó de aprender")
plt.axvline(200, color=GRIS, linestyle="--")
plt.text(196, 45, "le muevo el ojo", ha="right", color="#5f6b73")
plt.xlabel("gestos")
plt.ylabel("fallo (píxeles)")
plt.legend()
plt.show()
print("Antes del golpe:", con_coma(antes[-60:].mean(), 0), "| justo después:", con_coma(despues[:8].mean(), 0), "| al final, la que aprende:", con_coma(despues[-50:].mean(), 0), "| la que no:", con_coma(terca[-50:].mean(), 0))'''), md('''
Las dos se despistan con el golpe. Una se corrige en unos veinte gestos. La otra seguirá fallando **siempre**, sin enterarse de que algo ha cambiado.

**Lo que no ve.** Ninguna sabe que le han movido el ojo. La que aprende no ha entendido nada: solo ha notado que fallaba y ha girado los mandos. Distinguir «me han movido la cámara» de «se me ha torcido un dedo» es mucho más difícil. Eso es el tema 3.9.
'''), md('''
## 8. La mente del robot
'''), code('''if hecho(preparar, dedo) and hecho(un_paso, 5.0, 20.0, 0.1):
    pesos_fila, b_fila, _ = entrenar(preparar(dedo), fila, 60, 0.1)
    # Prueba 1: ¿en qué posturas se equivoca más?
    fallo = predecir(preparar(dedo), pesos_fila, b_fila) - fila
    doblado = dedo[:, 0] + dedo[:, 2] + dedo[:, 3]
    figura, cuadro = plt.subplots(figsize=(6.5, 3.2))
    nube(cuadro, doblado, fallo, "Prueba 1. El fallo en la fila, según lo doblado que está el dedo", AZUL, ("grados doblados en total", "fallo (píxeles)"))
    plt.show()
    # Prueba 2: si empieza en otro sitio, ¿llega a lo mismo?
    finales = []
    for semilla in range(3):
        p, c = np.random.default_rng(semilla).normal(0, 100, 4), 0.0
        z = preparar(dedo)
        for _ in range(100):
            f = predecir(z, p, c) - fila
            p, c = un_paso(p, 2 * (z * f[:, None]).mean(axis=0), 0.1), un_paso(c, 2 * f.mean(), 0.1)
        finales.append([con_coma(n) for n in p])
    print("Prueba 2. Empezando en tres sitios al azar, los pesos acaban en:")
    for final in finales:
        print("  ", final)'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Ahora, los cuatro motores del dedo. Se le escapa cómo **se combinan**. Para ella, doblar la punta aporta siempre lo mismo, esté el nudillo estirado o doblado, y no es verdad.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que el mundo es una suma. La prueba 1 lo desmiente: los fallos dibujan una **curva** clarísima. Falla hacia un lado con el dedo estirado o muy cerrado, y hacia el otro a medio doblar. Esos 15 píxeles que quedan no son ruido, son **su manera de pensar**, que es recta en un mundo redondo.

**3. ¿Cómo decide?**
Sigue multiplicando y sumando.

**4. ¿Qué ha cambiado dentro al aprender?**
Cinco números, y sabemos **cómo**: cada uno se movió en contra de su culpa. La prueba 2 enseña que da igual por dónde empiece: solo hay un valle, y todas las bajadas acaban en el fondo. Con una red esto dejará de ser cierto.

**5. ¿Qué ayuda necesita ahora?**
Más práctica, no: ya está en el fondo de su valle. Más entradas, tampoco. Necesita **poder doblarse**. Una recta no puede; una neurona, sí. Es el tema siguiente.
'''), md('''
## 9. Dónde está el aprendizaje

Mira lo que ha pasado en estos dos cuadernos. En 3.2 ajustaste la recta tú, a ojo. Hoy lo ha hecho una regla que **no sabe qué es una recta**, ni una yema, ni una mano. Solo sabe bajar. Todo lo que aprenda el robot de aquí a la etapa 16 saldrá de esa misma línea: **mando − paso × cuesta**.

**Con un bebé.** Predecir, fallar y corregir un poco se parece a cómo creemos que afina sus movimientos una persona. Si te pones unas gafas que desvían la vista hacia un lado, al ir a coger un vaso fallas. A los pocos intentos aciertas. Y al quitártelas, fallas **hacia el otro lado**: tus mandos se habían movido. Es el mismo experimento que hemos hecho con el ojo.

**Dónde falla la comparación.** Tu cerebro no calcula derivadas con una fórmula, y todavía se discute cómo se reparte la culpa entre sus neuronas. Además, no olvida cada experiencia después de usarla.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| mando − paso × cuesta | En 3.4, 3.5, 3.7, 3.8, y en toda la etapa 5 |
| El tamaño del paso | En 3.11, el taller de averías |
| Poner las entradas en la misma escala | Antes de cualquier red |
| Seguir aprendiendo en marcha | En 15.4, con el robot de verdad |
'''), md('''
## 10. Hito 3.3

**Llegar al mismo error que la mejor recta posible.**

Con tus funciones, el hito entrena **ocho** predicciones (columna y fila de las cuatro yemas), cada una con los cuatro motores de su dedo y 1.500 recuerdos. Luego las examina con los 500 que no han visto. La mejor recta posible la calcula NumPy con la fórmula exacta. Tienes que quedarte a menos de un **1 %** en las ocho.

Falta que elijas los pasos y su tamaño.
'''), *turno('''
Elige cuántos pasos dar y de qué tamaño. Mira las curvas del apartado 6 para hacerte una idea.
''', '''MIS_PASOS = ...
MI_PASO = ...

def examen(pasos, paso):
    """Entrena y examina las ocho. Devuelve tu error y el mejor posible de cada una."""
    resultado = []
    for d in range(4):
        z = preparar(ordenes[:, 4 * d:4 * d + 4])
        for c in range(2):
            y = ojos[:, d, c]
            pesos, b, _ = entrenar(z[:1500], y[:1500], pasos, paso)
            tabla = np.column_stack([z, np.ones(2000)])
            exacta = np.linalg.lstsq(tabla[:1500], y[:1500], rcond=None)[0]
            resultado.append([error_tipico(predecir(z[1500:], pesos, b), y[1500:]), error_tipico(tabla[1500:] @ exacta, y[1500:])])
    return np.array(resultado)

if MIS_PASOS is ... or MI_PASO is ... or not (hecho(preparar, dedo) and hecho(un_paso, 5.0, 20.0, 0.1)):
    print("✏ Todavía no: elige los dos números, y repasa que estén hechos los ejercicios de los apartados 4 y 6")
else:
    prueba = examen(MIS_PASOS, MI_PASO)
    print("Tu error:         ", [con_coma(n) for n in prueba[:, 0]])
    print("El mejor posible: ", [con_coma(n) for n in prueba[:, 1]])
    comprueba(bool((prueba[:, 0] < 1.01 * prueba[:, 1]).all()), True)''', [
    '''MIS_PASOS = 200''',
    '''MI_PASO = 0.1'''],
    "Con 0,1 y un par de cientos de pasos sobra. Con 1 o más, explota.",
    "Con las entradas en la misma escala, casi cualquier paso entre 0,05 y 0,5 funciona. Es la gran ventaja del cuenco: perdona.",
    titulo="Tu entrenamiento"), code('''fallos = 0
if MIS_PASOS is ... or MI_PASO is ... or not (hecho(preparar, dedo) and hecho(un_paso, 5.0, 20.0, 0.1) and hecho(cuesta_a_tientas, castigo, 0) and type(respuesta_de(entrenar_recta, lado, columna, 3, 0.02)) == tuple):
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 6")
    fallos = 1
else:
    a, b, _ = entrenar_recta(lado, columna, 400, 0.02)
    exacta = np.polyfit(lado, columna, 1)
    cerca = abs(a - exacta[0]) < 0.01 and abs(b - exacta[1]) < 0.1
    print("Con un motor, tus mandos:", con_coma(a, 2), "y", con_coma(b, 1), "| los mejores:", con_coma(exacta[0], 2), "y", con_coma(exacta[1], 1))
    if not cerca:
        fallos = fallos + 1
    resultado = examen(MIS_PASOS, MI_PASO)
    for n, (tuyo, mejor) in enumerate(resultado):
        bien = np.isfinite(tuyo) and tuyo < 1.01 * mejor
        print(f"{['índice', 'corazón', 'anular', 'pulgar'][n // 2]:<8}{['columna', 'fila'][n % 2]:<8} tuyo {con_coma(tuyo, 2):>6} | mejor posible {con_coma(mejor, 2):>6}", "" if bien else "  ← lejos")
        if not bien:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 3.3 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `fallo[:, None]` | Convierte una fila de 2.000 números en una tabla de 2.000 filas y una columna, para poder multiplicarla por las cuatro entradas |
| `np.column_stack([z, np.ones(2000)])` | Añade una columna de unos: es la «entrada» del mando `b` |
| `np.linalg.lstsq(...)` | Los mínimos cuadrados de C3.2, con varias entradas, resueltos con álgebra. Lo entenderás en 3.7 |
| `n // 2` y `n % 2` | El cociente y el resto de dividir entre 2 |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.2. Lo nuevo:

| Orden | Qué hace |
|---|---|
| Bloque «Lo que ya escribiste» | `en_desviaciones`, `recta`, `error_tipico` y `separar`: son tuyas |
| `aprender_en_directo(...)` | Predice, se mueve, mira y corrige, un gesto cada vez |
| `pesos @ z` | La suma de productos: cada peso por su entrada. Aquí hay dos filas de pesos, una para la columna y otra para la fila |
| `np.outer(fallo, z)` | Todas las multiplicaciones de un fallo por una entrada: la culpa de cada peso |
| `(HASTA - DESDE) / np.sqrt(12)` | La desviación de un número sorteado por igual entre dos topes. Así no necesita el álbum |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Los números se hacen enormes, o sale `nan` o `inf` | El paso es demasiado grande. Divídelo entre 10 |
| El error **sube** desde el primer paso | Has sumado en vez de restar en `un_paso` |
| El error baja, pero lentísimo | Paso corto, o entradas sin preparar |
| Las cuestas no coinciden con las de a tientas | El fallo es predicción **menos** verdad, y no al revés |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Descenso de gradiente | Mirar hacia dónde baja el error y dar un paso hacia ahí, muchas veces |
| Gradiente | Las cuestas de todos los mandos, juntas |
| Tasa de aprendizaje (*learning rate*) | El tamaño del paso |
| Peso | El mando que multiplica a una entrada |
| Curva de aprendizaje | El error, paso a paso |

**Sigue en C3.3**, el cuaderno de ciencia: de dónde salen las cuestas, cuál es el paso más largo que no explota y por qué el simulador y el aprendizaje se rompen por el mismo sitio.
''')]
