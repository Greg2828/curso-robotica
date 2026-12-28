"""El cuaderno P10.2: una red que copia al experto, sin más; por qué se pierde y cuánto cae al alargar la tarea. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun7 import COGIDAS
from comun8 import BRAZO, LLEGAR, PIEZAS, VIAJAR
from comun10 import DEMOS, EJEMPLO, EXPERTO, LIENZO, MANDO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

ANTORCHA = '''
# --- PyTorch, para la red ---
try:
    import torch
except ModuleNotFoundError:
    !{sys.executable} -m pip install -q --disable-pip-version-check torch --index-url https://download.pytorch.org/whl/cpu
    import torch
from torch import nn
torch.set_num_threads(1)
print("Taller listo.")
'''

P = [md(r'''
# P10.2 · Copiar, sin más

**Etapa 10, aprende mirando. Cuaderno de práctica.** Va después de C10.1.

## Qué vas a hacer hoy

¿Has seguido alguna vez una receta de vídeo, copiando cada gesto? Mientras todo va igual que en el vídeo, sale. El día que se te quema un poco la cebolla, el vídeo no dice nada. En él **nunca se quema**.

Hoy una red estudia tus 50 demostraciones. A diferencia del robot de P10.1, que miraba una vez y cerraba los ojos, esta mira **todo el rato**: diez veces por segundo ve, siente y decide. Vas a ver:

1. Cómo saca buena nota en el examen de papel… y se estrella en el de verdad.
2. Qué le pasa: por dónde se pierde, y cuándo.
3. Qué tiene que tener un buen maestro.
4. Cuánto cae el acierto cuando la tarea se alarga.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 5 es un buen sitio para parar. Hay celdas que tardan un par de minutos: es la red, estudiando.
'''), recuerda([
    ("¿Qué se guarda en cada instante de una demostración?", "Lo que ve y siente **antes** de obedecer, y la orden (P10.1)."),
    ("Para saber si una red ha aprendido, ¿con qué se la examina?", "Con ejemplos que no ha estudiado (P3.5)."),
    ("El robot que repetía la demostración más parecida, ¿qué hacía si le movían la pieza?", "Nada. Seguía a lo suyo, y fallaba las doce (P10.1)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + COGIDAS + PIEZAS + MANDO + EXPERTO + LIENZO + EJEMPLO + DEMOS + ANTORCHA, True), md('''
## 2. Lo que ve la mano: tres números

La red recibirá en cada instante lo que la mano ve y lo que siente. Sentir son cuatro números: dónde está y cuánto cierra. ¿Y ver? Una foto de 48 por 64 con tres colores son 9216 números. Se puede estudiar con ellos, pero en la Raspberry tarda casi dos minutos cada vez, y en nuestras pruebas no salía mejor.

Así que le damos la foto **resumida**. Lo que importa es la pieza, y la pieza es azul. Lo hiciste ya en P7.2: buscar los píxeles azules.
'''), *turno('''
`filas` y `columnas` son los sitios de los píxeles azules. Devuelve tres números en una lista: la media de las columnas, la media de las filas y cuántos hay: `[columnas.mean(), filas.mean(), len(filas)]`.
''', '''def lo_azul(foto):
    """Dónde está lo azul en la foto, y cuánto ocupa. Si no se ve, dice: en medio, arriba del todo, y cero."""
    rojo, verde, azul = (foto[:, :, color].astype(int) for color in range(3))
    filas, columnas = np.nonzero((azul > 90) & (rojo * 2 < azul) & (verde * 2 < azul))
    if len(filas) == 0:
        return [32, 0, 0]
    return ...

prueba = np.zeros((48, 64, 3), np.uint8)
prueba[10:14, 20:23] = [10, 20, 250]
comprueba(numeros(respuesta_de(lo_azul, prueba), 1) if hecho(lo_azul, prueba) else Ellipsis, [21.0, 11.5, 12.0])
listo_1 = hecho(lo_azul, prueba)
if listo_1:
    fotos, siente, orden, demo = leer_demos()
    sabe = np.column_stack([np.array([lo_azul(una) for una in fotos]), siente])      # lo que entra en la red: 3 números de ver y 4 de sentir
    print(f"{len(sabe)} instantes. En cada uno entran {sabe.shape[1]} números, y salen {orden.shape[1]}")
    for n in [0, 20, 40]:
        ve, nota = sabe[n, :3], sabe[n, 3:]
        print(f"instante {n:>2}:  azul en la columna {round(ve[0])}, fila {round(ve[1])}, {round(ve[2])} píxeles;  mano en ({round(nota[0])}, {round(nota[1])}, {round(nota[2])}), cerrada {con_coma(nota[3])}   →   orden ({', '.join(str(round(float(uno))) for uno in orden[n, :3])}), cerrar {con_coma(orden[n, 3])}")''', [
    '''    return [columnas.mean(), filas.mean(), len(filas)]'''],
    "`[columnas.mean(), filas.mean(), len(filas)]`.",
    """De 9216 números a tres. Es una apuesta: decimos **nosotros** lo que importa mirar. Si mañana la pieza fuera roja, no vería nada. A cambio, estudia en medio minuto.

