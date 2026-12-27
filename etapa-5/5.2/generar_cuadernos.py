"""Genera los cuadernos P5.2 y C5.2. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-5/5.2/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-5/5.2/generar_cuadernos.py --entregar P5.2      solo uno
    python etapa-5/5.2/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p52.py y c52.py; las piezas comunes, en etapa-5/comun5.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5)), str(AQUI)]
from c52 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p52 import P  # noqa: E402

terminar([(AQUI, "P5.2_el_mando.ipynb", P, "HITO 5.2 SUPERADO"),
          (AQUI, "C5.2_explorar.ipynb", C, "")], sys.argv)
