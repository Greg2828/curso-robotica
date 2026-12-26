"""Genera los cuadernos P2.1 y C2.1. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-2/2.1/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-2/2.1/generar_cuadernos.py --entregar P2.1      solo uno
    python etapa-2/2.1/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p21.py y c21.py; las piezas comunes, en etapa-2/comun2.py y etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), str(CURSO / "etapa-1"), str(AQUI.parent), str(AQUI)]
from c21 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p21 import P  # noqa: E402

terminar([(AQUI, "P2.1_el_mapa_del_cuerpo.ipynb", P, "HITO 2.1 SUPERADO"),
          (AQUI, "C2.1_grados_de_libertad_y_referencias.ipynb", C, "")], sys.argv)
