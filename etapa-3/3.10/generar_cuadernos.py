"""Genera los cuadernos P3.10 y C3.10. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-3/3.10/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-3/3.10/generar_cuadernos.py --entregar P3.10      solo uno
    python etapa-3/3.10/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p310.py y c310.py; las piezas comunes, en etapa-3/comun3.py, etapa-2/comun2.py y etapa-1/comun.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), str(CURSO / "etapa-1"), str(CURSO / "etapa-2"), str(AQUI.parent), str(AQUI)]
from c310 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p310 import P  # noqa: E402

terminar([(AQUI, "P3.10_abrir_la_cabeza.ipynb", P, "HITO 3.10 SUPERADO"),
          (AQUI, "C3.10_lo_que_sabe_sin_que_se_lo_digan.ipynb", C, "")], sys.argv)
