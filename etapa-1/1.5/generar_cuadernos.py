"""Genera los cuadernos P1.5 y C1.5. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-1/1.5/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-1/1.5/generar_cuadernos.py --entregar P1.5      solo uno
    python etapa-1/1.5/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p15.py y c15.py; las piezas comunes de la etapa, en etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path[:0] = [str(AQUI.parents[1] / "herramientas"), str(AQUI.parent)]
from c15 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p15 import P  # noqa: E402

terminar([(AQUI, "P1.5_un_muelle_con_freno.ipynb", P, "HITO 1.5 SUPERADO"),
          (AQUI, "C1.5_oscilar_y_frenar.ipynb", C, "")], sys.argv)
