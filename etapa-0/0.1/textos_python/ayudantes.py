#@title Los dos ayudantes del cuaderno (no hace falta leerla)  { display-mode: "form" }
import ast, html, io, sys
from contextlib import redirect_stdout
from IPython import get_ipython
from IPython.core.magic import register_cell_magic
from IPython.display import HTML, display

# --- Ayudante 1. El corrector de los ejercicios ---
def comprueba(tuyo, esperado):
    if hasattr(tuyo, "tolist"):
        tuyo = tuyo.tolist()
    if tuyo is ...:
        print("✏ Todavía no: cambia los tres puntos por tu respuesta")
    elif tuyo == esperado:
        print("✔ ¡Bien!", tuyo)
    elif tuyo is None:
        print("✘ Sale None, es decir, nada: ahí no ha llegado ningún dato. (Si es una función, ¿falta un return?)")
    elif str(tuyo) == str(esperado):
        print("✘ Casi. Sale", repr(tuyo), "y tiene que salir", repr(esperado), "(mira el tipo de dato)")
    else:
        print("✘ Todavía no. Sale", tuyo, "y tiene que salir", esperado)

# --- Ayudante 2. La cámara lenta: ejecuta una celda línea a línea y apunta cómo quedan las cajas ---
MAX_PASOS = 60

def recorta(texto, tope):
    return texto if len(texto) <= tope else texto[:tope - 1] + "…"

def en_corto(valor):
    if type(valor).__module__ == "__main__" and hasattr(valor, "__dict__"):
        dentro = ", ".join(f"{n}={en_corto(v)}" for n, v in vars(valor).items())
        return recorta(f"{type(valor).__name__}({dentro})", 90)
    if callable(valor):
        return "un molde" if isinstance(valor, type) else "una receta"
    if hasattr(valor, "shape") and valor.ndim > 1:
        return "tabla de " + " × ".join(str(n) for n in valor.shape)
    texto = repr(valor)
    if isinstance(valor, float) and len(texto) > 9:
        texto = f"{valor:.6g}"
    return recorta(texto, 70)

