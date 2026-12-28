"""El cuaderno P8.1: la mano en el brazo, y hasta dónde llega. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import ANTORCHA, HECHO, RECTAS
from comun8 import BRAZO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
from torch import nn

# --- Seis fichas de colores en la mesa ---
FICHAS = {"roja": [0.95, 0.05, 0.05], "verde": [0.05, 0.85, 0.05], "azul": [0.05, 0.15, 1.0], "amarilla": [0.95, 0.85, 0.02], "morada": [0.75, 0.05, 0.85], "celeste": [0.05, 0.85, 0.90]}

def con_fichas(plano):
    for n, (nombre, color) in enumerate(FICHAS.items()):
        plano.worldbody.add_geom(name=nombre, type=mujoco.mjtGeom.mjGEOM_CYLINDER, size=[0.022, 0.004, 0], pos=[0.4, 0.1 * n - 0.25, 0.004], rgba=color + [1], contype=0, conaffinity=0)

def repartir_fichas(semilla):
    """Pone las fichas al azar, separadas entre sí. Devuelve dónde están, en milímetros. La mano no lo mira."""
    azar, sitios = np.random.default_rng(semilla), []
    while len(sitios) < len(FICHAS):
        nuevo = azur = azar.uniform([-300, -1000], [1150, 1000])
        if np.linalg.norm(nuevo) > 200 and all(np.linalg.norm(nuevo - otro) > 120 for otro in sitios):
            sitios.append(nuevo)
    for nombre, sitio in zip(FICHAS, sitios):
        modelo.geom_pos[modelo.geom(nombre).id, :2] = sitio / 1000
    return np.array(sitios)

def ficha_en(imagen, nombre):
    """Dónde sale esa ficha en la foto: columna y fila. Si no se ve entera, nada."""
    color, colores = np.array(FICHAS[nombre]), imagen.reshape(-1, 3) / 255
    tono = colores / np.maximum(np.linalg.norm(colores, axis=1, keepdims=True), 0.01)
    es = (tono @ (color / np.linalg.norm(color)) > 0.985) & (colores.max(axis=1) - colores.min(axis=1) > 0.35)
    filas, columnas = np.nonzero(es.reshape(360, 480))
    if len(filas) < 25 or columnas.min() < 2 or columnas.max() > 477 or filas.min() < 2 or filas.max() > 357:
        return None
    return np.array([columnas.mean(), filas.mean()])

def a_la_mesa(pixel):
    """Del píxel al sitio de la mesa, como en P7.5: sale del ojo en esa dirección y anda hasta la mesa. El brazo sabe dónde está su ojo."""
    foco, ojo, giro = 180 / np.tan(np.radians(modelo.cam_fovy[OJO_ID] / 2)), datos.cam_xpos[OJO_ID], datos.cam_xmat[OJO_ID].reshape(3, 3)
    direccion = giro @ np.array([(pixel[0] - 240) / foco, -(pixel[1] - 180) / foco, -1])
    return None if direccion[2] > -0.1 else 1000 * (ojo - direccion * (ojo[2] - 0.008) / direccion[2])[:2]

montar_brazo(con_fichas)
SALIDAS = np.array([[159, -66, 141, -75, 69, 0], [32, -114, -141, -105, -58, 0], [90, -66, 120, -75, 69, 0], [-60, -114, -120, -105, -58, 0], [170, -32, 65, -33, 81, 0], [10, -140, -65, -147, -77, 0]], float)
print("Taller listo.")
'''.replace("nuevo = azur = azar", "nuevo = azar")

P = [md(r'''
# P8.1 · ¿Hasta dónde llego?

**Etapa 8, tiene brazo. Cuaderno de práctica.** Abre la etapa.

## Qué vas a hacer hoy

Hasta ahora la mano flotaba. Una muñeca invisible la llevaba a donde hiciera falta. Se acabó. Desde hoy va atornillada a un **UR5e**, uno de los brazos que más verás en fábricas: seis motores, 20 kilos, y carga hasta 5.

Tener brazo no es solo una ventaja. También es un **límite**: hay sitios a los que no llega. Y a los que llega, puede llegar de varias maneras.

1. Verás qué hace cada uno de los seis motores.
2. Llevarás la mano a un punto, y descubrirás que hay **ocho** posturas para el mismo sitio.
3. La mano aprenderá hasta dónde llega, probando, como un bebé que estira el brazo.
4. Y mirará la mesa con su ojo, para decirte a qué fichas llega antes de moverse.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("Para llevar la yema a un sitio, ¿qué tabla necesitabas?", "La que dice cuánto se mueve la yema con cada motor (P3.7)."),
    ("Entre 350 grados y 10 grados, ¿cuánto hay?", "20: por el camino corto (C6.6)."),
    ("¿Cómo pasabas de un píxel a la mesa?", "Saliendo del ojo en esa dirección y andando hasta la altura cero (P7.5)."),
]), md('''
## 1. Preparar el taller

La primera vez tarda un poco más: tiene que descargar el brazo.
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + ANTORCHA + CORRECTOR + BRAZO + EXTRA, True), md('''
## 2. Seis motores

Vamos a girar **uno** cada vez, 40 grados, y a ver qué pasa. Debajo, cuánto se mueve la mano con un solo grado de cada motor.
'''), code('''vistas = []
for motor in range(6):
    postura = REPOSO.copy()
    postura[motor] += 40
    colocar(postura)
    vistas.append(foto())
mediapy.show_images(vistas, titles=MOTORES_BRAZO, width=250, columns=3)
colocar(REPOSO)
print("Con un grado de cada motor, la mano se mueve:")
for nombre, columna in zip(MOTORES_BRAZO, tabla_de_cambios().T):
    print(f"   {nombre:<10} {con_coma(np.linalg.norm(columna[:3]))} mm")'''), md('''
Se parten en dos equipos. Los tres primeros (base, hombro y codo) son los del **viaje**: con un solo grado, la mano se va casi un centímetro. Los tres de la muñeca apenas la mueven de sitio, pero la **giran**. Tú haces lo mismo. Llevas la mano a la puerta con el hombro y el codo, y metes la llave con la muñeca.

Quédate también con la cifra: un grado, casi un centímetro. Cuanto más largo el brazo, más se paga cada error de un motor.
'''), md(r'''
## 3. Llevar la mano a un sitio

Le pedimos una **meta**: el hueco de la mano en un punto de la mesa, a 85 milímetros de alto, con los dedos tumbados y la palma mirando hacia un lado. Son seis cosas: tres de sitio y tres de giro. Y hay seis motores. Justo.

La receta es la de P3.7: mira cuánto **falta**, mira la **tabla de cambios**, y resuelve qué mezcla de los seis motores tapa lo que falta.
'''), *turno('''
`tabla` y `falta` te las damos. La solución es `np.linalg.lstsq(tabla, falta, rcond=None)[0]`. Pero de un salto puede pedir una barbaridad. Recórtala a 20 grados por motor: `np.clip(solución, -20, 20)`.
''', '''def el_paso(tabla, falta):
    return ...

prueba = np.diag([1.0, 2.0, 1.0, 1.0, 1.0, 1.0]), np.array([5.0, 8.0, -90.0, 0.0, 0.0, 1.0])
comprueba(numeros(respuesta_de(el_paso, *prueba) + 0.0) if hecho(el_paso, *prueba) else Ellipsis, [5.0, 4.0, -20.0, 0.0, 0.0, 1.0])
listo_1 = hecho(el_paso, *prueba)

def llevar(postura, sitio, giro, pasos=40):
    """Desde esa postura, da pasos hasta llegar a la meta. Devuelve la postura, y si ha llegado (a menos de 1 mm y de 1 grado)."""
    postura = np.array(postura, float)
    for paso in range(pasos):
        colocar(postura)
        falta = lo_que_falta(sitio, giro)
        if np.linalg.norm(falta[:3]) < 1 and np.linalg.norm(falta[3:]) < 1:
            return (postura + 180) % 360 - 180, True
        postura = postura + el_paso(tabla_de_cambios(), falta)
    return (postura + 180) % 360 - 180, False

if listo_1:
    postura, llega = llevar(REPOSO, *meta(500, 200, hacia=0))
    mediapy.show_images([foto(), foto("ojo")], titles=["desde fuera", "lo que ve la mano"], width=380)
    print("¿Ha llegado?", "Sí." if llega else "No.", "Los seis motores:", [round(p) for p in postura])''', [
    '''    return np.clip(np.linalg.lstsq(tabla, falta, rcond=None)[0], -20, 20)'''],
    "`np.clip(np.linalg.lstsq(tabla, falta, rcond=None)[0], -20, 20)`.",
    "A eso se le llama **cinemática inversa**: de dónde quieres la mano, a qué ángulos necesitas. Lo hiciste con un dedo, y vale igual para un brazo de 20 kilos.",
    titulo="Un paso, con tope"), md('''
## 4. Ocho maneras de llegar

Pon la mano plana en la mesa y no la muevas. ¿Puedes mover el codo? Sí: arriba y abajo. La mano está en el mismo sitio, y el brazo, no.

Vamos a buscar todas las posturas del brazo para **una** meta. Empezamos desde 60 posturas al azar, y nos quedamos con las que lleguen y sean distintas.
'''), *turno('''
¿Son la misma postura? Lo son si **ningún** motor se diferencia en más de 3 grados, por el camino corto: `np.abs((a - b + 180) % 360 - 180).max() < 3`.
''', '''def es_la_misma(a, b):
    return ...

prueba = np.array([179.0, 10.0]), np.array([-180.0, 11.0]), np.array([0.0, 10.0])
comprueba([bool(es_la_misma(prueba[0], prueba[1])), bool(es_la_misma(prueba[0], prueba[2]))] if hecho(es_la_misma, prueba[0], prueba[1]) else Ellipsis, [True, False])
listo_2 = listo_1 and hecho(es_la_misma, prueba[0], prueba[1])

def todas_las_posturas(sitio, giro, intentos=60, semilla=0):
    azar, distintas = np.random.default_rng(semilla), []
    for intento in range(intentos):
        postura, llega = llevar(azar.uniform(-180, 180, 6), sitio, giro, 60)
        if llega and not any(es_la_misma(postura, otra) for otra in distintas):
            distintas.append(postura)
    return distintas

if listo_2:
    posturas, vistas, titulos = todas_las_posturas(*meta(500, 200, hacia=0)), [], []
    for postura in posturas:
        colocar(postura)
        titulos.append("choca" if choca() else "vale")
        vistas.append(foto())
    mediapy.show_images(vistas, titles=titulos, width=230, columns=4)
    print(f"{len(posturas)} posturas para el mismo sitio. Sin chocar, {titulos.count('vale')}")''', [
    '''    return np.abs((a - b + 180) % 360 - 180).max() < 3'''],
    "`np.abs((a - b + 180) % 360 - 180).max() < 3`.",
    "Ocho posturas, y la mano está **exactamente** igual en todas. Pero seis no sirven: meten el brazo dentro de la mesa. Quedan dos. ¿Por qué justo ocho, y no siete, o cien? Es la pregunta de C8.1. Para hoy basta con esto: que la mano pueda estar en un sitio no quiere decir que el brazo **quepa**.",
    titulo="La misma o distinta"), md('''
**Buen sitio para parar.**
'''), md('''
## 5. Aprender hasta dónde llega

¿Y a este otro punto, llega? Para saberlo hay que buscar la postura, y eso tarda. La mano va a **estirar el brazo** 1.500 veces, hacia sitios al azar y con la palma mirando a cualquier lado. Apunta si ha llegado sin chocar. Después, una red pequeña aprende a contestar **sin moverse**.

A la red le entran cuatro números: el sitio (dos) y hacia dónde mira la palma, en flecha (P7.6).
'''), code('''if listo_2:
    def se_alcanza(x, y, hacia, salidas=SALIDAS):
        """Lo prueba de verdad, desde seis posturas de salida. Devuelve la primera que llega sin chocar, o nada."""
        for salida in salidas:
            postura, llega = llevar(salida + [np.degrees(np.arctan2(y, x)), 0, 0, 0, 0, 0], *meta(x, y, hacia=hacia))
            if llega and not choca():
                return postura
        return None

    def en_numeros(x, y, hacia):
        return np.stack(np.broadcast_arrays(np.asarray(x) / 600, np.asarray(y) / 600, np.sin(np.radians(hacia)), np.cos(np.radians(hacia))), axis=-1).astype(np.float32)

    empieza, azar = time.time(), np.random.default_rng(81)
    pruebas = azar.uniform([-300, -1000, -180], [1150, 1000, 180], (1500, 3))
    llego = np.array([se_alcanza(*p) is not None for p in pruebas])
    print(f"1.500 intentos en {round(time.time() - empieza)} segundos. Llega {round(100 * llego.mean())} de cada 100 veces")

    torch.manual_seed(0)
    red = nn.Sequential(nn.Linear(4, 64), nn.ReLU(), nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 1), nn.Sigmoid())
    ajusta, entran, salen = torch.optim.Adam(red.parameters(), lr=3e-3), torch.tensor(en_numeros(*pruebas.T)), torch.tensor(llego, dtype=torch.float32)[:, None]
    for vuelta in range(150):
        if vuelta == 100:
            ajusta.param_groups[0]["lr"] = 5e-4
        for unas in torch.randperm(1500).split(64):
            error = nn.functional.binary_cross_entropy(red(entran[unas]), salen[unas])
            ajusta.zero_grad()
            error.backward()
            ajusta.step()

    def cree_que_llega(x, y, hacia):
        """De 0 a 1, lo que cree la red."""
        with torch.no_grad():
            return red(torch.tensor(en_numeros(x, y, hacia))).numpy()[..., 0]

    fig, cuadros = plt.subplots(1, 3, figsize=(13, 5))
    malla_x, malla_y = np.meshgrid(np.linspace(-300, 1150, 60), np.linspace(-1000, 1000, 80))
    for cuadro, (hacia, nombre) in zip(cuadros, [(0, "la palma mira a la derecha"), (90, "la palma mira hacia arriba, en el dibujo"), (180, "la palma mira al brazo")]):
        cuadro.imshow(cree_que_llega(malla_x, malla_y, hacia), origin="lower", extent=[-300, 1150, -1000, 1000], cmap="RdYlGn", vmin=0, vmax=1)
        cerca = np.abs((pruebas[:, 2] - hacia + 180) % 360 - 180) < 15
        cuadro.scatter(*pruebas[cerca & llego, :2].T, color="white", s=9)
        cuadro.scatter(*pruebas[cerca & ~llego, :2].T, color="black", s=9, marker="x")
        cuadro.plot(0, 0, "s", color=GRIS, markersize=12)
        cuadro.set_title(nombre, fontsize=9)
        cuadro.grid(False)
    plt.show()
    print("Verde, cree que llega. Los puntos blancos y las cruces negras son intentos de verdad. El cuadrado gris es la base del brazo")'''), md('''
Es un **anillo**. Por fuera se acaba el brazo. Y por dentro también hay un sitio al que no llega: alrededor de su propia base. No se puede plegar tanto.

Compara los tres dibujos. Con la palma mirando hacia la derecha llega hasta un metro. Mirando hacia sí mismo, se queda en 64 centímetros. Es el mismo brazo. Pero la mano mide lo suyo, y en un caso alarga y en el otro **acorta**: para mirar hacia atrás, la muñeca tiene que pasar por encima y volver. Así que «¿llega a este punto?» no es una pregunta completa. Falta decir **cómo**.

Fíjate en el borde, amarillo. Ahí es donde duda, y ahí se equivoca. Es lo que tiene que pasar.
'''), md('''
## 6. Lo que ve la mano: ¿a qué fichas llego?

Hay seis fichas en la mesa, y no le decimos dónde. La mano se levanta, gira la base y mira alrededor. El brazo sabe dónde tiene el ojo en cada momento, así que cada ficha que ve, la pone en su mapa.

Y luego la pregunta de verdad. A una ficha se puede ir por **cualquier lado**. Prueba, en la cabeza, 12 direcciones.
'''), *turno('''
`creencias` tiene una fila por ficha y 12 columnas, una por dirección. ¿Llega por **alguna**? Si la mayor de su fila pasa de 0,5: `creencias.max(axis=1) > 0.5`.
''', '''def llega_por_alguna(creencias):
    return ...

prueba = np.array([[0.1, 0.9, 0.2], [0.3, 0.4, 0.1]])
comprueba([bool(n) for n in llega_por_alguna(prueba)] if hecho(llega_por_alguna, prueba) and np.ndim(respuesta_de(llega_por_alguna, prueba)) == 1 else Ellipsis, [True, False])
listo_3 = listo_2 and hecho(llega_por_alguna, prueba)
DIRECCIONES = np.arange(-180, 180, 30)

def mirar_alrededor(guardar=None):
    """Mira desde 24 sitios: doce hacia fuera y doce hacia dentro. De cada ficha, la mediana de los sitios donde la ha visto."""
    vistos = {nombre: [] for nombre in FICHAS}
    for radio, alto, vuelta in [(350, 350, 0), (550, 250, 180)]:
        for giro in range(-180, 180, 30):
            x, y = radio * np.cos(np.radians(giro)), radio * np.sin(np.radians(giro))
            for salida in SALIDAS:
                postura, llega = llevar(salida + [giro, 0, 0, 0, 0, 0], *meta(x, y, alto, giro + vuelta))
                if llega and not choca():
                    break
            colocar(postura)
            imagen = foto("ojo")
            if guardar is not None:
                guardar.append(imagen)
            for nombre in FICHAS:
                pixel = ficha_en(imagen, nombre)
                sitio = a_la_mesa(pixel) if pixel is not None else None
                if sitio is not None:
                    vistos[nombre].append(sitio)
    return {nombre: np.median(sitios, axis=0) for nombre, sitios in vistos.items() if sitios}

if listo_3:
    de_verdad, fotos_6 = repartir_fichas(5), []
    mapa = mirar_alrededor(fotos_6)
    mediapy.show_images(fotos_6[4:8], width=230)
    encontradas = np.array(list(mapa.values()))
    dice = llega_por_alguna(cree_que_llega(encontradas[:, :1], encontradas[:, 1:], DIRECCIONES[None]))
    for nombre, sitio, llega in zip(mapa, encontradas, dice):
        falla = np.linalg.norm(sitio - de_verdad[list(FICHAS).index(nombre)])
        print(f"   ficha {nombre:<9} la ve en ({round(sitio[0]):>5}, {round(sitio[1]):>5}). Falla {con_coma(falla)} mm. {'Llego' if llega else 'No llego'}")''', [
    '''    return creencias.max(axis=1) > 0.5'''],
    "`creencias.max(axis=1) > 0.5`.",
    "Las encuentra las seis, y falla entre 1 y 4 milímetros. A cinco llega. A la roja, no: está a más de un metro de la base. Y lo sabe **sin haberlo intentado**.",
    titulo="Por algún lado"), md('''
Y ahora, a ir. Si hay varias posturas que valen, ¿con cuál se queda? Con la que menos la haga moverse.
'''), *turno('''
`cuanto_mueven` tiene un número por postura: el motor que más tiene que girar. Quédate con el **número** de la menor: `np.argmin(cuanto_mueven)`.
''', '''def la_mas_comoda(cuanto_mueven):
    return ...

comprueba(int(la_mas_comoda(np.array([50.0, 20.0, 90.0]))) if hecho(la_mas_comoda, np.array([50.0, 20.0, 90.0])) else Ellipsis, 1)
listo = listo_3 and hecho(la_mas_comoda, np.array([50.0, 20.0, 90.0]))

def ir_a(x, y, desde):
    """Busca posturas en las tres direcciones que más le gustan a la red, y va a la más cómoda. Si no hay ninguna sin chocar, nada."""
    gustan, posturas = np.argsort(-cree_que_llega(x, y, DIRECCIONES))[:3], []
    for hacia in DIRECCIONES[gustan]:
        for salida in [desde, *SALIDAS]:
            postura, llega = llevar(salida + (0 if salida is desde else np.array([np.degrees(np.arctan2(y, x)), 0, 0, 0, 0, 0])), *meta(x, y, hacia=hacia))
            if llega and not choca():
                posturas.append(postura)
    if not posturas:
        return None
    cuanto_mueven = np.array([np.abs((p - desde + 180) % 360 - 180).max() for p in posturas])
    elegida = posturas[la_mas_comoda(cuanto_mueven)]
    colocar(elegida)
    return elegida

if listo:
    ahora, vistas, titulos = REPOSO, [], []
    for nombre, sitio, llega in zip(mapa, encontradas, dice):
        if llega:
            postura = ir_a(*sitio, ahora)
            titulos.append(f"ficha {nombre}" + ("" if postura is not None else ": no ha podido"))
            vistas.append(foto())
            ahora = postura if postura is not None else ahora
    mediapy.show_images(vistas, titles=titulos, width=250, columns=3)''', [
    '''    return np.argmin(cuanto_mueven)'''],
    "`np.argmin(cuanto_mueven)`.",
    "Ha ido a las cinco. ¿Por qué mirar el motor que **más** gira, y no la suma de todos? Porque los seis se mueven a la vez, y no se llega hasta que acaba el último. Es como salir de casa en familia: se tarda lo que tarda el más lento.",
    titulo="La postura más cómoda"), md('''
## 7. La mente del robot

¿Qué ha aprendido la red? Vamos a preguntarle algo que no le hemos enseñado con esas palabras: a cada distancia de la base, ¿por cuántas de las doce direcciones cree que puede llegar?
'''), code('''if listo:
    lejos, angulos = np.arange(50, 1250, 25), np.radians(np.arange(-100, 101, 10))
    x, y = lejos[:, None] * np.cos(angulos), lejos[:, None] * np.sin(angulos)
    direcciones = (cree_que_llega(x[..., None], y[..., None], DIRECCIONES) > 0.5).sum(axis=2).mean(axis=1)
    plt.figure(figsize=(8, 3))
    plt.fill_between(lejos, direcciones, color=AZUL, alpha=0.3)
    plt.plot(lejos, direcciones, color=AZUL)
    plt.xlabel("milímetros desde la base del brazo")
    plt.ylabel("direcciones por las que llega")
    plt.ylim(0, 12)
    plt.show()
    buenos = lejos[direcciones > direcciones.max() - 0.5]
    print(f"Los mejores sitios para trabajar, según ella: de {buenos.min()} a {buenos.max()} mm de la base")'''), md('''
Nadie le ha hablado de «zonas buenas». Solo ha visto intentos sueltos: este sí, este no. Pero al preguntarle por doce direcciones a la vez, sale. Entre 40 y 60 centímetros llega por **todos** los lados. A 80, por la mitad. A un metro, por una o dos: llega, sí, pero sin poder elegir.

Ese dibujo vale dinero. Quien monta una célula de trabajo pone las piezas en la meseta, no en el borde. En el borde el robot llega el primer día, y el día que cambias de pieza, no.

¿Qué **no** sabe? Nada de lo que haya en la mesa. Si pones una caja en medio, dirá que llega igual. Y si le cambias la mano por otra más larga, el mapa entero es falso, y ella no se entera.
'''), md('''
## 8. Dónde está el aprendizaje

Llevar la mano a un sitio es **cuenta**: la tabla de cambios sale de las medidas del brazo, que las da el fabricante. Lo aprendido es el mapa. También se podría calcular punto a punto, pero tarda. La red ha convertido 25 segundos de probar en una respuesta que tarda una milésima.

**Con una persona.** Ves una taza al fondo de la mesa y, sin pensarlo, te levantas de la silla. Nadie te ha dicho lo que mide tu brazo. A los bebés de diez meses les cuesta: se estiran hacia juguetes a los que no llegan. A los doce ya casi no lo intentan. Han aprendido su mapa.

**Dónde falla la comparación.** Tu mapa cambia. Coge un palo, y en unos minutos tu cerebro trata lo que alcanza el palo como si lo alcanzaras tú. Atsushi Iriki lo vio en las neuronas de unos monos (1996). Nuestra red, con una herramienta en la mano, seguiría dando el mapa de antes.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Cinemática inversa | En 8.2, sin que dé tirones |
| Varias posturas para un sitio | En 8.3, para rodear obstáculos |
| El mapa de lo que alcanza | En 12.1, para repartirse el trabajo entre dos brazos |
| Un mejor sitio para trabajar | Al diseñar una célula: es lo primero que se decide |
'''), md('''
## 9. Hito 8.1

**El mapa de lo que alcanza.** Dos partes:

- 300 sitios nuevos, con direcciones al azar. El mapa acierta en **95 de cada 100**.
- Tres mesas nuevas, con seis fichas cada una. La mano las busca con su ojo, dice a cuáles llega, y **va**. Tiene que acabar encima de todas las que ha dicho, a menos de 10 milímetros, sin chocar.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3, 4 y 6")
    fallos = 1
else:
    nuevos = np.random.default_rng(8100).uniform([-300, -1000, -180], [1150, 1000, 180], (300, 3))
    acierta = round(100 * np.mean((cree_que_llega(*nuevos.T) > 0.5) == [se_alcanza(*p) is not None for p in nuevos]))
    print(f"El mapa acierta en {acierta} de cada 100 sitios (hacen falta 95)", "" if acierta >= 95 else "  ← mal")
    fallos = int(acierta < 95)
    for mesa in [8101, 8102, 8103]:
        de_verdad = repartir_fichas(mesa)
        mapa = mirar_alrededor()
        encontradas = np.array(list(mapa.values()))
        dice, van = llega_por_alguna(cree_que_llega(encontradas[:, :1], encontradas[:, 1:], DIRECCIONES[None])), 0
        for nombre, sitio in zip(np.array(list(mapa))[dice], encontradas[dice]):
            postura = ir_a(*sitio, REPOSO)
            van += postura is not None and np.linalg.norm(la_mano()[0][:2] - de_verdad[list(FICHAS).index(nombre)]) < 10 and not choca()
        bien = len(mapa) == 6 and dice.sum() > 0 and van == dice.sum()
        print(f"Mesa {mesa}: ve {len(mapa)} fichas de 6. Dice que llega a {dice.sum()}, y va bien a {van}", "" if bien else "  ← mal")
        fallos = fallos + (not bien)

if fallos == 0:
    print("HITO 8.1 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `llevar(REPOSO, *meta(500, 200, hacia=0))` | `meta` devuelve dos cosas, y el asterisco se las pasa por separado |
| `(postura + 180) % 360 - 180` | Deja cada ángulo entre -180 y 180 |
| `np.broadcast_arrays(…)` | Estira unas tablas para que todas tengan la misma forma |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `colocar(postura)` | Pone el brazo en seis ángulos, de golpe. No hay motores |
| `la_mano()` | Dónde está el hueco de la mano y cómo está girada |
| `meta(x, y, alto, hacia)` | El sitio y el giro que quieres |
| `lo_que_falta(sitio, giro)` | Seis números: milímetros y grados |
| `tabla_de_cambios()` | Lo que se mueve la mano con un grado de cada motor. En los libros, el **jacobiano** |
| `choca()` | Si algo se toca |
| `foto("fuera")`, `foto("ojo")` | Desde fuera, o desde la mano |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| No llega nunca | En `el_paso`, primero la tabla y después lo que falta |
| Salen 20 o 30 posturas distintas | En `es_la_misma` falta el camino corto, o el `.max()` |
| El hito se queda en 93 o 94 | Que estire el brazo 2.500 veces en vez de 1.500 |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Cinemática inversa | De dónde quieres la mano a qué ángulos hacen falta |
| Espacio de trabajo | Todos los sitios a los que llega un brazo |
| Grados de libertad | Cuántas cosas puede mover por separado. Este brazo, seis |
| Brida | El plato del final del brazo, donde se atornilla la herramienta |

**Sigue en C8.1**, el cuaderno de ciencia: por qué son justo ocho.
''')]
