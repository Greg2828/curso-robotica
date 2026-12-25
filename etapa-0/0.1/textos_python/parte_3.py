"""Py0.1, parte 3: el taller de P0.1, trozo a trozo. Cada trozo del código tiene una presentación en
ANTES (en las funciones: qué entra y qué sale), su explicación en EXPLICA y, si hace falta, celdas para
probarlo en PRUEBA. montar() lo ordena todo y comprueba que no falte ni sobre nada."""
import ast
import re

from .piezas import P_EXTRA, TALLER, code, md, turno

CODIGO = "\n".join(l for l in (TALLER + P_EXTRA).splitlines() if not l.startswith("#@title"))


def trozos_del_taller():
    """Parte el taller en trozos: uno por bloque (A, B...), uno por función, y la última línea."""
    trozos, actual, clave = [], [], None

    def cerrar():
        if any(l.strip() for l in actual):
            trozos.append((clave, "\n".join(actual).strip("\n")))

    for linea in CODIGO.splitlines():
        bloque = re.match(r"# --- ([A-G])\. ", linea)
        funcion = re.match(r"def (\w+)\(", linea)
        ultima = linea.startswith("print(") and clave != "final"
        if bloque or funcion or ultima:
            cerrar()
            actual = [linea]
            clave = bloque.group(1) if bloque else funcion.group(1) if funcion else "final"
        else:
            actual.append(linea)
    cerrar()
    return trozos


# Una frase por función, para el mapa del taller
FRASE = {
    "con_coma": "Escribe un número con coma decimal",
    "foto": "Saca una foto y la entrega",
    "angulo_real": "Entrega lo que mide el sensor de un dedo, en grados",
    "ordenar": "Deja escrita la orden de un motor",
    "dejar_pasar": "Hace correr el tiempo y entrega las fotos",
    "es_del_color": "Entrega la máscara de los píxeles del color de un dedo",
    "buscar_yema": "Entrega el centro de una yema, o `None`",
    "marcar": "Entrega la foto con cruces en las yemas",
    "lupa": "Entrega un trozo de la foto, ampliado",
    "saludar": "Dobla los dedos uno a uno y enseña el vídeo",
    "presentar_mano": "Enseña la mano con el nombre de cada dedo",
    "mover": "Mueve un dedo y cuenta cómo ha ido",
    "mirar_de_cerca": "Enseña con lupa el borde de una yema",
    "donde_ve_cada_yema": "Dice en qué píxel ve cada yema",
    "tres_formas": "Compara orden, sensor y cámara",
    "seguir_con_la_camara": "Dibuja el sensor y la cámara a la vez",
}


def mapa_del_taller():
    """La tabla «función, qué hace, a cuáles llama», sacada del propio código."""
    funciones = [n for n in ast.parse("\n".join(l for l in CODIGO.splitlines() if not l.startswith("!"))).body
                 if isinstance(n, ast.FunctionDef)]
    nombres = [f.name for f in funciones]
    if set(nombres) != set(FRASE):
        raise SystemExit(f"FRASE no coincide con las funciones del taller: {set(nombres) ^ set(FRASE)}")
    filas = ["| Función | Qué hace | Llama a |", "|---|---|---|"]
    for f in funciones:
        llama = []
        for n in ast.walk(f):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in nombres and n.func.id not in llama:
                llama.append(n.func.id)
        filas.append(f"| `{f.name}` | {FRASE[f.name]} | {', '.join(f'`{x}`' for x in llama) or '—'} |")
    return "\n".join(filas), len(funciones), sum(1 for l in CODIGO.splitlines() if l.strip())


MAPA, CUANTAS, LINEAS = mapa_del_taller()

INTRO = [md(f'''
# Parte 3. El taller de P0.1, línea a línea

Vas a ejecutar la celda «Preparar el taller» de P0.1, pero **partida en trozos**: uno por cada bloque y uno por cada función. El código es el mismo, letra por letra, menos la primera línea, que empieza por `#@title`: es un comentario que Colab usa para poner título a la celda y esconder el código.

Todos los trozos van igual: para qué sirve, **el código**, la explicación de sus líneas y una prueba. Lee el código **antes** que la explicación e intenta adivinarlo. Ya conoces todas sus piezas.

Ejecútalos **en orden**: cada uno usa lo que crearon los anteriores. Si vuelves otro día, empieza por la celda de los ayudantes y después esta parte desde aquí.

## §leer. Cómo se lee un código largo sin asustarse

El taller tiene {LINEAS} líneas con algo escrito. Nadie lee {LINEAS} líneas de arriba abajo, tampoco los profesionales. Se hace en capas, de lejos a cerca:

1. **El esqueleto.** Lee solo lo que está pegado a la izquierda: los comentarios `# ---`, los `def` y las cajas en MAYÚSCULAS. En un minuto sabrás qué hay.
2. **Qué entra y qué sale** de cada función: sus parámetros y su `return`. Todavía sin mirar dentro.
3. **Quién llama a quién.** Empieza por las que no llaman a nadie: son los ladrillos.
4. **Las líneas**, y solo de la función que te interesa. Las largas, de dentro hacia fuera (apartado §numeros).
5. **Pruébala** con un caso fácil. Lo que no entiendas leyendo, lo entenderás viéndolo funcionar.

### El mapa del taller

Estas son sus {CUANTAS} funciones, en el orden en que aparecen. Es el resultado de los pasos 1, 2 y 3:

{MAPA}

Las cinco primeras y `es_del_color`, casi todas sin nada en la tercera columna, son los ladrillos. Las últimas son las que usas en P0.1, y se limitan a combinarlos. **No hay ninguna función que haga algo enorme**: el truco de los programas grandes es ese.
'''), *turno('''
Mira la tabla, sin ejecutar nada. Si cambiaras las reglas de color de `es_del_color`, ¿cambiaría lo que hace `marcar`? Contesta con `True` o `False`.
''', '''cambiaria = ...
comprueba(cambiaria, True)''', ['''cambiaria = True'''],
    "¿A quién llama `marcar`? ¿Y esa, a quién llama?",
    "`marcar` llama a `buscar_yema`, y `buscar_yema`, a `es_del_color`. Los cambios en un ladrillo llegan a todo lo que se apoya en él, para bien y para mal."), md('''
### Los bloques

| Bloque | Qué hace | Apartado |
|---|---|---|
| A | Traer las herramientas | §bloque_a |
| B | Abrir las herramientas | §bloque_b |
| C | Construir la mano y pegarle las pegatinas | §bloque_c |
| D | Colocar la cámara | §bloque_d |
| E | Las órdenes básicas: mover, medir y fotografiar | §bloque_e |
| F | Lo que ve el ojo: buscar las yemas | §bloque_f |
| G | Las órdenes que usas en P0.1 | §bloque_g |
''')]

EXPLICA = {}
PRUEBA = {}

