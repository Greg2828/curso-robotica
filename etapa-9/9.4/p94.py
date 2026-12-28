"""El cuaderno P9.4: una sola red para el cajón, la puerta, la manilla y la tapa; el mecanismo es el maestro; olvidar y repasar. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun7 import COGIDAS
from comun8 import BRAZO, LLEGAR, PIEZAS, VIAJAR
from comun9 import CAJON, MECANISMOS, PUERTA, TARRO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- PyTorch. En Colab ya viene; en la Raspberry se instala la versión para procesador ---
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
# P9.4 · Una sola cabeza para todo

**Etapa 9, usa mecanismos. Cuaderno de práctica.** Va después de C9.3.

## Qué vas a hacer hoy

En esta etapa la mano ha aprendido a abrir un cajón, una puerta y un tarro. Pero con **tres programas distintos**, escritos aparte. Si mañana le ponemos delante un grifo, no sabe ni por dónde empezar.

Tú no tienes una cabeza para los cajones y otra para las puertas. Hoy, ella tampoco: **una sola red** para los cuatro mecanismos (la manilla cuenta aparte), para abrir **y** para cerrar.

El camino:

1. Practica en su imaginación, con cientos de mecanismos de mentira.
2. Nadie le dice la respuesta: se la enseña el propio mecanismo.
3. Comparas una red para todo con cuatro redes separadas.
4. Le enseñas las cosas **de una en una**, y verás qué desastre. Y cómo se arregla.
5. Lo prueba con la mano, sin haber tocado antes ni un cajón con esa red.

Hay seis «✏ Tu turno», y el último está en el hito. Calcula dos horas, y hay un buen sitio para parar a la mitad.
'''), recuerda([
    ("¿Cómo supo la mano por dónde salía la guía del cajón?", "Se dejó llevar un poco, y el camino que hizo se lo enseñó (P9.1)."),
    ("¿Qué es la memoria de experiencia?", "Guardar los intentos antiguos y volver a aprender de ellos, en vez de tirarlos (P5.7)."),
    ("¿Por qué practicó con cubos de muchos pesos, y no con uno?", "Para que le valga con el de verdad, que no será exactamente como ninguno (P6.3)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + COGIDAS + PIEZAS + CAJON + PUERTA + TARRO + MECANISMOS + EXTRA, True), md('''
## 2. Cuatro caminos

Un cajón, una puerta, una manilla y una tapa parecen cosas muy distintas. Pero las cuatro hacen lo mismo: **solo dejan ir por un camino**. Lo que cambia es la forma del camino.

La mano se puede mover de cinco maneras: hacia atrás, de lado, hacia arriba, ladearse y girar. Las tres primeras van en milímetros. Las otras dos, en grados. Así que un camino es una lista de sitios, y cada sitio, **cinco números**.

Imaginamos muchos mecanismos a la vez, sin dedos ni brazo: la mano va atada al suyo con un muelle.
'''), *turno('''
La mano **quiere** estar en `orden`, y el mecanismo solo la deja estar en `esta`. El muelle se estira, y eso es lo que nota la muñeca. Es la ley del muelle de C1.5: `dureza * (orden - esta)`.
''', '''def fuerza_que_nota(dureza, orden, esta):
    return ...

comprueba(limpio(respuesta_de(fuerza_que_nota, 2.0, 15.0, 10.0)) if hecho(fuerza_que_nota, 2.0, 15.0, 10.0) else Ellipsis, 10.0)
listo_1 = hecho(fuerza_que_nota, 2.0, 15.0, 10.0)
if listo_1:
    fig, cuadros = plt.subplots(1, 4, figsize=(13, 3))
    for cual, (cuadro, (n, m)) in enumerate(zip(cuadros, [(1, 0), (1, 0), (1, 2), (4, 2)])):
        varios = Imaginados(np.full(12, cual), np.random.default_rng(4))
        caminos = np.array([varios.camino(np.full(12, va)) for va in np.linspace(0, HASTA[cual], 20)])
        for uno in range(12):
            cuadro.plot(caminos[:, uno, n], caminos[:, uno, m], color=AZUL, alpha=0.6)
        cuadro.set_title(f"doce ejemplos de {NOMBRES[cual]}", fontsize=10)
        cuadro.set_xlabel(MANERAS[n] + (" (grados)" if n > 2 else " (mm)"))
        cuadro.set_ylabel(MANERAS[m] + " (mm)")
    plt.tight_layout()
    plt.show()''', [
    '''    return dureza * (orden - esta)'''],
    "`dureza * (orden - esta)`.",
    """Cada raya es un mecanismo distinto. Los cajones van rectos, cada uno hacia su lado. Las puertas se curvan, a izquierda o a derecha. La manilla baja mientras va de lado. Y la tapa sube despacito mientras gira.

