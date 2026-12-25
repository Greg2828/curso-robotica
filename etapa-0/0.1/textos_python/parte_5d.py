"""Py0.1, parte 5, cuarto bloque: programas enteros por dentro (una red, un entorno, una comparación,
programas que se avisan) y el segundo examen de lectura."""
import ast
from textwrap import dedent

from .parte_5e import PYTORCH
from .piezas import code, md, turno

EXAMEN2 = [
    ('''yemas = np.array([buscar_yema(f, "indice") or [-1, -1] for f in fotos])
validas = yemas[:, 0] >= 0
fotos, yemas = fotos[validas], yemas[validas]''', "2.5, limpiar los datos",
     "`a or b` da `a` si cuenta como verdadero y, si no, `b`: donde no se ve la yema se apunta `[-1, -1]` en lugar de `None`. Después, una máscara por filas: qué fotos tienen una yema de verdad. Y la última línea se queda **con las mismas filas en las dos tablas**, para que cada foto siga con su yema (apartado §formas)."),
    ('''cambio = np.linalg.pinv(J) @ (meta - yema)
angulos = np.clip(angulos + 0.5 * cambio, minimos, maximos)''', "3.7, llevar la yema a un punto",
     "`meta - yema` es cuánto falta, en el espacio. `J` es una tabla que dice cómo se mueve la yema con cada motor, y `pinv` le da la vuelta: de «cuánto falta» a «cuánto girar». La segunda línea da **medio** paso y recorta a los topes de cada motor (apartados §matrices y §mas_numeros)."),
    ('''ojos = nn.Sequential(
    nn.Conv2d(3, 16, kernel_size=3, stride=2), nn.ReLU(),
    nn.Conv2d(16, 32, kernel_size=3, stride=2), nn.ReLU(),
    nn.Flatten(), nn.LazyLinear(8),
)''', "3.8, una red que mira fotos",
     "`Sequential` encadena capas: la salida de una entra en la siguiente. `Conv2d(3, 16, kernel_size=3)` son 16 filtros de 3 × 3 sobre los 3 colores, con pesos que se aprenden (apartado §mirar_mas). `stride=2` avanza de dos en dos, y la foto se reduce a la mitad. `ReLU` cambia los negativos por 0. `Flatten` lo pone todo en una tira, y la última capa da 8 números: columna y fila de cuatro yemas."),
    ('''valor[s] = max(nota(s, a) + 0.9 * valor[ir(s, a)] for a in acciones)''', "5.4, cuánto vale una casilla",
     "De dentro hacia fuera: para cada acción, la nota de ahora más 0,9 veces lo que vale la casilla a la que lleva. De todas, la mejor. `ir(s, a)` da la casilla siguiente y sirve de clave del diccionario (apartado §mas_diccionarios). El 0,9 dice que lo que llega más tarde vale un poco menos."),
    ('''acumulado = 0
retornos = []
for nota in reversed(notas):
    acumulado = nota + 0.99 * acumulado
    retornos.insert(0, acumulado)''', "5.5, lo que valió cada momento",
     "Recorre las notas **del final al principio**. En cada instante apunta su nota más casi todo lo que vino después. Así, una acción que hoy no da nada, pero que hizo posible el éxito de mañana, también se lleva su mérito. `insert(0, ...)` va poniendo delante, para que la lista quede en el orden normal (apartado §mas_listas)."),
    ('''ventaja = (ventaja - ventaja.mean()) / (ventaja.std() + 1e-8)''', "5.6, dentro de PPO",
     "Normalizar: centrar en 0 y dejar una desviación de 1 (apartado §formas). El `1e-8`, una cienmillonésima (0,00000001), está para no dividir nunca entre cero y que no aparezca un `nan` (apartado §mas_numeros)."),
    ('''vistas, acciones, notas, siguientes, fin = (np.array(x) for x in zip(*memoria.lote(256, azar)))''', "5.7, sacar un lote de la memoria",
     "De dentro hacia fuera: 256 anotaciones de la memoria, sacadas al azar, de un solo paso cada una. Cada anotación trae cinco datos: lo que vio, lo que hizo, la nota, lo que vio después y si el intento terminó ahí. `zip(*...)` les da la vuelta, de filas a columnas; cada columna se convierte en una tabla; y las cinco se reparten en cinco cajas (apartados §clases y §mas_listas)."),
    ('''objetivo = nota + 0.99 * (1 - fin) * valor_siguiente''', "5.7, qué debería haber contestado",
     "`fin` vale 1 si el intento **terminó** ahí, y 0 si no. `(1 - fin)` es un interruptor hecho con una cuenta: si terminó, multiplica por 0 y borra el futuro, porque ya no hay. Si solo se cortó por tiempo, `fin` vale 0: el futuro existía, aunque no se viera (apartado §entorno). Es un `if` para una tabla entera a la vez."),
    ('''modelo.geom_friction[:, 0] = roce_original[:, 0] * azar.uniform(0.7, 1.3)''', "6.3, un mundo distinto en cada intento",
     "Todas las piezas, columna 0 (el roce al deslizar): el original por un número al azar entre 0,7 y 1,3. Parte siempre de `roce_original`; si multiplicara lo que ya había, el roce se iría alejando intento a intento (apartado §mas_azar)."),
    ('''estado = SIGUIENTE.get((estado, suceso), estado)''', "8.5, una máquina de estados en una línea",
     "`SIGUIENTE` es un diccionario con parejas como clave: `(\"cerrando\", \"toca\"): \"sujetando\"`. Si para esta fase y este suceso hay un cambio, lo hace; si no, `.get` devuelve la reserva, que es quedarse como estaba (apartados §mas_diccionarios y §mas_decidir)."),
    ('''parecido = Q @ K.T / np.sqrt(K.shape[1])
pesos = np.exp(parecido) / np.exp(parecido).sum(axis=1, keepdims=True)
salida = pesos @ V''', "10.4, la atención",
     "Tres líneas famosas. La primera compara cada instante con todos, también consigo mismo, con productos escalares; dividir entre la raíz del número de columnas evita que salgan números enormes. La segunda convierte los parecidos en proporciones que suman 1 en cada fila: `np.exp` los hace todos positivos y agranda las diferencias, y se dividen entre su suma; `keepdims=True` deja la dirección con tamaño 1, para que la división se estire bien. La tercera mezcla la información según esas proporciones: **a qué instantes hace caso** (apartados §matrices y §formas)."),
    ('''trozo = red(vista).reshape(8, 16)
for ordenes in trozo:
    vista = entorno.step(ordenes)[0]''', "10.5, predecir varios movimientos de golpe",
     "La red contesta 128 números seguidos, que se reparten en 8 instantes de 16 motores. El `for` recorre las filas, un instante cada vez, y las ejecuta sin volver a preguntar. De lo que devuelve `step` solo guarda lo primero, lo que ve (apartados §formas y §entorno)."),
]
for trozo, _, _ in EXAMEN2:
    ast.parse(trozo)


