"""Genera los cuadernos P3.2 y C3.2. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-3/3.2/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-3/3.2/generar_cuadernos.py --entregar P3.2      solo uno
    python etapa-3/3.2/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p32.py y c32.py; las piezas comunes, en etapa-3/comun3.py, etapa-2/comun2.py y etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), str(CURSO / "etapa-1"), str(CURSO / "etapa-2"), str(AQUI.parent), str(AQUI)]
from c32 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p32 import P  # noqa: E402

terminar([(AQUI, "P3.2_dos_mandos_y_una_recta.ipynb", P, "HITO 3.2 SUPERADO"),
          (AQUI, "C3.2_por_que_al_cuadrado.ipynb", C, "")], sys.argv)
