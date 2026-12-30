"""Genera los cuadernos P10.3 y C10.3. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-10/10.3/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-10/10.3/generar_cuadernos.py --entregar P10.3     solo uno
    python etapa-10/10.3/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p103.py y c103.py; las piezas comunes, en etapa-10/comun10.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in range(1, 11)), str(AQUI)]
from c103 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p103 import P  # noqa: E402

terminar([(AQUI, "P10.3_pregunta_cuando_te_pierdas.ipynb", P, "HITO 10.3 SUPERADO"),
          (AQUI, "C10.3_aprender_a_volver.ipynb", C, "")], sys.argv)