EXPLICA["A"] = '''
## §bloque_a. Bloque A: traer las herramientas

| Trozo | Qué significa |
|---|---|
| `pip install` | Instala bibliotecas de Python |
| `-q` | *quiet*, «en silencio»: sin escribir cientos de líneas de progreso |
| `--disable-pip-version-check` | No avisar de que hay una versión nueva de pip |
| `mujoco==4.2.0 mediapy==1.2.7` | Las dos bibliotecas que faltan, en una versión exacta |
| `test -d menagerie` | ¿Existe ya una carpeta llamada `menagerie`? |
| <code>&#124;&#124;</code> | «Si no»: lo de la derecha solo se hace si lo de la izquierda falla. Así la carpeta se descarga solo la primera vez |
| `git clone ... URL menagerie` | Descarga una copia de un repositorio de internet, es decir, de una carpeta con todas las versiones de sus archivos, en la carpeta `menagerie`. Es MuJoCo Menagerie, la colección de robots de Google DeepMind, donde está la mano LEAP |
| `--filter=blob:none --sparse` | Descargar solo lo imprescindible: la colección entera es muy grande |
| `2>/dev/null` | Tirar los mensajes de error a la papelera, para que no asusten si ya estaba todo |
| `cd menagerie` | Entrar en la carpeta |
| `&&` | «Y después», solo si lo anterior ha ido bien |
| `git sparse-checkout set leap_hand` | De toda la colección, quedarse solo con la carpeta de la mano LEAP |
| `git checkout -q 0b8773ab...` | Fijar la versión exacta de los archivos de la mano. Ese número largo identifica una versión concreta, como la edición de un libro |

**Git** es el programa con el que los programadores guardan y comparten versiones de su trabajo. Lo usarás con tu propio trabajo en el tema 5.8.

> **Para recordar:** traer las herramientas es instalar dos bibliotecas y descargar los planos de la mano, siempre en la misma versión.
'''

EXPLICA["B"] = '''
## §bloque_b. Bloque B: abrir las herramientas

| Línea | Qué hace |
|---|---|
| `import os` | Abre la biblioteca del sistema operativo |
| `os.environ["MUJOCO_GL"] = "egl"` | `os.environ` funciona como un diccionario con los ajustes del sistema. Esta línea le dice a MuJoCo que dibuje con **EGL**, una manera de dibujar en tres dimensiones sin pantalla. Tiene que ir **antes** de `import mujoco` |
| `import time` | El reloj. P0.1 no lo usa, pero C0.1 sí, y el taller es el mismo para los dos |
| `import mujoco` | El simulador |
| `import mediapy` | Enseñar fotos y vídeos |
| `import numpy as np` | Las tablas de números, con el nombre corto `np` |
| `import matplotlib.pyplot as plt` | Las gráficas, con el nombre corto `plt` |
'''

EXPLICA["C"] = '''
## §bloque_c. Bloque C: construir la mano y pegarle las pegatinas

MuJoCo guarda una simulación en **dos objetos** que conviene distinguir desde ya. Son las dos primeras líneas:

| Objeto | Qué guarda | ¿Cambia mientras simulas? | Como si fuera… |
|---|---|---|---|
| `modelo` (un `MjModel`) | Cómo **es** la mano: piezas, tamaños, pesos, colores, motores | No | Los planos de la mano |
| `datos` (un `MjData`) | Cómo **está** ahora: ángulos, velocidades, órdenes, el reloj | Sí, en cada paso | Una foto del momento |

| Línea | Qué hace |
|---|---|
| `modelo = mujoco.MjModel.from_xml_path("...scene_right.xml")` | Lee el archivo que describe la mano derecha y el suelo, y construye el modelo. XML es un formato de texto para describir cosas con etiquetas |
| `datos = mujoco.MjData(modelo)` | Crea el estado de esa mano: todo a cero, la mano abierta y el reloj en 0 |
| `modelo.mat("black").rgba = [0.45, 0.50, 0.58, 1]` | Cambia el color del material llamado «black», que es casi toda la mano, por un gris azulado, para que se vea mejor en las fotos. RGBA son rojo, verde, azul y opacidad, cada uno de 0 a 1 |
| `COLORES = {...}` | El color de la pegatina de cada dedo, en rojo, verde y azul de 0 a 1. Ocupa dos líneas: dentro de llaves, corchetes o paréntesis, Python deja partir la línea |
| `YEMAS = {...}` | El nombre que tiene en MuJoCo la pieza de la yema de cada dedo |
| `for dedo in YEMAS:` | Para cada uno de los cuatro dedos… |
| `modelo.geom(YEMAS[dedo]).matid = -1` | …quita a su yema el material que trae (`-1` significa «ninguno»), para que use el color que le pongamos… |
| `modelo.geom(YEMAS[dedo]).rgba = COLORES[dedo] + [1]` | …y le pone su color. `COLORES[dedo] + [1]` pega a los tres colores un 1 de opacidad: totalmente opaca |

`geom` viene de *geometry*: cada forma con la que se construye el modelo es una geometría. En la celda siguiente verás que hay 89, pero no son 89 piezas sueltas. La mano tiene 17, y cada una lleva varias geometrías: una con el dibujo detallado y otras más sencillas para calcular los choques. El suelo es otra más.

### Pruébalo: mira dentro de los dos objetos
'''
PRUEBA["C"] = [code('''print("Motores:", modelo.nu)
print("Geometrías:", modelo.ngeom)
print("Duración de un paso:", modelo.opt.timestep, "segundos")
print("Color de la yema del índice:", modelo.geom("if_tip").rgba)
print("Reloj de la simulación:", datos.time, "segundos")'''), md('''
### Sigue el bucle a mano

¿Qué hace el `for` en su primera vuelta? Sustituye cada caja por lo que guarda, y lo que parecía abstracto se vuelve concreto:

```text
 dedo                    →  "indice"
 YEMAS[dedo]             →  "if_tip"
 modelo.geom("if_tip")   →  la pieza de la yema del índice
 COLORES[dedo] + [1]     →  [1.0, 0.05, 0.05] + [1]  →  [1.0, 0.05, 0.05, 1]

 modelo.geom("if_tip").rgba = [1.0, 0.05, 0.05, 1]
```

**Es el mejor truco para leer un bucle: haz tú la primera vuelta.** Las demás son iguales con otro dedo.

> **Para recordar:** el `modelo` es cómo es la mano; los `datos`, cómo está ahora.
''')]

