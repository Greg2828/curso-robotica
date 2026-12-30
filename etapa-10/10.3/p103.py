"""El cuaderno P10.3: DAgger. La red lleva la mano, el maestro contesta qué haría él, y se estudia todo junto. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun7 import COGIDAS
from comun8 import BRAZO, LLEGAR, PIEZAS, VIAJAR
from comun10 import ANTORCHA, COPIA, DEMOS, EJEMPLO, EXPERTO, LIENZO, MANDO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

P = [md(r'''
# P10.3 · Pregunta cuando te pierdas

**Etapa 10, aprende mirando. Cuaderno de práctica.** Va después de C10.2.

## Qué vas a hacer hoy

¿Cómo aprendiste a conducir? Al principio, mirando. Pero de verdad aprendiste con las manos **tú** en el volante, y alguien al lado que decía: «frena… más a la derecha… ahí». Cuando ibas bien, callaba. Lo valioso eran las veces que ibas mal.

La red de P10.2 solo ha mirado. Hoy se sienta al volante, y el maestro, al lado:

1. Un maestro al que se le puede **preguntar** en cualquier sitio, no solo verle hacer.
2. La red lleva la mano, y el maestro apunta lo que habría hecho él.
3. La red estudia lo de antes **y** lo nuevo, y vuelve a salir.
4. La cuenta que importa: con los **mismos minutos** de maestro, ¿quién acaba la tarea?

A este método se le llama **DAgger**. Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 5 es un buen sitio para parar. El cuaderno entero tarda entre diez y quince minutos en ejecutarse, repartidos.
'''), recuerda([
    ("¿Qué hacían los intentos que se alejaban de lo conocido?", "No volver. De 178, no acabó bien ninguno (P10.2)."),
    ("¿Por qué un maestro perfecto enseña mal?", "Porque nunca se tuerce, y no enseña a enderezarse (C10.2)."),
    ("¿Y el temblor, hasta dónde llegaba?", "Arreglaba los desvíos pequeños. Empezando a 10 centímetros, ya fallaba una parte (C10.2)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + COGIDAS + PIEZAS + MANDO + EXPERTO + LIENZO + EJEMPLO + DEMOS + COPIA + ANTORCHA, True), md('''
## 2. Lo que ve la mano, y lo que sabe el maestro

El maestro de P10.2 **recitaba**: decía las 90 órdenes seguidas, sin mirar por dónde iba la mano. Si la mano estaba en otro sitio, le daba igual. A ese no se le puede preguntar nada.

Hoy le damos una costumbre nueva. Antes de empezar, **imagina** cómo lo haría él con esa pieza, y apunta por dónde pasaría su mano en cada momento. Luego, cuando la red va por un sitio raro y le pregunta, hace esto:

> «A ver, tu mano está ahí. ¿Por qué momento de **mi** camino iría yo, estando lo más cerca posible? Por este. Pues haz lo que hice yo en ese momento.»

Fíjate en la ventaja que tiene. Él sabe dónde está la pieza **exactamente**. La mano solo ve una mancha azul en una foto pequeña. Preguntarle sirve justo para eso: para que la red relacione lo poco que ve con lo que haría alguien que lo sabe todo.
'''), *turno('''
`trozo` son unos cuantos momentos del camino del maestro. Cada fila tiene cuatro números: x, y, alto y cuánto cierra. `siento` son los cuatro de la mano ahora mismo.
¿A qué distancia está cada momento? Resta, multiplica por `PESO` (para que cerrar los dedos del todo cuente como 100 milímetros) y mide el largo de cada fila: `np.linalg.norm((trozo - siento) * PESO, axis=1)`.
''', '''PESO = np.array([1, 1, 1, 100])

def distancias(trozo, siento):
    return ...

def su_camino(sitio):
    """El maestro imagina cómo lo haría él con esa pieza: por dónde pasaría su mano, y qué mandaría en cada momento."""
    empezar_demo(*sitio)
    ordenes, pasa = experto(*sitio, vuelve=True), []
    for orden in ordenes:
        pasa.append(lo_que_siente())
        obedecer(orden)
    return np.array(pasa), ordenes

def que_momento(pasa, siento, iba):
    """Por qué momento de su camino iría el maestro, con la mano ahí. Solo busca cerca de por donde `iba`: así no se salta trozos de la tarea."""
    desde = max(0, iba - 3)
    lejos = distancias(pasa[desde:iba + 9], siento)
    return desde + np.nonzero(lejos <= lejos.min() + 3)[0][-1]                          # si hay varios igual de cerca, el último: hay que avanzar

prueba = np.array([[0.0, 0.0, 0.0, 0.0], [30.0, 40.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.5]]), np.zeros(4)
comprueba(numeros(respuesta_de(distancias, *prueba)) if hecho(distancias, *prueba) else Ellipsis, [0.0, 50.0, 50.0])
listo_1 = hecho(distancias, *prueba)
if listo_1:
    sitio = np.array([600.0, -250.0])
    pasa, ordenes = su_camino(sitio)
    plt.figure(figsize=(6.4, 4.4))
    plt.plot(-pasa[:, 1], pasa[:, 0], "-", color=GRIS, linewidth=3, label="su camino")
    for momento in [6, 14, 30, 38, 46, 70]:                                              # apartamos la mano 6 cm a cada lado, y preguntamos
        for lado in [-60, 60]:
            va = pasa[momento + 1, :2] - pasa[momento - 1, :2]
            mano = pasa[momento] + np.array([-va[1], va[0], 0, 0]) / np.linalg.norm(va) * lado
            manda = ordenes[que_momento(pasa, mano, momento)]
            plt.annotate("", (-manda[1], manda[0]), (-mano[1], mano[0]), arrowprops=dict(arrowstyle="->", color=ROJO))
            plt.plot(-mano[1], mano[0], "o", color=ROJO, markersize=4)
    plt.plot([], [], "o-", color=ROJO, label="«estoy aquí» → «pues ve ahí»")
    plt.gca().set_aspect("equal")
    plt.xlabel("hacia la derecha (mm)")
    plt.ylabel("hacia delante (mm)")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return np.linalg.norm((trozo - siento) * PESO, axis=1)'''],
    "`np.linalg.norm((trozo - siento) * PESO, axis=1)`.",
    """Cada punto rojo es una mano perdida, 6 centímetros fuera. La flecha es lo que contesta el maestro. **Todas las flechas vuelven al camino**, y además hacia delante.

