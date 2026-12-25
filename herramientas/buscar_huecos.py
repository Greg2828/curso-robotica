"""Dice qué piezas de Python usa un cuaderno que no se explican en Py0.1: posibles huecos para quien lo lea.
Cada una que salga hay que explicarla en ese cuaderno la primera vez que aparece, o añadirla a Py0.1.
Uso:  python herramientas/buscar_huecos.py etapa-0/0.4/P0.4_errores.ipynb"""
import ast
import builtins
import json
import re
import sys
from pathlib import Path

PY01 = Path(__file__).resolve().parents[1] / "etapa-0" / "0.1" / "Py0.1_python_desde_cero.ipynb"


def leer(ruta):
    """El código de un cuaderno, trozo a trozo, y todo su texto."""
    codigo, texto = [], []
    for celda in json.loads(Path(ruta).read_text(encoding="utf-8"))["cells"]:
        fuente = "".join(celda["source"])
        texto.append(fuente)
        if celda["cell_type"] == "code":
            if "Ayudante 1. El corrector" not in fuente:        # los ayudantes de Py0.1 no se explican
                codigo.append("\n".join(l for l in fuente.splitlines() if not l.startswith(("%", "!"))))
        else:
            codigo += re.findall(r"```python\n(.*?)```", fuente, flags=re.S)
    return codigo, "\n".join(texto)


def piezas(codigo):
    """Cada pieza de Python que hay en el código, con la primera línea donde sale."""
    salen, propias = {}, set()
    for trozo in codigo:
        try:
            arbol = ast.parse(trozo)
        except SyntaxError:                                    # trozos sueltos o fallos a propósito
            continue
        lineas = trozo.splitlines()
        for n in ast.walk(arbol):
            linea = lineas[n.lineno - 1].strip() if hasattr(n, "lineno") else ""
            nombres = []
            if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
                propias.add(n.name)
            if isinstance(n, (ast.stmt, ast.expr)) and not isinstance(n, (ast.Expr, ast.Name, ast.Constant)):
                nombres.append("forma " + type(n).__name__)
            if isinstance(n, ast.Attribute):
                nombres.append("." + n.attr)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and hasattr(builtins, n.func.id):
                nombres.append(n.func.id + "()")
            if isinstance(n, ast.keyword) and n.arg:
                nombres.append(n.arg + "=")
            if isinstance(n, (ast.Import, ast.ImportFrom)):
                nombres += ["import " + a.name for a in n.names]
            for nombre in nombres:
                salen.setdefault(nombre, linea)
    return {k: v for k, v in salen.items() if k.strip(".()=") not in propias}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    codigo_py, texto_py = leer(PY01)
    conocidas = piezas(codigo_py)
    for ruta in sys.argv[1:]:
        huecos = []
        for pieza, linea in piezas(leer(ruta)[0]).items():
            palabra = pieza.split(".")[-1].strip("()=").removeprefix("import ")
            explicada = pieza in conocidas or (not pieza.startswith("forma ") and re.search(rf"\b{re.escape(palabra)}\b", texto_py))
            if not explicada:
                huecos.append((pieza, linea))
        print(f"{Path(ruta).name}: {len(huecos)} piezas que no están en Py0.1")
        for pieza, linea in huecos:
            print(f"   {pieza:<28} {linea[:90]}")