Son dibujos de mentira, sencillos. Falta el rozamiento de los dedos, el temblor del brazo y mil cosas más. Al final verás si aun así le sirven.""",
    titulo="El muelle entre la mano y la cosa"), md('''
## 3. El maestro es el mecanismo

La red tiene que contestar **hacia dónde tirar**, con cinco números. ¿De dónde sacamos la respuesta buena, para enseñársela?

No hace falta que se la dé nadie. La mano tira hacia algún sitio, casi siempre mal. Y el mecanismo se mueve **por donde puede**. Ese movimiento es la respuesta. Tiras torcido de un cajón, y el cajón te dice: «era por aquí».

Primero lo probamos así, sin más: que aprenda a copiar **cualquier movimiento** que haya conseguido.
'''), code('''def red_nueva(semilla):
    torch.manual_seed(semilla)
    return nn.Sequential(nn.Linear(14, 64), nn.Tanh(), nn.Linear(64, 64), nn.Tanh(), nn.Linear(64, 5))

def ficha_de(cual):
    return np.tile([1.0, 0, 0, 0], (len(cual), 1))           # de momento, para ella todo son cajones. En el apartado 4 lo cambias tú

def lo_que_sabe(cuales, fuerza, ultimo, pide, lado, dile=True):
    """Lo que entra en la red, 14 números: qué mecanismo es (4), qué fuerza nota (3), hacia dónde se movió la última vez (5), qué se le pide, y de qué lado va la manilla."""
    return np.column_stack([ficha_de(cuales) * dile, fuerza / 10, ultimo, pide, np.where(cuales == 2, lado, 0) * dile])

def preguntar(red, sabe):
    with torch.no_grad():
        flecha = red(torch.tensor(sabe, dtype=torch.float32)).numpy()
    return flecha / (np.linalg.norm(flecha, axis=1, keepdims=True) + 1e-9)

def practicar(red, cuales, azar, tantea=0.0, pide=None, leccion=None, dile=True, pasos=45):
    """Muchos intentos imaginados a la vez. Devuelve lo que sabía en cada paso, la lección que le dio el mecanismo, y cuáles han salido bien."""
    n = len(cuales)
    pide = azar.choice([1.0, -1.0], n) if pide is None else np.full(n, float(pide))                 # 1, abrir; -1, cerrar
    varios, fuerza, ultimo = Imaginados(cuales, azar), np.zeros((n, 3)), np.zeros((n, 5))
    varios.va = np.where(pide > 0, 0, HASTA[cuales])
    esta, sabia, lecciones = varios.camino(varios.va), [], []
    for paso in range(pasos):
        sabia.append(lo_que_sabe(cuales, fuerza, ultimo, pide, varios.lado, dile))
        flecha = preguntar(red, sabia[-1])
        flecha = flecha + tantea * azar.normal(size=(n, 5)) * (azar.random((n, 1)) < 0.5)                         # a veces prueba algo raro...
        flecha = np.where(azar.random((n, 1)) < 0.4 * tantea, -flecha, flecha)                                    # ...o justo lo contrario
        fuerza = varios.mover(esta + 12 * flecha / np.linalg.norm(flecha, axis=1, keepdims=True))
        antes, esta = esta, varios.camino(varios.va)
        largo, lejos = np.linalg.norm(esta - antes, axis=1, keepdims=True), np.linalg.norm(esta, axis=1, keepdims=True)
        ultimo = np.where(largo > 0.8, (esta - antes) / (largo + 1e-9), 0)
        lecciones.append(ultimo if leccion is None else leccion(ultimo, lejos > np.linalg.norm(antes, axis=1, keepdims=True)))
    for paso in range(pasos - 2, -1, -1):                    # si en ese paso no se movió, la lección es la del siguiente que sí
        lecciones[paso] = np.where(np.any(lecciones[paso] != 0, axis=1, keepdims=True), lecciones[paso], lecciones[paso + 1])
    sabia, lecciones = np.concatenate(sabia), np.concatenate(lecciones)
    vale = np.any(lecciones != 0, axis=1)
    bien = np.where(pide > 0, varios.va >= HASTA[cuales], varios.va <= 0.04 * HASTA[cuales]) & (varios.mayor < 30)
    return sabia[vale], lecciones[vale], bien

def ajustar(red, motor, sabia, lecciones, azar, veces=60):
    """La red aprende a contestar lo que dicen las lecciones (P3.5)."""
    for vez in range(veces):
        unos = azar.integers(len(sabia), size=512)
        falla = ((red(torch.tensor(sabia[unos], dtype=torch.float32)) - torch.tensor(lecciones[unos], dtype=torch.float32)) ** 2).sum(dim=1).mean()
        motor.zero_grad()
        falla.backward()
        motor.step()

def nota(red, pide=1, dile=True, cuantos=300, semilla=900):
    """De cada 100, cuántos abre (o cierra) de cada mecanismo. Siempre los mismos, y ninguno de los que practica."""
    return np.array([round(100 * practicar(red, np.full(cuantos, cual), np.random.default_rng(semilla + cual), pide=pide, dile=dile)[2].mean()) for cual in range(4)])

if listo_1:
    azar, red, junta = np.random.default_rng(0), red_nueva(0), []
    motor = torch.optim.Adam(red.parameters(), 2e-3)
    for vuelta in range(8):
        sabia, lecciones, _ = practicar(red, np.zeros(400, int), azar, tantea=0.6 * (1 - vuelta / 8) + 0.1, pide=1)
        junta = (junta + [(sabia, lecciones)])[-6:]
        ajustar(red, motor, *map(np.concatenate, zip(*junta)), azar)
    print(f"Copiando cualquier movimiento, abre {nota(red)[0]} de cada 100 cajones")
    varios = Imaginados(np.zeros(1, int), np.random.default_rng(5))
    fuerza, ultimo, esta = np.zeros((1, 3)), np.zeros((1, 5)), np.zeros((1, 5))
    print("Un cajón, paso a paso. Está abierto:", end=" ")
    for paso in range(12):
        fuerza = varios.mover(esta + 12 * preguntar(red, lo_que_sabe(np.zeros(1, int), fuerza, ultimo, [1.0], varios.lado)))
        antes, esta = esta, varios.camino(varios.va)
        ultimo = (esta - antes) / max(np.linalg.norm(esta - antes), 1e-9)
        print(round(varios.va[0]), end=" ")
    print("milímetros")'''), md('''
Cero. Y mira los milímetros: 7, 0, 8, 0, 8, 0. **Abre, cierra, abre, cierra.**

Es gracioso, porque ha aprendido algo de verdad: por dónde va la guía. No fuerza nada, va recta por su sitio. Pero ha copiado los movimientos de ida y también los de vuelta. Nadie le ha dicho qué queremos. Sabe moverse por la guía y no sabe **para qué**.

Así que a la red hay que darle un dato más: **qué se le pide**. Un 1 si es abrir, y un −1 si es cerrar.
'''), *turno('''
Cuando la mano se aleja de donde empezó, estaba **abriendo**. Cuando se acerca, estaba cerrando, y para abrir habría que ir justo al revés: con el signo cambiado.
`np.where(se_aleja, movimiento, -movimiento)`: si se aleja, el movimiento tal cual; si no, el contrario.
''', '''def hacia_abrir(movimiento, se_aleja):
    return ...

prueba = np.array([[1.0, 0.0], [-0.8, -0.6]]), np.array([[True], [False]])
comprueba(np.round(respuesta_de(hacia_abrir, *prueba), 1).tolist() if hecho(hacia_abrir, *prueba) else Ellipsis, [[1.0, 0.0], [0.8, 0.6]])
listo_2 = listo_1 and hecho(hacia_abrir, *prueba)

def aprender(red, cuales, vueltas, azar, viejas=None, cuantos=400, dile=True, al_acabar=None):
    """Practica y ajusta, `vueltas` veces. `cuales`: los mecanismos que practica. `viejas`: lecciones de antes, para repasar. Devuelve la red y las lecciones nuevas."""
    motor, junta = torch.optim.Adam(red.parameters(), 2e-3), []
    for vuelta in range(vueltas):
        sabia, lecciones, _ = practicar(red, azar.choice(cuales, cuantos), azar, 0.6 * (1 - vuelta / vueltas) + 0.1, leccion=hacia_abrir, dile=dile)
        al_reves = sabia * np.where(np.arange(14) == 12, -1, 1)                                     # la misma situación, pidiéndole lo contrario
        junta = (junta + [(np.concatenate([sabia, al_reves]), np.concatenate([lecciones * sabia[:, 12:13], lecciones * al_reves[:, 12:13]]))])[-6:]
        nuevas = tuple(map(np.concatenate, zip(*junta)))
        ajustar(red, motor, *(nuevas if viejas is None else para_estudiar(nuevas, viejas, azar)), azar)
        if al_acabar is not None:
            al_acabar(red)
    return red, nuevas

if listo_2:
    azar, empieza = np.random.default_rng(0), time.time()
    del_cajon, _ = aprender(red_nueva(0), [0], 8, azar)
    print(f"Sabiendo qué se le pide: abre {nota(del_cajon)[0]} de cada 100 cajones, y cierra {nota(del_cajon, pide=-1)[0]}. Ha tardado {round(time.time() - empieza)} segundos")''', [
    '''    return np.where(se_aleja, movimiento, -movimiento)'''],
    "`np.where(se_aleja, movimiento, -movimiento)`.",
    """De cero a cien. Y abre **y** cierra, con la misma red: solo cambia un número de los catorce que le entran.

