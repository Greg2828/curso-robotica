# Montar el taller en la Raspberry Pi

Instrucciones para Claude Code. Ve en orden, explica a gregori cada paso en una frase y no des nada por hecho hasta que lo diga el comprobador.

## 1. Mirar la máquina antes de instalar

```bash
cat /proc/device-tree/model; echo
uname -m
getconf LONG_BIT
grep PRETTY_NAME /etc/os-release
python3 --version
free -h
df -h .
vcgencmd get_throttled
```

| Dato | Hace falta | Si no se cumple |
|---|---|---|
| `uname -m` y `getconf LONG_BIT` | `aarch64` y `64` | Para. Con un sistema de 32 bits no hay versión de MuJoCo. Hay que grabar Raspberry Pi OS de 64 bits en la tarjeta, y eso borra su contenido: explícaselo a gregori y que decida |
| Python | 3.11 o posterior | Para y propón actualizar el sistema. No sustituyas el Python del sistema |
| Memoria | 4 GB o más, el mínimo de Claude Code | Con menos, avisa de que irá justo y ejecuta los cuadernos de uno en uno |
| Disco libre | 5 GB; 10 GB si después se añade PyTorch | Propón qué liberar, sin borrar nada por tu cuenta |
| `get_throttled` | `throttled=0x0` | Otro valor indica falta de corriente o calor, ahora o desde el arranque. Revisad fuente y ventilación |

Guarda el resultado en `docs/MI_RASPBERRY.md`. Servirá para decidir qué se entrena aquí y qué en Colab.

## 2. Programas del sistema (necesitan `sudo`)

```bash
sudo apt update
sudo apt install -y git ffmpeg python3-venv libegl1 libegl-mesa0 libgl1-mesa-dri
```

- `git` descarga la mano, `ffmpeg` une las fotos en vídeo y `python3-venv` crea el entorno.
- Los tres últimos permiten dibujar sin pantalla.

## 3. Estructura de carpetas

Ya viene hecha al descomprimir. No crees las etapas futuras vacías: cada carpeta se crea al empezar su tema.

```text
curso-robotica/
├── CLAUDE.md               lo que lees al arrancar
├── requisitos.txt          programas de Python del curso
├── docs/                   índice, instalación y normas de los cuadernos
├── herramientas/           comprobar el taller y ejecutar cuadernos
├── etapa-0/0.1/            cuadernos P0.1 y C0.1 y el programa que los genera
├── menagerie/              modelos de robots (se descarga en el paso 5)
├── brazos/                 el brazo UR5e, desde la etapa 8 (lo descarga el propio cuaderno; va aparte porque el taller deja en `menagerie` solo la mano)
├── datos/  modelos/        grabaciones y redes entrenadas (se crean cuando hagan falta)
└── .venv/                  programas de Python (se crea en el paso 4)
```

## 4. Entorno de Python