def examen2():
    return "\n\n".join(f"**{n}.** Tema {tema}:\n\n```python\n{dedent(trozo)}\n```\n\n<details>\n<summary>Cómo se lee</summary>\n\n{respuesta}\n\n</details>"
                       for n, (trozo, tema, respuesta) in enumerate(EXAMEN2, 1))


CELDAS = [md('''
## §entrenar. Una red por dentro, de principio a fin

**Ya sabes** aprender un número repitiendo una corrección. **Lo nuevo:** hacerlo con una red de verdad, pequeña, escrita con NumPy. Aprenderá sola **en qué píxel se verá la yema para cada orden**. Es el tema 3.5 en miniatura.

Conviene haber leído antes los apartados §mas_bucles, §clases, §formas, §matrices y §mas_graficas.

### Paso 1. Los datos: 80 órdenes, y dónde se vio la yema
'''), code('''azar = np.random.default_rng(0)
ordenes = azar.uniform(0, 90, 80)
yemas = []
for orden in ordenes:
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=500)
    yemas.append(buscar_yema(foto(), "indice"))
yemas = np.array(yemas)
print("Órdenes:", ordenes.shape, "| yemas (columna, fila):", yemas.shape)'''), md('''
### Paso 2. Prepararlos: normalizar y separar
'''), code('''entradas = ((ordenes - 45) / 45).reshape(-1, 1)          # de 0-90 grados a −1…1, en columna
media, desviacion = yemas[:64].mean(axis=0), yemas[:64].std(axis=0)     # solo con las de aprender
respuestas = (yemas - media) / desviacion

x_aprender, y_aprender = entradas[:64], respuestas[:64]
x_examen, y_examen = entradas[64:], respuestas[64:]
assert len(x_aprender) == len(y_aprender)
print(x_aprender.shape, "→", y_aprender.shape)'''), md('''
Entra 1 número por dato, la orden, y salen 2: la columna y la fila. La media y la desviación se calculan **solo con las 64 de aprender**: el examen no se toca ni para eso. (Aquí se pueden cortar sin barajar porque las órdenes ya salieron al azar.)

### Paso 3. La red
'''), code('''class Red:
    """Una capa oculta: entradas → neuronas → salidas."""

    def __init__(self, entradas, ocultas, salidas, semilla=0):
        azar = np.random.default_rng(semilla)
        self.W1 = azar.normal(0, 1, (entradas, ocultas))
        self.b1 = azar.normal(0, 1, ocultas)
        self.W2 = azar.normal(0, 0.1, (ocultas, salidas))
        self.b2 = np.zeros(salidas)

    def __call__(self, x):
        self.x = x
        self.h = np.tanh(x @ self.W1 + self.b1)
        return self.h @ self.W2 + self.b2

    def corregir(self, error, paso):
        n = len(error)
        culpa_oculta = (error @ self.W2.T) * (1 - self.h ** 2)
        self.W2 -= paso * self.h.T @ error / n
        self.b2 -= paso * error.mean(axis=0)
        self.W1 -= paso * self.x.T @ culpa_oculta / n
        self.b1 -= paso * culpa_oculta.mean(axis=0)

red = Red(entradas=1, ocultas=16, salidas=2)
print("Números que puede ajustar:", sum(t.size for t in [red.W1, red.b1, red.W2, red.b2]))'''), md('''
| Línea | Qué hace |
|---|---|
| `__init__` | Los números ajustables, **al azar al principio**. `W` son los pesos y `b`, el número que se suma a cada neurona |
| `x @ self.W1 + self.b1` | La primera capa: de 1 entrada a 16 neuronas |
| `np.tanh(...)` | Dobla la recta: aplasta cada número entre −1 y 1. **Sin esto, la red solo sabría hacer rectas**, por muchas capas que tuviera |
| `self.h @ self.W2 + self.b2` | La segunda capa: de 16 neuronas a 2 salidas |
| `self.x = x`, `self.h = ...` | Guarda lo que ha pasado por dentro, porque hará falta para corregir |
| `corregir` | Reparte la culpa del error hacia atrás, primero a `W2` y después a `W1` |

**No intentes entender hoy las cuentas de `corregir`**: son la regla de la cadena, el corazón del tema 3.4. Quédate con la forma: cada tabla de pesos se corrige restándole `paso` por algo, como hacías con `k`.

### Paso 4. Entrenar
'''), code('''azar = np.random.default_rng(0)
curva_aprender, curva_examen = [], []

for epoca in range(300):
    barajadas = azar.permutation(64)
    for inicio in range(0, 64, 16):
        lote = barajadas[inicio:inicio + 16]
        error = red(x_aprender[lote]) - y_aprender[lote]
        red.corregir(error, paso=0.1)

    curva_aprender.append(np.abs((red(x_aprender) - y_aprender) * desviacion).mean())
    curva_examen.append(np.abs((red(x_examen) - y_examen) * desviacion).mean())
    if (epoca + 1) % 100 == 0:
        print(f"época {epoca + 1}: se equivoca {curva_examen[-1]:.2f} píxeles en el examen")

plt.figure(figsize=(6, 3))
plt.plot(curva_aprender, label="con las que practica")
plt.plot(curva_examen, label="con las del examen")
plt.yscale("log")
plt.xlabel("época")
plt.ylabel("error (píxeles)")
plt.legend()
plt.show()'''), md('''
Menos de un píxel de error, con órdenes que no había visto. Y todas las líneas del bucle te suenan: épocas, lotes, predecir, comparar, corregir. `* desviacion` deshace la normalización, para leer el error en píxeles.

**Las dos curvas bajan juntas, y al final la del examen se queda plana.** Es buena señal. Si empezara a subir mientras la otra sigue bajando, la red estaría aprendiendo de memoria: se llama **sobreajuste** (3.5).

¿Y una recta? Con mínimos cuadrados, la mejor posible:
'''), code('''X = np.concatenate([x_aprender, np.ones((64, 1))], axis=1)
solucion, *_ = np.linalg.lstsq(X, yemas[:64], rcond=None)
recta_examen = np.concatenate([x_examen, np.ones((16, 1))], axis=1) @ solucion
print(f"La mejor recta se equivoca {np.abs(recta_examen - yemas[64:]).mean():.1f} píxeles")
print(f"La red, {curva_examen[-1]:.1f}")

prueba = np.linspace(-1, 1, 50).reshape(-1, 1)
camino = red(prueba) * desviacion + media
plt.figure(figsize=(5, 3.6))
plt.scatter(yemas[:, 0], yemas[:, 1], s=12, color="gray", label="visto por la cámara")
plt.plot(camino[:, 0], camino[:, 1], color="tab:red", label="lo que cree la red")
plt.gca().invert_yaxis()
plt.xlabel("columna")
plt.ylabel("fila")
plt.legend()
plt.show()'''), md('''
El camino de la yema se curva, y ninguna recta puede seguirlo. La red, sí. **Esa línea roja es lo que la mano cree sobre su propio dedo**, sacado de 64 miradas.

### Lo mismo, en PyTorch (tema 3.5)

En el tema 3.5 no escribirás `corregir`: PyTorch calcula solo el reparto de la culpa, para redes de cualquier forma. Este código es **para leer**; no se ejecuta aquí. Búscale a cada línea su pareja en lo que acabas de hacer. (Aquí `Red` no es la tuya, sino la del apartado §clases, que hereda de `nn.Module`: por eso solo se le dice `ocultas`, y de ahí salen `parameters()` y `state_dict()`.)

```python
red = Red(ocultas=16)
optimizador = torch.optim.Adam(red.parameters(), lr=0.01)
medir_error = nn.MSELoss()

for epoca in range(300):
    for x, y in cargador:
        prediccion = red(x)
        error = medir_error(prediccion, y)
        optimizador.zero_grad()
        error.backward()
        optimizador.step()

    with torch.no_grad():
        error_examen = medir_error(red(x_examen), y_examen).item()

torch.save(red.state_dict(), "red.pt")
```

| En PyTorch | Lo tuyo |
|---|---|
| `torch.optim.Adam(red.parameters(), lr=0.01)` | El encargado de corregir. `red.parameters()` son todos los pesos, y `lr` (*learning rate*), tu `paso` |
| `nn.MSELoss()` | La nota: la media de los errores al cuadrado |
| `for x, y in cargador:` | Tus lotes, ya barajados (`DataLoader`) |
| `error.backward()` | Repartir la culpa hacia atrás: la primera mitad de `corregir` |
| `optimizador.step()` | Restar `paso` por la culpa: la segunda mitad |
| `optimizador.zero_grad()` | Borrar la culpa del lote anterior. Si se olvida, **se acumula** y nadie avisa |
| `with torch.no_grad():` | «Esto es un examen: no apuntes las cuentas para corregir» |
| `.item()` | Saca el número suelto, como `float(...)` con NumPy |
| `red.state_dict()` | Un diccionario con todos los pesos, para guardarlos |

Las tablas de PyTorch se llaman **tensores**. Tienen `.shape`, `.mean()`, `@`, máscaras y rebanadas como las de NumPy (menos `[::-1]`); en ellas, `axis` se llama `dim`.

> **Para recordar:** datos → preparar → separar examen → red → épocas y lotes → curvas. La red es un objeto con tablas de pesos dentro. En PyTorch, las cinco líneas del centro son siempre las mismas: predecir, medir, borrar, repartir la culpa, corregir.
'''), *turno('''
¿Cuántos números ajustables tendría una red con **16 entradas** (una postura entera), 64 neuronas y 8 salidas? Escribe la cuenta. Cada capa tiene una tabla de pesos, entradas × salidas, y un número más por cada salida.
''', '''numeros = ...
comprueba(numeros, 1608)''', ['''numeros = 16 * 64 + 64 + 64 * 8 + 8'''],
    "Son cuatro sumandos: `W1`, `b1`, `W2` y `b2`. La primera tabla es de 16 × 64.",
    "Cuando leas que un modelo tiene «7.000 millones de parámetros», es esta misma cuenta, con muchas capas y mucho más anchas."), *PYTORCH, md('''
## §entorno. Un mundo para practicar: `reset` y `step`

**Ya sabes** buscar una postura probando. **Lo nuevo:** que la mano decida **a cada paso**, mirando cómo va. Para eso, el mundo se mete en una clase con dos órdenes. Es el formato que usan casi todos los programas de aprendizaje por refuerzo (5.3).

Conviene haber leído antes los apartados §mas_listas (por `lambda`) y §clases.

```text
              acción
   política ──────────►  entorno.step(accion)
      ▲                        │
      └────────────────────────┘
        lo que ve, la nota y si ha terminado
```

El encargo es el del proyecto: la yema del índice, a la fila 150. Pero ahora a empujoncitos, de 0,2 segundos cada uno:
'''), code('''class EntornoYema:
    """Llevar la yema del índice a una fila de la foto, a base de empujoncitos."""

    def __init__(self, meta=150, pasos_maximos=20):
        self.meta = meta
        self.pasos_maximos = pasos_maximos

    def mirar(self):
        return buscar_yema(foto(), "indice")[1]

    def reset(self):
        mujoco.mj_resetData(modelo, datos)
        self.orden = 20.0
        self.pasos = 0
        ordenar("indice", self.orden)
        mujoco.mj_step(modelo, datos, nstep=500)
        return self.mirar(), {}

    def step(self, accion):
        self.orden = float(np.clip(self.orden + accion, 0, 90))
        ordenar("indice", self.orden)
        mujoco.mj_step(modelo, datos, nstep=100)
        self.pasos += 1

        fila = self.mirar()
        distancia = abs(fila - self.meta)
        nota = -distancia
        terminado = distancia <= 2
        cortado = self.pasos >= self.pasos_maximos
        return fila, nota, terminado, cortado, {"orden": self.orden}


entorno = EntornoYema()
fila, info = entorno.reset()
print("Empieza viendo la yema en la fila", fila)
print("Tras una acción de +10 grados:", entorno.step(10))'''), md('''
| Orden | Qué hace | Qué devuelve |
|---|---|---|
| `reset()` | Empieza un intento nuevo | Lo que ve, y un diccionario para apuntes |
| `step(accion)` | Hace la acción, deja pasar el tiempo y mira | **Cinco cosas**: lo que ve, la nota, si ha terminado, si se ha cortado, y los apuntes |

(`np.clip` recorta la orden para que no se salga de 0 a 90; apartado §mas_numeros.)

¿Por qué dos finales? **Terminado**: conseguido, o fracasado sin remedio. **Cortado**: se acabó el tiempo. No es lo mismo, y los algoritmos necesitan distinguirlos.

### Un intento completo, y varias maneras de decidir

`jugar` hace un intento con la **política** que le des: la función que, según lo que ve, decide.
'''), code('''def jugar(entorno, politica):
    fila, _ = entorno.reset()
    camino, total = [fila], 0
    terminado, cortado = False, False
    while not (terminado or cortado):
        accion = politica(fila)
        fila, nota, terminado, cortado, _ = entorno.step(accion)
        camino.append(fila)
        total += nota
    return camino, total, terminado

azar = np.random.default_rng(0)
politicas = {
    "al azar": lambda fila: azar.uniform(-10, 10),
    "tímida": lambda fila: 0.1 * (fila - 150),
    "justa": lambda fila: 0.3 * (fila - 150),
    "bruta": lambda fila: 0.6 * (fila - 150),
    "a saltos de 8": lambda fila: 8 if fila > 150 else -8,
}
plt.figure(figsize=(7, 3.6))
for nombre, politica in politicas.items():
    camino, total, logrado = jugar(entorno, politica)
    print(f"{nombre:<14} pasos {len(camino) - 1:2d} | nota {total:6.0f} | {'conseguido' if logrado else 'sin conseguir'}")
    plt.plot(camino, marker=".", label=nombre)
plt.axhline(150, color="black", linestyle="--")
plt.gca().invert_yaxis()
plt.xlabel("paso")
plt.ylabel("fila de la yema")
plt.legend(fontsize=8)
plt.show()'''), md('''
El entorno es siempre el mismo; solo cambia la función que decide:

- **Al azar**, no llega.
- **La tímida** llega despacio; **la justa**, en dos pasos.
- **La bruta** se pasa, corrige de más, vuelve a pasarse y va temblando hasta que acierta. Es el problema del tema 2.2.
- **A saltos de 8** no lo consigue nunca: salta por encima de la meta, a un lado y a otro. No le falta fuerza, le falta finura.

Estas políticas las has escrito tú. En el tema 5.5, en su lugar habrá una red, y será la nota la que la vaya corrigiendo.

### Cómo se ve en el código de otros

La biblioteca estándar se llama **Gymnasium**. Este trozo es solo para leer:

```python
class EntornoYema(gymnasium.Env):
    def __init__(self):
        self.observation_space = gymnasium.spaces.Box(0, 359, shape=(1,), dtype=np.float32)
        self.action_space = gymnasium.spaces.Box(-10, 10, shape=(1,), dtype=np.float32)

observation, info = env.reset(seed=0)
observation, reward, terminated, truncated, info = env.step(action)
```

| En inglés | Aquí |
|---|---|
| *environment*, `env` | El entorno |
| *observation*, `obs` | Lo que ve |
| *action* | La acción |
| *reward* | La nota, o recompensa |
| *terminated*, *truncated* | Terminado, cortado |
| *policy* | La política |
| *episode* | Un intento, de `reset` al final |
| `Box(-10, 10, shape=(1,))` | «Un número entre −10 y 10»: qué acciones valen |

> **Para recordar:** `reset` empieza y `step` avanza. `step` devuelve cinco cosas. La política es una función de lo que ve a lo que hace. El bucle no cambia nunca; cambian el entorno y la política.
'''), *turno('''
Arregla la política de los saltos: pasos de 8 cuando la yema esté lejos, como ahora, y **de 2 cuando esté a 30 filas o menos** de la meta.
''', '''def politica_fina(fila):
    distancia = abs(fila - 150)
    paso = 8
    ...
    return paso if fila > 150 else -paso

camino, total, logrado = jugar(entorno, politica_fina)
print("Camino:", camino)
comprueba([politica_fina(f) for f in [235, 180, 140, 60]], [8, 2, -2, -8])
comprueba(logrado, True)''', ['''    if distancia <= 30:
        paso = 2'''],
    "Un `if` con una línea debajo, dentro de la función.",
    "Grandes pasos lejos y pequeños cerca: la misma idea que ir apagando el paso en un entrenamiento (apartado §mas_numeros)."), md('''
## §experimentos. Comparar sin engañarse: un laboratorio

**Ya sabes** guardar ajustes en un diccionario y medir una proporción. **Lo nuevo:** juntarlo todo para contestar una pregunta con datos, y no caer en la trampa más común. Es el tema 5.8. Conviene haber leído antes los apartados §mas_listas (`key` y `lambda`), §mas_diccionarios (`{**base, …}` y `tanda(**ajuste)`), §archivos (JSON) y §mas_azar.

**La pregunta.** Un robot tiene tres maneras de agarrar una pieza. Aciertan 3, 5 y 7 de cada 10 veces, pero él no lo sabe. Va probando, y repite la que mejor le ha ido. ¿Le conviene **explorar** de vez en cuando, o no?
'''), code('''def tanda(epsilon, semilla, intentos=200):
    """Proporción de aciertos de un robot que explora con probabilidad epsilon."""
    azar = np.random.default_rng(semilla)
    acierto_real = [0.3, 0.5, 0.7]
    veces, aciertos = np.zeros(3), np.zeros(3)
    for i in range(intentos):
        if i < 3:
            agarre = i                                  # primero, uno de cada
        elif azar.random() < epsilon:
            agarre = azar.integers(3)                   # explorar
        else:
            agarre = (aciertos / veces).argmax()        # el mejor hasta ahora
        veces[agarre] += 1
        aciertos[agarre] += azar.random() < acierto_real[agarre]
    return float(aciertos.sum() / intentos)

for semilla in [0, 1]:
    print(f"semilla {semilla}: sin explorar {tanda(0, semilla):.0%}, explorando {tanda(0.1, semilla):.0%}")'''), md('''
Dos pruebas, y en las dos gana **no explorar**. ¿Caso cerrado? Mucha gente lo cerraría aquí. Hagámoslo bien.

### El laboratorio: una lista de ajustes, un bucle y una tabla
'''), code('''base = {"epsilon": 0.0, "intentos": 200}
ajustes = [base, {**base, "epsilon": 0.1}, {**base, "epsilon": 0.5}]

resultados = []
for ajuste in ajustes:
    notas = np.array([tanda(semilla=s, **ajuste) for s in range(200)])
    resultados.append({**ajuste, "semillas": 200, "media": float(notas.mean()), "atascos": float((notas < 0.45).mean()), "notas": notas})

print("epsilon | acierto medio | se atasca")
for r in resultados:
    print(f"{r['epsilon']:7.1f} | {r['media']:13.1%} | {r['atascos']:9.1%}")'''), md('''
«Se atasca» cuenta los robots que aciertan menos del 45 %: los que se quedaron con el agarre malo. (Otro 18 %, más o menos, se queda con el mediano; lo verás en la gráfica.)

Con 200 semillas la respuesta cambia. Explorar un poco es mejor **de media**. Y la última columna explica por qué: el robot que nunca explora, a veces, tiene mala suerte en los primeros intentos, descarta el mejor agarre y **se queda atascado para siempre** con uno malo.

Una gráfica lo deja clarísimo:
'''), code('''plt.figure(figsize=(6.5, 3.2))
for r, color in zip(resultados[:2], ["tab:red", "tab:green"]):
    plt.hist(r["notas"], bins=np.linspace(0.15, 0.85, 29), alpha=0.5, color=color, label=f"epsilon = {r['epsilon']}")
plt.xlabel("proporción de aciertos de cada robot")
plt.ylabel("cuántos robots, de 200")
plt.legend()
plt.show()'''), md('''
El rojo, sin explorar, tiene **tres montones**: los que se quedaron con el agarre bueno, con el mediano y con el malo. El verde casi no tiene robots a la izquierda.

**Lecciones para siempre:**

1. **Una o dos semillas no prueban nada.** Las que hemos mirado primero decían lo contrario.
2. **La media no lo cuenta todo.** Mira el reparto: a una fábrica le importa más que ningún robot se atasque que ganar un punto de media.
3. **Decide antes** cuántas semillas vas a usar. Ir añadiendo hasta que salga lo que quieres es hacerse trampas.

### Guardar el resultado, para poder repetirlo
'''), code('''import json
import tempfile
from pathlib import Path

ruta = Path(tempfile.mkdtemp()) / "exploracion.json"
para_guardar = [{clave: valor for clave, valor in r.items() if clave != "notas"} for r in resultados]
ruta.write_text(json.dumps(para_guardar, indent=1))
print(ruta.read_text()[:120], "…")'''), md('''
El diccionario en una línea copia todo menos la tabla `notas`, que JSON no entiende. Con los ajustes guardados junto al resultado, cualquiera puede repetirlo. Tú también, dentro de un año.

> **Para recordar:** una lista de ajustes, un bucle por ajuste y por semilla, y una lista de resultados. Muchas semillas, y mira el reparto además de la media. Guarda los ajustes con el resultado.
'''), *turno('''
De `resultados`, saca el `epsilon` del ajuste con **menos atascos**.
''', '''mejor = ...
comprueba(mejor, 0.5)''', ['''mejor = min(resultados, key=lambda r: r["atascos"])["epsilon"]'''],
    "`min(lista, key=lambda r: ...)` te da el diccionario ganador. Después, pídele su `\"epsilon\"`.",
    "El que explora la mitad de las veces casi nunca se atasca, pero desperdicia muchos intentos: mira su acierto medio. Elegir es decidir **qué te importa más**."), md('''
## §mensajes. Programas que se avisan

**Ya sabes** entregar una función a otra. **Lo nuevo:** que esa función se ejecute **cuando ocurra algo**, sin que la llames tú. Así está hecho un robot real: un programa mueve los motores, otro mira la cámara, otro vigila la seguridad, y se hablan con mensajes (tema 14.4). Conviene haber leído antes el apartado §clases.

### Una centralita en diez líneas

Los mensajes se publican en **temas**, como los canales de una radio. Quien quiera escuchar un tema se apunta con una función:
'''), code('''class Centralita:
    def __init__(self):
        self.oyentes = {}

    def suscribir(self, tema, funcion):
        self.oyentes.setdefault(tema, []).append(funcion)

    def publicar(self, tema, mensaje):
        for funcion in self.oyentes.get(tema, []):
            funcion(mensaje)


central = Centralita()

def mano(orden):
    print(f"   mano: voy a {orden} grados")
    ordenar("indice", orden)

def vigilante(angulo):
    if angulo > 65:
        print(f"   vigilante: ¡{angulo:.0f} grados es demasiado! Abro la mano")
        central.publicar("orden", 0)

central.suscribir("orden", mano)
central.suscribir("angulo", vigilante)

mujoco.mj_resetData(modelo, datos)
for orden in [50, 80]:
    central.publicar("orden", orden)
    for _ in range(3):
        mujoco.mj_step(modelo, datos, nstep=50)
        angulo = angulo_real("indice")
        print(f"{datos.time:.1f} s, sensor {angulo:.0f}")
        central.publicar("angulo", angulo)'''), md('''
Léelo despacio, porque el orden despista: **nadie llama a `vigilante`**. Se apuntó al tema «angulo» y, cada vez que se publica uno, la centralita la ejecuta. A una función que se entrega para que la llamen después se le dice *callback*.

`d.setdefault(tema, [])` da la lista de ese tema y, si no existía, la crea vacía. Es el «agrupar» del apartado §mas_textos en una línea.

La ventaja: el vigilante no sabe quién da las órdenes, y la mano no sabe que hay un vigilante. Puedes cambiar uno sin tocar los demás.

### A ritmo fijo (temas 14.5 y 14.8)

Un robot decide, por ejemplo, 50 veces por segundo, **ni más ni menos**. Dormir 0,02 segundos en cada vuelta no basta, porque el trabajo también tarda. Hay que dormir **lo que falte**:
'''), code('''import time

def ritmo(espera_lo_que_falte):
    inicio = time.perf_counter()
    siguiente = inicio
    for vuelta in range(50):
        siguiente += 0.02
        sum(range(20000))                       # el trabajo de cada vuelta
        if espera_lo_que_falte:
            time.sleep(max(0, siguiente - time.perf_counter()))     # duerme lo que falte, o nada si ya va tarde
        else:
            time.sleep(0.02)                                        # duerme siempre 0,02 segundos
    return time.perf_counter() - inicio

print(f"Durmiendo siempre 0,02: {ritmo(False):.3f} segundos")
print(f"Durmiendo lo que falta: {ritmo(True):.3f} segundos")'''), md('''
Cincuenta vueltas de 0,02 tienen que durar 1 segundo. La primera manera se retrasa un poco en cada vuelta y **lo va acumulando**: en una hora sería más de un minuto. `siguiente` es una hora fija a la que hay que llegar, y por eso la segunda no se desvía.

### Dos cosas a la vez: los hilos (temas 14.7 y 14.8)

Un sensor real manda medidas sin parar. Si el programa se queda esperándolas, no hace nada más. Un **hilo** es una función que avanza **por su cuenta** mientras el resto del programa sigue:
'''), code('''import threading

ultimo = {"lecturas": 0}
parar = threading.Event()

def leer_sensor():
    while not parar.is_set():
        ultimo["lecturas"] += 1
        time.sleep(0.01)

hilo = threading.Thread(target=leer_sensor, daemon=True)
hilo.start()
for vuelta in range(3):
    time.sleep(0.1)                              # el programa principal, a lo suyo
    print("Lecturas hasta ahora:", ultimo["lecturas"])
parar.set()
hilo.join()'''), md('''
`target=leer_sensor` entrega la función, sin paréntesis. `start()` la pone en marcha y el programa **no espera**: sigue a la línea siguiente. `parar` es una bandera que los dos ven: `parar.is_set()` pregunta si está levantada y `parar.set()` la levanta; entonces acaba el `while` del hilo. `join()` espera a que termine. `daemon=True` hace que muera con el programa; en un cuaderno, el programa es el *kernel*. ⚠️ El botón ■ no para los hilos: ejecuta `parar.set()`.

⚠️ Los hilos de Python se turnan muy deprisa. Van de maravilla para **esperar** varias cosas a la vez, como un sensor, pero no calculan más rápido: dos cuentas largas en dos hilos tardan lo mismo que una detrás de otra.

### Parar un robot con el teclado

El botón ■ de una celda, o Ctrl + C en una terminal, provoca en el programa un error llamado `KeyboardInterrupt`. Con un robot real, se atrapa para acabar bien (`try`, `except` y `finally` son del apartado §defensas). Solo para leer: `trabajar` y `soltar_motores` son nombres inventados.

```python
try:
    while True:          # sin fin: la pregunta siempre es verdad
        trabajar()
except KeyboardInterrupt:
    print("Me has pedido que pare")
finally:
    soltar_motores()
```

### Hablar con un motor: bytes (tema 14.2)

Por el cable de un motor no viajan palabras, sino **bytes**: números de 0 a 255. Para mandar un 1500 hacen falta dos, porque 1500 = 5 × 256 + 220:
'''), code('''posicion = 1500
bajo = posicion & 0xFF
alto = posicion >> 8
print("Byte bajo:", bajo, "| byte alto:", alto, "| de vuelta:", alto * 256 + bajo)

mensaje = posicion.to_bytes(2, "little")
print("Lo mismo, ya hecho:", list(mensaje), "→", int.from_bytes(mensaje, "little"))'''), md('''
`0xFF` es 255 escrito en **hexadecimal**, otra manera de escribir números, muy usada en los manuales de motores. `x & 0xFF` se queda con el byte de abajo y `x >> 8` da el de arriba, si el número cabe en dos bytes. `to_bytes(2, "little")` hace lo mismo de una vez: el 2 es cuántos bytes y `"little"`, que el de abajo va primero. Por eso sale `[220, 5]`; con `"big"` saldría `[5, 220]`. El orden lo dice el manual del motor. No hace falta que lo manejes: basta con que, al verlo, pienses «**está partiendo un número en bytes**».

### Así es un programa de ROS 2 (tema 14.4)

ROS 2 es la centralita que usan los robots de verdad. Solo para leer:

```python
class Vigilante(Node):
    def __init__(self):
        super().__init__("vigilante")
        self.salida = self.create_publisher(Float64, "orden", 10)
        self.create_subscription(Float64, "angulo", self.al_recibir, 10)

    def al_recibir(self, mensaje):
        if mensaje.data > 65:
            self.salida.publish(Float64(data=0.0))

rclpy.init()
rclpy.spin(Vigilante())
```

| Trozo | Qué es |
|---|---|
| `Node` | Un programa que se comunica: un **nodo**. Se hereda, como con las redes |
| `create_publisher(Float64, "orden", 10)` | «Voy a publicar decimales en el tema "orden"». El 10 es cuántos mensajes guarda si se atasca |
| `create_subscription(..., self.al_recibir, 10)` | «Cuando llegue algo a "angulo", ejecuta `al_recibir`». Sin paréntesis: se entrega la función |
| `mensaje.data` | El número que viene dentro del mensaje |
| `rclpy.spin(...)` | Se queda escuchando hasta que lo pares |

> **Para recordar:** suscribirse es dejar una función apuntada para cuando ocurra algo. Publicar es avisar a quien esté apuntado. Para ir a ritmo fijo, duerme lo que falte hasta la hora siguiente. Un hilo atiende algo por su cuenta mientras el resto sigue.
'''), *turno('''
Apunta al tema `"angulo"` algo que **guarde todos los mensajes** en la lista `recibidos`. Se puede hacer en una línea, sin escribir ninguna función nueva.
''', '''central = Centralita()
recibidos = []
...
for angulo in [10, 25, 40]:
    central.publicar("angulo", angulo)
comprueba(recibidos, [10, 25, 40])''', ['''central.suscribir("angulo", recibidos.append)'''],
    "¿Qué orden de una lista recibe un dato y lo guarda? Entrégasela **sin paréntesis**.",
    "`recibidos.append` es una función como cualquier otra. En un robot real, esto es una caja negra: un programa que lo apunta todo, por si hay que averiguar qué pasó."), md('''
## §examen2. Segundo examen de lectura: código del futuro

Estos trozos están escritos como los que encontrarás en los temas que se indican. A casi todos les faltan piezas que fabricarás en su tema, y uno usa una biblioteca que todavía no tienes, así que **no se ejecutan aquí: solo se leen**. No hace falta entender la ciencia que hay detrás. La pregunta es siempre la misma: **¿qué hace esta línea con los datos?**

Tapa la respuesta, busca las piezas que conoces y dilo en voz alta.

''' + examen2() + '''

**¿Cómo ha ido?** Con ocho o más, el Python de los temas siguientes no te va a frenar. Lo que no te haya salido, márcalo y vuelve a su apartado cuando llegues a ese tema: para eso está esta parte.
''')]