Eso es lo que no había en ninguna de las 50 demostraciones de P10.2: una respuesta a «me he salido, ¿y ahora qué?».""",
    titulo="El maestro contesta"), md('''
## 3. Dos cuadernos de apuntes

El tiempo del maestro es lo caro. Así que hoy lo contamos: cada décima de segundo que enseña es **un apunte**. Repartimos 1800 apuntes, que son tres minutos de maestro, de dos maneras:

- **El de P10.2, que recita.** Veinte demostraciones enteras.
- **El de hoy, que contesta.** Diez demostraciones, y el resto, **preguntas**.

Las dos redes son iguales y estudian lo mismo: 5000 montones de 64 apuntes.
'''), code('''def estudia_todo(sabe, orden, semilla, tiembla=0.0):
    """Una red nueva, que estudia siempre lo mismo: 5000 montones de 64, haya los apuntes que haya."""
    return estudiar(red_nueva(semilla), sabe, orden, semilla, vueltas=5000 // (len(sabe) // 64), tiembla=tiembla)

if listo_1:
    fotos, siente, ORDEN, _ = muchas_demos(20, 1, vuelve=True)
    SABE = np.column_stack([np.array([lo_azul(una) for una in fotos]), siente])
    MITAD = len(SABE) // 2
    recitada = estudia_todo(SABE, ORDEN, 0)
    primera = estudia_todo(SABE[:MITAD], ORDEN[:MITAD], 0)
    print(f"El que recita: {len(SABE)} apuntes.   El de hoy, de momento: {MITAD}. Le quedan {len(SABE) - MITAD} para preguntas")'''), md('''
## 4. La red, al volante

Ahora la clave del método. En cada décima de segundo:

1. La red mira, decide, y **se hace lo que dice la red**. Aunque esté mal.
2. El maestro, sin tocar nada, dice qué habría hecho él.
3. Se guarda un apunte.

¿Qué se guarda?
'''), *turno('''
Un apunte es una pareja: la situación, y la respuesta **que hay que aprender**. La situación es `sabe`. ¿Y la respuesta: `manda_la_red` o `manda_el_maestro`? Devuelve la pareja: `sabe, ` y la que toque.
''', '''def apunte(sabe, manda_la_red, manda_el_maestro):
    return ...

def viaje(red, sitio, maestro=None, apartada=(0, 0), empujon=None, vistas=None):
    """La red lleva la mano. `maestro`: None (nadie mira), "apunta" (dice qué haría él, y se hace lo de la red) o "corrige" (coge el mando si la red se equivoca mucho).
    Devuelve cuántos tramos ha hecho, por dónde ha ido la mano, y los apuntes."""
    pasa, ordenes = su_camino(sitio) if maestro else (None, None)
    empezar_demo(*sitio)
    if np.any(apartada):
        for n in range(12):
            obedecer([INICIO[0] + apartada[0], INICIO[1] + apartada[1], INICIO[2], 0])
    tramo, momento, lo_lleva_el, en_casa, camino, apuntes = 0, 0, False, 0, [], []
    for n in range(130):
        sabe = lo_que_sabe()
        siento = sabe[3:]
        camino.append(siento)
        manda = decidir(red, sabe)
        if empujon is not None and empujon[0] <= n < empujon[0] + 8:                     # alguien le aparta la mano durante ocho décimas
            tira = siento if n == empujon[0] else tira
            manda = [*(tira[:2] + empujon[1:]), max(tira[2], 130), tira[3]]
        elif maestro:
            momento = que_momento(pasa, siento, momento)
            if maestro == "corrige":
                diferencia = np.linalg.norm(manda[:3] - ordenes[momento, :3]) + 60 * abs(manda[3] - ordenes[momento, 3])
                lo_lleva_el = coge_el_mando(diferencia, lo_lleva_el)
            if maestro == "apunta" or lo_lleva_el:
                apuntes.append(apunte(sabe, manda, ordenes[momento]))
            manda = ordenes[momento] if lo_lleva_el else manda
        obedecer(manda, vistas)
        tramo = siguiente_tramo(tramo)
        en_casa += tramo == 4
        quieta = maestro and n > 15 and np.ptp(np.array(camino[-15:]) * PESO, axis=0).max() < 8
        if en_casa == (10 if maestro else 1) or la_pieza(0)[1] > 45 or np.linalg.norm(siento[:3] - [450, 100, 100]) > 700 or (quieta and not en_casa):
            break                                                                        # ha acabado, la pieza se ha caído, la mano se ha ido, o se ha quedado atascada
    return tramo, np.array(camino), apuntes

comprueba(respuesta_de(apunte, "lo que veo", "lo mío", "lo del maestro") if hecho(apunte, "lo que veo", "lo mío", "lo del maestro") else Ellipsis, ("lo que veo", "lo del maestro"))
listo_2 = listo_1 and hecho(apunte, "lo que veo", "lo mío", "lo del maestro")
if listo_2:
    vistas = []
    tramo, camino, apuntes = viaje(primera, sitios_nuevos(1, 30)[0], "apunta", vistas=vistas)
    print(f"Primer viaje: {len(apuntes)} apuntes. Tramos hechos: {tramo} de 4")
    fallos_mm = [np.linalg.norm(decidir(primera, sabe)[:3] - orden[:3]) for sabe, orden in apuntes]
    print(f"Lo que mandó la red y lo que habría mandado el maestro se diferencian en {round(np.median(fallos_mm))} mm la mitad de las veces, y al final, en {round(np.median(fallos_mm[-10:]))}")
    mediapy.show_video(vistas, fps=HZ, width=480)''', [
    '''    return sabe, manda_el_maestro'''],
    "`sabe, manda_el_maestro`.",
    """En este primer viaje la red va hasta la pieza, y se queda parada a su lado. No la levanta. El maestro, mientras, no ha dejado de contestar: la mitad de las veces, a más de diez centímetros de lo que mandaba ella.

