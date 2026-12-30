# Cómo se hace un cuaderno del curso

Normas para Claude Code. El modelo que hay que imitar es el tema 0.3: lee sus tres cuadernos y `etapa-0/0.3/generar_cuadernos.py` antes de escribir otro.

## Los cuadernos de un tema, en el orden en que se estudian

- **P, práctica:** se ve el resultado, se mueve o entrena la mano y se mide. Al final calcula e imprime el hito.
- **Py, Python** (en la etapa 0): las piezas de Python que acaban de salir en P, con calma y con muchos ejercicios, en ratos de una hora como mucho. Ver «Cuadernos Py».
- **El orden depende de qué hace falta antes.** En 0.1, 0.2 y 0.3 se empieza por P. En 0.4 y 0.5 se empieza por Py, porque P se apoya en leer errores y en NumPy.
- **En la etapa 1 no hay Py:** el orden es P y C. La pieza de Python que falte se explica donde sale.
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
- Cuadernos completos, pero partidos en ratos: di al principio cuánto se tarda y dónde se puede parar.
- **Ejercicios «✏ Tu turno»**, aprobados por gregori el 26-12-2026: entre 2 y 6 por cuaderno, cortos, con corrector (`comprueba`), pista y solución escondidas, justo después de la idea que practican. El hito tiene que exigir algo hecho por el alumno: que no se supere solo con pulsar ▶. La excepción es P0.1, que no pide programar.
- **«¿Te acuerdas?»** al empezar cada cuaderno, menos P0.1 y Py0.1: tres preguntas de cuadernos anteriores con la respuesta escondida (`recuerda`).
- El apartado «Por dentro», con el código de la celda del taller, es de consulta: dilo siempre.
- No escribas «falla por suerte», «ninguna la ha visto» y frases así sin comprobarlo con los datos.
- Di qué está simplificado y qué no se ha comprobado.
- Símbolos ya presentados: `s_{t+1} = f(s_t, a_t)`. El «mundo» es `f`; la «mente» es quien elige `a_t`.
- **Eje del curso: la relación cámara-mano.** La mano aprende sobre sí misma viéndose, y después usa ese conocimiento para actuar sobre el mundo. Desde el tema 0.1, todo cuaderno P incluye la sección «Lo que ve la mano»: compara orden, sensor y cámara con cifras medidas, y dice qué no ve la cámara (oclusiones, límites del método).
- Todo cuaderno C relaciona su ciencia con la cámara cuando haya un vínculo natural (por ejemplo, en 0.2 el color como tres números). No lo fuerces cuando no lo haya.
- Desde el tema 2.5, todo cuaderno P incluye además la sección «La mente del robot» con las cinco preguntas del índice, respondidas con pruebas hechas a la red. Di también dónde falla la comparación con un bebé.
- Didáctica para quien empieza de cero: cada cuaderno abre con «Qué vas a hacer hoy»; antes de cada celda, qué se va a ver; después, «Qué acabas de ver»; dibujos de texto cuando ayuden; un recuadro «Para recordar» al final de cada apartado largo; los errores típicos se provocan a propósito en celdas marcadas con ⚠️.

## Forma del cuaderno

- Celda 1, «Preparar el taller», plegada: instala, descarga la mano y define las funciones comunes. Las demás son cortas.
- Al final, una tabla explica el código línea a línea.
- Se entrega ejecutado, con resultados guardados en todas las celdas menos la 1 y los ejercicios, que van sin estrenar.
- **Piezas comunes en `herramientas/cuaderno.py`:** el taller (`TALLER`, y `DIECISEIS` desde 0.2), el corrector (`CORRECTOR`), y las funciones `md`, `code`, `turno`, `con_huecos`, `recuerda` y `terminar`. Cada tema las importa; no copies el taller en cada programa. Si cambias ahí el taller, regenera todos los cuadernos.
- **Instalar con `!{sys.executable} -m pip`**, no con `!pip`: en VS Code, sin el entorno activado, `!pip` es el del sistema y sale un error rojo (`externally-managed-environment`).
- **Piezas de la etapa 1 en `etapa-1/comun.py`:** se suman detrás de `TALLER`, en este orden: `MUNDOS` (abrir mundos propios, `foto`, `limpio`), `CUBO`, `CARRIL`, `PENDULO`, `DE_LADO` y `MUELLE`. Cada bloque recoge lo que el alumno ya escribió en un cuaderno anterior. Si cambias uno, regenera los cuadernos que lo llevan.
- **`limpio(cosa, decimales)`** prepara un resultado para `comprueba`: redondea, pasa las tablas a listas y deja `...` si el ejercicio está sin hacer. Hace falta porque `turno` sustituye **toda** línea que contenga `...`: no pongas tres puntos en otras líneas de la celda, salvo en `is ...` o `is not ...`.
- **Si un ejercicio abre otro mundo**, el siguiente que use la mano tiene que volver a ella (`volver_a_la_mano` o `mirar_de_lado`).
- **Lo que solo sea dibujo en un mundo** (metas, rayas, marcas) lleva `contype="0" conaffinity="0"`. Si no, las cosas chocan con ello. Mira siempre los fotogramas de los vídeos: el hito no se entera.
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
- Sin `astype(int)`, la regla del rojo deja pasar 14.575 píxeles en lugar de 1.510, sin ningún mensaje de error. Con dos yemas rojas, `buscar_yema` da el punto medio entre las dos, que cae en el suelo.
- Llevar la yema del índice a la fila 150 (P0.1, apartado 7, y proyecto de Py0.5b; semilla 1): la mejor de 20 órdenes al azar entre 15 y 60 grados queda a 4 filas. Con la recta aprendida de esos mismos 20 intentos (0,3265 grados por fila), las metas entre 130 y 220 salen a 1 fila como mucho; fuera de lo practicado (75 y 275) falla 11 y 6 filas. Antes de aprender, con órdenes al azar, falla 44 filas de media en las cinco metas del examen de P0.1. Con 2 o 3 intentos ya acierta a 2 filas; con uno solo, no.
- **Buscador verde sin `int(...)`** (paciente 3 de P0.4): acepta 15.502 píxeles en lugar de 1.423, porque la piel de la mano, por ejemplo `[167, 185, 214]`, pasa la regla al desbordarse (167 × 2 = 334 → 78). Con la mano abierta da (305, 195) en vez de (390, 268), y en el puño «ve» un corazón que está tapado. Solo avisa con un `RuntimeWarning`.
- Orden sin pasar a radianes con la postura «victoria»: los motores con orden 0 quedan bien y los demás van al tope o chocan. Con `range(15)`, el único que falla es la punta del pulgar.
- PNG devuelve la foto idéntica (60 KB). JPG ocupa 16 KB, cambia los colores y quita unos 46 de los 1.510 píxeles rojos. Con `mediapy.write_image` hay que poner `fmt="jpeg"`: la extensión del nombre no basta.
- **Tamaño y distancia:** con una cámara que mira de frente la yema, píxeles × distancia² es casi constante (3303 a 20 cm, 811 a 40, 197 a 80). Deducir así la distancia falla menos de 1 cm entre 25 y 80 cm. Con la cámara fija del curso falla 4,5 cm con el índice a 45 grados y, en el puño, dice 221 cm en vez de 44, porque la yema está medio tapada.
- **Retrato de los 16 motores** (barrido de 10 posturas cada uno, con los demás a 0; unos 8 segundos). No llegan 7: los tres «lado» (chocan con el dedo vecino y lo empujan), los tres «medio» (−24 en lugar de −29) y el nudillo del pulgar (84 de 140). Interpolando en esa tabla, 96 de 96 órdenes nuevas salen a 2 píxeles o menos.
- **El giro del pulgar no se ve** con el pulgar recto (4 píxeles en todo su recorrido). Con el nudillo del pulgar a 60, la yema va de (202, 206) a (164, 81).
- Pendiente de la fila respecto a la orden (nudillo del índice): −3,1 filas por grado hacia los 40 grados y casi 0 entre 95 y 112. La misma fila, la 57, sale con 95 y con 120 grados; la columna las distingue (269 y 246).
- Para una meta de fila con 10 recuerdos: buscar el más parecido falla hasta 24 filas; una recta ajustada entre 15 y 60 grados, 13 en los extremos; interpolar, 2 como mucho.
- **Tras `mj_step`, la foto enseña el mundo de un paso antes**: las piezas no se recolocan hasta el paso siguiente. La `foto()` de la etapa 1 llama antes a `mj_forward`. La de la etapa 0 no, y va 2 milésimas por detrás.

