"""El cuaderno C3.8: por qué funciona pasear un filtro. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, DESNUDA, GEOMETRIA, HECHO, PLANO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- Q. Lo que usa este cuaderno ---
import os
torch.set_num_threads(min(4, os.cpu_count()))
montar_ojo()
quitar_pegatinas()
_indice = np.array(posturas_al_azar(40, np.random.default_rng(0)))
_fotos, _, _sitios = fotografiar(_indice)
RECORTES = []                                                    # cuarenta trocitos de foto, de 9 x 7 puntos, con una yema en el centro
for _foto, _sitio in zip(_fotos, _sitios):
    _c, _f = np.round(a_pixel(_sitio[0]) / 7.5).astype(int)
    RECORTES.append(_foto[_f - 4:_f + 5, _c - 3:_c + 4] / 255)

def fotos_de_una_yema(cuantas, desde, hasta, azar):
    """Fotos de 48 x 32 con una yema suelta, en una columna entre 'desde' y 'hasta'. Devuelve las fotos y dónde está."""
    fotos, sitios = azar.normal(0.25, 0.04, (cuantas, 32, 48)), np.zeros((cuantas, 2))
    for n in range(cuantas):
        c, f = azar.integers(desde, hasta), azar.integers(5, 27)
        fotos[n, f - 4:f + 5, c - 3:c + 4] = RECORTES[azar.integers(len(RECORTES))]
        sitios[n] = [c, f]
    return torch.tensor((fotos - 0.3) / 0.1, dtype=torch.float32)[:, None], torch.tensor(sitios, dtype=torch.float32)

def ajustar(red, x, y, epocas, paso):
    """Entrena una red con Adam, en lotes de 32."""
    optimizador = torch.optim.Adam(red.parameters(), lr=paso)
    for _ in range(epocas):
        for lote in torch.randperm(len(x)).split(32):
            optimizador.zero_grad()
            ((red(x[lote]) - y[lote]) ** 2).mean().backward()
            optimizador.step()
    return red

def falla(red, x, y):
    """La distancia media entre lo que dice y lo que es."""
    with torch.no_grad():
        return float((red(x) - y).norm(dim=1).mean())

print("Taller listo.")
'''

C = [md(r'''
# C3.8 · El detector que se pasea

**Etapa 3, se reconoce. Cuaderno de ciencia.** Acompaña a P3.8.

## Qué vas a entender hoy

En P3.8 usaste capas convolucionales porque te lo dijimos. Hoy vas a ver **por qué**. Y empezamos reconociendo algo: en P3.8, una red normal habría acertado casi igual. La diferencia aparece en otro sitio, y es enorme.

1. Cuántos mandos se ahorran al pasear un filtro.
2. La convolución por dentro, escrita por ti con dos bucles.
3. **El experimento de la media foto**: dos redes aprenden a buscar una yema en la mitad izquierda. ¿Sabrán encontrarla en la derecha?
4. Cuánta foto ve cada neurona.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("¿Qué es un filtro?", "Una plantilla pequeña de números que se pasea por la foto y dice cuánto se parece cada trozo a ella."),
    ("¿Cuántos mandos tiene una capa normal de 10 entradas y 5 neuronas?", "5 × (10 + 1) = 55."),
    ("¿Cómo se sabe si una red ha aprendido o ha memorizado?", "Con datos que no ha visto."),
]), md('''
## 1. Preparar el taller

El de siempre. Además, recorta cuarenta yemas de fotos sin pegatinas.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + PLANO + GEOMETRIA + DESNUDA + CORRECTOR + EXTRA, True), md('''
## 2. La cuenta de los mandos

Una capa normal conecta **cada** punto de la foto con **cada** neurona. Con una foto de móvil, de doce millones de puntos y tres colores, una sola neurona ya tendría 36 millones de mandos.

Un filtro solo conecta con un trocito, y **usa los mismos números en toda la foto**. El tamaño de la foto da igual.
'''), *turno('''
Escribe cuántos mandos tiene cada una.

- Normal: cada neurona, un peso por entrada y un sesgo.
- Convolucional: cada filtro, `tamaño × tamaño` pesos **por cada mapa que entra**, y un sesgo.
''', '''def mandos_normal(entradas, neuronas):
    return ...

def mandos_convolucional(entran, filtros, tamano):
    return ...

comprueba([mandos_normal(10, 5), mandos_convolucional(1, 12, 5)], [55, 312])
if mandos_normal(10, 5) is not ... and mandos_convolucional(1, 12, 5) is not ...:
    print("La primera capa de P3.8:       ", mandos_convolucional(1, 12, 5), "mandos")
    print("Si fuera normal, con 12 neuronas:", mandos_normal(48 * 64, 12))
    print("Las tres que ven, juntas:        ", mandos_convolucional(1, 12, 5) + mandos_convolucional(12, 24, 3) + mandos_convolucional(24, 48, 3))''', [
    '''    return neuronas * (entradas + 1)''',
    '''    return filtros * (entran * tamano ** 2 + 1)'''],
    "`neuronas * (entradas + 1)` y `filtros * (entran * tamano ** 2 + 1)`.",
    "Cien veces menos. Y no es solo ahorro: cada mando de un filtro se entrena con **todos los rincones de todas las fotos**, y por eso aprende mucho mejor.",
    titulo="Contar mandos"), md('''
## 3. Dos bucles

Una convolución es un producto escalar dentro de dos bucles: uno para las filas y otro para las columnas. Escríbela una vez en la vida, y no se te olvidará.
'''), *turno('''
Para cada sitio, coge el trozo que empieza en la fila `f` y la columna `c`, del tamaño del filtro; multiplícalo por el filtro y suma.

El trozo es `imagen[f:f + alto, c:c + ancho]`.
''', '''def convolucion(imagen, filtro):
    alto, ancho = filtro.shape
    mapa = np.zeros((imagen.shape[0] - alto + 1, imagen.shape[1] - ancho + 1))
    for f in range(mapa.shape[0]):
        for c in range(mapa.shape[1]):
            valor = ...
            if valor is ...: return ...
            mapa[f, c] = valor
    return mapa

prueba = np.arange(12.0).reshape(3, 4)
comprueba(numeros(respuesta_de(convolucion, prueba, np.array([[-1.0, 1.0], [-1.0, 1.0]]))), [[2.0, 2.0, 2.0], [2.0, 2.0, 2.0]])
if hecho(convolucion, prueba, np.eye(2)):
    ponerse(RELAJADA)
    una = fotografiar([RELAJADA])[0][0]
    vertical = np.array([[-1.0, 0, 1], [-1, 0, 1], [-1, 0, 1]])
    empieza = time.time()
    mio = convolucion(una, vertical)
    tardo = time.time() - empieza
    una_foto, un_filtro = torch.tensor(una)[None, None], torch.tensor(vertical, dtype=torch.float32)[None, None]
    empieza = time.time()
    for _ in range(200):
        suyo = torch.nn.functional.conv2d(una_foto, un_filtro)[0, 0].numpy()
    print("La mayor diferencia con PyTorch:", con_coma(np.abs(mio - suyo).max(), 3), "| y él va unas", con_coma(tardo / (time.time() - empieza) * 200, 0), "veces más rápido")
    plt.figure(figsize=(5, 3.4))
    plt.imshow(mio, cmap="gray")
    plt.axis("off")
    plt.show()''', [
    '''            valor = (imagen[f:f + alto, c:c + ancho] * filtro).sum()'''],
    "`(imagen[f:f + alto, c:c + ancho] * filtro).sum()`.",
    "Un filtro que resta lo de la izquierda a lo de la derecha es… **una derivada**, la de C1.1. Un borde es un sitio donde el gris cambia deprisa. Todo vuelve.",
    titulo="Pasear un filtro"), md('''
## 4. El experimento de la media foto

Fabricamos fotos con una yema suelta sobre un fondo con ruido. Para aprender, la yema sale **siempre en la mitad izquierda**. Luego la buscarán en las dos.
'''), code('''azar = np.random.default_rng(1)
x, y = fotos_de_una_yema(500, 4, 24, azar)                           # para aprender: solo a la izquierda
izquierda, sitio_izquierda = fotos_de_una_yema(200, 4, 24, azar)
derecha, sitio_derecha = fotos_de_una_yema(200, 24, 44, azar)
figura, cuadros = plt.subplots(1, 4, figsize=(14, 2.6))
for cuadro, imagen, titulo in [(cuadros[0], x[0], "para aprender"), (cuadros[1], x[1], "para aprender"), (cuadros[2], izquierda[0], "examen: izquierda"), (cuadros[3], derecha[0], "examen: derecha")]:
    cuadro.imshow(imagen[0], cmap="gray")
    cuadro.axvline(23.5, color=ROJO, linestyle=":")
    cuadro.set_title(titulo, fontsize=10)
    cuadro.axis("off")
plt.show()'''), md('''
La red normal, ya sabes cómo es. La convolucional dará un **mapa**: brillante donde crea que hay una yema. ¿Y cómo se pasa de un mapa a una posición? Con el centro de la mancha, como en P2.4, pero contando cada punto según **lo que brilla**.
'''), *turno('''
`brillo` tiene lo que brilla cada columna. Todo junto suma 1. La posición es la suma de cada columna por su brillo.
''', '''def centro_del_brillo(brillo, posiciones):
    return ...

comprueba(limpio(centro_del_brillo(np.array([0.0, 0.25, 0.5, 0.25]), np.arange(4))), 2.0)
if hecho(centro_del_brillo, np.ones(2), np.ones(2)):
    class Buscadora(torch.nn.Module):
        """Dos capas de ocho filtros, y un mapa de brillo."""
        def __init__(self):
            super().__init__()
            self.capas = torch.nn.Sequential(torch.nn.Conv2d(1, 8, 5, padding=2), torch.nn.ReLU(), torch.nn.Conv2d(8, 8, 5, padding=2), torch.nn.ReLU(), torch.nn.Conv2d(8, 1, 1))
        def mapa(self, x):
            sale = self.capas(x)[:, 0]
            return torch.softmax(sale.flatten(1), dim=1).view_as(sale)           # todo positivo, y que sume 1
        def forward(self, x):
            m = self.mapa(x)
            return torch.stack([torch.stack([centro_del_brillo(uno.sum(0), torch.arange(48.0)), centro_del_brillo(uno.sum(1), torch.arange(32.0))]) for uno in m])

    torch.manual_seed(0)
    normal = ajustar(torch.nn.Sequential(torch.nn.Flatten(), torch.nn.Linear(32 * 48, 64), torch.nn.ReLU(), torch.nn.Linear(64, 2)), x, y, 40, 0.003)
    buscadora = ajustar(Buscadora(), x, y, 10, 0.01)
    print(f"{'':<16}{'mandos':>8}{'en las suyas':>15}{'nuevas, izquierda':>20}{'nuevas, derecha':>18}")
    for nombre, red in [("normal", normal), ("convolucional", buscadora)]:
        print(f"{nombre:<16}{sum(m.numel() for m in red.parameters()):>8}{con_coma(falla(red, x, y), 2):>15}{con_coma(falla(red, izquierda, sitio_izquierda), 2):>20}{con_coma(falla(red, derecha, sitio_derecha), 2):>18}")''', [
    '''    return (brillo * posiciones).sum()'''],
    "`(brillo * posiciones).sum()`.",
    "Lee la última columna. La normal **no tiene ni idea**: los pesos que miran a la derecha no han visto nunca una yema. La convolucional ni nota la diferencia: su filtro es el mismo en toda la foto. Lo que aprende en un sitio **lo sabe en todos**.",
    titulo="El centro del brillo"), code('''if hecho(centro_del_brillo, np.ones(2), np.ones(2)):
    figura, cuadros = plt.subplots(2, 4, figsize=(14, 5))
    for n in range(4):
        imagen, sitio = (izquierda[n], sitio_izquierda[n]) if n < 2 else (derecha[n], sitio_derecha[n])
        with torch.no_grad():
            brillo, dice = buscadora.mapa(imagen[None])[0], normal(imagen[None])[0]
        cuadros[0, n].imshow(imagen[0], cmap="gray")
        cuadros[0, n].plot(*dice, "x", color=ROJO, markersize=11, markeredgewidth=3)
        cuadros[0, n].set_xlim(0, 47)
        cuadros[0, n].set_ylim(31, 0)
        cuadros[0, n].set_title("✕ lo que dice la normal", fontsize=9.5)
        cuadros[1, n].imshow(brillo, cmap="hot")
        cuadros[1, n].set_title("el mapa de la convolucional", fontsize=9.5)
        for fila in (0, 1):
            cuadros[fila, n].axis("off")
    plt.show()'''), md('''
> **Para recordar:** un filtro que se pasea aprende **qué** buscar, y no **dónde**.

**Buen sitio para parar.**

## 5. Entonces, ¿por qué fallaba P3.8 al mover el ojo?

Buena pregunta. Sus capas convolucionales encuentran las formas en cualquier sitio. Pero después iba un `Flatten` y una capa **normal**, con un peso para cada rincón del mapa. Ahí se pierde lo ganado: esa capa ha aprendido que un dedo en **este** rincón quiere decir **estos** milímetros.

Y tiene que ser así, porque lo que le pedíamos era una posición en el mundo. Si mueves el ojo, la misma foto significa otro sitio. Ningún filtro puede arreglar eso: hay que **saber dónde está el ojo**, o calibrarlo, como en la etapa 2.

Se ve con las fotos de P3.8, con el índice y las dos clases de red:
'''), code('''posturas = np.array(posturas_al_azar(700, np.random.default_rng(38)))
posturas[:, 4:] = RELAJADA[4:]
fotos, _, sitios = fotografiar(posturas)
media, desv, media_y, desv_y = fotos[:600].mean(axis=0), fotos[:600].std(), sitios[:600, 0].mean(axis=0), sitios[:600, 0].std(axis=0)
preparar = lambda f: torch.tensor((f - media) / desv)[:, None]
zy = torch.tensor((sitios[:600, 0] - media_y) / desv_y, dtype=torch.float32)
torch.manual_seed(0)
redes = {"normal": torch.nn.Sequential(torch.nn.Flatten(), torch.nn.Linear(3072, 128), torch.nn.ReLU(), torch.nn.Linear(128, 3)),
         "convolucional": torch.nn.Sequential(torch.nn.Conv2d(1, 12, 5, 2, 2), torch.nn.ReLU(), torch.nn.Conv2d(12, 24, 3, 2, 1), torch.nn.ReLU(), torch.nn.Conv2d(24, 48, 3, 2, 1), torch.nn.ReLU(),
                                              torch.nn.Flatten(), torch.nn.Linear(48 * 48, 64), torch.nn.ReLU(), torch.nn.Linear(64, 3))}
for nombre, red in redes.items():
    ajustar(red, preparar(fotos[:600]), zy, 18, 0.002)
    with torch.no_grad():
        error = lambda f: np.linalg.norm(red(preparar(f)).numpy() * desv_y + media_y - sitios[600:, 0], axis=1).mean()
        print(f"{nombre:<14} en fotos nuevas falla {con_coma(error(fotos[600:]))} mm | con la foto corrida dos puntos, {con_coma(error(np.roll(fotos[600:], 2, axis=2)))}")'''), md('''
Con todo quieto, **empatan**. Y al correr la foto, las dos fallan. No hay que creerse que lo más moderno gana siempre: hay que saber **para qué** es cada cosa.

## 6. Cuánta foto ve cada neurona

Un filtro de 3 × 3 ve muy poco. ¿Cómo va a reconocer un dedo? Porque se **apilan**. Una neurona de la segunda capa mira 3 × 3 neuronas de la primera, y cada una de ellas miraba su trozo. Lo que alcanza a ver de la foto original se llama **campo de visión**.

Se calcula capa a capa, llevando dos cuentas:

- `campo`: cuántos puntos ve. Empieza en 1.
- `salto`: cuántos puntos de la foto hay entre dos neuronas vecinas. Empieza en 1.

En cada capa, el campo crece `(tamaño − 1) × salto`. Y **después**, el salto se multiplica por el `stride`.
'''), *turno('''
Completa las dos cuentas.
''', '''def campo_de_vision(capas):
    """capas: una lista de (tamaño, stride)."""
    campo, salto = 1, 1
    for tamano, stride in capas:
        campo = ...
        salto = ...
    return campo

comprueba(respuesta_de(campo_de_vision, [(3, 1), (3, 1)]), 5)
if hecho(campo_de_vision, [(3, 1)]):
    print("Tras cada capa de P3.8 ve:", campo_de_vision([(5, 2)]), "→", campo_de_vision([(5, 2), (3, 2)]), "→", campo_de_vision([(5, 2), (3, 2), (3, 2)]), "puntos de lado")
    print("Diez capas de 3 x 3, sin saltos:", campo_de_vision([(3, 1)] * 10), "| con stride 2 en cinco de ellas:", campo_de_vision([(3, 2), (3, 1)] * 5))''', [
    '''        campo = campo + (tamano - 1) * salto''',
    '''        salto = salto * stride'''],
    "`campo + (tamano - 1) * salto` y `salto * stride`.",
    "En la tercera capa, cada neurona ve 17 puntos: en tu foto, casi un dedo entero. Si un detector tiene que reconocer algo **más grande** que su campo de visión, no puede. Es lo primero que se mira cuando una red no ve algo que está claro.",
    titulo="El campo de visión"), md('''
## 7. Lo que ve la mano: sus filtros

Estos son los ocho filtros de la primera capa de la buscadora. Empezaron siendo números al azar:
'''), code('''if hecho(centro_del_brillo, np.ones(2), np.ones(2)):
    figura, cuadros = plt.subplots(1, 8, figsize=(14, 2))
    for filtro, cuadro in zip(buscadora.capas[0].weight.detach()[:, 0], cuadros):
        tope = float(filtro.abs().max())
        cuadro.imshow(filtro, cmap="gray", vmin=-tope, vmax=tope)
        cuadro.axis("off")
    plt.show()'''), md('''
Casi ninguno se parece a algo que tenga nombre, y eso que el mapa es perfecto. En redes grandes, entrenadas con millones de fotos, sí aparecen en la primera capa filtros de bordes parecidos a los tuyos. En una tan pequeña, con una sola tarea, no hace falta: la red no busca lo que tú buscarías, sino **lo que le baja el error**. Averiguar qué significa cada cosa ahí dentro es el tema 3.10.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Entrenar con el objeto siempre centrado | Una red normal solo lo ve en el centro | Moverlo, o usar una que se pasee |
| Creer que una convolucional aguanta giros | Un dedo tumbado es otra forma para sus filtros | Enseñarle dedos en todas las posturas |
| Campo de visión pequeño | Ve bordes y no ve el objeto | Más capas, o saltos |
| Reducir la foto demasiado | El objeto cabe en dos puntos | Que ocupe al menos quince o veinte |
| Usar la más moderna porque sí | Más lenta, e igual de buena | Compararla con la sencilla |

## 9. Qué está simplificado

- **En los libros**, a esta operación los matemáticos la llaman *correlación cruzada*: la convolución de verdad le da la vuelta al filtro. En inteligencia artificial todo el mundo dice convolución. Como el filtro se aprende, da igual.
- **Las redes de visión de hoy** tienen decenas de capas, y muchas usan otra idea, la *atención*, que llegará en la etapa 9.
- **La yema suelta** sobre ruido es un juguete. Está hecha así para que se vea una sola cosa.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.8. Lo nuevo está en Q.

| Orden | Qué hace |
|---|---|
| `RECORTES` | Cuarenta trocitos de foto con una yema en el centro |
| `fotos_de_una_yema(...)` | Pega un recorte en un sitio al azar, sobre un fondo con ruido |
| `ajustar(red, x, y, epocas, paso)` | El bucle de entrenar de siempre |

| En las celdas | Qué es |
|---|---|
| `class Buscadora(torch.nn.Module)` | Una red hecha a medida: `__init__` crea las capas, y `forward` dice cómo se usan |
| `torch.softmax(...)` | Convierte números cualesquiera en positivos que suman 1. Los grandes se llevan casi todo |
| `np.roll(fotos, 2, axis=2)` | Corre las fotos dos puntos a la derecha. Lo que se sale entra por el otro lado |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Convolución | Pasear un filtro por la foto |
| Pesos compartidos | Usar los mismos números en todos los sitios |
| Mapa de calor | Un mapa que brilla donde está lo que se busca |
| Campo de visión (*receptive field*) | Cuántos puntos de la foto influyen en una neurona |

**Sigue en P3.9.** La mano ya sabe dónde está su yema de dos maneras: porque lo **calcula** y porque lo **ve**. Alguien le va a cambiar un dedo sin avisar. ¿Se dará cuenta?
''')]
