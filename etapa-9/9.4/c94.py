"""El cuaderno C9.4: por qué una red olvida lo anterior, con redes de uno y de dos números; el parecido entre lecciones, el repaso y cuántas caben. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def rectas_y_camino(cuadro, lecciones, camino, titulo):
    """El mapa de los dos mandos: una recta por lección (donde la contesta bien) y por dónde ha ido la red."""
    cruza, camino = np.linspace(-1, 5, 50), np.array(camino)
    for (entra, quiere), color, nombre in zip(lecciones, [AZUL, VERDE], ["aquí contesta bien el cajón", "aquí contesta bien la tapa"]):
        if abs(entra[1]) > 1e-9:
            cuadro.plot(cruza, (quiere - entra[0] * cruza) / entra[1], color=color, linewidth=2, label=nombre)
        else:
            cuadro.axvline(quiere / entra[0], color=color, linewidth=2, label=nombre)
    cuadro.plot(*camino.T, ".-", color=ROJO, linewidth=1.2, markersize=5, label="la red, aprendiendo")
    cuadro.plot(*camino[0], "o", color=GRIS, markersize=9)
    cuadro.plot(*camino[-1], "*", color=ROJO, markersize=16)
    cuadro.set_xlim(-0.5, 4.3)
    cuadro.set_ylim(-1.5, 3)
    cuadro.set_aspect("equal")
    cuadro.set_xlabel("mando 1")
    cuadro.set_ylabel("mando 2")
    cuadro.set_title(titulo, fontsize=10)

print("Taller listo.")
'''

C = [md(r'''
# C9.4 · Por qué se olvida

**Etapa 9, usa mecanismos. Cuaderno de ciencia.** Acompaña a P9.4.

## Qué vas a entender hoy

En P9.4, una red que abría 100 cajones de cada 100 pasó a no abrir ninguno, solo por aprender a girar tapas. Tenía unos 5400 números por dentro, y ahí no hay quien mire. Hoy hacemos redes con **uno** y con **dos** números, que caben en un papel, y les pasa exactamente lo mismo. Vas a entender:

1. Por qué aprender lo nuevo estropea lo viejo.
2. Cuánto lo estropea: depende de lo que se **parezcan**, y se calcula con una cuenta.
3. Por qué repasar lo arregla.
4. Por qué no conviene separarlo todo.
5. Y cuántas lecciones caben en una red.

Hay cinco «✏ Tu turno». Calcula hora y cuarto; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Cómo aprende una red?", "Mira cuánto falla, y mueve cada número un poco hacia donde falla menos (C3.3)."),
    ("¿Cómo se hace el producto escalar de dos flechas?", "Se multiplican sus números por parejas y se suma. Dice cuánto se parecen (C3.6)."),
    ("¿Qué le pasó a la red al aprender la manilla sin repasar?", "En dos vueltas dejó de saber abrir cajones (P9.4)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + EXTRA, True), md('''
## 2. Una red de un solo número

La red más pequeña del mundo: contesta `mando * entra`. Tiene un solo mando que mover.

Le damos una lección, a la que llamaremos «cajón»: cuando entra un 1, tiene que contestar 3. Y luego otra, «tapa»: cuando entra un 2, tiene que contestar 2.
'''), *turno('''
Un paso de aprendizaje, como en C3.3. El fallo es `mando * entra - quiere`. El mando se mueve al revés del fallo: `mando - 0.1 * fallo * entra`.
''', '''def un_paso(mando, entra, quiere):
    fallo = ...
    return ...

comprueba(limpio(respuesta_de(un_paso, 0.0, 1.0, 3.0)) if hecho(un_paso, 0.0, 1.0, 3.0) else Ellipsis, 0.3)
listo_1 = hecho(un_paso, 0.0, 1.0, 3.0)
if listo_1:
    mando, historia = 0.0, []
    for paso in range(80):
        mando = un_paso(mando, *((1.0, 3.0) if paso < 40 else (2.0, 2.0)))
        historia.append((mando, abs(mando * 1 - 3), abs(mando * 2 - 2)))
    historia = np.array(historia)
    plt.figure(figsize=(8, 3))
    plt.plot(historia[:, 1], color=AZUL, linewidth=3, label="fallo en el cajón")
    plt.plot(historia[:, 2], color=VERDE, linewidth=3, label="fallo en la tapa")
    plt.axvline(39.5, color=GRIS, linestyle="--")
    plt.text(12, 4.25, "practica el cajón", fontsize=9)
    plt.text(52, 4.25, "practica la tapa", fontsize=9)
    plt.ylim(0, 4.7)
    plt.xlabel("paso")
    plt.legend(fontsize=8, loc="center right")
    plt.show()
    print(f"Tras el cajón: el mando vale {con_coma(historia[39, 0], 2)}, y falla {con_coma(historia[39, 1], 2)} en el cajón")
    print(f"Tras la tapa:  el mando vale {con_coma(historia[79, 0], 2)}, y falla {con_coma(historia[79, 1], 2)} en el cajón")''', [
    '''    fallo = mando * entra - quiere''',
    '''    return mando - 0.1 * fallo * entra'''],
    "Dos líneas: `fallo = mando * entra - quiere` y `return mando - 0.1 * fallo * entra`.",
    """La raya azul baja mientras practica el cajón: aprende. Y en cuanto empieza con la tapa, vuelve a subir, muy deprisa, y ahí se queda.

