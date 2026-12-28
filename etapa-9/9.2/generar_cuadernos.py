"""Genera los cuadernos P9.2 y C9.2. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-9/9.2/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-9/9.2/generar_cuadernos.py --entregar P9.2      solo uno
    python etapa-9/9.2/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p92.py y c92.py; las piezas comunes, en etapa-9/comun9.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6, 7, 8, 9)), str(AQUI)]
from c92 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p92 import P  # noqa: E402

terminar([(AQUI, "P9.2_la_bisagra_que_no_se_ve.ipynb", P, "HITO 9.2 SUPERADO"),
          (AQUI, "C9.2_la_palanca_no_regala_nada.ipynb", C, "")], sys.argv)
