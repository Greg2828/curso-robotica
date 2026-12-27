"""Genera los cuadernos P6.6 y C6.6. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-6/6.6/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-6/6.6/generar_cuadernos.py --entregar P6.6      solo uno
    python etapa-6/6.6/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p66.py y c66.py; las piezas comunes, en etapa-6/comun6.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6)), str(AQUI)]
from c66 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p66 import P  # noqa: E402

terminar([(AQUI, "P6.6_una_vuelta_entera.ipynb", P, "HITO 6.6 SUPERADO"),
          (AQUI, "C6.6_como_se_dice_que_esta_girado.ipynb", C, "")], sys.argv)