### Etapa 1

- **Cámara de los mundos propios:** de frente, `lookat [0, 0, 0.55]`, distancia 1,6, 3,66 milímetros por fila o columna. La columna 239,5 es x = 0. El ojo sitúa el cubo con menos de medio centímetro de error.
- **Caída de un cubo de 10 cm desde 1 m:** toca a los 0,44 s, a −4,3 m/s. Por décimas cae 5, 14,8, 24,6 y 34,4 cm. En el suelo se hunde unos 2,8 cm.
- **Velocidad con dos fotos,** según lo que las separa: 2 ms, error de 0,61 m/s; 10 ms, 0,14; 20 ms, 0,10 (lo mejor); 40 ms, 0,18; 100 ms, 0,47.
- **Simulador propio** (velocidad primero, luego posición): idéntico a MuJoCo en la caída. Con freno se separa unos 2 mm, porque MuJoCo calcula el freno de forma implícita.
- **Gravedad aprendida de una caída**, entre 300 candidatas: error medio del 0,4 %, y del 1,6 % como mucho.
- **Pesar mirando** (1 N durante 0,6 s, entre 100 g y 1 kg): error menor del 2 %. El cubo por defecto, sin `mass`, tiene 1 kg. Con tres fotos, la aceleración sale entre −916 y 916 si van a 2 ms, y entre 1,8 y 2,1 a 200 ms (la de verdad es 2).
- **Carril sin roce:** la barra a 6 mm del cubo. Si se tocan, el roce lo deja clavado.
- **Índice visto de lado** (`mirar_de_lado`): columna = 100,4 × coseno + 232,6 y fila = −97,5 × seno + 218,5. Con dos fotos acierta a 1 píxel entre 0 y 110 grados. El nudillo que deduce, (233, 219), está a 3 píxeles (4 mm) del eje real.
- **Ángulo de un péndulo mirando:** 0,13 grados de error medio con fila y columna. Colgando, solo con la fila, 4,4; en horizontal, solo con la columna, 4,1.
- **Péndulo de 40 cm:** va y vuelve en 1,27 s desde 10 grados y en 1,50 desde 90. La bola no es un punto: cuenta como un palo de 40,16 cm.
- **El motor de un dedo es un muelle con freno:** rigidez 3; freno de la articulación, 0,03 (más 0,01 en el motor). Rebote del índice con la orden 60, según el sensor y según el ojo: 12,4 y 15,3 grados. Con 0,07, 0,4 y 0,8. El ojo ve más porque la punta tiembla con las otras articulaciones.
- **Con peso en la yema** (`if_ds`), el freno justo sube: 0,07 sin nada, 0,12 con 34 g y 0,16 con 80 g.
- **Muelle de rigidez 50 y masa 0,5:** freno crítico 10; probando y perdonando 1 mm sale 9. Explota con pasos de 0,2 s o más.
- **Frenar el índice con una velocidad vieja:** con 10 ms de retraso llega; con 12 se pasa 4 grados; con 14 se descontrola. Una cámara de 30 fotos por segundo va a 33.
- Las celdas que fallan a propósito llevan la etiqueta `raises-exception`, para que el ejecutor siga adelante.

### Etapa 2

Piezas comunes en `etapa-2/comun2.py`: `CUERPO` (2.1), `AJUSTE` (2.2), `REALES` (2.3), `OJO` (2.4) y `ALBUM` (2.5). Se llama `comun2` para no chocar con `etapa-1/comun.py`, del que se usa `MUNDOS`.

- **Cuerpo:** 17 piezas, 0,746 kg. Firmas de cada motor (cuánto se mueve su yema en la foto con 15 grados): nudillos 38 a 41 píxeles, lados 15 a 17, medios 21, puntas 9 o 10. Reconocer qué motor se ha movido: 48 de 48 con gestos de 12 a 18 grados; con gestos de 4 a 28, 38 de 48, y siempre falla dentro del mismo dedo.
- **La yema, vista desde su última pieza,** no se mueve: 33,6 mm a lo largo y 1,3 a través.
- **Peso que sostiene el nudillo** con el dedo en horizontal: 0,077 N·m; con un dedal de 50 g, 0,134. Error en reposo = peso / rigidez: 4,4 grados con rigidez 1; 1,5 con 3; 0,44 con 10.
- **Frenos ajustados por separado** (rigidez 3,5): al moverse todos rebotan hasta 5,7 grados, porque están acoplados. Subiendo un 20 % solo a los que rebotan, 13 vueltas bastan. En 18 sorteos, ajustada con 4 posturas rebota hasta 2,3 grados en las nuevas, y con 12, hasta 1,6.
- **El rebote se mide respecto a hacia dónde se ha movido de verdad** (`final - diario[0]`), no hacia dónde se ordenó. Si no, la bajada por el peso cuenta como rebote y el freno sube sin fin.
- **Inercias** (mano estirada): nudillo 6,4e-4, lado 1,9e-4, medio 1,1e-4, punta 1,5e-5 kg·m². El freno 2√(k·I) sale casi igual que probando. Un control PD escrito en Python y aplicado como fuerza **explota**: el paso de 2 ms es demasiado para las puntas (menos de 1 ms).
- **Retraso dentro del control = freno negativo:** freno neto = freno − rigidez × retraso. Con 10 ms y los frenos de 2.2, tiembla 34 grados; devolviéndole `rigidez × retraso`, 0.
- **Motor real, XC330-M288-T** (hoja de datos de Robotis, consultada el 26-12-2026): 0,93 N·m y 1,80 A bloqueado a 5 V; 81 vueltas por minuto sin carga; 0,517 N·m por amperio; reductora 288,35 a 1; 23 g; 4096 pasos por vuelta; se protege a 70 °C. No da la holgura. De ahí salen 2,78 ohmios y 0,59 V por rad/s, que predicen los datos de 3,7 y 6 V. Girar 60 grados: 60 ms con motor ideal, 122 con tope de fuerza y 238 con la curva completa.
- **Retraso del ojo:** se averigua comparando cuántos motores se mueven con cuántos píxeles cambian (9 de 9 sin error). Con la suma de grados en vez del recuento, falla una foto.
- **Posturas al azar:** 3 de cada 100 chocan y un tercio queda a menos de 6 mm. `posturas_al_azar` las descarta con una copia de la mano engordada 3 mm (`se_tocan`).
- **El ojo de la mano** (desde 2.4): cámara dentro de la palma, en [-0.15, 0, 0.40] del mundo, mirando a [0.02, 0, 0.13], apertura 50 grados, focal 386 píxeles, centro (239,5, 179,5). Ve las cuatro yemas en todas las posturas del balbuceo.
- **Proyección:** con bolitas de 8 mm que sobresalen de la punta, 0,6 píxeles de fallo típico. Con la yema pintada, hasta 12, porque el centro de lo que se ve no es el centro de la pieza.
- **Balbuceo:** 2.000 posturas en unos 45 s, 8 MB comprimido, 724 MB de memoria como máximo. **Al guardar una foto recortada, `.copy()`**: sin él, NumPy conserva la foto entera (1 GB).
- **Llevar la yema a un píxel buscando el recuerdo más parecido:** 15 píxeles de fallo con 5 recuerdos, 2,1 con 300 y 0,8 con 2.000. Con 300 recuerdos tímidos, 17. No sirve para recuperar los ángulos: la misma yema en el mismo píxel sale con [74, 3, 1, 22] y con [24, 3, 65, 2].
- En los ejercicios, los `...` solo pueden ir en las líneas que se resuelven (o en `is ...` / `is not ...`). Ni en un `print` ni en otra comparación.

