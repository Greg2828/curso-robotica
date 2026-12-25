"""Ejecuta un cuaderno entero y guarda el resultado en una copia, sin tocar el original.
Uso:  python herramientas/ejecutar_cuaderno.py etapa-0/0.1/P0.1_ver_moverse_la_mano.ipynb"""
import os
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

if len(sys.argv) != 2:
    sys.exit(__doc__)
ruta = Path(sys.argv[1]).resolve()
copia = ruta.with_name(ruta.stem + ".ejecutado.ipynb")

# Que el "!pip" de la celda 1 use el entorno del curso aunque no esté activado
os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]

cuaderno = nbformat.read(ruta, as_version=4)
for celda in cuaderno.cells:
    if celda.cell_type == "code":
        celda.outputs, celda.execution_count = [], None

inicio, error = time.time(), None
try:
    NotebookClient(cuaderno, timeout=3600, kernel_name="python3",
                   resources={"metadata": {"path": str(ruta.parent)}}).execute()
except CellExecutionError as fallo:
    error = fallo
nbformat.write(cuaderno, copia)

for celda in cuaderno.cells:
    for salida in celda.get("outputs", []):
        if salida.output_type == "stream":
            print(salida.text, end="")
print(f"\nCopia con los resultados: {copia.name} ({time.time() - inicio:.0f} segundos)")
if error:
    sys.exit(f"EL CUADERNO HA FALLADO\n{error}")
print("CUADERNO EJECUTADO SIN ERRORES")
