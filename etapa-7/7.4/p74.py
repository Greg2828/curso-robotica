"""El cuaderno P7.4: el vaso de agua. La mano mira lo lleno que está y decide la prisa. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun7 import AGUA, COGER, COGIDAS, MESAS, MUNECA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
montar_vaso_con_agua()
COGIDA = COGIDAS[2]                                          # la de 70 mm, que aprendió en P7.2
CERCA, ABOLLA = 25 - 35 - COGIDA[16], 35.0                   # dónde se para la palma; y con cuántos newtons, entre las cuatro yemas, se abolla el vaso

def delante(llenos, semilla):
    """Un vaso por mesa, con tantos milímetros de agua, y la mano a 12 cm."""
    return con_agua_dentro(mesa_con(np.zeros(len(llenos), int), semilla), llenos)

def sitio(mesas, lado, alto):
    return np.tile([CERCA, lado, alto, 0, 0, 0], (len(mesas.fisica), 1)).astype(float)

def levantar(mesas, dedos):
    """Se acerca, cierra los dedos hasta ahí y sube 12 cm. Devuelve cuánto aprieta (N) y si el vaso ha subido con la mano."""
    mesas.mover(sitio(mesas, 0, 85), segundos=0.6, camino=suave)
    mesas.mover(dedos=np.clip(dedos, *LIMITES.T), segundos=0.5)
    mesas.mover(segundos=0.2)
    antes = mesas.vaso(0)[0][:, 2]
    mesas.mover(sitio(mesas, 0, 205), segundos=0.6, camino=suave)
    mesas.mover(segundos=0.4)
    return mesas.piel[:, -50:].mean(axis=1).sum(axis=1), mesas.vaso(0)[0][:, 2] - antes > 105

def llevar(mesas, llenos, tiempos):
    """Lo lleva 30 cm de lado, cada mano en su tiempo. Devuelve cuánto se ha llegado a inclinar el agua, y cuánto el vaso."""
    ola, torcido, tiempos = np.zeros(len(llenos)), np.zeros(len(llenos)), np.asarray(tiempos)
    salida = mesas.muneca.copy()
    for trozo in range(round((tiempos.max() + 0.5) / 0.04)):       # trozos de 4 centésimas, hasta medio segundo después de llegar la más lenta
        parte = suave(np.clip((trozo + 1) * 0.04 / tiempos, 0, 1))
        estados = mesas.mover(salida + np.outer(300 * parte, [0, 1, 0, 0, 0, 0]), segundos=0.04, todo=True)
        ola, torcido = np.maximum(ola, oleaje(estados, llenos).max(axis=1)), np.maximum(torcido, mesas.vaso(0, estados)[1].max(axis=1))
    return ola, torcido

class Riesgo:
    """La red de P7.1: dos números de entrada y una probabilidad de salida."""
    def __init__(self, vistos, malos, vueltas=2500):
        torch.manual_seed(0)
        self.red = torch.nn.Sequential(torch.nn.Linear(2, 32), torch.nn.Tanh(), torch.nn.Linear(32, 32), torch.nn.Tanh(), torch.nn.Linear(32, 1))
        x, y = torch.tensor(self.a_escala(vistos), dtype=torch.float32), torch.tensor(np.asarray(malos, float), dtype=torch.float32)
        ajusta = torch.optim.Adam(self.red.parameters(), lr=0.004)
        for vuelta in range(vueltas):
            error = torch.nn.functional.binary_cross_entropy_with_logits(self.red(x)[:, 0], y)
            ajusta.zero_grad()
            error.backward()
            ajusta.step()

    def a_escala(self, vistos):
        return (np.asarray(vistos, float) - [70, 0.8]) / [40, 0.4]

    def __call__(self, llenos, tiempos):
        with torch.no_grad():
            return torch.sigmoid(self.red(torch.tensor(self.a_escala(np.stack(np.broadcast_arrays(llenos, tiempos), axis=-1)), dtype=torch.float32)))[..., 0].numpy()

print("Taller listo.")
'''

P = [md(r'''
# P7.4 · El vaso de agua

**Etapa 7, coge y deja. Cuaderno de práctica.** Va después de C7.3.

## Qué vas a hacer hoy

Lleva un café lleno hasta el borde por el pasillo. Vas despacio, ¿verdad? Con la taza a medias, ni lo piensas. Nadie te enseñó la regla. La aprendiste derramando.

Un vaso de agua tiene tres problemas que un cilindro no tiene:

- **Se abolla.** Es de papel, y la mano de P7.2 aprieta como si fuera de hierro.
- **No sabes cuánto pesa** hasta que lo levantas. O hasta que lo **miras**.
- **Lo de dentro se mueve**, y no cuando tú quieres.

Hoy la mano aprende a llevarlo. Va a mirar lo lleno que está, y a decidir ella la prisa.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Cuántas veces más de lo justo aprieta la mano de P7.2?", "Unas veinte (C7.2)."),
    ("Ir el doble de deprisa, ¿cuánta aceleración más pide?", "Cuatro veces más (C7.1)."),
    ("¿Cómo aprendió por dónde cabe?", "Tropezando muchas veces, con una red que dice el riesgo (P7.1)."),
]), md('''
## 1. Preparar el taller

El vaso mide 7 cm de ancho y 14 de alto, y pesa 15 gramos vacío. Lleno, casi medio kilo. Dentro, una parte del agua se balancea de lado a lado, como la ola de un vaso de verdad: unas tres veces y media por segundo.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + MUNECA + MESAS + COGER + COGIDAS + AGUA + EXTRA, True), md('''
## 2. Sin abollarlo

Vamos a decir que el vaso se abolla si las yemas, entre todas, aprietan más de 35 newtons. La postura de P7.2 pasa de largo. ¿Y si no cerramos del todo? Una **parte** del camino, entre la mano abierta y la cogida.
'''), *turno('''
Con `parte = 0` queremos la mano `ABIERTA`; con 1, la `COGIDA` entera. Es la mezcla de P7.2, escrita de otra manera: `ABIERTA + parte * (COGIDA[:16] - ABIERTA)`.
''', '''def cerrar(parte):
    return ...

comprueba(numeros(respuesta_de(cerrar, 0.5)[:2]) if hecho(cerrar, 0.5) else Ellipsis, numeros((ABIERTA[:2] + COGIDA[:2]) / 2))
listo_1 = hecho(cerrar, 0.5)
PARTES = [0.80, 0.84, 0.88, 0.92, 1.00]
if listo_1:
    llenos = np.tile([0.0, 60, 120], 5 * 8)
    partes = np.repeat(PARTES, 24)
    mesas = delante(llenos, 740)
    aprieta, sube = levantar(mesas, np.array([cerrar(p) for p in partes]))
    sin_torcer = mesas.vaso(0)[1] < 10
    print("parte    aprieta    vacío    a medias    lleno     (de cada 100: sube derecho y sin abollarse)")
    for p in PARTES:
        bien = [round(100 * (sube & sin_torcer & (aprieta < ABOLLA))[(partes == p) & (llenos == h)].mean()) for h in (0, 60, 120)]
        print(f" {con_coma(p, 2)} {con_coma(np.median(aprieta[partes == p])):>8} N {bien[0]:>7} {bien[1]:>10} {bien[2]:>9}")''', [
    '''    return ABIERTA + parte * (COGIDA[:16] - ABIERTA)'''],
    "`ABIERTA + parte * (COGIDA[:16] - ABIERTA)`.",
    "Hay una ventana, y es estrecha. Con poco, resbala. Con mucho, se abolla. Con **0,88** suben los tres sin abollarse, y las yemas aprietan 21 newtons en vez de 65. Mira el 0,84: el vacío sube y los otros no. Si solo hubiera practicado con vasos vacíos, creería que con eso basta.",
    titulo="Una parte del camino"), md(r'''
## 3. El borde

Al arrancar, el agua se queda atrás y sube por un lado. Si sube más que el papel, se sale. ¿Cuánto se puede inclinar? Depende de lo que le falte para el borde:

$$\text{ángulo del borde} = \arctan\left(\frac{\text{alto} - \text{lleno}}{\text{radio}}\right)$$
'''), *turno('''
En milímetros, el vaso mide 140 de alto y 35 de radio. Escríbelo, en grados: `np.degrees(np.arctan((140 - lleno) / 35))`.
''', '''def angulo_del_borde(lleno):
    return ...

comprueba(limpio(respuesta_de(angulo_del_borde, 105.0), 1), 45.0)
listo_2 = listo_1 and hecho(angulo_del_borde, 105.0)
if listo_2:
    for h in [40, 80, 105, 120, 130]:
        print(f"Con {h:>3} mm de agua, se sale si se inclina más de {round(angulo_del_borde(h))} grados")
    llenos, tiempos = np.tile([40.0, 120.0], 12), np.repeat([0.5, 0.7, 0.9, 1.1, 1.5, 2.0], 4)
    mesas = delante(llenos, 741)
    levantar(mesas, cerrar(0.88))
    ola, _ = llevar(mesas, llenos, tiempos)
    print("Llevándolo 30 cm:", "; ".join(f"en {con_coma(t)} s, el agua llega a {round(np.median(ola[tiempos == t]))} grados" for t in np.unique(tiempos)))''', [
    '''    return np.degrees(np.arctan((140 - lleno) / 35))'''],
    "`np.degrees(np.arctan((140 - lleno) / 35))`.",
    "Junta las dos listas. En siete décimas, el agua se inclina 32 grados. Con el vaso a medias no pasa **nada**: el borde está a 60 o 70. Con 120 mm, se derrama. La ola es la misma. Lo que cambia es lo cerca que está el borde.",
    titulo="Cuánto se puede inclinar"), md('''
**Buen sitio para parar.**
'''), md('''
## 4. A fuerza de derramar

Podríamos escribir la regla: ya tienes las dos piezas. Pero la mano no conoce tus fórmulas. Va a hacer lo que hiciste tú de pequeño: llevar vasos con cualquier cantidad de agua, casi siempre **demasiado** deprisa, y apuntar si se ha derramado. Tarda un par de minutos.
'''), code('''def practicar(cuantos, semilla):
    """Vasos con cualquier agua, llevados con cualquier prisa. Devuelve (lleno, tiempo) y si se ha derramado."""
    azar, vistos, derrama = np.random.default_rng(semilla), [], []
    for tanda in range(cuantos // 96):
        llenos, tiempos = azar.uniform(5, 130, 96), azar.uniform(0.3, 1.2, 96)
        mesas = delante(llenos, semilla + tanda)
        levantar(mesas, cerrar(0.88))
        ola, _ = llevar(mesas, llenos, tiempos)
        vistos.append(np.stack([llenos, tiempos], axis=1))
        derrama.append(ola > angulo_del_borde(llenos))
    return np.concatenate(vistos), np.concatenate(derrama)

if listo_2:
    empieza = time.time()
    vistos, derrama = practicar(768, 742)
    riesgo = Riesgo(vistos, derrama)
    print(f"{len(vistos)} vasos en {round(time.time() - empieza)} segundos. Ha derramado {round(100 * derrama.mean())} de cada 100")
    nivel, prisa = np.meshgrid(np.linspace(5, 130, 60), np.linspace(0.3, 1.2, 60))
    plt.figure(figsize=(7, 4))
    plt.contourf(nivel, prisa, riesgo(nivel, prisa), levels=10, cmap="RdYlGn_r", vmin=0, vmax=1)
    plt.plot(*vistos[derrama].T, "x", color="black", markersize=4, label="se derramó")
    plt.plot(*vistos[~derrama].T, ".", color="white", markersize=4, label="no se derramó")
    plt.xlabel("mm de agua")
    plt.ylabel("segundos para llevarlo 30 cm")
    plt.legend(fontsize=8)
    plt.title("lo que cree que pasará: rojo, se derrama", fontsize=10)
    plt.show()'''), md('''
Es la regla del café, y la ha encontrado ella. Con poca agua puede correr. A partir de 100 milímetros, la frontera sube como una pared.

Casi todos los vasos son demasiado rápidos, y es a propósito. La primera vez que hicimos este cuaderno la dejamos practicar a cualquier ritmo, casi siempre despacio, y derramó solo 11 de cada 100. Parecía estupendo. Después, al elegir la prisa, derramaba **27** de cada 100: casi no había visto dónde está el límite. Practicando deprisa derrama más vasos **aprendiendo** y casi ninguno **trabajando**.
'''), md('''
## 5. Tan deprisa como se pueda

Para no derramar nunca, basta con ir siempre muy despacio. Pero eso no es saber: es tener miedo. Queremos lo más **rápido** de lo que es seguro.
'''), *turno('''
`tiempos` son los que podría elegir, y `riesgos`, lo que cree que pasaría con cada uno. Quédate con los de riesgo menor que 0,05, y de esos, el más corto: `tiempos[riesgos < 0.05].min()`.
''', '''def la_prisa_justa(tiempos, riesgos):
    return ...

prueba = np.array([0.5, 0.8, 1.2]), np.array([0.9, 0.02, 0.001])
comprueba(limpio(respuesta_de(la_prisa_justa, *prueba)) if hecho(la_prisa_justa, *prueba) else Ellipsis, 0.8)
listo_4 = listo_2 and hecho(la_prisa_justa, *prueba)
TIEMPOS = np.arange(0.35, 2.0, 0.05)

def decidir(lleno):
    """Prueba en su cabeza todas las prisas, y elige."""
    return la_prisa_justa(TIEMPOS, riesgo(lleno, TIEMPOS))

if listo_4:
    print("Con tanta agua…", "; ".join(f"{h} mm, {con_coma(decidir(h), 2)} s" for h in [20, 60, 90, 110, 120, 130]))''', [
    '''    return tiempos[riesgos < 0.05].min()'''],
    "`tiempos[riesgos < 0.05].min()`.",
    "Con el vaso casi vacío, 4 décimas. Con 130 milímetros, un segundo entero. Nadie le ha dicho «despacio si está lleno».",
    titulo="La prisa justa"), md('''
## 6. Lo que ve la mano

Falta lo más importante: ¿cómo sabe cuánta agua hay? Hasta ahora se lo hemos dicho. Pero el vaso está abierto por arriba, y su ojo mira desde arriba.
'''), code('''if listo_4:
    mesas = delante([0.0], 743)
    mediapy.show_images({f"{h} mm de agua": mirar_vaso(mesas, 0, h) for h in [10, 60, 90, 120]}, width=230)'''), *turno('''
De la foto salen unos números: cuánta agua se ve, a qué altura de la imagen, y sus cuadrados. Con 100 fotos de vasos de los que sabe el nivel, busca la mejor manera de pasar de una cosa a la otra, como en P7.3: `np.linalg.lstsq(vistas, niveles, rcond=None)[0]`.
''', '''def resumir_agua(imagen):
    rojo, verde, azul = (imagen[:, :, n].astype(int) for n in range(3))
    agua, vaso = (verde > 150) & (azul > 150) & (rojo * 3 < verde * 2), (azul > 60) & (rojo * 2 < azul) & (verde * 2 < azul)
    if agua.sum() < 5:
        return np.array([0.0, 0, 0, 0, 1])                   # no ve agua
    cuanta, donde = agua.sum() / 1000, (np.nonzero(agua)[0].mean() - np.nonzero(agua | vaso)[0].mean()) / 10
    return np.array([cuanta, donde, cuanta**2, donde**2, 1])

def aprender_a_leer(vistas, niveles):
    return ...

prueba = np.array([[1.0, 0.0], [0.0, 1.0]]), np.array([2.0, 3.0])
comprueba(numeros(respuesta_de(aprender_a_leer, *prueba) + 0.0) if hecho(aprender_a_leer, *prueba) else Ellipsis, [2.0, 3.0])
listo = listo_4 and hecho(aprender_a_leer, *prueba)
if listo:
    niveles = np.random.default_rng(744).uniform(0, 130, 160)
    mesas = delante(niveles, 744)
    vistas = np.array([resumir_agua(mirar_vaso(mesas, n, niveles[n])) for n in range(160)])
    lo_que_lee = aprender_a_leer(vistas[:100], niveles[:100])
    falla = np.abs(vistas[100:] @ lo_que_lee - niveles[100:])
    se_ve = vistas[100:, 0] > 0
    print(f"Con 60 vasos nuevos: si ve el agua, falla {con_coma(falla[se_ve].mean())} mm. Si no la ve (le pasa con menos de {round(niveles[100:][~se_ve].max())} mm), falla {con_coma(falla[~se_ve].mean())}")''', [
    '''    return np.linalg.lstsq(vistas, niveles, rcond=None)[0]'''],
    "`np.linalg.lstsq(vistas, niveles, rcond=None)[0]`.",
    "Cuando ve el agua, acierta a un milímetro. Con muy poca no la ve, porque se la tapa el propio vaso. ¿Es un problema? No: con menos de 22 milímetros puede ir tan deprisa como quiera. Lo que no alcanza a ver es justo lo que no le hace falta.",
    titulo="Leer el nivel"), md('''
Todo seguido y sola: mira, decide la prisa, aprieta lo justo, sube y lleva.
'''), code('''def llevar_mirando(llenos, semilla, tapa=False):
    """`tapa`: el vaso lleva una tapa, y el ojo no ve el agua."""
    mesas = delante(llenos, semilla)
    leidos = np.array([resumir_agua(mirar_vaso(mesas, n, 0 if tapa else llenos[n])) @ lo_que_lee for n in range(len(llenos))])
    tiempos = np.array([decidir(np.clip(lee, 5, 130)) for lee in leidos])
    aprieta, sube = levantar(mesas, cerrar(0.88))
    ola, torcido = llevar(mesas, llenos, tiempos)
    return tiempos, ola > angulo_del_borde(llenos), sube & (aprieta < ABOLLA), np.maximum(torcido, mesas.vaso(0)[1])

if listo:
    llenos = np.random.default_rng(745).uniform(5, 130, 90)
    tiempos, derrama, entero, torcido = llevar_mirando(llenos, 745)
    print(f"Mirando: derrama {round(100 * derrama.mean())} de cada 100, y tarda {con_coma(tiempos.mean(), 2)} s de media")
    siempre = decidir(130)
    print(f"Yendo siempre como si estuviera lleno: {con_coma(siempre, 2)} s")
    _, derrama_t, _, _ = llevar_mirando(llenos, 745, tapa=True)
    print(f"Con una tapa que no deja ver el agua: derrama {round(100 * derrama_t.mean())} de cada 100")'''), md('''
Mirando, derrama 2 de cada 100 y tarda **la mitad** que yendo siempre despacio. Y con la tapa, un desastre: derrama 71. No ve agua, cree que no hay, y corre. No es que se haya vuelto torpe. Está segura de algo que no es verdad. Si el vaso lleva tapa, un robot prudente debería saber que **no sabe**, y levantarlo un poco para pesarlo, como en P7.3. De eso va el tema 7.8.
'''), md('''
## 7. La mente del robot

¿Qué tiene en la cabeza? Compara lo que **cree** con lo que dice la física. Tú tienes la fórmula del borde, y ella no la ha visto nunca. Solo ha derramado vasos.
'''), code('''if listo:
    niveles_7 = np.arange(20, 131, 10)
    limites = [TIEMPOS[riesgo(h, TIEMPOS) < 0.5].min() for h in niveles_7]
    tiempos_7 = np.repeat(np.linspace(0.35, 1.45, 12), 2)
    mesas = delante(np.full(24, 100.0), 746)
    levantar(mesas, cerrar(0.88))
    ola, _ = llevar(mesas, np.full(24, 100.0), tiempos_7)
    de_verdad = [np.interp(angulo_del_borde(h), ola.reshape(-1, 2).mean(axis=1)[::-1], tiempos_7[::2][::-1]) for h in niveles_7]
    plt.figure(figsize=(7, 3.2))
    plt.plot(niveles_7, limites, "o-", color=AZUL, label="lo que cree ella")
    plt.plot(niveles_7, de_verdad, color=ROJO, label="lo que dice la física")
    plt.xlabel("mm de agua")
    plt.ylabel("segundos: por debajo, se derrama")
    plt.legend()
    plt.show()'''), md('''
Casi clavadas. La roja sale de la fórmula del ángulo y de la ola. La azul, de haber derramado unos ciento cincuenta vasos. Donde se separan, ella pide un poco **más** de tiempo que la física, casi siempre: ha dejado un margen, porque ahí ha visto de todo. No sabe qué es un arcotangente. Sabe lo que pasa.
'''), md('''
## 8. Dónde está el aprendizaje

En una red de dos números de entrada, que ha derramado unos cuantos vasos. Y en cinco números, que leen el nivel en la foto. Fíjate en el orden: **mirar** sirve para **prever**, y prever, para **decidir**. Cuando nota la ola ya es tarde.

**Con una persona.** Si te dan una caja que creías llena y está vacía, el brazo se te dispara hacia arriba. Habías preparado la fuerza solo con mirarla. Con el café pasa lo mismo: decides la prisa antes de levantarlo.

**Dónde falla la comparación.** Tú, además, miras la taza mientras andas, y frenas si ves que se mueve. Ella decide una vez y ya no cambia. En 7.7 aprenderá a corregir por el camino.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Decidir la prisa por lo que ves | En 8.5: el tiempo de ciclo |
| Una red que dice el riesgo de lo que vas a hacer | En la etapa 11, con sucesos raros |
| Lo de dentro se mueve | En C7.4, y en 8.4 |
'''), md('''
## 9. Hito 7.4

**El vaso, vacío, a medias o casi lleno: lo levanta y lo lleva sin inclinarlo más de 10 grados, sin abollarlo y sin derramar, 9 de cada 10 veces.** Y sin hacer trampa yendo siempre despacio: tiene que tardar, de media, la cuarta parte menos que quien va siempre como si estuviera lleno.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 6")
    fallos = 1
else:
    llenos = np.concatenate([np.full(20, 0.0), np.random.default_rng(7400).uniform(5, 130, 80)])
    tiempos, derrama, entero, torcido = llevar_mirando(llenos, 7400)
    print(f"Sin inclinarlo, {np.sum(torcido < 10)} de 100. Sube entero, {entero.sum()}. Sin derramar, {np.sum(~derrama)}")
    bien = int(np.sum((torcido < 10) & entero & ~derrama))
    print(f"Todo a la vez: {bien} (hacen falta 90)", "" if bien >= 90 else "  ← mal")
    gana = 1 - tiempos.mean() / decidir(130)
    print(f"Tarda {con_coma(tiempos.mean(), 2)} s de media: {round(100 * gana)} de cada 100 menos que yendo siempre despacio (hacen falta 25)", "" if gana >= 0.25 else "  ← mal")
    fallos = fallos + (bien < 90) + (gana < 0.25)

if fallos == 0:
    print("HITO 7.4 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `tiempos[riesgos < 0.05].min()` | De los tiempos con poco riesgo, el menor |
| `~derrama` | «No derrama»: `~` da la vuelta a una lista de sí y no |
| `riesgo(lleno, TIEMPOS)` | Le pregunta a la red por todas las prisas a la vez, con la misma agua |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `delante(llenos, semilla)` | Un vaso con agua en cada mesa |
| `levantar(mesas, dedos)` | Cierra hasta ahí y sube. Dice cuánto aprieta y si el vaso sube |
| `llevar(mesas, llenos, tiempos)` | 30 cm de lado, cada mano en su tiempo. Dice cuánto se inclina el agua |
| `mirar_vaso(mesas, mesa, lleno)` | La foto, con el agua a su altura |

El agua de verdad es más lista que la nuestra: salpica, hace remolinos y rompe. Aquí es una bola con muelles que pesa y se balancea como la **primera** ola. Para saber si llega al borde, con esa basta.

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El mapa sale todo verde o todo rojo | Repasa `angulo_del_borde`: tiene que **bajar** cuando hay más agua |
| `min()` da error de lista vacía | Ningún tiempo tiene riesgo bajo: el mapa está mal. Lo mismo de arriba |
| Derrama mucho mirando, y poco si le dices el nivel | Está leyendo mal: mira el fallo del apartado 6 |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Oleaje (*sloshing*) | Lo que hace un líquido dentro de un recipiente que se mueve |
| Anticiparse | Preparar la acción por lo que ves, antes de notar nada |

**Sigue en C7.4**, el cuaderno de ciencia: dónde está el centro de un vaso medio lleno, y por qué se derrama el café al andar.
''')]