### Etapa 3

Piezas comunes en `etapa-3/comun3.py`: `DOS_MANOS` (3.1), `MEMORIA`, `HECHO`, `RECTAS` (3.2), `CIERRE` (3.4), `ANTORCHA` (3.5: PyTorch y las yemas en milímetros), `PLANO` (3.6), `GEOMETRIA` (3.7), `DESNUDA` (3.8), `CIRUGIA` (3.9), `RED_ABIERTA` (3.10) y `HOSPITAL` (3.11). Van detrás de `TALLER`, `DIECISEIS`, `MUNDOS`, `CUERPO`, `AJUSTE`, `OJO` y `ALBUM`, y lo propio de cada cuaderno, en su `EXTRA`.

- **El álbum:** `leer_album()` lo busca en `datos/balbuceo.npz`, y si no está lo rehace con la semilla 0 (45 s). Para probar deprisa, `CURSO_ALBUM=/ruta/balbuceo.npz` lo copia a la carpeta provisional.
- **`hecho(funcion, ...)`, `respuesta_de(funcion, ...)` y `numeros(cosa, decimales)`** (bloque `HECHO`) evitan que las celdas se rompan si falta un ejercicio. Un `...` en `else ...,` o en un `print` cuenta como hueco y desbarata la solución: la guarda se escribe `if a is ...: return ...`, en una línea.
- **¿Cuál es la mía? (3.1):** 12 instantes bastan; 50 de 50. Hay que contar con «ninguna»: sin esa opción, 40 de 50. Correlación entre gesto y píxeles: 0,87 la propia y −0,20 la otra.
- **Recta (3.2):** del motor de lado a la columna, −1,65 píxeles por grado, 2,4 de error frente a 7,2 de la media. Un dato falso entre 30 lleva el error a 9,4.
- **Bajar la cuesta (3.3):** con los datos puestos en desviaciones, unos 50 pasos; sin ponerlos, unos 197.000. El paso máximo de la recta es 0,0569.
- **Red a mano (3.4):** cerrar un dedo hace subir la yema en la foto y luego bajar (fila 86, 67 y 258). Recta, 23 píxeles; dos codos puestos a mano, 5,8; red de 12 codos, 1 o 2.
- **De la orden al sitio (3.5):** 500 balbuceos con `balbucear_midiendo`, 4 s. Red de 64 neuronas, 0,7 a 0,9 mm; recuerdo más parecido, 7; rectas, 8,7. Una red para los 16 motores a la vez, 3,5. Según los balbuceos: 15, 12 mm; 60, 2,7; 125, 1,6; 250, 0,9; 1.500, 0,4. Cuatro hilos no van más rápido que uno en redes tan pequeñas.
- **Sobreajuste (C3.5):** 100 medidas con 6 mm de temblor, dos capas de 128: lo mejor en la época 12 (5,4 mm) y 10 al final. Con freno 1, 6,6. Con 640 medidas ruidosas la red falla 2,7 mm, y el aparato que le enseñó, 9,5.
- **Geometría (3.6):** girar la yema alrededor de cada articulación, de la última a la primera, coincide con MuJoCo con milésimas de milímetro. Con la mano estirada, todos los ejes caen en x, y o z. **MuJoCo mide en metros**, y el curso, en milímetros.
- **Ir a un punto (3.7):** con `lstsq` y un tope de 20 grados por vuelta, 15 vueltas llegan siempre. En la mano, 1,8 mm por el peso; corrigiendo dos veces con los sensores, 0. **Mirándose:** tabla de 2 × 4 medida con gestos de 6 grados. Si se mide una sola vez se pierde en metas lejanas; midiéndola cada 3 gestos, menos de 1 píxel en 12 gestos. Con el ojo movido 3 cm, el plano y la fórmula fallan 32 píxeles, y mirándose, 0,1.
- **Dedo casi estirado (C3.7):** 10 mm hacia atrás piden giros de 319 grados con las articulaciones a 1 grado.
- **Ver sin pegatinas (3.8):** fotos de 64 × 48 en gris, sin sombras ni reflejos, unos 15 ms cada una contando la física. Red convolucional de 12, 24 y 48 filtros: 2,8 mm con un dedo (900 fotos; 11 s de fotos y 10 de entrenamiento) y 3,3 a 3,5 con la mano (2.100 fotos; 28 s y 21 s). Con 0,6 de luz, 19 mm; con luces variadas al entrenar, 10. Ojo movido 5 mm, 21. Suelo blanco, 290 (76 si se entrenó con luces variadas: mejora de rebote, pero sigue fallando).
- **Una red normal acierta igual** que la convolucional si nada se mueve de sitio (2,8 y 3,4 mm). La diferencia sale en el experimento de la media foto: entrenadas con la yema a la izquierda, a la derecha fallan 21 píxeles la normal (98.498 mandos) y 0,2 la convolucional (1.825).
- **Cambio secreto de un hueso (3.9):** alarma a partir de 5 errores típicos. En 40 comprobaciones sanas, el máximo fue 3,5; con un hueso cambiado un 10 %, 19 o más. 20 de 20 operaciones bien identificadas con 40 gestos, y un 3 % de error como mucho. No acortar el último hueso del pulgar: la yema se mete en la pieza y el ojo ve otra cosa. Si se mueve el ojo, saltan los cuatro dedos.
- **Los tres huesos a la vez (C3.9):** dos pasos de Gauss y Newton. Con el dedo siempre estirado no se distinguen (parecido entre columnas de 1,000) y sale un disparate.
- **Dentro de la red (3.10):** con 16 neuronas, la articulación de la punta se lee con 1,2 mm; en las órdenes, 4,9; en la red sin entrenar, 6,0 (3,1 con otra semilla). **Con 64 neuronas al azar ya se lee con 1,4, y con 256, con 0,8:** hay que usar una red estrecha y poner siempre los controles. La tabla de efectos que lleva dentro se parece a la geométrica en 0,98.
- **Averías (3.11):** paso de 0,2 a 0,5; de 4e-6 a 2e-5; sesgos de −14 a −9; sin normalizar; 10 a 18 ejemplos. Las cinco reglas aciertan 48 de 48.
- **Tiempo de máquina en la Raspberry** (todas las celdas seguidas, ya resueltas): P3.8, 2 minutos, él solo; con otros dos a la vez, C3.9 tardó 16 s, P3.9 36 s y P3.11 40 s. Los demás no se han cronometrado uno a uno.

### Etapa 4

Piezas comunes en `etapa-4/comun4.py`: `TACTO` (4.1: `montar_tacto(cosas)`, `afinar`, `newtons`), `BANDEJA` (4.1 y 4.2) y `AUTOTOQUE` (4.3). La lámina (4.4), la balda (4.5) y la pelota (4.6) están en el `EXTRA` de su cuaderno.

