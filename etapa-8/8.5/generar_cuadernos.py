"""Genera los cuadernos P8.5 y C8.5. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-8/8.5/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-8/8.5/generar_cuadernos.py --entregar P8.5      solo uno
    python etapa-8/8.5/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p85.py y c85.py; las piezas comunes, en etapa-8/comun8.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5, 6, 7, 8)), str(AQUI)]
from c85 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p85 import P  # noqa: E402

terminar([(AQUI, "P8.5_el_primer_turno.ipynb", P, "HITO 8.5 SUPERADO"),
          (AQUI, "C8.5_diez_pasos_buenos.ipynb", C, "")], sys.argv)
