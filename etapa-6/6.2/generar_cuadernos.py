"""Genera los cuadernos P6.2 y C6.2. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-6/6.2/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-6/6.2/generar_cuadernos.py --entregar P6.2      solo uno
    python etapa-6/6.2/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p62.py y c62.py; las piezas comunes, en etapa-6/comun6.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6)), str(AQUI)]
from c62 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p62 import P  # noqa: E402

terminar([(AQUI, "P6.2_cual_se_cae_antes.ipynb", P, "HITO 6.2 SUPERADO"),
          (AQUI, "C6.2_la_regla_de_los_dos_dedos.ipynb", C, "")], sys.argv)