- **El tacto en MuJoCo:** sensor `mjSENS_TOUCH` en un `site` esférico que envuelve la yema; suma las fuerzas normales. Para la parte de lado, `mj_contactForce`. `mjSENS_TACTILE` y `mjSENS_CONTACT` existen en 4.2.0, sin probar.
- **Que los contactos no tiemblen:** en lo que toca la mano, `priority=1` o más y `solref=[0.004, 1]`. Sin eso, 1 pesada de cada 100 fallaba hasta un 30 %. El rozamiento que cuenta es el de quien tiene la prioridad; si no, MuJoCo coge el mayor.
- **`mj_setConst(modelo, datos)` pone a cero los datos:** se le pasa un `mujoco.MjData(modelo)` de usar y tirar. Tras cambiar solo `body_mass` hay que llamarlo y cambiar también la inercia; si no, la cosa pesa mal.
- **Pesar (4.1):** postura `[35,0,30,20]*3+[60,70,60,20]`, con las cuatro yemas a la misma altura. La suma de las cuatro es el peso, con un 0,16 % de error como mucho en 300 casos. Aprendiendo con 8 pesas en sitios distintos, 0,4 %; siempre en el centro, 24,6 % en otros sitios. El mismo cubo con 30 o con 150 gramos se ve igual (1 píxel).
- **Filtros (4.2):** temblor de 8 g, 100 lecturas por segundo. Media de 4, 9 y 16: 2,1, 3,1 y 4,0 veces más quieto, y 17, 40 y 72 ms tarde. Kalman con sorpresa (límite 4), 6,8 veces y sin retraso; sin sorpresa, 122 ms. Una sola lectura loca lo engaña.
- **Autotoque (4.3):** una yema perdona unos 10 mm de puntería. Con luz basta el ojo. A oscuras, media de cinco golpes: sin corregir, 32 mm; ojo, 5; tacto, 11 a 12; los dos, 3,3 a 3,5. El tacto solo no aprende nada si no llega a tocar. **La duda del tacto se pone en 12 mm y no en los 5 medidos**, porque sus errores no son independientes. Citas con el pulgar retorcido: se descartan (`pulgar[2] < 60`, `pulgar[3] < 45`).
- **Resbalar (4.4):** lámina sobre la yema del índice, con 1 N y tirando a 1 cm/s. El ángulo medido coincide con la teoría con menos de 0,5 grados entre 7 y 45 grados. Hace falta un freno vertical de 0,5 en la lámina: sin él salta y sale volando. El tacto avisa 0,4 a 0,5 mm antes que el ojo. En los mundos de C4.4, `cone="elliptic"`.
- **Apretar (4.5):** el dedo tiene que ir **curvado** (`[5,0,40,40]`). Casi vertical, la yema es durísima (2 N por milímetro) y no hay quien la controle. Rigidez de la yema: motores a 3,5, unos 0,6 N/mm; a 1,0, unos 0,16. Con ganancia 1 (mm por newton, 100 veces por segundo), el duro tiembla contra la mesa y el blando no. Con tope de 0,2 mm por paso, el golpe al llegar baja de 2,3 a 1,1 N. Siguiendo una balda que se mueve 3 mm cada 3 s: entre 0,91 y 1,08 N con mesa, esponja y globo. Con 5 mm cada 3 s, la mesa se le escapa.
- **Límite de la ganancia (C4.5):** rigidez × ganancia menor que 2 sin retraso; 1 con una centésima; 0,61 con dos. Ese 0,61 explica el temblor del dedo duro.
- **Un cristal de color tiñe la yema** y `yemas_de` la pierde. Con cristal casi transparente también se mueve el centro. Es mejor pintar una marca azul opaca en la cosa y buscar esa.
- **El mapa interior (4.6):** 1.200 intentos y 18 vueltas. Tres cosas marcaron la diferencia: apuntar **en qué cierre** toca cada yema y no solo si toca; **fijar la vista** (un recorte de 64 × 48 del hueco de delante, en vez de la foto entera encogida); y que en uno de cada diez intentos **no haya pelota**, porque si no, ante una foto vacía se inventa contactos. Resultado: avisa en 94 a 97 de cada 100 contactos y calla en 97 a 99 de cada 100 que no lo son.
- **Cuántos números (4.6):** tres semillas de cada. Con uno, 1,8 a 2,6 yemas mal de cada 100; con dos, 1,2 a 1,4; con ocho, alrededor de 1. **Con una sola semilla y la foto encogida salió al revés:** estas comparaciones hay que repetirlas siempre.
- **La forma del mapa (4.6):** una estrella con un brazo por dedo, y aparte lo que no se toca. Dos pelotas a menos de 12 mm pero de dedos distintos quedan a 0,7 a 0,9 (1 es lo normal); dos a 30 o 40 mm del mismo dedo, a 0,25 a 0,4. Se repite en las tres semillas, aunque girado.
- **Tiempo de máquina en la Raspberry:** todos por debajo de un minuto, salvo P4.6, de dos a tres minutos.

### Etapa 5

Piezas en `etapa-5/comun5.py`: `TIMBRE` (5.1), `MANDO` (5.2), `CRISTAL` (5.3 en adelante), `MANOS` (muchas mesas a la vez con `mujoco.rollout`), `CASILLAS` (5.4), `PRACTICA` (lo de P5.5 resuelto), `PPO` (lo de P5.6 resuelto), `APRENDIZ` (PPO en una pieza, desde 5.9), `A_LA_VEZ` (una tarea por núcleo) y `SAC` (lo de P5.7 resuelto). Hace falta `gymnasium` 1.4.0, instalado en `.venv`; P5.3 lo instala solo si falta.

- **5.1.** 10 ms por intento sin foto; 300 intentos con foto, 6–10 s. Al azar acierta 4 de cada 100. La semilla 55 está elegida para que se vea la lección, y el texto lo dice.
- **5.2.** 40 ms por intento. El ojo falla 0,4°. Sin explorar, unas manos salen bien y otras muy mal (de nueve, 4 por encima de 7°): por eso el hito usa **dos** manos (semillas 522 y 523). Con una sola se superaba sin explorar.
- **5.3.** El ojo falla 0,67 mm de media y 2,8 como mucho; una foto, 7,5 ms. La regla a mano acierta unas 75 de cada 100; otras cinco reglas, entre 23 y 58.
- **5.4.** 4 × 4 casillas de 24 mm con el cubo de 24 mm. Con 5 × 5 de 18 mm la física solo cumplía 6 de cada 10 veces. Las 960 pruebas, medio segundo. 20 de 960 resbalan. 150 de las 240 situaciones no tienen arreglo. El movimiento tiene que ser continuo: a saltos, fallaba 57 de 180.
- **5.5.** Salida del dedo en −21 mm: a −24 se atasca 1 de cada 12 semillas sin tocar el cubo, y a −30, 1 de 2. Atrevimiento 0,25: con 0,5 no pasa de lo que consigue un gesto fijo. El **mejor gesto fijo** (de 49) deja el cubo a 14,2 mm: es el listón del hito. La red, entre 4,2 y 10,4 mm en 16 semillas. Restar la media no se nota, porque el premio ya trae signo. Sin sumar lo que viene después (`PACIENCIA` 0), 48–55 aciertos de cada 100 y casi no corrige de lado; como aun así superaba el listón, el hito comprueba esa cuenta aparte. La red recién nacida necesita también el sesgo a cero, o empuja hacia un lado de nacimiento.
- **5.6.** 150 tandas (4.800 intentos), 36 s: entre 182 y 196 de 200 en ocho semillas. Con 100 tandas alguna baja de 160. Sin tope, 1–73. Sin la que opina, 166–191: ayuda poco. En C5.6, el peligro de exprimir se ve decidiendo cinco números a la vez, no uno.
- **5.7.** SAC sin segunda red: 800 intentos, 50 s, 177–186 de 200; PPO con los mismos 800, 67. PPO llega a 160 entre los 1.900 y los 2.900 intentos; SAC, entre 200 y 640. Sin copia lenta, 0–54 de cada 100. La segunda red no se nota (86–92 con y sin ella).
- **5.8.** 25 tandas (800 intentos), aciertos de 200, semillas 1 a 8. Normal: 93, 37, 42, 63, 76, 71, 44, 78 (media 63). Sin la que opina: 60, y el intervalo (−28 a 20) dice «no se sabe». Con tope 0,3 en vez de 0,2: 100, intervalo 15 a 57. Con las semillas 9 a 16 ninguna de las dos se distingue; con las 16 juntas, la del tope sí (10 a 48). Con ocho semillas y sin diferencia real, 90 de cada 100 estudios dicen «no se sabe». Promediar ocho manos sale peor que la peor de ellas (22). Los 24 entrenamientos, unos 2 minutos y medio.
- **5.9.** Salida −30. En 640 intentos, la curiosa descubre de 237 a 334 efectos (casillas de 6 mm); el azar, de 171 a 197. Con la lamparita: la sorpresa se queda en la esquina el 87 % del tiempo; el desacuerdo de cuatro adivinas, el 1 %. Premiar el **progreso** de la que adivina salió peor (21 a 100 efectos). Premio y curiosidad juntos, 60 tandas, ocho semillas: solo premio, 13 a 183 (media 127); curiosidad fija (0,05), 77 a 181 (137); **curiosidad que se apaga en 30 tandas, 151 a 185 (170)**.
- **5.10.** 60 tandas, atrevimiento 0,25 y salida −21: una mano sana saca de 137 a 187 en nueve semillas; por eso el hito pide 120. Descartado como paciente: premiar solo al llegar (175: aprende igual) y un cansancio de 0,1 (150). Sin ver «de lado» todavía acierta la mitad. Con un ojo en espejo desde el principio, 151 a 171.
- **5.11.** El cubo se escapa cuando el dedo lo pellizca (hasta 48 mm de golpe): el error a un paso ronda los 5 mm cuando se mueve. Planificar solo con el modelo (caminos al azar o CEM) se queda en 35 a 60 de cada 100 aun con 1.200 intentos. SAC con 320 intentos, media de seis semillas: sin ensayar, 126; cambiando la meta, 168; cambiando meta y acción, 160; lo mismo con filtro de duda, 165. **Lo que sirve es la meta.** Encadenando 25 pasos imaginados se acierta igual que diciendo «el cubo no se mueve» (29 y 31 mm); mirando en cada paso, 1,6.
- **Tiempo de máquina:** varios cuadernos P tardan de 2 a 5 minutos en total. `a_la_vez()` reparte los entrenamientos entre los núcleos, y cada celda larga avisa en el texto.
- **Cuidado con comparar curados:** si a varias averías se les cambia la pieza mala y se entrenan con la misma semilla, sale el **mismo** número en todas, porque son el mismo entrenamiento. Semillas distintas.