Fíjate en el truco, porque es de los buenos. Un movimiento «malo», hacia dentro, no se tira a la basura: es una lección perfecta de cómo se **cierra**. Ningún intento es un fracaso si te preguntas para qué habría servido. Se llama aprender **con metas**.

Y en ningún momento le hemos dicho por dónde salía la guía. Se lo han dicho los cajones.""",
    titulo="¿Abrir o cerrar?"), md('''
## 4. Cuatro cabezas, o una

Ahora, los cuatro mecanismos. Primero con **cuatro redes separadas**: cada una practica solo lo suyo, y es la mejor en lo suyo. Y después, con **una sola** que lo practica todo mezclado.

La red única tiene que saber qué tiene delante. Se lo dice el ojo, con cuatro números: todos cero menos uno.
'''), *turno('''
`np.eye(4)` es una tabla de 4 por 4 con unos en la diagonal. La fila `cual` es justo lo que buscas: `np.eye(4)[cual]`.
''', '''def ficha_de(cual):
    return ...

comprueba(numeros(respuesta_de(ficha_de, 2)) if hecho(ficha_de, 2) else Ellipsis, [0.0, 0.0, 1.0, 0.0])
listo_3 = listo_2 and hecho(ficha_de, 2)

def fila(titulo, abre, cierra):
    print(f"{titulo:<26}", "".join(f"{f'{a} y {c}':>13}" for a, c in zip(abre, cierra)))

if listo_3:
    azar = np.random.default_rng(1)
    separadas = [aprender(red_nueva(cual), [cual], 8, azar)[0] for cual in range(4)]
    unica, _ = aprender(red_nueva(9), range(4), 8, azar, cuantos=1600)                             # las mismas prácticas que las cuatro juntas
    a_ciegas, _ = aprender(red_nueva(9), range(4), 8, azar, cuantos=1600, dile=False)
    print("De cada 100, abre y cierra:", "".join(f"{nombre:>13}" for nombre in NOMBRES))
    fila("cuatro redes separadas", [nota(red)[cual] for cual, red in enumerate(separadas)], [nota(red, -1)[cual] for cual, red in enumerate(separadas)])
    fila("una sola", nota(unica), nota(unica, -1))
    fila("una, sin decirle cuál es", nota(a_ciegas, dile=False), nota(a_ciegas, -1, dile=False))''', [
    '''    return np.eye(4)[cual]'''],
    "`np.eye(4)[cual]`.",
    """La única empata con las cuatro en todo: no ha perdido nada por saber de todo. Y ha practicado lo mismo que las cuatro juntas, ni más ni menos.

