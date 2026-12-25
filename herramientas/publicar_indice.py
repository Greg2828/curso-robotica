"""Convierte docs/INDICE_MAESTRO.md en la página web docs/indice_maestro.html.

El archivo .md es el que se edita; la página se rehace con este programa y se
publica después. Uso, desde la carpeta del curso:

    python herramientas/publicar_indice.py
"""
import base64
import html
import re
from pathlib import Path

CURSO = Path(__file__).resolve().parent.parent
ORIGEN = CURSO / "docs" / "INDICE_MAESTRO.md"
DESTINO = CURSO / "docs" / "indice_maestro.html"
PORTADA = CURSO / "docs" / "mano_portada.jpg"

# Mapa del curso: bloque, nombre y etapas que contiene
BLOQUES = [
    ("I", "Conocerse", range(0, 5)),
    ("II", "Aprender de la experiencia", range(5, 8)),
    ("III", "Trabajar", range(8, 11)),
    ("IV", "Fabricar", range(11, 14)),
    ("V", "El mundo real", range(14, 17)),
]


def esc(t):
    return html.escape(t, quote=True)


def en_linea(t):
    """Negrita, cursiva, código y enlaces dentro de una línea."""
    trozos = re.split(r"(`[^`]+`)", t)
    salida = []
    for trozo in trozos:
        if trozo.startswith("`") and trozo.endswith("`") and len(trozo) > 1:
            salida.append("<code>" + esc(trozo[1:-1]) + "</code>")
            continue
        s = esc(trozo)
        s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
                   lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
        s = re.sub(r"(?<![\"=>])(https?://[^\s<)]+)", r'<a href="\1">\1</a>', s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
        salida.append(s)
    return "".join(salida)


def celdas(linea):
    linea = linea.strip()
    if linea.startswith("|"):
        linea = linea[1:]
    if linea.endswith("|"):
        linea = linea[:-1]
    return [c.strip() for c in linea.split("|")]


def nombre_id(texto, usados):
    base = texto.lower()
    for a, b in zip("áéíóúüñ", "aeiouun"):
        base = base.replace(a, b)
    base = re.sub(r"[^a-z0-9]+", "-", base).strip("-")[:40].strip("-") or "seccion"
    nombre, n = base, 2
    while nombre in usados:
        nombre, n = f"{base}-{n}", n + 1
    usados.add(nombre)
    return nombre


def tabla_estado(lineas):
    """Lee la tabla «El recorrido de un vistazo»: etapa → (temas, estado)."""
    estado = {}
    for linea in lineas:
        m = re.match(r"\|\s*(\d+)\.\s*([^|]+)\|\s*(\d+)\s*\|\s*([^|]*)\|", linea)
        if m:
            estado[int(m.group(1))] = (m.group(2).strip(), int(m.group(3)), m.group(4).strip())
    return estado


def mapa_del_curso(estado):
    filas = []
    for numero, nombre, etapas in BLOQUES:
        cajas = []
        for e in etapas:
            titulo, temas, como = estado.get(e, (f"Etapa {e}", 0, ""))
            clase = "etapa" + ("" if como.lower().startswith("sin empezar") else " viva")
            cajas.append(f'<div class="{clase}" style="flex-grow:{temas}"><b>{e}</b>'
                         f'<span>{esc(titulo)}</span><small>{temas} temas</small></div>')
        filas.append(f'<div class="bloque"><h4>Bloque {numero}<br><span>{esc(nombre)}</span></h4>'
                     f'<div class="etapas">{"".join(cajas)}</div></div>')
    return ('<figure class="mapa">' + "".join(filas) +
            '<figcaption>El ancho de cada etapa es proporcional a su número de temas. '
            'En color, las etapas empezadas.</figcaption></figure>')


def convertir(texto):
    lineas = texto.splitlines()
    estado = tabla_estado(lineas)
    cuerpo, indice, usados = [], [], set()
    titulo, fecha, aviso = "", "", ""
    i = 0
    while i < len(lineas):
        linea = lineas[i]
        if not linea.strip():
            i += 1
            continue
        if linea.startswith("```"):
            bloque = []
            i += 1
            while i < len(lineas) and not lineas[i].startswith("```"):
                bloque.append(lineas[i])
                i += 1
            i += 1
            cuerpo.append('<pre class="dibujo">' + esc("\n".join(bloque)) + "</pre>")
            continue
        m = re.match(r"(#{1,4})\s+(.*)", linea)
        if m:
            nivel, txt = len(m.group(1)), m.group(2).strip()
            if nivel == 1:
                titulo = txt
            else:
                ident = nombre_id(txt, usados)
                if nivel == 2:
                    indice.append((ident, txt))
                cuerpo.append(f'<h{nivel} id="{ident}">{en_linea(txt)}</h{nivel}>')
            i += 1
            continue
        if linea.startswith("*(Figura en el documento original"):
            cuerpo.append(mapa_del_curso(estado))
            i += 1
            continue
        if linea.startswith(">"):
            bloque = []
            while i < len(lineas) and lineas[i].startswith(">"):
                bloque.append(lineas[i].lstrip("> ").rstrip())
                i += 1
            if not titulo:
                aviso = " ".join(bloque)
            else:
                cuerpo.append("<blockquote>" + en_linea(" ".join(bloque)) + "</blockquote>")
            continue
        if linea.startswith("|"):
            filas = []
            while i < len(lineas) and lineas[i].startswith("|"):
                filas.append(celdas(lineas[i]))
                i += 1
            cabeza, resto = filas[0], [f for f in filas[1:] if not all(re.fullmatch(r":?-+:?", c) for c in f)]
            clase = "stack" if len(cabeza) > 4 else ""
            t = [f'<div class="tabla"><table class="{clase}"><thead><tr>']
            t += [f"<th>{en_linea(c)}</th>" for c in cabeza]
            t.append("</tr></thead><tbody>")
            for f in resto:
                t.append("<tr>" + "".join(f"<td>{en_linea(c)}</td>" for c in f) + "</tr>")
            t.append("</tbody></table></div>")
            cuerpo.append("".join(t))
            continue
        if re.match(r"(- |\d+\. )", linea):
            ordenada = bool(re.match(r"\d+\. ", linea))
            items = []
            while i < len(lineas) and re.match(r"(- |\d+\. )", lineas[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lineas[i]))
                i += 1
            etiqueta = "ol" if ordenada else "ul"
            cuerpo.append(f"<{etiqueta}>" + "".join(f"<li>{en_linea(x)}</li>" for x in items) + f"</{etiqueta}>")
            continue
        parrafo = []
        while i < len(lineas) and lineas[i].strip() and not re.match(r"(#|\||>|```|- |\d+\. )", lineas[i]):
            parrafo.append(lineas[i].strip())
            i += 1
        texto_p = " ".join(parrafo)
        if not fecha and titulo and re.match(r"\d{4}-\d{2}-\d{2}", texto_p):
            fecha = texto_p
            continue
        cuerpo.append("<p>" + en_linea(texto_p) + "</p>")
    return titulo, fecha, aviso, indice, "\n".join(cuerpo)


PLANTILLA = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Índice maestro de robótica</title>
<meta name="claude:search" content="Índice completo de un curso de robótica del desarrollo con una mano robótica de cuatro dedos simulada, que aprende sobre sí misma viéndose con una cámara. Recorre 17 etapas y 118 temas, cada uno con su cuaderno de práctica, su cuaderno de ciencia y su hito. Página larga de lectura, con un mapa de bloques en color, tablas de temas y un registro de cambios; también llamada temario, programa o plan de estudios.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0d1b28);--ink:light-dark(#0d1b28,#e8eef3);--suave:light-dark(#4a5b69,#a9b8c4);--raya:light-dark(#d9e1e7,#2a3d4e);--fondo:light-dark(#f1f5f8,#132636);--suelo:#163049;--rojo:#e3201b;--verde:#17b02b;--magenta:#d21fd2;--amarillo:#ffcf00}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.6 Inter,system-ui,sans-serif;overflow-x:clip}
.band{padding-block:clamp(28px,4vw,56px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.ancho{max-width:1240px;margin-inline:auto}
header{background:var(--suelo);color:#f2f6f9}
header .ancho{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(20px,4vw,56px);align-items:center}
header h1{font:700 clamp(34px,5vw,52px)/1.05 "Space Grotesk",sans-serif;margin:0 0 16px}
header p{margin:0 0 12px;max-width:62ch;color:#d3dee7}
header .fecha{color:#9fb3c4;font-size:14px}
header img{width:100%;max-width:100%;border-radius:6px;display:block}
header figcaption{font-size:13px;color:#9fb3c4;margin-top:8px}
.pegatinas{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:14px;margin-top:14px;color:#d3dee7}
.pegatinas span::before{content:"";display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px;background:var(--c)}
@media(max-width:800px){header .ancho{grid-template-columns:minmax(0,1fr)}}
.aviso{background:var(--amarillo);color:#1a1400;padding:12px max(5vw,16px);font-size:15px}
.aviso .ancho{max-width:1240px}
nav{border-bottom:1px solid var(--raya);background:var(--bg)}
nav .scroll{display:flex;gap:4px 18px;padding:10px max(5vw,16px);max-width:calc(1240px + 10vw);margin-inline:auto;font-size:14px;white-space:nowrap}
nav a{flex:none;color:var(--suave);text-decoration:none;padding:6px 0}
nav a:hover,nav a:focus-visible{color:var(--ink);text-decoration:underline}
@media(min-width:900px){nav{position:sticky;top:0;z-index:2}}
main .ancho{max-width:980px}
main .ancho>h2:first-child{margin-top:0}
h2{font:700 clamp(26px,3.4vw,36px)/1.1 "Space Grotesk",sans-serif;margin:56px 0 14px;padding-top:18px;border-top:3px solid var(--ink)}
h3{font:700 22px/1.2 "Space Grotesk",sans-serif;margin:36px 0 10px}
h4{font:600 17px/1.3 Inter,sans-serif;margin:24px 0 8px}
p,li{max-width:72ch}
a{color:light-dark(#0b5cad,#7cbcff)}
strong{font-weight:600}
code{font-size:.92em;background:var(--fondo);padding:1px 5px;border-radius:4px;overflow-wrap:anywhere}
blockquote{margin:16px 0;padding:10px 16px;border-left:4px solid var(--rojo);background:var(--fondo)}
pre.dibujo{background:var(--suelo);color:#eaf1f6;padding:16px 18px;border-radius:6px;overflow-x:auto;font-size:14px;line-height:1.4}
.tabla{overflow-x:auto;margin:14px 0 20px}
table{border-collapse:collapse;width:100%;font-size:15px}
th{text-align:left;font-weight:600;border-bottom:2px solid var(--ink);padding:8px 10px 6px;vertical-align:bottom}
td{border-bottom:1px solid var(--raya);padding:8px 10px;vertical-align:top}
tbody tr:hover{background:var(--fondo)}
td:first-child{font-weight:600;white-space:nowrap}
.mapa{margin:18px 0 24px}
.bloque{display:grid;grid-template-columns:150px minmax(0,1fr);gap:10px;margin-bottom:8px;align-items:stretch}
.bloque h4{margin:0;font-size:14px;color:var(--suave);padding-top:6px}
.bloque h4 span{color:var(--ink);font:700 16px/1.2 "Space Grotesk",sans-serif}
.etapas{display:flex;gap:6px;flex-wrap:wrap}
.etapa{flex-basis:110px;background:var(--fondo);border:1px solid var(--raya);border-radius:6px;padding:8px 10px;display:flex;flex-direction:column;font-size:14px;line-height:1.3}
.etapa b{font:700 20px/1 "Space Grotesk",sans-serif;margin-bottom:4px}
.etapa small{color:var(--suave);margin-top:auto;padding-top:4px;font-size:13px}
.etapa.viva{background:var(--rojo);border-color:var(--rojo);color:#fff}
.etapa.viva small{color:#ffe1df}
.mapa figcaption{font-size:13px;color:var(--suave);margin-top:6px}
@media(max-width:600px){.bloque{grid-template-columns:minmax(0,1fr)}}
footer{background:var(--suelo);color:#c8d5df;font-size:14px}
footer p{margin:0}
@media(max-width:600px){table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--raya)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start;white-space:normal}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal;color:var(--suave);font-weight:600}.stack td:empty{display:none}}
</style>
<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})</script>
</head>
<body>
<header class="band"><div class="ancho">
<div>
<h1>@@TITULO@@</h1>
@@ENTRADA@@
<p class="fecha">Actualizado el @@FECHA@@</p>
</div>
<figure style="margin:0"><img src="data:image/jpeg;base64,@@FOTO@@" alt="La mano robótica de cuatro dedos, vista por su cámara, haciendo la victoria; cada yema lleva una pegatina de color y una cruz blanca donde la cámara la ha encontrado" width="480" height="360">
<figcaption>Lo que ve la mano: su propia foto, con una cruz donde la cámara encuentra cada yema.</figcaption>
<div class="pegatinas"><span style="--c:var(--rojo)">índice</span><span style="--c:var(--verde)">corazón</span><span style="--c:var(--magenta)">anular</span><span style="--c:var(--amarillo)">pulgar</span></div>
</figure>
</div></header>
<div class="aviso"><div class="ancho">@@AVISO@@</div></div>
<nav><div class="scroll">@@NAV@@</div></nav>
<main class="band"><div class="ancho">
@@CUERPO@@
</div></main>
<footer class="band"><div class="ancho"><p>Esta página se genera a partir de docs/INDICE_MAESTRO.md con herramientas/publicar_indice.py.</p></div></footer>
</body>
</html>
"""


def main():
    titulo, fecha, aviso, indice, cuerpo = convertir(ORIGEN.read_text(encoding="utf-8"))
    # Los párrafos de presentación, antes de la primera sección, van en la cabecera
    corte = cuerpo.find("<h2")
    entrada, cuerpo = cuerpo[:corte], cuerpo[corte:]
    foto = base64.b64encode(PORTADA.read_bytes()).decode()
    nav = "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in indice)
    pagina = (PLANTILLA.replace("@@TITULO@@", esc(titulo)).replace("@@FECHA@@", esc("-".join(reversed(fecha.split("·")[0].strip().split("-")))))
              .replace("@@ENTRADA@@", entrada).replace("@@AVISO@@", en_linea(aviso))
              .replace("@@NAV@@", nav).replace("@@FOTO@@", foto).replace("@@CUERPO@@", cuerpo))
    DESTINO.write_text(pagina, encoding="utf-8")
    print("Página escrita en", DESTINO.relative_to(CURSO), f"({len(pagina) // 1024} KB, {len(indice)} secciones)")


if __name__ == "__main__":
    main()