Es P9.4 entero en una red de un número. Para el cajón, el mando tiene que valer 3. Para la tapa, 1. **No puede valer 3 y 1 a la vez.** Aquí no hay repaso que lo arregle: las dos lecciones no caben. Hace falta una red más grande.""",
    titulo="Un paso de aprendizaje"), md('''
## 3. Dos números: ahora sí cabe

Con dos mandos, la red contesta `mando_1 * entra_1 + mando_2 * entra_2`: el producto escalar. Y ya hay sitio para las dos lecciones.

Esto se puede dibujar. Cada punto del mapa es una red distinta: a la derecha, las que tienen mucho mando 1; arriba, las que tienen mucho mando 2. Las redes que contestan bien el cajón están todas en una **recta**. Las que contestan bien la tapa, en otra. Donde se cruzan está la red que sabe las dos cosas.

¿Llegará hasta ahí?
'''), code('''CAJON_, TAPA_ = (np.array([1.0, 0.4]), 3.0), (np.array([0.5, 1.0]), 0.5)      # lo que entra (dos números) y lo que tiene que contestar

def fallo_en(mandos, leccion):
    entra, quiere = leccion
    return mandos @ entra - quiere

def estudiar(mandos, lecciones, pasos, prisa=0.25):
    """Da pasos con esas lecciones, por turnos. Devuelve el camino de los dos mandos."""
    camino = [np.array(mandos, float)]
    for paso in range(pasos):
        leccion = lecciones[paso % len(lecciones)]
        camino.append(camino[-1] - prisa * fallo_en(camino[-1], leccion) * leccion[0])
    return camino

if listo_1:
    primero = estudiar([0, 0], [CAJON_], 40)
    despues = estudiar(primero[-1], [TAPA_], 40)
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 4))
    rectas_y_camino(cuadros[0], [CAJON_, TAPA_], primero, "primero, solo el cajón")
    rectas_y_camino(cuadros[1], [CAJON_, TAPA_], despues, "después, solo la tapa")
    cuadros[0].legend(fontsize=7, loc="lower left")
    plt.tight_layout()
    plt.show()
    print(f"Tras el cajón, falla {con_coma(abs(fallo_en(primero[-1], CAJON_)), 2)} en el cajón y {con_coma(abs(fallo_en(primero[-1], TAPA_)), 2)} en la tapa")
    print(f"Tras la tapa,  falla {con_coma(abs(fallo_en(despues[-1], CAJON_)), 2)} en el cajón y {con_coma(abs(fallo_en(despues[-1], TAPA_)), 2)} en la tapa")'''), md('''
A la izquierda, sale del punto gris y va derecha a la recta azul: ya sabe el cajón. A la derecha, desde ahí, practica la tapa y va derecha a la recta verde. Ya sabe la tapa. Y se ha **salido de la azul**: en el cajón falla 1,32.

La red que sabe las dos cosas existe. Es el cruce, abajo a la derecha. Pero ella no lo busca. Solo busca la recta verde **por el camino más corto**, porque es lo único que le estamos pidiendo. Se olvida sin que nadie le haya dicho que olvide, y sin enterarse.
'''), md('''
### ¿Cuánto estropea?

Se puede saber **antes** de aprender. Al practicar la tapa, los mandos se mueven en la dirección de lo que entra con la tapa. ¿Y eso cuánto cambia la respuesta del cajón? Lo que se parezcan las dos entradas. Y eso lo dice el producto escalar.
'''), *turno('''
El parecido entre dos entradas: su producto escalar, dividido entre lo que miden las dos. `(una @ otra) / (np.linalg.norm(una) * np.linalg.norm(otra))`. Sale 1 si apuntan al mismo sitio, y 0 si no tienen nada que ver.
''', '''def parecido(una, otra):
    return ...

prueba = np.array([3.0, 0.0]), np.array([1.0, 1.0])
comprueba(limpio(respuesta_de(parecido, *prueba), 2) if hecho(parecido, *prueba) else Ellipsis, 0.71)
listo_2 = listo_1 and hecho(parecido, *prueba)
if listo_2:
    print("Aprende el cajón, y luego la tapa. ¿Cuánto falla después en el cajón?")
    print("ángulo entre las dos      parecido      fallo en el cajón")
    for angulo in [90, 75, 60, 45, 30, 15]:
        cajon = np.array([1.0, 0.0]), 3.0
        tapa = np.array([np.cos(np.radians(angulo)), np.sin(np.radians(angulo))]), -1.0
        queda = estudiar(estudiar([0, 0], [cajon], 60)[-1], [tapa], 60)[-1]
        print(f"{angulo:>12} grados {con_coma(parecido(cajon[0], tapa[0]), 2):>17} {con_coma(abs(fallo_en(queda, cajon)), 2):>16}")''', [
    '''    return (una @ otra) / (np.linalg.norm(una) * np.linalg.norm(otra))'''],
    "`(una @ otra) / (np.linalg.norm(una) * np.linalg.norm(otra))`.",
    """Si las dos entradas no tienen nada que ver (90 grados), aprender la tapa no toca el cajón: falla 0,00. Cuanto más se parecen, más se pisan. Con 15 grados casi lo pierde del todo: tendría que contestar 3, y falla 3,76.