### Etapa 6

Piezas en `etapa-6/comun6.py`: `PALMA` (la mano con un cubo suelto; `girada()` cambia la gravedad en vez de mover la mano), `AGARRES` (6.2), `VARIADAS` (cada mano con su cubo; modelo ligero de 5 MB en vez de 48), `NUBE` (aprender una postura con cubos sorteados), `SOPESAR` (6.4), `GIRO` (el baile de 6.6) y `RECUERDA` (la red con memoria de P6.4, resuelta).

- **Memoria.** Cada mano de `Variadas` ocupa 5 MB. Cuatro procesos con 256 manos llenan los 8 GB y la Raspberry se arrastra. Mejor un proceso con cuatro hilos: rinde lo mismo.
- **Al cambiar el peso de un cuerpo** en un modelo ya compilado hay que llamar a `mj_setConst`. Sin eso, los cubos salen volando.
- **6.1.** El modelo LEAP trae los motores sin tope y aprieta con 60 N: se le pone 0,5 N·m. La nube tiene que **encogerse**, y el hito lo comprueba; si no, una respuesta mala colaba.
- **6.2.** Predecir qué agarre aguanta más solo con la geometría acierta 79 de cada 100 parejas; contando lo que aprieta cada dedo, de 82 a 85.
- **6.3.** Cuatro semillas, empujones de 4 N; de cada 100 cubos de todo tipo aguantan 78 (60 a 96) si practica siempre con el mismo, 94 (79 a 100) con cubos variados y 97 (94 a 99) con variados y empujones. Con una sola semilla la conclusión sale al revés a veces.
- **6.4.** Saber el peso y el roce **no** sirve para elegir cuánto apretar: con la mano que lo sabe todo la nota sube de 0,51 a 0,54. Por eso el cuaderno busca cajas vacías: por cada 100 cajas, la mano sin memoria pierde unos 75 euros, y con memoria, 24. El peso lo notan los motores; el roce, el ojo; la piel, casi nada con la mano floja. La mano **abre** al final: si no, la última mirada ya chiva la respuesta y la memoria no hace falta. Cada mirada se normaliza con las de su mismo instante.
- **6.5.** Con el cubo fácil, 64, 256 y 1024 manos acaban igual, y a veces mal (según la semilla, de 29 a 100): más de la mitad empata con la nota máxima y «las mejores» se eligen a ciegas. Con un cubo de roce 0,06, 400 g y empujones de 4 N, bastan 64 manos: el cubo de siempre, 100 en seis semillas; el difícil, de 98 a 100 en cinco y 59 en una. **Mira siempre cuántas empatan arriba.**
- **6.7.** Afinar los 113 números a la vez, con un intento por candidata, empeora (85, 84 y 78 metas de cada 100). Tres mandos (freno, prisa y amplitud) con 20 intentos por candidata, sí. El freno solo ya lleva de 15 a más de 80: es la rival con la que hay que compararse.
- **6.6.** Un baile de 48 números (centro, seno y coseno por motor) a ciegas da la vuelta entera 2 de cada 100 veces; con 64 correcciones según lo que ve, muchas más. Desde cero, 30 vueltas de aprendizaje no dan ninguna vuelta entera, y con más se atasca según la semilla (51 de 100, y otras 94, 70, 84 y 30), porque la nube se cierra pronto. **Lo que lo arregla: volver a abrir la nube.** El cuaderno parte de `A_MEDIAS` (20 de 100) y la abre dos veces, 20 vueltas con `abre=8` y 20 con `abre=6`, con las semillas 2 y 102: 88, luego 95, y 97 en el hito. Son 11 minutos. Con las semillas 1 y 101, y solo 2 vueltas de la primera apertura, 72 y subiendo. Mejor 128 bailes distintos por vuelta que 64 repetidos dos veces (92 frente a 76). Marcha atrás el mismo baile casi no gira. Mirando su foto, 92; a ciegas, 28. **Taparle el giro del cubo no le quita nada (100 de 100)**; taparle si se va hacia los dedos la deja en 55, y de lado, en 66.
  Lo que se probó antes, sin abrir la nube: 51 vueltas y la semilla 1 dejan 51 de 100. Entrenar más lo arregla casi siempre, pero no siempre: la semilla 4 pasa de 39 a 84 entre las vueltas 63 y 94; la 2 no pasa de 71.
- **6.8.** La cuesta por lo que se aparta (gradiente × entrada) acierta el corte que más daña 28 de 30 veces; mirar el tamaño de los pesos, 12 de 30. Las preguntas sobre el roce reparten bien las respuestas entre los tres sentidos; las del peso, casi siempre motores.

### Etapa 7

Piezas en `etapa-7/comun7.py`: `MUNECA`, `MESAS`, `COGER`, `COGIDAS` y `AGUA`. La mano va en una muñeca invisible de seis motores (`ctrl`: dedos 0 a 15, muñeca 16 a 21).

- **7.2.** Sin cuidado, la mano coge con los nudillos o pellizcando con índice y pulgar: el premio tiene que mirar qué yemas tocan. Que no se cuele el diámetro de verdad en lo que ella «cree».
- **7.4.** Si practica solo con vasos fáciles se confía: hay que practicar cerca del límite.
- **7.5.** De 29 mm de error a 1,0. En C7.5, el ajuste que ignora los puntos raros corta a cinco medianas.
- **7.6.** 900 lecciones; con 600 el hito quedaba justo en 90. Con más de 30 vueltas la red se aprende de memoria la flecha del bloque cuadrado.
- **7.7.** **La maestra no puede pedir más de lo que la alumna ve.** Con una maestra que cerraba a menos de 3 mm, la alumna (foto de 64 x 48) recibía cerca del cilindro órdenes contrarias, daba la media y no cerraba nunca: 0 a 88 de cada 100. Ni más viajes ni que la maestra acabara el viaje lo arreglaron (52, 74 y 43). Con la ventana en 8 mm la maestra coge lo mismo (100, y 91 si le mueven el cilindro), y la alumna, con 16 viajes mirando y 32 conduciendo, 100, 100 y 100, y 88, 92 y 86 si se lo mueven (tres semillas).
- **7.8.** Con 2,5 palpadas sabe lo mismo que al azar con 5,5.

### Etapa 8

