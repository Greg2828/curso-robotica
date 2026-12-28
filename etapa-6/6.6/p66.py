"""El cuaderno P6.6: girar un cubo sobre la palma, con un baile que se corrige mirando y una dificultad que sube sola. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun6 import GIRO, PALMA, VARIADAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- El ojo, en pequeño: fotos de 160 x 120 y una red que las lee ---
from torch import nn
chico = mujoco.Renderer(modelo, height=120, width=160)
chico.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False

def fotos_de(manos):
    """Una foto pequeña de cada mano, desde su ojo."""
    todas = []
    for estado in manos.fisica:
        mujoco.mj_setState(modelo, datos, estado, FOTO_FIJA)
        mujoco.mj_forward(modelo, datos)
        chico.update_scene(datos, camara)
        todas.append(chico.render()[40:].copy())
    return np.array(todas)

class OjoQueLee:
    """Una red convolucional, como la de P3.8. Entra la foto y salen los cuatro números que mira el baile."""
    def __init__(self, fotos, verdad, vueltas=12):
        torch.manual_seed(0)
        self.red = nn.Sequential(nn.Conv2d(3, 16, 5, 2, 2), nn.ReLU(), nn.Conv2d(16, 24, 5, 2, 2), nn.ReLU(), nn.Conv2d(24, 32, 3, 2, 1), nn.ReLU(),
                                 nn.Flatten(), nn.Linear(32 * 10 * 20, 64), nn.ReLU(), nn.Linear(64, 4))
        ajusta, fotos, verdad = torch.optim.Adam(self.red.parameters(), lr=1e-3), self.preparar(fotos), torch.tensor(verdad, dtype=torch.float32)
        for vuelta in range(vueltas):
            for unas in torch.randperm(len(fotos)).split(64):
                error = ((self.red(fotos[unas]) - verdad[unas]) ** 2).mean()
                ajusta.zero_grad()
                error.backward()
                ajusta.step()

    def preparar(self, fotos):
        return torch.tensor(fotos, dtype=torch.float32).permute(0, 3, 1, 2) / 255 - 0.5

    def leer(self, fotos):
        with torch.no_grad():
            return self.red(self.preparar(fotos)).numpy()

# --- Un baile a medias: los 112 números que había aprendido la Raspberry del curso con este mismo programa, tras unos diez minutos ---
A_MEDIAS = np.array([
    52.9, 2.8, 42.5, 66.2, 53.6, 5.1, 37.7, 21.5, 52.6, 2.2, 31.8, 27.2, 68.5, 31.8, 43.2, 30.8,
    -29.4, -1.1, -11.9, 9.8, -3.6, -4.1, 22.5, -7.0, 9.8, 0.9, 0.4, -8.9, 29.0, -8.9, 7.2, 11.1,
    8.4, 13.5, -2.7, 22.9, -23.5, -1.5, -16.5, -15.1, -0.4, -2.5, -15.7, -2.3, 13.4, 2.1, -41.5, 13.0,
    -4.8, -4.4, -3.5, -0.9, -7.8, 1.4, 5.8, -3.6, 2.6, -0.5, 7.4, 2.1, -1.2, -5.7, -3.1, -1.6,
    0.0, -13.1, 0.5, 4.4, 0.8, -5.6, 1.9, 1.8, 0.7, -1.7, -5.6, 1.0, -1.3, -6.1, 1.7, -4.2,
    -5.4, 6.6, -0.9, 0.2, -1.8, 5.7, 4.3, -2.2, 0.6, 5.9, 3.0, -7.2, -4.0, -6.5, -3.6, -2.3,
    3.8, 0.2, 0.2, 2.0, 3.1, -6.5, 3.1, 0.7, -1.0, -3.8, -5.1, -2.0, 1.0, -0.8, 6.9, -4.1,
])

print("Taller listo.")
'''

P = [md(r'''
# P6.6 · Una vuelta entera

**Etapa 6, sujeta. Cuaderno de práctica.** Va después de C6.5.

## Qué vas a hacer hoy

Pon un dado sobre la palma y dale una vuelta entera **con los dedos de esa mano**, sin ayudarte con la otra. Cuesta. Los dedos empujan, sueltan, vuelven y empujan otra vez, y el dado no puede escaparse.

Es de lo más difícil que hace una mano. Hoy lo va a aprender la tuya, desde cero:

1. Le darás una manera de moverse que se **repite**: un baile.
2. Le abrirás los ojos: corregirá cada paso según dónde esté el cubo.
3. Empezará por dos segundos. Cuando le salga, un poco más. Y cuando se atasque, la ayudarás a salir del atasco.
4. Verás si es capaz de hacerlo con lo que ve **su** ojo, y qué pasa si se lo tapas.

Hay cinco «✏ Tu turno». Calcula dos horas y media. Hay una celda que tarda unos diez minutos: es cuando aprende.
'''), recuerda([
    ("¿Qué hace el seno de un ángulo que no para de crecer?", "Sube y baja, siempre igual: es un vaivén (C1.4)."),
    ("¿Qué hacía la nube que se encoge?", "Probar muchas, quedarse con las mejores y volver a probar alrededor (P6.1)."),
    ("¿Se aprende algo si el premio no llega nunca?", "No. Hay que pedir algo que salga a veces (P5.10)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + PALMA + VARIADAS + GIRO + EXTRA, True), md('''
## 2. Un baile

Para girar el cubo, los dedos tienen que hacer lo mismo una y otra vez. Así que no vamos a buscar una postura, sino un **vaivén**. Cada motor tiene tres números:

- `centro`: alrededor de qué ángulo se mueve.
- `seno` y `coseno`: cuánto va y viene, y **cuándo**. Con uno, está en medio al empezar el compás; con el otro, en una punta. Mezclándolos sale cualquier momento intermedio.

Un compás dura un segundo. En ese segundo, `angulo` va de 0 a una vuelta entera.
'''), *turno('''
La orden de cada motor es el centro, más la parte de seno, más la de coseno: `centro + seno * np.sin(angulo) + coseno * np.cos(angulo)`.
''', '''def el_baile(centro, seno, coseno, angulo):
    return ...

comprueba([limpio(respuesta_de(el_baile, 40.0, 10.0, 5.0, a)) for a in [0.0, np.pi / 2, np.pi]] if hecho(el_baile, 40.0, 10.0, 5.0, 0.0) else Ellipsis, [45.0, 50.0, 35.0])
listo_1 = hecho(el_baile, 40.0, 10.0, 5.0, 0.0)
if listo_1:
    angulos = np.linspace(0, 4 * np.pi, 200)
    plt.figure(figsize=(8, 2.8))
    for seno, coseno, color in [(20, 0, ROJO), (0, 20, AZUL), (14, 14, VERDE)]:
        plt.plot(angulos / (2 * np.pi), el_baile(40, seno, coseno, angulos), color=color, label=f"seno {seno}, coseno {coseno}")
    plt.xlabel("compases (segundos)")
    plt.ylabel("orden (grados)")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return centro + seno * np.sin(angulo) + coseno * np.cos(angulo)'''],
    "`centro + seno * np.sin(angulo) + coseno * np.cos(angulo)`.",
    "Los tres van y vienen lo mismo, 20 grados, y con el mismo ritmo. Solo cambia **cuándo**. Eso es lo importante en un baile de cuatro dedos: que unos empujen mientras otros vuelven.",
    titulo="Ir y venir"), md('''
## 3. Con los ojos abiertos

Un baile a ciegas va siempre igual, pase lo que pase con el cubo. Si el cubo se va hacia un lado, los dedos siguen a lo suyo, y se cae.

Vamos a dejarle **mirar**. Diez veces por segundo recibe cuatro números: a cuántos centímetros está el cubo del centro (hacia los dedos y de lado), y cómo está girado (con seno y coseno, que son dos). Y cada motor tiene cuatro **correcciones**, una por cada número: cuántos grados se mueve por cada unidad de lo que ve.

Es la primera red de C3.4, sin doblar nada: 16 motores por 4 números, 64 pesos.
'''), *turno('''
`correcciones` es una tabla de 16 × 4, y `mirada`, una lista de 4. Multiplica la tabla por la lista, como en C3.6: `correcciones @ mirada`. Salen 16 números, uno por motor.
''', '''def corregir(correcciones, mirada):
    return ...

prueba = np.array([[1.0, 0, 0, 0], [0, -2.0, 0, 3.0]]), np.array([5.0, 1.0, 0.0, 1.0])
comprueba(numeros(respuesta_de(corregir, *prueba)) if hecho(corregir, *prueba) else Ellipsis, [5.0, 1.0])
listo_2 = listo_1 and hecho(corregir, *prueba)
if listo_2:
    novata = Baile(np.append(SUELTA, 10 * np.random.default_rng(3).normal(size=96)))
    giros, siguen = bailar([novata] * 64, 4, 0)
    print(f"Un baile inventado al azar: en 4 segundos gira el cubo {round(np.median(giros[:, -1]))} grados, y se le escapa a {round(100 * np.mean(~siguen[:, -1]))} de cada 100")''', [
    '''    return correcciones @ mirada'''],
    "`correcciones @ mirada`.",
    "Al azar no sirve, claro. Son 112 números: 16 centros, 32 del vaivén y 64 correcciones. Nadie sabría ponerlos a mano. Que los busque ella.",
    titulo="Lo que ve, por lo que pesa"), md('''
## 4. La nota

¿Qué premiamos? Girar. Pero si solo premias girar, aprende a dar un tortazo: el cubo sale volando, girando muy deprisa. Lo viste en P5.10. Así que quien lo pierde se queda con **la mitad**.
'''), *turno('''
Si aguanta, la nota son los grados que ha girado. Si no, la mitad: `np.where(aguanta, giro, giro / 2)`.
''', '''def nota(giro, aguanta):
    return ...

prueba = np.array([100.0, 100.0, 300.0]), np.array([True, False, False])
comprueba(numeros(respuesta_de(nota, *prueba)) if hecho(nota, *prueba) else Ellipsis, [100.0, 50.0, 150.0])
listo_3 = listo_2 and hecho(nota, *prueba)''', [
    '''    return np.where(aguanta, giro, giro / 2)'''],
    "`np.where(aguanta, giro, giro / 2)`.",
    "Fíjate en el tercero: ha perdido el cubo, y aun así saca más que el primero, porque había girado 300 grados antes. ¿Está mal? Al principio, no: interesa que se atreva. Cuando ya gire, lo que le quedará por ganar será no perderlo.",
    titulo="La mitad, si se cae"), md('''
## 5. Un poco más cada vez

Una vuelta entera le va a costar unos 9 segundos. Si le pides 12 segundos el primer día, se le cae siempre, y todas las notas son igual de malas. Empezamos por **2**, y le pedimos una cuarta parte más cuando esté preparada.

¿Y cómo se sabe que está preparada? Lo primero que se le ocurre a cualquiera es mirar si **aguanta** el cubo. Lo probamos así, y salió fatal: dio la vuelta 2 de cada 100 veces. Piensa por qué. La manera más fácil de no perder un cubo es **no moverlo**. Aguantaba muy bien, le pedíamos más tiempo, y llegó a los 12 segundos sin saber girar. Así que miramos otra cosa: a qué **velocidad** gira.
'''), *turno('''
`giro` son los grados que giran de media. Si van a más de 10 grados por segundo, los segundos crecen una cuarta parte, sin pasar de 12: `min(12, segundos * 1.25)`. Si no, se quedan igual. En una línea: `min(12, segundos * 1.25) if giro / segundos > 10 else segundos`.
''', '''def cuanto_pedir(segundos, giro):
    return ...

comprueba([limpio(respuesta_de(cuanto_pedir, s, a)) for s, a in [(2, 40), (2, 10), (11, 400)]] if hecho(cuanto_pedir, 2, 40) else Ellipsis, [2.5, 2.0, 12.0])
listo_4 = listo_3 and hecho(cuanto_pedir, 2, 40)

def aprender_a_girar(semilla, vueltas, centro=None, abre=None, segundos=2.0):
    """La nube de siempre, con 112 números. En cada vuelta prueba 128 bailes, y se queda con los 16 mejores.
    Sin `centro`, desde cero. Con `centro` y `abre`, sigue desde ese baile, con la nube otra vez abierta."""
    azar, historia = np.random.default_rng(semilla), []
    if centro is None:
        centro = np.append(SUELTA, np.zeros(96))
        ancho = np.concatenate([[20, 8, 20, 20] * 3 + [25] * 4, ([15, 8, 15, 15] * 3 + [15] * 4) * 2, [5] * 64]).astype(float)
    else:
        ancho = np.concatenate([np.full(48, abre), np.full(64, 0.4 * abre)])
    for vuelta in range(vueltas):
        pruebas = centro + ancho * azar.normal(size=(128, 112))
        giros, siguen = bailar([Baile(p) for p in pruebas], segundos, 1000 * semilla + vuelta)
        giro, aguanta = giros[:, -1], siguen[:, -1]
        notas = nota(giro, aguanta) + 30 * siguen.mean(axis=1)                     # y un poco por el tiempo que lo ha tenido
        mejores = pruebas[np.argsort(-notas)[:16]]
        centro = 0.3 * centro + 0.7 * mejores.mean(axis=0)
        ancho = np.maximum(0.3 * ancho + 0.7 * mejores.std(axis=0), 1.5)
        historia.append((segundos, giro.mean(), aguanta.mean()))
        if vuelta % 5 == 4:
            print(f"   vuelta {vuelta + 1:>2}: {con_coma(segundos):>4} segundos. Giran {round(giro.mean()):>3} grados, y aguantan {round(100 * aguanta.mean()):>3} de cada 100")
        segundos = cuanto_pedir(segundos, giro.mean())
    return Baile(centro), np.array(historia)

def vueltas_enteras(baile, semilla=99):
    """De cada 100 cubos nuevos, a cuántos les da la vuelta entera en 12 segundos."""
    return round(100 * np.mean(bailar([baile] * 100, 12, semilla)[0][:, -1] >= 360))

def ensenar(historia):
    fig, cuadros = plt.subplots(1, 3, figsize=(12, 2.8))
    for cuadro, columna, titulo, color in zip(cuadros, range(3), ["segundos que le pedimos", "grados por segundo", "de cada 100, aguantan"], [GRIS, VERDE, AZUL]):
        cuadro.plot(historia[:, 1] / historia[:, 0] if columna == 1 else historia[:, columna] * (100 if columna == 2 else 1), color=color, linewidth=2)
        cuadro.set_title(titulo, fontsize=10)
        cuadro.set_xlabel("vuelta")
    plt.show()

if listo_4:
    empieza = time.time()
    print("Desde cero:")
    novata, historia = aprender_a_girar(1, 30)
    print(f"Ha tardado {con_coma((time.time() - empieza) / 60)} minutos. Da la vuelta entera a {vueltas_enteras(novata)} de cada 100 cubos")
    ensenar(historia)''', [
    '''    return min(12, segundos * 1.25) if giro / segundos > 10 else segundos'''],
    "`min(12, segundos * 1.25) if giro / segundos > 10 else segundos`.",
    """Durante diez vueltas, nada: ni un grado. Luego 10, 23, 36, 67. Va a más, y le pedimos más segundos en cuanto coge velocidad: de 2 pasa a 6.

