"""El cuaderno C8.3: la explosión de casillas, la ola, por qué el árbol busca lo vacío, pasos estrechos y caminos distintos. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- El brazo de dos barras de C8.1, con una bola delante, y su mapa de ángulos: una casilla cada 2 grados ---
BRAZO_1, BRAZO_2 = 425.0, 392.0
HOMBROS, CODOS = np.arange(-20, 181, 2), np.arange(-160, 161, 2)

def barras(hombro, codo):
    """Puntos a lo largo del brazo, vistos de lado. Ángulos en grados."""
    a, b, trozo = np.radians(hombro), np.radians(hombro + codo), np.linspace(0, 1, 15)[:, None]
    punta_1 = BRAZO_1 * np.array([np.cos(a), np.sin(a)])
    return np.concatenate([trozo * punta_1, punta_1 + trozo * BRAZO_2 * np.array([np.cos(b), np.sin(b)])])

def mapa_de_angulos(bolas):
    """Una tabla: filas, codo; columnas, hombro. Verdadero si en esa postura choca con una bola o con la mesa."""
    tabla = np.zeros((len(CODOS), len(HOMBROS)), bool)
    for i, codo in enumerate(CODOS):
        for j, hombro in enumerate(HOMBROS):
            puntos = barras(hombro, codo)
            tabla[i, j] = puntos[:, 1].min() < -5 or any(np.linalg.norm(puntos - [x, y], axis=1).min() < radio for x, y, radio in bolas)
    return tabla

def pinta_mapa(cuadro, tabla, titulo=""):
    cuadro.imshow(tabla, origin="lower", extent=[-21, 181, -161, 161], cmap="Greys", aspect="auto", vmax=1.6)
    cuadro.set_xlabel("hombro (grados)")
    cuadro.set_ylabel("codo (grados)")
    cuadro.set_title(titulo, fontsize=10)
    cuadro.grid(False)

def ocupada(tabla, postura):
    """¿Choca en esa postura? Fuera del mapa, también cuenta como que choca."""
    i, j = round((postura[1] + 160) / 2), round((postura[0] + 20) / 2)
    return not (0 <= i < tabla.shape[0] and 0 <= j < tabla.shape[1]) or tabla[i, j]

def paso_libre(tabla, desde, hacia):
    trozos = max(1, int(np.ceil(np.abs(hacia - desde).max() / 2)))
    return not any(ocupada(tabla, desde + (hacia - desde) * n / trozos) for n in range(1, trozos + 1))

def arbol(tabla, sale, llega, azar, elegir, intentos=4000, tiron=8.0):
    """Un solo árbol. `elegir(ramas, punto, azar)` dice de qué rama se crece. Devuelve ramas, de dónde sale cada una y cuántos intentos le ha costado llegar (0, si no llega)."""
    ramas, sale_de = [np.array(sale, float)], [-1]
    for intento in range(intentos):
        punto = azar.uniform([-20, -160], [180, 160])
        cual = elegir(np.array(ramas), punto, azar)
        giro = punto - ramas[cual]
        nueva = ramas[cual] + giro * min(1, tiron / np.abs(giro).max())
        if paso_libre(tabla, ramas[cual], nueva):
            ramas.append(nueva)
            sale_de.append(cual)
            if llega is not None and np.abs(nueva - llega).max() < tiron and paso_libre(tabla, nueva, np.array(llega, float)):
                return np.array([*ramas, llega], float), [*sale_de, len(ramas) - 1], intento + 1
    return np.array(ramas), sale_de, 0

print("Taller listo.")
'''

C = [md(r'''
# C8.3 · A tientas

**Etapa 8, tiene brazo. Cuaderno de ciencia.** Acompaña a P8.3.

## Qué vas a entender hoy

En P8.3 el brazo encontraba el camino lanzando ramas **al azar**. Suena a trampa. ¿No sería más serio mirar todas las posturas y elegir la mejor?

1. Cuántas posturas hay. Es un número que asusta.
2. La **ola**: la manera seria, y por qué solo sirve con dos motores.
3. Por qué el árbol, sin que nadie se lo diga, se va hacia lo que no conoce.
4. Dónde se atasca: los pasos estrechos.
5. Por qué el camino que sale no es el mejor, y qué se hace.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("En el mapa de los ángulos, ¿qué es un punto?", "Una postura del brazo entero (C8.1)."),
    ("Si algo sale una de cada cien veces, ¿qué haces para verlo?", "Probar muchas veces (C6.5)."),
    ("¿De qué rama salía la nueva?", "De la más cercana al punto elegido al azar (P8.3)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. La explosión

Divide cada motor en casillas de 10 grados: 36 casillas. Con un motor, 36 posturas. Con dos, un papel de 36 por 36. Con tres, un cubo.

$$\text{posturas} = 36^{\text{motores}}$$
'''), *turno('''
`casillas ** motores`. En Python, dos asteriscos son «elevado a».
''', '''def cuantas_posturas(casillas, motores):
    return ...

comprueba(limpio(respuesta_de(cuantas_posturas, 10, 3)) if hecho(cuantas_posturas, 10, 3) else Ellipsis, 1000)
listo_1 = hecho(cuantas_posturas, 10, 3)
if listo_1:
    print("motores        posturas     a 10.000 miradas por segundo")
    for motores in range(1, 8):
        segundos = cuantas_posturas(36, motores) / 10000
        tarda = f"{con_coma(segundos, 3)} segundos" if segundos < 60 else f"{round(segundos / 60)} minutos" if segundos < 7200 else f"{con_coma(segundos / 86400, 1)} días" if segundos < 86400 * 365 else f"{round(segundos / 86400 / 365)} años"
        print(f"{motores:>7} {f"{cuantas_posturas(36, motores):,}".replace(",", "."):>15} {tarda:>28}")''', [
    '''    return casillas ** motores'''],
    "`casillas ** motores`.",
    """Con dos motores, un suspiro. Con los seis del brazo, más de dos mil millones de posturas: dos días y medio mirando, sin dormir, **para una sola mesa**. Mueve una caja, y vuelta a empezar.

