"""Piezas comunes de los cuadernos Py: celdas, ejercicios, cámara lenta y el código del taller de P0.1."""
import sys
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
ETAPA = CARPETA.parent
sys.path.insert(0, str(ETAPA.parent / "herramientas"))
import cuaderno  # noqa: E402
from cuaderno import TALLER, code, md  # noqa: E402, F401

# Las órdenes de P0.1 se toman de su programa, para que sean exactamente las mismas
RUTA_01 = ETAPA / "0.1" / "generar_cuadernos.py"
FUENTE_01 = RUTA_01.read_text(encoding="utf-8")
_g = {"__file__": str(RUTA_01)}
exec(FUENTE_01.split("# ============================================================ P0.1")[0], _g)
P_EXTRA = _g["P_EXTRA"]

AYUDANTES = (CARPETA / "ayudantes.py").read_text(encoding="utf-8")
COMPRUEBA = AYUDANTES.split("El corrector de los ejercicios ---\n")[1].split("\n\n# --- Ayudante 2")[0]


def lento(codigo):
    """Una celda que se ejecuta a cámara lenta."""
    return code("%%camara_lenta\n" + codigo.strip("\n"))


def turno(*datos, **opciones):
    """El ejercicio de siempre. La solución se marca para juntarla con el texto que la sigue."""
    enunciado, celda, solucion = cuaderno.turno(*datos, **opciones)
    return [enunciado, celda, dict(solucion, _solucion=True)]
