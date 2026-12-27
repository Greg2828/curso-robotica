"""El cuaderno P5.5: una red que decide y se corrige con su propia experiencia. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import CRISTAL, MANOS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
SALIDA = np.array([-21.0, 0.0])                              # el dedo sale más cerca del cubo que en P5.3: casi lo roza

def dibujar_politica(cuadro, decidir, titulo, cubo=(0, 0), meta=(18, 0)):
    """Una flecha en cada sitio donde podría estar la yema: hacia dónde la movería. Puesto como se ve en la foto."""
    rejilla = np.array([(x, y) for x in np.arange(-36, 37, 9) for y in np.arange(-36, 37, 9) if np.hypot(x - cubo[0], y - cubo[1]) > 17])
    cubos, metas = np.tile(cubo, (len(rejilla), 1)), np.tile(meta, (len(rejilla), 1))
    estados = np.concatenate([(rejilla - cubos) / 20, (metas - cubos) / 20, cubos / 40], axis=1).astype(np.float32)
    flechas = np.clip(decidir(estados), -1, 1)
    cuadro.add_patch(plt.Rectangle((-cubo[1] - 12, cubo[0] - 12), 24, 24, color=AZUL, alpha=0.6))
    cuadro.plot(-meta[1], meta[0], "o", color="orange", markersize=9)
    cuadro.quiver(-rejilla[:, 1], rejilla[:, 0], -flechas[:, 1], flechas[:, 0], color=ROJO, scale=14, width=0.007)
    cuadro.set_title(titulo, fontsize=10)
    cuadro.set_aspect("equal")
    cuadro.set_xticks([])
    cuadro.set_yticks([])

print("Taller listo. Hay", NUCLEOS, "núcleos para simular manos a la vez.")
'''

P = [md(r'''
# P5.5 · La red que decide

**Etapa 5, mueve cosas. Cuaderno de práctica.** Va después de C5.4.

## Qué vas a hacer hoy

Ya tienes las piezas sueltas. En la etapa 3, una red aprendía si alguien le daba las **respuestas correctas**. En P5.1, la mano aprendía sin respuestas, solo con notas, pero un único gesto. En P5.4 decidía a cada paso, pero con 240 casillas contadas.

Hoy se juntan. Una red mirará seis números y decidirá hacia dónde mover el dedo, 25 veces por intento. Nadie le dirá nunca cuál era la decisión buena. Solo sabrá cuánto se acercó el cubo.

1. La red propone, y la mano prueba **algo parecido** a lo propuesto.
2. Si salió bien, la red se acerca a lo que probó. Si salió mal, se aleja.
3. Se repite tres mil y pico veces.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué hay dentro de una red?", "Capas de neuronas: multiplicar por unos mandos, sumar y doblar (P3.5)."),
    ("¿Cómo sabe una red hacia dónde mover cada mando?", "Repartiendo la culpa del error hacia atrás: `error.backward()` (C3.4)."),
    ("¿Qué hace la paciencia, o gamma?", "Quita valor a los premios que tardan en llegar (P5.4)."),
    ("¿Qué pasa si no exploras?", "Que te quedas con lo primero que sabías hacer (P5.2)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + CRISTAL + MANOS + EXTRA, True), md('''
## 2. Una red al mando

Entran los seis números de P5.3: del cubo a la yema, del cubo a la meta y dónde está el cubo. Salen dos: cuánto mover el dedo hacia delante y hacia el lado, de −1 a 1.

A lo que decide qué hacer en cada situación se lo llama **política**. En P5.3 la política era una regla escrita por ti. En P5.4, «ve a la vecina que más valga». Hoy es una red.
'''), code('''def red_nueva(semilla):
    """Seis números entran, dos salen. Recién nacida."""
    torch.manual_seed(semilla)
    red = torch.nn.Sequential(
        torch.nn.Linear(6, 32), torch.nn.Tanh(),             # Tanh dobla los números y los deja entre -1 y 1
        torch.nn.Linear(32, 32), torch.nn.Tanh(),
        torch.nn.Linear(32, 2), torch.nn.Tanh())
    with torch.no_grad():
        red[4].weight.mul_(0.01)                             # al nacer, casi no propone nada…
        red[4].bias.zero_()                                  # …ni tiene manías, como tirar siempre hacia un lado
    return red

def politica(red):
    """Convierte la red en algo que recibe estados y devuelve decisiones."""
    def decidir(estados):
        with torch.no_grad():
            return red(torch.from_numpy(estados)).numpy()
    return decidir

recien_nacida = red_nueva(0)
print("Mandos por ajustar:", sum(mando.numel() for mando in recien_nacida.parameters()))
antes = examen(politica(recien_nacida))
FIJOS = [(0.3, 0.0), (1.0, 0.0), (0.2, 0.2), (0.25, 0.2), (0.4, 0.4), (1.0, 0.7)]
sin_mirar = min(np.median(examen(lambda estados: np.tile(gesto, (len(estados), 1)))) for gesto in FIJOS)
print(f"Examen de 200 intentos. La mitad de las veces, el cubo queda a más de {con_coma(np.median(antes))} mm de la meta. A menos de 1 cm: {(antes < 10).sum()}")
print(f"La mejor mano que repite siempre el mismo gesto, sin mirar: {con_coma(sin_mirar)} mm")
mediapy.show_video(pelicula(politica(recien_nacida), 3), fps=8, width=420)'''), md('''
No hace nada. Tiene 1.346 mandos y ni idea de para qué sirven.

La última línea es el **listón** de hoy. Una mano puede acercar algo el cubo sin mirar nunca, empujando siempre igual. Probé 49 gestos fijos; en `FIJOS` están los mejores. Si nuestra red no pasa de ahí, no habrá aprendido a decidir: habrá aprendido **un gesto**.

`examen` hace los 200 intentos **a la vez**: son 200 mesas simuladas, cada una con su cubo. En una mesa de verdad esto no se puede, y es la gran ventaja de practicar en simulación.
'''), md('''
## 3. Atreverse a hacer otra cosa

Si la mano hiciera siempre justo lo que propone la red, nunca sabría si había algo mejor. Así que hace lo propuesto **más un poco de azar**.
'''), *turno('''
`idea` es lo que propone la red, y `ruido`, números al azar que rondan el cero. Devuelve lo que hará la mano: la idea, más `ATREVIMIENTO` por el ruido.
''', '''ATREVIMIENTO = 0.25

def atreverse(idea, ruido):
    return ...

comprueba(limpio(respuesta_de(atreverse, 0.5, 2.0)), 1.0)
listo_1 = hecho(atreverse, 0.5, -1.0)
if listo_1:
    ruidos = np.random.default_rng(0).normal(size=(300, 2))
    probadas = np.atleast_2d(atreverse(np.array([0.3, 0.0]), ruidos))
    plt.figure(figsize=(4, 4))
    plt.plot(-probadas[:, 1], probadas[:, 0], ".", color=GRIS, markersize=4, label="lo que prueba")
    plt.plot(0, 0.3, "o", color=ROJO, markersize=9, label="la idea de la red")
    plt.xlabel("hacia el lado")
    plt.ylabel("hacia delante")
    plt.axis("equal")
    plt.legend()
    plt.show()''', [
    '''    return idea + ATREVIMIENTO * ruido'''],
    "`idea + ATREVIMIENTO * ruido`.",
    "Es el temblor útil de P5.1. La idea es el punto rojo; lo que hace de verdad cae en la nube de alrededor. Cada punto gris es una pregunta: «¿y si en vez de esto, esto otro?».",
    titulo="La idea y la nube"), md('''
## 4. ¿De quién es el mérito?

Un intento son 25 decisiones y 25 premios. El cubo llega a la meta en la decisión 18. ¿Fue mérito de la 18? En parte. Pero la que colocó el dedo detrás del cubo fue la 4, y ese día no se llevó ningún premio.

La solución es la de C5.4: a cada decisión se le apunta **todo lo que vino después**, descontado. Lo que pasó antes no se le apunta, porque no pudo tener la culpa.
'''), *turno('''
Se calcula de atrás hacia delante. La nota de cada paso es su premio, más `PACIENCIA` por la nota del paso siguiente, que está guardada en `despues`.
''', '''PACIENCIA = 0.95

def lo_que_vino_despues(premios):
    """Una nota para cada decisión: su premio y los que vinieron detrás, cada vez más descontados."""
    notas, despues = np.zeros_like(premios), 0
    for paso in reversed(range(len(premios))):               # del último al primero
        despues = ...
        if despues is ...:
            return Ellipsis
        notas[paso] = despues
    return notas

listo_2 = listo_1 and hecho(lo_que_vino_despues, np.ones(2))
comprueba([limpio(n) for n in lo_que_vino_despues(np.array([0.0, 0.0, 100.0]))] if listo_2 else Ellipsis, [90.25, 95.0, 100.0])
if listo_2:
    ejemplo = np.array([0, 0, 0, -0.3, 0, 0.5, 0.6, 0.4, 0, 0])
    plt.figure(figsize=(7, 2.8))
    plt.bar(np.arange(1, 11) - 0.2, ejemplo, 0.4, color=GRIS, label="premio de ese paso")
    plt.bar(np.arange(1, 11) + 0.2, lo_que_vino_despues(ejemplo), 0.4, color=VERDE, label="nota: lo que vino después")
    plt.xlabel("decisión")
    plt.legend()
    plt.show()''', [
    '''        despues = premios[paso] + PACIENCIA * despues'''],
    "`premios[paso] + PACIENCIA * despues`.",
    "Mira las tres primeras barras verdes: esas decisiones no ganaron nada, y tienen buena nota, porque lo bueno vino detrás. Las dos últimas tienen un cero: después de ellas ya no pasó nada.",
    titulo="Repartir el mérito"), md('''
## 5. Acercarse o alejarse

Ahora, lo importante. En P3.5, el error de la red era la distancia entre lo que decía y la **respuesta correcta**, y entrenar era achicarla.

Aquí no hay respuesta correcta. Hay **lo que probó** y **la nota que sacó**. Pues usemos eso:

- Nota buena: que la red se acerque a lo que probó, como si fuera la respuesta correcta.
- Nota mala: que se aleje.
- Nota cero: que ni caso.

Las tres cosas caben en una sola multiplicación.
'''), *turno('''
`distancias` tiene, para cada decisión, lo lejos que está la idea de la red de lo que probó la mano. `notas`, la nota de cada una. Multiplica las dos listas y haz la media con `.mean()`.
''', '''def error_con_nota(distancias, notas):
    return ...

comprueba(limpio(float(respuesta_de(error_con_nota, torch.tensor([1.0, 2.0]), torch.tensor([3.0, -1.0])))) if hecho(error_con_nota, torch.ones(2), torch.ones(2)) else Ellipsis, 0.5)
listo_3 = listo_2 and hecho(error_con_nota, torch.ones(2), torch.ones(2))
if listo_3:
    for nota in [1.0, 0.0, -1.0]:
        idea = torch.tensor([0.0], requires_grad=True)       # una red de juguete: solo tiene una idea, el 0
        error_con_nota((idea - 0.5) ** 2, torch.tensor([nota])).backward()
        print(f"Probó 0,5 y sacó un {nota:+.0f}: la idea pasa de 0 a {con_coma(-0.1 * idea.grad.item(), 2)}")''', [
    '''    return (distancias * notas).mean()'''],
    "`(distancias * notas).mean()`.",
    "Con la misma prueba, la nota decide si la idea va hacia ella o huye. Es el error de P3.5 con un peso delante, y todo lo que ya sabías de redes sigue valiendo: `backward`, Adam y los lotes.",
    titulo="El error con nota"), md('''
Este truco se llama **gradiente de política**. *Gradiente*, porque empuja los mandos cuesta abajo, como en P3.3. *De política*, porque lo que empuja es la manera de decidir. En C5.5 verás por qué funciona, que no es evidente.

> **Para recordar:** no hace falta saber cuál era la respuesta buena. Basta con probar cosas parecidas a lo que harías y fijarse en cuáles salieron mejor.

**Buen sitio para parar.**
'''), md('''
## 6. Practicar

Cada **tanda** son 32 manos que hacen un intento a la vez: 800 decisiones. Con ellas se corrige la red, se tiran, y a por otra tanda.

¿Por qué se tiran? Porque dicen qué tal salían las cosas **cerca de lo que la red pensaba entonces**. En cuanto cambia de idea, esas notas ya no hablan de ella. Es un derroche, y arreglarlo ocupará 5.6 y 5.7.
'''), *turno('''
Falta que las manos se muevan. `manos.mover(...)` recibe lo que hace cada una y devuelve los premios. Pásale lo que han decidido hacer: `accion`, no `idea`.
''', '''def una_tanda(red, manos):
    """Las 32 manos hacen un intento. Devuelve lo que vieron, lo que hicieron y los premios."""
    manos.empezar(range(manos.cuantas))
    estados, acciones, premios = [], [], []
    for paso in range(DECISIONES):
        estado = manos.estado()
        idea = politica(red)(estado)
        accion = atreverse(idea, manos.azar.normal(size=idea.shape)).astype(np.float32)
        premio = ...
        if premio is ...:
            return Ellipsis
        estados.append(estado)
        acciones.append(accion)
        premios.append(premio)
    return estados, acciones, np.array(premios)

def corregir(red, optimizador, estados, acciones, premios):
    """Cuatro pasos de corrección con lo que acaba de pasar."""
    notas = lo_que_vino_despues(premios)
    notas = notas / (notas.std() + 0.001)                    # en desviaciones, para que el paso no dependa de las unidades
    estados, acciones, notas = [torch.tensor(np.concatenate(cosa)) for cosa in (estados, acciones, notas)]
    for lote in torch.randperm(len(estados)).chunk(4):
        distancias = ((red(estados[lote]) - acciones[lote]) ** 2).sum(axis=1)
        optimizador.zero_grad()
        error_con_nota(distancias, notas[lote]).backward()
        torch.nn.utils.clip_grad_norm_(red.parameters(), 1.0)                        # ningún empujón demasiado grande
        optimizador.step()

def entrenar(semilla, tandas=100):
    """Una red que empieza de cero y practica. Devuelve la red y el premio medio de cada tanda."""
    red, manos = red_nueva(semilla), Manos(32, semilla)
    optimizador = torch.optim.Adam(red.parameters(), lr=0.002)
    marcha = []
    for tanda in range(tandas):
        estados, acciones, premios = una_tanda(red, manos)
        corregir(red, optimizador, estados, acciones, premios)
        marcha.append(premios.sum(axis=0).mean())
    return red, np.array(marcha)

listo = listo_3 and una_tanda(red_nueva(0), Manos(2)) is not Ellipsis
comprueba(una_tanda(red_nueva(0), Manos(2))[2].shape if listo else Ellipsis, (25, 2))
if listo:
    empieza = time.time()
    red, marcha = entrenar(0)
    despues = examen(politica(red))
    print(f"{100 * 32} intentos en {round(time.time() - empieza)} segundos")
    print(f"Distancia que se queda en medio: de {con_coma(np.median(antes))} a {con_coma(np.median(despues))} mm")
    print(f"A menos de 1 cm: de {(antes < 10).sum()} a {(despues < 10).sum()}, de 200")
    plt.figure(figsize=(7, 3))
    plt.plot(marcha, ".", color=GRIS, label="cada tanda")
    plt.plot(np.arange(5, 100, 10), marcha.reshape(10, 10).mean(axis=1), "o-", color=AZUL, label="de diez en diez")
    plt.xlabel("tanda")
    plt.ylabel("centímetros que acerca el cubo")
    plt.legend()
    plt.show()
    mediapy.show_video(pelicula(politica(red), 3), fps=8, width=420)''', [
    '''        premio = manos.mover(accion)'''],
    "`manos.mover(accion)`.",
    "Nadie le ha dicho que hay que ir hacia el cubo, ni que se empuja desde atrás. Fíjate en el principio de la curva: en las primeras tandas incluso **empeora**. Sus primeros empujones salen torcidos y alejan el cubo. Luego les coge el truco, y la curva arranca.",
    titulo="Tres mil doscientos intentos"), md('''
## 7. Verle la política

La política es una red, y a una red se le puede preguntar todo. Ponemos el cubo en medio y preguntamos: «si la yema estuviera aquí, ¿hacia dónde la moverías?». Y aquí. Y aquí.
'''), code('''if listo:
    fig, cuadros = plt.subplots(1, 4, figsize=(13, 3.6))
    dibujar_politica(cuadros[0], politica(recien_nacida), "recién nacida")
    dibujar_politica(cuadros[1], politica(red), "entrenada, meta delante")
    dibujar_politica(cuadros[2], politica(red), "entrenada, meta a un lado", meta=(12, 18))
    dibujar_politica(cuadros[3], politica(red), "entrenada, cubo ya en la meta", meta=(0, 0))
    plt.show()'''), md('''
Al nacer no hay flechas. Después sí, y cambian con la meta: si está a un lado, se inclinan hacia ese lado. Eso es **decidir mirando**, y un gesto fijo no puede hacerlo.

Fíjate también en lo que **no** ha aprendido. Por delante del cubo, las flechas siguen apuntando hacia delante, cuando lo sensato sería dar la vuelta. No es que se equivoque: es que nunca ha estado ahí. El dedo siempre sale de detrás. Una red contesta a cualquier pregunta con el mismo aplomo, también a las que no ha practicado.
'''), md('''
## 8. Lo que ve la mano

La red ha practicado con los números exactos del simulador. Ahora, que decida con lo que ve su ojo: una foto antes de cada decisión.
'''), code('''if listo:
    def intento_mirando(decidir, semilla, con_ojo):
        azar = np.random.default_rng(semilla)
        cubo, meta = repartir(azar)
        poner(cubo, meta, SALIDA)
        for paso in range(DECISIONES):
            visto = cubo_en_la_foto() if con_ojo else mesa.cubo
            estado = np.concatenate([(mesa.yema - visto) / 20, (mesa.meta - visto) / 20, visto / 40]).astype(np.float32)
            mover_yema(PASO * np.clip(decidir(estado[None])[0], -1, 1), azar)
        return distancia(mesa.cubo, mesa.meta)

    for con_ojo in [False, True]:
        finales = np.array([intento_mirando(politica(red), semilla, con_ojo) for semilla in range(40)])
        print("Con el ojo:     " if con_ojo else "Con el simulador:", f"distancia que se queda en medio, {con_coma(np.median(finales))} mm; a menos de 1 cm, {(finales < 10).sum()} de 40")'''), md('''
Con el ojo sale prácticamente igual que con los números del simulador. El ojo se equivoca medio milímetro largo, y como vuelve a mirar antes de cada decisión, el error de una foto lo corrige la siguiente.

Es una buena noticia para lo que viene: se puede **practicar deprisa sin fotos y trabajar después con el ojo**, siempre que el ojo dé los mismos seis números.
'''), md('''
## 9. La mente del robot
'''), code('''if listo:
    def con_meta_falsa(estados):
        """Le hace creer que la meta está siempre 2 cm por delante del cubo, y centrada."""
        estados = estados.copy()
        estados[:, 2:4] = [1, 0]
        return politica(red)(estados)

    def resumen(texto, finales):
        print(f"{texto}: {con_coma(np.median(finales))} mm; a menos de 1 cm, {(finales < 10).sum()} de 200")

    resumen("Tal cual", despues)
    resumen("Mintiéndole sobre la meta", examen(con_meta_falsa))
    def cuanto_corrige(red):
        """Por cada 10 mm más que hay que llevar el cubo (hacia delante, de lado), cuántos más lo lleva."""
        manos = Manos(200, 999)
        al_empezar = manos.cubo.copy()
        for paso in range(DECISIONES):
            manos.mover(politica(red)(manos.estado()))
        hace_falta, hecho_de_verdad = manos.meta - al_empezar, manos.cubo - al_empezar
        delante, lado = [10 * np.polyfit(hace_falta[:, eje], hecho_de_verdad[:, eje], 1)[0] for eje in (0, 1)]
        print(f"   Si hay que ir 10 mm más hacia delante, lo lleva {con_coma(delante)} más. Si 10 mm más de lado, {con_coma(lado)}")

    cuanto_corrige(red)
    PACIENCIA = 0.0
    impaciente, _ = entrenar(0)
    PACIENCIA = 0.95
    resumen("Una hermana impaciente, a la que solo se le apunta el premio de cada momento", examen(politica(impaciente)))
    cuanto_corrige(impaciente)
    ATREVIMIENTO = 0.6
    resumen("Una hermana que practicó con más del doble de atrevimiento", examen(politica(entrenar(0)[0])))
    ATREVIMIENTO, SALIDA = 0.25, np.array([-30.0, 0.0])
    resumen("Una hermana que practicó saliendo 9 mm más lejos", examen(politica(entrenar(0)[0])))
    SALIDA = np.array([-21.0, 0.0])'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Los seis números. Con una mentira sobre la meta, la distancia se multiplica por seis: la prueba de que **mira** la meta, y de que se la cree.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que siempre estará detrás del cubo, porque nunca ha estado en otro sitio.

**3. ¿Cómo decide?**
Hacia delante calcula muy bien: si la meta está 10 mm más allá, lleva el cubo unos 10 mm más allá. De lado se queda corta, en menos de la mitad. Empujar recto es fácil; para llevar el cubo de lado hay que apoyarse en una esquina sin que se escurra, y eso no le ha dado tiempo a aprenderlo.

**4. ¿Qué ha cambiado dentro al aprender?**
Los mandos, y según **cómo** practicó. La hermana impaciente empuja recto igual de bien, pero de lado no corrige casi nada. Es lógico: empujar da premio **ya**; colocar el dedo un poco de lado para que el cubo gire luego no da nada en ese momento. Sin paciencia, ese esfuerzo no se lo apunta nadie. Con otras siete semillas me salió igual: siempre alrededor de la mitad de aciertos.

La hermana con más del doble de atrevimiento no pasa del listón: no es mejor que un gesto fijo. Lo más probable es que, con tanto azar encima, el dedo resbale del cubo haga lo que haga, y ninguna corrección fina se note en la nota.

**5. ¿Qué ayuda necesita ahora?**
La última hermana es el caso más instructivo. Solo salía 9 milímetros más lejos, y acabó **sin tocar el cubo nunca**. Sus primeros roces salieron mal, la nota le dijo «eso no», y aprendió a no acercarse. Desde ahí no hay premio ni castigo, así que nada la va a sacar. No es mala suerte rara: saliendo de lejos me pasó con una de las dos semillas que probé, y saliendo de cerca, con ninguna de dieciséis. **Por dónde se empieza a practicar es una ayuda enorme**, y la has dado tú. En 5.6 y 5.9 veremos cómo necesitarla menos.
'''), md('''
## 10. Dónde está el aprendizaje

En los 1.346 mandos, y en ningún otro sitio. No hay tabla de saltos ni lista de valores: la red no sabe **qué pasará** si empuja, ni **cuánto vale** estar donde está. Solo tiene costumbres. Eso es una política a secas: saber hacer sin saber explicar.

**Con un bebé.** Esther Thelen siguió semana a semana a cuatro bebés que empezaban a alcanzar juguetes, hacia los tres o cuatro meses. Cada uno partía de los movimientos que **ya hacía**: uno agitaba los brazos con fuerza y tuvo que aprender a frenarlos; otro casi no los movía, y tuvo que aprender a lanzarlos. Ninguno recibió la respuesta correcta. Probaban cerca de lo suyo, y se quedaban con lo que acercaba la mano al juguete.

**Dónde falla la comparación.** Nuestra mano ha tenido 32 cuerpos practicando a la vez y una nota en centímetros en cada paso. Un bebé tiene un cuerpo, y la nota se la pone él. Además, a él le basta con muchísimos menos intentos.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| La política como red | En casi todo lo que queda de curso |
| El error con nota | En 5.6, dentro de PPO |
| Tirar los datos tras usarlos | En 5.7, la manera de no tirarlos |
| Probar con varias semillas | En 5.8, cómo compararlas con honradez |
'''), md('''
## 11. Hito 5.5

**Mejora visible en cinco entrenamientos distintos.** Cinco redes que nacen distintas y practican con cubos distintos. Que una mejore puede ser suerte; que mejoren las cinco, no. Y el listón no es «algo mejor que nada»: **cada una** tiene que superar a la mejor mano que no mira. Tarda algo más de un minuto en una Raspberry Pi 5, y más si tu ordenador tiene menos núcleos.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 6")
    fallos = 1
else:
    premios = np.random.default_rng(55).normal(size=12)
    a_mano = [sum(premios[k] * PACIENCIA ** (k - paso) for k in range(paso, 12)) for paso in range(12)]             # la misma cuenta, por otro camino
    if not np.allclose(lo_que_vino_despues(premios), a_mano):
        print("Las notas no cuentan bien lo que vino después: repasa el apartado 4   ← mal")
        fallos = fallos + 1
    plt.figure(figsize=(7, 3))
    for semilla in [51, 52, 53, 54, 55]:
        otra, marcha = entrenar(semilla)
        nace, acaba = np.median(examen(politica(red_nueva(semilla)))), np.median(examen(politica(otra)))
        bien = acaba < sin_mirar
        print(f"Entrenamiento {semilla - 50}: de {con_coma(nace)} a {con_coma(acaba)} mm (sin mirar, {con_coma(sin_mirar)})", "" if bien else "  ← mal")
        fallos = fallos + (not bien)
        plt.plot(np.arange(5, 100, 10), marcha.reshape(10, 10).mean(axis=1), "o-", label=f"entrenamiento {semilla - 50}")
    plt.xlabel("tanda")
    plt.ylabel("centímetros que acerca el cubo")
    plt.legend(fontsize=8)
    plt.show()

if fallos == 0:
    print("HITO 5.5 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `politica(red)(estado)` | `politica(red)` devuelve una función, y los segundos paréntesis la usan |
| `estado[None]` | Convierte una lista de 6 números en una tabla de 1 fila y 6 columnas |
| `np.concatenate(cosa)` | Junta las 25 tablas de una tanda en una sola, de 800 filas |
| `.chunk(4)` | Reparte en cuatro trozos |
| `np.polyfit(x, y, 1)[0]` | La inclinación de la recta de P3.3: cuánto sube `y` por cada unidad de `x` |
'''), md('''
## 12. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo es el bloque de las manos:

| Orden | Qué hace |
|---|---|
| `Manos(32, semilla)` | 32 mesas de cristal, cada una con su cubo y su meta |
| `manos.empezar(cuales)` | Prepara un intento nuevo en esas mesas |
| `manos.estado()` | Una tabla: una fila por mano, y los seis números de P5.3 en columnas |
| `manos.mover(acciones)` | Todas dan un paso a la vez. Devuelve los centímetros que se ha acercado cada cubo |
| `examen(decidir)` | 200 intentos nuevos, sin azar en las decisiones |

`rollout` es la herramienta de MuJoCo que reparte las mesas entre los núcleos del procesador.

## 13. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Empeora cuanto más practica | El error lleva el signo al revés |
| No cambia nada | `mover` recibe `idea` en vez de `accion`, o `ATREVIMIENTO` se ha quedado a cero |
| Un entrenamiento va mucho peor que otro | Es normal en este método. Mira el hito: por eso son cinco |

## 14. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Política | La manera de decidir: qué hacer en cada situación |
| Gradiente de política | Acercar la red a lo que probó si salió bien, y alejarla si salió mal |
| Tanda | Los intentos que se hacen antes de corregir la red |

**Sigue en C5.5**, el cuaderno de ciencia: por qué multiplicar el azar por la nota señala hacia arriba.
''')]
