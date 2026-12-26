"""El cuaderno P3.5: la red con PyTorch, de la orden a la posición de la yema. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- N. Lo que usa este cuaderno ---
montar_ojo()

def dibujar_curva(curva, titulo):
    """El error de cada época, en los datos de entrenar y en los nuevos."""
    curva = np.array(curva)
    plt.figure(figsize=(7, 3.4))
    plt.plot(curva[:, 0], curva[:, 1], color=AZUL, linewidth=2, label="en los que ha usado")
    plt.plot(curva[:, 0], curva[:, 2], color=ROJO, linewidth=2, label="en posturas nuevas")
    plt.ylim(0, min(40, curva[:, 1:].max() * 1.05))
    plt.xlabel("épocas")
    plt.ylabel("error (milímetros)")
    plt.title(titulo, fontsize=10.5)
    plt.legend()
    plt.show()

def el_recuerdo_mas_parecido(ordenes_guardadas, sitios_guardados, ordenes_nuevas):
    """El rival de P2.5: para cada orden nueva, contesta lo que pasó en la más parecida de las que recuerda."""
    return np.array([sitios_guardados[((ordenes_guardadas - orden) ** 2).sum(axis=1).argmin()] for orden in ordenes_nuevas])

print("Taller listo. PyTorch", torch.__version__.split("+")[0])
'''

P = [md(r'''
# P3.5 · La mano sabe dónde está su yema

**Etapa 3, se reconoce. Cuaderno de práctica.** Va después de C3.4.

## Qué vas a hacer hoy

Cierra los ojos y tócate la nariz. Lo consigues porque tu cerebro sabe **dónde está tu dedo en el espacio** sin mirarlo. Hoy la mano aprende eso: le das una orden y dice, en milímetros, dónde acabará su yema. Antes de moverse.

Y estrenas herramienta. **PyTorch** es la biblioteca con la que se entrena la mayoría de las redes del mundo. No hace nada que no hayas hecho tú ya: hace las culpas por ti, muy deprisa.

Al terminar:

- Sabrás escribir y entrenar una red **como lo hace un profesional**. Son diez líneas.
- Tu red fallará **menos de un milímetro**, tras 500 balbuceos.
- Verás con tus ojos el **sobreajuste**, el fallo más famoso de la inteligencia artificial.

Hay cuatro «✏ Tu turno». Calcula unas dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Cómo se reparte la culpa en una red?", "Hacia atrás. A cada mando le toca la culpa que le llega por la entrada que recibió."),
    ("¿Cuántos mandos tiene una red de 4 entradas, 64 neuronas y 3 salidas?", "64 × (4 + 1) + 3 × (64 + 1) = 515."),
    ("¿Cuál es la nota que vale de un modelo?", "La que saca en casos que no ha visto."),
]), md('''
## 1. Preparar el taller

El de siempre, más PyTorch. En Colab ya viene instalado. En la Raspberry, la primera vez puede tardar unos minutos en descargarse.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + CORRECTOR + EXTRA, True), md('''
## 2. PyTorch hace las culpas

En C3.4 resolviste a mano, con lápiz, la red más pequeña del mundo: `x = 2`, `w = 3`, `b = −4`, `v = 5`, `c = 1`, y la verdad era 9. La culpa de `w` te salió **40**, y la de `v`, **8**.

PyTorch guarda los números en **tensores**. Un tensor es una tabla de NumPy con memoria: se acuerda de todas las cuentas en las que ha participado. Por eso, cuando le pides las culpas, sabe recorrerlas hacia atrás.

- `torch.tensor(3.0, requires_grad=True)`: un número del que querremos saber la culpa.
- `torch.relu(z)`: el codo.
- `castigo.backward()`: «reparte la culpa hacia atrás». Una sola palabra.
- `w.grad`: la culpa que le ha tocado a `w`.
'''), *turno('''
Escribe la salida de esa red (codo de `w · 2 + b`, por `v`, más `c`) y pide las culpas con `castigo.backward()`.
''', '''w = torch.tensor(3.0, requires_grad=True)
b = torch.tensor(-4.0, requires_grad=True)
v = torch.tensor(5.0, requires_grad=True)
c = torch.tensor(1.0, requires_grad=True)

salida = ...
if salida is not ...:
    castigo = (salida - 9) ** 2
    ...

print("salida:", salida if salida is ... else float(salida.detach()))
if w.grad is None: print("✏ Todavía no: faltan la salida, o la orden de repartir la culpa")
else: comprueba([float(w.grad), float(v.grad)], [40.0, 8.0])''', [
    '''salida = v * torch.relu(w * 2 + b) + c''',
    '''    castigo.backward()'''],
    "`v * torch.relu(w * 2 + b) + c`, y en el otro hueco, `castigo.backward()`.",
    "**40 y 8.** Los mismos números que sacaste con lápiz. PyTorch no es magia: es tu cuaderno P3.4, muy bien hecho.",
    titulo="Las mismas culpas que a mano") , md('''
> **Para recordar:** un tensor es una tabla que recuerda de dónde viene. `backward()` recorre ese recuerdo hacia atrás.
'''), md('''
## 3. Los datos: 500 balbuceos

Esta vez no queremos saber en qué **píxel** se ve la yema, sino en qué **sitio** está. Tres números en milímetros, medidos desde el centro de la palma: hacia **delante**, hacia el **lado** del meñique y hacia **arriba**.

En el simulador, `donde_estan()` lo sabe con exactitud. En un taller de verdad lo mediría un aparato con varias cámaras, como los que se usan para grabar los movimientos de los actores.
'''), code('''empieza = time.time()
ordenes, sitios = balbucear_midiendo(500, np.random.default_rng(35))
ordenes_nuevas, sitios_nuevos = balbucear_midiendo(200, np.random.default_rng(1035))
print(len(ordenes), "balbuceos para entrenar y", len(ordenes_nuevas), "guardados para el examen, en", round(time.time() - empieza), "segundos")
print("orden al índice:", numeros(ordenes[0, :4], 0), "grados → la yema acaba en", numeros(sitios[0, 0], 0), "milímetros")

figura = plt.figure(figsize=(6.5, 5))
cuadro = figura.add_subplot(projection="3d")
for d, color in enumerate(["#d42020", "#0f8a5f", "#8e3bd0", "#c08a00"]):
    cuadro.scatter(*sitios[:, d].T, color=color, s=6, label=["índice", "corazón", "anular", "pulgar"][d])
cuadro.set_xlabel("delante (mm)")
cuadro.set_ylabel("lado (mm)")
cuadro.set_zlabel("arriba (mm)")
cuadro.legend(fontsize=8)
plt.show()'''), md('''
**Qué acabas de ver.** Cada punto es un sitio en el que ha estado una yema. Son **trozos de concha**: la superficie que alcanza cada dedo. La red tiene que aprender esa forma.

La nota también cambia. Ya no son píxeles de una fila, sino la **distancia en el espacio** entre donde dice que estará y donde está: Pitágoras, con tres catetos.
'''), *turno('''
`prediccion` y `verdad` tienen una fila por postura y tres columnas. Calcula la distancia de cada fila y devuelve la **media**.

Resta, eleva al cuadrado, suma por filas (`.sum(axis=1)`), raíz, y media.
''', '''def error_en_mm(prediccion, verdad):
    return ...

comprueba(limpio(error_en_mm(np.array([[0.0, 0, 0], [1, 2, 2]]), np.array([[3.0, 4, 0], [0, 0, 0]]))), 4.0)
if hecho(error_en_mm, sitios[:, 0], sitios[:, 0] + 1):
    indice, yema = ordenes[:, :4], sitios[:, 0]
    indice_nuevo, yema_nueva = ordenes_nuevas[:, :4], sitios_nuevos[:, 0]
    tabla, tabla_nueva = np.column_stack([indice, np.ones(500)]), np.column_stack([indice_nuevo, np.ones(200)])
    rectas = np.linalg.lstsq(tabla, yema, rcond=None)[0]
    print("Los rivales, en las 200 posturas nuevas:")
    print("   contestar siempre la media:  ", con_coma(error_en_mm(yema.mean(axis=0), yema_nueva)), "mm")
    print("   las mejores rectas (P3.3):   ", con_coma(error_en_mm(tabla_nueva @ rectas, yema_nueva)), "mm")
    print("   el recuerdo más parecido:    ", con_coma(error_en_mm(el_recuerdo_mas_parecido(indice, yema, indice_nuevo), yema_nueva)), "mm")''', [
    '''    return np.sqrt(((prediccion - verdad) ** 2).sum(axis=1)).mean()'''],
    "`np.sqrt(((prediccion - verdad) ** 2).sum(axis=1)).mean()`.",
    "Tres rivales, de peor a mejor. Si la red no les gana con claridad, no merece la pena. Ponlos **siempre** antes de entrenar: evita engañarse.",
    titulo="Fallar en milímetros"), md('''
## 4. La red

En PyTorch, una red se monta como un tren, vagón a vagón:

- `torch.nn.Linear(4, 64)`: una capa que recibe 4 números y da 64. Dentro lleva los pesos y los sesgos.
- `torch.nn.ReLU()`: los codos.
- `torch.nn.Sequential(a, b, c)`: el tren entero, en ese orden.
'''), *turno('''
Monta la red de la pregunta de repaso: una capa de `entradas` a `neuronas`, los codos, y otra capa de `neuronas` a `salidas`.
''', '''def construir_red(entradas, neuronas, salidas):
    return ...

if hecho(construir_red, 4, 64, 3):
    red = construir_red(4, 64, 3)
    print(red)
    comprueba(sum(mandos.numel() for mandos in red.parameters()), 515)
else:
    print("✏ Todavía no: cambia los tres puntos por tu respuesta")''', [
    '''    return torch.nn.Sequential(torch.nn.Linear(entradas, neuronas), torch.nn.ReLU(), torch.nn.Linear(neuronas, salidas))'''],
    "`torch.nn.Sequential(torch.nn.Linear(entradas, neuronas), torch.nn.ReLU(), torch.nn.Linear(neuronas, salidas))`.",
    "**515 mandos**, los que calculaste en C3.4. La red ya existe, con sus mandos al azar. Todavía no sabe nada.",
    titulo="Montar el tren"), md('''
## 5. Entrenar

El bucle es el tuyo de P3.4, con lotes de 32 como en C3.3. Dar una vuelta completa a todos los datos se llama una **época**. En cada lote:

1. `optimizador.zero_grad()`: borra las culpas del lote anterior. Si no, se acumulan.
2. La red **predice** con las órdenes de ese lote: `red(zx[lote])`.
3. Se calcula el **castigo**: la media de los fallos al cuadrado.
4. Se reparte la **culpa**: `castigo.backward()`.
5. Se da un **paso** con todos los mandos: `optimizador.step()`.

El *optimizador* es quien da los pasos. Usaremos **Adam**, que es la bola con inercia de C3.3 y además lleva un tamaño de paso distinto para cada mando.
'''), *turno('''
Completa los pasos 2 a 5.
''', '''def una_epoca(red, optimizador, zx, zy):
    for lote in torch.randperm(len(zx)).split(32):     # baraja los datos y los parte de 32 en 32
        optimizador.zero_grad()
        prediccion = ...
        castigo = ...
        ...     # reparte la culpa hacia atrás
        ...     # da un paso

def aprende(una_epoca):
    """Prueba tu época con una red de juguete: ¿baja el castigo?"""
    torch.manual_seed(0)
    zx = torch.randn(200, 4)
    zy = zx[:, :3] * 2
    red = torch.nn.Sequential(torch.nn.Linear(4, 16), torch.nn.ReLU(), torch.nn.Linear(16, 3))
    optimizador = torch.optim.Adam(red.parameters(), lr=0.01)
    castigo = lambda: float(((red(zx) - zy) ** 2).mean().detach())
    antes = castigo()
    for _ in range(20):
        una_epoca(red, optimizador, zx, zy)
    return castigo() / antes

if respuesta_de(aprende, una_epoca) == 1: print("✏ Todavía no: la red no ha cambiado nada")
else: comprueba(bool(respuesta_de(aprende, una_epoca) < 0.2) if hecho(aprende, una_epoca) else respuesta_de(aprende, una_epoca), True)''', [
    '''        prediccion = red(zx[lote])''',
    '''        castigo = ((prediccion - zy[lote]) ** 2).mean()''',
    '''        castigo.backward()     # reparte la culpa hacia atrás''',
    '''        optimizador.step()     # da un paso'''],
    "`red(zx[lote])`, `((prediccion - zy[lote]) ** 2).mean()`, `castigo.backward()` y `optimizador.step()`.",
    "Estas cinco líneas son **las mismas** con las que se entrena una red de miles de millones de mandos. Cambia lo que hay alrededor. El corazón es este.",
    titulo="Una época"), md('''
Alrededor solo falta la intendencia: poner entradas y salidas en desviaciones, convertirlas en tensores, repetir las épocas y apuntar la curva. La función devuelve otra función, `predecir`, que recibe órdenes y contesta en milímetros:
'''), code('''def entrenar(x, y, x_nuevas=None, y_nuevas=None, neuronas=64, epocas=150, semilla=0):
    """Entrena una red desde cero. Devuelve cómo predecir con ella, la curva y la red."""
    torch.manual_seed(semilla)
    media_x, desv_x, media_y, desv_y = x.mean(axis=0), x.std(axis=0), y.mean(axis=0), y.std(axis=0)
    tensor = lambda tabla: torch.tensor(tabla, dtype=torch.float32)
    zx, zy = tensor((x - media_x) / desv_x), tensor((y - media_y) / desv_y)
    red = construir_red(x.shape[1], neuronas, y.shape[1])
    optimizador = torch.optim.Adam(red.parameters(), lr=0.005)

    def predecir(ordenes):
        with torch.no_grad():                                    # solo usarla: no hace falta recordar las cuentas
            return red(tensor((np.atleast_2d(ordenes) - media_x) / desv_x)).numpy() * desv_y + media_y

    curva = []
    for epoca in range(epocas):
        if x_nuevas is not None and (epoca < 10 or epoca % 5 == 0):
            curva.append([epoca, error_en_mm(predecir(x), y), error_en_mm(predecir(x_nuevas), y_nuevas)])
        una_epoca(red, optimizador, zx, zy)
    return predecir, curva, red

listo = hecho(error_en_mm, sitios[:, 0], sitios[:, 0]) and hecho(construir_red, 4, 64, 3) and hecho(aprende, una_epoca) and aprende(una_epoca) < 0.2
if listo:
    empieza = time.time()
    predecir, curva, red = entrenar(indice, yema, indice_nuevo, yema_nueva)
    print("Entrenada en", con_coma(time.time() - empieza), "segundos")
    print("Error en las 200 posturas nuevas:", con_coma(error_en_mm(predecir(indice_nuevo), yema_nueva), 2), "milímetros")
    dibujar_curva(curva, "500 balbuceos")
else:
    print("Primero, los ejercicios de los apartados 3, 4 y 5")'''), md('''
**Menos de un milímetro.** El recuerdo más parecido fallaba casi siete, y las rectas, más de ocho. Con los mismos 500 balbuceos.

Y las dos curvas van **juntas**: lo que cree que sabe y lo que sabe de verdad coinciden.

**Buen sitio para parar.**
'''), md('''
## 6. Sobreajuste

¿Y si la mano hubiera sido vaga, y solo hubiera hecho **quince** balbuceos? La red es la misma.
'''), code('''if listo:
    figura, cuadros = plt.subplots(1, 2, figsize=(11.5, 3.4), sharey=True)
    for cuadro, cuantos, epocas in [(cuadros[0], 15, 1500), (cuadros[1], 500, 150)]:
        _, curva, _ = entrenar(indice[:cuantos], yema[:cuantos], indice_nuevo, yema_nueva, epocas=epocas)
        curva = np.array(curva)
        cuadro.plot(curva[:, 0], curva[:, 1], color=AZUL, linewidth=2, label="en los que ha usado")
        cuadro.plot(curva[:, 0], curva[:, 2], color=ROJO, linewidth=2, label="en posturas nuevas")
        cuadro.set_title(f"{cuantos} balbuceos", fontsize=10.5)
        cuadro.set_xlabel("épocas")
        print(f"con {cuantos:>3} balbuceos: en los suyos falla {con_coma(curva[-1, 1], 2)} mm, y en los nuevos, {con_coma(curva[-1, 2], 2)}")
    cuadros[0].set_ylabel("error (milímetros)")
    cuadros[0].legend()
    plt.show()'''), md('''
Es la recta de los dos puntos de P3.2, en grande. Con quince ejemplos y 515 mandos, la red tiene sitio de sobra para **aprendérselos de memoria**. En los suyos falla casi cero. En los nuevos, más de diez veces más que su hermana.

Eso es el **sobreajuste**: saberse el examen del año pasado. Se reconoce porque las dos curvas **se separan**. Y el error azul, el que baja tan bonito, no avisa de nada.

> **Para recordar:** mira siempre las dos curvas. Si se separan, la red está memorizando.
'''), md('''
## 7. Lo que ve la mano: del espacio a la foto

Ahora júntalo todo. La red dice **dónde estará** la yema, en milímetros. Tu fórmula de P2.4, `a_pixel`, dice **en qué píxel se ve** un sitio del espacio. Una detrás de otra: de la orden, a la foto. La cruz se dibuja **antes** de que la mano se mueva:
'''), code('''if listo:
    ponerse(RELAJADA)
    fotos, distancias = [], []
    for orden in ordenes_nuevas[:14]:
        donde = predecir(orden[:4])[0]
        pixel = a_pixel(donde)
        fotos += [cruz(foto(), pixel)] * 3                       # primero la predicción...
        mandar(orden)
        for _ in range(8):                                       # ... y luego el movimiento
            mujoco.mj_step(modelo, datos, nstep=25)
            fotos.append(cruz(foto(), pixel))
        fotos += fotos[-1:] * 4
        distancias.append(np.hypot(*(yemas_de(foto())[0] - pixel)))
    mediapy.show_video(fotos, fps=15, width=480)
    print("La cruz queda, de media, a", con_coma(np.mean(distancias)), "píxeles del centro de la mancha roja")'''), md('''
La cruz espera, y la yema va hacia ella. La mano **anticipa su propia imagen**.

Esos píxeles que se aparta no son culpa de la red: la cruz señala el **centro de la pieza**, y el ojo solo ve la parte que mira hacia él. Es lo que descubriste en P2.4.
'''), md('''
## 8. La mente del robot
'''), code('''if listo:
    # Prueba 1: qué motor cree que manda más. Se mueve cada uno 5 grados y se mira cuánto cambia su predicción
    centro = np.array(RELAJADA[:4], float)
    for m in range(4):
        otra = centro.copy()
        otra[m] += 5
        cree = np.linalg.norm(predecir(otra)[0] - predecir(centro)[0])
        reales = []
        for orden in (centro, otra):
            completa = list(RELAJADA)
            completa[:4] = orden.tolist()
            ponerse(completa)
            reales.append(donde_estan()[0])
        print(f"Prueba 1. {NOMBRES[m]:<15} 5 grados más: cree que la yema se mueve {con_coma(cree)} mm | se mueve {con_coma(np.linalg.norm(reales[1] - reales[0]))}")

    # Prueba 2: fuera de lo que ha vivido
    for nombre, orden in [("el índice empuja al corazón", [25, 20, 30, 20]), ("más doblado que nunca", [90, 0, 95, 80])]:
        completa = list(RELAJADA)
        completa[:4] = orden
        ponerse(completa)
        print(f"Prueba 2. {nombre}: falla {con_coma(np.linalg.norm(predecir(orden)[0] - donde_estan()[0]))} mm")

    # Prueba 3: ¿y una sola red para los cuatro dedos?
    _, curva_junta, _ = entrenar(ordenes, sitios.reshape(500, 12), ordenes_nuevas, sitios_nuevos.reshape(200, 12), epocas=1)
    predecir_todo, _, _ = entrenar(ordenes, sitios.reshape(500, 12), neuronas=128)
    junto = predecir_todo(ordenes_nuevas).reshape(200, 4, 3)[:, 0]
    print("Prueba 3. Una red con los 16 motores y las 4 yemas: en el índice falla", con_coma(error_en_mm(junto, yema_nueva), 1), "mm")'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Las cuatro **órdenes**, no lo que pasa. Si el dedo choca, no se entera.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Por primera vez, algo muy parecido a la verdad. En la prueba 1 sabe que un grado del nudillo mueve la yema más que uno de la punta, y cuánto. Nadie le ha dicho lo que mide un hueso. Pero también cree que está **sola en el mundo**: en la prueba 2, cuando el corazón estorba, falla varias veces más. Y más allá de lo que ha vivido, contesta un disparate de varios centímetros sin inmutarse: ni ha visto posturas tan cerradas, ni sabe que ahí el dedo se topa con la mano.

**3. ¿Cómo decide?**
Con 64 dobleces. Cada postura enciende unas neuronas y apaga otras.

**4. ¿Qué ha cambiado dentro al aprender?**
515 números, que ocupan menos que una sola foto pequeña de tu álbum. Y con ellos sabe contestar a **infinitas** órdenes. ¿Hay ahí dentro algo parecido a un hueso o a una articulación? Es una pregunta muy seria, y la contestaremos con pruebas en 3.10.

**5. ¿Qué ayuda necesita ahora?**
La prueba 3 da una pista. La red que recibe los 16 motores falla varias veces más, porque tiene que descubrir ella sola que el pulgar no mueve el índice. **Partir bien el problema** es ayudar, y vale tanto como tener más datos.
'''), md('''
## 9. Dónde está el aprendizaje

Compara las tres maneras de saber lo mismo que has construido en la etapa:

| | Lo que guarda | Error con 500 balbuceos |
|---|---|---|
| El recuerdo más parecido | Las 500 experiencias | Casi 7 mm |
| Las mejores rectas | 15 números | Más de 8 mm |
| La red | 515 números | Menos de 1 mm |

La primera recuerda y no entiende. La segunda resume demasiado. La red encuentra **la forma**.

**Con un bebé.** Los niños también pasan por una época de sobreajuste: el que ha aprendido a abrir **esa** puerta, y ante otra manilla no sabe qué hacer. La cura es la misma: ver muchas puertas.

**Dónde falla la comparación.** Un niño que ve una sola jirafa reconoce jirafas toda la vida. Una red necesita muchas. Cómo se aprende tanto de tan poco sigue sin saberse del todo.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| `una_epoca` | En 3.8, 3.10, 3.11, y en cada red de aquí en adelante |
| De la orden al sitio | En 3.7, al revés: del sitio que quiero a la orden |
| Las dos curvas | En 3.11, para diagnosticar averías |
| Un rival tonto antes de entrenar | En 5.8, para saber si un robot ha aprendido de verdad |
'''), md('''
## 10. Hito 3.5

**Menos de 3 milímetros de error en posturas nuevas, con 500 balbuceos.**

El hito entrena con tu código una red para **cada dedo**, y las examina con 100 posturas recién hechas. Pide menos de 3 mm en los cuatro, y menos de la **mitad** que el recuerdo más parecido.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3, 4 y 5")
    fallos = 1
else:
    if abs(float(error_en_mm(np.array([[0.0, 0, 0]]), np.array([[2.0, 3, 6]]))) - 7) > 0.001:
        print("error_en_mm no mide bien la distancia")
        fallos = fallos + 1
    examen_ordenes, examen_sitios = balbucear_midiendo(100, np.random.default_rng(350))
    for d, nombre in enumerate(["índice", "corazón", "anular", "pulgar"]):
        x, y = ordenes[:, 4 * d:4 * d + 4], sitios[:, d]
        x_examen, y_examen = examen_ordenes[:, 4 * d:4 * d + 4], examen_sitios[:, d]
        predecir_dedo, _, _ = entrenar(x, y, semilla=d)
        distancia = lambda p: float(np.linalg.norm(p - y_examen, axis=1).mean())           # la nota la pone el hito
        de_la_red, del_recuerdo = distancia(predecir_dedo(x_examen)), distancia(el_recuerdo_mas_parecido(x, y, x_examen))
        bien = de_la_red < 3 and de_la_red < del_recuerdo / 2
        print(f"{nombre:<8} la red falla {con_coma(de_la_red, 2)} mm | el recuerdo más parecido, {con_coma(del_recuerdo, 1)}", "" if bien else "  ← no llega")
        if not bien:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 3.5 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `dtype=torch.float32` | Números con decimales de tamaño mediano, que es lo que usan las redes |
| `torch.randperm(len(zx)).split(32)` | Una lista barajada de posiciones, partida en trozos de 32 |
| `with torch.no_grad():` | «Ahora solo la uso, no apuntes las cuentas». Va más rápido |
| `mandos.numel()` | Cuántos números hay en ese grupo de mandos |
| `.detach()` | Saca un número de la red, sin su memoria, para poder imprimirlo |
| `sitios.reshape(500, 12)` | Los mismos números, colocados en 12 columnas en vez de 4 × 3 |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de siempre. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `try: import torch` | Si PyTorch no está, instala la versión para procesador, que ocupa mucho menos |
| `donde_estan()` | Pregunta al simulador el centro de cada yema y lo pasa a milímetros |
| `balbucear_midiendo(...)` | Como P2.5, pero sin fotos: por eso va tan deprisa |
| `a_pixel(punto)` | Tu fórmula de P2.4: restar el ojo, medir hacia su derecha, su arriba y su delante, y dividir entre lo lejos que está |
| `el_recuerdo_mas_parecido(...)` | Tu `recordar` de P2.5, para muchas órdenes a la vez |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El castigo no baja nada | Falta `optimizador.step()`, o el `backward()` |
| Baja un poco y luego se vuelve loco | Falta `zero_grad()`: las culpas se acumulan de un lote a otro |
| `expected Float but got Double` | Falta `dtype=torch.float32` al crear el tensor |
| La instalación de PyTorch falla | Necesita unos 2 GB libres y conexión. Vuelve a ejecutar la celda |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| PyTorch | La biblioteca que hace las culpas y los pasos por ti |
| Tensor | Una tabla que recuerda las cuentas en las que ha participado |
| Época | Una vuelta completa a todos los datos |
| Optimizador | El que da los pasos. Adam es el más usado |
| Sobreajuste (*overfitting*) | Aprenderse los datos de memoria y fallar en los nuevos |

**Sigue en C3.5**, el cuaderno de ciencia: por qué hay que parar a tiempo, cómo se hace trampa sin querer y cuántos datos hacen falta.
''')]
