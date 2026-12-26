"""Genera los cuadernos de Python de la etapa 0: Py0.1 a Py0.4, Py0.5a y Py0.5b.
Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-0/generar_python.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-0/generar_python.py --entregar Py0.3     solo uno
    python etapa-0/generar_python.py --huecos             comprueba que sin resolver no dan errores no avisados

Los textos están en textos_python: los apartados en parte_1a, 1b, 2, 3 y 4; el principio de cada cuaderno
y su reparto en ratos, en libros.py; los recuadros «Para qué te servirá», en contexto.py; y los dos
ayudantes, en ayudantes.py. El código del taller se toma de P0.1, para que sea siempre el mismo.

Los apartados no llevan número, sino nombre: «## §bucles. Título» es un título y «apartado §bucles», una
referencia. Este programa los numera y, si la referencia es a otro cuaderno, añade cuál. Se para si
apunta a un apartado que no existe."""
import re
import sys

from textos_python import parte_1a, parte_1b, parte_2, parte_3, parte_4
from textos_python.contexto import CONTEXTO
from textos_python.libros import LIBROS, principio
from textos_python.piezas import ETAPA, AYUDANTES, code, md

from cuaderno import recuerda, terminar

SIN_RECUADRO = {"prueba", "examen", "chuleta", "palabras", "mapa", "ayudantes"}
TITULO = re.compile(r"^## §(\w+)\. .*$", flags=re.M)


def recuadro(clave):
    idea, usos = CONTEXTO[clave]
    lineas = [f"> **Para qué te servirá.** {idea}", ">", "> **Dónde volverá a salir:**", ">"]
    return "\n".join(lineas + [f"> - {u}" for u in usos])


def por_apartados():
    """Todas las celdas, agrupadas por el apartado al que pertenecen."""
    grupos, clave = {}, None
    for parte in (parte_1a, parte_1b, parte_2, parte_3, parte_4):
        for c in parte.CELDAS:
            encontrado = TITULO.findall("".join(c["source"])) if c["cell_type"] == "markdown" else []
            if len(encontrado) > 1:
                raise SystemExit(f"Dos apartados en la misma celda: {encontrado}")
            if encontrado:
                clave = encontrado[0]
                if clave in grupos:
                    raise SystemExit(f"Hay dos apartados llamados {clave}")
                grupos[clave] = []
            grupos[clave].append(dict(c))
    return grupos


GRUPOS = por_apartados()
DONDE = {k: (libro["nombre"], n) for libro in LIBROS for n, k in enumerate([k for r in libro["ratos"] for k in r["apartados"]] + libro["consulta"], 1)}
if set(DONDE) != set(GRUPOS):
    raise SystemExit(f"Apartados sin repartir o que no existen: {set(DONDE) ^ set(GRUPOS)}")
if set(GRUPOS) - SIN_RECUADRO != set(CONTEXTO):
    raise SystemExit(f"Recuadros y apartados no coinciden: {(set(GRUPOS) - SIN_RECUADRO) ^ set(CONTEXTO)}")


def chuleta(nombre):
    """La parte de la chuleta que toca a este cuaderno, sacada de la completa."""
    filas = [l for l in "".join(GRUPOS["chuleta"][0]["source"]).splitlines() if l.startswith("|")]
    mias = [l for l in filas[2:] if any(DONDE[k][0] == nombre for k in re.findall(r"§(\w+)", l))]
    return md("## Chuleta de este cuaderno\n\n" + "\n".join(filas[:2] + mias))


def montar(libro):
    nombre = libro["nombre"]

    def referencia(m):
        if m.group(1) not in DONDE:
            raise SystemExit(f"Referencia a un apartado que no existe: §{m.group(1)}")
        donde, n = DONDE[m.group(1)]
        return str(n) if donde == nombre else f"{n} de {donde}"

    celdas = [md(t) for t in principio(libro)]
    if libro["recuerda"]:
        celdas.append(recuerda(libro["recuerda"]))
        celdas += [md("## Los dos ayudantes\n\nPulsa ▶. Son los de siempre: `comprueba`, el corrector, y la cámara lenta, `%%camara_lenta`."), code(AYUDANTES, True)]
    for r, rato in enumerate(libro["ratos"], 1):
        if r > 1:
            celdas.append(md(f"---\n\n**Fin del rato {r - 1} de {len(libro['ratos'])}.** Buen sitio para parar. Lo que se estudia en días distintos se recuerda mejor que lo que se estudia de un tirón."))
        for clave in rato["apartados"]:
            celdas += [dict(c) for c in GRUPOS[clave]]
    if "chuleta" not in libro["consulta"]:
        celdas.append(chuleta(nombre))
    for clave in libro["consulta"]:
        celdas += [dict(c) for c in GRUPOS[clave]]
    celdas.append(md(libro["final"]))

    ejercicio = 0
    for c in celdas:
        t = "".join(c["source"])
        if "### ✏ Tu turno §n" in t:
            ejercicio += 1
        if c["cell_type"] == "markdown":
            t = TITULO.sub(lambda m: m.group(0) + ("" if m.group(1) in SIN_RECUADRO else "\n\n" + recuadro(m.group(1))), t)
        t = re.sub(r"§n\b", str(ejercicio), t)
        c["source"] = re.sub(r"§(\w+)", referencia, t).splitlines(True)
        if "_resuelto" in c:
            c["_resuelto"] = re.sub(r"§n\b", str(ejercicio), c["_resuelto"])

    # La solución de un ejercicio y el texto que la sigue van en la misma celda: así hay menos celdas
    juntas = []
    for c in celdas:
        if juntas and c["cell_type"] == "markdown" and juntas[-1].pop("_solucion", False):
            juntas[-1] = dict(c, source=juntas[-1]["source"] + ["\n", "\n"] + c["source"])
        else:
            juntas.append(c)
    return juntas


terminar([(ETAPA / libro["tema"], libro["archivo"], montar(libro), libro["exige"]) for libro in LIBROS], sys.argv)
