"""El cuaderno C4.6: probabilidad, sorpresa y qué guarda un buen resumen. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno ---
AZAR = np.random.default_rng(46)

def serpiente(filas=8):
    """Un hilo que recorre un cuadrado de lado 1 yendo y viniendo: 2.000 puntos, en orden."""
    paso = np.linspace(0, filas, 2000, endpoint=False)
    fila = paso.astype(int)
    avance = paso - fila
    return np.column_stack([np.where(fila % 2 == 0, avance, 1 - avance), (fila + 0.5) / filas])

print("Taller listo.")
'''

C = [md(r'''
# C4.6 · El mapa

**Etapa 4, se toca. Cuaderno de ciencia.** Acompaña a P4.6. Con él terminas la etapa.

## Qué vas a entender hoy

La red de P4.6 metió una foto de 3.072 puntos en dos números, y con ellos adivinaba el tacto. Hoy verás las tres ideas que hay detrás:

1. Cómo se convierte un número cualquiera en una **probabilidad**.
2. Cómo se mide una **sorpresa**, y por qué quien exagera lo paga caro.
3. Qué es un buen **resumen**: cuántos números necesita, qué guarda y qué tira.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es buen sitio para parar.
'''), recuerda([
    ("¿Qué hace ReLU?", "Deja pasar lo positivo y convierte en cero lo negativo (P3.5)."),
    ("Una moneda sale cara 5 de cada 10 veces. ¿Qué probabilidad es?", "0,5 (C2.5)."),
    ("Una neurona, ¿qué cuenta hace?", "Multiplica cada entrada por su peso, lo suma todo y añade un número (P3.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. De un número a una probabilidad

La última neurona puede sacar cualquier número: −7, 0, 23. Una probabilidad tiene que estar entre 0 y 1. Hace falta algo que **aplaste**. Se llama **sigmoide**, y es así:

$$p = \frac{1}{1 + e^{-x}}$$

La letra $e$ es un número fijo, 2,718…, y $e^{-x}$ se escribe `np.exp(-x)`. No te asustes: solo importan tres cosas. Con `x` muy grande, $e^{-x}$ es casi 0, y sale 1. Con `x` muy negativo, es enorme, y sale casi 0. Con `x = 0` vale 1, y sale justo la mitad.
'''), *turno('''
Escribe la sigmoide: `1 / (1 + np.exp(-x))`.
''', '''def sigmoide(x):
    return ...

comprueba(limpio(respuesta_de(sigmoide, 0.0)), 0.5)
if hecho(sigmoide, 0.0):
    x = np.linspace(-8, 8, 200)
    plt.figure(figsize=(7, 3))
    plt.plot(x, sigmoide(x), color=AZUL, linewidth=2)
    plt.axhline(0.5, color=GRIS, linewidth=1)
    plt.xlabel("lo que saca la neurona")
    plt.ylabel("probabilidad")
    plt.show()
    for x in [-4, -1, 0, 1, 4]:
        print(f"{x:>3} → {con_coma(100 * sigmoide(x))} %")''', [
    '''    return 1 / (1 + np.exp(-x))'''],
    "Tal cual está en el enunciado. Cuidado con los paréntesis de abajo.",
    "En el centro, un empujoncito cambia mucho la respuesta. En las puntas, casi nada: quien ya está muy seguro cuesta de convencer.",
    titulo="Aplastar"), md('''
¿Y es **de fiar** esa probabilidad? Se comprueba como al hombre del tiempo. Junta todos los días que dijo «70 % de lluvia», y mira si llovió en 70 de cada 100. Si cuadra, está **calibrado**.

Al preparar P4.6 se lo hicimos a la red, con 400 fotos nuevas y 6.000 preguntas:

| Cuando decía, más o menos… | …ocurría |
|---|---|
| 0 % | 1 de cada 100 veces |
| 15 % | 9 |
| 48 % | 40 |
| 84 % | 94 |
| 99 % | 100 |

No está mal. Cuando duda, es más **prudente** de lo que debería: dice 84 y pasa el 94, dice 15 y pasa el 9. (La fila del medio sale de solo 83 casos, así que ese número no es muy fino.)
'''), md(r'''
## 3. Medir una sorpresa

En P4.6 medimos la sorpresa restando. Hay una manera mejor. Piensa en monedas:

- Que salga una cara no sorprende mucho. Llamemos a eso **1 bit** de sorpresa.
- Dos caras seguidas: pasa 1 de cada 4 veces. Son **2 bits**.
- Tres caras: 1 de cada 8, **3 bits**. Diez caras: 1 de cada 1.024, **10 bits**.

¿Ves la regla? La sorpresa es **cuántas monedas seguidas** harían falta para algo igual de raro. En matemáticas se llama **logaritmo en base 2**:

$$\text{sorpresa} = -\log_2(p)$$

`p` es la probabilidad que le dabas a **lo que ha pasado**.
'''), *turno('''
Escribe la sorpresa en bits: menos `np.log2(p)`.
''', '''def bits(p):
    return ...

comprueba([limpio(bits(p)) for p in [0.5, 0.25, 0.125]] if bits(0.5) is not ... else Ellipsis, [1.0, 2.0, 3.0])
if hecho(bits, 0.5):
    print("Le daba a lo que ha pasado…")
    for p in [0.99, 0.9, 0.5, 0.1, 0.01, 0.0001]:
        print(f"{con_coma(100 * p, 2):>6} %: {con_coma(bits(p))} bits   (restando saldría {con_coma(1 - p, 2)})")''', [
    '''    return -np.log2(p)'''],
    "`-np.log2(p)`, con el signo menos delante.",
    "Mira las dos últimas. Restando, estar equivocado con un 99 % de seguridad o con un 99,99 % es casi igual: 0,99 y 1,00. En bits, el segundo se lleva el **doble**. Y si dices «imposible» y ocurre, la sorpresa es infinita.",
    titulo="Contar monedas"), md('''
> **Para recordar:** nunca digas 0 % ni 100 %. Si te equivocas, no hay castigo bastante grande.

Casi todas las redes que contestan con probabilidades se entrenan para **sorprenderse lo menos posible**, contando así. También los programas que escriben texto: adivinan la palabra siguiente, y aprenden de cada sorpresa.

¿Por qué en P4.6 usamos la resta al cuadrado? Porque ya la conocías, y porque lo medimos: con tan pocos intentos, las dos daban casi lo mismo.
'''), code('''print("Llueve 7 de cada 10 días. ¿Quién se lleva menos sorpresas, de media?")
if bits(0.5) is not ...:
    for nombre, dice in [("el prudente, que dice 50 %", 0.5), ("el honrado, que dice 70 %", 0.7), ("el exagerado, que dice 99 %", 0.99)]:
        print(f"{nombre:<30} {con_coma(0.7 * bits(dice) + 0.3 * bits(1 - dice), 2)} bits al día")'''), md('''
Gana quien dice **lo que de verdad piensa**. Por eso es una buena nota para una red: la única manera de sacar la mejor es ser sincera.

**Buen sitio para parar.**
'''), md('''
## 4. ¿Cuántos números hacen falta?

La pelota podía moverse en dos direcciones. Con dos números, basta. ¿Y con uno? En P4.6 acertaba bastante, aunque fallaba más que con dos. ¿Cómo se las arregla para meter un **cuadrado** en un **hilo**?

Doblando el hilo, como una serpiente.
'''), *turno('''
`hilo` tiene 2.000 puntos de la serpiente, en orden. Para resumir un sitio del cuadrado en **un** número, buscamos el punto del hilo más cercano y nos quedamos con su **posición en la lista**. (Es la misma cuenta que `la_mas_parecida` en P4.6.)
''', '''def en_el_hilo(hilo, sitio):
    lejos = np.linalg.norm(hilo - sitio, axis=1)
    return ...

comprueba(respuesta_de(en_el_hilo, np.array([[0.0, 0.0], [0.5, 0.5], [1.0, 1.0]]), np.array([0.6, 0.6])), 1)
if hecho(en_el_hilo, np.ones((2, 2)), np.ones(2)):
    hilo = serpiente()
    sitios = AZAR.uniform(0.05, 0.85, (400, 2))
    numero = np.array([en_el_hilo(hilo, s) for s in sitios])
    al_lado = np.array([en_el_hilo(hilo, s + [0, 0.125]) for s in sitios])
    seguido = np.array([en_el_hilo(hilo, s + [0.05, 0]) for s in sitios])
    figura, cuadros = plt.subplots(1, 2, figsize=(9, 3.6))
    cuadros[0].plot(*hilo.T, color=GRIS, linewidth=1)
    cuadros[0].scatter(*sitios.T, c=numero, s=14, cmap="viridis")
    cuadros[0].set_title("un cuadrado, guardado en un número (el color)", fontsize=9)
    cuadros[1].hist(np.abs(al_lado - numero), bins=30, color=ROJO)
    cuadros[1].set_xlabel("cuánto salta el número al pasar a la fila de al lado", fontsize=9)
    plt.show()
    print("Moverse un poco a lo largo del hilo cambia el número en", con_coma(np.median(np.abs(seguido - numero)), 0))
    print("Moverse a la fila de al lado, casi tan cerca, lo cambia en", con_coma(np.median(np.abs(al_lado - numero)), 0), "y a veces en", int(np.abs(al_lado - numero).max()))''', [
    '''    return int(lejos.argmin())'''],
    "`int(lejos.argmin())`.",
    "Caber, cabe. Pero **se rompen los vecindarios**: dos sitios pegados quedan lejísimos en el hilo. La red tiene que aprenderse de memoria cada corte, y ahí es donde falla.",
    titulo="Un cuadrado en un hilo"), md('''
Es el mismo problema de los mapas del mundo. La Tierra es una esfera, y al aplanarla en un papel hay que cortar por algún sitio: por eso Alaska y Siberia, que casi se tocan, salen en las dos puntas.

> **Para recordar:** un buen resumen no solo guarda. Deja **cerca** lo que se parece.
'''), md('''
## 5. Lo que un buen mapa tira

Con ocho números, la red de P4.6 apenas mejoró. Le sobraban casi todos. Y con dos, tampoco guardaba **todo**: ni las baldosas del suelo, ni el brillo, ni la forma de los dedos. Nada de eso cambia lo que van a notar.

¿Cómo se decide qué tirar? Con una pregunta: *¿cambia en algo lo que va a pasar?*
'''), *turno('''
Dos situaciones son **la misma** para la mano si, para cualquier gesto, espera lo mismo. `a` y `b` son listas con lo que pasaría con cada gesto.

Escribe la condición: que **todas** las diferencias, sin signo, sean menores que `margen`. (Recuerda `.all()`.)
''', '''def da_lo_mismo(a, b, margen=0.05):
    return ...

comprueba([bool(da_lo_mismo(np.array(a), np.array(b))) for a, b in [([0, 1.0], [0, 0.98]), ([0, 1.0], [1.0, 1.0])]] if da_lo_mismo(np.ones(1), np.ones(1)) is not ... else Ellipsis, [True, False])
if da_lo_mismo(np.ones(1), np.ones(1)) is not ...:
    # lo que nota cada yema (índice, corazón, anular) al cerrar a medias y al cerrar del todo
    situaciones = {"pelota ante el índice, pulgar abierto": [0, 0, 0, 1, 0, 0], "pelota ante el índice, pulgar doblado": [0, 0, 0, 1, 0, 0],
                   "pelota ante el anular": [0, 0, 0, 0, 0, 1], "pelota detrás de la mano": [0, 0, 0, 0, 0, 0], "sin pelota": [0, 0, 0, 0, 0, 0]}
    grupos = []
    for nombre, nota in situaciones.items():
        for grupo in grupos:
            if da_lo_mismo(np.array(nota), np.array(situaciones[grupo[0]])):
                grupo.append(nombre)
                break
        else:
            grupos.append([nombre])
    print(len(situaciones), "fotos distintas, pero solo", len(grupos), "sitios en el mapa:")
    for grupo in grupos:
        print("  ·", "  =  ".join(grupo))''', [
    '''    return (np.abs(a - b) < margen).all()'''],
    "`(np.abs(a - b) < margen).all()`.",
    "«Pelota detrás de la mano» y «sin pelota» son lo mismo **para esta tarea**. Un mapa interior no es una foto pequeña: es una lista de lo que importa.",
    titulo="Lo que da igual"), md('''
Eso es una virtud y un peligro. Virtud, porque aprender con dos números es mucho más fácil que con 3.072. Peligro, porque lo que hoy tira quizá mañana haga falta. Si cambias la tarea a «coge la pelota con el pulgar», este mapa **ya no sirve**: del pulgar no se guardó nada. Volverá en 9.5.
'''), md('''
## 6. ¿Hay mapas así en la cabeza?

Dos cosas que sí se saben:

- En la corteza del cerebro hay una franja donde cada trocito siente una parte del cuerpo, **en orden**: el índice junto al corazón, el corazón junto al anular. Y las partes con más tacto, como los labios y las yemas, ocupan muchísimo más sitio del que les tocaría por tamaño. A ese dibujo deforme se le llama **homúnculo**.
- En monos hay neuronas que contestan cuando se les toca la mano y también cuando ven algo **cerca** de ella. Si la mano se mueve, la zona que vigilan se mueve con ella.

En P4.6, la red también reservó un sitio aparte para cada dedo, sin que nadie se lo pidiera. No es que la red sea un cerebro. Es que los dos resuelven un problema parecido, y a los dos les sale a cuenta guardar cerca **lo que se siente parecido**.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Creer que 0,9 es «sí» | Una de cada diez veces no lo es | Decidir según lo que cuesta equivocarse |
| Probar solo casos fáciles | Parece perfecta | Contar por separado cuando ocurre y cuando no |
| Cuantos más números, mejor | Aprende de memoria y no ahorra nada | Los justos |
| Leer el mapa como si fuera un plano | Los ejes no significan nada | Mira **quién es vecino de quién** |

El segundo es muy traicionero. En P4.6, sin mover un dedo, decir siempre «no toca» acertaría en 84 de cada 100 yemas. Por eso el hito mira las dos cosas por separado.

## 8. Qué está simplificado

- **«Dos direcciones, dos números»** vale cuando todo cambia suavemente. Si la pelota pudiera además desaparecer o cambiar de forma, harían falta más.
- **La red no sabe lo que no sabe.** Ante algo distinto de lo que ha vivido puede contestar 100 % y equivocarse, como con la pelota más alta. Estar calibrada con lo conocido no la protege de lo nuevo. Será el tema 5.11.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `serpiente(filas)` | Va y viene por el cuadrado: las filas pares hacia la derecha, y las impares hacia la izquierda |
| `for … else` | El `else` de un bucle se ejecuta solo si no se ha salido con `break` |
| `plt.hist(datos, bins=30)` | Reparte los datos en 30 cajones y dibuja cuántos hay en cada uno |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Sigmoide | La curva que aplasta cualquier número entre 0 y 1 |
| Calibrado | Que cuando dice 70 %, ocurre 70 de cada 100 veces |
| Bit | La sorpresa de una moneda |
| Entropía cruzada | La sorpresa media de una red. La verás con ese nombre en todas partes |
| Dimensión | Cuántas cosas pueden cambiar por separado |

**Has terminado la etapa 4.** La mano se ve, se conoce y siente. Sabe lo que va a notar antes de notarlo. Pero todavía no **quiere** nada. En la etapa 5 tendrá, por primera vez, un motivo: un botón que pulsar y una nota por cada intento. **Sigue en P5.1.**
''')]
