"""El cuaderno P4.6: un mapa interior de dos números que predice el contacto antes de que ocurra. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno: una pelota que aparece delante de los dedos, y una mano que se cierra ---
import os
torch.set_num_threads(min(4, os.cpu_count()))
LOS_TRES = ["indice", "corazon", "anular"]
COLOR = {"indice": "#e00000", "corazon": "#00a000", "anular": "#d000c0", "ninguno": "#9aa3a8"}
CERRADO = np.array([75, 0, 55, 40])
PULGAR = np.array([10, 20, 10, 0])
SIN_PELOTA = np.array([80.0, 37.0, -500.0])                  # debajo del suelo, donde ni se ve ni se toca
NUNCA = 9.0                                                  # el cierre que apuntamos cuando una yema no llega a tocar

def con_pelota(plano):
    pelota = plano.worldbody.add_body(name="pelota", pos=[0.1, 0, 0.195], mocap=True)
    pelota.add_geom(name="pelota", type=mujoco.mjtGeom.mjGEOM_SPHERE, size=[0.014, 0, 0], rgba=[0.05, 0.15, 1, 1],
                    priority=2, friction=[0.3, 0.005, 0.0001], solref=[0.01, 1])

montar_tacto(con_pelota)
afinar(1.0, FRENOS_BUENOS)                                   # dedos blandos, como en P4.5
OJITO = mujoco.Renderer(modelo, 120, 160)
OJITO.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
OJITO.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False

def sitio_al_azar(azar):
    """Un sitio para la pelota, en milímetros: hacia delante, hacia el meñique y la altura, que es siempre la misma."""
    return np.array([azar.uniform(45, 115), azar.uniform(-28, 100), 195.0])

def presentar(sitio, pulgar=PULGAR):
    """La mano abierta y la pelota en su sitio. Devuelve lo que ve el ojo al fijarse en el hueco de delante
    de los dedos: un trozo de la foto, de 64 x 48 puntos grises."""
    mujoco.mj_resetData(modelo, datos)
    postura = np.concatenate([np.zeros(12), pulgar])
    datos.qpos[:16] = np.radians(postura)
    mandar(postura)
    datos.mocap_pos[0] = np.array(sitio) / 1000
    mujoco.mj_step(modelo, datos, nstep=50)
    OJITO.update_scene(datos, camera="ojo")
    return OJITO.render()[5:53, 31:95].mean(axis=2).astype(np.float32)

def cerrar_la_mano(pulgar=PULGAR, fotos=None):
    """Cierra los tres dedos a la vez, de 0 (abiertos) a 1 (cerrados), en seis décimas de segundo.
    Devuelve en qué punto del cierre ha notado algo cada yema, o NUNCA."""
    toques = np.full(3, NUNCA)
    for paso in range(1, 51):
        mandar(np.concatenate([np.tile(CERRADO * paso / 50, 3), pulgar]))
        mujoco.mj_step(modelo, datos, nstep=6)
        toques = np.where((toques == NUNCA) & (newtons()[:3] > 0.05), paso / 50, toques)
        if fotos is not None and paso % 2 == 0:
            fotos.append(foto())
    return toques

def jugar(cuantas, semilla):
    """Tantos intentos: mirar, cerrar y apuntar. Devuelve las fotos, los toques y (solo para examinar) dónde estaba la pelota."""
    azar, fotos, toques, sitios = np.random.default_rng(semilla), [], [], []
    for intento in range(cuantas):
        sitio, pulgar = sitio_al_azar(azar), PULGAR + azar.uniform(-10, 30, 4)
        if azar.random() < 0.1:
            sitio = SIN_PELOTA                                             # uno de cada diez intentos, sin pelota
        fotos.append(presentar(sitio, pulgar))
        toques.append(cerrar_la_mano(pulgar))
        sitios.append(sitio)
    return np.array(fotos), np.array(toques), np.array(sitios)

class MapaInterior:
    """Junta las dos mitades de la red, las entrena y contesta. construir(numeros) devuelve las dos mitades."""
    def __init__(self, construir, numeros, fotos, toques, etiquetar, vueltas=18, semilla=0):
        torch.manual_seed(semilla)
        self.media, self.desv = torch.tensor(fotos.mean(axis=0)), float(fotos.std())
        self.ojos, self.imaginar = construir(numeros)
        entran, toques = self.preparar(fotos), torch.tensor(toques, dtype=torch.float32)
        optimizador = torch.optim.Adam([*self.ojos.parameters(), *self.imaginar.parameters()], lr=0.003)
        for vuelta in range(vueltas):
            if vuelta == int(0.7 * vueltas):
                optimizador.param_groups[0]["lr"] = 0.0005
            for lote in torch.randperm(len(fotos)).split(32):
                optimizador.zero_grad()
                mapa = self.ojos(entran[lote]).expand(12, -1, -1)                     # a cada foto se le hacen doce preguntas
                cierres = torch.rand(12, len(lote), 3)
                respuesta = self.imaginar(torch.cat([mapa, (cierres - 0.5) * 3], dim=2))
                ((respuesta - etiquetar(toques[lote], cierres).float()) ** 2).mean().backward()
                optimizador.step()

    def preparar(self, fotos):
        return ((torch.tensor(np.array(fotos, np.float32)) - self.media) / self.desv)[:, None]

    def mapa(self, fotos):
        """De cada foto, sus números de dentro."""
        with torch.no_grad():
            return self.ojos(self.preparar(fotos)).numpy()

    def desde(self, mapa, cierres):
        """De los números de dentro y un cierre por dedo, la probabilidad de que cada yema toque."""
        with torch.no_grad():
            juntos = np.column_stack([mapa, (np.array(cierres) - 0.5) * 3])
            return self.imaginar(torch.tensor(juntos, dtype=torch.float32)).numpy()

    def predecir(self, fotos, cierres):
        return self.desde(self.mapa(fotos), cierres)

print("Taller listo. Hilos:", torch.get_num_threads())
'''

P = [md(r'''
# P4.6 · Antes de tocar

**Etapa 4, se toca. Cuaderno de práctica.** Va después de C4.5. Es el último de la etapa.

## Qué vas a hacer hoy

Alarga la mano hacia una taza. Antes de rozarla ya sabes **qué dedo** la va a tocar, y más o menos cuándo. Si el dedo pasara de largo, te sobresaltarías. Llevas dentro algo que va por delante de tus sentidos.

Hoy la mano va a formar eso mismo:

1. Verá una pelota, se cerrará y apuntará qué yema la nota, y en qué momento. Mil doscientas veces.
2. Una red resumirá cada foto en **dos números**, y con ellos predecirá el tacto **antes** de moverse.
3. Abrirás esos dos números para ver qué hay. Es un **mapa**, y no es el que esperas.

Hay cinco «✏ Tu turno». Calcula unas dos horas. Hay varias esperas, la más larga de un minuto; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué hace una red convolucional?", "Pasea pequeños detectores por la foto, y con lo que encuentran contesta (P3.8)."),
    ("¿Cómo se mira dentro de una red sin engañarse?", "Comparando con controles: por ejemplo, la misma red recién nacida (P3.10)."),
    ("¿Quién sabe si se está tocando algo, el ojo o el tacto?", "El tacto. Al ojo se le escapa el fondo (P4.3)."),
]), md('''
## 1. Preparar el taller

Una pelota azul aparece en un sitio distinto cada vez, flotando delante de los dedos. Los dedos van blandos, como aprendiste en P4.5.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + EXTRA, True), md('''
## 2. El juego: mirar, cerrar y apuntar

Así es un intento. La mano mira **una vez**, con los dedos abiertos, y luego se cierra a ciegas. Fija la vista en el hueco que tiene delante, como harías tú. Llamaremos **cierre** a cuánto van cerrados los dedos: 0, abiertos; 1, cerrados del todo.
'''), code('''presentar([80, 10, 195])
fotos = []
toques = cerrar_la_mano(fotos=fotos)
mediapy.show_video(fotos, fps=12, width=440)
for dedo, toque in zip(LOS_TRES, toques):
    print(f"{dedo:<8}", f"nota la pelota cuando el cierre va por {con_coma(toque, 2)}" if toque < NUNCA else "no la nota")
print("Y esto es todo lo que ve la red: 64 x 48 puntos grises, justo el hueco de delante de los dedos")
mediapy.show_image(presentar([80, 10, 195]) / 255, width=320)'''), md('''
Un intento enseña más de lo que parece. Si el índice ha notado la pelota en 0,4, ya sabes la respuesta a **mil** preguntas: *«si cierro hasta 0,2, ¿la habré tocado?»* No. *«¿Y hasta 0,41?»* Sí. *«¿Y hasta 0,9?»* También.
'''), *turno('''
Escribe la respuesta a esas preguntas. `toque` es el cierre en que la notó, y `cierre`, hasta dónde se pregunta. ¿La ha tocado ya? (Si no la notó nunca, `toque` vale 9, y sale que no.)
''', '''def ya_ha_tocado(toque, cierre):
    return ...

comprueba([bool(ya_ha_tocado(t, c)) for t, c in [(0.4, 0.2), (0.4, 0.9), (NUNCA, 1.0)]] if ya_ha_tocado(1, 1) is not ... else Ellipsis, [False, True, False])
listo_1 = hecho(ya_ha_tocado, 0.4, 0.9)
if listo_1:
    empieza = time.time()
    fotos, toques, sitios = jugar(1200, 1)
    fotos_nuevas, toques_nuevos, sitios_nuevos = jugar(200, 2)
    print("1.400 intentos en", round(time.time() - empieza), "segundos")
    print("Alguna yema la toca en", con_coma(100 * (toques < NUNCA).any(axis=1).mean(), 0), "de cada 100. De media, a mitad de camino:", con_coma(toques[toques < NUNCA].mean(), 2))''', [
    '''    return toque <= cierre'''],
    "`toque <= cierre`.",
    "Doscientos intentos los guardamos aparte, para el examen. La red no los verá hasta entonces. (En uno de cada diez no hay pelota: también hay que aprender cómo es que **no** haya nada.)",
    titulo="Mil preguntas por intento"), md('''
## 3. Un embudo

La red tendrá dos mitades, con un paso muy estrecho en medio:

```text
  foto                                                      cierre de cada dedo
  3.072 puntos ──► [ OJOS ] ──►  ● ●  ──────► [ IMAGINAR ] ◄──┘
                              dos números          │
                            el mapa interior       ▼
                                          ¿tocará el índice? ¿el corazón? ¿el anular?
```

- **Los ojos** resumen la foto. Solo pueden pasar **dos números** al otro lado. Nada más.
- **Imaginar** no ve la foto. Recibe esos dos números y una pregunta: *«si cierro hasta aquí, ¿qué notaré?»*

Nadie le dice qué tiene que poner en los dos números. Los elegirá ella, según le sirvan para acertar.

Al final de la segunda mitad hay una pieza nueva, `Sigmoid`: aplasta cualquier número para que quede entre 0 y 1. Así la respuesta se lee como una **probabilidad**: 0,9 es «casi seguro que sí». La verás por dentro en C4.6.
'''), *turno('''
Faltan dos tamaños:

- El **cuello** del embudo es lo último de los ojos: una capa de 32 neuronas a los números del mapa, `torch.nn.Linear(32, numeros)`.
- La **entrada** de imaginar recibe los números del mapa **y los tres cierres**, y sale a 64 neuronas: `torch.nn.Linear(numeros + 3, 64)`.
''', '''def construir(numeros):
    cuello = ...
    entrada = ...
    if cuello is ... or entrada is ...: return ...
    ojos = torch.nn.Sequential(
        torch.nn.Conv2d(1, 8, 5, stride=2), torch.nn.ReLU(),
        torch.nn.Conv2d(8, 16, 3, stride=2), torch.nn.ReLU(),
        torch.nn.Flatten(),
        torch.nn.Linear(16 * 10 * 14, 32), torch.nn.ReLU(),
        cuello)
    imaginar = torch.nn.Sequential(
        entrada, torch.nn.ReLU(),
        torch.nn.Linear(64, 64), torch.nn.ReLU(),
        torch.nn.Linear(64, 3), torch.nn.Sigmoid())
    return ojos, imaginar

sin_hacer = construir(2) is ...
medidas = Ellipsis if sin_hacer else [construir(2)[0](torch.zeros(1, 1, 48, 64)).shape[1], construir(2)[1](torch.zeros(1, 5)).shape[1]]
comprueba(medidas, [2, 3])
listo_2 = listo_1 and medidas == [2, 3]
if listo_2:
    empieza = time.time()
    mente = MapaInterior(construir, 2, fotos, toques, ya_ha_tocado)
    print("Entrenada en", round(time.time() - empieza), "segundos")
    sitio = [80, 10, 195]
    for cierre in [0.2, 0.4, 0.6]:
        print(f"Si cierro hasta {con_coma(cierre)}:", "  ".join(f"{dedo} {con_coma(100 * p, 0)} %" for dedo, p in zip(LOS_TRES, mente.predecir([presentar(sitio)], [[cierre] * 3])[0])))''', [
    '''    cuello = torch.nn.Linear(32, numeros)''', '''    entrada = torch.nn.Linear(numeros + 3, 64)'''],
    "`cuello = torch.nn.Linear(32, numeros)` y `entrada = torch.nn.Linear(numeros + 3, 64)`.",
    "La mano no se ha movido. Ha **mirado** y ha contestado, dedo por dedo y para tres cierres distintos. Es la pelota del vídeo: compáralo con lo que notó.",
    titulo="Dos mitades y un cuello"), md('''
## 4. El examen

Doscientas fotos nuevas, y cinco preguntas por foto, cada una con un cierre al azar para cada dedo: mil casos. La mano tiene que decir **antes de moverse** si va a notar algo.
'''), *turno('''
`p` tiene una fila por caso y tres probabilidades por fila. Avisa de contacto cuando **la mayor** de las tres pase de 0,5: `p.max(axis=1) > 0.5`.
''', '''def avisa(p):
    return ...

comprueba(respuesta_de(avisa, np.array([[0.1, 0.9, 0.0], [0.2, 0.3, 0.1]])).tolist() if avisa(np.ones((1, 3))) is not ... else Ellipsis, [True, False])
listo_3 = listo_2 and avisa(np.ones((1, 3))) is not ...

def examinar(mente, fotos, toques, semilla=5):
    """Porcentaje de aciertos cuando iba a haber contacto y cuando no, y de yemas acertadas, una por una."""
    fotos, toques = np.repeat(fotos, 5, axis=0), np.repeat(toques, 5, axis=0)          # cinco preguntas por pelota
    cierres = np.random.default_rng(semilla).uniform(0, 1, (len(fotos), 3))
    p, verdad = mente.predecir(fotos, cierres), toques <= cierres
    dice, pasa = avisa(p), verdad.any(axis=1)
    return 100 * dice[pasa].mean(), 100 * (~dice[~pasa]).mean(), 100 * ((p > 0.5) == verdad).mean()

if listo_3:
    con, sin, yemas = examinar(mente, fotos_nuevas, toques_nuevos)
    print(f"Iba a tocar, y avisa:        {con_coma(con, 0)} de cada 100")
    print(f"No iba a tocar, y no avisa:  {con_coma(sin, 0)} de cada 100")
    print(f"Yema por yema, acierta:      {con_coma(yemas)} de cada 100")
    print(f"Y lo dice, de media, {con_coma(0.6 * toques_nuevos[toques_nuevos < NUNCA].mean(), 2)} segundos antes de que ocurra")''', [
    '''    return p.max(axis=1) > 0.5'''],
    "`p.max(axis=1) > 0.5`.",
    "Un cuarto de segundo de ventaja. Parece poco, pero es muchísimo: con él puede frenar antes de tocar, cambiar de dedo o no ir.",
    titulo="Avisar"), md('''
## 5. ¿Cuántos números hacen falta?

Hemos dicho dos, sin explicar por qué. Probemos con uno y con ocho.
'''), code('''if listo_3:
    mentes = {2: mente}
    for numeros in [1, 8]:
        mentes[numeros] = MapaInterior(construir, numeros, fotos, toques, ya_ha_tocado)
    for numeros in [1, 2, 8]:
        con, sin, yemas = examinar(mentes[numeros], fotos_nuevas, toques_nuevos)
        print(f"{numeros} número{'s' if numeros > 1 else ' '}: se equivoca en {con_coma(100 - yemas)} yemas de cada 100")'''), md('''
Con uno se equivoca más que con dos. Con ocho mejora un poquito, y ya. Tus números no serán idénticos a los de otro ordenador, porque cada entrenamiento tiene su suerte. Por eso, antes de escribir esto, lo repetimos con tres redes de cada clase: con un número, entre 1,8 y 2,6 fallos; con dos, entre 1,2 y 1,4. Ni una sola vez ganó el uno.

> **Para recordar:** un buen resumen tiene tantos números como cosas **pueden cambiar** en lo que importa. Aquí la pelota se mueve hacia delante y hacia un lado: dos.

**Buen sitio para parar.**
'''), md('''
## 6. Abrir el mapa

Dos números por pelota se pueden dibujar: uno en horizontal y otro en vertical. A la izquierda, las pelotas nuevas **en la foto**. A la derecha, las mismas pelotas **en el mapa interior**. El color dice qué yema la notó primero.
'''), code('''if listo_3:
    primero = np.where((toques < NUNCA).any(axis=1), toques.argmin(axis=1), 3)
    colores = np.array(list(COLOR.values()))[primero]
    figura, cuadros = plt.subplots(1, 2, figsize=(11, 4.2))
    presentar([0, 0, 900])
    cuadros[0].imshow(foto())
    cuadros[0].scatter(*np.array([a_pixel(s) for s in sitios]).T, c=colores, s=7)
    cuadros[0].set_title("dónde estaba la pelota, en la foto", fontsize=10)
    cuadros[0].set(xlim=(60, 340), ylim=(170, 10))
    por_dentro = mente.mapa(fotos)
    cuadros[1].scatter(*por_dentro.T, c=colores, s=7)
    cuadros[1].set_title("dónde la pone la red en su mapa", fontsize=10)
    for nombre, color in COLOR.items():
        cuadros[1].plot([], [], "o", color=color, label=nombre)
    cuadros[1].legend(fontsize=8)
    cuadros[0].axis("off")
    plt.show()

    hay = sitios[:, 2] > 0                                                # solo los intentos con pelota
    a, b = np.random.default_rng(6).integers(0, hay.sum(), (2, 200000))   # muchas parejas de pelotas, al azar
    lejos = np.linalg.norm(sitios[hay][a] - sitios[hay][b], axis=1)
    en_el_mapa = np.linalg.norm(por_dentro[hay][a] - por_dentro[hay][b], axis=1)
    en_el_mapa, mismo = en_el_mapa / np.median(en_el_mapa), primero[hay][a] == primero[hay][b]
    print("Distancia en el mapa (1 es lo normal entre dos pelotas cualesquiera):")
    print("   casi juntas (menos de 12 mm), pero de dedos distintos:", con_coma(np.median(en_el_mapa[(lejos < 12) & ~mismo]), 2))
    print("   separadas (30 a 40 mm), pero del mismo dedo:          ", con_coma(np.median(en_el_mapa[(lejos > 30) & (lejos < 40) & mismo]), 2))'''), md('''
En la foto, las pelotas forman una **alfombra** continua. En el mapa, no: es una **estrella**, con un brazo para cada dedo, y las que no toca nadie, aparte.

Lee los dos números de abajo. Dos pelotas casi pegadas, una a cada lado de la frontera entre dos dedos, quedan **lejos** en el mapa. Y dos bien separadas, pero que tocará el mismo dedo, quedan **cerca**.

> **Para recordar:** no es un mapa de dónde están las cosas. Es un mapa de **lo que voy a sentir**. Está medido en consecuencias, no en milímetros.

Y no se lo ha enseñado nadie. Es lo que le ha salido a cuenta para acertar.
'''), *turno('''
Comprobémoslo con números. Para cada pelota nueva, busca **la más parecida** en el mapa. ¿La toca el mismo dedo?

`lejos` ya tiene la distancia de tu punto a todos los del mapa. Devuelve la posición de la menor.
''', '''def la_mas_parecida(mapa, punto):
    lejos = np.linalg.norm(mapa - punto, axis=1)
    return ...

comprueba(respuesta_de(la_mas_parecida, np.array([[0.0, 0.0], [5.0, 5.0], [1.0, 0.0]]), np.array([4.0, 4.0])), 1)
listo_4 = listo_3 and hecho(la_mas_parecida, np.ones((2, 2)), np.ones(2))

def vecinas(mapa, mapa_nuevo):
    return np.array([la_mas_parecida(mapa, punto) for punto in mapa_nuevo])

if listo_4:
    primero_nuevas = np.where((toques_nuevos < NUNCA).any(axis=1), toques_nuevos.argmin(axis=1), 3)
    recien_nacida = MapaInterior(construir, 2, fotos, toques, ya_ha_tocado, vueltas=0)
    for nombre, m in [("mapa aprendido", mente), ("recién nacida", recien_nacida)]:
        v = vecinas(m.mapa(fotos), m.mapa(fotos_nuevas))
        lejos = np.linalg.norm(sitios[v] - sitios_nuevos, axis=1)
        print(f"{nombre:<15} su vecina toca con el mismo dedo {con_coma(100 * (primero[v] == primero_nuevas).mean(), 0)} de cada 100 veces, y estaba a {con_coma(np.median(lejos), 0)} mm")''', [
    '''    return int(lejos.argmin())'''],
    "`int(lejos.argmin())`.",
    "Casi siempre. Y además estaba a pocos milímetros: dentro de cada brazo, el mapa también guarda **en qué punto** está la pelota, porque de eso depende cuándo la tocará. La recién nacida es el control de P3.10: con la misma forma, pero sin haber jugado nunca, sus vecinas no significan gran cosa.",
    titulo="Buscar a la vecina"), md('''
### ¿Lo sabe, o lo usa?

En P3.10 aprendiste a desconfiar: que algo **esté** dentro no quiere decir que se **use**. La prueba es cambiarlo a mano. Le enseñamos una pelota delante del anular y, a escondidas, le cambiamos los dos números por los de una pelota del índice.
'''), code('''if listo_4:
    del_indice, del_anular = presentar([80, -5, 195]), presentar([80, 85, 195])
    todo = [[1, 1, 1]]
    escribir = lambda p: "  ".join(f"{dedo} {con_coma(100 * x, 0):>3} %" for dedo, x in zip(LOS_TRES, p[0]))
    print("Ve la del anular y piensa en ella:         ", escribir(mente.predecir([del_anular], todo)))
    print("Ve la del anular y piensa en la del índice:", escribir(mente.desde(mente.mapa([del_indice]), todo)))'''), md('''
Los ojos siguen viendo la pelota delante del anular. Pero lo que espera sentir lo decide **el mapa**, no la foto. Le has cambiado la idea, y ha cambiado lo que cree que va a notar.
'''), md('''
## 7. Lo que ve la mano: la foto de lo que espera

Ahora al revés: de cada sitio de la foto, qué espera sentir la mano si se cierra del todo. Sin moverse, solo imaginando. La aspa marca donde se equivoca.
'''), code('''if listo_4:
    p = mente.predecir(fotos_nuevas, np.ones((200, 3)))
    espera = np.where(avisa(p), p.argmax(axis=1), 3)
    toca_de_verdad = toques_nuevos < NUNCA
    bien = ((p > 0.5) == toca_de_verdad).all(axis=1)
    presentar([0, 0, 900])
    plt.figure(figsize=(7, 4.4))
    plt.imshow(foto())
    en_la_foto = np.array([a_pixel(s) for s in sitios_nuevos])
    plt.scatter(*en_la_foto.T, c=np.array(list(COLOR.values()))[espera], s=30)
    plt.scatter(*en_la_foto[~bien].T, marker="x", c="white", s=60)
    plt.gca().set(xlim=(60, 340), ylim=(170, 10))
    plt.axis("off")
    plt.show()
    print("Se equivoca en", int((~bien).sum()), "de 200")'''), md('''
Los fallos no están repartidos al azar: casi todos caen en las **fronteras**, donde la pelota roza una yema por los pelos. Ahí hasta tú dudarías.

Mira el dibujo con otros ojos: es la foto, pero pintada con **lo que se sentirá**. Cada trozo del espacio cercano tiene un dedo asignado. En el cerebro de los monos se han encontrado neuronas que hacen eso mismo: se encienden cuando les tocan una mano, y también cuando **ven** algo acercarse a esa mano.
'''), md('''
## 8. La mente del robot

Si espera algo y pasa otra cosa, tiene que **sorprenderse**. Es la misma idea del pulso en P4.2.
'''), *turno('''
Escribe la sorpresa: la distancia, sin signo, entre lo que pasó (1 si tocó, 0 si no) y la probabilidad que le daba.
''', '''def sorpresa(toco, probabilidad):
    return ...

comprueba(limpio(respuesta_de(sorpresa, 0.0, 0.75)), 0.75)
listo = listo_4 and hecho(sorpresa, 1.0, 1.0)

def probar(titulo, sitio):
    """Mira, predice, cierra la mano y compara. Se queda con la yema más sorprendida."""
    p = mente.predecir([presentar(sitio)], [[1, 1, 1]])[0]
    nota = (cerrar_la_mano() < NUNCA).astype(float)
    cada_una = [float(sorpresa(n, q)) for n, q in zip(nota, p)]
    d = int(np.argmax(np.array(cada_una) + 0.01 * p))                     # si empatan, la que más esperaba
    print(f"{titulo:<32}{LOS_TRES[d]:<8} lo esperaba al {con_coma(100 * p[d], 0):>3} % y {'nota algo   ' if nota[d] else 'no nota nada'} → sorpresa {con_coma(cada_una[d], 2)}")

if listo:
    pelota = modelo.geom("pelota")
    probar("Una pelota normal:", [80, 40, 195])
    pelota.contype = pelota.conaffinity = 0
    probar("1. Un holograma:", [80, 40, 195])
    pelota.contype = pelota.conaffinity = 1
    pelota.rgba[3] = 0
    probar("2. Una pelota invisible:", [80, 40, 195])
    pelota.rgba[3] = 1
    probar("3. Cuatro centímetros más alta:", [80, 40, 235])''', [
    '''    return abs(toco - probabilidad)'''],
    "`abs(toco - probabilidad)`.",
    "Cada sorpresa es una lección. Ha visto algo que no se toca, ha tocado algo que no se ve, y se ha encontrado con una pelota donde nunca hubo ninguna.",
    titulo="La sorpresa"), md('''
**1. ¿Qué percibe y qué se le escapa?**
Percibe la pelota en la foto y la convierte en **consecuencias para sus dedos**. Se le escapa la altura: en todos sus intentos era la misma, así que no sabe que puede cambiar.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que todo lo que se ve se puede tocar, y que todo lo que se toca se ve. El holograma y la pelota invisible rompen justo esas dos creencias.

**3. ¿Cómo decide?**
Resume en dos números y contesta desde ellos. Lo has comprobado cambiándoselos a mano.

**4. ¿Qué ha cambiado dentro al aprender?**
Se ha formado un mapa ordenado por **lo que va a sentir**: un brazo por dedo, y vecinas las pelotas que se sienten parecido.

**5. ¿Qué ayuda necesita ahora?**
Variedad: pelotas a otras alturas, de otros tamaños, con otra luz. Y algo más importante: poder **usar** esto para elegir qué hacer. Hasta ahora predice, pero no quiere nada.
'''), md('''
## 9. Dónde está el aprendizaje

Mira el camino de la etapa. En 4.1 notaba. En 4.2 distinguía una noticia del temblor. En 4.3 se conoció tocándose. En 4.4 supo qué resbala, y en 4.5, cuánto aprieta. Hoy ha **unido** la vista con el tacto, y va por delante de los dos.

Nadie le ha puesto una etiqueta. No hay ninguna lista que diga «esta pelota es del índice». El tacto ha sido el maestro de la vista: *lo que ves ahí se siente así*.

**Con un bebé.** Hacia los cuatro o cinco meses alarga la mano a lo que ve. Hacia los nueve, abre la mano más o menos según el **tamaño** de lo que va a coger, antes de tocarlo. Ya espera algo.

**Dónde falla la comparación.** El bebé actualiza ese mapa toda la vida, mientras crece y le cambian los brazos. Aquí la red aprende de golpe y se queda como está.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Resumir en pocos números lo que importa | En 5.7 y siguientes, para aprender con menos intentos |
| Imaginar «¿y si hiciera esto?» | En 5.11, ensayar en la cabeza antes de actuar |
| La sorpresa | En 5.9, la curiosidad: ir a donde menos aciertas |
| Un mapa que sirve para otra cosa | En 9.5, aprender un mecanismo nuevo a partir de los conocidos |
'''), md('''
## 10. Hito 4.6

**Predecir el contacto antes de que ocurra, en 9 de cada 10 casos nuevos.** Y no vale acertar diciendo siempre que sí o siempre que no: tienen que ser 9 de cada 10 cuando toca **y** 9 de cada 10 cuando no.

Se examina dos veces: 200 pelotas que no ha visto nunca y, después, otra mano recién nacida que aprende desde cero con sus propios intentos. Tarda un minuto.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 8")
    fallos = 1
else:
    examen = jugar(200, 46)
    otra_vida = jugar(1200, 47)
    otra = MapaInterior(construir, 2, otra_vida[0], otra_vida[1], ya_ha_tocado, semilla=1)
    for nombre, m in [("La mano que has entrenado", mente), ("Otra mano, otra vida", otra)]:
        con, sin, yemas = examinar(m, examen[0], examen[1], semilla=46)
        bien = con >= 90 and sin >= 90
        print(f"{nombre}: avisa en {con_coma(con, 0)} de cada 100 contactos, y calla en {con_coma(sin, 0)} de cada 100 que no lo son", "" if bien else "  ← mal")
        if not bien:
            fallos = fallos + 1
    if m.mapa(examen[0]).shape[1] != 2:
        print("El mapa tenía que ser de dos números  ← mal")
        fallos = fallos + 1

if fallos == 0:
    print("HITO 4.6 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.array(list(COLOR.values()))[primero]` | De una lista de números de dedo, una lista de colores |
| `(~dice[~pasa]).mean()` | De los casos en que no pasaba nada, en cuántos no avisó |
| `escribir = lambda p: ...` | Una función corta, para no repetir la misma línea |
| `pelota.contype = 0` | La pelota deja de chocar con nada: un holograma |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo está en R:

| Orden | Qué hace |
|---|---|
| `presentar(sitio)` | Mano abierta, pelota en su sitio y una foto pequeña en gris |
| `cerrar_la_mano()` | Cierra los tres dedos y apunta en qué momento nota algo cada uno |
| `jugar(cuantas, semilla)` | Tantos intentos seguidos. En uno de cada diez no hay pelota |
| `MapaInterior(...)` | Une las dos mitades y las entrena. A cada foto le hace doce preguntas por vuelta |
| `.mapa(fotos)` y `.desde(mapa, cierres)` | La primera mitad sola, y la segunda sola |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `mat1 and mat2 shapes cannot be multiplied` | Un tamaño no encaja: ¿has sumado los 3 cierres? |
| Avisa siempre | Has comparado al revés en `ya_ha_tocado` |
| Un mapa distinto al de la explicación | Es normal: en otro ordenador puede salir girado o doblado. Mira quién es vecino de quién |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Representación interna | Los números con los que una red resume lo que percibe |
| Cuello de botella | El paso estrecho que obliga a resumir |
| Probabilidad | Lo seguro que está de algo, entre 0 y 1 |
| Predicción sensorial | Saber qué vas a notar antes de notarlo |

**Sigue en C4.6**, el cuaderno de ciencia: qué es resumir, cómo se mide una sorpresa y qué tira un buen mapa.
''')]
