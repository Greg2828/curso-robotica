"""El cuaderno C3.6: vectores, matrices y rotaciones. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, PLANO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- O. Lo que usa este cuaderno ---
montar_ojo()

def matriz_de_giro(eje, grados):
    c, s = np.cos(np.radians(grados)), np.sin(np.radians(grados))
    return {"x": np.array([[1, 0, 0], [0, c, -s], [0, s, c]]), "y": np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]),
            "z": np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[eje]

MANITA = [[(-1, -1.2), (1, -1.2), (1, 0.2), (-1, 0.2), (-1, -1.2)], [(-0.8, 0.2), (-0.8, 1.5)], [(-0.27, 0.2), (-0.27, 1.8)],
          [(0.27, 0.2), (0.27, 1.7)], [(0.8, 0.2), (0.8, 1.3)], [(-1, -0.7), (-1.9, 0.2)]]

def dibujar_manita(cuadro, matriz, titulo):
    """Pasa todos los puntos del dibujo de una mano por la matriz. En rojo y verde, dónde acaban las dos flechas básicas."""
    for linea in MANITA:
        cuadro.plot(*np.array(linea).T, color="#d5dadd", linewidth=4, solid_capstyle="round")
        cuadro.plot(*(matriz @ np.array(linea, float).T), color=AZUL, linewidth=4, solid_capstyle="round")
    for columna, color in [(0, ROJO), (1, VERDE)]:
        cuadro.annotate("", xy=matriz[:, columna], xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=color, lw=2.5))
    cuadro.set_xlim(-2.6, 2.6)
    cuadro.set_ylim(-2.6, 2.6)
    cuadro.set_aspect("equal")
    cuadro.set_title(titulo, fontsize=10.5)
    cuadro.set_xticks([])
    cuadro.set_yticks([])

def dibujar_libro(cuadro, giro, titulo):
    """Un libro en el espacio: la portada, con el lomo en rojo, y una flecha que sale de la portada."""
    esquinas = np.array([[-0.7, -1, 0], [0.7, -1, 0], [0.7, 1, 0], [-0.7, 1, 0], [-0.7, -1, 0]]) @ giro.T
    cuadro.plot(*esquinas.T, color=AZUL, linewidth=2.5)
    cuadro.plot(*(np.array([[-0.7, -1, 0], [-0.7, 1, 0]]) @ giro.T).T, color=ROJO, linewidth=5)
    cuadro.quiver(0, 0, 0, *(giro @ np.array([0, 0, 1])), color=VERDE, linewidth=2)
    cuadro.set_xlim(-1.2, 1.2)
    cuadro.set_ylim(-1.2, 1.2)
    cuadro.set_zlim(-1.2, 1.2)
    cuadro.set_title(titulo, fontsize=10)
    cuadro.set_xticklabels([])
    cuadro.set_yticklabels([])
    cuadro.set_zticklabels([])

print("Taller listo.")
'''

C = [md(r'''
# C3.6 · Máquinas de girar flechas

**Etapa 3, se reconoce. Cuaderno de ciencia.** Acompaña a P3.6.

## Qué vas a entender hoy

En P3.6 usaste matrices como quien usa un taladro. Hoy lo abrimos. Con cuatro ideas tendrás casi toda el álgebra que lleva dentro un robot:

1. El **producto escalar**: cuánto de una flecha va en la dirección de otra.
2. Qué hace **de verdad** una matriz. Se lee en sus columnas.
3. Por qué girar primero así y luego asá **no es lo mismo** que al revés.
4. Cómo se **deshace** un giro. Es lo que hace tu ojo para pasar del mundo a la foto.
5. Y una sorpresa: cada capa de tu red neuronal es una matriz.

Hay cinco «✏ Tu turno». Calcula hora y tres cuartos; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("¿Qué dicen las columnas de una matriz de giro?", "Dónde acaban las flechas básicas: delante, de lado y arriba."),
    ("¿En qué orden se giraba la yema alrededor de sus articulaciones?", "De la última a la primera."),
    ("¿Qué es la correlación?", "La media de los productos, con cada cosa en desviaciones."),
]), md('''
## 1. Preparar el taller

El de siempre.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + PLANO + CORRECTOR + EXTRA, True), md(r'''
## 2. El producto escalar: ¿cuánto vas en mi dirección?

Empujas un carro hacia delante, pero tu fuerza va un poco torcida. ¿Cuánta empuja de verdad? Para eso está el **producto escalar**: se multiplican los números de dos flechas, uno a uno, y se suma.

$$a \cdot b = a_1 b_1 + a_2 b_2 + a_3 b_3$$

- Si van en la misma dirección, sale **grande y positivo**.
- Si son **perpendiculares**, sale **cero**. No se ayudan nada.
- Si van en contra, sale **negativo**.

Ya lo has usado, sin saber su nombre: en la correlación (C3.1), y en cada neurona, que multiplica entradas por pesos y suma. Una neurona pregunta: *«¿cuánto se parece lo que me llega a lo que yo busco?»*.

Y hay una fórmula que lo une con los ángulos: $a \cdot b = \text{largo}_a \cdot \text{largo}_b \cdot \cos(\text{ángulo})$.
'''), *turno('''
Dos huecos: el producto escalar, y el ángulo entre dos flechas. Para el ángulo, divide el producto entre los dos largos: ese es el coseno. `np.arccos` hace el camino de vuelta, del coseno al ángulo.

La celda mide cuánto está doblado un dedo sin mirar ningún sensor, solo con sus flechas.
''', '''def escalar(a, b):
    return ...

def angulo_entre(a, b):
    coseno = ...
    return coseno if coseno is ... else float(np.degrees(np.arccos(np.clip(coseno, -1, 1))))

largo = lambda v: np.sqrt((v ** 2).sum())
comprueba([float(escalar(np.array([1, 2, 3]), np.array([4, 0, -1]))) if hecho(escalar, np.ones(3), np.ones(3)) else escalar(1, 1), respuesta_de(angulo_entre, np.array([1.0, 0, 0]), np.array([0, 5.0, 0]))], [1.0, 90.0])
if hecho(escalar, np.ones(3), np.ones(3)) and hecho(angulo_entre, np.ones(3), np.ones(3)):
    plano = plano_del_fabricante("indice")
    ponerse([20, 0, 50, 30] + RELAJADA[4:])
    nudillo, medio, punta = [datos.joint(TECNICOS[n]).xanchor for n in (0, 2, 3)]
    print("ángulo entre el primer hueso y el segundo:", con_coma(angulo_entre(medio - nudillo, punta - medio)), "grados")
    print("el sensor del motor medio marca          ", con_coma(sensores()[2]), "grados")''', [
    '''    return (a * b).sum()''',
    '''    coseno = escalar(a, b) / (largo(a) * largo(b))'''],
    "`(a * b).sum()`, y `escalar(a, b) / (largo(a) * largo(b))`.",
    "Casi iguales, y sin mirar el sensor. El grado que falta no es un error: con el dedo estirado del todo, esos dos huesos tampoco están en línea recta perfecta. Así se mide el ángulo de una rodilla o de un codo en un vídeo: con tres puntos y un producto escalar.",
    titulo="¿Cuánto vas en mi dirección?"), md('''
## 3. Lo que hace una matriz se lee en sus columnas

Una matriz de 2 × 2 transforma cualquier flecha del plano. Pasemos por varias matrices el dibujo de una mano. En gris, la original; en azul, lo que sale. La flecha roja es la primera columna, y la verde, la segunda:
'''), code('''c, s = np.cos(np.radians(40)), np.sin(np.radians(40))
figura, cuadros = plt.subplots(1, 4, figsize=(14, 3.7))
for cuadro, matriz, titulo in [(cuadros[0], [[c, -s], [s, c]], "gira 40 grados"), (cuadros[1], [[1.4, 0], [0, 0.6]], "ensancha y aplasta"),
                               (cuadros[2], [[-1, 0], [0, 1]], "la otra mano: un espejo"), (cuadros[3], [[1, 0.6], [0, 1]], "la inclina, como la cursiva")]:
    dibujar_manita(cuadro, np.array(matriz, float), titulo)
plt.show()'''), md('''
**La receta:** para saber qué hace una matriz, mira a dónde van las dos flechas básicas. Todo lo demás va detrás, como un dibujo en una goma.

Y para calcular a dónde va una flecha cualquiera: `[3, 2]` es «tres de la primera y dos de la segunda». Pues después también: tres de la **primera columna** y dos de la **segunda**.
'''), *turno('''
Hazlo sin `@`: multiplica cada columna por su número, y suma. `M[:, 0]` es la primera columna.
''', '''def aplicar(M, flecha):
    return ...

comprueba(numeros(respuesta_de(aplicar, np.array([[1.0, 10.0], [2.0, 20.0]]), np.array([3.0, 2.0]))) if hecho(aplicar, np.eye(2), np.ones(2)) else aplicar(np.eye(2), np.ones(2)), [23.0, 46.0])
if hecho(aplicar, np.eye(2), np.ones(2)):
    M = np.array([[c, -s], [s, c]])
    print("a mano:", numeros(aplicar(M, np.array([3.0, 2.0]))), "| con @:", numeros(M @ np.array([3.0, 2.0])))''', [
    '''    return flecha[0] * M[:, 0] + flecha[1] * M[:, 1]'''],
    "`flecha[0] * M[:, 0] + flecha[1] * M[:, 1]`.",
    "Eso es lo que hace `@`. (También se puede ver como el producto escalar de cada **fila** con la flecha: sale lo mismo. En el apartado 5 será la manera cómoda.)",
    titulo="Tanto de una, tanto de otra"), md('''
> **Para recordar:** las columnas de una matriz dicen dónde acaban las flechas básicas. Con eso está dicho todo.
'''), md('''
## 4. El orden importa

Coge un libro y ponlo en la mesa, con la portada hacia arriba. Haz esto **de verdad**:

1. Levántalo 90 grados (gira alrededor del eje que va de izquierda a derecha), y luego gíralo 90 grados sobre la mesa, como una peonza.
2. Vuelve al principio. Ahora, primero la peonza, y luego levántalo.

No acaba igual. Con los números de toda la vida, 3 × 5 y 5 × 3 son lo mismo. Con los giros, **no**.
'''), *turno('''
Multiplicar dos matrices, `segunda @ primera`, da **una sola** matriz que hace las dos cosas seguidas. Se lee de derecha a izquierda: la que toca antes a la flecha es la que está pegada a ella.

Escribe la matriz que gira **primero** con `primera` y **después** con `segunda`.
''', '''def una_y_luego_otra(primera, segunda):
    return ...

levantar, peonza = matriz_de_giro("x", 90), matriz_de_giro("z", 90)
prueba = una_y_luego_otra(levantar, peonza)
comprueba(prueba if prueba is ... else numeros(prueba @ np.array([0.0, 0.0, 1.0]) + 0.0), [1.0, 0.0, 0.0])
if hecho(una_y_luego_otra, levantar, peonza):
    figura = plt.figure(figsize=(12.5, 4))
    for n, (giro, titulo) in enumerate([(np.eye(3), "al empezar"), (una_y_luego_otra(levantar, peonza), "levantar y luego peonza"), (una_y_luego_otra(peonza, levantar), "peonza y luego levantar")], 1):
        dibujar_libro(figura.add_subplot(1, 3, n, projection="3d"), giro, titulo)
    plt.show()''', [
    '''    return segunda @ primera'''],
    "`segunda @ primera`. Al revés de como se lee.",
    "En rojo, el lomo; la flecha verde sale de la portada. Este es el error más común de quien empieza con robots, y también el más caro: un brazo que gira en el orden equivocado no va «un poco mal», va a otro sitio.",
    titulo="Primero y después"), md('''
Por eso en P3.6 insistíamos en «de la última a la primera». Las cuatro matrices del dedo, multiplicadas, dan **una** que lo resume todo.

**Buen sitio para parar.**
'''), md(r'''
## 5. Deshacer un giro: del mundo a tu ojo

Si una matriz gira 30 grados, ¿cuál la deshace? La que gira −30. Pero hay algo mejor: para **cualquier** giro, por raro que sea, basta con cambiar filas por columnas. Se llama **traspuesta**, y se escribe `M.T`.

¿Por qué funciona? La traspuesta tiene las flechas básicas, ya giradas, en sus **filas**. Y una fila por una flecha es un producto escalar: *«¿cuánto vas en la dirección de mi delante? ¿Y de mi lado? ¿Y de mi arriba?»*. O sea: te dice cómo se ve esa flecha **desde el que está girado**.

Eso es, exactamente, lo que hace el ojo de la mano. Tiene su derecha, su arriba y su delante. Un punto del mundo, visto por él, son tres productos escalares.
'''), *turno('''
Construye la matriz del ojo: sus tres **filas** son sus tres direcciones. `np.array([derecha, arriba, delante])` las apila.

Con ella, un punto visto desde el ojo es `matriz @ (punto − ojo)`.
''', '''def matriz_del_ojo(derecha, arriba, delante):
    return ...

derecha, arriba, delante = mirar_desde(OJO_SITIO, OJO_HACIA)
M = matriz_del_ojo(derecha, arriba, delante)
if M is ...: print("✏ Todavía no: cambia los tres puntos por tu respuesta")
else:
    comprueba(numeros(M @ np.array(delante) + 0.0), [0.0, 0.0, 1.0])
    print("M por su traspuesta, que tiene que dar «no hacer nada»:")
    print((M @ M.T).round(6) + 0.0)
    ponerse(RELAJADA)
    yema = donde_estan()[0] / 1000
    x, y, z = M @ (yema - OJO_SITIO)
    print(f"La yema del índice, vista por el ojo: {con_coma(1000 * x)} mm a su derecha, {con_coma(1000 * y)} hacia su arriba y {con_coma(1000 * z)} por delante")
    focal = 180 / np.tan(np.radians(OJO_APERTURA / 2))
    print("Dividiendo entre lo lejos que está: columna", con_coma(239.5 + focal * x / z), "y fila", con_coma(179.5 - focal * y / z), "| se ve en", numeros(yemas_de(foto())[0], 1))''', [
    '''    return np.array([derecha, arriba, delante])'''],
    "`np.array([derecha, arriba, delante])`.",
    "La fórmula de P2.4 entera cabe en dos ideas: **girar** al punto de vista del ojo, y **dividir** entre la distancia. Así funciona toda cámara, y todo videojuego en tres dimensiones.",
    titulo="La matriz del ojo"), md('''
## 6. La palanca

¿Por qué en P3.6 un grado de error en el nudillo movía la yema dos milímetros, y en la punta, medio? Porque al girar, un punto recorre un arco, y el arco mide **radio × ángulo** (en radianes). La yema está lejos del nudillo y cerca de la punta.
'''), code('''plano = plano_del_fabricante("indice")
for nombre, centro in zip(NOMBRES[:4], plano["centros"]):
    radio = np.linalg.norm((plano["yema"] - centro)[[0, 2]])
    if nombre != "índice lado":
        print(f"{nombre:<16} a {con_coma(radio, 0):>4} mm de la yema: 1 grado la mueve {con_coma(radio * np.radians(1), 2)} mm")
print(f"un brazo de 1 metro: 1 grado son {con_coma(1000 * np.radians(1), 1)} mm. Para 0,1 mm, hay que acertar el ángulo con {con_coma(np.degrees(0.1 / 1000), 4)} grados")'''), md('''
Por eso los sensores buenos van en el hombro de un robot, y no en la muñeca. Y por eso los brazos largos son caros.
'''), md(r'''
## 7. Una capa de tu red es una matriz

Mira lo que hace una capa: cada neurona multiplica las entradas por sus pesos y suma. Es un producto escalar. Si pones los pesos de cada neurona en una **fila**, la capa entera es:

$$\text{sale} = W x + b$$

Matriz por flecha, más un desplazamiento. Una red es **girar, estirar, desplazar y doblar**, una y otra vez.
'''), *turno('''
Escribe una capa con su codo: `W @ x + b`, pasado por `np.maximum(..., 0)`.

La celda la compara con una de PyTorch.
''', '''def capa(W, b, x):
    return ...

comprueba(numeros(respuesta_de(capa, np.array([[1.0, 2.0], [0.0, -1.0]]), np.array([1.0, 0.5]), np.array([3.0, 1.0]))) if hecho(capa, np.eye(2), np.ones(2), np.ones(2)) else capa(np.eye(2), 0, np.ones(2)), [6.0, 0.0])
if hecho(capa, np.eye(2), np.ones(2), np.ones(2)):
    torch.manual_seed(0)
    de_torch = torch.nn.Sequential(torch.nn.Linear(4, 5), torch.nn.ReLU())
    x = np.array([0.5, -1.0, 2.0, 0.3], np.float32)
    W, b = de_torch[0].weight.detach().numpy(), de_torch[0].bias.detach().numpy()
    print("PyTorch:", numeros(de_torch(torch.tensor(x)).detach().numpy()))
    print("tú:     ", numeros(capa(W, b, x)))
    print("W tiene", W.shape[0], "filas, una por neurona, y", W.shape[1], "columnas, una por entrada")''', [
    '''    return np.maximum(W @ x + b, 0)'''],
    "`np.maximum(W @ x + b, 0)`.",
    "Por eso las tarjetas gráficas sirven para la inteligencia artificial. Se inventaron para girar los dibujos de los videojuegos, que es multiplicar matrices. Y una red… también.",
    titulo="Tu red, en una línea"), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| `primera @ segunda` | Los giros salen en el orden contrario | La que actúa antes va pegada a la flecha |
| Olvidar restar el centro | Gira alrededor del origen, no de la articulación | Restar, girar, sumar |
| `*` en vez de `@` | Multiplica casilla a casilla | `@` es el producto de matrices |
| Grados donde van radianes | La yema acaba en cualquier sitio | `np.radians` antes de seno y coseno |
| Usar `M.T` para deshacer cualquier matriz | Con una que estira no funciona | La traspuesta solo deshace giros. Para las demás, `np.linalg.inv` |

## 9. Qué está simplificado

- **Los ejes del dedo** coinciden con x, y, z cuando la mano está estirada. En otros robots van torcidos, y hace falta una matriz de giro para un eje cualquiera. Es un poco más larga, y la idea es la misma.
- **Girar y trasladar** se suelen meter juntos en una matriz de 4 × 4. Es una comodidad de escritura, y llegará en 7.1.
- **Describir una orientación** con tres giros seguidos tiene una trampa famosa, que se resuelve con los cuaterniones, en 6.6.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.6. Lo nuevo está en O.

| Orden | Qué hace |
|---|---|
| `dibujar_manita(cuadro, matriz, titulo)` | Pasa por la matriz los puntos de un dibujo |
| `dibujar_libro(cuadro, giro, titulo)` | Gira las esquinas de un libro y una flecha que sale de su portada |

| En las celdas | Qué es |
|---|---|
| `np.eye(3)` | La matriz que no hace nada: cada flecha básica se queda donde está |
| `M.T` | La traspuesta: filas por columnas |
| `np.clip(coseno, -1, 1)` | Por si los decimales dan 1,0000001, que no es un coseno |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Producto escalar | Multiplicar uno a uno y sumar: cuánto va una flecha en la dirección de otra |
| Perpendicular | A 90 grados. Su producto escalar es cero |
| Traspuesta | Cambiar filas por columnas. En un giro, lo deshace |
| Identidad | La matriz que no hace nada |

**Sigue en P3.7.** Sabes ir de los ángulos al sitio. Pero cuando quieras coger un vaso no pensarás en ángulos: pensarás **«ahí»**. Toca ir al revés, y no hay fórmula: hay que **buscar**.
''')]