Y eso con casillas de 10 grados, que son enormes: con el brazo estirado, 10 grados son más de 15 centímetros. Con los 22 motores del brazo y la mano, no te llega con la edad del universo.

En P8.3 el árbol encontraba un camino mirando **unos cientos** de posturas. No dos mil millones: unos cientos.""",
    titulo="Elevado a"), md('''
A esto se le llama **la maldición de la dimensión**, y no es solo cosa de brazos. Cada cosa nueva que añades **multiplica** las posibilidades. Es la misma razón por la que en P6.6 nadie podía buscar 112 números probándolos todos.

## 3. La ola

Con dos motores sí se puede hacer en serio. Imagina que llenas el mapa de agua, y sueltas una piedra en la salida. La ola avanza una casilla cada vez, y no pasa por lo negro. En cada casilla apuntas **cuándo** ha llegado. Al final, desde la llegada, vas siempre hacia la casilla con el número menor. Ese es el camino más corto. Sin trampa ni suerte.
'''), *turno('''
La ola llega a una casilla vecina **un paso después** que a esta: `cuando[casilla] + 1`.
''', '''def cuando_llega_a_la_vecina(cuando, casilla):
    return ...

prueba = np.array([[0, 1], [-1, -1]]), (0, 1)
comprueba(limpio(respuesta_de(cuando_llega_a_la_vecina, *prueba)) if hecho(cuando_llega_a_la_vecina, *prueba) else Ellipsis, 2)
listo_2 = listo_1 and hecho(cuando_llega_a_la_vecina, *prueba)
VECINAS = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]

def ola(tabla, sale):
    """Cuándo llega la ola a cada casilla. Donde no llega nunca, -1."""
    cuando, frente = np.full(tabla.shape, -1), [sale]
    cuando[sale] = 0
    while frente:
        siguiente = []
        for casilla in frente:
            for di, dj in VECINAS:
                i, j = casilla[0] + di, casilla[1] + dj
                if 0 <= i < tabla.shape[0] and 0 <= j < tabla.shape[1] and cuando[i, j] < 0 and not tabla[i, j]:
                    cuando[i, j] = cuando_llega_a_la_vecina(cuando, casilla)
                    siguiente.append((i, j))
        frente = siguiente
    return cuando

if listo_2:
    BOLA = (450.0, 420.0, 130.0)
    tabla = mapa_de_angulos([BOLA])
    SALE, LLEGA = np.array([6.0, 30.0]), np.array([110.0, -30.0])
    casilla_de = lambda postura: (round((postura[1] + 160) / 2), round((postura[0] + 20) / 2))
    cuando = ola(tabla, casilla_de(SALE))
    camino = [casilla_de(LLEGA)]
    while cuando[camino[-1]] > 0:
        i, j = camino[-1]
        vecinas = [(i + di, j + dj) for di, dj in VECINAS if 0 <= i + di < tabla.shape[0] and 0 <= j + dj < tabla.shape[1] and cuando[i + di, j + dj] >= 0]
        camino.append(min(vecinas, key=lambda casilla: cuando[casilla]))
    camino = np.array([[HOMBROS[j], CODOS[i]] for i, j in camino[::-1]])
    fig, cuadros = plt.subplots(1, 2, figsize=(13, 4.6))
    pinta_mapa(cuadros[0], tabla, "la ola, y el camino más corto")
    cuadros[0].contour(HOMBROS, CODOS, np.where(cuando < 0, np.nan, cuando), levels=range(0, 240, 10), cmap="viridis", linewidths=1)
    cuadros[0].plot(*camino.T, color=ROJO, linewidth=3)
    cuadros[1].add_patch(plt.Circle(BOLA[:2], BOLA[2], color=GRIS))
    for n, postura in enumerate(camino[::9]):
        puntos = barras(*postura)
        cuadros[1].plot(*puntos.T, color=plt.cm.plasma(n / (len(camino) / 9)), linewidth=2)
    cuadros[1].axhline(0, color="black", linewidth=3)
    cuadros[1].set_aspect("equal")
    cuadros[1].set_title("el brazo, siguiendo ese camino: de azul a amarillo", fontsize=10)
    plt.show()
    print(f"El camino más corto son {len(camino) - 1} casillas. La ola ha mirado {(cuando >= 0).sum()}")''', [
    '''    return cuando[casilla] + 1'''],
    "`cuando[casilla] + 1`.",
    """El brazo se dobla, pasa por debajo de la bola y se levanta por detrás. Mejor no se puede hacer: la ola no se deja ningún camino sin mirar.