EXPLICA["D"] = '''
## §bloque_d. Bloque D: colocar el ojo de la mano

| Línea | Qué hace |
|---|---|
| `fotografo = mujoco.Renderer(modelo, height=360, width=480)` | Crea el dibujante: el que convierte la mano en una foto de 360 filas por 480 columnas. *Render* significa dibujar una escena en tres dimensiones |
| `fotografo.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False` | Apaga las sombras. `flags` es una lista de interruptores, y `mjRND_SHADOW` dice en qué posición está el de las sombras. Sin sombras, las fotos se dibujan más deprisa y los colores de las pegatinas son más regulares |
| `...mjRND_REFLECTION] = False` | Apaga los reflejos del suelo, por lo mismo |
| `camara = mujoco.MjvCamera()` | Crea una cámara libre: una ficha con casillas, como la de juguete del apartado §objetos |
| `camara.lookat = [-0.03, -0.03, 0.12]` | El punto al que mira, en metros (x, y, altura): el centro de la mano |
| `camara.distance = 0.42` | A qué distancia de ese punto está: 42 centímetros |
| `camara.azimuth = 160` | Desde qué lado mira, en grados, dando la vuelta alrededor de la mano |
| `camara.elevation = -35` | Con qué inclinación: −35 grados es mirar desde arriba, hacia abajo |

```text
              ojo ●
                    ╲   42 cm
          35 grados   ╲
        ───────────────► ● el punto al que mira: la mano
```

Para dejar la cámara en ese sitio exacto se probaron muchas posiciones. Esta es la elegida porque se ven bien las cuatro yemas con la mano abierta. En cuanto tengas la función `foto`, la moverás tú.
'''

EXPLICA["E"] = '''
## §bloque_e. Bloque E: las órdenes básicas

Son tres ajustes fijos, y por eso van en mayúsculas:

| Línea | Qué hace |
|---|---|
| `MOTORES = {...}` | El nombre en MuJoCo de la articulación del **nudillo** de cada dedo: `if` es *index finger*, `mf` *middle finger*, `rf` *ring finger*, `th` *thumb*, y `mcp` el nudillo. En P0.1 solo se mueve el nudillo; los 16 motores llegan en P0.2 |
| `TOPES = {...}` | El ángulo máximo permitido a cada dedo. El pulgar llega a menos |
| `PASOS_POR_FOTO = 20` | Cada cuántos pasos de física se saca una foto: 20 pasos de 2 milésimas son 0,04 segundos, es decir, 25 fotos por segundo, como un vídeo |

Detrás vienen las cinco funciones del bloque, una a una.
'''

EXPLICA["con_coma"] = '''
### `con_coma`: escribir un número a la española

| Línea | Qué hace |
|---|---|
| `def con_coma(numero, decimales=1):` | Recibe un número y cuántos decimales escribir, uno si no se dice |
| `texto = f"{numero:.{decimales}f}"` | Una f-string con el formato `.1f`, pero con el número de decimales sacado de la caja `decimales`: por eso hay llaves dentro de las llaves |
| `if float(texto) == 0:` | Si el texto, convertido otra vez en número, vale cero… |
| `texto = f"{0:.{decimales}f}"` | …se escribe un cero limpio. Sin esto, un −0,04 redondeado saldría «−0,0», que despista |
| `return texto.replace(".", ",")` | Cambia el punto decimal por una coma y entrega el texto |
'''
PRUEBA["con_coma"] = [code('''print(con_coma(59.1234))
print(con_coma(59.1234, 3))
print(con_coma(-0.04))'''), *turno('''
¿Qué entrega `con_coma(2.5, 2)`? Escríbelo exactamente, entre comillas.
''', '''mi_prediccion = ...
comprueba(mi_prediccion, con_coma(2.5, 2))''', ['''mi_prediccion = "2,50"'''],
    "Dos decimales siempre, aunque el último sea un cero. Y con coma.",
    "Es un **texto**, no un número: sirve para enseñarlo, no para seguir haciendo cuentas con él.")]

EXPLICA["foto"] = '''
### `foto`: sacar una foto

| Línea | Qué hace |
|---|---|
| `def foto():` | No necesita nada: los paréntesis van vacíos |
| `fotografo.update_scene(datos, camara)` | Le dice al dibujante cómo está ahora la mano (`datos`) y desde dónde mirar (`camara`) |
| `return fotografo.render()` | Dibuja la foto y la entrega: una tabla de NumPy de 360 × 480 × 3 |

En la prueba hay una orden nueva de MuJoCo. `mujoco.mj_forward(modelo, datos)` calcula dónde está cada pieza **sin que pase el tiempo**. Hace falta porque `datos` acaba de nacer y todavía no se ha calculado nada.
'''
PRUEBA["foto"] = [code('''mujoco.mj_forward(modelo, datos)
imagen = foto()
print(type(imagen), imagen.shape, imagen.dtype)
print("Son", imagen.size, "números")
print("Píxel de la esquina de arriba a la izquierda, el suelo:", imagen[0, 0])
mediapy.show_image(imagen, width=480)'''), md('''
Ahí tienes la mano, con una pegatina de color en cada yema.

### Mueve tú la cámara

La mano no se mueve; lo que cambia es el ojo. Cada vuelta pone un acimut distinto y saca una foto. Al final se deja la cámara como estaba, porque el resto del cuaderno cuenta con ello.
'''), code('''vistas = []
for lado in [160, 100, 40]:
    camara.azimuth = lado
    vistas.append(foto())
camara.azimuth = 160
mediapy.show_images(vistas, titles=["acimut 160", "acimut 100", "acimut 40"], width=300)'''), md('''
La misma mano, en la misma postura, y tres fotos que no se parecen en nada: cada yema cae en un píxel distinto. Por eso, más adelante, la mano necesitará saber **dónde está su ojo**. Y por eso en este curso la cámara se queda quieta hasta que lo aprenda.
''')]

EXPLICA["angulo_real"] = '''
### `angulo_real`: leer el sensor

```python
return float(np.degrees(datos.joint(MOTORES[dedo]).qpos[0]))
```

Es la línea más enrevesada del taller, y se deshace con el truco de siempre: **de dentro hacia fuera**. La celda de debajo ejecuta cada paso por separado:

1. `MOTORES[dedo]`: el nombre de la articulación.
2. `datos.joint(...)`: de dentro del estado de la mano, esa articulación (*joint*), y de ella, `.qpos`: su posición, es decir, su ángulo.
3. `[0]`: `qpos` es una tabla, aunque aquí solo tenga un número. Se saca con la posición 0.
4. `np.degrees(...)`: de radianes a grados.
5. `float(...)`: de número de NumPy a decimal normal.
'''
PRUEBA["angulo_real"] = [code('''dedo = "indice"
print("1.", MOTORES[dedo])
print("2.", datos.joint(MOTORES[dedo]).qpos)
print("3.", datos.joint(MOTORES[dedo]).qpos[0])
print("4.", np.degrees(datos.joint(MOTORES[dedo]).qpos[0]))
print("5.", float(np.degrees(datos.joint(MOTORES[dedo]).qpos[0])))
print("La función entera:", angulo_real("indice"))'''), md('''
Todo a cero: la mano está recién creada y nadie le ha pedido nada. Haz esto mismo con cualquier línea que no entiendas: **pártela y mira cada trozo**.
''')]

