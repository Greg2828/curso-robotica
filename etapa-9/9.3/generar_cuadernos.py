"""Genera los cuadernos P9.3 y C9.3. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-9/9.3/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-9/9.3/generar_cuadernos.py --entregar P9.3      solo uno
    python etapa-9/9.3/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p93.py y c93.py; las piezas comunes, en etapa-9/comun9.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6, 7, 8, 9)), str(AQUI)]
from c93 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p93 import P  # noqa: E402

terminar([(AQUI, "P9.3_la_tapa_que_no_se_ve_girar.ipynb", P, "HITO 9.3 SUPERADO"),
          (AQUI, "C9.3_la_rampa_enrollada.ipynb", C, "")], sys.argv)
