"""Genera los cuadernos P4.5 y C4.5. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-4/4.5/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-4/4.5/generar_cuadernos.py --entregar P4.5      solo uno
    python etapa-4/4.5/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p45.py y c45.py; las piezas comunes, en etapa-4/comun4.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4)), str(AQUI)]
from c45 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p45 import P  # noqa: E402

terminar([(AQUI, "P4.5_un_newton.ipynb", P, "HITO 4.5 SUPERADO"),
          (AQUI, "C4.5_blando_o_duro.ipynb", C, "")], sys.argv)
