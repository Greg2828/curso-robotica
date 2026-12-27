"""El cuaderno P5.4: la mesa de casillas. Cuánto vale cada situación. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import CASILLAS, CRISTAL, MANOS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
META = 13                                                    # la última fila, segunda columna por la izquierda de la mano

def fila_y_columna(casilla):
    return f"fila {casilla // 4 + 1}, columna {casilla % 4 + 1}"

def mapa_de_calor(cuadro, valores, titulo):
    """Un cuadro de 4 x 4, puesto como se ve en la foto: delante, arriba; el meñique, a la izquierda."""
    tabla = np.array(valores, float).reshape(4, 4)[::-1, ::-1]
    cuadro.imshow(np.nan_to_num(tabla), cmap="Greens", vmin=0, vmax=1.1)
    for i in range(4):
        for j in range(4):
            if tabla[i, j] > 0:
                cuadro.text(j, i, con_coma(tabla[i, j], 2), ha="center", va="center", fontsize=8, color="white" if tabla[i, j] > 0.7 else "black")
    cuadro.set_title(titulo, fontsize=9)
    cuadro.set_xticks([])
    cuadro.set_yticks([])

print("Taller listo. La mesa tiene 16 casillas.")
'''

P = [md(r'''
# P5.4 · La mesa de casillas

**Etapa 5, mueve cosas. Cuaderno de práctica.** Va después de C5.3.

## Qué vas a hacer hoy

En P5.3 viste al dedo empujar el cubo más allá de la meta y quedarse ahí, atascado, sin remedio. Nadie le había dicho que esa situación era **mala**: el premio de ese paso no había sido tan terrible.

Hoy la mano aprenderá justo eso. A cada situación le pondrá un número, su **valor**: lo bien que se puede acabar desde ahí. Con esos números delante, decidir es facilísimo: ve siempre hacia donde el número sea mayor.

1. Cuadriculamos la mesa, para que haya un número contado de situaciones.
2. La mano las prueba **todas**, y apunta qué pasa.
3. Los valores salen solos, como una ola que avanza desde la meta.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es un estado que basta?", "El que, sabiéndolo, hace que el pasado no añada nada (C5.3)."),
    ("¿Qué es el retorno?", "La suma de las recompensas de todo un intento (C5.3)."),
    ("¿Qué hace `tabla.max(axis=1)`?", "El mayor de cada fila."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + CRISTAL + MANOS + CASILLAS + EXTRA, True), md('''
## 2. Dieciséis casillas

La misma mesa, el mismo dedo y el mismo cubo. Solo cambia que ahora el dedo se mueve **de casilla en casilla**, con cuatro órdenes posibles: ↑ ↓ ← →. Si en la casilla a la que va está el cubo, lo empuja a la siguiente.
'''), code('''colocar_en(NUMERO[2, 9], META)
fotos = [foto()[45:240, 130:390]]
for flecha in [3, 0, 0]:                                     # hacia el pulgar, delante, delante
    situacion = mover_casilla(flecha, None, fotos)
    dedo, cubo = SITUACIONES[situacion]
    print(f"{DIBUJO[flecha]}  dedo en {fila_y_columna(dedo)} | cubo en {fila_y_columna(cubo)}")
mediapy.show_video(fotos, fps=8, width=420)
plt.figure(figsize=(6, 4.5))
plt.imshow(fotos[0])
cuadricula()
plt.axis("off")
plt.show()'''), md('''
Las casillas van numeradas del 0 al 15: primero las cuatro de la fila más cercana, luego las de la siguiente, y así.
'''), *turno('''
Convierte fila y columna (las dos del 0 al 3) en número de casilla. Cada fila completa que dejas atrás son cuatro casillas.
''', '''def numero_de(fila, columna):
    return ...

comprueba([respuesta_de(numero_de, 0, 2), respuesta_de(numero_de, 1, 0), respuesta_de(numero_de, 3, 1)] if hecho(numero_de, 0, 0) else Ellipsis, [2, 4, 13])
listo_1 = hecho(numero_de, 0, 0)''', [
    '''    return fila * 4 + columna'''],
    "`fila * 4 + columna`.",
    "Una **situación** es dónde está el dedo y dónde está el cubo. 16 sitios para uno y 15 para el otro: **240 situaciones**. Son pocas. Caben en una lista, y ese es el truco de hoy.",
    titulo="Contar casillas"), md('''
## 3. Probarlo todo

240 situaciones por 4 flechas: 960 preguntas del tipo «si estoy así y hago esto, ¿cómo quedo?». La mano las contesta como sabe: **haciéndolo**. Es el balbuceo de P2.5, pero con cosas.
'''), code('''empieza = time.time()
SALTOS = np.stack([probar_en_todas(flecha) for flecha in range(4)], axis=1)
print(f"960 pruebas en {con_coma(time.time() - empieza)} segundos. La tabla tiene {SALTOS.shape[0]} filas y {SALTOS.shape[1]} columnas")
situacion = NUMERO[5, 9]
print(f"\\nEjemplo. Dedo en {fila_y_columna(5)}; cubo en {fila_y_columna(9)}:")
for flecha in range(4):
    dedo, cubo = SITUACIONES[SALTOS[situacion, flecha]]
    print(f"   {DIBUJO[flecha]}  →  dedo en {fila_y_columna(dedo)}; cubo en {fila_y_columna(cubo)}")'''), md('''
Esta es la **tabla de saltos** de C5.3, y no la ha escrito nadie: está medida. En 20 de las 960 pruebas, el dedo resbaló de lado o el cubo estaba ya contra el borde, y acabaron los dos en la misma casilla. La mano las apunta como «no sirve», como si no se hubiera movido. Si las reglas las hubiera escrito alguien en un papel, esos resbalones no saldrían.
'''), md(r'''
## 4. Cuánto vale estar aquí

Con el cubo en la meta, el valor es **1**. Es lo mejor que hay.

¿Y a un paso de conseguirlo? Un poco menos: 0,9. ¿Y a dos pasos? $0{,}9 \cdot 0{,}9 = 0{,}81$. Cada paso de distancia multiplica por 0,9. Es como decir que un premio **pierde valor cuanto más hay que esperar**. A ese 0,9 se lo llama **descuento**.

Pero la mano no sabe a cuántos pasos está. Lo que sí sabe es adónde lleva cada flecha. Y con eso basta, porque hay una regla preciosa:

> **Lo que vale una situación es 0,9 por lo que vale la mejor a la que puedes ir desde ella.**

Al empezar, nadie vale nada. Se aplica la regla a todas a la vez. Y otra vez. Y otra. A cada pasada la llamaremos **barrido**.
'''), *turno('''
`mejor` tiene, para cada situación, el valor de la mejor vecina. `llegado` dice en cuáles está ya el cubo en la meta.

Devuelve el valor nuevo de todas: donde ha llegado, 1; donde no, 0,9 por la mejor. Usa `np.where(condición, si_sí, si_no)`.
''', '''PACIENCIA = 0.9

def regla_del_valor(mejor, llegado):
    return ...

comprueba(limpio(respuesta_de(regla_del_valor, np.array([0.5, 1.0, 0.0]), np.array([True, False, False]))), [1.0, 0.9, 0.0])
listo_2 = listo_1 and hecho(regla_del_valor, np.ones(2), np.array([True, False]))

def barrer(valor, meta=META):
    """Un barrido: mira, para cada situación, el valor de las cuatro a las que puede ir, y aplica la regla."""
    return regla_del_valor(valor[SALTOS].max(axis=1), SITUACIONES[:, 1] == meta)

if listo_2:
    valor = np.zeros(240)
    fig, cuadros = plt.subplots(1, 6, figsize=(12, 2.4))
    for barrido in range(1, 12):
        valor = barrer(valor)
        if barrido % 2 == 1:
            por_cubo = [max(valor[NUMERO[dedo, cubo]] for dedo in range(16) if dedo != cubo) for cubo in range(16)]
            mapa_de_calor(cuadros[barrido // 2], por_cubo, f"barrido {barrido}: {(valor > 0).sum()} con valor")
    plt.show()''', [
    '''    return np.where(llegado, 1, PACIENCIA * mejor)'''],
    "`np.where(llegado, 1, PACIENCIA * mejor)`.",
    "Cada cuadro es la mesa vista desde el ojo. El número es lo que vale tener el cubo **ahí**, con el dedo bien puesto. Mira cómo avanza: al principio solo sabe algo la casilla de la meta. Luego se enteran las vecinas. Luego, las vecinas de las vecinas. **La noticia viaja hacia atrás.**",
    titulo="La ola"), md('''
Esa regla tiene nombre y apellido: es la **ecuación de Bellman**, y casi todo el aprendizaje por refuerzo moderno cuelga de ella. No dice cuánto vale algo mirando muy lejos. Lo dice mirando **un solo paso** y fiándose de lo que ya saben las vecinas.

¿Y las casillas en blanco, que valen cero por muchos barridos que des?
'''), code('''if listo_2:
    while np.abs(barrer(valor) - valor).max() > 0:            # hasta que ya no cambie nada
        valor = barrer(valor)
    perdidas = SITUACIONES[valor == 0]
    print("Situaciones sin arreglo:", len(perdidas), "de 240")
    for cubo in [0, 7, 12]:
        print(f"   con el cubo en {fila_y_columna(cubo)}, valen cero {(perdidas[:, 1] == cubo).sum()} de las 15 posiciones del dedo")'''), md('''
Más de la mitad de las situaciones **no tienen arreglo**. Si el cubo está pegado al borde de la palma, para empujarlo hacia delante el dedo tendría que ponerse **fuera** de la mesa. Igual en las esquinas. Quien haya jugado al Sokoban lo conoce bien.

La mano no sabe explicarlo así. Pero lo sabe: ahí el valor es 0.

> **Para recordar:** la recompensa dice lo que ganas **ahora**. El valor dice lo que puedes llegar a ganar **desde aquí**. Para decidir, manda el valor.

**Buen sitio para parar.**
'''), md('''
## 5. Decidir es mirar las cuatro vecinas

Con los valores hechos, ya no hay que pensar.
'''), *turno('''
`valor[SALTOS[situacion]]` son los valores de las cuatro situaciones a las que puede ir. Devuelve la **posición** del mayor: esa es la flecha.
''', '''def elegir(situacion, valor):
    return ...

listo_3 = listo_2 and hecho(elegir, 0, np.zeros(240))
if listo_3:
    comprueba(int(elegir(NUMERO[5, 9], valor)), 0)
    fig, cuadros = plt.subplots(1, 3, figsize=(10, 3.2))
    for cuadro, cubo in zip(cuadros, [9, 10, 14]):
        valores = [valor[NUMERO[dedo, cubo]] if dedo != cubo else np.nan for dedo in range(16)]
        mapa_de_calor(cuadro, valores, f"cubo en {fila_y_columna(cubo)}")
        for dedo in range(16):
            x, y = 3 - dedo % 4, 3 - dedo // 4
            if dedo == cubo:
                cuadro.add_patch(plt.Rectangle((x - 0.35, y - 0.35), 0.7, 0.7, color=AZUL))
            elif valor[NUMERO[dedo, cubo]] > 0:
                cuadro.text(x, y + 0.36, DIBUJO[elegir(NUMERO[dedo, cubo], valor)], ha="center", va="center", fontsize=9, color=ROJO, fontweight="bold")
    plt.show()
else:
    comprueba(Ellipsis, 1)''', [
    '''    return valor[SALTOS[situacion]].argmax()'''],
    "`valor[SALTOS[situacion]].argmax()`.",
    "Ahora los cuadros enseñan dónde está el **dedo**, con el cubo (azul) quieto. Las flechas rojas son lo que haría desde cada casilla. Síguelas con la vista: rodean el cubo y acaban detrás de él. **Nadie ha programado un rodeo.** Ha salido de los números.",
    titulo="Cuesta arriba"), md('''
## 6. Ensayar en la cabeza

Como la mano tiene la tabla de saltos, puede hacer algo nuevo: recorrer el camino entero **sin moverse**. Imagina el primer paso, y desde ahí el segundo…
'''), *turno('''
Falta el paso: la situación nueva sale de la tabla, en la fila de la situación de ahora y la columna de la flecha: `SALTOS[situacion, flecha]`.
''', '''def imaginar(situacion, valor, meta=META, limite=30):
    """El camino, como una lista de flechas. Sin mover un dedo."""
    camino = []
    while SITUACIONES[situacion][1] != meta and len(camino) < limite:
        flecha = elegir(situacion, valor)
        camino.append(int(flecha))
        situacion = ...
        if situacion is ...:
            return Ellipsis
    return camino

listo = listo_3 and hecho(imaginar, NUMERO[1, 6], valor)
comprueba(len(imaginar(NUMERO[5, 9], valor)) if listo else Ellipsis, 1)
if listo:
    vivas = np.nonzero(valor > 0)[0]
    largos = np.array([len(imaginar(s, valor)) for s in vivas])
    lejana = vivas[largos.argmax()]
    camino = imaginar(lejana, valor)
    print("La situación más lejana necesita", len(camino), "flechas:", " ".join(DIBUJO[f] for f in camino))
    print("Su valor es", con_coma(valor[lejana], 3), "| y 0,9 multiplicado", len(camino), "veces es", con_coma(0.9 ** len(camino), 3))
    colocar_en(lejana, META)
    azar, fotos = np.random.default_rng(0), [foto()[45:240, 130:390]]
    for flecha in camino:
        mover_casilla(flecha, azar, fotos)
    print("Y ahora, de verdad: el cubo acaba a", con_coma(distancia(mesa.cubo, mesa.meta)), "mm de la meta")
    mediapy.show_video(fotos, fps=10, width=420)''', [
    '''        situacion = SALTOS[situacion, flecha]'''],
    "`SALTOS[situacion, flecha]`.",
    "Fíjate en cómo empieza: durante varios pasos ni toca el cubo. Está **colocándose**. En P5.3, la regla que escribimos no habría hecho eso nunca.",
    titulo="Sin mover un dedo"), md('''
## 7. Lo que ve la mano

Para usar la tabla hay que saber en qué situación estás, y el cubo se ve con el ojo. Aquí la cuadrícula ayuda: para acertar la casilla, el ojo puede permitirse fallar hasta 12 milímetros.
'''), code('''if listo:
    azar = np.random.default_rng(4)
    aciertos, errores, llega = 0, [], 0
    for vez in range(60):
        situacion = int(azar.choice(vivas))
        colocar_en(situacion, META)
        for paso in range(15):
            visto = cubo_en_la_foto()
            errores.append(distancia(visto, mesa.cubo))
            aciertos += casilla_de(visto) == casilla_de(mesa.cubo)
            if casilla_de(visto) == META:
                break
            mover_casilla(elegir(NUMERO[mesa.dedo, casilla_de(visto)], valor), azar)     # decide con lo que VE
        llega += distancia(mesa.cubo, mesa.meta) < 12
    print(f"El ojo falla {con_coma(np.mean(errores))} mm de media, y acierta la casilla {aciertos} de {len(errores)} veces")
    print(f"Decidiendo solo con lo que ve, deja el cubo en la meta {llega} de 60 veces")'''), md('''
La casilla la acierta siempre, y decidiendo solo con el ojo no falla ni una. Cuadricular el mundo lo hace **más basto**, y a cambio perdona los errores pequeños. Fíjate también en que decide mirando en **cada** paso: si el temblor le mueve el cubo a otra casilla, no pasa nada, porque para esa casilla también tiene una flecha.
'''), md('''
## 8. La mente del robot
'''), code('''if listo:
    def cuantas_llegan(valor, meta=META):
        """De las situaciones con arreglo, en cuántas el camino imaginado llega a esa meta."""
        return sum(SITUACIONES[s][1] == meta or (len(imaginar(s, valor, meta)) < 30) for s in vivas)

    def calcular(meta=META):
        nuevo = np.zeros(240)
        for barrido in range(60):
            nuevo = barrer(nuevo, meta)
        return nuevo

    print("Tal cual, llega desde", cuantas_llegan(valor), "de", len(vivas), "situaciones")
    PACIENCIA = 0.0
    print("Con paciencia 0, solo le importa el paso siguiente: llega desde", cuantas_llegan(calcular()))
    PACIENCIA = 0.9
    empieza = time.time()
    otra = calcular(14)
    print(f"Le cambian la meta a {fila_y_columna(14)}. Con los valores de antes, llega desde {cuantas_llegan(valor, 14)} de {(otra > 0).sum()} situaciones; recalculando ({round(1000 * (time.time() - empieza))} milésimas), desde {sum(len(imaginar(s, otra, 14)) < 30 for s in np.nonzero(otra > 0)[0])}")
    perdida = NUMERO[13, 0]
    print("En una situación sin arreglo, sus cuatro opciones valen", valor[SALTOS[perdida]], "y elige", DIBUJO[elegir(perdida, valor)])'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Dos casillas: la del dedo y la del cubo. No percibe los milímetros de dentro de la casilla, ni los echa de menos.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que todo será como cuando lo probó. Los valores dependen de la **meta**: al cambiársela, con los de antes solo acierta en la tercera parte de las situaciones. Lo que sabe del mundo, la tabla de saltos, sigue siendo cierto, y por eso recalcular le cuesta unas milésimas.

**3. ¿Cómo decide?**
Mira cuatro números y coge el mayor. Con paciencia 0 los números no llegan lejos: solo se entera quien está al lado de la meta. **La paciencia es lo que le deja ver venir las cosas.**

**4. ¿Qué ha cambiado dentro al aprender?**
240 números, que al principio eran cero. Nada de lo que hay ahí se lo ha dicho nadie: ni que hay que ponerse detrás, ni que los bordes son una trampa.

**5. ¿Qué ayuda necesita ahora?**
Que no haya que probarlo **todo**. Y en una situación perdida, sus cuatro opciones valen cero y elige la primera por elegir algo: no sabe pedir ayuda, ni decir «esto no tiene arreglo». Aunque, si lo miras bien, el número ya lo dice.
'''), md('''
## 9. Dónde está el aprendizaje

En dos sitios. La **tabla de saltos** es lo que sabe del mundo: qué pasa si hago esto. Y los **valores** son lo que piensa de él: qué conviene. Son cosas distintas, y conviene no mezclarlas. Si le cambias la meta, la primera sigue sirviendo.

**Con un cerebro.** En los años noventa, Wolfram Schultz midió unas neuronas de mono que sueltan dopamina. Al principio respondían cuando llegaba el zumo. Después de unos días, ya no: respondían a la **luz** que lo anunciaba. La noticia había viajado hacia atrás, de la recompensa a lo que la precede. Es la ola de hoy, en un cerebro.

**Dónde falla la comparación.** Nuestra mano ha podido probar las 240 situaciones, una por una, antes de decidir nada. En la vida no hay 240. Con milímetros en vez de casillas serían millones, y ninguna se repetiría. Para eso harán falta redes, que saben **parecidos**.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| El valor | En 5.6, una red que lo estima |
| El descuento | En todos los temas que quedan de esta etapa |
| La ecuación de Bellman | En 5.7, dentro de SAC |
| Imaginar el camino | En 5.11, con un modelo del mundo aprendido |
'''), md('''
## 10. Hito 5.4

**El camino más corto desde cualquier casilla.** ¿Cómo saber que no hay otro más corto? Lo comprueba un método distinto, que no sabe nada de valores: parte de la meta y va apuntando quién puede llegar en 1 paso, en 2, en 3… Y después, 40 intentos de verdad, con temblor.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 6")
    fallos = 1
else:
    for meta in [13, 14, 10]:
        pasos = np.where(SITUACIONES[:, 1] == meta, 0, -1)                # el juez: -1 quiere decir «no se puede»
        pendientes = list(np.nonzero(pasos == 0)[0])
        while pendientes:
            actual = pendientes.pop(0)
            for previa in np.nonzero((SALTOS == actual).any(axis=1))[0]:
                if pasos[previa] < 0:
                    pasos[previa] = pasos[actual] + 1
                    pendientes.append(previa)
        suyos = np.zeros(240)
        for barrido in range(60):
            suyos = barrer(suyos, meta)
        mal = sum(len(imaginar(s, suyos, meta)) != pasos[s] for s in range(240) if pasos[s] >= 0)
        mal = mal + int(((suyos > 0) != (pasos >= 0)).sum())
        print(f"Meta en {fila_y_columna(meta)}: {(pasos >= 0).sum()} situaciones con arreglo, la más lejana a {pasos.max()} pasos. Caminos que no son el más corto: {mal}", "" if mal == 0 else "  ← mal")
        fallos = fallos + (mal > 0)
    azar, llegan = np.random.default_rng(54), 0
    for vez in range(40):
        situacion = int(azar.choice(vivas))
        colocar_en(situacion, META)
        for flecha in range(15):
            if situacion < 0 or SITUACIONES[situacion][1] == META:
                break
            situacion = mover_casilla(elegir(situacion, valor), azar)
        llegan += distancia(mesa.cubo, mesa.meta) < 12
    print("De verdad, con temblor: el cubo acaba en su casilla", llegan, "de 40 veces (hacen falta 36)", "" if llegan >= 36 else "  ← mal")
    fallos = fallos + (llegan < 36)

if fallos == 0:
    print("HITO 5.4 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `valor[SALTOS]` | `SALTOS` tiene 240 × 4 números de situación. Esto los cambia de golpe por sus valores: otra tabla de 240 × 4 |
| `while ... > 0:` | Repite mientras el barrido cambie algo |
| `NUMERO[dedo, cubo]` | De dónde están las dos cosas, al número de la situación. Vale −1 si están en la misma casilla |
| `[::-1, ::-1]` | Da la vuelta a la tabla, para que se vea como en la foto |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo es el bloque de las casillas:

| Orden | Qué hace |
|---|---|
| `SITUACIONES`, `NUMERO` | La lista de las 240 parejas (dedo, cubo), y el camino de vuelta |
| `probar_en_todas(flecha)` | Prepara 240 mesas, prueba la misma flecha en todas y mira cómo quedan. Las reparte entre los núcleos del procesador |
| `mover_casilla(flecha, azar)` | Un movimiento de 24 milímetros, suave, con medio milímetro de temblor |
| `casilla_de(milimetros)` | La casilla más cercana a un punto |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Todos los valores son 0 | `regla_del_valor` no pone el 1 en la meta |
| Los valores crecen sin parar | Falta multiplicar por `PACIENCIA` |
| El camino imaginado da vueltas | `elegir` devuelve el valor, y no la posición: falta `arg` en `argmax` |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Valor | Lo bien que se puede acabar desde una situación |
| Descuento | Cuánto pierde un premio por cada paso de espera. En los libros, **gamma** (γ) |
| Ecuación de Bellman | Lo que vale algo es lo que ganas ahora más lo que vale, descontado, lo siguiente |
| Barrido | Aplicar esa regla una vez a todas las situaciones |

**Sigue en C5.4**, el cuaderno de ciencia: por qué los barridos acaban siempre en el mismo sitio, y cómo aprender los valores **sin** tener la tabla de saltos.
''')]
