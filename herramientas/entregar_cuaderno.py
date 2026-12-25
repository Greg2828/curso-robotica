"""Deja un cuaderno listo para entregar: ejecutado, con los resultados guardados en todas las celdas menos la 1.
Primero ejecútalo con ejecutar_cuaderno.py; este programa copia sus resultados al cuaderno original.
Uso:  python herramientas/entregar_cuaderno.py etapa-0/0.2/P0.2_posturas_con_nombre.ipynb"""
import sys
from pathlib import Path

import nbformat

if len(sys.argv) != 2:
    sys.exit(__doc__)
ruta = Path(sys.argv[1]).resolve()
copia = ruta.with_name(ruta.stem + ".ejecutado.ipynb")
if not copia.exists() or copia.stat().st_mtime < ruta.stat().st_mtime:
    sys.exit(f"Falta una ejecución reciente: python herramientas/ejecutar_cuaderno.py {sys.argv[1]}")

original = nbformat.read(ruta, as_version=4)
ejecutado = nbformat.read(copia, as_version=4)
if len(original.cells) != len(ejecutado.cells):
    sys.exit("El cuaderno ha cambiado desde que se ejecutó: vuelve a ejecutarlo")

primera = True
for celda, hecha in zip(original.cells, ejecutado.cells):
    if celda.cell_type != "code":
        continue
    celda.outputs = [] if primera else hecha.outputs
    celda.execution_count = None
    primera = False
nbformat.write(original, ruta)
copia.unlink()
print("Entregado:", ruta.name)
