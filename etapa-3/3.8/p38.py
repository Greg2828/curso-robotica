"""El cuaderno P3.8: verse sin pegatinas, con una red convolucional. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, DESNUDA, GEOMETRIA, HECHO, PLANO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- Q. Lo que usa este cuaderno ---
import os
torch.set_num_threads(min(4, os.cpu_count()))                   # con fotos sí se nota tener más hilos
montar_ojo()
PLANOS = [plano_del_fabricante(dedo) for dedo in DEDOS]

def error_en_mm(prediccion, verdad):
    """La distancia media, en milímetros, de todas las yemas."""
    return np.linalg.norm(np.array(prediccion).reshape(-1, 3) - np.array(verdad).reshape(-1, 3), axis=1).mean()

def entrenar_ojos(construir, fotos, sitios, epocas, variar=None, semilla=0):
    """El bucle de P3.5, con fotos. variar: una función que cambia cada lote de fotos antes de usarlo.
    Devuelve cómo mirar con la red: de fotos, a sitios en milímetros."""
    torch.manual_seed(semilla)
    sitios = np.array(sitios).reshape(len(fotos), -1)
    media_foto, desv_foto, media, desv = fotos.mean(axis=0), fotos.std(), sitios.mean(axis=0), sitios.std(axis=0)
    crudas, zy = torch.tensor(fotos), torch.tensor((sitios - media) / desv, dtype=torch.float32)
    preparar = lambda f: ((f - torch.tensor(media_foto)) / float(desv_foto))[:, None]          # [:, None]: un solo canal, gris
    red = construir(12, sitios.shape[1])
    optimizador = torch.optim.Adam(red.parameters(), lr=0.003)
    for epoca in range(epocas):
        if epoca == int(0.7 * epocas):
            optimizador.param_groups[0]["lr"] = 0.0005                                         # al final, pasos más cortos
        for lote in torch.randperm(len(fotos)).split(32):
            optimizador.zero_grad()
            entran = crudas[lote] if variar is None else variar(crudas[lote])
            ((red(preparar(entran)) - zy[lote]) ** 2).mean().backward()
            optimizador.step()

    def mirar(fotos):
        with torch.no_grad():
            return (red(preparar(torch.tensor(np.array(fotos, np.float32)))).numpy() * desv + media).reshape(len(fotos), -1, 3)
    return mirar

def pasar_filtro(imagen, filtro):
    """Desliza un filtro por toda la foto."""
    return torch.nn.functional.conv2d(torch.tensor(imagen, dtype=torch.float32)[None, None], torch.tensor(filtro, dtype=torch.float32)[None, None])[0, 0].numpy()

print("Taller listo. Hilos:", torch.get_num_threads())
'''

P = [md(r'''
# P3.8 · Sin pegatinas

**Etapa 3, se reconoce. Cuaderno de práctica.** Va después de C3.7.

## Qué vas a hacer hoy

Llevamos desde el principio haciendo una pequeña trampa. La mano encuentra sus yemas porque las hemos pintado de colores chillones. Tú no llevas las yemas pintadas, y sabes encontrarlas.

Hoy se las despintamos. La mano tendrá que **reconocer la forma de sus dedos** en una foto gris y pequeña, y decir dónde está cada yema en milímetros. Con una **red convolucional**, la familia de redes que enseñó a ver a los ordenadores.

Y lo más bonito es quién le enseña. Para aprender a mirar hacen falta miles de fotos con su respuesta. En las empresas las ponen personas, a mano. Aquí no hará falta nadie: **su propio cuerpo enseñará a sus ojos**.

Al terminar:

- Sabrás qué es un filtro y qué es una capa convolucional.
- Tu red verá las yemas con un error de **pocos milímetros**, incluso las tapadas.
- Y descubrirás, con pruebas, lo frágil que es: qué la rompe, y cómo empezar a arreglarlo.

Hay cuatro «✏ Tu turno». Calcula unas dos horas. Tres celdas entrenan redes y tardan alrededor de un minuto cada una.
'''), recuerda([
    ("¿Qué hace una neurona con lo que le llega?", "Multiplica cada entrada por su peso y lo suma: un producto escalar. Después, el codo."),
    ("¿Qué calcula `yema_con_geometria`?", "Dónde está la yema, a partir de los ángulos de los motores y del plano."),
    ("¿Qué se le escapaba a la mano al llegar mirándose, en P3.7?", "La profundidad. Y dependía de una pegatina de color."),
]), md('''
## 1. Preparar el taller

El de siempre. Las fotos de hoy son de 64 × 48 puntos y en gris: 3.072 números. En una foto así tú también dudarías.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + PLANO + GEOMETRIA + DESNUDA + CORRECTOR + EXTRA, True), md('''
## 2. Se acabó la trampa
'''), code('''postura = [20, 5, 35, 30, 45, 0, 55, 40, 15, -5, 15, 10, 45, 30, 20, 15]
ponerse(postura)
con_pegatinas, antes = foto(), yemas_de(foto())
quitar_pegatinas()
sin_pegatinas, despues = foto(), yemas_de(foto())
pequena = fotografiar([postura])[0][0]

figura, cuadros = plt.subplots(1, 3, figsize=(13, 3.4))
for cuadro, imagen, titulo in [(cuadros[0], con_pegatinas, "hasta ayer"), (cuadros[1], sin_pegatinas, "sin pegatinas"), (cuadros[2], pequena, "lo que verá la red: 64 x 48, en gris")]:
    cuadro.imshow(imagen, cmap="gray", vmin=0, vmax=255)
    cuadro.set_title(titulo, fontsize=10.5)
    cuadro.axis("off")
plt.show()
print("Con pegatinas encontraba", int((~np.isnan(antes[:, 0])).sum()), "yemas. Sin ellas,", int((~np.isnan(despues[:, 0])).sum()))'''), md(r'''
**Ciega.** El color era lo único que sabía buscar.

## 3. Un filtro: un detector que se pasea

¿Cómo se busca una **forma**? Con una plantilla pequeña de números, por ejemplo de 3 × 3, que se pasea por toda la foto. En cada sitio pregunta: *«¿este trozo se parece a lo que yo busco?»*. Y eso ya sabes calcularlo. Es el **producto escalar** de C3.6: multiplicar uno a uno y sumar.

Este filtro busca **bordes** en los que arriba está oscuro y abajo claro:

$$\begin{bmatrix} -1 & -1 & -1 \\ 0 & 0 & 0 \\ 1 & 1 & 1 \end{bmatrix}$$

En un trozo liso, lo de arriba y lo de abajo se anulan: sale 0. En un borde, sale un número grande.
'''), *turno('''
Calcula la respuesta del filtro en un trozo de foto del mismo tamaño.

La celda pasea después tres filtros por toda la foto.
''', '''def respuesta(trozo, filtro):
    return ...

borde = np.array([[-1.0, -1, -1], [0, 0, 0], [1, 1, 1]])
comprueba(limpio(respuesta_de(respuesta, np.array([[10.0, 10, 10], [50, 50, 50], [90, 90, 90]]), borde)), 240.0)
if hecho(respuesta, borde, borde):
    print("en un trozo liso:", limpio(respuesta(np.full((3, 3), 70.0), borde)))
    figura, cuadros = plt.subplots(1, 4, figsize=(14, 3))
    for cuadro, imagen, titulo in [(cuadros[0], pequena, "la foto"), (cuadros[1], pasar_filtro(pequena, borde), "claro debajo de oscuro"),
                                   (cuadros[2], pasar_filtro(pequena, borde.T), "claro a la derecha de oscuro"), (cuadros[3], pasar_filtro(pequena, np.ones((3, 3)) / 9), "la media: desenfoca")]:
        cuadro.imshow(imagen, cmap="gray")
        cuadro.set_title(titulo, fontsize=10.5)
        cuadro.axis("off")
    plt.show()''', [
    '''    return (trozo * filtro).sum()'''],
    "`(trozo * filtro).sum()`.",
    "Cada filtro convierte la foto en **otra foto**: un mapa de dónde está lo que él busca. En blanco, *«aquí sí»*; en negro, *«aquí, justo al revés»*.",
    titulo="El detector"), md('''
> **Para recordar:** un filtro es una neurona pequeñita que mira un trozo de foto y se pasea por toda ella.

## 4. La red convolucional

Una **capa convolucional** son varios filtros a la vez. Y aquí viene la gracia: los números de los filtros **no los eliges tú**. Son mandos, y se aprenden bajando la cuesta, como siempre.

Se apilan varias. La primera capa busca bordes en la foto. La segunda pasea sus filtros por los mapas de la primera, y encuentra **combinaciones de bordes**: esquinas, curvas. La tercera, combinaciones de combinaciones: puntas, articulaciones.

En PyTorch: `torch.nn.Conv2d(entran, salen, tamaño, stride=2, padding=1)`.

- `entran` y `salen`: cuántos mapas recibe y cuántos filtros tiene.
- `tamaño`: 3 quiere decir filtros de 3 × 3.
- `stride=2`: avanza de dos en dos. El mapa que sale mide **la mitad** por cada lado.
- `padding=1`: un marco de ceros alrededor, para poder mirar los bordes.

Al final, las 48 × 64 posiciones se han quedado en 6 × 8, y dos capas normales, como las de P3.5, convierten los mapas en milímetros.
'''), *turno('''
La primera capa ya está. Escribe la segunda (de `filtros` a `2 * filtros`) y la tercera (de `2 * filtros` a `4 * filtros`), las dos de tamaño 3, con `stride=2` y `padding=1`.
''', '''def construir_ojos(filtros, salidas):
    segunda = ...
    tercera = ...
    if segunda is ... or tercera is ...: return ...
    return torch.nn.Sequential(
        torch.nn.Conv2d(1, filtros, 5, stride=2, padding=2), torch.nn.ReLU(),
        segunda, torch.nn.ReLU(),
        tercera, torch.nn.ReLU(),
        torch.nn.Flatten(),                                    # los mapas, puestos en una sola fila de números
        torch.nn.Linear(4 * filtros * 6 * 8, 64), torch.nn.ReLU(),
        torch.nn.Linear(64, salidas))

if hecho(construir_ojos, 12, 3):
    red, x = construir_ojos(12, 3), torch.zeros(1, 1, 48, 64)
    for vagon in red:
        x = vagon(x)
        if type(vagon).__name__ in ("Conv2d", "Linear"):
            print(f"{type(vagon).__name__:<8} {sum(m.numel() for m in vagon.parameters()):>7} mandos → salen", " x ".join(str(n) for n in x.shape[1:]))
    comprueba(sum(m.numel() for m in red.parameters()), 161059)
else:
    print("✏ Todavía no: faltan las dos capas")''', [
    '''    segunda = torch.nn.Conv2d(filtros, 2 * filtros, 3, stride=2, padding=1)''',
    '''    tercera = torch.nn.Conv2d(2 * filtros, 4 * filtros, 3, stride=2, padding=1)'''],
    "`torch.nn.Conv2d(filtros, 2 * filtros, 3, stride=2, padding=1)`, y la otra igual con `2 * filtros` y `4 * filtros`.",
    "Mira dónde están los mandos: las tres capas que **ven** suman poco más de trece mil. Casi todo se va en la primera capa normal, la que junta los mapas.",
    titulo="Apilar detectores"), md('''
## 5. El cuerpo enseña a los ojos

Falta el maestro. Para cada foto hay que saber dónde estaban las yemas. ¿Quién lo dice, si no se ven?

**Los sensores de los motores.** En el momento de la foto, la mano siente sus ángulos, y con la geometría de P3.6 calcula dónde tiene cada yema. No necesita verla. Así que puede decirse a sí misma: *«lo que estoy viendo ahora es una yema en este sitio»*.

Eso se llama **aprendizaje autosupervisado**: las respuestas las pone el propio robot. Gratis, sin cansarse y a cualquier hora.
'''), *turno('''
Pon las etiquetas de una foto. `angulos` son los 16 que marcan los sensores: al dedo `d` le tocan los cuatro que empiezan en `4 * d`.
''', '''def etiquetas(angulos):
    """Dónde está cada yema, según el cuerpo: cuatro filas y tres columnas."""
    return np.array([yema_con_geometria(PLANOS[d], ...) for d in range(4)])

ponerse(postura)
prueba = respuesta_de(etiquetas, sensores())
if type(prueba) == str: print("✏ Todavía no: faltan los cuatro ángulos de cada dedo")
else:
    comprueba(bool(np.abs(prueba - donde_estan()).max() < 0.1), True)
    print("Lo que dice el cuerpo, sin mirar:")
    for dedo, sitio in zip(DEDOS, prueba):
        print(f"   {dedo:<8}", numeros(sitio, 1))''', [
    '''    return np.array([yema_con_geometria(PLANOS[d], angulos[4 * d:4 * d + 4]) for d in range(4)])'''],
    "`angulos[4 * d:4 * d + 4]`.",
    "Un robot de verdad hace esto mismo en su primera mañana: se mueve delante de su cámara y aprende a reconocerse. En una empresa, etiquetar a mano dos mil fotos con cuatro puntos cada una son varios días de trabajo.",
    titulo="Las respuestas, gratis"), md('''
## 6. Primero, un dedo

Se mueve solo el índice. Ochocientas fotos para aprender y cien para el examen:
'''), code('''listo = hecho(construir_ojos, 12, 3) and type(respuesta_de(etiquetas, sensores())) != str
if listo:
    empieza = time.time()
    solo_indice = np.array(posturas_al_azar(900, np.random.default_rng(38)))
    solo_indice[:, 4:] = RELAJADA[4:]
    fotos, sensados, _ = fotografiar(solo_indice)
    print("900 fotos en", round(time.time() - empieza), "segundos")
    empieza = time.time()
    respuestas = np.array([etiquetas(a) for a in sensados])[:, 0]
    mirar_indice = entrenar_ojos(construir_ojos, fotos[:800], respuestas[:800], epocas=18)
    print("Entrenada en", round(time.time() - empieza), "segundos")
    print("En 100 fotos nuevas falla, de media,", con_coma(error_en_mm(mirar_indice(fotos[800:]), respuestas[800:])), "milímetros")
    print("Contestar siempre lo mismo fallaría  ", con_coma(error_en_mm(np.tile(respuestas[:800].mean(axis=0), (100, 1)), respuestas[800:])))
else:
    print("Primero, los ejercicios de los apartados 4 y 5")'''), md('''
En esas fotos, un punto son unos **cinco milímetros y medio** de mano. La red falla **menos de un punto**. ¿Cómo es posible? Porque no mira un punto: combina muchos. Un borde que pasa de gris claro a gris oscuro dice, con su tono, por dónde pasa exactamente.

## 7. La mano entera

Ahora se mueven los cuatro dedos a la vez. Se cruzan, se tapan, y todos se parecen. Dos mil fotos:
'''), code('''if listo:
    empieza = time.time()
    ordenes = np.array(posturas_al_azar(2100, np.random.default_rng(380)))
    fotos, sensados, _ = fotografiar(ordenes)
    respuestas = np.array([etiquetas(a) for a in sensados])
    print("2.100 fotos en", round(time.time() - empieza), "segundos")
    empieza = time.time()
    mirar_mano = entrenar_ojos(construir_ojos, fotos[:2000], respuestas[:2000], epocas=14)
    print("Entrenada en", round(time.time() - empieza), "segundos")
    for d, dedo in enumerate(DEDOS):
        print(f"{dedo:<8} falla, de media, {con_coma(error_en_mm(mirar_mano(fotos[2000:])[:, d], respuestas[2000:, d]))} milímetros")'''), md('''
## 8. Lo que ve la mano: a sí misma

Se mueve como nunca antes la ha visto la red. Las cruces son **lo que la red dice**, dibujadas encima de la foto grande con `a_pixel`. No hay ni un color que la ayude.
'''), code('''if listo:
    quitar_pegatinas()
    ponerse(RELAJADA)
    pequeno = mujoco.Renderer(modelo, 48, 64)
    pequeno.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
    pequeno.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False
    video = []
    for postura_nueva in posturas_al_azar(8, np.random.default_rng(8)):
        mandar(postura_nueva)
        for _ in range(9):
            mujoco.mj_step(modelo, datos, nstep=20)
            pequeno.update_scene(datos, camera="ojo")
            visto = mirar_mano([pequeno.render().mean(axis=2)])[0]
            grande = foto()
            for sitio in visto:
                grande = cruz(grande, a_pixel(sitio))
            video.append(grande)
    pequeno.close()
    mediapy.show_video(video, fps=14, width=560)'''), md('''
Fíjate en los momentos en que una yema queda **tapada** por su propio dedo. La cruz sigue ahí. La red no la ve, pero ve el resto del dedo, y ha aprendido que un dedo así acaba allí.

## 9. ¿Qué está mirando?

¿Seguro que mira el dedo, y no hace alguna trampa? Se puede preguntar. Tapamos un cuadradito de la foto con gris y miramos cuánto cambia la respuesta. Donde cambia mucho, **ahí estaba mirando**.
'''), code('''def en_que_se_fija(mirar, imagen, d):
    """Cuánto se mueve la respuesta del dedo d, en milímetros, al tapar cada trozo de la foto."""
    normal, mapa = mirar([imagen])[0][d], np.zeros((12, 16))
    tapadas = []
    for f in range(12):
        for c in range(16):
            tapada = imagen.copy()
            tapada[max(4 * f - 2, 0):4 * f + 6, max(4 * c - 2, 0):4 * c + 6] = imagen.mean()
            tapadas.append(tapada)
    return np.linalg.norm(mirar(tapadas)[:, d] - normal, axis=1).reshape(12, 16)

if listo:
    figura, cuadros = plt.subplots(1, 4, figsize=(14, 3))
    for d, cuadro in enumerate(cuadros):
        mapas = [en_que_se_fija(mirar_mano, imagen, d) for imagen in fotos[2000:2012]]
        cuadro.imshow(fotos[2000:2012].mean(axis=0), cmap="gray", extent=[0, 64, 48, 0])
        cuadro.imshow(np.mean(mapas, axis=0), cmap="hot", alpha=0.55, extent=[0, 64, 48, 0], interpolation="bilinear")
        cuadro.set_title("para saber dónde está el " + ["índice", "corazón", "anular", "pulgar"][d], fontsize=9.5)
        cuadro.axis("off")
    plt.show()'''), md('''
Para cada dedo mira, sobre todo, **ese dedo**. Nadie le ha dicho cuál es cuál. Y fíjate en la mancha de más arriba, donde muchas veces solo hay suelo: también mira **si la yema está ahí o no está**. Que un sitio esté vacío es información.

## 10. La mente del robot: qué la rompe

Hasta aquí parece que ve como tú. Vamos a cambiarle el mundo **un poco**: menos luz, el ojo movido medio centímetro, y otro suelo. Tú ni lo notarías.
'''), code('''def examinar(mirar, cuantas=60):
    """El error en milímetros cuando cambia el mundo, y una foto de cada mundo. Al acabar, todo queda como estaba."""
    ojo, suelo, luz = modelo.camera("ojo").id, modelo.mat("groundplane").id, modelo.vis.headlight.diffuse.copy()
    sitio_del_ojo, dibujo, color = modelo.cam_pos[ojo].copy(), modelo.mat_texid[suelo].copy(), modelo.mat_rgba[suelo].copy()
    posturas, notas, muestras = posturas_al_azar(cuantas, np.random.default_rng(99)), {}, {}
    for nombre in ["todo igual", "menos luz", "ojo movido 5 mm", "suelo blanco"]:
        if nombre == "menos luz":
            modelo.vis.headlight.diffuse[:] = luz * 0.6
        if nombre == "ojo movido 5 mm":
            modelo.cam_pos[ojo] = sitio_del_ojo + [0, 0.005, 0]
        if nombre == "suelo blanco":
            modelo.mat_texid[suelo], modelo.mat_rgba[suelo] = -1, [0.8, 0.75, 0.65, 1]
        nuevas, _, reales = fotografiar(posturas)
        notas[nombre], muestras[nombre] = error_en_mm(mirar(nuevas), reales), nuevas[0]
        modelo.vis.headlight.diffuse[:], modelo.cam_pos[ojo], modelo.mat_texid[suelo], modelo.mat_rgba[suelo] = luz, sitio_del_ojo, dibujo, color
    return notas, muestras

if listo:
    notas, muestras = examinar(mirar_mano)
    figura, cuadros = plt.subplots(1, 4, figsize=(14, 3))
    for cuadro, (nombre, nota) in zip(cuadros, notas.items()):
        cuadro.imshow(muestras[nombre], cmap="gray", vmin=0, vmax=255)
        cuadro.set_title(f"{nombre}: falla {con_coma(nota, 0)} mm", fontsize=10.5)
        cuadro.axis("off")
    plt.show()'''), md('''
**Un desastre.** Con el suelo blanco contesta sitios que ni existen. Le iría mejor contestando siempre lo mismo.

No ha aprendido «cómo es un dedo». Ha aprendido «cómo es un dedo **en esta habitación, con esta luz y este suelo**». Para ella, todo eso formaba parte de la pregunta. Es sobreajuste de P3.5, pero al mundo: los datos nuevos del examen eran nuevos en las posturas, y **viejos en todo lo demás**.

> **Para recordar:** una red solo es de fiar en un mundo parecido al que la entrenó. El examen tiene que parecerse al día de trabajo.

### El primer remedio: que haya visto de todo

Si la luz cambia, que la vea cambiar mientras aprende. No hace falta repetir las fotos: basta con **multiplicar** cada una por un número al azar. La respuesta sigue siendo la misma, porque el dedo no se ha movido.
'''), *turno('''
`fotos` es un lote, y `factores` tiene un número al azar entre 0,4 y 1,3 para cada foto. Devuelve las fotos con su luz cambiada.
''', '''def cambiar_la_luz(fotos):
    factores = 0.4 + 0.9 * torch.rand(len(fotos), 1, 1)
    return ...

prueba = cambiar_la_luz(torch.full((200, 2, 2), 100.0))
comprueba(prueba if prueba is ... else [bool(38 < float(prueba.min()) < 60), bool(110 < float(prueba.max()) < 131), bool((prueba[0] == prueba[0, 0, 0]).all())], [True, True, True])
if listo and hecho(cambiar_la_luz, torch.ones(2, 2, 2)):
    empieza = time.time()
    mirar_con_luces = entrenar_ojos(construir_ojos, fotos[:2000], respuestas[:2000], epocas=14, variar=cambiar_la_luz)
    print("Entrenada en", round(time.time() - empieza), "segundos")
    notas_con_luces, _ = examinar(mirar_con_luces)
    print(f"{'':<18}{'antes':>7}{'con luces variadas':>21}")
    for nombre in notas:
        print(f"{nombre:<18}{con_coma(notas[nombre]):>7}{con_coma(notas_con_luces[nombre]):>21}")''', [
    '''    return fotos * factores'''],
    "`fotos * factores`.",
    "Con menos luz mejora muchísimo, y a cambio pierde un poquito cuando todo es igual. El suelo y el ojo no los ha visto cambiar. De rebote mejoran algo, pero siguen fallando mucho: solo aprende a ignorar **lo que ha visto variar**. Esta idea se llama *aumento de datos*, y llevada al extremo es lo que permitirá pasar del simulador a un robot de verdad.",
    titulo="Ver con otras luces"), md('''
**1. ¿Qué percibe y qué se le escapa?**
3.072 grises. Ningún color, ninguna distancia. Se le escapa lo que no cabe en un punto, y todo lo que nunca ha visto cambiar.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que el mundo es siempre su habitación. Y no sabe que lo cree. Cuando le cambias el suelo no dice *«no entiendo»*: contesta un sitio a más de veinte centímetros con la misma seguridad.

**3. ¿Cómo decide?**
Con 12 filtros, luego 24, luego 48, y al final una suma. El mapa del apartado 9 enseña que usa cada dedo para contestar por ese dedo.

**4. ¿Qué ha cambiado dentro al aprender?**
Los filtros. Empezaron siendo ruido, y se han vuelto detectores. Nadie los ha dibujado.

**5. ¿Qué ayuda necesita ahora?**
**Variedad**: ver su mano en muchos sitios. Y algo que la avise cuando no entiende. Fíjate en que ya tiene con qué: su cuerpo le dice dónde está la yema, y sus ojos, también. Si no coinciden, **algo pasa**. Es el tema 3.9.
'''), md('''
## 11. Dónde está el aprendizaje

Mira la cadena entera, que es de lo mejor del curso. La mano balbuceó. Con el plano de su cuerpo supo dónde estaban sus yemas sin verlas. Con eso se enseñó a sí misma a **verlas**. Un sentido ha educado a otro.

**Con un bebé.** Se pasa horas mirándose las manos, desde los dos o tres meses. Mueve, siente y ve a la vez. Lo que siente su brazo y lo que ven sus ojos van juntos, y cada uno enseña al otro. Y nuestro cerebro también tiene neuronas que buscan bordes en una zona pequeña de lo que vemos: se descubrieron en los años sesenta, en gatos, e inspiraron estas redes.

**Dónde falla la comparación.** Un bebé reconoce su mano de noche, con guantes, en otra casa. Ha visto un mundo que cambia sin parar. La red solo ha visto una habitación.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Que un sentido enseñe a otro | En la etapa 4, con el tacto |
| Red convolucional | En 6.3 y 7.3, para ver un cubo y un vaso |
| Cambiar la luz a propósito | En la etapa 14, para salir del simulador |
| Tapar y ver qué cambia | En 3.10, dentro de la red |
'''), md('''
## 12. Hito 3.8

**Menos de 10 milímetros con un dedo, y menos de 20 con la mano entera**, sin pegatinas y con fotos recién hechas. Además, con **menos luz** tiene que quedarse por debajo de 15: para eso hace falta tu último ejercicio.
'''), code('''fallos = 0
if not (listo and hecho(cambiar_la_luz, torch.ones(2, 2, 2))):
    print("Faltan ejercicios por hacer: repasa los apartados 4, 5 y 10")
    fallos = 1
else:
    examen = np.array(posturas_al_azar(80, np.random.default_rng(3800)))
    solo_uno = examen.copy()
    solo_uno[:, 4:] = RELAJADA[4:]
    nuevas_uno, _, reales_uno = fotografiar(solo_uno)
    nuevas, _, reales = fotografiar(examen)
    luz = modelo.vis.headlight.diffuse.copy()
    modelo.vis.headlight.diffuse[:] = luz * 0.6
    oscuras, _, _ = fotografiar(examen)
    modelo.vis.headlight.diffuse[:] = luz
    for nombre, falla, tope in [("un dedo", error_en_mm(mirar_indice(nuevas_uno)[:, 0], reales_uno[:, 0]), 10), ("la mano entera", error_en_mm(mirar_mano(nuevas), reales), 20),
                                ("la mano entera, con menos luz", error_en_mm(mirar_con_luces(oscuras), reales), 15)]:
        print(f"{nombre:<30} falla {con_coma(falla):>5} mm (el tope es {tope})", "" if falla < tope else "  ← no llega")
        if not falla < tope:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 3.8 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `imagen.mean(axis=2)` | La media de rojo, verde y azul: el gris |
| `[:, None]` | Añade una dimensión. PyTorch quiere saber cuántos canales de color hay: uno |
| `torch.nn.Flatten()` | Pone todos los mapas en una sola fila de números |
| `borde.T` | El mismo filtro, tumbado: cambia filas por columnas |
| `extent=[0, 64, 48, 0]` | Para que el mapa pequeño se dibuje estirado encima de la foto |
'''), md('''
## 13. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.7. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `quitar_pegatinas()` | Pinta las yemas del gris de la goma |
| `fotografiar(ordenes)` | Va a cada postura y hace una foto de 64 × 48. Apunta los sensores y, para el examen, los sitios de verdad |
| `entrenar_ojos(...)` | El bucle de P3.5, con fotos en vez de ángulos. Al final da pasos más cortos |
| `pasar_filtro(imagen, filtro)` | Usa la convolución de PyTorch con un filtro escrito a mano |

## 14. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `mat1 and mat2 shapes cannot be multiplied` | Alguna capa no reduce a la mitad: revisa `stride=2` y `padding=1` |
| Falla unos 37 mm y no baja | Contesta siempre la media: no está aprendiendo. Revisa las etiquetas |
| Tarda muchísimo | Cierra otros programas. En Colab, con dos hilos, también puede tardar algo más |
| Muy bien en el examen y fatal en el vídeo | Las fotos del vídeo no se hacen igual que las de entrenar: luz, tamaño o colores |

## 15. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Filtro | Una plantilla pequeña de números que se pasea por la foto |
| Capa convolucional | Muchos filtros a la vez, que se aprenden |
| Mapa | Lo que sale de un filtro: dónde ha encontrado lo suyo |
| Autosupervisado | Que aprende con respuestas que se pone él mismo |
| Aumento de datos | Cambiar los ejemplos sin que cambie la respuesta |

**Sigue en C3.8**, el cuaderno de ciencia: por qué pasear un filtro es tan buena idea, con un experimento que no se olvida.
''')]