Parece absurdo, ¿no? Si el maestro sabe la respuesta, ¿por qué no **hacerle caso**?

Porque entonces la mano iría por el camino de siempre, y nunca llegaría a los sitios donde la red se pierde. Obedecer a la red sirve para **llegar** ahí. Apuntar lo del maestro, para saber **salir**. Hacen falta las dos cosas.""",
    titulo="Qué se guarda"), md('''
## 5. Estudiar lo viejo y lo nuevo

La red sale de viaje hasta gastar la mitad de las preguntas. Se junta todo, estudia desde cero, y vuelve a salir con lo aprendido. Dos rondas.
'''), *turno('''
`viejo` y `nuevo` son dos tablas con las mismas columnas. Júntalas, una debajo de la otra: `np.concatenate([viejo, nuevo])`.
''', '''def juntar(viejo, nuevo):
    return ...

def rondas(sabe, orden, semilla, total, cuantas=2, maestro="apunta", red=None):
    """DAgger. Empieza con esos apuntes, y acaba con `total`. Devuelve la red de cada ronda y todos los apuntes."""
    redes, empieza, azar = [red or estudia_todo(sabe, orden, semilla)], len(sabe), np.random.default_rng(1000 + semilla)
    for ronda in range(1, cuantas + 1):
        hasta, viajes = empieza + (total - empieza) * ronda // cuantas, 0
        while len(sabe) < hasta and viajes < 30:
            _, _, apuntes = viaje(redes[-1], ZONA + azar.uniform([-80, -100], [80, 100]), maestro)
            viajes += 1
            if apuntes:
                sabe = juntar(sabe, np.array([una for una, _ in apuntes]))[:hasta]
                orden = juntar(orden, np.array([otra for _, otra in apuntes]))[:hasta]
        redes.append(estudia_todo(sabe, orden, semilla))
        print(f"   ronda {ronda}: {viajes} viajes, y ya van {len(sabe)} apuntes")
    return redes, sabe, orden

def examen(red, semilla, cuantas=12, lejos=0, empujones=False):
    """Cuántos tramos hace con cada pieza. `lejos`: a cuántos milímetros de su sitio empieza la mano, hacia fuera."""
    azar, hechos = np.random.default_rng(semilla), []
    for sitio in sitios_nuevos(cuantas, semilla):
        hacia = np.arctan2(INICIO[1], INICIO[0] - 150) + azar.uniform(-np.pi / 2, np.pi / 2)
        cuando, tira = azar.integers(8, 45), azar.uniform(-np.pi, np.pi)
        empujon = [cuando, 100 * np.cos(tira), 100 * np.sin(tira)] if empujones else None
        hechos.append(viaje(red, sitio, apartada=lejos * np.array([np.cos(hacia), np.sin(hacia)]), empujon=empujon)[0])
    return np.array(hechos)

prueba = np.array([[1.0, 2.0]]), np.array([[3.0, 4.0], [5.0, 6.0]])
comprueba(limpio(respuesta_de(juntar, *prueba)) if hecho(juntar, *prueba) else Ellipsis, [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])
listo_3 = listo_2 and hecho(juntar, *prueba) and len(juntar(*prueba)) == 3                # si se pierden apuntes por el camino, no seguimos
if listo_3:
    empieza_a_contar = time.time()
    redes, sabe_hoy, orden_hoy = rondas(SABE[:MITAD], ORDEN[:MITAD], 0, len(SABE), red=primera)
    print("                          " + "".join(f"{tramo:>8}" for tramo in TRAMOS))
    for nombre, red in [("antes de preguntar", redes[0]), ("tras la ronda 1", redes[1]), ("tras la ronda 2", redes[2])]:
        hechos = examen(red, 300)
        print(f"{nombre:<26}" + "".join(f"{(hechos >= tramo).sum():>8}" for tramo in range(1, 5)) + "   de 12")
    print(f"Ha tardado {round(time.time() - empieza_a_contar)} segundos")
    plt.figure(figsize=(6.4, 4.4))
    plt.plot(-SABE[:MITAD, 4], SABE[:MITAD, 3], ".", color=GRIS, markersize=3, label="apuntes de verle hacer")
    plt.plot(-sabe_hoy[MITAD:, 4], sabe_hoy[MITAD:, 3], ".", color=ROJO, markersize=3, label="apuntes de preguntarle")
    plt.gca().set_aspect("equal")
    plt.xlabel("hacia la derecha (mm)")
    plt.ylabel("hacia delante (mm)")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return np.concatenate([viejo, nuevo])'''],
    "`np.concatenate([viejo, nuevo])`.",
    """Lee la primera fila. Antes de preguntar ya cogía casi todas las piezas. Lo que no sabía era **acabar**: volvía a su sitio 2 veces de 12. Con doce viajes y minuto y medio de maestro, hace la tarea entera las doce.

