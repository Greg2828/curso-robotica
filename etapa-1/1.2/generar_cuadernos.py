"""Genera los cuadernos P1.2 y C1.2. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-1/1.2/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-1/1.2/generar_cuadernos.py --entregar P1.2      solo uno
    python etapa-1/1.2/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p12.py y c12.py; las piezas comunes de la etapa, en etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path[:0] = [str(AQUI.parents[1] / "herramientas"), str(AQUI.parent)]
from c12 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p12 import P  # noqa: E402

terminar([(AQUI, "P1.2_tu_simulador_y_una_mano_que_imagina.ipynb", P, "HITO 1.2 SUPERADO"),
          (AQUI, "C1.2_la_integral.ipynb", C, "")], sys.argv)
