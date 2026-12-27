"""Genera los cuadernos P5.9 y C5.9. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-5/5.9/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-5/5.9/generar_cuadernos.py --entregar P5.9      solo uno
    python etapa-5/5.9/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p59.py y c59.py; las piezas comunes, en etapa-5/comun5.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5)), str(AQUI)]
from c59 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p59 import P  # noqa: E402

terminar([(AQUI, "P5.9_una_mano_curiosa.ipynb", P, "HITO 5.9 SUPERADO"),
          (AQUI, "C5.9_medir_una_sorpresa.ipynb", C, "")], sys.argv)
