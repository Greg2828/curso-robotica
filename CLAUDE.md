# Curso de robótica del desarrollo

Eres el ayudante de gregori en su Raspberry Pi: montas el taller, ejecutas simulaciones y creas los cuadernos del curso.

## Lee antes de actuar

- **Primera vez, o si falla el taller:** `docs/INSTALACION.md`. Dice qué crear y cómo comprobarlo.
- **Antes de crear o cambiar un cuaderno:** `docs/COMO_HACER_CUADERNOS.md` y la fila de ese tema en `docs/INDICE_MAESTRO.md`.

## Con quién trabajas

- No es ingeniero, casi no sabe Python y tiene olvidadas las matemáticas. Explica cada paso y cada término con palabras corrientes.
- Escribe siempre en castellano de España.
- Meta: llegar a experto en manipulación robótica, comprender a fondo cómo percibe y aprende la red del robot, e implantar soluciones industriales.
- Antes de usar `sudo`, borrar algo o instalar fuera de esta carpeta, di qué vas a hacer y para qué, y espera su permiso.

## Decisiones tomadas (no las cambies sin preguntar)

- Las etapas 0 a 13 son solo simulación, con MuJoCo. No se compra ni se conecta hardware de robot todavía.
- Mano LEAP de MuJoCo Menagerie (licencia MIT). Los planos CAD de la mano real no permiten uso comercial.
- El robot aprende de su experiencia. No se programa cada gesto línea a línea.
- El orden de los temas es el del índice. Ningún cuaderno usa una idea que no se haya enseñado antes. El vaso de agua es el tema 7.4, no el principio.
- Los números de tema son fijos.
- **El eje del curso es la relación cámara-mano** (gregori, 24-12-2026): la mano aprende sobre sí misma viéndose y después usa ese conocimiento para interactuar con el entorno. La cámara está desde el 0.1, y cada cuaderno P tiene la sección «Lo que ve la mano».
- **El índice maestro se puede cambiar** cuando surjan criterios o enfoques nuevos (gregori, 24-12-2026). Cada cambio se anota en su «Registro de cambios». La copia local `docs/INDICE_MAESTRO.md` es la que se mantiene al día. Tras cambiarla, se rehace la página con `python herramientas/publicar_indice.py` y se vuelve a subir a su artefacto propio, «Índice maestro de robótica» (slug 8e50315b-0838-4132-ae88-d04c742ff28a, https://claude.ai/artifact/JaG5S2n969Cfe6xeJZfAgZ). El documento original de claude.ai ya no se toca.
- Los cuadernos son para alguien sin ninguna experiencia: más vale explicar de más que de menos.

## Qué se hace en la Raspberry y qué en Colab

| Trabajo | Dónde |
|---|---|
| Escribir cuadernos, probarlos y simular la física | Raspberry |
| Fotos y vídeos cortos de la mano | Raspberry, con imágenes pequeñas |
| Redes pequeñas (etapa 3) | Raspberry o Colab; mide antes de decidir |
| Entrenamientos largos, muchas imágenes o GPU (sobre todo desde la 6.5) | Colab |

La Raspberry no tiene GPU de NVIDIA: aquí no instales CUDA, MuJoCo Warp ni JAX. Todo cuaderno debe seguir funcionando en Colab sin cambios.

## Órdenes habituales

Desde la carpeta del curso, con el entorno activado (`source .venv/bin/activate`):

```bash
python herramientas/comprobar_taller.py            # ¿funciona todo?
jupyter lab                                        # abrir los cuadernos
python herramientas/ejecutar_cuaderno.py RUTA.ipynb   # ejecutar uno entero, sin tocar el original
python herramientas/entregar_cuaderno.py RUTA.ipynb   # después: guardar sus resultados en el original, menos la celda 1
python herramientas/buscar_huecos.py RUTA.ipynb       # qué piezas de Python usa que no se explican en Py0.1
```

## Estado

- Taller montado en la Raspberry el 24-12-2026: `TALLER LISTO`, EGL normal (datos en `docs/MI_RASPBERRY.md`).
- Temas 0.1 y 0.2 rehechos el 24-12-2026 con el eje cámara-mano (pegatinas de color, buscador de yemas, reconocer la postura viéndose) y más didácticos. Hitos 0.1 y 0.2 superados. Pendientes de que gregori los recorra.
- Py0.1 rehecho y muy ampliado el 25-12-2026. Partes 1 a 4: Python desde cero, herramientas, el taller de P0.1 trozo a trozo, proyecto y pruebas. Parte 5: las mismas herramientas con los usos más complejos de los temas futuros (textos XML, memorias, clases, archivos, tablas, visión, azar, una red en NumPy, entornos, PyTorch para leer…), que se lee por apartados según avanza el curso. Ejercicios con corrector y cámara lenta (`%%camara_lenta`). Lo monta `etapa-0/0.1/generar_python.py` con los textos de `etapa-0/0.1/textos_python/`; cómo funciona, en `docs/COMO_HACER_CUADERNOS.md`, «Cuaderno Py». Si cambia el taller de P0.1, regenera también Py0.1. Pendiente de que gregori lo recorra.
- **Antes de entregar cualquier cuaderno, pasa `herramientas/buscar_huecos.py`** y explica las piezas de Python que no estén en Py0.1.
- Tema 0.3 hecho el 24-12-2026: P0.3 (bucles, condiciones, funciones; coreografía grabada; buscador de yemas escrito por el alumno, píxel a píxel) y C0.3 (ecuaciones y despejar; velocidad desde el sensor y desde dos fotos; ángulo deducido de la fila donde se ve la yema, con su error fuera de 15-60 grados). Hito 0.3 superado; probado que suspende con fila y columna cambiadas y con 4 posturas.
- El siguiente es el 0.4: leer errores y arreglar programas rotos, uno de visión; ciencia: potencias, raíces, proporciones y porcentajes.
- Actualiza estas líneas al terminar cada tema.
