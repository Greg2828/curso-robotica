"""El cuaderno P5.6: PPO, pieza a pieza. Una red que hace y otra que opina. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import CRISTAL, MANOS, PRACTICA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def resumen(texto, finales):
    print(f"{texto}: distancia que se queda en medio, {con_coma(np.median(finales))} mm; a menos de 1 cm, {(finales < 10).sum()} de {len(finales)}")

print("Taller listo. Lo de P5.5 ya está hecho.")
'''

P = [md(r'''
# P5.6 · La que hace y la que opina

**Etapa 5, mueve cosas. Cuaderno de práctica.** Va después de C5.5.

## Qué vas a hacer hoy

La red de P5.5 aprendió a empujar mirando. Pero de lado se quedaba corta, y cada tanda se usaba una vez y a la basura.

Hoy montas **PPO**, el algoritmo con el que aprenden a andar casi todos los robots que ves en los vídeos. Asusta por el nombre, y son dos piezas nuevas puestas encima de lo que ya tienes:

1. Una segunda red que **opina**: «desde aquí, lo normal es sacar tanto». Son los valores de P5.4, pero sin casillas.
2. Un **tope**: exprimir cada tanda muchas veces, sin dejar que la red cambie demasiado de golpe.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es el valor de una situación?", "Lo bien que se puede acabar desde ella (P5.4)."),
    ("¿Qué nota se le pone a cada decisión?", "Lo que vino después, descontado (P5.5)."),
    ("¿Por qué restar la media a las notas?", "Porque un 18 es bueno o malo según lo normal. Las opiniones salen mucho menos ruidosas (C5.5)."),
    ("¿Cuál es la fórmula general del gradiente de política?", "Nota por menos el logaritmo de la probabilidad de lo que hizo (C5.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + CRISTAL + MANOS + PRACTICA + EXTRA, True), md('''
## 2. Primera pieza: la que opina

Dos intentos. En uno, el cubo sale a 1 cm de la meta; en otro, a 3. En los dos la mano lo acerca 1 cm. ¿Lo han hecho igual de bien? No. En el primero no se podía hacer más. En el segundo se ha quedado a un tercio del camino.

En C5.5 comparabas cada nota con **la media de todas**. Es injusto: hay situaciones fáciles y difíciles. Lo suyo es comparar con **lo normal en esa situación**. Y «lo normal desde aquí» ya tiene nombre: es el valor.

En P5.4 el valor era una lista de 240 números. Aquí no hay casillas, así que lo dirá una red: entran los seis números, sale **uno**. A la que decide la llamaremos *la que hace*, y a esta, *la que opina*. En los libros son el **actor** y el **crítico**.

A la diferencia entre la nota que sacaste y la que se esperaba se la llama **ventaja**.
'''), *turno('''
Escribe la ventaja: lo que ha salido menos lo que se esperaba.
''', '''def ventaja(nota, opinion):
    return ...

comprueba([limpio(respuesta_de(ventaja, 1.0, 1.0)), limpio(respuesta_de(ventaja, 1.0, 3.0))] if hecho(ventaja, 1.0, 1.0) else Ellipsis, [0.0, -2.0])
listo_1 = hecho(ventaja, 1.0, 1.0)''', [
    '''    return nota - opinion'''],
    "`nota - opinion`.",
    "La misma nota, un 1, es «lo normal» en el primer intento y una decepción en el segundo.",
    titulo="Mejor de lo esperado"), md('''
¿Y cómo aprende a opinar? Como en P3.5, que esto sí es aprender con respuestas: la respuesta correcta es la nota que salió. Ve miles de situaciones con su nota, y acaba prediciendo la media de las parecidas.
'''), code('''def aprender_a_opinar(opina, optimizador, estados, notas, vueltas=4):
    """Ajusta la red que opina a las notas que han salido de verdad."""
    for vuelta in range(vueltas):
        for lote in torch.randperm(len(estados)).chunk(4):
            optimizador.zero_grad()
            ((opina(estados[lote])[:, 0] - notas[lote]) ** 2).mean().backward()
            optimizador.step()

print("Lista para opinar.")'''), md(r'''
## 3. Segunda pieza: exprimir, pero con tope

Ayer, cada tanda daba para cuatro pasos de corrección, y se tiraba. ¿Por qué no dar cuarenta? Porque esas pruebas hablan de lo que la red pensaba **cuando las hizo**. Tras unos cuantos pasos, la red ya es otra, y seguir empujando con noticias viejas es conducir mirando el retrovisor.

La solución de PPO es medir cuánto ha cambiado, y parar a tiempo. Para cada decisión guardada se pregunta: **¿cuántas veces más probable es ahora que cuando la hice?**

- Si sale 1, la red piensa lo mismo que entonces.
- Si sale 1,5, la haría un 50 % más a menudo.
- Si sale 0,5, la mitad.
'''), *turno('''
Es una división de probabilidades. Pero lo que se guarda son sus logaritmos, y ahí dividir se vuelve **restar**. Resta `ahora - entonces` y deshaz el logaritmo con `torch.exp(...)`.
''', '''def cuantas_veces_mas(ahora, entonces):
    return ...

comprueba([limpio(float(respuesta_de(cuantas_veces_mas, torch.log(torch.tensor(a)), torch.log(torch.tensor(b))))) for a, b in [(0.2, 0.2), (0.3, 0.2), (0.1, 0.2)]] if hecho(cuantas_veces_mas, torch.zeros(1), torch.zeros(1)) else Ellipsis, [1.0, 1.5, 0.5])
listo_2 = listo_1 and hecho(cuantas_veces_mas, torch.zeros(1), torch.zeros(1))''', [
    '''    return torch.exp(ahora - entonces)'''],
    "`torch.exp(ahora - entonces)`.",
    "Tres casos: igual que antes, un 50 % más y la mitad. A este número lo llamaremos el **cociente**.",
    titulo="Cuántas veces más probable"), md(r'''
Ahora, el tope. Lo que se gana con cada decisión es `cociente * ventaja`: si la ventaja es buena, conviene subir el cociente. Pero **solo hasta 1,2**. A partir de ahí no se gana más. Y si la ventaja es mala, conviene bajarlo, pero solo hasta 0,8.

Se escribe con dos cuentas, y te quedas con la **peor**:

- la normal: `cociente * ventajas`
- la recortada: `cociente.clamp(1 - TOPE, 1 + TOPE) * ventajas`, donde `clamp` no deja que el cociente se salga de ese margen.
'''), *turno('''
Devuelve la peor de las dos, decisión a decisión: `torch.min(la_normal, la_recortada)`.
''', '''TOPE = 0.2

def ganancia(cociente, ventajas):
    return ...

comprueba([limpio(float(respuesta_de(ganancia, torch.tensor(c), torch.tensor(v)))) for c, v in [(1.1, 1.0), (2.0, 1.0), (0.3, -1.0), (2.0, -1.0)]] if hecho(ganancia, torch.ones(1), torch.ones(1)) else Ellipsis, [1.1, 1.2, -0.8, -2.0])
listo_3 = listo_2 and hecho(ganancia, torch.ones(1), torch.ones(1))
if listo_3:
    cocientes = torch.linspace(0, 2, 200)
    plt.figure(figsize=(7, 3))
    plt.plot(cocientes, ganancia(cocientes, torch.ones(200)), color=VERDE, linewidth=2, label="salió mejor de lo esperado")
    plt.plot(cocientes, ganancia(cocientes, -torch.ones(200)), color=ROJO, linewidth=2, label="salió peor de lo esperado")
    plt.axvspan(1 - TOPE, 1 + TOPE, color=GRIS, alpha=0.2)
    plt.xlabel("cociente: cuántas veces más probable que entonces")
    plt.ylabel("ganancia")
    plt.legend()
    plt.show()''', [
    '''    return torch.min(cociente * ventajas, cociente.clamp(1 - TOPE, 1 + TOPE) * ventajas)'''],
    "`torch.min(cociente * ventajas, cociente.clamp(1 - TOPE, 1 + TOPE) * ventajas)`.",
    "La red quiere subir por las rayas. La verde sube hasta 1,2 y se queda llana: **ya no hay premio por seguir cambiando**, así que deja de empujar. La roja es llana por debajo de 0,8. Pero mira la roja a la derecha: si algo malo se ha vuelto más probable, no hay tope que valga, y el castigo sigue entero para que vuelva.",
    titulo="La peor de las dos"), md('''
> **Para recordar:** PPO no busca el cambio más grande. Busca el más grande **del que se puede fiar**.

## 4. Montarlo

Una tanda de PPO, en orden:

1. Las 32 manos hacen un intento.
2. Se ponen las notas, y la que opina dice lo que esperaba. De ahí, las ventajas.
3. Se apunta lo probable que era cada decisión: es el «entonces».
4. Diez vueltas a los mismos datos, con el tope puesto.
5. La que opina aprende de las notas nuevas.
'''), *turno('''
Falta el paso 2: las ventajas. Usa tu función, con las `notas` y las `opiniones`.
''', '''def parecido(hace, estados, acciones):
    """El logaritmo de lo probable que es cada acción para esa red (quitando constantes, como en C5.5)."""
    return -((hace(estados) - acciones) ** 2).sum(axis=1) / (2 * ATREVIMIENTO ** 2)

def ppo(semilla, tandas=150, vueltas=10, con_opinion=True):
    """Entrena de cero a las dos redes. Devuelve la que hace, la que opina y el premio medio de cada tanda."""
    hace, manos, marcha = red_nueva(semilla), Manos(32, semilla), []
    opina = capas(6, 1)
    paso_hace, paso_opina = torch.optim.Adam(hace.parameters(), lr=0.002), torch.optim.Adam(opina.parameters(), lr=0.002)
    for tanda in range(tandas):
        estados, acciones, premios = una_tanda(hace, manos)
        marcha.append(premios.sum(axis=0).mean())
        notas = lo_que_vino_despues(premios)
        estados, acciones, notas = [torch.tensor(cosa).flatten(0, 1) for cosa in (estados, acciones, notas)]
        with torch.no_grad():
            opiniones = opina(estados)[:, 0] if con_opinion else torch.zeros(len(notas))
            entonces = parecido(hace, estados, acciones)
        ventajas = ...
        if ventajas is ...:
            return Ellipsis
        ventajas = (ventajas - ventajas.mean()) / (ventajas.std() + 0.001)           # en desviaciones, como siempre
        for vuelta in range(vueltas):
            for lote in torch.randperm(len(estados)).chunk(4):
                cociente = cuantas_veces_mas(parecido(hace, estados[lote], acciones[lote]), entonces[lote])
                paso_hace.zero_grad()
                (-ganancia(cociente, ventajas[lote]).mean()).backward()              # el menos: los optimizadores bajan
                torch.nn.utils.clip_grad_norm_(hace.parameters(), 1.0)
                paso_hace.step()
        aprender_a_opinar(opina, paso_opina, estados, notas)
    return hace, opina, np.array(marcha)

listo = listo_3 and ppo(0, 1, 1) is not Ellipsis
comprueba(len(ppo(0, 1, 1)) if listo else Ellipsis, 3)
if listo:
    empieza = time.time()
    hace, opina, marcha = ppo(0)
    despues = examen(politica(hace))
    print(f"{150 * 32} intentos en {round(time.time() - empieza)} segundos")
    resumen("PPO", despues)
    plt.figure(figsize=(7, 3))
    plt.plot(marcha, ".", color=GRIS, label="cada tanda")
    plt.plot(np.arange(5, 150, 10), marcha.reshape(15, 10).mean(axis=1), "o-", color=AZUL, label="de diez en diez")
    plt.xlabel("tanda")
    plt.ylabel("centímetros que acerca el cubo")
    plt.legend()
    plt.show()
    mediapy.show_video(pelicula(politica(hace), 5), fps=8, width=420)''', [
    '''        ventajas = ventaja(notas, opiniones)'''],
    "`ventaja(notas, opiniones)`.",
    "Más de 9 de cada 10, desde una red que no sabía nada. En P5.3, tu regla escrita a mano, la mejor de las seis que probé, se quedaba en 7 de cada 10 (saliendo, eso sí, de 9 milímetros más lejos). Mira el vídeo: el dedo se corre un poco hacia un lado para que el cubo se vaya hacia el otro. Eso no se lo ha explicado nadie.",
    titulo="Las cinco cosas en orden"), md('''
**Buen sitio para parar.**
'''), md('''
## 5. ¿De verdad hacían falta las piezas?

Cuando algo funciona, lo fácil es creer que funciona **por** lo último que le has puesto. Hay que comprobarlo: se quita una pieza, se deja lo demás igual, y se mira.
'''), code('''if listo:
    def cuanto_corrige(hace):
        """Por cada 10 mm más de lado que hay que llevar el cubo, cuántos lo lleva."""
        manos = Manos(200, 999)
        al_empezar = manos.cubo.copy()
        for paso in range(DECISIONES):
            manos.mover(politica(hace)(manos.estado()))
        return 10 * np.polyfit((manos.meta - al_empezar)[:, 1], (manos.cubo - al_empezar)[:, 1], 1)[0]

    sin_opinion, _, _ = ppo(0, con_opinion=False)
    TOPE = 1000.0                                            # un tope que no para nada
    sin_tope, _, _ = ppo(0)
    TOPE = 0.2
    for nombre, red in [("PPO entero        ", hace), ("Sin la que opina  ", sin_opinion), ("Sin tope          ", sin_tope)]:
        finales = examen(politica(red))
        print(f"{nombre} {con_coma(np.median(finales)):>5} mm; a menos de 1 cm, {(finales < 10).sum():>3} de 200; de cada 10 mm de lado, corrige {con_coma(cuanto_corrige(red))}")'''), md('''
Sin tope, la red se fía de noticias viejas durante cuarenta pasos seguidos, y se estropea. Es la pieza que más importa.

La que opina, en cambio, ayuda menos de lo que uno esperaría, y con una sola semilla ni siquiera se puede asegurar. Preparando el cuaderno lo repetí con otras cuatro. Aciertos de cada 200:

| Semilla | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| PPO entero | 196 | 184 | 190 | 184 |
| Sin la que opina | 166 | 191 | 185 | 175 |
| Sin tope | 31 | 73 | 23 | 1 |

La primera fila gana a la segunda en tres de cuatro. Aquí los intentos son cortos y el premio llega enseguida, así que casi no hace falta quien opine. Cuando el premio tarde, y tardará, será al revés. ¿Cuántas semillas hacen falta para estar seguro? Es la pregunta de 5.8.
'''), md('''
## 6. Preguntarle a la que opina

La segunda red no mueve un dedo. Pero sabe algo que en P5.3 echábamos de menos: qué situaciones son **buenas** y cuáles **malas**, aunque el premio aún no se note.
'''), code('''if listo:
    def opinion_de(yema, cubo, meta):
        yema, cubo, meta = np.array(yema), np.array(cubo), np.array(meta)
        estado = np.concatenate([(yema - cubo) / 20, (meta - cubo) / 20, cubo / 40]).astype(np.float32)
        with torch.no_grad():
            return opina(torch.from_numpy(estado[None]))[0, 0].item()

    for texto, yema, cubo, meta in [
            ("detrás del cubo, meta a 2 cm        ", (-20, 0), (0, 0), (20, 0)),
            ("detrás del cubo, meta a 1 cm        ", (-10, 0), (10, 0), (20, 0)),
            ("el cubo ya está en la meta          ", (0, 0), (20, 0), (20, 0)),
            ("el cubo se ha pasado 1 cm           ", (10, 0), (30, 0), (20, 0)),
            ("el dedo se ha quedado a un lado     ", (0, 24), (0, 0), (20, 0))]:
        print(f"{texto} espera acercarlo {con_coma(opinion_de(yema, cubo, meta), 2):>5} cm")'''), md('''
Léelas despacio, porque la mano ha descubierto sola lo que en P5.3 no supimos escribir:

- Cuanto más lejos está la meta, más espera ganar. No espera los 2 centímetros enteros: sabe que se suele quedar algo corta, y el descuento también resta.
- Con el cubo en la meta, no espera nada. Ya está.
- Con el cubo **pasado**, espera **perder**: desde atrás no puede traerlo de vuelta, y si lo toca, lo alejará más.
- Con el dedo a un lado, espera poco. El premio de ese momento es el mismo que detrás del cubo: cero. La opinión, no.
'''), md('''
## 7. Lo que ve la mano

Otra vez sin los números del simulador: una foto antes de cada decisión.
'''), code('''if listo:
    finales, tiempos = [], []
    for semilla in range(40):
        azar = np.random.default_rng(semilla)
        cubo, meta = repartir(azar)
        poner(cubo, meta, SALIDA)
        for paso in range(DECISIONES):
            empieza = time.time()
            visto = cubo_en_la_foto()
            estado = np.concatenate([(mesa.yema - visto) / 20, (mesa.meta - visto) / 20, visto / 40]).astype(np.float32)
            decision = np.clip(politica(hace)(estado[None])[0], -1, 1)
            tiempos.append(time.time() - empieza)
            mover_yema(PASO * decision, azar)
        finales.append(distancia(mesa.cubo, mesa.meta))
    resumen("Con el ojo", np.array(finales))
    print(f"Mirar y decidir le cuesta {con_coma(1000 * np.median(tiempos))} milésimas; entre decisión y decisión hay 40")'''), md('''
Con el ojo acierta lo mismo. Y va sobrada de tiempo: cada decisión le cuesta una cuarta parte de lo que tiene. Casi todo se va en la foto; la red, que son unas multiplicaciones, apenas se nota.
'''), md('''
## 8. La mente del robot
'''), code('''if listo:
    def desviada(estados):
        """El ojo le pone el cubo 5 mm más a un lado de lo que está."""
        return politica(hace)((estados + np.array([0, -0.25, 0, -0.25, 0, 0.125])).astype(np.float32))

    resumen("Tal cual", despues)
    resumen("Con el ojo desviado 5 mm", examen(desviada))
    TEMBLOR = 2.0
    resumen("Temblando cuatro veces más", examen(politica(hace)))
    TEMBLOR = 0.5
    SALIDA = np.array([-30.0, 0.0])
    resumen("Saliendo 9 mm más lejos, donde nunca ha practicado", examen(politica(hace)))
    SALIDA = np.array([-21.0, 10.0])
    resumen("Saliendo 1 cm a un lado", examen(politica(hace)))
    SALIDA = np.array([-21.0, 0.0])'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Los seis números. Un ojo que miente medio centímetro le quita algún acierto, pero no la hunde: corrige sobre la marcha con lo que cree ver, y acaba medio centímetro mal. En P5.3, un centímetro de mentira hundía a tu regla.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Aquí hay dos creencias, y viven en redes distintas: qué conviene hacer, y qué cabe esperar.

**3. ¿Cómo decide?**
Con una sola pasada por la red. Ni imagina ni compara. La que opina no participa: solo estaba para enseñar.

**4. ¿Qué ha cambiado dentro al aprender?**
Ahora corrige de lado casi todo lo que hace falta, y en P5.5 se quedaba en menos de la mitad. Mismos mandos y misma mesa. Lo que ha cambiado es cuánto se aprovecha cada intento, y también que hay más.

**5. ¿Qué ayuda necesita ahora?**
Saliendo de más lejos se apaña, aunque nunca lo había practicado. Saliendo **un centímetro a un lado**, baja a la mitad. Lo primero se parece a lo que conoce, porque el dedo pasa por el sitio de siempre; lo segundo, no. No sabe avisar de que está en terreno desconocido. Eso es de 5.11.
'''), md('''
## 9. Dónde está el aprendizaje

En dos redes que se ayudan. La que hace no podría aprender tan fino sin la que opina. Y la que opina no sabría nada si la otra no se moviera. Cuando la mano está entrenada, **la que opina se tira**: solo sirve para aprender. Al robot de verdad va una red de 1.346 mandos, que cabe de sobra en una Raspberry.

**Con un cerebro.** Hay quien ve ahí el reparto de los ganglios basales, una zona honda del cerebro: una parte que elige qué hacer y otra que calcula qué cabe esperar. La señal que las une sería la dopamina de P5.4, que mide lo mismo que nuestra ventaja: si ha salido mejor o peor de lo previsto. Es una hipótesis con bastante apoyo, no algo cerrado.

**Dónde falla la comparación.** Nuestra mano ha hecho 4.800 intentos para aprender **una** cosa, y si cambias el cubo por una taza no sabe nada. Un niño de un año aprende a empujar cosas en general.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| PPO | En 6.5, con la mano entera, y en casi cualquier robot con patas |
| La ventaja | En todos los algoritmos con dos redes |
| Quitar piezas para saber cuál importa | En 5.8, hecho con rigor |
| La que opina | En 5.7, donde se vuelve la protagonista |
'''), md('''
## 10. Hito 5.6

**El cubo a menos de 1 cm, 8 de cada 10 veces.** Doscientos intentos con cubos y metas que no ha visto nadie. Y para que no sea suerte, dos manos: la que has entrenado y otra que nace ahora mismo con otra semilla.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 4")
    fallos = 1
else:
    otra, _, _ = ppo(56)
    for nombre, red in [("La tuya", hace), ("La nueva", otra)]:
        finales = examen(politica(red), 200, 2026)
        bien = (finales < 10).mean() >= 0.8
        print(f"{nombre}: {(finales < 10).sum()} de 200 a menos de 1 cm (hacen falta 160)", "" if bien else "  ← mal")
        fallos = fallos + (not bien)

if fallos == 0:
    print("HITO 5.6 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `opina(estados)[:, 0]` | La red devuelve una tabla de una sola columna. Esto la convierte en lista |
| `with torch.no_grad():` | Lo que se calcula dentro es un dato fijo, y no se corrige a través de ello |
| `torch.tensor(cosa).flatten(0, 1)` | De 25 pasos × 32 manos, a 800 decisiones seguidas |
| `(-ganancia(...).mean()).backward()` | Bajar «menos ganancia» es subir la ganancia |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo es el bloque de P5.5, con tus cuatro funciones ya escritas:

| Orden | Qué hace |
|---|---|
| `red_nueva(semilla)` | Una política recién nacida |
| `capas(6, 1)` | La misma red por dentro, con una sola salida: la que opina |
| `una_tanda(red, manos)` | 32 intentos a la vez. Devuelve lo que vieron, lo que hicieron y los premios |
| `lo_que_vino_despues(premios)` | Las notas de cada decisión |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El premio baja en vez de subir | Falta el signo menos, o la ventaja está al revés |
| Sube bien y de golpe se hunde | El tope no actúa: mira si `ganancia` usa `min`, y no `max` |
| Una semilla se queda en 7 de cada 10 | Pasa. Entrénala con más tandas: `ppo(56, 250)` |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Ventaja | Lo que ha salido menos lo que se esperaba desde ahí |
| Actor y crítico | La red que decide y la que opina |
| Cociente | Cuántas veces más probable es ahora una decisión que cuando se tomó |
| PPO | *Proximal policy optimization*: mejorar la política sin alejarse mucho de la de antes |

**Sigue en C5.6**, el cuaderno de ciencia: hasta dónde fiarse de una opinión, y por qué los pasos grandes son peligrosos.
''')]
