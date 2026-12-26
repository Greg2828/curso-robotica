"""Genera los cuadernos P1.3 y C1.3. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-1/1.3/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-1/1.3/generar_cuadernos.py --entregar P1.3      solo uno
    python etapa-1/1.3/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p13.py y c13.py; las piezas comunes de la etapa, en etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path[:0] = [str(AQUI.parents[1] / "herramientas"), str(AQUI.parent)]
from c13 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p13 import P  # noqa: E402

terminar([(AQUI, "P1.3_empujar_y_pesar_con_los_ojos.ipynb", P, "HITO 1.3 SUPERADO"),
          (AQUI, "C1.3_fuerzas_y_leyes_de_newton.ipynb", C, "")], sys.argv)