EXPLICA["ordenar"] = '''
### `ordenar`: dar una orden a un motor

```python
datos.actuator(MOTORES[dedo] + "_act").ctrl[0] = np.radians(angulo)
```

- `MOTORES[dedo] + "_act"`: el nombre del motor que mueve esa articulación, por ejemplo `"if_mcp_act"`. En este modelo de la mano, cada motor se llama como su articulación, más `_act` de *actuator*.
- `datos.actuator(...)`: de dentro del estado, ese motor.
- `.ctrl[0] = ...`: su **orden** (*control*), el ángulo al que debe ir.
- `np.radians(angulo)`: tu orden en grados, pasada a radianes.

**Adivina antes de ejecutar:** ¿qué marcará el sensor justo después de dar la orden?
'''
PRUEBA["ordenar"] = [code('''ordenar("indice", 60)
print("Orden guardada, en radianes:", datos.actuator("if_mcp_act").ctrl[0])
print("Ángulo real:", angulo_real("indice"))'''), md('''
Sigue a cero. **Ordenar no mueve nada**: solo deja escrita la orden, como quien pulsa el botón del ascensor. El dedo se moverá cuando el tiempo avance, y eso lo hace la función siguiente.
''')]

EXPLICA["dejar_pasar"] = '''
### `dejar_pasar`: que pase el tiempo y grabarlo

| Línea | Qué hace |
|---|---|
| `def dejar_pasar(segundos):` | Recibe cuántos segundos dejar pasar |
| `fotos = []` | Una lista vacía para ir guardando fotos |
| `for _ in range(round(segundos * 25)):` | Repite tantas veces como fotos caben en ese tiempo, a 25 por segundo. El `_` dice que no importa qué vuelta es |
| `mujoco.mj_step(modelo, datos, nstep=PASOS_POR_FOTO)` | **El corazón del simulador.** Avanza la física 20 pasos de 2 milésimas: calcula fuerzas, motores y choques, y actualiza `datos` |
| `fotos.append(foto())` | Saca una foto y la añade a la lista |
| `return fotos` | Entrega la lista de fotos: un vídeo |

Es el patrón de «llenar una lista» del apartado §patrones.
'''
PRUEBA["dejar_pasar"] = [code('''fotos = dejar_pasar(1)
print("Fotos grabadas:", len(fotos))
print("Reloj:", datos.time, "segundos")
print("Ángulo real ahora:", con_coma(angulo_real("indice")), "grados")
mediapy.show_video(fotos, fps=25)'''), md('''
Ahora sí se ha doblado. El reloj marca un segundo, con una cola de cifras: la rareza de los decimales del apartado §numeros. Y el índice, que tenía la orden de 60 grados, se queda en unos 59: P0.1 explica por qué no llega del todo.

| Orden de mediapy | Qué enseña |
|---|---|
| `mediapy.show_image(imagen, width=480)` | Una foto, con ese ancho en pantalla |
| `mediapy.show_images([a, b], titles=["…", "…"])` | Varias en fila, con sus títulos |
| `mediapy.show_video(fotos, fps=25)` | Una lista de fotos como vídeo, a 25 por segundo (*frames per second*) |

> **Para recordar:** los tres verbos de un robot son actuar (`ordenar`), sentir (`angulo_real`) y ver (`foto`). Entre medias tiene que pasar el tiempo (`dejar_pasar`).
'''), *turno('''
Escribe tú la secuencia completa: la mano empieza de cero, das al **pulgar** la orden de 45 grados y dejas pasar 1 segundo. La primera línea, `mj_resetData`, devuelve la mano a su postura inicial y pone el reloj a cero.
''', '''mujoco.mj_resetData(modelo, datos)
...
comprueba(round(angulo_real("pulgar")), 45)
comprueba(round(datos.time, 3), 1.0)''', ['''ordenar("pulgar", 45)
dejar_pasar(1)'''],
    "Son dos líneas: una con `ordenar` y otra con `dejar_pasar`.",
    "`dejar_pasar(1)` entrega las fotos y aquí no las guardamos en ninguna caja. No pasa nada: se pierden, y el tiempo ha corrido igual.")]

EXPLICA["F"] = '''
## §bloque_f. Bloque F: lo que ve el ojo

Este bloque son cuatro funciones: la visión por ordenador de P0.1. Ya conoces todas sus piezas de los apartados §foto y §mascaras; ahora trabajan con fotos de verdad.
'''

