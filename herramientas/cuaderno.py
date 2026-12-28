"""Piezas comunes a todos los cuadernos: el taller, las celdas, los ejercicios con corrector y la comprobación.

Lo usan los programas generar_*.py de cada tema. Si cambias aquí el taller, regenera todos los cuadernos."""
import re
import json
import os
import shutil
import sys
import tempfile
import textwrap
from pathlib import Path

CURSO = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ El taller, bloques A a F
TALLER = '''#@title 1. Preparar el taller  { display-mode: "form" }
# --- A. Traer las herramientas ---
import sys
!{sys.executable} -m pip install -q --disable-pip-version-check mujoco==4.2.0 mediapy==1.2.7
!test -d menagerie || git clone -q --filter=blob:none --sparse https://github.com/google-deepmind/mujoco_menagerie menagerie 2>/dev/null
!cd menagerie && git sparse-checkout set leap_hand 2>/dev/null && git checkout -q 0b8773ab17a2472e819ac366cd9f73d4df352435 2>/dev/null

# --- B. Abrir las herramientas ---
import os
os.environ["MUJOCO_GL"] = "egl"
import time
import mujoco
import mediapy
import numpy as np
import matplotlib.pyplot as plt

# --- C. Construir la mano y pegar una pegatina de color en cada yema ---
modelo = mujoco.MjModel.from_xml_path("menagerie/leap_hand/scene_right.xml")
datos = mujoco.MjData(modelo)
modelo.mat("black").rgba = [0.45, 0.50, 0.58, 1]
COLORES = {"indice": [1.0, 0.05, 0.05], "corazon": [0.05, 0.9, 0.05],
           "anular": [0.9, 0.05, 0.9], "pulgar": [1.0, 0.85, 0.0]}
YEMAS = {"indice": "if_tip", "corazon": "mf_tip", "anular": "rf_tip", "pulgar": "th_tip"}
for dedo in YEMAS:
    modelo.geom(YEMAS[dedo]).matid = -1
    modelo.geom(YEMAS[dedo]).rgba = COLORES[dedo] + [1]

# --- D. Colocar el ojo de la mano: la cámara ---
fotografo = mujoco.Renderer(modelo, height=360, width=480)
fotografo.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
fotografo.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False
camara = mujoco.MjvCamera()
camara.lookat = [-0.03, -0.03, 0.12]
camara.distance = 0.42
camara.azimuth = 160
camara.elevation = -35

# --- E. Poner nombre a los motores ---
MOTORES = {"indice": "if_mcp", "corazon": "mf_mcp", "anular": "rf_mcp", "pulgar": "th_mcp"}
TOPES = {"indice": 90, "corazon": 90, "anular": 90, "pulgar": 75}
PASOS_POR_FOTO = 20

def con_coma(numero, decimales=1):
    texto = f"{numero:.{decimales}f}"
    if float(texto) == 0:
        texto = f"{0:.{decimales}f}"
    return texto.replace(".", ",")

def foto():
    fotografo.update_scene(datos, camara)
    return fotografo.render()

def angulo_real(dedo):
    return float(np.degrees(datos.joint(MOTORES[dedo]).qpos[0]))

def ordenar(dedo, angulo):
    datos.actuator(MOTORES[dedo] + "_act").ctrl[0] = np.radians(angulo)

def dejar_pasar(segundos):
    fotos = []
    for _ in range(round(segundos * 25)):
        mujoco.mj_step(modelo, datos, nstep=PASOS_POR_FOTO)
        fotos.append(foto())
    return fotos

# --- F. Lo que ve el ojo: buscar cada yema por su color ---
def es_del_color(imagen, dedo):
    rojo = imagen[:, :, 0].astype(int)
    verde = imagen[:, :, 1].astype(int)
    azul = imagen[:, :, 2].astype(int)
    if dedo == "indice":
        return (rojo > 100) & (verde * 3 < rojo) & (azul * 3 < rojo)
    if dedo == "corazon":
        return (verde > 100) & (rojo * 2 < verde) & (azul * 2 < verde)
    if dedo == "anular":
        return (rojo > 100) & (azul * 3 > rojo * 2) & (verde * 3 < rojo)
    return (rojo > 100) & (verde * 3 > rojo * 2) & (azul * 3 < rojo)

def buscar_yema(imagen, dedo):
    filas, columnas = np.nonzero(es_del_color(imagen, dedo))
    if len(filas) < 5:
        return None
    return [round(float(columnas.mean())), round(float(filas.mean()))]

def marcar(imagen, dedos):
    copia = imagen.copy()
    for dedo in dedos:
        punto = buscar_yema(imagen, dedo)
        if punto:
            c, f = punto
            copia[max(f - 1, 0):f + 2, max(c - 14, 0):c + 15] = 255
            copia[max(f - 14, 0):f + 15, max(c - 1, 0):c + 2] = 255
    return copia

def lupa(imagen, punto, lado=8, aumento=20):
    c, f = punto
    trozo = imagen[f - lado:f + lado, c - lado:c + lado]
    grande = np.repeat(np.repeat(trozo, aumento, axis=0), aumento, axis=1).copy()
    grande[::aumento, :] = 30
    grande[:, ::aumento] = 30
    return grande
'''

