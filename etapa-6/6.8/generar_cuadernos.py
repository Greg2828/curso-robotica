"""Genera los cuadernos P6.8 y C6.8. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-6/6.8/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-6/6.8/generar_cuadernos.py --entregar P6.8      solo uno
    python etapa-6/6.8/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p68.py y c68.py; las piezas comunes, en etapa-6/comun6.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6)), str(AQUI)]
from c68 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p68 import P  # noqa: E402

terminar([(AQUI, "P6.8_taparle_un_sentido.ipynb", P, "HITO 6.8 SUPERADO"),
          (AQUI, "C6.8_lo_que_una_lesion_no_dice.ipynb", C, "")], sys.argv)