Fíjate en dos cosas:

- Para sacar un camino de 113 casillas ha mirado más de 10.000. Con dos motores da igual. Con seis, son los dos días y medio.
- El camino va **rozando lo negro**. Siempre pasa: el más corto es el que apura las esquinas. Por eso en P8.3 las cajas imaginadas eran algo mayores que las de verdad. Ese margen es para que rozar no sea chocar.""",
    titulo="Un paso después"), md('''
## 4. El árbol tiene hambre de vacío

Volvamos al árbol. Cada vez elige un punto al azar del mapa, y crece la rama **más cercana**. ¿Por qué la más cercana? Compáralo con otra manera, que parece igual de buena: que crezca una rama **cualquiera**, elegida al azar.
'''), *turno('''
¿Cuánto mapa ha explorado cada uno? Marcamos las casillas grandes por las que ha pasado. La parte explorada es la media de esa tabla de verdaderos y falsos: `np.mean(pisadas)`.
''', '''def explorado(pisadas):
    return ...

comprueba(limpio(respuesta_de(explorado, np.array([True, False, False, True]))) if hecho(explorado, np.array([True, False])) else Ellipsis, 0.5)
listo_3 = listo_2 and hecho(explorado, np.array([True, False]))
la_mas_cercana = lambda ramas, punto, azar: np.argmin(np.abs(ramas - punto).max(axis=1))
una_cualquiera = lambda ramas, punto, azar: azar.integers(len(ramas))

def casillas_pisadas(ramas):
    pisadas = np.zeros((16, 10), bool)
    pisadas[np.clip(((ramas[:, 1] + 160) / 20).astype(int), 0, 15), np.clip(((ramas[:, 0] + 20) / 20).astype(int), 0, 9)] = True
    return pisadas

if listo_3:
    fig, cuadros = plt.subplots(1, 2, figsize=(13, 4.6))
    for cuadro, elegir, titulo in zip(cuadros, [la_mas_cercana, una_cualquiera], ["crece la más cercana", "crece una cualquiera"]):
        ramas, sale_de, _ = arbol(tabla, SALE, None, np.random.default_rng(0), elegir, intentos=400)
        pinta_mapa(cuadro, tabla, titulo)
        for rama, tronco in enumerate(sale_de):
            if tronco >= 0:
                cuadro.plot(*ramas[[tronco, rama]].T, color=VERDE, linewidth=1)
        cuadro.plot(*SALE, "o", color=AZUL, markersize=10)
        partes = [explorado(casillas_pisadas(arbol(tabla, SALE, None, np.random.default_rng(semilla), elegir, intentos=400)[0])) for semilla in range(8)]
        print(f"{titulo:<22} con 400 intentos pisa {round(100 * np.mean(partes))} de cada 100 casillas grandes (ocho pruebas, de {round(100 * min(partes))} a {round(100 * max(partes))})")
    plt.show()''', [
    '''    return np.mean(pisadas)'''],
    "`np.mean(pisadas)`.",
    """Con los mismos intentos, uno ha pisado siete veces más mapa que el otro. ¿Por qué?