Pero de la vuelta entera, ninguna de cada 100. Es normal: solo lleva un minuto practicando. Le hace falta mucho más rato.""",
    titulo="Una cuarta parte más"), md('''
### El hoyo

Para no tenerte esperando, aquí tienes un baile **a medias**: el que había aprendido la Raspberry del curso, con este mismo programa, después de unos diez minutos.

Y ahí se quedó atascada. ¿Por qué? Piensa en la nube de pruebas. En cada vuelta se queda con los mejores, y la nube se va haciendo **más pequeña**. Es lo que queremos, para afinar. Pero si se cierra demasiado pronto, todas las pruebas son casi iguales, y ya no descubre nada. Está en el fondo de un hoyo y solo ve sus paredes.

El remedio: **volver a abrir la nube**. Parte de lo que ya sabe, y que vuelva a hacer pruebas atrevidas. Lo hacemos dos veces, y la segunda, un poco menos. Esta es la celda larga.
'''), code('''if listo_4:
    empieza = time.time()
    print(f"El baile a medias da la vuelta entera a {vueltas_enteras(Baile(A_MEDIAS))} de cada 100")
    bailarina, historia = aprender_a_girar(2, 20, A_MEDIAS, abre=8, segundos=12.0)
    print(f"Tras abrir la nube una vez: {vueltas_enteras(bailarina)} de cada 100")
    bailarina, mas_historia = aprender_a_girar(102, 20, bailarina.numeros, abre=6, segundos=12.0)
    print(f"Tras abrirla otra vez: {vueltas_enteras(bailarina)} de cada 100. Ha tardado {round((time.time() - empieza) / 60)} minutos")
    ensenar(np.concatenate([historia, mas_historia]))'''), md('''
De 20 a 88, y de 88 a 95 de cada 100.

Mira la gráfica de en medio. En la vuelta 20 hay un bajón: es cuando se abre la nube por segunda vez. Al hacer pruebas más raras, de repente gira menos y se le cae más. Y a las diez vueltas ya va más deprisa que antes. **Para mejorar ha tenido que empeorar un rato.** A quien aprende a nadar otro estilo le pasa lo mismo.

Y no se ha parado en la vuelta entera, que era lo que pedíamos: la media de sus pruebas pasa de una vuelta y media.

Míralo. A la izquierda, desde fuera. A la derecha, lo que ve su ojo.
'''), code('''if listo_4:
    pelicula = {"desde fuera": [], "su ojo": []}
    def filmar(instante, manos):
        pelicula["desde fuera"].append(manos.mirar(0, "fuera"))
        pelicula["su ojo"].append(manos.mirar(0))
    giros, siguen = bailar([bailarina], 12, 661, al_mirar=filmar)
    mediapy.show_videos(pelicula, fps=10, width=330)
    print(f"Ha girado {round(giros[0, -1])} grados en 12 segundos:", "sin perderlo" if siguen[0, -1] else "y se le ha escapado")'''), md('''
**Buen sitio para parar.**
'''), md('''
## 6. Lo que ve la mano

Hasta aquí hemos hecho una trampa. Los cuatro números que mira se los da el simulador, exactos. ¿Podría sacarlos de **su foto**?

Hace falta que alguien la enseñe a leer. La ponemos a bailar, y en cada mirada guardamos dos cosas: la foto y la verdad. Con eso, una red como la de P3.8 aprende a pasar de una a otra.
'''), *turno('''
La red contesta el giro con un seno y un coseno. Para volver a grados: `np.degrees(np.arctan2(seno, coseno)) / 4`. (Se divide entre 4 porque ese reloj da cuatro vueltas por cada una del cubo.)
''', '''def a_grados(seno, coseno):
    return ...

comprueba([limpio(respuesta_de(a_grados, *par), 1) for par in [(0.0, 1.0), (1.0, 0.0), (-1.0, 0.0)]] if hecho(a_grados, 0.0, 1.0) else Ellipsis, [0.0, 22.5, -22.5])
listo = listo_4 and hecho(a_grados, 0.0, 1.0)
if listo:
    empieza, album = time.time(), {"fotos": [], "verdad": []}
    def apuntar(instante, manos):
        cubo, girado, inclinado = como_esta(manos)
        dentro = (np.linalg.norm(cubo, axis=1) < 40) & (inclinado < 45)
        album["fotos"].append(fotos_de(manos)[dentro])
        album["verdad"].append(en_cuatro_numeros(cubo, girado)[dentro])
    azar = np.random.default_rng(6)
    bailar([Baile(bailarina.numeros + 2 * azar.normal(size=112)) for mano in range(24)], 10, 600, al_mirar=apuntar)
    fotos, verdad = np.concatenate(album["fotos"]), np.concatenate(album["verdad"])
    ojo = OjoQueLee(fotos[:-400], verdad[:-400])
    dice = ojo.leer(fotos[-400:])
    falla_sitio = 10 * np.linalg.norm(dice[:, :2] - verdad[-400:, :2], axis=1).mean()
    falla_giro = np.abs(camino_corto(a_grados(verdad[-400:, 2], verdad[-400:, 3]), a_grados(dice[:, 2], dice[:, 3]))).mean()
    print(f"{len(fotos)} fotos, y {round(time.time() - empieza)} segundos. Falla {con_coma(falla_sitio)} milímetros en el sitio y {con_coma(falla_giro)} grados en el giro")
    mediapy.show_images({f"dice {round(float(a_grados(dice[n, 2], dice[n, 3])))}, son {round(float(a_grados(verdad[n - 400, 2], verdad[n - 400, 3])))}": fotos[n - 400] for n in [10, 120, 230, 340]}, width=220)''', [
    '''    return np.degrees(np.arctan2(seno, coseno)) / 4'''],
    "`np.degrees(np.arctan2(seno, coseno)) / 4`.",
    """Falla 2 milímetros en el sitio y unos 5 grados en el giro. No es perfecto, y las fotos tampoco lo ponen fácil: los dedos tapan medio cubo casi siempre.