Un entorno virtual (venv) es una caja de herramientas propia del curso. Si se estropea, se borra y se rehace sin tocar el resto de la Raspberry.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requisitos.txt
python -m ipykernel install --sys-prefix --name python3 --display-name "Python 3"
```

- Un solo entorno basta para las primeras etapas. Crea otro únicamente si un tema exige versiones incompatibles.
- No uses `sudo pip` ni `--break-system-packages`.
- Cuando todo funcione, guarda las versiones exactas: `python -m pip freeze > versiones-instaladas.txt`.

## 5. La mano LEAP

```bash
git clone --filter=blob:none --sparse https://github.com/google-deepmind/mujoco_menagerie menagerie
cd menagerie
git sparse-checkout set leap_hand
git checkout 0b8773ab17a2472e819ac366cd9f73d4df352435
cd ..
```

Esta copia es para el comprobador y para tus programas. Cada cuaderno descarga además la suya junto a él, porque así funciona también en Colab. No unas las dos con un enlace: el cuaderno cambia qué robots contiene la carpeta.

## 6. Comprobar

```bash
python herramientas/comprobar_taller.py
python herramientas/ejecutar_cuaderno.py etapa-0/0.1/P0.1_ver_moverse_la_mano.ipynb
python herramientas/ejecutar_cuaderno.py etapa-0/0.1/C0.1_que_es_un_simulador.ipynb
```

El taller está listo cuando el primero termina con `TALLER LISTO`, el segundo muestra `HITO 0.1 SUPERADO` y el tercero acaba sin errores. Enseña a gregori la foto `mano_de_prueba.png`.

## 7. Abrir los cuadernos

- **Con pantalla en la Raspberry:** `jupyter lab`.
- **Desde otro ordenador:** en la Raspberry, `jupyter lab --no-browser`. En el otro ordenador, `ssh -L 8888:localhost:8888 USUARIO@DIRECCION`, y después abrir la dirección que ha escrito Jupyter. No publiques Jupyter en la red ni le quites la contraseña: quien entre puede ejecutar órdenes en la Raspberry.
- **Con VS Code (lo que usa gregori):** abrir la carpeta entera, `code /home/gregori/dev/curso-robotica`, no un cuaderno suelto. `.vscode/settings.json` apunta al entorno `.venv`. En cada cuaderno, «Seleccionar kernel» → «Kernel de Jupyter» → **«Curso robótica (mano LEAP)»**: es el `.venv` del curso, dado de alta el 24-12-2026 con `.venv/bin/python -m ipykernel install --user --name curso-robotica --display-name "Curso robótica (mano LEAP)"` (con permiso de gregori; queda en `~/.local/share/jupyter/kernels/curso-robotica`). También vale «Entornos de Python» → `.venv (3.13.5)` con la ruta `curso-robotica/.venv/bin/python`. Ojo: el kernel «Python (robotica)» es de otro proyecto (`/home/gregori/dev/robotica`) y no sirve.

## 8. PyTorch

Hace falta desde el tema 3.5, no antes. Ocupa cerca de 1 GB. Si no está, los cuadernos que lo usan lo instalan solos la primera vez. Para ponerlo a mano, la versión solo para procesador:

```bash
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
```

Con `pip install torch` a secas, la versión normal para ARM arrastra también los programas de NVIDIA, que ocupan mucho y aquí no sirven.

## Si algo falla

| Qué ves | Qué hacer |
|---|---|
| `No matching distribution found for mujoco` | Revisa el paso 1: sistema de 32 bits o Python anterior a 3.11 |
| Error al importar MuJoCo o crear el dibujante, con `EGL` en el mensaje | Mira qué modo de dibujo recomienda el comprobador y arranca Jupyter con él, por ejemplo `LIBGL_ALWAYS_SOFTWARE=1 jupyter lab` |
| La foto sale vacía | Falta `mujoco.mj_forward(modelo, datos)` antes de la foto |
| Va muy lento | Imágenes más pequeñas, sin sombras ni reflejos, y formas simplificadas (grupo de geometría 0) |
| El proceso termina con `Killed` | Se acabó la memoria. Cierra otros programas y divide el trabajo |

## Qué está probado

A 24 de diciembre de 2026, antes de montar el taller (lo probado después en la Raspberry está en `MI_RASPBERRY.md`):

- **Probado en un ordenador normal (x86, Ubuntu 24.04):** los programas de `requisitos.txt`, el comprobador completo y los dos cuadernos del tema 0.1, de principio a fin.
- **Probado en un sistema ARM de 64 bits emulado:** hay versión para ARM de todos los programas, MuJoCo arranca y la mano hace el mismo movimiento (59,1 grados).
- **Sin probar en una Raspberry de verdad:** el dibujo de la mano, la velocidad y la memoria que gasta. En el sistema emulado, el dibujo y el comprobador completo no llegaron a terminar; no se sabe si la causa es el emulador. Por eso el comprobador prueba tres modos de dibujo.
- **Probada en la Raspberry el 26-12-2026:** la orden de PyTorch, que sale de la [guía de Arm](https://learn.arm.com/install-guides/pytorch/). Instala la 2.16.0+cpu, y con ella se han ejecutado los cuadernos de 3.5 a 3.11.