EXPLICA["es_del_color"] = '''
### `es_del_color`: ¿qué píxeles son de la yema de este dedo?

| Línea | Qué hace |
|---|---|
| `# --- F. Lo que ve el ojo...` | Un comentario: aquí empieza el bloque F |
| `rojo = imagen[:, :, 0].astype(int)` | La tabla de 360 × 480 con el rojo de cada píxel, en enteros normales para que no dé la vuelta como un cuentakilómetros |
| `verde = ...`, `azul = ...` | Lo mismo con el verde (posición 1) y el azul (posición 2) |
| `if dedo == "indice":` | Si buscamos el índice… |
| `return (rojo > 100) & (verde * 3 < rojo) & (azul * 3 < rojo)` | …entrega la máscara de los píxeles rojos: bastante rojo y mucho más rojo que verde y que azul |
| `if dedo == "corazon":` … | La regla del verde |
| `if dedo == "anular":` … | La del magenta: rojo y azul parecidos, poco verde |
| El último `return` | Si no era ninguno de los tres, es el pulgar: la regla del amarillo, rojo y verde parecidos y poco azul |

### Míralo por dentro: los tres colores de la foto

Cada tabla de color se puede ver como una foto en gris. Blanco es mucho; negro, nada. **Adivina antes de ejecutar:** ¿qué yemas saldrán blancas en la tabla del rojo?
'''
PRUEBA["es_del_color"] = [code('''mujoco.mj_resetData(modelo, datos)
mujoco.mj_step(modelo, datos, nstep=500)
imagen = foto()
mediapy.show_images([imagen, imagen[:, :, 0], imagen[:, :, 1], imagen[:, :, 2]],
                    titles=["la foto", "el rojo", "el verde", "el azul"], width=240)'''), md('''
(`mj_step` con `nstep=500` deja pasar 500 pasos, un segundo, para que la mano se asiente antes de la foto.)

En la tabla del rojo salen blancas **tres** yemas, no una: la roja, la magenta y la amarilla llevan todas mucho rojo. Y la mano gris y las rayas del suelo también tienen algo. Por eso la regla necesita tres preguntas. Aquí están, una a una, y después las tres juntas:
'''), code('''rojo = imagen[:, :, 0].astype(int)
verde = imagen[:, :, 1].astype(int)
azul = imagen[:, :, 2].astype(int)

preguntas = [rojo > 100, verde * 3 < rojo, azul * 3 < rojo, es_del_color(imagen, "indice")]
nombres = ["rojo > 100", "verde * 3 < rojo", "azul * 3 < rojo", "las tres a la vez"]
for i in range(4):
    print(f"{nombres[i]:18s} {preguntas[i].sum():6d} píxeles")
mediapy.show_images(preguntas, titles=nombres, width=240)'''), md('''
Cada pregunta deja pasar cosas distintas. La primera, buena parte de la mano y hasta las rayas del suelo. La segunda, también la yema magenta, que no tiene verde. La tercera, también la amarilla, que no tiene azul. **Solo la yema roja contesta que sí a las tres.** Eso es lo que hace el `&`.

La última imagen es lo que «ve» el programa: ni mano, ni suelo, ni dedos. Una mancha.

La regla usa **proporciones**, «tres veces más que», y no valores exactos. Así funciona también en la parte de la yema a la que llega menos luz, donde los tres números bajan a la vez.

### ⚠️ ¿Y si quito el `astype(int)`?

El apartado §mascaras lo avisaba con 48 píxeles. Con la foto de verdad:
'''), code('''r = imagen[:, :, 0]
v = imagen[:, :, 1]
a = imagen[:, :, 2]
mal = (r > 100) & (v * 3 < r) & (a * 3 < r)
print("Con astype(int):", es_del_color(imagen, "indice").sum(), "píxeles")
print("Sin astype(int):", mal.sum(), "píxeles")
mediapy.show_images([es_del_color(imagen, "indice"), mal], titles=["con astype(int)", "sin astype(int)"], width=300)'''), md('''
Trece mil píxeles de más, y **ningún mensaje de error**. El programa seguiría tan contento y pondría el centro de la yema en mitad de otro dedo, el corazón. Quitar una línea y ver qué se rompe es una manera estupenda de entender para qué estaba.
'''), *turno('''
La yema roja, por el lado al que llega menos luz, tiene píxeles como `[192, 10, 10]`. Haz tú las tres preguntas de la regla del índice, unidas con `and` (es un solo píxel, así que aquí sí vale).
''', '''r, v, a = 192, 10, 10
es_de_la_yema = ...
comprueba(es_de_la_yema, True)''', ['''es_de_la_yema = r > 100 and v * 3 < r and a * 3 < r'''],
    "Las tres preguntas son `r > 100`, `v * 3 < r` y `a * 3 < r`.",
    "192 es bastante menos que 255, pero la **proporción** se mantiene: 30 sigue siendo mucho menor que 192. En el tema 0.3 convertirás esta línea en una función.")]

EXPLICA["buscar_yema"] = '''
### `buscar_yema`: el centro de la yema

| Línea | Qué hace |
|---|---|
| `filas, columnas = np.nonzero(es_del_color(imagen, dedo))` | Las filas y las columnas de todos los píxeles de ese color |
| `if len(filas) < 5:` | Si hay menos de 5… |
| `return None` | …no se fía: puede ser una mota suelta. Entrega «nada» |
| `return [round(float(columnas.mean())), round(float(filas.mean()))]` | La media de las columnas y la media de las filas, redondeadas: el centro de la yema, como `[columna, fila]` |
'''
PRUEBA["buscar_yema"] = [code('''for dedo in YEMAS:
    cuantos = int(es_del_color(imagen, dedo).sum())
    print(f"{dedo:>8}: centro {buscar_yema(imagen, dedo)}, calculado con {cuantos} píxeles")

negra = np.zeros((360, 480, 3), dtype=np.uint8)
print("Con la cámara tapada:", buscar_yema(negra, "indice"))'''), md('''
La del pulgar tiene menos píxeles porque está más lejos y de lado. Y con una foto toda negra, `None`: **el programa sabe decir «no la veo»**.

### ⚠️ Cómo engañar a la cámara

Conocer una herramienta es saber también cuándo falla. ¿Qué pasa si hay **dos** yemas rojas? Pintamos de rojo la del corazón, sacamos una foto y lo dejamos todo como estaba:
'''), code('''modelo.geom("mf_tip").rgba = COLORES["indice"] + [1]
dos_rojas = foto()
modelo.geom("mf_tip").rgba = COLORES["corazon"] + [1]

c, f = buscar_yema(dos_rojas, "indice")
print("Dice que la yema del índice está en", [c, f])
print("Y en ese píxel lo que hay es", dos_rojas[f, c])
dos_rojas[f - 1:f + 2, c - 14:c + 15] = 255
dos_rojas[f - 14:f + 15, c - 1:c + 2] = 255
mediapy.show_image(dos_rojas, width=480)'''), md('''
La cruz cae **entre los dos dedos, en el suelo**. El programa ha hecho la media de todos los píxeles rojos, como siempre, y no sospecha nada: contesta con total seguridad algo que es falso. La media solo es el centro de la yema si hay **una sola** mancha.

En el mundo real habrá otras cosas rojas, sombras y reflejos. Por eso el curso irá cambiando estas reglas por redes que aprenden a ver.
''')]

EXPLICA["marcar"] = '''
### `marcar`: dibujar una cruz en cada yema

| Línea | Qué hace |
|---|---|
| `copia = imagen.copy()` | Una copia de la foto, para pintar sin estropear la original |
| `for dedo in dedos:` | Para cada dedo de la lista que le pases… |
| `punto = buscar_yema(imagen, dedo)` | …busca su yema en la foto original |
| `if punto:` | Si la ha encontrado, es decir, si no es `None`… |
| `c, f = punto` | …reparte el punto en columna y fila |
| `copia[max(f - 1, 0):f + 2, max(c - 14, 0):c + 15] = 255` | Pinta de blanco el brazo horizontal de la cruz: 3 filas de alto (de `f - 1` a `f + 1`) y 29 columnas de ancho |
| `copia[max(f - 14, 0):f + 15, max(c - 1, 0):c + 2] = 255` | Y el brazo vertical |
| `return copia` | Entrega la foto con las cruces |

```text
                 c-14           c           c+14
                   │            │            │
          f-14 ─               ███
                               ███
          f    ─   █████████████████████████████
                               ███
          f+14 ─               ███
```

El `max(..., 0)` evita la segunda trampa del apartado §foto: un número negativo cuando la yema está pegada al borde. El `return` está al nivel del `for`, no dentro: se entrega cuando ya se han pintado todas las cruces.
'''
PRUEBA["marcar"] = [code('''mediapy.show_image(marcar(imagen, ["indice", "corazon", "anular", "pulgar"]), width=480)'''), *turno('''
¿En qué **fila** está la yema del pulgar en esta foto? Sácala con `buscar_yema`.
''', '''fila_del_pulgar = ...

_, correcta = buscar_yema(imagen, "pulgar")
comprueba(fila_del_pulgar, correcta)''', ['''fila_del_pulgar = buscar_yema(imagen, "pulgar")[1]'''],
    "`buscar_yema` entrega `[columna, fila]`. ¿Qué posición ocupa la fila?",
    "Los corchetes van detrás de la llamada: primero se ejecuta la función, y de lo que entrega se toma la posición 1. `seguir_con_la_camara` lo hace igual. El corrector usa otra forma: reparte el punto en dos cajas y llama `_` a la que no le interesa.")]

