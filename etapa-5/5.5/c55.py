"""El cuaderno C5.5: por qué el azar por la nota señala cuesta arriba. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import ANTORCHA, HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. Una diana que nadie ve ---
AZAR = np.random.default_rng(55)
ANCHO = 0.5                                                  # el atrevimiento: lo ancha que es la nube de pruebas

def premio(x):
    """El premio es 10 en la diana, que está en el 2, y baja según te alejas."""
    return 10 - (x - 2) ** 2

def probar(idea, cuantas):
    """Pruebas alrededor de una idea. Devuelve lo que se probó y lo que se ganó."""
    acciones = idea + ANCHO * AZAR.normal(size=cuantas)
    return acciones, premio(acciones)

print("Taller listo.")
'''

C = [md(r'''
# C5.5 · Cuesta arriba y a ciegas

**Etapa 5, mueve cosas. Cuaderno de ciencia.** Acompaña a P5.5.

## Qué vas a entender hoy

En C3.3 bajabas una cuesta porque **veías** la cuesta: podías calcular la pendiente del error. En P5.5, la red subió hacia premios más altos sin que nadie pudiera calcular la pendiente de nada. El premio lo da el mundo, y al mundo no se le puede hacer `backward`.

1. Por qué multiplicar **lo que te has desviado** por **la nota** da justo la pendiente.
2. Por qué conviene comparar la nota con la media.
3. Por qué a cada decisión solo se le apunta lo que vino después.
4. La fórmula general, con probabilidades, que vale para cualquier política.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es la pendiente?", "Cuánto cambia algo cuando das un pasito (C3.3)."),
    ("¿Qué es el valor esperado?", "La media, si lo repitieras muchísimas veces (C5.1)."),
    ("¿Qué hacía P5.5 con una nota mala?", "Alejar la red de lo que había probado."),
    ("¿Cómo se mide la sorpresa de algo que tenía probabilidad `p`?", "Con menos el logaritmo de `p`: cuanto más raro, más sorpresa (C4.6)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + ANTORCHA + CORRECTOR + EXTRA, True), md(r'''
## 2. Dos pruebas y una cuenta

Tienes que elegir un número. Hay una diana en alguna parte: cuanto más cerca, más premio. No sabes dónde está. Tu **idea** ahora mismo es el 0.

Haces dos pruebas, una a cada lado:

| Pruebas | Te has desviado | Premio | Desvío × premio |
|---|---|---|---|
| el −1 | −1 | 1 | −1 |
| el 1 | +1 | 9 | +9 |

La media de la última columna es **4**. Es positiva: hacia la derecha. Las dos pruebas tiran de ti, cada una hacia su lado, y tira más fuerte la que ganó más.

Y no solo acierta el lado. La pendiente verdadera del premio en el 0 es exactamente 4.
'''), *turno('''
Escribe la cuenta para muchas pruebas: la media de `notas * (acciones - idea)`, partida por `ANCHO ** 2`.

(Se divide porque una nube más ancha da desvíos mayores, y si no, el resultado dependería de lo atrevido que seas.)
''', '''def empujon(acciones, notas, idea):
    return ...

comprueba(limpio(respuesta_de(empujon, np.array([-0.5, 0.5]), np.array([1.0, 9.0]), 0.0)), 8.0)
listo_1 = hecho(empujon, np.zeros(2), np.ones(2), 0.0)
if listo_1:
    print("  idea   con el truco   pendiente de verdad")
    for idea in [-1, 0, 1, 2, 3]:
        acciones, notas = probar(idea, 400000)
        print(f"{idea:>5} {con_coma(empujon(acciones, notas, idea), 2):>13} {con_coma(2 * (2 - idea), 2):>17}")''', [
    '''    return (notas * (acciones - idea)).mean() / ANCHO ** 2'''],
    "`(notas * (acciones - idea)).mean() / ANCHO ** 2`.",
    "La columna del truco no sabe nada de la fórmula del premio: solo ha probado y apuntado. Y da la pendiente, con el signo y con el tamaño. En el 2, que es la diana, da casi cero: ya no hay hacia dónde subir.",
    titulo="La pendiente de lo que no se ve"), md('''
Eso es el **gradiente de política**. Con la pendiente en la mano, lo demás es C3.3: un pasito hacia arriba, y vuelta a empezar.
'''), code('''if listo_1:
    idea, camino = -1.0, [-1.0]
    for paso in range(60):
        acciones, notas = probar(idea, 20)
        idea = idea + 0.05 * empujon(acciones, notas, idea)
        camino.append(idea)
    plt.figure(figsize=(7, 3))
    plt.plot(camino, color=AZUL, linewidth=2, label="la idea")
    plt.axhline(2, linestyle="--", color=GRIS, label="la diana")
    plt.xlabel("paso (20 pruebas cada uno)")
    plt.legend()
    plt.show()'''), md('''
Llega, pero **a trompicones**, y cuando llega no se está quieta. Con 400.000 pruebas la pendiente sale clavada; con 20, es una opinión. Lo que queda de cuaderno va de eso: sacar una opinión mejor con las mismas pruebas.
'''), md('''
## 3. Un profesor que pone siempre sobresalientes

Mismo juego, pero ahora el mundo regala 10 puntos solo por participar: las notas rondan el 19 sobre 20. Todas son altísimas. ¿Qué hace la cuenta? Tira hacia **todas** las pruebas con muchísima fuerza. A la larga se compensan, pero con 20 no.

El remedio es de sentido común: un 18 es bueno si la media es 16, y malo si es 19. **Resta la media.**
'''), *turno('''
Devuelve las notas menos su media.
''', '''def quitar_media(notas):
    return ...

comprueba([limpio(n) for n in quitar_media(np.array([15.0, 17.0, 22.0]))] if hecho(quitar_media, np.ones(2)) else Ellipsis, [-3.0, -1.0, 4.0])
listo_2 = listo_1 and hecho(quitar_media, np.ones(2))
if listo_2:
    con, sin = [], []
    for vez in range(3000):                                  # 3.000 opiniones, de 20 pruebas cada una, con la idea en el 1
        acciones, notas = probar(1.0, 20)
        sin.append(empujon(acciones, notas + 10, 1.0))
        con.append(empujon(acciones, quitar_media(notas + 10), 1.0))
    print("La pendiente de verdad es 2")
    print("Tal cual:       ", con_coma(np.mean(sin), 2), "de media, pero cada opinión se desvía", con_coma(np.std(sin)))
    print("Sin la media:   ", con_coma(np.mean(con), 2), "de media, y cada opinión se desvía", con_coma(np.std(con)))
    print("Opiniones que señalan al lado contrario:", round(100 * np.mean(np.array(sin) < 0)), "de cada 100 tal cual, y", round(100 * np.mean(np.array(con) < 0)), "sin la media")
    plt.figure(figsize=(7, 3))
    plt.hist(sin, bins=50, color=GRIS, label="tal cual")
    plt.hist(con, bins=12, color=VERDE, alpha=0.8, label="restando la media")
    plt.axvline(2, linestyle="--", color=ROJO, label="la de verdad")
    plt.xlabel("pendiente que sale con 20 pruebas")
    plt.legend()
    plt.show()''', [
    '''    return notas - notas.mean()'''],
    "`notas - notas.mean()`.",
    "Las dos maneras aciertan de media, y a la larga llevarían al mismo sitio. Pero mira el montón gris: con 20 pruebas, una opinión suelta puede señalar a cualquier lado. El verde se aprieta alrededor de la verdad. **Mismas pruebas, mucha mejor información.** A lo que se desvían las opiniones entre sí se lo llama **varianza**, y bajarla es media batalla en este oficio.",
    titulo="Bueno, comparado con qué"), md('''
¿Y por qué restar no cambia el resultado de fondo? Porque la media de los desvíos es cero: te desvías lo mismo a un lado que al otro. Quitarles a todas las notas la misma cantidad quita esa cantidad por cero.

> **Para recordar:** una nota no dice nada sola. Dice algo cuando la comparas con lo normal.

En P5.5 no restamos la media. Lo probé, y con esta mesa no noté diferencia: el premio es «cuánto se ha acercado», que ya viene con su signo, y lo normal anda cerca de cero. En 5.6 iremos más lejos y la compararemos con lo normal **en esa situación**. A eso se lo llama *ventaja*.

**Buen sitio para parar.**
'''), md('''
## 4. El pasado no tiene la culpa

En un intento de 25 decisiones, ¿qué nota se le pone a la número 20? Una opción es el premio de **todo** el intento. Pero en ese total están los premios de las 19 anteriores, que ya habían pasado. No los pudo cambiar. A la larga no molestan, porque son azar y se compensan. A la corta, son ruido.
'''), *turno('''
En P5.5 hiciste la cuenta paso a paso, de atrás hacia delante. Aquí, sin descuento y de una vez: dale la vuelta a la lista con `[::-1]`, acumula con `.cumsum()` y vuelve a darle la vuelta.
''', '''def desde_aqui(premios):
    """Para cada decisión, la suma de su premio y los que vinieron detrás."""
    return ...

comprueba([limpio(n) for n in desde_aqui(np.array([1.0, 2.0, 3.0]))] if hecho(desde_aqui, np.ones(2)) else Ellipsis, [6.0, 5.0, 3.0])
listo_3 = listo_2 and hecho(desde_aqui, np.ones(2))
if listo_3:
    print("decisiones   con el total   solo lo de después")
    for largo in [1, 5, 25, 100]:
        total, despues = [], []
        for vez in range(3000):
            acciones, notas = probar(1.0, largo)             # un intento: cada decisión se lleva su premio
            notas = notas - (9 - ANCHO ** 2)                 # el premio normal, para no mezclar con el apartado 3
            total.append(empujon(acciones, np.full(largo, notas.sum()), 1.0))
            despues.append(empujon(acciones, desde_aqui(notas), 1.0))
        print(f"{largo:>6} {con_coma(np.std(total), 2):>16} {con_coma(np.std(despues), 2):>17}")''', [
    '''    return premios[::-1].cumsum()[::-1]'''],
    "`premios[::-1].cumsum()[::-1]`.",
    "La primera fila es igual, claro: con una sola decisión no hay pasado. En las demás, quitar el pasado deja la opinión en poco más de la mitad de ruido. Y sale gratis: no hemos hecho ni una prueba más.",
    titulo="Solo de aquí en adelante"), md(r'''
## 5. La fórmula para cualquier política

Hasta aquí la política era «una idea y una nube». ¿Y si hay que elegir entre tres botones? No existe el «acercarse un poco al botón B». Pero sí se puede hacer **más probable**.

Y para eso ya tienes la herramienta, de C4.6: la **sorpresa**, que es menos el logaritmo de la probabilidad. Lo que haces siempre no te sorprende; lo que haces una vez entre cien, sí. Pues la receta general es esta:

$$\text{error} = \text{nota} \cdot \text{sorpresa} = -\,\text{nota} \cdot \log(\text{probabilidad de lo que hizo})$$

Entrenar es bajar el error. Con nota buena, eso obliga a bajar la sorpresa: que lo que salió bien **deje de ser una sorpresa**, o sea, que pase más a menudo. Con nota mala, al revés.

¿Y por qué el logaritmo, y no la probabilidad a secas? Para ser justo con lo raro. Un botón que solo pulsas 1 vez de cada 100 recibe pocas correcciones; el logaritmo hace que cada una sea más fuerte, y así se compensa.

(En C4.6 el logaritmo era en base 2, para contar monedas. Los libros usan aquí el de base $e$, `torch.log`. Solo cambia la unidad.)
'''), *turno('''
Escribe el error. El logaritmo es `torch.log(...)`. No te olvides del signo menos.
''', '''def error_de_politica(probabilidad, nota):
    return ...

comprueba(limpio(float(respuesta_de(error_de_politica, torch.tensor(0.5), 2.0))) if hecho(error_de_politica, torch.tensor(0.5), 2.0) else Ellipsis, 1.386)
if hecho(error_de_politica, torch.tensor(0.5), 2.0):
    ACIERTA = [0.2, 0.5, 0.8]                                # lo que acierta cada botón; la política no lo sabe
    ganas = torch.zeros(3, requires_grad=True)               # tres números: las ganas de pulsar cada uno
    optimizador = torch.optim.Adam([ganas], lr=0.05)
    historia = []
    for vez in range(400):
        probabilidades = torch.exp(ganas) / torch.exp(ganas).sum()                   # todas positivas, y suman 1
        historia.append(probabilidades.detach().numpy())
        boton = AZAR.choice(3, p=historia[-1] / historia[-1].sum())
        nota = float(AZAR.uniform() < ACIERTA[boton]) - 0.5
        optimizador.zero_grad()
        error_de_politica(probabilidades[boton], nota).backward()
        optimizador.step()
    plt.figure(figsize=(7, 3))
    for i, color in enumerate([ROJO, GRIS, VERDE]):
        plt.plot(np.array(historia)[:, i], color=color, linewidth=2, label=f"botón {'ABC'[i]}: acierta {round(100 * ACIERTA[i])} de 100")
    plt.xlabel("pulsaciones")
    plt.ylabel("probabilidad de pulsarlo")
    plt.legend()
    plt.show()''', [
    '''    return -nota * torch.log(probabilidad)'''],
    "`-nota * torch.log(probabilidad)`.",
    "Es el problema de C5.2, resuelto de otra manera. No lleva cuentas de cada botón ni decide cuándo explorar: explora porque sus probabilidades aún están repartidas, y deja de hacerlo cuando se va convenciendo.",
    titulo="Hacerlo más probable"), md('''
¿Y lo de P5.5, acercarse o alejarse? Es **esto mismo**. Con una nube en forma de campana, el logaritmo de la probabilidad es, quitando constantes, menos la distancia al cuadrado. Compruébalo: las dos maneras empujan igual.
'''), code('''idea = torch.tensor(0.3, requires_grad=True)
accion, nota = torch.tensor(0.9), 1.7
(nota * (idea - accion) ** 2 / (2 * ANCHO ** 2)).backward()
print("Con la distancia:              ", con_coma(idea.grad.item(), 4))
idea.grad = None
(-nota * torch.distributions.Normal(idea, ANCHO).log_prob(accion)).backward()
print("Con el logaritmo de la campana:", con_coma(idea.grad.item(), 4))'''), md('''
## 6. Y la cámara, ¿qué pinta aquí?

La cuenta no pregunta qué hay **dentro** de la política. Seis números o una foto entera: el empujón entra por la salida de la red y `backward` lo reparte hacia atrás, capa a capa, hasta los filtros que miran los píxeles.

O sea, que una nota de «el cubo se ha acercado» podría enseñar a un ojo **qué mirar**, sin que nadie le señalara nunca dónde está el cubo. Se hace, y funciona. Pero necesita muchísimos más intentos, porque con la misma nota hay que aprender a ver y a mover a la vez. Por eso aquí el ojo aprendió primero, en la etapa 3, y ahora le pasa a la mano seis números limpios.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Olvidar el signo menos | Se hace más probable lo malo | Los optimizadores **bajan**; para subir, cambia el signo |
| Notas todas positivas | Refuerza todo; aprende a trompicones | Resta la media |
| Apuntar el total del intento | Mucho ruido | Solo lo que vino después |
| Reutilizar pruebas viejas | La cuenta vale para la idea de **entonces** | Pruebas nuevas en cada paso, hasta que lleguen 5.6 y 5.7 |
| Atrevimiento cero | No hay desvío, y cualquier nota se multiplica por cero | Una nube, aunque sea pequeña |

## 8. Qué está simplificado

- **La diana** tiene una sola cima. En el cubo hay sitios donde la cuesta es llana: si el dedo no lo toca, da igual lo que haga, y la pendiente es cero. Es lo que le pasó a la hermana que salía de lejos en P5.5.
- **Restar la media** de las propias pruebas encoge un pelo el resultado: con 20 pruebas, sale 19 veinteavos de la pendiente. No importa, porque el tamaño del paso lo eliges tú.
- **La demostración** completa pasa por derivar una media. Lo que has hecho, compararla con la pendiente verdadera en cinco sitios, no es una demostración. Es una buena razón para creérsela.
- **El descuento** del apartado 4 lo he quitado para no mezclar dos ideas.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `probar(idea, cuantas)` | Pruebas alrededor de una idea, y sus premios |
| `torch.exp(ganas) / torch.exp(ganas).sum()` | Convierte tres números cualesquiera en tres probabilidades. Es el *softmax* de C3.8, escrito a mano |
| `AZAR.choice(3, p=...)` | Elige 0, 1 o 2 con esas probabilidades |
| `torch.distributions.Normal(idea, ANCHO)` | Una campana de C2.5, con su centro y su anchura |
| `.log_prob(accion)` | El logaritmo de lo probable que era esa acción |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Gradiente de política | La pendiente del premio, medida con pruebas: la media de desvío por nota |
| Línea base | Lo que se resta a la nota para compararla con lo normal. Aquí, la media |
| Varianza | Lo que se desvían entre sí las opiniones. Menos varianza, menos trompicones |

**Sigue en P5.6.** Juntamos la red que decide con los valores de P5.4: una red que opina sobre lo que hace la otra. Es PPO, el algoritmo con el que han aprendido a andar casi todos los robots que ves en los vídeos.
''')]
