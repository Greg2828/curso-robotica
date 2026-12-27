"""El cuaderno C5.4: el descuento, la ecuación de Bellman y aprender de cada paso. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. El pasillo que patina de C5.3 y una habitación de 5 x 5 ---
AZAR = np.random.default_rng(54)
CASILLAS = 8                                                 # el pasillo: la salida es la última

def recorrer(desde, gamma):
    """Un paseo por el pasillo, siempre hacia la salida. Devuelve lo que valió: el premio, 1, descontado por lo que tardó."""
    casilla, espera = desde, 0
    while casilla < CASILLAS - 1:
        casilla += AZAR.uniform() < 0.8
        espera += 1
    return gamma ** espera

PAREDES = {(1, 1), (1, 2), (1, 3), (3, 3), (3, 4), (3, 1)}    # la habitación: filas y columnas del 0 al 4
SALIDA = (4, 4)
MOVERSE = [(-1, 0), (1, 0), (0, -1), (0, 1)]                  # arriba, abajo, izquierda, derecha

def dar_un_paso(sitio, movimiento):
    """8 de cada 10 veces va adonde se le dice; las otras 2, a cualquier lado. Devuelve el sitio nuevo y el premio."""
    if AZAR.uniform() < 0.2:
        movimiento = AZAR.integers(4)
    nuevo = (sitio[0] + MOVERSE[movimiento][0], sitio[1] + MOVERSE[movimiento][1])
    if nuevo in PAREDES or not (0 <= nuevo[0] < 5 and 0 <= nuevo[1] < 5):
        nuevo = sitio
    return nuevo, float(nuevo == SALIDA)

def dibujar_habitacion(notas, titulo=""):
    """Lo que vale cada casilla, y la flecha que elegiría."""
    plt.figure(figsize=(4.4, 4.2))
    mejores = notas.max(axis=2)
    plt.imshow(mejores, cmap="Greens", vmin=0, vmax=1.1)
    for fila in range(5):
        for columna in range(5):
            if (fila, columna) in PAREDES:
                plt.gca().add_patch(plt.Rectangle((columna - 0.5, fila - 0.5), 1, 1, color=GRIS))
            elif (fila, columna) == SALIDA:
                plt.text(columna, fila, "salida", ha="center", va="center", fontsize=9)
            elif mejores[fila, columna] > 0:
                plt.text(columna, fila, "↑↓←→"[notas[fila, columna].argmax()] + "\\n" + con_coma(mejores[fila, columna], 2), ha="center", va="center", fontsize=9)
    plt.title(titulo, fontsize=10)
    plt.xticks([])
    plt.yticks([])
    plt.grid(False)
    plt.show()

print("Taller listo.")
'''

C = [md(r'''
# C5.4 · Un paso por delante

**Etapa 5, mueve cosas. Cuaderno de ciencia.** Acompaña a P5.4.

## Qué vas a entender hoy

En P5.4, una regla de una línea, repetida once veces, encontró todos los caminos más cortos. Parece magia. Hoy la abrimos.

1. El **descuento**: por qué 0,9, y qué cambia si pones otro número.
2. La **ecuación de Bellman** entera, con premios y con azar.
3. Por qué los barridos acaban siempre en el mismo sitio, empieces donde empieces.
4. Cómo aprender los valores **sin tabla de saltos**, corrigiendo un poco después de cada paso.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es buen sitio para parar.
'''), recuerda([
    ("¿Qué es el valor de una situación?", "Lo bien que se puede acabar desde ella (P5.4)."),
    ("Con probabilidad 0,8 ganas 10, y si no, nada. ¿Qué valor esperado tiene?", "8: cada premio por su probabilidad, y se suma (C5.1)."),
    ("¿Qué es `0.9 ** 3`?", "0,9 multiplicado por sí mismo tres veces: 0,729."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. Un premio que se derrite

¿Prefieres 100 euros hoy o 100 dentro de un año? Hoy, claro. ¿Y 90 hoy o 100 dentro de un año? Ahí ya dudas. Si dudas justo ahí, tu descuento anual es 0,9.

Un premio que tarda $k$ pasos en llegar vale hoy:

$$\gamma^k \cdot \text{premio}$$

$\gamma$ es la letra griega **gamma**. Es la paciencia: con 0, solo te importa el paso siguiente; con 1, te da igual esperar mil años.
'''), *turno('''
Escribe lo que vale hoy un premio que llegará dentro de `espera` pasos.
''', '''def hoy_vale(premio, espera, gamma):
    return ...

comprueba(limpio(respuesta_de(hoy_vale, 100, 2, 0.9)), 81.0)
if hecho(hoy_vale, 1, 1, 0.5):
    esperas = np.arange(0, 60)
    plt.figure(figsize=(7, 3))
    for gamma, color in [(0.5, ROJO), (0.9, AZUL), (0.99, VERDE)]:
        plt.plot(esperas, [hoy_vale(100, k, gamma) for k in esperas], color=color, linewidth=2, label=f"gamma = {con_coma(gamma, 2)}")
        print(f"gamma {con_coma(gamma, 2)}: 1 euro en cada paso, para siempre, vale hoy {con_coma(sum(hoy_vale(1, k, gamma) for k in range(5000)))} euros")
    plt.xlabel("pasos de espera")
    plt.ylabel("lo que valen hoy 100")
    plt.legend()
    plt.show()''', [
    '''    return premio * gamma ** espera'''],
    "`premio * gamma ** espera`.",
    "Lee la lista. Con 0,9, un euro en cada paso **para siempre** no vale infinito: vale 10. En general, `1 / (1 - gamma)`. Ese número es, más o menos, **a cuántos pasos alcanza la vista**: 2 con 0,5, 10 con 0,9 y 100 con 0,99.",
    titulo="Pájaro en mano"), md('''
Por eso no hay un gamma bueno para todo. Si tu tarea se decide en 25 pasos, con 0,5 no verás el final. Y con 0,999 verás tan lejos que costará distinguir una buena jugada de otra: todas valdrán casi lo mismo.
'''), md(r'''
## 3. La ecuación entera

En P5.4 solo había premio al llegar, y nada patinaba. El caso general tiene las dos cosas:

$$V(s) = \max_a \Big( r + \gamma \cdot \text{media de } V(s') \Big)$$

Despacio, y en castellano:

| Trozo | Se lee |
|---|---|
| $V(s)$ | Lo que vale estar en la situación $s$ |
| $\max_a$ | De todas las acciones, quédate con la mejor |
| $r$ | El premio de este paso |
| $\gamma$ | Descontado, porque llega un paso después |
| media de $V(s')$ | Lo que vale, **de media**, adonde puedes ir a parar |

Vamos al pasillo de C5.3, ahora con ocho casillas. Avanzas 8 de cada 10 veces; las otras 2 patinas y te quedas. La salida, la última, vale 1.
'''), *turno('''
`valor` es la lista de los valores. Escribe lo que vale la casilla `i`: gamma por la media de lo que puede pasar. Con 0,8 acabas en `valor[i + 1]`, y con 0,2 te quedas en `valor[i]`.
''', '''def bellman_del_pasillo(valor, i, gamma):
    return ...

comprueba(limpio(respuesta_de(bellman_del_pasillo, [0.5, 1.0], 0, 0.9)), 0.81)
listo_1 = hecho(bellman_del_pasillo, [0.5, 1.0], 0, 0.9)
if listo_1:
    def barrer_pasillo(valor, gamma=0.9):
        return np.array([bellman_del_pasillo(valor, i, gamma) for i in range(CASILLAS - 1)] + [1.0])

    valor = np.zeros(CASILLAS)
    for barrido in range(100):
        valor = barrer_pasillo(valor)
    print("casilla    con la ecuación    paseando 4.000 veces")
    for casilla in range(CASILLAS):
        print(f"{casilla + 1:>5} {con_coma(valor[casilla], 3):>16} {con_coma(np.mean([recorrer(casilla, 0.9) for _ in range(4000)]), 3):>20}")''', [
    '''    return gamma * (0.8 * valor[i + 1] + 0.2 * valor[i])'''],
    "`gamma * (0.8 * valor[i + 1] + 0.2 * valor[i])`.",
    "Las dos columnas dicen lo mismo, y salen de sitios que no se parecen en nada. La segunda es **vivirlo** miles de veces y hacer la media. La primera no da ni un paseo: mira solo a la casilla de al lado, una y otra vez.",
    titulo="Mirar un paso y fiarse"), md('''
> **Para recordar:** para saber lo que vale un sitio no hace falta llegar al final. Basta con dar un paso y preguntar a la casilla siguiente cuánto cree que vale ella.

**Buen sitio para parar.**
'''), md('''
## 4. ¿Y si las vecinas mienten?

Hay algo sospechoso. Al empezar, todos los valores son inventados. Cada casilla se fía de otra que tampoco sabe nada. ¿Por qué no se engañan todas entre sí para siempre?

Hagamos la prueba: dos pasillos que empiezan con valores **disparatados** y muy distintos. ¿Acaban de acuerdo?
'''), *turno('''
Hay que medir cuánto se parecen dos listas. Usaremos la **peor** diferencia: resta, quita el signo con `np.abs(...)`, y quédate con el mayor, `.max()`.
''', '''def desacuerdo(uno, otro):
    return ...

comprueba(limpio(respuesta_de(desacuerdo, np.array([1.0, 5.0, 2.0]), np.array([1.5, 2.0, 2.0]))), 3.0)
if listo_1 and hecho(desacuerdo, np.ones(2), np.ones(2)):
    optimista, pesimista = np.full(CASILLAS, 50.0), np.full(CASILLAS, -30.0)
    cuanto = [desacuerdo(optimista, pesimista)]
    for barrido in range(60):
        optimista, pesimista = barrer_pasillo(optimista), barrer_pasillo(pesimista)
        cuanto.append(desacuerdo(optimista, pesimista))
    plt.figure(figsize=(7, 3))
    plt.plot(cuanto, color=AZUL, linewidth=2, label="desacuerdo medido")
    plt.plot([80 * 0.9 ** k for k in range(61)], "--", color=GRIS, label="80 × 0,9 en cada barrido")
    plt.xlabel("barridos")
    plt.ylabel("peor diferencia")
    plt.legend()
    plt.show()
    print("Tras 60 barridos, la peor diferencia es", con_coma(cuanto[-1], 6))''', [
    '''    return np.abs(uno - otro).max()'''],
    "`np.abs(uno - otro).max()`.",
    "El optimista y el pesimista acaban diciendo lo mismo. En cada barrido, el desacuerdo se multiplica **como mucho** por gamma: nunca queda por encima de la raya de puntos. Las mentiras se derriten, y lo único que no se derrite es el 1 de la salida, que es verdad.",
    titulo="El optimista y el pesimista"), md('''
Esa es toda la demostración. Cada valor nuevo es gamma por una media de valores viejos. Si los viejos discrepaban en 80 como mucho, los nuevos discrepan en 72 como mucho. Y 72, en 64,8… Por eso hace falta que gamma sea **menor que 1**.
'''), md(r'''
## 5. Sin tabla: aprender de cada paso

En P5.4 la mano probó las 960 combinaciones antes de empezar. ¿Y si no se puede? ¿Y si solo tienes lo que te va pasando?

Entonces, en vez de barrer, **corriges un poco** después de cada paso. Tenías una idea de lo que valía hacer esto aquí. Lo haces. Ves lo que ha salido. Y si ha sido mejor de lo que esperabas, subes un poco la nota; si ha sido peor, la bajas.

$$\text{nota} \leftarrow \text{nota} + \text{paso} \cdot \underbrace{\big( \overbrace{r + \gamma \max \text{notas siguientes}}^{\text{lo que ha salido}} - \overbrace{\text{nota}}^{\text{lo que esperaba}} \big)}_{\text{sorpresa}}$$

A las notas se las suele llamar **Q**, y a este método, **Q-learning**. Fíjate en que hay una nota por cada **sitio y acción**: así no hace falta saber adónde lleva cada cosa.
'''), *turno('''
Escribe la corrección. `esperaba` es la nota que tenía, y `ha_salido`, lo que ha resultado. Devuelve la nota nueva: la vieja, más `paso` por la sorpresa.
''', '''def corregir(esperaba, ha_salido, paso=0.1):
    return ...

comprueba([limpio(respuesta_de(corregir, 0.5, 1.0)), limpio(respuesta_de(corregir, 0.5, 0.0))] if hecho(corregir, 0.5, 1) else Ellipsis, [0.55, 0.45])
if hecho(corregir, 0.5, 1):
    notas = np.zeros((5, 5, 4))                              # fila, columna y movimiento
    tardan = []
    for paseo in range(600):
        sitio, pasos = (0, 0), 0
        while sitio != SALIDA and pasos < 300:
            atrevido = AZAR.uniform() < max(0.05, 1 - paseo / 200)                   # explorar cada vez menos, como en P5.2
            hace = AZAR.integers(4) if atrevido else notas[sitio].argmax()
            nuevo, premio = dar_un_paso(sitio, hace)
            ha_salido = premio + (0 if nuevo == SALIDA else 0.9 * notas[nuevo].max())
            notas[sitio][hace] = corregir(notas[sitio][hace], ha_salido)
            sitio, pasos = nuevo, pasos + 1
        tardan.append(pasos)
    plt.figure(figsize=(7, 2.8))
    plt.plot(np.arange(10, 600, 20), np.array(tardan).reshape(-1, 20).mean(axis=1), "o-", color=AZUL)
    plt.xlabel("paseo")
    plt.ylabel("pasos hasta la salida")
    plt.show()
    print("Los 20 primeros paseos:", con_coma(np.mean(tardan[:20])), "pasos de media. Los 20 últimos:", con_coma(np.mean(tardan[-20:])))
    dibujar_habitacion(notas, "lo que ha aprendido, sin tabla ni plano")''', [
    '''    return esperaba + paso * (ha_salido - esperaba)'''],
    "`esperaba + paso * (ha_salido - esperaba)`.",
    "Nadie le ha enseñado el plano de la habitación. Ni siquiera lo tiene: tiene cien notas. Y mira las flechas: van a la salida desde casi cualquier sitio.",
    titulo="Aprender de la sorpresa"), md('''
Esa **sorpresa**, la diferencia entre lo que salió y lo que se esperaba, es lo que medía Schultz en las neuronas de P5.4. Cuando el zumo llega sin avisar, sorpresa: se encienden. Cuando lo anuncia una luz, ya se espera: no responden. Y si se anuncia y **no** llega, se callan de golpe: sorpresa negativa. Un algoritmo de los años ochenta resultó describir un trozo de cerebro.
'''), md('''
## 6. Y la cámara, ¿qué pinta aquí?

En la habitación hay 25 sitios. En la mesa de casillas, 240 situaciones. ¿Y si el estado fuera la **foto**? Una foto de 160 × 120 en color tiene 57.600 números, y cada uno puede valer 256 cosas. No hay tabla en el universo con tantas filas, y además nunca verías dos veces la misma.

Lo que hace falta es que fotos **parecidas** tengan valores **parecidos** sin haberlas visto. Eso ya sabes quién lo hace: una red, desde P3.5. Cambiar la tabla por una red es la idea que en 2013 puso a un programa a jugar a la consola Atari mirando solo la pantalla. Es lo que empieza en 5.5.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Gamma 1 en una tarea sin final | Los valores crecen sin parar | Menor que 1 |
| Gamma muy bajo | No ve el premio si tarda | `1 / (1 - gamma)` pasos de vista |
| Al terminar, sumar lo que vale «después» | Después de la salida no hay nada | Ahí, solo el premio |
| Paso de corrección 1 | Se cree cada golpe de suerte | Pequeño: 0,1 |
| No explorar | Hay notas que se quedan en 0 para siempre | El atrevimiento de P5.2 |

## 8. Qué está simplificado

- **La demostración** vale para tablas. Cuando la tabla se cambia por una red, ya no hay garantía de que acabe bien, y a veces no acaba. Parte del trabajo de 5.7 es domar eso.
- **El paso de corrección** debería ir bajando para que las notas se queden quietas. Con 0,1 fijo, tiemblan un poco siempre.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `recorrer(desde, gamma)` | Un paseo de verdad por el pasillo, y lo que valió |
| `dar_un_paso(sitio, movimiento)` | Mueve por la habitación: 2 de cada 10 veces, a cualquier lado |
| `PAREDES` | Un conjunto: `nuevo in PAREDES` pregunta si está dentro |
| `notas[sitio]` | `sitio` es una pareja (fila, columna), y saca las cuatro notas de ahí |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Gamma | El descuento: cuánto se derrite un premio por cada paso de espera |
| Q | La nota de hacer una acción en un sitio |
| Q-learning | Aprender esas notas corrigiendo un poco tras cada paso |
| Sorpresa | Lo que ha salido menos lo que se esperaba (*error de diferencia temporal*) |

**Sigue en P5.5.** Adiós a las casillas. Una red que mira seis números, decide dos, y se corrige con su propia experiencia.
''')]