EXPLICA["lupa"] = '''
### `lupa`: ver los píxeles de cerca

| Línea | Qué hace |
|---|---|
| `def lupa(imagen, punto, lado=8, aumento=20):` | Dos parámetros con valor por defecto |
| `c, f = punto` | Columna y fila del centro de la lupa |
| `trozo = imagen[f - lado:f + lado, c - lado:c + lado]` | Recorta un cuadrado de 16 × 16 píxeles alrededor del punto |
| `grande = np.repeat(np.repeat(trozo, aumento, axis=0), aumento, axis=1).copy()` | Convierte cada píxel en un cuadrado de 20 × 20. El `.copy()` es solo por precaución: `np.repeat` ya entrega una tabla nueva |
| `grande[::aumento, :] = 30` | Pinta casi de negro (30) una fila de cada 20: las rayas horizontales de la rejilla, para que se distinga cada píxel |
| `grande[:, ::aumento] = 30` | Y una columna de cada 20: las verticales |
| `return grande` | Entrega la imagen agrandada |
'''
PRUEBA["lupa"] = [code('''c, f = buscar_yema(imagen, "indice")
mediapy.show_images([lupa(imagen, [c, f]), lupa(imagen, [c, f + 20]), lupa(imagen, [c, f + 20], lado=4, aumento=40)],
                    titles=["el centro de la yema", "20 filas más abajo", "lo mismo, más cerca"], width=300)'''), md('''
Cada cuadrado es un píxel, y dentro de un píxel no hay nada más: un solo color, tres números. En el borde hay píxeles a medio camino entre la yema y el suelo.

> **Para recordar:** foto → máscara (`es_del_color`) → centro (`buscar_yema`) → cruz (`marcar`). La cámara solo sabe lo que dicen sus reglas de color.
''')]

EXPLICA["G"] = '''
## §bloque_g. Bloque G: las órdenes que usas en P0.1


| Línea | Qué hace |
|---|---|
| `NOMBRES_BONITOS = {...}` | El nombre de cada dedo con tilde, para escribirlo en pantalla. En el código se usan sin tilde, que es más seguro al teclear |
'''

EXPLICA["saludar"] = '''
### `saludar`

| Línea | Qué hace |
|---|---|
| `mujoco.mj_resetData(modelo, datos)` | La mano, a la postura inicial |
| `fotos = dejar_pasar(0.4)` | Graba 0,4 segundos quieta, para que el vídeo no empiece de golpe |
| `for dedo in ["indice", "corazon", "anular", "pulgar"]:` | Para cada dedo, en este orden… |
| `ordenar(dedo, 70)` | …la orden de doblarse a 70 grados… |
| `fotos = fotos + dejar_pasar(0.4)` | …y graba 0,4 segundos más, pegados al vídeo |
| El segundo `for` | Los estira, en orden contrario, con algo más de 0,3 segundos cada uno |
| `mediapy.show_video(fotos, fps=25)` | Enseña el vídeo entero |

**Antes de ejecutar, haz la cuenta:** ¿cuánto durará el vídeo? Son 0,4 segundos, más 4 × 0,4, más 4 × 0,3.
'''
PRUEBA["saludar"] = [code('''saludar()
print("El reloj de la simulación marca", con_coma(datos.time), "segundos")'''), md('''
A mano salen 3,2 y el reloj marca 3,3. No te has equivocado: 0,3 segundos serían 7,5 fotos, y `dejar_pasar` redondea a 8, que duran 0,32. En los cuatro dedos se van 0,08 segundos de más: 3,28, que con un decimal se escribe 3,3.
''')]

EXPLICA["presentar_mano"] = '''
### `presentar_mano`

| Línea | Qué hace |
|---|---|
| `mj_resetData` y `mj_step(..., nstep=500)` | Postura inicial y un segundo para asentarse |
| `imagen = foto()` | La foto |
| `plt.figure(figsize=(8, 6))`, `plt.imshow(imagen)`, `plt.axis("off")` | Una hoja de matplotlib con la foto, sin ejes |
| `sitio_del_letrero = {...}` | Para cada dedo, cuánto apartar su letrero de la yema: columnas y filas. Son números puestos a mano, probando |
| `for dedo in YEMAS:` | Para cada dedo… |
| `c, f = buscar_yema(imagen, dedo)` | …dónde está su yema… |
| `dc, df = sitio_del_letrero[dedo]` | …cuánto apartar el letrero… |
| `plt.annotate(NOMBRES_BONITOS[dedo], xy=(c, f), xytext=(c + dc, f + df), ...)` | …y escribe su nombre en `xytext` con una flecha a la yema, en `xy`. El resto son ajustes de color y tamaño |
| `arrowprops=dict(color="white", arrowstyle="->", lw=1.5)` | Cómo es la flecha. `dict(a=1)` es otra forma de escribir el diccionario `{"a": 1}`; `lw` es el grosor de la línea |
| El último `plt.annotate` | El letrero de la palma, en un sitio fijo |
| `plt.show()` | Enseña la hoja |
'''
PRUEBA["presentar_mano"] = [code('''presentar_mano()'''), md('''
Las flechas de los dedos no están puestas a ojo sobre la foto: el programa **ha encontrado** cada yema con la cámara y ha dibujado la flecha hasta allí. (La de la palma sí va en un sitio fijo.)

### ✏ Tu turno §n

Mira los letreros de abajo: **«corazón» y «anular» se pisan**. No es a propósito. Es un defecto de verdad del taller, y en P0.1 lo verás igual. Ya sabes bastante para arreglarlo tú.

En la función de arriba, `sitio_del_letrero` dice cuánto se aparta cada letrero de su yema: primero las columnas, después las filas. Las columnas crecen hacia la derecha y las filas, hacia **abajo**. Así, `(-10, 75)` es «10 a la izquierda y 75 más abajo».

1. Cambia los números de uno de los dos dedos.
2. Ejecuta esa celda, para que Python guarde la receta nueva.
3. Vuelve a ejecutar `presentar_mano()`.

Aquí no hay corrector: lo juzgan tus ojos.

<details>
<summary>Pista</summary>

Al letrero del corazón le sobra sitio a su izquierda. ¿Qué número lo aparta más hacia ese lado?

</details>
<details>
<summary>Solución</summary>

```python
"corazon": (-60, 75)
```

Hay muchas soluciones buenas. También vale subir el del anular, con `"anular": (-30, 55)`. Si no ves ningún cambio, casi seguro que te has saltado el paso 2: **escribir no es ejecutar** (apartado §celda).

</details>
''')]

