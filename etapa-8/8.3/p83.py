"""El cuaderno P8.3: ver cajas, imaginarlas, buscar un camino con dos árboles y acordarse de los que ya sirvieron. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import ANTORCHA, HECHO, RECTAS
from comun8 import BRAZO, CAJAS, LLEGAR, VIAJAR
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- El ojo de profundidad: por cada píxel, a cuántos milímetros está lo que se ve (P7.6) ---
montar_brazo(con_cajas)
modelo.opt.disableflags |= int(mujoco.mjtDisableBit.mjDSBL_MIDPHASE)
HONDO = mujoco.Renderer(modelo, height=90, width=120)
HONDO.enable_depth_rendering()
columna, fila = np.meshgrid(np.arange(120) + 0.5, np.arange(90) + 0.5)
FOCO = 45 / np.tan(np.radians(30))
RAYOS = np.stack([(columna - 60) / FOCO, -(fila - 45) / FOCO, -np.ones((90, 120))], axis=2)

def hondura():
    """Lo que ve ahora el ojo de profundidad, en milímetros."""
    mujoco.mj_forward(modelo, datos)
    HONDO.update_scene(datos, "ojo")
    return 1000 * HONDO.render()

def yo_sola():
    """Lo que vería si en la mesa no hubiera nada: su propia mano y la mesa. No lo mira: lo calcula, porque sabe cómo está colocada."""
    donde = datos.mocap_pos.copy()
    quitar_cajas(range(DE_VERDAD + IMAGINADAS))
    imagen = hondura()
    datos.mocap_pos[:] = donde
    return imagen

print("Taller listo.")
'''

P = [md(r'''
# P8.3 · Rodear la caja

**Etapa 8, tiene brazo. Cuaderno de práctica.** Va después de C8.2.

## Qué vas a hacer hoy

La mesa ya no está vacía. Hay **cajas**, y no sabemos dónde. El brazo mide un metro y pico, y no basta con que la mano pase: tienen que pasar el codo, el antebrazo y los cables.

1. La mano mirará con su ojo de profundidad, y se **imaginará** las cajas.
2. Buscará un camino a tientas, haciendo crecer dos árboles que se buscan el uno al otro.
3. Le quitará las vueltas tontas.
4. Y se **acordará**. Cuantos más viajes haga, menos tendrá que buscar.

Hay cinco «✏ Tu turno». Calcula dos horas y media; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué da un ojo de profundidad?", "En cada píxel, a cuántos milímetros está lo que se ve (P7.6)."),
    ("En el mapa de los ángulos, ¿qué es una caja?", "Una mancha negra que no se puede pisar (C8.1)."),
    ("Antes de mover el brazo, ¿qué hacía en P8.2?", "Ensayar el viaje en su cabeza."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + CAJAS + EXTRA, True), md('''
## 2. Lo que ve la mano: imaginarse las cajas

La mano da una vuelta mirando la mesa. Pero en su foto sale de todo: la mesa, las cajas… y **ella misma**. Si confunde su pulgar con una caja, no se atreverá a moverse nunca.

¿Cómo sabe qué es suyo? Porque se **conoce**. Sabe cómo está colocada, así que puede calcular qué vería si no hubiera nada más en el mundo: su mano y la mesa vacía. Lo que no cuadre con eso es **de fuera**.
'''), *turno('''
`veo` y `espero` son dos fotos de profundidad. Es de fuera todo lo que se diferencia en más de 8 milímetros: `np.abs(veo - espero) > 8`.
''', '''def es_de_fuera(veo, espero):
    return ...

prueba = np.array([500.0, 300.0, 120.0]), np.array([501.0, 480.0, 120.0])
comprueba([bool(n) for n in es_de_fuera(*prueba)] if hecho(es_de_fuera, *prueba) else Ellipsis, [False, True, False])
listo_1 = hecho(es_de_fuera, *prueba)
CASILLA = 40                                                 # el mapa de la mesa: casillas de 4 centímetros

def mirar_la_mesa(azar, guardar=None):
    """Mira desde 24 sitios. En cada casilla de la mesa apunta lo más alto que ha visto que no sea ella."""
    alturas = np.zeros((50, 50))
    for radio, vuelta in [(350, 0), (550, 180)]:
        for giro in range(-180, 180, 30):
            posturas = posturas_para([radio * np.cos(np.radians(giro)), radio * np.sin(np.radians(giro)), 350, giro + vuelta])
            if posturas:
                colocar(posturas[0])
                veo, espero = hondura() + azar.normal(0, 1, (90, 120)), yo_sola()
                fuera = es_de_fuera(veo, espero) & (veo < 1500)
                if guardar is not None:
                    guardar.append((veo, espero, fuera))
                puntos = (RAYOS[fuera] * veo[fuera][:, None]) @ datos.cam_xmat[OJO_ID].reshape(3, 3).T + 1000 * datos.cam_xpos[OJO_ID]
                casillas = np.floor(puntos[:, :2] / CASILLA + 25).astype(int)
                dentro = (casillas >= 0).all(axis=1) & (casillas < 50).all(axis=1)
                np.maximum.at(alturas, (casillas[dentro, 0], casillas[dentro, 1]), puntos[dentro, 2])
    return alturas

def bultos(alturas):
    """Junta las casillas altas que se tocan. Por cada bulto, la caja más pequeña que lo tapa entero: x, y, ancho, largo, alto."""
    quedan, cajas = alturas > 30, []
    while quedan.any():
        pendientes, suyas = [tuple(np.argwhere(quedan)[0])], []
        quedan[pendientes[0]] = False
        while pendientes:
            i, j = pendientes.pop()
            suyas.append((i, j))
            for a in range(max(0, i - 1), min(50, i + 2)):
                for b in range(max(0, j - 1), min(50, j + 2)):
                    if quedan[a, b]:
                        quedan[a, b] = False
                        pendientes.append((a, b))
        suyas = np.array(suyas)
        abajo, arriba = (suyas.min(axis=0) - 25) * CASILLA, (suyas.max(axis=0) - 24) * CASILLA
        cajas.append([*(abajo + arriba) / 2, *(arriba - abajo + 20), alturas[suyas[:, 0], suyas[:, 1]].max() + 20])
    return np.array(cajas[:IMAGINADAS]).reshape(-1, 5)

def en_la_cabeza(imaginadas):
    """Quita las cajas de verdad y pone las imaginadas. Desde aquí, la mano piensa sin mirar."""
    quitar_cajas(range(DE_VERDAD + IMAGINADAS))
    for n, caja in enumerate(imaginadas):
        poner_caja(DE_VERDAD + n, *caja)

def de_verdad(puestas):
    """Vuelve al mundo: las cajas de verdad en su sitio."""
    quitar_cajas(range(DE_VERDAD + IMAGINADAS))
    for n, caja in enumerate(puestas):
        poner_caja(n, *caja)

if listo_1:
    puestas, miradas = np.array([[650, 0, 150, 150, 380, 10], [380, -20, 120, 120, 300, -20], [-150, 500, 150, 110, 260, 30]], float), []
    de_verdad(puestas)                                       # las ponemos nosotros. Ella no lo sabe: tiene que mirar
    alturas = mirar_la_mesa(np.random.default_rng(3), miradas)
    imaginadas = bultos(alturas)
    veo, espero, fuera = max(miradas, key=lambda mirada: mirada[2].sum() * (np.abs(mirada[1] - mirada[0]) < 8).mean())
    fig, cuadros = plt.subplots(1, 4, figsize=(15, 3.6))
    for cuadro, imagen, titulo in zip(cuadros, [np.minimum(veo, 1200), np.minimum(espero, 1200), fuera], ["lo que ve", "lo que espera ver, ella sola", "lo que es de fuera"]):
        cuadro.imshow(imagen, cmap="viridis_r" if titulo != "lo que es de fuera" else "Greys")
        cuadro.set_title(titulo, fontsize=10)
        cuadro.axis("off")
    cuadros[3].imshow(alturas.T, origin="lower", extent=[-1000, 1000, -1000, 1000], cmap="Blues")
    for x, y, ancho, largo, alto in imaginadas:
        cuadros[3].add_patch(plt.Rectangle((x - ancho / 2, y - largo / 2), ancho, largo, fill=False, color=ROJO, linewidth=2))
    cuadros[3].plot(0, 0, "s", color=GRIS, markersize=10)
    cuadros[3].set_title("la mesa, desde arriba", fontsize=10)
    cuadros[3].grid(False)
    plt.show()
    colocar(REPOSO)
    con_marrones = foto()
    en_la_cabeza(imaginadas)
    colocar(REPOSO)
    mediapy.show_images([con_marrones, foto()], titles=["el mundo", "lo que se imagina"], width=380)
    for (x, y, ancho, largo, alto), (x_2, y_2, ancho_2, largo_2, alto_2, girada) in zip(sorted(imaginadas.tolist()), sorted(puestas.tolist())):
        print(f"   se imagina una caja en ({round(x):>4}, {round(y):>4}), de {round(ancho)} x {round(largo)} y {round(alto)} de alto. De verdad: ({round(x_2):>4}, {round(y_2):>4}), de {round(ancho_2)} x {round(largo_2)} y {round(alto_2)}")''', [
    '''    return np.abs(veo - espero) > 8'''],
    "`np.abs(veo - espero) > 8`.",
    """Mira las tres primeras imágenes. En «lo que ve» hay una mano y una caja. En «lo que espera ver» solo está la mano. Al restar, la mano **desaparece**, y queda la caja.

