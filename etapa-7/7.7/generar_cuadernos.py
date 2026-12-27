"""Genera los cuadernos P7.7 y C7.7. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-7/7.7/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-7/7.7/generar_cuadernos.py --entregar P7.7      solo uno
    python etapa-7/7.7/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p77.py y c77.py; las piezas comunes, en etapa-7/comun7.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6, 7)), str(AQUI)]
from c77 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p77 import P  # noqa: E402

terminar([(AQUI, "P7.7_la_maestra_y_la_alumna.ipynb", P, "HITO 7.7 SUPERADO"),
          (AQUI, "C7.7_lo_que_un_maestro_no_ensena.ipynb", C, "")], sys.argv)
