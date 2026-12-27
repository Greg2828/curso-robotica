"""El cuaderno P5.3: empujar un cubo decidiendo a cada paso. Un entorno propio en el formato de todos. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import CRISTAL
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

GIMNASIO = '''
# --- Gymnasium: el formato común de los entornos de aprendizaje por refuerzo ---
try:
    import gymnasium
except ModuleNotFoundError:
    !{sys.executable} -m pip install -q --disable-pip-version-check gymnasium==1.4.0
    import gymnasium
from gymnasium.utils.env_checker import check_env

def grabar():
    return foto()[45:240, 130:390]

print("Taller listo. Hay un cubo pegado bajo un cristal.")
'''

P = [md(r'''
# P5.3 · El cubo bajo el cristal

**Etapa 5, mueve cosas. Cuaderno de práctica.** Va después de C5.2.

## Qué vas a hacer hoy

El timbre y el mando eran de un solo gesto: decides, sale como sale, y se acabó. Empujar un cubo hasta una marca no funciona así. Empujas un poco, **miras**, corriges, empujas otro poco. Cada decisión cambia la situación en la que tomarás la siguiente.

Hoy no va a aprender la mano. Hoy vas a construirle el **sitio donde aprenderá** en los próximos ocho temas:

1. Qué necesita saber para decidir: el **estado**.
2. Qué puede hacer: la **acción**.
3. Cómo sabe si va bien: la **recompensa**.

Lo vas a montar en el formato que usan todas las herramientas del mundo para esto, y al final lo examinará un programa que no hemos escrito nosotros. Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es la recompensa?", "La nota de lo que acaba de hacer (P5.1)."),
    ("¿Con qué se convertía «quiero la yema aquí» en ángulos de los motores?", "Con el jacobiano, la tabla de efectos (P3.7)."),
    ("¿Por qué las entradas de una red deben andar cerca de 1?", "Si unas son enormes y otras diminutas, el entrenamiento se atasca (P3.11)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + CRISTAL + GIMNASIO, True), md('''
## 2. La mesa de cristal

Encima de la palma hay una mesa de cristal. Por debajo del cristal, pegado con un imán, un **cubo azul**: no se cae, se queda donde lo dejes, y si lo empujas se desliza. La yema del índice llega hasta él desde abajo, y el ojo lo ve todo desde arriba, a través del cristal.

La **meta** es el círculo naranja. En cada intento, el cubo y la meta salen en sitios distintos.

`mover_yema([delante, lado])` mueve la yema esos milímetros. Mira qué pasa si se mueve al azar.
'''), code('''azar = np.random.default_rng(3)
cubo, meta = repartir(azar)
poner(cubo, meta)
fotos = [grabar()]
for decision in range(DECISIONES):
    mover_yema(azar.uniform(-8, 8, 2), azar)
    fotos.append(grabar())
print("El cubo empezó a", con_coma(distancia(cubo, meta), 0), "mm de la meta, y ha acabado a", con_coma(distancia(mesa.cubo, meta), 0))
mediapy.show_video(fotos, fps=8, width=420)'''), md('''
Los milímetros se cuentan desde el centro del cristal: el primer número, hacia delante; el segundo, hacia el meñique.
'''), md('''
## 3. El estado: lo que hace falta saber

Para decidir el próximo empujoncito, ¿qué necesita saber la mano? Tres cosas, y cada una le llega por un camino distinto:

| Qué | Cómo lo sabe |
|---|---|
| Dónde está su **yema** | Por sus motores: es su cuerpo |
| Dónde está el **cubo** | Por el ojo |
| Dónde está la **meta** | Se lo pides tú |

A esa lista de números se la llama **estado**. Y no da igual cómo se escriba. «El cubo está en 12 y la meta en 20» obliga a restar. «A la meta le faltan 8» ya viene masticado.
'''), *turno('''
Escribe el estado con seis números, en tres parejas. Los dividimos para que anden cerca de 1:

1. de la yema al cubo: `(yema - cubo) / 20`
2. lo que le falta al cubo: `(meta - cubo) / 20`
3. dónde está el cubo en la mesa: `cubo / 40`

`np.concatenate([a, b, c])` pega tres tablas en una.
''', '''def estado(yema, cubo, meta):
    return ...

comprueba(limpio(respuesta_de(estado, np.array([-30.0, 0]), np.array([-10.0, 20]), np.array([10.0, 20])), 2), [-1.0, -1.0, 1.0, 0.0, -0.25, 0.5])
listo_1 = hecho(estado, SALIDA, SALIDA, SALIDA)''', [
    '''    return np.concatenate([(yema - cubo) / 20, (meta - cubo) / 20, cubo / 40])'''],
    "`np.concatenate([(yema - cubo) / 20, (meta - cubo) / 20, cubo / 40])`.",
    "Seis números, y ya está todo. No aparece el color del cubo, ni la hora, ni qué hizo hace tres decisiones. **No hace falta**, y esa es la gracia de un buen estado. En C5.3 verás cómo se comprueba.",
    titulo="Seis números"), md('''
## 4. La acción y la recompensa

**La acción**: dos números entre −1 y 1, cuánto hacia delante y cuánto de lado. Un 1 quiere decir «todo lo que puedo», que son `PASO` = 8 milímetros.
'''), *turno('''
Convierte la acción en milímetros. Primero recórtala, por si alguien pide de más: `np.clip(accion, -1, 1)`. Luego multiplica por `PASO`.
''', '''def en_milimetros(accion):
    return ...

comprueba(limpio(respuesta_de(en_milimetros, np.array([0.5, -3.0]))), [4.0, -8.0])
listo_2 = listo_1 and hecho(en_milimetros, np.ones(2))''', [
    '''    return np.clip(accion, -1, 1) * PASO'''],
    "`np.clip(accion, -1, 1) * PASO`.",
    "¿Por qué no dejarle pedir milímetros directamente? Para que la mano que decide no tenga que saber de unidades, ni pueda pedir un disparate.",
    titulo="Entre −1 y 1"), md('''
**La recompensa**. Podríamos darle un 1 al final, si el cubo queda en la marca. Sería como el timbre: casi todos los intentos valdrían 0. Es mejor ir dando pistas por el camino: **cuánto se ha acercado** el cubo en este paso.
'''), *turno('''
`antes` y `despues` son los milímetros que faltaban antes y después del empujón. Devuelve lo que se ha **acercado**, en centímetros (entre 10). Si se aleja, tiene que salir negativo.
''', '''def premio(antes, despues):
    return ...

comprueba([limpio(respuesta_de(premio, 30, 25)), limpio(respuesta_de(premio, 25, 27))] if hecho(premio, 1, 2) else Ellipsis, [0.5, -0.2])
listo_3 = listo_2 and hecho(premio, 1, 2)''', [
    '''    return (antes - despues) / 10'''],
    "`(antes - despues) / 10`.",
    "Y tiene una propiedad muy bonita: si sumas los premios de todo el intento, los pasos intermedios se cancelan y queda **lo que faltaba al empezar menos lo que falta al acabar**. No se puede engañar yendo y viniendo: lo que ganas al acercarte lo pierdes al alejarte.",
    titulo="Cuánto se ha acercado"), md('''
> **Para recordar:** estado, acción, recompensa. Con esas tres palabras se describe desde una partida de ajedrez hasta un coche que conduce solo.
'''), md('''
## 5. El formato de todos

Hay miles de entornos: juegos, robots, brazos, coches. Y docenas de algoritmos. Para que cualquiera valga con cualquiera, todos se han puesto de acuerdo en una **forma común**, que se llama Gymnasium. Un entorno es una caja con dos botones:

- `reset()`: empieza un intento. Devuelve el estado y una nota suelta (`info`).
- `step(accion)`: haz esto. Devuelve **cinco** cosas, y siempre en este orden:

| | Nombre | Qué dice |
|---|---|---|
| 1 | observación | el estado de ahora |
| 2 | recompensa | la de este paso |
| 3 | terminado | ¿se ha acabado la tarea? (en el ajedrez, jaque mate) |
| 4 | agotado | ¿se ha acabado el **tiempo**? |
| 5 | info | cualquier otra cosa que quieras contar |
'''), *turno('''
Nuestra tarea nunca se acaba por sí misma: aunque el cubo llegue, hay que dejarlo ahí. Así que «terminado» es siempre `False`. Lo que se agota es el tiempo.

Devuelve las cinco cosas en su orden, separadas por comas.
''', '''def lo_que_devuelve(observacion, recompensa, agotado, info):
    return ...

comprueba(respuesta_de(lo_que_devuelve, "lo que ve", 0.5, True, {}), ("lo que ve", 0.5, False, True, {}))
listo_4 = listo_3 and hecho(lo_que_devuelve, 1, 2, 3, 4)''', [
    '''    return observacion, recompensa, False, agotado, info'''],
    "`observacion, recompensa, False, agotado, info`.",
    "¿Para qué distinguir «terminado» de «agotado»? Si te dan jaque mate, no hay futuro. Si se acaba el tiempo, lo había, y no lo has visto. En 5.6 esa diferencia contará.",
    titulo="Cinco cosas y en orden"), md('''
Ahora, la caja entera. No hay que escribir nada: léela, y busca dónde se usa cada función tuya.
'''), code('''class MesaDeCristal(gymnasium.Env):
    """Empujar un cubo hasta una marca, con la yema del índice."""

    def __init__(self, con_ojo=False):
        self.observation_space = gymnasium.spaces.Box(-10, 10, (6,), np.float32)        # seis números
        self.action_space = gymnasium.spaces.Box(-1, 1, (2,), np.float32)               # dos números, de -1 a 1
        self.con_ojo = con_ojo

    def observar(self):
        cubo = cubo_en_la_foto() if self.con_ojo else mesa.cubo
        return np.array(estado(mesa.yema, cubo, mesa.meta), np.float32)

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)                                                        # prepara su azar: self.np_random
        poner(*repartir(self.np_random))
        self.decisiones = 0
        return self.observar(), {}

    def step(self, accion):
        antes = distancia(mesa.cubo, mesa.meta)
        mover_yema(en_milimetros(accion), self.np_random)
        despues = distancia(mesa.cubo, mesa.meta)
        self.decisiones += 1
        return lo_que_devuelve(self.observar(), float(premio(antes, despues)), self.decisiones >= DECISIONES, {"faltan": despues})

listo_5 = listo_4
if listo_5:
    entorno = MesaDeCristal()
    check_env(entorno, skip_render_check=True)
    print("El examinador oficial de Gymnasium da el visto bueno")
    vista, info = entorno.reset(seed=1)
    print("Al empezar:", vista.round(2))
    print("Tras un paso hacia delante:", entorno.step(np.array([1.0, 0.0])))'''), md('''
`check_env` no lo hemos escrito nosotros. Lo usa todo el mundo para comprobar que un entorno cumple: que cada cosa tiene su tipo, que con la misma semilla sale lo mismo, que nada se sale de sus límites. Si no protesta, tu mesa vale para **cualquier** algoritmo de aprendizaje por refuerzo que haya por ahí.

**Buen sitio para parar.**
'''), md('''
## 6. Decidir a cada paso, o de una vez

El bucle de siempre: mirar, decidir, actuar. Y vuelta a empezar. Vamos a darle a la mano una regla sencilla, escrita por nosotros, **solo para probar la mesa**:

- Si la yema está lejos del cubo, acércate a él.
- Si ya lo toca, empuja **hacia la meta**, a pasos cortos.
'''), *turno('''
Falta la dirección del empujón. Del estado que has escrito, la segunda pareja, `estado[2:4]`, es lo que le falta al cubo, dividido entre 20. Multiplícala por 20 para volver a milímetros.
''', '''def regla(estado):
    al_cubo = -estado[0:2] * 20                                  # de la yema al cubo, en milímetros
    if al_cubo[0] > 22:                                          # el cubo aún queda lejos, por delante
        return al_cubo / PASO
    falta = ...
    cuanto = np.linalg.norm(falta)
    if cuanto < 3:                                               # ya está: quieta
        return np.zeros(2)
    return falta / cuanto * min(cuanto, 4) / PASO                # hacia la meta, 4 milímetros como mucho

comprueba(limpio(respuesta_de(regla, np.array([-1.0, 0, 1, 0, 0, 0])), 2) if hecho(regla, np.array([-1.0, 0, 1, 0, 0, 0])) else Ellipsis, [0.5, 0.0])
listo = listo_5 and hecho(regla, np.array([-1.0, 0, 1, 0, 0, 0]))

def intento(entorno, decidir, semilla, fotos=None):
    """Un intento entero. Devuelve lo que falta al final, la suma de premios y las acciones que se hicieron."""
    vista, info = entorno.reset(seed=semilla)
    suma, hechas, agotado = 0, [], False
    while not agotado:
        accion = np.clip(decidir(vista), -1, 1)
        vista, recompensa, terminado, agotado, info = entorno.step(accion)
        suma = suma + recompensa
        hechas.append(accion)
        if fotos is not None:
            fotos.append(grabar())
    return info["faltan"], suma, hechas

if listo:
    def de_memoria(hechas):
        """Repite una lista de acciones, sin mirar."""
        pendientes = list(hechas)
        return lambda vista: pendientes.pop(0)

    al_azar, paso_a_paso, de_una_vez = [], [], []
    sorteo = np.random.default_rng(0)
    for semilla in range(100):
        al_azar.append(intento(entorno, lambda vista: sorteo.uniform(-1, 1, 2), semilla)[0])
        falta, suma, hechas = intento(entorno, regla, semilla)
        paso_a_paso.append(falta)
        entorno.reset(seed=semilla)                              # el mismo cubo y la misma meta…
        entorno.np_random.normal(size=7)                         # …pero otro temblor
        for accion in hechas:
            *_, info = entorno.step(accion)
        de_una_vez.append(info["faltan"])
    for nombre, faltan in [("al azar", al_azar), ("la lista de memoria, sin mirar", de_una_vez), ("mirando a cada paso", paso_a_paso)]:
        print(f"{nombre:<32} deja el cubo a menos de 1 cm {(np.array(faltan) < 10).sum():>3} de cada 100 veces")''', [
    '''    falta = estado[2:4] * 20'''],
    "`estado[2:4] * 20`.",
    "La segunda línea es la que hay que mirar. Son **exactamente** las mismas acciones que la regla hizo mirando, con el mismo cubo y la misma meta. Solo cambia el temblor: medio milímetro en cada paso. Pero se va acumulando, y sin mirar nadie lo corrige. Decidir a cada paso no es un lujo: es lo que arregla los errores de los pasos anteriores.",
    titulo="Una regla de andar por casa"), code('''if listo:
    fotos = []
    falta, suma, _ = intento(entorno, regla, int(np.argmin(paso_a_paso)), fotos)
    print("Un intento bueno: acaba a", con_coma(falta), "mm. Premios:", con_coma(suma, 2))
    mediapy.show_video(fotos, fps=8, width=420)
    fotos = []
    falta, suma, _ = intento(entorno, regla, int(np.argmax(paso_a_paso)), fotos)
    print("El peor: acaba a", con_coma(falta), "mm. Premios:", con_coma(suma, 2))
    mediapy.show_video(fotos, fps=8, width=420)'''), md('''
¿Ves lo que ha pasado en el malo? El cubo se ha ido más allá de la meta. La regla dice «empújalo hacia la meta», que ahora está **detrás**. Así que el dedo retrocede, se separa del cubo, lo ve lejos, vuelve a acercarse… y lo empuja todavía más allá.

Desde donde está, el dedo solo puede alejarlo. Tendría que dar un rodeo, y la regla no lo sabe. Quédate con la idea: aquí hay errores que **ya no tienen arreglo**, y lo inteligente es no llegar a ellos. Verlo venir es el tema 5.4.
'''), md('''
## 7. Lo que ve la mano

Hasta aquí, la posición del cubo nos la ha dado el simulador. Es lo que se suele hacer para practicar deprisa: una foto cuesta unas diez veces más que un paso. Pero de verdad la mano solo tiene su ojo. ¿Cambia mucho la cosa?
'''), code('''if listo:
    azar = np.random.default_rng(7)
    errores = []
    for vez in range(150):
        cubo, yema = azar.uniform([-10, -20], [30, 20]), azar.uniform(-36, 36, 2)
        if distancia(cubo, yema) > 25:
            poner(cubo, [18, 0], yema)
            errores.append(distancia(cubo_en_la_foto(), cubo))
    print("El ojo se equivoca", con_coma(np.mean(errores), 2), "mm de media, y", con_coma(np.max(errores)), "como mucho")
    con_ojo = MesaDeCristal(con_ojo=True)
    empieza = time.time()
    finales = np.array([intento(con_ojo, regla, semilla)[0] for semilla in range(40)])
    print(f"Con el ojo, a menos de 1 cm: {(finales < 10).sum()} de 40. Sin él, los mismos: {(np.array(paso_a_paso[:40]) < 10).sum()} de 40. Tarda {round(time.time() - empieza)} s")
    poner([0, 5], [20, -5])
    imagen = mirar()
    columna, fila = mancha_azul(imagen)
    plt.figure(figsize=(5.4, 4))
    plt.imshow(imagen)
    plt.plot(columna, fila, "+", color="white", markersize=14, markeredgewidth=2)
    plt.xlim(50, 125)
    plt.ylim(70, 5)
    plt.axis("off")
    plt.show()'''), md('''
Medio milímetro largo de error, con una foto de 160 × 120. La cruz es el centro de la mancha azul; de ahí a los milímetros se pasa con los mínimos cuadrados de P3.7.

Fíjate en lo que el cristal nos regala: como el dedo va **por debajo**, nunca tapa el cubo. Con una mesa normal, la propia mano le estorbaría justo al empujar. Eso volverá, y con ganas, en la etapa 6.
'''), md('''
## 8. La mente del robot

Hoy quien decide es una regla nuestra. Hazle las preguntas a la regla:
'''), code('''if listo:
    def cuantas(decidir, veces=60):
        return sum(intento(MesaDeCristal(), decidir, semilla)[0] < 10 for semilla in range(veces))

    print("Tal cual:", cuantas(regla), "de 60")
    print("Si no le dices dónde está la meta (cree que siempre está centrada, 2 cm más allá del cubo):", cuantas(lambda v: regla(np.concatenate([v[:2], [1, 0], v[4:]]))), "de 60")
    print("Si el ojo le desplaza el cubo 1 cm de lado:", cuantas(lambda v: regla(v + np.array([0, -0.5, 0, -0.5, 0, 0.25]))), "de 60")
    TEMBLOR = 2.0
    print("Si la mano tiembla cuatro veces más:", cuantas(regla), "de 60")
    TEMBLOR = 0.5'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Seis números. No percibe si está tocando el cubo ni con cuánta fuerza, y tampoco le ha hecho falta.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Se lo cree todo. Si le engañas con la meta, empuja con la misma decisión hacia donde no es. Y un ojo desviado un centímetro la hunde casi por completo: **un sensor que miente siempre igual es peor que uno que tiembla**, porque el temblor se corrige mirando otra vez, y la mentira no.

**3. ¿Cómo decide?**
Mira, y aplica la regla. No recuerda lo que hizo antes ni piensa en lo que vendrá después. Por eso no ve venir que el cubo se le va a pasar.

**4. ¿Qué ha cambiado dentro al aprender?**
Nada: no ha aprendido. Si repites el intento mil veces, cometerá mil veces el mismo error.

**5. ¿Qué ayuda necesita ahora?**
Saber qué situaciones son **buenas** y cuáles **malas**, aunque el premio aún no se note. Que el cubo esté a un lado del dedo, por ejemplo, no resta nada hoy, y ya es un desastre. Eso es el *valor*, y es el tema 5.4.
'''), md('''
## 9. Dónde está el aprendizaje

Hoy, en ningún sitio, y conviene decirlo. La regla la has escrito tú, y es exactamente lo que este curso **no** quiere hacer. ¿Para qué la hemos escrito, entonces?

- Para probar que la mesa funciona. Si ni una regla sensata mueve el cubo, el fallo está en la mesa, no en el que aprende.
- Para tener una **marca que batir**. Preparando este cuaderno probé otras cinco reglas igual de sensatas, y se quedaron entre 23 y 58 aciertos de cada 100. La tuya es la mejor que encontré. Qué mal se nos da explicar con palabras algo que nuestras manos hacen solas.

En 5.6, una red que empieza sin saber nada la superará. Con esta misma mesa.

**Con un bebé.** Hacia los ocho o nueve meses, un bebé aparta un cojín para coger un juguete: hace una cosa **para poder** hacer otra. Jean Piaget lo consideraba la primera conducta inteligente de verdad. Decidir a cada paso, pensando en el siguiente, es de lo que va este tema.

**Dónde falla la comparación.** El bebé decide qué le importa. A nuestra mano, el estado, las acciones y los premios se los hemos dado hechos. Elegirlos bien es la mitad del trabajo, y la hemos hecho nosotros.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Esta mesa | En 5.5, 5.6, 5.7, 5.8, 5.9, 5.10 y 5.11 |
| Estado, acción y recompensa | En todos los robots que aprendas a entrenar |
| `reset` y `step` | En cualquier programa de refuerzo que encuentres por ahí |
| Premiar el acercarse | En 5.10, cuándo una pista se vuelve una trampa |
'''), md('''
## 10. Hito 5.3

**Un entorno propio, en el formato que usan todas las herramientas.** Tres pruebas: que el examinador oficial lo apruebe, que los premios cuenten la verdad, y que se pueda resolver mejor que al azar.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 6")
    fallos = 1
else:
    try:
        check_env(MesaDeCristal(), skip_render_check=True)
        print("1. El examinador oficial lo aprueba")
    except Exception as error:
        print("1. El examinador oficial protesta:", str(error)[:150], "  ← mal")
        fallos = fallos + 1

    peor = 0
    for semilla in range(500, 520):
        cubo, meta = repartir(np.random.default_rng(np.random.PCG64(semilla)))
        falta, suma, _ = intento(entorno, lambda vista: sorteo.uniform(-1, 1, 2), semilla)
        empezo = distancia(cubo, meta)
        real = distancia(datos.qpos[DONDE_CUBO:DONDE_CUBO + 2] * 1000, meta)
        peor = max(peor, abs(suma - (empezo - real) / 10))
    print("2. La suma de los premios se aparta de los centímetros ganados de verdad en", con_coma(peor, 3), "como mucho", "" if peor < 0.001 else "  ← mal")
    if not peor < 0.001:
        fallos = fallos + 1

    bien = sum(intento(entorno, regla, semilla)[0] < 10 for semilla in range(1000, 1100))
    print("3. Tu regla deja el cubo a menos de 1 cm", bien, "de cada 100 veces (hacen falta 40)", "" if bien >= 40 else "  ← mal")
    if bien < 40:
        fallos = fallos + 1

if fallos == 0:
    print("HITO 5.3 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `class MesaDeCristal(gymnasium.Env)` | Una caja propia que **es** un entorno de Gymnasium: hereda lo que todos tienen en común |
| `super().reset(seed=seed)` | Antes de lo tuyo, haz lo que haría cualquier entorno: preparar el azar |
| `spaces.Box(-1, 1, (2,))` | «Dos números, cada uno entre −1 y 1». Así el algoritmo sabe qué puede pedir |
| `*repartir(...)` | Reparte los dos resultados en los dos primeros huecos de `poner` |
| `*_, info = entorno.step(accion)` | Quédate con el último resultado y olvida los demás |
| `pendientes.pop(0)` | Saca el primero de la lista y lo devuelve |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo es el bloque del cristal:

| Orden | Qué hace |
|---|---|
| `con_cristal(plano)` | El cubo va sobre dos raíles invisibles, con rozamiento |
| `hacer_mapa()` | Con el jacobiano de P3.7, busca la postura del índice para 81 puntos bajo el cristal. Se hace una vez, y luego se mezclan las cuatro más cercanas |
| `poner(cubo, meta)` | Prepara un intento |
| `mover_yema(milimetros, azar)` | Un empujoncito de 40 milésimas de segundo, con medio milímetro de temblor |
| `calibrar_ojo()` | Enseña el cubo en 25 sitios conocidos y ajusta el paso de píxeles a milímetros |

Dos simplificaciones que conviene saber. El cubo **no gira** sobre sí mismo: los raíles se lo impiden. Y la simulación da pasos de 4 milésimas en vez de 2: aquí basta, y va el doble de rápido.

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `check_env` habla de `dtype` | Algo no es `float32`. Suele ser que `estado` devuelve una lista |
| `check_env` dice que no es determinista | Has usado un azar que no es `self.np_random` |
| La regla no toca el cubo | Mira los signos de `estado`: es yema **menos** cubo |
| Empuja hacia el lado contrario | La segunda pareja es meta **menos** cubo |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Estado | Todo lo que hace falta saber para decidir |
| Acción | Lo que puede hacer en cada paso |
| Entorno | La caja que recibe acciones y devuelve estados y recompensas |
| Episodio | Un intento entero, desde `reset` hasta que se acaba |
| Gymnasium | El formato común de los entornos |

**Sigue en C5.3**, el cuaderno de ciencia: por qué con seis números basta, y qué pasa cuando no bastan.
''')]