Las cajas azules son un poco mayores que las marrones, unos 5 centímetros por cada lado. En parte es por las casillas, que son gordas; y en parte es margen, puesto a propósito. Más vale rodear de más.

En el mapa de la derecha, la caja más alta sale con huecos blancos: mide 38 centímetros, y la mano miraba desde 35. No llega a verle la tapa entera, solo las paredes. Pero le basta para imaginársela.""",
    titulo="Lo que no soy yo"), md('''
### Ella también estorba

Las cajas no son lo único con lo que se puede chocar. Vamos a quitarlas todas, y a girar solo la **segunda muñeca**, dando la vuelta entera, en 100 posturas distintas. ¿Con qué se da?
'''), code('''if listo_1:
    quitar_cajas(range(DE_VERDAD + IMAGINADAS))
    azar, giros, golpes = np.random.default_rng(0), np.arange(-180, 181, 15), []
    posturas = [np.array([0, -90, 90, -90, 0, 0]) + azar.uniform(-1, 1, 6) * [0, 40, 60, 90, 0, 180] for vez in range(100)]
    for giro in giros:
        se_da = 0
        for postura in posturas:
            colocar([*postura[:4], giro, postura[5]])
            mujoco.mj_forward(modelo, datos)
            parejas = [{int(modelo.geom_bodyid[c.geom1]), int(modelo.geom_bodyid[c.geom2])} for c in datos.contact[:datos.ncon]]
            se_da += any(0 not in pareja for pareja in parejas)          # el cuerpo 0 es el suelo: ese no cuenta
        golpes.append(se_da)
    fig, cuadro = plt.subplots(figsize=(8, 3))
    cuadro.bar(giros, golpes, width=12, color=ROJO)
    cuadro.set_xticks(range(-180, 181, 45))
    cuadro.set_xlabel("ángulo de la segunda muñeca (grados)")
    cuadro.set_ylabel("se da consigo misma, de 100")
    plt.show()
    colocar([0, -90, 90, -90, 180, 0])
    doblada = foto()
    colocar([0, -90, 90, -90, 0, 0])
    mediapy.show_images([foto(), doblada], titles=["segunda muñeca a 0 grados", "a 180: la mano, metida en el antebrazo"], width=380)
    en_la_cabeza(imaginadas)'''), md('''
Entre 0 y 60 grados no se da nunca. Pero cuando la muñeca llega a 180, en 3 de cada 4 posturas la palma acaba **metida en su propio antebrazo**. Mira la foto de la derecha: en el mundo de verdad, eso sería un golpe y una mano rota.

Quiere decir que esa muñeca no puede dar la vuelta por el lado que quiera. Aunque el camino corto pase por los 180 grados, tiene que ir por el **largo**. Preparando este cuaderno no lo sabíamos, y pasaba una cosa rara: algunos viajes no salían nunca, por mucho que buscara. No era por las cajas. Se estorbaba ella.

> **Para recordar:** antes de esquivar el mundo, hay que saber esquivarse a uno mismo.
'''), md('''
## 3. A tientas

¿Y ahora, cómo se va de A a B? En P8.2 había dos ideas: derecho, o cada motor a lo suyo. Si hay una caja en medio, ninguna vale.

Vamos a hacer algo que parece una tontería. Desde la postura de salida sale una **rama** hacia un sitio cualquiera, al azar. Un tirón corto. Si no choca, se queda. Otro sitio al azar: de la rama que esté más cerca sale otra. Y así va creciendo un **árbol** que se cuela por todos los huecos.

Mejor aún: **dos** árboles, uno desde la salida y otro desde la llegada. Cada vez que uno crece, el otro intenta alcanzarlo. Cuando se tocan, hay camino.
'''), *turno('''
Un tirón va de una postura hacia otra, pero ningún motor gira más de 15 grados. `giro` es lo que falta (`hacia - desde`). El tirón entero es `giro`; si es demasiado, se encoge: `desde + giro * min(1, 15 / np.abs(giro).max())`.
''', '''def un_tiron(desde, hacia):
    giro = hacia - desde
    return ...

prueba = [(np.array([0.0, 0.0]), np.array([30.0, -60.0])), (np.array([0.0, 0.0]), np.array([4.0, 8.0]))]
comprueba([numeros(respuesta_de(un_tiron, *p)) for p in prueba] if hecho(un_tiron, *prueba[0]) else Ellipsis, [[7.5, -15.0], [4.0, 8.0]])
listo_2 = listo_1 and hecho(un_tiron, *prueba[0])
CUENTA = {"mira si choca": 0}

def libre(postura):
    """En la cabeza: ¿cabe el brazo entero en esa postura? Lleva la cuenta de cuántas veces lo pregunta."""
    CUENTA["mira si choca"] += 1
    colocar(postura)
    return not choca()

def paso_libre(desde, hacia):
    """¿Se puede ir de una postura a otra, cada motor a lo suyo? Lo mira cada 4 grados."""
    trozos = int(np.ceil(np.abs(hacia - desde).max() / 4))
    return all(libre(desde + (hacia - desde) * n / trozos) for n in range(1, trozos + 1))''', [
    '''    return desde + giro * min(1, 15 / np.abs(giro).max())'''],
    "`desde + giro * min(1, 15 / np.abs(giro).max())`.",
    "En el primer caso, el segundo motor tenía que girar 60 grados. Lo dejamos en 15, la cuarta parte, y al otro también le toca la cuarta parte: 7,5. Así el tirón va en la dirección buena, pero corto.",
    titulo="Un tirón corto"), *turno('''
De todas las ramas, ¿cuál está más cerca de ese sitio? `ramas` es una tabla, una postura por fila. Lo lejos que está cada una es lo que tiene que girar su motor más perezoso: `np.abs(ramas - hacia).max(axis=1)`. Quédate con el número de la menor: `np.argmin(…)`.
''', '''def la_mas_cercana(ramas, hacia):
    return ...

prueba = np.array([[0.0, 0.0], [10.0, 30.0], [20.0, 0.0]]), np.array([19.0, 5.0])
comprueba(int(la_mas_cercana(*prueba)) if hecho(la_mas_cercana, *prueba) else Ellipsis, 2)
listo_3 = listo_2 and hecho(la_mas_cercana, *prueba)

def crecer(arbol, hacia):
    """El árbol da un tirón hacia ese sitio. Devuelve la rama nueva, o nada si choca."""
    cual = la_mas_cercana(np.array(arbol["ramas"]), hacia)
    nueva = un_tiron(arbol["ramas"][cual], hacia)
    if not paso_libre(arbol["ramas"][cual], nueva):
        return None
    arbol["ramas"].append(nueva)
    arbol["sale de"].append(cual)
    return nueva

def hasta_la_raiz(arbol):
    """Desde la última rama, bajando de rama en rama hasta el tronco."""
    cual, camino = len(arbol["ramas"]) - 1, []
    while cual >= 0:
        camino.append(arbol["ramas"][cual])
        cual = arbol["sale de"][cual]
    return camino

def buscar(sale, llega, azar, intentos=1500, ver=None):
    """Dos árboles que se buscan. Devuelve el camino, como una lista de posturas, o nada."""
    bajo, alto = np.minimum(sale, llega) - [120, 60, 80, 100, 120, 5], np.maximum(sale, llega) + [120, 60, 80, 100, 120, 5]
    uno, otro = {"ramas": [sale], "sale de": [-1]}, {"ramas": [llega], "sale de": [-1]}
    if ver is not None:
        ver.extend([uno, otro])
    for intento in range(intentos):
        nueva = crecer(uno, azar.uniform(bajo, alto))
        while nueva is not None:                             # el otro árbol va hacia la rama nueva, hasta tocarla o chocar
            alcanza = crecer(otro, nueva)
            if alcanza is None:
                break
            if np.abs(alcanza - nueva).max() < 0.01:
                camino = hasta_la_raiz(uno)[::-1] + hasta_la_raiz(otro)
                return camino if camino[0] is sale else camino[::-1]
        uno, otro = otro, uno                                # y cambian los papeles
    return None

if listo_3:
    desde, hasta = np.array([550, -400, 150, 0]), np.array([550, 400, 150, 0])
    sale = posturas_para(desde)[0]
    llega = cerca_de(sale, posturas_para(hasta)[0])
    arboles, CUENTA["mira si choca"] = [], 0
    print("¿Por los motores, sin más?", "Pasa" if paso_libre(sale, llega) else "Choca")
    camino = buscar(sale, llega, np.random.default_rng(0), ver=arboles)
    print(f"Han hecho falta {sum(len(arbol['ramas']) for arbol in arboles)} ramas, y mirar {CUENTA['mira si choca']} veces si chocaba. El camino tiene {len(camino)} posturas")

    def desde_arriba(cuadro, titulo):
        for x, y, ancho, largo, alto in imaginadas:
            cuadro.add_patch(plt.Rectangle((x - ancho / 2, y - largo / 2), ancho, largo, color=AZUL, alpha=0.3))
        cuadro.plot(0, 0, "s", color=GRIS, markersize=12)
        cuadro.set_xlim(-700, 1100)
        cuadro.set_ylim(-1000, 1000)
        cuadro.set_aspect("equal")
        cuadro.set_title(titulo, fontsize=10)

    def la_mano_en(posturas):
        """Por dónde pasa la mano, vista desde arriba."""
        sitios = []
        for postura in posturas:
            colocar(postura)
            sitios.append(la_mano()[0][:2])
        return np.array(sitios).T

    fig, cuadro = plt.subplots(figsize=(6, 6))
    desde_arriba(cuadro, "los dos árboles: por dónde ha tanteado la mano")
    for arbol, color in zip(arboles, [VERDE, ROJO]):
        x, y = la_mano_en(arbol["ramas"])
        for rama, tronco in enumerate(arbol["sale de"]):
            if tronco >= 0:
                cuadro.plot([x[tronco], x[rama]], [y[tronco], y[rama]], color=color, linewidth=0.8, alpha=0.6)
        cuadro.plot(x[0], y[0], "o", color=color, markersize=12)
    cuadro.plot(*la_mano_en(camino), color="black", linewidth=2.5)
    plt.show()''', [
    '''    return np.argmin(np.abs(ramas - hacia).max(axis=1))'''],
    "`np.argmin(np.abs(ramas - hacia).max(axis=1))`.",
    """El árbol verde sale de un lado de la mesa, y el rojo, del otro. Entre los dos han echado unas cien ramas, muchas para nada. Pero en cuanto se han tocado, ha aparecido la línea negra.