# ------------------------------------------------------------------ Bloque G desde el tema 0.2: los 16 motores
DIECISEIS = '''
# --- G. Los 16 motores, en el orden en que los cuenta MuJoCo ---
TECNICOS = [modelo.actuator(i).name.replace("_act", "") for i in range(modelo.nu)]
NOMBRES = ["índice nudillo", "índice lado", "índice medio", "índice punta",
           "corazón nudillo", "corazón lado", "corazón medio", "corazón punta",
           "anular nudillo", "anular lado", "anular medio", "anular punta",
           "pulgar base", "pulgar giro", "pulgar nudillo", "pulgar punta"]
MINIMOS = [round(float(np.degrees(modelo.actuator_ctrlrange[i][0])), 1) for i in range(modelo.nu)]
MAXIMOS = [round(float(np.degrees(modelo.actuator_ctrlrange[i][1])), 1) for i in range(modelo.nu)]
MARGEN = 3

def revisar(postura):
    if postura is ...:
        return "Falta tu postura: cambia los tres puntos por una lista de 16 números."
    if type(postura) != list:
        return "Una postura tiene que ser una lista, escrita entre corchetes [ ]."
    if len(postura) != 16:
        return "La postura tiene " + str(len(postura)) + " números y hacen falta 16, uno por motor."
    for i in range(16):
        if type(postura[i]) not in (int, float):
            return "En la posición " + str(i) + " hay algo que no es un número: " + repr(postura[i])
        if postura[i] < MINIMOS[i] or postura[i] > MAXIMOS[i]:
            return ("En la posición " + str(i) + " (" + NOMBRES[i] + ") pides " + con_coma(postura[i]) +
                    " grados, y ese motor solo admite de " + con_coma(MINIMOS[i]) + " a " + con_coma(MAXIMOS[i]) + ".")
    return ""

def mandar(postura):
    for i in range(16):
        datos.ctrl[i] = np.radians(postura[i])

def sensores():
    return [float(np.degrees(datos.joint(TECNICOS[i]).qpos[0])) for i in range(16)]

def peor_diferencia(postura):
    medido = sensores()
    diferencias = [abs(medido[i] - postura[i]) for i in range(16)]
    peor = max(diferencias)
    return peor, diferencias.index(peor)

def llegada(postura, desde):
    mujoco.mj_resetData(modelo, datos)
    mandar(desde)
    mujoco.mj_step(modelo, datos, nstep=1000)
    mandar(postura)
    mujoco.mj_step(modelo, datos, nstep=1000)
    return peor_diferencia(postura)
'''

# ------------------------------------------------------------------ El corrector de los «Tu turno»
CORRECTOR = '''
# --- El corrector de los ejercicios ---
def comprueba(tuyo, esperado):
    numeros = type(tuyo) in (int, float) and type(esperado) in (int, float)
    if tuyo is ... or (type(tuyo) in (list, tuple) and ... in tuyo):
        print("✏ Todavía no: cambia los tres puntos por tu respuesta")
    elif tuyo == esperado or (numeros and abs(tuyo - esperado) < 0.000001):
        print("✔ ¡Bien!", tuyo)
    elif tuyo is None:
        print("✘ Sale None, es decir, nada. ¿Falta un return?")
    else:
        print("✘ Todavía no. Sale", tuyo, "y tiene que salir", esperado)
'''


# ------------------------------------------------------------------ Celdas
def md(s):
    return dict(cell_type="markdown", metadata={}, source=s.strip("\n").splitlines(True))


def code(s, form=False, falla=False):
    meta = {}
    if form:
        meta["cellView"] = "form"
    if falla:
        meta["tags"] = ["raises-exception"]
    return dict(cell_type="code", metadata=meta, execution_count=None, outputs=[], source=s.strip("\n").splitlines(True))


