"""El cuaderno P9.5: un mecanismo que no ha visto nunca; a qué se parece, qué parte de lo aprendido sirve y cuál estorba. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun7 import COGIDAS
from comun8 import BRAZO, LLEGAR, PIEZAS, VIAJAR
from comun9 import CABEZA, CAJON, COMPUERTA, MECANISMOS, PUERTA, TARRO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def otra_media(datos):
    return AZAR.choice(datos, len(datos)).mean()

def intervalo(nueva, vieja, veces=5000):
    """Lo de P5.8: entre qué dos números está la diferencia, casi seguro."""
    return np.percentile([otra_media(np.asarray(nueva, float)) - otra_media(np.asarray(vieja, float)) for vez in range(veces)], [2.5, 97.5])

AZAR = np.random.default_rng(58)
empieza_a_contar = time.time()
UNICA, LIBRETA = la_de_antes()
print("La red de P9.4, otra vez. De cada 100, abre:", *[f"{nombre} {nota(UNICA, cual)}" for cual, nombre in enumerate(NOMBRES)], sep="   ")
print(f"Taller listo. La red ha tardado {round(time.time() - empieza_a_contar)} segundos")
'''

P = [md(r'''
# P9.5 · Esto me suena

**Etapa 9, usa mecanismos. Cuaderno de práctica.** Es el último de la etapa. Va después de C9.4.

## Qué vas a hacer hoy

Coges un coche de alquiler. No lo has visto nunca, y a los cinco minutos vas conduciendo. No has empezado de cero: has empezado desde **todos los coches que ya conocías**. Y lo único que te sale mal es buscar el intermitente donde estaba en el tuyo.

La mano sabe cajones, puertas, manillas y tapas. Hoy le ponemos delante una **compuerta de máquina**, que no ha visto en su vida. Vas a ver:

1. Cuánto sabe hacer antes de practicar. Depende de a qué crea que se parece.
2. Cuántos intentos se ahorra. Y si es suerte o no.
3. Qué parte de lo que sabe le sirve, y cuál le **estorba**.
4. Qué pasa cuando practica con la mano de verdad, y no imaginando. Aquí te espera una sorpresa.

Hay seis «✏ Tu turno», y el último está en el hito. Calcula dos horas, con un buen sitio para parar a la mitad.
'''), recuerda([
    ("¿Quién le da la respuesta buena a la red?", "El mecanismo: es hacia donde se ha movido de verdad (P9.4)."),
    ("¿Para qué sirve la libreta con lecciones viejas?", "Para repasarlas mientras aprende lo nuevo, y no olvidar (P9.4)."),
    ("Una receta saca mejor nota que otra. ¿Cuándo te lo crees?", "Cuando el intervalo de la diferencia no toca el cero (P5.8)."),
]), md('''
## 1. Preparar el taller

Esta vez tarda un poco más: vuelve a entrenar la red de P9.4, que es de donde partimos.
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + COGIDAS + PIEZAS + CAJON + PUERTA + TARRO + MECANISMOS + CABEZA + COMPUERTA + EXTRA, True), md('''
## 2. La compuerta

Muchas máquinas llevan una: una pantalla transparente que se aparta para meter o sacar la pieza. Esta cuelga de **dos brazos iguales**, como un columpio. Por eso, al abrirla, no va recta: **sale y sube**, siempre de pie.

Y no hay dos iguales. Según cómo estén los brazos al empezar, unas salen de frente y luego suben, y otras suben casi desde el principio. Desde fuera no se sabe.
'''), *turno('''
La compuerta cuelga de un brazo que mide `radio`. `empieza` y `ahora` son lo que está girado el brazo, al principio y ahora. Con el seno y el coseno de C3.6:
lo que **sale** es `radio * (np.sin(ahora) - np.sin(empieza))`. Ya está puesto. Lo que **sube** es `radio * (np.cos(empieza) - np.cos(ahora))`.
''', '''def arco(radio, empieza, ahora):
    sale = radio * (np.sin(ahora) - np.sin(empieza))
    sube = ...
    return sale, sube

prueba = 100.0, 0.0, np.pi / 2
comprueba([round(float(parte)) for parte in arco(*prueba)] if arco(*prueba)[1] is not ... else Ellipsis, [100, 100])
listo_1 = arco(*prueba)[1] is not ...
if listo_1:
    plt.figure(figsize=(7, 3.6))
    varias = Compuertas(np.zeros(14, int), np.random.default_rng(3))
    caminos = np.array([varias.camino(np.full(14, va)) for va in np.linspace(0, ENTERA, 20)])
    for una in range(14):
        plt.plot(caminos[:, una, 0], caminos[:, una, 2], color=ROJO, alpha=0.7, label="catorce compuertas" if una == 0 else None)
    plt.plot([0, 180], [0, 0], color=AZUL, linewidth=3, label="cualquier cajón, visto de lado")
    plt.xlabel("hacia atrás (mm)")
    plt.ylabel("hacia arriba (mm)")
    plt.gca().set_aspect("equal")
    plt.ylim(-10, 200)
    plt.legend(fontsize=8, loc="upper right")
    plt.show()''', [
    '''    sube = radio * (np.cos(empieza) - np.cos(ahora))'''],
    "`radio * (np.cos(empieza) - np.cos(ahora))`.",
    """Los cajones, vistos de lado, son la raya azul: no suben nada. Ninguno de los cuatro mecanismos que conoce sale y sube a la vez. **Esto es nuevo de verdad.**

