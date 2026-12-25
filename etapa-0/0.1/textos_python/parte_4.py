"""Py0.1, parte 4: el hito, el proyecto, la prueba final, el examen de lectura y las tablas de consulta."""
from textwrap import dedent

from .parte_5d import CHULETA2, PALABRAS2
from .piezas import CARPETA, FUENTE_01, code, md, turno

HITO = '''mi_angulo = 45

mover("indice", mi_angulo)

print()
fallos = 0
for orden in [mi_angulo, 25, 50, 80]:
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=1000)
    diferencia = abs(angulo_real("indice") - orden)
    punto = buscar_yema(foto(), "indice")
    print("Orden", orden, "-> sensor", con_coma(angulo_real("indice")), "| diferencia", con_coma(diferencia),
          "grados | la cámara ve la yema en", punto)
    if diferencia >= 2 or orden < 0 or orden > 90:
        fallos = fallos + 1
    if punto is None:
        fallos = fallos + 1

print()
if fallos == 0:
    print("HITO 0.1 SUPERADO")
else:
    print("Hito sin superar: comprueba que mi_angulo está entre 0 y 90")'''
if HITO not in FUENTE_01:
    raise SystemExit("El hito de P0.1 ha cambiado: actualiza HITO en parte_4.py")

# Líneas de verdad de los cuadernos siguientes: (código, de dónde sale, cómo se lee)
EXAMEN = [
    ('puno = [90, 0, 80, 50] * 3 + [10, 80, 40, 40]', "P0.3",
     "Repite tres veces los cuatro ángulos de un dedo y pega detrás los cuatro del pulgar: una postura de 16 números (apartado §listas)."),
    ('    rodaje.extend(dejar_pasar(segundos))', "P0.3",
     "De dentro hacia fuera: `dejar_pasar` hace correr el tiempo y entrega una lista de fotos; `extend` las añade **todas** al final de la lista `rodaje`. Con `append` se habría metido la lista entera como un solo dato (apartado §listas)."),
    ('''    for i in range(16):
        datos.ctrl[i] = np.radians(postura[i])''', "P0.2",
     "Para cada una de las 16 posiciones, coge el ángulo de la postura, lo pasa a radianes y lo escribe como orden del motor que ocupa esa misma posición. Es `ordenar`, para la mano entera (apartado §bucles)."),
    ('    diferencias = [abs(medido[i] - postura[i]) for i in range(16)]', "P0.2",
     "Una lista en una línea. Empieza por el `for`: para cada posición, lo medido menos lo pedido, sin signo. Son 16 errores (apartado §enlinea)."),
    ('    return peor, diferencias.index(peor)', "P0.2",
     "Entrega dos cosas: el error más grande y la posición en la que está, que dice qué motor es (apartado §equipo)."),
    ('    if i > 0 and mi_coreografia[i] == mi_coreografia[i - 1]:', "P0.3",
     "«Si no es la primera, y además es igual que la anterior». El `i > 0` va delante a propósito: la primera no tiene anterior, y si es falso Python ya no mira el resto (apartado §preguntas)."),
    ('        nueva.append(round(min(max(postura[i] + cambio, MINIMOS[i]), MAXIMOS[i]), 1))', "P0.2",
     "Cinco pasos, de dentro hacia fuera: al ángulo le suma un cambio; `max` impide que baje del mínimo de ese motor; `min`, que pase del máximo; `round` deja un decimal; y `append` lo guarda (apartado §decidir)."),
    ('    return float(np.abs(una.astype(int) - otra.astype(int)).mean())', "P0.2",
     "Cuánto se **diferencian** dos fotos: las pasa a enteros normales para que no den la vuelta como un cuentakilómetros, las resta píxel a píxel, quita los signos, hace la media y entrega un decimal normal (apartado §azar)."),
    ('TECNICOS = [modelo.actuator(i).name.replace("_act", "") for i in range(modelo.nu)]', "P0.2",
     "Para cada número de motor, del 0 al 15: del modelo, ese motor; de él, su nombre; y del nombre quita `_act`. Sale la lista con los nombres de las 16 articulaciones (apartados §objetos y §enlinea)."),
    ('                bien = tuyo is not None and abs(tuyo[0] - del_curso[0]) < 2 and abs(tuyo[1] - del_curso[1]) < 2', "P0.3",
     "`bien` guarda `True` si se cumplen tres cosas: tu buscador ha encontrado algo, su columna está a menos de 2 píxeles de la del curso y su fila, también. Otra vez, lo primero es preguntar si hay dato (apartado §preguntas)."),
    ('''def reconocer(imagen, memoria, nombres):
    mejor = 0
    for i in range(len(memoria)):
        if diferencia_de_fotos(imagen, memoria[i]) < diferencia_de_fotos(imagen, memoria[mejor]):
            mejor = i
    return nombres[mejor]''', "P0.2",
     "El patrón de quedarse con lo mejor, con fotos. `memoria` es una lista de fotos recordadas. `mejor` guarda **la posición** de la más parecida hasta ahora, y empieza en la primera. Si otra se parece más, ocupa su sitio. Al final entrega el nombre que está en esa posición. **Son seis líneas, y con ellas la mano reconoce qué postura tiene mirándose** (apartado §patrones)."),
]
SIGUIENTES = "".join((CARPETA.parents[1] / t / "generar_cuadernos.py").read_text(encoding="utf-8") for t in ("0.2", "0.3"))
for linea, _, _ in EXAMEN:
    if linea not in SIGUIENTES:
        raise SystemExit(f"Esta línea del examen ya no está en los cuadernos 0.2 ni 0.3:\n{linea}")


