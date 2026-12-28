"""El cuaderno P8.2: ir derecho, los latigazos, el freno, el plan B y una red que los presiente. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import ANTORCHA, HECHO, RECTAS
from comun8 import BRAZO, FICHAS, LLEGAR, MIRAR
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
from torch import nn
CADA = 0.04                                                  # cada cuánto recibe órdenes el brazo, en segundos
TOPE = 180                                                   # lo más deprisa que gira un motor del UR5e, en grados por segundo

def mover(camino, vistas=None):
    """Lo hace de verdad: motores, física y un segundo de espera al final. Devuelve lo más deprisa que ha ido un motor, y si ha tocado algo."""
    colocar(camino[0])
    datos.qvel[:], deprisa, toca = 0, 0, False
    datos.ctrl[6:22] = np.radians(ABIERTA)
    for n, postura in enumerate([*camino, *[camino[-1]] * 25]):
        datos.ctrl[:6] = np.radians(postura)
        for paso in range(round(CADA / modelo.opt.timestep)):
            mujoco.mj_step(modelo, datos)
        deprisa = max(deprisa, np.degrees(np.abs(datos.qvel[:6]).max()))
        toca = toca or any(datos.contact[k].dist < 0 for k in range(datos.ncon))
        if vistas is not None and n % 2 == 0:
            vistas.append(foto())
    mujoco.mj_kinematics(modelo, datos)
    return deprisa, toca

montar_brazo(con_fichas)
print("Taller listo.")
'''

P = [md(r'''
# P8.2 · Sin latigazos

**Etapa 8, tiene brazo. Cuaderno de práctica.** Va después de C8.1.

## Qué vas a hacer hoy

En P8.1 el brazo aparecía en su sitio, como por arte de magia. Hoy tiene que **ir**. Y hay dos maneras de ir: que cada motor vaya a lo suyo, o que la mano vaya **derecha**.

Derecha es mejor para casi todo: llevar un vaso, seguir una junta con pegamento, meter una pieza. Pero tiene una trampa. Hay sitios por los que, para que la mano avance un poquito, un motor tiene que girar como loco. Eso, en un brazo de 20 kilos, es un **latigazo**.

1. Compararás los dos caminos.
2. Provocarás un latigazo, y probarás dos remedios.
3. La mano ensayará 4.000 viajes en su cabeza, y aprenderá a **presentir** cuáles van a salir mal.
4. Buscará fichas con su ojo y elegirá por qué lado ir a cada una.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es la tabla de cambios?", "Lo que se mueve y gira la mano con un grado de cada motor (P8.1)."),
    ("¿Cómo arranca y frena una mano que no da tirones?", "Poco a poco, con la curva `suave` (P7.1)."),
    ("¿Qué hacía el freno cuando el dedo estaba estirado?", "Cobrar por los giros grandes. Llega más tarde, pero sin locuras (C3.7)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + ANTORCHA + CORRECTOR + BRAZO + FICHAS + LLEGAR + MIRAR + EXTRA, True), md('''
## 2. Dos maneras de ir

Un **lugar** son cuatro números: `x`, `y`, la altura, y hacia dónde mira la palma. Una **postura** son seis: los ángulos de los motores.

Para ir de A a B hay que pasar por el medio. Y aquí viene lo bonito: con la **misma** fórmula puedes ir por el medio de las posturas, o por el medio de los lugares. No sale lo mismo.
'''), *turno('''
¿Dónde estás cuando llevas hecha una parte del camino? Si `parte` es 0, en `desde`. Si es 1, en `hasta`. En medio: `desde + parte * (hasta - desde)`.
''', '''def a_medio_camino(desde, hasta, parte):
    return ...

prueba = np.array([10.0, 0.0]), np.array([20.0, 40.0])
comprueba(numeros(respuesta_de(a_medio_camino, *prueba, 0.25)) if hecho(a_medio_camino, *prueba, 0.25) else Ellipsis, [12.5, 10.0])
listo_1 = hecho(a_medio_camino, *prueba, 0.25)

def partes(segundos):
    """Cuánto camino lleva hecho en cada instante: de 0 a 1, arrancando y frenando suave."""
    return suave(np.linspace(0, 1, round(segundos / CADA) + 1))

def por_los_motores(postura, final, segundos=3):
    """Cada motor va de su ángulo al que toca. El codo no puede dar la vuelta; los demás van por el camino corto."""
    giro = vuelta_corta(final - postura)
    giro[2] = final[2] - postura[2]
    return np.array([a_medio_camino(postura, postura + giro, parte) for parte in partes(segundos)])

def recto(postura, desde, hasta, segundos=3, freno=0, cortar=False):
    """La mano va derecha de un lugar a otro. En cada instante mira dónde tendría que estar, y da el paso que la lleva.
    Devuelve el camino (una postura por instante), lo deprisa que va cada motor, lo que se aparta de la línea (mm) y si choca."""
    camino, rapidez, aparta, toca = [np.array(postura, float)], [], [], False
    desde, hasta = np.array(desde, float), np.array(hasta, float)
    hasta[3] = desde[3] + vuelta_corta(hasta[3] - desde[3])
    for parte in partes(segundos)[1:]:
        debe = meta(*a_medio_camino(desde, hasta, parte))
        colocar(camino[-1])
        tabla, falta = tabla_de_cambios(), lo_que_falta(*debe)
        giro = con_freno(tabla, falta, freno) if freno else np.linalg.lstsq(tabla, falta, rcond=None)[0]
        camino.append(camino[-1] + giro)
        colocar(camino[-1])
        rapidez.append(np.abs(giro) / CADA)
        aparta.append(np.linalg.norm(lo_que_falta(*debe)[:3]))
        toca = toca or choca()
        if cortar and (rapidez[-1].max() > TOPE or aparta[-1] > 2 or toca):
            break                                            # para ensayar mucho: en cuanto sale mal, lo deja
    return np.array(camino), np.array(rapidez), np.array(aparta), toca

def por_donde_pasa(camino):
    """El sitio de la mano en cada instante."""
    sitios = []
    for postura in camino:
        colocar(postura)
        sitios.append(la_mano()[0])
    return np.array(sitios)

if listo_1:
    A, B = np.array([650, 0, 250, 0]), np.array([50, 500, 250, 90])
    sale = posturas_para(A)[0]
    derecha = recto(sale, A, B)[0]
    a_su_aire = por_los_motores(sale, derecha[-1])
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 4))
    for camino, color, nombre in [(derecha, AZUL, "la mano, derecha"), (a_su_aire, ROJO, "cada motor, a lo suyo")]:
        sitios = por_donde_pasa(camino)
        cuadros[0].plot(sitios[:, 0], sitios[:, 1], color=color, linewidth=3, label=nombre)
        cuadros[1].plot(np.arange(len(sitios)) * CADA, sitios[:, 2], color=color, linewidth=3)
    cuadros[0].plot(0, 0, "s", color=GRIS, markersize=14)
    cuadros[0].set_aspect("equal")
    cuadros[0].legend(fontsize=8)
    cuadros[0].set_title("desde arriba. El cuadrado es la base del brazo", fontsize=10)
    cuadros[1].set_ylim(200, 300)
    cuadros[1].set_title("altura de la mano (mm)", fontsize=10)
    cuadros[1].set_xlabel("segundos")
    plt.show()''', [
    '''    return desde + parte * (hasta - desde)'''],
    "`desde + parte * (hasta - desde)`.",
    "Salen y llegan al mismo sitio, y en medio se separan más de 15 centímetros. La base solo sabe girar, así que cada motor a lo suyo da un **arco**. Para cruzar una mesa vacía, da igual, y además es lo más cómodo para el brazo. Para echar pegamento por una junta, no vale. (Y no gana altura por gusto: sube 6 milímetros porque sí. Nadie se lo ha pedido.)",
    titulo="Por el medio"), md('''
## 3. Lo deprisa que va

La mano va igual de suave en los dos casos. ¿Y los motores? Cada uno tiene un **tope**: en el UR5e, 180 grados por segundo. Si le pides más, el brazo se para y salta la alarma. O peor: lo intenta.
'''), *turno('''
`rapidez` es una tabla: una fila por instante, y una columna por motor. ¿Cuánto llega a correr el que **más** corre? El mayor de toda la tabla: `rapidez.max()`.
''', '''def lo_mas_deprisa(rapidez):
    return ...

prueba = np.array([[10.0, 20.0, 5.0], [30.0, 90.0, 0.0]])
comprueba(limpio(respuesta_de(lo_mas_deprisa, prueba)) if hecho(lo_mas_deprisa, prueba) else Ellipsis, 90.0)
listo_2 = listo_1 and hecho(lo_mas_deprisa, prueba)
if listo_2:
    print("Un metro en línea recta, en 3 segundos. Cada vez, pasando más cerca de la base:")
    fig, cuadros = plt.subplots(1, 4, figsize=(14, 3), sharey=True)
    for cuadro, lejos in zip(cuadros, [600, 500, 400, 350]):
        desde, hasta = np.array([lejos, -500, 300, 0]), np.array([lejos, 500, 300, 0])
        camino, rapidez, aparta, toca = recto(posturas_para(desde)[0], desde, hasta)
        for motor, nombre in enumerate(MOTORES_BRAZO[:5]):
            cuadro.plot(np.arange(len(rapidez)) * CADA, rapidez[:, motor], linewidth=2, label=nombre)
        cuadro.axhline(TOPE, color="black", linestyle=":")
        cuadro.set_title(f"a {lejos} mm de la base", fontsize=10)
        cuadro.set_xlabel("segundos")
        cuadro.set_ylim(0, 450)
        print(f"   a {lejos} mm: el que más corre llega a {round(lo_mas_deprisa(rapidez))} grados por segundo")
    cuadros[0].set_ylabel("grados por segundo")
    cuadros[0].legend(fontsize=7)
    plt.show()''', [
    '''    return rapidez.max()'''],
    "`rapidez.max()`.",
    """El **mismo** metro, en los mismos 3 segundos, y con la mano igual de tranquila. Solo hemos acercado la línea a la base. El motor que más corre pasa de 92 a 339 grados por segundo, casi el doble de lo que puede.