Fíjate en que la línea negra pasa **por encima** de una caja en el dibujo. No la atraviesa: el dibujo es desde arriba, y la mano va por alto. El árbol no trabaja en este dibujo, sino en el de los seis ángulos, que no se puede pintar.

Nadie le ha dicho «levanta el brazo». Lo ha encontrado tanteando.""",
    titulo="La rama más cercana"), md('''
## 4. Atajos

El camino vale, pero parece el de un borracho. No importa: lo difícil era encontrar **uno**. Ahora se arregla.

Coge dos puntos cualesquiera del camino. ¿Se puede ir del uno al otro directamente, sin chocar? Pues sobra todo lo de en medio.
'''), *turno('''
`camino` es una lista. Quédate con lo que va hasta el punto `i` incluido, y con lo que va desde el `j`: `camino[:i + 1] + camino[j:]`.
''', '''def saltarse(camino, i, j):
    return ...

comprueba(saltarse(["a", "b", "c", "d", "e"], 1, 4) if hecho(saltarse, ["a", "b"], 0, 1) else Ellipsis, ["a", "b", "e"])
listo_4 = listo_3 and hecho(saltarse, ["a", "b"], 0, 1)

def con_atajos(camino, azar, veces=60):
    for vez in range(veces):
        if len(camino) < 3:
            break
        i, j = sorted(azar.choice(len(camino), 2, replace=False))
        if j - i > 1 and paso_libre(camino[i], camino[j]):
            camino = saltarse(camino, i, j)
    return camino

def lo_que_gira(camino):
    """Lo largo que es: en cada tramo, lo que gira el motor que más gira."""
    return sum(np.abs(b - a).max() for a, b in zip(camino, camino[1:]))

def a_ordenes(camino):
    """De unas pocas posturas a una orden cada 0,04 segundos. Entre postura y postura arranca y frena suave."""
    ordenes = []
    for a, b in zip(camino, camino[1:]):
        segundos = max(0.4, 1.9 * np.abs(b - a).max() / 150)                          # que ningún motor pase de 150 grados por segundo
        ordenes.extend(a + partes(segundos)[:, None] * (b - a))
    return np.array(ordenes)

if listo_4:
    corto = con_atajos(camino, np.random.default_rng(1))
    print(f"Antes: {len(camino)} posturas, y {round(lo_que_gira(camino))} grados. Después: {len(corto)} posturas, y {round(lo_que_gira(corto))} grados")
    fig, cuadro = plt.subplots(figsize=(5, 5))
    desde_arriba(cuadro, "negro, antes. Verde, con atajos")
    cuadro.plot(*la_mano_en(camino), color="black", linewidth=1.5)
    cuadro.plot(*la_mano_en(a_ordenes(corto)), color=VERDE, linewidth=3)
    plt.show()
    de_verdad(puestas)
    vistas = []
    deprisa, toca = mover(a_ordenes(corto), vistas)
    print("En el mundo, con motores y con las cajas de verdad:", "ha TOCADO algo" if toca else "no ha tocado nada")
    mediapy.show_video(vistas, fps=12, width=420)
    en_la_cabeza(imaginadas)''', [
    '''    return camino[:i + 1] + camino[j:]'''],
    "`camino[:i + 1] + camino[j:]`.",
    """De 27 posturas a 6, y casi un tercio menos de giro. En el vídeo se ve lo que hace: se aparta, levanta el brazo, pasa por encima de las cajas y baja al otro lado.