Piezas en `etapa-8/comun8.py`: `BRAZO`, `FICHAS`, `LLEGAR`, `MIRAR`, `VIAJAR`, `CAJAS`, `PESO`, `HONDO`, `PIEZAS` y `BANDEJA`. Orden de `qpos` y `ctrl`: brazo 0 a 5, dedos 6 a 21 (al revés que en la etapa 7). La mano va atornillada por el dorso a un UR5e, que se descarga en `brazos/`: si se pusiera en `menagerie`, la celda del taller lo borraría.

- **8.1.** Ocho posturas por sitio de la mesa, dos sin chocar. El mapa de alcance acierta en 98 de cada 100. Para ver toda la mesa hacen falta dos corros de miradores, (350, 350, 0) y (550, 250, 180): 48 fichas de 48.
- **8.2.** De viajes al azar, 4 de cada 10 se pueden hacer en línea recta; el resto va por los motores, y 3 de cada 100 pasan antes por una postura recogida (`REPOSO` o `SALIDAS[1]`). Casi todos los viajes rectos que fallan no fallan por correr: la línea pasa por donde el brazo no puede estar, e ir más despacio no los arregla (medido: del 55,2 % al 55,7 % de la mesa). A la red se le cuentan los viajes **vistos desde donde está la mano**: con los mismos 4.000 ensayos falla 7 de cada 100 en vez de 10. El freno, para ir derecho, es mal negocio: con freno 10 sigue pasando del tope y se aparta 77 mm.
- **8.3.** Las cajas son cuerpos `mocap` y se quita la fase media de choques (`mjDSBL_MIDPHASE`): las cosas fijas movidas en marcha no chocan bien. Desde 24 miradores se ve toda la mesa; las cajas imaginadas tapan las de verdad (asoman 2 mm como mucho). **La segunda muñeca no puede dar la vuelta por donde quiera**: a 180° la palma se mete en el antebrazo en 3 de cada 4 posturas. Con `cerca_de` por el camino corto en esa muñeca, 6 viajes de 116 no tenían solución, y el árbol no lo dice: sigue buscando. Por el lado largo, 1 de 196. La memoria recuerda de dos maneras (camino estirado, o los mismos sitios de en medio): de 65-75 a 75-82 de cada 100. Para ver que aprende hace falta un examen fijo; mirando los viajes según llegan no se nota.
- **8.4.** `PESO`: se quita `gravcomp`. Tres masas (codo, muñeca, mano) bastan para todo, también en marcha, si se mira la aceleración de cada **punto** y no la de cada motor. El motor va 0,2 s por detrás (freno entre fuerza: 400/2000). Los seis van igual de tarde, así que la mano no se sale del camino (7 mm), solo llega después. Hay que sopesar lejos de la mesa (`al_azar(azar, 300, 450)`): si la mano la toca al caerse, el peso sale mal hasta en 3 kilos. A 90 °/s el peor desvío es de 5,0 mm; el hito va a 70.
- **8.5.** El hito se quedaba en 19 de 20, y cada fallo tenía su motivo. Al volver de dejar una pieza, los dedos rozaban la esquina (530, −160) de la zona y tiraban 7 de cada 1.000: ahora `dejar` se retira **subiendo** (0 de 228 en esa esquina, antes 50). Y el mínimo de 40 puntos se contaba sin la tapa, así que no veía las piezas finas y lejanas. `mirar` exige que lo que ve pase de 100 mm de alto; si no, una pieza tumbada parecía una de pie de 77 mm. Moverle la pieza hacia el lado de los dedos la tira siempre: el gracioso la mueve hacia la izquierda de la mano. Hasta el triple de prisa no falla.
- **8.6.** Bandeja torcida, piezas de 50 a 65 mm (las finas se caen solas). Las reglas aciertan 100 de 100 hasta 10 grados, 62 a 15 y 42 a 20. La red son 20 pesos, sin capa escondida. Buscarlos con la nube depende de la semilla (100 y 83); imitar los 5 mejores de 24 intentos por pieza da 98 a 100 con tres semillas, en 4 vueltas de 240 intentos. Sin reglas, con los mismos intentos, 60. Una red al azar puede salir mejor que las reglas con la bandeja torcida, por suerte: hay que compararlas en la plana.

### Etapa 9

Piezas en `etapa-9/comun9.py`: `CAJON` (con la muñeca que siente), `PUERTA` y `TARRO`. Antes de pensar posturas hay que apartar el mecanismo (`poner_cajon(3000, 0)`), porque `posturas_para` lo ve como un choque.

- **9.1.** El brazo con la mano agarrada tiene una dureza de 2,2 N/mm, así que en cada paso no puede ceder más de 0,9 mm por newton (`2 / dureza`), y se nota: con 0,5 abre 10 de 10, con 1 solo 5, con 2 abre 2, con 4 ninguno. Rígida, 4 de 10. La fuerza del sensor va del brazo a la mano: se resta. Empujar es menos estable que tirar: al cerrar cede la mitad y frena en los últimos 5 cm. Con guías torcidas más de 40 grados, el tirador se le escurre.
- **9.2.** La secuencia que funciona: agarrar, tantear la manilla 10 grados (hacia el lado bueno, 14,5 N como mucho; hacia el malo, 19,8 como poco: raya en 17), girarla 30, entreabrir 40 mm tirando recto, devolver la manilla a su sitio y seguir el arco. Cada paso se cuenta **desde donde está la mano de verdad**, no desde la última orden: 5 mm, 7 partes de la flecha de antes y 3 de lo último, y más corto si pasa de 12 N. Hasta 60 grados, 53 de 56 puertas torciendo la flecha y 43 de 56 sin torcerla; haciendo caso solo a lo último (que ya son cuatro pasos), también 53. (La primera versión sumaba órdenes y cedía 0,4 mm por newton: 1 de cada 8 pasaba de 30 N, y torcer la flecha no servía de nada. Lo descubrió una respuesta mala que superaba el hito.) El hito comprueba aparte `cuanto_ha_girado`: a 60 grados el ángulo es casi 1 radián, y la división al revés da casi lo mismo. Sin frenar o entreabriendo solo 30 mm fallan de 1 a 4. El hito pide 60 grados. Empeoran: ceder 0,6, girar la mano con la puerta y aflojar los dedos para hacer gancho. La ley de la palanca no se nota con la mano entera agarrando la barra (5 N a cualquier altura): se enseña en C9.2 con una barra suelta. `foto()` de la etapa 9 tiene la cámara del lado del robot (`DESDE_FUERA`), para que la puerta no tape la mano; P9.1 se entregó con la de antes.
- **9.3.** Piezas en `TARRO`. La rosca: una bisagra y una guía unidas por `mjEQ_JOINT` (la hélice), y la tapa pegada a ellas con `mjEQ_WELD` mientras está enroscada; `la_rosca()` la suelta y la vuelve a coger, y hay que llamarla después de cada movimiento (lo hace `mano_a`). `data` lleva 12 números.
  - **La tapa resbala**: la mano gira 150 grados y la tapa, según lo dura que vaya, 155 (0,2 N·m), 136 (0,5), 80 (0,8) o 5 (1,2). El ojo lo mide con un grado de error, con dos pegatinas a 13 mm del centro.
  - **Al cerrar los dedos, la tapa suelta se corre siempre lo mismo**, unos 5,4 mm hacia delante y 5,5 de lado. Sin corregir entran 0 de 6; mirando, 6 de 6; a ciegas con la media de lo corregido, 6 de 6.
  - Tirón de 6 mm: cuenta la **media de todo el tirón**, no un instante. El brazo tiembla (15, 6, 24, 14 N…): con el pico daba por enroscadas tapas ya sueltas, y con el último instante, por sueltas tapas enroscadas. Esperar a que se calme tampoco vale, porque los dedos van resbalando y la fuerza se apaga. En 223 tirones: enroscada, 5,5 N como poco; suelta, 3,1 como mucho. Raya en 4.
  - Fallos míos que costaron horas: ir a la tapa por los motores la barría (hay que llegar por arriba: `acercarse`); soltar deprisa la tumbaba (8 de 14; despacio, 14 de 14); y si la mano se para a medio giro, hay que soltar desde **donde se ha parado**, no desde el final.
  - Al apretar, el brazo va 0,2 s por detrás: con tope 27 y siempre a 3 grados por paso, pasaba de 50 N en uno de cada siete tarros. Se arregla en `girar_mano`: seis pasos quieta para colocarse y, si nota más de 20 N, avanza la tercera parte. Queda casi siempre por debajo de 45 N; pasa de 50 en uno de cada diez tarros (hito: 9 de 10). Parar pronto no importa, porque decide el ojo.
  - Lo que sube la mano no sirve para sacar el paso de rosca (se pasa un milímetro por agarre).
