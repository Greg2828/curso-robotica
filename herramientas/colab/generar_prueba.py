"""Monta herramientas/colab/prueba_de_colab.ipynb: mide qué puede hacer Colab con la mano del curso, con y sin tarjeta gráfica.

    python herramientas/colab/generar_prueba.py

La parte de la tarjeta (MuJoCo Warp) no se puede probar en la Raspberry. Está escrita con su documentación, versión 4.2.0."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parents[1]
sys.path[:0] = [str(CURSO / "herramientas"), *(str(CURSO / f"etapa-{n}") for n in range(1, 9)), str(CURSO / "etapa-6" / "6.5")]
import p65  # noqa: E402
from cuaderno import code, md, save  # noqa: E402

de_p65 = [c for c in p65.P if c["cell_type"] == "code"]
taller = "".join(de_p65[0]["source"])
tarjeta = "".join(de_p65[6]["source"]).split("if not HAY_TARJETA:")[0].replace(
    "    donde = mesa.qpos.numpy()", "    AVISOS.append(int((mesa.overflow.numpy() != 0).sum()))       # manos que se han quedado sin sitio para sus contactos\n    donde = mesa.qpos.numpy()")

CELDAS = [md('''
# Prueba de Colab

Este cuaderno no es una lección. Sirve para saber **qué puede hacer Colab** con la mano del curso, y decidir qué entrenamientos merece la pena llevar allí.

1. En Colab, abre el menú **Entorno de ejecución → Cambiar tipo de entorno de ejecución** y elige **T4 GPU**. Guarda.
2. Pulsa **Entorno de ejecución → Ejecutar todas**. Si avisa de que el cuaderno no es de Google, acepta.
3. Al final sale un recuadro de texto. **Cópialo entero y pégaselo a Claude**, aunque haya errores: los errores también son datos.
'''), code(taller, True), code('''import json, platform, traceback
PARTE = {"python": platform.python_version(), "nucleos": NUCLEOS, "tarjeta": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "ninguna"}
SEGUNDOS = 2.12                                              # lo que dura la prueba de cada mano, simulada
posturas = lambda cuantas, semilla: np.clip(PUNO + ANCHO * np.random.default_rng(semilla).normal(size=(cuantas, 16)), *LIMITES.T)

def apunta(nombre, hacer):
    """Hace una prueba y apunta lo que sale. Si falla, apunta el error y sigue."""
    empieza = time.time()
    try:
        PARTE[nombre] = hacer()
    except Exception as problema:
        PARTE[nombre] = "ERROR " + type(problema).__name__ + ": " + str(problema)[:300] + " | " + traceback.format_exc()[-500:]
    print(f"{nombre}: {PARTE[nombre]}   ({round(time.time() - empieza)} s)")

def con_procesador():
    sostener(posturas(32, 0), 0)                             # la primera vez se monta todo: esa no se mide
    empieza = time.time()
    _, bien = de_mil_en_mil(posturas(256, 6), 0)
    return {"manos_por_segundo_de_reloj": round(256 * SEGUNDOS / (time.time() - empieza)), "aguantan_%": round(100 * float(bien.mean()), 1)}

def una_foto():
    mano = Variadas([60], [0.8], 3)
    mano.mover(ABIERTA, 0.12)
    empieza = time.time()
    for vez in range(20):
        mano.mirar(0)
    return round(1000 * (time.time() - empieza) / 20, 1)

apunta("procesador", con_procesador)
apunta("ms_por_foto", una_foto)'''), md('''
Ahora, la física en la tarjeta gráfica. La primera vez tarda uno o dos minutos: tiene que preparar el programa.
'''), code("AVISOS = []\n" + tarjeta + '''
def con_la_tarjeta():
    import mujoco_warp as mjw
    en_la_tarjeta(posturas(64, 0), 0)
    sale = {"version": getattr(mjw, "__version__", "?")}
    for cuantas in [256, 1024, 4096, 8192]:
        empieza = time.time()
        bien = en_la_tarjeta(posturas(cuantas, 6), 0)
        sale[cuantas] = {"manos_por_segundo_de_reloj": round(cuantas * SEGUNDOS / (time.time() - empieza)), "aguantan_%": round(100 * float(bien.mean()), 1), "sin_sitio": AVISOS[-1]}
        print("  ", cuantas, sale[cuantas])
        PARTE["fisica_en_la_tarjeta_hasta_ahora"] = dict(sale)
    return sale

if torch.cuda.is_available():
    !{sys.executable} -m pip install -q "mujoco-warp==4.2.0"
    apunta("fisica_en_la_tarjeta", con_la_tarjeta)
else:
    PARTE["fisica_en_la_tarjeta"] = "no hay tarjeta"
    print("No hay tarjeta gráfica. Repasa el paso 1 de arriba")'''), md('''
Y una red que mira fotos, como las que harán falta en la etapa 10.
'''), code('''def una_red(donde):
    from torch import nn
    red = nn.Sequential(nn.Conv2d(3, 32, 5, 2, 2), nn.ReLU(), nn.Conv2d(32, 64, 5, 2, 2), nn.ReLU(), nn.Conv2d(64, 64, 3, 2, 1), nn.ReLU(), nn.Flatten(), nn.Linear(64 * 15 * 20, 256), nn.ReLU(), nn.Linear(256, 16)).to(donde)
    ajusta, fotos, salen = torch.optim.Adam(red.parameters()), torch.rand(64, 3, 120, 160, device=donde), torch.rand(64, 16, device=donde)
    for vuelta in range(33 if donde == "cuda" else 5):
        if vuelta == 3 or (vuelta == 1 and donde == "cpu"):
            empieza, desde = time.time(), vuelta
        error = ((red(fotos) - salen) ** 2).mean()
        ajusta.zero_grad()
        error.backward()
        ajusta.step()
        error.item()
    return round(64 * (vuelta + 1 - desde) / (time.time() - empieza))

apunta("fotos_por_segundo_al_aprender_procesador", lambda: una_red("cpu"))
if torch.cuda.is_available():
    apunta("fotos_por_segundo_al_aprender_tarjeta", lambda: una_red("cuda"))'''), md('''
## Copia lo que sale aquí debajo y pégaselo a Claude
'''), code('''print("=== PRUEBA DE COLAB ===")
print(json.dumps(PARTE, ensure_ascii=False, indent=1))
print("=== FIN ===")''')]

if __name__ == "__main__":
    save(AQUI, "prueba_de_colab.ipynb", CELDAS)
    print("Escrito prueba_de_colab.ipynb con", len(CELDAS), "celdas")
