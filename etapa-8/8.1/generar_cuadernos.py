"""Genera los cuadernos P8.1 y C8.1. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-8/8.1/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-8/8.1/generar_cuadernos.py --entregar P8.1      solo uno
    python etapa-8/8.1/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p81.py y c81.py; las piezas comunes, en etapa-8/comun8.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6, 7, 8)), str(AQUI)]
from c81 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p81 import P  # noqa: E402

terminar([(AQUI, "P8.1_hasta_donde_llego.ipynb", P, "HITO 8.1 SUPERADO"),
          (AQUI, "C8.1_dos_barras_y_un_codo.ipynb", C, "")], sys.argv)
