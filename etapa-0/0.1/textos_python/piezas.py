"""Piezas comunes para escribir Py0.1: celdas, ejercicios y el código del taller de P0.1."""
import ast
import sys
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
FUENTE_01 = (CARPETA.parent / "generar_cuadernos.py").read_text(encoding="utf-8")

# El taller se toma de generar_cuadernos.py, para que sea exactamente el mismo que el de P0.1
g = {"sys": sys}
exec(FUENTE_01.split("# ============================================================ P0.1")[0].replace("OUT = sys.argv[1]", "OUT = None"), g)
TALLER, P_EXTRA, md, code, save = g["TALLER"], g["P_EXTRA"], g["md"], g["code"], g["save"]

AYUDANTES = (CARPETA / "ayudantes.py").read_text(encoding="utf-8")
COMPRUEBA = AYUDANTES.split("El corrector de los ejercicios ---\n")[1].split("\n\n# --- Ayudante 2")[0]


def lento(codigo):
    """Una celda que se ejecuta a cámara lenta."""
    return code("%%camara_lenta\n" + codigo.strip("\n"))


def resolver(codigo, solucion):
    """El código de un ejercicio con la respuesta puesta, y en qué líneas está. La solución es una lista (una
    respuesta por cada línea con '...') o un diccionario {línea equivocada: línea corregida}."""
    lineas, puestas = [], []
    quedan = list(solucion) if isinstance(solucion, list) else None
    for linea in codigo.strip("\n").splitlines():
        nueva = linea
        if quedan is None:
            nueva = solucion.get(linea, linea)
        elif "..." in linea:
            nueva = quedan.pop(0)
        if nueva != linea:
            puestas += range(len(lineas) + 1, len(lineas) + 1 + len(nueva.splitlines()))
        lineas += nueva.splitlines() or [""]
    if quedan:
        raise SystemExit(f"Sobran respuestas en el ejercicio:\n{codigo}")
    return "\n".join(lineas), puestas


def solo_lo_tocado(resuelto, puestas):
    """Las instrucciones donde están las respuestas, enteras: con su def, su for o su arroba, para poder copiarlas."""
    lineas = resuelto.splitlines()
    primera = lambda n: min([n.lineno] + [d.lineno for d in getattr(n, "decorator_list", [])])
    tocadas = [n for n in ast.parse(resuelto).body if any(n.lineno <= p <= n.end_lineno for p in puestas)]
    return "\n".join("\n".join(lineas[primera(n) - 1:n.end_lineno]) for n in tocadas)


def turno(enunciado, codigo, solucion, pista="", porque="", falla=False):
    """Un ejercicio corto: enunciado, celda con hueco, y pista y solución escondidas.
    '§n' se cambia por el número del ejercicio al montar el cuaderno. Con falla=True, la celda sin
    resolver da un error a propósito."""
    codigo = "# Tu turno §n\n" + codigo.strip("\n")
    resuelto, puestas = resolver(codigo, solucion)
    vista = solo_lo_tocado(resuelto, puestas)
    detras = ""
    if pista:
        detras += f"<details>\n<summary>Pista</summary>\n\n{pista}\n\n</details>\n\n"
    detras += f"<details>\n<summary>Solución</summary>\n\n```python\n{vista}\n```\n\n{porque}\n\n</details>"
    celda = code(codigo, falla=falla)
    celda["_resuelto"] = resuelto
    return [md(f"### ✏ Tu turno §n\n\n{enunciado}"), celda, dict(md(detras), _solucion=True)]