Unas compuertas empiezan pegadas a la raya azul, y otras se van hacia arriba enseguida. Guárdate esta diferencia para dentro de un momento.""",
    titulo="Sale y sube"), md('''
## 3. ¿A qué se parece?

La red de P9.4 necesita que le digan **qué tiene delante**, con una ficha de cuatro números: cajón, puerta, manilla o tapa. Y no hay ficha de compuerta. Entonces, ¿qué le decimos?

Lo que harías tú: «mira, esto es **como** un…». Probamos las cuatro mentiras. Sin practicar nada: la red de P9.4, tal cual.
'''), *turno('''
`notas` es una lista con lo que saca con cada ficha. ¿En qué puesto está la mejor? `np.argmax(notas)`.
''', '''def a_que_se_parece(notas):
    return ...

comprueba(int(respuesta_de(a_que_se_parece, [10, 80, 30])) if hecho(a_que_se_parece, [10, 80, 30]) else Ellipsis, 1)
listo_2 = listo_1 and hecho(a_que_se_parece, [10, 80, 30])
if listo_2:
    notas = [nota(UNICA, cual, mundo=Compuertas, cuantos=1000, semilla=950) for cual in range(4)]
    for nombre, valor in zip(NOMBRES, notas):
        print(f"Le decimos «es como {'un' if nombre == 'cajón' else 'una'} {nombre}»: abre {valor:>3} de cada 100 compuertas")
    COMO = int(a_que_se_parece(notas))
    print("Se parece más a:", NOMBRES[COMO])
    varias = Compuertas(np.zeros(4000, int), np.random.default_rng(951))
    _, _, bien = practicar(UNICA, np.full(4000, COMO), np.random.default_rng(951), pide=1, mundo=Compuertas)
    tramos = range(-10, 45, 11)
    plt.figure(figsize=(7, 3))
    plt.bar([f"{desde} a {desde + 11}" for desde in tramos], [100 * bien[(varias.empieza >= desde) & (varias.empieza < desde + 11)].mean() for desde in tramos], color=VERDE)
    plt.xlabel("grados que lleva girado el brazo al empezar (0: sale de frente)")
    plt.ylabel("abre, de cada 100")
    plt.show()''', [
    '''    return np.argmax(notas)'''],
    "`np.argmax(notas)`.",
    """Sin haber visto **ni una** compuerta, abre 74 de cada 100. Solo por creer que es un cajón. Y la misma cabeza, creyendo que es una tapa, no abre ninguna: se pone a darle vueltas.

Mira ahora el dibujo. Las que salen de frente las abre todas, como si fueran cajones. Las que suben enseguida, casi ninguna. **Falla justo en lo que es nuevo.**

