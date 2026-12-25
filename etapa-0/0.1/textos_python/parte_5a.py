"""Py0.1, parte 5, primer bloque: las piezas de Python de la parte 1, un escalón más arriba
(números, textos, listas, diccionarios, decisiones, bucles y funciones)."""
from .piezas import P_EXTRA, TALLER, code, lento, md, turno

CELDAS = [md('''
# Parte 5. Las mismas herramientas, un escalón más arriba

Con las partes 1 a 4 puedes leer los cuadernos de los temas 0.1, 0.2 y 0.3. A partir de ahí las herramientas son las mismas, pero se usan de maneras más complicadas: listas con miles de intentos, funciones que reciben funciones, tablas con cuatro direcciones, objetos que fabricas tú.

Esta parte **vuelve a cada herramienta y la lleva hasta ahí**. Los ejemplos se parecen a lo que harás en los temas siguientes, en pequeño: un mundo escrito en texto, una memoria de intentos, una red que aprende, un entorno para practicar. Así, cuando los veas de verdad, lo nuevo será la robótica, y no el Python.

## §segunda. Cómo usar esta parte

**No la estudies de un tirón.** Lee cada apartado justo antes de necesitarlo. Este es el orden que te aconsejo:

| Antes de… | Lee los apartados |
|---|---|
| Tema 0.4: errores y archivos | §mas_textos (textos), §archivos (guardar), §defensas (protegerse de los fallos) y, del §mas_numeros, solo «Distancias y ángulos» |
| Tema 0.5: tablas y gráficas | §formas (la forma de una tabla) y §mas_graficas (más gráficas) |
| Etapa 1: un mundo con física | §mas_numeros (números que cambian paso a paso) |
| Etapa 2: se mueve y se ve | §matrices (multiplicar tablas), §mas_mujoco (preguntar a MuJoCo), §mas_listas (listas que recuerdan), §mas_azar (ruido y suerte) y §lotes (miles de fotos) |
| Etapa 3: se reconoce | §mas_bucles (bucles de entrenamiento), §mas_funciones (funciones que fabrican funciones), §clases (tus propios objetos), §programas hasta su ejercicio, §mirar_mas (mirar mejor), §mas_graficas si no lo leíste ya, §entrenar (una red por dentro), §pytorch (de NumPy a PyTorch) y, para el tema 3.9, la última pieza del §piezas_sueltas |
| Etapa 5: mueve cosas | §mas_diccionarios (diccionarios dentro de diccionarios), §mas_decidir (decidir por fases), §entorno (`reset` y `step`), §experimentos (comparar sin engañarse), §piezas_sueltas (siete piezas que irán saliendo) y el resto de §programas (fuera del cuaderno) |
| Etapa 14: el robot real | §mensajes (programas que se avisan) |

El apartado §examen2 es un segundo examen de lectura, con código como el de las etapas 3 a 14. Haz una lectura rápida ahora, para ver adónde vas, y el examen de verdad cuando hayas leído lo demás.

**Para empezar cualquiera de ellos** hacen falta dos celdas: la de los ayudantes (apartado §celda) y la de aquí abajo. Es **el taller de P0.1 entero**, el mismo que recorriste en la parte 3, en una sola celda. Ya no debería asustarte.
'''), code(TALLER + P_EXTRA, True), md('''
## §mas_numeros. Números que cambian paso a paso

**Ya sabes** hacer cuentas y guardar el resultado. **Lo nuevo:** las cuentas se repiten miles de veces, y cada vez cambian un número un poquito. Así funcionan un simulador, el control de un motor y el aprendizaje de una red.

### Cambiar una caja sin repetir su nombre

| Escribes | Es lo mismo que |
|---|---|
| `x += 5` | `x = x + 5` |
| `x -= 5` | `x = x - 5` |
| `x *= 0.5` | `x = x * 0.5` |
| `x /= 2` | `x = x / 2` |

La celda reduce a la mitad el tamaño del paso en cada vuelta:
'''), code('''paso = 0.1
for vuelta in range(5):
    print(f"vuelta {vuelta}: paso {paso:.4f}")
    paso *= 0.5'''), md('''
Un número que se multiplica en cada vuelta por algo menor que 1 **se va apagando**. En los temas 3.11 y 5.2 verás líneas como `paso *= 0.99`: se empieza con cambios grandes, para avanzar deprisa, y se acaba con cambios finos, para afinar.

### Tu primer simulador, en dos líneas (temas 1.1 y 1.2)

¿Cómo sabe MuJoCo dónde estará un cubo que cae? Corta el tiempo en pasitos y en cada uno hace dos cuentas:

- la gravedad cambia un poco la **velocidad**;
- la velocidad cambia un poco la **altura**.

A cámara lenta, con pasos muy grandes, de una décima de segundo:
'''), lento('''altura = 2.0
velocidad = 0.0
dt = 0.1
for paso in range(3):
    velocidad += -9.81 * dt
    altura += velocidad * dt'''), md('''
`dt` es la duración del paso; se lee «de-te» y verás ese nombre en todas partes. `9.81` es la gravedad de la Tierra: en cada segundo de caída, la velocidad cambia 9,81 metros por segundo. El signo menos dice que hacia abajo. Fíjate en cómo la altura baja cada vez más deprisa.

Ahora con los pasos de MuJoCo, 2 milésimas, y hasta tocar el suelo:
'''), code('''import math

altura = 2.0
velocidad = 0.0
tiempo = 0.0
dt = 0.002
while altura > 0:
    velocidad += -9.81 * dt
    altura += velocidad * dt
    tiempo += dt

print("Llega al suelo a los", round(tiempo, 3), "segundos")
print("Según la fórmula:   ", round(math.sqrt(2 * 2.0 / 9.81), 3), "segundos")'''), md('''
Casi idéntico, y sin saber ninguna fórmula: solo sumando trocitos. **Todo simulador es este bucle** con más cuentas dentro. En el tema 1.2 lo escribirás entero y lo compararás con MuJoCo.

### La cuenta que hace cada motor (tema 2.2)

El control más usado en robótica se llama PD. Es una línea:

```text
 fuerza = rigidez × (meta − ángulo)  −  freno × velocidad
          └── tira hacia la meta ──┘    └─ frena si va rápido ─┘
```

Los motores de tu mano simulada hacen justo esa cuenta en cada paso, con una rigidez de 3 y un freno de 0,01. Vamos a pillarlos en pleno movimiento y a hacerla nosotros:
'''), code('''mujoco.mj_resetData(modelo, datos)
ordenar("indice", 60)
mujoco.mj_step(modelo, datos, nstep=5)      # 5 pasos: el dedo acaba de arrancar
mujoco.mj_forward(modelo, datos)

meta = np.radians(60)
angulo = datos.joint("if_mcp").qpos[0]
velocidad = datos.joint("if_mcp").qvel[0]
fuerza = 3 * (meta - angulo) - 0.01 * velocidad

print("Nuestra cuenta:", round(float(fuerza), 4))
print("MuJoCo dice:   ", round(float(datos.actuator("if_mcp_act").force[0]), 4))'''), md('''
La misma. `qpos` es la posición de la articulación y `qvel`, su velocidad (*q* es la letra con la que se nombran los ángulos de un robot). Van en radianes y en radianes por segundo. Y `force`, en la última línea, es la fuerza que está haciendo ese motor.

### Hacer algo cada cierto número de vueltas

`paso % 250` es lo que sobra al dividir entre 250. Da 0 en el 250, el 500, el 750… Con eso se escribe el error cada muchas vueltas, o se saca una foto cada 20 pasos:
'''), code('''for paso in range(1, 1001):
    if paso % 250 == 0:
        print("Paso", paso, ": aquí guardaría una copia")'''), md('''
### Infinito, y «no es un número»

Hay dos decimales especiales. `float("inf")` es **infinito**: más grande que cualquier otro. Es el mejor arranque para buscar un mínimo, porque el primer dato siempre le gana; mejor que el 1000 que poníamos a ojo.

El otro es `nan`, *not a number*, «no es un número». Sale de cuentas imposibles y es traicionero. **Adivina antes de ejecutar** qué contesta a cada pregunta:
'''), code('''menor = float("inf")
print("¿5 es menor que infinito?", 5 < menor)

roto = float("inf") - float("inf")
print("roto vale", roto, "y roto + 1 vale", roto + 1)
print("¿Menor que 5?", roto < 5)
print("¿Mayor que 5?", roto > 5)
print("¿Igual a sí mismo?", roto == roto)
print("La pregunta buena:", math.isnan(roto))'''), md('''
Dos cosas que te ahorrarán horas:

- **`nan` se contagia.** Todo lo que se calcula con él sale `nan`. Si una red escribe `error: nan`, algo se descontroló antes, normalmente un paso demasiado grande (tema 3.11).
- **A `<`, `>`, `<=`, `>=` y `==` contesta siempre que no.** (A `!=`, «¿son distintos?», contesta que sí, hasta comparado consigo mismo.) Un `if error < limite:` no se queja: simplemente no entra. Por eso existe `math.isnan(x)`, y `np.isnan(tabla)` para tablas.

### Comparar decimales con margen

`0.1 + 0.2 == 0.3` da `False` (apartado §numeros). En lugar de escribir el margen a mano, se usa `math.isclose`; con tablas, `np.allclose`:
'''), code('''print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
print(np.allclose(np.array([0.1 + 0.2, 1.0]), np.array([0.3, 1.0])))'''), md('''
### Limitar un número, o una tabla entera: `np.clip`

Un motor real no puede hacer más fuerza que la que tiene. Con un número ya sabes: `min(max(x, 0), 90)`. Con una tabla, `np.clip(tabla, mínimo, máximo)` recorta todos sus números de golpe:
'''), code('''pedidos = np.array([-15.0, 40.0, 120.0])
print(np.clip(pedidos, 0, 90))'''), md('''
### Distancias y ángulos: `hypot` y `atan2` (temas 0.4 y 1.4)

`math.hypot(ancho, alto)` da la distancia en línea recta entre dos puntos, y `math.atan2(alto, ancho)`, hacia dónde apunta, en radianes (`math.degrees` los pasa a grados, como `np.degrees`). Entre la yema del índice estirado y la misma yema a 60 grados:
'''), code('''import math

c1, f1 = 336, 284
c2, f2 = 310, 115
print("Está a", round(math.hypot(c2 - c1, f2 - f1)), "píxeles de donde estaba")
print("en la dirección de", round(math.degrees(math.atan2(f1 - f2, c2 - c1))), "grados")'''), md('''
Cero grados sería hacia la derecha y 90, hacia arriba: 99 es casi en vertical, un poco hacia la izquierda. (Se resta `f1 - f2`, y no al revés, porque las filas crecen hacia abajo.)

> **Para recordar:** `x += cambio` en un bucle es el corazón de los simuladores y del aprendizaje. `% n == 0` significa «cada n vueltas». `nan` se contagia, y nunca es menor, mayor ni igual que nada. `np.clip` recorta.
'''), *turno('''
Completa el control PD con un **límite de fuerza**: el resultado no puede pasar de `limite` ni bajar de `-limite`. Es lo que añadirás a tus motores en el tema 2.3.
''', '''def fuerza_pd(meta, angulo, velocidad, limite):
    fuerza = 3 * (meta - angulo) - 0.01 * velocidad
    return ...

comprueba(fuerza_pd(1.0, 0.5, 10, 2), 1.4)
comprueba(fuerza_pd(1.0, 0.0, 0, 2), 2)
comprueba(fuerza_pd(-1.0, 0.0, 0, 2), -2)''', ['''    return min(max(fuerza, -limite), limite)'''],
    "Es `min(max(x, 0), 90)` con otros dos topes. ¿Cuál es el de abajo? ¿Y el de arriba?",
    "La segunda prueba pediría 3 y se queda en 2. También vale `float(np.clip(fuerza, -limite, limite))`."), md('''
## §mas_textos. Textos largos: mundos, nombres y tablas

**Ya sabes** pegar textos y rellenar huecos con f-strings. **Lo nuevo:** textos de muchas líneas que describen un mundo entero, partir un texto en trozos, y formatos para informes.

### Un mundo escrito en un texto (tema 1.1)

Entre tres comillas, `"""`, un texto puede ocupar **varias líneas**. MuJoCo sabe construir un mundo a partir de un texto así, escrito en un formato que se llama XML:
'''), code('''mundo = """
<mujoco>
  <worldbody>
    <light pos="0 -1 3"/>
    <geom type="plane" size="1 1 0.1" rgba="0.3 0.35 0.45 1"/>
    <body name="cubo" pos="0 0 0.4">
      <freejoint/>
      <geom type="box" size="0.05 0.05 0.05" rgba="1 0.3 0.2 1"/>
    </body>
  </worldbody>
</mujoco>
"""
mi_modelo = mujoco.MjModel.from_xml_string(mundo)
mis_datos = mujoco.MjData(mi_modelo)

for medida in range(4):
    mujoco.mj_step(mi_modelo, mis_datos, nstep=100)
    altura = mis_datos.body("cubo").xpos[2]
    print(f"A los {mis_datos.time:.1f} s, el cubo está a {altura:.3f} m")'''), md('''
Has creado un mundo y lo has visto caer. `mis_datos.body("cubo").xpos` es dónde está ese cuerpo, en metros: tres números, dos para el suelo y el tercero para la altura. Por eso `[2]` es la altura.

XML se lee como cajas dentro de cajas, y cada caja es una **etiqueta**:

| Trozo | Qué significa |
|---|---|
| `<mujoco>` … `</mujoco>` | Una etiqueta que se abre y se cierra (con `/`). Lo de en medio va dentro |
| `<worldbody>` | El mundo: todo lo que existe está dentro |
| `<light pos="0 -1 3"/>` | Una luz. Acaba en `/>`: se abre y se cierra a la vez, porque no lleva nada dentro |
| `<geom type="plane" .../>` | El suelo: una forma de tipo plano |
| `pos="0 0 0.4"`, `rgba="..."` | Los datos de la etiqueta. Siempre entre comillas, y los números separados por **espacios**, no por comas |
| `<body name="cubo" ...>` | Un cuerpo con nombre, a 40 centímetros de altura |
| `<freejoint/>` | «Puede moverse libremente». Sin esto, se quedaría clavado en el aire |
| `<geom type="box" size="0.05 …"/>` | Su forma: una caja. `size` es **la mitad** del lado, así que mide 10 centímetros |

El cubo acaba a 0,05 metros: su centro queda a medio lado del suelo.

El modelo de la mano LEAP es esto mismo, con muchas más etiquetas. Antes lo cargabas de un archivo, con `from_xml_path`; aquí, de un texto, con `from_xml_string`.

### Fabricar texto con una función

¿Y si quieres tres cubos? No se copia y se pega: se escribe una función que **devuelve el texto** de un cubo, y se juntan los trozos con `"".join(lista)`:
'''), code('''def cubo(nombre, x, color):
    return f"""
    <body name="{nombre}" pos="{x} 0 0.4">
      <freejoint/>
      <geom type="box" size="0.05 0.05 0.05" rgba="{color}"/>
    </body>"""

colores = ["1 0.3 0.2 1", "0.2 0.8 0.3 1", "0.3 0.5 1 1"]
trozos = [cubo(f"cubo_{i}", (i - 1) * 0.2, colores[i]) for i in range(3)]

mundo = f"""
<mujoco>
  <worldbody>
    <light pos="0 -1 3"/>
    <geom type="plane" size="1 1 0.1" rgba="0.3 0.35 0.45 1"/>
    {"".join(trozos)}
  </worldbody>
</mujoco>"""

mi_modelo = mujoco.MjModel.from_xml_string(mundo)
mis_datos = mujoco.MjData(mi_modelo)
mujoco.mj_step(mi_modelo, mis_datos, nstep=80)

ojo = mujoco.Renderer(mi_modelo, height=240, width=320)
ojo.update_scene(mis_datos)
mediapy.show_image(ojo.render())
ojo.close()'''), md('''
- `f"""..."""` es una f-string de varias líneas: rellena los huecos `{nombre}`, `{x}` y `{color}`.
- `"".join(trozos)` pega todos los textos de la lista. Lo que hay antes del punto es lo que pone **entre medias**; aquí, nada.
- `ojo.close()` cierra al dibujante cuando ya no hace falta.

La foto los pilla a medio caer, con su sombra debajo.

Así se fabrican mesas llenas de piezas (7.2, 11.5) o un mundo distinto en cada intento (6.3).

### Partir y juntar: `split` y `join`

`texto.split("_")` parte un texto por donde haya un `_` y da la lista de trozos. `"_".join(lista)` hace lo contrario. Los nombres de los 16 motores llevan dentro el dedo y la articulación, y así se sacan (tema 2.1):
'''), code('''nombre = modelo.actuator(0).name
print(nombre, "→", nombre.split("_"))
print(" + ".join(["if", "mcp", "act"]))

dedos = {}
for i in range(modelo.nu):
    dedo, articulacion, _ = modelo.actuator(i).name.split("_")
    if dedo not in dedos:
        dedos[dedo] = []
    dedos[dedo].append(articulacion)

for dedo in dedos:
    print(dedo, ":", ", ".join(dedos[dedo]))'''), md('''
Es un patrón muy útil, **agrupar**: si es la primera vez que sale ese dedo, se le prepara una lista vacía; después se apunta. Con un bucle has descrito el cuerpo entero de la mano.

### Preguntarle cosas a un texto

`texto.startswith("if")` pregunta si **empieza** por eso; `texto.endswith("_act")`, si **acaba** así; y `"mcp" in texto`, si lo lleva dentro. Las tres contestan `True` o `False`, así que sirven de filtro en una lista en una línea:
'''), code('''nombres = [modelo.actuator(i).name for i in range(modelo.nu)]
print("Del índice:", [n for n in nombres if n.startswith("if")])
print("Nudillos:  ", [n for n in nombres if "mcp" in n])
print("¿Acaba en _act?", all(n.endswith("_act") for n in nombres))'''), md('''
### Formatos para informes

| Formato | Qué hace | Ejemplo | Resultado |
|---|---|---|---|
| `{x:+.1f}` | Pone siempre el signo | `f"{3.2:+.1f}"` | `+3.2` |
| `{x:.1%}` | Lo escribe como porcentaje | `f"{0.875:.1%}"` | `87.5%` |
| `{x:,}` | Separa los miles, con comas | `f"{172800:,}"` | `172,800` |
| `{x:.1e}` | Notación científica | `f"{0.00012:.1e}"` | `1.2e-04` |
| `{t:<10}` | Texto pegado a la izquierda, en 10 huecos | `f"{'red':<10}"` | `red       ` |
| `{x=}` | El nombre de la caja y su valor | `f"{paso=}"` | `paso=0.1` |

El último es una joya para buscar fallos: escribe el nombre por ti.
'''), code('''vuelta, error, aciertos, intentos = 40, 0.00012, 175, 200
print(f"{vuelta=} {error=:.1e}")
print(f"Acierto: {aciertos / intentos:.1%}  ({aciertos} de {intentos:,})")'''), md('''
### Nombres de archivo que se ordenan bien (tema 2.5)

Los textos se ordenan letra a letra, como en un diccionario, y ahí `"10"` va antes que `"2"`. `sorted` da la lista ordenada (apartado §mas_listas). **Adivina** en qué orden saldrán estas fotos:
'''), code('''print(sorted(["foto_1", "foto_2", "foto_10"]))
print(sorted([f"foto_{n:04d}" for n in [1, 2, 10]]))'''), md('''
Por eso verás siempre `{n:04d}`. Con las fotos desordenadas, cada una se emparejaría con la orden de otra, y la red aprendería cosas falsas sin dar ningún error.

> **Para recordar:** `"""` para varias líneas. Un mundo de MuJoCo es un texto con etiquetas, y se puede fabricar con funciones. `split` parte, `join` junta. `{x:.1%}` y `{x=}` para informes y para buscar fallos.
'''), *turno('''
Un sensor manda sus medidas en una línea de texto, separadas por punto y coma: el dedo, el ángulo y la fila. Pártela, y saca el ángulo como **decimal** y la fila como **entero**.
''', '''linea = "indice;59.1;115"
trozos = ...
angulo = ...
fila = ...
comprueba(trozos, ["indice", "59.1", "115"])
comprueba(angulo, 59.1)
comprueba(fila, 115)
comprueba(str(fila), "115")''', ['''trozos = linea.split(";")''', '''angulo = float(trozos[1])''', '''fila = int(trozos[2])'''],
    "`split` da siempre textos. Después hay que convertirlos con `float` y con `int` (apartado §tipos).",
    "Los archivos CSV (tablas guardadas como texto, una fila por línea) y muchos sensores reales hablan así. Olvidar la conversión es el error más común: `\"59.1\" * 2` da `\"59.159.1\"`."), *turno('''
Escribe la función `esfera(nombre, altura)`, que devuelva el texto de una bola de 5 centímetros de radio a esa altura. Copia la forma de `cubo`: el tipo es `sphere` y su `size` es un solo número, `0.05`.
''', '''def esfera(nombre, altura):
    return ...

prueba = "<mujoco><worldbody><geom type='plane' size='1 1 0.1'/>" + esfera("bola", 0.3) + "</worldbody></mujoco>"
m = mujoco.MjModel.from_xml_string(prueba)
d = mujoco.MjData(m)
mujoco.mj_step(m, d, nstep=1000)
comprueba(round(float(d.body("bola").xpos[2]), 2), 0.05)''', ['''    return f"""
    <body name="{nombre}" pos="0 0 {altura}">
      <freejoint/>
      <geom type="sphere" size="0.05"/>
    </body>"""'''],
    "Empieza por `f\"\"\"` y no olvides `<freejoint/>`. Aquí no hay `x` ni `color`: pon `pos=\"0 0 {altura}\"` y quita el `rgba`. Mientras sigan los tres puntos, la celda da un error: es normal.",
    "Tras dos segundos, la bola descansa en el suelo, con el centro a un radio de altura: 0,05. Si te sale 0,3, falta el `<freejoint/>`.", falla=True), md('''
## §mas_listas. Listas que recuerdan: la memoria del robot

**Ya sabes** llenar una lista y recorrerla. **Lo nuevo:** ordenarla, mirar solo lo último, olvidar lo viejo y darle la vuelta. Es lo que se hace con la experiencia de un robot: miles de intentos guardados en fila.

### Ordenar por lo que tú digas

`sorted(lista)` da una lista **nueva**, ordenada de menor a mayor. Con `reverse=True`, al revés. Pero ¿y si cada dato es una pareja, como (orden, fallo)? Hay que decirle **por qué parte ordenar**:
'''), code('''intentos = [(38.0, 31), (57.8, 29), (52.2, 14), (48.9, 4), (20.1, 85)]

print(sorted([31, 29, 14, 4]))
print(sorted(intentos))

def su_fallo(intento):
    return intento[1]

print(sorted(intentos, key=su_fallo))
print(sorted(intentos, key=lambda intento: intento[1])[:2])'''), md('''
- La segunda línea ordena por el primer dato de cada pareja, la orden. No es lo que queríamos.
- `key=su_fallo` le entrega una **función** (apartado §equipo). Python se la aplica a cada intento y ordena por lo que devuelve.
- `lambda intento: intento[1]` es **la misma función, sin nombre**, escrita en el sitio donde se usa. Se lee: «dado un intento, devuelve su dato 1». Los dos puntos hacen de `return`.
- `[:2]` se queda con los dos primeros: **los dos mejores**.

Quedarse con los mejores intentos y probar cosas parecidas es una manera de aprender que funciona de verdad (5.1). `min` y `max` también admiten `key`: `min(intentos, key=lambda i: i[1])`.

### Rebanadas con truco

| Escribes | Qué da | Para qué |
|---|---|---|
| `lista[-3:]` | Los **tres últimos** | Lo que acaba de pasar (6.4) |
| `lista[:-1]` | Todos menos el último | Comparar cada foto con la siguiente |
| `lista[::2]` | Uno de cada dos | Un vídeo con la mitad de fotos |
| `lista[::-1]` | La lista del revés | Repasar un intento desde el final (5.5) |
| `lista[i:i + 4]` | Cuatro seguidos, desde el `i` | Un trozo de movimiento (10.5) |
'''), code('''filas = [284, 250, 205, 158, 115, 82, 61]
print("Las tres últimas:", filas[-3:])
print("Una de cada dos: ", filas[::2])
print("Del revés:       ", filas[::-1])
print("Ventanas de 3:   ", [filas[i:i + 3] for i in range(len(filas) - 2)])'''), md('''
La última es la **ventana deslizante**: un marco de tres datos que avanza de uno en uno. Sale en los filtros (4.2), en las redes con memoria (6.4) y en las que predicen varios movimientos de golpe (10.5).

### Una lista que olvida: `deque`

La memoria no puede crecer para siempre. `deque(maxlen=3)` es como una lista con sitio para tres: cuando entra el cuarto, **el más viejo se cae**. (No admite rebanadas: para quedarte con `[-2:]`, pásala antes a lista, `list(ultimas)[-2:]`.)
'''), lento('''from collections import deque

ultimas = deque(maxlen=3)
for fila in [284, 205, 115, 61]:
    ultimas.append(fila)'''), md('''
Mira el último `append`: ha desaparecido el 284. En el tema 5.7, la **memoria de experiencia** será un `deque` con sitio para miles de intentos.

### Dar la vuelta a la tabla: `zip(*lista)`

La experiencia se guarda **intento a intento**: lo que vi, lo que hice, la nota. Para aprender se necesita **columna a columna**: todo lo que vi, todo lo que hice, todas las notas.

```text
 guardada por intentos              dada la vuelta
 [(284, 5, -134),                   vistas:   (284, 249, 205)
  (249, 5,  -99),        ──►        acciones: (5, 5, 3)
  (205, 3,  -55)]                   notas:    (-134, -99, -55)
```
'''), code('''memoria = [(284, 5, -134), (249, 5, -99), (205, 3, -55)]
vistas, acciones, notas = zip(*memoria)
print("Vistas:  ", vistas)
print("Acciones:", acciones)
print("Notas:   ", notas)'''), md('''
El asterisco **saca los datos de la lista** y los entrega sueltos: `zip(*memoria)` es como escribir `zip(memoria[0], memoria[1], memoria[2])`. Después `zip` va juntando los primeros, los segundos y los terceros. No hace falta que te salga solo: basta con que, al verlo, pienses «**aquí le da la vuelta a la tabla**». Está en casi todos los programas de aprendizaje por refuerzo.

### Un lote al azar

Para aprender no se usa toda la memoria a la vez, sino un puñado al azar:
'''), code('''azar = np.random.default_rng(0)
elegidos = azar.choice(len(memoria), size=2, replace=False)
lote = [memoria[i] for i in elegidos]
print("Posiciones elegidas:", elegidos)
print("Lote:", lote)'''), md('''
`azar.choice(3, size=2, replace=False)` saca 2 posiciones distintas de entre 0, 1 y 2. `replace=False` significa «sin repetir», como sacar bolas sin devolverlas a la bolsa.

### Otras operaciones que verás

| Escribes | Qué hace |
|---|---|
| `lista.pop()` | Saca el último dato y te lo entrega |
| `lista.pop(0)` | Saca el primero: una cola, como la de una tienda |
| `lista.insert(0, x)` | Mete `x` en la posición 0 |
| `del lista[2]` | Borra el dato 2 |
| `set(lista)` | Los datos **sin repetir** y sin orden |
| `len(set(lista))` | Cuántos distintos hay: cuántos efectos ha descubierto la mano (5.9) |
| `primero, *resto = lista` | El primero en una caja y **todos los demás** en otra, como lista |
'''), code('''visitadas = ["A", "B", "A", "C", "B", "A"]
print("Casillas distintas:", len(set(visitadas)))

pendientes = ["coger", "girar", "dejar"]
while pendientes:
    tarea = pendientes.pop(0)
    print("Hago:", tarea, "| quedan:", pendientes)'''), md('''
`while pendientes:` significa «mientras la lista no esté vacía» (apartado §decidir). Así se recorre una lista de tareas que puede ir cambiando por el camino.

> **Para recordar:** `sorted(..., key=...)` ordena por lo que digas, y `lambda` es una función sin nombre. `[-3:]`, lo último. `deque(maxlen=n)` olvida lo viejo. `zip(*lista)` da la vuelta a la tabla.
'''), *turno('''
De esta lista de intentos (orden, fallo), quédate con las **órdenes** de los tres mejores, los de menor fallo, empezando por el mejor.
''', '''intentos = [(38.0, 31), (57.8, 29), (52.2, 14), (45.0, 8), (48.9, 4), (20.1, 85)]
mejores = ...
ordenes = ...
comprueba(ordenes, [48.9, 45.0, 52.2])''', ['''mejores = sorted(intentos, key=lambda i: i[1])[:3]''', '''ordenes = [i[0] for i in mejores]'''],
    "Ordena por el dato 1, corta los tres primeros y después saca el dato 0 de cada uno con una lista en una línea.",
    "La media de esas tres órdenes, 48,7, ya es mejor que cualquiera de los seis intentos: en la simulación deja la yema a 3 filas de la meta."), md('''
## §mas_diccionarios. Diccionarios dentro de diccionarios

**Ya sabes** consultar un dato por su nombre. **Lo nuevo:** diccionarios que guardan listas, tablas u otros diccionarios. Es la forma en que se guardan los ajustes de un experimento, lo que ve un robot o lo que vale cada casilla.

### Todo lo que ve el robot en un instante (tema 10.1)
'''), code('''instante = {
    "foto": foto(),
    "angulos": {"indice": 59.1, "pulgar": 39.8},
    "ordenes": [60, 40],
    "tarea": "tocar la mesa",
}
print("Ángulo del pulgar:", instante["angulos"]["pulgar"])
print("Segunda orden:", instante["ordenes"][1])
for clave, valor in instante.items():
    print(f"{clave:>8}: {type(valor).__name__}")'''), md('''
`instante["angulos"]["pulgar"]` se lee de izquierda a derecha, como un camino: del instante, los ángulos; de ellos, el del pulgar. Una **demostración** será una lista de instantes como este.

`type(valor).__name__` da el nombre del tipo como texto, sin adornos. Es la manera rápida de saber qué hay dentro de un diccionario ajeno.

### Contar por tipos, y el valor de reserva: `.get`

`d["x"]` da un `KeyError` si la clave no está. `d.get("x", 0)` no: devuelve 0 en ese caso. Con eso, contar cosas es una línea (modos de fallo, tema 13.4):
'''), lento('''fallos = ["resbala", "choca", "resbala"]
cuenta = {}
for fallo in fallos:
    cuenta[fallo] = cuenta.get(fallo, 0) + 1'''), md('''
La primera vez que sale «resbala» no hay cuenta, así que toma el 0 de reserva y suma 1. La segunda vez ya hay un 1.

### Copiar unos ajustes cambiando solo uno (tema 5.8)

Un experimento se describe con un diccionario de ajustes. Para probar otro igual **menos en una cosa**:
'''), code('''base = {"paso": 0.1, "vueltas": 300, "semilla": 0}
prueba = {**base, "paso": 0.01}
print("Base:  ", base)
print("Prueba:", prueba)

def describe(paso, vueltas, semilla):
    return f"{vueltas} vueltas con paso {paso} y semilla {semilla}"

print(describe(**prueba))'''), md('''
- `{**base, "paso": 0.01}`: los dos asteriscos **vuelcan** dentro todo lo de `base`; lo que escribes detrás lo corrige. `base` no cambia.
- `describe(**prueba)`: también vuelcan un diccionario **en los paréntesis de una función**. Es como escribir `describe(paso=0.01, vueltas=300, semilla=0)`. Las claves tienen que llamarse como los parámetros.

Verás `entrenar(**config)` muchas veces. Se lee: «entrena con estos ajustes».

### Una tabla de casillas (tema 5.4)

La clave puede ser una **pareja**. Así se guarda cuánto vale cada casilla de una mesa: `valor[(fila, columna)]`. Aquí, cada una vale menos cuanto más lejos está de la meta, en la esquina de arriba a la derecha. (`join` es del apartado §mas_textos; `key` y `lambda`, del §mas_listas.)
'''), code('''valor = {(f, c): -(f + (3 - c)) for f in range(3) for c in range(4)}

for f in range(3):
    print(" ".join(f"{valor[(f, c)]:3d}" for c in range(4)))

aqui = (2, 1)
vecinas = [(1, 1), (2, 0), (2, 2)]
mejor = max(vecinas, key=lambda casilla: valor[casilla])
print("Desde", aqui, "conviene ir a", mejor)'''), md('''
- `{clave: valor for ...}` es un **diccionario en una línea**, el hermano de la lista en una línea. Lleva dos `for`: todas las filas y, en cada una, todas las columnas.
- `max(vecinas, key=...)` elige la casilla **cuyo valor** es mayor, no la casilla mayor. Hay un empate, y gana la primera que encuentra.

«Mira las casillas de alrededor y ve a la que más vale» es, tal cual, cómo decide el robot del tema 5.4. Lo difícil, y lo interesante, será aprender esos valores sin que nadie los escriba.

### Una lista de diccionarios es una tabla de resultados
'''), code('''resultados = [
    {"metodo": "azar", "acierto": 0.31, "minutos": 2},
    {"metodo": "reglas", "acierto": 0.78, "minutos": 0},
    {"metodo": "red", "acierto": 0.93, "minutos": 45},
]
for r in sorted(resultados, key=lambda r: r["acierto"], reverse=True):
    print(f"{r['metodo']:<8} {r['acierto']:>6.0%} {r['minutos']:>4d} min")

rapidos = [r["metodo"] for r in resultados if r["minutos"] < 10]
print("En menos de 10 minutos:", rapidos)'''), md('''
(Son números inventados.) Cada diccionario es una fila con nombre en las columnas. Se ordena (apartado §mas_listas), se filtra (apartado §enlinea) y se escribe con los formatos del apartado §mas_textos. Así compararás métodos en los temas 5.8 y 13.3.

> **Para recordar:** `d["a"]["b"]` es un camino. `d.get(clave, reserva)` no se queja. `{**base, "x": 1}` copia cambiando algo, y `f(**ajustes)` los entrega a una función. La clave puede ser una pareja.
'''), *turno('''
Agrupa: a partir de la lista de pruebas (dedo, si ha acertado), construye un diccionario con **cuántos aciertos** lleva cada dedo, también los que no llevan ninguno, que saldrán con un 0.
''', '''pruebas = [("indice", True), ("pulgar", False), ("indice", True), ("pulgar", True), ("anular", False)]
aciertos = {}
for dedo, bien in pruebas:
    ...
comprueba(aciertos, {"indice": 2, "pulgar": 1, "anular": 0})''', ['''    aciertos[dedo] = aciertos.get(dedo, 0) + bien'''],
    "Es el contador de fallos. ¿Qué pasa si sumas `True` o `False` a un número?",
    "`True` cuenta como 1 y `False` como 0 (apartado §tipos), así que sumar `bien` cuenta los aciertos. Y el anular aparece con un 0, que también es información."), md('''
## §mas_decidir. Decidir por fases: la máquina de estados

**Ya sabes** decidir con `if`. **Lo nuevo:** decidir teniendo en cuenta **en qué fase estás**. Coger una pieza no es una decisión, son varias seguidas: acercarse, cerrar, levantar, dejar.

### Preguntas encadenadas, y por qué importa el orden

`0 <= x <= 90` pregunta las dos cosas a la vez, como en matemáticas. Y en `a and b`, si `a` es falso, Python **ni siquiera mira** `b`:
'''), code('''angulo = 45
print(0 <= angulo <= 90)

punto = None
if punto is not None and punto[1] < 100:
    print("La yema está arriba")
else:
    print("O no la veo, o está abajo")'''), md('''
Con `punto` a `None`, `punto[1]` daría un error; pero no se llega a calcular, porque la primera pregunta ya ha dicho que no. **Primero la pregunta que protege, después la que usa el dato.** Al revés, `punto[1] < 100 and punto is not None`, explota.

### La máquina de estados (tema 8.5)

Una caja, `estado`, recuerda la fase. En cada instante, el programa mira la fase y lo que siente, y decide si toca pasar a la siguiente:

```text
              orden 70                ángulo > 65             15 tics
  abierta ───────────────► cerrando ───────────────► sujetando ───────┐
     ▲                                                                │
     │              ángulo < 3                        orden 0         │
     └────────────────────────────── abriendo ◄───────────────────────┘
```
'''), code('''mujoco.mj_resetData(modelo, datos)
estado = "abierta"
espera = 0
fotos = []

for tic in range(30):                      # 30 instantes de 0,04 segundos
    angulo = angulo_real("indice")
    antes = estado

    if estado == "abierta":
        ordenar("indice", 70)
        estado = "cerrando"
    elif estado == "cerrando" and angulo > 65:
        espera = 0
        estado = "sujetando"
    elif estado == "sujetando":
        espera += 1
        if espera == 15:
            ordenar("indice", 0)
            estado = "abriendo"
    elif estado == "abriendo" and angulo < 3:
        estado = "abierta"

    if estado != antes:
        print(f"{datos.time:4.2f} s, {angulo:5.1f} grados: {antes} → {estado}")
    fotos += dejar_pasar(0.04)

mediapy.show_video(fotos, fps=25)'''), md('''
Fíjate en tres cosas:

- **El bucle no espera a nadie.** Da una vuelta cada 0,04 segundos, y en cada una solo hace una pregunta. Así puede atender a la vez a otras cosas, como una parada de emergencia.
- **`elif estado == "cerrando" and angulo > 65`**: la fase y la condición para salir de ella. Si no se cumple, no pasa nada y se vuelve a mirar en el instante siguiente.
- `antes` guarda el estado del principio de la vuelta, para poder contar los cambios.

Este programa de reglas será el rival a batir de las redes que entrenes (8.6, 13.3). Y a veces gana.

### Las preguntas de seguridad van primero

En un robot real, la primera pregunta de cada vuelta es siempre la misma (tema 14.3):

```python
if fuerza > LIMITE or tiempo_sin_noticias > 0.1:
    parar_todo()
    estado = "parada"
elif estado == "cerrando" and ...:
```

Al ir la primera, gana a todas las demás, sea cual sea la fase. Y de «parada» no se sale solo: hace falta una persona.

> **Para recordar:** `a and b` no mira `b` si `a` es falso: la pregunta que protege va delante. Una máquina de estados es una caja `estado` y un `if` por fase, dentro de un bucle que nunca se detiene a esperar.
'''), *turno('''
Es más fácil probar una máquina de estados si la decisión está en una **función**: recibe la fase y el ángulo, y devuelve la fase siguiente. Complétala con estas reglas: de `"cerrando"` se pasa a `"sujetando"` si el ángulo supera 65; de `"abriendo"`, a `"abierta"` si baja de 3; en cualquier otro caso, se queda como está.
''', '''def siguiente(estado, angulo):
    ...

comprueba(siguiente("cerrando", 70), "sujetando")
comprueba(siguiente("cerrando", 1), "cerrando")
comprueba(siguiente("abriendo", 1), "abierta")
comprueba(siguiente("abriendo", 70), "abriendo")''', ['''    if estado == "cerrando" and angulo > 65:
        return "sujetando"
    if estado == "abriendo" and angulo < 3:
        return "abierta"
    return estado'''],
    "Dos `if` con `and`, cada uno con su `return`, y un último `return` para «en cualquier otro caso».",
    "Una función así se prueba sin robot, en un instante y con los casos raros que quieras. Es una costumbre muy buena: **separar la decisión del movimiento**."), md('''
## §mas_bucles. Bucles de entrenamiento: lotes, vueltas y paradas

**Ya sabes** repetir, contar y quedarte con lo mejor. **Lo nuevo:** la forma que tienen casi todos los entrenamientos del curso: dos bucles, uno dentro de otro, y en el centro tres pasos: predecir, comparar y corregir.

### Partir los datos en lotes (temas 3.5 y 5.6)

`range(0, 7, 3)` cuenta de 3 en 3: 0, 3, 6. Con una rebanada, cada número marca dónde empieza un **lote**:
'''), lento('''datos_de_practica = [10, 11, 12, 13, 14, 15, 16]
for inicio in range(0, len(datos_de_practica), 3):
    lote = datos_de_practica[inicio:inicio + 3]'''), md('''
El último lote sale más corto, y no pasa nada: las rebanadas no se quejan si se acaban los datos. En inglés, lote es *batch*, y una pasada por todos los datos es una **época**, *epoch*.

### La forma de casi todos los entrenamientos

La celda aprende el `k` del apartado §aprender, pero como se hace de verdad: desordenando los datos en cada época, por lotes, y escribiendo el error solo de vez en cuando.
'''), code('''azar = np.random.default_rng(0)
filas = azar.uniform(5, 60, 40)                     # 40 observaciones inventadas
grados = 0.34 * filas + azar.normal(0, 0.5, 40)     # 0,34 grados por fila, con algo de ruido

k = 0.0
for epoca in range(1, 31):
    orden = azar.permutation(40)
    for inicio in range(0, 40, 8):
        lote = orden[inicio:inicio + 8]
        error = k * filas[lote] - grados[lote]
        k -= 0.00002 * (error * filas[lote]).mean()
    if epoca % 10 == 0:
        fallo = np.abs(k * filas - grados).mean()
        print(f"época {epoca:2d}: k = {k:.4f}, fallo medio {fallo:.2f} grados")'''), md('''
| Línea | Qué hace |
|---|---|
| `azar.uniform(5, 60, 40)`, `azar.normal(0, 0.5, 40)` | El tercer número es cuántos quieres. `uniform` los reparte por igual entre 5 y 60; `normal` da un ruido casi siempre pequeño alrededor de 0 (apartado §mas_azar) |
| `for epoca in range(1, 31):` | 30 pasadas por todos los datos |
| `orden = azar.permutation(40)` | Los números de 0 a 39, barajados |
| `for inicio in range(0, 40, 8):` | Cinco lotes de ocho |
| `lote = orden[inicio:inicio + 8]` | Ocho posiciones al azar |
| `filas[lote]` | Con NumPy, **una lista de posiciones entre corchetes saca esos datos**, todos a la vez |
| `error = ...` | El error de los ocho, en una sola cuenta |
| `k -= 0.00002 * (...).mean()` | La corrección, con la media de los ocho |

**Quédate con la silueta:** épocas por fuera, lotes por dentro, predecir, comparar, corregir. La volverás a ver, casi calcada, en todos los temas con redes.

### Parar a tiempo (temas 3.5 y 3.11)

Si lleva varias vueltas sin mejorar, seguir es perder el tiempo, o algo peor. Se cuenta **cuánto lleva sin mejorar**. (`float("inf")` es infinito, para que el primer error siempre gane; apartado §mas_numeros.)
'''), lento('''errores = [9.0, 5.0, 4.0, 4.2, 4.1, 3.9]
mejor = float("inf")
sin_mejorar = 0
for error in errores:
    if error < mejor:
        mejor = error
        sin_mejorar = 0
    else:
        sin_mejorar += 1
    if sin_mejorar == 2:
        break'''), md('''
Se ha parado con 4.0, y el 3.9 no ha llegado a verlo. La **paciencia** (aquí, 2) es un ajuste: con poca, te rindes demasiado pronto; con mucha, pierdes horas.

### Un intento completo: «hasta que acabe» (tema 5.3)

Un intento de un robot no se sabe cuánto durará. Se repite mientras no haya terminado, **con un tope por si acaso**:

```python
terminado = False
pasos = 0
while not terminado and pasos < 200:
    ...
    pasos += 1
```

El tope es obligatorio: sin él, una mano que no consigue la tarea se quedaría intentándolo para siempre.

### Una función que va entregando: `yield`

Una función con `yield` no lo devuelve todo de golpe. Entrega un dato, **se queda en pausa**, y sigue por donde iba cuando le piden el siguiente. Míralo a cámara lenta:
'''), lento('''def por_lotes(datos, cuantos):
    for inicio in range(0, len(datos), cuantos):
        yield datos[inicio:inicio + cuantos]

for lote in por_lotes([10, 11, 12], 2):
    print(lote)'''), md('''
En el paso 7 vuelve a entrar en la función y, en el 8, `inicio` pasa de 0 a 2: ha seguido por donde iba, sin empezar de cero. Sirve para recorrer 50.000 fotos sin tenerlas todas en memoria. En PyTorch, el que entrega los lotes se llama `DataLoader`, y se usa igual: `for lote in cargador:`.

> **Para recordar:** épocas por fuera, lotes por dentro. `tabla[lista_de_posiciones]` saca varios datos a la vez. Todo bucle de intentos lleva un tope. `yield` entrega y se queda esperando.
'''), *turno('''
¿Cuántas correcciones hace un entrenamiento de 10 épocas con 100 datos y lotes de 32? Piensa cuántos lotes salen de 100 datos, contando el que se queda corto.
''', '''correcciones = ...

cuenta = 0
for epoca in range(10):
    for inicio in range(0, 100, 32):
        cuenta += 1
comprueba(correcciones, cuenta)''', ['''correcciones = 40'''],
    "`range(0, 100, 32)` da 0, 32, 64 y 96.",
    "Son 4 lotes por época, el último de solo 4 datos, y 10 épocas. Con redes como las de la etapa 3, «entrenado durante 1.000 pasos» habla de correcciones, no de épocas. (En la etapa 5, «pasos» suele ser otra cosa: los instantes que ha vivido el robot.)"), md('''
## §mas_funciones. Funciones que reciben, devuelven y fabrican funciones

**Ya sabes** escribir una receta y entregarla a otra. **Lo nuevo:** leer las que escriben otros, que vienen llenas de adornos, y fabricar funciones a medida.

### Leer la primera línea de una función ajena

```python
def evaluar(politica, intentos: int = 20, *, ver: bool = False) -> float:
```

| Trozo | Qué significa |
|---|---|
| `politica` | Obligatorio |
| `intentos: int = 20` | Se espera un entero; si no lo das, 20 |
| `*` | Lo que va detrás **hay que darlo por su nombre**: `ver=True` |
| `-> float` | Devuelve un decimal |

Los tipos, `: int` y `-> float`, son **notas para quien lee**: Python no las comprueba. Verás también `list[float]` (una lista de decimales), `np.ndarray` (una tabla) y `int | None` (un entero o nada).

### Cuántos datos, los que quieras: `*args` y `**kwargs`
'''), code('''def media(*numeros):
    return sum(numeros) / len(numeros)

def informe(titulo, **datos):
    print(titulo)
    for nombre, valor in datos.items():
        print("  ", nombre, "=", valor)

print(media(10, 20, 60))
informe("Prueba 3", paso=0.01, aciertos=17)'''), md('''
- `*numeros` recoge **todos los datos sueltos** en una tupla.
- `**datos` recoge **todos los que llevan nombre** en un diccionario.

Por costumbre se llaman `*args` y `**kwargs`. En código ajeno suelen significar «lo que me den, se lo paso tal cual a otra función».

### Una función que fabrica funciones

Una **política** es la función que decide: recibe lo que ve el robot y devuelve qué hacer. ¿Y si quieres probar la misma idea con más o menos fuerza? Se escribe una fábrica:
'''), code('''def hacer_politica(ganancia, meta):
    def politica(fila):
        return ganancia * (fila - meta)
    return politica

suave = hacer_politica(0.1, meta=150)
fuerte = hacer_politica(0.5, meta=150)
print("Con la yema en la fila 250:", suave(250), "y", fuerte(250), "grados")'''), md('''
`hacer_politica` devuelve **una función**, sin ejecutarla. Cada una se queda con la `ganancia` y la `meta` que tenía al nacer, como quien sale de casa con la mochila hecha. En el tema 5.5, en lugar de una ganancia, la mochila llevará los pesos de una red.

### Cambiar la nota cambia lo que aprende (tema 5.10)

Esta función busca la mejor orden **según la nota que le des**. No sabe qué quieres de verdad: solo ve la nota. (`max` con `key` y `lambda` son del apartado §mas_listas: «la orden que da más nota».)
'''), code('''def ver_fila(orden):
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=1000)
    return buscar_yema(foto(), "indice")[1]

def mejor_orden(nota):
    return max(range(0, 91, 15), key=lambda orden: nota(ver_fila(orden)))

buena = mejor_orden(lambda fila: -abs(fila - 150))
tramposa = mejor_orden(lambda fila: -fila)

print("«Acércate a la fila 150»: elige", buena, "grados, fila", ver_fila(buena))
print("«Cuanto más arriba, mejor»: elige", tramposa, "grados, fila", ver_fila(tramposa))'''), md('''
Queríamos la yema cerca de la fila 150. La segunda nota parecía razonable, «premio que suba», y la mano la ha obedecido al pie de la letra: se ha ido arriba del todo. **No ha fallado la mano; ha fallado la nota.** Y el programa que busca es el mismo: solo ha cambiado la función que se le entrega.

### ⚠️ La trampa de la lista por defecto

Este fallo está en programas de gente con años de oficio. **¿Qué escribirá la segunda llamada?**
'''), code('''def apuntar(dato, lista=[]):
    lista.append(dato)
    return lista

print(apuntar(1))
print(apuntar(2))'''), md('''
La lista por defecto se crea **una sola vez**, al guardar la receta, y todas las llamadas comparten la misma. Por eso en código bien escrito verás esto:

```python
def apuntar(dato, lista=None):
    if lista is None:
        lista = []
    lista.append(dato)
    return lista
```

> **Para recordar:** `: int` y `-> float` son notas para quien lee. `*args` y `**kwargs` recogen lo que venga. Una función puede devolver otra, con su mochila de datos. Nunca una lista vacía como valor por defecto.
'''), *turno('''
Escribe la fábrica `hacer_nota(meta, margen)`. Devuelve una función que recibe una fila y contesta 1 si está a `margen` filas o menos de la meta, y 0 si no. Es la nota más honrada que hay: conseguido o no conseguido.
''', '''def hacer_nota(meta, margen):
    def nota(fila):
        ...
    return nota

nota = hacer_nota(150, margen=5)
comprueba([nota(150), nota(154), nota(160), nota(145), nota(100)], [1, 1, 0, 1, 0])''', ['''        return 1 if abs(fila - meta) <= margen else 0'''],
    "La distancia es `abs(fila - meta)`. Para elegir entre 1 y 0, el `if` en una línea del apartado §decidir.",
    "Con esta nota no hay trampas, pero tiene otro problema: casi siempre da 0, y la mano no sabe si va por buen camino. Equilibrar las dos cosas es el arte del tema 5.10.")]
