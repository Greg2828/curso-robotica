"""Genera los cuadernos P5.10 y C5.10. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-5/5.10/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-5/5.10/generar_cuadernos.py --entregar P5.10      solo uno
    python etapa-5/5.10/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p510.py y c510.py; las piezas comunes, en etapa-5/comun5.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5)), str(AQUI)]
from c510 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p510 import P  # noqa: E402

terminar([(AQUI, "P5.10_la_mano_hace_trampas.ipynb", P, "HITO 5.10 SUPERADO"),
          (AQUI, "C5.10_premios_que_no_enganan.ipynb", C, "")], sys.argv)