def resolver(codigo, solucion):
    """El código de un ejercicio con la respuesta puesta. La solución es una lista (una respuesta por
    cada línea con '...', sin contar las que preguntan «is ...» o «is not ...») o un diccionario
    {línea equivocada: línea corregida}."""
    lineas, quedan = [], list(solucion) if isinstance(solucion, list) else None
    for linea in codigo.strip("\n").splitlines():
        if quedan is None:
            lineas.append(solucion.get(linea, linea))
        elif "..." in linea and "is ..." not in linea and "is not ..." not in linea:
            lineas.append(quedan.pop(0))
        else:
            lineas.append(linea)
    if quedan:
        raise SystemExit(f"Sobran respuestas en el ejercicio:\n{codigo}")
    return "\n".join(lineas)


def turno(enunciado, codigo, solucion, pista="", porque="", falla=False, titulo=""):
    """Un ejercicio corto: enunciado, celda con huecos, y pista y solución escondidas.
    '§n' se cambia por el número del ejercicio al montar el cuaderno. Con falla=True, la celda sin
    resolver da un error a propósito."""
    codigo = "# Tu turno §n\n" + codigo.strip("\n")
    respuestas = solucion if isinstance(solucion, list) else list(solucion.values())
    vista = textwrap.dedent("\n".join(respuestas)).strip("\n") if len(respuestas) == 1 else "\n".join(respuestas).strip("\n")
    detras = ""
    if pista:
        detras += f"<details>\n<summary>Pista</summary>\n\n{pista}\n\n</details>\n\n"
    detras += f"<details>\n<summary>Solución</summary>\n\n```python\n{vista}\n```\n\n{porque}\n\n</details>"
    celda = code(codigo, falla=falla)
    celda["_resuelto"] = resolver(codigo, solucion)
    return [md(f"### ✏ Tu turno §n{'. ' + titulo if titulo else ''}\n\n{enunciado.strip()}"), celda, md(detras)]


def recuerda(preguntas):
    """Un repaso de memoria al empezar: [(pregunta, respuesta), ...], con las respuestas escondidas."""
    trozos = ["## ¿Te acuerdas?\n\nContesta de memoria, sin mirar atrás, y después abre la respuesta. Da igual fallar: "
              "**intentar recordar es lo que fija las cosas**, mucho más que volver a leerlas."]
    for n, (pregunta, respuesta) in enumerate(preguntas, 1):
        trozos.append(f"**{n}.** {pregunta}\n\n<details>\n<summary>Respuesta</summary>\n\n{respuesta}\n\n</details>")
    return md("\n\n".join(trozos))


def numerar(celdas):
    """Pone número a los «Tu turno» del cuaderno, en orden."""
    n = 0
    for c in celdas:
        texto = "".join(c["source"])
        if "### ✏ Tu turno §n" in texto:
            n += 1
        c["source"] = texto.replace("§n", str(n)).splitlines(True)
        if "_resuelto" in c:
            c["_resuelto"] = c["_resuelto"].replace("§n", str(n))
    return celdas


def save(carpeta, name, cells):
    limpias = [{k: v for k, v in c.items() if not k.startswith("_")} for c in cells]
    for i, c in enumerate(limpias):
        c["id"] = f"c{i:02d}"
    nb = dict(cells=limpias, metadata=dict(colab=dict(name=name, provenance=[], toc_visible=True),
                                           kernelspec=dict(name="python3", display_name="Python 3"),
                                           language_info=dict(name="python")), nbformat=4, nbformat_minor=5)
    Path(carpeta).mkdir(parents=True, exist_ok=True)
    with open(Path(carpeta) / name, "w") as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)


def con_huecos(codigo, solucion):
    """Una celda con huecos '...' que no lleva enunciado propio, como la del hito."""
    celda = code(codigo)
    celda["_resuelto"] = resolver(codigo, solucion)
    return celda


