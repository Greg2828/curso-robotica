"""El cuaderno C3.1: correlación, casualidad y causa. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import DOS_MANOS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- I. Lo que usa este cuaderno ---
montar_dos_manos()

def gestos_de_distinto_tamano(cuantos, semilla):
    """La mano hace gestos grandes y pequeños. Devuelve el tamaño de cada gesto, en grados, y los píxeles que cambian en su lado y en el otro."""
    azar = np.random.default_rng(semilla)
    antes = empezar(semilla, "a su aire")
    tamanos, suyos, ajenos = [], [], []
    for _ in range(cuantos):
        principio = 16 * PRUEBA["mia"]
        salida = np.degrees(datos.ctrl[principio:principio + 16]).copy()
        parte = azar.random()                                     # qué parte del camino hace: del 0 al 100 %
        while True:
            destino = salida + parte * (azar.uniform(DESDE, HASTA) - salida)
            if not se_tocan(destino):
                break
        datos.ctrl[principio:principio + 16] = np.radians(destino)
        ahora = un_instante(False)
        cambian = np.abs(ahora.astype(int) - antes.astype(int)).max(axis=2) > 20
        lados = [int(cambian[:, :240].sum()), int(cambian[:, 240:].sum())]
        tamanos.append(np.abs(destino - salida).mean())
        suyos.append(lados[PRUEBA["mia"]])
        ajenos.append(lados[1 - PRUEBA["mia"]])
        antes = ahora
    return np.array(tamanos), np.array(suyos, float), np.array(ajenos, float)

def nube(cuadro, x, y, titulo, color, ejes=("", "")):
    cuadro.plot(x, y, "o", color=color, markersize=4, alpha=0.7)
    cuadro.set_title(titulo, fontsize=10.5)
    cuadro.set_xlabel(ejes[0])
    cuadro.set_ylabel(ejes[1])

def verano(dias, azar):
    """Unos años inventados en la costa. El calor decide las dos cosas, y ninguna influye en la otra."""
    calor = azar.uniform(5, 35, dias)
    helados = 100 + 10 * calor + azar.normal(0, 40, dias)
    rescates = 5 + 0.4 * calor + azar.normal(0, 1.8, dias)
    return calor, helados, rescates

def fabrica(robots, azar, repartir=None):
    """Robots de distinta edad. La grasa nueva NO hace nada. repartir decide a cuáles se les pone; si no se dice, el encargado
    se la pone a los nuevos, que son sus favoritos. Devuelve la edad, quién lleva grasa y las averías de cada uno."""
    edad = azar.uniform(0, 10, robots)
    grasa = edad < 4 if repartir is None else repartir(robots, azar)
    averias = 2 * edad + azar.normal(0, 2, robots)
    return edad, grasa, averias

def hecho(funcion, *datos_de_entrada):
    """¿Está ya escrita esa función?"""
    try:
        return type(funcion(*datos_de_entrada)) not in (type(...), str)
    except Exception:
        return False

print("Taller listo.")
'''

C = [md(r'''
# C3.1 · Ir juntos no es ser la causa

**Etapa 3, se reconoce. Cuaderno de ciencia.** Acompaña a P3.1.

## Qué vas a entender hoy

En P3.1 la mano se encontró contando coincidencias de síes y noes. Pero casi nada en el mundo es un sí o un no: un gesto puede ser grande, mediano o diminuto.

1. La **correlación**: un solo número que dice cuánto van juntas dos cosas.
2. Cuánta casualidad cabe en doce coincidencias.
3. Por qué los helados no provocan ahogamientos, y cómo se demuestra de verdad que algo **causa** otra cosa.
4. Un truco para encontrar al que te imita, que sirve también para medir **cuánto tarda** un ojo.

Hay cinco «✏ Tu turno». Calcula hora y tres cuartos; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("¿Por qué las dos manos coincidían al 100 % cuando sonaba música?", "Porque las dos seguían el mismo compás, y yo también. Ninguna seguía a la otra."),
    ("¿Cómo salió la mano de dudas?", "Decidiendo a cara o cruz. La moneda no la conoce nadie más."),
    ("¿Qué dos números resumen un montón de datos?", "La media, por dónde andan, y la desviación, cuánto se suelen apartar."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + DOS_MANOS + CORRECTOR + EXTRA, True), md('''
## 2. Verlo: gestos grandes y pequeños

Ahora la mano no elige entre moverse o no. Hace ochenta gestos de **todos los tamaños**. Cada punto es un gesto: a la derecha los grandes; arriba, los que cambian muchos píxeles.
'''), code('''tamano, suyos, ajenos = gestos_de_distinto_tamano(80, 6)
figura, cuadros = plt.subplots(1, 2, figsize=(10.5, 3.6), sharey=True)
nube(cuadros[0], tamano, suyos, "la mano que obedece", ROJO, ("tamaño del gesto (grados)", "píxeles que cambian"))
nube(cuadros[1], tamano, ajenos, "la otra", GRIS, ("tamaño del gesto (grados)", ""))
plt.show()'''), md('''
**Qué acabas de ver.** A la izquierda, los puntos suben juntos: a más gesto, más cambio. No es una raya perfecta, porque un dedo que se acerca al ojo cambia más píxeles que otro que se aleja, pero la **tendencia** salta a la vista. A la derecha no hay ninguna: la otra mano va a lo suyo.

Tu ojo lo distingue sin esfuerzo. Vamos a darle a la máquina un número que diga lo mismo.
'''), md(r'''
## 3. La correlación

### 3.1. Poner las dos cosas en la misma escala

Los grados van de 0 a 20 y los píxeles, de 0 a 20.000. No se pueden comparar así. Solución: en vez del valor, contar **cuántas desviaciones** está por encima o por debajo de su media.

$$z = \frac{\text{valor} - \text{media}}{\text{desviación}}$$

Un `z` de 0 es «lo normal». De 2, «muy por encima de lo normal». De −1, «algo por debajo». Ya no hay ni grados ni píxeles.
'''), *turno('''
Escribe la fórmula. `valores.mean()` y `valores.std()` son la media y la desviación.
''', '''def en_desviaciones(valores):
    return ...

comprueba(limpio(en_desviaciones(np.array([2, 4, 4, 4, 5, 5, 7, 9])), 2), [-1.5, -0.5, -0.5, -0.5, 0.0, 0.0, 1.0, 2.0])
if hecho(en_desviaciones, np.array([1, 2])):
    mayor = tamano.argmax()
    print("El gesto más grande:", con_coma(tamano[mayor]), "grados y", int(suyos[mayor]), "píxeles")
    print("En desviaciones:    ", con_coma(en_desviaciones(tamano)[mayor]), "y", con_coma(en_desviaciones(suyos)[mayor]))''', [
    '''    return (valores - valores.mean()) / valores.std()'''],
    "`(valores - valores.mean()) / valores.std()`. Los paréntesis de arriba hacen falta.",
    "Se llama **normalizar**, y no es un detalle: en 3.3 verás que, sin esto, una red no hay quien la entrene.",
    titulo="Contar en desviaciones"), md(r'''
### 3.2. Multiplicar y hacer la media

Ahora viene lo bonito. Multiplica los dos `z` de cada gesto:

| Gesto | Tamaño | Píxeles | Producto |
|---|---|---|---|
| Los dos por encima de lo normal | + | + | **+** |
| Los dos por debajo | − | − | **+** |
| Uno arriba y otro abajo | + | − | **−** |

Si van juntos, casi todos los productos son positivos. Si cada uno va por su lado, unos salen positivos y otros negativos, y **se anulan**. La media de esos productos es la **correlación**. Se suele escribir $r$:

$$r = \text{media de } (z_x \cdot z_y)$$

Va siempre de −1 a 1.
'''), *turno('''
Escríbela, usando tu función anterior dos veces.
''', '''def correlacion(x, y):
    return ...

comprueba(limpio(correlacion(np.array([1, 2, 3, 4]), np.array([10, 20, 30, 40]))), 1.0)
if hecho(correlacion, np.array([1, 2]), np.array([1, 3])):
    print("la mano que obedece:", con_coma(correlacion(tamano, suyos), 2))
    print("la otra:            ", con_coma(correlacion(tamano, ajenos), 2))
    azar = np.random.default_rng(2)
    x = azar.normal(0, 1, 200)
    casos = [("las dos suben", x + azar.normal(0, 0.3, 200)), ("van juntas, con ruido", x + azar.normal(0, 1.5, 200)),
             ("nada que ver", azar.normal(0, 1, 200)), ("una sube, otra baja", -x + azar.normal(0, 0.5, 200)), ("una U", x ** 2)]
    figura, cuadros = plt.subplots(1, 5, figsize=(14, 2.6))
    for cuadro, (nombre, y) in zip(cuadros, casos):
        nube(cuadro, x, y, f"{nombre}: {con_coma(correlacion(x, y), 2)}", AZUL)
        cuadro.set_xticks([])
        cuadro.set_yticks([])
    plt.show()''', [
    '''    return (en_desviaciones(x) * en_desviaciones(y)).mean()'''],
    "`(en_desviaciones(x) * en_desviaciones(y)).mean()`.",
    "Mira la última, la **U**: `y` depende por completo de `x`, y la correlación sale casi cero. Porque solo busca **rectas**. Correlación cero no quiere decir «no hay relación»: quiere decir «no hay una relación recta». En 3.4 una red aprenderá lo que esto no ve.",
    titulo="Un número entre −1 y 1"), md('''
| r | Qué significa |
|---|---|
| Cerca de 1 | Cuando una sube, la otra también |
| Cerca de −1 | Cuando una sube, la otra **baja**. Van igual de juntas, al revés |
| Cerca de 0 | No hay tendencia recta |

La otra mano no ha dado un 0 clavado. Con ochenta gestos, dos cosas que no tienen nada que ver pueden salir entre −0,2 y 0,2 solo por casualidad. De eso va el apartado 4.

Con síes y noes también funciona. La mano que obedece daría 1, igual que las coincidencias de P3.1.

> **Para recordar:** la correlación es la media de los productos, con cada cosa medida en desviaciones.
'''), md(r'''
## 4. ¿Y si es casualidad?

Con dos gestos, cualquiera coincide. ¿Cuántos hacen falta para fiarse? Ya sabes hacerlo, de C2.5: las probabilidades de cosas independientes se multiplican. Una mano ajena coincide contigo la mitad de las veces, así que coincidir en **todo** tiene una probabilidad de $0{,}5^{n}$.
'''), *turno('''
¿Con cuántos instantes la casualidad baja de `limite`? Empieza en 1 y ve sumando mientras `0.5 ** n` siga siendo mayor. En el hueco va la condición del `while`.
''', '''def instantes_necesarios(limite):
    n = 1
    sigue_siendo_facil = lambda n: ...
    while sigue_siendo_facil(n) is True:
        n = n + 1
    return n if sigue_siendo_facil(n) is False else ...

comprueba(instantes_necesarios(0.1), 4)
if hecho(instantes_necesarios, 0.1):
    for limite, dicho in [(0.05, "una de cada 20"), (0.001, "una de cada mil"), (0.000001, "una de cada millón")]:
        print(f"para que la casualidad sea menor que {dicho}: {instantes_necesarios(limite)} instantes")
    monedas = np.random.default_rng(0).random((100000, 12)) < 0.5
    print("Contando: de 100.000 manos ajenas, coinciden en los 12 instantes", int(monedas.all(axis=1).sum()), "| calculado:", con_coma(100000 * 0.5 ** 12))''', {
    "    sigue_siendo_facil = lambda n: ...": "    sigue_siendo_facil = lambda n: 0.5 ** n > limite"},
    "`0.5 ** n > limite`. `lambda n:` es una función de una línea: recibe `n` y devuelve lo que pongas detrás.",
    "Para pasar de una entre mil a una entre un millón **solo hay que doblar** los instantes. Cada moneda nueva corta la casualidad por la mitad. Por eso la mano puede estar tan segura tan pronto.",
    titulo="Contra la casualidad"), md('''
### El error del que busca mucho

Doce coincidencias son una entre 4.096. ¿Seguro que no puede ser casualidad? Depende de **en cuántos sitios mires**. La foto tiene 172.800 píxeles. Si cada uno lanzara su moneda, unos **cuarenta** coincidirían contigo las doce veces, sin tener nada que ver.

Quien prueba mil cosas y solo cuenta la que funcionó, siempre encuentra algo. Es la razón de que para pintar la silueta usáramos ochenta instantes, y no doce.

**Buen sitio para parar.**
'''), md('''
## 5. Los helados y los ahogamientos

Cuatro años en la costa. Cada punto es un día. El programa está hecho para que **ni los helados influyan en los rescates, ni al revés**:
'''), code('''calor, helados, rescates = verano(1460, np.random.default_rng(1))
figura, cuadros = plt.subplots(1, 3, figsize=(13, 3.2))
nube(cuadros[0], helados, rescates, "¿los helados son peligrosos?", ROJO, ("helados vendidos", "rescates en la playa"))
nube(cuadros[1], calor, helados, "el calor y los helados", AZUL, ("grados de temperatura", "helados vendidos"))
nube(cuadros[2], calor, rescates, "el calor y los rescates", AZUL, ("grados de temperatura", "rescates"))
plt.tight_layout()
plt.show()
if hecho(correlacion, np.array([1, 2]), np.array([1, 3])):
    print("Correlación entre helados y rescates:", con_coma(correlacion(helados, rescates), 2))
    parecidos = (calor > 28) & (calor < 31)
    print("La misma, solo en los días de 28 a 31 grados:", con_coma(correlacion(helados[parecidos], rescates[parecidos]), 2))'''), md('''
Una correlación muy alta, y es **mentira** que una cosa lleve a la otra. Las dos dependen de una tercera cosa que no estaba en la primera gráfica: el **calor**. Era la música de P3.1.

Fíjate en la última línea. Si comparas solo días **igual de calurosos**, la correlación prácticamente desaparece. Es una manera de descubrir el engaño… si se te ocurre pensar en el calor. ¿Y si no se te ocurre?

### La trampa, en una fábrica

Un encargado prueba una grasa nueva en algunos robots. Al cabo de un año, los robots con grasa nueva tienen **muchas menos averías**. Compramos toneladas de grasa. ¿No?
'''), *turno('''
Lo que se compara es la avería media de los que llevan grasa **menos** la de los que no. `grasa` es una fila de síes y noes: `averias[grasa]` son los que la llevan, y `averias[~grasa]`, los que no.
''', '''def efecto(averias, grasa):
    return ...

comprueba(limpio(efecto(np.array([1.0, 3.0, 10.0, 12.0]), np.array([True, True, False, False]))), -9.0)
if hecho(efecto, np.array([1.0, 2.0]), np.array([True, False])):
    edad, grasa, averias = fabrica(400, np.random.default_rng(3))
    print("El encargado eligió los robots. Con grasa, las averías cambian en", con_coma(efecto(averias, grasa)))
    print("   edad media de los que llevan grasa:", con_coma(edad[grasa].mean()), "años | de los que no:", con_coma(edad[~grasa].mean()))
    edad, grasa, averias = fabrica(400, np.random.default_rng(3), lambda n, azar: azar.random(n) < 0.5)
    print("Los elegimos a cara o cruz. Con grasa, las averías cambian en", con_coma(efecto(averias, grasa)))
    print("   edad media de los que llevan grasa:", con_coma(edad[grasa].mean()), "años | de los que no:", con_coma(edad[~grasa].mean()))''', [
    '''    return averias[grasa].mean() - averias[~grasa].mean()'''],
    "`averias[grasa].mean() - averias[~grasa].mean()`.",
    "La grasa **no hacía nada**. El encargado se la había puesto a los robots nuevos, que se estropean menos por ser nuevos. Al repartirla a cara o cruz, los dos grupos tienen la misma edad, **y también se parecen en todo lo demás**, hasta en lo que no se nos ha ocurrido medir. Esa es la magia de la moneda.",
    titulo="Con y sin"), md('''
A esto se le llama **experimento aleatorio**, y es como se prueban los medicamentos. No hace falta conocer todas las causas ocultas: el azar las reparte entre los dos grupos y las anula.

Y es exactamente lo que hizo la mano en P3.1. Tu función `efecto` y la suya, `mando_de`, son **la misma resta**. La mano hacía un ensayo clínico en cada píxel.

> **Para recordar:** para saber si A causa B, cambia A **tú**, a cara o cruz, y mira B.
'''), md('''
## 6. Lo que ve la mano: descubrir al que me imita

Una de las trampas de P3.1 era la mano que **te imita** con un instante de retraso. Su coincidencia contigo salía baja. ¿Podemos cazarla? Sí: comparando lo que vi **ahora** con lo que hice **antes**.
'''), *turno('''
Recibe lo que hice, lo que vi y un `retraso` en instantes. Hay que quitar los últimos de `yo` y los primeros de `visto`, para que cada orden quede enfrente de lo que se vio `retraso` instantes **después**.

- Sin los primeros `retraso`: `visto[retraso:]`.
- Los que quedan de `yo`, para que midan lo mismo: `yo[:len(yo) - retraso]`.
''', '''def con_retraso(yo, visto, retraso):
    ordenes = ...
    respuestas = ...
    if ordenes is ... or respuestas is ...:
        return ...
    return correlacion(ordenes, respuestas)

comprueba(limpio(con_retraso(np.array([1, 0, 0, 1, 1, 0]), np.array([0, 0, 1, 0, 0, 1]), 2)), 1.0)
if hecho(con_retraso, np.array([1, 0, 0, 1]), np.array([0, 1, 0, 0]), 1):
    azar = np.random.default_rng(12)
    plan, antes, visto = azar.random(30) < 0.5, empezar(12, "me imita"), []
    for me_muevo in plan:
        ahora = un_instante(me_muevo)
        cambian = np.abs(ahora.astype(int) - antes.astype(int)).max(axis=2) > 20
        visto.append([cambian[:, :240].sum() > 1000, cambian[:, 240:].sum() > 1000])
        antes = ahora
    plan, visto = plan + 0.0, np.array(visto) + 0.0
    figura, cuadro = plt.subplots(figsize=(7, 3))
    for lado, nombre, color in [(0, "izquierda", AZUL), (1, "derecha", VERDE)]:
        curva = [con_retraso(plan, visto[:, lado], r) for r in range(5)]
        cuadro.plot(range(5), curva, "o-", color=color, label=nombre)
        print(nombre, "| correlación con retraso 0, 1, 2, 3 y 4:", [con_coma(c, 2) for c in curva])
    cuadro.set_xticks(range(5))
    cuadro.set_xlabel("retraso (instantes)")
    cuadro.set_ylabel("correlación")
    cuadro.legend()
    plt.show()''', {
    "    ordenes = ...": "    ordenes = yo[:len(yo) - retraso]",
    "    respuestas = ...": "    respuestas = visto[retraso:]"},
    "`yo[:len(yo) - retraso]` y `visto[retraso:]`.",
    "Cada una tiene su pico. La tuya, en el 0; la imitadora, en el 1. **El sitio del pico es el retraso.** Este truco mide lo que tarda cualquier cosa: el ojo del tema 2.3, el eco de un murciélago o el radar de un coche.",
    titulo="Comparar con el pasado"), md('''
Un apunte incómodo: la imitadora **sí** está causada por ti. Si tú te mueves, ella se moverá. No es tuya, y sin embargo la mandas. El retraso es lo que separa mi cuerpo de alguien que me sigue el juego. A los niños pequeños les encanta que les imiten, y quizá sea una de las maneras de descubrir que **hay alguien más**.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| «Van juntas, luego una causa la otra» | Se compra grasa que no sirve | Puede haber un calor detrás |
| «Correlación cero, luego no hay relación» | Se pierde una U | Solo busca rectas. **Dibuja** siempre la nube |
| Buscar en mil sitios y contar solo el que salió | Aparecen maravillas que no se repiten | Vuelve a probar **solo ese**, con datos nuevos |
| Dejar que alguien elija el grupo de prueba | El favorito siempre gana | Que elija una moneda |
| Quedarse con los que terminaron | Los aviones de Wald, en C2.5 | Cuenta también los que se fueron |

## 8. Qué está simplificado

- **Solo dos cosas a la vez.** Con tres o más hacen falta otras herramientas. La primera, una recta con varias entradas, llega en 3.3.
- **La moneda no siempre se puede tirar.** No vas a hacer fumar a gente para ver qué pasa. Hay toda una ciencia para sacar causas sin experimento, y es difícil.
- **Coincidir al 100 %** funciona en un simulador. Con una cámara real habrá instantes en que el ojo falle, y habrá que conformarse con, por ejemplo, 18 de 20, y echar la cuenta de la casualidad otra vez.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.1. Lo nuevo está en I.

| Orden | Qué hace |
|---|---|
| `gestos_de_distinto_tamano(cuantos, semilla)` | Sortea un destino y hace solo una parte del camino, para que haya gestos de todos los tamaños |
| `verano(dias, azar)` | Inventa un calor por día, y con él, los helados y los rescates, cada uno con su ruido |
| `fabrica(robots, azar, repartir)` | Da a cada robot una edad y unas averías que solo dependen de la edad |
| `nube(...)` | Dibuja un punto por pareja de datos |

| En las celdas | Qué es |
|---|---|
| `(calor > 28) & (calor < 31)` | Las dos cosas a la vez: `&` es «y» entre tablas |
| `plan + 0.0` | Convierte síes y noes en unos y ceros |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Correlación | Un número de −1 a 1: cuánto van juntas dos cosas, en línea recta |
| Normalizar | Contar cada valor en desviaciones respecto a su media |
| Causa común | Una tercera cosa que mueve a las otras dos |
| Experimento aleatorio | Decidir a cara o cruz quién recibe el cambio |
| Efecto | La media de los que lo reciben menos la de los que no |

**Sigue en P3.2.** La mano ya sabe **que** manda. Ahora quiere saber **cuánto**: si doblo este motor diez grados, ¿a qué píxel irá la yema? La respuesta es la máquina de aprender más pequeña que existe: una recta.
''')]