EXPLICA["mover"] = '''
### `mover`: la orden que más vas a usar

| Línea | Qué hace |
|---|---|
| `dedo = dedo.lower().strip().replace(...)...` | Limpia lo que escribiste: minúsculas, sin espacios y sin tildes (apartado §textos) |
| `if dedo not in MOTORES:` | Si no es uno de los cuatro dedos… |
| `print(...)` y `return` | …avisa y se para. La mano no se mueve |
| `if angulo < 0 or angulo > TOPES[dedo]:` | Si el ángulo se sale del rango permitido… |
| `print(...)` y `return` | …avisa y se para |
| `mujoco.mj_resetData(modelo, datos)` | Postura inicial |
| `fotos = dejar_pasar(0.4)` | 0,4 segundos quieta |
| `ordenar(dedo, angulo)` | La orden |
| `fotos = fotos + dejar_pasar(2)` | Dos segundos de vídeo mientras obedece |
| `mediapy.show_video(fotos, fps=25)` | El vídeo |
| Dos `print` | Lo que pediste y lo que mide el sensor. Los espacios dentro de los textos sirven para que los números queden alineados |
| `punto = buscar_yema(fotos[-1], dedo)` | Busca la yema en la **última** foto del vídeo |
| `if punto:` … `else:` | Si la ve, dice dónde; si no, dice que algo la tapa |

Fíjate en la forma: **primero comprueba, después actúa y al final informa**. Los dos `return` del principio son la puerta: si algo no vale, no se pasa de ahí. Es la forma de casi todas las funciones que mandan algo a un robot.
'''
PRUEBA["mover"] = [code('''mover(" Pulgar", 40)'''), md('''
Ha entendido `" Pulgar"`, con su espacio y su mayúscula. Ahora, la puerta: dos órdenes que no valen. **¿Con qué línea se parará cada una?**
'''), code('''mover("meñique", 40)
mover("indice", 120)'''), md('''
Ni vídeo ni movimiento: cada una ha salido por su `return`.
''')]

EXPLICA["mirar_de_cerca"] = '''
### `mirar_de_cerca`

| Línea | Qué hace |
|---|---|
| Las tres primeras | Postura inicial, un segundo y la foto |
| `c, f = buscar_yema(imagen, "indice")` | El centro de la yema roja |
| `filas_rojas = np.nonzero(es_del_color(imagen, "indice")[:, c])[0]` | De la máscara del rojo, solo la columna `c`, la vertical que pasa por el centro de la yema; y de ella, en qué filas hay rojo. Como una columna tiene una sola dirección, `np.nonzero` da una sola tabla, que se saca con `[0]` |
| `borde = [c, int(filas_rojas.max())]` | La fila roja más baja: el borde de abajo de la yema. Ahí la lupa enseña a la vez píxeles rojos, píxeles del suelo y los de en medio |
| `mediapy.show_images([...], titles=[...], width=360)` | Dos imágenes en fila, con sus títulos: la foto con la cruz y la lupa |
| El `print` | El tamaño de la foto: `imagen.shape[1]` es el ancho (columnas) y `imagen.shape[0]`, el alto (filas) |
'''
PRUEBA["mirar_de_cerca"] = [code('''mirar_de_cerca()''')]

EXPLICA["donde_ve_cada_yema"] = '''
### `donde_ve_cada_yema`

Ya sabes leerla entera: postura inicial, foto, la foto con las cuatro cruces y, con un bucle, una línea por dedo. La f-string `f"{NOMBRES_BONITOS[dedo]:>8}: columna {punto[0]:3d}, fila {punto[1]:3d}"` usa los formatos del apartado §textos: `:>8` pega el nombre a la derecha en 8 huecos y `:3d` reserva 3 para cada número. Así sale una tabla alineada.
'''
PRUEBA["donde_ve_cada_yema"] = [code('''donde_ve_cada_yema()''')]

EXPLICA["tres_formas"] = '''
### `tres_formas`: orden, sensor y cámara

| Línea | Qué hace |
|---|---|
| `fotos = []` y `titulos = []` | Dos listas vacías |
| El primer `print` | La cabecera de la tabla |
| `for angulo in angulos:` | Para cada ángulo de la lista que le pases… |
| `mj_resetData`, `ordenar("indice", angulo)` y `mj_step(..., nstep=1000)` | …postura inicial, la orden y dos segundos para llegar… |
| `imagen = foto()` y `punto = buscar_yema(...)` | …la foto y dónde ve la yema… |
| `print(f"{angulo:6d} ... {con_coma(angulo_real('indice')):>6} ...")` | …una fila de la tabla con las tres formas de saber dónde está el dedo. Dentro de la f-string, `'indice'` va con comillas simples, porque las dobles ya abren y cierran el texto |
| `fotos.append(marcar(imagen, ["indice"]))` | Guarda la foto con la cruz… |
| `titulos.append("orden " + str(angulo) + " grados")` | …y su título |
| `mediapy.show_images(fotos, titles=titulos, columns=4, width=240)` | Todas las fotos en una rejilla de 4 columnas |
'''
PRUEBA["tres_formas"] = [code('''tres_formas([0, 30, 60, 90])'''), md('''
Cada fila es un experimento completo: ordenar, esperar, sentir y ver. Cuanto más dobla el dedo, más **sube** la yema en la foto y más pequeña es su fila. Son los mismos números, 284, 205, 115 y 61, que llevas usando desde el apartado §listas.
''')]

EXPLICA["seguir_con_la_camara"] = '''
### `seguir_con_la_camara`: dos gráficas a la vez

| Línea | Qué hace |
|---|---|
| `mj_resetData` y `ordenar("indice", 60)` | Postura inicial y la orden de 60 grados |
| `tiempos, angulos, filas = [], [], []` | Tres listas vacías a la vez (apartado §repartir) |
| `for n in range(125):` | 125 vueltas… |
| `mujoco.mj_step(modelo, datos, nstep=4)` | …de 4 pasos cada una: 500 pasos, un segundo |
| `tiempos.append((n + 1) * 4 * 0.002)` | El momento de cada medida, en segundos |
| `angulos.append(angulo_real("indice"))` | Lo que mide el sensor |
| `filas.append(buscar_yema(foto(), "indice")[1])` | Saca una foto, busca la yema y se queda con su fila, la posición `[1]` |
| `figura, (arriba, abajo) = plt.subplots(2, 1, figsize=(7, 6), sharex=True)` | Una hoja con dos cuadros, uno encima de otro, que comparten el eje del tiempo (apartado §graficas) |
| `arriba.plot(...)`, `arriba.axhline(60, ...)`, `arriba.set_ylabel(...)`, `arriba.set_title(...)` | El cuadro de arriba: el sensor, la línea de la orden, el rótulo y el título |
| Las líneas de `abajo` | El cuadro de abajo: la fila donde la ve la cámara |
| `plt.tight_layout()` | Coloca los cuadros para que no se pisen los rótulos |
| `plt.show()` | Enseña la hoja |
| Los dos `print` | `max(angulos)`: hasta dónde se pasó el dedo; `angulos[-1]`: dónde se quedó; `min(filas)`: la fila más alta que alcanzó la yema (en la foto, más arriba es una fila más pequeña); `filas[-1]`: la última |
'''
PRUEBA["seguir_con_la_camara"] = [code('''seguir_con_la_camara()'''), md('''
Cuéntalo con palabras, como en el apartado §graficas: el dedo sale disparado, **se pasa** de los 60 grados, rebota y se asienta. La cámara ve la misma historia al revés, porque subir en la foto es bajar de fila. **Dos sentidos distintos cuentan lo mismo**: esa es la idea con la que la mano aprenderá sobre sí misma.
''')]

