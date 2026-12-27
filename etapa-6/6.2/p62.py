"""El cuaderno P6.2: poner nota a un agarre antes de probarlo. Conos, cierre de fuerza y mesa de tortura. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun6 import AGARRES, PALMA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def parejas_claras(cosa, aguante, diferencia=3):
    """Todas las parejas de agarres que se diferencian de verdad: más de 3 newtons."""
    return [(a, b) for a in range(len(aguante)) for b in range(a) if abs(aguante[a] - aguante[b]) > diferencia]

def ensenar(agarres, titulos):
    """Las fotos del ojo de varios agarres."""
    mano, fotos = Palmas(1), []
    for agarre in agarres:
        mano.fisica = agarre.fisica[None]
        fotos.append(mano.mirar(0))
    mediapy.show_images(dict(zip(titulos, fotos)), width=330)

print("Taller listo.")
'''

P = [md(r'''
# P6.2 · ¿Cuál se cae antes?

**Etapa 6, sujeta. Cuaderno de práctica.** Va después de C6.1.

## Qué vas a hacer hoy

Dos manos sostienen un cubo boca abajo. Las dos fotos se parecen. Le das un golpecito a cada una: una ni se entera, y a la otra se le cae.

¿Se podía saber **antes** de dar el golpe? Es una de las preguntas más antiguas de la robótica, y tiene respuesta de libro: se ponen unos conos en los sitios donde tocan los dedos, y se echa una cuenta. Hoy vas a:

1. Montar una **mesa de tortura**: empujar cuarenta agarres hasta que suelten el cubo.
2. Programar la cuenta de los libros, pieza a pieza.
3. Ver si acierta. Y si acierta **más que una tontería**, que es como hay que preguntarlo.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué dos sumas tienen que dar cero para que algo se esté quieto?", "La de las fuerzas y la de los pares (C6.1)."),
    ("¿Cuándo resbala un dedo?", "Cuando la fuerza se tumba más que el ángulo de su roce (P4.4)."),
    ("¿Con qué hay que comparar un método listo?", "Con lo más tonto que funcione (P5.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + PALMA + AGARRES + EXTRA, True), md('''
## 2. La mesa de tortura

`coleccion` prueba 256 posturas muy distintas y guarda las que sostienen el cubo boca abajo. Todas aguantan. Ninguna se ha entrenado.

`torturar` coge cada una y empuja el cubo, cada vez más fuerte, en **14 direcciones** repartidas alrededor. Apunta con cuántos newtons se escapa.

Tienes 14 números por agarre. ¿Con cuál te quedas para decir lo bueno que es? Piensa en una cadena: no vale lo que su eslabón medio.
'''), *turno('''
Un agarre vale lo que aguanta en su **peor** dirección. `aguantes` es una tabla de agarres × 14. Coge el menor de cada fila: `aguantes.min(axis=1)`.
''', '''def lo_que_vale(aguantes):
    return ...

prueba = np.array([[9.0, 2.0, 8.0], [5.0, 5.0, 6.0]])
comprueba(numeros(respuesta_de(lo_que_vale, prueba)) if hecho(lo_que_vale, prueba) else Ellipsis, [2.0, 5.0])
listo_1 = hecho(lo_que_vale, prueba)
if listo_1:
    empieza = time.time()
    agarres = coleccion(1)
    aguantes = torturar(agarres)
    vale = lo_que_vale(aguantes)
    print(f"{len(agarres)} agarres torturados en {round(time.time() - empieza)} segundos")
    plt.figure(figsize=(7, 2.6))
    plt.hist(vale, bins=15, color=AZUL)
    plt.xlabel("newtons que aguanta en su peor dirección")
    plt.ylabel("agarres")
    plt.show()
    orden = np.argsort(vale)
    ensenar([agarres[orden[1]], agarres[orden[-1]]], ["agarre 1", "agarre 2"])''', [
    '''    return aguantes.min(axis=1)'''],
    "`aguantes.min(axis=1)`.",
    "El cubo pesa 0,6 newtons, y todos lo sostienen. Pero al peor lo tumba un empujón de 1 newton, y al mejor le hacen falta más de 10. En las fotos, el primero es el que casi se cae solo. ¿Lo habrías dicho?",
    titulo="El eslabón más débil"), md('''
## 3. Primero, la tontería

Antes de los conos, la idea más simple posible: el que **más aprieta** se cae menos. Vamos a sumar lo que aprietan los dedos (la palma no cuenta, que solo recibe).

¿Cómo se mide si una nota acierta? Con **parejas**: coges dos agarres que se diferencien de verdad, y miras si la nota pone delante al que más aguanta. Tirando una moneda acertarías 50 de cada 100.
'''), *turno('''
`nota_a` y `nota_b` son las notas de los dos agarres, y `vale_a` y `vale_b`, lo que aguantaron. Acierta si las dos comparaciones dicen lo mismo: `(nota_a > nota_b) == (vale_a > vale_b)`.
''', '''def acierta(nota_a, nota_b, vale_a, vale_b):
    return ...

comprueba([bool(respuesta_de(acierta, 3, 1, 9, 5)), bool(respuesta_de(acierta, 3, 1, 5, 9))] if hecho(acierta, 3, 1, 9, 5) else Ellipsis, [True, False])
listo_2 = listo_1 and hecho(acierta, 3, 1, 9, 5)

def cuantas_acierta(nota, vale):
    """De cada 100 parejas claras, en cuántas la nota pone delante al que más aguanta."""
    return 100 * np.mean([acierta(nota[a], nota[b], vale[a], vale[b]) for a, b in parejas_claras(nota, vale)])

if listo_2:
    apriete = np.array([sum(toque.aprieta for toque in agarre.toques if toque.pieza != "palma") for agarre in agarres])
    print("Parejas claras:", len(parejas_claras(apriete, vale)))
    print("De cada 100, acierta «el que más aprieta»:", round(cuantas_acierta(apriete, vale)))''', [
    '''    return (nota_a > nota_b) == (vale_a > vale_b)'''],
    "`(nota_a > nota_b) == (vale_a > vale_b)`.",
    "Para ser una tontería, funciona de maravilla. Apúntate el número: es el **listón** de los libros.",
    titulo="A parejas"), md(r'''
## 4. Los conos

¿Qué puede hacer un dedo que toca el cubo? Empujar de frente. También un poco **de lado**, gracias al roce, pero solo un poco: si se tumba demasiado, resbala. Todas las fuerzas que puede hacer sin resbalar forman un **cono**, con la punta en el sitio del toque (C4.4).

```text
          ╲       │       ╱
           ╲      │      ╱        dentro del cono: aguanta
            ╲     │     ╱         fuera: resbala
             ╲    │    ╱
              ╲   │   ╱
     ══════════╲══●══╱══════════  la cara del cubo
                 dedo
```

Un cono tiene infinitas direcciones. Para echar cuentas se cambia por una **pirámide de ocho aristas**, como una tienda de campaña. Cualquier fuerza de dentro es una mezcla de esas ocho.
'''), *turno('''
Una arista es la flecha de frente más un trozo hacia un lado. El trozo es el roce: `normal + ROCE * lado`.
''', '''def arista(normal, lado):
    return ...

prueba = np.array([0.0, 0.0, 1.0]), np.array([1.0, 0.0, 0.0])
comprueba(numeros(respuesta_de(arista, *prueba)) if hecho(arista, *prueba) else Ellipsis, [0.8, 0.0, 1.0])
listo_3 = listo_2 and hecho(arista, *prueba)

def cono(normal):
    """Las ocho aristas del cono de un toque."""
    uno = np.cross(normal, [1, 0, 0] if abs(normal[0]) < 0.8 else [0, 1, 0])
    uno = uno / np.linalg.norm(uno)
    dos = np.cross(normal, uno)
    return [arista(normal, np.cos(giro) * uno + np.sin(giro) * dos) for giro in 2 * np.pi * np.arange(8) / 8]

if listo_3:
    fig = plt.figure(figsize=(10, 4.2))
    for puesto, (cual, nombre) in enumerate([(orden[1], "agarre 1"), (orden[-1], "agarre 2")]):
        cuadro = fig.add_subplot(1, 2, puesto + 1, projection="3d")
        esquinas = np.array([[x, y, z] for x in (-25, 25) for y in (-25, 25) for z in (-25, 25)])
        for a in esquinas:
            for b in esquinas:
                if np.abs(a - b).sum() == 50:
                    cuadro.plot(*np.array([a, b]).T, color=AZUL, linewidth=1)
        for toque in agarres[cual].toques:
            sitio, color = toque.sitio * 1000, dict(palma=GRIS, índice=ROJO, corazón=VERDE, anular="#c030c0", pulgar="#d0a000")[toque.pieza]
            for lado in cono(toque.normal):
                cuadro.plot(*np.array([sitio, sitio + 14 * lado]).T, color=color, linewidth=1.5)
        cuadro.set_title(f"{nombre}: {len(agarres[cual].toques)} toques", fontsize=10)
        cuadro.view_init(20, -60)
        cuadro.set_axis_off()
    plt.show()''', [
    '''    return normal + ROCE * lado'''],
    "`normal + ROCE * lado`.",
    "Cada manojo de rayas es un toque, y apunta hacia **dentro** del cubo: los dedos empujan, no tiran. Gris, la palma; amarillo, el pulgar; rojo, verde y morado, los otros tres. Dale vueltas en la cabeza: ¿hacia dónde se podría escapar cada cubo sin que nadie lo empuje de vuelta?",
    titulo="La tienda de campaña"), md('''
**Buen sitio para parar.**
'''), md(r'''
## 5. ¿Se puede compensar?

Llega un empujón. Para que el cubo no se mueva, entre todos los toques tienen que hacer **justo lo contrario**. ¿Pueden? Hay que buscar una mezcla de aristas que cumpla:

- las fuerzas de los dedos, más el peso, más el empujón, suman **cero**; y los pares, también;
- cada arista cuenta de cero para arriba, porque un dedo **no puede tirar**;
- ningún toque hace más fuerza que la que está haciendo ahora.

Buscar la mejor mezcla que cumple una lista de condiciones se llama **programación lineal**. La resuelve `linprog`, y lo hace al momento. Tú le dices las condiciones.
'''), *turno('''
Entre todos los dedos tienen que sumar lo contrario de lo que hay: el `peso` más el `empujon`, cambiados de signo.
''', '''def lo_que_hace_falta(peso, empujon):
    return ...

prueba = np.array([0.0, 0.0, 0.6]), np.array([2.0, 0.0, 0.0])
comprueba(numeros(respuesta_de(lo_que_hace_falta, *prueba)) if hecho(lo_que_hace_falta, *prueba) else Ellipsis, [-2.0, 0.0, -0.6])
listo_4 = listo_3 and hecho(lo_que_hace_falta, *prueba)

def cuanto_compensa(toques, direccion, sin_tope=False):
    """El empujón más grande en esa dirección, en newtons, que se puede compensar con esos toques."""
    columnas = [(cual, lado) for cual, toque in enumerate(toques) for lado in cono(toque.normal)]
    if not columnas:
        return 0.0
    fuerza_y_par = np.array([np.concatenate([lado, np.cross(20 * toques[cual].sitio, lado)]) for cual, lado in columnas]).T
    reposo, uno_mas = lo_que_hace_falta(PESO, 0 * direccion), lo_que_hace_falta(PESO, direccion)
    condiciones = np.column_stack([fuerza_y_par, np.concatenate([reposo - uno_mas, np.zeros(3)])])       # la última incógnita: cuántos newtons de empujón
    de_quien = np.array([[float(cual == este) for cual, _ in columnas] + [0.0] for este in range(len(toques))])
    topes = [1000 if sin_tope else toque.aprieta for toque in toques]
    mejor = linprog([0.0] * len(columnas) + [-1.0], A_ub=de_quien, b_ub=topes, A_eq=condiciones, b_eq=np.concatenate([reposo, np.zeros(3)]), bounds=(0, None))
    return min(-mejor.fun, 40.0) if mejor.status == 0 else 0.0

if listo_4:
    compensan = np.array([[cuanto_compensa(agarre.toques, direccion) for direccion in ALREDEDOR] for agarre in agarres])
    cerrados = np.array([all(cuanto_compensa(agarre.toques, direccion, True) > 1 for direccion in ALREDEDOR) for agarre in agarres])
    print(f"Con toda la fuerza del mundo, pueden compensar un empujón desde cualquier lado {cerrados.sum()} de {len(agarres)}")
    print(f"   esos aguantan de verdad {con_coma(np.median(vale[cerrados]))} N, y los otros, {con_coma(np.median(vale[~cerrados]))}")''', [
    '''    return -(peso + empujon)'''],
    "`-(peso + empujon)`.",
    "Que se pueda compensar un empujón **desde cualquier lado** tiene nombre: **cierre de fuerza**. Casi la mitad de los agarres lo tienen, y aguantan bastante más que los otros. Pero fíjate: los otros **también** sostenían el cubo. Sostener es compensar un solo empujón, el del peso. Sujetar es compensarlos todos.",
    titulo="Lo contrario"), *turno('''
La nota de los libros: la media, de las 14 direcciones, de lo que puede compensar. `compensan` es una tabla de agarres × 14: `compensan.mean(axis=1)`.
''', '''def nota_de_los_libros(compensan):
    return ...

prueba = np.array([[1.0, 3.0], [4.0, 6.0]])
comprueba(numeros(respuesta_de(nota_de_los_libros, prueba)) if hecho(nota_de_los_libros, prueba) else Ellipsis, [2.0, 5.0])
listo = listo_4 and hecho(nota_de_los_libros, prueba)
if listo:
    libros = nota_de_los_libros(compensan)
    plt.figure(figsize=(6, 3.4))
    plt.plot(libros, vale, "o", color=AZUL, alpha=0.6)
    plt.xlabel("la nota de los libros (newtons)")
    plt.ylabel("lo que aguanta de verdad (newtons)")
    plt.show()
    for nombre, nota in [("una moneda", np.random.default_rng(0).random(len(vale))), ("cuántas piezas tocan", np.array([len({toque.pieza for toque in agarre.toques}) for agarre in agarres]) + 0.0),
                         ("el que más aprieta", apriete), ("la de los libros", libros)]:
        print(f"{nombre:<22} acierta {round(cuantas_acierta(nota, vale)):>3} de cada 100 parejas claras")''', [
    '''    return compensan.mean(axis=1)'''],
    "`compensan.mean(axis=1)`.",
    """La cuenta funciona: acierta más de 80 de cada 100. Con papel y lápiz se ha adivinado qué manos soltarán el cubo.