- **9.4.** Piezas en `MECANISMOS`. Un mundo de mentira rápido, en NumPy: la mano atada con un muelle a algo que solo deja ir por un camino, y 5 maneras de moverse (atrás, lado, alto, ladeo, giro). La red (14 entran, 5 salen, 5445 números) contesta hacia dónde.
  - **Nadie le da la respuesta: es hacia donde acabó moviéndose.** Si no se le dice qué se le pide (abrir o cerrar), aprende la guía pero va y viene sin avanzar: 0 de 100. Con la orden, 100, y cada movimiento hacia atrás sirve de lección de cerrar.
  - La manilla se quedaba en 50: entre izquierda y derecha la red contesta la media, que es empujar recto. Dos salidas por red lo arreglan a medias (es el tema 10.6); se le da el lado, que en 9.2 ya sabe tantear.
  - Aprendiendo de uno en uno, el cajón pasa de 100 a 14 en dos vueltas de manilla. Con mil lecciones guardadas de cada uno, todo a 100. El cajón solo ya enseña la puerta (100): por dentro caen en el mismo sitio.
  - **De la imaginación a la mano sin tocar nada**, si se cumplen tres cosas: la red no puede notar en la imaginación lo que la mano no nota (los giros forzados de la muñeca); pasos de 5 mm (con 8, la mitad de las puertas a tirones); y paso más corto si pesa más de 12 N. Abrir: 15 de 15 cajones, 10 de 10 puertas, 36 de 36 manillas, 15 de 15 tapas. Cerrar: cajón y manilla, todos; la puerta queda entornada a 12 mm (topa el pestillo); la tapa falla 6 de 15, sin causa clara.
  - La manilla se da por abierta a 25 grados, como en 9.2: pasados los 30, la mano choca con algo hacia uno de los lados.
- **9.5.** Piezas en `CABEZA` (la red de 9.4 ya hecha, con `la_de_antes()`) y `COMPUERTA`. Mecanismo nuevo: la compuerta de una máquina, colgada de dos brazos iguales; sale y sube en arco.
  - Se le dice a qué se parece, con la ficha de otro: como cajón abre 74 de 100 **sin practicar**; como tapa, 0. Con la mano, 16 de 16 a la primera.
  - Intentos hasta 95 de cada 100, con 24 semillas: de cero, 3,9; sabiendo **sin repasar**, 3,3 (no se distingue); sabiendo y repasando, **1,04**; lo de dentro congelado y repasando, 1,25; la última capa nueva, 1,9; red en blanco con la libreta, 2,5; creyendo que es una tapa, 4,9.
  - Con la mano, hasta tres seguidas: repasando, 12 de 12, en 3 a 6 intentos, y 32 N el peor golpe; de cero, 1 de 10 en 20 intentos, con golpes de hasta 3647 N.
  - **Un examen con techo engaña.** Con compuertas que no daba tiempo a abrir ni tirando perfecto, la nota se quedaba rozando la meta, y «congelar» parecía desastroso (5,4 intentos). Antes de creerse una tabla: comprobar que una red muy entrenada llega a 100, y repetir con otra semilla de examen.
  - Una barra vertical no sirve para subir: la mano resbala, se sale, y encima aprende del resbalón. Lleva dos topes a -82 y +68 mm (los dedos ocupan de -72 a +58).
  - Las compuertas que pasan de la vertical dan la vuelta y hay que empujarlas: fuera (`EMPIEZA` llega a 45 grados).
  - Para mover por programa una forma que es la única de su cuerpo hay que poner `geom_sameframe` a 0; si no, MuJoCo la dibuja en el centro del cuerpo.
- **Un hito puede pasar con una respuesta mala si el mundo es simétrico** (el arco al revés de 9.5). Se arregla comparando lo que imagina con lo que hace el simulador.
- **`trozo.py`**, en la carpeta de pruebas, ejecuta un solo apartado de un cuaderno, con las definiciones de los demás y sin sus demostraciones: `python trozo.py 9.3 P 11 'range(10)=>range(3)'`. Permite medirlos a la vez y probar respuestas malas en un minuto. Un hito que sale bien en trozos puede fallar entero, si el azar se arrastra de un caso al siguiente: mejor una semilla por caso (`default_rng(9300 + vez)`), y así se repite suelto el que falle.
- **No arranques dos `generar_cuadernos.py` en el mismo segundo**: a veces eligen el mismo puerto y uno muere con `Address already in use`. No es fallo del cuaderno.
- **Textos de varios párrafos.** En `turno`, el «porque» va entre comillas simples: si el texto nuevo tiene varios párrafos, hacen falta comillas triples. `rellena.py`, en la carpeta de pruebas, lo hace solo y no guarda un archivo que no compile.

### Etapa 10 (empezada)

