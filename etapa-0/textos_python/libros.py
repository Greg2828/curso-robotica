"""Los seis cuadernos de Python de la etapa 0: qué apartados lleva cada uno, repartidos en ratos de una hora
como mucho, y el texto con el que empieza y termina. El orden de los apartados es el orden en que se enseñan."""

ADIVINA = '''1. **Adivina antes de ejecutar.** Antes de pulsar ▶, di qué crees que va a salir. Si aciertas, lo has entendido. Si fallas, mejor todavía: acabas de encontrar justo lo que te faltaba.
2. **Haz los «✏ Tu turno».** Debajo tienes una pista y la solución, escondidas. Inténtalo de verdad antes de mirar.
3. **Rompe cosas.** Cambia un número, borra una línea y mira qué pasa. No puedes estropear nada.
4. **Si una celda no se entiende, ponla a cámara lenta**: escribe `%%camara_lenta` en su primera línea.'''

LIBROS = [
    dict(nombre="Py0.1", tema="0.1", archivo="Py0.1_python_desde_cero.ipynb", titulo="Tus primeras líneas de Python",
         viene="Va después de P0.1 y antes de C0.1.",
         consigues='''En P0.1 escribiste `mover("indice", 60)` y la mano te hizo caso. Eso ya era Python. Aquí empiezas a aprenderlo **desde la primera línea**, sin dar nada por sabido y todavía sin la mano: solo tú y el ordenador.

Al terminar sabrás hacer cuentas, guardar datos en cajas con nombre y escribir mensajes con ellos.''',
         ratos=[dict(apartados=["celda", "print", "numeros"], sabras="Cómo funciona un cuaderno, escribir en pantalla y hacer cuentas"),
                dict(apartados=["variables", "textos"], sabras="Guardar datos en cajas, verlo todo a cámara lenta y manejar textos")],
         consulta=[], recuerda=[], exige="",
         final='''**Sigue en C0.1**, el cuaderno de ciencia: qué ha hecho el simulador entre foto y foto para que el dedo se moviera como lo viste en P0.1. En él usarás ya las cuentas y las cajas que acabas de aprender.'''),
    dict(nombre="Py0.2", tema="0.2", archivo="Py0.2_listas_y_diccionarios.ipynb", titulo="Listas y diccionarios: muchos datos a la vez",
         viene="Va después de P0.2 y antes de C0.2.",
         consigues='''En P0.2 una postura era una lista de 16 números, y una lista de posturas, una lista de listas. Aquí les sacas todo el partido, y conoces a sus parientes: los diccionarios, que guardan los datos por su nombre en lugar de por su posición.''',
         ratos=[dict(apartados=["tipos", "listas"], sabras="Distinguir las clases de datos y manejar listas con soltura"),
                dict(apartados=["repartir", "diccionarios"], sabras="Repartir una lista en cajas y consultar datos por su nombre")],
         consulta=[], exige="",
         recuerda=[("¿Qué hace `total = total + 5`?", "Calcula lo que hay en `total` más 5 y lo guarda en la misma caja."),
                   ("¿Qué escribe `print(f\"{3 * 2} dedos\")`?", "`6 dedos`. Lo que va entre llaves se calcula."),
                   ("En P0.2, ¿por qué se escribía `puno.copy()` y no solo `puno`?", "Porque `=` no copia una lista: le pega otra etiqueta. Al cambiar una, cambiaría la otra.")],
         final='''**Sigue en C0.2**, el cuaderno de ciencia: negativos, decimales, unidades y los números que hacen un color.'''),
    dict(nombre="Py0.3", tema="0.3", archivo="Py0.3_decidir_repetir_y_recetas.ipynb", titulo="Decidir, repetir y crear recetas",
         viene="Va después de P0.3 y antes de C0.3.",
         consigues='''En P0.3 usaste `if`, `for` y `def` para escribir una coreografía y un buscador de yemas. Son las tres piezas con las que está hecho cualquier programa, también los que aprenden. Aquí las practicas con calma hasta que te salgan solas.

Es el cuaderno de Python más importante de la etapa. No tengas prisa: son cuatro ratos, y se notan en todo lo que viene. Al final verás **aprender a un programa**, línea a línea.''',
         ratos=[dict(apartados=["preguntas", "decidir"], sabras="Hacer preguntas de sí o no, y que el programa decida"),
                dict(apartados=["bucles", "patrones"], sabras="Repetir, contar, sumar y quedarte con lo mejor"),
                dict(apartados=["enlinea", "anidados"], sabras="Leer listas en una línea y recorrer un dibujo punto a punto"),
                dict(apartados=["funciones", "equipo", "aprender"], sabras="Escribir tus propias órdenes, y ver aprender a un programa")],
         consulta=[], exige="",
         recuerda=[("Si `filas = [284, 205, 115, 61]`, ¿qué es `filas[1:3]`?", "`[205, 115]`: desde la posición 1 hasta la 3, sin incluirla."),
                   ("¿Cómo se saca el tope del pulgar de un diccionario `TOPES`?", "Con su nombre entre corchetes: `TOPES[\"pulgar\"]`."),
                   ("En tu buscador de yemas había un bucle dentro de otro. ¿Qué recorría cada uno?", "El de fuera, las filas. El de dentro, las columnas de cada fila.")],
         final='''**Sigue en C0.3**, el cuaderno de ciencia: qué es una ecuación, cómo se despeja, y cómo la mano deduce el ángulo de su dedo mirándose.'''),
    dict(nombre="Py0.4", tema="0.4", archivo="Py0.4_errores_y_herramientas.ipynb", titulo="Leer errores, construir un programa y usar herramientas de otros",
         viene="Abre el tema 0.4: va después de C0.3 y **antes** de P0.4.",
         consigues='''Programar es, en buena parte, **arreglar**. Aquí aprendes a leer un error sin asustarte, a construir un programa entero yendo por partes, y a usar las bibliotecas: el código que otras personas han escrito y comparten.''',
         ratos=[dict(apartados=["errores", "repaso"], sabras="Entender lo que dice un error y pasar de una idea a un programa"),
                dict(apartados=["bibliotecas", "objetos"], sabras="Abrir una biblioteca y leer líneas llenas de puntos")],
         consulta=[], exige="",
         recuerda=[("¿Qué diferencia hay entre `print` y `return`?", "`print` lo enseña en pantalla y se pierde. `return` lo entrega, para guardarlo en una caja y seguir usándolo."),
                   ("¿Cómo se busca lo más pequeño de una lista con un bucle?", "Con una caja que recuerda lo menor visto hasta ahora. Empieza con un número enorme, y cada dato más pequeño ocupa su sitio."),
                   ("Aprender, en tres palabras.", "Predecir, comparar, corregir.")],
         final='''**Sigue en P0.4**: con lo que ya sabes de errores, curarás tres programas rotos de la mano, y ella escribirá su primer diario.'''),
    dict(nombre="Py0.5a", tema="0.5", archivo="Py0.5a_tablas_fotos_y_graficas.ipynb", titulo="Tablas, fotos y gráficas",
         viene="Abre el tema 0.5: va después de C0.4 y **antes** de P0.5.",
         consigues='''Una foto de la mano son 518 400 números. Con un bucle, tu buscador de P0.3 tardaba bastante en recorrerlos. Aquí conoces **NumPy**, que hace la cuenta con todos a la vez, y con él encontrarás una mancha de color **sin escribir ni un bucle**. Además, azar que se puede repetir, y gráficas.''',
         ratos=[dict(apartados=["numpy", "foto"], sabras="Hacer cuentas con tablas enteras y entender una foto por dentro"),
                dict(apartados=["mascaras", "azar", "graficas"], sabras="Encontrar un color, usar el azar, medir tiempos y dibujar")],
         consulta=[], exige="",
         recuerda=[("Un buscador acierta el 99 % de los píxeles de la foto. ¿Es bueno?", "No se sabe. La yema es menos del 1 % de la foto: uno que dijera siempre «no hay yema» también acertaría el 99 %."),
                   ("¿Qué significa `import numpy as np`?", "Abre la biblioteca NumPy y le pone el nombre corto `np`."),
                   ("¿Cómo encontraba tu buscador el centro de la yema?", "Sumando las columnas y las filas de los píxeles rojos y dividiendo entre cuántos eran: la media.")],
         final='''**Sigue en P0.5**: con tablas y gráficas, la mano hará su primer retrato: qué siente y qué ve al mover cada uno de sus 16 motores.'''),
    dict(nombre="Py0.5b", tema="0.5", archivo="Py0.5b_el_taller_y_la_mano_que_aprende.ipynb", titulo="El taller por dentro, y la mano que aprende",
         viene="Va después de C0.5, y cierra la etapa 0.",
         consigues='''El primer día pulsaste ▶ en una celda larguísima, «Preparar el taller», sin entender nada. Hoy la abres. Y después **programas tú, línea a línea, la mano que aprendía en P0.1**: la que practicaba 20 veces y acertaba filas que nadie le había enseñado.

Al terminar habrás leído un programa de verdad, de los largos, y habrás escrito uno que aprende.''',
         ratos=[dict(apartados=["leer", "bloque_a", "bloque_b", "bloque_c", "bloque_d"], sabras="Cómo se lee un código largo, y cómo nacen la mano y su cámara"),
                dict(apartados=["bloque_e"], sabras="Cómo se mueve la mano, cómo se siente y cómo se fotografía"),
                dict(apartados=["bloque_f", "bloque_g"], sabras="Cómo encuentra sus yemas, y cómo están hechas las órdenes que usas"),
                dict(apartados=["hito", "proyecto"], sabras="Hacer que la mano busque y aprenda"),
                dict(apartados=["prueba", "examen"], sabras="Comprobar que ya sabes leer y escribir lo que viene")],
         consulta=["chuleta", "palabras", "mapa", "ayudantes"], exige="HITO 0.1 SUPERADO",
         recuerda=[("¿Qué es una máscara?", "Una tabla de verdadero o falso, una casilla por píxel: cuáles cumplen una regla."),
                   ("¿Para qué sirve la semilla en `np.random.default_rng(1)`?", "Para que el azar salga igual cada vez y el experimento se pueda repetir."),
                   ("En `datos.ctrl`, ¿qué significa el punto?", "«Lo que hay dentro de»: el dato `ctrl` del objeto `datos`.")],
         final='''**Has terminado la etapa 0.** Sabes leer un programa de verdad, y has escrito uno que aprende. Lo que viene, desde la etapa 1, es usarlo para construir un mundo para la mano.'''),
]


