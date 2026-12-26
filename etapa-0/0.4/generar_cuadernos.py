"""Genera los cuadernos P0.4 y C0.4. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-0/0.4/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-0/0.4/generar_cuadernos.py --entregar P0.4      solo uno
    python etapa-0/0.4/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p04.py y c04.py. El Py0.4 lo monta etapa-0/generar_python.py."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "herramientas"))
from c04 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p04 import P  # noqa: E402

terminar([(AQUI, "P0.4_programas_rotos_y_un_diario.ipynb", P, "HITO 0.4 SUPERADO"),
          (AQUI, "C0.4_potencias_distancias_y_porcentajes.ipynb", C, "")], sys.argv)