De eso va aprovechar lo que ya sabes. Si lo nuevo se parece a algo, no tienes que aprenderlo entero: solo la diferencia.""",
    titulo="La mejor mentira"), md('''
## 4. Contar los intentos

Ahora sí, a practicar. Pero **de uno en uno**: un intento, estudia lo que le ha enseñado, y examen con 200 compuertas que no ha visto. Otro intento, y así. ¿Cuántos necesita para abrir 95 de cada 100?

Lo hacen tres redes:

- Una que **empieza de cero**.
- La que ya sabe, y le decimos que es **como un cajón**.
- La que ya sabe, y le decimos que es **como una tapa**. A ver qué hace con el mal consejo.
'''), *turno('''
`notas` es la nota después de 0 intentos, de 1, de 2… ¿Cuál es el **primer** puesto en el que llega a la meta? `np.argmax(notas >= meta)`: la comparación da síes y noes, y `argmax` busca el primer sí.
''', '''def intentos_hasta(notas, meta):
    notas = np.array(notas)
    if notas.max() < meta:
        return len(notas)                                    # no ha llegado
    return ...

comprueba(int(respuesta_de(intentos_hasta, [0, 40, 96, 90, 97], 95)) if hecho(intentos_hasta, [0, 40, 96], 95) else Ellipsis, 2)
listo_3 = listo_2 and hecho(intentos_hasta, [0, 40, 96], 95)
META, COMO_MUCHO = 95, 14

def copia(red):
    """Otra red, con los mismos números. Así no estropeamos la original."""
    nueva = red_nueva(0)
    nueva.load_state_dict(red.state_dict())
    return nueva

def poco_a_poco(red, cree, semilla, viejas=None):
    """Practica compuertas de una en una, en la imaginación, hasta llegar a la meta. Devuelve sus notas."""
    azar, junta, notas = np.random.default_rng(semilla), [], [nota(red, cree, mundo=Compuertas)]
    motor = torch.optim.Adam([numeros for numeros in red.parameters() if numeros.requires_grad], 2e-3)
    while notas[-1] < META and len(notas) <= COMO_MUCHO:
        sabia, lecciones, _ = practicar(red, np.array([cree]), azar, 0.3, mundo=Compuertas)
        if len(sabia):                                       # si no se ha movido nada, no hay lección
            junta.append((sabia, lecciones))
        if junta:
            estudiar(red, motor, tuple(map(np.concatenate, zip(*junta))), azar, viejas)
        notas.append(nota(red, cree, mundo=Compuertas))
    return notas

def media_de(curvas):
    """Junta varias curvas de distinto largo: la que ya ha llegado se queda en su última nota."""
    largo = max(map(len, curvas))
    return np.mean([curva + [curva[-1]] * (largo - len(curva)) for curva in curvas], axis=0)

if listo_3:
    TAPA, SEMILLAS, resultados = 3, range(12), {}
    plt.figure(figsize=(8, 3.4))
    for nombre, hacer, color in [("de cero", lambda semilla: poco_a_poco(red_nueva(100 + semilla), COMO, semilla), GRIS),
                                 ("sabiendo, «como un cajón»", lambda semilla: poco_a_poco(copia(UNICA), COMO, semilla), VERDE),
                                 ("sabiendo, «como una tapa»", lambda semilla: poco_a_poco(copia(UNICA), TAPA, semilla), ROJO)]:
        curvas = [hacer(semilla) for semilla in SEMILLAS]
        resultados[nombre] = [intentos_hasta(curva, META) for curva in curvas]
        plt.plot(media_de(curvas), "o-", color=color, label=nombre)
        print(f"{nombre:<28} intentos: {' '.join(f'{cuantos:>2}' for cuantos in resultados[nombre])}    de media, {con_coma(np.mean(resultados[nombre]))}")
    plt.axhline(META, color=GRIS, linestyle="--", linewidth=1)
    plt.xlabel("intentos")
    plt.ylabel("abre, de cada 100")
    plt.xlim(-0.3, 8.3)
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return np.argmax(notas >= meta)'''],
    "`np.argmax(notas >= meta)`.",
    """Empieza por el principio de cada raya. La verde sale de 73, sin practicar nada. Las otras dos, de abajo del todo.

La roja sabe mucho, y no le sirve: 5,7 intentos, más que la que no sabe nada. El mal consejo sale caro. Hasta que descubre que aquello no gira, lo que sabe le **estorba**.

Pero lo raro es la verde. Con toda su ventaja, tarda 3,7 intentos de media. Y la que empieza de cero, 4,3. ¿**Casi lo mismo**? ¿Para eso tanto aprender?