Un punto elegido al azar cae casi siempre en lo **grande y vacío**, porque hay más sitio. ¿Y qué rama es la más cercana a lo vacío? Una de las del borde. Así que crece por fuera, hacia lo desconocido, sin que nadie se lo haya pedido.

Si crece una cualquiera, casi siempre toca una de dentro, que son más. Y pisa lo ya pisado: un ovillo.""",
    titulo="Cuánto ha pisado"), md('''
> **Para recordar:** el azar, solo, da vueltas en el mismo sitio. Lo que hace listo al árbol es una regla de una línea: que crezca la rama más cercana.

**Buen sitio para parar.**
'''), md(r'''
## 5. Por el ojo de una aguja

Un paso ancho se encuentra enseguida. ¿Y uno estrecho? Para pasar, un punto al azar tiene que caer en el sitio justo. Si eso pasa una de cada `p` veces, ¿cuántos intentos hacen falta, de media? Lo mismo que para sacar un seis en el dado: uno partido por la probabilidad.

$$\text{intentos} = \frac{1}{p}$$
'''), *turno('''
`1 / p`.
''', '''def intentos_de_media(p):
    return ...

comprueba(limpio(respuesta_de(intentos_de_media, 0.25)) if hecho(intentos_de_media, 0.25) else Ellipsis, 4.0)
listo_4 = listo_3 and hecho(intentos_de_media, 0.25)
if listo_4:
    print("ancho del hueco     lo encuentra     intentos (mediana)")
    fig, cuadros = plt.subplots(1, 4, figsize=(15, 3.4))
    for cuadro, ancho in zip(cuadros, [40, 20, 10, 4]):
        pared = np.zeros_like(tabla)                         # un mapa inventado: una pared en medio, con un hueco
        pared[:, 41:59] = True
        pared[70 - ancho // 4:70 - ancho // 4 + ancho // 2, 41:59] = False
        cuantos = []
        for semilla in range(8):
            ramas, sale_de, llega_en = arbol(pared, [0, 80], [160, 80], np.random.default_rng(semilla), la_mas_cercana, intentos=5000)
            cuantos.append(llega_en or 5000)
        pinta_mapa(cuadro, pared, f"hueco de {ancho} grados")
        cuadro.plot(*ramas.T, ".", color=VERDE, markersize=2)
        print(f"{ancho:>8} grados {sum(n < 5000 for n in cuantos):>14} de 8 {round(np.median(cuantos)):>20}")
    plt.tight_layout()
    plt.show()
    for p in [0.1, 0.01, 0.0001]:
        print(f"si acierta con probabilidad {str(p).replace('.', ',')}, hacen falta unos {round(intentos_de_media(p))} intentos")''', [
    '''    return 1 / p'''],
    "`1 / p`.",
    """De 40 grados a 20 apenas se nota. Pero con el hueco de 4 grados, la mitad de las veces **se rinde**: gasta los 5000 intentos y no lo encuentra. Y el hueco está ahí, lo estás viendo.

