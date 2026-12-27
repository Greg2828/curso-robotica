"""Genera los cuadernos P5.5 y C5.5. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-5/5.5/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-5/5.5/generar_cuadernos.py --entregar P5.5      solo uno
    python etapa-5/5.5/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores

Los textos están en p55.py y c55.py; las piezas comunes, en etapa-5/comun5.py y en los comun*.py de las etapas anteriores."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in (1, 2, 3, 4, 5)), str(AQUI)]
from c55 import C  # noqa: E402
from cuaderno import terminar  # noqa: E402
from p55 import P  # noqa: E402

terminar([(AQUI, "P5.5_la_red_que_decide.ipynb", P, "HITO 5.5 SUPERADO"),
          (AQUI, "C5.5_cuesta_arriba_y_a_ciegas.ipynb", C, "")], sys.argv)