EXPLICA["final"] = '''
### La última línea del taller

`modelo.nu` es el número de motores del modelo, 16. Si lees esta frase es que todas las líneas anteriores han ido bien: por eso va la última.

**Ya has ejecutado y entendido el taller completo de P0.1**, las mismas líneas que en la celda «Preparar el taller». Vuelve un momento al principio de esta parte y mira el mapa otra vez: ahora cada nombre te dice algo.
'''


# Lo que se dice antes del código. En las funciones, qué entra y qué sale: el paso 2 de cómo se lee un código largo
ANTES = {
    "A": "Tres líneas que empiezan por `!`: son órdenes para la terminal, no Python. Instalan dos bibliotecas y descargan la mano. La primera vez tardan un poco, y al terminar no enseñan nada: es lo normal. Si más abajo, en el bloque C, sale `Error opening file`, la descarga se quedó a medias: vuelve a ejecutar esta celda.",
    "B": "Todo son `import`, menos una línea. Tampoco enseña nada: solo deja las bibliotecas abiertas.",
    "C": "Aquí nace la mano. Antes de leer la tabla de debajo, busca en el código los dos diccionarios y el bucle.",
    "D": "La mano ya existe, pero nadie la mira. Para sacar una foto hacen falta dos objetos: el que **dibuja** y el que dice **desde dónde** se mira.",
    "E": "Con la mano y el ojo en su sitio, faltan las órdenes. Antes, tres cajas con los datos que van a compartir.",
    "G": "Este bloque no está en el taller de C0.1: son las órdenes de la práctica. Todas combinan los ladrillos anteriores. Empieza con un diccionario.",
    "final": "Una sola línea, que ya sabes leer:",
}
ENTRA_Y_SALE = {
    "con_coma": ("un número y, si quieres, cuántos decimales", "un texto, con coma"),
    "foto": ("nada", "una foto, es decir, una tabla de números"),
    "angulo_real": ("el nombre de un dedo", "su ángulo, en grados"),
    "ordenar": ("un dedo y un ángulo en grados", "nada. Deja la orden escrita dentro de `datos`"),
    "dejar_pasar": ("cuántos segundos", "la lista de fotos de ese rato"),
    "es_del_color": ("una foto y un dedo", "una máscara, con `True` en los píxeles de su yema"),
    "buscar_yema": ("una foto y un dedo", "`[columna, fila]`, o `None` si no la ve"),
    "marcar": ("una foto y una lista de dedos", "otra foto, con las cruces puestas"),
    "lupa": ("una foto, un punto y, si quieres, el tamaño del recorte y el aumento", "el recorte ampliado"),
    "saludar": ("nada", "nada. Enseña un vídeo"),
    "presentar_mano": ("nada", "nada. Enseña una foto con letreros"),
    "mover": ("un dedo y un ángulo en grados", "nada. Enseña un vídeo y escribe cómo ha ido"),
    "mirar_de_cerca": ("nada", "nada. Enseña dos imágenes"),
    "donde_ve_cada_yema": ("nada", "nada. Enseña una foto y escribe una línea por dedo"),
    "tres_formas": ("una lista de ángulos", "nada. Escribe una tabla y enseña las fotos"),
    "seguir_con_la_camara": ("nada", "nada. Dibuja dos gráficas"),
}


def presentar(clave, trozo):
    """Lo que va entre el título y el código. En las funciones comprueba que cuadre con el código."""
    if clave not in ENTRA_Y_SALE:
        return ANTES[clave]
    entra, sale = ENTRA_Y_SALE[clave]
    funcion = ast.parse(trozo).body[0]
    entrega = any(isinstance(n, ast.Return) and n.value is not None for n in ast.walk(funcion))
    if (entra == "nada") == bool(funcion.args.args) or sale.startswith("nada") == entrega:
        raise SystemExit(f"«Entra» o «Sale» de {clave} no cuadra con su código")
    return f"**Entra:** {entra}. **Sale:** {sale}."


if '"corazon": (-10, 75), "anular": (-30, 85)' not in CODIGO:
    raise SystemExit("El taller ya no pisa los letreros de presentar_mano: quita ese ejercicio de PRUEBA")


def montar():
    """La parte 3 entera, en orden, comprobando que no sobre ni falte ninguna explicación."""
    celdas, usados, pendiente = list(INTRO), set(), ""
    for clave, trozo in trozos_del_taller():
        if clave not in EXPLICA:
            raise SystemExit(f"Falta la explicación del trozo {clave}")
        usados.add(clave)
        if all(l.startswith("#") or not l.strip() for l in trozo.splitlines()):
            # Un bloque que empieza directamente con funciones: su comentario va con la primera
            celdas.append(md(EXPLICA[clave]))
            pendiente = trozo + "\n"
            continue
        titulo, resto = EXPLICA[clave].strip("\n").split("\n", 1)
        celdas.append(md(f"{titulo}\n\n{presentar(clave, trozo)}"))
        celdas.append(code(pendiente + trozo))
        celdas.append(md(resto))
        celdas.extend(PRUEBA.get(clave, []))
        pendiente = ""
    if (set(EXPLICA) | set(PRUEBA)) - usados:
        raise SystemExit(f"Explicaciones sin trozo: {(set(EXPLICA) | set(PRUEBA)) - usados}")

    # El taller de Py0.1 tiene que ser, letra por letra, el de P0.1
    codigo = "\n".join("".join(c["source"]) for c in celdas if c["cell_type"] == "code")
    faltan = [l for l in CODIGO.splitlines() if l.strip() and l not in codigo.splitlines()]
    if faltan:
        raise SystemExit(f"Líneas del taller que no están en la parte 3: {faltan}")
    return celdas


CELDAS = montar()
