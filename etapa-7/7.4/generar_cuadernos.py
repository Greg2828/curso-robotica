"""Genera los cuadernos P7.4 y C7.4. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-7/7.4/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-7/7.4/generar_cuadernos.py --entregar P7.4      solo uno
    python etapa-7/7.4/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p74.py y c74.py; las piezas comunes, en etapa-7/comun7.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6, 7)), str(AQUI)]
from c74 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p74 import P  # noqa: E402

terminar([(AQUI, "P7.4_el_vaso_de_agua.ipynb", P, "HITO 7.4 SUPERADO"),
          (AQUI, "C7.4_centro_y_oleaje.ipynb", C, "")], sys.argv)