El tercer número, cuántos píxeles, es una pista de lo cerca que está: de lejos, la pieza ocupa pocos.""",
    titulo="La foto, en tres números"), md('''
## 3. Estudiar

La red es como las de la etapa 3: entran 7 números, pasan por dos capas de 96 neuronas y salen 4. Cada instante de cada demostración es una pregunta con su respuesta: «cuando el experto veía y sentía esto, mandó esto».

Estudia 45 demostraciones. Las otras cinco se guardan para el examen.

A esto se le llama **clonación de conducta**. Es la forma más sencilla de aprender mirando, y la primera que prueba todo el mundo.
'''), code('''CENTRO, ANCHO = np.array([32, 16, 60, 500, 0, 105, 0.4]), np.array([12, 10, 25, 150, 300, 40, 0.4])       # para que todos los números anden cerca del 0 y del 1

def red_nueva(semilla):
    torch.manual_seed(semilla)
    return nn.Sequential(nn.Linear(7, 96), nn.ReLU(), nn.Linear(96, 96), nn.ReLU(), nn.Linear(96, 4))

def estudiar(red, sabe, orden, semilla, vueltas=200, lote=64):
    """Repasa todas las preguntas `vueltas` veces, de 64 en 64, corrigiéndose cada vez un poco."""
    entra = torch.tensor((sabe - CENTRO) / ANCHO, dtype=torch.float32)
    quiere = torch.tensor((orden - CENTRO[3:]) / ANCHO[3:], dtype=torch.float32)
    baraja, lotes = torch.Generator().manual_seed(semilla), len(entra) // lote
    ajusta = torch.optim.Adam(red.parameters(), lr=0.002)
    calma = torch.optim.lr_scheduler.CosineAnnealingLR(ajusta, vueltas * lotes)         # pasos cada vez más cortos
    for vuelta in range(vueltas):
        for cuales in torch.randperm(len(entra), generator=baraja)[:lotes * lote].reshape(lotes, lote):
            fallo = ((red(entra[cuales]) - quiere[cuales]) ** 2).mean()
            ajusta.zero_grad()
            fallo.backward()
            ajusta.step()
            calma.step()
    return red

def decidir(red, sabe):
    """La orden que da la red, sabiendo eso."""
    with torch.no_grad():
        orden = red(torch.tensor((sabe - CENTRO) / ANCHO, dtype=torch.float32)).numpy() * ANCHO[3:] + CENTRO[3:]
    return np.clip(orden, [0, -700, 80, 0], [900, 700, 220, 1])

if listo_1:
    empieza_a_contar = time.time()
    copiona = estudiar(red_nueva(0), sabe[demo < 45], orden[demo < 45], 0)
    print(f"Ha estudiado en {round(time.time() - empieza_a_contar)} segundos")'''), *turno('''
El examen de papel: le enseñamos los instantes de las cinco demostraciones que no ha visto, y comparamos lo que dice con lo que mandó el experto. ¿Cuántos **milímetros** se equivoca en cada uno?
Es la distancia entre los tres primeros números: `np.linalg.norm(dice[:, :3] - manda[:, :3], axis=1)`.
''', '''def fallo_en_mm(dice, manda):
    return ...

prueba = np.array([[3.0, 4.0, 0.0, 1.0]]), np.zeros((1, 4))
comprueba(numeros(respuesta_de(fallo_en_mm, *prueba)) if hecho(fallo_en_mm, *prueba) else Ellipsis, [5.0])
listo_2 = listo_1 and hecho(fallo_en_mm, *prueba)
if listo_2:
    de_papel = fallo_en_mm(decidir(copiona, sabe[demo >= 45]), orden[demo >= 45])
    print(f"Examen de papel, con {len(de_papel)} instantes que no ha estudiado: en la mitad se equivoca menos de {con_coma(np.median(de_papel))} mm")''', [
    '''    return np.linalg.norm(dice[:, :3] - manda[:, :3], axis=1)'''],
    "`np.linalg.norm(dice[:, :3] - manda[:, :3], axis=1)`.",
    """Unos siete milímetros, con una pieza de cinco centímetros de ancho. Y en P10.1 viste que la mano perdona un poco de descuido. Con esta nota, cualquiera diría que ya sabe hacerlo.""",
    titulo="El examen de papel"), md('''
## 4. El examen de verdad

Ahora la red lleva la mano. Mira, siente, manda; pasa una décima; y otra vez. Nadie le dice si va bien. Son 24 piezas en sitios nuevos, y partimos la tarea en **tramos**:

| Tramo | Se da por hecho cuando… |
|---|---|
| 1. Coger | la pieza está en el aire |
| 2. Llevar | está en el aire, encima de la marca |
| 3. Dejar | está de pie en la marca, y la mano, abierta |
| 4. Volver | la mano está otra vez donde empezó (esto, más adelante) |
'''), code('''def intento(red, sitio, vuelve=False, vistas=None, mueven=0.0):
    """La red lleva la mano, mirando en cada décima. Devuelve hasta qué tramo ha llegado, y por dónde ha ido. `mueven`: los milímetros que alguien mueve la pieza cuando ya ha empezado."""
    empezar_demo(*sitio)
    tramo, camino = 0, []
    for n in range(130):
        if n == 5:
            datos.qpos[DONDE_PIEZA[0] + 1] += mueven / 1000
        siento = lo_que_siente()
        camino.append(siento)
        obedecer(decidir(red, np.concatenate([lo_azul(lo_que_ve()), siento])), vistas)
        (x, y, alto), inclinada = la_pieza(0)
        a_la_marca = np.hypot(x - DEJAR[0], y - DEJAR[1])
        if tramo == 0 and alto > 75 and inclinada < 30:
            tramo = 1
        if tramo == 1 and alto > 75 and a_la_marca < 40:
            tramo = 2
        if tramo == 2 and alto < 62 and a_la_marca < BIEN_DEJADA and inclinada < 5 and siento[3] < 0.2:
            tramo = 3
        if tramo == 3 and np.linalg.norm(lo_que_siente()[:3] - INICIO[:3]) < 25:
            tramo = 4
        if tramo == 4 or (tramo == 3 and not vuelve) or np.linalg.norm(siento[:3] - [450, 100, 100]) > 700:       # ha acabado, o se ha ido a otro mundo
            break
    return tramo, np.array(camino)

def sitios_nuevos(cuantos, semilla):
    return ZONA + np.random.default_rng(semilla).uniform([-80, -100], [80, 100], (cuantos, 2))

if listo_2:
    vistas = []
    intentos = [intento(copiona, sitio, vistas=vistas if n == 0 else None) for n, sitio in enumerate(sitios_nuevos(24, 500))]
    llega = np.array([tramo for tramo, _ in intentos])
    for tramo, nombre in enumerate(["la coge", "la lleva", "la deja bien"], 1):
        print(f"{nombre:<14} {(llega >= tramo).sum():>2} de 24   {'█' * (llega >= tramo).sum()}")
    mediapy.show_video(vistas, fps=HZ, width=480)'''), md('''
¿Qué ha pasado? En nuestra prueba coge 8 de 24, y deja bien 4. En el vídeo, el primer intento: la coge, la lleva, la deja a un lado de la marca… y el brazo se marcha a su aire.

Ahora compáralo. El robot de P10.1, que repetía la demostración más parecida **con los ojos cerrados**, dejaba bien 83 de 96 con este mismo archivo. Más de cuatro de cada cinco. La red mira, siente, ha estudiado, saca buena nota… y pierde.

## 5. ¿Por dónde se pierde?

Vamos a mirar por dónde va la mano, y a compararlo con **los sitios por los que pasó alguna demostración**. Eso es todo lo que la red conoce del mundo.
'''), *turno('''
`caminos` es una tabla con todos los sitios por los que pasó la mano en las demostraciones, y `mano`, donde está ahora. ¿A cuántos milímetros está del más cercano? Las distancias a todos, y la menor:
`np.linalg.norm(caminos - mano, axis=1).min()`.
''', '''def lejos_de_lo_conocido(mano, caminos):
    return ...

prueba = np.array([0.0, 0.0, 0.0]), np.array([[30.0, 40.0, 0.0], [100.0, 0.0, 0.0]])
comprueba(limpio(respuesta_de(lejos_de_lo_conocido, *prueba)) if hecho(lejos_de_lo_conocido, *prueba) else Ellipsis, 50.0)
listo_3 = listo_2 and hecho(lejos_de_lo_conocido, *prueba)

def dibuja_perdidos(intentos, siente, titulo):
    """A la izquierda, la mesa desde arriba. A la derecha, cuánto se aleja la mano de lo que conoce."""
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 4))
    cuadros[0].plot(-siente[:, 1], siente[:, 0], ".", color=GRIS, markersize=1, label="por donde pasó el experto")
    for n, (_, camino) in enumerate(intentos[:8]):
        cuadros[0].plot(-camino[:, 1], camino[:, 0], color=ROJO, linewidth=1.2, label="la red" if n == 0 else None)
        cuadros[1].plot(np.arange(len(camino)) / HZ, [lejos_de_lo_conocido(mano[:3], siente[:, :3]) for mano in camino], color=ROJO, linewidth=1.2)
    cuadros[0].set_aspect("equal")
    cuadros[0].set_xlabel("hacia la derecha (mm)")
    cuadros[0].set_ylabel("hacia delante (mm)")
    cuadros[0].legend(fontsize=8)
    cuadros[1].set_xlabel("segundos")
    cuadros[1].set_ylabel("lejos de lo conocido (mm)")
    fig.suptitle(titulo)
    plt.show()

if listo_3:
    dibuja_perdidos(intentos, siente, "ocho intentos de la red")
    for segundo in [1, 2, 3, 5]:
        lejos = [lejos_de_lo_conocido(camino[min(10 * segundo, len(camino) - 1), :3], siente[:, :3]) for _, camino in intentos]
        print(f"a los {segundo} segundos, la mitad de los intentos está a más de {round(np.median(lejos)):>3} mm de cualquier sitio conocido")
    se_van = [tramo for tramo, camino in intentos if max(lejos_de_lo_conocido(mano[:3], siente[:, :3]) for mano in camino) > 30]
    print(f"Se alejan más de 3 centímetros de lo conocido {len(se_van)} de los {len(intentos)} intentos. De esos, acaban bien {sum(tramo == 3 for tramo in se_van)}")''', [
    '''    return np.linalg.norm(caminos - mano, axis=1).min()'''],
    "`np.linalg.norm(caminos - mano, axis=1).min()`.",
    """Mira el dibujo de la derecha. Durante casi dos segundos, todas las rayas van pegadas al suelo: la red está en terreno conocido, y contesta bien. Luego, una se despega. Y la que se despega **no vuelve**.

