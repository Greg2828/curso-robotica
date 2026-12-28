"""Genera los cuadernos P8.2 y C8.2. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-8/8.2/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-8/8.2/generar_cuadernos.py --entregar P8.2      solo uno
    python etapa-8/8.2/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p82.py y c82.py; las piezas comunes, en etapa-8/comun8.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6, 7, 8)), str(AQUI)]
from c82 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p82 import P  # noqa: E402

terminar([(AQUI, "P8.2_sin_latigazos.ipynb", P, "HITO 8.2 SUPERADO"),
          (AQUI, "C8.2_los_sitios_malos.ipynb", C, "")], sys.argv)
