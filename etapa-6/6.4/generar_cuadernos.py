"""Genera los cuadernos P6.4 y C6.4. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-6/6.4/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-6/6.4/generar_cuadernos.py --entregar P6.4      solo uno
    python etapa-6/6.4/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p64.py y c64.py; las piezas comunes, en etapa-6/comun6.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6)), str(AQUI)]
from c64 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p64 import P  # noqa: E402

terminar([(AQUI, "P6.4_sopesar.ipynb", P, "HITO 6.4 SUPERADO"),
          (AQUI, "C6.4_una_red_que_se_acuerda.ipynb", C, "")], sys.argv)
