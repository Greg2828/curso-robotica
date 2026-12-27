"""Genera los cuadernos P5.11 y C5.11. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-5/5.11/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-5/5.11/generar_cuadernos.py --entregar P5.11      solo uno
    python etapa-5/5.11/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p511.py y c511.py; las piezas comunes, en etapa-5/comun5.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5)), str(AQUI)]
from c511 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p511 import P  # noqa: E402

terminar([(AQUI, "P5.11_ensayar_en_la_cabeza.ipynb", P, "HITO 5.11 SUPERADO"),
          (AQUI, "C5.11_suenos_cortos.ipynb", C, "")], sys.argv)