def examen():
    textos = []
    for n, (linea, origen, respuesta) in enumerate(EXAMEN, 1):
        textos.append(f"**{n}.** De {origen}:\n\n```python\n{dedent(linea)}\n```\n\n<details>\n<summary>Cómo se lee</summary>\n\n{respuesta}\n\n</details>")
    return "\n\n".join(textos)


CELDAS = [md('''
# Parte 4. Ahora tú

## §hito. El hito de P0.1, línea a línea

La celda del hito de P0.1 ya no tiene nada nuevo para ti. **Léela entera antes de mirar la tabla** y di en voz alta qué hace cada línea. Después ejecútala.
'''), code(HITO), md('''
| Línea | Qué hace |
|---|---|
| `mi_angulo = 45` | Tu ángulo, en una caja |
| `mover("indice", mi_angulo)` | Mueve el índice y enseña el vídeo |
| `fallos = 0` | Un contador de problemas, que empieza a cero |
| `for orden in [mi_angulo, 25, 50, 80]:` | Prueba con tu ángulo y con otros tres que no has elegido tú |
| Las tres líneas de MuJoCo | Postura inicial, la orden y dos segundos para llegar |
| `diferencia = abs(angulo_real("indice") - orden)` | Lo lejos que se ha quedado el dedo de la orden, sin signo |
| `punto = buscar_yema(foto(), "indice")` | Dónde lo ve la cámara |
| El `print` partido en dos líneas | Dentro de unos paréntesis abiertos, Python deja seguir en la línea siguiente |
| `if diferencia >= 2 or orden < 0 or orden > 90:` | Si se ha quedado a 2 grados o más, o el ángulo no valía… |
| `fallos = fallos + 1` | …un fallo más |
| `if punto is None:` | Si la cámara no ha visto la yema, otro fallo |
| El `if` final | Sin fallos, hito superado |

**Rómpelo:** pon `mi_angulo = 95`. ¿Qué hará `mover`? ¿Y qué dirá el hito? Decídelo antes de ejecutar.
'''), md('''
## §proyecto. Proyecto: la mano busca, y después aprende

Es el momento de juntarlo todo. Le vamos a pedir a la mano algo que nadie le ha explicado: **«pon la yema del índice en la fila 150 de tu foto»**. La mano no sabe qué ángulo hace falta. Solo puede dar órdenes, mirar y recordar.

Primero lo hará **a ciegas**, probando al azar. Después usará esos mismos intentos para **aprender**.

### Paso 1. Un experimento

Una función que da una orden, espera dos segundos, saca una foto y entrega la fila donde ve la yema:
'''), code('''def probar(orden):
    """Da la orden al índice, espera y entrega la fila donde la cámara ve la yema."""
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=1000)
    return buscar_yema(foto(), "indice")[1]

print("Con 30 grados, fila", probar(30))
print("Con 60 grados, fila", probar(60))'''), md('''
Son los números de siempre, 205 y 115. La meta, la 150, está en algún sitio entre los dos.

### Paso 2. Buscar a ciegas

Veinte órdenes al azar entre 15 y 60 grados, quedándose con la mejor. Reconocerás el patrón del apartado §patrones y la máquina de dados del apartado §azar. Y algo más: **se guardan todos los intentos** en la lista `experiencia`, también los malos. (Los paréntesis dobles de `append((orden, fila))` no son una errata: los de dentro forman la pareja, una tupla.)
'''), code('''META = 150
azar = np.random.default_rng(1)

experiencia = []
mejor_orden = None
menor_fallo = 1000
for intento in range(20):
    orden = round(float(azar.uniform(15, 60)), 1)
    fila = probar(orden)
    experiencia.append((orden, fila))
    fallo = abs(fila - META)
    if fallo < menor_fallo:
        mejor_orden = orden
        menor_fallo = fallo
        print(f"Intento {intento:2d}: con {orden} grados, fila {fila}. A {fallo} filas de la meta: la mejor hasta ahora")

print("Me quedo con", mejor_orden, "grados, a", menor_fallo, "filas de la meta")'''), md('''
Funciona: tras 20 intentos se queda a 4 filas. Pero fíjate en dos defectos:

- **Depende de la suerte.** Cambia la semilla, `default_rng(1)`, por un 0 o un 2, y verás que a veces acierta de lleno. (Déjala después en 1, para que te salgan los números del texto.)
- **No aprende nada.** Si ahora le pides la fila 200, tiene que empezar otra vez de cero.

### Paso 3. Mirar la experiencia

Los 20 intentos siguen guardados. Dibujados, cuentan algo:
'''), code('''filas_vistas = [f for o, f in experiencia]
ordenes_dadas = [o for o, f in experiencia]

plt.figure(figsize=(6, 4))
plt.plot(filas_vistas, ordenes_dadas, "o")
plt.axvline(META, color="tab:red", linestyle="--")
plt.xlabel("fila donde la ve la cámara")
plt.ylabel("orden (grados)")
plt.title("Los 20 intentos; en rojo, la meta")
plt.show()'''), md('''
(La `"o"` de `plt.plot` dibuja solo los puntos, sin unirlos. `plt.axvline` es la hermana vertical de `axhline`.)

Los puntos no están desperdigados: **caen casi en una línea recta**. Eso significa que hay una regla: por cada fila que sube la yema, el nudillo gira siempre más o menos lo mismo. Y ese número, `k`, sabes cómo aprenderlo.

### Paso 4. Aprender de esos mismos intentos

Es el programa del apartado §aprender, con experiencia de verdad. Hay dos novedades:

- **Se mide todo respecto a la media.** En lugar de «la fila 121», «66 filas por encima de lo normal». Así basta con aprender un número.
- **El paso es diez veces menor**, `0.00002`. En el apartado §graficas ese paso era «muy lento», pero allí había tres observaciones y aquí hay veinte, con subidas de hasta 66 filas: cada vuelta corrige mucho más.
'''), code('''orden_media = sum(ordenes_dadas) / len(ordenes_dadas)
fila_media = sum(filas_vistas) / len(filas_vistas)
print("Lo normal en estos intentos: orden", round(orden_media, 1), "y fila", round(fila_media, 1))

k = 0.0
errores = []
for vuelta in range(15):
    error_total = 0
    for orden, fila in experiencia:
        subida = fila_media - fila                      # cuántas filas por encima de lo normal
        error = k * subida - (orden - orden_media)      # lo que predice, menos lo que fue
        k = k - 0.00002 * error * subida                # corregir un poquito
        error_total = error_total + abs(error)
    errores.append(error_total / len(experiencia))

print("Ha aprendido k =", round(k, 4), "grados por fila")
print("Error medio: en la primera vuelta,", round(errores[0], 2), "grados; en la última,", round(errores[-1], 2))
plt.figure(figsize=(6, 3))
plt.plot(errores, marker="o")
plt.xlabel("vuelta")
plt.ylabel("error medio (grados)")
plt.title("La curva de aprendizaje de la mano")
plt.show()'''), md('''
Baja y se aplana cerca de cero: **ha aprendido**. Y `k` sale 0,33 grados por fila, muy cerca del 0,34 del apartado §aprender.

### Paso 5. Usar lo aprendido

Ahora la regla sirve **para mandar**. En los intentos, la mano daba una orden y miraba en qué fila acababa la yema. La regla que ha aprendido va en sentido contrario: le dices la fila que quieres y te contesta qué orden dar.
'''), code('''def orden_para(fila_deseada):
    """La orden que, según lo aprendido, lleva la yema a esa fila."""
    return orden_media + k * (fila_media - fila_deseada)

print(" meta | orden | fila real | fallo")
for meta in [150, 130, 180, 200, 220]:
    orden = orden_para(meta)
    fila = probar(orden)
    print(f"{meta:5d} | {orden:5.1f} | {fila:9d} | {abs(fila - meta):5d}")'''), md('''
**A la primera, con un fallo de una fila como mucho.** Y las cuatro últimas metas no las había buscado nunca. Compáralo con el paso 2:

| | A ciegas | Aprendiendo |
|---|---|---|
| Intentos para la fila 150 | 20 | 1, tras aprender de los 20 |
| Fallo | 4 filas | 1 fila |
| Intentos para una meta nueva | Otros 20 | 1 |

Los intentos eran los mismos. La diferencia está en lo que se hizo con ellos: guardar solo el mejor, o **sacar una regla de todos**, también de los malos.

### Paso 6. ¿Hasta dónde llega lo que sabe?

Solo ha practicado con órdenes de entre 15 y 60 grados. ¿Y si le pedimos filas a las que nunca se acercó?
'''), code('''for meta in [75, 275]:
    orden = orden_para(meta)
    fila = probar(orden)
    print(f"Meta {meta}: orden {orden:.1f} grados, fila {fila}, fallo {abs(fila - meta)}")'''), md('''
Falla bastante más: 11 y 6 filas. Fuera de lo que ha practicado, los puntos ya no caen en esa línea recta, y la mano no lo sabe: contesta con la misma seguridad que antes. **Un sistema que aprende solo es de fiar en lo que se parece a su experiencia.** Es una de las ideas más importantes del curso, y acabas de medirla.

### Qué has hecho, en realidad

| Lo que has programado | Cómo se llama | Dónde vuelve |
|---|---|---|
| Probar al azar y guardar lo que se ve | Balbuceo motor | Tema 2.5, con 2.000 posturas y los 16 motores |
| Quedarse con el mejor intento | Búsqueda al azar | Tema 5.1 |
| Un modelo con un número, y medir su error | Regresión | Tema 3.2 |
| Corregir el número poco a poco | Descenso de gradiente | Tema 3.3 |
| Ir de lo que quiero ver a lo que tengo que hacer | Cinemática inversa | Tema 3.7 |
| Fallar fuera de lo practicado | Extrapolar mal | Temas 3.5 y 13.5 |

Seamos justos con lo que es y lo que no. No es una red neuronal: es una recta con un número ajustable, y sirve para un dedo y un motor. Pero **nadie le ha dicho a la mano cuántos grados hacen falta**. Lo ha averiguado moviéndose y mirándose. Todo el curso es este programa, hecho cada vez más grande.

> **Para recordar:** la experiencia vale más si se guarda entera y se saca una regla de ella. Y toda regla aprendida tiene un sitio donde deja de valer.
'''), *turno('''
Escribe la función `fallo_al_ir(fila_deseada)`: calcula la orden con `orden_para`, la prueba con `probar` y entrega a cuántas filas de lo deseado se ha quedado, sin signo.
''', '''def fallo_al_ir(fila_deseada):
    return ...

fila = probar(orden_para(75))          # lo mismo, por partes
comprueba(fallo_al_ir(75), abs(fila - 75))''', ['''    return abs(probar(orden_para(fila_deseada)) - fila_deseada)'''],
    "De dentro hacia fuera: `orden_para(...)`, dentro de `probar(...)`; al resultado le restas lo deseado, y todo dentro de `abs(...)`.",
    "Con ella puedes averiguar dónde empieza a fallar. Prueba `[fallo_al_ir(f) for f in range(70, 290, 20)]`: es un mapa de lo que la mano sabe y lo que no."), md('''
## §prueba. Prueba final: cinco ejercicios con la mano

Aquí ya no hay nada nuevo. Si te atascas, busca la pieza en la chuleta antes de abrir la pista.
'''), *turno('''
**Mover.** Escribe `doblar_todos(angulo)`: con un bucle sobre `MOTORES`, da la misma orden a los cuatro dedos.
''', '''def doblar_todos(angulo):
    ...

mujoco.mj_resetData(modelo, datos)
doblar_todos(40)
mujoco.mj_step(modelo, datos, nstep=1000)
medidos = [round(angulo_real(dedo)) for dedo in MOTORES]
comprueba(medidos, [39, 39, 39, 40])
mediapy.show_image(marcar(foto(), ["indice", "corazon", "anular", "pulgar"]), width=360)''', ['''    for dedo in MOTORES:
        ordenar(dedo, angulo)'''],
    "Un `for` sobre un diccionario recorre sus claves, que son los nombres de los dedos.",
    "Los tres dedos se quedan en 39 porque les falta algo más de 1 grado para llegar, como en P0.1."), *turno('''
**Contar.** Escribe `cuantos_pixeles(imagen, dedo)`: cuántos píxeles de la foto son del color de ese dedo, como entero normal de Python.
''', '''def cuantos_pixeles(imagen, dedo):
    return ...

mujoco.mj_resetData(modelo, datos)
mujoco.mj_step(modelo, datos, nstep=500)
abierta = foto()
for dedo in ["indice", "pulgar"]:      # el corrector los cuenta con otra orden de NumPy
    comprueba(cuantos_pixeles(abierta, dedo), int(np.count_nonzero(es_del_color(abierta, dedo))))''', ['''    return int(es_del_color(imagen, dedo).sum())'''],
    "La máscara, y sumar sus unos.",
    "El tamaño de una mancha da una pista de lo lejos que está: la misma yema ocupa menos píxeles cuanto más se aleja de la cámara."), *turno('''
**Preguntar.** Escribe `se_ve(imagen, dedo)`: `True` si la cámara encuentra la yema y `False` si no. Se prueba también con la cámara medio tapada: de la fila 220 hacia abajo, todo negro.
''', '''def se_ve(imagen, dedo):
    return ...

medio_tapada = abierta.copy()
medio_tapada[220:, :] = 0
mediapy.show_images([abierta, medio_tapada], titles=["abierta", "medio tapada"], width=240)
comprueba(se_ve(abierta, "indice"), True)
comprueba(se_ve(medio_tapada, "indice"), False)''', ['''    return buscar_yema(imagen, dedo) is not None'''],
    "`buscar_yema` entrega `None` cuando no la encuentra.",
    "`... is not None` ya es una pregunta: su respuesta, `True` o `False`, se puede entregar directamente, sin `if`."), *turno('''
**Filtrar.** Escribe `visibles(imagen)`: la lista de los dedos cuya yema se ve. Apóyate en `se_ve`.
''', '''def visibles(imagen):
    return ...

comprueba(visibles(abierta), ["indice", "corazon", "anular", "pulgar"])
comprueba(visibles(medio_tapada), ["pulgar"])''', ['''    return [dedo for dedo in YEMAS if se_ve(imagen, dedo)]'''],
    "Una lista en una línea con filtro: para cada dedo de `YEMAS`, guárdalo si se ve.",
    "También vale con una lista vacía, un `for`, un `if` y un `append`."), *turno('''
**Todo junto.** Escribe `gesto(ordenes)`. Recibe un diccionario como `{"indice": 60, "pulgar": 40}` y tiene que:

1. devolver la mano a la postura inicial,
2. dar todas las órdenes,
3. dejar pasar 1 segundo y
4. entregar **cuántos** dedos han quedado a menos de 2 grados de su orden.
''', '''def gesto(ordenes):
    ...

comprueba(gesto({"indice": 60, "pulgar": 40}), 2)
comprueba(gesto({"indice": 30, "corazon": 50, "anular": 70}), 3)''', ['''    mujoco.mj_resetData(modelo, datos)
    for dedo, angulo in ordenes.items():
        ordenar(dedo, angulo)
    dejar_pasar(1)
    llegados = 0
    for dedo, angulo in ordenes.items():
        if abs(angulo_real(dedo) - angulo) < 2:
            llegados = llegados + 1
    return llegados'''],
    "Dos bucles sobre `ordenes.items()`: uno antes de dejar pasar el tiempo, para ordenar, y otro después, para contar.",
    "¿Por qué dos bucles y no uno? Porque primero hay que ordenar **todo** y después esperar. Con uno solo, los dedos se moverían de uno en uno."), md(f'''
## §examen. Examen de lectura: líneas de los próximos cuadernos

Estas líneas no me las he inventado: están sacadas, letra por letra, de los cuadernos de los temas 0.2 y 0.3. Solo les he quitado el sangrado. **Tapa la respuesta, lee la línea y di en voz alta qué hace.** No hace falta que conozcas todas las cajas que nombra; basta con entender qué se hace con ellas.

{examen()}

**¿Cuántas has sabido leer?** Con ocho o más, vas de sobra para lo que viene. Con menos, vuelve a los apartados que señalan las respuestas; esa es precisamente su utilidad.

### ¿Puedes volver ya a P0.1?

Contesta de memoria. Si alguna se te resiste, ahí tienes el apartado que conviene repasar.

- ¿Qué hace un `=`, y en qué orden? (apartado §variables)
- ¿Qué diferencia hay entre `print` y `return`? (apartado §funciones)
- ¿Por qué `otra = lista` no hace una copia? (apartado §listas)
- ¿Cómo se lee una línea con muchos paréntesis? (apartado §numeros)
- ¿Qué es una máscara y para qué sirve `&`? (apartado §mascaras)
- ¿Por qué `imagen[f, c]` va al revés que `[c, f]`? (apartado §foto)
- ¿Qué diferencia hay entre `modelo` y `datos`? (apartado §bloque_c)
- ¿Por qué `ordenar` no mueve el dedo? (apartado §bloque_e)

**Ahora vuelve a P0.1** y léelo otra vez, celda a celda. Esta vez entenderás cada línea del taller.

Con eso tienes el Python de los temas 0.1, 0.2 y 0.3. Cuando vayas a empezar el **0.4**, vuelve aquí y abre la parte 5.
''')]