La última fila es más curiosa. A esa no le decimos ni qué tiene delante ni de qué lado va la manilla. El cajón, la puerta y la tapa le salen casi igual: le basta con tirar un poco y **notar** qué pasa. Pero la manilla solo la abre 3 veces de cada 100. Claro: para saber que es una manilla, y hacia dónde va, tendría que moverla. Y para moverla tendría que saberlo antes. Ahí lo que le cuentan el ojo y el tanteo no es un lujo.""",
    titulo="La ficha del mecanismo"), md('''
**Buen sitio para parar.**

## 5. Olvidar

Hemos hecho una cosa que en la vida no pasa: practicar los cuatro mecanismos **mezclados**. Lo normal es aprender de uno en uno. Hoy cajones; mañana, puertas; el jueves, manillas.

Pues hagámoslo así. La misma red, un mecanismo detrás de otro. Y al acabar cada uno, examen de los cuatro.
'''), code('''def cuadricula(tabla, titulo, cuadro):
    cuadro.imshow(tabla, cmap="Greens", vmin=0, vmax=130)
    for fila_, valores in enumerate(tabla):
        for columna, valor in enumerate(valores):
            cuadro.text(columna, fila_, round(valor), ha="center", va="center", fontsize=11)
    cuadro.set_xticks(range(4), NOMBRES)
    cuadro.set_yticks(range(len(tabla)), [f"tras aprender {nombre}" for nombre in NOMBRES][:len(tabla)])
    cuadro.set_title(titulo, fontsize=10)
    cuadro.grid(False)

if listo_3:
    cuantos_cajones = lambda red: 100 * practicar(red, np.zeros(100, int), np.random.default_rng(900), pide=1)[2].mean()
    azar, olvidadiza, tabla, cajones = np.random.default_rng(2), red_nueva(9), [], []
    for cual in range(4):
        olvidadiza, _ = aprender(olvidadiza, [cual], 8, azar, al_acabar=lambda red: cajones.append(cuantos_cajones(red)))
        tabla.append(nota(olvidadiza))
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 3.4))
    cuadricula(np.array(tabla), "de uno en uno: cuántos abre, de cada 100", cuadros[0])
    cuadros[1].plot(range(1, 33), cajones, "o-", color=ROJO)
    for cual in range(4):
        cuadros[1].axvspan(8 * cual + 0.5, 8 * cual + 8.5, color=GRIS, alpha=0.08 + 0.1 * (cual % 2))
        cuadros[1].text(8 * cual + 4.5, 108, NOMBRES[cual], ha="center", fontsize=9)
    cuadros[1].set_ylim(-5, 118)
    cuadros[1].set_xlabel("vuelta de práctica")
    cuadros[1].set_title("cuántos CAJONES abre, mientras aprende lo demás", fontsize=10)
    plt.tight_layout()
    plt.show()
    print("Tras aprenderlo todo de uno en uno:", *[f"{nombre} {valor}" for nombre, valor in zip(NOMBRES, tabla[-1])], sep="   ")'''), md('''
Lee la tabla de arriba abajo. Aprende el cajón: 100. Aprende la puerta, y el cajón sigue bien. Aprende la manilla… y el cajón se hunde. Al acabar, el cajón y la puerta están a **cero**.

Y a la derecha se ve lo deprisa que pasa. En **dos vueltas** de practicar manillas, pasa de abrir 100 cajones a abrir 14. No se le va borrando con el tiempo, como a ti: se lo borra lo siguiente que aprende. Tiene nombre: **olvido catastrófico**.

Hay una cosa buena escondida arriba. Con solo cajones, ya abre 100 puertas de cada 100, sin haber visto ninguna. Vuelve en el apartado 6.
'''), code('''if listo_3:
    print("Delante de un cajón cerrado, que ya se mueve hacia atrás. ¿Hacia dónde dice que hay que tirar?")
    print(f"{'':<26}", "".join(f"{manera:>14}" for manera in MANERAS))
    ya_va = lo_que_sabe(np.zeros(1, int), np.zeros((1, 3)), np.array([[1.0, 0, 0, 0, 0]]), [1.0], [1])
    for nombre, red in [("la que lo mezcló todo", unica), ("la olvidadiza", olvidadiza)]:
        print(f"{nombre:<26}", "".join(f"{con_coma(parte, 2):>14}" for parte in preguntar(red, ya_va)[0]))'''), md('''
La que lo mezcló todo dice «hacia atrás», y ya está. La olvidadiza quiere **darle vueltas al cajón**, como si fuera la tapa de un tarro, que es lo último que ha aprendido.

No se ha vaciado. Es que todo lo que sabe está en los **mismos números**. Para aprender a girar tapas hay que mover esos números, y nadie estaba mirando qué pasaba mientras con los cajones. En C9.4 lo verás con una red tan pequeña que cabe en un papel.
'''), *turno('''
El remedio ya lo conoces de P5.7: no tirar las lecciones viejas. Cada vez que estudia algo nuevo, **mitad y mitad**: `cuantas` lecciones nuevas y otras tantas viejas.
Junta las dos listas, una detrás de otra: `np.concatenate([nuevas, viejas])`.
''', '''def mezclar(nuevas, viejas):
    return ...

prueba = np.array([[1.0], [2.0]]), np.array([[7.0]])
comprueba(numeros(respuesta_de(mezclar, *prueba).flatten()) if hecho(mezclar, *prueba) else Ellipsis, [1.0, 2.0, 7.0])
listo_4 = listo_3 and hecho(mezclar, *prueba)

def para_estudiar(nuevas, viejas, azar, cuantas=20000):
    """Mitad de lecciones nuevas y mitad de viejas, tomando igual de cada mecanismo que ya sabía."""
    unas = azar.integers(len(nuevas[0]), size=cuantas)
    otras = [(sabia[elige], lecciones[elige]) for sabia, lecciones in viejas for elige in [azar.integers(len(sabia), size=cuantas // len(viejas))]]
    return [mezclar(nuevas[parte][unas], np.concatenate([otra[parte] for otra in otras])) for parte in range(2)]

if listo_4:
    azar, aplicada, libreta, con_repaso = np.random.default_rng(2), red_nueva(9), [], []
    for cual in range(4):
        aplicada, nuevas = aprender(aplicada, [cual], 8, azar, viejas=libreta or None)
        guarda = azar.integers(len(nuevas[0]), size=1000)                                           # de cada mecanismo guarda solo mil lecciones
        libreta.append((nuevas[0][guarda], nuevas[1][guarda]))
        con_repaso.append(nota(aplicada))
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 3.2))
    cuadricula(np.array(tabla), "de uno en uno, sin repasar", cuadros[0])
    cuadricula(np.array(con_repaso), "de uno en uno, repasando", cuadros[1])
    plt.tight_layout()
    plt.show()
    print(f"Guarda {sum(len(sabia) for sabia, _ in libreta)} lecciones. Ha tenido, en total, unas {con_coma(4 * 8 * 400 * 45 * 2 / 1e6)} millones")''', [
    '''    return np.concatenate([nuevas, viejas])'''],
    "`np.concatenate([nuevas, viejas])`.",
    """Con el repaso no se le olvida nada: todo a 100. Y no le ha hecho falta guardarlo todo: 4000 lecciones, de más de un millón. Con un puñado de recuerdos basta, si los repasa **mientras** aprende lo nuevo.