Mira su lista antes de seguir. Casi siempre tarda 1 o 2. Pero dos veces ha tardado 13 y 15. Algo le ha pasado en esas dos. Piensa qué puede ser. La pista está en P9.4.""",
    titulo="El primer sí"), md('''
**Buen sitio para parar.**

## 5. Qué sirve, y qué estorba

Le hemos dejado todo lo que sabía. ¿Hacía falta todo? La red tiene tres capas de números. Las dos primeras son **lo de dentro**: ahí resume lo que nota. La última traduce ese resumen en una flecha: hacia dónde tirar.

Probamos a quitarle o a sujetarle cosas, y contamos intentos otra vez. Y en todas, el remedio de P9.4: que **repase** la libreta mientras aprende, mitad y mitad.
'''), *turno('''
Congelar una capa es que sus números no puedan cambiar al estudiar. Cada grupo de números tiene un interruptor, `requires_grad` («necesita cuesta»). Apágalo: `False`.
''', '''def congelar(capa):
    for numeros in capa.parameters():
        numeros.requires_grad = ...

prueba = nn.Linear(2, 2)
try:
    congelar(prueba)
except (TypeError, RuntimeError):                            # todavía están los puntos suspensivos
    prueba = None
comprueba([numeros.requires_grad for numeros in prueba.parameters()] if prueba is not None else Ellipsis, [False, False])
listo_4 = listo_3 and prueba is not None

def preparar(congeladas=(), ultima_nueva=None):
    """Una copia de la red que ya sabe, con esas capas congeladas, o con la última cambiada por una sin estrenar."""
    red = copia(UNICA)
    for capa in congeladas:
        congelar(red[capa])
    if ultima_nueva is not None:
        red[4] = red_nueva(300 + ultima_nueva)[4]
    return red

if listo_4:
    for nombre, hacer in [("todo, y repasa", lambda semilla: preparar()),
                          ("lo de dentro, congelado, y repasa", lambda semilla: preparar([0, 2])),
                          ("la última capa, nueva, y repasa", lambda semilla: preparar(ultima_nueva=semilla)),
                          ("red en blanco, y repasa", lambda semilla: red_nueva(100 + semilla))]:
        resultados[nombre] = [intentos_hasta(poco_a_poco(hacer(semilla), COMO, semilla, LIBRETA), META) for semilla in SEMILLAS]
    for nombre, cuantos in sorted(resultados.items(), key=lambda cosa: np.mean(cosa[1])):
        print(f"{nombre:<34} {con_coma(np.mean(cuantos)):>5} intentos   {'█' * round(5 * np.mean(cuantos))}")
    for otra in ["sabiendo, «como un cajón»", "todo, y repasa"]:
        abajo, arriba = intervalo(resultados["de cero"], resultados[otra])
        print(f"Lo que se ahorra {otra.replace('todo, y repasa', 'la que repasa').replace('sabiendo, «como un cajón»', 'la que no repasa')}, contra la de cero: entre {con_coma(abajo)} y {con_coma(arriba)} intentos. {'Es de verdad' if abajo > 0 else 'No se sabe: el cero está dentro'}")''', [
    '''        numeros.requires_grad = False'''],
    "`numeros.requires_grad = False`.",
    """**Era el olvido.** Un intento son lecciones de **una** compuerta. Si solo estudia esas, sus números se van detrás de esa compuerta, y estropean lo que ya sabía. Con el repaso, 1,2 intentos.

Fíjate en las dos últimas líneas. Sin repasar, no podemos ni decir que saber ayude: el cero está dentro del intervalo. Repasando, sí, y mucho. Saber no basta. Hay que **no perderlo** mientras se aprende.

Las otras filas dicen qué parte le sirve:

- **Lo de dentro, congelado: 1,5.** Casi igual. Le basta con tocar la última capa: 325 números, de 5445. Lo que lleva dentro le vale tal cual.
- **La última capa, nueva: 2,0.** Empieza sin saber mover la mano, y aun así va el doble de rápido que de cero.
- **Red en blanco, con la libreta: 3,1.** Los recuerdos solos ayudan menos. No es lo mismo heredar los apuntes que la cabeza de quien los escribió.

