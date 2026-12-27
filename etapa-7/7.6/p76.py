"""El cuaderno P7.6: encontrar una pieza en L y saber cómo está girada. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun7 import MESAS, MUNECA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
from torch import nn

# --- Una pieza en la mesa, y un ojo que también ve a qué distancia está cada cosa ---
def con_vasos(plano, pieza):
    """Hoy no hay vasos: hay una escuadra en forma de L, o un taco cuadrado."""
    cuerpo, naranja = plano.worldbody.add_body(name="pieza", pos=[0.6, 0, 0.015]), [0.85, 0.55, 0.2, 1]
    cuerpo.add_freejoint(name="pieza")
    if pieza == "L":
        cuerpo.add_geom(type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.040, 0.012, 0.015], rgba=naranja)
        cuerpo.add_geom(type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.012, 0.020, 0.015], pos=[0.028, 0.032, 0], rgba=naranja)
    else:
        cuerpo.add_geom(type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.025, 0.025, 0.015], rgba=naranja)

def poner_pieza(pieza):
    """Monta el taller con esa pieza."""
    global modelo, datos, DONDE_PIEZA, OJO_ID, FOCO, HONDURA
    plano = mano_con_muneca()
    con_vasos(plano, pieza)
    modelo = plano.compile()
    afinar_todo(modelo)
    datos = mujoco.MjData(modelo)
    modelo.mat("black").rgba = [0.45, 0.50, 0.58, 1]
    revelar(modelo)
    DONDE_PIEZA, OJO_ID = modelo.joint("pieza").qposadr[0], modelo.camera("ojo").id
    FOCO, HONDURA = 90 / np.tan(np.radians(modelo.cam_fovy[OJO_ID] / 2)), mujoco.Renderer(modelo, 180, 240)
    HONDURA.enable_depth_rendering()

A_METROS = np.array([0.001] * 3 + [np.pi / 180] * 3)

def colocar(muneca, x, y, grados):
    """La mano, en esa postura (milímetros y grados), y la pieza, en ese sitio de la mesa y girada así."""
    medio = np.radians(grados) / 2
    datos.qpos[:] = 0
    datos.qpos[:6], datos.qpos[6:22] = np.asarray(muneca, float) * A_METROS, np.radians(ABIERTA)
    datos.qpos[DONDE_PIEZA:DONDE_PIEZA + 7] = [x / 1000, y / 1000, 0.015, np.cos(medio), 0, 0, np.sin(medio)]
    mujoco.mj_forward(modelo, datos)

columna, fila = np.meshgrid(np.arange(240) + 0.5, np.arange(180) + 0.5)

def foto_honda(azar):
    """Lo que ve un ojo de profundidad: por cada píxel, a cuántos milímetros está. Falla un milímetro, más o menos. Y la dirección de cada píxel."""
    HONDURA.update_scene(datos, "ojo")
    hondo = 1000 * HONDURA.render() + azar.normal(0, 1, (180, 240))
    rayos = np.stack([(columna - 120) / FOCO, -(fila - 90) / FOCO, -np.ones((180, 240))], axis=2)
    return hondo.reshape(-1), rayos.reshape(-1, 3)

def el_ojo():
    """Dónde está el ojo en la mesa, en milímetros, y cómo está girado. Lo sabe por la muñeca y por lo que calibró en P7.5."""
    return 1000 * datos.cam_xpos[OJO_ID], datos.cam_xmat[OJO_ID].reshape(3, 3)

def desde_atras(azar):
    """Una postura para mirar: apartada, para que la palma no tape la mesa."""
    return [-230 + azar.uniform(-25, 25), azar.uniform(-30, 30), azar.uniform(130, 190), azar.uniform(-15, 15), 0, 0]

def desde_arriba(puntos):
    """Un mapa de alturas de 32 x 32 casillas de 4 mm, visto desde arriba y centrado en la mancha. Devuelve el mapa y dónde está su centro."""
    centro, mapa = puntos[:, :2].mean(axis=0), np.zeros((32, 32), np.float32)
    casillas = np.floor((puntos[:, :2] - centro) / 4 + 16).astype(int)
    dentro = (casillas >= 0).all(axis=1) & (casillas < 32).all(axis=1)
    np.maximum.at(mapa, (casillas[dentro, 1], casillas[dentro, 0]), puntos[dentro, 2] / 30)
    return mapa, centro

poner_pieza("L")
print("Taller listo.")
'''

P = [md(r'''
# P7.6 · Dónde está y cómo está girada

**Etapa 7, coge y deja. Cuaderno de práctica.** Va después de C7.5.

## Qué vas a hacer hoy

Un cilindro es fácil: se mire por donde se mire, es igual. Una **escuadra** en forma de L, no. Para cogerla hay que saber dónde está **y cómo está girada**. Es lo que hacen a diario los robots que vacían cajas de piezas.

Para aprenderlo, una red necesita cientos de fotos con la respuesta apuntada al lado. ¿Quién las apunta? En muchas empresas, personas, una a una. Tu mano no necesita a nadie. **Coge la pieza, la deja en la mesa, se aparta y mira.** Sabe la respuesta, porque la ha dejado ella.

1. Verás con un ojo nuevo, que además de colores ve **distancias**.
2. Separarás la pieza de la mesa.
3. La mano se fabricará sus propias lecciones, y aprenderá de ellas.
4. Y verás cómo una red puede decir **«no lo sé»**.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Cómo pasabas un punto de la palma al ojo?", "`(puntos - sitio) @ giro` (P7.5)."),
    ("Con un píxel solo, ¿sabes dónde está la cosa?", "No: sabes en qué dirección. Falta la distancia (P7.5)."),
    ("¿Por qué el giro se dice con el seno y el coseno, y no en grados?", "Porque 359 y 1 están al lado, y como números están lejísimos (P6.6)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + OJO + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + MUNECA + MESAS + EXTRA, True), md(r'''
## 2. Un ojo que ve distancias

Hay cámaras que, en cada píxel, además del color apuntan **a cuántos milímetros** está lo que se ve. Se llaman de profundidad, y casi todos los robots que cogen piezas llevan una.

Con eso, un píxel ya no es una dirección. Es un **punto**: sales del ojo en esa dirección y andas justo lo que dice. En P7.5 pasabas de la mesa al ojo. Ahora, al revés.
'''), *turno('''
`vistos` son los puntos vistos desde el ojo, uno por fila. Gíralos y súmales el sitio del ojo: `sitio + vistos @ giro.T`.
''', '''def a_la_mesa(vistos, sitio, giro):
    return ...

prueba = np.array([[0.0, -1.0, 0.0]]), np.array([5.0, 0.0, 0.0]), np.array([[0.0, -1, 0], [1, 0, 0], [0, 0, 1]])
comprueba(numeros(respuesta_de(a_la_mesa, *prueba) + 0.0) if hecho(a_la_mesa, *prueba) else Ellipsis, [[6.0, 0.0, 0.0]])
listo_1 = hecho(a_la_mesa, *prueba)
if listo_1:
    colocar([-230, 0, 160, 0, 0, 0], 10, 20, 35)
    fotografo.update_scene(datos, "ojo")
    foto = fotografo.render().copy()
    hondo, rayos = foto_honda(np.random.default_rng(0))
    puntos = a_la_mesa(rayos * hondo[:, None], *el_ojo())
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 4))
    cuadros[0].imshow(foto)
    cuadros[0].set_title("colores", fontsize=10)
    cuadros[1].imshow(np.clip(hondo.reshape(180, 240), 0, 700), cmap="viridis_r")
    cuadros[1].set_title("distancias: cuanto más claro, más cerca", fontsize=10)
    for cuadro in cuadros:
        cuadro.axis("off")
    plt.show()
    print(f"Una foto, {len(puntos)} puntos con su sitio en la mesa")''', [
    '''    return sitio + vistos @ giro.T'''],
    "`sitio + vistos @ giro.T`.",
    "A la izquierda, lo de siempre. A la derecha, cada píxel es una distancia, y la pieza apenas se distingue: está casi tan lejos como la mesa que tiene al lado. Parece peor foto. Pero ahora, con tu cuenta, cada uno de esos 43.200 píxeles es un **punto con su sitio en la mesa**, en milímetros. Y eso no lo da ningún color.",
    titulo="Del ojo a la mesa"), md('''
## 3. Quitar la mesa

¿Qué puntos son de la pieza? Por el color sería delicado: cambia con la luz, y mañana la pieza es azul. Pero la mesa es **plana**, y está a altura cero. Todo lo que asoma por encima, y no es la mano, es pieza.
'''), *turno('''
`altura` es la tercera columna de los puntos. Quédate con lo que está a más de 5 mm y a menos de 45: `(altura > 5) & (altura < 45)`. Por encima de 45 ya es la mano.
''', '''def asoma(altura):
    return ...

prueba = np.array([0.0, 20.0, 80.0])
comprueba([bool(n) for n in asoma(prueba)] if hecho(asoma, prueba) and np.ndim(respuesta_de(asoma, prueba)) == 1 else Ellipsis, [False, True, False])
listo_2 = listo_1 and hecho(asoma, prueba)

def la_pieza(puntos):
    """Los puntos de la pieza: lo que asoma, en la zona de trabajo."""
    return puntos[asoma(puntos[:, 2]) & (np.abs(puntos[:, :2]) < 150).all(axis=1)]

def dibuja_pieza(cuadro, x, y, grados, color, nombre=None):
    """El contorno de la L, vista desde arriba."""
    borde = np.array([[-40, -12], [40, -12], [40, 52], [16, 52], [16, 12], [-40, 12], [-40, -12]], float)
    c, s = np.cos(np.radians(grados)), np.sin(np.radians(grados))
    cuadro.plot(*(borde @ np.array([[c, s], [-s, c]]) + [x, y]).T, color=color, label=nombre)

if listo_2:
    suyos = la_pieza(puntos)
    mapa, centro = desde_arriba(suyos)
    fig, cuadros = plt.subplots(1, 2, figsize=(10, 4))
    cuadros[0].plot(suyos[:, 0], suyos[:, 1], ".", color=AZUL, markersize=3)
    cuadros[0].plot(*centro, "+", color=ROJO, markersize=14, label="el centro de lo que ve")
    cuadros[0].plot(10, 20, "o", color=VERDE, label="por donde la cogía la mano")
    dibuja_pieza(cuadros[0], 10, 20, 35, GRIS, "la pieza de verdad")
    cuadros[0].set_aspect("equal")
    cuadros[0].legend(fontsize=8)
    cuadros[1].imshow(mapa, origin="lower", cmap="viridis")
    cuadros[1].set_title("lo que verá la red: 32 x 32 casillas", fontsize=10)
    cuadros[1].grid(False)
    plt.show()
    print(f"De {len(puntos)} puntos, {len(suyos)} son de la pieza")''', [
    '''    return (altura > 5) & (altura < 45)'''],
    "`(altura > 5) & (altura < 45)`.",
    "De 43.200 puntos te quedas con unos 350, y todos son de la pieza, sin mirar ni un color. Fíjate en la cruz roja. El centro de la mancha **no** es el sitio por donde la cogía la mano. En una L, el centro cae en el hueco, casi fuera de la pieza. Además, los puntos se amontonan en el lado que mira al ojo. Si la mano fuera a la cruz, cerraría los dedos en el aire.",
    titulo="Lo que asoma"), md(r'''
## 4. Lecciones gratis

La mano deja la pieza 900 veces, cada vez en un sitio y con un giro. Se aparta, mira y apunta. ¿Qué apunta? Dos cosas:

- Cuánto hay del centro de la mancha al sitio por donde la tenía cogida: dos números.
- El giro, con su seno y su coseno: otros dos.

Dejarla no le sale perfecto: en P7.3 fallaba un milímetro. Así que sus apuntes tampoco son perfectos. (Dejar 900 piezas en el simulador nos llevaría más de una hora. Para no esperar, las ponemos nosotros donde ella las habría dejado, y a sus apuntes les sumamos ese milímetro y un grado de error.)
'''), *turno('''
Del giro, en grados, a dos números: el seno y el coseno. `np.array([np.sin(np.radians(grados)), np.cos(np.radians(grados))])`.
''', '''def en_flecha(grados):
    return ...

comprueba(numeros(respuesta_de(en_flecha, 90.0)) if hecho(en_flecha, 90.0) else Ellipsis, [1.0, 0.0])
listo_3 = listo_2 and hecho(en_flecha, 90.0)

def dejar_y_mirar(cuantas, semilla):
    """Deja la pieza, se aparta y mira. Devuelve los mapas, sus centros, la verdad y lo que ha apuntado la mano (x, y, grados)."""
    azar, mapas, centros, verdad = np.random.default_rng(semilla), [], [], []
    while len(mapas) < cuantas:
        x, y, grados = azar.uniform(-60, 60), azar.uniform(-60, 60), azar.uniform(-180, 180)
        colocar(desde_atras(azar), x, y, grados)
        hondo, rayos = foto_honda(azar)
        suyos = la_pieza(a_la_mesa(rayos * hondo[:, None], *el_ojo()))
        if len(suyos) > 60:                                  # si casi no la ve, prueba otra vez
            mapa, centro = desde_arriba(suyos)
            mapas.append(mapa)
            centros.append(centro)
            verdad.append([x, y, grados])
    verdad = np.array(verdad)
    return np.array(mapas), np.array(centros), verdad, verdad + azar.normal(0, 1, verdad.shape)

def aprender(mapas, centros, apuntes, vueltas=30):
    """Una red convolucional pequeña (P3.8). Entra el mapa y salen cuatro números."""
    torch.manual_seed(0)
    red = nn.Sequential(nn.Conv2d(1, 16, 3, 2, 1), nn.ReLU(), nn.Conv2d(16, 32, 3, 2, 1), nn.ReLU(), nn.Flatten(), nn.Linear(32 * 8 * 8, 64), nn.ReLU(), nn.Linear(64, 4))
    ajusta, entran = torch.optim.Adam(red.parameters(), lr=1e-3), torch.tensor(mapas)[:, None]
    deben = torch.tensor(np.column_stack([(apuntes[:, :2] - centros) / 20, np.array([en_flecha(g) for g in apuntes[:, 2]])]), dtype=torch.float32)
    for vuelta in range(vueltas):
        if vuelta == round(0.7 * vueltas):
            ajusta.param_groups[0]["lr"] = 2e-4              # al final, pasos más finos
        for unas in torch.randperm(len(entran)).split(32):
            error = ((red(entran[unas]) - deben[unas]) ** 2).mean()
            ajusta.zero_grad()
            error.backward()
            ajusta.step()
    return red

if listo_3:
    reloj = time.time()
    leccion = dejar_y_mirar(900, 760)
    red = aprender(leccion[0], leccion[1], leccion[3])
    print(f"900 lecciones y 30 vueltas, en {round(time.time() - reloj)} segundos")''', [
    '''    return np.array([np.sin(np.radians(grados)), np.cos(np.radians(grados))])'''],
    "`np.array([np.sin(np.radians(grados)), np.cos(np.radians(grados))])`.",
    "Ninguna persona ha apuntado nada. En una empresa, escribir a mano dónde está y cómo está girada una pieza en 900 fotos son varios días de trabajo, y con errores. Aquí se los ha escrito ella sola, en segundos.",
    titulo="El giro, en flecha"), md(r'''
## 5. ¿Cuánto falla?

El sitio es fácil: la distancia. El giro tiene trampa. Si la red dice 179 grados y son −179, falla **2**, no 358. Hay que ir por el camino corto, como en C6.6. Allí la vuelta entera eran 90 grados, y aquí son 360.
'''), *turno('''
`(cree - es + 180) % 360 - 180`.
''', '''def fallo_de_giro(cree, es):
    return ...

comprueba(limpio(respuesta_de(fallo_de_giro, 179.0, -179.0)), -2.0)
listo = listo_3 and hecho(fallo_de_giro, 179.0, -179.0)

def leer(red, mapas, centros):
    """Lo que dice la red: el sitio (mm), el giro (grados) y lo larga que es su flecha."""
    with torch.no_grad():
        salen = red(torch.tensor(mapas)[:, None]).numpy()
    return centros + 20 * salen[:, :2], np.degrees(np.arctan2(salen[:, 2], salen[:, 3])), np.hypot(salen[:, 2], salen[:, 3])

def cuanto_falla(red, nuevas):
    mapas, centros, verdad, _ = nuevas
    sitio, grados, _ = leer(red, mapas, centros)
    return np.linalg.norm(sitio - verdad[:, :2], axis=1), np.abs(fallo_de_giro(grados, verdad[:, 2]))

if listo:
    nuevas = dejar_y_mirar(200, 761)
    print("Con piezas que no ha visto:")
    print(f"   el centro de la mancha, sin red, falla {con_coma(np.linalg.norm(nuevas[1] - nuevas[2][:, :2], axis=1).mean())} mm")
    for cuantas, vueltas in [(50, 200), (200, 100), (900, 30)]:                    # las que tienen menos lecciones las repasan más
        otra = red if cuantas == 900 else aprender(*[parte[:cuantas] for parte in (leccion[0], leccion[1], leccion[3])], vueltas)
        mm, grados = cuanto_falla(otra, nuevas)
        print(f"   con {cuantas:>3} lecciones falla {con_coma(mm.mean())} mm y {con_coma(grados.mean())} grados")
    fig, cuadros = plt.subplots(1, 4, figsize=(12, 3.2))
    sitio, grados, _ = leer(red, *nuevas[:2])
    for n, cuadro in enumerate(cuadros):
        dibuja_pieza(cuadro, *nuevas[2][n], GRIS, "de verdad")
        dibuja_pieza(cuadro, *sitio[n], grados[n], VERDE, "lo que dice")
        cuadro.set_aspect("equal")
    cuadros[0].legend(fontsize=7)
    plt.show()''', [
    '''    return (cree - es + 180) % 360 - 180'''],
    "`(cree - es + 180) % 360 - 180`.",
    "Sin red, el centro de la mancha falla 14 milímetros, y del giro no dice nada. Con 50 lecciones ya sirve para algo. Con 900 falla **1 milímetro y 2 grados**. Fíjate en que el error se acerca al de sus propios apuntes, que era de un milímetro y un grado. En los dibujos, el verde es lo que dice la red, y casi no se separa del gris.",
    titulo="El camino corto"), md('''
**Buen sitio para parar.**
'''), md('''
## 6. Lo que ve la mano: el ojo se tuerce

Alguien le da un golpe al ojo. Se corre unos milímetros y se tuerce grado y medio, y la mano **no se entera**: sigue haciendo las cuentas con los números de antes. ¿Qué le pasa? ¿Y si, sin calibrar nada, vuelve a dejar la pieza 600 veces y aprende otra vez?
'''), code('''if listo:
    sitio_antes, giro_antes, el_ojo_de_verdad = modelo.cam_pos[OJO_ID].copy(), modelo.cam_quat[OJO_ID].copy(), el_ojo
    golpe, torcido, eje = np.zeros(4), np.zeros(4), np.array([0.3, 0.8, 0.5])
    mujoco.mju_axisAngle2Quat(golpe, eje / np.linalg.norm(eje), np.radians(1.5))
    mujoco.mju_mulQuat(torcido, giro_antes, golpe)

    def el_ojo():
        """Lo que CREE la mano: que su ojo sigue donde estaba antes del golpe."""
        cuerpo, giro = modelo.cam_bodyid[OJO_ID], np.zeros(9)
        mujoco.mju_quat2Mat(giro, giro_antes)
        palma, giro_palma = datos.xpos[cuerpo], datos.xmat[cuerpo].reshape(3, 3)
        return 1000 * (palma + giro_palma @ sitio_antes), giro_palma @ giro.reshape(3, 3)

    modelo.cam_pos[OJO_ID], modelo.cam_quat[OJO_ID] = sitio_antes + np.array([0.006, -0.004, 0.003]), torcido
    con_golpe = dejar_y_mirar(200, 762)
    mm, grados = cuanto_falla(red, con_golpe)
    print(f"Tras el golpe, la red de antes falla {con_coma(mm.mean())} mm y {con_coma(grados.mean())} grados")
    otra = dejar_y_mirar(600, 763)
    mm, grados = cuanto_falla(aprender(otra[0], otra[1], otra[3], 40), con_golpe)
    print(f"Si vuelve a aprender, con el ojo torcido y sin calibrarlo, {con_coma(mm.mean())} mm y {con_coma(grados.mean())} grados")
    modelo.cam_pos[OJO_ID], modelo.cam_quat[OJO_ID], el_ojo = sitio_antes, giro_antes, el_ojo_de_verdad'''), md('''
Con el golpe, la red de antes falla cinco veces más en el sitio. No tiene culpa: le llegan los puntos corridos.

Lo interesante es lo segundo. Vuelve a dejar piezas y a mirarlas, **sin arreglar el ojo**, y acierta otra vez. ¿Cómo puede ser? Porque las respuestas no salen del ojo. Salen de la mano, que sabe dónde ha dejado la pieza. Si el ojo ve las cosas un centímetro a la izquierda, la red aprende también ese centímetro. Aprende a corregirse sin saber que se corrige.

Entonces, ¿para qué calibrar? Porque en P7.5 bastó con mirarse los dedos 40 veces, y sirve para todo. Esto han sido 600 piezas, y solo sirve para esta.
'''), md('''
## 7. La mente del robot: la flecha corta

¿Y si le ponemos un **taco cuadrado**? Girado 90 grados, un cuadrado se ve igual. La pregunta «¿cómo está girado?» no tiene una respuesta: tiene cuatro. Vamos a enseñarle las dos piezas, mezcladas. A la mano le da igual: del taco también apunta cómo lo ha dejado.

Mira la **flecha**: los dos números del giro, dibujados. Cuando está segura, mide casi 1.
'''), code('''if listo:
    poner_pieza("cuadrado")
    tacos, tacos_nuevos = dejar_y_mirar(400, 764), dejar_y_mirar(100, 765)
    poner_pieza("L")
    dos = [np.concatenate([a[:600], b]) for a, b in zip(leccion, tacos)]
    red_dos = aprender(dos[0], dos[1], dos[3], 15)
    fig, cuadros = plt.subplots(1, 2, figsize=(9, 4.2))
    for cuadro, nombre, cosas in zip(cuadros, ["la L", "el taco cuadrado"], [nuevas, tacos_nuevos]):
        _, grados, largo = leer(red_dos, cosas[0][:100], cosas[1][:100])
        cuadro.plot(np.cos(np.linspace(0, 2 * np.pi, 100)), np.sin(np.linspace(0, 2 * np.pi, 100)), color=GRIS, linewidth=0.8)
        for g, l in zip(grados, largo):
            cuadro.plot([0, l * np.cos(np.radians(g))], [0, l * np.sin(np.radians(g))], color=AZUL, linewidth=0.8, alpha=0.6)
        cuadro.set_title(f"{nombre}: la flecha mide {con_coma(np.median(largo), 2)}", fontsize=10)
        cuadro.set_aspect("equal")
        mm, fallo = cuanto_falla(red_dos, cosas)
        print(f"{nombre:<18} falla {con_coma(mm.mean())} mm y {con_coma(fallo.mean())} grados. Flecha: {con_coma(np.median(largo), 2)}")
    plt.show()'''), md('''
Con el taco falla 80 grados. ¿Es que no ha aprendido? Mira las flechas. Con la L llegan casi todas al borde: está **segura**. Con el taco se quedan en el centro, en 0,20.

Nadie le ha enseñado a dudar. ¿De dónde sale? De la media. A veces le enseñaron un taco y le dijeron «0 grados»; otras, el mismo dibujo, y le dijeron «90». O «180». Lo que menos falla con todas a la vez es quedarse **en medio de todas las flechas**, y en medio está el centro. Una flecha corta quiere decir «con lo que veo, no se puede saber».

Si miras solo el ángulo, te da un número tan tranquilo como los demás. Hay que mirar también lo larga que es. Y fíjate en lo que falla del sitio: 1,7 mm. Dónde está sí lo sabe. **Duda solo de lo que no se puede saber.**
'''), md('''
## 8. Dónde está el aprendizaje

La cuenta sabía todo lo que se puede **saber**: cómo se pasa del ojo a la mesa, y que la mesa es plana. Eso se lo has escrito tú. La red ha aprendido lo que no sabemos escribir bien: cómo es una L vista de lado, medio tapándose a sí misma. Y las respuestas no se las ha dado nadie. Las ha puesto su propio cuerpo. A eso se le llama **autosupervisión**.

**Con una persona.** Dale un juguete a un bebé de ocho meses. Lo suelta, lo mira, lo coge, le da la vuelta y lo vuelve a soltar. Parece que juega. Está haciendo lecciones: sabe cómo lo tenía, porque lo tenía él, y mira cómo se ve ahora.

**Dónde falla la comparación.** El bebé aprende de paso que la cosa sigue ahí cuando no la ve, que se puede chupar y que suena. Nuestra red solo sabe de esta L, y de esta mesa.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Lecciones que se hace ella misma | En 7.7, 9.6 y, sobre todo, en la etapa 11 |
| Separar la pieza por la altura | En 8.5, con piezas en cadena |
| La flecha corta: «no lo sé» | En 7.8, para decidir dónde mirar |
'''), md('''
## 9. Hito 7.6

**Menos de 5 mm y menos de 5 grados.** Con 200 piezas nuevas. No basta con la media: tienen que cumplirlo las dos cosas a la vez, 90 de cada 100.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 5")
    fallos = 1
else:
    mm, grados = cuanto_falla(red, dejar_y_mirar(200, 7600))
    bien = round(100 * np.mean((mm < 5) & (grados < 5)))
    print(f"Falla {con_coma(mm.mean())} mm y {con_coma(grados.mean())} grados, de media (hacen falta menos de 5 y de 5)", "" if mm.mean() < 5 and grados.mean() < 5 else "  ← mal")
    print(f"Cumplen las dos cosas {bien} de cada 100 (hacen falta 90)", "" if bien >= 90 else "  ← mal")
    fallos = (mm.mean() >= 5) + (grados.mean() >= 5) + (bien < 90)

if fallos == 0:
    print("HITO 7.6 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `rayos * hondo[:, None]` | Anda por cada dirección lo que dice su píxel |
| `np.maximum.at(mapa, …)` | En cada casilla del mapa deja la altura más grande de los puntos que caen dentro |
| `np.hypot(a, b)` | Lo larga que es la flecha: Pitágoras |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `poner_pieza("L")` | Monta la mesa con la escuadra o con el taco |
| `colocar(muneca, x, y, grados)` | Pone la mano y la pieza donde digas |
| `foto_honda(azar)` | Los milímetros de cada píxel, con un milímetro de error, y la dirección de cada uno |
| `desde_arriba(puntos)` | El mapa de alturas de 32 x 32, centrado en la mancha |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Los puntos salen desperdigados por el aire | En `a_la_mesa` falta la traspuesta: `giro.T` |
| La «pieza» tiene miles de puntos | En `asoma`, el `> 5`. Con cero entra media mesa |
| Falla 90 o 180 grados | El seno va primero y el coseno después |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Cámara de profundidad | La que da en cada píxel la distancia, además del color |
| Nube de puntos | Todos los puntos que salen de una foto así |
| Postura de un objeto (*pose*) | Dónde está y cómo está girado |
| Autosupervisión | Aprender con respuestas que pone el propio robot, sin que nadie las escriba |

**Sigue en C7.6**, el cuaderno de ciencia: cómo ven la distancia dos ojos, y por qué lo simétrico no se puede saber.
''')]
