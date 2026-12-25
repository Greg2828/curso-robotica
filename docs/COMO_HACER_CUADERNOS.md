# Cómo se hace un cuaderno del curso

Normas para Claude Code. El modelo que hay que imitar es el tema 0.1: lee sus dos cuadernos y `etapa-0/0.1/generar_cuadernos.py` antes de escribir otro.

## Dos cuadernos por tema

- **P, práctica:** se ve el resultado, se mueve o entrena la mano y se mide. Al final calcula e imprime el hito.
- **C, ciencia:** explica qué ha pasado al nivel de un ingeniero, bajando hasta el álgebra o el cálculo más elemental.
- Los entrenamientos largos van en un cuaderno aparte, conectado al P, que guarda su progreso y se puede reanudar.
- Nombres: `etapa-N/N.M/PN.M_titulo.ipynb`, `CN.M_titulo.ipynb` y `generar_cuadernos.py`.

## Antes de escribir

1. Lee la fila del tema en `docs/INDICE_MAESTRO.md`: práctica, ciencia, hito y «Se apoya en».
2. Usa solo ideas de temas anteriores y presenta dos nuevas como mucho. Si falta una idea, díselo a gregori; no la cueles.
3. Prueba primero la simulación en un programa corto. El texto se escribe con cifras medidas, no supuestas.

## Cómo se enseña

- De arriba abajo: ver el resultado, intuición, matemáticas y código línea a línea.
- Castellano de España. Cada término y cada símbolo se explica desde cero, con un ejemplo cotidiano, la primera vez que sale.
- Cuadernos largos y completos, uno por tema. Sin ejercicios ni preguntas al final, salvo que gregori los pida.
- Di qué está simplificado y qué no se ha comprobado.
- Símbolos ya presentados: `s_{t+1} = f(s_t, a_t)`. El «mundo» es `f`; la «mente» es quien elige `a_t`.
- **Eje del curso: la relación cámara-mano.** La mano aprende sobre sí misma viéndose, y después usa ese conocimiento para actuar sobre el mundo. Desde el tema 0.1, todo cuaderno P incluye la sección «Lo que ve la mano»: compara orden, sensor y cámara con cifras medidas, y dice qué no ve la cámara (oclusiones, límites del método).
- Todo cuaderno C relaciona su ciencia con la cámara cuando haya un vínculo natural (por ejemplo, en 0.2 el color como tres números). No lo fuerces cuando no lo haya.
- Desde el tema 2.5, todo cuaderno P incluye además la sección «La mente del robot» con las cinco preguntas del índice, respondidas con pruebas hechas a la red. Di también dónde falla la comparación con un bebé.
- Didáctica para quien empieza de cero: cada cuaderno abre con «Qué vas a hacer hoy»; antes de cada celda, qué se va a ver; después, «Qué acabas de ver»; dibujos de texto cuando ayuden; un recuadro «Para recordar» al final de cada apartado largo; los errores típicos se provocan a propósito en celdas marcadas con ⚠️.

## Forma del cuaderno

- Celda 1, «Preparar el taller», plegada: instala, descarga la mano y define las funciones comunes. Las demás son cortas.
- Al final, una tabla explica el código línea a línea.
- Se entrega ejecutado, con resultados guardados en todas las celdas menos la 1.
- Versiones fijas: MuJoCo 4.2.0, mediapy 1.2.7 y Menagerie `0b8773ab17a2472e819ac366cd9f73d4df352435`.
- Debe funcionar igual en Colab y en la Raspberry. Nada de rutas propias de esta máquina.

## Datos ya medidos (MuJoCo 4.2.0, mano LEAP derecha)

