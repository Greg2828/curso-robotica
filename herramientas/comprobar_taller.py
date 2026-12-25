"""Comprueba que la Raspberry puede ejecutar el curso.
Uso, desde la carpeta del curso:  python herramientas/comprobar_taller.py"""
import os
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ESCENA = RAIZ / "menagerie" / "leap_hand" / "scene_right.xml"
FOTO = RAIZ / "mano_de_prueba.png"

# Formas de dibujar sin pantalla, de la preferida a la de reserva
MODOS = [
    ("EGL", {"MUJOCO_GL": "egl"}),
    ("EGL por procesador", {"MUJOCO_GL": "egl", "LIBGL_ALWAYS_SOFTWARE": "1"}),
    ("OSMesa", {"MUJOCO_GL": "osmesa"}),
]

PRUEBA_DIBUJO = """
import sys, time, mujoco
from PIL import Image
modelo = mujoco.MjModel.from_xml_path(sys.argv[1])
datos = mujoco.MjData(modelo)
mujoco.mj_forward(modelo, datos)
camara = mujoco.MjvCamera()
camara.lookat = [-0.01, -0.03, 0.13]
camara.distance, camara.azimuth, camara.elevation = 0.40, -60, -25
with mujoco.Renderer(modelo, height=360, width=480) as dibujante:
    dibujante.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
    dibujante.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False
    dibujante.update_scene(datos, camara)
    foto = dibujante.render()
    inicio = time.time()
    for _ in range(5):
        dibujante.update_scene(datos, camara)
        foto = dibujante.render()
    segundos = (time.time() - inicio) / 5
if foto.std() < 5:
    sys.exit("la foto ha salido vacia")
Image.fromarray(foto).save(sys.argv[2])
print(f"{segundos:.2f}")
"""

fallos = 0


def anotar(bien, texto, consejo=""):
    global fallos
    print("[BIEN] " if bien else "[FALLO]", texto)
    if not bien:
        fallos += 1
        if consejo:
            print("        ->", consejo)


def coma(numero, decimales=1):
    return f"{numero:.{decimales}f}".replace(".", ",")


print("1. La máquina")
anotar(platform.machine() in ("aarch64", "x86_64") and sys.maxsize > 2**32,
       f"Sistema de 64 bits ({platform.machine()})", "Hace falta Raspberry Pi OS de 64 bits")
anotar(sys.version_info >= (3, 11), f"Python {platform.python_version()}", "Hace falta Python 3.11 o posterior")
anotar(sys.prefix != sys.base_prefix, "Entorno virtual activado", "Ejecuta: source .venv/bin/activate")
libre = shutil.disk_usage(RAIZ).free / 1e9
anotar(libre > 2, f"Disco libre: {coma(libre)} GB", "Conviene tener al menos 2 GB libres después de instalar")
for programa in ("git", "ffmpeg"):
    anotar(shutil.which(programa) is not None, f"Programa {programa}", f"sudo apt install {programa}")

print("\n2. Los programas de Python")
try:
    import mujoco
    import numpy as np
    import IPython, matplotlib, mediapy, nbclient, scipy, sklearn  # noqa: F401
    anotar(mujoco.__version__ == "4.2.0", f"MuJoCo {mujoco.__version__}", "El curso usa la 4.2.0")
except Exception as error:
    anotar(False, f"No se puede cargar un programa: {error}", "python -m pip install -r requisitos.txt")
    sys.exit("\nTALLER SIN TERMINAR")

print("\n3. La física")
if not ESCENA.exists():
    anotar(False, "Falta la mano LEAP", "Sigue el paso 5 de docs/INSTALACION.md")
    sys.exit("\nTALLER SIN TERMINAR")
modelo = mujoco.MjModel.from_xml_path(str(ESCENA))
datos = mujoco.MjData(modelo)
anotar(modelo.nu == 16, f"La mano tiene {modelo.nu} motores")
datos.actuator("if_mcp_act").ctrl[0] = np.radians(60)
inicio = time.time()
mujoco.mj_step(modelo, datos, nstep=1000)
reloj = time.time() - inicio
angulo = float(np.degrees(datos.joint("if_mcp").qpos[0]))
anotar(abs(angulo - 59.1) < 0.2, f"Índice con orden de 60 grados: se queda en {coma(angulo)} (se espera 59,1)")
print(f"        2 segundos de la mano se calculan en {coma(reloj, 2)} segundos de reloj")

print("\n4. El dibujo sin pantalla")
elegido = None
for nombre, variables in MODOS:
    limpio = {k: v for k, v in os.environ.items() if k not in ("MUJOCO_GL", "PYOPENGL_PLATFORM", "LIBGL_ALWAYS_SOFTWARE")}
    try:
        prueba = subprocess.run([sys.executable, "-c", PRUEBA_DIBUJO, str(ESCENA), str(FOTO)],
                                env={**limpio, **variables}, capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        print(f"        {nombre}: demasiado lento, se descarta")
        continue
    if prueba.returncode == 0:
        elegido = variables
        anotar(True, f"{nombre}: {coma(float(prueba.stdout.split()[-1]), 2)} segundos por foto de 480 x 360")
        print("        Foto guardada en", FOTO.name)
        break
    motivo = (prueba.stderr.strip().splitlines() or ["sin mensaje"])[-1]
    print(f"        {nombre} no funciona: {motivo[:150]}")
if elegido is None:
    anotar(False, "Ningún modo de dibujo funciona", "Revisa el paso 2 de docs/INSTALACION.md")
elif elegido == MODOS[1][1]:
    print("        Arranca siempre así: LIBGL_ALWAYS_SOFTWARE=1 jupyter lab")
elif elegido == MODOS[2][1]:
    print('        En esta Raspberry, cambia "egl" por "osmesa" en la celda 1 de cada cuaderno')

print()
if fallos:
    sys.exit(f"TALLER SIN TERMINAR: {fallos} fallo(s)")
print("TALLER LISTO")
