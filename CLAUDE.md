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
- **La organización del curso la decide Claude** (gregori, 26-12-2026: «el proyecto ahora es tuyo, móntalo de la forma en la que crees que mejor aprendería»). El propósito sigue fijo: de no haber programado nunca a experto en manipulación robótica, entendiendo la mente del robot por dentro. Lo demás de esta lista tampoco cambia sin preguntar.
- **Al terminar material, se sube a GitHub sin volver a preguntar** (gregori, 26-12-2026): `Greg2828/curso-robotica`, rama `main`, **público**. Esta carpeta no es un repositorio: se clona aparte, se copia encima (sin `.venv`, `menagerie`, `brazos`, `datos`, `__pycache__` ni `copias`), se comprueba que no va ningún dato privado y se firma con el correo `noreply` de GitHub, nunca con el personal. Nada de reescribir el historial. **Antes de empezar, y otra vez antes de subir, mira si GitHub va por delante de esta carpeta**: otra sesión sube allí las «cartas» (una por cuaderno, `Carta_*.md` y `.pdf`, con su lista en `CARTAS.md`; aquí no están) y corrige frases de los cuadernos. Se suben solo los archivos cambiados, uno a uno, nunca la carpeta entera encima.
- **Orden de cada tema en la etapa 0: P, Py y C** en 0.1, 0.2 y 0.3; **Py, P y C** en 0.4 y 0.5. Hay ejercicios «✏ Tu turno» con corrector, repasos «¿Te acuerdas?», y los hitos piden algo escrito por el alumno. La ruta para gregori está en `EMPIEZA_AQUI.md`.

## Qué se hace en la Raspberry y qué en Colab

| Trabajo | Dónde |
|---|---|
| Escribir cuadernos, probarlos y simular la física | Raspberry |
| Fotos y vídeos cortos de la mano | Raspberry, con imágenes pequeñas |
| Redes pequeñas (etapa 3) | Raspberry o Colab; mide antes de decidir |
| Entrenamientos largos, muchas imágenes o GPU (sobre todo desde la 6.5) | Colab |

La Raspberry no tiene GPU de NVIDIA: aquí no instales CUDA, MuJoCo Warp ni JAX. Todo cuaderno debe seguir funcionando en Colab sin cambios.

**Entrenamientos con GPU** (gregori, 28-12-2026): si algo la necesita, dilo. Se prepara un cuaderno con todos los datos en `herramientas/colab/`, él lo ejecuta en Colab y devuelve el resultado. No hace falta que lo suba a mano: se abre desde GitHub con `https://colab.research.google.com/github/Greg2828/curso-robotica/blob/main/` y la ruta del cuaderno. El primero es `prueba_de_colab.ipynb`, que mide qué puede hacer Colab; al final imprime un recuadro para pegar aquí. Pendiente de que lo ejecute.

## Órdenes habituales

Desde la carpeta del curso, con el entorno activado (`source .venv/bin/activate`):

```bash
python herramientas/comprobar_taller.py            # ¿funciona todo?
jupyter lab                                        # abrir los cuadernos
python etapa-0/0.5/generar_cuadernos.py --entregar    # ejecutar resueltos los P y C de un tema, comprobar y escribir
python etapa-0/generar_python.py --entregar Py0.3     # lo mismo con un cuaderno de Python (sin nombre, todos)
python etapa-0/0.3/generar_cuadernos.py --huecos      # comprobar que sin resolver no dan errores
python etapa-1/1.4/generar_cuadernos.py --entregar P1.4  # en las etapas 1 a 4, igual; admite un solo cuaderno
python herramientas/ejecutar_cuaderno.py RUTA.ipynb   # ejecutar uno suelto en una copia, sin tocar el original
```

## Estado

