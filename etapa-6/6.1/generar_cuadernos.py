"""Genera los cuadernos P6.1 y C6.1. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-6/6.1/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-6/6.1/generar_cuadernos.py --entregar P6.1      solo uno
    python etapa-6/6.1/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p61.py y c61.py; las piezas comunes, en etapa-6/comun6.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6)), str(AQUI)]
from c61 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p61 import P  # noqa: E402

terminar([(AQUI, "P6.1_boca_abajo.ipynb", P, "HITO 6.1 SUPERADO"),
          (AQUI, "C6.1_que_no_se_caiga_y_que_no_gire.ipynb", C, "")], sys.argv)
