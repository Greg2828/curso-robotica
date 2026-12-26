"""Genera los cuadernos P2.2 y C2.2. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-2/2.2/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-2/2.2/generar_cuadernos.py --entregar P2.2      solo uno
    python etapa-2/2.2/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p22.py y c22.py; las piezas comunes, en etapa-2/comun2.py y etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), str(CURSO / "etapa-1"), str(AQUI.parent), str(AQUI)]
from c22 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p22 import P  # noqa: E402

terminar([(AQUI, "P2.2_dieciseis_motores_sin_temblar.ipynb", P, "HITO 2.2 SUPERADO"),
          (AQUI, "C2.2_el_control_pd.ipynb", C, "")], sys.argv)
