"""Genera los cuadernos P1.1 y C1.1. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-1/1.1/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-1/1.1/generar_cuadernos.py --entregar P1.1      solo uno
    python etapa-1/1.1/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p11.py y c11.py; las piezas comunes de la etapa, en etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path[:0] = [str(AQUI.parents[1] / "herramientas"), str(AQUI.parent)]
from c11 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p11 import P  # noqa: E402

terminar([(AQUI, "P1.1_un_mundo_y_un_cubo_que_cae.ipynb", P, "HITO 1.1 SUPERADO"),
          (AQUI, "C1.1_velocidad_y_derivada.ipynb", C, "")], sys.argv)