Es lo que haces tú cuando repasas el tema 1 mientras estudias el 5. Y se cree que el cerebro hace algo parecido por la noche: mientras duermes, vuelve a pasar cosas del día y las mezcla con lo que ya sabías.

Mira que la manilla y la tapa siguen a cero, o casi, hasta que le llega su turno. El repaso no adelanta nada. Solo protege.""",
    titulo="Mitad y mitad"), md('''
## 6. La mente del robot: ¿cuatro cajones en la cabeza?

La red única lleva dentro 64 neuronas en la última capa. ¿Tendrá unas para los cajones y otras para las puertas, o las usa todas para todo?

Le enseñamos muchas situaciones de cada mecanismo y apuntamos qué hacen sus neuronas. Como 64 números no se pueden dibujar, los resumimos en dos, como en P4.6.
'''), code('''if listo_4:
    azar, dentro, de_cual = np.random.default_rng(6), [], []
    for cual in range(4):
        sabia, _, _ = practicar(unica, np.full(60, cual), azar)
        with torch.no_grad():
            dentro.append(unica[:4](torch.tensor(sabia[azar.integers(len(sabia), size=400)], dtype=torch.float32)).numpy())
    todo = np.concatenate(dentro)
    _, _, ejes = np.linalg.svd(todo - todo.mean(axis=0), full_matrices=False)
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 3.8))
    for cual, color in enumerate([AZUL, VERDE, "#c08a00", ROJO]):
        cuadros[0].plot(*((dentro[cual] - todo.mean(axis=0)) @ ejes[:2].T).T, ".", color=color, alpha=0.4, label=NOMBRES[cual])
    cuadros[0].legend(fontsize=8)
    cuadros[0].set_title("lo que pasa dentro de la red, resumido en dos números", fontsize=10)
    trabaja = np.array([grupo.std(axis=0) for grupo in dentro])                                    # cuánto se mueve cada neurona con cada mecanismo
    trabaja = trabaja / trabaja.max()
    cuadros[1].imshow(trabaja[:, np.argsort(trabaja.argmax(axis=0))], cmap="Greens", aspect="auto", vmin=0, vmax=1)
    cuadros[1].set_yticks(range(4), NOMBRES)
    cuadros[1].set_xlabel("las 64 neuronas")
    cuadros[1].set_title("cuánto trabaja cada neurona con cada mecanismo", fontsize=10)
    cuadros[1].grid(False)
    plt.tight_layout()
    plt.show()
    compartidas = (trabaja > 0.2).sum(axis=0)
    print("Neuronas que trabajan con los cuatro:", int((compartidas == 4).sum()), "| con tres:", int((compartidas == 3).sum()), "| con dos:", int((compartidas == 2).sum()), "| con uno:", int((compartidas == 1).sum()))'''), md('''
A la izquierda, cada punto es un instante. Busca el azul y el verde: **el cajón y la puerta caen en el mismo sitio**. Nadie le ha dicho que se parezcan. Lo ha descubierto ella: en los dos hay que tirar hacia atrás y dejarse llevar. Por eso, con solo cajones, ya sabía abrir puertas. La manilla y la tapa están aparte, cada una por su lado.

Y hay dos grupos de cada: uno a la izquierda y otro a la derecha. Son **abrir y cerrar**.

A la derecha se ve por qué se olvida. Las filas del cajón y de la puerta son casi iguales. Y hay 24 neuronas, de 64, que trabajan con **los cuatro** mecanismos. Solo 8 son de uno solo. No hay un cajón en la cabeza para cada cosa: está todo encima de todo. Eso le permite aprovechar lo que ya sabe, y es también lo que hace que se le borre. Son las dos caras de lo mismo.
'''), md('''
## 7. Lo que ve la mano: ahora, de verdad

Bueno, de verdad no: en el simulador, con su brazo, sus dedos y sus rozamientos. Pero esta red **nunca ha estado aquí**. Todo lo que sabe lo ha aprendido imaginando rayas.

El ojo hace una cosa: decir **qué tiene delante**, que son los cuatro números de la ficha. A partir de ahí la mano no mira. Nota la fuerza y sabe hacia dónde se ha movido. En P9.2, la mano tanteaba la manilla para saber su lado; aquí se lo damos ya sabido.
'''), *turno('''
Le decimos lo mismo de siempre: si pesa, más despacio. Con menos de 12 newtons, el paso entero, 5 milímetros. Con más, en proporción: con 24, la mitad.
`5 * min(1, 12 / fuerza)`.
''', '''def cuanto_avanza(fuerza):
    return ...

comprueba([limpio(respuesta_de(cuanto_avanza, f)) for f in [6.0, 12.0, 24.0]] if hecho(cuanto_avanza, 6.0) else Ellipsis, [5.0, 5.0, 2.5])
listo = listo_4 and hecho(cuanto_avanza, 6.0)

def con_la_mano(red, lado, pide, azar, vistas=None):
    """La red mueve la mano, paso a paso, hasta abrir o cerrar lo que ha agarrado. Devuelve si lo ha conseguido, cuánto se ha movido y la fuerza más grande."""
    cual, ultimo, mayor = np.array([MONTADO]), np.zeros(5), 0
    esta, fuerza = donde_y_fuerza(azar)
    for paso in range(110):
        flecha = preguntar(red, lo_que_sabe(cual, fuerza[None], ultimo[None], [pide], [lado]))[0]
        llega = mandar(esta + cuanto_avanza(max(1, np.linalg.norm(fuerza))) * flecha, vistas if paso % 2 == 0 else None)
        antes, (esta, fuerza) = esta, donde_y_fuerza(azar)
        largo, mayor = np.linalg.norm(esta - antes), max(mayor, np.linalg.norm(fuerza))
        ultimo = (esta - antes) / largo if largo > 0.8 else np.zeros(5)
        va = cuanto_va(esta)
        acabado = va >= HASTA[MONTADO] if pide > 0 else va <= max(4, 0.06 * HASTA[MONTADO])
        if acabado or not llega or mayor > 60:
            break
    return acabado and mayor < TOPES[MONTADO], va, mayor

if listo:
    vistas = []
    for cual in range(4):
        montar_mecanismo(cual)
        azar = np.random.default_rng(94)
        lado = agarrar(azar)
        bien, va, mayor = con_la_mano(unica, lado, 1, azar, vistas)
        print(f"{NOMBRES[cual]:<8} {'abierto' if bien else 'NO'}: {round(va)} {'milímetros' if cual < 2 else 'grados'}, con {round(mayor)} N como mucho", end="")
        if cual in (0, 2):
            bien, va, mayor = con_la_mano(unica, lado, -1, azar, vistas)
            print(f". Y lo cierra: {'sí' if bien else 'no'}, con {round(mayor)} N", end="")
        print()
    mediapy.show_video(vistas, fps=12, width=420)''', [
    '''    return 5 * min(1, 12 / fuerza)'''],
    "`5 * min(1, 12 / fuerza)`.",
    """Funciona. Una red que solo había visto rayas de mentira mueve una mano con dieciséis motores, y abre las cuatro cosas. Y cierra el cajón y la manilla.