No es el mejor camino posible. Es uno bueno, y ha salido en un momento. En C8.3 verás cuánto se aleja del mejor.""",
    titulo="Quitar lo de en medio"), md('''
**Buen sitio para parar.**
'''), md('''
## 5. Acordarse

Tú no buscas cada día el camino a tu cocina. Lo hiciste una vez, y te **acuerdas**. Si un día hay una silla en medio, te apartas o buscas otro.

La mano va a guardar en un cuaderno cada camino que le ha costado encontrar. Cuando le toque un viaje nuevo, mirará los 12 más **parecidos**: que salgan y lleguen con posturas parecidas. Prueba cada uno de dos maneras: estirándolo para que encaje, o pasando por los mismos sitios de en medio. Si alguno no choca, ya está.

Un truco que ya conoces de P8.2: la mesa es redonda para el brazo. Así que no guarda hacia dónde miraba la base, sino cuánto **giró**.
'''), *turno('''
`recuerdos` tiene una fila por viaje guardado, y `este` es el viaje de ahora. Lo distinto que es cada uno: `np.abs(recuerdos - este).max(axis=1)`. Ordénalos del más parecido al menos, y quédate con 12: `np.argsort(…)[:12]`.
''', '''def los_mas_parecidos(recuerdos, este):
    return ...

prueba = np.array([[9.0, 0.0], [1.0, 1.0], [0.0, 4.0]]), np.array([0.0, 0.0])
comprueba([int(n) for n in respuesta_de(los_mas_parecidos, *prueba)] if hecho(los_mas_parecidos, *prueba) else Ellipsis, [1, 2, 0])
listo = listo_4 and hecho(los_mas_parecidos, *prueba)

def en_numeros(sale, llega):
    """El viaje, sin decir hacia dónde miraba la base: cuánto gira, y cómo están los otros cinco motores al salir y al llegar."""
    return np.concatenate([[llega[0] - sale[0]], sale[1:], llega[1:]])

class Cuaderno:
    """Los caminos que ya le sirvieron."""
    def __init__(self):
        self.viajes, self.caminos = [], []

    def apuntar(self, camino):
        self.viajes.append(en_numeros(camino[0], camino[-1]))
        self.caminos.append(np.array(camino))

    def recordar(self, sale, llega):
        """Prueba los más parecidos, de dos maneras: estirando el camino entero, o pasando por los mismos sitios. El primero que no choque; o nada."""
        if not self.viajes:
            return None
        for cual in los_mas_parecidos(np.array(self.viajes), en_numeros(sale, llega)):
            viejo = self.caminos[cual]
            parte = np.linspace(0, 1, len(viejo))[:, None]
            estirado = list(viejo + (1 - parte) * (sale - viejo[0]) + parte * (llega - viejo[-1]))
            mismos_sitios = [sale, *(viejo[1:-1] + [sale[0] - viejo[0][0], 0, 0, 0, 0, 0]), llega]
            for nuevo in [estirado, mismos_sitios]:
                if all(paso_libre(a, b) for a, b in zip(nuevo, nuevo[1:])):
                    return nuevo
        return None

def planear(sale, finales, azar, cuaderno=None):
    """Primero, directo. Si no, de memoria. Si no, a tientas, y lo apunta. Devuelve cómo lo ha encontrado y el camino."""
    finales = sorted([cerca_de(sale, final) for final in finales], key=lambda final: np.abs(final - sale).max())
    for final in finales:
        if paso_libre(sale, final):
            return "directo", [sale, final]
    if cuaderno is not None:
        for final in finales:
            camino = cuaderno.recordar(sale, final)
            if camino is not None:
                return "de memoria", camino
    for final in finales:
        camino = buscar(sale, final, azar)
        if camino is not None:
            camino = con_atajos(camino, azar)
            if cuaderno is not None:
                cuaderno.apuntar(camino)
            return "a tientas", camino
    return "no sé ir", None

def un_viaje(azar):
    """Una postura de salida y las de llegada, donde quepa el brazo."""
    while True:
        salidas, finales = posturas_para(al_azar(azar, 85, 250), SALIDAS[[azar.integers(6)]]), posturas_para(al_azar(azar, 85, 250))
        if salidas and finales:
            return salidas[0], finales

def soñar(semilla):
    """Un mundo inventado, con cuatro cajas. No lo mira: se lo imagina."""
    en_la_cabeza([[x, y, 1.3 * max(ancho, largo), 1.3 * max(ancho, largo), alto] for x, y, ancho, largo, alto, girada in repartir_cajas(semilla, 4)])

def examen(cuaderno, preguntas):
    """Los mismos viajes difíciles, siempre. ¿Cuántos sabe hacer de memoria, sin buscar?"""
    sabe = 0
    for semilla, sale, finales in preguntas:
        soñar(semilla)
        sabe += any(cuaderno.recordar(sale, cerca_de(sale, final)) is not None for final in finales)
    return round(100 * sabe / len(preguntas))

if listo:
    azar, cuaderno, preguntas, semilla, empieza = np.random.default_rng(83), Cuaderno(), [], 90000, time.time()
    while len(preguntas) < 40:                               # las preguntas: 40 viajes que no se pueden hacer directos
        semilla += 1
        soñar(semilla)
        sale, finales = un_viaje(azar)
        if not any(paso_libre(sale, cerca_de(sale, final)) for final in finales):
            preguntas.append((semilla, sale, finales))
    viajes, notas = [0], [examen(cuaderno, preguntas)]
    for noche in range(1, 61):
        soñar(83000 + noche)                                 # mundos que no son los del examen
        for viaje in range(4):
            planear(*un_viaje(azar), azar, cuaderno)
        if noche in [5, 15, 30, 60]:
            viajes.append(4 * noche)
            notas.append(examen(cuaderno, preguntas))
            print(f"tras {4 * noche:>3} viajes ha apuntado {len(cuaderno.caminos):>2} caminos. En el examen, {notas[-1]} de cada 100 de memoria")
    print(f"Ha tardado {round(time.time() - empieza)} segundos")
    fig, cuadro = plt.subplots(figsize=(6, 3.5))
    cuadro.plot(viajes, notas, "o-", color=VERDE, linewidth=3)
    cuadro.set_xlabel("viajes hechos")
    cuadro.set_ylabel("de memoria, de cada 100")
    cuadro.set_ylim(0, 100)
    plt.show()''', [
    '''    return np.argsort(np.abs(recuerdos - este).max(axis=1))[:12]'''],
    "`np.argsort(np.abs(recuerdos - este).max(axis=1))[:12]`.",
    """Las preguntas del examen son siempre las mismas 40, y ninguna mesa del examen es de las que ha practicado. Al principio, sin recuerdos, no sabe ninguna. Con solo **3 caminos** apuntados ya resuelve la mitad, y al final, 7 de cada 10.

