"""Genera los cuadernos P10.1 y C10.1. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-10/10.1/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-10/10.1/generar_cuadernos.py --entregar P10.1     solo uno
    python etapa-10/10.1/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p101.py y c101.py; las piezas comunes, en etapa-10/comun10.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in range(1, 11)), str(AQUI)]
from c101 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p101 import P  # noqa: E402

terminar([(AQUI, "P10.1_mira_como_lo_hago.ipynb", P, "HITO 10.1 SUPERADO"),
          (AQUI, "C10.1_tu_mano_no_es_la_suya.ipynb", C, "")], sys.argv)
