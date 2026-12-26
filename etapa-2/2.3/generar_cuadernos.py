"""Genera los cuadernos P2.3 y C2.3. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-2/2.3/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-2/2.3/generar_cuadernos.py --entregar P2.3      solo uno
    python etapa-2/2.3/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p23.py y c23.py; las piezas comunes, en etapa-2/comun2.py y etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), str(CURSO / "etapa-1"), str(AQUI.parent), str(AQUI)]
from c23 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p23 import P  # noqa: E402

terminar([(AQUI, "P2.3_motores_de_verdad.ipynb", P, "HITO 2.3 SUPERADO"),
          (AQUI, "C2.3_dentro_de_un_motor.ipynb", C, "")], sys.argv)