> **Para recordar:** que el árbol no encuentre un camino no quiere decir que no lo haya. Y si no lo hay, nunca te lo dirá: seguirá buscando.

Las dos cosas pasaron preparando P8.3. Había viajes en los que los dos árboles crecían y crecían sin encontrarse. Con el triple de intentos, tampoco. El motivo era que no había camino: por ese lado, la mano tenía que atravesar su propio antebrazo. Girando la segunda muñeca **al revés**, se encontraba enseguida.""",
    titulo="Como sacar un seis"), md('''
## 6. No es el mejor, es uno

Cambiamos la bola de sitio. Ahora su mancha es una **isla**: se puede rodear por arriba o por abajo. El árbol se queda con el primer camino que encuentra, sea del lado que sea. ¿Y los atajos de P8.3? Acortan el camino, pero no lo cambian de lado: para eso habría que atravesar lo negro.

El remedio es de los de toda la vida. Búscalo varias veces y quédate con el más corto.
'''), *turno('''
`largos` es una lista con lo que mide cada camino. El más corto: `min(largos)`.
''', '''def el_mas_corto(largos):
    return ...

comprueba(limpio(respuesta_de(el_mas_corto, [300, 180, 240])) if hecho(el_mas_corto, [300, 180]) else Ellipsis, 180)
listo = listo_4 and hecho(el_mas_corto, [300, 180])

def camino_del_arbol(tabla, sale, llega, azar):
    """Busca, y luego quita vueltas con atajos (P8.3). Devuelve el camino y lo que mide, en grados."""
    ramas, sale_de, llega_en = arbol(tabla, sale, llega, azar, la_mas_cercana)
    if not llega_en:
        return None, np.inf
    camino, rama = [], len(ramas) - 1
    while rama >= 0:
        camino.append(ramas[rama])
        rama = sale_de[rama]
    camino = camino[::-1]
    for vez in range(150):
        if len(camino) < 3:
            break
        i, j = sorted(azar.choice(len(camino), 2, replace=False))
        if j - i > 1 and paso_libre(tabla, camino[i], camino[j]):
            camino = camino[:i + 1] + camino[j:]
    return np.array(camino), sum(np.abs(b - a).max() for a, b in zip(camino, camino[1:]))

if listo:
    ISLA = mapa_de_angulos([(150.0, 620.0, 70.0)])
    sale, llega = np.array([60.0, -10.0]), np.array([115.0, 25.0])
    pruebas = [camino_del_arbol(ISLA, sale, llega, np.random.default_rng(semilla)) for semilla in range(40)]
    largos = [largo for _, largo in pruebas]
    fig, cuadros = plt.subplots(1, 2, figsize=(13, 4.4))
    pinta_mapa(cuadros[0], ISLA, "cuarenta búsquedas, ya con atajos")
    for camino, largo in pruebas:
        if camino is not None:
            cuadros[0].plot(*camino.T, color=VERDE, linewidth=0.8, alpha=0.6)
    cuadros[0].plot(*pruebas[int(np.argmin(largos))][0].T, color=ROJO, linewidth=3)
    cuadros[1].hist([largo for largo in largos if largo < np.inf], bins=20, color=VERDE)
    cuadros[1].set_xlabel("lo que mide el camino (grados)")
    cuadros[1].set_title("no todos salen igual de largos", fontsize=10)
    plt.show()
    for cuantas in [1, 3, 10]:
        media = np.mean([el_mas_corto(list(np.random.default_rng(vez).choice(largos, cuantas))) for vez in range(300)])
        print(f"buscando {cuantas:>2} veces y quedándose con el más corto: {round(media)} grados, de media")
    minimo = ola(ISLA, casilla_de(sale))[casilla_de(llega)] * 2
    print(f"el más corto posible, el de la ola: {minimo} grados")''', [
    '''    return min(largos)'''],
    "`min(largos)`.",
    """Hay caminos verdes por los dos lados, y se nota en lo que miden. Con una sola búsqueda te toca lo que te toque. Con diez, te quedas a 3 grados del mejor posible.