¿Cómo puede ser que 3 caminos valgan para 20 viajes distintos? Porque casi todos los apuros se parecen: hay algo delante, y hay que levantar el brazo para pasar. Quien ha pasado por encima de una caja sabe pasar por encima de otra.

Fíjate también en que mejora mucho al principio y poco después. Es lo normal: lo que más se repite se aprende antes.""",
    titulo="¿A cuál se parece?"), md('''
## 6. La mente del robot

¿Se acuerda, o entiende? Vamos a hacerle una faena. Escogemos un viaje que haga de memoria, y le ponemos una caja nueva **justo** en medio del camino que recuerda.
'''), code('''if listo:
    azar = np.random.default_rng(6)
    while True:
        en_la_cabeza([[x, y, 180, 180, alto] for x, y, _, _, alto, _ in repartir_cajas(azar.integers(10**6), 2)])
        sale, finales = un_viaje(azar)
        antes = {n: (datos.mocap_pos[DE_VERDAD + n].copy(), 2000 * modelo.geom_size[modelo.geom(f"caja {DE_VERDAD + n}").id]) for n in range(2)}
        CUENTA["mira si choca"] = 0
        como, camino = planear(sale, finales, azar, cuaderno)
        medio = la_mano_en(a_ordenes(camino))[:, len(a_ordenes(camino)) // 2] if camino is not None else np.zeros(2)
        if como == "de memoria" and 400 < np.linalg.norm(medio) < 800:
            poner_caja(DE_VERDAD + 2, *medio, 120, 120, 350)
            if libre(sale) and any(libre(final) for final in finales):
                break
    mirar_antes = CUENTA["mira si choca"]
    recuerda_igual = all(paso_libre(a, b) for a, b in zip(camino, camino[1:]))
    CUENTA["mira si choca"] = 0
    como_2, camino_2 = planear(sale, [final for final in finales if libre(final)], azar, cuaderno)
    print(f"Sin la caja nueva: {como}, mirando {mirar_antes} veces si choca")
    print("Con la caja nueva, ¿vale el camino que recordaba?", "Sí" if recuerda_igual else "No")
    print(f"¿Y qué hace? Lo resuelve {como_2}, mirando {CUENTA['mira si choca']} veces")
    CUENTA["mira si choca"] = 0
    como_3, _ = planear(sale, [final for final in finales if libre(final)], azar, cuaderno)
    print(f"¿Y si se lo vuelves a pedir? {como_3}, mirando {CUENTA['mira si choca']} veces")
    fig, cuadro = plt.subplots(figsize=(5, 5))
    imaginadas_6 = [[*1000 * donde[:2], *tamaño] for donde, tamaño in antes.values()]
    for x, y, ancho, largo, alto in imaginadas_6:
        cuadro.add_patch(plt.Rectangle((x - ancho / 2, y - largo / 2), ancho, largo, color=AZUL, alpha=0.3))
    cuadro.add_patch(plt.Rectangle(medio - 60, 120, 120, color=ROJO, alpha=0.5))
    cuadro.plot(0, 0, "s", color=GRIS, markersize=12)
    cuadro.plot(*la_mano_en(a_ordenes(camino)), color="black", linestyle=":", linewidth=2, label="lo que recordaba")
    if camino_2 is not None:
        cuadro.plot(*la_mano_en(a_ordenes(camino_2)), color=VERDE, linewidth=3, label="lo que hace")
    cuadro.set_xlim(-1000, 1100)
    cuadro.set_ylim(-1000, 1000)
    cuadro.set_aspect("equal")
    cuadro.legend(fontsize=8)
    plt.show()'''), md('''
Aquí se ve qué hay en su cabeza, y son dos cosas distintas.

- **El recuerdo** le propone por dónde ir. Es rápido, pero es de otro día: no sabe nada de la caja nueva.
- **La imaginación** lo comprueba. Recorre el camino con las cajas de hoy, ve que se da con la roja, y lo tira.

Entonces hace lo que haría cualquiera: volver a pensar, que cuesta unas siete veces más. Y como lo apunta, la siguiente vez que se lo pides ya lo sabe.

Si solo tuviera memoria, se habría estrellado. Si solo tuviera imaginación, cada viaje sería como el primero.
'''), md('''
## 7. Dónde está el aprendizaje

El árbol **no aprende**. Cada vez empieza de cero, y mañana será igual de torpe que hoy. Lo que aprende es el cuaderno: con cada viaje difícil sabe uno más. No hay redes, ni pesos, ni castigos. Solo recuerdos, y una manera de decir cuál se **parece**. También eso es aprender de la experiencia.

**Con una persona.** Un taxista novato mira el mapa en cada carrera. Uno viejo casi nunca. Eleanor Maguire midió el cerebro de los taxistas de Londres en el año 2000, y encontró que la parte de atrás del hipocampo, donde guardamos los lugares, era mayor que en otras personas, y más cuantos más años llevaban.

**Dónde falla la comparación.** El taxista mezcla: este trozo de un viaje y aquel de otro. Nuestra mano recuerda caminos **enteros**, y si ninguno le vale, vuelve a cero.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Restarse a sí misma de la foto | Siempre que haya algo que mirar con la mano delante |
| El árbol | En 11.1, para sacar una pieza de un hueco estrecho |
| Imaginar un mundo y pensar en él | En 12.1, con otro brazo dentro |
'''), md('''
## 8. Hito 8.3

**Cien viajes entre cajas.** Veinte mesas nuevas, con tres cajas cada una, y cinco viajes en cada mesa. La mano mira, se imagina las cajas, planea, y se mueve **en el mundo de verdad**, con motores y física. Tiene que hacer bien 95: llega a menos de 5 milímetros, sin tocar nada.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 5")
    fallos = 1
else:
    azar, cuenta, bien, tocan, lejos, veces = np.random.default_rng(8300), {}, 0, 0, 0, []
    for mesa in range(20):
        puestas = repartir_cajas(8300 + mesa)
        imaginadas = bultos(mirar_la_mesa(azar))
        for viaje in range(5):
            en_la_cabeza(imaginadas)
            sale, finales = un_viaje(azar)
            CUENTA["mira si choca"] = 0
            como, camino = planear(sale, finales, azar, cuaderno)
            cuenta[como] = cuenta.get(como, 0) + 1
            if camino is None:
                continue
            colocar(camino[-1])
            queria = la_mano()[0]
            de_verdad(puestas)
            deprisa, toca = mover(a_ordenes(camino))
            error = np.linalg.norm(la_mano()[0] - queria)
            tocan, lejos, bien = tocan + toca, lejos + (error > 5), bien + (error < 5 and not toca)
    print("100 viajes:", ", ".join(f"{cuantos} {como}" for como, cuantos in sorted(cuenta.items())))
    print(f"Tocan algo {tocan}. Se quedan a más de 5 mm {lejos}")
    print(f"Hace bien {bien} de 100 (hacen falta 95)", "" if bien >= 95 else "  ← mal")
    se_acuerda = cuenta.get("de memoria", 0) >= cuenta.get("a tientas", 0)
    print("De los difíciles, ¿saca más de memoria que a tientas?", "sí" if se_acuerda else "no  ← mal")
    fallos = int(bien < 95) + (not se_acuerda)

if fallos == 0:
    print("HITO 8.3 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `max(miradas, key=…)` | De todas las miradas, la que da más en esa cuenta: una con caja y con mano |
| `zip(camino, camino[1:])` | Cada postura con la siguiente |
| `camino[0] is sale` | ¿Es exactamente esa postura, la misma? Sirve para saber si el camino está del derecho |
'''), md('''
## 9. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `repartir_cajas(semilla)` | Pone cajas de verdad, al azar |
| `poner_caja(n, x, y, ancho, largo, alto)` | Una caja. De la 0 a la 3 son de verdad; de la 4 a la 11, imaginadas |
| `hondura()` | Lo que ve el ojo de profundidad |
| `yo_sola()` | Lo que vería si no hubiera nada en la mesa |
| `cerca_de(postura, final)` | La postura final, contada por el camino corto |

**Una trampa que hay que decir.** Mientras mira la mesa, la mano salta de un mirador a otro sin recorrer el camino. En una fábrica, esa primera vuelta se hace por un camino comprobado a mano, o con una cámara fija en el techo.

## 10. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Se imagina un montón de cajas pegadas a la mano | En `es_de_fuera` falta el valor absoluto, o el 8 |
| El árbol no encuentra nunca | Repasa `un_tiron`: tiene que salir de `desde` |
| Con atajos sale igual de largo | En `saltarse`, el primer trozo acaba en `i + 1`, y el segundo empieza en `j` |

## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Planificador | El que busca un camino antes de moverse |
| Árbol de exploración | Un camino a tientas que se ramifica. RRT, en los libros |
| Mapa de alturas | Una tabla que dice, en cada casilla de la mesa, lo más alto que hay |

**Sigue en C8.3**, el cuaderno de ciencia: por qué tantear al azar funciona tan bien.
''')]