Ahora la gráfica: dónde estaba la mano en cada apunte. Muchos rojos caen encima de los grises. Ahí la red iba bien, y la pregunta sobraba. Busca los que están **solos**: la fila que se escapa por la derecha, los de abajo a la izquierda. Son viajes en los que se perdió. En las demostraciones no hay ni un punto gris por esa zona, y es donde más falta hacía.

Nadie eligió esos sitios. Los eligió ella, al equivocarse.""",
    titulo="Todo junto"), md('''
**Buen sitio para parar.**

## 6. Los mismos minutos

Ahora, la comparación justa. Tres redes, con **1800 apuntes** cada una, del mismo maestro:

- La que solo le ha visto **recitar**: 1800.
- La misma, con el **temblor** de C10.2, que es la rival más dura.
- La que ha **preguntado**: 900 de verle y 900 de preguntarle.

Y dos exámenes: empezando en su sitio, y con la mano a 10 centímetros. Ninguna ha practicado nunca lo segundo.
'''), code('''if listo_3:
    LAS_TRES = {"recitar": recitada, "recitar, con temblor": estudia_todo(SABE, ORDEN, 0, tiembla=0.02), "preguntar": redes[-1]}
    print("tarea entera, de 12        en su sitio     a 10 cm")
    for nombre, red in LAS_TRES.items():
        cuentas = [(examen(red, 301, lejos=lejos) == 4).sum() for lejos in [0, 100]]
        print(f"{nombre:<26} {cuentas[0]:>11} {cuentas[1]:>11}")'''), md('''
Los mismos minutos de maestro, y el mismo rato de estudio. La que solo le vio recitar no acaba ninguna. La que preguntó, casi todas, y también cuando la mano empieza lejos.

Pero desconfía de una tabla con **una red de cada clase**, sobre todo si le va mal a la rival. Repetimos la prueba con tres redes, 36 piezas, y al temblor le dimos además otra oportunidad: estudiar casi el doble.

| Tarea entera, de 36 | en su sitio | a 10 cm |
|---|---|---|
| Recitar con temblor, 5000 montones | 19 | 9 |
| Recitar con temblor, 9000 montones | 34 | 23 |
| Preguntar, 5000 montones | 36 | 34 |

Así que el temblor no era malo: **estudiaba poco**. Si le das tiempo, y nada se tuerce, casi empata, y no gasta ni un minuto más de maestro. Donde se queda atrás es cuando algo saca a la mano de su sitio.

## 7. Callar cuando va bien

En la autoescuela, el profesor no habla todo el rato. Hay otra manera de repartir su tiempo: la red lleva la mano, y él **solo coge el mando cuando se equivoca mucho**. Endereza, y se lo devuelve. Solo se apunta lo que hace él mientras lo lleva.

¿Cuándo lo coge y cuándo lo suelta? Si usara el mismo número para las dos cosas, estaría cogiéndolo y soltándolo sin parar. Así que lo coge si se diferencian en más de **60**, y no lo suelta hasta que se diferencian en menos de **20**.
'''), *turno('''
`lo_lleva_el` dice si el maestro ya tiene el mando. El límite es 20 si ya lo tiene, y 60 si no: `diferencia > (20 if lo_lleva_el else 60)`.
''', '''def coge_el_mando(diferencia, lo_lleva_el):
    return ...

prueba = [(100, False), (40, False), (40, True), (10, True)]
comprueba([bool(respuesta_de(coge_el_mando, *una)) for una in prueba] if hecho(coge_el_mando, 100, False) else Ellipsis, [True, False, True, False])
listo = listo_3 and hecho(coge_el_mando, 100, False)
if listo:
    azar, corregido, decimas = np.random.default_rng(77), [], 0
    for sitio in ZONA + azar.uniform([-80, -100], [80, 100], (20, 2)):
        _, camino, apuntes = viaje(primera, sitio, "corrige")
        corregido += apuntes
        decimas += len(camino)
    print(f"20 viajes, {round(decimas / HZ)} segundos de mano. El maestro la ha llevado {round(len(corregido) / HZ)} segundos: {round(100 * len(corregido) / decimas)} de cada 100")
    con_correcciones = estudia_todo(juntar(SABE[:MITAD], np.array([una for una, _ in corregido])), juntar(ORDEN[:MITAD], np.array([otra for _, otra in corregido])), 0)
    for nombre, red, cuantos in [("antes", primera, MITAD), ("con las correcciones", con_correcciones, MITAD + len(corregido))]:
        print(f"{nombre:<22} {cuantos:>5} apuntes   tarea entera: {(examen(red, 302) == 4).sum():>2} de 12")''', [
    '''    return diferencia > (20 if lo_lleva_el else 60)'''],
    "`diferencia > (20 if lo_lleva_el else 60)`.",
    """La mano se ha movido 189 segundos, y el maestro solo la ha llevado 44. De cada cuatro segundos, ha callado tres. Con eso, la red pasa de no acabar ninguna a acabar 11 de 12, y con menos apuntes que en el apartado 6: 1340 en vez de 1800.