def ejecutar(celdas, resuelto):
    """Ejecuta las celdas de código, con las soluciones puestas o con los huecos, y devuelve cada una con sus salidas.
    Trabaja en una carpeta provisional, con un enlace a la mano: así no toca los archivos que haya guardado el alumno."""
    import nbformat
    from nbclient import NotebookClient

    os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]
    codigo = [c for c in celdas if c["cell_type"] == "code"]
    cuaderno = nbformat.v4.new_notebook()
    for c in codigo:
        texto = c["_resuelto"] if resuelto and "_resuelto" in c else "".join(c["source"])
        cuaderno.cells.append(nbformat.v4.new_code_cell(texto, metadata=c["metadata"]))
    with tempfile.TemporaryDirectory(prefix="curso_") as provisional:
        for robots in ("menagerie", "brazos"):           # la mano, y desde la etapa 8, el brazo
            if (CURSO / robots).is_dir():
                os.symlink(CURSO / robots, Path(provisional) / robots)
        if os.environ.get("CURSO_ALBUM"):                # para probar deprisa: una copia ya hecha del álbum de P2.5
            (Path(provisional) / "datos").mkdir()
            shutil.copy(os.environ["CURSO_ALBUM"], Path(provisional) / "datos" / "balbuceo.npz")
        NotebookClient(cuaderno, timeout=1500, kernel_name="python3", allow_errors=True,
                       resources={"metadata": {"path": provisional}}).execute()
    return list(zip(codigo, cuaderno.cells))


def errores_de(hecha):
    return [f"{o.ename}: {o.evalue}" for o in hecha.outputs if o.output_type == "error"]


def probar(nombre, celdas, exige=""):
    """Con las soluciones puestas: todos los ejercicios tienen que dar bien, ninguna celda puede fallar sin
    querer, y 'exige' (el hito) tiene que aparecer. Deja en cada celda sus resultados, menos en la primera
    y en los ejercicios, que se entregan sin estrenar."""
    mal, cuantos, todo, hechas = 0, 0, "", ejecutar(celdas, True)
    for n, (c, hecha) in enumerate(hechas):
        salida = "".join(o.get("text", "") for o in hecha.outputs)
        todo += salida
        error = errores_de(hecha)
        if "_resuelto" in c:
            cuantos += 1
            falla = error or "✘" in salida or "✏" in salida or ("comprueba(" in hecha.source and "✔" not in salida)
        else:
            falla = error and "raises-exception" not in c["metadata"].get("tags", [])
            if n > 0 and "_estrenar" not in c:
                c["outputs"] = [dict(o) for o in hecha.outputs]
        if falla:
            mal += 1
            print("MAL:\n" + hecha.source[:1500] + "\n" + salida + "\n".join(error))
    if exige and exige not in todo:
        mal += 1
        print(f"No aparece «{exige}»")
    print(f"{nombre}: {cuantos} ejercicios con su solución, {mal} problemas" + (f"; {exige}" if exige and exige in todo else ""))
    return mal


def probar_sin_resolver(nombre, celdas):
    """Con los huecos sin rellenar, ninguna celda debe dar un error que no esté avisado."""
    mal = 0
    for c, hecha in ejecutar(celdas, False):
        if errores_de(hecha) and "raises-exception" not in c["metadata"].get("tags", []):
            mal += 1
            print("FALLA SIN RESOLVER:\n" + hecha.source[:900] + "\n" + "\n".join(errores_de(hecha)))
    print(f"{nombre}: sin resolver, {mal} errores no avisados")
    return mal


def terminar(cuadernos, argumentos):
    """Final común de los programas generar_*.py. cuadernos = [(carpeta, archivo, celdas, hito o "")].
      --entregar  [principio del nombre]   los ejecuta resueltos y, si todo va bien, los escribe con sus resultados
      --huecos    [principio del nombre]   comprueba que sin resolver tampoco dan errores
      --escribir  CARPETA                  los escribe en esa carpeta sin ejecutar nada"""
    modo, dato = (argumentos + ["", ""])[1:3]
    mal = 0
    for carpeta, nombre, celdas, hito in cuadernos:
        numerar(celdas)
        if modo == "--escribir" and dato:
            save(dato, nombre, celdas)
        elif modo in ("--entregar", "--huecos"):
            if not nombre.startswith(dato):
                continue
            Path(carpeta).mkdir(parents=True, exist_ok=True)
            corto = nombre.split("_")[0]
            if modo == "--huecos":
                mal += probar_sin_resolver(corto, celdas)
                continue
            pendientes = sorted({trozo for c in celdas for trozo in re.findall(r"@@\w+@@", c["source"] if isinstance(c["source"], str) else "".join(c["source"]))})
            if pendientes:
                print("Sin entregar:", nombre, "tiene textos por rellenar:", *pendientes)
                mal += 1
                continue
            fallos = probar(corto, celdas, hito)
            mal += fallos
            if not fallos:
                save(carpeta, nombre, celdas)
                print("Entregado:", nombre, "con", len(celdas), "celdas")
        else:
            raise SystemExit(terminar.__doc__)
    raise SystemExit(1 if mal else 0)
