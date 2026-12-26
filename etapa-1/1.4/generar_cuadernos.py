"""Genera los cuadernos P1.4 y C1.4. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-1/1.4/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-1/1.4/generar_cuadernos.py --entregar P1.4      solo uno
    python etapa-1/1.4/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p14.py y c14.py; las piezas comunes de la etapa, en etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path[:0] = [str(AQUI.parents[1] / "herramientas"), str(AQUI.parent)]
from c14 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p14 import P  # noqa: E402

terminar([(AQUI, "P1.4_un_pendulo_y_tu_dedo.ipynb", P, "HITO 1.4 SUPERADO"),
          (AQUI, "C1.4_angulos_seno_y_coseno.ipynb", C, "")], sys.argv)
