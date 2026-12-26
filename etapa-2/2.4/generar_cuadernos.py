"""Genera los cuadernos P2.4 y C2.4. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-2/2.4/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-2/2.4/generar_cuadernos.py --entregar P2.4      solo uno
    python etapa-2/2.4/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p24.py y c24.py; las piezas comunes, en etapa-2/comun2.py y etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), str(CURSO / "etapa-1"), str(AQUI.parent), str(AQUI)]
from c24 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p24 import P  # noqa: E402

terminar([(AQUI, "P2.4_un_ojo_en_la_mano.ipynb", P, "HITO 2.4 SUPERADO"),
          (AQUI, "C2.4_como_un_punto_acaba_en_un_pixel.ipynb", C, "")], sys.argv)
