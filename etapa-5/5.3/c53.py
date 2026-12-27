"""El cuaderno C5.3: el proceso de decisión de Markov. Qué es un estado que basta. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. Una bola que rueda por un pasillo, y un robot que patina ---
AZAR = np.random.default_rng(53)

def rodar(cuantas=400, pasos=12):
    """Bolas que ruedan con velocidades distintas y se van frenando. Devuelve dónde está cada una en cada paso, en centímetros."""
    sitio, velocidad = AZAR.uniform(-20, 20, cuantas), AZAR.uniform(-5, 5, cuantas)
    camino = [sitio]
    for paso in range(pasos):
        velocidad = 0.95 * velocidad
        sitio = sitio + velocidad
        camino.append(sitio)
    return np.array(camino)

def ajustar(entradas, salida):
    """La mejor recta con esas entradas (P3.3). Devuelve su error típico en casos que no ha usado para ajustarse."""
    tabla = np.column_stack([*entradas, np.ones(len(salida))])
    mitad = len(salida) // 2
    pesos = np.linalg.lstsq(tabla[:mitad], salida[:mitad], rcond=None)[0]
    return float(np.sqrt(((tabla[mitad:] @ pesos - salida[mitad:]) ** 2).mean()))

def dibujar_flechas(tabla):
    """La tabla de saltos, en colores: de qué casilla (fila) a qué casilla (columna)."""
    plt.figure(figsize=(4.6, 3.8))
    plt.imshow(tabla, cmap="Blues", vmin=0, vmax=1)
    for i in range(len(tabla)):
        for j in range(len(tabla)):
            if tabla[i, j] > 0:
                plt.text(j, i, con_coma(tabla[i, j]), ha="center", va="center", color="white" if tabla[i, j] > 0.5 else "black")
    plt.xticks(range(len(tabla)), range(1, len(tabla) + 1))
    plt.yticks(range(len(tabla)), range(1, len(tabla) + 1))
    plt.grid(False)
    plt.xlabel("casilla siguiente")
    plt.ylabel("casilla de ahora")
    plt.show()

print("Taller listo.")
'''

C = [md(r'''
# C5.3 · Lo que hace falta saber

**Etapa 5, mueve cosas. Cuaderno de ciencia.** Acompaña a P5.3.

## Qué vas a entender hoy

En P5.3 metimos el mundo en seis números y dijimos «con esto basta». ¿Basta de verdad? ¿Cómo se sabe?

1. Cuándo un estado **es suficiente**, y qué hacer cuando no lo es.
2. Cómo se escribe un mundo que tiene **azar**: con una tabla de saltos.
3. Qué es la **suma de recompensas** de un intento, que es lo que de verdad se quiere que sea grande.

Hay cuatro «✏ Tu turno». Calcula una hora y cuarto; el final del apartado 3 es buen sitio para parar.
'''), recuerda([
    ("¿Qué tres cosas definen una tarea de refuerzo?", "Estado, acción y recompensa (P5.3)."),
    ("¿Qué quiere decir $s_{t+1} = f(s_t, a_t)$?", "Que lo de después sale de lo de ahora y de lo que haces (C0.3)."),
    ("¿Cómo se calcula un valor esperado?", "Cada resultado por su probabilidad, y se suma todo (C5.1)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md('''
## 2. ¿Basta con una foto?

Te enseño una foto de una bola en mitad de un pasillo. ¿Dónde estará dentro de un segundo? No lo sabes. Puede que ruede hacia la derecha, hacia la izquierda, o que esté quieta. La foto es la misma en los tres casos.

Ahora te enseño **dos** fotos seguidas. Ya está: si se ha movido a la derecha, seguirá por ahí.

Eso es todo el secreto. Un estado **basta** si, sabiéndolo, el pasado ya no añade nada para adivinar el futuro. Se comprueba así: intenta adivinar lo siguiente con el estado; luego, con el estado **y** el pasado. Si mejoras, le faltaba algo.
'''), *turno('''
`camino` tiene una fila por instante. `ajustar([entradas], salida)` busca la mejor recta y devuelve cuánto se equivoca.

Para adivinar `camino[6]`, prueba primero con una sola foto, `[camino[5]]`. Luego, con dos: `[camino[5], camino[4]]`. Luego, con tres, añadiendo `camino[3]`.
''', '''def cuanto_falla(camino):
    una = ...
    dos = ...
    tres = ...
    return una, dos, tres

listo_1 = hecho(cuanto_falla, rodar())
if listo_1:
    una, dos, tres = cuanto_falla(rodar())
    comprueba([una > 1, dos < 0.001, tres < 0.001], [True, True, True])
    print(f"error con una foto: {con_coma(una, 2)} cm | con dos: {con_coma(dos, 2)} | con tres: {con_coma(tres, 2)}")
else:
    comprueba(Ellipsis, 1)''', [
    '''    una = ajustar([camino[5]], camino[6])''',
    '''    dos = ajustar([camino[5], camino[4]], camino[6])''',
    '''    tres = ajustar([camino[5], camino[4], camino[3]], camino[6])'''],
    "`ajustar([camino[5]], camino[6])`, y así con las otras dos.",
    "Con una foto, a ciegas. Con dos, perfecto. Y la tercera **no aporta nada**: ya estaba todo dicho. Así que el estado de esta bola son dos números: dónde está y hacia dónde va.",
    titulo="Una foto, dos fotos, tres fotos"), md('''
A esa propiedad se la llama **propiedad de Markov**, por el matemático ruso Andréi Márkov, que la estudió contando vocales y consonantes en un poema. Dicha en una frase:

> **El futuro depende del presente, no de cómo se llegó a él.**

¿Y el cubo de P5.3? Una sola foto basta, porque el rozamiento lo para en seco: cuando la yema deja de empujar, no sigue rodando. Con una bola en vez de un cubo, los seis números se habrían quedado cortos, y habría hecho falta añadir la velocidad.

> **Para recordar:** si tu robot hace cosas raras y no aprende, pregúntate primero si con lo que ve **se puede** decidir bien. Nadie juega bien al tenis viendo fotos sueltas.
'''), md('''
## 3. Un mundo con azar, en una tabla

Un pasillo de cinco casillas, y un robot al que le patinan las ruedas. Le dices «a la derecha» y, 8 de cada 10 veces, avanza una casilla. Las otras 2 se queda donde está. En la última casilla hay pared: no pasa de ahí.

Todo eso cabe en una tabla. Cada **fila** es la casilla de ahora; cada **columna**, la siguiente; y dentro, la probabilidad.
'''), *turno('''
Rellena la tabla. Para cada casilla menos la última: se queda con 0,2 y avanza con 0,8. La última se queda siempre: 1.

`tabla[i, j]` es la probabilidad de saltar de la casilla `i` a la `j`.
''', '''def tabla_de_saltos(casillas=5):
    tabla = np.zeros((casillas, casillas))
    for i in range(casillas - 1):
        tabla[i, i] = ...
        tabla[i, i + 1] = ...
    tabla[casillas - 1, casillas - 1] = 1
    return tabla

listo_2 = listo_1 and hecho(tabla_de_saltos)
if listo_2:
    tabla = tabla_de_saltos()
    comprueba([limpio(tabla[0]), limpio(tabla[4]), limpio(tabla.sum(axis=1))], [[0.2, 0.8, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 1.0], [1.0, 1.0, 1.0, 1.0, 1.0]])
    dibujar_flechas(tabla)
else:
    comprueba(Ellipsis, 1)''', [
    '''        tabla[i, i] = 0.2''',
    '''        tabla[i, i + 1] = 0.8'''],
    "`0.2` en la primera y `0.8` en la segunda.",
    "Cada fila suma 1, y tiene que ser así: **algo** pasará. Esta tabla *es* el mundo, la `f` de $s_{t+1} = f(s_t, a_t)$, pero con azar dentro. Habría una tabla como esta por cada acción posible.",
    titulo="La tabla de saltos"), md('''
Ahora, la pregunta interesante: empiezo en la casilla 1, y le digo «a la derecha» cuatro veces. ¿Dónde estaré?

En ningún sitio seguro. Lo que hay es un **reparto** de probabilidades. Empieza siendo `[1, 0, 0, 0, 0]`: seguro que en la primera. Y cada paso lo reparte según la tabla. La cuenta es la multiplicación de tablas de P3.6, con `@`.
'''), *turno('''
Da un paso: multiplica el reparto por la tabla, `reparto @ tabla`.
''', '''def un_paso(reparto, tabla):
    return ...

listo_3 = listo_2 and hecho(un_paso, np.ones(5), np.eye(5))
comprueba(limpio(respuesta_de(un_paso, np.array([0.5, 0.5]), np.array([[0.2, 0.8], [0.0, 1.0]]))), [0.1, 0.9])
if listo_3:
    reparto = np.array([1.0, 0, 0, 0, 0])
    print("paso   casilla 1       2       3       4       5")
    for paso in range(9):
        print(f"{paso:>4}  " + "".join(f"{con_coma(100 * p):>6} %" for p in reparto))
        reparto = un_paso(reparto, tabla)
    llegan = 0
    for vez in range(5000):
        casilla = 0
        for paso in range(4):
            casilla = AZAR.choice(5, p=tabla[casilla])
        llegan += casilla == 4
    print("Probándolo 5.000 veces, están en la casilla 5 tras 4 pasos el", con_coma(100 * llegan / 5000), "%")''', [
    '''    return reparto @ tabla'''],
    "`reparto @ tabla`.",
    "Tras cuatro órdenes, solo 4 de cada 10 han llegado (0,8 multiplicado por sí mismo cuatro veces). Un plan de cuatro pasos hecho de antemano falla más veces de las que acierta. Por eso, en P5.3, la lista de memoria iba tan mal.",
    titulo="Repartir las probabilidades"), md('''
**Buen sitio para parar.**
'''), md(r'''
## 4. Lo que se quiere que sea grande

Un estado, unas acciones, una tabla de saltos para cada acción, y una recompensa. A eso, junto, se lo llama **proceso de decisión de Markov** (en inglés, *MDP*). El nombre asusta. Es la mesa de cristal, ni más ni menos.

¿Y qué quiere el agente? No la recompensa de **este** paso, sino la suma de todas las del intento. Se la llama **retorno**:

$$G = r_1 + r_2 + r_3 + \dots + r_T$$

Parece lo mismo, y no lo es. En la mesa, dar un rodeo para ponerse detrás del cubo da 0, 0, 0, 0… y luego 0,4, 0,4, 0,4. Quien solo mire el premio de hoy no dará nunca el rodeo.
'''), *turno('''
Dos planes, con sus recompensas paso a paso. Devuelve la suma de cada uno. `sum(lista)` vale.
''', '''def retorno(recompensas):
    return ...

comprueba(limpio(respuesta_de(retorno, [1, 2, -0.5])), 2.5)
if hecho(retorno, [1, 2]):
    empujar_ya = [0.4, 0.3, 0.1, -0.2, -0.4, -0.4, 0, 0]              # empuja enseguida, torcido, y se le va
    dar_un_rodeo = [0, 0, 0, 0.4, 0.4, 0.4, 0.3, 0]                    # primero se coloca
    print("empujar ya:   retorno", con_coma(retorno(empujar_ya), 1))
    print("dar un rodeo: retorno", con_coma(retorno(dar_un_rodeo), 1))
    plt.figure(figsize=(7, 3))
    plt.plot(np.cumsum(empujar_ya), "o-", color=ROJO, label="empujar ya")
    plt.plot(np.cumsum(dar_un_rodeo), "o-", color=VERDE, label="dar un rodeo")
    plt.axhline(0, color=GRIS, linewidth=1)
    plt.xlabel("paso")
    plt.ylabel("lo ganado hasta ahí")
    plt.legend()
    plt.show()''', [
    '''    return sum(recompensas)'''],
    "`sum(recompensas)`.",
    "Durante los cuatro primeros pasos, el rojo va ganando. Quien mire solo hasta ahí elige mal. Todo el aprendizaje por refuerzo gira en torno a esto: **aguantar unos ceros hoy por lo que vendrá mañana**.",
    titulo="Pan para hoy"), md('''
¿Y cómo sabe uno, en el segundo paso, que ese cero va por buen camino? Todavía no lo sabemos. Es la pregunta de 5.4.
'''), md('''
## 5. Y la cámara, ¿qué pinta aquí?

En los libros se distinguen dos cosas que hasta ahora hemos mezclado:

- El **estado**: cómo está el mundo de verdad.
- La **observación**: lo que el agente alcanza a ver.

Con el simulador, coinciden. Con un ojo, casi nunca. Una foto no dice la velocidad, no dice lo que pesa el cubo, y no dice nada de lo que queda tapado. Cuando la observación no llega a ser estado, hay tres remedios, y los tres saldrán:

| Remedio | Ejemplo | Dónde |
|---|---|---|
| Mirar varias fotos seguidas | La bola de hoy | etapa 6 |
| Añadir otro sentido | Los motores dicen dónde está la yema aunque no se vea | P5.3, etapa 7 |
| Tener memoria | Recordar dónde estaba el cubo antes de taparlo | etapa 8 |
'''), md('''
## 6. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Meter en el estado todo lo que se pueda | Más números, más difícil de aprender | Solo lo que cambia la decisión |
| Olvidar algo que sí la cambia | Situaciones distintas que parecen iguales: hace lo mismo en las dos | Buscar qué añade el pasado |
| Mirar la recompensa del paso | Nunca dará un rodeo | Mirar la suma |
| Filas de la tabla que no suman 1 | Probabilidad que se pierde o sale de la nada | Sumar cada fila |

## 7. Qué está simplificado

- **La prueba de las fotos usa rectas.** Si la relación fuera curva, una recta podría no ver que falta algo. Con una red se vería mejor.
- **El temblor de la mesa** es azar que no se puede predecir, y no pasa nada: un estado basta aunque el futuro tenga suerte. Lo que no puede haber es *información* útil en el pasado que falte en el presente.
- **La tabla de saltos de la mesa de cristal** no se puede escribir: tendría infinitas filas. En 5.4 la haremos de casillas, para que quepa.
'''), md('''
## 8. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `rodar()` | 400 bolas con velocidades distintas, que pierden un 5 % en cada paso |
| `ajustar(entradas, salida)` | Mínimos cuadrados con la mitad de los datos, y error con la otra mitad |
| `np.column_stack([...])` | Pone varias listas una al lado de otra, como columnas |
| `AZAR.choice(5, p=fila)` | Elige una casilla del 0 al 4, cada una con su probabilidad |
'''), md('''
## 9. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Propiedad de Markov | Que el presente baste: el pasado no añade nada |
| Tabla de saltos | La probabilidad de ir de cada estado a cada otro (*matriz de transición*) |
| Proceso de decisión de Markov (MDP) | Estados, acciones, saltos y recompensas |
| Retorno | La suma de las recompensas de un intento |
| Observación | Lo que se ve del estado, que puede no ser todo |

**Sigue en P5.4.** La misma mesa, pero cuadriculada. Cada casilla tendrá un número que dice lo buena que es, y la mano los descubrirá sola.
''')]
