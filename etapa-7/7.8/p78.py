"""El cuaderno P7.8: palpar para saber. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun7 import COGER, COGIDAS, MESAS, MUNECA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- Cuatro formas y dos pesos: ocho piezas. Cada una son seis rodajas de 25 mm de alto, de abajo arriba ---
FORMAS = {"tubo": (50, 50, 50, 50, 50, 50), "botella": (65, 65, 65, 65, 35, 35), "copa": (35, 35, 50, 50, 65, 65), "pesa": (65, 65, 35, 35, 65, 65)}
PIEZAS = [f"{forma} de {gramos} g" for gramos in (100, 300) for forma in FORMAS]

def con_vasos(plano, formas):
    for n, anchos in enumerate(formas):
        cosa = plano.worldbody.add_body(name=f"vaso {n}", pos=[0.6, 0.2 * n, 0.075])
        cosa.add_freejoint(name=f"vaso {n}")
        for k, ancho in enumerate(anchos):
            cosa.add_geom(name=f"vaso {n}" if k == 0 else f"rodaja {n} {k}", type=mujoco.mjtGeom.mjGEOM_CYLINDER, size=[ancho / 2000, 0.0125, 0], pos=[0, 0, (k - 2.5) * 0.025], mass=0.025,
                          rgba=[0.05, 0.15, 1, 1], priority=1, condim=4, friction=[0.8, 0.005, 0.0001], solref=[0.01, 1], solimp=[0.9, 0.95, 0.001, 0.5, 2])

montar_mesa(list(FORMAS.values()))
FLOJO, FUERTE = postura_para(50), postura_para(35)
PALPADAS = ["anular, abajo", "anular", "corazón, abajo", "corazón", "índice, abajo", "índice", "levantar"]
DONDE_PALPA = [(2, 60), (2, 85), (1, 60), (1, 85), (0, 60), (0, 85)]           # qué dedo, y a qué altura se pone la mano
ALTURAS = [15, 40, 60, 85, 105, 130]                                            # así que cada una toca a estos milímetros de la mesa

def poner_en_la_mesa(piezas, alto, semilla):
    """Una mesa por pieza. La mano no sabe exactamente dónde está: falla hasta 4 milímetros."""
    piezas, azar = np.asarray(piezas), np.random.default_rng(semilla)
    sitios = np.full((len(piezas), 4, 2), 2000.0) + 200 * np.arange(4)[None, :, None]
    sitios[np.arange(len(piezas)), piezas % 4] = azar.uniform(-4, 4, (len(piezas), 2))
    mesas = Mesas(sitios, casa=(-120, 0, alto, 0, 0, 0), pesos=np.array([100.0, 300.0])[piezas // 4])
    mesas.fisica[:, [3 + sitio for sitio in DONDE_VASO]] = 0.075
    return mesas

def palpar(accion, piezas, semilla):
    """Hace esa palpada en cada pieza, y devuelve un número por pieza: los grados que se ha doblado el dedo hasta parar, o los newtons que ha tirado al levantar."""
    azar = np.random.default_rng(semilla + 50000)
    if accion == 6:
        mesas, cerca = poner_en_la_mesa(piezas, 85, semilla), 25 - 33 - FUERTE[16]
        mesas.mover([cerca, 0, 85, 0, 0, 0], segundos=0.5, camino=suave)
        mesas.mover(dedos=np.clip(FUERTE[:16], *LIMITES.T), segundos=0.5)
        mesas.mover([cerca, 0, 105, 0, 0, 0], segundos=0.4, camino=suave)
        mesas.mover(segundos=0.3)
        return 4000 * (mesas.muneca[:, 2] / 1000 - mesas.fisica[:, 3]) + azar.normal(0, 0.3, len(piezas)), mesas
    dedo, alto = DONDE_PALPA[accion]
    mesas, dedos = poner_en_la_mesa(piezas, alto, semilla), ABIERTA.copy()
    dedos[4 * dedo:4 * dedo + 4] = FLOJO[4 * dedo:4 * dedo + 4]
    mesas.mover([-14, 0, alto, 0, 0, 0], segundos=0.5, camino=suave)
    mesas.mover(dedos=dedos, segundos=0.5)
    mesas.mover(segundos=0.15)
    return np.degrees(mesas.fisica[:, 7:23])[:, [4 * dedo, 4 * dedo + 2, 4 * dedo + 3]].mean(axis=1) + azar.normal(0, 0.5, len(piezas)), mesas

def silueta(imagen):
    """Lo ancha que se ve la pieza, en píxeles, a seis alturas de la mancha azul, de abajo arriba."""
    rojo, verde, azul = (imagen[:, :, n].astype(int) for n in range(3))
    filas, columnas = np.nonzero((azul > 60) & (rojo * 2 < azul) & (verde * 2 < azul))
    if len(filas) < 60:
        return np.zeros(6)
    tramos = np.clip(((filas.max() - filas) * 6 // (np.ptp(filas) + 1)), 0, 5)
    return np.array([np.ptp(columnas[tramos == t]) + 1 if (tramos == t).any() else 0 for t in range(6)], float)

print("Taller listo.")
'''

P = [md(r'''
# P7.8 · Palpar para saber

**Etapa 7, coge y deja. Cuaderno de práctica.** Va después de C7.7. Cierra la etapa.

## Qué vas a hacer hoy

Mete la mano en un bolso, a oscuras, y busca las llaves. No tocas al azar. Rozas algo, piensas «esto puede ser el móvil o la cartera», y buscas **justo** el sitio que te saca de dudas: el borde, los botones.

Eso es lo que va a aprender hoy la mano. Hay ocho piezas. A oscuras, tiene que adivinar cuál le ha tocado, **palpando lo menos posible**. Cada palpada le cuesta tiempo.

1. Practicará, y sabrá qué se siente en cada sitio de cada pieza.
2. Llevará la cuenta de lo que cree, y cambiará de opinión con cada roce.
3. Medirá su propia **duda**.
4. Y elegirá la palpada que más duda le quite.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué forma tienen los errores de un sensor, si los dibujas?", "De campana: muchos cerca del centro y pocos lejos (C2.5)."),
    ("En P7.6, ¿cómo decía la red «no lo sé»?", "Con una flecha corta."),
    ("¿Cómo elegía dónde practicar la mano curiosa?", "Donde menos sabía lo que iba a pasar (P5.9)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + MUNECA + MESAS + COGER + COGIDAS + EXTRA, True), md('''
## 2. Ocho piezas y siete palpadas

Cuatro formas: tubo, botella, copa y pesa. Y cada una, en ligera (100 gramos) y en pesada (300).

La mano puede hacer siete cosas. Seis son **cerrar un solo dedo** a una altura, y ver cuánto se dobla hasta que topa: en lo ancho para pronto, y en lo estrecho se dobla más. La séptima es **levantar** un poco y sentir cuánto tira.
'''), code('''fig, cuadros = plt.subplots(1, 4, figsize=(11, 3.4), sharey=True)
for cuadro, (nombre, anchos) in zip(cuadros, FORMAS.items()):
    cuadro.barh(25 * np.arange(6) + 12.5, anchos, height=25, left=-np.array(anchos) / 2, color=AZUL, alpha=0.7)
    for palpada, alto in zip(PALPADAS, ALTURAS):
        cuadro.annotate("", xy=(anchos[int(alto // 25)] / 2, alto), xytext=(58, alto), arrowprops={"arrowstyle": "->", "color": ROJO})
    cuadro.set_title(nombre, fontsize=10)
    cuadro.set_xlim(-60, 60)
cuadros[0].set_ylabel("mm desde la mesa")
plt.show()
_, mesas = palpar(3, [0, 1, 2, 3], 0)
mediapy.show_images([de_cerca(mesas, n, n, vueltas=200) for n in range(4)], width=230)
print("Las flechas rojas son los seis sitios donde puede tocar. Abajo, el dedo corazón, cerrado sobre cada forma")'''), md('''
## 3. Practicar con la luz encendida

Primero, la mano practica sabiendo qué pieza tiene delante. Doce palpadas de cada tipo en cada pieza. Apunta lo que siente de media, y cuánto le tiembla la medida de una vez a otra.
'''), code('''empieza = time.time()
practica = np.array([palpar(accion, np.repeat(range(8), 12), accion)[0].reshape(8, 12) for accion in range(7)])
MEDIAS, TEMBLOR = practica.mean(axis=2), np.maximum(practica.std(axis=2, ddof=1), 0.4)          # siete palpadas x ocho piezas
print(f"672 palpadas, en {round(time.time() - empieza)} segundos. Lo que siente en las cuatro ligeras, y en la primera pesada:")
print(f"{'':<16}" + "".join(f"{nombre:>17}" for nombre in PIEZAS[:5]))
for palpada, medias, temblor in zip(PALPADAS, MEDIAS, TEMBLOR):
    print(f"{palpada:<16}" + "".join(f"{con_coma(m) + ' ± ' + con_coma(t):>17}" for m, t in zip(medias[:5], temblor[:5])))'''), md('''
Mira la última fila, «levantar». Las cuatro ligeras tiran de 1 newton, y la pesada, de 3. Del peso lo dice todo. De la forma, **nada**.

Mira ahora «índice», arriba del todo. La copa y la pesa dan 56, porque ahí las dos son anchas. No las distingue. Pero el tubo y la botella dan casi lo mismo, 64, y uno mide 50 y la otra 35. ¿Por qué? Porque el dedo ya se ha doblado todo lo que iba a doblarse. Es un sitio donde esa mano **no sabe** distinguir. No se lo hemos dicho nosotros. Lo ha apuntado ella.
'''), md(r'''
## 4. Cambiar de opinión

Al empezar no sabe nada: las ocho piezas son igual de posibles, 1/8 cada una. Palpa, y siente 56 grados. ¿Qué pieza es? Las que suelen dar 56 suben, y las que suelen dar 67 bajan.

¿Cuánto? Lo dice la campana de cada pieza: lo alta que es justo en el 56.

$$\text{parecido} = \frac{1}{\text{temblor}} \; e^{-\frac{1}{2}\left(\frac{\text{siente} - \text{media}}{\text{temblor}}\right)^2}$$

Esa línea te la damos hecha. Lo tuyo es lo que viene después.
'''), *turno('''
Lo que creías, multiplicado por lo que se parece: `antes * parecido`. Eso ya no suma 1, así que divide entre su suma. En una línea: `antes * parecido / np.sum(antes * parecido)`.
''', '''def cambiar_de_opinion(antes, parecido):
    return ...

prueba = np.array([0.5, 0.5, 0.0]), np.array([0.3, 0.1, 0.9])
comprueba(numeros(respuesta_de(cambiar_de_opinion, *prueba)) if hecho(cambiar_de_opinion, *prueba) else Ellipsis, [0.75, 0.25, 0.0])
listo_1 = hecho(cambiar_de_opinion, *prueba)

def cuanto_se_parece(accion, siente):
    """Lo alta que es la campana de cada pieza en lo que ha sentido. Nunca es cero del todo: siempre puede pasar algo raro."""
    lejos = (siente - MEDIAS[accion]) / TEMBLOR[accion]
    return np.exp(-lejos**2 / 2) / TEMBLOR[accion] + 0.0001

def dibuja_creencia(cuadro, cree, titulo):
    cuadro.bar(range(8), cree, color=[AZUL] * 4 + [ROJO] * 4)
    cuadro.set_xticks(range(8), [p.replace(" de ", "\\n") for p in PIEZAS], fontsize=6)
    cuadro.set_ylim(0, 1)
    cuadro.set_title(titulo, fontsize=9)

if listo_1:
    secreta, cree = 3, np.full(8, 1 / 8)                     # le toca la pesa ligera, y ella no lo sabe
    fig, cuadros = plt.subplots(1, 4, figsize=(13, 2.8), sharey=True)
    dibuja_creencia(cuadros[0], cree, "al empezar")
    for cuadro, accion in zip(cuadros[1:], [5, 3, 6]):
        siente = palpar(accion, [secreta], 780 + accion)[0][0]
        cree = cambiar_de_opinion(cree, cuanto_se_parece(accion, siente))
        dibuja_creencia(cuadro, cree, f"{PALPADAS[accion]}: siente {con_coma(siente)}")
    plt.show()
    print("Al final cree que es:", PIEZAS[int(cree.argmax())])''', [
    '''    return antes * parecido / np.sum(antes * parecido)'''],
    "`antes * parecido / np.sum(antes * parecido)`.",
    "Mira las barras. Toca arriba, es ancho, y se cae la mitad: ya solo puede ser copa o pesa. Toca en medio, es estrecho, y adiós copas. Le queda una sola duda: ¿ligera o pesada? La levanta, y resuelto. Fíjate en que no **borra** nada: baja y sube. Si se equivocara en una palpada, la siguiente lo podría arreglar.",
    titulo="La regla de Bayes"), md(r'''
## 5. Medir la duda

¿Cuánto duda? Si estás entre dos cosas, te falta **una** pregunta de sí o no. Entre cuatro, dos. Entre ocho, tres. Cuando no todas son igual de probables, se usa esta cuenta, que da justo eso y también los casos de en medio:

$$\text{duda} = -\sum p \cdot \log_2(p)$$

El logaritmo en base 2 es «cuántas veces hay que partir por la mitad». Lo verás despacio en C7.8.
'''), *turno('''
En Python: `-np.sum(p * np.log2(p), axis=-1)`. (El `axis=-1` suma a lo largo de las piezas, aunque haya muchas manos a la vez.)
''', '''def cuanta_duda(p):
    p = np.maximum(p, 1e-12)                                 # el logaritmo de cero no existe
    return ...

prueba = np.array([0.25, 0.25, 0.25, 0.25])
comprueba(limpio(respuesta_de(cuanta_duda, prueba)), 2.0)
listo_2 = listo_1 and hecho(cuanta_duda, prueba)
if listo_2:
    for nombre, p in [("ni idea, ocho iguales", np.full(8, 1 / 8)), ("entre dos", np.array([0.5, 0.5, 0, 0, 0, 0, 0, 0])), ("casi segura", np.array([0.95, 0.05, 0, 0, 0, 0, 0, 0])), ("segura", np.eye(8)[0])]:
        print(f"{nombre:<24} duda {con_coma(abs(cuanta_duda(p)), 2)} preguntas")''', [
    '''    return -np.sum(p * np.log2(p), axis=-1)'''],
    "`-np.sum(p * np.log2(p), axis=-1)`.",
    "Es una medida de lo que **no** sabes, con su unidad: preguntas de sí o no. Se llama entropía, y la unidad, bit. El mismo bit de los ordenadores.",
    titulo="Preguntas de sí o no"), md('''
**Buen sitio para parar.**
'''), md('''
## 6. Imaginar antes de tocar

Ahora, lo bueno. Antes de palpar, la mano **imagina**. Para cada palpada se pregunta: «si fuera el tubo, sentiría esto, y me quedaría con tanta duda. Si fuera la botella, sentiría esto otro…». Así sabe, sin moverse, cuánta duda le quedaría de media. Y elige la palpada que menos deje.
'''), *turno('''
`cree` es lo probable que es cada pieza, y `duda_despues`, la duda que le quedaría si fuera esa. La media, dando más peso a lo más probable: `np.sum(cree * duda_despues, axis=-1)`.
''', '''def duda_que_espera(cree, duda_despues):
    return ...

prueba = np.array([0.75, 0.25]), np.array([0.0, 2.0])
comprueba(limpio(respuesta_de(duda_que_espera, *prueba)), 0.5)
listo_3 = listo_2 and hecho(duda_que_espera, *prueba)

def imaginar(cree):
    """Para cada palpada, la duda que espera que le quede. `cree`: una fila por mano."""
    temblores, peso = np.array([-1.5, -0.75, 0, 0.75, 1.5]), np.array([0.12, 0.23, 0.30, 0.23, 0.12])
    esperan = np.zeros((len(cree), 7))
    for accion in range(7):
        duda_despues = np.zeros((len(cree), 8))
        for pieza in range(8):                               # si fuera esta pieza…
            for t, p in zip(temblores, peso):                # …y la medida temblara esto
                siente = MEDIAS[accion, pieza] + t * TEMBLOR[accion, pieza]
                duda_despues[:, pieza] += p * cuanta_duda(np.array([cambiar_de_opinion(c, cuanto_se_parece(accion, siente)) for c in cree]))
        esperan[:, accion] = duda_que_espera(cree, duda_despues)
    return esperan

if listo_3:
    esperan = imaginar(np.full((1, 8), 1 / 8))[0]
    print("Sin haber tocado nada, duda 3 preguntas. Imagina que le quedarían:")
    for accion in np.argsort(esperan):
        print(f"   con «{PALPADAS[accion]}»: {con_coma(esperan[accion], 2)}")''', [
    '''    return np.sum(cree * duda_despues, axis=-1)'''],
    "`np.sum(cree * duda_despues, axis=-1)`.",
    "Sin moverse, ya sabe por dónde le conviene empezar: con el anular, a 40 mm de la mesa, porque a esa altura las formas tienen tres anchos distintos. «Índice, abajo» es la peor idea: a esa altura casi todas miden igual, y tocar ahí es perder el tiempo. ¿Y levantar? Ahora mismo quita solo una pregunta de tres. Espera, que le llegará su momento.",
    titulo="La duda que quedaría"), *turno('''
Y la elección, en una línea. De cada fila de `esperan`, el **número** de la palpada que menos duda deja: `esperan.argmin(axis=1)`.
''', '''def elegir(esperan):
    return ...

prueba = np.array([[2.0, 1.0, 3.0], [0.5, 1.0, 3.0]])
comprueba([int(n) for n in elegir(prueba)] if hecho(elegir, prueba) and np.ndim(respuesta_de(elegir, prueba)) == 1 else Ellipsis, [1, 0])
listo = listo_3 and hecho(elegir, prueba)

def adivinar(piezas, semilla, eligiendo=True, segura=0.95, cree=None, tope=12):
    """Palpa hasta estar segura (o hasta 12 veces). Devuelve lo que cree al final, cuántas palpadas ha dado y cuáles."""
    piezas, azar = np.asarray(piezas), np.random.default_rng(semilla)
    cree = np.full((len(piezas), 8), 1 / 8) if cree is None else cree.copy()
    cuantas, cuales = np.zeros(len(piezas), int), [[] for _ in piezas]
    for vez in range(tope):
        dudan = np.flatnonzero(cree.max(axis=1) < segura)
        if len(dudan) == 0:
            break
        acciones = elegir(imaginar(cree[dudan])) if eligiendo else azar.integers(0, 7, len(dudan))
        for accion in np.unique(acciones):
            estas = dudan[acciones == accion]
            for mano, siente in zip(estas, palpar(accion, piezas[estas], semilla + 100 * vez + accion)[0]):
                cree[mano] = cambiar_de_opinion(cree[mano], cuanto_se_parece(accion, siente))
                cuantas[mano] += 1
                cuales[mano].append(int(accion))
    return cree, cuantas, cuales

if listo:
    piezas = np.random.default_rng(78).integers(0, 8, 96)
    fig = plt.figure(figsize=(7, 3))
    for nombre, eligiendo, color in [("al azar", False, ROJO), ("eligiendo", True, VERDE)]:
        cree, cuantas, cuales = adivinar(piezas, 5000, eligiendo)
        print(f"{nombre:<10} acierta {round(100 * np.mean(cree.argmax(axis=1) == piezas))} de cada 100, con {con_coma(cuantas.mean())} palpadas de media. La que más, {cuantas.max()}")
        plt.bar(np.arange(13) + (0.2 if eligiendo else -0.2), np.bincount(cuantas, minlength=13), width=0.4, color=color, label=nombre)
    plt.xlabel("palpadas hasta estar segura")
    plt.ylabel("piezas")
    plt.legend()
    plt.show()''', [
    '''    return esperan.argmin(axis=1)'''],
    "`esperan.argmin(axis=1)`.",
    "Con **la mitad** de palpadas, y encima acierta más. Al azar, unas cuantas piezas se le atragantan: repite sitios que no le dicen nada, y llega a doce palpadas sin aclararse. Eligiendo, nunca pasa de tres. Y no se ha vuelto más fina de tacto: los dedos son los mismos. Solo sabe **qué preguntar**.",
    titulo="La que menos duda deja"), md('''
## 7. Lo que ve la mano: se enciende la luz

Hasta ahora ha ido a oscuras. ¿Y si le dejamos **una foto** antes de empezar? La mano apunta lo ancha que ve la pieza a seis alturas. También lo practica antes, con piezas conocidas, igual que hizo con los dedos.
'''), code('''if listo:
    def mirar_pieza(piezas, semilla):
        mesas = poner_en_la_mesa(piezas, 85, semilla)
        return [mesas.mirar(n, "ojo") for n in range(len(piezas))]
    vistas = np.array([silueta(foto) for foto in mirar_pieza(np.repeat(range(8), 12), 7)]).reshape(8, 12, 6)
    ve_media, ve_tiembla = vistas.mean(axis=1), np.maximum(vistas.std(axis=1, ddof=1), 1.0)
    fotos = mirar_pieza(piezas, 8000)
    tras_la_foto = []
    for foto in fotos:
        lejos = (silueta(foto) - ve_media) / ve_tiembla
        tras_la_foto.append(cambiar_de_opinion(np.full(8, 1 / 8), np.prod(np.exp(-lejos**2 / 2) / ve_tiembla + 0.0001, axis=1)))
    tras_la_foto = np.array(tras_la_foto)
    mediapy.show_images([fotos[int(np.flatnonzero(piezas % 4 == n)[0])] for n in range(4)], width=230)
    print(f"Solo con la foto: la duda baja de 3 a {con_coma(np.median(cuanta_duda(tras_la_foto)), 2)} preguntas. Acierta la forma {round(100 * np.mean(tras_la_foto.argmax(axis=1) % 4 == piezas % 4))} de cada 100, y la pieza entera, {round(100 * np.mean(tras_la_foto.argmax(axis=1) == piezas))}")
    cree, cuantas, cuales = adivinar(piezas, 6000, cree=tras_la_foto)
    print(f"Con la foto y después palpando: acierta {round(100 * np.mean(cree.argmax(axis=1) == piezas))} de cada 100, con {con_coma(cuantas.mean())} palpadas")
    primeras = [c[0] for c in cuales if c]
    print("Y lo primero que elige hacer es:", ", ".join(f"«{PALPADAS[a]}», {round(100 * np.mean(np.array(primeras) == a))} de cada 100" for a in np.unique(primeras)))'''), md('''
Con una sola foto acierta la forma **siempre**, y la pieza entera, la mitad de las veces. Es lo normal: el peso no se ve. Es cara o cruz.

Y ahora lo mejor. ¿Qué hace después de mirar? **Levantarla. Siempre.** A oscuras, levantar era de las peores ideas para empezar. Con la foto, es la única que falta. Nadie ha escrito «si ya la has visto, levántala». Ha salido de tus cuatro líneas: elige lo que más duda le quita, y la vista ya le ha quitado la otra.

Con una mirada y una palpada, resuelto. El ojo y la piel no compiten. Se reparten las preguntas.
'''), md('''
## 8. La mente del robot

Lo que tiene dentro es una tabla: qué se siente en cada sitio de cada pieza. Lo demás sale de tus cuatro cuentas. Vamos a sacarle el plan entero: qué palpa primero y, según lo que sienta, qué palpa después.
'''), code('''if listo:
    primera = int(elegir(imaginar(np.full((1, 8), 1 / 8)))[0])
    print(f"Siempre empieza por: «{PALPADAS[primera]}»")
    sigue = lambda cree: "ya está segura" if cree.max() > 0.95 else f"sigue por «{PALPADAS[int(elegir(imaginar(cree[None]))[0])]}»"
    for siente in np.arange(np.floor(MEDIAS[primera].min()), np.ceil(MEDIAS[primera].max()) + 1, 2):
        cree = cambiar_de_opinion(np.full(8, 1 / 8), cuanto_se_parece(primera, siente))
        posibles = [PIEZAS[n] for n in np.argsort(-cree) if cree[n] > 0.1]
        print(f"   si siente {round(siente)}, duda {con_coma(cuanta_duda(cree))}: puede ser {', '.join(posibles)}. Y {sigue(cree)}")'''), md('''
Es un árbol, como el juego de «¿quién es quién?». Empieza donde más parte. Si siente 53, sabe que es ancha por abajo: botella o pesa. Y sigue por arriba, que es donde esas dos se distinguen. Si siente 59, solo puede ser un tubo, y lo levanta para saber cuál.

Y mira lo de 67: ya está segura, y hasta del peso. La copa ligera, tan estrecha de abajo, se deja empujar un poco más que la pesada. Eso no lo habíamos pensado nosotros. Lo ha encontrado ella practicando, y lo usa.
'''), md('''
## 9. Dónde está el aprendizaje

En una tabla de siete por ocho, con medias y temblores. Eso lo ha aprendido tocando. El plan, no: el plan **sale solo** de la tabla y de querer dudar menos. Cámbiale las piezas, déjale practicar un minuto, y tendrá otro plan sin que toques una línea.

**Con una persona.** Lederman y Klatzky vendaron los ojos a unas cuantas personas y les dieron objetos (1987). Vieron que las manos hacían siempre los mismos gestos, y cada uno para una pregunta. Para saber si es rugoso, frotan. Si pesa, lo sostienen en la palma. Para la forma, recorren el borde. Nadie se lo había pedido.

**Dónde falla la comparación.** Tú reconoces miles de cosas, y sabes decir «esto no lo he tocado nunca». Nuestra mano solo conoce ocho. Si le das una novena, elegirá la que más se parezca, y tan segura.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Cambiar de opinión con cada dato | En la etapa 12, cuando dos manos compartan lo que saben |
| Elegir lo que más duda quita | Al buscar averías, y en cualquier inspección |
| Saber cuándo parar | En 8.5: cada segundo de una máquina cuesta dinero |
'''), md('''
## 10. Hito 7.8

**Con menos toques que al azar.** 120 piezas nuevas, a oscuras. Tiene que acertar **95 de cada 100**, y con **dos tercios** de las palpadas que necesita la que palpa al azar, o menos.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 4 a 6")
    fallos = 1
else:
    nuevas = np.random.default_rng(7800).integers(0, 8, 120)
    cree, palpadas, _ = adivinar(nuevas, 9000)
    cree_azar, palpadas_azar, _ = adivinar(nuevas, 9000, eligiendo=False)
    acierta, parte = round(100 * np.mean(cree.argmax(axis=1) == nuevas)), palpadas.mean() / palpadas_azar.mean()
    print(f"Eligiendo, acierta {acierta} de cada 100 (hacen falta 95)", "" if acierta >= 95 else "  ← mal")
    print(f"Con {con_coma(palpadas.mean())} palpadas. Al azar, {con_coma(palpadas_azar.mean())}. Es el {round(100 * parte)} por ciento (hace falta 67 o menos)", "" if parte <= 0.67 else "  ← mal")
    fallos = (acierta < 95) + (parte > 0.67)

if fallos == 0:
    print("HITO 7.8 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.flatnonzero(cree.max(axis=1) < segura)` | Los números de las manos que todavía dudan |
| `for accion in np.unique(acciones)` | Junta a las manos que van a palpar igual, y las simula a la vez |
| `cree[None]` | Convierte una lista en una tabla de una fila |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `palpar(accion, piezas, semilla)` | Hace esa palpada en cada pieza. Devuelve un número por pieza, y las mesas |
| `poner_en_la_mesa(piezas, alto, semilla)` | Una mesa por pieza, con el sitio un poco cambiado |
| `silueta(imagen)` | Lo ancha que se ve la pieza a seis alturas |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| La duda sale negativa | En `cuanta_duda` falta el menos de delante |
| Las barras no suman 1 | En `cambiar_de_opinion` falta dividir entre la suma |
| Elige siempre la peor | Es `argmin`, no `argmax`: quiere quedarse con la **menor** duda |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Creencia | Lo probable que te parece cada cosa. Suma 1 |
| Regla de Bayes | Cómo cambia lo que crees con un dato nuevo |
| Entropía | La medida de la duda, en preguntas de sí o no |
| Percepción activa | Moverse para saber, y no solo para hacer |

**Sigue en C7.8**, el cuaderno de ciencia: Bayes a mano, y por qué una alarma que acierta casi siempre se equivoca casi siempre.
''')]
