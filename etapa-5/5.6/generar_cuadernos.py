"""Genera los cuadernos P5.6 y C5.6. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-5/5.6/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-5/5.6/generar_cuadernos.py --entregar P5.6      solo uno
    python etapa-5/5.6/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p56.py y c56.py; las piezas comunes, en etapa-5/comun5.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5)), str(AQUI)]
from c56 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p56 import P  # noqa: E402

terminar([(AQUI, "P5.6_la_que_hace_y_la_que_opina.ipynb", P, "HITO 5.6 SUPERADO"),
          (AQUI, "C5.6_fiarse_de_una_opinion.ipynb", C, "")], sys.argv)