Fíjate en de dónde salen las fotos: de **ella misma bailando**, con el baile un poco cambiado cada vez. Aprende a leer justo lo que va a ver.""",
    titulo="Del reloj a los grados"), md('''
Y ahora, la prueba buena: que baile **mirando por su ojo**, sin que nadie le chive nada. La comparamos con la que lo sabe todo y con una que baila con los ojos cerrados.
'''), code('''if listo:
    ultima = {}
    def mira_su_foto(cubo, girado):
        return ojo.leer(ultima["fotos"]) if "fotos" in ultima else en_cuatro_numeros(cubo, girado)
    def hacer_la_foto(instante, manos):
        ultima["fotos"] = fotos_de(manos)
    print("                          vuelta entera     grados en 12 s")
    for nombre, mira, al_mirar in [("sabe la verdad", en_cuatro_numeros, None), ("mira por su ojo", mira_su_foto, hacer_la_foto), ("con los ojos cerrados", lambda cubo, girado: np.zeros((len(cubo), 4)), None)]:
        giros, _ = bailar([bailarina] * 40, 12, 660, mira=mira, al_mirar=al_mirar)
        print(f"{nombre:<24} {round(100 * np.mean(giros[:, -1] >= 360)):>4} de cada 100 {round(np.median(giros[:, -1])):>12}")'''), md('''
Mirando por su propio ojo da la vuelta entera a 92 de cada 100, casi igual que cuando le chivábamos la verdad (95). La diferencia, con 40 cubos, es de uno: puede ser suerte.

Y con los ojos cerrados, 28. El baile solo no basta. Cada cubo se va un poco hacia su lado, y si nadie lo corrige, acaba en el suelo.
'''), md('''
## 7. La mente del robot

Son 64 correcciones. ¿Cuáles importan? Le vamos a tapar **una** cosa cada vez, y a mirar qué le pasa.
'''), code('''if listo:
    print("                                     vuelta entera     lo pierden")
    for nombre, tapado in [("lo ve todo", []), ("no ve si se va hacia los dedos", [0]), ("no ve si se va de lado", [1]), ("no ve cómo está girado", [2, 3])]:
        abierto = np.array([0.0 if n in tapado else 1.0 for n in range(4)])
        giros, siguen = bailar([bailarina] * 100, 12, 670, mira=lambda cubo, girado: abierto * en_cuatro_numeros(cubo, girado))
        print(f"{nombre:<36} {round(100 * np.mean(giros[:, -1] >= 360)):>3} de cada 100 {round(100 * np.mean(~siguen[:, -1])):>8} de cada 100")
    plt.figure(figsize=(11, 2.4))
    plt.imshow(bailarina.correcciones.T, cmap="RdBu", vmin=-15, vmax=15, aspect="auto")
    plt.yticks(range(4), ["hacia los dedos", "de lado", "giro (seno)", "giro (coseno)"], fontsize=8)
    plt.xticks(range(16), [f"{dedo} {n}" for dedo in ["índice", "corazón", "anular", "pulgar"] for n in range(1, 5)], rotation=60, ha="right", fontsize=8)
    plt.colorbar(label="grados")
    plt.grid(False)
    plt.show()'''), md('''
Aquí hay una sorpresa. Le tapamos cómo está girado el cubo… y **no pierde nada**: 100 de cada 100. ¡Y se trata justo de girarlo!

Lo que de verdad mira es **dónde** está. Si no ve que se va hacia los dedos, baja a 55. Si no ve que se va de lado, a 66, y se le caen 48 de cada 100. El giro lo pone el baile, que se repite solo. Los ojos sirven para que el cubo no se escape.

Y ojo con el dibujo de abajo. En las filas del giro también hay colores fuertes. Si solo mirásemos los números, diríamos que el giro le importa mucho. Un número grande no demuestra que haga falta. Para saberlo hay que **quitarlo y ver qué pasa**, como hemos hecho. En 6.8 lo harás a fondo.

Que no lo use no quiere decir que no sirva para nada: para **parar** en una postura exacta sí le hará falta. Eso es 6.7.
'''), md('''
## 8. Dónde está el aprendizaje

Nadie le ha dicho «empuja con el índice y sujeta con el pulgar». Le hemos dado una forma de moverse que se repite, unos ojos y una nota, y le hemos ido pidiendo un poco más. Los 112 números los ha puesto ella.

Las tres cosas son una **ayuda** nuestra, y conviene decirlo. El compás de un segundo lo hemos elegido nosotros. En 5.6, la red decidía cada paso sin que nadie le hablara de compases, y aquí habría hecho falta una tarjeta gráfica y horas.

**Con una persona.** Andar, masticar o nadar también son vaivenes, y tampoco los calculas paso a paso. En la médula hay grupos de neuronas que marcan el compás sin ayuda del cerebro; el cerebro corrige con lo que ve. Un gato puede mover las patas al paso con la médula sola. Es el mismo reparto: baile y correcciones.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Pedir un poco más cada vez | En 7.2, 8.4 y casi todos los entrenamientos largos |
| Una red que lee la foto y otra que decide | En 7.7, donde una enseña a la otra |
| Taparle cosas para ver en qué se apoya | En 6.8 |
'''), md('''
## 9. Hito 6.6

**Una vuelta completa, 8 de cada 10 veces.** Cien cubos nuevos, colocados de cualquier manera, y 12 segundos. Cuenta si da la vuelta entera **antes** de escaparse o volcarse.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 6")
    fallos = 1
else:
    pedido = [cuanto_pedir(4, 100), cuanto_pedir(4, 40), cuanto_pedir(12, 400)]
    sube_bien = np.allclose(pedido, [5, 4, 12])
    print("La dificultad sube cuando toca, y solo entonces:", "sí" if sube_bien else "no  ← mal")
    fallos = fallos + (not sube_bien)
    giros, siguen = bailar([bailarina] * 100, 12, 6600)
    vueltas = int(np.sum(giros[:, -1] >= 360))
    print(f"Dan la vuelta entera {vueltas} de 100 (hacen falta 80)", "" if vueltas >= 80 else "  ← mal")
    fallos = fallos + (vueltas < 80)

if fallos == 0:
    print("HITO 6.6 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `[bailarina] * 100` | Una lista con el mismo baile cien veces: cien manos iguales |
| `pruebas[np.argsort(-notas)[:16]]` | Los 16 bailes con mejor nota |
| `al_mirar=apuntar` | Una función que se llama en cada mirada, para guardar la foto |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `Baile(numeros)` | Reparte los 112 números: centro, seno, coseno y correcciones |
| `bailar(bailes, segundos, semilla)` | Una mano por baile. Devuelve los grados girados y si sigue en la palma, en cada mirada |
| `como_esta(manos)` | Dónde está el cubo, cuánto ha girado y cuánto está inclinado |
| `OjoQueLee` | La red que pasa de la foto a los cuatro números |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Se queda en 2 segundos | Repasa `cuanto_pedir`: tiene que crecer si giran a **más** de 10 grados por segundo |
| Aguanta, pero no gira | Repasa `nota`: ¿estás premiando `giro`? |
| El hito se queda en 70 y pico | Aprender tiene su suerte. Abre la nube una tercera vez: `aprender_a_girar(3, 20, bailarina.numeros, abre=6, segundos=12.0)`, y mira si mejora con **otros** cubos: `vueltas_enteras(bailarina)`. Elegir con los cubos del hito sería hacer trampa (C5.8) |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Manipulación en la mano | Mover un objeto dentro de la mano, sin apoyarlo. *In-hand manipulation* |
| Generador de compás | Algo que marca un vaivén por sí solo. En los animales, en la médula |
| Dificultad creciente | Pedir un poco más cuando ya sale (*curriculum*) |

**Sigue en C6.6**, el cuaderno de ciencia: cómo se dice con números que algo está girado.
''')]
