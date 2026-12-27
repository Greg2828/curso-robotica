"""Genera los cuadernos P5.3 y C5.3. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-5/5.3/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-5/5.3/generar_cuadernos.py --entregar P5.3      solo uno
    python etapa-5/5.3/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p53.py y c53.py; las piezas comunes, en etapa-5/comun5.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5)), str(AQUI)]
from c53 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p53 import P  # noqa: E402

terminar([(AQUI, "P5.3_el_cubo_bajo_el_cristal.ipynb", P, "HITO 5.3 SUPERADO"),
          (AQUI, "C5.3_lo_que_hace_falta_saber.ipynb", C, "")], sys.argv)