Parece raro, ¿no? Lo **parecido** es lo que más se estropea. Pero fíjate en que aquí piden respuestas contrarias: 3 y −1. Si lo parecido se contesta parecido, pasa al revés, y aprender lo uno ayuda en lo otro. Lo verás en el apartado 5.

Y esta cuenta se hace antes de empezar. En un robot de verdad, sirve para saber qué habrá que repasar.""",
    titulo="El parecido"), md('''
## 4. Repasar es ir en zigzag

El remedio de P9.4 era mezclar. Aquí, lo mismo: una vez el cajón, una vez la tapa, y vuelta a empezar.
'''), *turno('''
En los pasos pares (0, 2, 4…) toca lo nuevo, y en los impares, repasar lo viejo. Un número es par si al dividirlo entre 2 no sobra nada: `paso % 2 == 0`.
En una línea: `nuevo if paso % 2 == 0 else viejo`.
''', '''def a_quien_le_toca(paso, nuevo, viejo):
    return ...

comprueba([respuesta_de(a_quien_le_toca, paso, "tapa", "cajón") for paso in range(3)] if respuesta_de(a_quien_le_toca, 0, "tapa", "cajón") is not ... else Ellipsis, ["tapa", "cajón", "tapa"])
listo_3 = listo_2 and respuesta_de(a_quien_le_toca, 0, "tapa", "cajón") is not ...
if listo_3:
    con_repaso = [estudiar([0, 0], [CAJON_], 40)[-1]]
    for paso in range(200):
        con_repaso.append(estudiar(con_repaso[-1], [a_quien_le_toca(paso, TAPA_, CAJON_)], 1, prisa=0.8)[-1])
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 4))
    rectas_y_camino(cuadros[0], [CAJON_, TAPA_], despues, "la tapa, sin repasar")
    rectas_y_camino(cuadros[1], [CAJON_, TAPA_], con_repaso, "la tapa, repasando el cajón")
    plt.tight_layout()
    plt.show()
    for pasos in [2, 10, 20, 40]:
        print(f"Con {pasos:>2} pasos: falla {con_coma(abs(fallo_en(con_repaso[pasos], CAJON_)), 3)} en el cajón y {con_coma(abs(fallo_en(con_repaso[pasos], TAPA_)), 3)} en la tapa")''', [
    '''    return nuevo if paso % 2 == 0 else viejo'''],
    "`nuevo if paso % 2 == 0 else viejo`.",
    """A la derecha está el dibujo que lo explica todo. Un paso hacia la verde, un paso hacia la azul, otro hacia la verde… Cada vez se aleja un poco menos, y el zigzag la va llevando **hasta el cruce**. A los 20 pasos ya falla menos de una centésima en las dos.