¿Entonces es mejor? Depende de qué cuentes. Sus manos han trabajado menos. Pero sus **ojos** han estado los 189 segundos pendientes. En C10.3 le pondremos precio a cada cosa.""",
    titulo="Coger y soltar el mando"), md('''
## 8. La mente del robot

Una prueba que **nadie** ha enseñado, ni ella ha practicado: a mitad de la tarea, alguien le aparta la mano 10 centímetros. Preguntamos a la que solo ha visto recitar y a la que ha preguntado.
'''), code('''if listo:
    print("con un empujón                " + "".join(f"{tramo:>8}" for tramo in TRAMOS))
    for nombre in ["recitar", "preguntar"]:
        hechos = examen(LAS_TRES[nombre], 303, empujones=True)
        print(f"{nombre:<30}" + "".join(f"{(hechos >= tramo).sum():>8}" for tramo in range(1, 5)) + "   de 12")'''), md('''
Con el empujón, las dos cogen más o menos las mismas. La diferencia está en lo que viene **después**: la que solo vio recitar no acaba ninguna, y la que preguntó acaba la mitad. Mejor, pero la mitad no es para presumir. En nuestras pruebas, con empujones, la del temblor aguantaba algo más (29 de 36, contra 23). Las cinco preguntas:

1. **¿Qué percibe?** Los mismos siete números que ayer. El maestro ve más que ella, pero eso no le llega: le llega solo lo que él contesta.
2. **¿Qué cree?** Sigue sin saber decir «aquí no he estado nunca». Lo que pasa es que ahora hay menos sitios de esos.
3. **¿Cómo decide?** Como ayer: mezcla las respuestas de situaciones parecidas. Pero ahora, entre las parecidas, hay algunas de cuando iba torcida.
4. **¿Qué ha cambiado por dentro al aprender?** Es la misma red, con sus diez mil números, y ha estudiado los mismos montones. Solo han cambiado **las lecciones**.
5. **¿Qué ayuda necesita?** Los empujones no salieron en ningún viaje, y se nota. Lo lógico sería empujarla **mientras** tiene a quien preguntar. Eso no lo hemos probado.

Un niño que aprende a andar tampoco estudia vídeos de gente andando. Se tambalea, y alguien le da la mano justo entonces. ¿Dónde falla la comparación? El niño **nota** que se cae y busca la mano. La red no se entera: por eso pregunta en cada décima, haga falta o no.

## 9. Dónde está el aprendizaje

En P10.2 los sitios los elegía el maestro. En P3.5, cuando la mano balbuceaba, los elegía ella, pero no había nadie a quien preguntar. Hoy se han juntado las dos cosas: **los sitios son suyos, y las respuestas, de él**.

Y fíjate en qué no hemos tocado. Ni la red, ni la manera de estudiar, ni el maestro, ni los minutos. Solo **dónde** se gastan esos minutos. Cuando un robot no aprende, lo primero que se le ocurre a todo el mundo es ponerle una red más grande. Muchas veces, lo que falta es preguntar en otro sitio.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Preguntar donde va el robot, y no donde fue el maestro | En la etapa 13, con brazos de verdad: así se corrigen hoy casi todos |
| Contar los minutos del maestro | En toda la etapa. Es lo único que no se puede comprar con más ordenador |
| Coger tarde y soltar tarde | En 11.x y en cualquier máquina que cambie de modo: un termostato hace lo mismo |
'''), md('''
## 10. Hito 10.3

**Superar a 10.2 con los mismos minutos de demostración.** Otra semilla, desde el principio: una red que solo ve recitar y otra que pregunta, con los mismos apuntes. Junto con las dos de antes, hacen 24 piezas nuevas cada bando. La diferencia tiene que ser de verdad: su intervalo (P5.8) no puede tocar el cero.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 7")
    fallos = 1
else:
    otras, sabe_dos, _ = rondas(SABE[MITAD:], ORDEN[MITAD:], 1, len(SABE))
    recita = np.concatenate([examen(red, 1030 + n) == 4 for n, red in enumerate([recitada, estudia_todo(SABE, ORDEN, 1)])])
    pregunta = np.concatenate([examen(red, 1030 + n) == 4 for n, red in enumerate([redes[-1], otras[-1]])])
    azar = np.random.default_rng(103)
    ventajas = [100 * (azar.choice(pregunta, 24).mean() - azar.choice(recita, 24).mean()) for vez in range(5000)]
    poco, mucho = np.percentile(ventajas, [2.5, 97.5])
    print(f"Apuntes de cada bando: {len(SABE)} y {len(sabe_dos)}")
    print(f"Tarea entera: recitando {recita.sum()} de 24, preguntando {pregunta.sum()} de 24. Ventaja: entre {round(poco)} y {round(mucho)} puntos de cada 100")
    if len(sabe_dos) > len(SABE) or len(sabe_hoy) > len(SABE):
        print("✘ La que pregunta ha gastado más minutos de maestro: así no vale")
        fallos += 1
    if poco <= 0:
        print("✘ La ventaja podría ser suerte: su intervalo toca el cero")
        fallos += 1
    dos = np.array([[1.0, 2.0], [3.0, 4.0]])                                              # y las cuatro herramientas, con otros números
    for nombre, tuyo, debe in [("distancias", distancias(np.array([[0, 0, 0, 1.0], [0, 6, 8, 0]]), np.zeros(4)), [100, 10]),
                               ("apunte", apunte(1, 2, 3), [1, 3]),
                               ("juntar", juntar(dos, dos[:1]), [[1, 2], [3, 4], [1, 2]]),
                               ("coge_el_mando", [coge_el_mando(cuanto, lleva) for cuanto, lleva in [(61, False), (59, False), (21, True), (19, True)]], [True, False, True, False])]:
        if np.shape(tuyo) != np.shape(debe) or not np.allclose(tuyo, debe):
            print("✘", nombre, "no da lo que debe: repasa su ejercicio")
            fallos += 1

if fallos == 0:
    print("HITO 10.3 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba, y repasa los ejercicios que tengan una ✘")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.nonzero(lejos <= lejos.min() + 3)[0][-1]` | De los momentos casi igual de cercanos, el último. Si no, al cerrar la mano se quedaría para siempre en «cierra» |
| `np.ptp(…, axis=0).max() < 8` | `ptp` es el mayor menos el menor: cuánto se ha movido la mano en el último segundo y medio |
| `5000 // (len(sabe) // 64)` | Cuántas vueltas dar para que todas las redes estudien los mismos montones |
| `en_casa += tramo == 4` | Cuenta las décimas que lleva de vuelta en su sitio. Un sí vale 1 |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Todo es de P10.1 y P10.2. Lo que ha cambiado de sitio:

| Orden | Qué hace |
|---|---|
| `lo_que_sabe()` | Junta los tres números de ver y los cuatro de sentir |
| `siguiente_tramo(tramo)` | Mira la pieza y la mano, y dice si ya ha hecho el tramo que tocaba |
| `estudiar(…, tiembla=0.02)` | El truco de C10.2, listo para encender |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Tras las rondas, la red va peor | Mira `apunte`: si guardas lo que manda la red, estudia sus propios fallos |
| «¡Bien!» en todo, y el hito no sale | Vuelve a ejecutar desde el apartado 3, en orden |
| Tarda mucho más de lo que pone | Cierra otros cuadernos abiertos. Cada uno se queda con un trozo del ordenador |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| DAgger | Ir juntando datos (*dataset aggregation*): el robot conduce, el maestro contesta, y se estudia todo |
| Apunte | Una situación y la respuesta que había que dar |
| Intervenir | Coger el mando solo cuando hace falta, y devolverlo |

**Sigue en C10.3**, el cuaderno de ciencia: por qué funciona, cuándo **no** funciona, y el maestro que cambiaba de idea.
''')]
