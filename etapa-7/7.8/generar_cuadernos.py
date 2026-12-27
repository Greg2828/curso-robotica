"""Genera los cuadernos P7.8 y C7.8. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-7/7.8/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-7/7.8/generar_cuadernos.py --entregar P7.8      solo uno
    python etapa-7/7.8/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p78.py y c78.py; las piezas comunes, en etapa-7/comun7.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6, 7)), str(AQUI)]
from c78 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p78 import P  # noqa: E402

terminar([(AQUI, "P7.8_palpar_para_saber.ipynb", P, "HITO 7.8 SUPERADO"),
          (AQUI, "C7.8_medir_la_duda.ipynb", C, "")], sys.argv)