La puerta dice NO, y conviene mirarlo: la ha abierto entera, pero en un momento ha hecho 34 newtons, y el límite es 30. En el hito verás si es lo normal.

¿Por qué le sirven unas rayas? Porque no se ha aprendido **un** camino. Ha aprendido a preguntarse, en cada paso, por dónde le dejan ir. Eso vale aquí y allí. Lo que falta en las rayas (los dedos, el temblor) no cambia la pregunta.

Dos cosas no las hemos conseguido. Cerrar la **tapa** le salió mal 6 veces de 15: a medio camino hace demasiada fuerza, y no sabemos bien por qué. Y la **puerta** se le queda entornada, a un centímetro: ahí topa el pestillo, y tendría que girar la manilla a la vez. Por eso el hito pide abrir con la mano, y cerrar, solo en la imaginación.""",
    titulo="Si pesa, más despacio"), md('''
| Pregunta | Respuesta, con lo que has visto hoy |
|---|---|
| ¿Qué percibe y qué se le escapa? | Qué mecanismo es, la fuerza, y hacia dónde se ha movido. No ve la guía, ni la bisagra, ni la rosca |
| ¿Qué cree sobre su cuerpo y su entorno? | Que un cajón y una puerta son casi lo mismo. Y que una manilla y una tapa, no |
| ¿Cómo decide? | Una flecha de cinco números en cada paso. Y la prisa, según lo que pese |
| ¿Qué ha cambiado al aprender? | Unos 5400 números, los mismos para todo. Por eso lo nuevo pisa lo viejo |
| ¿Qué ayuda necesita ahora? | Que alguien le diga qué mecanismo es, de qué lado va la manilla y qué se le pide |

## 8. Dónde está el aprendizaje

En los números de la red, y todos juntos. No se puede señalar cuáles son «los del cajón».

La respuesta buena no la ha puesto nadie: la ha dado cada mecanismo, al moverse. Lo que sí hemos puesto nosotros es la **manera de preguntar**: cinco maneras de moverse, una orden de abrir o cerrar, y el repaso.

**Con una persona.** Quien sabe abrir cajones abre también puertas correderas, persianas y maletas sin que nadie le enseñe. Y si te vas un año a un país con otras cerraduras, al volver no has olvidado las de tu casa.

**Dónde falla la comparación.** Justo en eso último. A ti lo nuevo no te borra lo viejo de golpe. A ella sí, en dos vueltas, si no repasa. Cómo lo evita el cerebro es una pregunta todavía abierta.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Aprovechar lo que ya sabe para algo nuevo | En 9.5, el siguiente: un mecanismo que no ha visto nunca |
| Que la orden sea un dato más que entra en la red | En 10.8, donde la orden es una frase |
| Repasar para no olvidar | Siempre que un robot aprenda algo **después** de estar trabajando |
'''), md('''
## 9. Hito 9.4

**Una sola red, tan buena como las cuatro separadas.** Con mecanismos nuevos: mil imaginados de cada, para abrir y para cerrar, sin quedarse más de 5 puntos por debajo en ninguno. La que aprendió de uno en uno, repasando, tiene que seguir abriendo por lo menos 80 de cada 100 de todos. Y con la mano, cinco de cada: hacen falta 16 de 20. Tarda unos minutos.
'''), *turno('''
`una` y `otras` son las notas, una por mecanismo. ¿Está la única a 5 puntos o menos en **todas**? `np.all(una >= otras - 5)`.
''', '''def iguala(una, otras):
    return ...

comprueba([bool(respuesta_de(iguala, np.array(a), np.array([90, 100]))) for a in ([88, 95], [99, 94])] if respuesta_de(iguala, np.zeros(2), np.zeros(2)) is not ... else Ellipsis, [True, False])
listo_hito = listo and respuesta_de(iguala, np.zeros(2), np.zeros(2)) is not ...''', [
    '''    return np.all(una >= otras - 5)'''],
    "`np.all(una >= otras - 5)`.",
    "En la segunda prueba, la media de la única gana: 96,5 contra 95. Pero en una de las dos cosas se queda 6 puntos por debajo. Una media buena puede esconder algo que ha dejado de saber hacer, y hoy justo buscamos eso.",
    titulo="Todas, no la media"), code('''fallos = 0
if not listo_hito:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 9")
    fallos = 1
else:
    print("Imaginados, de cada 100:", "".join(f"{nombre:>10}" for nombre in NOMBRES))
    for pide, verbo in [(1, "abre"), (-1, "cierra")]:
        una = nota(unica, pide, cuantos=1000, semilla=9400)
        otras = np.array([nota(red, pide, cuantos=1000, semilla=9400)[cual] for cual, red in enumerate(separadas)])
        print(f"   {verbo:<7} la única      ", "".join(f"{valor:>10}" for valor in una))
        print(f"   {verbo:<7} las separadas ", "".join(f"{valor:>10}" for valor in otras))
        fallos += not (iguala(una, otras) and np.all(una >= 80))
    recuerda_ = nota(aplicada, 1, cuantos=1000, semilla=9400)
    print(f"   abre    la que repasó  ", "".join(f"{valor:>10}" for valor in recuerda_))
    fallos += not np.all(recuerda_ >= 80)
    en_total = 0
    for cual in range(4):
        montar_mecanismo(cual)
        salen = []
        for vez in range(5):
            azar = np.random.default_rng(9400 + 10 * cual + vez)
            salen.append(con_la_mano(unica, agarrar(azar), 1, azar))
        en_total += sum(bien for bien, _, _ in salen)
        print(f"Con la mano, {NOMBRES[cual]:<8} {sum(bien for bien, _, _ in salen)} de 5. Fuerza más grande, {round(max(mayor for _, _, mayor in salen))} N")
    print(f"En total, {en_total} de 20 (hacen falta 16)")
    fallos += en_total < 16

if fallos == 0:
    print("HITO 9.4 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `cuantos_cajones = lambda red: …` | Una función corta, de una sola línea |
| `np.linalg.svd(…)` | Busca los dos ejes en los que más se separan los puntos, para poder dibujarlos |
| `sabia * np.where(np.arange(14) == 12, -1, 1)` | Cambia de signo solo el dato número 12: lo que se le pide |
| `libreta or None` | Si la libreta está vacía, es como no tener nada que repasar |
| `(junta + [...])[-6:]` | Añade lo último y se queda con las seis últimas vueltas |

## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `Imaginados(cuales, azar)` | Muchos mecanismos de mentira a la vez, cada uno con su camino, su roce y su dureza |
| `montar_mecanismo(cual)` | Monta el puesto con ese mecanismo, en el simulador |
| `agarrar(azar)` | Pone uno cualquiera y lo agarra. La puerta, además, la entreabre como en P9.2 |
| `mandar(orden)` | Lleva la mano a esos cinco números, contados desde donde agarró |
| `donde_y_fuerza(azar)` | Dónde está la mano, en esos cinco números, y qué fuerza nota |

**Lo que no está en la imaginación.** Los dedos no resbalan, el brazo no tiembla y la muñeca nota la fuerza sin retraso. Lo compensamos con dureza y roce distintos en cada uno, como en P6.3, y con pasos cortos en la mano: 5 milímetros en vez de 12. Con pasos de 8 abría las puertas a tirones, y se pasaba de fuerza la mitad de las veces.

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Abre 0 cajones después del ejercicio 2 | Va y viene, o hace lo contrario. Repasa `hacia_abrir`: el signo menos va cuando **no** se aleja |
| La red única va mal en todo | Repasa `ficha_de` |
| Con repaso también se olvida | Repasa `mezclar`: tienen que entrar las nuevas **y** las viejas |
| Con la mano se pasa de fuerza | Repasa `cuanto_avanza`: a más fuerza, paso más corto |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Aprender con metas | Que lo que se le pide sea un dato más. *Goal-conditioned* |
| Aprender varias tareas | Una sola red para todas. *Multi-task learning* |
| Olvido catastrófico | Al aprender lo nuevo, lo viejo se borra de golpe. *Catastrophic forgetting* |
| Repaso | Mezclar lecciones viejas con las nuevas. *Rehearsal* o *replay* |

**Sigue en C9.4**, el cuaderno de ciencia: por qué se olvida, con una red que cabe en un papel.
''')]
