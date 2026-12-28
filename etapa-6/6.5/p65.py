"""El cuaderno P6.5: repetir 6.1 con cientos o miles de manos a la vez, y ver qué se gana. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun6 import NUBE, PALMA, VARIADAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
HAY_TARJETA = torch.cuda.is_available()                      # una tarjeta gráfica de NVIDIA, como las de Colab
APARATO = "cuda" if HAY_TARJETA else "cpu"
VUELTA = range(30, 181, 30)

def con_hilos(cuantos):
    """Reparte el trabajo entre ese número de núcleos."""
    global motor
    copias[:] = [mujoco.MjData(LIGERA) for _ in range(cuantos)]
    motor = rollout.Rollout(nthread=cuantos if cuantos > 1 else 0)

def sostener(posturas, semilla, roce=0.8, peso=60, newtons=0):
    """Lo de P6.1: cerrar, darse la vuelta y esperar un segundo. Devuelve qué parte del tiempo aguanta cada mano, y si llega al final.
    Con `newtons`, en ese segundo recibe cuatro empujones, cada uno hacia un lado al azar."""
    manos, azar, dentro = Variadas(np.full(len(posturas), float(peso)), np.full(len(posturas), roce), semilla), np.random.default_rng(semilla + 5), []
    manos.mover(ABIERTA, 0.12)
    manos.mover(posturas, 0.4)
    for grados in [*VUELTA, 180, 180, 180, 180]:
        esperando = len(dentro) >= 6                         # ya está boca abajo
        hacia = azar.normal(size=(len(posturas), 3))
        manos.mover(posturas, 0.25 if esperando else 0.1, grados, newtons * hacia / np.linalg.norm(hacia, axis=1, keepdims=True) if esperando else None)
        dentro.append(np.linalg.norm(manos.cubo, axis=1) < 45)
    return np.mean(dentro, axis=0), dentro[-1]

def de_mil_en_mil(posturas, semilla, **cubo):
    """Lo mismo, en tandas, para no llenar la memoria del ordenador."""
    partes = [sostener(posturas[a:a + 256], semilla + a, **cubo) for a in range(0, len(posturas), 256)]
    return np.concatenate([p[0] for p in partes]), np.concatenate([p[1] for p in partes])

print("Este ordenador tiene", NUCLEOS, "núcleos y", "una tarjeta gráfica" if HAY_TARJETA else "ninguna tarjeta gráfica que sirva para esto")
print("Taller listo.")
'''

P = [md(r'''
# P6.5 · Mil manos a la vez

**Etapa 6, sujeta. Cuaderno de práctica.** Va después de C6.4.

## Qué vas a hacer hoy

En P6.1 la mano aprendió con 768 intentos. En P6.3, con 1280. Las manos robóticas que salen en los vídeos han necesitado **miles de millones**. ¿Cómo caben? No esperando más: haciendo muchos a la vez.

Hoy vas a:

1. Medir cuántas manos por segundo salen de tu ordenador, y qué pasa al repartirlas.
2. Escribir un simulador diminuto que mueve cien mil cosas con **la misma línea**. Es como trabaja una tarjeta gráfica.
3. Ver qué se gana con mil manos que no se gana con sesenta y cuatro. No es lo que parece.
   Pista: tiene que ver con los exámenes demasiado fáciles.
4. Si tienes una tarjeta gráfica, usarla.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 3 es un buen sitio para parar.

> **¿Raspberry o Colab?** Funciona en los dos. En la Raspberry no hay tarjeta que valga, y el apartado 6 se lo salta solo. Si quieres verla en marcha, abre este cuaderno en Colab y elige *Entorno de ejecución → Cambiar tipo → GPU*.
'''), recuerda([
    ("¿Por qué P5.6 usaba 64 dedos a la vez?", "Porque el procesador tiene varios núcleos, y cada uno puede llevar los suyos."),
    ("¿Qué hacía la nube que se encoge?", "Probar muchas, quedarse con unas pocas y volver a probar alrededor (P6.1)."),
    ("¿Qué es el cierre de forma?", "Que los dedos rodeen el cubo y no pueda salir, aunque resbale (P6.3)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + PALMA + VARIADAS + NUBE + EXTRA, True), md('''
## 2. En fila, o a la vez

Un intento dura, dentro del simulador, unos 2 segundos. ¿Cuánto tarda de verdad? Vamos a contar en **segundos de mano por segundo de reloj**. Si sale 100, es que en un segundo tuyo la mano vive 100.
'''), *turno('''
Si simulas `manos` manos durante `segundos` cada una, y tardas `reloj`, ¿cuántos segundos de mano salen por cada uno de reloj? `manos * segundos / reloj`.
''', '''def rapidez(manos, segundos, reloj):
    return ...

comprueba(limpio(respuesta_de(rapidez, 100, 2.0, 4.0)), 50.0)
listo_1 = hecho(rapidez, 100, 2.0, 4.0)
if listo_1:
    azar = np.random.default_rng(65)
    unas = np.clip(PUNO + ANCHO * azar.normal(size=(96, 16)), *LIMITES.T)
    sostener(unas, 0)                                        # la primera vez se monta todo: esa no se mide
    medidas, notas_por_hilos = {}, {}
    for hilos in [n for n in [1, 2, 4, 8, 16, 32] if n <= NUCLEOS]:
        con_hilos(hilos)
        empieza = time.time()
        notas_por_hilos[hilos], _ = sostener(unas, 0)
        medidas[hilos] = rapidez(96, 2.12, time.time() - empieza)
        print(f"{hilos:>2} núcleo{'s' if hilos > 1 else ' '}: {round(medidas[hilos]):>4} segundos de mano por segundo   ({con_coma(medidas[hilos] / medidas[1])} veces lo de un núcleo)")
    con_hilos(NUCLEOS)
    print("¿Sale exactamente lo mismo?", all(np.array_equal(notas, notas_por_hilos[1]) for notas in notas_por_hilos.values()))''', [
    '''    return manos * segundos / reloj'''],
    "`manos * segundos / reloj`.",
    "En la Raspberry, un núcleo solo saca unos 60 segundos de mano por cada segundo de reloj. Con dos, 1,9 veces más. Con cuatro, 3,6. ¿Por qué no 4? Porque hay una parte que no se reparte: preparar los mundos, juntar los resultados. En C6.5 le ponemos nombre. Y mira la última línea, que es la importante: el resultado es **el mismo, número a número**. Repartir no cambia nada de lo que pasa; solo cuándo acaba.",
    titulo="Segundos de mano"), md(r'''
## 3. La misma línea para todos

Una tarjeta gráfica no tiene 4 núcleos: tiene miles. Pero van en fila india: en cada momento, todos hacen **la misma cuenta**, cada uno con sus números. Para usarla hay que escribir de otra manera. En vez de «para cada mano, haz esto», se escribe «haz esto **a todas**».

Eso ya lo sabes hacer: `alturas + 1` suma 1 a toda una lista. Vamos a escribir así un simulador entero. Pequeño: pelotas que caen y botan.
'''), *turno('''
Un paso de física para **todas** las pelotas a la vez. La gravedad les quita velocidad: `velocidades - 9.81 * PASO`. Y la velocidad cambia la altura: `alturas + velocidades * PASO`. El bote ya está puesto.
''', '''PASO = 0.002

def un_paso(alturas, velocidades):
    velocidades = ...
    if velocidades is ...:
        return Ellipsis
    alturas = ...
    if alturas is ...:
        return Ellipsis
    toca = alturas < 0
    return torch.where(toca, -alturas, alturas), torch.where(toca, -0.8 * velocidades, velocidades)        # donde toca el suelo, bota

prueba = torch.tensor([1.0, 0.001]), torch.tensor([0.0, -2.0])
listo_2 = listo_1 and hecho(un_paso, *prueba)
comprueba([numeros(cosa.numpy(), 2) for cosa in un_paso(*prueba)] if hecho(un_paso, *prueba) else Ellipsis, [[1.0, 0.0], [-0.02, 1.62]])
if listo_2:
    print("pelotas     una a una    todas a la vez")
    for cuantas in [1, 100, 10000, 100000]:
        alturas, velocidades = torch.rand(cuantas, device=APARATO) + 1, torch.zeros(cuantas, device=APARATO)
        empieza = time.time()
        for paso in range(200):
            alturas, velocidades = un_paso(alturas, velocidades)
        alturas.sum().item()                                 # obliga a la tarjeta, si la hay, a terminar
        juntas = time.time() - empieza
        pocas = min(cuantas, 20)
        empieza = time.time()
        for pelota in range(pocas):
            altura, velocidad = 1.5, 0.0
            for paso in range(200):
                velocidad = velocidad - 9.81 * PASO
                altura = altura + velocidad * PASO
                if altura < 0:
                    altura, velocidad = -altura, -0.8 * velocidad
        una_a_una = (time.time() - empieza) * cuantas / pocas
        print(f"{cuantas:>7} {con_coma(1000 * una_a_una, 1):>10} ms {con_coma(1000 * juntas, 1):>12} ms    {con_coma(una_a_una / juntas, 1)} veces")''', [
    '''    velocidades = velocidades - 9.81 * PASO''', '''    alturas = alturas + velocidades * PASO'''],
    "`velocidades - 9.81 * PASO` y `alturas + velocidades * PASO`.",
    "(De una en una solo se hacen 20, y se multiplica: con cien mil habría que esperar.) Fíjate en la primera fila: con **una** pelota, la manera nueva es muchísimo **más lenta**. Encargarle una cuenta a la biblioteca cuesta un rato fijo, sea para una pelota o para diez mil. Con 100 todavía no compensa. Con 10.000, el rato fijo se reparte entre todas y va 20 veces más rápido. Y eso en un procesador normal: una tarjeta gráfica lleva la idea hasta el final.",
    titulo="Cien mil pelotas"), md('''
> **Para recordar:** no se programa «para cada una». Se programa «para todas».

**Buen sitio para parar.**
'''), md('''
## 4. ¿Para qué quiero mil?

Vale, caben mil manos. ¿Aprende mil veces mejor? Vamos a repetir P6.1 con 64, con 256 y con 1024 manos por vuelta. Solo cinco vueltas.
'''), *turno('''
De cada vuelta nos quedamos con **una de cada ocho**, las de mejor nota. `np.argsort(-notas)` las ordena de mejor a peor. Quédate con las primeras `len(notas) // 8`: `np.argsort(-notas)[:len(notas) // 8]`.
''', '''def la_octava_parte(notas):
    return ...

comprueba([int(n) for n in respuesta_de(la_octava_parte, np.arange(16))] if hecho(la_octava_parte, np.arange(16)) else Ellipsis, [15, 14])
listo_3 = listo_2 and hecho(la_octava_parte, np.arange(16))

def aprender_con(manos, semilla, vueltas=5, **cubo):
    """La nube de P6.1, con tantas manos por vuelta. Devuelve la postura, cuántas aguantaban en cada vuelta y cuántas empataban con la mejor nota."""
    azar, centro, ancho, llegan, empatan = np.random.default_rng(semilla), PUNO, ANCHO, [], []
    for vuelta in range(vueltas):
        posturas = np.clip(centro + ancho * azar.normal(size=(manos, 16)), *LIMITES.T)
        notas, bien = de_mil_en_mil(posturas, 10000 * semilla + 2000 * vuelta, **cubo)
        mejores = posturas[la_octava_parte(notas)]
        centro, ancho = mejores.mean(axis=0), np.maximum(mejores.std(axis=0), 3)
        llegan.append(100 * bien.mean())
        empatan.append(np.sum(notas == notas.max()))
    return centro, llegan, empatan

if listo_3:
    posturas_de = {}
    plt.figure(figsize=(7, 3))
    for manos, color in [(64, ROJO), (256, AZUL), (1024, VERDE)]:
        empieza = time.time()
        posturas_de[f"{manos} manos, cubo fácil"], llegan, empatan = aprender_con(manos, 1)
        plt.plot(range(1, 6), llegan, "o-", color=color, label=f"{manos} manos")
        print(f"{manos:>4} manos por vuelta: tarda {round(time.time() - empieza):>3} segundos. De cada 100 aguantan, vuelta a vuelta:", " ".join(f"{round(n):>3}" for n in llegan))
        print(f"     en la última vuelta empatan con la nota más alta {empatan[-1]} manos, y nos quedamos con {manos // 8}")
    plt.xlabel("vuelta")
    plt.ylabel("de cada 100, aguantan")
    plt.legend()
    plt.show()''', [
    '''    return np.argsort(-notas)[:len(notas) // 8]'''],
    "`np.argsort(-notas)[:len(notas) // 8]`.",
    "1024 manos tardan 15 veces más que 64… y acaban en el mismo sitio. ¿Mala suerte? Lo hemos repetido con otras semillas, y tampoco. La explicación está en la línea de los empates. Este examen es **fácil**: más de la mitad saca la nota máxima. Al elegir «las mejores» entre cientos que empatan, eliges a ciegas. Tener más manos solo te da más empatadas.",
    titulo="Una de cada ocho"), md('''
## 5. Lo raro

Entonces, ¿para qué sirven mil manos? Para poner un examen más **difícil** y que, aun así, alguna lo apruebe. En P6.3, el mejor agarre rodeaba el cubo y aguantaba aunque resbalara. Vamos a pedir mucho más: un cubo que resbala como el jabón mojado (roce 0,06), que pesa 400 gramos, y al que además le dan empujones de 4 newtons. ¿Cuántas posturas puestas al azar pueden con eso? Probemos 1536.
'''), *turno('''
Si algo pasa con probabilidad `p`, ¿qué probabilidad hay de verlo **al menos una vez** con `manos` manos? Todas fallan con probabilidad `(1 - p) ** manos`. Lo contrario es `1 - (1 - p) ** manos`.
''', '''def lo_vere(p, manos):
    return ...

comprueba(limpio(respuesta_de(lo_vere, 0.5, 2)), 0.75)
listo_4 = listo_3 and hecho(lo_vere, 0.5, 2)
if listo_4:
    azar = np.random.default_rng(650)
    muchas = np.clip(PUNO + ANCHO * azar.normal(size=(1536, 16)), *LIMITES.T)
    _, con_plastico = de_mil_en_mil(muchas, 50000)
    DIFICIL = dict(roce=0.06, peso=400, newtons=4)
    _, con_jabon = de_mil_en_mil(muchas, 50000, **DIFICIL)
    p = con_jabon.mean()
    print(f"Con el cubo de siempre aguantan {con_plastico.sum()} de 1536. Con el difícil, {con_jabon.sum()}: {con_coma(1000 * p)} de cada mil")
    for manos in [16, 64, 256, 1024]:
        print(f"   con {manos:>4} manos, la probabilidad de ver aunque sea una es {con_coma(lo_vere(p, manos), 2)}")
    if con_jabon.any():
        mano = Variadas([60], [0.8], 3)
        fotos = {}
        for nombre, cual in [("una del montón", np.flatnonzero(con_plastico & ~con_jabon)[0]), ("una de las raras", np.flatnonzero(con_jabon)[0])]:
            mano = Variadas([60], [0.8], 3)
            mano.mover(ABIERTA, 0.12)
            mano.mover(muchas[cual], 0.6)
            fotos[nombre] = mano.mirar(0)
        mediapy.show_images(fotos, width=330)''', [
    '''    return 1 - (1 - p) ** manos'''],
    "`1 - (1 - p) ** manos`.",
    "Con el cubo de siempre aguanta más de la mitad. Con el difícil, unas 27 de cada mil. Con 16 manos, dos de cada tres veces no verías **ninguna**, y de lo que no se ve no se aprende: todas sacan la misma mala nota, y no hay mejores que elegir. Con 256, ves unas siete en cada vuelta. Para eso sirven mil manos: para **tropezarse** con lo que casi nunca pasa.",
    titulo="Al menos una"), md('''
¿Y si aprende directamente con el cubo difícil? Otra vez cinco vueltas, y solo con 64 manos. Después examinamos las tres posturas con los dos cubos.
'''), code('''if listo_4:
    empieza = time.time()
    posturas_de["64 manos, cubo difícil"], llegan, empatan = aprender_con(64, 2, **DIFICIL)
    print(f"Tarda {round(time.time() - empieza)} segundos. De cada 100 aguantan, vuelta a vuelta:", " ".join(f"{round(n):>3}" for n in llegan))
    print()
    print("aprendió con…                  el cubo de siempre     el difícil")
    for nombre, postura in posturas_de.items():
        _, bien = de_mil_en_mil(np.tile(postura, (128, 1)), 70000)
        _, dificil = de_mil_en_mil(np.tile(postura, (128, 1)), 70000, **DIFICIL)
        print(f"{nombre:<30} {round(100 * bien.mean()):>8} de cada 100 {round(100 * dificil.mean()):>8} de cada 100")'''), md('''
Con el cubo de siempre, las cuatro parecen iguales: 100, 100, 100 y 100. Quien mirase solo eso diría que da lo mismo. El examen difícil las separa: las tres que aprendieron con lo fácil lo suspenden, **también la que usó 1024 manos**. La que practicó con lo difícil aprueba los dos. Y ha tardado 4 segundos, no 60.

¿No habíamos dicho que con 64 manos era fácil no ver ninguna buena? Sí, y mira la primera vuelta: 0 de cada 100. Se salva porque la nota también da puntos por aguantar **un rato**. Una que lo sostiene medio segundo gana a una que lo suelta enseguida, y por ahí empieza a subir. Si la nota fuera solo «lo aguanta o no», con 64 manos muchas veces no arrancaría.

Una cosa más, para no engañarte: hemos repetido esto con seis semillas. En cinco, la mano aguanta el cubo difícil de 98 a 100 de cada 100 veces. En una, 59. Con pocas manos hay más suerte de por medio.

> **Para recordar:** antes de pedir más manos, mira si el examen distingue a las buenas de las regulares.
'''), md('''
## 6. Con tarjeta gráfica

MuJoCo tiene un hermano que corre en tarjetas de NVIDIA: **MuJoCo Warp**. Es la misma mano y el mismo cubo, con miles de copias que avanzan a la vez.

Esta celda solo hace algo si hay tarjeta. **Aviso:** la Raspberry en la que se ha hecho este curso no tiene, así que está escrita con la documentación delante y **no se ha podido probar**. Si te da un error, no pasa nada: el hito no la necesita.
'''), code('''def en_la_tarjeta(posturas, semilla):
    """Lo mismo que `sostener`, en la tarjeta gráfica. Devuelve si aguanta cada mano."""
    import mujoco_warp as mjw
    import warp as wp
    cuantas = len(posturas)
    empezar = Variadas(np.full(cuantas, 60.0), np.full(cuantas, 0.8), semilla).fisica
    mundo, mesa = mjw.put_model(LIGERA), mjw.make_data(LIGERA, nworld=cuantas, nconmax=60, njmax=300)
    wp.copy(mesa.qpos, wp.array(empezar[:, 1:1 + LIGERA.nq].astype(np.float32), dtype=float))
    with wp.ScopedCapture() as pelicula:                     # graba un paso, y luego lo repite sin volver a preparar nada
        mjw.step(mundo, mesa)
    antes = np.tile(ABIERTA, (cuantas, 1))
    for meta, segundos, grados in [(np.tile(ABIERTA, (cuantas, 1)), 0.12, 0), (posturas, 0.4, 0)] + [(posturas, 0.1, g) for g in VUELTA] + [(posturas, 1.0, 180)]:
        mundo.opt.gravity.assign(gravedad_vista(grados).astype(np.float32)[None])
        pasos = round(segundos / LIGERA.opt.timestep)
        for paso in range(pasos):
            ordenes = np.radians(antes + (meta - antes) * (paso + 1) / pasos)
            mesa.ctrl.assign(ordenes.astype(np.float32))
            wp.capture_launch(pelicula.graph)
        antes = meta
    donde = mesa.qpos.numpy()[:, DONDE_CUBO:DONDE_CUBO + 3]
    return np.linalg.norm((donde - HUECO) * 1000, axis=1) < 45

if not HAY_TARJETA:
    print("Aquí no hay tarjeta gráfica: nada que hacer en este apartado")
elif listo_4:
    try:
        !{sys.executable} -m pip install -q mujoco-warp
        muestra = np.clip(PUNO + ANCHO * np.random.default_rng(6).normal(size=(4096, 16)), *LIMITES.T)
        en_la_tarjeta(muestra[:64], 0)                       # la primera vez prepara el programa: esa no se mide
        empieza = time.time()
        con_tarjeta = en_la_tarjeta(muestra, 0)
        reloj = time.time() - empieza
        _, con_procesador = de_mil_en_mil(muestra[:512], 0)
        print(f"La tarjeta: {round(rapidez(4096, 2.12, reloj))} segundos de mano por segundo. Tu procesador: {round(max(medidas.values()))}")
        print(f"Aguantan, de cada 100: en la tarjeta, {round(100 * con_tarjeta.mean())}; en el procesador, {round(100 * con_procesador.mean())}")
    except Exception as problema:
        print("La tarjeta no ha querido:", type(problema).__name__, problema)'''), md('''
## 7. Lo que ve la mano

Falta un sentido por repartir. Mover mil manos es una cuenta. ¿Y hacer mil **fotos**? Vamos a comparar lo que cuesta un paso de física con lo que cuesta una foto del ojo.
'''), code('''if listo_4:
    manos = Variadas(np.full(64, 60.0), np.full(64, 0.8), 0)
    empieza = time.time()
    manos.mover(PUNO, 0.4)
    por_paso = (time.time() - empieza) / (64 * 100) * 1000
    empieza = time.time()
    for cual in range(64):
        manos.mirar(cual)
    por_foto = (time.time() - empieza) / 64 * 1000
    empieza = time.time()
    for cual in range(64):
        a_pixel(manos.fisica[cual, 1 + DONDE_CUBO:4 + DONDE_CUBO] * 1000)
    por_formula = (time.time() - empieza) / 64 * 1000
    print(f"Un paso de física: {con_coma(por_paso, 3)} milisegundos")
    print(f"Una foto del ojo:  {con_coma(por_foto, 1)} milisegundos. Lo mismo que {round(por_foto / por_paso)} pasos de física")
    print(f"Calcular en qué píxel cae el cubo, con la fórmula de P2.4: {con_coma(por_formula, 3)} milisegundos")'''), md('''
Una foto cuesta lo que **cientos** de pasos de física. Por eso, en 6.4, el ojo de la mano calculaba el píxel con la fórmula en vez de hacer la foto. Y por eso casi todas las manos que has visto en vídeos aprendieron **a ciegas**, o sabiendo dónde estaba todo, y la vista llegó después. En 7.7 harás justo eso: una mano que lo sabe todo enseña a otra que solo ve.
'''), md('''
## 8. La mente del robot

¿Qué hace distinto la que aprendió con el cubo difícil? No lo dice: solo hay 16 ángulos. Vamos a ponerlos al lado de los de las otras.
'''), code('''if listo_4:
    nombres = [f"{dedo} {parte}" for dedo in ["índice", "corazón", "anular"] for parte in ["nudillo", "lado", "medio", "punta"]] + [f"pulgar {n}" for n in [1, 2, 3, 4]]
    las_tres = ["64 manos, cubo fácil", "1024 manos, cubo fácil", "64 manos, cubo difícil"]
    plt.figure(figsize=(11, 3))
    for puesto, (nombre, color) in enumerate(zip(las_tres, [ROJO, AZUL, VERDE])):
        plt.bar(np.arange(16) + 0.27 * (puesto - 1), posturas_de[nombre], 0.27, color=color, label=nombre)
    plt.xticks(range(16), nombres, rotation=60, ha="right", fontsize=8)
    plt.ylabel("grados")
    plt.legend(fontsize=8)
    plt.show()
    fotos = {}
    for nombre in las_tres:
        mano = Variadas([60], [0.8], 3)
        mano.mover(ABIERTA, 0.12)
        mano.mover(posturas_de[nombre], 0.6)
        fotos[nombre] = mano.mirar(0)
        dedos = posturas_de[nombre][[0, 2, 3, 4, 6, 7, 8, 10, 11]].reshape(3, 3).sum(axis=1)
        print(f"{nombre:<26} los tres dedos se doblan, sumando sus tres nudillos, {round(dedos[0])}, {round(dedos[1])} y {round(dedos[2])} grados")
    mediapy.show_images(fotos, width=300)'''), md('''
Cuesta verlo, ¿verdad? La que aprendió con lo difícil dobla mucho más el anular: 187 grados entre los tres nudillos, frente a 119 y 149. Pero de ahí a decir «aguanta **por eso**» hay un salto. Cambian los 16 motores a la vez, y mirar una gráfica no dice cuál importa. Para saberlo hay que tocar **uno** y ver qué pasa. Lo harás en 6.8.

Lo que sí se ve es que no hay **una** manera buena de coger un cubo. Hay muchas, y con un examen fácil la nube se queda en cualquiera.
'''), md('''
## 9. Dónde está el aprendizaje

Mil manos no son mil mentes. Son **una**, que se entera de mil cosas a la vez. Todas prueban, y las notas de todas mueven el mismo centro.

**Con una persona.** Nadie puede vivir mil infancias a la vez. Es la mayor diferencia entre cómo aprende un robot simulado y cómo aprende un niño: el niño saca muchísimo de **muy poco**. Los robots de hoy lo compensan a base de cantidad. Lo que vimos en 5.11, imaginar, y en 6.4, acordarse, va en la otra dirección: sacar más de cada intento.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Repartir manos entre núcleos | En todo lo que queda de etapa |
| Mirar si hay empates antes de pedir más pruebas | Siempre que elijas a las mejores |
| Escribir «para todas» | En las redes, y en la etapa 10 |
| Saber lo que cuesta una foto | En 7.7, al aprender mirando |
'''), md('''
## 10. Hito 6.5

**Mismo acierto, en menos tiempo.** Las mismas 96 manos, de una en una y repartidas. El resultado tiene que ser **exactamente** el mismo, y repartidas tienen que tardar menos de 7 décimas partes. Además, un agarre aprendido con tu función y el cubo difícil tiene que sujetar el de siempre 90 de cada 100 veces.
'''), code('''fallos = 0
if not listo_4:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 5")
    fallos = 1
else:
    con_hilos(1)
    empieza = time.time()
    en_fila = np.concatenate([sostener(unas[n:n + 1], 0)[0] for n in range(0, 96, 4)])
    reloj_fila = 4 * (time.time() - empieza)                 # se hace una de cada cuatro, para no esperar tanto
    con_hilos(NUCLEOS)
    empieza = time.time()
    a_la_vez, _ = sostener(unas, 0)
    reloj_vez = time.time() - empieza
    sola = [sostener(unas[n:n + 1], 0)[0][0] for n in [0, 40]]
    print(f"De una en una: {con_coma(reloj_fila)} segundos. A la vez: {con_coma(reloj_vez)}. Rapidez: {round(rapidez(96, 2.12, reloj_fila))} y {round(rapidez(96, 2.12, reloj_vez))}")
    print("Repartidas tardan", con_coma(reloj_vez / reloj_fila, 2), "de lo que tardan en fila (menos de 0,7)", "" if reloj_vez < 0.7 * reloj_fila else "  ← mal")
    fallos = fallos + (reloj_vez >= 0.7 * reloj_fila)
    iguales = all(np.array_equal(notas, notas_por_hilos[1]) for notas in notas_por_hilos.values()) and np.array_equal(a_la_vez, notas_por_hilos[1])
    print("¿El mismo resultado, número a número?", "sí" if iguales else "no  ← mal")
    fallos = fallos + (not iguales)
    bien_rapidez = abs(rapidez(96, 2.0, 4.0) - 48) < 0.001
    fallos = fallos + (not bien_rapidez)
    postura, _, _ = aprender_con(64, 65, **DIFICIL)
    _, bien = de_mil_en_mil(np.tile(postura, (200, 1)), 80000)
    print(f"El agarre nuevo aguanta {round(100 * bien.mean())} de cada 100 (hacen falta 90)", "" if bien.mean() >= 0.9 else "  ← mal")
    fallos = fallos + (bien.mean() < 0.9)

if fallos == 0:
    print("HITO 6.5 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `torch.where(toca, a, b)` | Donde `toca` es verdadero, pone `a`; donde no, `b`. Hace las dos cuentas para todos |
| `device=APARATO` | Dónde viven los números: en el procesador o en la tarjeta |
| `rollout.Rollout(nthread=4)` | Reparte los mundos entre 4 núcleos |
| `**DIFICIL` | Reparte el diccionario: es como escribir `roce=0.06, peso=400, newtons=4` |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `con_hilos(n)` | A partir de ahí, el trabajo se reparte entre `n` núcleos |
| `sostener(posturas, semilla, roce, peso, newtons)` | El intento de P6.1, en corto. Si no dices nada, el cubo de siempre y sin empujones |
| `de_mil_en_mil(...)` | Lo mismo, en tandas de 256 |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Repartidas no van más rápido | ¿Tienes otro programa ocupando el procesador? Ciérralo y repite |
| En Colab gratis solo hay 2 núcleos | Es normal: sale algo menos del doble |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Núcleo | Cada trabajador del procesador |
| Vectorizar | Escribir la cuenta para todos a la vez, sin «para cada uno» |
| GPU | Tarjeta gráfica: miles de trabajadores que hacen la misma cuenta |

**Sigue en C6.5**, el cuaderno de ciencia: por qué el doble de trabajadores no tarda la mitad.
''')]