Claro que buscar diez veces cuesta diez veces más. En una fábrica que repite el mismo viaje todo el día, compensa. Para un viaje que se hace una vez, no.""",
    titulo="Quédate con el mejor"), md(r'''
## 7. Lo que el ojo no ha visto

El árbol solo es tan bueno como el mapa. Y el mapa sale de un ojo, que no ve a través de las cajas. Detrás de cada una hay una **sombra**: puede haber algo, y la mano no lo sabe.

¿Cómo de larga? Es la sombra de una farola. Si el ojo está a una altura `ojo`, y a una distancia `lejos` hay una caja de alto `caja`:

$$\text{sombra} = \text{lejos} \cdot \frac{\text{caja}}{\text{ojo} - \text{caja}}$$
'''), code('''for ojo in [250, 350, 500, 800]:
    sombras = [f"{round(400 * caja / (ojo - caja)):>5}" if ojo > caja else "todo " for caja in [100, 200, 300]]
    print(f"con el ojo a {ojo} mm de alto, detrás de una caja de 100, 200 o 300 mm se le escapan: {' '.join(sombras)} mm")'''), md('''
Por eso en P8.3 la mano no miraba una vez, sino desde dos docenas de sitios: lo que una mirada deja en sombra, lo ve otra. Lo hemos medido con ocho mesas, y entre todas las miradas se ve la mesa entera. Y por eso las cámaras de las fábricas van en el techo.

Queda una pregunta incómoda. ¿Qué hace un robot con un sitio que **no ha visto nadie**? Hay dos respuestas. «Si no lo he visto, está vacío», que es valiente y acaba en golpe. Y «si no lo he visto, está ocupado», que es prudente y a veces no le deja moverse. En P8.3 usamos la primera, porque no quedaba nada sin ver. En una fábrica se usa la segunda.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Mirar si choca solo al final de cada tirón | Atraviesa una pared fina sin enterarse | Mira por el camino, a pasos cortos |
| Dejar correr el árbol sin límite | Si no hay camino, no para nunca | Pon un tope, y di «no sé ir» |
| Pensar que «no lo encuentro» es «no existe» | Se descarta algo que sí se podía | El árbol nunca demuestra que no hay camino |
| Usar el camino sin atajos | El brazo hace eses | Atajos siempre, y varias búsquedas |

## 9. Qué está simplificado

- **La ola que has visto cuenta casillas**, y en diagonal gasta lo mismo que en recto. Hay versiones más finas: Dijkstra, y A*, que además tira hacia la meta.
- **Existe un árbol que sí acaba encontrando el camino más corto**, si le das tiempo: RRT*. Va cambiando ramas de sitio cuando descubre un atajo.
- **También se puede tantear una vez y guardar el mapa** para todos los viajes, si las cajas no se mueven: es un mapa de carreteras probabilístico, PRM.
- **Aquí las cajas están quietas.** Si se mueven, hay que volver a planear en cada instante.
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Maldición de la dimensión | Cada cosa nueva multiplica las posibilidades |
| Frente de onda | La ola: visitar las casillas por orden de distancia |
| RRT | Árbol aleatorio de exploración rápida |
| Completo en probabilidad | Si hay camino, tarde o temprano lo encuentra. Pero no dice cuándo |

**Sigue en P8.4**: el brazo pesa, y lo que lleva en la mano, también.
''')]