def principio(libro):
    """Los textos con los que empieza un cuaderno, antes de su primer apartado."""
    cuantos = len(libro["ratos"])
    plan = "\n".join(f"| {n} | §{r['apartados'][0]}" + (f" {'y' if len(r['apartados']) == 2 else 'a'} §{r['apartados'][-1]}" if len(r["apartados"]) > 1 else "") + f" | {r['sabras']} |"
                     for n, r in enumerate(libro["ratos"], 1))
    primero = libro["nombre"] == "Py0.1"
    textos = [f'''
# {libro["nombre"]} · {libro["titulo"]}

**Etapa 0, el taller. Cuaderno de Python.** {libro["viene"]}

## Qué vas a conseguir

{libro["consigues"]}

## En {cuantos} ratos

Cada rato pide entre tres cuartos de hora y una hora. Vale más uno cada día que todos de golpe.

| Rato | Apartados | Al terminar sabrás |
|---|---|---|
{plan}

**Para seguir otro día:** {"ejecuta la celda de los ayudantes, la del apartado §celda, y sigue por el apartado que te toque. Cada apartado crea todo lo que necesita." if primero else "ejecuta la celda de los ayudantes y sigue por el apartado que te toque. Cada apartado crea todo lo que necesita." if libro["nombre"] != "Py0.5b" else "aquí cada celda usa lo que crearon las anteriores. En VS Code, haz clic en la celda donde te quedaste y elige «Ejecutar celdas anteriores» (*Execute Above Cells*); tarda muy poco."}
''']
    if primero:
        textos.append(f'''
## Cómo estudiarlo

Programar se aprende como nadar: leer ayuda, pero hay que meterse en el agua.

{ADIVINA}
5. **No memorices.** Quien programa a diario consulta cosas todo el rato. Al final hay una chuleta. Lo que importa es saber leer, y saber qué existe.

Cada apartado empieza con un recuadro, **«Para qué te servirá»**, con los temas del curso donde volverá a salir esa pieza. No hace falta que entiendas ahora todo lo que nombra: está para que sepas por qué merece la pena.

### ¿Por qué Python?

Es el idioma en el que hoy se investiga y se enseña a aprender a los robots. No vas a escribir programas enormes, sino muchos cortos, para mover la mano, mirarla, medir lo que pasa y dejar que aprenda. Lo irás aprendiendo **a la vez que lo necesitas**: un cuaderno como este en cada tema de la etapa 0.

| Cuaderno | Qué aprendes |
|---|---|
''' + "\n".join(f"| {l['nombre']} | {l['titulo']} |" for l in LIBROS))
    return textos
