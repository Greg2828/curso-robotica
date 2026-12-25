"""Py0.1, parte 5, segundo bloque: piezas de Python que aún no habían salido
(archivos, defensas ante los fallos, clases y programas fuera del cuaderno)."""
from .piezas import code, lento, md, turno

CELDAS = [md('''
## §archivos. Guardar y recuperar: archivos

**Ya sabes** guardar datos en cajas. Pero las cajas viven en la memoria y se borran al reiniciar. **Lo nuevo:** guardarlos en archivos y volver a por ellos. Es lo que permite entrenar hoy y seguir mañana.

### Carpetas y rutas: `Path`

Una **ruta** es la dirección de un archivo. `Path` la maneja sin que tengas que pegar textos:
'''), code('''import tempfile
from pathlib import Path

carpeta = Path(tempfile.mkdtemp())      # una carpeta de usar y tirar, para practicar
album = carpeta / "fotos"
album.mkdir(exist_ok=True)

print("¿Existe?", album.exists())
print("Se llama:", album.name)'''), md('''
- `carpeta / "fotos"`: aquí la barra no divide. **Entre rutas, `/` significa «dentro de»**.
- `mkdir(exist_ok=True)`: crea la carpeta y, si ya existía, no protesta.

En tus cuadernos escribirás `Path("balbuceo")`, que es una carpeta al lado del cuaderno. En Colab, cuidado: ese disco también se borra al cerrar la sesión, y hay que guardar en Google Drive o descargarse los archivos.

### Escribir y leer texto: `with open`
'''), code('''ruta = carpeta / "diario.txt"

with open(ruta, "w", encoding="utf-8") as archivo:
    archivo.write("orden;fila\\n")
    archivo.write("30;205\\n")

with open(ruta, "a", encoding="utf-8") as archivo:
    archivo.write("60;115\\n")

with open(ruta, encoding="utf-8") as archivo:
    for linea in archivo:
        print(linea.strip().split(";"))'''), md('''
(`split(";")` parte cada línea por los puntos y coma; apartado §mas_textos.)

| Trozo | Qué hace |
|---|---|
| `with open(...) as archivo:` | Abre el archivo y lo llama `archivo` dentro del bloque. **Al salir del bloque se cierra solo**, aunque haya habido un error |
| `"w"` | Modo escribir, *write*. ⚠️ **Si el archivo existía, lo vacía primero** |
| `"a"` | Modo añadir, *append*: escribe al final |
| (sin modo) | Leer |
| `encoding="utf-8"` | Para que las tildes y las eñes se guarden bien |
| `"\\n"` | Salto de línea |
| `for linea in archivo:` | Un archivo de texto se recorre línea a línea, como una lista |
| `linea.strip()` | Quita el salto de línea del final |

Si el texto es corto, hay atajo: `ruta.write_text("hola")` y `ruta.read_text()`.

### Ajustes y resultados: JSON (temas 5.8 y 10.1)

JSON es un formato de texto que se parece mucho a los diccionarios de Python. `json.dumps` convierte un diccionario en texto y `json.loads`, un texto en diccionario:
'''), code('''import json

ajustes = {"paso": 0.01, "vueltas": 300, "dedos": ["indice", "pulgar"], "espejo": False}
ruta = carpeta / "ajustes.json"
ruta.write_text(json.dumps(ajustes, indent=2), encoding="utf-8")
print(ruta.read_text(encoding="utf-8"))

recuperados = json.loads(ruta.read_text(encoding="utf-8"))
print("¿Son los mismos?", recuperados == ajustes)'''), md('''
La ventaja del texto: lo puedes abrir y leer tú, hoy y dentro de cinco años.

⚠️ JSON solo entiende tipos normales de Python. Con un entero o una tabla de NumPy, protesta:
'''), code('''pixeles = es_del_color(foto(), "indice").sum()
json.dumps({"pixeles": pixeles})''', falla=True), md('''
«Un objeto de tipo `int64` no se puede escribir en JSON». Se arregla con `int(pixeles)` o `float(...)`. Para una tabla pequeña, `tabla.tolist()`.

### Tablas y fotos (temas 0.4 y 2.5)

Las tablas grandes no se guardan como texto. `np.savez_compressed` mete varias en un solo archivo, cada una con su nombre. Esto es un **diario** diminuto: tres órdenes con su foto.
'''), code('''ordenes = np.array([0, 30, 60])
imagenes = []
for orden in ordenes:
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=500)
    imagenes.append(foto())
imagenes = np.stack(imagenes)

ruta = carpeta / "diario.npz"
np.savez_compressed(ruta, ordenes=ordenes, imagenes=imagenes)

diario = np.load(ruta)
print("Dentro hay:", diario.files)
print("Órdenes:", diario["ordenes"], "| fotos:", diario["imagenes"].shape)
print(f"Ocupa {ruta.stat().st_size / 1000:.0f} kB; sin comprimir serían {imagenes.nbytes / 1000:.0f} kB")'''), md('''
`np.stack` apila las tres fotos en una sola tabla, con una dirección más: foto, fila, columna y color. Al abrir el archivo, `diario["ordenes"]` se consulta como un diccionario.

`ruta.stat().st_size` es lo que ocupa el archivo en el disco e `imagenes.nbytes`, lo que ocupa la tabla en la memoria. Las dos salen en *bytes* (cada número de una foto ocupa uno); entre 1.000, son kB.

**Otros dos formatos que verás.** Un **CSV** es una tabla en texto, con comas, que se abre con cualquier hoja de cálculo (16.2). Se lee fila a fila, y cada fila llega como un diccionario:
'''), code('''import csv

ruta = carpeta / "piezas.csv"
ruta.write_text("pieza,coste\\ncilindro,1.20\\ntarro,0.85\\n", encoding="utf-8")

total = 0
with open(ruta, newline="", encoding="utf-8") as archivo:
    for fila in csv.DictReader(archivo):
        total += float(fila["coste"])
print("Coste total:", total)'''), md('''
`csv.DictReader` toma los nombres de la **primera línea**, `pieza,coste`. Todo llega como **texto**, también los números: por eso el `float(...)`. (`newline=""` lo pide esta biblioteca: ponlo siempre al abrir un CSV.)

Y un **HDF5** (`.hdf5`) es como un `.npz` gigante, con carpetas dentro, que se lee **a trozos** sin cargarlo entero. Muchos conjuntos de demostraciones vienen así (10.1). Se abre con la biblioteca `h5py`, que no viene con este cuaderno, así que esto es solo para leer: `archivo["demo_0/fotos"][:10]` trae solo diez fotos.

Las fotos sueltas se guardan con mediapy. **Adivina:** ¿se recupera exactamente la misma?
'''), code('''una = imagenes[0]
mediapy.write_image(album / "foto_0000.png", una)
mediapy.write_image(album / "foto_0000.jpg", una, fmt="jpeg")

for nombre in ["foto_0000.png", "foto_0000.jpg"]:
    leida = mediapy.read_image(album / nombre)
    rojos = es_del_color(leida, "indice").sum()
    print(nombre, "¿idéntica?", np.array_equal(una, leida), "| píxeles rojos:", rojos)
print([ruta.name for ruta in sorted(album.glob("*.png"))])'''), md('''
PNG guarda **cada número**. JPG ocupa menos porque aproxima: a tus ojos es casi igual, pero ha cambiado un poco los colores, y la regla del rojo ya no cuenta los mismos píxeles. Para que una mano aprenda, PNG. (`fmt="jpeg"` hace falta: `mediapy` guarda en PNG si no le dices otra cosa, aunque el nombre acabe en `.jpg`.)

`album.glob("*.png")` da todos los archivos que acaban en `.png` (el asterisco significa «lo que sea»). Ponle siempre `sorted`, que ordena la lista (apartado §mas_listas): sin él, el orden no está garantizado.

### Guardar el progreso y seguir otro día (temas 3.5 y 5.6)

Los entrenamientos largos se cortan: se va la luz, Colab cierra la sesión. El remedio es siempre el mismo: guardar a menudo y, al empezar, **mirar si ya había algo**.
'''), code('''ruta = carpeta / "progreso.json"

def entrenar_un_rato():
    if ruta.exists():
        progreso = json.loads(ruta.read_text())
        print("Sigo desde la época", progreso["epoca"])
    else:
        progreso = {"epoca": 0, "error": 10.0}
        print("Empiezo de cero")
    for _ in range(3):
        progreso["epoca"] += 1
        progreso["error"] = progreso["error"] * 0.8
        ruta.write_text(json.dumps(progreso))
    print(f"Época {progreso['epoca']}, error {progreso['error']:.2f}")

entrenar_un_rato()
entrenar_un_rato()      # como si fuera al día siguiente'''), md('''
(Una *época* es una pasada por todos los datos; la verás en el apartado §mas_bucles. El error es inventado: baja un 20 % en cada una.) A estas copias se las llama *checkpoints*, puntos de control, como en los videojuegos.

> **Para recordar:** `carpeta / "nombre"` construye rutas. `with open(...)` cierra solo; `"w"` borra lo que hubiera. JSON para ajustes, `.npz` para tablas, PNG para fotos. Guarda a menudo y, al empezar, mira si había algo.
'''), *turno('''
Muchos entrenamientos guardan **solo el mejor resultado**. Completa `guardar_si_mejora`: si el archivo no existe, o el error nuevo es menor que el guardado, escribe el nuevo.
''', '''ruta = carpeta / "mejor.json"
ruta.unlink(missing_ok=True)      # si quedaba uno de una prueba anterior, se borra

def guardar_si_mejora(error):
    if ...:
        ruta.write_text(json.dumps({"error": error}))

for error in [5.0, 3.2, 4.1, 2.9, 3.0]:
    guardar_si_mejora(error)
comprueba(json.loads(ruta.read_text())["error"], 2.9)''', ['''    if not ruta.exists() or error < json.loads(ruta.read_text())["error"]:'''],
    "Son dos preguntas unidas con `or`. La primera protege a la segunda: si el archivo no existe, no se intenta leer.",
    "En `a or b`, si `a` es verdad Python ya no mira `b` (apartado §preguntas). `ruta.unlink(missing_ok=True)` borra el archivo, si lo había, para que cada prueba empiece de cero."), md('''
## §defensas. Programas que aguantan los fallos

**Ya sabes** leer un error. **Lo nuevo:** que tu programa espere los errores previsibles, que proteste él cuando algo no cuadra y que, pase lo que pase, deje al robot en buen estado.

### Intentarlo, y tener un plan B: `try` y `except`

Un sensor real, de vez en cuando, manda basura. Míralo a cámara lenta:
'''), lento('''buenas = []
for lectura in ["59.1", "error", "61.0"]:
    try:
        buenas.append(float(lectura))
    except ValueError:
        print("Descarto", lectura)'''), md('''
En la segunda vuelta, `float("error")` falla. Python **abandona** el bloque `try`, salta al `except` y el programa sigue vivo. Si no hay fallo, el `except` se ignora.

Detrás de `except` va **el tipo de error que esperas**. Con `except ValueError as problema:`, además, el mensaje queda en la caja `problema`.

### ⚠️ No atrapes lo que no esperas

Un `except:` a secas atrapa cualquier error, **también tus erratas**. Esta media está mal, y nadie se entera:
'''), code('''def media_de(numeros):
    try:
        return sum(numero) / len(numeros)
    except:
        return 0

print("La media de 10 y 20 es", media_de([10, 20]))'''), md('''
Falta una `s`: `numero` no existe. Sin el `try` verías un `NameError` y lo arreglarías en diez segundos. Con él, el programa contesta 0 y sigue, tan tranquilo. **Atrapa solo el error que esperas, y mete en el `try` lo menos posible.**

### Protestar tú: `raise`

`mover` avisa con un `print` y no hace nada. En un programa largo eso no basta, porque sigue adelante como si todo fuera bien. `raise` lanza un error con **tu** mensaje y lo detiene:
'''), code('''def ordenar_con_cuidado(dedo, angulo):
    if dedo not in MOTORES:
        raise ValueError(f"No conozco el dedo «{dedo}»")
    if not 0 <= angulo <= TOPES[dedo]:
        raise ValueError(f"El {dedo} admite de 0 a {TOPES[dedo]} grados, no {angulo}")
    ordenar(dedo, angulo)

ordenar_con_cuidado("indice", 60)
ordenar_con_cuidado("indice", 120)''', falla=True), md('''
### Comprobar lo que das por hecho: `assert`

`assert pregunta, "mensaje"` se lee «**esto tiene que ser verdad; si no, para**». Antes de un entrenamiento de tres horas, unas cuantas líneas así valen oro:
'''), code('''fotos_de_practica = np.zeros((40, 36, 48, 3))
ordenes_de_practica = np.zeros(39)

assert len(fotos_de_practica) == len(ordenes_de_practica), (
    f"Hay {len(fotos_de_practica)} fotos y {len(ordenes_de_practica)} órdenes")''', falla=True), md('''
Falta una orden: desde ese hueco, cada foto quedaría emparejada con la orden de otra. El `assert` lo dice al principio y con tus palabras. Sin él, según cómo esté escrito el programa, o salta un error raro a mitad del entrenamiento, o nadie se queja y la red aprende tonterías.

### Pase lo que pase: `finally` (temas 14.3 y 14.6)

Lo que hay en `finally` se ejecuta siempre **que el programa siga vivo**: si todo va bien, si hay un error y hasta si paras la celda. Con un robot real, ahí va la orden de soltar. (Si se va la luz o el programa muere de golpe, no llega a ejecutarse: por eso un robot lleva además una parada de emergencia aparte, tema 14.3.)
'''), code('''mujoco.mj_resetData(modelo, datos)
try:
    ordenar("indice", 60)
    dejar_pasar(0.5)
    print("Trabajando a", con_coma(angulo_real("indice")), "grados")
    velocidad = 10 / 0                  # algo se rompe a mitad del trabajo
    print("Esto ya no se escribe")
except ZeroDivisionError:
    print("Ha habido un fallo")
finally:
    ordenar("indice", 0)
    dejar_pasar(0.5)
    print("Queda abierta, a", con_coma(angulo_real("indice")), "grados")'''), md('''
`with open(...)` (apartado §archivos) es esta misma idea, ya empaquetada: abrir, trabajar y cerrar **pase lo que pase**.

| Quieres… | Usa |
|---|---|
| Seguir a pesar de un fallo previsible | `try` … `except ElTipo:` |
| Impedir que alguien use mal tu función | `raise ValueError("…")` |
| Comprobar algo que das por hecho | `assert …, "…"` |
| Dejarlo todo en orden, siempre | `finally:` o `with` |

> **Para recordar:** `except` con el tipo que esperas, nunca a secas. `raise` y `assert` paran a tiempo. `finally` se ejecuta pase lo que pase.
'''), *turno('''
Escribe `a_numero(texto)`: devuelve el decimal que hay en el texto o, si no se puede convertir, `None`.
''', '''def a_numero(texto):
    ...

comprueba([a_numero("59.1"), a_numero("error"), a_numero("7")], [59.1, None, 7.0])''', ['''    try:
        return float(texto)
    except ValueError:
        return None'''],
    "El `return float(texto)` va dentro del `try`; el `return None`, dentro del `except`.",
    "Es la versión de `buscar_yema` para los sensores: **decir «no lo sé» en lugar de inventar**."), md('''
## §clases. Tus propios objetos: `class`

**Ya sabes** usar objetos de otros: `datos.time`, `camara.azimuth`. **Lo nuevo:** fabricar los tuyos. Las redes (3.4), los entornos (5.3) y las memorias (5.7) se escriben así. **Es la pieza nueva más importante de esta parte**; dedícale una sesión entera.

### El molde y las galletas

Un dedo tiene datos (un nombre, un ángulo) y sabe hacer cosas (doblarse). Con un diccionario guardas los datos, pero no lo que sabe hacer. Una **clase** junta las dos cosas. Es un **molde**: dice qué casillas tendrá cada objeto y qué órdenes entenderá.

```text
     class Dedo                a = Dedo("indice")        b = Dedo("pulgar")
  ┌───────────────┐           ┌──────────────────┐      ┌──────────────────┐
  │ el molde:     │           │ nombre: "indice" │      │ nombre: "pulgar" │
  │ casillas y    │ ────────► │ angulo: 0        │      │ angulo: 0        │
  │ órdenes       │           └──────────────────┘      └──────────────────┘
  └───────────────┘             una galleta                otra, aparte
```
'''), lento('''class Dedo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.angulo = 0

    def doblar(self, grados):
        self.angulo += grados

a = Dedo("indice")
b = Dedo("pulgar")
a.doblar(30)
print(a.angulo, b.angulo)'''), md('''
Ve despacio, fila a fila:

- **`class Dedo:`** guarda el molde. Todavía no hay ningún dedo. Por costumbre, las clases empiezan por mayúscula.
- **`a = Dedo("indice")`** fabrica un dedo. Al hacerlo, Python ejecuta por su cuenta la función `__init__`, que prepara sus casillas. Lleva dos guiones bajos a cada lado.
- **`self`** significa «**este objeto**», aquel con el que se está trabajando. Míralo en la columna de las cajas: primero se va llenando el del índice y luego, el del pulgar.
- **`self.angulo = 0`** crea una casilla **dentro del objeto**. Por eso sigue ahí cuando la función termina, al revés que las cajas normales de una función (apartado §equipo).
- **`a.doblar(30)`** ejecuta la orden con `a` en el papel de `self`. Al definirla escribes dos parámetros, `self` y `grados`; al usarla das solo uno, porque **el primero lo pone Python**: es lo que va delante del punto.
- Al final, 30 y 0: doblar uno no ha tocado el otro.

### ⚠️ El olvido más típico

Si al escribir la orden te dejas `self`, el mensaje despista:
'''), code('''class DedoMalo:
    def doblar(grados):
        print("Me doblo", grados)

DedoMalo().doblar(30)''', falla=True), md('''
«Admite 1 dato y le has dado 2». ¿Dos, si solo has escrito el 30? El otro es el objeto, que Python pone siempre el primero. Cuando veas *takes 1 positional argument but 2 were given* en una orden de una clase tuya, **mira primero si falta `self`**. Si está, es que le has dado un dato de más.

El otro olvido es escribir `angulo += grados`, sin `self.`: eso busca una caja suelta, no la casilla del objeto.

### Una clase útil: la memoria del robot (tema 5.7)
'''), code('''from collections import deque

class Memoria:
    """Guarda los últimos intentos y presta un puñado al azar."""

    def __init__(self, capacidad):
        self.intentos = deque(maxlen=capacidad)

    def guardar(self, vista, accion, nota):
        self.intentos.append((vista, accion, nota))

    def lote(self, cuantos, azar):
        elegidos = azar.choice(len(self.intentos), size=cuantos, replace=False)
        return [self.intentos[i] for i in elegidos]

    def __len__(self):
        return len(self.intentos)


memoria = Memoria(capacidad=3)
for fila in [284, 249, 205, 158, 115]:
    memoria.guardar(fila, 5, -abs(fila - 150))

print("Guarda", len(memoria), "intentos:", list(memoria.intentos))
print("Un lote:", memoria.lote(2, np.random.default_rng(0)))'''), md('''
Quien usa `memoria` no sabe que dentro hay un `deque`, ni falta que le hace: pide `guardar` y `lote`. (Las piezas `deque` y `choice` son del apartado §mas_listas.)

`__len__` es otro nombre especial: es lo que Python ejecuta cuando escribes `len(memoria)`. Estos son los que verás:

| Si la clase tiene… | …puedes escribir |
|---|---|
| `__init__(self, ...)` | `Memoria(100)`, para fabricarla |
| `__len__(self)` | `len(memoria)` |
| `__getitem__(self, i)` | `memoria[3]` |
| `__call__(self, x)` | `modelo(x)`, como si fuera una función |

### Un objeto que se usa como una función (tema 3.4)

Un modelo que aprende necesita dos cosas: **sus números ajustables**, que hay que recordar, y **su cuenta**. Una clase con `__call__` tiene las dos. Esta es la recta más sencilla, y descubre sola que la regla escondida es «por 3, más 1»:
'''), code('''class Recta:
    """Un modelo con dos números ajustables: salida = k × entrada + b."""

    def __init__(self):
        self.k = 0.0
        self.b = 0.0

    def __call__(self, x):
        return self.k * x + self.b

    def corregir(self, x, error, paso):
        self.k -= paso * (error * x).mean()
        self.b -= paso * error.mean()


entradas = np.array([-1.0, 0.0, 1.0, 2.0])
respuestas = 3 * entradas + 1

recta = Recta()
for vuelta in range(200):
    error = recta(entradas) - respuestas
    recta.corregir(entradas, error, paso=0.2)

print("k =", round(float(recta.k), 3), "y b =", round(float(recta.b), 3))
print("Para 10 contesta", round(float(recta(10)), 2))'''), md('''
`recta(entradas)` parece una función, pero **recuerda**: sus casillas `k` y `b` van cambiando con cada corrección. Una red neuronal es esto con miles de casillas y, entre capa y capa, un pequeño doblez que le permite hacer curvas (apartado §entrenar).

### Heredar: «como esta, pero…» (temas 2.3 y 3.5)

A menudo quieres algo igual que lo que ya existe, salvo en un detalle. No se copia: se **hereda**.
'''), code('''class Motor:
    def __init__(self, nombre):
        self.nombre = nombre
        self.angulo = 0.0

    def mover(self, orden):
        self.angulo = orden
        return self.angulo


class MotorConRuido(Motor):
    def __init__(self, nombre, ruido):
        super().__init__(nombre)
        self.ruido = ruido
        self.azar = np.random.default_rng(0)

    def mover(self, orden):
        self.angulo = orden + self.azar.normal(0, self.ruido)
        return self.angulo


for motor in [Motor("perfecto"), MotorConRuido("real", ruido=1.5)]:
    print(motor.nombre, [round(float(motor.mover(60)), 1) for _ in range(4)])'''), md('''
| Línea | Qué significa |
|---|---|
| `class MotorConRuido(Motor):` | «Como `Motor`, pero…». Tiene de entrada todo lo de `Motor` |
| `super().__init__(nombre)` | «Prepárate primero como un `Motor` normal». `super()` es la clase de la que heredas |
| `self.ruido = ruido` | Y además, una casilla nueva |
| `def mover(...)` | Una orden con el mismo nombre **sustituye** a la heredada |

(`azar.normal(0, ruido)` da un número casi siempre pequeño, a un lado o a otro del 0; apartado §mas_azar.) El bucle del final trata igual a los dos: les pide `mover`, y cada uno lo hace a su manera. Así podrás cambiar un motor ideal por uno realista sin tocar el resto del programa.

### Así se escribe una red de verdad (tema 3.5)

PyTorch no viene instalado con este cuaderno, así que esto es **solo para leer**. Compruébalo: ya conoces la forma entera.

```python
class Red(nn.Module):
    def __init__(self, ocultas):
        super().__init__()
        self.entrada = nn.Linear(1, ocultas)
        self.salida = nn.Linear(ocultas, 2)

    def forward(self, x):
        h = torch.tanh(self.entrada(x))
        return self.salida(h)

red = Red(ocultas=16)
prediccion = red(ordenes)
```

| Línea | Qué hace |
|---|---|
| `class Red(nn.Module):` | Hereda de `nn.Module`, el molde de todas las redes de PyTorch. De él saca cómo guardarse, cómo entregar todos sus pesos a quien los corrige (el optimizador, apartado §entrenar) y mucho más |
| `super().__init__()` | Obligatorio y siempre lo primero. Si se olvida, da error al crear las capas |
| `self.entrada = nn.Linear(1, ocultas)` | Una **capa**: recibe 1 número y da 16. Es otro objeto, guardado en una casilla |
| `def forward(self, x):` | La cuenta de la red, de la entrada a la salida |
| `h = torch.tanh(self.entrada(x))` | Pasa los datos por la primera capa y dobla el resultado: `tanh` aplasta cada número entre −1 y 1. Sin ese doblez, dos capas seguidas seguirían siendo una recta (apartado §entrenar) |
| `red(ordenes)` | Llama a `forward`. El `__call__` lo pone `nn.Module` |

> **Para recordar:** una clase es un molde con casillas y órdenes. `__init__` prepara cada objeto, y `self` es «este objeto». `class B(A)` es «como A, pero…». Un modelo que aprende es un objeto con sus números dentro.
'''), *turno('''
Añade al molde la orden `estirar(self, grados)`, que quita grados pero **sin bajar nunca de 0**.
''', '''class Dedo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.angulo = 0

    def doblar(self, grados):
        self.angulo += grados

    ...

dedo = Dedo("anular")
dedo.doblar(50)
if hasattr(dedo, "estirar"):
    dedo.estirar(20)
    comprueba(dedo.angulo, 30)
    dedo.estirar(100)
    comprueba(dedo.angulo, 0)
else:
    print("✏ Todavía no existe la orden estirar")''', ['''    def estirar(self, grados):
        self.angulo = max(self.angulo - grados, 0)'''],
    "Se escribe como `doblar`, con el mismo sangrado. Para no bajar de 0, `max(..., 0)`.",
    "`hasattr(dedo, \"estirar\")` pregunta si el objeto tiene algo con ese nombre. Está solo para que la celda no dé error antes de que lo escribas."), *turno('''
Un **filtro** de media móvil suaviza un sensor ruidoso: guarda las últimas medidas y contesta su media (tema 4.2). Complétalo. El `deque` con sitio para `cuantas` medidas (apartado §mas_listas) ya está puesto: falta lo que hace con cada medida nueva.
''', '''class MediaMovil:
    def __init__(self, cuantas):
        self.ultimas = deque(maxlen=cuantas)

    def __call__(self, medida):
        ...

filtro = MediaMovil(3)
comprueba([filtro(x) for x in [10, 20, 30, 40]], [10.0, 15.0, 20.0, 30.0])''', ['''        self.ultimas.append(medida)
        return sum(self.ultimas) / len(self.ultimas)'''],
    "Dos líneas: apuntar la medida nueva y devolver la media de las que hay.",
    "La última salida es la media de 20, 30 y 40: el 10 ya se ha caído. Fíjate en que el filtro **recuerda** entre una llamada y otra: las cajas de una función se borran al terminar (apartado §equipo); las casillas de un objeto, no."), md('''
## §programas. Arrobas, modos temporales y programas fuera del cuaderno

**Ya sabes** abrir bibliotecas y escribir funciones. **Lo nuevo:** tres adornos que verás en casi todo el código ajeno, y cómo se ejecuta un programa sin cuaderno.

### La arroba: envolver una función

Una línea que empieza por `@`, justo encima de un `def`, **envuelve** esa función en otra que le añade algo. Esta le añade un cronómetro:
'''), code('''import time

def cronometrar(funcion):
    def envuelta(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = funcion(*args, **kwargs)
        print(f"{funcion.__name__} ha tardado {(time.perf_counter() - inicio) * 1000:.0f} milésimas")
        return resultado
    return envuelta

@cronometrar
def sacar_fotos(cuantas):
    return [foto() for _ in range(cuantas)]

fotos = sacar_fotos(10)
print("Fotos:", len(fotos))'''), md('''
`@cronometrar` es una forma corta de escribir, después del `def`, `sacar_fotos = cronometrar(sacar_fotos)`. La función original sigue ahí, dentro del envoltorio. Es una fábrica de funciones como la del apartado §mas_funciones.

**Casi nunca escribirás una arroba tuya.** Basta con reconocer las que verás:

| Arroba | Qué añade | Dónde |
|---|---|---|
| `@dataclass` | Escribe por ti el `__init__` de una clase de datos | Ajustes de los experimentos (5.8) |
| `@torch.no_grad()` | No apunta las cuentas que harían falta para corregir: va más rápido y gasta menos memoria | Al probar una red (3.5) |
| `@property` | La orden se usa sin paréntesis, como si fuera un dato | Clases ajenas |
| `@staticmethod` | Una orden de la clase que no necesita `self` | Clases ajenas |
| `@jax.jit` | Traduce la función a código muy rápido, sobre todo para la GPU, la tarjeta gráfica, que hace miles de cuentas a la vez | Miles de manos a la vez (6.5) |

### Una clase de solo datos: `@dataclass`
'''), code('''from dataclasses import asdict, dataclass, replace

@dataclass
class Ajustes:
    paso: float = 0.01
    vueltas: int = 300
    semilla: int = 0

base = Ajustes()
prueba = replace(base, paso=0.1)
print(base)
print(prueba)
print("Como diccionario:", asdict(prueba))'''), md('''
Cada línea es una casilla con su tipo y su valor por defecto. El tipo no se comprueba, pero tiene que estar: una línea sin tipo, como `semilla = 0`, no crea casilla. `replace` copia cambiando algo, como hace `{**base, "paso": 0.1}` con los diccionarios (los dos asteriscos vuelcan dentro todo lo de `base`; apartado §mas_diccionarios).

¿Qué gana frente a un diccionario? Que **las erratas se notan al fabricarlo**. `{**ajustes, "pasos": 0.1}` crearía sin avisar una clave inútil. Aquí, en cambio:
'''), code('''Ajustes(pasos=0.1)''', falla=True), md('''
⚠️ Avisa al fabricar el objeto y con `replace`, pero no si cambias una casilla a mano: `base.pasos = 0.1` no da error, crea una casilla nueva, y `paso` se queda como estaba.

### Modos temporales: `with`

`with` no es solo para archivos. Dentro del bloque algo funciona de otra manera; al salir, vuelve a ser como antes:
'''), code('''tabla = np.array([1 / 3, 2 / 3])
with np.printoptions(precision=2):
    print("Dentro:", tabla)
print("Fuera: ", tabla)'''), md('''
En los temas con redes verás `with torch.no_grad():`, «dentro de este bloque, no apuntes las cuentas para aprender»: examinar a la red sale más rápido.
'''), *turno('''
Escribe la clase de datos `Intento`, con tres casillas: `orden`, un decimal; `fila`, un entero; y `nota`, un decimal que vale 0.0 si no se da.
''', '''from dataclasses import dataclass

@dataclass
class Intento:
    ...

if Intento.__annotations__:
    comprueba(list(Intento.__annotations__), ["orden", "fila", "nota"])
    i = Intento(orden=48.9, fila=146)
    comprueba([i.orden, i.fila, i.nota], [48.9, 146, 0.0])
else:
    print("✏ Todavía no tiene casillas")''', ['''    orden: float
    fila: int
    nota: float = 0.0'''],
    "Una línea por casilla: `nombre: tipo`. Solo la última lleva `= 0.0`.",
    "Las casillas sin valor por defecto son obligatorias y tienen que ir delante de las que sí lo tienen. (`Intento.__annotations__` es la lista de casillas; la celda la usa para saber si ya has escrito alguna.)"), md('''
### Un programa sin cuaderno (temas 5.6 y 14.1)

En un robot real no hay cuadernos: hay archivos `.py` que se ejecutan desde la terminal. Esta celda escribe uno y lo ejecuta. (`Path`, `tempfile` y `write_text` son del apartado §archivos. El programa va entre tres comillas **simples**, porque ya lleva dentro tres dobles.)
'''), code('''import sys
import tempfile
from pathlib import Path

programa = \'\'\'"""Dice cuántos pasos de física caben en unos segundos."""
import sys

def pasos(segundos):
    return round(segundos / 0.002)

if __name__ == "__main__":
    segundos = float(sys.argv[1])
    print(segundos, "segundos son", pasos(segundos), "pasos")
\'\'\'
ruta = Path(tempfile.mkdtemp()) / "contar_pasos.py"
ruta.write_text(programa, encoding="utf-8")

!{sys.executable} {ruta} 1.5'''), md('''
| Trozo | Qué significa |
|---|---|
| `!{sys.executable} {ruta} 1.5` | Una orden de terminal: «Python, ejecuta este archivo y dale un 1.5». Entre llaves, cajas de Python |
| `sys.argv` | La lista de lo que escribiste detrás de `python`: en la posición 0, el nombre del archivo; en la 1, tu dato. **Siempre son textos** |
| `if __name__ == "__main__":` | «Esto, solo si me ejecutan a mí directamente» |

¿Para qué esa última pregunta? Para que el archivo sirva también como **biblioteca tuya**. Al importarlo, trae la función, pero no ejecuta lo del final:
'''), code('''sys.path.append(str(ruta.parent))       # dónde buscar bibliotecas
import contar_pasos

print("En 3 segundos:", contar_pasos.pasos(3))'''), md('''
`ruta.parent` es la carpeta donde está el archivo, y `sys.path`, la lista de carpetas donde Python busca bibliotecas. Así dejarás de copiar el taller en cada cuaderno: lo tendrás en un archivo y lo abrirás con un `import`.

⚠️ Si cambias el archivo, `import` **no** lo vuelve a leer. Hay que reiniciar la memoria del cuaderno.

### Opciones con nombre, fechas y un registro

`sys.argv` se queda corto cuando hay varias opciones. `argparse` las lee por su nombre, las convierte al tipo que digas y pone valores por defecto:
'''), code('''programa = \'\'\'
import argparse
import logging

opciones = argparse.ArgumentParser(description="Un entrenamiento de mentira")
opciones.add_argument("--vueltas", type=int, default=300)
opciones.add_argument("--paso", type=float, default=0.01)
ajustes = opciones.parse_args()

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logging.info(f"Entreno {ajustes.vueltas} vueltas con paso {ajustes.paso}")
\'\'\'
ruta = ruta.with_name("entrenar.py")       # la misma carpeta, con otro nombre de archivo
ruta.write_text(programa, encoding="utf-8")

!{sys.executable} {ruta} --vueltas 50'''), md('''
Ha usado tu 50 y, para el paso, el valor por defecto. Así se lanzan casi todos los programas de aprendizaje: `python entrenar.py --vueltas 50 --paso 0.001`.

`logging.info(...)` es un `print` con apellido: el `INFO:` de delante dice que es información; con `logging.warning` sería un aviso y con `logging.error`, un error. ⚠️ Hay que encenderlo antes con `logging.basicConfig`. `level=logging.INFO` significa «escribe también las informaciones»; `format`, «primero el apellido y después el mensaje». **Sin esa línea, `logging.info` no escribe nada, y no avisa.** Con `filename="robot.log"` dentro de esos paréntesis, todo va a un archivo en lugar de a la pantalla. En un robot que trabaja solo, ese registro es lo único que queda para saber qué pasó.

Y para que el archivo de hoy no pise al de ayer, se le pone la fecha en el nombre:
'''), code('''from datetime import datetime

momento = datetime(2026, 12, 25, 9, 30)         # con datetime.now(), el de ahora mismo
print(f"red_{momento:%Y-%m-%d_%H-%M}.pt")'''), md('''
Año, mes, día, hora y minutos (`%m` es el mes y `%M`, los minutos), de mayor a menor: así los archivos se ordenan solos. Si guardas varios en el mismo minuto, añade los segundos, `%S`.

> **Para recordar:** `@algo` envuelve la función de debajo. `@dataclass` es una clase de solo datos. `with` abre un modo temporal. Un `.py` recibe datos por `sys.argv`, y `if __name__ == "__main__":` es la parte que solo se ejecuta si lo lanzas tú.
''')]