- Taller montado en la Raspberry el 24-12-2026: `TALLER LISTO`, EGL normal (datos en `docs/MI_RASPBERRY.md`).
- Etapa 0 reorganizada el 26-12-2026 y **completa**: P, Py y C de los temas 0.1 a 0.5 (16 cuadernos, contando Py0.5a y Py0.5b). Los cinco hitos se superan, y está probado que del 0.2 al 0.5 suspenden con respuestas malas. Pendiente de que gregori la recorra; sin probar en Colab.
- Etapa 1 **completa** el 26-12-2026: P y C de los temas 1.1 a 1.5 (10 cuadernos). Los cinco hitos se superan y suspenden con respuestas malas. Pendiente de que gregori la recorra; sin probar en Colab. Piezas comunes en `etapa-1/comun.py`.
- P0.1 acaba con la mano aprendiendo (apartado 7), y Py0.5b, con el alumno programándolo. Los textos de Python están en `etapa-0/textos_python/`, y el reparto, en su `libros.py`. Las piezas comunes, taller incluido, en `herramientas/cuaderno.py`.
- Copia de cómo estaba todo antes: `copias/2026-12-26_antes_de_rehacer.tar.gz`.
- Etapa 2 **completa** el 26-12-2026: P y C de los temas 2.1 a 2.5 (10 cuadernos). Los cinco hitos se superan y suspenden con respuestas malas. Pendiente de que gregori la recorra; sin probar en Colab. Piezas comunes en `etapa-2/comun2.py`. Desde el 2.4 el ojo va en la palma (`montar_ojo()`), y desde el 2.5 todo cuaderno P lleva la sección «La mente del robot».
- Etapa 3 **completa** el 26-12-2026: P y C de los temas 3.1 a 3.11 (22 cuadernos). Los once hitos se superan y suspenden con respuestas malas. Pendiente de que gregori la recorra; sin probar en Colab. Piezas comunes en `etapa-3/comun3.py`. PyTorch 2.16.0+cpu instalado en `.venv`; los cuadernos desde el 3.5 lo instalan solos si falta.
- El álbum del balbuceo lo crea P2.5 en `datos/balbuceo.npz` (no va a GitHub). Los cuadernos que lo usan lo leen con `leer_album()` y, si no está, lo rehacen con la semilla 0.
- Etapa 4 **completa** el 26-12-2026: P y C de los temas 4.1 a 4.6 (12 cuadernos). Los seis hitos se superan y suspenden con respuestas malas. Pendiente de que gregori la recorra; sin probar en Colab. Piezas comunes en `etapa-4/comun4.py`. La mano estrena tacto con `montar_tacto()`, y cada P compara lo que sabe el ojo, lo que sabe la piel y lo que solo saben los dos juntos.
- Etapa 5 **completa** el 27-12-2026: P y C de los temas 5.1 a 5.11 (22 cuadernos). Los once hitos se superan y suspenden con respuestas malas. Pendiente de que gregori la recorra; sin probar en Colab. Piezas comunes en `etapa-5/comun5.py`. Las herramientas de medida están en `copias/banco_de_pruebas_etapa5/` (no va a GitHub); llevan escrita la ruta de la carpeta temporal de su sesión, y hay que cambiarla antes de usarlas.
- Etapa 6 **completa** (28-12-2026): P y C de los temas 6.1 a 6.8 (16 cuadernos). Los ocho hitos se superan. Pendiente de que gregori la recorra; sin probar en Colab. Piezas comunes en `etapa-6/comun6.py`. P6.6 tarda unos 20 minutos en ejecutarse entero.
  - El apartado 6 de P6.5 (tarjeta gráfica) está **sin probar**: aquí no hay ninguna. El cuaderno lo dice.
  - Por probar con respuestas malas: 6.3, 6.4, 6.5, 6.6, 6.7 y 6.8.
- Etapa 7 **completa** (28-12-2026): P y C de los temas 7.1 a 7.8 (16 cuadernos). Los ocho hitos se superan. Pendiente de que gregori la recorra; sin probar en Colab. Piezas comunes en `etapa-7/comun7.py`.
  - Por hacer: probar los hitos con respuestas malas (lista en `malas67.txt`, en la carpeta de pruebas).
- Etapa 8 **completa** (28-12-2026): P y C de los temas 8.1 a 8.6 (12 cuadernos). Los seis hitos se superan. Pendiente de que gregori la recorra; sin probar en Colab. Por probar con respuestas malas. Piezas comunes en `etapa-8/comun8.py`.
- Etapa 9 **completa** (28-12-2026): P y C de los temas 9.1 a 9.5 (10 cuadernos). Los cinco hitos se superan. Pendiente de que gregori la recorra; sin probar en Colab. Piezas comunes en `etapa-9/comun9.py`. Los cinco están probados con respuestas malas, y suspenden (el arco de P9.2 se rehízo por eso).
- Etapa 10 **empezada** (30-12-2026): hechos el 10.1, el 10.2 y el 10.3 (P y C). Los hitos se superan, y suspenden con respuestas malas. Pendiente de que gregori la recorra; sin probar en Colab. Piezas comunes en `etapa-10/comun10.py`. Las demostraciones las crea P10.1 en `datos/demostraciones.npz` (no va a GitHub). P10.3 tarda unos 13 minutos en ejecutarse entero. **Sigue el 10.4**: solo hay un prototipo, `at1.py` (la mano sobrevuela piezas de colores y luego tiene que recordar dónde vio la que se le pide), en `copias/banco_de_pruebas_etapa_10/`. Las herramientas de esa carpeta llevan escrita la ruta de la carpeta temporal de su sesión.
- El brazo UR5e se descarga en `brazos/` (no va a GitHub, como `menagerie`). Herramientas de medida de las etapas 6 a 8 en `copias/banco_de_pruebas_etapas_6_a_8/`: `todo.py TEMA LETRA` ejecuta un cuaderno resuelto y lo enseña entero, y `malas.py` prueba respuestas malas. Llevan escrita la ruta de la carpeta temporal de su sesión.
- Actualiza estas líneas al terminar cada tema.
