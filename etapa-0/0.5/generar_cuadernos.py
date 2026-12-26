"""Genera los cuadernos P0.5 y C0.5. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-0/0.5/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-0/0.5/generar_cuadernos.py --entregar P0.5      solo uno
    python etapa-0/0.5/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p05.py y c05.py. Los Py0.5a y Py0.5b los monta etapa-0/generar_python.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "herramientas"))
from c05 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p05 import P  # noqa: E402

terminar([(AQUI, "P0.5_el_retrato_de_la_mano.ipynb", P, "HITO 0.5 SUPERADO"),
          (AQUI, "C0.5_funciones_y_pendientes.ipynb", C, "")], sys.argv)
