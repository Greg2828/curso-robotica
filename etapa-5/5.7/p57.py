"""El cuaderno P5.7: no tirar nada. Memoria de experiencia y SAC. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import CRISTAL, MANOS, PPO, PRACTICA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
import copy

def aciertos(decidir, semilla=999):
    """De 200 intentos nuevos, en cuántos queda el cubo a menos de 1 cm."""
    return int((examen(decidir, 200, semilla) < 10).sum())

print("Taller listo. Lo de P5.5 y P5.6 ya está hecho.")
'''

P = [md(r'''
# P5.7 · No tirar nada

**Etapa 5, mueve cosas. Cuaderno de práctica.** Va después de C5.6.

## Qué vas a hacer hoy

PPO necesitó 4.800 intentos. En el simulador son medio minuto. Con una mano de verdad, a tres segundos por intento, serían **cuatro horas** de reloj sin parar, y un motor quemado.

El derroche está a la vista: cada tanda se exprime diez veces y va a la basura. Hoy la mano **se acuerda de todo**, y repasa recuerdos viejos mientras practica. El algoritmo se llama **SAC**, y es el que se usa cuando los intentos cuestan dinero.

1. Una **memoria** con todo lo que ha pasado.
2. Una red que pone nota a **cada cosa que podrías hacer**, no solo a cada situación.
3. Un truco para que esa red no se crea sus propias fantasías.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Por qué tiraba PPO los datos?", "Porque hablan de lo que la red pensaba entonces, y al cambiar dejan de valer (P5.6)."),
    ("¿Qué eran las notas Q?", "Lo que vale hacer **esto** estando **aquí** (C5.4)."),
    ("¿Cómo se corregían, sin esperar al final?", "Con el premio, más lo que vale, descontado, lo mejor que puedes hacer después (C5.4)."),
    ("¿Dónde guardaba la mano su balbuceo?", "En un álbum: qué hizo y qué pasó (P2.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + CRISTAL + MANOS + PRACTICA + PPO + EXTRA, True), md('''
## 2. Un recuerdo que no caduca

«Con el dedo aquí y el cubo ahí, moví el dedo así, y el cubo se acercó 3 milímetros.»

¿Cuándo deja de ser verdad esa frase? **Nunca.** Da igual quién lo decidiera, y si hoy haría otra cosa. Es un hecho del mundo, no una opinión sobre la mano.

Lo que caduca es la pregunta de PPO: «¿ha salido mejor de lo que suelo hacer?». Si cambiamos la pregunta por «**¿qué vale hacer esto aquí?**», los recuerdos valen para siempre. Esas son las notas Q de C5.4. Entonces cabían en una tabla; hoy las dará una red a la que le entran ocho números, el estado y la acción, y le sale uno.

Un recuerdo son cuatro cosas: lo que vio, lo que hizo, el premio y lo que vio después.
'''), code('''class Memoria:
    """Todo lo que ha pasado, en cuatro tablas: lo que vio, lo que hizo, el premio y lo que vio después."""
    def __init__(self, sitio=100000):
        self.tablas = [torch.zeros(sitio, columnas) for columnas in (6, 2, 1, 6)]
        self.guardados = 0

    def guardar(self, estado, accion, premio, luego):
        hasta = self.guardados + len(estado)
        for tabla, cosa in zip(self.tablas, (estado, accion, premio[:, None], luego)):
            tabla[self.guardados:hasta] = torch.from_numpy(cosa)
        self.guardados = hasta

    def sacar(self, cuales):
        return [tabla[cuales] for tabla in self.tablas]

print("Caben", len(Memoria().tablas[0]), "recuerdos. Ocupan", round(100000 * 15 * 4 / 1e6), "megas: menos que una foto del móvil")'''), *turno('''
Para repasar se cogen 128 recuerdos **sueltos, al azar, de toda la memoria**. `torch.randint(0, tope, (128,))` da 128 números enteros al azar, desde 0 hasta `tope` sin llegar a él. El tope es `guardados`: más allá, las tablas están vacías.
''', '''def cuales_repasar(guardados):
    return ...

elegidos = respuesta_de(cuales_repasar, 500)
comprueba([len(elegidos), bool(elegidos.max() < 500), bool(elegidos.max() > 250)] if hecho(cuales_repasar, 500) else Ellipsis, [128, True, True])
listo_1 = hecho(cuales_repasar, 500)''', [
    '''    return torch.randint(0, guardados, (128,))'''],
    "`torch.randint(0, guardados, (128,))`.",
    "Sueltos y mezclados, y no los últimos. Los recuerdos seguidos se parecen mucho entre sí, y repasar solo los de hoy hace olvidar lo de ayer. Se dice que el cerebro hace algo así mientras duerme: en ratas se ha visto que repiten trozos del recorrido del día, desordenados y a toda velocidad.",
    titulo="Repasar salteado"), md(r'''
## 3. La red que pone nota a todo

La llamaremos *la que puntúa*. ¿Cómo sabe cuánto vale mover el dedo así, estando así? Con la regla de C5.4, un paso y una pregunta:

$$\text{lo que ha salido} = \text{premio} + \gamma \cdot \text{nota de lo que haría después}$$

Fíjate en que «lo que haría después» se le pregunta a la mano **de ahora**, no a la de entonces. Por eso los recuerdos viejos sirven: el hecho es viejo, pero la valoración se rehace con lo que sabe hoy.
'''), *turno('''
Escribe lo que ha salido: el premio, más `PACIENCIA` por `nota_de_despues`.
''', '''def lo_que_ha_salido(premio, nota_de_despues):
    return ...

comprueba(limpio(respuesta_de(lo_que_ha_salido, 0.3, 1.0)), 1.25)
listo_2 = listo_1 and hecho(lo_que_ha_salido, 0.3, 1.0)''', [
    '''    return premio + PACIENCIA * nota_de_despues'''],
    "`premio + PACIENCIA * nota_de_despues`.",
    "La ecuación de Bellman, otra vez. En P5.4 rellenaba una tabla; aquí será la respuesta correcta con la que se entrena una red.",
    titulo="Un paso y una pregunta, otra vez"), md('''
Y aquí hay una trampa. Mira quién contesta a la pregunta: **la misma red** que se está corrigiendo. Es como estudiar con unos apuntes que cambian solos cada vez que los lees. Si se equivoca hacia arriba, su propio error le sube la respuesta correcta, que le sube el error…

El remedio: hacer las preguntas a una **copia lenta** de la red, que la va siguiendo de lejos. En cada paso se acerca solo un 2 %.
'''), *turno('''
Mueve la copia lenta un trocito (`CALMA`) hacia la rápida: la lenta, más `CALMA` por la diferencia `rapida - lenta`.
''', '''CALMA = 0.02

def seguir_de_lejos(lenta, rapida):
    return ...

comprueba(limpio(respuesta_de(seguir_de_lejos, 1.0, 2.0)), 1.02)
listo_3 = listo_2 and hecho(seguir_de_lejos, 1.0, 2.0)
if listo_3:
    rapida = np.cumsum(np.random.default_rng(1).normal(size=400)) / 8
    lenta = [rapida[0]]
    for valor in rapida[1:]:
        lenta.append(seguir_de_lejos(lenta[-1], valor))
    plt.figure(figsize=(7, 2.6))
    plt.plot(rapida, color=GRIS, label="la que aprende")
    plt.plot(lenta, color=AZUL, linewidth=2, label="la copia lenta")
    plt.xlabel("pasos de corrección")
    plt.legend()
    plt.show()''', [
    '''    return lenta + CALMA * (rapida - lenta)'''],
    "`lenta + CALMA * (rapida - lenta)`.",
    "Es la corrección con paso pequeño de C5.4, usada para otra cosa. La copia no se entera de los sustos; solo de hacia dónde va la cosa.",
    titulo="La copia lenta"), md('''
## 4. La que hace: nota alta, y sin volverse previsible

¿Y quién decide? Otra red, como siempre. Pero ahora lo tiene fácil: para saber si una acción es buena no hace falta probarla. Se le pregunta a la que puntúa, y se camina hacia donde la nota suba. Es la cuesta de C3.3, y esta vez **sí** se ve, porque quien pone la nota es una red y se le puede hacer `backward`.

Queda un detalle, y es el que da la S de SAC (*soft*, suave). En P5.5 elegiste el atrevimiento a mano, 0,25, después de que yo probara varios. Con 0,6 no aprendía nada fino. ¿Y si lo decidiera **ella**, en cada situación?

La red dará cuatro números: dos ideas y dos anchuras. Y para que no se haga la cobarde demasiado pronto, se le da un pequeño **premio por seguir sorprendiéndose** a sí misma: `GUSTO` por la sorpresa de lo que hace.
'''), *turno('''
Lo que la red quiere **subir** es la nota más `GUSTO` por la sorpresa. Como los optimizadores bajan, devuelve eso con un menos delante, y la media: `-(...).mean()`.
''', '''GUSTO = 0.01

def error_de_la_que_hace(notas, sorpresas):
    return ...

comprueba(limpio(float(respuesta_de(error_de_la_que_hace, torch.tensor([1.0, 2.0]), torch.tensor([100.0, 0.0])))) if hecho(error_de_la_que_hace, torch.ones(2), torch.ones(2)) else Ellipsis, -2.0)
listo = listo_3 and hecho(error_de_la_que_hace, torch.ones(2), torch.ones(2))''', [
    '''    return -(notas + GUSTO * sorpresas).mean()'''],
    "`-(notas + GUSTO * sorpresas).mean()`.",
    "Donde la nota es muy distinta según lo que hagas, manda la nota y la red se vuelve precisa. Donde da igual, manda el gusto, y sigue probando cosas. Atreverse sale gratis justo donde no cuesta nada.",
    titulo="El gusto por la sorpresa"), md('''
**Buen sitio para parar.**
'''), md('''
## 5. Montarlo

El orden, en cada paso de las 32 manos: moverse, guardar los recuerdos, y **ocho repasos** de 128 recuerdos sueltos. En cada repaso se corrigen las dos redes y la copia lenta da su pasito.
'''), code('''def red_de(entran, salen):
    return torch.nn.Sequential(torch.nn.Linear(entran, 64), torch.nn.ReLU(), torch.nn.Linear(64, 64), torch.nn.ReLU(), torch.nn.Linear(64, salen))

def actuar(hace, estados):
    """Lo que haría en cada estado, con su azar, y lo que se sorprende de hacerlo."""
    ideas, anchuras = hace(estados).chunk(2, dim=1)                                  # cuatro números: dos ideas y dos anchuras
    campana = torch.distributions.Normal(ideas, anchuras.clamp(-4, 0.5).exp())
    cruda = campana.rsample()                                                        # al azar, pero dejando pasar la corrección hacia atrás
    accion = torch.tanh(cruda)                                                       # siempre entre -1 y 1
    sorpresa = -(campana.log_prob(cruda) - torch.log(1 - accion ** 2 + 1e-6)).sum(axis=1)
    return accion, sorpresa

def politica_sac(hace):
    """Para examinarla: solo la idea, sin azar."""
    def decidir(estados):
        with torch.no_grad():
            return torch.tanh(hace(torch.from_numpy(estados))[:, :2]).numpy()
    return decidir

def puntuar(puntua, estados, acciones):
    return puntua(torch.cat([estados, acciones], axis=1))[:, 0]

def sac(semilla, tandas=25, al_acabar_cada_tanda=None):
    """Entrena de cero, acordándose de todo. Devuelve la que hace, la que puntúa y la memoria."""
    torch.manual_seed(semilla)
    hace, puntua, manos, memoria = red_de(6, 4), red_de(8, 1), Manos(32, semilla), Memoria()
    with torch.no_grad():
        hace[4].weight.mul_(0.01)                            # al nacer no propone nada…
        hace[4].bias.copy_(torch.tensor([0.0, 0.0, -1.4, -1.4]))                     # …y se atreve como en P5.5: exp(-1.4) es 0,25
    copia_lenta = copy.deepcopy(puntua)
    paso_hace, paso_puntua = torch.optim.Adam(hace.parameters(), lr=0.001), torch.optim.Adam(puntua.parameters(), lr=0.001)
    for tanda in range(tandas):
        manos.empezar(range(32))
        for paso in range(DECISIONES):
            estado = manos.estado()
            with torch.no_grad():
                accion = actuar(hace, torch.from_numpy(estado))[0].numpy()
            premio = manos.mover(accion)
            memoria.guardar(estado, accion, premio, manos.estado())
            for repaso in range(8 if tanda >= 2 else 0):     # las dos primeras tandas, solo juntar recuerdos
                vio, hizo, gano, luego = memoria.sacar(cuales_repasar(memoria.guardados))
                with torch.no_grad():
                    haria, sorpresa = actuar(hace, luego)
                    salio = lo_que_ha_salido(gano[:, 0], puntuar(copia_lenta, luego, haria) + GUSTO * sorpresa)
                paso_puntua.zero_grad()
                ((puntuar(puntua, vio, hizo) - salio) ** 2).mean().backward()
                paso_puntua.step()
                haria, sorpresa = actuar(hace, vio)
                paso_hace.zero_grad()
                error_de_la_que_hace(puntuar(puntua, vio, haria), sorpresa).backward()
                paso_hace.step()
                with torch.no_grad():
                    for lenta, rapida in zip(copia_lenta.parameters(), puntua.parameters()):
                        lenta.copy_(seguir_de_lejos(lenta, rapida))
        if al_acabar_cada_tanda:
            al_acabar_cada_tanda(tanda + 1, politica_sac(hace))
    return hace, puntua, memoria

if listo:
    curva_sac, curva_ppo = [(0, 1)], [(0, 1)]
    empieza = time.time()
    hace, puntua, memoria = sac(0, 25, lambda tanda, decidir: tanda % 5 == 0 and curva_sac.append((32 * tanda, aciertos(decidir))))
    print(f"SAC: {25 * 32} intentos en {round(time.time() - empieza)} segundos. Aciertos: {curva_sac[-1][1]} de 200. Recuerdos guardados: {memoria.guardados}")
    empieza = time.time()
    ppo(0, 100, 10, lambda tanda, red: tanda % 10 == 0 and curva_ppo.append((32 * tanda, aciertos(politica(red)))))
    print(f"PPO: {100 * 32} intentos en {round(time.time() - empieza)} segundos. Aciertos: {curva_ppo[-1][1]} de 200")
    plt.figure(figsize=(7, 3.2))
    plt.plot(*np.array(curva_sac).T, "o-", color=VERDE, linewidth=2, label="SAC: se acuerda de todo")
    plt.plot(*np.array(curva_ppo).T, "o-", color=AZUL, linewidth=2, label="PPO: usa cada tanda y la tira")
    plt.axhline(160, linestyle="--", color=GRIS, label="la marca de 5.6: 8 de cada 10")
    plt.xlabel("intentos")
    plt.ylabel("aciertos de 200")
    plt.legend()
    plt.show()
else:
    print("Haz antes los cuatro «Tu turno»")'''), md('''
La raya verde sube casi en vertical. A los 500 intentos ya está donde PPO llega después de 2.000.

Pero mira también el reloj. SAC ha tardado **más** segundos, con cuatro veces menos intentos: se pasa el rato repasando. No hay uno mejor que otro. Hay una pregunta: **¿qué te sale caro?** En un simulador los intentos son casi gratis, y gana PPO. Con una mano de verdad lo caro es el intento, y pensar sale barato: gana SAC.
'''), md('''
## 6. Quitar piezas

Lo de P5.6: una pieza fuera, lo demás igual. Quince tandas cada vez.
'''), code('''if listo:
    entera = curva_sac[3][1]
    print("Entera:                                     ", entera, "de 200")
    de_verdad = cuales_repasar
    cuales_repasar = lambda guardados: torch.randint(max(0, guardados - 800), guardados, (128,))
    print("Olvidando todo menos la última tanda:       ", aciertos(politica_sac(sac(0, 15)[0])), "de 200")
    cuales_repasar = de_verdad
    CALMA = 1.0
    print("Sin copia lenta (se pregunta a sí misma):   ", aciertos(politica_sac(sac(0, 15)[0])), "de 200")
    CALMA = 0.02'''), md('''
Sin la copia lenta se hunde del todo: tres aciertos de 200. Es la pieza que lo sostiene, y no se ve desde fuera. Lo repetí con otras semillas: con una se quedó a medias, y con otra, a cero.

Olvidar también cuesta, aunque menos de lo que quizá esperabas. Con otras tres semillas y algo más de práctica, olvidando salieron 66, 72 y 82 aciertos de cada 100, y recordando, entre 86 y 94.
'''), md('''
## 7. Lo que ve la mano
'''), code('''if listo:
    finales = []
    for semilla in range(40):
        azar = np.random.default_rng(semilla)
        cubo, meta = repartir(azar)
        poner(cubo, meta, SALIDA)
        for paso in range(DECISIONES):
            visto = cubo_en_la_foto()
            estado = np.concatenate([(mesa.yema - visto) / 20, (mesa.meta - visto) / 20, visto / 40]).astype(np.float32)
            mover_yema(PASO * politica_sac(hace)(estado[None])[0], azar)
        finales.append(distancia(mesa.cubo, mesa.meta))
    print(f"Decidiendo con el ojo: a menos de 1 cm, {(np.array(finales) < 10).sum()} de 40")
    print(f"Con una mano de verdad, a 3 segundos por intento: SAC, {round(800 * 3 / 60)} minutos practicando; PPO, {round(4800 * 3 / 60)}")'''), md('''
Cuarenta minutos contra cuatro horas. Con esa diferencia se decide si un proyecto se puede hacer con un robot de verdad o no.
'''), md('''
## 8. La mente del robot

La que puntúa contesta a algo que ninguna red anterior sabía: «¿y si hicieras **esto otro**?». Le preguntamos por todas las acciones posibles, en tres situaciones.
'''), code('''if listo:
    rejilla = np.linspace(-1, 1, 21)
    acciones = torch.tensor([(delante, lado) for delante in rejilla[::-1] for lado in rejilla[::-1]], dtype=torch.float32)
    fig, cuadros = plt.subplots(1, 3, figsize=(12, 3.8))
    for cuadro, (texto, yema, cubo, meta) in zip(cuadros, [
            ("detrás del cubo, meta delante", (-20, 0), (0, 0), (20, 0)),
            ("detrás del cubo, meta a un lado", (-20, 0), (0, 0), (12, 15)),
            ("el cubo ya está en la meta", (0, 0), (20, 0), (20, 0))]):
        yema, cubo, meta = np.array(yema), np.array(cubo), np.array(meta)
        estado = torch.from_numpy(np.concatenate([(yema - cubo) / 20, (meta - cubo) / 20, cubo / 40]).astype(np.float32))
        with torch.no_grad():
            notas = puntuar(puntua, estado.repeat(len(acciones), 1), acciones).numpy()
            idea, anchura = hace(estado[None])[0].chunk(2)
        dibujo = cuadro.imshow(notas.reshape(21, 21), extent=(1, -1, -1, 1), cmap="viridis")
        fig.colorbar(dibujo, ax=cuadro, fraction=0.045)
        delante, lado = torch.tanh(idea).numpy()
        cuadro.plot(lado, delante, "o", color=ROJO, markersize=9)
        cuadro.set_title(texto, fontsize=10)
        cuadro.set_xlabel("lado")
        cuadro.set_ylabel("hacia delante")
        cuadro.grid(False)
        print(f"{texto:<33} atrevimiento {con_coma(anchura.clamp(-4, 0.5).exp()[0].item(), 2)} hacia delante y {con_coma(anchura.clamp(-4, 0.5).exp()[1].item(), 2)} de lado; entre la mejor y la peor acción hay {con_coma(notas.max() - notas.min(), 2)} cm")
    plt.tight_layout()
    plt.show()'''), md('''
Amarillo, buena nota; azul oscuro, mala. El punto rojo es lo que elige.

**1. ¿Qué percibe y qué se le escapa?**
Los mismos seis números. Pero ahora, además, ve **el abanico de lo que podría hacer**, y cuánto se juega en cada cosa.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
En el tercer dibujo, con el cubo ya en la meta, lo amarillo va desde quedarse quieta hasta echarse atrás, y ella elige **retroceder**. Seguir empujando vale menos. Nadie se lo ha dicho: el premio de apartarse es cero. Lo que ha aprendido es que quedarse pegada al cubo es un riesgo.

**3. ¿Cómo decide?**
La que hace apunta a la zona amarilla sin mirar el mapa entero. No siempre da con el punto más alto, pero cae en la parte buena.

**4. ¿Qué ha cambiado dentro al aprender?**
Mira los atrevimientos. Empezó con 0,25 en todo. Ahora es muy atrevida hacia delante, donde pasarse un poco da igual, porque ya corregirá, y muy precisa de lado, donde un error saca el dedo del cubo. **Ha descubierto sola dónde hay que tener cuidado.** En P5.5 ese número lo puse yo, igual para las dos cosas.

**5. ¿Qué ayuda necesita ahora?**
Que alguien compruebe sus notas. Son lo que ella **cree**, y nada le asegura que sea verdad en los sitios donde ha estado poco.
'''), md('''
## 9. Dónde está el aprendizaje

Ahora está en tres sitios: en la que hace, en la que puntúa y en la **memoria**. Borra las dos redes y guarda la memoria: podrías volver a entrenarlas sin mover la mano. Borra la memoria y guarda las redes: la mano sabrá hacerlo, pero no podrá replantearse nada.

**Con un cerebro.** También nosotros parecemos tener dos maneras: una memoria rápida, que guarda episodios sueltos casi a la primera, y otra lenta, que va sacando de ellos las costumbres. Esa idea de los años noventa, la de los *sistemas de aprendizaje complementarios*, es una de las que inspiraron esta clase de algoritmos.

**Dónde falla la comparación.** Nuestra memoria es una tabla perfecta: cada recuerdo está intacto y todos valen igual. La nuestra, la de las personas, se inventa trozos, guarda mejor lo que nos asustó y se reescribe cada vez que la usamos.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Aprender con pocos intentos | En 5.11, con la mitad todavía |
| La memoria de experiencia | En la etapa 7, con objetos que se rompen o se gastan |
| Aprender de recuerdos de otro | Más adelante, cuando la mano aprenda viendo demostraciones |
| Elegir entre PPO y SAC | En cualquier proyecto: ¿qué es lo caro, el intento o el cálculo? |
'''), md('''
## 10. Hito 5.7

**Iguala a PPO con menos intentos.** La marca de PPO era 8 de cada 10, y necesitó 4.800 intentos. Una mano nueva, con SAC, tiene que llegar con **800**. Y para que se vea la diferencia, a PPO le damos los mismos 800. Tarda cerca de un minuto.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 4")
    fallos = 1
else:
    con_sac = aciertos(politica_sac(sac(57)[0]), 2026)
    con_ppo = aciertos(politica(ppo(57, 25)[0]), 2026)
    print(f"Con 800 intentos: SAC, {con_sac} de 200 (hacen falta 160); PPO, {con_ppo}", "" if con_sac >= 160 else "  ← mal")
    fallos = int(con_sac < 160) + int(con_sac <= con_ppo)

if fallos == 0:
    print("HITO 5.7 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `copy.deepcopy(puntua)` | Una copia de verdad, con sus propios mandos |
| `hace(estados).chunk(2, dim=1)` | Parte las cuatro columnas en dos y dos |
| `campana.rsample()` | Un número al azar de la campana, sin cortar el camino de vuelta de `backward` |
| `lambda tanda, decidir: ...` | Una función pequeña, sin nombre. Aquí, «cada cinco tandas, examínala y apunta» |
| `torch.log(1 - accion ** 2 + 1e-6)` | Al pasar por `tanh`, los valores se aprietan cerca de 1 y −1. Esto lo tiene en cuenta en la sorpresa |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo es el bloque de P5.6, con `ppo(semilla, tandas)` ya montado.

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Se queda en 0 aciertos | Mira la copia lenta: si se mueve de golpe, las notas se disparan |
| Tarda muchísimo | Son 4.600 repasos. En una Raspberry Pi 5, menos de un minuto; no hace falta GPU |
| Sube, baja y vuelve a subir | Es normal: las notas van cambiando mientras aprende |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Memoria de experiencia | Todos los recuerdos, para repasarlos salteados. En los libros, *replay buffer* |
| La que puntúa | La red Q: cuánto vale hacer esto estando aquí |
| Copia lenta | *Target network*: a quien se le hacen las preguntas |
| SAC | *Soft actor-critic*: memoria, la que puntúa, la que hace y el gusto por la sorpresa |

**Sigue en C5.7**, el cuaderno de ciencia: por qué se puede aprender el camino recto viendo andar a alguien que va dando tumbos.
''')]
