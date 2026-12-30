"""El cuaderno C3.7: mínimos cuadrados, redundancia, singularidades y freno. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, GEOMETRIA, HECHO, MEMORIA, PLANO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- P. Lo que usa este cuaderno ---
montar_ojo()
plano = plano_del_fabricante("indice")
RELAJADO = np.array(RELAJADA[:4], float)

def dedo(angulos):
    return yema_con_geometria(plano, angulos)

def tabla_de_efectos(funcion, angulos, paso=0.01):
    """La de P3.7, con un paso más fino."""
    ahora = funcion(angulos)
    return np.column_stack([(funcion(np.array(angulos, float) + paso * np.eye(len(angulos))[m]) - ahora) / paso for m in range(len(angulos))])

def articulaciones(angulos):
    """Dónde están el nudillo, el medio, la punta y la yema, vistos de lado."""
    puntos = []
    for hasta, punto in [(0, plano["centros"][0]), (2, plano["centros"][2]), (3, plano["centros"][3]), (4, plano["yema"])]:
        for n in reversed(range(hasta)):
            centro = plano["centros"][n]
            punto = centro + matriz_de_giro(plano["ejes"][n], plano["sentidos"][n] * angulos[n]) @ (punto - centro)
        puntos.append(punto[[0, 2]])
    return np.array(puntos)

print("Taller listo.")
'''

C = [md(r'''
# C3.7 · El camino de vuelta

**Etapa 3, se reconoce. Cuaderno de ciencia.** Acompaña a P3.7.

## Qué vas a entender hoy

En P3.7, una orden de NumPy hacía el trabajo difícil: `lstsq`. Es de las más útiles de toda la ingeniería: ajusta rectas, calibra cámaras, mueve robots y corrige satélites. Hoy verás qué hace por dentro, y que son **dos líneas**.

1. Qué quiere decir *la mejor solución* cuando no hay ninguna perfecta. La clave es un ángulo recto.
2. Qué pasa cuando hay **infinitas** soluciones: los movimientos invisibles.
3. Por qué un dedo estirado vuelve locos a los robots, y el **freno** que lo arregla.
4. Por qué esto llega en cuatro pasos, y la montaña con niebla, en cientos.

Hay cinco «✏ Tu turno». Calcula hora y tres cuartos; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("¿Qué es la tabla de efectos, o jacobiano?", "Cuánto mueve la yema cada motor, en cada dirección. Una columna por motor."),
    ("¿Cuánto vale el producto escalar de dos flechas perpendiculares?", "Cero."),
    ("¿Qué hace el freno de los pesos, de C3.5?", "Cobra por los números grandes: la red solo los usa si le compensa."),
]), md('''
## 1. Preparar el taller

El de siempre.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + MEMORIA + HECHO + RECTAS + ANTORCHA + PLANO + GEOMETRIA + CORRECTOR + EXTRA, True), md('''
## 2. El punto más cercano forma un ángulo recto

Un perro está atado a un raíl recto y quiere acercarse a un hueso. No puede llegar, porque el raíl no pasa por ahí. ¿Dónde se pone? Donde la línea que lo une al hueso forma **ángulo recto** con el raíl. Cualquier otro sitio está más lejos.
'''), code('''railes, hueso = np.array([2.0, 1.0]), np.array([1.5, 3.0])
cuanto = (railes * hueso).sum() / (railes * railes).sum()
figura, cuadro = plt.subplots(figsize=(5.5, 4.2))
cuadro.plot(*np.outer([-0.5, 2.3], railes).T, color=GRIS, linewidth=2, label="el raíl: todo lo que se puede conseguir")
for otro in (0.3, 1.9):
    cuadro.plot(*np.array([otro * railes, hueso]).T, ":", color=GRIS)
cuadro.plot(*np.array([cuanto * railes, hueso]).T, color=ROJO, linewidth=2.5, label="lo que sobra")
cuadro.plot(*(cuanto * railes), "o", color=AZUL, markersize=11, label="lo más cerca que se puede")
cuadro.plot(*hueso, "*", color="#c08a00", markersize=17, label="lo que se quiere")
cuadro.set_aspect("equal")
cuadro.set_ylim(-0.8, 4.9)
cuadro.legend(fontsize=8, loc="upper left")
plt.show()'''), md(r'''
Ajustar una recta es lo mismo, con más dimensiones. Tus mandos solo alcanzan unas cuantas combinaciones: el raíl. Los datos son el hueso. Y la mejor solución es aquella en la que **lo que sobra es perpendicular a cada columna de la tabla**.

Dicho de otra manera: en lo que sobra ya no queda **nada** que las columnas puedan aprovechar.
'''), *turno('''
Lo que sobra es lo que se quería menos lo que se consigue. Lo que se consigue es `tabla @ mandos`.

La celda usa los balbuceos de P3.2, ajusta la recta con `lstsq` y calcula el producto escalar de lo que sobra con cada columna.
''', '''def lo_que_sobra(tabla, mandos, y):
    return ...

comprueba(numeros(respuesta_de(lo_que_sobra, np.array([[1.0, 0.0], [0.0, 2.0]]), np.array([3.0, 1.0]), np.array([3.0, 5.0]))), [0.0, 3.0])
album_ordenes, _, album_ojos, _ = leer_album()
lado, columna = album_ordenes[:200, 1], album_ojos[:200, 0, 0]
se_ve = ~np.isnan(columna)
lado, columna = lado[se_ve], columna[se_ve]
tabla = np.column_stack([lado, np.ones(len(lado))])                     # una columna por mando: la cuesta y la altura
if hecho(lo_que_sobra, np.eye(2), np.ones(2), np.ones(2)):
    mejor = np.linalg.lstsq(tabla, columna, rcond=None)[0]
    for nombre, mandos in [("la mejor recta", mejor), ("otra parecida", mejor + np.array([0.1, 1.0]))]:
        sobra = lo_que_sobra(tabla, mandos, columna)
        print(f"{nombre:<16} error {con_coma(np.sqrt((sobra ** 2).mean()), 2)} | por la columna del lado {con_coma(tabla[:, 0] @ sobra + 0.0, 2)} | por la de unos {con_coma(tabla[:, 1] @ sobra + 0.0, 2)}")''', [
    '''    return y - tabla @ mandos'''],
    "`y - tabla @ mandos`.",
    "Con la mejor recta salen **ceros**: ángulo recto con las dos columnas. Con cualquier otra, no.",
    titulo="Lo que sobra"), md(r'''
## 3. Dos líneas

Si lo que sobra tiene que ser perpendicular a cada columna, el producto escalar con cada una es cero. Y hacer el producto escalar con todas las columnas a la vez es multiplicar por la **traspuesta**:

$$A^T (y - A m) = 0 \quad\Rightarrow\quad (A^T A)\, m = A^T y$$

Queda un sistema de ecuaciones con tantas ecuaciones como mandos, de los que resolvías en el instituto. `np.linalg.solve(M, v)` encuentra la `m` que cumple `M @ m = v`.
'''), *turno('''
Resuelve: `M` es `tabla.T @ tabla`, y `v` es `tabla.T @ y`.
''', '''def minimos_cuadrados(tabla, y):
    return ...

comprueba(numeros(respuesta_de(minimos_cuadrados, np.array([[1.0, 1.0], [2.0, 1.0], [3.0, 1.0]]), np.array([3.0, 5.0, 7.0]))), [2.0, 1.0])
if hecho(minimos_cuadrados, np.eye(2), np.ones(2)):
    print("tú:    ", numeros(minimos_cuadrados(tabla, columna), 4))
    print("lstsq: ", numeros(np.linalg.lstsq(tabla, columna, rcond=None)[0], 4))''', [
    '''    return np.linalg.solve(tabla.T @ tabla, tabla.T @ y)'''],
    "`np.linalg.solve(tabla.T @ tabla, tabla.T @ y)`.",
    "La recta de P3.2, el plano de P3.3 y la calibración de cualquier cámara. Dos líneas de álgebra, y ni un paso cuesta abajo. (`lstsq` usa un camino más delicado con los decimales, pero busca lo mismo.)",
    titulo="Mínimos cuadrados"), md('''
> **Para recordar:** la mejor solución deja una sobra perpendicular a todo lo que podías usar.

## 4. Cuando sobran soluciones: el movimiento invisible

En la recta había 200 datos y 2 mandos: **no había** solución perfecta. En el dedo pasa lo contrario: 3 condiciones y 4 motores. Hay **infinitas**.

Eso quiere decir que existe una combinación de giros que mueve los motores **y no mueve la yema**. Haz la prueba: apoya la yema del índice en la mesa y mueve el nudillo arriba y abajo sin levantarla.

NumPy la encuentra con una orden, `np.linalg.svd`. Su última fila es la combinación que menos efecto tiene:
'''), code('''postura = np.array([55.0, 0, 75, 0])
invisible = np.linalg.svd(tabla_de_efectos(dedo, postura))[2][-1]
print("El movimiento invisible:", numeros(invisible, 2), "→ por la tabla, mueve la yema", numeros(tabla_de_efectos(dedo, postura) @ invisible, 3), "mm")'''), *turno('''
Escribe un paso de `cuanto` grados por el movimiento invisible: a los ángulos se les suma `cuanto` veces la combinación.

La celda da muchos pasos pequeños (vuelve a calcular la combinación en cada uno, porque la tabla caduca) y dibuja el dedo.
''', '''def paso_invisible(angulos, invisible, cuanto):
    return ...

comprueba(numeros(respuesta_de(paso_invisible, np.array([60.0, 0.0]), np.array([0.6, -0.8]), 10)), [66.0, -8.0])
if hecho(paso_invisible, np.ones(4), np.ones(4), 1):
    figura, cuadro = plt.subplots(figsize=(8, 4.2))
    angulos, antes = postura, invisible * np.sign(invisible[3])             # el sentido en que la punta se dobla
    for paso in range(101):
        if paso % 25 == 0:
            puntos = articulaciones(angulos)
            cuadro.plot(*puntos.T, "o-", linewidth=2.5, label=f"nudillo {angulos[0]:.0f}, medio {angulos[2]:.0f}, punta {angulos[3]:.0f}")
        ahora = np.linalg.svd(tabla_de_efectos(dedo, angulos))[2][-1]
        ahora = ahora * np.sign(ahora @ antes)                              # siempre hacia el mismo lado
        angulos, antes = paso_invisible(angulos, ahora, 1.0), ahora
    cuadro.set_aspect("equal")
    cuadro.set_xlim(-60, 110)
    cuadro.set_xlabel("hacia delante (mm)")
    cuadro.set_ylabel("hacia arriba (mm)")
    cuadro.legend(fontsize=8, loc="right")
    plt.show()
    print("Tras 101 pasos de un grado, la yema se ha desplazado", con_coma(np.linalg.norm(dedo(angulos) - dedo(postura)), 2), "mm")''', [
    '''    return angulos + cuanto * invisible'''],
    "`angulos + cuanto * invisible`.",
    "Cinco dedos distintos, una sola yema. A esto se le llama **redundancia**, y es un regalo: puedes tocar el botón *y además* esquivar un obstáculo. Tu brazo tiene siete giros para seis condiciones, por eso puedes mover el codo sin soltar el pomo.",
    titulo="El movimiento invisible"), md('''
Entre todas, `lstsq` elige la solución que **menos** mueve los motores: la que no lleva nada de movimiento invisible.

**Buen sitio para parar.**
'''), md('''
## 5. El dedo estirado

Estira el brazo del todo hacia una pared. Ahora intenta que la mano avance **un centímetro más**. No puedes: ningún giro la lleva hacia delante. Solo hacia los lados.

A eso se le llama **singularidad**. Justo en ese punto es imposible. Lo peligroso es **cerca**: se puede, pero hacen falta giros enormes. Pidamos siempre lo mismo, 10 milímetros hacia atrás, con el dedo cada vez más estirado:
'''), code('''quiero = np.array([-10.0, 0.0, 0.0])
for doblado in [40, 20, 10, 5, 2, 1]:
    T = tabla_de_efectos(dedo, [5, 0, doblado, doblado])
    print(f"medio y punta a {doblado:>2} grados: lstsq pide giros de {numeros(np.linalg.lstsq(T, quiero, rcond=None)[0], 0)}")'''), md(r'''
**Trescientos grados** para un centímetro. Un robot industrial que obedezca eso da un latigazo. Por eso llevan avisos, topes de velocidad y posturas prohibidas.

El arreglo ya lo conoces: es **el freno de C3.5**. Cobramos por los giros grandes. Queremos acercarnos a lo pedido **y** girar poco:

$$\text{castigo} = |\text{lo que sobra}|^2 + \text{freno} \cdot |\text{giros}|^2$$

Y en las dos líneas del apartado 3 solo cambia una cosa: a `tabla.T @ tabla` se le suma el freno en la diagonal, `freno * np.eye(n)`, con `n` mandos.
'''), *turno('''
Añade el freno a tus mínimos cuadrados.
''', '''def con_freno(tabla, y, freno):
    n = tabla.shape[1]
    return ...

comprueba(numeros(respuesta_de(con_freno, np.array([[1.0, 0.0], [0.0, 2.0]]), np.array([2.0, 5.0]), 1.0)), [1.0, 2.0])
if hecho(con_freno, np.eye(2), np.ones(2), 1.0):
    doblados = np.geomspace(1, 60, 40)
    figura, cuadros = plt.subplots(1, 2, figsize=(12, 3.6))
    for freno, color, nombre in [(1e-9, ROJO, "sin freno"), (0.02, "#c08a00", "freno 0,02"), (0.1, VERDE, "freno 0,1"), (1, AZUL, "freno 1")]:
        giros, sobras = [], []
        for doblado in doblados:
            T = tabla_de_efectos(dedo, [5, 0, doblado, doblado])
            g = con_freno(T, quiero, freno)
            giros.append(np.abs(g).max())
            sobras.append(np.linalg.norm(quiero - T @ g))
        cuadros[0].plot(doblados, giros, color=color, linewidth=2, label=nombre)
        cuadros[1].plot(doblados, sobras, color=color, linewidth=2)
    cuadros[0].set_ylim(0, 100)
    cuadros[0].set_ylabel("el giro más grande que pide (grados)")
    cuadros[1].set_ylabel("lo que se queda corto (mm)")
    for cuadro in cuadros:
        cuadro.set_xlabel("cuánto está doblado el dedo (grados)")
    cuadros[0].legend(fontsize=8.5)
    plt.show()''', [
    '''    return np.linalg.solve(tabla.T @ tabla + freno * np.eye(n), tabla.T @ y)'''],
    "`np.linalg.solve(tabla.T @ tabla + freno * np.eye(n), tabla.T @ y)`.",
    "A la izquierda, la línea roja se dispara y las otras no. A la derecha, el precio: con el dedo estirado, el freno se queda corto. Es un trato justo: **mejor llegar tarde que dar un latigazo**. Y con el dedo doblado, un freno pequeño no se nota.",
    titulo="Un freno para los giros"), md('''
Fíjate en lo que acabas de hacer: la misma idea sirve para que una **red** no memorice y para que un **robot** no pegue golpes. En matemáticas son la misma ecuación. (Y otro regalo: con el freno puesto, nunca hay infinitas soluciones. Por eso `llegar_mirando`, en P3.7, lo llevaba.)
'''), md('''
## 6. ¿Por qué tan deprisa?

La montaña con niebla también sirve para esto. La cuesta del error, con esta tabla, es `tabla.T @ falta`. Comparemos.
'''), *turno('''
Escribe un paso cuesta abajo: los ángulos, más `paso` veces la traspuesta de la tabla por lo que falta.
''', '''def bajar_la_cuesta(angulos, tabla, falta, paso):
    return ...

comprueba(numeros(respuesta_de(bajar_la_cuesta, np.array([10.0, 10.0]), np.array([[1.0, 0.0], [0.0, 2.0]]), np.array([5.0, 5.0]), 0.1)), [10.5, 11.0])
if hecho(bajar_la_cuesta, np.ones(2), np.eye(2), np.ones(2), 0.1) and hecho(con_freno, np.eye(2), np.ones(2), 1.0):
    meta = np.array([60.0, 10.0, 215.0])
    formas = {"cuesta abajo": lambda a, T, f: bajar_la_cuesta(a, T, f, 0.3), "con la tabla, sin freno": lambda a, T, f: a + con_freno(T, f, 1e-9),
              "con la tabla, freno 0,1": lambda a, T, f: a + con_freno(T, f, 0.1)}
    plt.figure(figsize=(7.5, 3.6))
    for (nombre, forma), color in zip(formas.items(), [GRIS, ROJO, VERDE]):
        angulos, errores = RELAJADO.copy(), []
        for _ in range(250):
            falta = meta - dedo(angulos)
            errores.append(np.linalg.norm(falta))
            angulos = forma(angulos, tabla_de_efectos(dedo, angulos), falta)
        print(f"{nombre:<24} baja de una décima de milímetro en {int(np.argmax(np.array(errores) < 0.1)):>3} pasos")
        plt.plot(np.arange(1, 251), np.maximum(errores, 1e-4), color=color, linewidth=2, label=nombre)
    plt.xscale("log")
    plt.yscale("log")
    plt.xticks([1, 3, 10, 30, 100, 250], ["1", "3", "10", "30", "100", "250"])
    plt.yticks([0.001, 0.1, 10], ["0,001", "0,1", "10"])
    plt.minorticks_off()
    plt.xlabel("pasos")
    plt.ylabel("lo que falta (mm)")
    plt.legend(fontsize=8.5)
    plt.show()''', [
    '''    return angulos + paso * tabla.T @ falta'''],
    "`angulos + paso * tabla.T @ falta`.",
    "La cuesta solo dice **hacia dónde**. La tabla dice también **cuánto**, y corrige que un motor mande más que otro: es normalizar, como en C3.3, pero perfecto y en cada paso.",
    titulo="Cuesta abajo"), md('''
¿Por qué no se entrenan así las redes? Porque `tabla.T @ tabla` tiene tantas filas y columnas como mandos. Con 4, dieciséis números. Con los 515 de tu red, 265.000. Con mil millones, harían falta cuatro millones de discos de un terabyte para guardar una sola tabla, y hay que rehacerla en cada paso. **Pocos mandos: mínimos cuadrados. Muchos: cuesta abajo.**
'''), md('''
## 7. Lo que ve la mano

En P3.7, la mano mirándose tenía **dos** condiciones (columna y fila) y cuatro motores. Así que hay **dos** movimientos invisibles, y no uno. Son estos:
'''), code('''en_la_foto = lambda a: a_pixel(dedo(a))
T = tabla_de_efectos(en_la_foto, postura)
invisibles = np.linalg.svd(T)[2][2:]
for giro in invisibles:
    print("Diez grados por", numeros(giro, 2), "→ en la foto se mueve", con_coma(np.linalg.norm(en_la_foto(postura + 10 * giro) - en_la_foto(postura)), 1),
          "píxeles; en el espacio,", con_coma(np.linalg.norm(dedo(postura + 10 * giro) - dedo(postura)), 1), "mm")'''), md('''
En la foto, menos de medio píxel. En el espacio, **medio centímetro**: la yema se acerca o se aleja del ojo **por la misma línea de visión**, y él no lo nota. Lo que un solo ojo no ve, se mide aquí con todas las letras: es un movimiento invisible.

Para arreglarlo hace falta una condición más: otro ojo, el tacto, o un modelo del cuerpo. La mano ya tiene el tercero.
'''), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Obedecer a `lstsq` cerca de una singularidad | Un latigazo | Freno, y un tope de grados por paso |
| Freno enorme «por seguridad» | No llega nunca | El más pequeño que evite los latigazos |
| `np.linalg.inv(tabla)` | Error: la tabla no es cuadrada | Mínimos cuadrados |
| Medir la tabla una vez | Vale cerca, y miente lejos | Volver a medirla |
| Olvidar la columna de unos al ajustar una recta | La recta pasa por cero a la fuerza | `np.column_stack([x, np.ones(len(x))])` |

## 9. Qué está simplificado

- **Los límites de los motores** los hemos puesto recortando. Hay métodos que los tienen en cuenta al decidir, y son mejores cuando se está cerca del tope.
- **El freno** ha sido un número fijo. Los robots buenos lo suben solo cuando se acercan a una singularidad.
- **La orientación** de la yema no la hemos pedido, solo el sitio. Con ella son seis condiciones, y llega en la etapa 7.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.7. Lo nuevo está en P.

| Orden | Qué hace |
|---|---|
| `tabla_de_efectos(funcion, angulos)` | La de P3.7, con un paso de una centésima de grado |
| `articulaciones(angulos)` | Dónde están los puntos del dedo, vistos de lado, para dibujarlo |

| En las celdas | Qué es |
|---|---|
| `np.linalg.solve(M, v)` | Resuelve un sistema de ecuaciones |
| `np.linalg.svd(T)[2][-1]` | De la tabla, la combinación de motores con menos efecto |
| `np.geomspace(1, 60, 40)` | 40 números de 1 a 60, cada uno el anterior por lo mismo |
| `1e-9` | 0,000000001 |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Mínimos cuadrados | Encontrar los mandos que dejan la sobra más pequeña |
| Redundancia | Tener más motores que condiciones |
| Singularidad | Postura en la que alguna dirección se vuelve imposible |
| Mínimos cuadrados amortiguados | Con freno para los giros |

**Sigue en P3.8.** La mano se busca por el color de sus pegatinas. Se las vamos a quitar. Tendrá que aprender a reconocer **la forma de un dedo**, como tú.
''')]
