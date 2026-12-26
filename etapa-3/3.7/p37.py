"""El cuaderno P3.7: llevar la yema a un punto, con el plano y mirándose. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, GEOMETRIA, HECHO, PLANO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- P. Lo que usa este cuaderno ---
montar_ojo()
plano = plano_del_fabricante("indice")
RELAJADO = np.array(RELAJADA[:4], float)                       # los cuatro motores del índice, en reposo

def dedo(angulos):
    """El modelo del índice: de cuatro ángulos, a dónde está la yema."""
    return yema_con_geometria(plano, angulos)

def mover_y_mirar(cual, angulos):
    """Mueve un dedo de verdad, espera a que llegue y mira en qué píxel se ve su yema."""
    mandar(con_este_dedo(cual, angulos))
    mujoco.mj_step(modelo, datos, nstep=300)
    return yemas_de(foto())[DEDOS.index(cual)]

def pintar_puntos(imagen, pixeles, color=(255, 255, 255)):
    """El rastro que deja la yema."""
    copia = imagen.copy()
    for c, f in np.round(np.array(pixeles)).astype(int):
        copia[max(f - 1, 0):f + 2, max(c - 1, 0):c + 2] = color
    return copia

print("Taller listo. La yema del índice, en reposo, está en", numeros(dedo(RELAJADO), 1), "milímetros.")
'''

P = [md(r'''
# P3.7 · «Ahí»

**Etapa 3, se reconoce. Cuaderno de práctica.** Va después de C3.6.

## Qué vas a hacer hoy

Cuando coges un vaso no piensas *«hombro 32 grados, codo 71»*. Piensas **«ahí»**, y el brazo se apaña. Hasta ahora la mano solo sabe el camino de ida: de los ángulos, al sitio. Hoy aprende **el de vuelta**: tú eliges el sitio, y ella encuentra los ángulos.

Se llama *cinemática inversa*. Lo haremos de dos maneras:

- **Con un modelo de su cuerpo**: el plano de P3.6, o la red de P3.5.
- **Sin ningún modelo, solo mirándose.** Esta es la que hacía falta para que la mano se valga por sí misma.

Al terminar, tu mano **dibujará en el aire**, y llevará la yema a cualquier punto de su propia foto, incluso si alguien le mueve el ojo.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es la cinemática directa?", "De los ángulos, al sitio donde está la yema."),
    ("¿Cómo se mide una derivada con números?", "Se mueve un poquito la entrada, y se divide lo que cambia la salida entre lo que has movido."),
    ("¿Qué dicen las columnas de una matriz?", "Dónde acaba cada flecha básica."),
]), md('''
## 1. Preparar el taller

El de siempre. Lleva tu cinemática directa de P3.6. La función `dedo(angulos)` la usa con el índice.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + PLANO + GEOMETRIA + CORRECTOR + EXTRA, True), md('''
## 2. Una tabla: qué hace cada motor

Si no sabes cómo funciona algo, **toca un mando y mira qué pasa**. Movemos un grado cada motor, por separado, y apuntamos cuánto se desplaza la yema. Sale una tabla con una **columna por motor**:

| | nudillo | lado | medio | punta |
|---|---|---|---|---|
| hacia delante (mm por grado) | … | … | … | … |
| hacia el lado | … | … | … | … |
| hacia arriba | … | … | … | … |

Es la derivada de C1.1, con cuatro mandos y tres resultados. Los libros la llaman **jacobiano**, por un matemático apellidado Jacobi. Tú puedes llamarla *la tabla de efectos*.
'''), *turno('''
Rellena la columna del motor `m`: el sitio con ese motor un `paso` más allá, menos el sitio de ahora, dividido entre el `paso`. `otros` ya tiene ese motor movido.

`funcion` es cualquier modelo del cuerpo que, dados los ángulos, diga el sitio.
''', '''def tabla_de_efectos(funcion, angulos, paso=1.0):
    ahora = funcion(angulos)
    columnas = []
    for m in range(len(angulos)):
        otros = np.array(angulos, float)
        otros[m] = otros[m] + paso
        columnas.append(...)
    if columnas[0] is ...: return ...
    return np.column_stack(columnas)

de_prueba = lambda a: np.array([2 * a[0] + a[1], 5 * a[1]])
T = tabla_de_efectos(de_prueba, [1.0, 1.0])
comprueba(numeros(T), [[2.0, 1.0], [0.0, 5.0]])
if T is not ...:
    print("La tabla del índice, en reposo (milímetros por grado):")
    print(f"{'':<16}{'nudillo':>9}{'lado':>9}{'medio':>9}{'punta':>9}")
    for nombre, fila in zip(["hacia delante", "hacia el lado", "hacia arriba"], tabla_de_efectos(dedo, RELAJADO)):
        print(f"{nombre:<16}" + "".join(f"{con_coma(v + 0.0, 2):>9}" for v in fila))''', [
    '''        columnas.append((funcion(otros) - ahora) / paso)'''],
    "`(funcion(otros) - ahora) / paso`.",
    "Léela por columnas: el motor de lado solo mueve la yema de lado, y los otros tres no la mueven nada en esa dirección. Y por filas: para subir, el mejor es el nudillo.",
    titulo="Tocar cada mando"), md('''
## 3. Leer la tabla al revés

La tabla contesta: *«si giro tanto, ¿cuánto se mueve?»*. Queremos lo contrario: *«si quiero moverme tanto, ¿cuánto giro?»*.

Son **tres** condiciones (delante, lado y arriba) y **cuatro** mandos. NumPy tiene quien lo resuelve: `np.linalg.lstsq(tabla, quiero, rcond=None)[0]`. Es la misma orden que encontraba las mejores rectas en P3.3. Aquí encuentra los giros que mejor cumplen lo que pides y, si hay varias maneras, **la que menos mueve los motores**.
'''), *turno('''
Escribe los giros que hacen falta para que la yema recorra la flecha `quiero`.
''', '''def giros_para(tabla, quiero):
    return ...

comprueba(numeros(respuesta_de(giros_para, np.array([[2.0, 0.0], [0.0, 5.0]]), np.array([4.0, 5.0]))), [2.0, 1.0])
if hecho(giros_para, np.eye(2), np.ones(2)) and hecho(tabla_de_efectos, dedo, RELAJADO):
    tabla = tabla_de_efectos(dedo, RELAJADO)
    for milimetros in [1, 10, 30]:
        giros = giros_para(tabla, np.array([-milimetros, 0.0, 0.0]))
        print(f"pido {milimetros:>2} mm hacia atrás | giros {numeros(giros, 1)} | se mueve {numeros(dedo(RELAJADO + giros) - dedo(RELAJADO), 1)}")''', [
    '''    return np.linalg.lstsq(tabla, quiero, rcond=None)[0]'''],
    "`np.linalg.lstsq(tabla, quiero, rcond=None)[0]`.",
    "Con 1 milímetro, clavado. Con 30, retrocede bien y además **se cae 13 milímetros** hacia abajo. La tabla no miente: es que solo vale **cerca** de donde la mediste. El dedo recorre un arco, y la tabla cree que es una recta.",
    titulo="De lo que quiero, a lo que giro"), md('''
## 4. Muchas veces, un poco

La solución ya te la sabes desde la montaña con niebla de P3.3: da un paso, **vuelve a mirar el suelo**, y da otro.

1. ¿Cuánto falta para llegar? La flecha de donde estoy a la meta.
2. Mido la tabla **aquí**.
3. Calculo los giros, sin pasarme de 20 grados en ninguno.
4. Los doy, sin salirme de los límites de los motores.
5. Otra vez.
'''), *turno('''
Completa los pasos 1 y 3. En el 3, llama a `giros_para` con la tabla y lo que falta.
''', '''def buscar(funcion, meta, angulos, minimos, maximos, vueltas=15):
    """Devuelve los ángulos encontrados y el error de cada vuelta."""
    angulos, errores = np.array(angulos, float), []
    for _ in range(vueltas):
        falta = ...
        if falta is ...: return ...
        errores.append(np.linalg.norm(falta))
        tabla = tabla_de_efectos(funcion, angulos)
        giros = ...
        if giros is ...: return ...
        angulos = np.clip(angulos + np.clip(giros, -20, 20), minimos, maximos)
    return angulos, errores

listo = all(hecho(f, *a) for f, a in [(tabla_de_efectos, (dedo, RELAJADO)), (giros_para, (np.eye(2), np.ones(2)))]) and hecho(buscar, dedo, dedo(RELAJADO), RELAJADO, *limites("indice"))
if not listo: print("✏ Todavía no: faltan huecos aquí o en los ejercicios anteriores")
else:
    meta = np.array([60.0, 10.0, 215.0])
    angulos, errores = buscar(dedo, meta, RELAJADO, *limites("indice"))
    comprueba(bool(np.linalg.norm(dedo(angulos) - meta) < 0.01), True)
    print("Error en cada vuelta:", "  ".join(con_coma(e, 2) for e in errores[:6]), "mm")
    print("Los ángulos:", numeros(angulos, 1), "| la yema acaba en", numeros(dedo(angulos), 2))''', [
    '''        falta = meta - funcion(angulos)''',
    '''        giros = giros_para(tabla, falta)'''],
    "`meta - funcion(angulos)` y `giros_para(tabla, falta)`.",
    "Mira el error: 23, 3 y medio, medio, una centésima. En cuatro vueltas. La montaña con niebla necesitaba cientos: aquí la tabla dice hacia dónde **y cuánto**.",
    titulo="Buscar"), md('''
> **Para recordar:** no hay fórmula para ir al revés. Se busca: medir la tabla, dar un paso corto, volver a medir.
'''), md('''
## 5. En la mano de verdad

Hasta aquí todo ha sido pensar. ¿Y al moverse?
'''), code('''if listo:
    ir_a(con_este_dedo("indice", angulos))
    print("La cabeza dice que la yema estará en", numeros(meta, 1))
    print("Está en                             ", numeros(donde_estan()[0], 1), "→ se queda a", con_coma(np.linalg.norm(donde_estan()[0] - meta)), "mm")
    print("orden: ", numeros(angulos, 1))
    print("sensor:", numeros(sensores()[:4], 1))'''), md('''
Los motores no llegan del todo: el dedo **pesa**. Es el error de los muelles de C2.3. Y tiene un arreglo que ya conoces, porque lo hacías en P2.3: si me he quedado corto, **pido un poco más**.
'''), *turno('''
La orden nueva es la de antes, más lo que faltó: los ángulos que quería, menos los que marcan los sensores.
''', '''def corregir(orden, queria, marca):
    return ...

comprueba(numeros(respuesta_de(corregir, np.array([30.0, 10.0]), np.array([30.0, 10.0]), np.array([28.0, 10.5]))), [32.0, 9.5])
if listo and hecho(corregir, np.ones(4), np.ones(4), np.ones(4)):
    def llevar(cual, angulos):
        """Manda la orden, mira los sensores y corrige dos veces."""
        d, orden = DEDOS.index(cual), np.array(angulos, float)
        ir_a(con_este_dedo(cual, orden))
        for _ in range(2):
            orden = np.clip(corregir(orden, angulos, np.array(sensores()[4 * d:4 * d + 4])), *limites(cual))
            mandar(con_este_dedo(cual, orden))
            mujoco.mj_step(modelo, datos, nstep=400)
        return donde_estan()[d]
    print("Corrigiendo, se queda a", con_coma(np.linalg.norm(llevar("indice", angulos) - meta), 3), "mm")''', [
    '''    return orden + (queria - marca)'''],
    "`orden + (queria - marca)`.",
    "De casi cinco milímetros a una décima. (En el simulador los sensores son perfectos. En un robot de verdad, lo que quede será el error de los sensores.) Pensar te lleva cerca; **medir y corregir** te lleva al sitio.",
    titulo="Pedir un poco más"), md('''
Y ahora, que dibuje. Un círculo son sesenta metas seguidas, cada una un poco más allá:
'''), code('''if listo:
    centro = dedo(RELAJADO) - np.array([15, 0, 10])
    circulo = [centro + 24 * np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(0, 2 * np.pi, 60)]
    donde, rastro, fotos = RELAJADO, [], []
    for n, punto in enumerate(circulo + circulo[:12]):
        donde, _ = buscar(dedo, punto, donde, *limites("indice"), vueltas=3)
        if n == 0:
            ir_a(con_este_dedo("indice", donde))
        mandar(con_este_dedo("indice", donde))
        mujoco.mj_step(modelo, datos, nstep=60)
        rastro.append(a_pixel(donde_estan()[0]))
        fotos.append(pintar_puntos(foto(), rastro))
    mediapy.show_video(fotos, fps=18, width=560)'''), md('''
Nadie ha escrito «haz un círculo con el nudillo». Le has dado los puntos, y ella ha encontrado los ángulos de los cuatro motores. **Buen sitio para parar.**
'''), md('''
## 6. Le da igual quién le diga dónde está

`buscar` no sabe geometría. Solo pregunta: *«con estos ángulos, ¿dónde estaría?»*. Así que puede preguntar a quien sea. Por ejemplo, a **la red de P3.5**, que nunca ha visto un plano:
'''), code('''if listo:
    ordenes, sitios = balbucear_midiendo(500, np.random.default_rng(35))
    x, y = ordenes[:, :4], sitios[:, 0]
    torch.manual_seed(0)
    zx, zy = torch.tensor((x - x.mean(axis=0)) / x.std(axis=0), dtype=torch.float32), torch.tensor((y - y.mean(axis=0)) / y.std(axis=0), dtype=torch.float32)
    red = torch.nn.Sequential(torch.nn.Linear(4, 64), torch.nn.ReLU(), torch.nn.Linear(64, 3))
    optimizador = torch.optim.Adam(red.parameters(), lr=0.005)
    for _ in range(150):
        for lote in torch.randperm(500).split(32):
            optimizador.zero_grad()
            ((red(zx[lote]) - zy[lote]) ** 2).mean().backward()
            optimizador.step()

    def lo_que_dice_la_red(angulos):
        with torch.no_grad():
            return red(torch.tensor((np.array(angulos) - x.mean(axis=0)) / x.std(axis=0), dtype=torch.float32)).numpy() * y.std(axis=0) + y.mean(axis=0)

    con_red = []
    for postura in posturas_al_azar(20, np.random.default_rng(6)):
        punto = dedo(postura[:4])
        encontrados, _ = buscar(lo_que_dice_la_red, punto, RELAJADO, *limites("indice"))
        ir_a(con_este_dedo("indice", encontrados))
        con_red.append(np.linalg.norm(donde_estan()[0] - punto))
    print("Con la red, en 20 puntos y sin corregir: se queda, de media, a", con_coma(np.mean(con_red)), "mm. El peor,", con_coma(max(con_red)))'''), md('''
Esta mano **ha aprendido a llegar a un sitio sin que nadie le haya enseñado a llegar**. Solo balbuceó. De ahí sacó cómo es su cuerpo, y de cómo es su cuerpo, cómo usarlo.
'''), md('''
## 7. Lo que ve la mano: llegar mirándose

Y ahora, lo mejor. ¿Y si no hay plano, ni red, ni milímetros, ni se sabe dónde está el ojo? Solo la imagen, y una meta: **este píxel**.

La tabla de efectos se puede medir igual: mueve cada motor seis grados y **mira cuántos píxeles** se desplaza tu yema. Tendrá dos filas (columna y fila de la foto) y cuatro columnas.
'''), *turno('''
Es tu `tabla_de_efectos`, pero preguntándole al ojo. `mover_y_mirar(cual, angulos)` mueve el dedo de verdad y devuelve el píxel en que ve su yema.
''', '''def tabla_mirando(cual, angulos, paso=6.0):
    ahora = mover_y_mirar(cual, angulos)
    columnas = []
    for m in range(4):
        otros = np.array(angulos, float)
        otros[m] = otros[m] + paso
        columnas.append(...)
    mover_y_mirar(cual, angulos)                         # vuelve a donde estaba
    if columnas[0] is ...: return ...
    return np.column_stack(columnas)

ir_a(RELAJADA)
T = tabla_mirando("indice", RELAJADO)
comprueba(T if T is ... else [T.shape[0], T.shape[1], bool(abs(T[0, 1]) > 1), bool(abs(T[0, 0]) < 0.3)], [2, 4, True, True])
if T is not ...:
    print("Lo que ve, en píxeles por grado:")
    print(f"{'':<16}{'nudillo':>9}{'lado':>9}{'medio':>9}{'punta':>9}")
    for nombre, fila in zip(["columna", "fila"], T):
        print(f"{nombre:<16}" + "".join(f"{con_coma(v + 0.0, 2):>9}" for v in fila))''', [
    '''        columnas.append((mover_y_mirar(cual, otros) - ahora) / paso)'''],
    "`(mover_y_mirar(cual, otros) - ahora) / paso`.",
    "Un balbuceo pequeñito y con intención: cuatro gestos, y la mano sabe qué hace cada motor **en su propia imagen**. Nadie le ha dicho ni cuántos huesos tiene.",
    titulo="La tabla, con los ojos"), code('''def llegar_mirando(cual, meta, angulos, gestos=8, cada=3):
    """Lleva la yema a un píxel. Vuelve a medir su tabla cada tres gestos. Devuelve la distancia tras cada gesto y las fotos."""
    angulos, minimos_maximos = np.array(angulos, float), limites(cual)
    aqui, distancias, fotos = mover_y_mirar(cual, angulos), [], []
    for gesto in range(gestos):
        if gesto % cada == 0:
            tabla = tabla_mirando(cual, angulos)
        giros = np.linalg.solve(tabla.T @ tabla + 0.1 * np.eye(4), tabla.T @ (meta - aqui))      # lstsq, con freno: C3.7
        angulos = np.clip(angulos + np.clip(giros, -15, 15), *minimos_maximos)
        aqui = mover_y_mirar(cual, angulos)
        distancias.append(float(np.hypot(*(aqui - meta))))
        fotos.append(cruz(foto(), meta))
    return distancias, fotos

listo_mirando = listo and T is not ...
if listo_mirando:
    fotos = []
    for lejos in ([70, 30, 50, 40], [5, -30, 5, 5], [85, -15, 60, 30]):
        ir_a(con_este_dedo("indice", lejos))
        meta_en_la_foto = yemas_de(foto())[0]                                 # un píxel al que se puede llegar
        for cada, nombre in [(99, "midiendo la tabla una vez"), (3, "volviendo a medirla")]:
            ir_a(RELAJADA)
            distancias, nuevas = llegar_mirando("indice", meta_en_la_foto, RELAJADO, gestos=12, cada=cada)
            print(f"{nombre:<26} faltan, en píxeles:", "  ".join(con_coma(n) for n in distancias))
        fotos += [f for f in nuevas for _ in range(4)]
        print()
    mediapy.show_video(fotos, fps=8, width=560)'''), md('''
Con la tabla medida una sola vez, se pierde: caduca. **Volviendo a medirla, llega a menos de un píxel.** Y sin saber nada: ni lo que mide, ni cómo es, ni dónde tiene el ojo. Solo *«muevo esto y pasa aquello»*.

¿Para qué sirve el plano, entonces? Hagamos la prueba más dura. **Alguien le mueve el ojo tres centímetros** sin avisar:
'''), code('''def comparar(titulo):
    """Tres metas en la foto: a dónde llega con el plano y la fórmula de la cámara, y a dónde llega mirándose."""
    con_formula, mirandose = [], []
    for postura in posturas_al_azar(3, np.random.default_rng(9)):
        ir_a(con_este_dedo("indice", postura[:4]))
        meta_en_la_foto = yemas_de(foto())[0]
        en_la_cabeza = lambda a: a_pixel(dedo(a))                             # del ángulo al sitio, y del sitio al píxel
        pensados, _ = buscar(en_la_cabeza, meta_en_la_foto, RELAJADO, *limites("indice"))
        ir_a(con_este_dedo("indice", pensados))
        con_formula.append(np.hypot(*(yemas_de(foto())[0] - meta_en_la_foto)))
        ir_a(RELAJADA)
        mirandose.append(llegar_mirando("indice", meta_en_la_foto, RELAJADO)[0][-1])
    print(f"{titulo:<22} pensando, se queda a {con_coma(np.mean(con_formula)):>5} píxeles | mirándose, a {con_coma(np.mean(mirandose)):>4}")

if listo_mirando:
    comparar("ojo en su sitio:")
    modelo.cam_pos[modelo.camera("ojo").id] += [0, 0.03, 0]
    mujoco.mj_forward(modelo, datos)
    comparar("ojo movido 3 cm:")
    montar_ojo()'''), md('''
| | Pensar (con modelo) | Mirarse |
|---|---|---|
| Cuántos movimientos | Uno | Unos veinte |
| Si el modelo está mal | Falla, y no se entera | Le da igual |
| Si no se ve la yema | Funciona | No puede |

Tú usas las dos. Lanzas la mano hacia el vaso **pensando**, y los últimos centímetros los haces **mirando**.
'''), md('''
## 8. La mente del robot
'''), code('''if listo:
    # Prueba 1: pedirle un sitio al que no llega
    lejos = np.array([160.0, -8.0, 120.0])
    angulos_lejos, errores_lejos = buscar(dedo, lejos, RELAJADO, *limites("indice"), vueltas=30)
    print("Prueba 1. Un punto demasiado lejos: se queda a", con_coma(errores_lejos[-1], 0), "mm. ¿Avisa? No: hay que mirar el error")
    # Prueba 2: el mismo sitio, empezando a pensar desde posturas distintas
    sitio = dedo([60, 0, 50, 40])
    for empieza in ([20, 0, 100, 30], [50, 0, 20, 100]):
        a, _ = buscar(dedo, sitio, empieza, *limites("indice"), vueltas=30)
        print(f"Prueba 2. Empezando en {empieza}, encuentra {numeros(a, 0)}, a {con_coma(np.linalg.norm(dedo(a) - sitio), 2)} mm del sitio")
    # Prueba 3: la tabla de una postura, usada en otra
    aqui, alla = tabla_de_efectos(dedo, RELAJADO), tabla_de_efectos(dedo, np.array([90, 0, 60, 40]))
    print("Prueba 3. Un grado de nudillo, en reposo:", numeros(aqui[:, 0], 1), "mm | con el dedo cerrado:", numeros(alla[:, 0], 1))'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Cuando piensa, nada: solo hace cuentas. Cuando se mira, su yema y la meta, en píxeles. Se le escapa la **profundidad**: dos sitios distintos del espacio pueden caer en el mismo píxel.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que, aquí y ahora, cada motor hace **lo que dice su tabla**. Es una creencia pequeña y caduca enseguida: en la prueba 3, el mismo grado de nudillo mueve la yema hacia otro lado. Por eso vuelve a medir.

**3. ¿Cómo decide?**
Por primera vez tiene una **meta**. No repite lo que hizo: calcula qué hacer para que pase lo que quiere. Y en la prueba 2 se ve que hay **muchas maneras** de tocar el mismo sitio: elige la que le pilla más cerca.

**4. ¿Qué ha cambiado dentro al aprender?**
Con el plano, nada. Mirándose, ocho números: su tabla. Es aprendizaje, del más breve que existe, y lo tira a los tres gestos.

**5. ¿Qué ayuda necesita ahora?**
Ver mejor. Depende de una pegatina roja. Si se la quitas, o si otro dedo la tapa, se queda ciega. Es el tema 3.8.
'''), md('''
## 9. Dónde está el aprendizaje

Hoy ha pasado algo que no habías visto en el curso. Lo que la mano aprendió **balbuceando sin querer nada** le ha servido para hacer algo **a propósito**. No se ha entrenado para llegar a un punto: llegar le ha salido gratis.

**Con un bebé.** Los primeros intentos de alcanzar un juguete, hacia los cuatro meses, van a trompicones: un trozo, corrige, otro trozo, corrige. Como tu `llegar_mirando`. Con la práctica, el movimiento se hace de un solo tirón: ya no necesita mirarse tanto, porque **el modelo de dentro** se ha vuelto bueno.

**Dónde falla la comparación.** El bebé no mide su tabla motor a motor, volviendo cada vez al mismo sitio. Lo hace todo mezclado, mientras juega.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| `buscar` | En 7.5, para llevar la mano entera, y en 8, con el brazo |
| La tabla de efectos | En 3.9, para descubrir qué hueso ha cambiado |
| Llegar mirándose | En 7.4, los últimos centímetros hasta el vaso |
| Pensar y luego corregir | En todo robot que funcione |
'''), md('''
## 10. Hito 3.7

**Error medio menor de 5 milímetros en 100 puntos**, medido en la mano y no en la cabeza. Y además, sin plano.

Son 25 puntos por dedo, pulgar incluido. Después, a cada dedo se le señala **un píxel** de la foto con el ojo movido de sitio, y tiene que llegar a menos de 3 píxeles mirándose.
'''), code('''fallos = 0
if not (listo_mirando and hecho(corregir, np.ones(4), np.ones(4), np.ones(4))):
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 7")
    fallos = 1
else:
    todos = []
    for d, cual in enumerate(DEDOS):
        su_plano, al_empezar = plano_del_fabricante(cual), np.array(RELAJADA[4 * d:4 * d + 4], float)
        este, suyos = (lambda a: yema_con_geometria(su_plano, a)), []
        for postura in posturas_al_azar(25, np.random.default_rng(370 + d)):
            punto = este(postura[4 * d:4 * d + 4])
            encontrados, _ = buscar(este, punto, al_empezar, *limites(cual))
            suyos.append(np.linalg.norm(llevar(cual, encontrados) - punto))
        print(f"{cual:<8} de media, a {con_coma(np.mean(suyos), 2)} mm | el peor, a {con_coma(max(suyos), 2)}")
        todos += suyos
    print("En los", len(todos), "puntos, de media, a", con_coma(np.mean(todos), 2), "mm")
    if not np.mean(todos) < 5:
        print("  ← tiene que ser menos de 5")
        fallos = fallos + 1

    modelo.cam_pos[modelo.camera("ojo").id] += [0.01, -0.02, 0]
    mujoco.mj_forward(modelo, datos)
    for d, cual in enumerate(DEDOS):
        ir_a(con_este_dedo(cual, posturas_al_azar(1, np.random.default_rng(37 + d))[0][4 * d:4 * d + 4]))
        senalado = yemas_de(foto())[d]
        ir_a(RELAJADA)
        final = llegar_mirando(cual, senalado, RELAJADA[4 * d:4 * d + 4])[0][-1]
        bien = final < 3
        print(f"{cual:<8} mirándose, con el ojo movido: a {con_coma(final)} píxeles", "" if bien else "  ← tiene que ser menos de 3")
        if not bien:
            fallos = fallos + 1
    montar_ojo()

if fallos == 0:
    print("HITO 3.7 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.column_stack(columnas)` | Pone varias listas una al lado de otra, como columnas de una tabla |
| `np.clip(giros, -20, 20)` | Recorta: nada por debajo de −20 ni por encima de 20 |
| `*limites("indice")` | Mete los dos resultados, mínimos y máximos, como dos datos seguidos |
| `lambda a: a_pixel(dedo(a))` | Una función de usar y tirar: del ángulo al sitio, y del sitio al píxel |
| `rcond=None` | Un ajuste de `lstsq`. Si no lo pones, protesta |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.6. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `yema_con_geometria(plano, angulos)` | Lo que escribiste en P3.6 |
| `limites(cual)` | Hasta dónde gira cada motor de ese dedo |
| `con_este_dedo(cual, angulos)` | Las 16 órdenes: un dedo donde tú digas, y el resto en reposo |
| `mover_y_mirar(cual, angulos)` | Manda la orden, deja pasar 0,6 segundos de simulación y busca la yema en la foto |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El error crece en cada vuelta | `falta` está al revés: es la meta menos donde estás |
| Va dando bandazos y no acaba | Pasos demasiado largos para la tabla. Recorta más los giros |
| Se queda lejos y quieto | La meta está fuera de su alcance, o un motor ha llegado a su tope |
| `SVD did not converge` | Hay un `nan`: el ojo no ha visto la yema. Prueba otra meta |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Cinemática inversa | Del sitio que quieres, a los ángulos |
| Jacobiano | La tabla de efectos: cuánto mueve cada motor en cada dirección |
| Guiado visual (*visual servoing*) | Llegar a un sitio corrigiendo con lo que ve la cámara |
| Bucle cerrado | Actuar, medir, corregir. Abierto es actuar sin mirar |

**Sigue en C3.7**, el cuaderno de ciencia: qué hace `lstsq` por dentro, por qué un dedo estirado vuelve locos a los robots, y cómo se arregla con un freno.
''')]