Es la cebolla quemada. Un fallo pequeño la lleva a un sitio un poco raro. Ahí nadie le ha enseñado nada, así que contesta algo un poco peor. Eso la lleva a un sitio más raro todavía. Lo dice la última línea. Lo hemos repetido con ocho redes: se alejaron 178 intentos, y no acabó bien **ninguno**.

Y no es culpa de estudiar poco. En las 50 demostraciones **no hay ni una** en la que el experto se pierda y vuelva. Lo hace demasiado bien.

¿Por qué no lo vio el examen de papel? Porque pregunta siempre por sitios donde estuvo **el experto**. Nunca por los sitios adonde va **ella**.""",
    titulo="Lejos de casa"), md('''
**Buen sitio para parar.**

## 6. Un maestro constante

Hay otra cosa. Nuestro archivo es un lío: hay demostraciones lentas y rápidas, un experto que ve mal y unas manos que dudan. En el mismo sitio y viendo lo mismo, puede que uno mande «avanza 5 milímetros», y otro, «avanza 25». La red no puede contentar a los dos. Como la castigamos con el fallo al cuadrado, lo que mejor le sale es **la media**: 15. Algo que no hizo nadie.

Probemos con otras 50 demostraciones, de un maestro que ve bien y va siempre al mismo ritmo. Además, al acabar **vuelve a su sitio**, y espera ahí un segundo, listo para otra pieza.

Primero, la prueba de que un archivo se contradice y el otro no. Para cada instante buscamos el más parecido de **otra** demostración, y comparamos las dos órdenes.

Y no nos fiamos de una red sola: entrenamos **tres**, con distinta semilla. Tarda unos dos minutos y medio. Buen momento para un café.
'''), code('''def se_contradicen(sabe, orden, demo):
    """Para cada instante, el más parecido de otra demostración: ¿en cuántos milímetros se diferencian los dos avances?"""
    todos, difieren = (sabe - CENTRO) / ANCHO, []
    for n in range(0, len(sabe), 7):
        parecido = np.linalg.norm(todos - todos[n], axis=1) + 99 * (demo == demo[n])
        otro = parecido.argmin()
        if parecido[otro] < 0.25:                                                      # solo si de verdad se parecen
            difieren.append(np.linalg.norm((orden[n] - sabe[n, 3:])[:3] - (orden[otro] - sabe[otro, 3:])[:3]))
    return difieren

if listo_3:
    empieza_a_contar = time.time()
    fotos_b, siente_b, orden_b, demo_b = muchas_demos(50, 1, vuelve=True)
    sabe_b = np.column_stack([np.array([lo_azul(una) for una in fotos_b]), siente_b])
    print(f"50 demostraciones del maestro constante: {len(sabe_b)} instantes")
    for nombre, tablas in [("el archivo de P10.1", (sabe, orden, demo)), ("el maestro constante", (sabe_b, orden_b, demo_b))]:
        difieren = se_contradicen(*tablas)
        print(f"{nombre:<21} ante lo mismo, dos órdenes se diferencian en {con_coma(np.median(difieren))} mm; una de cada diez veces, en más de {con_coma(np.percentile(difieren, 90))}")
    REDES = []
    for semilla in range(3):
        REDES.append(estudiar(red_nueva(semilla), sabe_b[demo_b < 45], orden_b[demo_b < 45], semilla))
        de_papel = fallo_en_mm(decidir(REDES[-1], sabe_b[demo_b >= 45]), orden_b[demo_b >= 45])
        print(f"red {semilla + 1}: en el examen de papel, en la mitad se equivoca menos de {con_coma(np.median(de_papel))} mm")
    print(f"Ha tardado {round(time.time() - empieza_a_contar)} segundos")'''), md('''
En el examen de papel, de 7 milímetros a 2. La red es la misma. Lo que ha cambiado es el maestro: ante lo mismo, manda lo mismo.

¿Cuál de sus dos virtudes ayuda más? Lo probamos aparte, con cuatro redes por maestro y la tarea hasta dejar la pieza. Con un maestro perfecto dejan bien 56 de 64. Si ve mal, 18. Si ve bien pero cambia de ritmo, 17. Las dos importan, y mucho.

Ahora, el examen de verdad.

## 7. Alargar la tarea
'''), *turno('''
`llega` dice hasta qué tramo llegó cada intento: `[4, 2, 3, 0]`. ¿Qué parte de ellos llegó **al menos** a ese tramo? La media de los síes: `np.mean(llega >= tramo)`.
''', '''def parte_que_llega(llega, tramo):
    return ...

prueba = np.array([4, 2, 3, 0]), 3
comprueba(limpio(respuesta_de(parte_que_llega, *prueba), 2) if hecho(parte_que_llega, *prueba) else Ellipsis, 0.5)
listo = listo_3 and hecho(parte_que_llega, *prueba)
if listo:
    por_red = [[intento(red, sitio, vuelve=True) for sitio in sitios_nuevos(12, 501)] for red in REDES]
    llega_b = np.array([[tramo for tramo, _ in suyos] for suyos in por_red])
    TRAMOS = {"coger": 2.2, "llevar": 4.6, "dejar": 5.6, "volver": 7.9}                 # y a los cuántos segundos lo hace el experto
    print("                 " + "".join(f"red {n + 1:<8}" for n in range(3)) + "las tres")
    for tramo, (nombre, segundos) in enumerate(TRAMOS.items(), 1):
        print(f"{nombre:<8} ({con_coma(segundos)} s)" + "".join(f"{(suyos >= tramo).sum():>3} de 12   " for suyos in llega_b) + f"{round(100 * parte_que_llega(llega_b.flatten(), tramo)):>4} de cada 100")
    plt.figure(figsize=(6, 3.4))
    for suyos in llega_b:
        plt.plot(list(TRAMOS.values()), [100 * parte_que_llega(suyos, tramo) for tramo in range(1, 5)], "o-", color=GRIS, linewidth=1)
    plt.plot(list(TRAMOS.values()), [100 * parte_que_llega(llega_b.flatten(), tramo) for tramo in range(1, 5)], "o-", color=ROJO, linewidth=3, label="las tres juntas")
    for nombre, segundos in TRAMOS.items():
        plt.text(segundos, 103, nombre, ha="center", fontsize=9)
    plt.ylim(0, 115)
    plt.xlabel("lo larga que es la tarea (segundos del experto)")
    plt.ylabel("le sale, de cada 100")
    plt.legend(fontsize=8, loc="lower left")
    plt.show()
    dibuja_perdidos(por_red[0], siente_b, "ocho intentos de la primera red del maestro constante")''', [
    '''    return np.mean(llega >= tramo)'''],
    "`np.mean(llega >= tramo)`.",
    """Lee la columna de la derecha, de arriba abajo. En nuestra prueba: 72, 67, 44, 8. Es la misma red, la misma mano y las mismas piezas. Solo cambia **cuánto le pides antes de darte por contento**.