Y ahora, la verdad entera. La tontería del apartado 3, «el que más aprieta», acierta **lo mismo o un poco más**. Quien publicara solo la última línea de esta tabla no mentiría. Pero engañaría.""",
    titulo="La nota de los libros"), md('''
## 6. ¿Y para qué tanta cuenta?

Si apretar mucho predice igual de bien, ¿para qué los conos? Por dos razones.

**La primera la verás en C6.2.** Imagina dos dedos que aprietan **igual de fuerte** en dos sitios distintos. «El que más aprieta» dice: empate. «Cuántas piezas tocan» dice: empate. Y resulta que un sitio aguanta y en el otro la pieza sale disparada. Los conos aciertan siempre. En la colección de hoy los agarres aprietan muy distinto unos de otros, y eso tapa todo lo demás.

**La segunda:** para saber cuánto aprieta un agarre hay que haberlo **hecho**. Para poner conos basta con saber dónde tocarían los dedos. Se puede hacer con la imaginación, antes de mover la mano. Lo hemos medido: si a la cuenta no le dices cuánto aprieta cada uno, y pones a todos 10 newtons, sigue acertando unas 79 de cada 100.

> **Para recordar:** compara siempre con la tontería. Si gana ella, pregúntate en qué casos no puede ganar.
'''), md('''
## 7. Lo que ve la mano

¿Y con una **foto**? Un agarre que envuelve bien el cubo lo tapa. Pongamos la nota más vaga del mundo: cuánto azul **no** se ve.
'''), code('''if listo:
    mano, azul = Palmas(1), []
    for agarre in agarres:
        mano.fisica = agarre.fisica[None]
        rojo_, verde_, azul_ = mano.mirar(0).astype(int).transpose(2, 0, 1)
        azul.append(np.sum((azul_ > 100) & (rojo_ * 2 < azul_) & (verde_ * 2 < azul_)))
    azul = np.array(azul, float)
    print(f"«El que más tapa el cubo» acierta {round(cuantas_acierta(-azul, vale))} de cada 100 parejas claras")'''), md('''
No está mal, para una foto y una cuenta de píxeles. Una mano que envuelve el cubo lo tapa, y suele sujetarlo mejor. Pero no llega a la piel. En la foto no se ve lo que **aprieta** un dedo: uno que toca y uno que estruja son la misma foto.

Lo repetiremos toda la etapa. El ojo sabe **dónde**, y la piel sabe **cuánto**.
'''), md('''
## 8. La mente del robot

La nota no es un número suelto. Lleva dentro **por dónde** cree que se va a escapar. Mirémosla dirección a dirección, en un agarre, contra lo que pasó en la mesa de tortura.
'''), code('''if listo:
    cual = orden[len(orden) // 2]
    fig, cuadro = plt.subplots(figsize=(9, 3))
    nombres = {(1, 0, 0): "adelante", (-1, 0, 0): "atrás", (0, 1, 0): "meñique", (0, -1, 0): "pulgar", (0, 0, 1): "fuera", (0, 0, -1): "palma"}
    hacia = [nombres.get(tuple(np.round(direccion).astype(int)), "esquina") if np.abs(direccion).max() == 1 else "esquina" for direccion in ALREDEDOR]
    puestos = np.argsort(aguantes[cual])
    cuadro.bar(np.arange(14) - 0.2, aguantes[cual][puestos], 0.4, color=AZUL, label="de verdad")
    cuadro.bar(np.arange(14) + 0.2, np.minimum(compensan[cual][puestos], 15), 0.4, color=GRIS, label="según los libros")
    cuadro.set_xticks(range(14), [hacia[puesto] for puesto in puestos], rotation=45, ha="right", fontsize=8)
    cuadro.set_ylabel("newtons")
    cuadro.legend()
    plt.show()
    juntas = np.array([np.corrcoef(a, b)[0, 1] for a, b in zip(aguantes, compensan) if a.std() > 0 and b.std() > 0])
    print("¿Acierta la dirección por la que se escapa? Correlación media:", con_coma(juntas.mean(), 2))'''), md('''
Dos cosas saltan a la vista.

**Se queda cortísima.** En la mayoría de los lados dice «cero o casi», y el agarre aguanta 5 o 10 newtons. ¿Por qué? Porque la cuenta imagina una mano de **piedra**: cada dedo hace la fuerza que hacía, y ni una más. La mano de verdad tiene muelle. Si empujas el cubo contra un dedo, el motor nota que lo apartan y empuja más. Y si el cubo se mueve un poco, se apoya en otro sitio.

**No acierta por dónde se escapa.** Una correlación de 0,2 es casi nada. La nota sabe cuál es mejor entre dos agarres muy distintos, y no sabe por qué lado fallará uno en concreto. Hay que saber lo que una nota sabe **y lo que no**.
'''), md('''
## 9. Dónde está el aprendizaje

Hoy la mano no ha aprendido nada. Has aprendido tú a **juzgar** sin probar. Es muy útil para ella: en la etapa 7 imaginará cientos de agarres para un objeto que ve por primera vez, y no podrá probarlos todos. Necesita una nota.

**Con una persona.** Cuando coges una taza ajena no la pruebas en catorce direcciones. La miras, y ya sabes por dónde. Esa intuición sale de miles de tazas. Una nota calculada es una manera de empezar sin tener todavía ninguna experiencia.

**Dónde falla la comparación.** Tú, además, corriges. Si notas que se te va, aprietas. Los agarres de hoy no corrigen nada.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Empujar hasta que se cae | En 6.3, para entrenar |
| La nota de un agarre | En 7.3 y 7.5, para elegir por dónde coger |
| Comparar con lo más tonto | Siempre |
'''), md('''
## 10. Hito 6.2

**La nota predice cuáles se caen.** Dos colecciones nuevas, con agarres que no has visto. Tu nota tiene que acertar **75 de cada 100** parejas claras en cada una. Y si le pides los cinco mejores, tienen que aguantar por lo menos **vez y media** lo que los demás.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 5")
    fallos = 1
else:
    sobra = max(np.abs(lo_que_hace_falta(PESO, 3 * direccion) + PESO + 3 * direccion).max() for direccion in ALREDEDOR)
    print(f"Lo que hacen los dedos, más el peso, más el empujón, suma {con_coma(sobra)} (tiene que ser 0)", "" if sobra < 0.001 else "  ← mal")
    fallos = fallos + (sobra >= 0.001)
    for semilla in [2, 621]:
        nuevos = coleccion(semilla)
        su_nota = nota_de_los_libros(np.array([[cuanto_compensa(agarre.toques, direccion) for direccion in ALREDEDOR] for agarre in nuevos]))
        valen = torturar(nuevos).min(axis=1)                                 # la tortura, sin tu función, para que nadie haga trampas
        bien = cuantas_acierta(su_nota, valen)
        elegidos = np.argsort(-su_nota)[:5]
        ventaja = valen[elegidos].mean() / np.delete(valen, elegidos).mean()
        print(f"Colección {semilla}: acierta {round(bien)} de cada 100 (hacen falta 75); los cinco elegidos aguantan {con_coma(ventaja)} veces lo que los demás (hace falta 1,5)",
              "" if bien >= 75 and ventaja >= 1.5 else "  ← mal")
        fallos = fallos + (bien < 75) + (ventaja < 1.5)

if fallos == 0:
    print("HITO 6.2 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `linprog(..., A_ub, b_ub, A_eq, b_eq)` | Busca los números que cumplen unas sumas exactas (`eq`) y otras con tope (`ub`), y hacen mayor lo que le pidas |
| `np.cross(sitio, fuerza)` | El par en el espacio: tres números (C6.1) |
| `np.delete(valen, elegidos)` | Todos menos esos |
| `{toque.pieza for toque in ...}` | Un conjunto: cada pieza, una vez |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `coleccion(semilla)` | Prueba 256 posturas, y devuelve las que sostienen el cubo boca abajo (40 como mucho) |
| `torturar(agarres)` | Empuja cada cubo en 14 direcciones, de 0 a 15 newtons en un segundo |
| `toques_de(fisica, ordenes)` | Cada sitio donde la mano toca el cubo: `sitio`, `normal`, `aprieta` y `pieza` |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Todas las notas salen cero | El signo de `lo_que_hace_falta`: es lo **contrario** de lo que empuja |
| Acierta menos de 50 | Tu comparación está al revés |
| Tarda mucho | Son 560 problemas de programación lineal por colección. Unos segundos |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Cono de roce | Todas las fuerzas que un toque puede hacer sin resbalar |
| Cierre de fuerza | Cuando los toques pueden compensar un empujón desde cualquier lado. *Force closure* |
| Programación lineal | Buscar la mejor mezcla que cumple una lista de condiciones |
| Calidad de un agarre | Una nota calculada sin probarlo |

**Sigue en C6.2**, el cuaderno de ciencia: con dos dedos hay una regla que se comprueba con una regla. De las de dibujar.
''')]