- **Mundo común (`MANDO` y `EXPERTO`, en `etapa-10/comun10.py`):** una sola pieza de 50 mm, en la zona de 8.5. La orden son cuatro números a 10 Hz: x, y, alto y cierra (0 a 1); hacia dónde mira la palma sale solo de x e y. Cuando ve bien, el experto acertó las 96 que se probaron, y con 8 mm de error al ver, 28 de 30. Una demostración suya: de 52 a 74 órdenes, 0,6 s de Raspberry, o 1,3 s guardando fotos de 48 × 64. Aguanta hasta el doble de prisa; a 2,5, ya no.
- **El agarre perdona mucho.** La pieza a −60 mm (más cerca) o a 50 mm hacia un lado también se coge, y queda descolocada lo mismo que estaba. Por eso el límite de 20 mm hace saltar los resultados de golpe. Un archivo de 50 ocupa 9 MB. Con las órdenes en `float32`, se repite idéntico.
- **10.1.** Repetir lo que la mano hizo, en vez de lo que se le mandó, también funciona (5 a 12 mm, contra 4): esa lección, que parecía clara, era falsa. Buscar la primera foto más parecida y repetir: en 96 piezas, 44 con una demostración, 49 con cinco del programa, 71 con las cinco de los trazos, 83 con las cincuenta. La ventaja de los trazos es de sus **sitios**: el programa en esos mismos cinco saca 72.
- **El lienzo** (`LIENZO`): probado con un ratón simulado (por el puerto de depuración de Chromium) y dentro de JupyterLab; en VS Code se ha visto que aparece. Los trazos de `EJEMPLO` salen de ahí. Cada clic congela la mano mientras baja (8 décimas), cierra y levanta (11) o posa y abre (9).
- **C10.1** (`MANO_HUMANA`): mano de palitos con medidas de adulto. Hueco índice-pulgar, error medio de 0 a 60 mm: 26,5 copiando ángulos, 5,9 agrandando 1,34 veces y 2,3 copiando huecos. La palma de la LEAP está girada 180 grados en su plano: usa los ejes del mundo.
- **10.2, la red que copia.** Entran 7 números (lo azul: columna, fila y cuántos píxeles; y los 4 que siente) y salen los 4 de la orden. Dos capas de 96, Adam 0,002 bajando, 200 vueltas: 17 s de Raspberry con el archivo de P10.1. Con la foto entera, 105 s y nada mejor. Un examen de 24 piezas tarda 35 s.
- **Lo que decide es el maestro**, hasta dejar la pieza y con cuatro redes por maestro: 56 de 64 si ve bien y va a ritmo constante, 18 si se equivoca 8 mm al ver, 17 si cambia de ritmo (0,9 a 1,3). La semilla cuenta muchísimo: nunca saques conclusiones con una red sola. Con doce semillas y la tarea con vuelta: coge 80 de cada 100, deja bien 45, vuelve 15.
- **El temblor lo arregla casi todo:** sumar ruido de 0,02 (en números ya puestos a escala: 3 a 6 mm) a lo que entra, **sin tocar la orden**, que es un sitio y no un avance. Tarea entera: de 1 de 32 a 31 de 32; y con el archivo revuelto de P10.1, de 0 a 4 de 24, a 12, 13 y 15 de 16. Se queda corto si la mano empieza fuera de su sitio: a 5 cm, 20 de 24; a 10 cm, 15; a 20 cm, 9. (Al apartar la mano, solo hacia fuera: hacia la base el brazo no llega, y sale una caída falsa.) **Cualquier método de 10.3 a 10.6 tiene que compararse también con él**, y no solo con la copia sencilla.
- `experto(…, vuelve=True)` acaba donde empezó y espera un segundo. Sin esa espera, la red no aprende a pararse. `DEMOS` (en `comun10.py`) trae `leer_demos()` y `muchas_demos(…)`.
- **10.3, lo medido.** El maestro es el de 10.2, que además contesta: imagina su camino para esa pieza, busca por qué momento iría él y dice la orden de ese momento. Tarea entera con 1800 apuntes cada uno, 9000 montones de estudio: recitando, 6 de 48 desde su sitio y 1 de 48 a 10 cm; con temblor, 34 y 20 de 36; preguntando (900 y 900, tres rondas), 36 y 33 de 36. Con dos rondas y 5000 montones, igual de bien (36 y 34 de 36), y también con 1200 apuntes (24 y 24 de 24). Con un empujón, preguntar (23 de 36) no gana al temblor (29).
- **Estudiar solo la última ronda empeora, y no por ser pocos apuntes.** Tarea entera, dos redes y 12 piezas cada una: con todo (1800), 24 de 24; con 450 al azar de todo, 24; con los 450 de la última ronda, 19; si además en cada ronda solo estudia lo suyo, 6. Con 900 preguntas y ninguna demostración, 24. La primera explicación que escribí («olvida volver porque deja de salir en los apuntes») era falsa: de volver había 130 y 323 apuntes.
- **El temblor necesita estudiar más:** con 5000 montones, 19 de 36 en su sitio y 9 a 10 cm; con 9000, 34 y 23. Preguntando, con 5000, 36 y 34. Antes de decir que un método pierde, dale más estudio y tres semillas.
- **Coger el mando solo cuando se equivoca** (más de 60 mm; lo suelta a menos de 20): 24 de 24 con 683 y 803 apuntes en vez de 900, pero vigilando unos 100 viajes.
- **El maestro que cambia de idea hunde a la red.** Uno con reglas que saltan («a 8 mm, baja; a 10, sube») la dejó flotando a 98 mm sobre la marca: 0 de 50. Con una rampa en vez del salto, 37 y 46 de 50.
- **Cuándo DAgger no gana:** si el maestro ya corrige en sus demostraciones, empatan todos (de 28 a 46 de 50, según la semilla). Y mezclar maestros de estilos distintos estropea la copia (0 a 6 de 12).
- **C10.3** va sin mano: `ARRANQUE` y `COCHE` están ahora en `comun10.py`, y `ANTORCHA` también. En el coche, 600 lecciones más del maestro perfecto dejan 10 viajes buenos de 50, igual que antes; 600 preguntas, 50. Si el alumno no ve su desvío, preguntar no sirve (5 de 50). La factura: preguntar gasta 180 s de manos; coger el mando, 134 de manos y 145 de vigilar, así que sale mejor desde unos cuatro robots por persona.

## Gráficas

- Colores de los dedos en las gráficas: índice `#d42020`, corazón `#0f8a5f`, anular `#8e3bd0`, pulgar `#c08a00`. Recuerdan a las pegatinas y se distinguen también con daltonismo (comprobado con un validador). No uses los colores puros de las pegatinas sobre blanco.
- Un solo eje vertical por gráfica; si hay dos medidas, dos cuadros. Si se dibujan filas de la foto, `invert_yaxis()`, y se dice.
- Más de cuatro series: una hoja de cuadros pequeños, como el 4 × 4 de P0.5.

## Cuadernos Py (Python)

- Son seis: Py0.1 a Py0.4, Py0.5a y Py0.5b. Hasta el 26-12-2026 eran uno solo, Py0.1, de unas 15 horas; se repartió para que cada pieza de Python llegue cuando se acaba de usar en P. Py0.5b abre el taller de P0.1 trozo a trozo, y su proyecto es programar la mano que aprendía en P0.1.
- **Dónde está cada cosa.** `etapa-0/generar_python.py` los monta todos. Los textos están en `etapa-0/textos_python/`: los apartados, en `parte_1a.py`, `parte_1b.py`, `parte_2.py`, `parte_3.py` y `parte_4.py`; **qué apartados lleva cada cuaderno, sus ratos, su principio y su final, en `libros.py`**; los recuadros «Para qué te servirá», en `contexto.py`; los dos ayudantes, en `ayudantes.py`.
- **Los números se ponen solos.** Los apartados llevan nombre: el título es `## §bucles. Repetir…` y la referencia, `apartado §bucles`. Si el apartado está en otro cuaderno, sale «apartado 3 de Py0.3». Los ejercicios llevan `§n`. El programa se para si una referencia no existe.
- **Qué comprueba el programa al montar.** Que todos los apartados están repartidos; que cada trozo del taller tiene su explicación y que «Entra» y «Sale» cuadran con su código; que el código es, letra por letra, el de P0.1 (menos el bloque H, «La mano aprende», que es el proyecto); que cada apartado tiene su recuadro, y que las líneas del examen de lectura siguen en los cuadernos 0.2 y 0.3.
- **Ejercicios.** Se escriben con `turno(enunciado, codigo, solucion, pista, porque)`, con `...` donde va la respuesta, para que la celda se ejecute sin error y diga «Todavía no». El corrector no debe depender de un número exacto de píxeles, que puede cambiar en Colab: que lo calcule en el momento.
- **Ayudantes.** `comprueba(tuyo, esperado)` corrige. `%%camara_lenta`, en la primera línea de una celda, la ejecuta línea a línea y enseña cómo cambian las cajas (función `lento`).
- Cada apartado de Py0.1 a Py0.5a tiene que funcionar solo, ejecutando antes nada más que la celda de los ayudantes. Py0.5b va en cadena.
- Si un tema posterior necesita una pieza nueva de Python, se explica en ese tema. Si se cambia el índice, revisa los números de tema de los recuadros.

## Comprobar antes de entregar

1. `python etapa-N/N.M/generar_cuadernos.py --entregar`: ejecuta cada cuaderno con las soluciones puestas, exige que todos los ejercicios den bien y que salga el hito, y solo entonces lo escribe. Para uno solo, añade el principio de su nombre: `--entregar P0.3`. Varios a la vez van más rápido, cada uno en su proceso. Se ejecutan en una carpeta provisional con un enlace a `menagerie`, así que no tocan los archivos que haya guardado el alumno (`guardado/`).
2. Lo mismo con `--huecos`: comprueba que, sin resolver, ninguna celda da un error que no esté avisado. Prueba también que el hito **suspende** con una respuesta mala. (`herramientas/ejecutar_cuaderno.py` y `entregar_cuaderno.py` siguen sirviendo para un cuaderno suelto sin ejercicios.)
3. Compara cada cifra del texto con la salida real.
4. Comprueba que el hito se supera con casos no vistos al entrenar. Si no se supera, dilo; no rebajes el hito en silencio.
5. Actualiza «Estado» en `CLAUDE.md` y, si cambia el índice, rehaz su página con `herramientas/publicar_indice.py` y súbela a su artefacto (ver `CLAUDE.md`).