- 16 motores. Un paso dura 0,002 segundos.
- Índice con orden de 60 grados: llega a 71,1 como máximo y se queda en 59,1.
- Error de reposo del índice entre 0 y 90 grados: 1,5 grados como mucho.
- El pulgar (`th_mcp`) choca pasados unos 84 grados; el tope del curso es 75.
- Con pasos de 30 milésimas o más, la simulación explota.
- La palma mira hacia `-z` en su propio marco y hacia arriba en la escena.
- El modelo no trae cámara ni tacto: hay que añadirlos.
- Dibujar con mallas es lento sin GPU. Las formas de colisión (grupo 0) son mucho más rápidas.
- Tras `mj_resetData`, llama a `mj_forward` antes de hacer una foto.
- Las roscas se hacen con bisagra, deslizador e igualdad entre ambos, con `armature` 0,001.
- Orden de los 16 motores: índice, corazón, anular (`mcp` nudillo, `rot` lado, `pip` medio, `dip` punta) y pulgar (`cmc` base, `axl` giro, `mcp` nudillo, `ipl` punta). `rot` positivo aparta el dedo del pulgar.
- Posturas sin choques (puño `[90, 0, 80, 50]` por dedo y pulgar `[10, 80, 40, 40]`): cada motor queda a 1,5 grados como mucho de su orden.
- Puño apretado (`[90, 0, 90, 70]`): la yema choca con la palma y el nudillo se queda 7,8 grados corto. Sin gravedad, casi igual: es el choque, no el peso.
- `rot` del índice a +25 choca con el corazón estirado (se queda en 16,2). Con el corazón doblado, no choca.
- Una orden de 60 sin pasar a radianes lleva el nudillo a su tope: 127,9 grados.
- **Cámara del curso, desde 0.1** (el ojo de la mano): `lookat [-0.03, -0.03, 0.12]`, distancia 0,42, acimut 160, elevación -35, 480 × 360 píxeles.
- **Pegatinas de las yemas** (geometrías `if_tip`, `mf_tip`, `rf_tip`, `th_tip`, con `matid = -1`): índice `[1, 0,05, 0,05]`, corazón `[0,05, 0,9, 0,05]`, anular `[0,9, 0,05, 0,9]`, pulgar `[1, 0,85, 0]`. El buscador por proporciones de color (función `es_del_color`) da el centro de cada yema visible a menos de 1 píxel del verdadero, comprobado con la imagen de segmentación. Naranja y amarillo se confundían en sombra: no los uses juntos.
- Índice visto por la cámara (columna, fila) con orden 0, 30, 60 y 90: (336, 284), (336, 205), (310, 115), (275, 61). En el rebote a 60 la yema sube hasta la fila 83.
- En el puño, la cámara ve el pulgar, 34 píxeles del índice y nada del corazón ni del anular (oclusión).
- Reconocer la postura comparando fotos (media de restas sin signo, en enteros): 30 de 30 aciertos con los motores movidos hasta 5 grados, en tres juegos de posturas. Siempre contesta, también ante posturas que no conoce.
- Una foto cuesta entre 350 y 500 pasos de física en la Raspberry. Píxel central de la yema roja: `[255, 19, 19]`; en sombra, `[192, 10, 10]`.
- Restar fotos sin `astype(int)` da la vuelta como un cuentakilómetros (51 − 255 sale 52).
- Buscador de yemas en Python puro (dos bucles, `imagen[fila, columna]` con `int`): unos 130 ms por foto en la Raspberry, frente a 2,6 ms el de NumPy (unas 50 veces más lento). Da exactamente el mismo centro. Con `tolist()` bajaría a unos 14 ms, pero no se enseña aún.
- Primer paso del índice ordenado a 60: 0 → 1,531183 grados, velocidad 765,59 grados/s, igual que `qvel`. Fotos a los 10 y 20 pasos: filas 212 y 102 (−5500 filas/s; sensor 1558 grados/s).
- Recta fila → ángulo con los puntos (205; 28,6) y (115; 59,1), 0,339 grados por fila: error menor de 1 grado entre 15 y 60 grados; +3,3 a 0, −4,1 a 75 y −12,4 a 90.
- Las celdas que fallan a propósito llevan la etiqueta `raises-exception`, para que el ejecutor siga adelante.

## Cuaderno Py (Python)

- Py0.1 enseña el Python de P0.1 desde cero y después ejecuta el taller partido en trozos (un bloque o una función por celda), cada uno con una tabla que explica todas sus líneas. `generar_python.py` comprueba que cada trozo tiene su explicación: si se añade una función al taller, el programa se para hasta que se escriba.
- Cada apartado numerado de un cuaderno Py lleva un recuadro «Para qué te servirá» (diccionario `CONTEXTO` de `generar_python.py`): la intuición de para qué sirve la herramienta y los temas concretos del índice donde vuelve a salir. Si se cambia el índice, revisa que esos números de tema sigan siendo ciertos. Los adelantos solo usan lo ya enseñado en el cuaderno.
- Los ejercicios llevan `...` donde va la respuesta, para que la celda se ejecute sin error y diga «Todavía no». Las soluciones van en un bloque `<details>`, y se comprueban ejecutándolas antes de entregar.

## Comprobar antes de entregar

1. Genera los `.ipynb` con su programa.
2. Ejecútalos enteros con `herramientas/ejecutar_cuaderno.py` y guarda los resultados con `herramientas/entregar_cuaderno.py`.
3. Compara cada cifra del texto con la salida real.
4. Comprueba que el hito se supera con casos no vistos al entrenar. Si no se supera, dilo; no rebajes el hito en silencio.
5. Actualiza «Estado» en `CLAUDE.md` y, si cambia el índice, rehaz su página con `herramientas/publicar_indice.py` y súbela a su artefacto (ver `CLAUDE.md`).