Nadie le ha dicho dónde está el cruce. Le basta con que no la dejen olvidarse de ninguna de las dos rectas.

Si las rectas fueran casi paralelas, el zigzag sería mucho más largo. Por eso cuesta tanto aprender a la vez dos cosas que se parecen y se contestan distinto.""",
    titulo="Una y una"), md('''
**Buen sitio para parar.**

## 5. ¿Y si cada cosa tuviera sus propios números?

Entonces no se pisarían. Es lo que hacían las cuatro redes separadas. ¿Por qué no hacerlo siempre así?

Pues por la puerta. En P9.4, la red que solo había visto cajones ya sabía abrir puertas. Vamos a verlo en pequeño: aprende el **cajón**, y le preguntamos por la **puerta**, que se le parece mucho y se contesta casi igual.
'''), *turno('''
Si los mandos son compartidos, lo que entra es la lección tal cual. Si cada cosa tiene los suyos, hay que ponerla en su casilla: ceros en las demás. Con dos cosas y dos números cada una, la lista tiene 4 sitios.
La cosa 0 va en los sitios 0 y 1; la cosa 1, en los sitios 2 y 3: `lista[2 * cosa:2 * cosa + 2] = entra`.
''', '''def en_su_casilla(cosa, entra):
    lista = np.zeros(4)
    ...
    return lista

prueba = respuesta_de(en_su_casilla, 1, np.array([5.0, 7.0]))
comprueba(numeros(prueba) if prueba is not ... and np.any(prueba) else Ellipsis, [0.0, 0.0, 5.0, 7.0])
listo_4 = listo_3 and prueba is not ... and bool(np.any(prueba))
if listo_4:
    PUERTA_ = np.array([0.9, 0.5]), 2.8                          # se parece al cajón, y se contesta casi igual
    print("                            aprende el cajón, y falla en la puerta      luego aprende la tapa, y falla en el cajón")
    juntos = estudiar([0, 0], [CAJON_], 60)[-1]
    luego = estudiar(juntos, [TAPA_], 60)[-1]
    print(f"los mismos números para todo {con_coma(abs(fallo_en(juntos, PUERTA_)), 2):>20} {con_coma(abs(fallo_en(luego, CAJON_)), 2):>46}")
    aparte = [(en_su_casilla(cosa, leccion[0]), leccion[1]) for cosa, leccion in [(0, CAJON_), (1, PUERTA_), (1, TAPA_)]]
    solo = estudiar(np.zeros(4), [aparte[0]], 60)[-1]
    luego = estudiar(solo, [aparte[2]], 60)[-1]
    print(f"cada cosa, los suyos {con_coma(abs(fallo_en(solo, aparte[1])), 2):>28} {con_coma(abs(fallo_en(luego, aparte[0])), 2):>46}")''', [
    '''    lista[2 * cosa:2 * cosa + 2] = entra'''],
    "`lista[2 * cosa:2 * cosa + 2] = entra`.",
    """Mira la fila de abajo. Con casillas aparte no olvida nada: 0,00. Pero en la puerta falla 2,80, que es **todo**: no tiene ni idea. Saber de cajones no le ha servido.

Y la de arriba, al revés. Olvida, pero en la puerta falla solo 0,04, sin haber visto ninguna.