CHULETA2 = '''
### Un escalón más arriba

| Escribes | Significa | Apartado |
|---|---|---|
| `x += 1`, `x *= 0.9` | Cambiar una caja a partir de su valor | §mas_numeros |
| `if paso % 100 == 0:` | Cada 100 vueltas | §mas_numeros |
| `float("inf")`, `math.isnan(x)`, `np.clip(t, a, b)` | Infinito, «no es un número», recortar | §mas_numeros |
| `t.split(";")`, `", ".join(lista)` | Partir y juntar textos | §mas_textos |
| `f"{x:.1%}"`, `f"{x:+.1f}"`, `f"{x=}"` | Porcentaje, con signo, nombre y valor | §mas_textos |
| `sorted(lista, key=lambda i: i[1])` | Ordenar por el dato 1; `lambda` es una función sin nombre | §mas_listas |
| `lista[-3:]`, `lista[::-1]`, `deque(maxlen=n)` | Lo último, del revés, lista que olvida | §mas_listas |
| `a, b = zip(*parejas)` | Dar la vuelta a la tabla | §mas_listas |
| `d.get(k, 0)`, `{**base, "x": 1}`, `f(**d)` | Valor de reserva, copiar cambiando, volcar en una función | §mas_diccionarios |
| `for i in range(0, n, 32)`, `yield` | De 32 en 32; entregar y esperar | §mas_bucles |
| `*args`, `**kwargs` | Los datos que vengan, sueltos o con nombre | §mas_funciones |
| `with open(ruta) as f:` | Abrir para leer; se cierra solo | §archivos |
| `with open(ruta, "w") as f:` | Abrir para escribir. ⚠️ Borra lo que hubiera; con `"a"`, añade al final | §archivos |
| `ruta.write_text(json.dumps(d))`, `np.savez_compressed(ruta, a=a)`, `mediapy.write_image(ruta, foto)` | Guardar ajustes, tablas y fotos | §archivos |
| `try`, `except`, `finally`, `raise`, `assert` | Intentar, plan B, siempre, protestar, comprobar | §defensas |
| `class A:`, `self`, `__init__`, `class B(A):` | Molde, este objeto, prepararlo, heredar | §clases |
| `@dataclass`, `if __name__ == "__main__":` | Clase de solo datos; solo si me ejecutan a mí | §programas |
| `t.reshape(n, -1)`, `t.mean(axis=0)`, `t[:, None]` | Recolocar, resumir una dirección, añadir una | §formas |
| `t.argmax()`, `np.where(m, a, b)`, `np.diff(t)` | Dónde está el mayor, elegir, diferencias | §formas |
| `a @ b`, `t.T`, `np.linalg.norm(v)` | Multiplicar y sumar, dar la vuelta, longitud | §matrices |
| `np.stack(fotos)`, `azar.permutation(n)`, `t.transpose(...)` | Apilar, barajar, reordenar direcciones | §formas, §mas_bucles y §lotes |
| `ndimage.label(mascara)` | Separar manchas | §mirar_mas |
| `azar.normal(0, s, n)`, `(t < 5).mean()`, `np.corrcoef` | Ruido, proporción, ¿van juntas? | §mas_azar |
| `ejes.flat`, `plt.scatter`, `fill_between`, `plt.colorbar` | Más dibujos | §mas_graficas |
| `plt.hist(medidas, bins=30)` | Cuántos datos caen en cada franja | §mas_azar |
| `reset()`, `step(accion)` | Empezar y avanzar en un entorno | §entorno |
| `modelo.joint(n).id`, `datos.contact`, `datos.qpos` | Preguntar a MuJoCo | §mas_mujoco |
| `dim=`, `torch.cat`, `.to(dispositivo)`, `.detach().cpu().numpy()` | Lo de NumPy, en PyTorch | §pytorch |
| `Enum`, `match`, `Counter`, `deepcopy`, `partial` | Piezas sueltas | §piezas_sueltas |
'''

PALABRAS2 = '''| Lote (*batch*) | El puñado de datos con el que se hace cada corrección |
| Época (*epoch*) | Una pasada por todos los datos |
| Clase | El molde con el que se fabrican objetos |
| Heredar | Hacer una clase nueva a partir de otra |
| Tensor | Como llama PyTorch a sus tablas |
| Estirar (*broadcasting*) | Repetir la tabla pequeña para que encaje con la grande |
| Normalizar | Centrar los datos en 0 y darles un tamaño parecido |
| Filtro | Una ventana de pesos que recorre la foto, o una media que quita ruido |
| Sobreajuste | Aprender de memoria: bien en la práctica, mal en el examen |
| Entorno | El mundo donde practica el robot, con `reset` y `step` |
| Política | La función que decide qué hacer según lo que ve |
| Máquina de estados | Un programa que decide según la fase en la que está |
| Punto de control (*checkpoint*) | Copia del progreso, para poder seguir otro día |
| *Callback* | Una función que se entrega para que la llamen cuando ocurra algo |
| `nan` | «No es un número»: el rastro de una cuenta imposible |
'''