@register_cell_magic
def camara_lenta(_, celda):
    lineas, pasos, pila, pantalla = celda.splitlines(), [], [], io.StringIO()
    guarda, cuerpo, recetas, moldes, atrapan = {}, {}, {}, {}, set()
    for n in ast.walk(ast.parse(celda)):
        if isinstance(n, (ast.Assign, ast.AugAssign, ast.For)):
            blancos = n.targets if isinstance(n, ast.Assign) else [n.target]
            guarda[n.lineno] = [x.id for b in blancos for x in ast.walk(b) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store)]
        if isinstance(n, (ast.For, ast.While, ast.If)):
            cuerpo[n.lineno] = (n.body[0].lineno, type(n).__name__)
        if isinstance(n, ast.FunctionDef):
            recetas[n.lineno] = n.name
        if isinstance(n, ast.ClassDef):
            moldes[n.lineno] = n.name
        if isinstance(n, ast.ExceptHandler):
            atrapan.add(n.lineno)

    def apuntar(nivel, linea, nota, siguiente=None):
        """Cierra la línea que se estaba ejecutando: qué ha pasado y cómo han quedado las cajas"""
        marco, vistas = nivel["marco"], nivel["vistas"]
        fuera = marco.f_code.co_name == "<module>"
        guardadas = [] if nota.startswith("llama a") else guarda.get(linea, [])
        nivel["mias"] += [n for n in guardadas if n not in nivel["mias"]]
        valores = marco.f_globals if fuera else marco.f_locals
        cajas = {n: en_corto(valores[n]) for n in (nivel["mias"] if fuera else list(valores)) if n in valores}
        nuevas = {n for n in cajas if cajas[n] != vistas.get(n) or n in guardadas}
        if linea in cuerpo and not nota:
            dentro, tipo = siguiente == cuerpo[linea][0], cuerpo[linea][1]
            nota = {"For": ("otra vuelta", "no quedan datos: sale del bucle"), "If": ("sí: entra", "no: se lo salta"),
                    "While": ("sí: otra vuelta", "no: sale del bucle")}[tipo][0 if dentro else 1]
            nuevas = nuevas if dentro else set()
        elif linea in recetas and not nota:
            nota = "guarda la receta, sin ejecutarla"
        elif linea in moldes and not nota:
            nota = "guarda el molde, sin crear nada"
        elif linea in atrapan and not nota:
            nota = "atrapa el error"
        elif siguiente == linea and not nota:
            nota = "otra vuelta, por dentro"
        nivel["vistas"] = cajas
        pasos.append((len(pila) - 1, linea, nota, cajas, nuevas, pantalla.getvalue()))
        pantalla.seek(0), pantalla.truncate(0)

    def espia(marco, suceso, valor):
        nombre = marco.f_code.co_name
        if marco.f_code.co_filename != "<celda>" or nombre in moldes.values() or (nombre[0] == "<" and nombre != "<module>"):
            return None
        if len(pasos) >= MAX_PASOS:
            sys.settrace(None)
            return None
        if suceso == "call":
            if pila:
                apuntar(pila[-1], pila[-1]["linea"], f"llama a {nombre}")
                pila[-1]["vuelve"] = True
            pila.append(dict(marco=marco, linea=None, vistas={}, mias=[], vuelve=False, fallo=""))
            return espia
        nivel = pila[-1]
        if suceso == "exception":
            nivel["fallo"] = "✘ " + valor[0].__name__
        elif suceso in ("line", "return") and nivel["linea"]:
            nota = nivel["fallo"] or ("vuelve y termina esta línea" if nivel["vuelve"] else "")
            if suceso == "return" and nombre != "<module>" and not nivel["fallo"]:
                nota = "devuelve " + en_corto(valor)
            apuntar(nivel, nivel["linea"], nota, marco.f_lineno if suceso == "line" else None)
            nivel["fallo"] = ""
        nivel["linea"], nivel["vuelve"] = marco.f_lineno, False
        if suceso == "return":
            pila.pop()
        return espia

    fallo, espia_anterior = None, sys.gettrace()
    try:
        with redirect_stdout(pantalla):
            sys.settrace(espia)
            exec(compile(celda, "<celda>", "exec"), get_ipython().user_ns)
    except Exception as e:
        fallo = f"{type(e).__name__}: {e}"
    finally:
        sys.settrace(espia_anterior)

    # Dibujar la tabla
    gris, borde = "opacity:.65", "border:1px solid rgba(128,128,128,.45);text-align:left;vertical-align:top;padding:3px 9px"
    filas = ""
    for i, (hondo, linea, nota, cajas, nuevas, escrito) in enumerate(pasos, 1):
        fichas = " ".join(f"<span style='display:inline-block;border:1px solid rgba(128,128,128,.6);border-radius:5px;padding:0 6px;margin:1px;"
                          f"{'background:rgba(255,190,0,.30)' if n in nuevas else gris}'>{n} = <b>{html.escape(v if n in nuevas else recorta(v, 20 if v[0] in '[{(' else 40))}</b></span>" for n, v in cajas.items())
        sangria = "&nbsp;" * 3 * hondo + ("↳" if hondo else "")
        filas += (f"<tr><td style='{borde};{gris}'>{i}</td><td style='{borde};white-space:pre;font-family:monospace'>{sangria}{html.escape(lineas[linea - 1])}</td>"
                  f"<td style='{borde};min-width:95px'>{html.escape(nota)}</td><td style='{borde};font-family:monospace;min-width:200px'>{fichas}</td>"
                  f"<td style='{borde};white-space:pre-wrap;font-family:monospace;min-width:110px'>{html.escape(escrito)}</td></tr>")
    titulos = "".join(f"<th style='{borde}'>{t}</th>" for t in ["Paso", "Línea que se ejecuta", "Qué pasa", "Cómo quedan las cajas", "En pantalla"])
    display(HTML(f"<table style='border-collapse:collapse;font-size:13px'><tr>{titulos}</tr>{filas}</table>"))
    if len(pasos) >= MAX_PASOS:
        print(f"(La tabla enseña solo los primeros {MAX_PASOS} pasos. Desde ahí, la celda ha escrito:)")
        print(pantalla.getvalue() or "(nada)")
    if fallo:
        print("La celda se ha parado con este error:", fallo)

print("Ayudantes listos. Sigue bajando.")
