"""El cuaderno C3.10: qué guarda cada capa: piezas planas, tabla de efectos, direcciones y controles. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, GEOMETRIA, HECHO, PLANO, RECTAS, RED_ABIERTA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- T. Lo que usa este cuaderno ---
montar_ojo()
print("La mano balbucea con el índice...")
ordenes, yemas, medios, puntas = balbucear_con_huesos(500, np.random.default_rng(35))
ordenes_nuevas, yemas_nuevas, medios_nuevos, puntas_nuevas = balbucear_con_huesos(200, np.random.default_rng(1035))
MEDIA_X, DESV_X, MEDIA_Y, DESV_Y = ordenes.mean(axis=0), ordenes.std(axis=0), yemas.mean(axis=0), yemas.std(axis=0)
x, x_nuevas, y = (ordenes - MEDIA_X) / DESV_X, (ordenes_nuevas - MEDIA_X) / DESV_X, (yemas - MEDIA_Y) / DESV_Y
RED, AL_NACER = red_del_dedo(x, y)
PLANO_INDICE = plano_del_fabricante("indice")

def sumas(red, x):
    """Lo que suma cada neurona, antes del codo."""
    return x @ red["W"].T + red["b"]

def activaciones(red, x):
    return np.maximum(sumas(red, x), 0)

def contestar(red, h):
    return (h @ red["V"].T + red["c"]) * DESV_Y + MEDIA_Y

con_unos = lambda h: np.column_stack([h, np.ones(len(h))])

def error_de_la_sonda(entran, sitios, entran_nuevas, sitios_nuevos, freno=0.01):
    """Pone una sonda como la de P3.10 y la examina en posturas nuevas. En milímetros."""
    T = con_unos(entran)
    sonda = np.linalg.solve(T.T @ T + freno * np.eye(T.shape[1]), T.T @ sitios)
    return separacion(con_unos(entran_nuevas) @ sonda, sitios_nuevos)

def tabla_con_geometria(angulos):
    """La tabla de efectos de P3.7, sacada del plano: milímetros por grado."""
    ahora = yema_con_geometria(PLANO_INDICE, angulos)
    return np.column_stack([(yema_con_geometria(PLANO_INDICE, angulos + 0.01 * np.eye(4)[m]) - ahora) / 0.01 for m in range(4)])

print("Taller listo.")
'''

C = [md(r'''
# C3.10 · Lo que sabe sin que se lo digan

**Etapa 3, se reconoce. Cuaderno de ciencia.** Acompaña a P3.10.

## Qué vas a entender hoy

En P3.10 miraste dentro de una red apagando y leyendo. Hoy verás por qué ahí dentro hay **estructura**, y no una sopa de números:

1. La red es un **poliedro**: está hecha de piezas planas. Contaremos cuántas.
2. En cada pieza lleva escondida una vieja conocida: la **tabla de efectos** de P3.7. Nadie se la enseñó.
3. Tiene 16 neuronas, y usa muchas menos **direcciones** de las que parece.
4. Por qué, con muchas neuronas, una sonda encuentra lo que sea.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es buen sitio para parar.
'''), recuerda([
    ("¿Cuándo calla una neurona con codo?", "Cuando lo que suma es negativo: entonces dice cero."),
    ("¿Qué es la tabla de efectos?", "Cuánto mueve la yema cada motor, por cada grado. El jacobiano."),
    ("¿Para qué sirve un control?", "Para saber si el resultado se debe a lo que crees: se repite quitando justo eso."),
]), md('''
## 1. Preparar el taller

La misma red de P3.10, con sus 16 neuronas.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + PLANO + GEOMETRIA + RED_ABIERTA + CORRECTOR + EXTRA, True), md('''
## 2. Un poliedro

Una neurona con codo solo puede estar de dos maneras: **encendida** o **apagada**. Mientras ninguna cambie, la red entera es una cuenta de sumar y multiplicar: algo **plano**, como una hoja. En cuanto una se enciende o se apaga, la hoja se **dobla**.

Así que la red es una superficie curva hecha de muchos trocitos planos, como un balón de fútbol. ¿Cuántos trocitos usa para describir un dedo?
'''), *turno('''
Di qué neuronas están encendidas: aquellas cuya suma es **mayor que cero**. La respuesta es una tabla de verdaderos y falsos, y se escribe con una comparación.
''', '''def encendidas(red, x):
    return ...

chica = {"W": np.array([[1.0, 0.0], [0.0, -1.0]]), "b": np.array([0.0, 0.5])}
comprueba(encendidas(chica, np.array([[2.0, 3.0], [-1.0, 0.0]])) if encendidas(chica, x[:, :2]) is ... else encendidas(chica, np.array([[2.0, 3.0], [-1.0, 0.0]])).tolist(), [[True, False], [False, True]])
if encendidas(RED, x) is not ...:
    quien = encendidas(RED, x)
    combinaciones, veces = np.unique(quien, axis=0, return_counts=True)
    print("En 500 posturas hay", len(combinaciones), "combinaciones distintas de neuronas encendidas")
    print("La más usada vale para", veces.max(), "posturas, y", (veces == 1).sum(), "se usan una sola vez")
    print("De media hay encendidas", con_coma(quien.sum(axis=1).mean()), "de 16")''', [
    '''    return sumas(red, x) > 0'''],
    "`sumas(red, x) > 0`.",
    "Con 16 neuronas podría haber 2¹⁶ = 65.536 combinaciones. Usa unas cien. Cada una es una **baldosa plana**, y entre todas cubren la concha que dibuja la yema.",
    titulo="Encendidas"), code('''if encendidas(RED, x) is not ...:
    nudillo, medio = np.meshgrid(np.linspace(10, 75, 300), np.linspace(0, 65, 300))
    corte = np.column_stack([nudillo.ravel(), np.zeros(90000), medio.ravel(), np.full(90000, 20.0)])
    quien = encendidas(RED, (corte - MEDIA_X) / DESV_X)
    baldosas = np.unique(quien, axis=0, return_inverse=True)[1].ravel()
    colores = np.random.default_rng(4).permutation(baldosas.max() + 1)[baldosas].reshape(300, 300)
    plt.figure(figsize=(5.4, 4.4))
    plt.imshow(colores, extent=[10, 75, 0, 65], origin="lower", cmap="tab20", aspect="auto")
    plt.xlabel("nudillo (grados)")
    plt.ylabel("medio (grados)")
    plt.title("cada color, una baldosa plana de la red", fontsize=10.5)
    plt.grid(False)
    plt.show()'''), md('''
Cada raya es el **codo** de una neurona. A un lado está encendida, y al otro, apagada.
'''), md(r'''
## 3. La tabla escondida

Dentro de una baldosa, la red es una cuenta plana. Y ya sabes qué dice una cuenta plana: *«por cada grado de este motor, la yema se mueve tanto»*. Es decir: **una tabla de efectos**.

Se saca multiplicando. Una neurona apagada no pinta nada, así que se tacha. Las demás pasan lo que oyen (`W`) a la salida (`V`):

$$\text{tabla} = (V \text{ sin las apagadas}) \; W$$

A la red **jamás** le hemos hablado de esa tabla. Solo vio posturas sueltas. ¿Se parecerá a la que sale de la geometría?
'''), *turno('''
Escribe la tabla. `quien` tiene 16 unos y ceros: `red["V"] * quien` tacha las columnas de las apagadas. Después, `@ red["W"]`.

La celda la pasa a milímetros por grado y la compara.
''', '''def tabla_escondida(red, quien):
    return ...

comprueba(numeros(respuesta_de(tabla_escondida, {"V": np.array([[1.0, 2.0]]), "W": np.array([[3.0, 0.0], [5.0, 1.0]])}, np.array([1, 0]))), [[3.0, 0.0]])
listo_2 = encendidas(RED, x) is not ... and hecho(tabla_escondida, {"V": np.eye(2), "W": np.eye(2)}, np.ones(2))
if listo_2:
    def tabla_de_la_red(red, angulos):
        z = ((np.array(angulos, float) - MEDIA_X) / DESV_X)[None]
        return tabla_escondida(red, encendidas(red, z)[0]) * DESV_Y[:, None] / DESV_X

    centro = np.array([45.0, 0, 30, 20])
    for titulo, tabla in [("la que lleva dentro la red", tabla_de_la_red(RED, centro)), ("la de la geometría", tabla_con_geometria(centro))]:
        print(titulo + ", en milímetros por grado:")
        for nombre, fila in zip(["hacia delante", "hacia el lado", "hacia arriba"], tabla):
            print(f"   {nombre:<15}" + "".join(f"{con_coma(v + 0.0, 2):>8}" for v in fila))
    parecido = lambda a, b: (a * b).sum() / np.sqrt((a ** 2).sum() * (b ** 2).sum())
    for nombre, red in [("la red entrenada", RED), ("la recién nacida", AL_NACER)]:
        print(f"parecido con la geometría en 200 posturas nuevas, {nombre}:", con_coma(np.mean([parecido(tabla_de_la_red(red, a), tabla_con_geometria(a)) for a in ordenes_nuevas]), 2))''', [
    '''    return (red["V"] * quien) @ red["W"]'''],
    "`(red[\"V\"] * quien) @ red[\"W\"]`.",
    "Para acertar **dónde** está la yema, la red ha tenido que aprender **cómo se mueve**. Es lo que en matemáticas se llama derivada, y no se la ha enseñado nadie. Por eso funcionaba `buscar` con la red, en P3.7.",
    titulo="Lo que nadie le enseñó"), md('''
> **Para recordar:** quien predice bien una cosa acaba sabiendo cómo cambia. Lo uno trae lo otro.

**Buen sitio para parar.**

## 4. Cuántas direcciones usa

Dieciséis neuronas son dieciséis números por postura. ¿Son dieciséis **cosas distintas**? No puede ser: la red solo recibe cuatro. Muchas neuronas dicen casi lo mismo de otra manera.

`np.linalg.svd` busca las direcciones en que más varían las activaciones, de más a menos. Da, para cada una, un valor. Su **cuadrado** dice cuánta variación hay en esa dirección.
'''), *turno('''
¿Qué parte de toda la variación recogen las primeras `cuantas` direcciones? La suma de los cuadrados de las primeras, entre la suma de los cuadrados de todas.
''', '''def parte_recogida(valores, cuantas):
    return ...

comprueba(limpio(parte_recogida(np.array([3.0, 4.0, 0.0]), 1)), 0.36)
if hecho(parte_recogida, np.ones(3), 1):
    h = activaciones(RED, x)
    valores = np.linalg.svd(h - h.mean(axis=0))[1]
    print("Con 1, 2, 3, 4, 6 y 8 direcciones se recoge:", "  ".join(con_coma(100 * parte_recogida(valores, n), 0) + " %" for n in (1, 2, 3, 4, 6, 8)))
    plt.figure(figsize=(6.5, 3))
    plt.bar(range(1, 17), 100 * valores ** 2 / (valores ** 2).sum(), color=AZUL)
    plt.xlabel("dirección")
    plt.ylabel("% de la variación")
    plt.show()''', [
    '''    return (valores[:cuantas] ** 2).sum() / (valores ** 2).sum()'''],
    "`(valores[:cuantas] ** 2).sum() / (valores ** 2).sum()`.",
    "Con cuatro ya está casi todo: **los cuatro motores**. Lo que queda es lo que añaden los codos. Se llama *análisis de componentes principales*, y sirve para resumir cualquier montaña de números.",
    titulo="Resumir dieciséis en cuatro"), md('''
## 5. Lo que ve la mano: ¿quién se parece a quién?

Coloquemos cada postura en un dibujo según las dos primeras direcciones. Puntos vecinos quieren decir *«para la red, estas dos posturas son parecidas»*. Los colores dicen dónde estaba la yema de verdad:
'''), code('''h = activaciones(RED, x)
direcciones = np.linalg.svd(h - h.mean(axis=0), full_matrices=False)[2]
sitio = (h - h.mean(axis=0)) @ direcciones[:2].T
figura, cuadros = plt.subplots(1, 2, figsize=(12, 4))
for cuadro, columna, titulo in [(cuadros[0], 0, "color: lo lejos que está la yema hacia delante (mm)"), (cuadros[1], 1, "color: la yema hacia el lado (mm)")]:
    puntos = cuadro.scatter(*sitio.T, c=yemas[:, columna], cmap="viridis", s=14)
    figura.colorbar(puntos, ax=cuadro)
    cuadro.set_title(titulo, fontsize=10)
    cuadro.set_xticks([])
    cuadro.set_yticks([])
plt.show()'''), md('''
A la izquierda, los colores van **en orden**, de un extremo a otro. La red ha colocado las posturas según dónde queda la yema: es un mapa. A la derecha el orden se ve mucho menos, porque el movimiento de lado va en otra dirección, que este dibujo de dos no enseña. Un mapa plano siempre deja algo fuera.
'''), md('''
## 6. La sonda que encuentra lo que sea

En P3.10 elegimos una red **estrecha** a propósito. ¿Qué pasa con una más ancha? Leamos la articulación de la punta en redes de 8 a 256 neuronas, entrenadas y recién nacidas:
'''), code('''anchuras, entrenadas, nacidas = [8, 16, 64, 256], [], []
for ancho in anchuras:
    red, nacida = red_del_dedo(x, y, neuronas=ancho, epocas=100)
    for cual, lista in [(red, entrenadas), (nacida, nacidas)]:
        lista.append(error_de_la_sonda(activaciones(cual, x), puntas, activaciones(cual, x_nuevas), puntas_nuevas))
    print(f"{ancho:>3} neuronas: leyendo la entrenada, {con_coma(entrenadas[-1])} mm | leyendo la recién nacida, {con_coma(nacidas[-1])}")
plt.figure(figsize=(6.5, 3.4))
plt.plot(anchuras, nacidas, "o-", color=GRIS, label="recién nacida")
plt.plot(anchuras, entrenadas, "o-", color=ROJO, label="entrenada")
plt.axhline(error_de_la_sonda(x, puntas, x_nuevas, puntas_nuevas), color=AZUL, linestyle=":", label="leyendo las órdenes")
plt.xscale("log")
plt.xticks(anchuras, anchuras)
plt.minorticks_off()
plt.ylim(0)
plt.xlabel("neuronas")
plt.ylabel("error de la sonda (mm)")
plt.legend()
plt.show()'''), *turno('''
¿Cuánto mérito es del **aprendizaje**? Escribe la diferencia entre el error de la recién nacida y el de la entrenada, para cada anchura. Son dos listas de NumPy.
''', '''def merito(nacidas, entrenadas):
    return ...

comprueba(numeros(respuesta_de(merito, np.array([6.0, 2.0]), np.array([1.0, 0.5]))), [5.0, 1.5])
if hecho(merito, np.ones(2), np.ones(2)):
    for ancho, m in zip(anchuras, merito(np.array(nacidas), np.array(entrenadas))):
        print(f"{ancho:>3} neuronas: aprender ha mejorado la lectura en {con_coma(m)} mm")''', [
    '''    return nacidas - entrenadas'''],
    "`nacidas - entrenadas`.",
    "Con 256 neuronas **al azar** se lee la articulación casi igual de bien que en la entrenada. Con tantas mezclas distintas de las órdenes, alguna combinación sirve para casi todo. Si solo hubieras mirado una red ancha y entrenada, habrías anunciado un descubrimiento que no existe.",
    titulo="El mérito de aprender"), md('''
> **Para recordar:** lo que se lee con una sonda es mérito de la red **y** de la sonda. Solo la comparación los separa.

## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| «Lo leo, luego lo usa» | Puede estar ahí y no servir para nada | Intervenir, como en P3.10 |
| Sonda muy potente | Aprende ella la respuesta | La más simple que funcione |
| Olvidar la red recién nacida | Se celebra lo que ya estaba al nacer | Siempre como control |
| Examinar la sonda con sus propios datos | Con muchas neuronas acierta siempre | Posturas nuevas |
| Ponerle nombre a una neurona por un ejemplo | La siguiente postura lo desmiente | Mirar cientos de casos |

## 8. Qué está simplificado

- **Una capa y 16 neuronas** se pueden mirar enteras. En un modelo grande hay decenas de capas con miles de neuronas cada una, y cada neurona suele participar en muchas ideas a la vez.
- **Las sondas buscan mezclas rectas.** Si la información está enroscada, no la ven, y eso no demuestra que falte.
- **Es un campo joven.** Las herramientas de hoy se quedan cortas para los modelos más grandes. Hay mucho por hacer.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.10. Lo nuevo está en T.

| Orden | Qué hace |
|---|---|
| `sumas(red, x)` | Lo que suma cada neurona antes del codo |
| `error_de_la_sonda(...)` | Pone una sonda y la examina en posturas nuevas |
| `tabla_con_geometria(angulos)` | La tabla de efectos sacada del plano |

| En las celdas | Qué es |
|---|---|
| `np.unique(tabla, axis=0, return_counts=True)` | Las filas distintas, y cuántas veces sale cada una |
| `np.meshgrid(...)` | Todas las parejas de dos listas: una cuadrícula |
| `DESV_Y[:, None] / DESV_X` | Deshace las desviaciones, para volver a milímetros por grado |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Lineal a trozos | Hecho de piezas planas unidas por dobleces |
| Componentes principales | Las direcciones en que más varían unos datos |
| Representación interna | La manera en que la red coloca por dentro lo que recibe |

**Sigue en P3.11**, el último tema de la etapa. Has visto redes que aprenden bien. Vas a **estropearlas** a propósito, de cinco maneras, para que ninguna avería te pille por sorpresa.
''')]