# Las tablas de consulta van al final del cuaderno, detrás de la parte 5
CONSULTA = [md('''
# Parte 6. Para consultar

## §chuleta. Chuleta

Lo principal de este cuaderno, en una tabla. Tenla a mano cuando leas P0.1 y los cuadernos siguientes.

| Escribes | Significa | Apartado |
|---|---|---|
| `print(a, b)` | Escribe en pantalla | §print |
| `# texto` | Comentario: Python lo ignora | §print |
| `+ - * / // % **` | Cuentas; `//` es la parte entera y `%`, el resto | §numeros |
| `round(x, 2)`, `abs(x)`, `max(...)`, `min(...)` | Redondear, quitar el signo, mayor y menor | §numeros |
| `caja = valor` | Calcula la derecha y lo guarda en la caja | §variables |
| `x = x + 1`, `x += 1` | Lo nuevo es lo de antes más uno | §variables |
| `"a" + "b"`, `str(x)` | Pegar textos, convertir a texto | §textos |
| `texto.lower()`, `.strip()`, `.replace(a, b)` | Minúsculas, quitar espacios, cambiar | §textos |
| `f"vale {x:.2f}"` | Texto con huecos y formato | §textos |
| `int`, `float`, `str`, `bool`, `None` | Entero, decimal, texto, verdadero o falso, nada | §tipos |
| `lista[0]`, `lista[-1]`, `lista[1:3]` | Primero, último, trozo | §listas |
| `lista.append(x)`, `.extend(otra)`, `.index(x)`, `.clear()` | Añadir uno, añadir varios, ¿dónde está?, vaciar | §listas |
| `len(lista)`, `sum(lista)`, `x in lista` | Cuántos, la suma, ¿está? | §listas |
| `[0] * 16`, `lista.copy()` | Repetir una lista, copiarla de verdad | §listas |
| `c, f = punto` | Repartir en varias cajas | §repartir |
| `{"clave": valor}`, `d["clave"]`, `d.items()` | Diccionario, consulta, parejas | §diccionarios y §bucles |
| `== != < > <= >=`, `and or not`, `is None` | Preguntas | §preguntas |
| `if ...:`, `elif ...:`, `else:` | Decidir | §decidir |
| `a if pregunta else b` | Elegir entre dos valores | §decidir |
| `for x in lista:`, `range(n)`, `range(a, b)` | Repetir | §bucles |
| `continue`, `break`, `while` | Saltarse una vuelta, parar, repetir mientras | §patrones |
| `[x * 2 for x in lista if x > 0]` | Una lista en una línea | §enlinea |
| `all(...)`, `any(...)` | ¿Todos?, ¿alguno? | §enlinea |
| `def nombre(a, b=1):`, `return x` | Receta, con valor por defecto, y lo que entrega | §funciones |
| `return a, b` | Entregar dos cosas | §equipo |
| `import x as y`, `from x import y`, `!pip install` | Abrir e instalar bibliotecas | §bibliotecas |
| `objeto.dato`, `objeto.orden()` | Lo que hay dentro de un objeto | §objetos |
| `np.array`, `.shape`, `tabla[fila, columna]`, `tabla[:, 0]` | Tablas de NumPy | §numpy |
| `np.abs`, `.max()`, `.mean()`, `.sum()`, `.round(1)` | Cuentas con la tabla entera | §numpy |
| `np.radians`, `np.degrees` | Grados y radianes | §numpy |
| `np.zeros((360, 480, 3), dtype=np.uint8)` | Una foto negra | §foto |
| `imagen[:, :, 0].astype(int)` | El rojo de toda la foto, en enteros normales | §mascaras |
| `(a > 1) & (b < 2)`, `np.nonzero(mascara)` | Juntar máscaras, dónde están los unos | §mascaras |
| `np.random.default_rng(0)`, `azar.uniform(a, b)` | Azar que se repite | §azar |
| `time.perf_counter()` | Cronómetro | §azar |
| `plt.plot`, `plt.imshow`, `plt.show()` | Gráficas | §graficas |
| `mujoco.mj_resetData(modelo, datos)` | Postura inicial y reloj a cero | §bloque_e |
| `mujoco.mj_step(modelo, datos, nstep=500)` | Que pasen 500 pasos | §bloque_e |
| `mujoco.mj_forward(modelo, datos)` | Calcular dónde está todo, sin que pase el tiempo | §bloque_e |
| `mediapy.show_image`, `show_images`, `show_video` | Enseñar fotos y vídeos | §bloque_e |
| `%%camara_lenta` | Ejecutar la celda línea a línea (solo en este cuaderno) | §variables |
''' + CHULETA2 + '''
### Si te atascas

1. ¿Hay error? Última línea y flecha (apartado §errores).
2. ¿No hay error, pero sale mal? Un `print` en medio, o cámara lenta.
3. ¿No entiendes una línea? De dentro hacia fuera, y ejecuta cada trozo por separado.
4. ¿No entiendes un bucle? Haz tú la primera vuelta, en papel.
5. ¿No entiendes un programa? El esqueleto, qué entra y qué sale, y quién llama a quién (apartado §leer).
'''), md('''
## §palabras. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Celda | Un trozo del cuaderno: de texto o de código |
| *Kernel* | El motor de Python que ejecuta las celdas y guarda la memoria |
| Variable | Una caja con nombre que guarda un dato |
| Texto (*string*) | Una ristra de caracteres entre comillas |
| Lista | Varios datos en orden, entre corchetes |
| Rebanada | Un trozo de una lista o de una tabla: `[1:4]` |
| Tupla | Como una lista, entre paréntesis, que no se puede cambiar |
| Diccionario | Datos consultados por nombre, entre llaves |
| Clave | El nombre con el que se busca en un diccionario |
| Sangrado | Los espacios a la izquierda que dicen qué está dentro de qué |
| Bucle | Repetir unas líneas |
| Función | Una receta con nombre |
| Parámetro | Lo que necesita una función, entre paréntesis |
| Llamar | Ejecutar una función, escribiendo su nombre y los paréntesis |
| Biblioteca | Código ajeno que se abre con `import` |
| Objeto | Un dato que lleva dentro otros datos y sus propias órdenes |
| Atributo | Un dato que lleva dentro un objeto: `camara.distance` |
| Método | Una orden que lleva dentro un objeto: `texto.lower()` |
| Tabla o matriz (*array*) | Una tabla de números de NumPy |
| Píxel | Un punto de una foto: tres números, rojo, verde y azul |
| Máscara | Una tabla de verdadero o falso: qué píxeles cumplen una regla |
| Radián | Otra unidad de ángulo: una vuelta son unos 6,28 radianes |
| Semilla | El número que hace que el azar se pueda repetir |
| Modelo que aprende | Una función con números que se ajustan con la experiencia |
| Tamaño del paso | Cuánto se corrige cada vez al aprender |
| Curva de aprendizaje | La gráfica del error frente a las vueltas: dice si algo está aprendiendo |
| Terminal | Donde se escriben órdenes al ordenador; en un cuaderno, las líneas con `!` |
''' + PALABRAS2 + ''''''), md('''
## §mapa. El mapa: adónde te lleva cada pieza

Lo que has aprendido no es Python «para practicar»: son las piezas con las que se construye todo el curso. Esta tabla resume los recuadros «Para qué te servirá». La última columna es el apartado de la parte 5 donde sigue cada pieza.

| Pieza | Hoy, en P0.1 | Lo que hará en el curso | Sigue en |
|---|---|---|---|
| Cuentas y `abs` | Diferencia entre orden y sensor | El control PD (2.2), los errores de los modelos (3.2) y los márgenes de todos los hitos | §mas_numeros |
| `x = x + cambio` | Contar fallos | Simular paso a paso (1.2) y aprender corrigiendo números (3.3) | §mas_numeros |
| Textos y *f-strings* | Nombres de motores, mensajes | Nombres de miles de archivos (2.5), informes (5.8) y órdenes con una frase (10.8) | §mas_textos |
| `None` | «No veo la yema» | Un robot que sabe decir «no lo sé» | §defensas |
| Listas | Un vídeo: fotos una detrás de otra | Balbuceo (2.5), memoria de experiencia (5.7), demostraciones (10.1) | §mas_listas |
| Diccionarios | Traducir el nombre del dedo | Ajustes de cada experimento (5.8) y datos de cada demostración (10.1) | §mas_diccionarios |
| `if` | ¿Ha llegado el dedo? | Seguridad (14.3), máquinas de estados (8.5), y la comparación entre reglas y aprendizaje (13.3) | §mas_decidir |
| `for` | Doblar los cuatro dedos | El bucle de simular, controlar, entrenar y evaluar: en todos los temas | §mas_bucles |
| Quedarse con lo mejor | Lo has usado en tu proyecto | Pulsar un botón a base de probar (5.1) | §mas_listas |
| Funciones | `mover`, `foto`, `buscar_yema` | Redes (3.4), políticas (5.5) y recompensas (5.10): todo lo que aprende es una función | §mas_funciones |
| Objetos | `modelo`, `datos`, `camara` | Redes de PyTorch (3.5) y entornos de aprendizaje (5.3) | §clases |
| NumPy | La foto como tabla; máscaras | Geometría de la mano (3.6), proyección (2.4), visión de objetos (7.6) y la base de PyTorch | §formas y §matrices |
| Azar con semilla | Los 20 intentos de tu proyecto | Balbuceo (2.5), aleatorización (6.3) y comparar sin engañarse (5.8) | §mas_azar |
| matplotlib | La gráfica del sensor y la cámara | Curvas de aprendizaje (3.11) e informes (15.7) | §mas_graficas |
| `modelo` y `datos` | La mano y su estado | Cambiar el cuerpo en secreto (3.9) y variar el mundo para que lo aprendido sirva en la realidad (6.3) | §mas_mujoco |
| `ordenar`, `angulo_real`, `foto` | Actuar, sentir, ver | Los tres verbos de cualquier robot; el resto del curso los combina | §entorno |
| Buscar el color | Encontrar las yemas | Tu buscador (0.3), y una red que aprende a ver sin reglas (3.8) | §mirar_mas |
'''), md('''
## §ayudantes. Para curiosos: los ayudantes por dentro

Este apartado es opcional. Al principio ejecutaste una celda larguísima sin leerla. `comprueba` ya la conoces del apartado §equipo. Queda la cámara lenta.

La idea es muy simple. Python tiene un modo espía: `sys.settrace(f)` le dice «**antes de ejecutar cada línea, llama a la función `f`** y cuéntale por dónde vas y cómo están las cajas». Aquí tienes una cámara lenta en miniatura:
'''), code('''import sys

def espia(marco, suceso, dato):
    if marco.f_code.co_name == "sumar" and suceso == "line":
        print("Voy a ejecutar la línea", marco.f_lineno, "y las cajas están así:", dict(marco.f_locals))
    return espia

def sumar(numeros):
    total = 0
    for n in numeros:
        total = total + n
    return total

sys.settrace(espia)
resultado = sumar([10, 20])
sys.settrace(None)
print("Resultado:", resultado)'''), md('''
- `espia` es una función que se entrega a otra **sin paréntesis**, la cuarta idea del apartado §equipo.
- `marco` es un objeto con todo lo que hay en ese momento: `marco.f_lineno` es el número de línea y `marco.f_locals`, las cajas, como un diccionario.
- `sys.settrace(None)` apaga el modo espía.

La versión grande hace esto mismo y, en lugar de escribir cada paso, lo **añade a una lista**. Al terminar, recorre la lista con un bucle y va pegando textos con f-strings hasta formar la tabla. Vuelve a la celda de los ayudantes y échale otro vistazo:

| Trozo | Qué hace |
|---|---|
| `en_corto(valor)` | Escribe un dato sin que ocupe demasiado: recorta los textos largos y de una tabla solo dice el tamaño |
| `ast.parse(celda)` | Lee la celda sin ejecutarla, para saber qué líneas guardan algo y cuáles son un `for`, un `if` o un `def` |
| `apuntar(...)` | Añade un paso a la lista `pasos`, y compara las cajas con las de antes para saber cuáles han cambiado |
| `espia(...)` | La que Python llama en cada línea. También sabe cuándo se entra en una función y cuándo se sale: de ahí las flechas ↳ |
| Las últimas líneas | Dibujan la tabla en HTML, el idioma de las páginas web |

No hace falta entenderla entera. Pero fíjate en lo que ves ahora: listas, diccionarios, bucles, `if`, funciones y textos. **Casi todas son las piezas que has aprendido en este cuaderno.** Las que no te suenen, como `try`, `with` o la línea que empieza por `@`, no las necesitas todavía.
''')]
