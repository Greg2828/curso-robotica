"""El cuaderno P7.5: averiguar dónde está el ojo, mirándose los dedos. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun7 import COGER, MESAS, MUNECA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- Cada yema lleva un lunar de color en la punta. En la mesa hay una pegatina azul ---
LUNARES = {"indice": ("if_ds", [-0.0008, -0.054, 0.0145]), "corazon": ("mf_ds", [-0.0008, -0.054, 0.0145]), "anular": ("rf_ds", [-0.0008, -0.054, 0.0145]), "pulgar": ("th_ds", [-0.0008, -0.0661, -0.0145])}
con_vasos_antes = con_vasos

def con_vasos(plano, medidas):
    con_vasos_antes(plano, medidas)
    for dedo, (pieza, punta) in LUNARES.items():
        plano.body(pieza).add_geom(name="lunar_" + dedo, type=mujoco.mjtGeom.mjGEOM_SPHERE, size=[0.004, 0, 0], pos=punta, rgba=COLORES[dedo] + [1], contype=0, conaffinity=0, mass=0)

montar_mesa([(8, 1, [0.05, 0.15, 1, 1])])
for dedo in YEMAS:
    modelo.geom(YEMAS[dedo]).rgba = [0.30, 0.34, 0.40, 1]
OJO_ID = modelo.camera("ojo").id
DE_FABRICA = modelo.cam_pos[OJO_ID].copy(), modelo.cam_quat[OJO_ID].copy(), 180 / np.tan(np.radians(modelo.cam_fovy[OJO_ID] / 2))

def a_matriz(cuaternio):
    nueve = np.zeros(9)
    mujoco.mju_quat2Mat(nueve, cuaternio)
    return nueve.reshape(3, 3)

def giro_de(grados):
    """La matriz de un giro dado por tres números, en grados: alrededor de qué dirección y cuánto."""
    grados, q = np.radians(np.asarray(grados, float)), np.zeros(4)
    cuanto = np.linalg.norm(grados)
    mujoco.mju_axisAngle2Quat(q, grados / cuanto if cuanto > 1e-12 else np.array([1.0, 0, 0]), cuanto)
    return a_matriz(q)

def atornillar(semilla):
    """Pone el ojo un poco movido y un poco torcido: hasta 15 mm, 4 grados y un 5 % de foco. Devuelve los siete números secretos."""
    azar = np.random.default_rng(semilla)
    torcido = azar.normal(size=3)
    torcido, movido, foco = torcido / np.linalg.norm(torcido) * azar.uniform(1, 4), azar.uniform(-15, 15, 3), DE_FABRICA[2] * (1 + azar.uniform(-0.05, 0.05))
    q, dq = np.zeros(4), np.zeros(4)
    mujoco.mju_axisAngle2Quat(dq, torcido / np.linalg.norm(torcido), np.radians(np.linalg.norm(torcido)))
    mujoco.mju_mulQuat(q, DE_FABRICA[1], dq)
    modelo.cam_pos[OJO_ID], modelo.cam_quat[OJO_ID], modelo.cam_fovy[OJO_ID] = DE_FABRICA[0] + movido / 1000, q, 2 * np.degrees(np.arctan(180 / foco))
    return np.concatenate([movido, torcido, [foco]])

SIN_TOCAR = np.array([0, 0, 0, 0, 0, 0, DE_FABRICA[2]])      # lo que dice el papel del fabricante: cero movido, cero torcido

def el_ojo_segun(numeros):
    """De los siete números, dónde está el ojo en la palma (metros), cómo está girado y su foco."""
    return DE_FABRICA[0] + numeros[:3] / 1000, a_matriz(DE_FABRICA[1]) @ giro_de(numeros[3:6]), numeros[6]

def poner(muneca, dedos, pegatina=(500, 500)):
    """Coloca la mano y la pegatina (milímetros y grados), y hace una foto."""
    datos.qpos[:] = 0
    datos.qpos[:6], datos.qpos[6:22] = np.asarray(muneca, float) * A_METROS, np.radians(dedos)
    datos.qpos[DONDE_VASO[0]:DONDE_VASO[0] + 4] = [pegatina[0] / 1000, pegatina[1] / 1000, 0.0005, 1]
    mujoco.mj_forward(modelo, datos)
    fotografo.update_scene(datos, "ojo")
    return fotografo.render().copy()

def la_palma():
    """Dónde está la palma en la mesa, y cómo está girada. Lo sabe por sus motores."""
    return datos.body("palm").xpos.copy(), datos.body("palm").xmat.reshape(3, 3).copy()

def mirarse(cuantas, semilla, dedos=DEDOS):
    """Mueve los dedos y se mira. De cada lunar que ve: dónde está en la palma (lo sabe por su cuerpo) y en qué píxel sale."""
    azar, puntos, pixeles = np.random.default_rng(semilla), [], []
    for n in range(cuantas):
        postura = azar.uniform(LIMITES[:, 0], LIMITES[:, 1])
        postura[:12] = np.clip(postura[:12], -20, 60)
        vistas = yemas_de(poner([0, 0, 300, 0, 0, 0], postura))
        sitio, giro = la_palma()
        for k, dedo in enumerate(DEDOS):
            if dedo in dedos and np.isfinite(vistas[k]).all() and 5 < vistas[k][0] < 475 and 5 < vistas[k][1] < 355:
                puntos.append(giro.T @ (datos.geom("lunar_" + dedo).xpos - sitio))
                pixeles.append(vistas[k])
    return np.array(puntos), np.array(pixeles)

def pegatina_en(imagen):
    """El centro de la pegatina: columna y fila. Si está medio tapada, nada."""
    rojo, verde, azul = (imagen[:, :, n].astype(int) for n in range(3))
    filas, columnas = np.nonzero((azul > 90) & (rojo * 2 < azul) & (verde * 2 < azul))
    entera = len(filas) > 60 and np.ptp(columnas) > np.ptp(filas) and columnas.min() > 0 and columnas.max() < 479 and filas.min() > 0
    return np.array([columnas.mean(), filas.mean()]) if entera else None

print("Taller listo.")
'''

P = [md(r'''
# P7.5 · ¿Dónde tengo el ojo?

**Etapa 7, coge y deja. Cuaderno de práctica.** Va después de C7.4.

## Qué vas a hacer hoy

Hasta hoy hemos hecho una trampa. La mano sabía, sin averiguarlo, **dónde está su ojo**: a cuántos milímetros de la palma y hacia dónde mira. Se lo dábamos hecho.

En un robot de verdad, a la cámara la sujeta un soporte con cuatro tornillos. Alguien lo golpea al limpiar. Se tuerce dos grados, y ya no acierta ni una pieza. Averiguar dónde ha quedado se llama **calibrar**, y es de lo primero que te pedirán en una fábrica.

Lo normal es usar un tablero de cuadros. Tu mano no lo necesita: tiene algo mejor. **Se tiene a sí misma.** Sabe dónde están sus dedos, porque los mueve ella. Si los mira y no salen donde deberían, el que está mal es el ojo.

1. Verás cuánto se equivoca con el ojo torcido.
2. Escribirás dónde **tendría** que verse cada yema.
3. Moverás los números del ojo hasta que lo que espera ver coincida con lo que ve.
4. Y con el ojo ya calibrado, medirás en la mesa.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Cómo se pasa un punto de la mesa a lo que ve la mano?", "Se resta el sitio y se deshace el giro, con la traspuesta (P7.1)."),
    ("Algo que está el doble de lejos, ¿cómo sale en la foto?", "La mitad de grande (P2.4)."),
    ("¿Cómo llevabas la yema a un píxel?", "Mirando cuánto cambia el píxel con cada motor, y resolviendo con mínimos cuadrados (P3.7)."),
]), md('''
## 1. Preparar el taller

Cada yema lleva un **lunar** en la punta. En la mesa hay una pegatina azul.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + MUNECA + MESAS + COGER + EXTRA, True), md('''
## 2. Un ojo torcido

`atornillar(1)` mueve el ojo unos milímetros, lo tuerce unos grados y le cambia un poco el foco. Cuánto, es un **secreto**. La mano solo tiene el papel del fabricante, que dice cómo **debería** estar.
'''), code('''SECRETO = atornillar(1)
foto = poner([-110, 20, 150, -8, 0, 0], ABIERTA, pegatina=(30, 10))
mediapy.show_image(foto, width=380)
print("Es lo que ve ahora. ¿A que no se nota nada raro? Ese es el problema")'''), md(r'''
## 3. Dónde tendría que verse

Sabemos dos cosas de cada lunar: dónde está en la palma y en qué píxel sale. Entre las dos está el ojo. Primer paso, pasar el punto al ojo. Es la cuenta de P7.1, con el ojo en vez de la mano.
'''), *turno('''
`sitio` y `giro` dicen dónde está el ojo. Resta y deshaz el giro. Como ahora hay muchos puntos a la vez, uno por fila, se escribe al revés: `(puntos - sitio) @ giro`.
''', '''def desde_el_ojo(puntos, sitio, giro):
    return ...

prueba = np.array([[0.1, 0.0, 0.0]]), np.array([0.0, 0.0, 0.0]), np.array([[0.0, -1, 0], [1, 0, 0], [0, 0, 1]])
comprueba(numeros(respuesta_de(desde_el_ojo, *prueba) + 0.0) if hecho(desde_el_ojo, *prueba) else Ellipsis, [[0.0, -0.1, 0.0]])
listo_1 = hecho(desde_el_ojo, *prueba)''', [
    '''    return (puntos - sitio) @ giro'''],
    "`(puntos - sitio) @ giro`.",
    "Es lo mismo que `giro.T @ (punto - sitio)`, pero para una tabla entera de puntos.",
    titulo="Pasarlo al ojo"), *turno(r'''
Segundo paso: del ojo al píxel (P2.4). El ojo da tres números por punto: a la derecha, arriba y hacia **atrás**. Lo que hay hacia delante es el tercero cambiado de signo.

La columna es `240 + foco * derecha / delante`. La fila es `180 - foco * arriba / delante`, porque las filas se cuentan hacia abajo. Escribe las dos.
''', '''def al_pixel(vistos, foco):
    derecha, arriba, delante = vistos[:, 0], vistos[:, 1], -vistos[:, 2]
    columna = ...
    fila = ...
    return np.stack([columna, fila], axis=1)

prueba = np.array([[0.1, 0.0, -0.2], [0.0, 0.1, -0.2]]), 300.0
hecho_2 = hecho(lambda *d: al_pixel(*d) if "Ellipsis" not in str(al_pixel(*d)) else Ellipsis, *prueba)
comprueba(numeros(al_pixel(*prueba)) if hecho_2 else Ellipsis, [[390.0, 180.0], [240.0, 30.0]])
listo_2 = listo_1 and hecho_2

def predecir(puntos, numeros_del_ojo):
    """Si el ojo estuviera como dicen esos siete números, en qué píxel se vería cada punto de la palma."""
    sitio, giro, foco = el_ojo_segun(numeros_del_ojo)
    return al_pixel(desde_el_ojo(puntos, sitio, giro), foco)

if listo_2:
    puntos, pixeles = mirarse(40, 750)
    esperaba = predecir(puntos, SIN_TOCAR)
    plt.figure(figsize=(6, 4.5))
    plt.plot(*pixeles.T, "o", color=AZUL, markersize=4, label="dónde lo ve")
    plt.plot(*esperaba.T, "x", color=ROJO, markersize=5, label="dónde lo esperaba")
    for a, b in zip(pixeles, esperaba):
        plt.plot([a[0], b[0]], [a[1], b[1]], color=GRIS, linewidth=0.6)
    plt.xlim(0, 480)
    plt.ylim(360, 0)
    plt.legend(fontsize=8)
    plt.show()
    print(f"Se ha mirado 40 veces y ha visto {len(puntos)} lunares. Se equivoca en {con_coma(np.linalg.norm(pixeles - esperaba, axis=1).mean())} píxeles, de media")''', [
    '''    columna = 240 + foco * derecha / delante''', '''    fila = 180 - foco * arriba / delante'''],
    "`240 + foco * derecha / delante` y `180 - foco * arriba / delante`.",
    "Cada raya une dónde **esperaba** ver el lunar y dónde lo **ve**. Fíjate en que casi todas van hacia el mismo lado. Si fallaran los dedos, cada una iría por su cuenta. Van juntas: lo que está mal es el ojo.",
    titulo="Del ojo a la foto"), md('''
## 4. Mover los números

El ojo son **siete** números: tres de sitio, tres de giro y el foco. Queremos los que hagan coincidir las cruces con los puntos. Es lo mismo que llevar la yema a un píxel, en P3.7:

1. Mueve **un poquito** cada número, y mira cuánto cambia cada píxel. Eso da una tabla con siete columnas.
2. Busca qué mezcla de esos siete cambios tapa el error.
3. Da ese paso y repite, porque la tabla cambia un poco al moverte.
'''), *turno('''
`tabla` es cuánto cambian los píxeles con cada número, y `error`, lo que falta. El paso es la solución de siempre: `np.linalg.lstsq(tabla, error, rcond=None)[0]`.
''', '''def el_paso(tabla, error):
    return ...

prueba = np.array([[1.0, 0.0], [0.0, 2.0], [0.0, 0.0]]), np.array([3.0, 4.0, 5.0])
comprueba(numeros(respuesta_de(el_paso, *prueba) + 0.0) if hecho(el_paso, *prueba) else Ellipsis, [3.0, 2.0])
listo_3 = listo_2 and hecho(el_paso, *prueba)
POQUITO = np.array([0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 1.0])      # una décima de milímetro, una décima de grado, un píxel de foco

def calibrar(puntos, pixeles, vueltas=6, cuenta=False):
    numeros_del_ojo = SIN_TOCAR.copy()
    for vuelta in range(vueltas):
        error = (pixeles - predecir(puntos, numeros_del_ojo)).flatten()
        if cuenta:
            print(f"vuelta {vuelta}: falla {con_coma(np.abs(error).mean(), 2)} píxeles")
        tabla = np.stack([(predecir(puntos, numeros_del_ojo + d) - predecir(puntos, numeros_del_ojo - d)).flatten() / (2 * d.max()) for d in np.diag(POQUITO)], axis=1)
        numeros_del_ojo = numeros_del_ojo + el_paso(tabla, error)
    return numeros_del_ojo

if listo_3:
    calibrado = calibrar(puntos, pixeles, cuenta=True)''', [
    '''    return np.linalg.lstsq(tabla, error, rcond=None)[0]'''],
    "`np.linalg.lstsq(tabla, error, rcond=None)[0]`.",
    "De 14 píxeles de error a menos de uno, en **dos** pasos. No llega a cero. Cuando el lunar está medio tapado, su centro no es donde parece. Con cien lunares, esos despistes se compensan unos con otros.",
    titulo="El paso"), md('''
**Buen sitio para parar.**
'''), md(r'''
## 5. De la foto a la mesa

Ahora, al revés: de un píxel, ¿a qué sitio de la mesa? Un píxel no es un punto. Es una **dirección**: algo que está por ahí, no se sabe a qué distancia. Pero si sabes que está **en la mesa**, sí. Sales del ojo en esa dirección, y andas hasta que la altura sea cero.

¿Cuánto hay que andar? El ojo está a una altura, y cada paso baja un poco: `direccion[2]`, que es negativo.
'''), *turno('''
Los pasos que hacen falta son `-ojo[2] / direccion[2]`. El sitio es `ojo + pasos * direccion`. En una línea: `ojo - direccion * ojo[2] / direccion[2]`.
''', '''def hasta_la_mesa(ojo, direccion):
    return ...

prueba = np.array([0.0, 0.0, 0.2]), np.array([1.0, 0.0, -2.0])
comprueba(numeros(respuesta_de(hasta_la_mesa, *prueba) + 0.0) if hecho(hasta_la_mesa, *prueba) else Ellipsis, [0.1, 0.0, 0.0])
listo = listo_3 and hecho(hasta_la_mesa, *prueba)

def donde_esta(pixel, numeros_del_ojo):
    """De un píxel de la foto de ahora a un sitio de la mesa, en milímetros."""
    en_palma, giro_ojo, foco = el_ojo_segun(numeros_del_ojo)
    palma, giro_palma = la_palma()
    direccion = giro_palma @ giro_ojo @ np.array([(pixel[0] - 240) / foco, -(pixel[1] - 180) / foco, -1])
    return 1000 * hasta_la_mesa(palma + giro_palma @ en_palma, direccion)[:2]

def medir_pegatinas(cuantas, semilla, *ojos):
    """Pegatinas al azar, miradas desde sitios al azar. Cuántos milímetros falla con cada juego de números."""
    azar, fallos_mm = np.random.default_rng(semilla), []
    while len(fallos_mm) < cuantas:
        pegada = azar.uniform(-60, 60, 2)
        visto = pegatina_en(poner([pegada[0] - azar.uniform(80, 140), pegada[1] + azar.uniform(-40, 40), azar.uniform(90, 220), azar.uniform(-20, 20), 0, 0], ABIERTA, pegada))
        if visto is not None:
            fallos_mm.append([np.linalg.norm(donde_esta(visto, ojo) - pegada) for ojo in ojos])
    return np.array(fallos_mm)

if listo:
    fallos_mm = medir_pegatinas(60, 751, SIN_TOCAR, calibrado)
    print(f"Con el papel del fabricante falla {con_coma(fallos_mm[:, 0].mean())} mm. Con el ojo calibrado, {con_coma(fallos_mm[:, 1].mean())}")
    plt.figure(figsize=(7, 2.4))
    plt.hist(fallos_mm[:, 0], bins=np.arange(0, 50, 1), color=ROJO, alpha=0.7, label="sin calibrar")
    plt.hist(fallos_mm[:, 1], bins=np.arange(0, 50, 1), color=VERDE, alpha=0.8, label="calibrado")
    plt.xlabel("milímetros de error en la mesa")
    plt.ylabel("pegatinas")
    plt.legend()
    plt.show()''', [
    '''    return ojo - direccion * ojo[2] / direccion[2]'''],
    "`ojo - direccion * ojo[2] / direccion[2]`.",
    "De casi **tres centímetros** a **un milímetro**. Con el papel del fabricante la mano tiraría el vaso. Y no ha tocado la mesa, ni ha usado un tablero, ni nadie le ha dicho dónde había una sola pegatina: se ha mirado los dedos.",
    titulo="Andar hasta la mesa"), md('''
## 6. Lo que ve la mano

Fíjate en lo que ha pasado. Para medir **fuera**, en la mesa, se ha mirado **dentro**: sus dedos. ¿Cuánto tiene que mirarse? ¿Y vale con mirarse un solo dedo?
'''), code('''if listo:
    print("Se mira…                                  falla en la mesa")
    for nombre, cuantas, dedos in [("2 veces, los cuatro dedos", 2, DEDOS), ("5 veces, los cuatro dedos", 5, DEDOS), ("15 veces, los cuatro dedos", 15, DEDOS), ("40 veces, los cuatro dedos", 40, DEDOS), ("40 veces, solo el pulgar", 40, ["pulgar"]), ("40 veces, solo el índice", 40, ["indice"])]:
        veces = []
        for semilla in range(4):
            p, q = mirarse(cuantas, 760 + semilla, dedos)
            veces.append(medir_pegatinas(20, 770, calibrar(p, q))[:, 0].mean() if len(p) >= 4 else np.nan)
        print(f"   {nombre:<38} {con_coma(np.nanmedian(veces)):>5} mm")'''), md('''
Con mirarse dos veces ya no vale el papel del fabricante, pero falla 5 milímetros. Con quince baja a uno. Y mirar **un solo dedo** 40 veces puede ser peor que mirar los cuatro cinco veces. No es cuestión de muchas fotos, sino de fotos **distintas**: cerca y lejos, a un lado y al otro. Un dedo solo se mueve por un trocito de la imagen.
'''), md('''
## 7. La mente del robot

Vamos a abrir el sobre: ¿ha descubierto la mano los siete números secretos?
'''), code('''if listo:
    print("                       el secreto     lo que cree")
    for nombre, verdad, cree, unidad in zip(["movido, x", "movido, y", "movido, z", "torcido, x", "torcido, y", "torcido, z", "foco"], SECRETO, calibrado, ["mm"] * 3 + ["grados"] * 3 + ["píxeles"]):
        print(f"   {nombre:<14} {con_coma(verdad):>12} {con_coma(cree):>14}   {unidad}")'''), md('''
Ha encontrado casi todo: que el ojo está corrido un centímetro, y torcido más de tres grados. No los clava. El foco le sale cinco píxeles largo, y el sitio, un milímetro corrido. ¿Y aun así acierta en la mesa? Sí, porque unos errores tapan a otros. Un foco un poco más largo se ve casi igual que estar un poco más cerca.

Es algo para recordar siempre: **acertar no demuestra que lo de dentro sea verdad**. En C7.5 verás por qué se confunden justo esos dos.
'''), md('''
## 8. Dónde está el aprendizaje

En siete números. Son poquísimos, y todos significan algo: puedes leerlos y decir «está torcida dos grados». Una red de miles de pesos también habría aprendido a pasar de píxeles a milímetros. Pero habría necesitado miles de fotos, y al girar el tornillo otra vez, vuelta a empezar. Cuando **conoces** la forma del problema, úsala, y deja que se aprenda solo lo que no sabes.

**Con una persona.** Ponte unas gafas de prisma, que lo desplazan todo a un lado, e intenta tocar un vaso. Fallas por un palmo. A los pocos minutos aciertas, y ha bastado con **verte la mano** mientras lo intentas. Si no te dejan verla, no aprendes. Hermann von Helmholtz hizo el experimento hacia 1860. Un bebé de tres meses que se mira la mano está haciendo lo de este cuaderno.

**Dónde falla la comparación.** Al quitarte las gafas fallas hacia el otro lado, un rato. Tu cerebro no guarda siete números: corrige toda la cadena, del ojo al hombro.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Del píxel a la mesa | En 7.6, y en todas las células con visión |
| Calibrarse mirándose | En la etapa 15, con la mano de verdad |
| Siete números con sentido, o una red | En la etapa 8, cuando compares los dos caminos |
'''), md('''
## 9. Hito 7.5

**Menos de 2 mm de error en la mesa.** Con tres ojos atornillados de otra manera, que no ha visto nunca. Cada vez se mira, se calibra sola y mide 40 pegatinas.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 5")
    fallos = 1
else:
    for semilla in [7500, 7501, 7502]:
        atornillar(semilla)
        medidas = medir_pegatinas(40, semilla, SIN_TOCAR, calibrar(*mirarse(40, semilla)))
        media = medidas[:, 1].mean()
        print(f"Ojo {semilla}: fallaba {con_coma(medidas[:, 0].mean())} mm, y calibrado falla {con_coma(media, 2)} (hace falta menos de 2)", "" if media < 2 else "  ← mal")
        fallos = fallos + (media >= 2)
    atornillar(1)

if fallos == 0:
    print("HITO 7.5 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.diag(POQUITO)` | Una tabla con los poquitos en la diagonal: cada fila mueve **un solo** número |
| `.flatten()` | Convierte la tabla de columnas y filas en una lista larga |
| `calibrar(*mirarse(40, semilla))` | `mirarse` devuelve dos cosas, y el asterisco se las pasa por separado |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `atornillar(semilla)` | Mueve, tuerce y cambia el foco del ojo. Devuelve el secreto |
| `mirarse(cuantas, semilla, dedos)` | Mueve los dedos, hace fotos y apunta: dónde está cada lunar en la palma y en qué píxel sale |
| `el_ojo_segun(numeros)` | De los siete números al sitio, el giro y el foco |
| `la_palma()` | Dónde está la palma en la mesa. Lo sabe por los motores de la muñeca |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Los píxeles esperados salen fuera de la foto | Mira los signos de `al_pixel`: la columna suma y la fila **resta** |
| El fallo no baja con las vueltas | En `el_paso`, primero la tabla y después el error |
| Las pegatinas salen a metros de distancia | En `hasta_la_mesa` va un **menos** |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Calibrar | Averiguar los números de un aparato comparando lo que mide con algo que sabes seguro |
| Parámetros intrínsecos | Los del ojo por dentro. Aquí, el foco |
| Parámetros extrínsecos | Dónde está el ojo y hacia dónde mira |
| Calibración mano-ojo | Averiguar dónde está la cámara respecto a la mano |

**Sigue en C7.5**, el cuaderno de ciencia: por qué el foco y la distancia se confunden, y qué hacer con una medida que miente.
''')]