Si solo hubiéramos medido «coger», diríamos que funciona bastante bien. Si solo medimos la tarea entera, que no funciona. Cuando alguien te enseñe un robot que aprende mirando, pregunta siempre **cuánto dura la tarea**.

Dos cosas más, para no engañarnos:

- **Las tres redes no se parecen.** Han estudiado lo mismo; solo cambia la semilla. Una coge las doce, y otra, cuatro. Con una red sola habrías creído lo que te hubiera tocado.
- **No todo es la duración.** El último tramo tiene su propia dificultad. En los dibujos se ve que muchas manos vuelven bien, llegan a su sitio… y **se pasan de largo**. El maestro llegaba y se quedaba clavado. Nunca enseñó qué hacer tres centímetros más allá.""",
    titulo="Hasta dónde llega"), md('''
## 8. La mente del robot

Dos robots, con las mismas 50 demostraciones del maestro constante. El de P10.1 tiene **memoria**: mira una vez y repite. El de hoy tiene una **red**: mira todo el rato. Usamos la que mejor te haya salido de las tres. Ponemos a los dos la misma prueba, con la pieza quieta y con alguien que la mueve 8 centímetros cuando la mano ya ha salido.
'''), code('''def repetir_la_mas_parecida(sitio, mueven=0.0):
    """El robot de P10.1: mira, busca la demostración que empezaba igual, y la repite entera."""
    empezar_demo(*sitio)
    primeras = np.array([fotos_b[demo_b == cual][0] for cual in range(50)]).astype(float)
    cual = np.abs(primeras - lo_que_ve()).mean(axis=(1, 2, 3)).argmin()
    cogida = False
    for n, manda in enumerate(orden_b[demo_b == cual]):
        if n == 5:
            datos.qpos[DONDE_PIEZA[0] + 1] += mueven / 1000
        obedecer(manda)
        cogida = cogida or la_pieza(0)[0][2] > 75
    (x, y, _), inclinada = la_pieza(0)
    return cogida, np.hypot(x - DEJAR[0], y - DEJAR[1]) < BIEN_DEJADA and inclinada < 5

if listo:
    mejor = (llega_b >= 3).sum(axis=1).argmax()
    print("                              la coge     la deja bien")
    for mueven, prueba in [(0, "quieta"), (80, "se la mueven")]:
        de_memoria = np.array([repetir_la_mas_parecida(sitio, mueven) for sitio in sitios_nuevos(12, 502)])
        mirando = np.array([intento(REDES[mejor], sitio, mueven=mueven)[0] for sitio in sitios_nuevos(12, 502)])
        print(f"{prueba:<14} memoria {de_memoria[:, 0].sum():>9} de 12 {de_memoria[:, 1].sum():>9} de 12")
        print(f"{prueba:<14} red     {(mirando >= 1).sum():>9} de 12 {(mirando >= 3).sum():>9} de 12")'''), md('''
Con la pieza quieta, empatan. Si se la mueven, el de memoria no coge ninguna, y la red coge casi todas. **Eso** es lo que se gana mirando. Las cinco preguntas, para la red:

1. **¿Qué percibe?** Tres números de ver y cuatro de sentir, diez veces por segundo. Si le mueves la pieza, se entera en una décima.
2. **¿Qué cree?** Que está donde estaría el experto. No tiene forma de decir «esto no lo he visto nunca». Contesta igual de segura en su casa que perdida.
3. **¿Cómo decide?** Mezcla lo que hicieron muchos en situaciones parecidas. Donde hay maestros, acierta. Donde no hay, inventa.
4. **¿Qué ha cambiado por dentro al aprender?** Unos diez mil números, los de sus neuronas. No guarda ni una foto: guarda una **costumbre**.
5. **¿Qué ayuda necesita?** Que alguien le enseñe qué hacer **cuando ya se ha equivocado**. Pero ¿en qué sitios? Tú no lo sabes de antemano. Lo sabe ella, cuando se pierde. En 10.3 le dejaremos preguntar.

## 9. Dónde está el aprendizaje

En P3.5 una red estudiaba su propio balbuceo: los sitios de los que aprendía eran **los suyos**. Hoy ha estudiado los de otro. Ha aprendido de verdad, y lo ves en que persigue una pieza que se mueve, cosa que nadie le enseñó. Pero lo ha aprendido solo a lo largo del camino de otro.

Lo que le falta no son más demostraciones perfectas. Le faltan las suyas, con sus propios fallos.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| La red que copia | Es la rival de toda la etapa: 10.3, 10.4, 10.5 y 10.6 tienen que mejorarla |
| Perderse al salir del camino conocido | En 10.3, que lo arregla pidiendo ayuda justo ahí |
| La media de dos maestros no la hizo nadie | En 10.6, donde hay dos caminos buenos y la media es chocar |
| Examinar en papel y examinar de verdad | En cualquier robot que pongas a trabajar. Que nadie te venda solo lo primero |
'''), md('''
## 10. Hito 10.2

**Medir cuánto cae el acierto al alargar la tarea.** Las tres redes, con otras 12 piezas cada una en sitios nuevos. Hay que demostrar dos cosas: que lo corto lo saben hacer (coger, al menos 40 de cada 100 veces), y que la caída entre coger y volver es de verdad, y no suerte: su intervalo, como en P5.8, no puede tocar el cero.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 7")
    fallos = 1
else:
    azar, hasta = np.random.default_rng(102), np.array([intento(red, sitio, vuelve=True)[0] for red in REDES for sitio in sitios_nuevos(12, 1020)])
    for tramo, nombre in enumerate(TRAMOS, 1):
        print(f"{nombre:<8} {round(100 * parte_que_llega(hasta, tramo)):>3} de cada 100")
    caidas = []
    for vez in range(5000):
        otros = azar.choice(hasta, len(hasta))
        caidas.append(100 * (parte_que_llega(otros, 1) - parte_que_llega(otros, 4)))
    poco, mucho = np.percentile(caidas, [2.5, 97.5])
    print(f"De coger a volver, el acierto cae entre {round(poco)} y {round(mucho)} puntos de cada 100")
    if parte_que_llega(hasta, 1) < 0.4:
        print("✘ Lo corto tampoco le sale: tus redes cogen menos de 40 de cada 100")
        fallos += 1
    if poco <= 0:
        print("✘ La caída podría ser suerte: su intervalo toca el cero")
        fallos += 1
    cuadro = np.zeros((48, 64, 3), np.uint8)                                            # y las cuatro herramientas, con otros números
    cuadro[30:32, 5:10] = [0, 0, 200]
    dos_sitios = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 700.0]])
    for nombre, tuyo, debe in [("lo_azul", lo_azul(cuadro), [7, 30.5, 10]),
                               ("fallo_en_mm", fallo_en_mm(np.full((1, 4), 3.0), np.zeros((1, 4))), [27**0.5]),
                               ("lejos_de_lo_conocido", [lejos_de_lo_conocido(np.array([0.0, 0.0, 1000.0]), dos_sitios)], [300]),
                               ("parte_que_llega", [parte_que_llega(np.array([1, 1, 2, 4]), 2)], [0.5])]:
        if np.shape(tuyo) != np.shape(debe) or not np.allclose(tuyo, debe):
            print("✘", nombre, "no da lo que debe: repasa su ejercicio")
            fallos += 1

if fallos == 0:
    print("HITO 10.2 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba, y repasa los ejercicios que tengan una ✘")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `(sabe - CENTRO) / ANCHO` | Pone todos los números a la misma escala. Sin esto, los milímetros taparían al cierre, que va de 0 a 1 |
| `sabe[demo < 45]` | Los instantes de las 45 primeras demostraciones |
| `torch.randperm(…).reshape(lotes, lote)` | Baraja las preguntas y las reparte en montones de 64 |
| `np.clip(orden, […], […])` | Un tope de seguridad: ninguna orden sale de la mesa |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Casi todo es de P10.1. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `leer_demos()` | Abre tu archivo de P10.1. Si no está, lo rehace con los trazos de ejemplo |
| `muchas_demos(50, semilla, vuelve=True)` | El programa hace 50 demostraciones buenas, y al acabar cada una vuelve a su sitio y espera |

**Lo que no se ha comprobado.** Si has guardado tus propios trazos en P10.1, los números del apartado 4 no saldrán iguales que los nuestros. Los del apartado 7 sí deberían parecerse, porque no dependen de tu archivo.
'''), md('''
## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| La red no coge casi ninguna en el apartado 7 | Repasa `lo_azul`: si cambias el orden de los tres números, estudia una cosa y luego mira otra |
| Tarda muchísimo | Es normal que una red tarde un minuto. Si son más de tres, cierra otros cuadernos abiertos |
| Una de las tres redes es mucho peor que las otras | Pasa, y es parte de la lección: mismas demostraciones, mismas cuentas, otra semilla |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Clonación de conducta | Aprender a contestar lo mismo que el experto en cada situación |
| Examen de papel | Preguntar por situaciones del experto. No lleva la mano |
| Salirse de lo conocido | Llegar a una situación que no está en ninguna demostración |

**Sigue en C10.2**, el cuaderno de ciencia: por qué un error pequeño, repetido, no se suma. Se multiplica. Y un truco de una línea que ayuda mucho más de lo que parece.
''')]
