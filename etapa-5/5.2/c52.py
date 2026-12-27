"""El cuaderno C5.2: lo que se pierde por explorar y el optimismo ante la duda. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. Una sala de máquinas tragaperras ---
MAQUINAS = np.array([0.20, 0.35, 0.50, 0.40, 0.60])          # la probabilidad de premio de cada una. Quien juega no la sabe

def jugar(puntuar, atrevimiento=0, tiradas=1000, maquinas=MAQUINAS, jugadores=400, semilla=52):
    """Cuatrocientas personas juegan a la vez, cada una por su cuenta. En cada tirada, con probabilidad «atrevimiento» eligen
    a voleo; si no, la máquina con más puntos según puntuar(medias, veces). Devuelve qué máquina eligió cada una cada vez."""
    azar = np.random.default_rng(semilla)
    filas = np.arange(jugadores)
    premios, veces = np.zeros((jugadores, len(maquinas))), np.zeros((jugadores, len(maquinas)))
    elegidas = np.zeros((tiradas, jugadores), dtype=int)
    for t in range(tiradas):
        if t < len(maquinas):
            elige = np.full(jugadores, t)                                  # al empezar, una vez cada máquina
        else:
            puntos = puntuar(premios / veces, veces) + azar.uniform(0, 1e-6, veces.shape)      # los empates, a suertes
            elige = np.where(azar.uniform(size=jugadores) < atrevimiento, azar.integers(0, len(maquinas), jugadores), puntos.argmax(axis=1))
        premios[filas, elige] += azar.uniform(size=jugadores) < maquinas[elige]
        veces[filas, elige] += 1
        elegidas[t] = elige
    return elegidas

print("Taller listo. Cinco máquinas te esperan.")
'''

C = [md(r'''
# C5.2 · Explorar

**Etapa 5, mueve cosas. Cuaderno de ciencia.** Acompaña a P5.2.

## Qué vas a entender hoy

El problema de P5.2 es tan general que los matemáticos le han puesto un disfraz sencillo: una sala con varias máquinas tragaperras. Cada una da premio con una probabilidad distinta, y tú no sabes cuál es la buena.

1. Cómo se mide lo que **cuesta** no saber.
2. Cuánto conviene explorar, y por qué depende de **cuánto tiempo te queda**.
3. Una forma de explorar más lista que tirar un dado: el **optimismo**.

Hay cuatro «✏ Tu turno». Calcula una hora y cuarto; el final del apartado 3 es buen sitio para parar.
'''), recuerda([
    ("¿Qué es el valor esperado de una máquina?", "Lo que da de media por tirada, si juegas muchísimas veces (C5.1)."),
    ("Has repetido un gesto 4 veces, y otro, 100. ¿De cuál dudas más?", "Del de 4: la duda baja con la raíz de las veces (C5.1)."),
    ("¿Qué le pasó a la mano que nunca exploraba?", "Se convenció de que el mando no giraba, y nada la sacó de ahí (P5.2)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md('''
## 2. Lo que te pierdes

Las cinco máquinas dan premio 20, 35, 50, 40 y 60 de cada 100 veces. La mejor es la última. Si lo supieras, jugarías siempre ahí. Cada vez que tiras de otra, **te pierdes algo**: en la de 50, diez premios de cada cien.

A la suma de todo lo que te has ido perdiendo se la llama **arrepentimiento** (en inglés, *regret*). Es la factura de no saber.
'''), *turno('''
`maquinas` son las probabilidades, y `elegidas`, qué máquina se tocó en cada tirada. Lo que da la elegida es `maquinas[elegidas]`.

Devuelve lo que se pierde en cada tirada: lo que da la **mejor** (`maquinas.max()`) menos lo que da la elegida.
''', '''def se_pierde(maquinas, elegidas):
    return ...

comprueba(limpio(respuesta_de(se_pierde, MAQUINAS, np.array([4, 2, 0])), 2), [0.0, 0.1, 0.4])
listo_1 = hecho(se_pierde, MAQUINAS, np.array([0]))''', [
    '''    return maquinas.max() - maquinas[elegidas]'''],
    "`maquinas.max() - maquinas[elegidas]`.",
    "Fíjate en que no miramos si **tocó** el premio, sino lo que esa máquina da de media. Perder jugando bien no es para arrepentirse. Ganar jugando mal, sí.",
    titulo="La factura"), code('''if listo_1:
    def factura(elegidas, maquinas=MAQUINAS):
        """Lo perdido hasta cada tirada, de media entre todos los jugadores."""
        return se_pierde(maquinas, elegidas).mean(axis=1).cumsum()

    solo_la_media = lambda medias, veces: medias                        # aprovechar: la que mejor media lleva
    plt.figure(figsize=(8, 3.6))
    for nombre, cuanto, color in [("nunca explora", 0, ROJO), ("explora 1 de cada 10", 0.1, AZUL), ("siempre explora", 1, GRIS)]:
        elegidas = jugar(solo_la_media, cuanto)
        plt.plot(factura(elegidas), color=color, linewidth=2, label=nombre)
        print(f"{nombre:<22} pierde {con_coma(factura(elegidas)[-1], 0):>4} premios en 1.000 tiradas. Acaba en la mejor máquina el {con_coma(100 * (elegidas[-100:] == 4).mean(), 0)} % de las veces")
    plt.xlabel("tiradas")
    plt.ylabel("premios perdidos")
    plt.legend()
    plt.show()'''), md('''
Mira la **forma** de las líneas, no solo dónde acaban. Una recta que sube siempre igual es alguien que **no aprende**: pierde hoy lo mismo que ayer. Una línea que se va tumbando es alguien que cada vez se equivoca menos.

La que nunca explora parece que aprende rápido, y se tumba pronto… en el sitio equivocado. Algo más de la mitad de sus jugadores acaba pegada a una máquina peor, porque la buena les falló las primeras veces.
'''), md('''
## 3. ¿Cuánto te queda?

Estás de paso en una ciudad: una sola cena. ¿Pruebas un sitio a ciegas, o vas al que ya te gustó al mediodía? ¿Y si te acabas de **mudar** allí para diez años?
'''), *turno('''
`facturas` es una tabla: una fila por cada atrevimiento probado, y una columna por cada duración. Lo que hay dentro es lo perdido.

Para cada columna, queremos el atrevimiento que **menos** pierde. `facturas.argmin(axis=0)` da, columna a columna, la posición del menor. Úsala para elegir de la lista `atrevimientos`.
''', '''def el_mejor_atrevimiento(atrevimientos, facturas):
    return ...

comprueba(limpio(respuesta_de(el_mejor_atrevimiento, np.array([0.0, 0.1, 0.5]), np.array([[1.0, 90], [2, 20], [5, 50]]))), [0.0, 0.1])
listo_2 = listo_1 and hecho(el_mejor_atrevimiento, np.ones(2), np.ones((2, 2)))
if listo_2:
    atrevimientos = np.array([0, 0.02, 0.05, 0.1, 0.2, 0.4, 1])
    duraciones = [10, 100, 1000, 5000]
    lineas = [factura(jugar(solo_la_media, a, tiradas=5000)) for a in atrevimientos]
    facturas = np.array([[linea[d - 1] / d for d in duraciones] for linea in lineas])
    print("premios perdidos de cada 100 tiradas, según el atrevimiento")
    print("  si juegas  " + "".join(f"{con_coma(a, 2):>8}" for a in atrevimientos) + "     el mejor")
    for columna, (duracion, mejor) in enumerate(zip(duraciones, el_mejor_atrevimiento(atrevimientos, facturas))):
        print(f"{duracion:>6} veces " + "".join(f"{con_coma(100 * v):>8}" for v in facturas[:, columna]) + f"{con_coma(mejor, 2):>13}")''', [
    '''    return atrevimientos[facturas.argmin(axis=0)]'''],
    "`atrevimientos[facturas.argmin(axis=0)]`.",
    "Lee la tabla por filas. Para 10 tiradas, lo mejor es no explorar nada. Para 100, casi da igual. Para 5.000, no explorar sale **tres veces más caro**. ¿Y por qué la última fila prefiere 0,05 y no 0,1? No es que pruebe menos: 5 de cada 100, en 5.000 tiradas, son 250 pruebas, más que las 100 de la fila de arriba. Es que, cuando ya sabes, seguir probando es tirar el dinero.",
    titulo="De paso o mudándote"), md('''
> **Para recordar:** explorar es una inversión. Cuanto más futuro te queda para cobrarla, más te conviene.

Por eso el atrevimiento de P5.2 **bajaba**: al principio quedaban 400 peticiones por delante; al final, ninguna.

**Buen sitio para parar.**
'''), md(r'''
## 4. Explorar con cabeza

Tirar un dado para explorar es bastante tonto. Si ya has probado la máquina 1 doscientas veces y es malísima, ¿para qué volver? Y si otra solo la has probado dos veces y falló las dos, ¿de verdad sabes que es mala?

No es lo mismo **saber que algo es malo** que **no saber si es bueno**. La idea: a cada máquina, súmale a su media un premio por **desconocida**. Y ese premio ya lo tienes: es la duda de C5.1.

$$\text{puntos} = \text{media} + \frac{1}{\sqrt{\text{veces}}}$$

(Con notas de 0 y 1, la duda es como mucho $0{,}5 / \sqrt{n}$. Aquí se suman **dos** dudas: lo más alto que podría valer, siendo razonable.)
'''), *turno('''
Escribe los puntos. `medias` y `veces` son tablas del mismo tamaño; la cuenta se hace de golpe para todas.
''', '''def con_optimismo(medias, veces):
    return ...

comprueba(limpio(respuesta_de(con_optimismo, np.array([0.5, 0.4]), np.array([100.0, 4.0])), 2), [0.6, 0.9])
listo_3 = listo_2 and hecho(con_optimismo, np.ones(2), np.ones(2))
if listo_3:
    plt.figure(figsize=(8, 3.6))
    for nombre, regla, cuanto, color in [("explora 1 de cada 10, a voleo", solo_la_media, 0.1, AZUL), ("explora con optimismo", con_optimismo, 0, VERDE)]:
        elegidas = jugar(regla, cuanto, tiradas=5000)
        plt.plot(factura(elegidas), color=color, linewidth=2, label=nombre)
        reparto = [round(100 * (elegidas == m).mean()) for m in range(5)]
        print(f"{nombre:<30} pierde {con_coma(factura(elegidas)[-1], 0):>4} premios en 5.000 tiradas. Reparto entre las cinco (%):", reparto)
    plt.xlabel("tiradas")
    plt.ylabel("premios perdidos")
    plt.legend()
    plt.show()''', [
    '''    return medias + 1 / np.sqrt(veces)'''],
    "`medias + 1 / np.sqrt(veces)`.",
    "Se pierde la tercera parte, y sin tirar ningún dado. Mira el reparto: a las máquinas 1 y 2, las malas de verdad, casi ni las toca. Gasta sus pruebas en las que **podrían** ser la mejor.",
    titulo="El beneficio de la duda"), md('''
En el ejemplo del corrector, la máquina que daba 0,4 en cuatro tiradas saca **más** puntos que la que da 0,5 en cien. No porque sea mejor, sino porque **podría** serlo.

A esto se lo llama **optimismo ante la incertidumbre**, y es una idea preciosa. Si tu optimismo era acertado, has encontrado algo bueno. Y si no, has aprendido algo: la duda baja, sus puntos también, y no vuelves. **Ganas en los dos casos.**
'''), md('''
## 5. ¿Y si las máquinas cambian?

A mitad de la partida, el dueño del local cambia las máquinas: la mejor pasa a ser la peor. Como el motor desgastado de P5.2.
'''), *turno('''
Para adaptarse hay que **olvidar**. En vez de la media de todas las notas, la de las últimas. `notas` es una lista de notas en orden; devuelve la media de las últimas `cuantas`. Las últimas tres de una tabla son `tabla[-3:]`.
''', '''def media_reciente(notas, cuantas):
    return ...

comprueba(limpio(respuesta_de(media_reciente, np.array([1.0, 1, 1, 1, 0, 0]), 2)), 0.0)
if listo_3 and hecho(media_reciente, np.ones(3), 2):
    azar = np.random.default_rng(1)
    notas = np.concatenate([azar.uniform(size=300) < 0.6, azar.uniform(size=200) < 0.2]).astype(float)     # cambia en la 300
    cuando = np.arange(60, 500)
    plt.figure(figsize=(8, 3.2))
    plt.plot([0, 300, 300, 500], [0.6, 0.6, 0.2, 0.2], color=GRIS, linewidth=1.5, label="lo que da de verdad")
    plt.plot(cuando, [notas[:n].mean() for n in cuando], color=ROJO, linewidth=2, label="media de todas")
    plt.plot(cuando, [media_reciente(notas[:n], 60) for n in cuando], color=VERDE, linewidth=2, label="media de las últimas 60")
    plt.xlabel("tiradas")
    plt.ylabel("lo que cree que da")
    plt.legend(fontsize=8)
    plt.show()
    print("200 tiradas después del cambio, la máquina da 0,2. La media de todas cree", con_coma(notas.mean(), 2), "| la reciente,", con_coma(media_reciente(notas, 60), 2))''', [
    '''    return notas[-cuantas:].mean()'''],
    "`notas[-cuantas:].mean()`.",
    "La roja arrastra el pasado como una mochila. La verde se entera enseguida, y a cambio **tiembla** más: 60 notas dan más duda que 300. Es el mismo trato que viste con los filtros en P4.2: quieto y tarde, o rápido y nervioso.",
    titulo="Saber olvidar"), md('''
## 6. Y la cámara, ¿qué pinta aquí?

En P5.2 la libreta se llenaba con lo que **leía el ojo**. Un ojo que tiembla añade su propia duda a cada nota, y las dudas se suman: hacen falta más repeticiones para estar igual de segura.

Hay algo más. El optimismo necesita saber **cuántas veces** has probado algo. Con cinco máquinas es fácil: se cuentan. Con cuatro motores no hay dos gestos iguales, y con fotos tampoco hay dos fotos iguales. ¿Cuántas veces has visto **esto**? Ya no se puede contar. En 5.9 lo resolveremos de otra manera: si no sabes predecir lo que va a pasar, es que es nuevo.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Descartar algo porque falló una vez | Te quedas con lo segundo mejor, para siempre | Darle el beneficio de la duda |
| Explorar siempre igual | Pagas la factura hasta el final | Que baje con el tiempo |
| Medir a una mano mientras explora | Parece peor de lo que es | Examen aparte, sin explorar |
| Promediar toda la vida en un mundo que cambia | Aciertas sobre el pasado | Olvidar |

## 8. Qué está simplificado

- **La fórmula de los libros** (se llama UCB) lleva dentro de la raíz un término que crece muy despacio con las tiradas, para que ninguna máquina quede olvidada del todo. En partidas cortas apenas se nota, y aquí se ha quitado.
- **Las máquinas no se acuerdan.** Tirar de una no cambia las otras. En el mundo real, lo que haces ahora cambia lo que podrás hacer después: eso empieza en 5.3.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `jugar(puntuar, atrevimiento, …)` | 400 personas a la vez: cada fila de las tablas es una |
| `np.where(condición, a, b)` | Donde se cumple, `a`; donde no, `b` |
| `premios[filas, elige] += …` | A cada persona le apunta el premio en la máquina que ha elegido |
| `.cumsum()` | La suma acumulada: 1, 2, 3 se convierte en 1, 3, 6 |
| `lambda medias, veces: medias` | Una función corta, sin nombre propio, escrita en una línea |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Tragaperras de varios brazos | El nombre del problema de explorar o aprovechar (*multi-armed bandit*) |
| Arrepentimiento | Todo lo que has dejado de ganar por no saber |
| Optimismo ante la incertidumbre | Tratar lo desconocido como si fuera lo mejor que razonablemente puede ser |

**Sigue en P5.3.** Hasta ahora, un intento era una sola decisión. Empujar un cubo hasta una marca no se hace de un manotazo: hay que mirar, empujar un poco, volver a mirar.
''')]
