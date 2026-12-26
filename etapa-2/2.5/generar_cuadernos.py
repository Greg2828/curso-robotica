"""Genera los cuadernos P2.5 y C2.5. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-2/2.5/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-2/2.5/generar_cuadernos.py --entregar P2.5      solo uno
    python etapa-2/2.5/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p25.py y c25.py; las piezas comunes, en etapa-2/comun2.py y etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), str(CURSO / "etapa-1"), str(AQUI.parent), str(AQUI)]
from c25 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p25 import P  # noqa: E402

terminar([(AQUI, "P2.5_balbuceo_motor.ipynb", P, "HITO 2.5 SUPERADO"),
          (AQUI, "C2.5_azar_y_buenos_datos.ipynb", C, "")], sys.argv)
