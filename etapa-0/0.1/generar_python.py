"""Genera el cuaderno Py0.1, Python desde cero para entender P0.1.
Uso, desde la carpeta del curso:

    python etapa-0/0.1/generar_python.py etapa-0/0.1        escribe el cuaderno
    python etapa-0/0.1/generar_python.py --comprobar        ejecuta el cuaderno entero con todos los
                                                            ejercicios resueltos y comprueba que dan bien

Los textos están en la carpeta textos_python: una parte por archivo, los recuadros «Para qué te
servirá» en contexto.py y los dos ayudantes del cuaderno en ayudantes.py. El código del taller se toma
de generar_cuadernos.py, para que sea siempre exactamente el mismo que el de P0.1.

En los textos, los apartados y los ejercicios no llevan número, sino nombre: «## §bucles. Título» es un
título y «apartado §bucles», una referencia. Este programa los numera en orden y se para si una
referencia apunta a un apartado que no existe."""
import os
import re
import sys
from pathlib import Path

from textos_python import parte_1a, parte_1b, parte_2, parte_3, parte_4
from textos_python import parte_5a, parte_5b, parte_5c, parte_5d, parte_5e
from textos_python.contexto import CONTEXTO, CUANDO, SIGUE
from textos_python.piezas import g, save

NOMBRE = "Py0.1_python_desde_cero.ipynb"
SIN_RECUADRO = {"prueba", "examen", "segunda", "examen2", "chuleta", "palabras", "mapa", "ayudantes"}
PARTES = [parte_1a.CELDAS, parte_1b.CELDAS, parte_2.CELDAS, parte_3.CELDAS, parte_4.CELDAS,
          parte_5a.CELDAS, parte_5b.CELDAS, parte_5e.SUELTAS, parte_5c.CELDAS, parte_5e.MUJOCO,
          parte_5d.CELDAS, parte_4.CONSULTA]
TITULO = re.compile(r"^## §(\w+)\. .*$", flags=re.M)


def apartados(claves):
    """«apartado 3», «apartados 3 y 5» o «apartados 3, 5 y 8»"""
    nombres = [f"§{k}" for k in claves]
    if len(nombres) == 1:
        return "apartado " + nombres[0]
    return "apartados " + ", ".join(nombres[:-1]) + " y " + nombres[-1]


def recuadro(clave):
    idea, usos = CONTEXTO[clave]
    lineas = [f"> **Para qué te servirá.** {idea}", ">", "> **Dónde volverá a salir:**", ">"]
    lineas += [f"> - {u}" for u in usos]
    if clave in CUANDO:
        primera = [k for k, nuevos in SIGUE.items() if clave in nuevos]
        lineas += [">", f"> **Cuándo leerlo:** antes {CUANDO[clave]}." + (f" **La primera vuelta:** {apartados(primera)}." if primera else "")]
    if clave in SIGUE:
        lineas += [">", f"> **Un escalón más arriba, cuando te haga falta:** {apartados(SIGUE[clave])}."]
    return "\n".join(lineas)


def construir():
    """Junta las partes, pone los recuadros, y numera los apartados y los ejercicios."""
    celdas = [dict(c) for parte in PARTES for c in parte]
    textos = ["".join(c["source"]) for c in celdas]

    claves = [k for c, t in zip(celdas, textos) if c["cell_type"] == "markdown" for k in TITULO.findall(t)]
    if len(claves) != len(set(claves)):
        raise SystemExit("Hay dos apartados con el mismo nombre")
    if set(claves) - SIN_RECUADRO != set(CONTEXTO):
        raise SystemExit(f"Recuadros y apartados no coinciden: {(set(claves) - SIN_RECUADRO) ^ set(CONTEXTO)}")
    if not set(CUANDO) <= set(claves) or not set(SIGUE) <= set(claves):
        raise SystemExit("CUANDO o SIGUE nombran apartados que no existen")
    numero = {k: n for n, k in enumerate(claves)}

    def referencia(m):
        if m.group(1) not in numero:
            raise SystemExit(f"Referencia a un apartado que no existe: §{m.group(1)}")
        return str(numero[m.group(1)])

    ejercicio = 0
    for c, t in zip(celdas, textos):
        if "### ✏ Tu turno §n" in t:
            ejercicio += 1
        if c["cell_type"] == "markdown":
            t = TITULO.sub(lambda m: m.group(0) + ("" if m.group(1) in SIN_RECUADRO else "\n\n" + recuadro(m.group(1))), t)
        t = re.sub(r"§n\b", str(ejercicio), t)
        c["source"] = re.sub(r"§(\w+)", referencia, t).splitlines(True)
        if "_resuelto" in c:
            c["_resuelto"] = re.sub(r"§n\b", str(ejercicio), c["_resuelto"])

    # La solución de un ejercicio y el texto que la sigue van en la misma celda: así hay menos celdas
    juntas = []
    for c in celdas:
        if juntas and c["cell_type"] == "markdown" and juntas[-1].pop("_solucion", False):
            juntas[-1] = dict(c, source=juntas[-1]["source"] + ["\n", "\n"] + c["source"])
        else:
            juntas.append(c)
    for c in juntas:
        c.pop("_solucion", None)
    return juntas


def comprobar(celdas):
    """Ejecuta el cuaderno con las soluciones puestas: cada ejercicio tiene que dar bien."""
    import nbformat
    from nbclient import NotebookClient

    os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]
    cuaderno = nbformat.v4.new_notebook()
    for c in celdas:
        if c["cell_type"] == "code":
            cuaderno.cells.append(nbformat.v4.new_code_cell(c.get("_resuelto", "".join(c["source"])), metadata=c["metadata"]))
    NotebookClient(cuaderno, timeout=600, kernel_name="python3",
                   resources={"metadata": {"path": str(Path(__file__).resolve().parent)}}).execute()
    mal, cuantos = 0, 0
    for c, hecha in zip([c for c in celdas if c["cell_type"] == "code"], cuaderno.cells):
        if "_resuelto" not in c:
            continue
        cuantos += 1
        salida = "".join(o.get("text", "") for o in hecha.outputs)
        error = any(o.output_type == "error" for o in hecha.outputs)
        if error or "✘" in salida or "✏" in salida or ("comprueba(" in hecha.source and "✔" not in salida):
            mal += 1
            print("MAL:\n" + hecha.source + "\n" + salida)
    print(f"{cuantos} ejercicios comprobados con su solución, {mal} mal")
    sys.exit(1 if mal else 0)


if len(sys.argv) != 2:
    sys.exit(__doc__)
celdas = construir()
if sys.argv[1] == "--comprobar":
    comprobar(celdas)
for c in celdas:
    c.pop("_resuelto", None)
g["OUT"] = sys.argv[1]
save(NOMBRE, celdas)
print("Cuaderno escrito en", sys.argv[1], "con", len(celdas), "celdas")
