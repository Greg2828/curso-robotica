"""Genera los cuadernos P7.6 y C7.6. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-7/7.6/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-7/7.6/generar_cuadernos.py --entregar P7.6      solo uno
    python etapa-7/7.6/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p76.py y c76.py; las piezas comunes, en etapa-7/comun7.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6, 7)), str(AQUI)]
from c76 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p76 import P  # noqa: E402

terminar([(AQUI, "P7.6_donde_esta_y_como_esta_girada.ipynb", P, "HITO 7.6 SUPERADO"),
          (AQUI, "C7.6_dos_ojos_y_simetrias.ipynb", C, "")], sys.argv)