Mira cuándo: a mitad de camino, justo al pasar por delante de la base. Ahí la mano pasa de largo tan cerca que la base tiene que dar media vuelta de golpe para seguirla. La línea azul de la base no se ve porque está **debajo** de la morada: si la base gira de golpe y la palma tiene que seguir mirando al frente, la muñeca 2 deshace ese giro, igual de deprisa.""",
    titulo="El que más corre"), md('''
## 4. Dos remedios, y lo que cuestan

El primero es el de C3.7: el **freno**. Le cobramos por los giros grandes. Prefiere apartarse un poco de la línea antes que dar un latigazo.

El segundo es más tonto: ir **más despacio**.
'''), *turno('''
La cuenta con freno: `np.linalg.solve(tabla.T @ tabla + freno * np.eye(6), tabla.T @ falta)`. Es la de C3.7, con seis motores.
''', '''def con_freno(tabla, falta, freno):
    return ...

prueba = np.diag([1.0, 2.0, 1.0, 1.0, 1.0, 1.0]), np.array([2.0, 5.0, 0.0, 0.0, 0.0, 4.0]), 1.0
comprueba(numeros(respuesta_de(con_freno, *prueba) + 0.0) if hecho(con_freno, *prueba) else Ellipsis, [1.0, 2.0, 0.0, 0.0, 0.0, 2.0])
listo_3 = listo_2 and hecho(con_freno, *prueba)
if listo_3:
    desde, hasta = np.array([350, -500, 300, 0]), np.array([350, 500, 300, 0])
    sale = posturas_para(desde)[0]
    print("                         el que más corre     se aparta de la línea")
    for nombre, segundos, freno in [("3 segundos, sin freno", 3, 0), ("freno 0,3", 3, 0.3), ("freno 1", 3, 1), ("freno 3", 3, 3), ("freno 10", 3, 10), ("6 segundos, sin freno", 6, 0), ("9 segundos, sin freno", 9, 0)]:
        camino, rapidez, aparta, toca = recto(sale, desde, hasta, segundos, freno)
        print(f"{nombre:<24} {round(lo_mas_deprisa(rapidez)):>5} grados/s {con_coma(aparta.max()):>16} mm")''', [
    '''    return np.linalg.solve(tabla.T @ tabla + freno * np.eye(6), tabla.T @ falta)'''],
    "`np.linalg.solve(tabla.T @ tabla + freno * np.eye(6), tabla.T @ falta)`.",
    """El freno hace lo que promete: corre menos. Pero ni con freno 10 baja del tope, y para entonces la mano se ha ido **77 milímetros** de la línea. Aquí es mal negocio.

