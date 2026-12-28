"""El cuaderno P7.1: llevar la mano hasta un vaso sin tocar nada, aprendiendo a golpes lo que ocupa su propio cuerpo. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun7 import MESAS, MUNECA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
AZUL_VASO, GRIS_VASO = [0.05, 0.15, 1, 1], [0.62, 0.62, 0.66, 1]
montar_mesa([(25, 140, AZUL_VASO), (22, 130, GRIS_VASO), (22, 130, GRIS_VASO)])
LEJOS = np.array([2000.0, 2000.0])                           # donde se aparta un estorbo que no se usa

def sortear_mesas(azar, cuantas, estorbos=2):
    """El vaso azul, a menos de 8 cm del centro. Los estorbos, de 9 a 19 cm del vaso, y separados entre sí."""
    sitios = np.tile(LEJOS, (cuantas, 3, 1)) + np.arange(3)[None, :, None] * 200
    sitios[:, 0] = azar.uniform(-80, 80, (cuantas, 2))
    for mesa in range(cuantas):
        for n in range(1, estorbos + 1):
            while True:
                radio, angulo = azar.uniform(90, 190), azar.uniform(0, 2 * np.pi)
                sitio = sitios[mesa, 0] + radio * np.array([np.cos(angulo), np.sin(angulo)])
                if all(np.linalg.norm(sitio - sitios[mesa, otro]) > 60 for otro in range(1, n)):
                    break
            sitios[mesa, n] = sitio
    return sitios

def acercarse(sitios, giros, ritmo, segundos=(1.2, 0.7, 0.7)):
    """Tres tramos: por el aire hasta 11 cm del vaso, bajar, y entrar. Devuelve las mesas y qué ha tocado cada mano: el vaso y cada estorbo."""
    sitios, giros = np.asarray(sitios, float), np.asarray(giros, float)
    mesas, hacia = Mesas(sitios), np.stack([np.cos(np.radians(giros)), np.sin(np.radians(giros))], axis=1)
    tocado = np.zeros((len(sitios), 3), bool)
    for (lejos, alto), tiempo in zip([(110, 260), (110, 85), (0, 85)], segundos):
        meta = np.column_stack([sitios[:, 0] - lejos * hacia, np.full(len(sitios), alto), giros, np.zeros((len(sitios), 2))])
        estados = mesas.mover(meta, segundos=tiempo, camino=ritmo, todo=True)
        for n in range(3):
            donde, inclinado = mesas.vaso(n, estados)
            tocado[:, n] |= (np.linalg.norm(donde[:, :, :2] - sitios[:, None, n], axis=2).max(axis=1) > 1) | (inclinado.max(axis=1) > 1)
    return mesas, tocado

def practicar(ritmo, semilla, cuantas):
    """Manos que entran con cualquier giro, con un solo estorbo. Devuelve dónde estaba el estorbo, visto desde la mano, y si lo ha tocado."""
    azar, vistos, golpes = np.random.default_rng(semilla), [], []
    for tanda in range(cuantas // 128):
        sitios, giros = sortear_mesas(azar, 128, 1), azar.uniform(-180, 180, 128)
        _, tocado = acercarse(sitios, giros, ritmo)
        vistos.append([desde_la_mano(sitios[n, 1], sitios[n, 0], giros[n]) for n in range(128)])
        golpes.append(tocado[:, 0] | tocado[:, 1])
    return np.concatenate(vistos), np.concatenate(golpes).astype(float)

class Riesgo:
    """Una red de dos números de entrada y uno de salida: de 0 a 1, la probabilidad de tocar un estorbo que está ahí."""
    def __init__(self, vistos, golpes, vueltas=1500):
        torch.manual_seed(0)
        self.red = torch.nn.Sequential(torch.nn.Linear(2, 64), torch.nn.Tanh(), torch.nn.Linear(64, 64), torch.nn.Tanh(), torch.nn.Linear(64, 1))
        x, y = torch.tensor(vistos / 100, dtype=torch.float32), torch.tensor(golpes, dtype=torch.float32)
        ajusta = torch.optim.Adam(self.red.parameters(), lr=0.004)
        for vuelta in range(vueltas):
            unos = torch.randint(0, len(x), (256,))
            error = torch.nn.functional.binary_cross_entropy_with_logits(self.red(x[unos])[:, 0], y[unos])
            ajusta.zero_grad()
            error.backward()
            ajusta.step()

    def __call__(self, sitios):
        with torch.no_grad():
            return torch.sigmoid(self.red(torch.tensor(np.asarray(sitios) / 100, dtype=torch.float32)))[..., 0].numpy()

print("Taller listo.")
'''

P = [md(r'''
# P7.1 · Llegar sin tocar

**Etapa 7, coge y deja. Cuaderno de práctica.** Va después de C6.8.

## Qué vas a hacer hoy

Hasta ahora la mano estaba atornillada, y las cosas venían a ella. Hoy estrena **muñeca**: seis motores que la llevan a donde quiera. Y va a por un vaso.

Antes de cogerlo hay que **llegar**. En la mesa hay más vasos, y tu mano es grande: con los dedos abiertos ocupa dos palmos. Si entra por el lado que no es, lo tira todo.

¿Cómo sabe por dónde cabe? Como lo aprendiste tú con tu cuerpo: a golpes. Hoy vas a:

1. Pasar de «dónde está en la mesa» a «dónde está **para la mano**».
2. Hacer que arranque y frene con suavidad.
3. Dejar que tropiece mil veces, y que de ahí saque un mapa de **lo que ocupa ella**.
4. Con ese mapa, elegir por dónde entrar en mesas que no ha visto nunca.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué dicen las columnas de una matriz de giro?", "Dónde acaban las flechas básicas (C3.6)."),
    ("Si una matriz gira, ¿cuál la deshace?", "La misma, con filas y columnas cambiadas: la traspuesta (C3.6)."),
    ("¿Qué es la velocidad?", "Lo deprisa que cambia el sitio (C1.1)."),
]), md('''
## 1. Preparar el taller

El suelo es la mesa. Todo se mide en milímetros desde el centro, y los giros, en grados.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + MUNECA + MESAS + EXTRA, True), md('''
## 2. Dos maneras de mirar

La muñeca tiene seis motores: tres la **llevan** (adelante, de lado y arriba) y tres la **giran**. Hoy usarás los tres primeros y un giro: hacia dónde mira la palma.

El ojo también ha cambiado. Ahora la mano viaja, así que mira hacia donde va, por encima de su pulgar.
'''), code('''mesas = Mesas([[[0, 0], [60, -110], [-40, 130]]])
fotos = {"desde fuera": mesas.mirar(0), "su ojo": mesas.mirar(0, "ojo")}
mesas.mover([-120, 0, 100, 0, 0, 0])
fotos["más cerca, desde fuera"], fotos["más cerca, su ojo"] = mesas.mirar(0), mesas.mirar(0, "ojo")
mediapy.show_images(fotos, width=300, columns=2)'''), md(r'''
El vaso está en la mesa, en su sitio, y no se ha movido. Pero **para la mano** sí: antes estaba a 25 cm delante, y ahora, a 12. Si la mano gira, el vaso, visto desde ella, gira al revés.

Para pasar de una manera a la otra hay dos pasos: ver cuánto hay **de la mano al punto** (una resta), y deshacer el giro de la mano (una matriz):

$$\text{visto desde la mano} = R^T\,(\text{punto} - \text{mano})$$
'''), *turno('''
`matriz` ya es la del giro de la mano. Resta, y deshaz el giro con la traspuesta: `matriz.T @ (punto - mano)`.
''', '''def desde_la_mano(punto, mano, giro):
    """Cuántos milímetros tiene el punto por delante de la palma, y cuántos hacia su izquierda."""
    c, s = np.cos(np.radians(giro)), np.sin(np.radians(giro))
    matriz = np.array([[c, -s], [s, c]])
    return ...

prueba = np.array([100.0, 0.0]), np.array([0.0, 0.0])
comprueba([limpio(respuesta_de(desde_la_mano, *prueba, giro) + 0.0, 1) for giro in [0, 90, 180]] if hecho(desde_la_mano, *prueba, 0) else Ellipsis, [[100.0, 0.0], [0.0, -100.0], [-100.0, 0.0]])
listo_1 = hecho(desde_la_mano, *prueba, 0)''', [
    '''    return matriz.T @ (punto - mano)'''],
    "`matriz.T @ (punto - mano)`.",
    "Un punto a 10 cm delante de la mano. Si la mano gira 90 grados a la izquierda, ese mismo punto le queda a la **derecha**: −100. Nadie ha tocado el punto.",
    titulo="Visto desde la mano"), md('''
## 3. Arrancar y frenar

Si le mandas ir de un sitio a otro «a la misma velocidad todo el rato», arranca de golpe y frena de golpe. Los dedos, que son como muelles, se quedan temblando.

Una persona no se mueve así. Cuando vas a coger un vaso, tu mano acelera poco a poco, va deprisa por el medio, y frena poco a poco. En 1985, Tamar Flash y Neville Hogan encontraron la curva que mejor lo describe.
'''), *turno('''
`t` va de 0 (sale) a 1 (llega). La parte del camino que lleva hecha es `10 * t**3 - 15 * t**4 + 6 * t**5`.
''', '''def suave(t):
    return ...

comprueba([limpio(respuesta_de(suave, t)) for t in [0.0, 0.5, 1.0]] if hecho(suave, 0.5) else Ellipsis, [0.0, 0.5, 1.0])
listo_2 = listo_1 and hecho(suave, 0.5)
if listo_2:
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 3))
    for nombre, ritmo, color in [("de golpe", lambda t: t, ROJO), ("suave", suave, VERDE)]:
        mesas = Mesas([[LEJOS, LEJOS + 200, LEJOS + 400]])
        ida = mesas.mover([0, 0, 250, 0, 0, 0], segundos=0.6, camino=ritmo, todo=True)[0]
        quieta = mesas.mover(segundos=0.6, todo=True)[0]
        todo = np.concatenate([ida, quieta])
        temblor = np.degrees(todo[:, 7:23] - todo[-1, 7:23])
        t = np.arange(len(todo)) * 0.004
        cuadros[0].plot(t, 1000 * np.gradient(todo[:, 1], 0.004), color=color, label=nombre)
        cuadros[1].plot(t, np.abs(temblor).max(axis=1), color=color)
        print(f"{nombre:<9} al llegar, el dedo que más tiembla se va {con_coma(np.abs(temblor[len(ida):]).max())} grados")
    cuadros[0].set_title("velocidad de la mano (mm por segundo)", fontsize=10)
    cuadros[1].set_title("cuánto se desvían los dedos (grados)", fontsize=10)
    cuadros[0].legend()
    for cuadro in cuadros:
        cuadro.set_xlabel("segundos")
    plt.show()''', [
    '''    return 10 * t**3 - 15 * t**4 + 6 * t**5'''],
    "`10 * t**3 - 15 * t**4 + 6 * t**5`.",
    "Las dos hacen 25 centímetros en seis décimas. La roja sale de golpe y frena de golpe: mira los dos picos de la derecha, uno al salir y otro al llegar. La verde va casi el doble de deprisa por el medio, y al llegar los dedos se le van **seis veces menos**: 0,2 grados contra 1,2. Con un vaso lleno en la mano, esa es la diferencia entre llegar y derramarlo.",
    titulo="Poco a poco"), md('''
**Buen sitio para parar.**
'''), md('''
## 4. A golpes

La mano se acerca en tres tramos: vuela hasta quedarse a 11 cm del vaso, baja, y entra. Puede hacerlo desde cualquier lado. ¿Qué tal si elige el lado al azar?
'''), code('''if listo_2:
    azar = np.random.default_rng(71)
    sitios = sortear_mesas(azar, 128)
    mesas, tocado = acercarse(sitios, azar.uniform(-180, 180, 128), suave)
    print(f"Con dos estorbos y entrando por cualquier lado, toca algo {round(100 * tocado.any(axis=1).mean())} de cada 100 veces")
    mala = np.flatnonzero(tocado.any(axis=1))[0]
    mediapy.show_images({"desde fuera": mesas.mirar(mala), "su ojo": mesas.mirar(mala, "ojo")}, width=330)'''), md('''
Se podría calcular con los planos de la mano. Pero va a aprenderlo ella. Practica con **un** estorbo cada vez, puesto en cualquier sitio, y entrando por cualquier lado. Después de cada intento apunta dos cosas: dónde estaba el estorbo **visto desde ella**, y si lo ha tocado.

Con eso, una red pequeña aprende el **riesgo** de cada sitio, de 0 a 1.
'''), code('''if listo_2:
    empieza = time.time()
    vistos, golpes = practicar(suave, 710, 1536)
    riesgo = Riesgo(vistos, golpes)
    print(f"{len(vistos)} intentos en {round(time.time() - empieza)} segundos. Ha tropezado {round(100 * golpes.mean())} de cada 100 veces")
    delante, izquierda = np.meshgrid(np.linspace(-200, 200, 81), np.linspace(-200, 200, 81))
    mapa = riesgo(np.stack([delante, izquierda], axis=-1))
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 4.4))
    for golpeado, color, nombre in [(0, VERDE, "no lo toca"), (1, ROJO, "lo toca")]:
        cuadros[0].plot(-vistos[golpes == golpeado, 1], vistos[golpes == golpeado, 0], "o", color=color, markersize=2, label=nombre)
    cuadros[1].contourf(-izquierda, delante, mapa, levels=10, cmap="RdYlGn_r", vmin=0, vmax=1)
    esqueleto = Mesas([[LEJOS, LEJOS + 200, LEJOS + 400]], casa=(0, 0, 85, 0, 0, 0))
    mujoco.mj_setState(modelo, datos, esqueleto.fisica[0], FOTO_FIJA)
    mujoco.mj_forward(modelo, datos)
    for dedo in ["if", "mf", "rf", "th"]:
        huesos = [datos.body("palm").xpos] + [datos.body(modelo.body(n).name).xpos for n in range(modelo.nbody) if modelo.body(n).name.startswith(dedo + "_")] + [datos.geom(dedo + "_tip").xpos]
        cuadros[1].plot([-1000 * hueso[1] for hueso in huesos], [1000 * hueso[0] for hueso in huesos], "o-", color="black", linewidth=2, markersize=3)
    for cuadro, titulo in zip(cuadros, ["lo que le ha pasado", "lo que ha aprendido (en negro, los huesos de la mano)"]):
        cuadro.plot(0, 0, "o", color=AZUL, markersize=14)
        cuadro.set_title(titulo, fontsize=10)
        cuadro.set_xlabel("mm hacia la derecha de la mano")
        cuadro.set_ylabel("mm hacia delante")
        cuadro.set_aspect("equal")
        cuadro.set_xlim(-200, 200)
        cuadro.set_ylim(-200, 200)
    cuadros[0].legend(fontsize=8)
    plt.show()'''), md('''
A la izquierda, lo que le ha pasado: 1536 intentos, y más de la tercera parte, golpes. A la derecha, lo que ha sacado en limpio. Lo rojo es donde no puede haber nada.

Fíjate en la **forma**. Por delante está libre: todo lo que queda más allá del vaso no la estorba. Por detrás está todo rojo, porque por ahí **viene** ella. Y por la derecha el rojo llega mucho más lejos que por la izquierda. Los huesos en negro te dicen por qué: a la derecha tiene los dedos, estirados, y a la izquierda, el pulgar, que mira hacia arriba.

Es la silueta de su propio cuerpo al pasar. La ha dibujado ella, a golpes.
'''), md('''
## 5. Elegir por dónde entrar

Ahora hay **dos** estorbos, y practicó con uno. ¿Cuál es el riesgo de tocar alguno? Lo contrario de no tocar ninguno. Y no tocar ninguno es no tocar el primero **y** no tocar el segundo.
'''), *turno('''
`riesgos` tiene un número por estorbo. La probabilidad de librarse de todos es `np.prod(1 - riesgos)`. La de tocar alguno, lo que falta hasta 1: `1 - np.prod(1 - riesgos)`.
''', '''def tocar_alguno(riesgos):
    return ...

prueba = np.array([0.5, 0.5]),
comprueba(limpio(respuesta_de(tocar_alguno, *prueba)) if hecho(tocar_alguno, *prueba) else Ellipsis, 0.75)
listo_3 = listo_2 and hecho(tocar_alguno, *prueba)''', [
    '''    return 1 - np.prod(1 - riesgos)'''],
    "`1 - np.prod(1 - riesgos)`.",
    "Es la misma cuenta que en P6.5, cuando querías ver algo raro «al menos una vez».",
    titulo="Tocar alguno"), *turno('''
Prueba 36 giros **en su cabeza**, y se queda con el de menos riesgo: `giros[np.argmin(riesgos)]`.
''', '''def el_mas_seguro(giros, riesgos):
    return ...

prueba = np.array([-90.0, 0.0, 90.0]), np.array([0.4, 0.9, 0.1])
comprueba(limpio(respuesta_de(el_mas_seguro, *prueba)) if hecho(el_mas_seguro, *prueba) else Ellipsis, 90.0)
listo = listo_3 and hecho(el_mas_seguro, *prueba)
GIROS = np.arange(-180, 180, 10.0)

def pensar(sitios):
    """Para cada mesa, el giro con que entra y el riesgo que cree que corre."""
    elegidos, creidos = [], []
    for vaso, *estorbos in sitios:
        riesgos = np.array([tocar_alguno(np.array([riesgo(desde_la_mano(estorbo, vaso, giro)) for estorbo in estorbos])) for giro in GIROS])
        elegidos.append(el_mas_seguro(GIROS, riesgos))
        creidos.append(riesgos.min())
    return np.array(elegidos), np.array(creidos)

if listo:
    elegidos, creidos = pensar(sitios)
    mesas, tocado = acercarse(sitios, elegidos, suave)
    print(f"Las mismas 128 mesas, pensando antes: toca algo {round(100 * tocado.any(axis=1).mean())} de cada 100 veces")
    print(f"Ella creía que tocaría en {round(100 * creidos.mean())} de cada 100")
    mediapy.show_images({f"entra a {round(elegidos[n])} grados": mesas.mirar(n) for n in [mala, 1, 2]}, width=300)''', [
    '''    return giros[np.argmin(riesgos)]'''],
    "`giros[np.argmin(riesgos)]`.",
    "De 67 golpes de cada 100, a **ninguno**. Con las mismas mesas y la misma mano. Y practicó con un estorbo, no con dos: como el mapa está visto desde la mano, sirve para los que haga falta. Mira también la última línea. Ella creía que no iba a tocar, y acierta: sabe lo que sabe.",
    titulo="El más seguro"), md('''
## 6. Lo que ve la mano

Un vaso está quieto en la mesa. ¿En qué sitio de la **foto** aparece mientras la mano se acerca? Si has entendido lo de los dos sitios, lo puedes calcular: pasas el punto a la mano, y de la mano a la foto, con la cuenta de P2.4.

Vamos a comparar lo que dice la cuenta con lo que ve su ojo.
'''), code('''def azul_en(imagen):
    """El centro de lo azul: columna y fila."""
    rojo, verde, azul = (imagen[:, :, n].astype(int) for n in range(3))
    filas, columnas = np.nonzero((azul > 90) & (rojo * 2 < azul) & (verde * 2 < azul))
    return np.array([columnas.mean(), filas.mean()]) if len(filas) > 20 else np.array([np.nan, np.nan])

if listo:
    mesas, cuenta, foto_dice, tiras = Mesas([[[30, -20], LEJOS, LEJOS + 200]], casa=(-250, 60, 200, -20, 0, 0)), [], [], []
    for paso in range(9):
        imagen = mesas.mirar(0, "ojo")
        ojo = modelo.camera("ojo").id
        visto = datos.cam_xmat[ojo].reshape(3, 3).T @ (np.array([0.030, -0.020, 0.070]) - datos.cam_xpos[ojo])      # desde el ojo: derecha, arriba y hacia atrás
        foco = 180 / np.tan(np.radians(modelo.cam_fovy[ojo] / 2))
        cuenta.append([240 - foco * visto[0] / visto[2], 180 + foco * visto[1] / visto[2]])
        foto_dice.append(azul_en(imagen))
        tiras.append(imagen)
        mesas.mover(np.array([-250, 60, 200, -20, 0, 0]) + (paso + 1) * np.array([23, -9, -13, 2, 0, 0]), segundos=0.3)
    cuenta, foto_dice = np.array(cuenta), np.array(foto_dice)
    plt.figure(figsize=(6, 4))
    plt.imshow(tiras[-1])
    plt.plot(*cuenta.T, "o-", color="white", label="dice la cuenta")
    plt.plot(*foto_dice.T, "x", color="yellow", markersize=9, label="ve su ojo")
    plt.legend()
    plt.axis("off")
    plt.show()
    print(f"La cuenta y el ojo se separan {con_coma(np.linalg.norm(cuenta - foto_dice, axis=1).mean())} píxeles, de media")'''), md('''
La cuenta y el ojo dicen casi lo mismo mientras la mano se acerca: el vaso va bajando por la foto y se hace grande. La cuenta no ha mirado la foto en ningún momento. Solo sabe dónde está el vaso en la mesa y dónde está la mano.

¿Y los píxeles que faltan? La cuenta sigue el **centro** del vaso. El ojo lo mira desde arriba, ve la tapa más grande que la base, y su «centro de lo azul» queda un poco más alto. No es un fallo: son dos cosas distintas. Lo arreglarás en 7.6.
'''), md('''
## 7. La mente del robot

El mapa del apartado 4 es una cosa curiosa. Nadie le ha dicho a la red que tiene cuatro dedos, ni lo largos que son. ¿Qué sabe entonces? Vamos a preguntarle por sitios concretos, y a comparar con lo que pasa de verdad.
'''), code('''if listo:
    sitios_7 = np.array([[LEJOS, LEJOS, LEJOS + 300]] * 6)
    sitios_7[:, 0] = 0
    preguntas = {"donde acaban los dedos": (0, -150), "más allá de los dedos": (0, -190), "detrás de la palma": (-130, 0), "delante del vaso": (110, 0), "a la izquierda, junto al pulgar": (0, 110), "delante de los dedos": (110, -100)}
    print(f"{'un estorbo…':<34} cree que lo toca     de verdad")
    for nombre, sitio in preguntas.items():
        prueba_7 = np.tile(np.array([[0, 0], sitio, LEJOS + 300], float), (24, 1, 1))
        prueba_7[:, 1] += np.random.default_rng(7).normal(0, 4, (24, 2))
        _, tocado = acercarse(prueba_7, np.zeros(24), suave)
        print(f"   {nombre:<34} {round(100 * float(riesgo(np.array(sitio, float)))):>5} de 100 {round(100 * tocado[:, :2].any(axis=1).mean()):>12} de 100")'''), md('''
Acierta en los seis. Sabe que a 150 mm hacia la derecha hay dedos, y que a 190 ya no. Sabe que detrás de la palma está ella. Si le preguntas «¿cómo eres de larga?» no te puede contestar. Pero **actúa** como si lo supiera, y lo ha sacado de tropezar.

En 3.6 le dimos el plano de su cuerpo. En 3.9 notó que un dedo le había cambiado. Aquí ha aprendido algo distinto: no cómo es, sino **cuánto sitio necesita**.
'''), md('''
## 8. Dónde está el aprendizaje

En los pesos de una red de dos números de entrada. Pero lo importante es **qué** números le hemos dado. Si le hubiéramos dado el sitio de los vasos en la mesa y el giro, tendría que aprender lo mismo para cada rincón de la mesa. Al dárselo **visto desde la mano**, todos los rincones son el mismo. Lo que aprende en un sitio le vale en todos.

**Con una persona.** Un bebé tropieza con todo y tira todos los vasos. Luego sabe, sin pensarlo, por qué hueco cabe su cuerpo. En el cerebro hay neuronas que responden a lo que está **cerca de la mano**, y si la mano se mueve, lo que las despierta se mueve con ella. Miran el mundo desde la mano, igual que tu función.

**Dónde falla la comparación.** Al niño le bastan unas decenas de golpes, y mientras crece el mapa se le corrige solo.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Pasar de la mesa a la mano | En todo lo que queda de curso |
| Arrancar y frenar poco a poco | En 7.3 y 7.4, con un vaso lleno |
| El mapa de lo que ocupa | En 8.5, con el brazo entero |
'''), md('''
## 9. Hito 7.1

**Llega sin tocar nada, 95 de cada 100 veces.** 200 mesas nuevas, con el vaso en cualquier sitio y dos estorbos cerca. Y tiene que llegar de verdad: el vaso, a menos de 5 mm del hueco de la mano.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2, 3 y 5")
    fallos = 1
else:
    bien_suave = abs(suave(0.25) - 0.103515625) < 1e-6
    print("Arranca y frena con suavidad:", "sí" if bien_suave else "no  ← mal")
    fallos = fallos + (not bien_suave)
    limpias, llega = 0, 0
    for semilla in [7100, 7101]:
        sitios_h = sortear_mesas(np.random.default_rng(semilla), 100)
        elegidos, _ = pensar(sitios_h)
        mesas, tocado = acercarse(sitios_h, elegidos, suave)
        cerca = np.linalg.norm(mesas.fisica[:, 1:3] * 1000 - mesas.vaso(0)[0][:, :2], axis=1) < 5
        limpias, llega = limpias + np.sum(~tocado.any(axis=1) & cerca), llega + np.sum(cerca)
    print(f"Llega {llega} de 200. Sin tocar nada, {limpias} (hacen falta 190)", "" if limpias >= 190 else "  ← mal")
    fallos = fallos + (limpias < 190)

if fallos == 0:
    print("HITO 7.1 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `for vaso, *estorbos in sitios` | De cada mesa, el primero va a `vaso`, y **todos los demás**, a la lista `estorbos` |
| `np.meshgrid(a, b)` | Todas las parejas de una cuadrícula: sirve para dibujar un mapa |
| `tocado[:, 0] \\| tocado[:, 1]` | Ha tocado lo uno **o** lo otro |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `montar_mesa(medidas)` | Construye la mano con muñeca y un vaso por cada (radio, alto, color) |
| `Mesas(sitios, casa)` | Tantas mesas a la vez como quieras, cada una con sus vasos |
| `mesas.mover(muneca, dedos, segundos, camino)` | Lleva la muñeca (x, y, z, giro, cabeceo, balanceo) y los dedos |
| `mesas.vaso(n)` | Dónde está ese vaso y cuánto está inclinado |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El mapa sale todo del mismo color | Repasa `desde_la_mano`: si no deshace el giro, los golpes caen por todas partes |
| Pensando toca lo mismo que al azar | En `el_mas_seguro`, `argmin`, no `argmax` |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Marco de referencia | Desde dónde y hacia dónde se mide: la mesa, la mano, el ojo |
| Grados de libertad | De cuántas maneras distintas se puede mover algo. La muñeca, 6 |
| Tirón mínimo (*minimum jerk*) | La curva que arranca y frena con más suavidad |

**Sigue en C7.1**, el cuaderno de ciencia: cómo se encadenan los sitios, de la mesa a la mano y de la mano al ojo.
''')]