Aprovechar y olvidar son **la misma cosa**: que los números se compartan. Quien te venda un robot que aprovecha todo lo que sabe y nunca olvida tiene que explicarte cómo. El repaso es la manera más sencilla de quedarse con lo bueno de las dos.""",
    titulo="Cada uno en su casilla"), md('''
## 6. ¿Cuántas lecciones caben?

Con un número no cabían dos lecciones. Con dos, sí. ¿Y con veinte?

Le damos a una red de 20 números cada vez más lecciones, todas al azar y sin nada que ver, y que las repase hasta hartarse. Medimos cuánto falla en ellas al final.
'''), *turno('''
Cada lección es una condición, y cada mando, algo que se puede mover para cumplirla. Si hay más condiciones que mandos, no hay manera de cumplirlas todas. ¿Caben? `lecciones <= mandos`.
''', '''def caben(lecciones, mandos):
    return ...

comprueba([bool(respuesta_de(caben, 1, 1)), bool(respuesta_de(caben, 2, 1)), bool(respuesta_de(caben, 2, 2))] if respuesta_de(caben, 1, 1) is not ... else Ellipsis, [True, False, True])
listo = listo_4 and respuesta_de(caben, 1, 1) is not ...
if listo:
    cuantas, fallos = [2, 5, 10, 15, 18, 20, 22, 25, 30, 40, 60], []
    for lecciones in cuantas:
        de_cada_intento = []
        for semilla in range(20):
            azar = np.random.default_rng(semilla)
            entra, quiere = azar.normal(size=(lecciones, 20)), azar.normal(size=lecciones)
            mandos = np.linalg.lstsq(entra, quiere, rcond=None)[0]                      # la mejor red posible: adonde llegaría repasando sin parar (P3.3)
            de_cada_intento.append(np.abs(entra @ mandos - quiere).mean())
        fallos.append(np.mean(de_cada_intento))
    plt.figure(figsize=(8, 3))
    plt.bar(range(len(cuantas)), fallos, color=[VERDE if caben(lecciones, 20) else ROJO for lecciones in cuantas])
    plt.plot(range(len(cuantas)), np.array(fallos) + 0.01, "o", color=GRIS)
    plt.xticks(range(len(cuantas)), cuantas)
    plt.xlabel("lecciones que tiene que saber una red de 20 números")
    plt.ylabel("lo que falla, de media")
    plt.show()
    print("Lecciones y fallo:", *[f"{lecciones}: {con_coma(fallo, 2)}" for lecciones, fallo in zip(cuantas, fallos)], sep="   ")''', [
    '''    return lecciones <= mandos'''],
    "`lecciones <= mandos`.",
    """Hasta 20 lecciones, las sabe todas sin un solo fallo. Con 22 ya no puede, y a partir de ahí falla cada vez más. No es que estudie poco: es que **no caben**. Y el repaso no lo arregla: reparte el fallo entre todas.

En una red de verdad la cuenta no es tan limpia. Las lecciones de un mismo mecanismo se parecen mucho y ocupan poco sitio: por eso 5400 números bastaron para más de un millón. Pero la idea queda. Si una red repasa y aun así no aprende algo nuevo sin perder lo viejo, puede que haga falta una más grande.""",
    titulo="Condiciones y mandos"), md('''
## 7. En la fábrica

Un robot lleva meses poniendo tapas, y el cliente quiere que ponga también tapones. Lo fácil es enseñarle los tapones y volver a encenderlo. Ya sabes lo que puede pasar con las tapas. Hay tres salidas, y cada una se paga:

| Qué se hace | Qué se gana | Qué se paga |
|---|---|---|
| Repasar | No olvida, y aprovecha lo que sabe | Hay que haber **guardado** lecciones de las tapas |
| Una red aparte para lo nuevo | Lo viejo no se toca | Empieza de cero, y hay que saber cuál usar en cada momento |
| Congelar parte de los números | Lo viejo casi no cambia | Queda menos sitio para lo nuevo |

Dos costumbres baratas que salen de aquí. Una: **guarda siempre lecciones** de lo que ya sabe hacer, aunque hoy no las necesites. Otra: después de enseñarle algo, **vuelve a examinarlo de lo de antes**. En P9.4, si solo hubiéramos mirado la tapa, habríamos dicho que todo iba perfecto.

Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `lecciones[paso % len(lecciones)]` | Va cogiendo las lecciones por turnos, y al acabar vuelve a la primera |
| `una @ otra` | El producto escalar |
| `np.linalg.lstsq(entra, quiere)` | La red que menos falla, calculada de una vez en lugar de paso a paso |

## 8. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El fallo crece sin parar | En `un_paso`, el mando se mueve al revés del fallo: con un **menos** |
| `parecido` da más de 1 | Falta dividir entre lo que miden las dos flechas |
| La lista sale toda a ceros | En `en_su_casilla`, los dos puntos: `lista[2 * cosa:2 * cosa + 2]` |

## 9. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Olvido catastrófico | Al aprender lo nuevo, los mismos números se mueven y se pierde lo viejo |
| Interferencia | Que una lección estropee otra. La mide el parecido de lo que entra |
| Capacidad | Cuántas lecciones distintas caben en una red |

**Sigue en P9.5**: un mecanismo que la mano no ha visto nunca. ¿Cuánto le sirve lo que ya sabe?
''')]