Y una confesión. Preparando este cuaderno, lo de congelar nos salió al revés: 5,4 intentos. Era culpa del **examen**. Algunas compuertas iban tan duras que no daba tiempo a abrirlas ni tirando perfecto, así que ninguna red podía pasar de 95 o 96, y llegar era cuestión de suerte. Cuando una nota choca siempre con el mismo techo, desconfía del examen antes que del alumno.""",
    titulo="Congelar"), md('''
## 6. La mente del robot: ¿dónde cae lo nuevo?

En P9.4 dibujamos lo que pasa dentro de la red, resumido en dos números. El cajón y la puerta caían en el mismo sitio, y la manilla y la tapa, aparte. ¿Y la compuerta, que no ha visto nunca? Mírala **antes** de practicar, y **después**.
'''), code('''def por_dentro(red, cual, mundo=Imaginados, cuantos=300):
    """Lo que hacen las 64 neuronas de dentro en muchas situaciones de abrir."""
    azar = np.random.default_rng(6)
    sabia, _, _ = practicar(red, np.full(60, cual), azar, pide=1, mundo=mundo)
    sabia = sabia[:len(sabia) // 2]                          # la segunda mitad son las de cerrar
    with torch.no_grad():
        return red[:4](torch.tensor(sabia[azar.integers(len(sabia), size=cuantos)], dtype=torch.float32)).numpy()

def numeros_de(red, capa):
    return red[capa].weight.detach().numpy()

if listo_4:
    azar, YA_SABE = np.random.default_rng(95), preparar()
    motor, junta = torch.optim.Adam(YA_SABE.parameters(), 2e-3), []
    for intento in range(4):
        junta.append(practicar(YA_SABE, np.array([COMO]), azar, 0.3, mundo=Compuertas)[:2])
        estudiar(YA_SABE, motor, tuple(map(np.concatenate, zip(*junta))), azar, LIBRETA)
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 3.8), sharex=True, sharey=True)
    base = np.concatenate([por_dentro(UNICA, cual) for cual in range(4)])
    _, _, ejes = np.linalg.svd(base - base.mean(axis=0), full_matrices=False)
    for cuadro, red, titulo in [(cuadros[0], UNICA, "antes de practicar"), (cuadros[1], YA_SABE, "después de 4 intentos")]:
        for cual, color in enumerate([AZUL, VERDE, "#c08a00", GRIS]):
            cuadro.plot(*((por_dentro(red, cual) - base.mean(axis=0)) @ ejes[:2].T).T, ".", color=color, alpha=0.3, label=NOMBRES[cual])
        cuadro.plot(*((por_dentro(red, COMO, Compuertas) - base.mean(axis=0)) @ ejes[:2].T).T, ".", color=ROJO, alpha=0.6, label="compuerta")
        cuadro.set_title(titulo, fontsize=10)
    cuadros[0].legend(fontsize=8)
    plt.tight_layout()
    plt.show()
    print("Lo que ha cambiado cada capa, de cada 100 partes:", *[f"{nombre} {round(100 * np.linalg.norm(numeros_de(YA_SABE, capa) - numeros_de(UNICA, capa)) / np.linalg.norm(numeros_de(UNICA, capa)))}" for nombre, capa in [("primera", 0), ("segunda", 2), ("última", 4)]], sep="   ")
    print("Y lo de antes, ¿lo sigue sabiendo? De cada 100, abre:", *[f"{nombre} {nota(YA_SABE, cual)}" for cual, nombre in enumerate(NOMBRES)], sep="   ")'''), md('''
**Antes**, los puntos rojos caen encima de los azules y los verdes. Para ella, una compuerta **es** un cajón. Por eso tiraba tan bien de las que salen de frente, y tan mal de las otras.

**Después**, se han despegado. La compuerta tiene ya su propio sitio, pero pegado al del cajón, y no en cualquier parte. La manilla y la tapa siguen lejos, donde estaban.

Es una de las imágenes más útiles del curso. Aprender algo nuevo, si ya sabes cosas, no es abrir un hueco vacío en la cabeza. Es **separar un trozo** de lo que más se le parece.

Dos detalles, por ser justos. Cuando la dejamos, toca todo: la segunda capa cambia 37 partes de cada 100. Que pueda aprender con lo de dentro quieto no quiere decir que lo deje quieto. Y el cajón ha bajado de 100 a 96. Comparte ficha con la compuerta, y algo se rozan.
'''), md('''
## 7. Lo que ve la mano: practicar de verdad

Hasta aquí, todo imaginado. Fallar no cuesta nada. Ahora practica **con la mano**, en el simulador, con la compuerta delante. El ojo le dice dónde está el tirador, y a partir de ahí, a tirar y a notar.

La regla: para cuando le salgan **tres seguidas**. Una vale si la abre entera sin pasar de 30 newtons.

Primero la que sabe. Después, una que empieza de cero, con ocho intentos como mucho. Fíjate en la fuerza.
'''), *turno('''
`historia` es una lista de síes y noes, uno por intento. Las tres últimas son `historia[-3:]`. ¿Son `[True, True, True]`?
`historia[-3:] == [True, True, True]`.
''', '''def tres_seguidas(historia):
    return ...

comprueba([respuesta_de(tres_seguidas, h) for h in ([True, True], [True, False, True, True], [False, True, True, True])] if hecho(tres_seguidas, [True]) else Ellipsis, [False, False, True])
listo = listo_4 and hecho(tres_seguidas, [True])

def con_la_mano(red, cual, azar, tantea=0.0, vistas=None):
    """Agarra esa compuerta y la abre como diga la red. Devuelve lo que sabía, las lecciones, cuánto la ha abierto y la fuerza más grande."""
    agarrar_compuerta(cual, azar, vistas)
    sabia, lecciones, ultimo, mayor = [], [], np.zeros(5), 0
    esta, fuerza = donde_y_fuerza(azar)
    for paso in range(110):
        sabia.append(lo_que_sabe(np.array([COMO]), fuerza[None], ultimo[None], [1.0], [0])[0])
        flecha = preguntar(red, sabia[-1][None])[0] + tantea * azar.normal(size=5) * (azar.random() < 0.5)
        llega = mandar(esta + cuanto_avanza(max(1, np.linalg.norm(fuerza))) * flecha / np.linalg.norm(flecha), vistas if paso % 2 == 0 else None)
        antes, (esta, fuerza) = esta, donde_y_fuerza(azar)
        largo, mayor = np.linalg.norm(esta - antes), max(mayor, np.linalg.norm(fuerza))
        ultimo = (esta - antes) / largo if largo > 0.8 else np.zeros(5)
        lecciones.append(hacia_abrir(ultimo, np.linalg.norm(esta) > np.linalg.norm(antes)))
        if cuanto_abre() >= ENTERA or not llega or mayor > 45:
            break
    for paso in range(len(lecciones) - 2, -1, -1):
        lecciones[paso] = lecciones[paso] if lecciones[paso].any() else lecciones[paso + 1]
    vale = np.any(lecciones, axis=1)
    return *en_los_dos_sentidos(np.array(sabia)[vale], np.array(lecciones)[vale]), cuanto_abre(), mayor

def aprender_con_la_mano(red, azar, viejas=None, como_mucho=8, vistas=None):
    """Practica con la mano hasta que le salgan tres seguidas. Devuelve la historia y las fuerzas."""
    motor, junta, historia, fuerzas = torch.optim.Adam(red.parameters(), 2e-3), [], [], []
    while len(historia) < como_mucho and not tres_seguidas(historia):
        sabia, lecciones, abre, mayor = con_la_mano(red, una_compuerta(azar), azar, 0.3, vistas if not historia else None)
        historia.append(bool(abre >= ENTERA and mayor < 30))
        fuerzas.append(mayor)
        if len(sabia):
            junta.append((sabia, lecciones))
        if junta:
            estudiar(red, motor, tuple(map(np.concatenate, zip(*junta))), azar, viejas)
        print(f"   intento {len(historia)}: {'abierta' if abre >= ENTERA else f'se queda en {max(0, round(abre))} milímetros'}, con {round(mayor)} N como mucho")
    return historia, fuerzas

if listo:
    montar_compuerta()
    vistas = []
    print("La que ya sabe:")
    aprender_con_la_mano(copia(UNICA), np.random.default_rng(3), LIBRETA, vistas=vistas)
    print("La que empieza de cero:")
    aprender_con_la_mano(red_nueva(104), np.random.default_rng(4))
    print("Este es el PRIMER intento de su vida con una compuerta, de la que ya sabe:")
    mediapy.show_video(vistas, fps=12, width=420)''', [
    '''    return historia[-3:] == [True, True, True]'''],
    "`historia[-3:] == [True, True, True]`.",
    """La que sabe la abre **a la primera**, y las tres primeras seguidas. La de cero, en ocho intentos, ninguna.

