"""El cuaderno P5.9: una mano curiosa, premiada por lo que no sabe predecir. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import A_LA_VEZ, APRENDIZ, CRISTAL, MANOS, PPO, PRACTICA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- La mano sale de lejos, como la que nunca llegaba a tocar el cubo en P5.5; y una red que adivina ---
SALIDA = np.array([-30.0, 0.0])
CASILLA_EFECTO = 6.0                                         # milímetros: dos efectos son distintos si caen en casillas distintas
AZAR = np.random.default_rng(59)

class Adivina:
    """Una red que ve unos números (la situación y la decisión) y adivina qué va a pasar. Se acuerda de todo lo que ha visto."""
    def __init__(self, entran, salen):
        self.red, self.vistas, self.pasadas = capas(entran, salen), [], []
        self.paso = torch.optim.Adam(self.red.parameters(), lr=0.003)

    def espera(self, situaciones):
        with torch.no_grad():
            return self.red(torch.from_numpy(situaciones)).numpy()

    def estudiar(self, situaciones, pasado, repasos=100):
        """Añade esos recuerdos y repasa cien puñados, mezclando viejos y nuevos."""
        self.vistas.append(torch.from_numpy(situaciones))
        self.pasadas.append(torch.from_numpy(pasado))
        vistas, pasadas = torch.cat(self.vistas), torch.cat(self.pasadas)
        for repaso in range(repasos):
            cuales = torch.randint(0, len(vistas), (256,))
            self.paso.zero_grad()
            ((self.red(vistas[cuales]) - pasadas[cuales]) ** 2).mean().backward()
            self.paso.step()

def aciertos(decidir, semilla=999):
    """De 200 intentos nuevos, en cuántos queda el cubo a menos de 1 cm."""
    return int((examen(decidir, 200, semilla) < 10).sum())

print("Taller listo.")
'''

P = [md(r'''
# P5.9 · Una mano curiosa

**Etapa 5, mueve cosas. Cuaderno de práctica.** Va después de C5.8.

## Qué vas a hacer hoy

Deja a un bebé en el suelo con una caja. Nadie le ha pedido nada, y nadie le va a dar un premio. La empuja, la vuelca, la chupa, la tira. A los diez minutos conoce la caja mejor que tú.

Todas nuestras manos, hasta ahora, han hecho lo que les premiábamos. Hoy apagamos los premios. A cambio, le damos otra cosa: **gusto por lo que no se espera**.

1. Una red que intenta adivinar qué va a pasar, y se equivoca.
2. Una mano que va **a donde esa red se equivoca**.
3. Una trampa famosa en la que caen todas las manos curiosas: la tele con nieve.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué le pasó en P5.5 a la mano que salía de lejos?", "Sus primeros roces fueron malos, aprendió a no acercarse, y ya nunca más tocó el cubo."),
    ("¿Qué hace una red que predice?", "Le das la situación y contesta un número. Aprende comparando con lo que pasó de verdad (P3.4 y P3.5)."),
    ("¿Qué hay que hacer antes de decir «esto es mejor que aquello»?", "Repetirlo con varias semillas y mirar el margen (P5.8)."),
]), md('''
## 1. Preparar el taller

La mesa de cristal, con el cubo. Hoy la yema sale de **lejos**, a 3 centímetros del centro.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + CRISTAL + MANOS + PRACTICA + PPO + APRENDIZ + A_LA_VEZ + EXTRA, True), md('''
## 2. La sorpresa

Cierra los ojos y deja caer las llaves. Sabes cómo van a sonar. Si sonaran como una campana, te darías la vuelta. Eso es una **sorpresa**: la distancia entre lo que esperabas y lo que ha pasado.

Para sorprenderse hace falta esperar algo. De eso se encarga una red pequeña, *la que adivina*. Antes de cada movimiento mira dos cosas, dónde está la yema respecto al cubo y hacia dónde se va a mover, y contesta: «el cubo se moverá tantos milímetros hacia delante y tantos de lado». Después el cubo se mueve, y se ve cuánto ha fallado.
'''), *turno('''
`esperaba` y `paso` son dos tablas: una fila por mano, y dos columnas, los milímetros hacia delante y de lado. Devuelve la distancia entre las dos, fila a fila. Es la de siempre, `np.linalg.norm(una - otra, axis=1)`: Pitágoras, con el `axis=1` para que lo haga en cada fila.
''', '''def sorpresa(esperaba, paso):
    return ...

comprueba(numeros(respuesta_de(sorpresa, np.array([[0.0, 0.0], [5.0, 0.0]]), np.array([[3.0, 4.0], [5.0, 0.0]]))) if hecho(sorpresa, np.ones((2, 2)), np.ones((2, 2))) else Ellipsis, [5.0, 0.0])
listo_1 = hecho(sorpresa, np.ones((2, 2)), np.ones((2, 2)))''', [
    '''    return np.linalg.norm(esperaba - paso, axis=1)'''],
    "`np.linalg.norm(esperaba - paso, axis=1)`.",
    "En la primera fila no esperaba nada y el cubo se movió 5 milímetros: sorpresa de 5. En la segunda acertó: ninguna. Da igual que el movimiento fuera grande. Lo que cuenta es que **lo sabía**.",
    titulo="Cuánto me ha sorprendido"), md('''
## 3. Contar lo que descubre

Si no hay premio, ¿cómo sabremos si a la mano le va bien? No por si deja el cubo en la meta, que hoy le da igual. Lo que queremos es que **descubra**: que haga con el cubo muchas cosas distintas.

Cuadriculamos la mesa. El *efecto* de un intento es cuánto se ha desplazado el cubo desde donde estaba, y en qué casilla de 6 milímetros cae. «Un poco adelante», «mucho a la izquierda»… Contaremos cuántas casillas distintas ha conseguido alguna vez. Mover el cubo diez veces igual cuenta como una.
'''), *turno('''
`movido` tiene los milímetros que se ha desplazado cada cubo. Divídelo entre `CASILLA_EFECTO` y redondea: `np.round(...)`.
''', '''def casilla_del_efecto(movido):
    return ...

comprueba([numeros(fila) for fila in casilla_del_efecto(np.array([[13.0, -1.0], [-6.5, 18.0]]))] if hecho(casilla_del_efecto, np.ones((2, 2))) else Ellipsis, [[2.0, 0.0], [-1.0, 3.0]])
listo_2 = listo_1 and hecho(casilla_del_efecto, np.ones((2, 2)))

def apuntar_efectos(album, movido):
    """Añade al álbum las casillas nuevas. Si el cubo se ha movido menos de 3 milímetros, no cuenta."""
    for casilla in casilla_del_efecto(movido[np.linalg.norm(movido, axis=1) > 3]):
        album.add((int(casilla[0]), int(casilla[1])))''', [
    '''    return np.round(movido / CASILLA_EFECTO)'''],
    "`np.round(movido / CASILLA_EFECTO)`.",
    "13 milímetros hacia delante son dos casillas. El álbum es un **conjunto** (`set`): una lista que no admite repetidos. Si le añades algo que ya tiene, no pasa nada.",
    titulo="En qué casilla cae"), md('''
## 4. La mano curiosa

Ya está casi todo hecho. PPO mejora lo que le premies, sin preguntar de dónde sale el premio. Hasta ahora era «los centímetros que se acerca el cubo a la meta». Hoy será **la sorpresa**.
'''), *turno('''
Di qué premio recibe cada mano en este paso. Tienes `esperaba` y `movido` en ese momento: usa tu función del apartado 2.
''', '''def situacion_de(estados, acciones):
    """Lo que ve la que adivina: dónde está la yema respecto al cubo, y la decisión."""
    return np.concatenate([estados[:, :2], np.clip(acciones, -1, 1)], axis=1).astype(np.float32)

def practicar(semilla, tandas=20, modo="curiosa"):
    """640 intentos sin ningún premio de fuera. modo: "curiosa" o "azar". Devuelve el aprendiz, la que adivina y lo que ha pasado."""
    aprendiz, manos = Aprendiz(semilla), Manos(32, semilla)
    adivina, album = Adivina(4, 2), set()
    historia = dict(descubiertos=[0], sorpresas=[], tocan=[], finales=[], donde=[])
    for tanda in range(tandas):
        manos.empezar(range(32))
        al_salir = manos.cubo.copy()
        estados, acciones, premios, situaciones, movidos = [], [], [], [], []
        for paso in range(DECISIONES):
            estado = manos.estado()
            accion = manos.azar.uniform(-1, 1, (32, 2)).astype(np.float32) if modo == "azar" else aprendiz.atreverse(estado, manos.azar)
            situacion, antes = situacion_de(estado, accion), manos.cubo.copy()
            manos.mover(accion)                              # devuelve los centímetros que se acerca a la meta, y no los miramos
            movido = (manos.cubo - antes).astype(np.float32)
            esperaba = adivina.espera(situacion)
            premio = ...
            if premio is ...:
                return Ellipsis
            for lista, cosa in zip([estados, acciones, premios, situaciones, movidos], [estado, accion, premio, situacion, movido]):
                lista.append(cosa)
            apuntar_efectos(album, manos.cubo - al_salir)
        if modo == "curiosa":
            aprendiz.mejorar(estados, acciones, premios)
        adivina.estudiar(np.concatenate(situaciones), np.concatenate(movidos))
        historia["descubiertos"].append(len(album))
        historia["sorpresas"].append(float(np.mean(premios)))
        historia["tocan"].append(float((np.abs(np.array(movidos)).sum(axis=(0, 2)) > 1).mean()))
        historia["finales"].append(manos.cubo - al_salir)
        historia["donde"].append((np.concatenate(situaciones)[:, :2] * 20, np.concatenate(premios)))
    return aprendiz, adivina, historia

listo_3 = listo_2 and practicar(0, 1) is not Ellipsis
comprueba(len(practicar(0, 1)) if listo_3 else Ellipsis, 3)
if listo_3:
    empieza = time.time()
    curiosa, adivina, su_historia = practicar(0)
    _, _, la_del_azar = practicar(0, modo="azar")
    print(f"Dos prácticas de 640 intentos, en {round(time.time() - empieza)} segundos")
    print("Efectos distintos: la curiosa,", su_historia["descubiertos"][-1], "; moviéndose al azar,", la_del_azar["descubiertos"][-1])
    fig, cuadros = plt.subplots(1, 3, figsize=(13, 3.6))
    intentos = 32 * np.arange(21)
    for historia, nombre, color in [(su_historia, "curiosa", VERDE), (la_del_azar, "al azar", GRIS)]:
        cuadros[0].plot(intentos, historia["descubiertos"], "o-", color=color, markersize=4, label=nombre)
        cuadros[1].plot(intentos[1:], 100 * np.array(historia["tocan"]), "o-", color=color, markersize=4, label=nombre)
        finales = np.concatenate(historia["finales"])
        cuadros[2].plot(-finales[:, 1], finales[:, 0], "o", color=color, markersize=3, alpha=0.5, label=nombre)
    for cuadro, titulo, eje_x, eje_y in zip(cuadros, ["efectos distintos", "de cada 100, tocan el cubo", "dónde acaba el cubo (sale del 0)"],
                                            ["intentos", "intentos", "mm de lado"], ["", "", "mm hacia delante"]):
        cuadro.set_title(titulo, fontsize=10)
        cuadro.set_xlabel(eje_x)
        cuadro.set_ylabel(eje_y)
        cuadro.legend(fontsize=8)
    plt.tight_layout()
    plt.show()''', [
    '''            premio = sorpresa(esperaba, movido)'''],
    "`sorpresa(esperaba, movido)`.",
    "Nadie le ha dicho que el cubo es interesante. Al principio casi nunca lo toca, y las primeras veces que lo roza por casualidad la que adivina **falla**, porque no se lo esperaba. Eso le gusta, y vuelve. En unas pocas tandas lo toca en todos los intentos. La del azar lo sigue tocando a veces sí y a veces no: no aprende nada de lo que le pasa.",
    titulo="El premio es la sorpresa"), md('''
Mira el tercer dibujo. Los puntos grises se amontonan alrededor del cero: el azar roza el cubo y poco más. Los verdes llegan a todas partes, y muchos están al fondo, contra el borde del cristal: ha aprendido a **llevárselo lejos**. Nadie le ha dicho que empujar lejos esté bien. Es que lejos pasaban cosas que aún no conocía.

Fíjate también en el principio del primer dibujo. Durante los primeros 150 intentos, la curiosa no va por delante. La curiosidad también hay que aprender a usarla.
'''), md('''
## 5. La sorpresa se gasta

Hay algo muy fino en este premio: **se acaba**. En cuanto la que adivina aprende lo que pasa en un sitio, ese sitio deja de dar sorpresa, y la mano se va a otro. Nadie le pone deberes nuevos. Se los busca.

Vamos a mirar dónde se sorprendía al principio y dónde al final. En el centro, el cubo; cada cuadrado es un sitio donde estaba la yema.
'''), code('''if listo_3:
    fig, cuadros = plt.subplots(1, 3, figsize=(12, 3.7))
    for cuadro, desde, hasta, titulo in zip(cuadros, [0, 3, 15], [2, 6, 20], ["intentos 1 a 64", "intentos 96 a 192", "intentos 480 a 640"]):
        sitios = np.concatenate([donde for donde, _ in su_historia["donde"][desde:hasta]])
        cuanto = np.concatenate([premio for _, premio in su_historia["donde"][desde:hasta]])
        bordes = np.arange(-42, 43, 6)
        suma, _, _ = np.histogram2d(sitios[:, 0], sitios[:, 1], bins=[bordes, bordes], weights=cuanto)
        veces, _, _ = np.histogram2d(sitios[:, 0], sitios[:, 1], bins=[bordes, bordes])
        medias = np.where(veces >= 3, suma / np.maximum(veces, 1), np.nan)           # en blanco, donde no ha estado
        dibujo = cuadro.imshow(medias[::-1, ::-1], extent=(-42, 42, -42, 42), cmap="YlOrRd", vmin=0, vmax=8)
        cuadro.add_patch(plt.Rectangle((-10, -10), 20, 20, fill=False, color=AZUL, linewidth=2))
        cuadro.set_title(f"{titulo}\\nsorpresa media, {con_coma(np.mean(cuanto), 2)} mm", fontsize=10)
        cuadro.grid(False)
    fig.colorbar(dibujo, ax=cuadros, fraction=0.02, label="sorpresa, en mm")
    plt.show()'''), md('''
En el primer dibujo solo hay color en el borde de atrás del cubo: es el único sitio que toca, y el resto de la mesa ya es amarillo pálido, porque ahí no pasa nada y eso se aprende enseguida. En el tercero, el amarillo de detrás sigue pálido y lo rojo está **alrededor y al otro lado** del cubo, adonde antes ni llegaba.

Una cosa que quizá no esperabas: la sorpresa media **sube**, de medio milímetro a casi cuatro. ¿No se gastaba? Se gasta en cada sitio. Pero la mano cada vez pasa menos rato donde ya se la sabe, y más donde no. Es como un lector que se acaba los libros fáciles: cada año entiende más, y cada año lee cosas más difíciles.

> **Para recordar:** la curiosidad es un premio que se gasta al cobrarlo. Por eso empuja siempre hacia lo que aún no se sabe.

**Buen sitio para parar.**
'''), md('''
## 6. La tele con nieve

Ponemos en la mesa una **lamparita** que parpadea cuando el dedo se acerca a la esquina de atrás. Parpadea sin ton ni son: a cara o cruz. La que adivina tiene ahora que adivinar también eso.

¿Qué crees que hará la mano curiosa? Piénsalo antes de seguir.
'''), code('''def en_la_esquina(yemas):
    """¿Está el dedo junto a la lamparita? La esquina de atrás, a un lado."""
    return (yemas[:, 0] < -12) & (yemas[:, 1] > 12)

def practicar_con_lampara(semilla, tandas=30, cuantas_adivinan=1, como_premiar=None):
    """Como antes, pero con la lamparita. Devuelve, tanda a tanda, qué parte del tiempo pasa en la esquina y si toca el cubo."""
    aprendiz, manos = Aprendiz(semilla), Manos(32, semilla)
    adivinas, monedas = [Adivina(6, 3) for _ in range(cuantas_adivinan)], np.random.default_rng(semilla)
    esquina, tocan = [], []
    for tanda in range(tandas):
        manos.empezar(range(32))
        estados, acciones, premios, situaciones, pasados = [], [], [], [], []
        for paso in range(DECISIONES):
            estado = manos.estado()
            accion = aprendiz.atreverse(estado, manos.azar)
            situacion, antes = np.concatenate([situacion_de(estado, accion), (manos.yema / 36).astype(np.float32)], axis=1), manos.cubo.copy()
            manos.mover(accion)
            parpadeo = 4.0 * en_la_esquina(manos.yema) * monedas.choice([-1, 1], 32)
            pasado = np.column_stack([manos.cubo - antes, parpadeo]).astype(np.float32)
            esperan = np.array([adivina.espera(situacion) for adivina in adivinas])                 # adivinas x manos x 3
            premio = como_premiar(esperan) if como_premiar else sorpresa(esperan[0], pasado)
            for lista, cosa in zip([estados, acciones, premios, situaciones, pasados], [estado, accion, premio, situacion, pasado]):
                lista.append(cosa)
        aprendiz.mejorar(estados, acciones, premios)
        for adivina in adivinas:
            adivina.estudiar(np.concatenate(situaciones), np.concatenate(pasados), 100 if cuantas_adivinan == 1 else 60)
        yemas = np.concatenate(situaciones)[:, 4:] * 36
        esquina.append(en_la_esquina(yemas).mean())
        tocan.append((np.abs(np.array(pasados)[:, :, :2]).sum(axis=(0, 2)) > 1).mean())
    return np.array(esquina), np.array(tocan)

if listo_3:
    esquina, tocan = practicar_con_lampara(0)
    print(f"Al final pasa en la esquina {round(100 * esquina[-5:].mean())} de cada 100 instantes, y toca el cubo en {round(100 * tocan[-5:].mean())} de cada 100 intentos")'''), md('''
Se ha quedado embobada delante de la lamparita. El cubo, que era lo interesante, casi ni lo toca.

No está rota. Hace exactamente lo que le premiamos: ir donde la que adivina falla. Y con una moneda al aire se falla **siempre**, por mucho que se estudie. Esa sorpresa no se gasta nunca. A los investigadores que lo descubrieron les pasó con una televisión sin señal, y se quedó con ese nombre: **la tele con nieve**.

¿Cómo se arregla? Hay que separar dos clases de «no lo sé»:

- «No lo sé **todavía**»: si practico, lo sabré.
- «No se puede saber»: nadie lo sabrá nunca.

El truco es preguntar a **varias** adivinas, cada una con su propia cabeza. Delante de algo poco practicado, cada una se inventa una cosa distinta: no se ponen de acuerdo. Delante de la moneda, después de verla mucho, todas acaban diciendo lo mismo: «ni idea, la mitad». **Fallan las cuatro, pero están de acuerdo.**
'''), *turno('''
`esperan` tiene lo que ha dicho cada adivina: adivinas × manos × 3. Mide cuánto se desvían entre sí con `esperan.std(axis=0)`, que da una tabla de manos × 3. Después, para juntar los tres números de cada mano en uno, súmalos: `.sum(axis=1)`.
''', '''def desacuerdo(esperan):
    return ...

prueba = np.array([[[1.0, 0, 0], [2.0, 0, 0]], [[3.0, 0, 0], [2.0, 0, 0]]])             # dos adivinas, dos manos
comprueba(numeros(respuesta_de(desacuerdo, prueba)) if hecho(desacuerdo, prueba) else Ellipsis, [1.0, 0.0])
listo = listo_3 and hecho(desacuerdo, prueba)
if listo:
    esquina_2, tocan_2 = practicar_con_lampara(0, cuantas_adivinan=4, como_premiar=desacuerdo)
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 3), sharey=True)
    for cuadro, sola, varias, titulo in [(cuadros[0], esquina, esquina_2, "tiempo pegada a la lamparita"), (cuadros[1], tocan, tocan_2, "intentos en los que toca el cubo")]:
        cuadro.plot(32 * np.arange(1, 31), 100 * sola, color=ROJO, linewidth=2, label="premio: la sorpresa")
        cuadro.plot(32 * np.arange(1, 31), 100 * varias, color=VERDE, linewidth=2, label="premio: el desacuerdo")
        cuadro.set_title(titulo, fontsize=10)
        cuadro.set_xlabel("intentos")
        cuadro.legend(fontsize=8)
    cuadros[0].set_ylabel("de cada 100")
    plt.show()''', [
    '''    return esperan.std(axis=0).sum(axis=1)'''],
    "`esperan.std(axis=0).sum(axis=1)`.",
    "Con el desacuerdo como premio, al principio también se acerca a mirar la lamparita: es nueva, y las cuatro dicen cosas distintas. Pero se le pasa, y se va a jugar con el cubo. Va más despacio que la curiosa sin lamparita, porque estar de acuerdo lleva su tiempo.",
    titulo="Cuando los expertos no se ponen de acuerdo"), md('''
> **Para recordar:** no todo lo que no sabes predecir se puede aprender. La curiosidad buena distingue **«aún no lo sé»** de **«no hay nada que saber»**.
'''), md('''
## 7. ¿Y sirve para algo?

Volvamos a P5.5. La mano que salía de lejos se rindió: sus primeros roces fueron malos y no volvió a acercarse. ¿Y si a esa misma mano le damos el premio de siempre **más un poco de curiosidad**?

Un poco, y solo al principio. Empieza con ganas de sorpresas y se le van pasando: a mitad de la práctica ya no le quedan, y solo cuenta la meta.
'''), code('''def practicar_con_premio(semilla, gusto, tandas=60):
    """El premio de siempre, los centímetros que se acerca el cubo, más un gusto por la sorpresa que se va apagando."""
    aprendiz, manos, adivina, tocan = Aprendiz(semilla), Manos(32, semilla), Adivina(4, 2), []
    for tanda in range(tandas):
        manos.empezar(range(32))
        estados, acciones, premios, situaciones, movidos = [], [], [], [], []
        for paso in range(DECISIONES):
            estado = manos.estado()
            accion = aprendiz.atreverse(estado, manos.azar)
            situacion, antes = situacion_de(estado, accion), manos.cubo.copy()
            centimetros = manos.mover(accion)
            movido = (manos.cubo - antes).astype(np.float32)
            ganas = max(0, 1 - tanda / 30)                                  # de 1 a 0 en las 30 primeras tandas
            premio = centimetros + gusto * ganas * sorpresa(adivina.espera(situacion), movido)
            for lista, cosa in zip([estados, acciones, premios, situaciones, movidos], [estado, accion, premio, situacion, movido]):
                lista.append(cosa)
        aprendiz.mejorar(estados, acciones, premios)
        adivina.estudiar(np.concatenate(situaciones), np.concatenate(movidos))
        tocan.append((np.abs(np.array(movidos)).sum(axis=(0, 2)) > 1).mean())
    return aciertos(aprendiz.decidir), np.array(tocan)

if listo:
    casos = [(semilla, gusto) for gusto in [0, 0.05] for semilla in [0, 1, 2, 3]]
    salidas = a_la_vez(practicar_con_premio, casos)
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 3), sharey=True)
    for cuadro, gusto, titulo in [(cuadros[0], 0, "solo el premio"), (cuadros[1], 0.05, "el premio, y curiosidad al principio")]:
        suyas = [salida for salida, caso in zip(salidas, casos) if caso[1] == gusto]
        for semilla, (_, tocan) in enumerate(suyas):
            cuadro.plot(100 * tocan, linewidth=2, label=f"semilla {semilla}")
        cuadro.set_title(titulo, fontsize=10)
        cuadro.set_xlabel("tanda")
        print(f"{titulo:<37} aciertos de 200: {[bien for bien, _ in suyas]}")
    cuadros[0].set_ylabel("de cada 100, tocan el cubo")
    cuadros[0].legend(fontsize=8)
    plt.show()'''), md('''
A la izquierda, manos que tardan veinte tandas en volver a acercarse al cubo, y una que casi no lo toca nunca. A la derecha, las cuatro lo tocan desde el principio. La curiosidad las lleva hasta el cubo, y una vez allí el premio de siempre hace el resto.

Cuatro semillas son pocas, así que lo repetí con ocho, y probé también a no apagarla nunca. Aciertos de 200:

| Premio | Ocho semillas | Media |
|---|---|---|
| Solo la meta | 120, 13, 183, 104, 178, 104, 171, 141 | 127 |
| La meta y curiosidad fija | 134, 98, 154, 137, 158, 77, 181, 161 | 137 |
| La meta y curiosidad que se apaga | 179, 177, 185, 151, 176, 172, 153, 169 | **170** |

La fija las lleva al cubo igual de pronto, pero después estorba: con la mano ya entrenada, sigue cobrando por hacer cosas raras con él. La que se apaga gana a las otras dos, y aquí el intervalo de P5.8 no deja dudas. Mira sobre todo la **peor** de cada fila: 13, 77 y 151. La curiosidad no hace mejores a las buenas. Salva a las que se habrían rendido.
'''), md('''
## 8. Lo que ve la mano

Hasta aquí, el desplazamiento del cubo nos lo ha dicho el simulador. ¿Podría la mano contar sus propios descubrimientos **mirando**? La curiosidad de un bebé entra por los ojos.
'''), code('''if listo:
    de_verdad, vistos, fallos_del_ojo = set(), set(), []
    for semilla in range(40):
        azar = np.random.default_rng(semilla)
        cubo, meta = repartir(azar)
        poner(cubo, meta, SALIDA)
        visto_al_salir, al_salir = cubo_en_la_foto(), mesa.cubo.copy()
        for paso in range(DECISIONES):
            visto = cubo_en_la_foto()
            estado = np.concatenate([(mesa.yema - visto) / 20, (mesa.meta - visto) / 20, visto / 40]).astype(np.float32)
            mover_yema(PASO * np.clip(curiosa.atreverse(estado[None], azar)[0], -1, 1), azar)
        apuntar_efectos(de_verdad, (mesa.cubo - al_salir)[None])
        apuntar_efectos(vistos, (cubo_en_la_foto() - visto_al_salir)[None])
        fallos_del_ojo.append(distancia(cubo_en_la_foto() - visto_al_salir, mesa.cubo - al_salir))
    print(f"En 40 intentos, efectos distintos: según el simulador, {len(de_verdad)}; según el ojo, {len(vistos)}; en los dos álbumes, {len(de_verdad & vistos)}")
    print(f"El ojo se equivoca {con_coma(np.mean(fallos_del_ojo))} mm de media al medir lo que se ha movido el cubo")'''), md('''
El ojo cuenta casi los mismos descubrimientos que el simulador. Pero mira el último número: solo coinciden 11. Las casillas del álbum miden 6 milímetros y el ojo se equivoca en 3, así que muchas veces apunta el efecto en la casilla de al lado.

Para saber **cuánto** descubre, el ojo basta. Para saber **qué** ha descubierto exactamente, no. Y otra cosa: el fallo del ojo es, para la que adivina, una pequeña tele con nieve. Un ojo que tiembla da sorpresas que no se gastan nunca.
'''), md('''
## 9. La mente del robot
'''), code('''if listo:
    direcciones = {"hacia delante": (1, 0), "hacia atrás": (-1, 0), "hacia el meñique": (0, 1), "hacia el pulgar": (0, -1)}
    print("Con la yema a 15 mm detrás del cubo, ¿cuántos milímetros se moverá el cubo?")
    for nombre, hacia in direcciones.items():
        esperado = adivina.espera(np.array([[-15 / 20, 0, *hacia]], np.float32))[0]
        poner([0, 0], [20, 0], [-15, 0])
        mover_yema(PASO * np.array(hacia, float))
        print(f"   si va {nombre:<17} cree que {con_coma(esperado[0]):>5} adelante y {con_coma(esperado[1]):>5} de lado; de verdad, {con_coma(mesa.cubo[0]):>4} y {con_coma(mesa.cubo[1]):>4}")
    print("Aciertos con la meta, sin haberla practicado nunca:", aciertos(curiosa.decidir), "de 200")
    fig, cuadros = plt.subplots(1, 3, figsize=(10, 3.3))
    for cuadro, meta in zip(cuadros, [(18, 0), (15, 12), (15, -12)]):
        dibujar_politica(cuadro, curiosa.decidir, "la misma mano, otra meta", meta=meta)
    plt.show()'''), md('''
Dos cosas que mirar.

**Lo que sabe la que adivina.** Hacia delante, acierta en lo principal: el cubo se va hacia delante. En lo demás se equivoca, y mucho. Cree que si el dedo se retira, el cubo **lo sigue**, como si tirase de él. ¿Por qué cree esa tontería? Porque casi nunca lo ha probado: la mano curiosa va siempre hacia el cubo, y de retirarse no tiene ejemplos. Una red no se calla cuando no sabe. Contesta igual, y con la misma seguridad. En 5.11 esto será un problema serio, y lo resolveremos.

**Lo que hace la mano.** Los tres dibujos son iguales, con la meta en tres sitios distintos: todas las flechas van al cubo. Le da igual la meta, y es lógico, porque nunca ha cobrado por ella. Por eso acierta 0 de 200. Sabe **jugar** con el cubo; no sabe **para qué**.
'''), md('''
## 10. Dónde está el aprendizaje

En la que hace hay costumbres, y hoy valen poco: solo sabe ir a donde se sorprendía ayer. Lo bueno está en **la que adivina**. Ha visto 16.000 movimientos y sabe qué le pasa al cubo cuando lo tocas. Eso no depende de ninguna meta, y se podrá usar para todas. En 5.11 le sacaremos partido.

**Con un bebé.** Hay un experimento precioso, de Aimee Stahl y Lisa Feigenson. A bebés de once meses les enseñaban un coche de juguete que parecía **atravesar una pared**. Después les daban a elegir qué juguete coger: preferían ese coche, y lo golpeaban contra la mesa, como para comprobar si era sólido. A otros les enseñaban un coche que parecía flotar; esos lo dejaban caer. No jugaban más, sin más. Probaban **justo lo que no les cuadraba**.

**Dónde falla la comparación.** Nuestra mano no se pregunta por qué. Vuelve donde falló, y ya. El bebé hace una prueba distinta según cuál haya sido la sorpresa.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Una red que adivina qué pasará | En 5.11, para imaginar antes de actuar |
| El desacuerdo entre varias | En 5.11, para saber cuándo no fiarse |
| Explorar sin premio | En 7.8, palpando objetos para averiguar cómo son |
| Contar lo que hace, y no solo la nota | En 5.10, para pillar a una mano que hace trampas |
'''), md('''
## 11. Hito 5.9

**Descubre más efectos distintos que el azar con los mismos intentos.** Tres manos curiosas y tres al azar, todas nuevas, con 640 intentos cada una. Para que no sea suerte, la curiosa **que menos** descubra tiene que superar a la del azar **que más**.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 6")
    fallos = 1
else:
    def cuantos_descubre(semilla, modo):
        return practicar(semilla, modo=modo)[2]["descubiertos"][-1]

    todas = a_la_vez(cuantos_descubre, [(semilla, modo) for modo in ["curiosa", "azar"] for semilla in [591, 592, 593]])
    curiosas, al_azar = todas[:3], todas[3:]
    bien = min(curiosas) > max(al_azar)
    print("Efectos distintos de las curiosas:", curiosas, "; al azar:", al_azar, "" if bien else "  ← mal")
    fallos = int(not bien)
    movidos = np.array([[7.0, 0.0], [8.0, 1.0], [0.5, 0.5], [40.0, -13.0]])
    album = set()
    apuntar_efectos(album, movidos)
    if album != {(1, 0), (7, -2)}:
        print("El álbum no cuenta bien los efectos: repasa el apartado 3   ← mal")
        fallos = fallos + 1

if fallos == 0:
    print("HITO 5.9 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `album = set()` y `album.add(cosa)` | Un conjunto: como una lista, pero sin repetidos ni orden |
| `de_verdad & vistos` | Lo que está en los dos conjuntos |
| `for lista, cosa in zip([...], [...])` | Añade cada cosa a su lista, por orden |
| `np.histogram2d(x, y, bins=...)` | Cuenta cuántos puntos caen en cada cuadrado de una cuadrícula |
| `esperan.std(axis=0)` | Cuánto se desvían entre sí las adivinas, para cada mano y cada número |
'''), md('''
## 12. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo son los dos últimos bloques:

| Orden | Qué hace |
|---|---|
| `Aprendiz(semilla)` | El PPO de P5.6, con el tope a 0,3 que probaste en P5.8 |
| `aprendiz.atreverse(estados, azar)` | Decide, y le suma el azar para probar cosas |
| `aprendiz.mejorar(estados, acciones, premios)` | Una tanda de PPO, con **los premios que tú le des** |
| `Adivina(entran, salen)` | Una red pequeña que predice, con su memoria |
| `adivina.espera(situaciones)` y `adivina.estudiar(...)` | Lo que cree que va a pasar, y aprender de lo que pasó |

## 13. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| La curiosa descubre muy poco | Le estás premiando otra cosa. El premio es la sorpresa, no el acierto |
| La sorpresa no baja nunca | O la que adivina no estudia, o hay algo que no se puede predecir |
| La curiosa no acierta con la meta | Es lo normal: nadie le ha dicho que haya una meta |

## 14. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Recompensa interna | Un premio que se da la mano a sí misma. En los libros, *motivación intrínseca* |
| Sorpresa | La distancia entre lo que esperaba y lo que ha pasado |
| La tele con nieve | *Noisy TV*: algo imposible de predecir, que atrapa a una curiosidad ingenua |
| Desacuerdo | Lo que se desvían entre sí varias redes que adivinan lo mismo |

**Sigue en C5.9**, el cuaderno de ciencia: cuánta información hay en una sorpresa, y por qué aburrirse es útil.
''')]
