"""El cuaderno C3.3: de dónde salen las cuestas, y cuál es el paso más largo que no explota. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import HECHO, MEMORIA, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- L. Lo que usa este cuaderno ---
ordenes, cuerpos, ojos, fotos_pequenas = leer_album()
lado, columna = ordenes[:, 1], ojos[:, 0, 0]

def cuesta_a_tientas(funcion, donde, h=0.001):
    return (funcion(donde + h) - funcion(donde - h)) / (2 * h)

def bajar(curvas, paso, pasos, salida):
    """Baja por un valle de dos mandos. curvas: lo cerrada que es la U en cada dirección. Devuelve el camino."""
    mandos, camino = np.array(salida, float), [np.array(salida, float)]
    for _ in range(pasos):
        mandos = mandos - paso * 2 * np.array(curvas) * mandos
        camino.append(mandos.copy())
    return np.array(camino)

def mapa_del_valle(cuadro, curvas, camino, titulo):
    x, y = np.meshgrid(np.linspace(-1.2, 1.2, 100), np.linspace(-1.2, 1.2, 100))
    cuadro.contourf(x, y, np.sqrt(curvas[0] * x ** 2 + curvas[1] * y ** 2), levels=12, cmap="Blues_r")
    cuadro.plot(camino[:, 0], camino[:, 1], "o-", color=ROJO, markersize=3, linewidth=1)
    cuadro.set_xlim(-1.2, 1.2)
    cuadro.set_ylim(-1.2, 1.2)
    cuadro.set_title(titulo, fontsize=10.5)
    cuadro.set_xticks([])
    cuadro.set_yticks([])

def dos_valles(x):
    """Un paisaje con dos hondonadas, una más honda que la otra."""
    return 0.12 * x ** 4 - 1.1 * x ** 2 + 0.55 * x + 4

def rodar(funcion, salida, paso, pasos, inercia=0.0):
    """Baja por la cuesta. Con inercia, además conserva una parte de la velocidad que traía."""
    x, velocidad, camino = salida, 0.0, [salida]
    for _ in range(pasos):
        velocidad = inercia * velocidad - paso * cuesta_a_tientas(funcion, x)
        x = x + velocidad
        camino.append(x)
    return np.array(camino)

def muelle_a_pasos(rigidez, masa, paso, pasos):
    """El muelle con freno de C1.5, tan frenado que no tiene inercia: en cada paso avanza lo que tira. Devuelve por dónde va."""
    x, camino = 1.0, [1.0]
    for _ in range(pasos):
        x = x - paso * rigidez * x / masa
        camino.append(x)
    return np.array(camino)

print("Taller listo.")
'''

C = [md(r'''
# C3.3 · La cuesta, por dentro

**Etapa 3, se reconoce. Cuaderno de ciencia.** Acompaña a P3.3.

## Qué vas a entender hoy

Ya sabes entrenar. Hoy vas a entender **por qué funciona** y, sobre todo, por qué a veces no. Es lo que distingue a quien prueba números al azar hasta que suena la flauta de quien mira una curva y dice «baja el paso a la mitad».

1. De dónde salen las dos fórmulas de las cuestas. Las vas a **deducir**, y es corto.
2. Cuál es exactamente **el paso más largo** que no explota. Hay una fórmula, y es la misma que rompía tu simulador en la etapa 1.
3. Por qué un cañón cuesta tanto y un cuenco tan poco, **con números**.
4. Por qué mirar un solo recuerdo puede ser mejor que mirar los dos mil.

Hay cinco «✏ Tu turno». Calcula hora y tres cuartos; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("¿Cuál es la línea más importante del curso hasta hoy?", "mando nuevo = mando − paso × cuesta."),
    ("¿Qué pasaba con un paso demasiado grande?", "Rebotaba de lado a lado del valle, cada vez más lejos, hasta explotar."),
    ("¿Qué hubo que hacer con las cuatro entradas para que aprendiera?", "Ponerlas en la misma escala, contándolas en desviaciones."),
]), md('''
## 1. Preparar el taller

El de siempre, con tu álbum.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + MEMORIA + HECHO + RECTAS + CORRECTOR + EXTRA, True), md(r'''
## 2. De dónde salen las cuestas

Empieza por **un solo recuerdo**: una orden $x$ y la columna $y$ que se vio. El castigo es el fallo al cuadrado:

$$\text{castigo} = (\underbrace{a x + b - y}_{\text{fallo}})^2$$

Quiero saber cuánto cambia el castigo si muevo `a` una pizca. Es una cadena de dos eslabones:

1. Si muevo `a` una pizca, el fallo cambia **$x$ pizcas**, porque `a` multiplica a $x$. Con una orden de 8 grados, tocar `a` se nota ocho veces; con una orden de 0, no se nota nada.
2. Si el fallo cambia una pizca, su cuadrado cambia **$2 \cdot$ fallo pizcas**: es la derivada de «algo al cuadrado».

Y las dos cosas ocurren seguidas, así que se **multiplican**:

$$\text{cuesta de } a = 2 \cdot \text{fallo} \cdot x \qquad\qquad \text{cuesta de } b = 2 \cdot \text{fallo} \cdot 1$$

La segunda es igual, solo que `b` no multiplica a nada: mover `b` una pizca mueve el fallo justo una pizca. Con muchos recuerdos se hace la media. Y ya está.
'''), *turno('''
Escribe las dos cuestas **de un solo recuerdo**, siguiendo los dos eslabones.
''', '''def cuestas_de_uno(x, y, a, b):
    fallo = a * x + b - y
    return ..., ...

comprueba([n if n is ... else round(float(n), 3) for n in cuestas_de_uno(3, 10, 2, 1)], [-18.0, -6.0])
if hecho(cuestas_de_uno, 3, 10, 2, 1):
    a, b = -1.0, 250.0
    print("orden     vio   predice   culpa de a   culpa de b")
    for n in [0, 3, 5, 9]:
        ca, cb = cuestas_de_uno(lado[n], columna[n], a, b)
        print(f"{con_coma(lado[n]):>5} {con_coma(columna[n]):>7} {con_coma(recta(lado[n], a, b)):>9} {con_coma(ca):>12} {con_coma(cb):>12}")''', [
    '''    return 2 * fallo * x, 2 * fallo'''],
    "`2 * fallo * x` y `2 * fallo`, separados por una coma.",
    "Es un **reparto de culpas**. Cada recuerdo dice cuánto y hacia dónde habría que girar cada mando para que él, y solo él, quedara contento. Entrenar es escucharlos a todos y hacer caso a la media.",
    titulo="La culpa de cada mando"), md('''
> **Para recordar:** la culpa de un peso es el **fallo** por la **entrada** que le llegó. En 3.4, esa frase, repetida hacia atrás, entrenará una red entera.
'''), md(r'''
## 3. El paso más largo que no explota

### 3.1. Cada paso multiplica

Con un solo mando, el valle es una parábola: castigo = $A \cdot d^2$ + algo fijo, donde $d$ es **lo que te falta para llegar al fondo**, y $A$, lo **cerrada** que es la U. La cuesta es $2Ad$. Das un paso:

$$d_{\text{nuevo}} = d - \text{paso} \cdot 2 A d = \underbrace{(1 - 2 \cdot \text{paso} \cdot A)}_{\text{factor}} \cdot d$$

Fíjate en lo que dice: **cada paso multiplica lo que falta por el mismo número**. Todo depende de ese factor.

| Factor | Qué pasa |
|---|---|
| Entre 0 y 1 | Te acercas sin pasarte. Con 0,5, cada paso recorre la mitad de lo que falta |
| Justo 0 | Llegas de un solo paso |
| Entre −1 y 0 | Te pasas de largo, pero cada vez menos. Rebotas y llegas |
| Menor que −1 | Te pasas, y cada vez **más**. Explota |
'''), *turno('''
Escribe el factor. En la recta de P3.3, con `b` quieto, `A` es la media de los cuadrados de las órdenes.

La celda predice con él los cuatro casos que viste en P3.3.
''', '''def factor(paso, A):
    return ...

comprueba(limpio(factor(0.1, 2)), 0.6)
if hecho(factor, 0.1, 2):
    A = (lado ** 2).mean()
    print("A =", con_coma(A, 2))
    castigo = lambda a: ((recta(lado, a, 252) - columna) ** 2).mean()
    fondo = ((columna - 252) * lado).mean() / A
    for paso in [0.0005, 0.02, 0.054, 0.06]:
        falta = 0 - fondo
        a = 0.0
        for _ in range(10):
            a = a - paso * cuesta_a_tientas(castigo, a)
        print(f"paso {con_coma(paso, 4)}: factor {con_coma(factor(paso, A), 2):>5} | tras 10 pasos, lo que falta debería ser {con_coma(falta * factor(paso, A) ** 10, 3):>6} y es {con_coma(a - fondo, 3):>6}")''', [
    '''    return 1 - 2 * paso * A'''],
    "`1 - 2 * paso * A`.",
    "Clavado, con tres decimales. No hace falta entrenar para saber qué va a pasar: basta con un número.",
    titulo="El factor"), md(r'''
### 3.2. El límite

Explota cuando el factor baja de −1. O sea, cuando $1 - 2 \cdot \text{paso} \cdot A < -1$. Despejando:

$$\text{paso máximo} = \frac{1}{A}$$

**Cuanto más cerrada es la U, más corto tiene que ser el paso.**

Y ahora, la sorpresa. En C1.5 programaste un muelle con freno, y con pasos de tiempo largos **explotaba**. Míralos juntos:
'''), *turno('''
Escribe el paso máximo. La celda lo prueba por los dos lados: un 5 % por debajo y un 5 % por encima. Primero en el aprendizaje, y luego en un muelle muy frenado, que en cada paso avanza `rigidez / masa` veces lo que le falta.
''', '''def paso_maximo(A):
    return ...

comprueba(limpio(paso_maximo(4)), 0.25)
if hecho(paso_maximo, 4) and hecho(factor, 0.1, 2):
    A = (lado ** 2).mean()
    print("Paso máximo de la recta:", con_coma(paso_maximo(A), 4))
    rigidez, masa = 50, 0.5
    print("Paso de tiempo máximo del muelle:", con_coma(paso_maximo(rigidez / masa / 2), 4), "segundos")
    figura, cuadros = plt.subplots(1, 2, figsize=(11, 3.1), sharey=True)
    for veces, color in [(0.95, VERDE), (1.05, ROJO)]:
        cuadros[0].plot([factor(veces * paso_maximo(A), A) ** n for n in range(26)], "o-", color=color, markersize=3, label=f"{round(100 * veces)} % del máximo")
        cuadros[1].plot(muelle_a_pasos(rigidez, masa, veces * paso_maximo(rigidez / masa / 2), 25), "o-", color=color, markersize=3)
    cuadros[0].set_title("aprender: lo que le falta al mando", fontsize=10.5)
    cuadros[1].set_title("simular: lo que le falta al muelle", fontsize=10.5)
    for cuadro in cuadros:
        cuadro.set_xlabel("pasos")
    cuadros[0].legend()
    plt.show()''', [
    '''    return 1 / A'''],
    "`1 / A`.",
    "**Es la misma gráfica.** El castigo tira del mando hacia el fondo igual que un muelle tira de una bola, y dar pasos demasiado largos rompe los dos por el mismo motivo: actúas con información vieja. Simular y aprender se parecen mucho más de lo que parece.",
    titulo="El límite"), md('''
> **Para recordar:** cada paso multiplica lo que falta por un factor. Si pasa de 1 (en cualquiera de los dos sentidos), explota.
'''), md(r'''
## 4. El cañón

Con dos mandos hay **dos** curvaturas: una por cada dirección del valle. Y un solo paso para las dos. Ahí está el drama:

- El paso no puede ser mayor que el que aguanta la dirección **más cerrada**.
- Con ese paso, la dirección **más abierta** apenas avanza.
'''), code('''figura, cuadros = plt.subplots(1, 3, figsize=(12.5, 4))
for cuadro, (curvas, nombre) in zip(cuadros, [([1, 1], "un cuenco"), ([1, 8], "un valle, 8 a 1"), ([1, 40], "un cañón, 40 a 1")]):
    camino = bajar(curvas, 0.9 / max(curvas), 30, [-1, 0.9])
    mapa_del_valle(cuadro, curvas, camino, f"{nombre}: 30 pasos")
plt.show()'''), md(r'''
¿Cuántos pasos hacen falta? Si usas la mitad del paso máximo, la dirección cerrada llega de golpe (factor 0), y la abierta se queda con un factor de $1 - \dfrac{1}{\text{razón}}$, donde la *razón* es cuántas veces más cerrada es una que la otra.
'''), *turno('''
Cuenta cuántos pasos hacen falta para que quede menos del 1 % de lo que faltaba. Empieza con `queda = 1` y en cada vuelta multiplícalo por el factor. En el hueco va ese factor.
''', '''def pasos_necesarios(razon):
    por_paso = ...
    if por_paso is ...:
        return ...
    queda, pasos = 1.0, 0
    while queda > 0.01:
        queda = queda * por_paso
        pasos = pasos + 1
    return pasos

comprueba(pasos_necesarios(10), 44)
if hecho(pasos_necesarios, 10):
    def razon_de(entradas):
        """Lo cerrada que es la dirección más cerrada, entre lo cerrada que es la más abierta."""
        tabla = np.column_stack([entradas, np.ones(len(entradas))])
        curvas = np.linalg.eigvalsh(tabla.T @ tabla / len(tabla))
        return curvas[-1] / curvas[0]
    dedo = ordenes[:, :4]
    for nombre, entradas in [("tal cual", dedo), ("en desviaciones", en_desviaciones(dedo))]:
        razon = razon_de(entradas)
        print(f"entradas {nombre:<16} razón {con_coma(razon, 1):>8} | pasos necesarios: {pasos_necesarios(razon)}")''', {
    "    por_paso = ...": "    por_paso = 1 - 1 / razon"},
    "`1 - 1 / razon`.",
    "Ahí está la explicación de lo que viste en P3.3. Con las entradas tal cual hacían falta **casi doscientos mil** pasos. En desviaciones, unos pocos. El mismo problema, los mismos datos y el mismo algoritmo: solo has cambiado las unidades.",
    titulo="Lo que cuesta un cañón"), md('''
(`razon_de` usa una herramienta del álgebra, los *autovalores*, que mide lo cerrado que es un valle en cada dirección. No hace falta entenderla todavía.)

**Buen sitio para parar.**
'''), md('''
## 5. ¿Dos mil recuerdos o uno?

Para dar un paso, ¿hace falta preguntar a los 2.000 recuerdos? La cuesta es una **media**. Y de C2.5 sabes qué le pasa a una media con menos datos: baila más, con la raíz de cuántos son.
'''), *turno('''
Coge `cuantos` recuerdos al azar y calcula con ellos la cuesta de `a`: 2 por la media de fallo por entrada. `elegidos` ya son sus posiciones, así que usa `x[elegidos]` y `fallo[elegidos]`.
''', '''def cuesta_con_pocos(x, fallo, cuantos, azar):
    elegidos = azar.integers(0, len(x), cuantos)
    return ...

comprueba(limpio(cuesta_con_pocos(np.array([2.0, 2.0]), np.array([3.0, 3.0]), 5, np.random.default_rng(0))), 12.0)
if hecho(cuesta_con_pocos, np.array([2.0, 2.0]), np.array([3.0, 3.0]), 5, np.random.default_rng(0)):
    z = en_desviaciones(lado)
    fallo = recta(z, 0, 252) - columna
    azar = np.random.default_rng(1)
    print("La cuesta con los 2.000:", con_coma(2 * (fallo * z).mean()))
    for cuantos in [1, 4, 16, 64, 256]:
        varias = np.array([cuesta_con_pocos(z, fallo, cuantos, azar) for _ in range(2000)])
        print(f"con {cuantos:>3}: de media {con_coma(varias.mean()):>5} | baila {con_coma(varias.std()):>5} | apunta al lado bueno {con_coma(100 * (varias > 0).mean(), 0):>3} de cada 100 veces")''', [
    '''    return 2 * (fallo[elegidos] * x[elegidos]).mean()'''],
    "`2 * (fallo[elegidos] * x[elegidos]).mean()`.",
    "Con **uno solo**, la cuesta baila mucho, pero de media es la misma, y casi siempre señala el lado bueno. ¿Prefieres un paso perfecto, o dos mil pasos torpes por el mismo precio? Los torpes ganan de calle.",
    titulo="Preguntar a unos pocos"), md('''
Por eso las redes se entrenan con **lotes** (*batches*) de 32 o 64 ejemplos: bastante baratos y no demasiado temblorosos. Tiene hasta nombre propio, descenso de gradiente **estocástico**, que quiere decir «al azar».

Hay un precio. Con pasos torpes nunca te quedas quieto en el fondo: bailas a su alrededor. Por eso se empieza con pasos largos, para llegar pronto, y se acortan al final, para posarse.
'''), md('''
## 6. Lo que ve la mano: cuánto tarda en adaptarse

En P3.3 movimos el ojo de la mano, y se corrigió «en unos veinte gestos». ¿Podíamos haberlo **predicho**? Sí. Sus entradas están en desviaciones, así que la curvatura es 1. Y daba pasos de 0,04:
'''), code('''if hecho(factor, 0.1, 2):
    f = factor(0.04, 1)
    print("Cada gesto deja un", con_coma(100 * f, 0), "% de lo que falta")
    for gestos in [5, 10, 20, 40]:
        print(f"   tras {gestos} gestos queda el {con_coma(100 * f ** gestos, 0)} %")
    print()
    for paso in [0.005, 0.04, 0.2]:
        n = 1
        while factor(paso, 1) ** n > 0.2:
            n = n + 1
        print(f"con un paso de {con_coma(paso, 3)}, recupera el 80 % en {n} gestos")'''), md('''
Entonces, ¿por qué no poner un paso enorme y adaptarse al instante? Porque con un solo ejemplo por paso, el paso también decide **cuánto caso haces a cada anécdota**. Con 0,2, la mano cambiaría de opinión con cada gesto raro.

Es un dilema que no tiene solución perfecta, y que tú conoces bien: aprender deprisa es olvidar deprisa. Quien cambia de idea con cada cosa que le pasa no aprende más, sino peor.

> **Para recordar:** el paso decide dos cosas a la vez: lo rápido que aprendes y lo rápido que olvidas.
'''), md('''
## 7. Cuando hay más de un valle

Las rectas tienen un solo valle. Las redes, no. Mira este paisaje de dos hondonadas: bajar te lleva **a la que tengas más cerca**, no a la mejor.
'''), code('''x = np.linspace(-3.6, 3.4, 300)
figura, cuadros = plt.subplots(1, 2, figsize=(11.5, 3.5), sharey=True)
for cuadro, inercia, titulo in [(cuadros[0], 0.0, "bajar sin más"), (cuadros[1], 0.93, "bajar con inercia")]:
    cuadro.plot(x, dos_valles(x), color=GRIS, linewidth=1.5)
    for salida, color in [(-0.7, AZUL), (3.1, ROJO)]:
        camino = rodar(dos_valles, salida, 0.03, 200, inercia)
        cuadro.plot(camino, dos_valles(camino), "o-", color=color, markersize=3, linewidth=0.6)
        cuadro.plot(camino[-1], dos_valles(camino[-1]), "o", color=color, markersize=11)
    cuadro.set_title(titulo, fontsize=10.5)
plt.show()'''), md('''
A la izquierda, la roja se queda atrapada en el valle malo: allí el suelo es llano, y para ella eso es «el fondo». A la derecha le damos **inercia**, como a una bola que rueda. Conserva parte de su velocidad, y sube la cuesta de enfrente con el impulso que traía.

La reconoces, ¿verdad? Una masa, un muelle y un freno. **Es el sistema de P1.5.** Los métodos con los que se entrenan hoy casi todas las redes, como el que usaremos en 3.5, llevan dentro esa bola.
'''), md('''
## 8. Errores típicos

| Error | Qué se ve | Cómo se arregla |
|---|---|---|
| Paso demasiado largo | El error sube, o sale `nan` | Dividir entre 3 o entre 10 |
| Paso demasiado corto | La curva baja recta y despacio, sin aplanarse | Multiplicar por 3 |
| Entradas en escalas distintas | O explota o no avanza, con cualquier paso | En desviaciones |
| Signo cambiado | El error sube siempre, aun con pasos diminutos | Comprobar la cuesta a tientas |
| Parar en cuanto la curva «parece plana» | Se deja la mitad sin aprender | Mirar más pasos. En un cañón, plano no es el fondo |

## 9. Qué está simplificado

- **Los cañones de verdad van torcidos.** Aquí iban alineados con los mandos. Si dos entradas están muy correlacionadas, el valle se tuerce, y ponerlo todo en desviaciones no lo arregla del todo.
- **El límite 1/A** es exacto con una parábola. En una red, la curvatura cambia por el camino, y el paso que servía al principio puede explotar después.
- **En los paisajes de las redes grandes**, con millones de mandos, los valles malos aislados son menos problema de lo que parece en un dibujo: casi siempre hay alguna dirección por la que seguir bajando.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.3. Lo nuevo está en L.

| Orden | Qué hace |
|---|---|
| `bajar(curvas, paso, pasos, salida)` | Descenso de gradiente en un valle inventado, del que sabemos las dos curvaturas |
| `mapa_del_valle(...)` | El paisaje con el camino encima |
| `rodar(funcion, salida, paso, pasos, inercia)` | En cada paso guarda una parte de la velocidad y le suma el empujón de la cuesta |
| `muelle_a_pasos(...)` | El muelle de C1.5 cuando el freno manda más que la masa |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Curvatura | Lo cerrada que es una curva. Decide el paso máximo |
| Factor de convergencia | Por cuánto se multiplica en cada paso lo que falta para llegar |
| Lote (*batch*) | Los pocos ejemplos con los que se calcula cada paso |
| Estocástico | Al azar |
| Mínimo local | Un valle que no es el más hondo |
| Inercia (*momentum*) | Conservar parte de la velocidad al bajar |

**Sigue en P3.4.** Sabes bajar cualquier cuesta. Ahora toca cambiar de montaña: vas a construir una **neurona** con tus manos, y con unas pocas la mano aprenderá una curva que ninguna recta puede.
''')]