Pero lo gordo no son los intentos. Mira las fuerzas: 2691 newtons. Eso es apoyar encima un peso de más de 270 kilos. En una máquina de verdad habría un tirador arrancado, o una muñeca rota. (Un brazo de verdad se habría parado solo mucho antes, con la alarma puesta.)

¿Por qué imaginando le bastan unos cuatro intentos, y aquí no aprende? Lo que creemos: aquí un tirón malo acaba en golpe, y el golpe corta el intento. De un intento cortado se aprende poco. Quien no sabe nada, además, practica peor.

Para no fiarnos de una sola vez, lo repetimos con más semillas y hasta 20 intentos. Sabiendo y repasando, lo consiguieron **las 12**, en 3 a 6 intentos, y el peor golpe fue de 32 newtons. De cero, **1 de 10**, y tardó 12. Seis de esas diez manos dieron algún golpe de más de 400 newtons.

Esto es lo que se gana de verdad al salir de lo que ya sabes: no solo aprender antes. **No romper nada mientras aprendes.**""",
    titulo="Tres seguidas"), md('''
| Pregunta | Respuesta, con lo que has visto hoy |
|---|---|
| ¿Qué percibe y qué se le escapa? | La fuerza y hacia dónde se mueve. No ve los brazos de la compuerta, ni sabe que va a subir |
| ¿Qué cree sobre su cuerpo y su entorno? | Que esto es un cajón. Es mentira, pero una mentira útil |
| ¿Cómo decide? | Como en P9.4: una flecha en cada paso. Y se fía más de lo que nota que de lo que cree |
| ¿Qué ha cambiado al aprender? | La compuerta se ha despegado del cajón y tiene su propio sitio |
| ¿Qué ayuda necesita ahora? | Que alguien le diga a qué se parece, o que le deje probar las cuatro fichas |

## 8. Dónde está el aprendizaje

En dos sitios: en los números que ya traía, y en la libreta. Con los dos, un intento. Con uno solo, tres o cuatro. Lo que hemos puesto nosotros es la pregunta «¿a qué se parece?» y el repaso.

**Con una persona.** Es el coche de alquiler del principio. Y también el intermitente: lo que sabes te hace conducir a los cinco minutos, y lo que sabes te hace poner el limpiaparabrisas cuando querías girar.

**Dónde falla la comparación.** Tú mismo te das cuenta de a qué se parece algo, con solo mirarlo. Ella necesita probar las cuatro fichas, o que se lo digan. Y a ti no se te olvida tu coche por conducir otro una tarde.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Salir de lo que ya sabe | En 10.7, donde sale de lo que ha copiado de ti; y en 10.8, con redes que han entrenado otros |
| Practicar sin romper nada | En la etapa 15, con la mano de verdad |
| Examinar antes de practicar | Siempre que alguien te venda una red «ya entrenada» |
'''), md('''
## 9. Hito 9.5

**Aprende un mecanismo nuevo con la mitad de intentos que empezando de cero.** Cuatro pruebas:

1. En la imaginación, con veinticuatro semillas nuevas: la mitad de los intentos de «de cero» sigue siendo **más** que los de la que sabe y repasa. Y no de casualidad: con el intervalo de P5.8.
2. Con la mano: practica hasta tres seguidas, sin un solo golpe de más de 50 newtons. Y después abre diez compuertas nuevas: hacen falta 8 de 10, sin pasar de 30.
3. Tus compuertas imaginadas se mueven como la del simulador, con 1 milímetro de margen. Si imagina otra cosa, practicar imaginando no sirve.
4. Sigue sabiendo abrir los cuatro mecanismos de antes: 90 de cada 100, o más, en todos.
'''), *turno('''
`de_cero` y `sabiendo` son listas (de NumPy) de intentos. `intervalo(una, otra)` da los dos extremos de lo que gana `una` a `otra`. Queremos que la **mitad** de `de_cero` gane a `sabiendo` hasta en el extremo de abajo, que es el `[0]`:
`intervalo(de_cero / 2, sabiendo)[0] > 0`.
''', '''def con_la_mitad(de_cero, sabiendo):
    return ...

prueba = [(np.array([10, 9, 11, 10.0]), np.array([2, 3, 2, 3.0])), (np.array([10, 9, 11, 10.0]), np.array([6, 7, 6, 7.0]))]
comprueba([bool(respuesta_de(con_la_mitad, *cada)) for cada in prueba] if respuesta_de(con_la_mitad, *prueba[0]) is not ... else Ellipsis, [True, False])
listo_hito = listo and respuesta_de(con_la_mitad, *prueba[0]) is not ...''', [
    '''    return intervalo(de_cero / 2, sabiendo)[0] > 0'''],
    "`intervalo(de_cero / 2, sabiendo)[0] > 0`.",
    "En la segunda prueba, la que sabe tarda 6 o 7 y la otra 10: es mejor, pero **no** el doble. Decir «aprende antes» es fácil. Decir «con la mitad» es una promesa con un número, y se puede comprobar.",
    titulo="La mitad, y sin suerte"), code('''def como_la_maquina():
    """¿Se mueven tus compuertas imaginadas como la del simulador? Devuelve cuántos milímetros se apartan, en el peor sitio."""
    peor = 0
    for empieza in [0, 20, 40]:
        poner_compuerta(700, -100, 0, 0, 300, empieza)
        cerrada = datos.geom("tirador").xpos.copy()
        for gira in [0.2, 0.5]:
            for nombre, cuanto in [("brazo 0", gira), ("brazo 1", gira), ("compuerta", -gira)]:
                datos.joint(nombre).qpos[0] = cuanto
            mujoco.mj_forward(modelo, datos)
            se_mueve = 1000 * (datos.geom("tirador").xpos - cerrada)
            peor = max(peor, distancia_a(arco(300, np.radians(empieza), np.radians(empieza) + gira), [-se_mueve[0], se_mueve[2]]))
    return peor

def distancia_a(una, otra):
    return np.linalg.norm(np.array(una) - np.array(otra))

fallos = 0
if not listo_hito:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 9")
    fallos = 1
else:
    sueltas = [not tres_seguidas([True, False, True]), not con_la_mitad(np.full(9, 2.0), np.full(9, 5.0)), not any(numeros.requires_grad for numeros in preparar([0])[0].parameters())]
    if not all(sueltas):
        print("Alguna de tus funciones no hace lo que dice. Repasa las que tengan una ✘: tres_seguidas, con_la_mitad o congelar")
        fallos += 1
    de_cero = np.array([intentos_hasta(poco_a_poco(red_nueva(9500 + semilla), COMO, semilla), META) for semilla in range(950, 974)], float)
    sabiendo = np.array([intentos_hasta(poco_a_poco(preparar(), COMO, semilla, LIBRETA), META) for semilla in range(950, 974)], float)
    print(f"Imaginando: de cero, {con_coma(de_cero.mean())} intentos. Sabiendo, {con_coma(sabiendo.mean())}. ¿Con la mitad? {'Sí' if con_la_mitad(de_cero, sabiendo) else 'No'}")
    fallos += not con_la_mitad(de_cero, sabiendo)
    montar_compuerta()
    aparta = como_la_maquina()
    print(f"Lo que imaginas y la máquina se apartan {con_coma(aparta, 2)} milímetros (se admite 1)")
    fallos += aparta > 1
    red, azar = preparar(), np.random.default_rng(9500)
    print("Practica con la mano:")
    historia, fuerzas = aprender_con_la_mano(red, azar, LIBRETA, como_mucho=10)
    fallos += not tres_seguidas(historia) or max(fuerzas) > 50
    examen = [con_la_mano(red, una_compuerta(azar), azar)[2:] for vez in range(10)]
    salen = sum(abre >= ENTERA and mayor < 30 for abre, mayor in examen)
    print(f"Compuertas nuevas: abre {salen} de 10 (hacen falta 8). Fuerza más grande, {round(max(mayor for _, mayor in examen))} N")
    fallos += salen < 8
    lo_viejo = [nota(red, cual, cuantos=1000, semilla=9500) for cual in range(4)]
    print("Lo que ya sabía, de cada 100:", *[f"{nombre} {valor}" for nombre, valor in zip(NOMBRES, lo_viejo)], sep="   ")
    fallos += min(lo_viejo) < 90

if fallos == 0:
    print("HITO 9.5 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `nueva.load_state_dict(red.state_dict())` | Copia todos los números de una red en otra |
| `[numeros for numeros in red.parameters() if numeros.requires_grad]` | Al que estudia solo se le dan los números que no están congelados |
| `red[4]` | La última capa. `red[0]` y `red[2]` son las de dentro; las otras son las curvas `Tanh` |
| `mundo=Compuertas` | La misma práctica, pero con compuertas en vez de los cuatro mecanismos de siempre |

## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `la_de_antes()` | Repite P9.4: devuelve la red de los cuatro mecanismos y su libreta de 4000 lecciones |
| `practicar(red, cuales, azar, …)` | Intentos imaginados. Devuelve situaciones, lecciones y cuáles han salido |
| `estudiar(red, motor, nuevas, azar, viejas)` | Con `viejas`, mitad y mitad |
| `Compuertas` | Compuertas imaginadas: cada una con su arco, su roce y su dureza |
| `montar_compuerta()`, `agarrar_compuerta(cual, azar)` | Lo mismo, en el simulador y con la mano |

**El tirador lleva dos topes naranjas**, como una bobina. No son un adorno. Sin ellos, al subir, la mano resbalaba por la barra y se salía. Y lo peor: la red tomaba el resbalón por una lección, «hacia arriba se mueve», y resbalaba más. Una máquina bien diseñada le ahorra a un robot muchos problemas.

**Y ninguna compuerta sube del todo hasta la vertical.** Las que la pasaban daban la vuelta al final, y había que empujarlas hacia la máquina. La mano no lo consiguió, y las hemos dejado fuera.

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Le parece una manilla o una tapa | Repasa `a_que_se_parece`: queremos el puesto del **mayor** |
| Todas tardan 0 intentos | Repasa `intentos_hasta`: es `>=`, y dentro de `np.argmax` |
| Congelada o sin congelar, sale lo mismo | Repasa `congelar`: `False`, con mayúscula |
| La mano no para nunca de practicar | Repasa `tres_seguidas`: los tres últimos son `[-3:]`, con el signo menos |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Transferencia | Usar en algo nuevo lo aprendido en otra cosa. *Transfer learning* |
| Congelar | No dejar que unos números cambien al estudiar |
| Retocar | Seguir entrenando una red que ya sabía. *Fine-tuning* |

**Sigue en C9.5**, el cuaderno de ciencia: por qué salir desde más cerca ahorra intentos, y cuándo sale mal.
''')]
