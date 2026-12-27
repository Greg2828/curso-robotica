"""El cuaderno C5.7: aprender de recuerdos ajenos, el optimismo del máximo, la copia lenta y la temperatura. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. La habitación de C5.4, y alguien que la recorre dando tumbos ---
AZAR = np.random.default_rng(57)
PAREDES = {(1, 1), (1, 2), (1, 3), (3, 3), (3, 4), (3, 1)}    # filas y columnas, del 0 al 4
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

def pasear(decide, limite=2000):
    """Un paseo entero desde la esquina. Devuelve los recuerdos: (sitio, movimiento, premio, sitio nuevo)."""
    sitio, recuerdos = (0, 0), []
    while sitio != SALIDA and len(recuerdos) < limite:
        movimiento = decide(sitio)
        nuevo, premio = dar_un_paso(sitio, movimiento)
        recuerdos.append((sitio, movimiento, premio, nuevo))
        sitio = nuevo
    return recuerdos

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
# C5.7 · Aprender de lo viejo

**Etapa 5, mueve cosas. Cuaderno de ciencia.** Acompaña a P5.7.

## Qué vas a entender hoy

SAC tiene cuatro piezas, y cada una está ahí porque algo se rompía sin ella. Hoy lo verás romperse, en pequeño.

1. Por qué se puede aprender el camino recto **viendo andar a alguien que va dando tumbos**.
2. Por qué quedarse siempre con la mejor nota hincha las notas.
3. Por qué preguntarse a uno mismo puede acabar en disparate.
4. Qué hace exactamente el gusto por la sorpresa.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es una nota Q?", "Lo que vale hacer esto estando aquí (C5.4)."),
    ("¿Qué guarda la memoria de P5.7?", "Lo que vio, lo que hizo, el premio y lo que vio después."),
    ("¿Qué es la varianza?", "Lo que se desvían entre sí las opiniones (C5.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md('''
## 2. Los recuerdos de un borracho

La habitación de C5.4. La recorre alguien que no tiene ni idea: en cada casilla tira una moneda de cuatro caras. Acaba saliendo, claro, pero después de dar mil vueltas.

Nosotros **no nos movemos**. Solo tenemos su cuaderno de notas: estaba aquí, fue hacia allá, acabó acullá. ¿Se puede aprender a ir recto con eso?
'''), *turno('''
Es la regla de C5.4, aplicada a un recuerdo. Lo que ha salido es el `premio`, más 0,9 por **la mejor** de las `notas_despues` (con `.max()`).
''', '''def lo_que_ha_salido(premio, notas_despues):
    return ...

comprueba(limpio(respuesta_de(lo_que_ha_salido, 0.0, np.array([0.2, 0.5, 0.1, 0.0]))), 0.45)
listo_1 = hecho(lo_que_ha_salido, 0.0, np.zeros(4))
if listo_1:
    recuerdos = []
    for vez in range(60):
        recuerdos += pasear(lambda sitio: AZAR.integers(4))
    print(f"El que va a tumbos tarda {round(len(recuerdos) / 60)} pasos de media en salir. Tenemos {len(recuerdos)} recuerdos suyos")
    notas = np.zeros((5, 5, 4))
    for repaso in range(60000):                              # repasar recuerdos sueltos, sin dar un solo paso
        sitio, hizo, premio, nuevo = recuerdos[AZAR.integers(len(recuerdos))]
        despues = np.zeros(4) if nuevo == SALIDA else notas[nuevo]
        notas[sitio][hizo] += 0.05 * (lo_que_ha_salido(premio, despues) - notas[sitio][hizo])
    dibujar_habitacion(notas, "aprendido mirando a otro")
    print("Siguiendo esas flechas se tarda", con_coma(np.mean([len(pasear(lambda sitio: notas[sitio].argmax())) for vez in range(300)])), "pasos")''', [
    '''    return premio + 0.9 * notas_despues.max()'''],
    "`premio + 0.9 * notas_despues.max()`.",
    "El maestro tardaba más de 270 pasos en salir. El alumno, que no ha hecho más que leer su cuaderno, sale en 10: lo mismo que tardaba la mano de C5.4 después de practicar ella. **Ha aprendido a ir recto de alguien que no sabía ir recto.** Y la flecha de cada casilla es buena, también en las de arriba a la derecha.",
    titulo="Aprender mirando"), md('''
El secreto está en `.max()`. La nota de un recuerdo no se calcula con lo que el otro hizo **después**, que era una tontería, sino con **lo mejor que se podría hacer** desde ahí. De los tumbos solo aprovechamos los hechos: si empujas aquí, acabas allí.

A esto se lo llama aprender **fuera de la política** (*off-policy*): quien aprende y quien se mueve no tienen por qué ser el mismo. PPO no puede. Para él, la nota de un recuerdo es todo lo que vino detrás, y detrás de cada recuerdo de este señor viene un desastre.
'''), md('''
## 3. El que siempre se queda con lo mejor

Diez restaurantes, todos exactamente igual de buenos: un 0 (es una escala rara). Tú no lo sabes, y preguntas por cada uno. Las opiniones vienen con ruido: unas más altas, otras más bajas. Vas al que tiene **mejor** opinión. ¿Qué esperas encontrar?
'''), *turno('''
`opiniones` es una tabla: una fila por cada vez que lo intentas y diez columnas. Devuelve la mayor de cada fila: `.max(axis=1)`.
''', '''def la_mejor_opinion(opiniones):
    return ...

comprueba([limpio(n) for n in la_mejor_opinion(np.array([[1.0, 3.0], [5.0, 2.0]]))] if hecho(la_mejor_opinion, np.zeros((2, 2))) else Ellipsis, [3.0, 5.0])
listo_2 = listo_1 and hecho(la_mejor_opinion, np.zeros((2, 2)))
if listo_2:
    ana, luis = AZAR.normal(size=(20000, 10)), AZAR.normal(size=(20000, 10))         # dos amigos, con opiniones igual de ruidosas
    print("Valen todos 0. El que parece mejor promete", con_coma(la_mejor_opinion(ana).mean(), 2), "de media")
    elegido = ana.argmax(axis=1)
    print("Si eliges con Ana y preguntas a Luis por ese mismo, Luis dice", con_coma(luis[np.arange(20000), elegido].mean(), 2))
    print("Si te quedas con la opinión más baja de los dos, para cada sitio, el mejor promete", con_coma(la_mejor_opinion(np.minimum(ana, luis)).mean(), 2))
    plt.figure(figsize=(7, 2.8))
    cuantas = [1, 2, 3, 5, 10, 20, 50]
    plt.plot(cuantas, [la_mejor_opinion(AZAR.normal(size=(20000, n))).mean() for n in cuantas], "o-", color=ROJO)
    plt.xlabel("entre cuántas opciones eliges")
    plt.ylabel("lo que promete la mejor")
    plt.show()''', [
    '''    return opiniones.max(axis=1)'''],
    "`opiniones.max(axis=1)`.",
    "Todos valen 0, y el elegido promete 1,5. Nadie ha mentido: es que, al quedarte con el mayor, te quedas también con **el error más grande hacia arriba**. Cuantas más opciones, peor. Pasa con restaurantes, con fichajes y con las notas Q.",
    titulo="Promesas hinchadas"), md('''
En Q-learning es grave, porque la promesa hinchada se usa para corregir otra nota, que se hincha también, y el aire viaja hacia atrás como la ola de P5.4.

Los SAC de verdad llevan **dos** redes que puntúan, entrenadas por separado, y se fían siempre de la que da la nota **más baja**. Se pasan un poco de pesimistas, pero el pesimismo no se contagia: a donde se promete poco no se va. En P5.7 no lo pusimos. Lo probé con cuatro semillas, con y sin la segunda red, y salió igual, entre 86 y 92 aciertos de cada 100. Con dos números que decidir hay poco que hinchar. Con los dieciséis de la mano entera, será otra cosa.

> **Para recordar:** lo mejor de muchas opiniones ruidosas siempre parece mejor de lo que es.

**Buen sitio para parar.**
'''), md(r'''
## 4. Perseguirse la cola

El ejemplo más pequeño que se conoce en el que esto se rompe. Una red con **un solo mando**, $w$. Hay dos situaciones: a la primera la red le da nota $w$; a la segunda, $2w$. Desde la primera se pasa siempre a la segunda. Y no hay **ningún premio**, así que la respuesta correcta es fácil: $w = 0$.

Corrigiendo la primera, la red se pregunta cuánto vale la segunda, y se contesta ella misma: $0{,}95 \cdot 2w$. O sea, $1{,}9w$. Y se acerca a eso. Pero al acercarse, sube $w$…
'''), *turno('''
Escribe la respuesta correcta que se da: 0,95 por la nota de la segunda situación, que es `2 * w_del_que_contesta`.
''', '''def se_contesta(w_del_que_contesta):
    return ...

comprueba(limpio(respuesta_de(se_contesta, 1.0)), 1.9)
listo_3 = listo_2 and hecho(se_contesta, 1.0)
if listo_3:
    def entrenar(calma, pasos=150):
        """calma: cuánto se acerca la copia en cada paso. Con 1, no hay copia: se pregunta a sí misma."""
        w, copia, historia = 1.0, 1.0, []
        for paso in range(pasos):
            w = w + 0.1 * (se_contesta(copia) - w)
            copia = copia + calma * (w - copia)
            historia.append(w)
        return historia

    plt.figure(figsize=(7, 3))
    for calma, color in [(1.0, ROJO), (0.1, AZUL), (0.02, VERDE)]:
        historia = entrenar(calma)
        plt.plot(historia, color=color, linewidth=2, label=f"la copia se acerca un {round(100 * calma)} % por paso")
        print(f"calma {con_coma(calma, 2)}: el mando empieza en 1 y tras 150 pasos vale {con_coma(historia[-1], 1)}")
    plt.yscale("log")
    plt.xlabel("correcciones")
    plt.ylabel("w (la verdad es 0)")
    plt.legend()
    plt.show()''', [
    '''    return 0.95 * 2 * w_del_que_contesta'''],
    "`0.95 * 2 * w_del_que_contesta`.",
    "La verdad es 0. Preguntándose a sí misma, llega a más de 400.000. Con la copia más lenta, a 12: sigue mal, pero 30.000 veces menos mal. La copia lenta **no cura** el problema: lo frena. En un entrenamiento de verdad suele bastar, porque hay premios que tiran de las notas hacia su sitio, y con la copia lenta les da tiempo.",
    titulo="Un mando y dos situaciones"), md('''
¿Y por qué P5.4 y C5.4 no se rompían, si hacían lo mismo? Porque una **tabla** guarda cada nota en su casilla: tocar una no mueve las demás. En una red, los mandos se comparten. Subir la nota de una situación sube la de las parecidas, y entre ellas está la que contesta.

Red, preguntarse a uno mismo y recuerdos ajenos: cada una por separado se porta bien. Las tres juntas pueden dispararse. En el oficio se la conoce como **la tríada mortal**, y SAC las tiene las tres. Por eso va tan apuntalado.
'''), md(r'''
## 5. La temperatura del gusto

El premio por sorprenderse, `GUSTO`, tiene un nombre muy gráfico: **temperatura**. Con cuatro opciones de notas conocidas, lo que haría SAC tiene fórmula:

$$\text{probabilidad} \propto e^{\,\text{nota} / \text{temperatura}}$$

En frío, siempre la mejor. En caliente, todo le da casi igual.
'''), *turno('''
Es el softmax de C5.5, dividiendo antes las notas por la temperatura. Calcula `pesos = np.exp(notas / temperatura)` y devuelve los pesos entre su suma. En una sola línea:

`np.exp(notas / temperatura) / np.exp(notas / temperatura).sum()`
''', '''def que_haria(notas, temperatura):
    return ...

comprueba([limpio(p) for p in que_haria(np.array([1.0, 1.0]), 0.5)] if hecho(que_haria, np.ones(2), 1.0) else Ellipsis, [0.5, 0.5])
if hecho(que_haria, np.ones(2), 1.0):
    notas = np.array([1.0, 0.95, 0.5, 0.0])
    fig, cuadros = plt.subplots(1, 3, figsize=(11, 2.8), sharey=True)
    for cuadro, temperatura in zip(cuadros, [0.02, 0.2, 2.0]):
        cuadro.bar(["A: 1", "B: 0,95", "C: 0,5", "D: 0"], que_haria(notas, temperatura), color=[VERDE, AZUL, GRIS, ROJO])
        cuadro.set_title(f"temperatura {con_coma(temperatura, 2)}", fontsize=10)
    cuadros[0].set_ylabel("probabilidad")
    plt.show()''', [
    '''    return np.exp(notas / temperatura) / np.exp(notas / temperatura).sum()'''],
    "`np.exp(notas / temperatura) / np.exp(notas / temperatura).sum()`.",
    "Mira la de en medio. A y B son casi igual de buenas, y las usa casi por igual: **guarda un plan B**. Si un día A deja de funcionar, no empieza de cero. Y a D, que es malísima, no va casi nunca. La temperatura decide cuánta diferencia hace falta para que algo le importe.",
    titulo="Frío y calor"), md('''
Los programas de verdad ajustan la temperatura solos: se les dice cuánta sorpresa media queremos, y ellos la suben o la bajan. En P5.7 la dejamos fija en 0,01, porque nuestras notas son centímetros y las diferencias que importan son de milímetros.
'''), md('''
## 6. Y la cámara, ¿qué pinta aquí?

Un recuerdo de seis números ocupa 60 bytes. Un recuerdo con una foto de 160 × 120 en color, antes y después, ocupa **dos mil veces más**. Cien mil recuerdos serían 11 gigas: no caben en la memoria de esta Raspberry.

Hay trucos (fotos más pequeñas, guardar cada una una sola vez), pero el mejor ya lo conoces: que un ojo entrenado aparte resuma la foto en unos pocos números, y recordar **eso**. Es lo que hicimos en P4.6 con el mapa interior, y lo que seguramente hacemos nosotros: nadie recuerda píxeles.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Copia lenta demasiado rápida | Las notas se disparan | Entre un 0,5 y un 2 % por paso |
| Repasar antes de tener recuerdos | Se aprende de memoria cuatro casos | Unas tandas de solo juntar |
| Usar recuerdos viejos con PPO | Le sacan de sitio | PPO, solo con los suyos y recientes |
| Fiarse de la nota Q como si fuera un resultado | Está hinchada | Examina: 200 intentos, y cuenta |

## 8. Qué está simplificado

- **El ejemplo de un mando** es de los años noventa, y está hecho a mala idea para que falle. Con redes y premios de verdad, a veces falla y a veces no; por eso se apuntala.
- **Fuera de la política, sí, pero con límites.** Si el que va a tumbos nunca pisó media habitación, de esa mitad no sabremos nada. La mejor nota puede estar justo donde nadie ha estado, y ser mentira.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `pasear(decide)` | Un paseo entero con esa manera de decidir. Devuelve los recuerdos |
| `recuerdos += ...` | Añade una lista al final de otra |
| `luis[np.arange(20000), elegido]` | De cada fila, la columna que dice `elegido` |
| `np.minimum(a, b)` | La menor de las dos, elemento a elemento |
| `plt.yscale("log")` | Eje vertical en multiplicaciones: cada raya vale diez veces la anterior |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Fuera de la política | Aprender de lo que hizo otro, o de lo que hacías tú antes |
| Sobreestimar | Hinchar una nota por quedarse siempre con la mayor |
| Tríada mortal | Red, preguntarse a uno mismo y recuerdos ajenos, todo a la vez |
| Temperatura | Cuánta diferencia de nota hace falta para que importe |

**Sigue en P5.8.** Llevas tres temas leyendo «con cuatro semillas salió mejor». ¿Eso es una prueba, o una anécdota? Toca aprender a comparar en serio.
''')]