Ir en 6 segundos en vez de 3 lo arregla del todo: la mitad de deprisa, y además se aparta menos. En una fábrica, 3 segundos por pieza son mucho dinero. Pero un brazo parado por una alarma sale más caro.

¿Entonces el freno no sirve? Sí: como **cinturón de seguridad**. Si algún día alguien pide una barbaridad, el brazo se aparta en vez de dar un latigazo. Lo que no hay que hacer es contar con él para ir derecho.""",
    titulo="El freno, con seis motores"), md('''
## 5. Siempre con un plan B

Un buen conductor no espera a llegar al atasco. Antes de moverse, la mano va a **ensayar** el viaje en su cabeza: el mismo cálculo, sin encender un motor. Si sale limpio, va derecha. Si no, por los motores. Y si por los motores tampoco (porque el arco roza la mesa), pasa primero por una postura recogida, en alto.
'''), *turno('''
Un viaje sale **limpio** si ningún motor pasa del tope, no se aparta 2 milímetros, y no toca nada: `deprisa <= TOPE and aparta < 2 and not toca`.
''', '''def sale_limpio(deprisa, aparta, toca):
    return ...

pruebas = [(100, 0.5, False), (300, 0.5, False), (100, 9.0, False), (100, 0.5, True)]
comprueba([bool(sale_limpio(*p)) for p in pruebas] if hecho(sale_limpio, *pruebas[0]) else Ellipsis, [True, False, False, False])
listo_4 = listo_3 and hecho(sale_limpio, *pruebas[0])

def ensayar(postura, desde, hasta):
    """¿Saldría limpio, en línea recta? Devuelve el camino, o nada."""
    camino, rapidez, aparta, toca = recto(postura, desde, hasta, cortar=True)
    return camino if sale_limpio(lo_mas_deprisa(rapidez), aparta.max(), toca) else None

def roza(camino):
    """¿Choca en algún momento?"""
    for postura in camino:
        colocar(postura)
        if choca():
            return True
    return False

def planear(postura, desde, hasta):
    """Derecha si se puede. Si no, por los motores. Si no, pasando por arriba. Devuelve cómo va, y el camino."""
    camino = ensayar(postura, desde, hasta)
    if camino is not None:
        return "derecha", camino
    finales = sorted(posturas_para(hasta), key=lambda final: np.abs(vuelta_corta(final - postura)).max())
    for final in finales:
        camino = por_los_motores(postura, final)
        if not roza(camino):
            return "por los motores", camino
    for final in finales:
        for recogida in [REPOSO, SALIDAS[1]]:                # recogido, con el codo a un lado o al otro
            sube = por_los_motores(postura, np.append(postura[0], recogida[1:]))
            camino = np.concatenate([sube, por_los_motores(sube[-1], final)])
            if not roza(camino):
                return "por arriba", camino
    return "no sé ir", None

def al_azar(azar):
    """Un lugar cualquiera, ni pegado a la base ni demasiado lejos."""
    while True:
        lugar = azar.uniform([-300, -1000, 85, -180], [1150, 1000, 400, 180])
        if 250 < np.linalg.norm(lugar[:2]) < 1000:
            return lugar

def viaje_al_azar(azar):
    """Una postura de salida, su lugar, y un lugar de llegada al que se puede llegar."""
    while True:
        desde, hasta = al_azar(azar), al_azar(azar)
        salidas = posturas_para(desde, SALIDAS[[azar.integers(6)]])
        if salidas and posturas_para(hasta):
            return salidas[0], desde, hasta

if listo_4:
    azar, cuenta = np.random.default_rng(82), {}
    for n in range(60):
        como, camino = planear(*viaje_al_azar(azar))
        cuenta[como] = cuenta.get(como, 0) + 1
    print("60 viajes al azar:", ", ".join(f"{cuantos} {como}" for como, cuantos in cuenta.items()))''', [
    '''    return deprisa <= TOPE and aparta < 2 and not toca'''],
    "`deprisa <= TOPE and aparta < 2 and not toca`.",
    "Sorpresa: de cada 60 viajes, solo 24 se pueden hacer derechos. En los demás, la línea recta pasa por donde está el propio brazo, o por un sitio al que no llega. Tú tampoco puedes pasar la mano en línea recta de la oreja derecha a la izquierda: tienes la cabeza en medio. Pero con el plan B, y el plan C, no se queda sin hacer **ninguno**.",
    titulo="Limpio o no"), md('''
**Buen sitio para parar.**
'''), md('''
## 6. Presentir

Tú no ensayas en la cabeza cada movimiento. Ves una taza detrás del ordenador y, sin pensarlo, vas por el otro lado. Tienes un **presentimiento**, y te sale de haberte dado muchos golpes.

Vamos a dárselo. La mano se inventa 4.000 viajes, los ensaya, y apunta si salían limpios. Una red aprende a contestar **sin ensayar**. Le entran la postura de salida, el lugar de salida y el de llegada.

Con un truco. La base gira: para el brazo, la mesa es **redonda**. Ir de aquí allí es lo mismo que hacerlo un cuarto de vuelta más allá. Si le contamos los sitios tal cual, tiene que aprender cada cosa muchas veces, una por cada dirección. Así que se lo contamos todo **visto desde donde está la mano**: «delante», «a la izquierda». Lo probamos de las dos maneras, con los mismos 4.000 viajes y un examen más largo que el de aquí abajo: tal cual fallaba 10 de cada 100, y así, 7.
'''), code('''if listo_4:
    def en_numeros(postura, desde, hasta):
        """21 números: los motores y las palmas, en seno y coseno, y los sitios, en trozos de 60 cm. Todo visto desde donde está la mano."""
        mano = np.degrees(np.arctan2(desde[1], desde[0]))                                       # hacia dónde está la mano, desde la base
        giros = np.radians([postura[0] - mano, *postura[1:], desde[3] - mano, hasta[3] - mano])
        lejos, hacia = np.linalg.norm(hasta[:2]), np.radians(np.degrees(np.arctan2(hasta[1], hasta[0])) - mano)
        sitios = np.array([np.linalg.norm(desde[:2]), desde[2], lejos * np.cos(hacia), lejos * np.sin(hacia), hasta[2]]) / 600
        return np.concatenate([np.sin(giros), np.cos(giros), sitios]).astype(np.float32)

    def balbucear(cuantos, semilla):
        """Viajes al azar, ensayados. Si uno sale limpio, el siguiente empieza donde acaba. Si se atasca, empieza en otro sitio."""
        azar, entran, salen, seguidos = np.random.default_rng(semilla), [], [], 99
        while len(salen) < cuantos:
            while seguidos > 5 or azar.random() < 0.15:
                desde = al_azar(azar)
                posturas = posturas_para(desde, SALIDAS[[azar.integers(6)]])
                if posturas:
                    postura, seguidos = posturas[0], 0
                    break
            hasta = al_azar(azar)
            camino = ensayar(postura, desde, hasta)
            entran.append(en_numeros(postura, desde, hasta))
            salen.append(camino is not None)
            seguidos = seguidos + 1
            if camino is not None:
                postura, desde, seguidos = vuelta_corta(camino[-1]), hasta, 0
        return np.array(entran), np.array(salen)

    empieza = time.time()
    entran, salen = balbucear(4000, 0)
    print(f"4.000 viajes ensayados en {round(time.time() - empieza)} segundos. Limpios, {round(100 * salen.mean())} de cada 100")

    torch.manual_seed(0)
    red = nn.Sequential(nn.Linear(21, 128), nn.ReLU(), nn.Linear(128, 128), nn.ReLU(), nn.Linear(128, 1), nn.Sigmoid())
    ajusta, x, y = torch.optim.AdamW(red.parameters(), lr=2e-3, weight_decay=1e-2), torch.tensor(entran), torch.tensor(salen, dtype=torch.float32)[:, None]
    for vuelta in range(30):
        if vuelta == 22:
            ajusta.param_groups[0]["lr"] = 3e-4
        for unos in torch.randperm(len(x)).split(64):
            error = nn.functional.binary_cross_entropy(red(x[unos]), y[unos])
            ajusta.zero_grad()
            error.backward()
            ajusta.step()

    def presiente(entran):
        """De 0 a 1: lo limpio que cree que va a salir cada viaje."""
        with torch.no_grad():
            return red(torch.tensor(np.atleast_2d(entran))).numpy()[:, 0]

    nuevos, verdad = balbucear(600, 1)
    cree = presiente(nuevos)
    print(f"En 600 viajes nuevos acierta {round(100 * np.mean((cree > 0.5) == verdad))} de cada 100. Quien dijera siempre «no», {round(100 * np.mean(~verdad))}")
    seguros = np.argsort(-cree)[:60]
    print(f"De los 60 que ve más claros, salen limpios {verdad[seguros].sum()}")'''), md('''
Acierta 91 de cada 100, cuando decir siempre «no» daría 76. Y mira la última línea, que es la que importa: cuando está **segura**, casi siempre tiene razón (54 de 60).

Casi. Un presentimiento no es una prueba. Si te fías de él para mover 20 kilos, seis de cada sesenta veces te llevas un disgusto. Por eso no vamos a preguntarle «¿voy?», sino «¿**por dónde empiezo** a probar?».
'''), md('''
## 7. Lo que ve la mano: por qué lado voy

Seis fichas en la mesa, y nadie le dice dónde. La mano mira alrededor, las encuentra, y tiene que ir a cada una. ¿Por qué lado? Hay doce. Sin presentimiento, tendría que ensayarlos uno a uno hasta dar con uno limpio.
'''), *turno('''
Ordena los doce lados, del que ve más claro al que menos: `np.argsort(-creencias)`. (`argsort` ordena de menor a mayor; el signo menos le da la vuelta.)
''', '''def en_que_orden(creencias):
    return ...

prueba = np.array([0.2, 0.9, 0.1, 0.5])
comprueba([int(n) for n in respuesta_de(en_que_orden, prueba)] if hecho(en_que_orden, prueba) else Ellipsis, [1, 3, 0, 2])
listo = listo_4 and hecho(en_que_orden, prueba)
LADOS = np.arange(-180, 180, 30)

def ir_a_la_ficha(postura, desde, sitio, orden):
    """Ensaya los lados en ese orden hasta que uno sale limpio. Devuelve cuántos ha ensayado, el lugar y el camino."""
    for cuantos, lado in enumerate(LADOS[orden], start=1):
        hasta = np.array([*sitio, 85, lado], float)
        camino = ensayar(postura, desde, hasta)
        if camino is not None:
            return cuantos, hasta, camino
    return len(LADOS), None, None

def lo_que_siente(postura, desde, sitio):
    return presiente(np.array([en_numeros(postura, desde, np.array([*sitio, 85, lado])) for lado in LADOS]))

if listo:
    de_verdad, desde, azar = repartir_fichas(7), np.array([400, -300, 300, 0]), np.random.default_rng(7)
    sale, mapa, vistas = posturas_para(desde)[0], mirar_alrededor(), []
    for nombre, sitio in mapa.items():
        creencias = lo_que_siente(sale, desde, sitio)
        ensayos, hasta, camino = ir_a_la_ficha(sale, desde, sitio, en_que_orden(creencias))
        a_ciegas = np.mean([ir_a_la_ficha(sale, desde, sitio, azar.permutation(12))[0] for vez in range(5)])
        if camino is None:
            print(f"   ficha {nombre:<9} no hay ningún lado limpio. Lo más que siente es {con_coma(creencias.max(), 2)}")
            continue
        mover(camino, vistas)
        falla = np.linalg.norm(la_mano()[0][:2] - de_verdad[list(FICHAS).index(nombre)])
        print(f"   ficha {nombre:<9} va por el lado {round(hasta[3]):>4}. Ensayos: {ensayos} (al azar, {con_coma(a_ciegas)}). Acaba a {con_coma(np.linalg.norm(lo_que_falta(*meta(*hasta))[:3]), 2)} mm de donde quería, y a {con_coma(falla)} de la ficha")
    mediapy.show_video(vistas, fps=12, width=420)''', [
    '''    return np.argsort(-creencias)'''],
    "`np.argsort(-creencias)`.",
    """A la primera, en las cuatro. A ciegas habría ensayado entre 2 y 5 lados cada vez. Y en las otras dos dice que ni lo intente, con un cero redondo. Tiene razón: ha probado los doce lados y ninguno sale limpio. A esas dos se va por los motores.

