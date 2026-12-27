"""El cuaderno C5.9: medir la sorpresa en bits, la entropía, lo que se puede aprender y lo que no, y el progreso como guía. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. Cuatro cosas con las que entretenerse, unas se aprenden y otras no ---
AZAR = np.random.default_rng(59)
COSAS = ["abrir y cerrar", "empujar el cubo", "girar el cubo", "mirar la tele con nieve"]
COLORES = [GRIS, AZUL, VERDE, ROJO]

class Juguetes:
    """Lleva la cuenta de cuánto ha practicado la mano cada cosa, y de cuánto falla al predecirla."""
    def __init__(self):
        self.veces = np.zeros(4)

    def probar(self, cual):
        """La mano dedica un rato a esa cosa. Devuelve cuánto ha fallado al predecir, entre 0 y 1 más o menos."""
        abrir, empujar, girar, tele = self.veces
        sabe_empujar = 1 - np.exp(-empujar / 60)
        fallos = [np.exp(-abrir / 15), np.exp(-empujar / 60), np.exp(-girar / 80), 1.0]
        if cual != 2 or sabe_empujar > 0.8:                  # girar no se aprende hasta que se sabe empujar
            self.veces[cual] += 1
        return float(fallos[cual] + AZAR.normal(0, 0.01))

print("Taller listo.")
'''

C = [md(r'''
# C5.9 · Medir una sorpresa

**Etapa 5, mueve cosas. Cuaderno de ciencia.** Acompaña a P5.9.

## Qué vas a entender hoy

1. Que una sorpresa se puede **medir**, y en qué unidad. Es la misma con la que se mide lo que ocupa una foto en el móvil.
2. Por qué la tele con nieve es, para esa medida, lo más interesante del mundo.
3. Que hay dos maneras de no saber algo, y solo una tiene remedio.
4. Por qué **aburrirse** es útil, y cómo una mano que se aburre se pone los deberes en orden, de lo fácil a lo difícil.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué premiaba a la mano curiosa?", "El error de la red que adivina: cuánto se equivocaba (P5.9)."),
    ("¿Cómo se la engañaba?", "Con una lamparita que parpadeaba a cara o cruz: no hay quien la prediga (P5.9)."),
    ("¿Qué hace un logaritmo?", "Convierte multiplicaciones en sumas (C5.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. ¿Cuántas preguntas te ahorra?

Pienso un número del 1 al 8. Solo puedes preguntar cosas de sí o no. Si preguntas bien, ¿cuántas necesitas? **Tres**: «¿es mayor que 4?», «¿es mayor que 6?», «¿es el 7?». Cada pregunta parte por la mitad lo que queda.

Si te digo el número sin más, te he ahorrado tres preguntas. Se dice que la noticia valía **3 bits**. Con 16 números, 4 bits. El bit es eso: una pregunta de sí o no.

La cuenta que dice cuántas veces hay que partir por la mitad es un logaritmo, el de base 2. Y como cada número tenía una probabilidad de 1 entre 8:

$$\text{sorpresa, en bits} = -\log_2(\text{probabilidad})$$

El menos está porque los logaritmos de números menores que 1 salen negativos.
'''), *turno('''
Escríbelo: `-np.log2(probabilidad)`.
''', '''def bits(probabilidad):
    return ...

comprueba([limpio(respuesta_de(bits, 1 / 8)), limpio(respuesta_de(bits, 1 / 2))], [3.0, 1.0])
listo_1 = hecho(bits, 0.5)
if listo_1:
    for noticia, probabilidad in [("mañana sale el sol", 0.999999), ("ha salido cara", 0.5), ("ha salido un 6 en el dado", 1 / 6),
                                  ("hoy nieva en Sevilla", 1 / 5000), ("te ha tocado el Gordo con un décimo", 1 / 100000)]:
        print(f"{noticia:<38} {con_coma(bits(probabilidad), 1):>5} bits")''', [
    '''    return -np.log2(probabilidad)'''],
    "`-np.log2(probabilidad)`.",
    "Lo seguro no es noticia: cero bits. Cuanto más raro, más bits. Fíjate en que el Gordo no llega a 17: partir por la mitad cunde mucho. (Lo de Sevilla es un número puesto a ojo.)",
    titulo="Los bits de una noticia"), md('''
En P5.9 medíamos la sorpresa en milímetros, por comodidad. Es la misma idea: si la red reparte sus apuestas en forma de campana alrededor de lo que espera, cuanto más lejos cae lo que pasó, más improbable era, y más bits.
'''), md(r'''
## 3. La sorpresa que cabe esperar

Una moneda trucada sale cara 99 de cada 100 veces. Casi siempre te da una noticia aburrida, de 0,01 bits. De vez en cuando, un bombazo de 6,6. ¿Cuánto te sorprende **de media**? Como en C5.1, cada resultado por su probabilidad, y se suma:

$$\text{entropía} = \sum \text{probabilidad} \cdot \text{sus bits}$$

A esa media se la llama **entropía**. Mide lo imprevisible que es algo.
'''), *turno('''
`probabilidades` es una lista con todas, que suman 1. Multiplica cada una por sus bits y suma: `(probabilidades * bits(probabilidades)).sum()`.
''', '''def entropia(probabilidades):
    return ...

comprueba([limpio(respuesta_de(entropia, np.array([0.5, 0.5]))), limpio(respuesta_de(entropia, np.array([0.25, 0.25, 0.25, 0.25])))], [1.0, 2.0])
listo_2 = listo_1 and hecho(entropia, np.array([0.5, 0.5]))
if listo_2:
    caras = np.linspace(0.001, 0.999, 200)
    plt.figure(figsize=(6, 3))
    plt.plot(caras, [entropia(np.array([cara, 1 - cara])) for cara in caras], color=AZUL, linewidth=2)
    plt.xlabel("probabilidad de que salga cara")
    plt.ylabel("entropía, en bits")
    plt.show()
    for cara in [0.5, 0.9, 0.99]:
        print(f"Cara con probabilidad {con_coma(cara, 2)}: {con_coma(entropia(np.array([cara, 1 - cara])), 2)} bits por tirada")''', [
    '''    return (probabilidades * bits(probabilidades)).sum()'''],
    "`(probabilidades * bits(probabilidades)).sum()`.",
    "El pico está en el medio. **La moneda más imprevisible es la que no está trucada**: un bit entero en cada tirada, siempre, por muchas veces que la hayas visto. Esa era la lamparita de P5.9.",
    titulo="Lo imprevisible que es algo"), md('''
Por eso la mano se quedó pegada. Con esta medida, una pantalla de puntitos al azar es el programa más interesante de la tele: cada fotograma trae millones de bits nuevos. Y tú te aburres a los dos segundos. ¿Qué sabes tú que no sepa la fórmula?

> **Para recordar:** la entropía mide cuánto **no se puede prever**. No mide cuánto se puede **aprender**.

**Buen sitio para parar.**
'''), md('''
## 4. Dos maneras de no saber

Cuando la que adivina falla, puede ser por dos razones muy distintas:

| | No lo sé **todavía** | No lo puede saber **nadie** |
|---|---|---|
| Ejemplo | Qué hace el cubo si lo empujo por la esquina | Si la lamparita se encenderá |
| Más práctica | Lo arregla | No cambia nada |
| Varias adivinas | Cada una dice una cosa | Todas acaban diciendo lo mismo: «ni idea, la mitad» |
| En los libros | Incertidumbre *epistémica* | Incertidumbre *aleatoria* |

La última columna es la clave de P5.9. El desacuerdo entre adivinas solo mide la primera clase. Hay otra manera de distinguirlas, con **una** sola adivina: mirar no cuánto falla, sino **si falla cada vez menos**.
'''), *turno('''
`fallos` es la lista de los fallos de una actividad, en orden. El **progreso** es la media de los diez de antes, `fallos[-20:-10]`, menos la media de los diez últimos, `fallos[-10:]`. Si va mejorando, sale positivo.
''', '''def progreso(fallos):
    if len(fallos) < 20:
        return 1.0                                           # si casi no la ha probado, que la pruebe
    return ...

comprueba(limpio(respuesta_de(progreso, [0.9] * 10 + [0.6] * 10)), 0.3)
listo_3 = listo_2 and hecho(progreso, [0.9] * 20)
if listo_3:
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 3))
    for cual in range(4):
        juguetes = Juguetes()
        juguetes.veces[1] = 200 if cual == 2 else 0          # para girar, le regalamos que ya sabe empujar
        fallos = [juguetes.probar(cual) for vez in range(300)]
        cuadros[0].plot(fallos, color=COLORES[cual], linewidth=1, label=COSAS[cual])
        cuadros[1].plot(range(20, 300), [progreso(fallos[:n]) for n in range(20, 300)], color=COLORES[cual], linewidth=2)
    cuadros[0].set_title("cuánto falla al predecir", fontsize=10)
    cuadros[1].set_title("cuánto está mejorando", fontsize=10)
    cuadros[0].legend(fontsize=8)
    for cuadro in cuadros:
        cuadro.set_xlabel("veces que lo ha practicado")
    plt.show()''', [
    '''    return np.mean(fallos[-20:-10]) - np.mean(fallos[-10:])'''],
    "`np.mean(fallos[-20:-10]) - np.mean(fallos[-10:])`.",
    "A la izquierda, la tele gana siempre: es donde más falla. A la derecha, la tele está en **cero** de principio a fin. Y lo que ya se domina también acaba en cero. Lo único que da progreso es lo que está a medio aprender.",
    titulo="Si falla cada vez menos"), md('''
Eso es **aburrirse**: que el progreso llegue a cero. Y sirve para dos cosas a la vez. Te saca de lo que ya sabes, y te saca de lo que no se puede saber.
'''), md('''
## 5. Una mano que se pone los deberes

Le damos los cuatro juguetes y una sola regla: dedícate a lo que **más te esté haciendo mejorar**. Uno de cada diez ratos, prueba cualquier cosa, por si acaso (es el «explorar» de P5.2).

Hay una dificultad escondida: girar el cubo **no se aprende** mientras no se sepa empujarlo. A la mano no se lo decimos.
'''), *turno('''
`progresos` es una lista con el progreso de cada juguete. Devuelve el puesto del mayor, con `np.argmax`.
''', '''def que_hago_ahora(progresos):
    return ...

comprueba(int(que_hago_ahora([0.1, 0.4, 0.0, -0.1])) if hecho(que_hago_ahora, [0.1, 0.4]) else Ellipsis, 1)
listo_4 = listo_3 and hecho(que_hago_ahora, [0.1, 0.4, 0.0, -0.1])
if listo_4:
    def jugar(elegir, ratos=560):
        juguetes, diario, hizo = Juguetes(), [[], [], [], []], []
        for rato in range(ratos):
            cual = int(AZAR.integers(4)) if AZAR.random() < 0.1 else int(elegir(diario))
            diario[cual].append(juguetes.probar(cual))
            hizo.append(cual)
        return np.array(hizo), juguetes

    por_progreso, juguetes = jugar(lambda diario: que_hago_ahora([progreso(fallos) for fallos in diario]))
    por_sorpresa, _ = jugar(lambda diario: np.argmax([np.mean(fallos[-10:]) if fallos else 1.0 for fallos in diario]))
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 3.2), sharey=True)
    for cuadro, hizo, titulo in [(cuadros[0], por_sorpresa, "busca lo que más le sorprende"), (cuadros[1], por_progreso, "busca lo que más le hace mejorar")]:
        partes = np.array([[100 * (hizo[desde:desde + 70] == cual).mean() for cual in range(4)] for desde in range(0, 560, 70)])
        cuadro.stackplot(np.arange(35, 560, 70), partes.T, colors=COLORES, labels=COSAS, alpha=0.8)
        cuadro.set_title(titulo, fontsize=10)
        cuadro.set_xlabel("ratos de juego")
    cuadros[0].set_ylabel("de cada 100 ratos")
    cuadros[1].legend(fontsize=8, loc="center left", bbox_to_anchor=(1, 0.5))
    plt.show()
    print("La del progreso ha dedicado a cada cosa:", {cosa: int((por_progreso == n).sum()) for n, cosa in enumerate(COSAS)})''', [
    '''    return np.argmax(progresos)'''],
    "`np.argmax(progresos)`.",
    "A la derecha, un temario que nadie ha escrito: un rato de todo, luego **empujar**, y en cuanto sabe empujar, **girar**. A la tele no va más que cuando toca probar por probar. A la izquierda, la que busca sorpresas se reparte entre la tele y girar el cubo. Con girar no avanza nunca, porque le falta saber empujar, y como empujar ya no le parece lo más sorprendente, no lo practica. **Ir a por lo más difícil no es lo mismo que ir a por lo que más enseña.**",
    titulo="Lo que más me hace mejorar"), md('''
Celeste Kidd y otros investigadores enseñaron a bebés de siete y ocho meses secuencias de cosas que aparecían en una pantalla, unas previsibles y otras no. Midieron cuándo apartaban la vista. La apartaban antes con lo **demasiado previsible** y también con lo **demasiado sorprendente**. Donde más aguantaban era en el medio. Lo llamaron el efecto **Ricitos de Oro**, por la niña del cuento: ni muy caliente ni muy fría.
'''), md('''
## 6. Y la cámara, ¿qué pinta aquí?

Mucho. Imagina que la que adivina tuviera que predecir la **foto** siguiente, píxel a píxel. Una foto de 160 × 120 en color son 57.600 números. Un reflejo que se mueve, el ruido de una cámara de verdad, una cortina con el aire… Todo eso cambia sin que la mano tenga nada que ver, y no hay quien lo prevea. Cada cámara de verdad lleva una tele con nieve **dentro**.

El remedio es el de siempre en este curso: no predecir la foto, sino lo que un ojo entrenado saca de ella. Dónde está el cubo son dos números. Lo que no depende de la mano ni le importa, se ha quedado fuera.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Premiar el error a secas en un sitio con ruido | La mano se queda mirando el ruido | Desacuerdo o progreso |
| Premiar solo el progreso, con pocos datos | La mano abandona antes de empezar: en los primeros ratos aún no mejora | Mezclarlo con algo de azar |
| Dar mucha curiosidad y poco premio de fuera | Sabe mucho del cubo y no lo lleva a ninguna parte | La curiosidad, en pequeño, e ir bajándola |
| Creer que más entropía es más información útil | La nieve de la tele tiene más entropía que una película | Pregunta si se puede aprender |

El segundo error lo cometí preparando P5.9: probé a premiar el progreso con el cubo de verdad, y en tres de cuatro semillas la mano descubrió menos que moviéndose al azar. Tocaba el cubo tan pocas veces al principio que la adivina no llegaba a mejorar, y se «aburrió» antes de tiempo. Por eso allí se usa el desacuerdo.

## 8. Qué está simplificado

- **Los juguetes son inventados.** Los fallos bajan con una curva puesta por mí, no salen de una red.
- **El orden sale solo, pero ayudado.** Solo hay cuatro cosas y se distinguen muy bien. En el mundo no hay una lista de actividades: hay que inventársela, y eso sigue siendo un problema abierto.
- **Nadie sabe si un bebé calcula su progreso.** Se comporta de manera parecida, y de ahí a que haga esa cuenta hay un trecho.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `np.log2(x)` | Cuántas veces hay que partir por la mitad |
| `juguetes.probar(cual)` | Un rato con ese juguete. Devuelve cuánto ha fallado al predecirlo |
| `fallos[-20:-10]` | Del vigésimo por el final al undécimo por el final: diez números |
| `plt.stackplot(x, partes.T)` | Una gráfica de franjas apiladas, que juntas suman 100 |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Bit | Lo que vale una respuesta de sí o no |
| Entropía | La sorpresa media: lo imprevisible que es algo |
| Incertidumbre epistémica | Lo que no sé todavía. Se cura practicando |
| Incertidumbre aleatoria | Lo que no puede saber nadie. No se cura |
| Progreso de aprendizaje | Cuánto menos fallo ahora que hace un rato |

**Sigue en P5.10.** Una mano aprende justo lo que le premias. ¿Y si le has premiado, sin querer, otra cosa?
''')]
