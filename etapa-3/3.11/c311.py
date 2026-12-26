"""El cuaderno C3.11: por qué una red aprende, se atasca o se descontrola. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, HOSPITAL, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- U. Lo que usa este cuaderno ---
montar_ojo()
print("La mano balbucea...")
_ordenes, _sitios = balbucear_midiendo(700, np.random.default_rng(35))
x, y, x_nuevas, y_nuevas = _ordenes[:500, :4].astype(float), _sitios[:500, 0], _ordenes[500:, :4].astype(float), _sitios[500:, 0]

def entrenar(**ajustes):
    """La de P3.11, con tus dos aparatos ya puestos."""
    return entrenar_apuntando(x, y, x_nuevas, y_nuevas, lambda h: (h.max(axis=0) <= 0).mean(),
                              lambda antes, despues: np.linalg.norm(despues - antes) / np.linalg.norm(antes), **ajustes)[0]

def entrenar_profunda(capas, fuerza, epocas=30, ancho=32, semilla=0):
    """Una red de muchas capas estrechas. 'fuerza' multiplica los pesos con que nace. Devuelve el error en posturas nuevas."""
    torch.manual_seed(semilla)
    normal = lambda t, r: torch.tensor((t - r.mean(axis=0)) / r.std(axis=0), dtype=torch.float32)
    zx, zy, vagones, entran = normal(x, x), normal(y, y), [], 4
    for _ in range(capas):
        capa = torch.nn.Linear(entran, ancho)
        torch.nn.init.normal_(capa.weight, std=fuerza / np.sqrt(entran))
        torch.nn.init.zeros_(capa.bias)
        vagones, entran = vagones + [capa, torch.nn.ReLU()], ancho
    red = torch.nn.Sequential(*vagones, torch.nn.Linear(entran, 3))
    optimizador = torch.optim.Adam(red.parameters(), lr=0.001)
    for _ in range(epocas):
        for lote in torch.randperm(len(zx)).split(32):
            optimizador.zero_grad()
            ((red(zx[lote]) - zy[lote]) ** 2).mean().backward()
            optimizador.step()
    with torch.no_grad():
        return float(np.linalg.norm(red(normal(x_nuevas, x)).numpy() * y.std(axis=0) + y.mean(axis=0) - y_nuevas, axis=1).mean())

print("Taller listo.")
'''

C = [md(r'''
# C3.11 · Por qué se atasca

**Etapa 3, se reconoce. Cuaderno de ciencia.** Acompaña a P3.11.

## Qué vas a entender hoy

En P3.11 reconociste cinco averías por su cara. Hoy verás qué hay debajo de tres de ellas, para no tener que aprenderte de memoria ni un número:

1. **El paso**: cómo se elige sin adivinar.
2. **Las mudas**: por qué no resucitan, y quién las mata.
3. **El arranque**: por qué en una red de muchas capas la señal se apaga o explota, y la raíz cuadrada que lo arregló.
4. **La escala** de los datos, puesta en un número.

Con esto se cierra la etapa 3. Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es buen sitio para parar.
'''), recuerda([
    ("¿Cuáles eran las cinco averías?", "Paso largo, paso corto, neuronas mudas, sin normalizar y memorizar."),
    ("¿De qué depende el paso máximo en una cuesta?", "De lo cerrada que es: cuanto más se curva, más corto tiene que ser el paso (P3.3 y C3.3)."),
    ("¿Cómo se reparte la culpa en una red?", "Hacia atrás, multiplicando por lo que hay en el camino (C3.4)."),
]), md('''
## 1. Preparar el taller

El de siempre, con el hospital de P3.11.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + HOSPITAL + CORRECTOR + EXTRA, True), md('''
## 2. Elegir el paso: probar por saltos

¿Es bueno un paso de 0,005? Nadie lo sabe antes de probar. El truco está en **cómo** se prueba. No de 0,001 en 0,001, sino **multiplicando**: cada prueba, el triple que la anterior. Así, con diez pruebas se recorre desde una diezmilésima hasta varias unidades.
'''), *turno('''
Devuelve el paso que dio menos error. `np.argmin(errores)` dice en qué posición está.
''', '''def mejor_paso(pasos, errores):
    return ...

comprueba(mejor_paso([0.1, 0.2, 0.3], [5.0, 1.0, 9.0]), 0.2)
PASOS = [3e-5, 1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1, 3e-1, 1.0]
historiales = [entrenar(paso=p, epocas=30) for p in PASOS]
finales = [h["nuevos"][-1] for h in historiales]
muertas = [100 * h["mudas"][-1] for h in historiales]
if hecho(mejor_paso, [1, 2], [1, 2]):
    figura, cuadros = plt.subplots(1, 2, figsize=(12, 3.5))
    cuadros[0].plot(PASOS, finales, "o-", color=AZUL)
    cuadros[0].set_ylabel("error tras 30 épocas (mm)")
    cuadros[1].plot(PASOS, muertas, "o-", color=ROJO)
    cuadros[1].set_ylabel("neuronas mudas al final (%)")
    for cuadro in cuadros:
        cuadro.set_xscale("log")
        cuadro.set_xticks([1e-4, 1e-3, 1e-2, 1e-1, 1], ["0,0001", "0,001", "0,01", "0,1", "1"])
        cuadro.set_xlabel("paso")
        cuadro.set_ylim(0)
    plt.show()
    print("El mejor de los diez:", con_coma(mejor_paso(PASOS, finales), 4), "con", con_coma(min(finales)), "mm")''', [
    '''    return pasos[np.argmin(errores)]'''],
    "`pasos[np.argmin(errores)]`.",
    "Un valle ancho: por el centro, varios pasos valen. A la izquierda, no le ha dado tiempo. A la derecha se descontrola, y mira la otra gráfica: **mata neuronas**. Regla de taller: prueba por saltos, y quédate un poco a la izquierda del precipicio.",
    titulo="El valle de los pasos"), md('''
## 3. Por qué no resucitan

El codo deja pasar la culpa hacia atrás **solo si la neurona está encendida**. Es la derivada de C3.4: donde el codo sube, vale 1; donde está plano, vale 0. Y cualquier culpa, multiplicada por cero, es cero.
'''), *turno('''
Escribe por cuánto se multiplica la culpa al pasar hacia atrás por el codo: 1 si la suma es mayor que cero, y 0 si no. `(sumas > 0) * 1.0` convierte verdaderos en unos.
''', '''def deja_pasar(sumas):
    return ...

comprueba(numeros(respuesta_de(deja_pasar, np.array([-3.0, 2.0, -0.1, 5.0]))), [0.0, 1.0, 0.0, 1.0])
if hecho(deja_pasar, np.ones(2)):
    azar = np.random.default_rng(0)
    entradas, pesos = azar.normal(size=(500, 4)), azar.normal(size=4) * 0.5
    print("Una neurona con distintos sesgos, ante 500 posturas:")
    for sesgo in [0, -1, -2, -4, -12]:
        pasa = deja_pasar(entradas @ pesos + sesgo)
        print(f"   sesgo {sesgo:>3}: le llega culpa en el {con_coma(100 * pasa.mean(), 0):>3} % de los ejemplos")''', [
    '''    return (sumas > 0) * 1.0'''],
    "`(sumas > 0) * 1.0`.",
    "Con el sesgo muy negativo, en **ninguno**. No le llega culpa, así que sus mandos no cambian. Y como no cambian, seguirá sin llegarle. Es un pozo sin escalera.",
    titulo="La puerta de la culpa"), md('''
¿Y quién la empuja al pozo? Un **paso largo**: de un salto, el sesgo se va tan abajo que ya no vuelve. Por eso en la gráfica de antes las mudas aparecen con los pasos grandes: una avería provoca la otra.

Hay un remedio sencillo que usan muchas redes modernas: un codo que no es plano del todo, con una cuesta pequeñita en la parte negativa. Siempre queda una rendija.

> **Para recordar:** neurona que no habla en ningún ejemplo, neurona que no aprende.

**Buen sitio para parar.**
'''), md(r'''
## 4. La señal que se apaga

Tu red tiene una capa escondida. Las que mueven robots humanoides tienen decenas. Durante años, nadie consiguió entrenar redes así de hondas. ¿Por qué?

Haz la cuenta. Si cada capa deja la señal en la **mitad**, tras veinte capas queda una **millonésima**. Si cada capa la **dobla**, sale un millón de veces mayor. Solo funciona si cada capa la deja **más o menos igual**.

El tamaño de lo que sale depende de los pesos con que **nace** la red. La suma de $n$ cosas al azar crece como $\sqrt n$ (C2.5), y el codo tira la mitad. Las dos cosas juntas dan la receta:

$$\text{pesos al nacer} = \text{números al azar} \cdot \sqrt{\frac{2}{\text{entradas}}}$$
'''), *turno('''
Escribe la receta. `azar.normal(size=(entran, salen))` da los números al azar.

La celda pasa una señal por veinte capas, con cuatro arranques.
''', '''def arranque(entran, salen, azar):
    return ...

prueba = respuesta_de(arranque, 200, 300, np.random.default_rng(0))
comprueba([list(prueba.shape), round(float(prueba.std()), 2)] if hecho(arranque, 2, 2, np.random.default_rng(0)) else prueba, [[200, 300], 0.1])
if hecho(arranque, 2, 2, np.random.default_rng(0)):
    plt.figure(figsize=(7.5, 3.8))
    for cuanto, color, nombre in [(0.35, GRIS, "un tercio de la receta"), (0.7, "#c08a00", "siete décimas"), (1.0, VERDE, "la receta"), (1.6, ROJO, "algo más de vez y media")]:
        azar = np.random.default_rng(1)
        senal, tamanos = azar.normal(size=(300, 64)), []
        for capa in range(20):
            senal = np.maximum(senal @ (arranque(64, 64, azar) * cuanto), 0)
            tamanos.append(senal.std())
        plt.plot(range(1, 21), tamanos, "o-", color=color, markersize=4, label=nombre)
        print(f"{nombre:<24} tras 20 capas, la señal mide {tamanos[-1]:.1e}".replace(".", ","))
    plt.yscale("log")
    plt.xticks([1, 5, 10, 15, 20])
    plt.xlabel("capa")
    plt.ylabel("tamaño de la señal")
    plt.legend(fontsize=8.5)
    plt.show()''', [
    '''    return azar.normal(size=(entran, salen)) * np.sqrt(2 / entran)'''],
    "`azar.normal(size=(entran, salen)) * np.sqrt(2 / entran)`.",
    "Solo una línea va plana. Y la culpa, al volver hacia atrás, pasa por las mismas multiplicaciones: si la señal se apaga, **la culpa también**, y las primeras capas no se enteran de nada. Esa raíz cuadrada se publicó en 2015, y fue una de las llaves de las redes profundas.",
    titulo="La receta del arranque"), md('''
¿Se nota al entrenar? La misma red de P3.5, pero con **doce** capas, y tres arranques:
'''), code('''for fuerza, nombre in [(0.35 * np.sqrt(2), "un tercio de la receta"), (np.sqrt(2), "la receta")]:
    print(f"doce capas, {nombre:<23} falla {con_coma(entrenar_profunda(12, fuerza))} mm en posturas nuevas")
print(f"una capa,   {'un tercio de la receta':<23} falla {con_coma(entrenar_profunda(1, 0.35 * np.sqrt(2)))} mm")'''), md('''
Con doce capas, nacer con mal pie sale caro: con la misma red, los mismos datos y el mismo rato, falla **más del doble**. Y eso que Adam ayuda a recuperarse. Cuantas más capas, peor. Y fíjate en otra cosa: para una tarea tan sencilla, doce capas no mejoran a una. Más hondo no siempre es mejor.

## 5. La escala, en un número

¿Cuánto daño hace no normalizar? En C3.3 viste valles: un cuenco redondo se baja en línea recta, y un cañón estrecho, a trompicones. Lo **estrecho** que es se mide con un solo número: lo cerrada que es la cuesta en la peor dirección, entre lo cerrada que es en la mejor.

`np.linalg.eigvalsh(M)` da lo cerrada que es en cada dirección, de menos a más, con `M = tabla.T @ tabla`.
'''), *turno('''
Devuelve la mayor entre la menor: la última de la lista, entre la primera.
''', '''def estrechez(tabla):
    cerradas = np.linalg.eigvalsh(tabla.T @ tabla)
    return ...

comprueba(limpio(respuesta_de(estrechez, np.array([[2.0, 0.0], [0.0, 1.0]]))), 4.0)
if hecho(estrechez, np.array([[2.0, 0.0], [0.0, 1.0]])):
    unos = np.ones((500, 1))
    print("La cuesta más cerrada, comparada con la más suave:")
    print("   con los grados tal cual:   ", f"{estrechez(np.hstack([x, unos])):,.0f}".replace(",", "."), "veces mayor")
    print("   puestos en desviaciones:   ", con_coma(estrechez(np.hstack([(x - x.mean(axis=0)) / x.std(axis=0), unos])), 1), "veces mayor")''', [
    '''    return cerradas[-1] / cerradas[0]'''],
    "`cerradas[-1] / cerradas[0]`.",
    "De un cañón a un cuenco casi redondo, **con una resta y una división**. El número de pasos que hacen falta crece con esa estrechez. Es el mejor negocio de todo el aprendizaje automático.",
    titulo="Lo estrecho que es el valle"), md('''
## 6. Lo que ve la mano: la lista del ingeniero

Antes de culpar a la idea, se descarta la avería. Este es el orden, de lo más barato a lo más caro:

| Paso | Qué se mira | Cuánto cuesta |
|---|---|---|
| 1 | Una foto y su etiqueta, con tus ojos. ¿Están bien emparejadas? | Un minuto |
| 2 | ¿Están los datos en desviaciones? | Un minuto |
| 3 | ¿Puede la red **memorizar** diez ejemplos? Si no puede, hay un error en el código | Segundos |
| 4 | El paso, por saltos | Minutos |
| 5 | Mudas y tamaño del paso | Minutos |
| 6 | Las dos curvas: ¿memoriza? | Lo que tarde en entrenar |
| 7 | Recoger más datos | Días |

El número 3 es el más útil de todos, y casi nadie lo hace. Compruébalo, y de paso lo que pasa si las etiquetas están **desemparejadas**:
'''), code('''diez = entrenar(cuantos=10, epocas=600)
print("Con diez ejemplos bien puestos: en los suyos falla", con_coma(diez["suyos"][-1], 2), "mm. La red y el código funcionan")
barajadas = y[np.random.default_rng(0).permutation(500)]
mal = entrenar_apuntando(x, barajadas, x_nuevas, y_nuevas, lambda h: 0.0, lambda a, b: 0.0)[0]
print("Con 500 etiquetas desemparejadas: en los suyos,", con_coma(mal["suyos"][-1]), "mm, y en los nuevos,", con_coma(mal["nuevos"][-1]))
print("Decir siempre la media:", con_coma(np.linalg.norm(y_nuevas - y.mean(axis=0), axis=1).mean()), "mm")'''), md('''
Con las etiquetas cambiadas de sitio, la red contesta poco más o menos la media: no hay nada que aprender. En las gráficas parece una red que «no puede». Y lo que está mal son **los datos**. Cuando una mano robot entrena con fotos de su cámara y ángulos de sus motores, y la cámara va una décima de segundo retrasada, pasa justo esto, en pequeño. Por eso el paso 1 es mirar.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Cambiar tres ajustes a la vez | Si mejora, no sabes por qué | De uno en uno |
| Probar pasos parecidos: 0,004, 0,005, 0,006 | No aprendes nada | Por saltos, el triple cada vez |
| Normalizar los datos nuevos con **su** media | La red recibe otra cosa | Siempre con la media de entrenar |
| Iniciar todos los pesos a cero | Todas las neuronas son iguales, y lo serán siempre | Al azar, con la receta |
| Culpar a la red sin mirar los datos | Días perdidos | La lista, en orden |

## 8. Qué está simplificado

- **La receta de la raíz** supone neuronas independientes. Al entrenar dejan de serlo, y por eso las redes grandes añaden capas que **vuelven a normalizar** la señal por el camino, y atajos que se saltan capas.
- **Adam** ya corrige parte de la escala por su cuenta. Con la bajada sencilla de P3.3, no normalizar es mucho peor.
- **El paso bueno cambia** durante el entrenamiento. Lo normal es empezar largo y acabar corto, como en P3.8.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.11. Lo nuevo está en U.

| Orden | Qué hace |
|---|---|
| `entrenar(**ajustes)` | La de P3.11 |
| `entrenar_profunda(capas, fuerza)` | Una red con tantas capas como quieras, naciendo con pesos más o menos grandes |

| En las celdas | Qué es |
|---|---|
| `3e-5` | 0,00003 |
| `np.linalg.eigvalsh(M)` | Los *valores propios*: lo cerrada que es la cuesta en cada dirección |
| `np.hstack([x, unos])` | Pega una columna de unos |
| `f"{numero:.1e}"` | Escribe el número con su potencia de diez: `2,1e-07` es 0,00000021 |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Barrido de ajustes | Probar varios valores en orden, por saltos |
| Señal que se apaga o explota | Que se encoge o crece en cada capa, hasta no servir |
| Arranque de He | Los pesos al nacer con la receta de la raíz de 2 entre las entradas |
| Número de condición | Lo estrecho que es el valle |

## Has terminado la etapa 3

Echa la vista atrás. Al empezarla, la mano no sabía ni cuál de las dos que veía era la suya. Ahora:

- **Se reconoce**: mueve, mira, y sabe qué es suyo (3.1).
- **Se predice**: dice dónde estará su yema antes de moverse, con una red que has construido tú (3.2 a 3.5).
- **Se explica**: con la geometría (3.6).
- **Llega** a donde quiere, incluso sin saber nada de sí misma, solo mirándose (3.7).
- **Se ve** sin pegatinas, porque su cuerpo enseñó a sus ojos (3.8).
- **Nota que ha cambiado**, y se corrige (3.9).
- Y tú sabes **abrirle la cabeza** (3.10) y **curarla** (3.11).

**Sigue en la etapa 4: toca.** Hasta aquí ha vivido en un mundo sin nada que coger. Le falta un sentido: **la piel**.
''')]