Fíjate también en las dos distancias del final. El **brazo** acaba a menos de una décima de milímetro de donde quería. Pero de la **ficha** se queda a 2, y a casi 5 en la roja. El brazo no tiene la culpa: ha ido clavado a un sitio que el **ojo** le había dicho un poco mal. En un robot de verdad pasa igual muchas veces. Se culpa al brazo, y el fallo está en la cámara.""",
    titulo="Del más claro al menos"), md('''
## 8. La mente del robot

¿Qué ha entendido? Ponemos la mano en un sitio y le preguntamos por **toda la mesa**: «¿y si fueras derecha hasta aquí? ¿Y hasta aquí?». A la izquierda, lo que siente. A la derecha, lo que pasa de verdad, ensayando.
'''), code('''if listo:
    desde = np.array([500, -400, 300, 0])
    sale = posturas_para(desde)[0]
    anchos, largos = np.linspace(-300, 900, 25), np.linspace(-800, 800, 33)
    siente = np.array([presiente(np.array([en_numeros(sale, desde, np.array([ancho, largo, 300, 0])) for ancho in anchos])) for largo in largos])
    pasa = np.array([[ensayar(sale, desde, np.array([ancho, largo, 300, 0])) is not None for ancho in anchos] for largo in largos])
    fig, cuadros = plt.subplots(1, 2, figsize=(10, 5.6))
    for cuadro, mapa_8, titulo in zip(cuadros, [siente, pasa], ["lo que siente", "lo que pasa"]):
        cuadro.imshow(mapa_8, origin="lower", extent=[-325, 925, -825, 825], cmap="RdYlGn", vmin=0, vmax=1)
        cuadro.plot(0, 0, "s", color=GRIS, markersize=14)
        cuadro.plot(desde[0], desde[1], "o", color=AZUL, markersize=12)
        cuadro.set_title(titulo, fontsize=11)
        cuadro.grid(False)
    plt.show()
    print(f"Coinciden en {round(100 * np.mean((siente > 0.5) == pasa))} de cada 100 sitios. El punto azul es la salida; el cuadrado, la base")'''), md('''
Hay una **sombra**. A la derecha se ve muy bien: todo lo que queda detrás de la base, visto desde el punto azul, está en rojo. Es como si la base fuera una farola, y la mano, la luz. Nadie le ha dicho a la red dónde está la base, ni que estorba. Lo ha sacado de viajes que salían mal.

Pero lo ha sacado **a su manera**. Ha dibujado una línea inclinada y suave, sin el bocado redondo que hay alrededor de la base. Y a la derecha, arriba, es más miedosa de la cuenta. Coinciden en 84 de cada 100 sitios. Una red pequeña con 4.000 ejemplos hace dibujos con pincel gordo.

¿Y si fuera más despacio? Lo hemos probado con el doble de tiempo, y la sombra sigue **igual**. Ir despacio quita los latigazos, pero no abre un camino donde no lo hay. Para llegar al otro lado hay que **rodear**.

¿Qué **no** sabe? Nada de lo que haya en la mesa. Si pones una caja en medio, seguirá diciendo que por ahí se va muy bien. Eso es P8.3.
'''), md('''
## 9. Dónde está el aprendizaje

Ir derecho es **cuenta**. Ensayar, también. Lo aprendido es el presentimiento: cuándo merece la pena ensayar, y por dónde empezar. No sustituye al ensayo. Lo **ordena**. En robótica se hace mucho así: la red propone, y una cuenta de fiar comprueba antes de mover 20 kilos.

**Con una persona.** Prueba a seguir con la nariz un tren que pasa. Si está lejos, el cuello gira despacio. Si pasa a un metro, el cuello pega un latigazo justo cuando lo tienes delante. Es lo que le pasa al motor de la base.

**Dónde falla la comparación.** Tú, antes de hacerte daño, giras los hombros, das un paso, o dejas de mirar. Tienes motores de sobra. El UR5e tiene los seis justos.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Por los motores o derecha | Son las dos órdenes de cualquier robot de fábrica: `MoveJ` y `MoveL` |
| Ensayar antes de moverse | En 8.3, con obstáculos por medio |
| Una red que propone y una cuenta que comprueba | En 8.6, y en casi toda la etapa 10 |
'''), md('''
## 10. Hito 8.2

**Cien viajes sin un latigazo.** Dos partes:

- Cien viajes nuevos, de un lugar cualquiera a otro, **con motores y física**. En todos acaba a menos de 2 milímetros, sin que ningún motor pase del tope y sin tocar nada.
- Cuarenta sitios de la mesa. Yendo por el lado que más claro ve, a la primera le sale limpio al menos 20 veces **más** que yendo por un lado al azar (de cada 100).
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 7")
    fallos = 1
else:
    azar, cuenta, peor, corre, mal = np.random.default_rng(8200), {}, 0, 0, 0
    for n in range(100):
        sale, desde, hasta = viaje_al_azar(azar)
        como, camino = planear(sale, desde, hasta)
        cuenta[como] = cuenta.get(como, 0) + 1
        if camino is None:
            mal = mal + 1
            continue
        deprisa, toca = mover(camino)
        error = np.linalg.norm(lo_que_falta(*meta(*hasta))[:3])
        peor, corre = max(peor, error), max(corre, deprisa)
        mal = mal + (error > 2 or deprisa > TOPE or toca)
    print("100 viajes:", ", ".join(f"{cuantos} {como}" for como, cuantos in cuenta.items()))
    print(f"El peor acaba a {con_coma(peor, 2)} mm (tienen que ser menos de 2). El motor que más corre, a {round(corre)} grados por segundo (tope, {TOPE})")
    print(f"Viajes mal: {mal}", "" if mal == 0 else "  ← mal")
    a_la_primera, por_suerte = [], []
    for n in range(40):
        sale, desde, hasta = viaje_al_azar(azar)
        orden = en_que_orden(lo_que_siente(sale, desde, hasta[:2]))
        a_la_primera.append(ensayar(sale, desde, np.array([*hasta[:2], 85, LADOS[orden[0]]])) is not None)
        por_suerte.append(np.mean([ensayar(sale, desde, np.array([*hasta[:2], 85, lado])) is not None for lado in LADOS]))
    primera, suerte = round(100 * np.mean(a_la_primera)), round(100 * np.mean(por_suerte))
    mejora = primera - suerte >= 20
    print(f"A la primera le sale limpio {primera} de cada 100. Por un lado al azar, {suerte}. Mejora {primera - suerte} (hacen falta 20)", "" if mejora else "  ← mal")
    fallos = int(mal > 0) + (not mejora)

if fallos == 0:
    print("HITO 8.2 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `[camino[-1]] * 25` | La última postura, repetida: el brazo espera un segundo a pararse del todo |
| `sorted(finales, key=…)` | Ordena una lista por lo que diga esa cuenta |
| `SALIDAS[[azar.integers(6)]]` | Una de las seis salidas, al azar, pero dentro de una lista |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `posturas_para(lugar)` | Las posturas que ponen la mano ahí sin chocar |
| `vuelta_corta(grados)` | El mismo giro, entre -180 y 180 |
| `mover(camino)` | Da las órdenes a los motores, una cada 0,04 segundos, y simula la física |
| `mirar_alrededor()` | Las fichas que encuentra su ojo |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Los dos caminos del apartado 2 salen iguales | En `a_medio_camino` tiene que haber una resta y una suma |
| Con freno corre lo mismo que sin él | El freno va dentro del primer paréntesis, sumado en la diagonal |
| Casi ningún viaje sale limpio | Repasa `sale_limpio`: `not toca`, con el `not` |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Singularidad | Un sitio donde la mano no puede moverse en alguna dirección, o solo con giros enormes |
| `MoveJ` | Orden de ir por los motores (*joint*, articulación) |
| `MoveL` | Orden de ir en línea recta |
| Trayectoria | El camino, y además cuándo se pasa por cada punto |

**Sigue en C8.2**, el cuaderno de ciencia: dónde están los sitios malos, y por qué a veces interesan.
''')]
