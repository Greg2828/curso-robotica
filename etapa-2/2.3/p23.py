"""El cuaderno P2.3: motores de verdad. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO, REALES
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar hoy ---
RIGIDEZ = 3.5
CERRAR = [70, 0, 55, 35] * 3 + [55, 40, 25, 25]
ESTUDIO = posturas_al_azar(4, np.random.default_rng(3))

def comparar_motores(ajustes, postura=CERRAR):
    """El mismo movimiento con distintos motores, a cámara lenta. Cada ajuste: qué motores son y qué frenos llevan."""
    videos = []
    for preparar, frenos in ajustes.values():
        preparar()
        ajustar_motores(RIGIDEZ, frenos)
        ponerse(RELAJADA)
        fotos, orden, cola = [], np.radians(postura), [datos.qpos.copy()] * (REAL["retraso"] // 2)
        for paso in range(200):
            if paso % 5 == 0:
                fotos.append(foto()[30:330, 100:460])
            cola.append(datos.qpos.copy())
            datos.ctrl[:] = orden + datos.qpos - cola.pop(0)
            mujoco.mj_step(modelo, datos)
        videos.append(fotos)
    mediapy.show_videos(videos, titles=list(ajustes), fps=10, width=300)

def tiempo_en_llegar(motor, grados, tope):
    """Cuántas milésimas tarda ese motor en girar esos grados con ese tope de fuerza."""
    motores_reales(tope, 0, 0)
    ajustar_motores(RIGIDEZ, FRENOS_22)
    ponerse(RELAJADA)
    postura = list(RELAJADA)
    postura[motor] += grados
    angulos = seguir(postura, 1.2)[:, motor]
    return (int(np.where(np.abs(angulos - angulos[-1]) > 1.5)[0][-1]) + 1) * 2

RUIDO_DE_LA_CAMARA = 3

def foto_con_ruido():
    """Lo que daría una cámara de verdad: cada número baila un poco, aunque nada se mueva."""
    limpia = foto()
    return np.clip(limpia + SUERTE.normal(0, RUIDO_DE_LA_CAMARA, limpia.shape), 0, 255).astype(np.uint8)

def cuanto_cambia(antes, despues, umbral=20):
    """La que escribiste en P2.2: cuántos píxeles cambian de verdad."""
    return int((np.abs(despues.astype(int) - antes.astype(int)).max(axis=2) > umbral).sum())

def grabar_dos_testigos(turnos, por_la_cola, semilla=1):
    """La mano hace tres gestos. Cada 10 milésimas se apunta cuántos motores se mueven y cuántos píxeles cambian.
    El ojo va con retraso: sus fotos esperan en una cola de esos turnos. Los dos testigos se devuelven entre 0 y 1."""
    azar = np.random.default_rng(semilla)
    ponerse(RELAJADA)
    gestos = [RELAJADA] + posturas_al_azar(3, azar)
    cambios = [3, int(azar.integers(20, 30)), int(azar.integers(42, 52))]
    vista = foto_con_ruido()
    cola, cuerpo, ojo = [vista] * turnos, [], []
    for turno in range(75):
        antes = datos.qpos.copy()
        seguir(gestos[sum(turno >= c for c in cambios)], 0.01)
        cuerpo.append(int((np.abs(np.degrees(datos.qpos - antes)) > 0.3).sum()))
        nueva = por_la_cola(cola, foto_con_ruido())
        ojo.append(cuanto_cambia(vista, nueva))
        vista = nueva
    return np.array(cuerpo) / max(cuerpo), np.array(ojo) / max(max(ojo), 1)

def dibujar_testigos(cuerpo, ojo, turnos=0):
    """Los dos diarios, con el del ojo adelantado esos turnos."""
    plt.figure(figsize=(9, 2.6))
    plt.plot(np.arange(75) * 10, cuerpo, color=AZUL, linewidth=2, label="motores que se mueven")
    plt.plot((np.arange(75) - turnos) * 10, ojo, color=ROJO, linewidth=2, label="píxeles que cambian")
    plt.xlabel("tiempo (milésimas)")
    plt.yticks([])
    plt.title("El ojo, adelantado " + str(turnos * 10) + " milésimas" if turnos else "Lo que cuenta cada testigo", fontsize=11)
    plt.legend(loc="upper right")
    plt.show()

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

print("Taller listo. Hoy los motores vienen con defectos.")
'''

P = [md(r'''
# P2.3 · Motores de verdad

**Etapa 2, se mueve y se ve. Cuaderno de práctica.** Va después de C2.2.

## Qué vas a hacer hoy

Hasta ahora tus motores han sido de cuento: fuerza infinita, sensores perfectos, todo al instante. Ningún robot es así. Hoy les pones tres defectos, los que tiene cualquier motor real:

1. Un **tope de fuerza**.
2. Un **retraso**: el ángulo que lee el control ya es viejo.
3. **Ruido**: dos lecturas seguidas del mismo ángulo no coinciden.

Y la mano que ajustaste con tanto cuidado en P2.2 se pondrá a temblar. Tu trabajo es entender por qué y arreglarla.

¿Para qué estropear un simulador que iba bien? Porque el curso termina en una mano real. Quien aprende con motores perfectos descubre los defectos el peor día. Al terminar:

- Sabrás predecir con una resta **qué motores van a temblar**.
- Sabrás sacar un dato bueno de cien lecturas malas.
- Tendrás una mano **blanda y precisa a la vez**.
- Y la mano habrá descubierto, sola, **cuánto tarda su ojo**.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("En el control PD, ¿qué hace el freno?", "Empuja en contra de la velocidad. Es lo que quita los rebotes."),
    ("¿Por qué con poca rigidez la mano se queda más lejos de la orden?", "Porque necesita equivocarse más para juntar la fuerza que sostiene el peso."),
    ("¿Cuándo decía el ojo que la mano estaba quieta?", "Cuando de una foto a la siguiente casi no cambiaba ningún píxel."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + REALES + CORRECTOR + EXTRA, True), md('''
## 2. Ver el problema

La misma mano, la misma orden y **los mismos números** de rigidez y freno, los que encontraste en P2.2. A la izquierda, con motores perfectos. A la derecha, el ángulo le llega al control con **10 milésimas de retraso**. La centésima parte de un segundo.
'''), code('''comparar_motores({"motores perfectos": (motores_perfectos, FRENOS_22),
                  "10 milésimas de retraso": (motores_reales, FRENOS_22)})'''), md('''
**Qué acabas de ver.** A la derecha, las puntas de los dedos no paran de vibrar. Nadie ha tocado el ajuste. Solo se entera de las cosas un pelín tarde.

Vamos defecto a defecto, del más fácil al más traicionero.
'''), md('''
## 3. Primer defecto: la fuerza se acaba

El motor de la mano LEAP real se llama XC330-M288-T. Su hoja de datos dice que hace, como mucho, **0,93 N·m**. Tu control, con el dedo a 60 grados de la orden, le pide unos 3,7. No le hace caso: da 0,93 y punto.

En Python, recortar un número entre dos topes es `np.clip(número, mínimo, máximo)`:
'''), code('''for pide in [0.2, 0.9, 3.7, -5.0]:
    print("el control pide", con_coma(pide), "| el motor da", con_coma(np.clip(pide, -0.93, 0.93), 2))
print()
for tope in [1000, 0.93, 0.5, 0.2]:
    print(f"tope de {con_coma(tope, 2):>7} N·m: el nudillo del índice gira 60 grados en {tiempo_en_llegar(0, 60, tope):>3} milésimas")'''), md('''
Con el tope, la mano es **más lenta**, y nada más. Al acercarse a la orden, el control ya pide menos de 0,93 y todo vuelve a ser como antes. Es el defecto más llevadero.

(Los motores de verdad tienen también un tope de **velocidad**, y resulta ser más importante que este. Lo verás en C2.3.)
'''), md('''
## 4. Segundo defecto: todo llega tarde

### 4.1. La cola del pan

Un retraso, por dentro, es una **cola**: lo que entra hoy por el final sale más tarde por el principio. Con listas de Python son dos órdenes que ya conoces, o casi:

- `cola.append(algo)` pone algo **al final**.
- `cola.pop(0)` **saca lo primero** y te lo da. El 0 es la posición, y la lista se queda con uno menos.
'''), *turno('''
Escribe qué sale de la cola cuando entra algo nuevo. La primera línea ya lo pone al final.

La celda simula un sensor con tres turnos de retraso. El dedo avanza 10 grados en cada turno.
''', '''def por_la_cola(cola, nuevo):
    cola.append(nuevo)
    return ...

comprueba(por_la_cola([1, 2, 3], 4), 1)
if por_la_cola([1, 2, 3], 4) is not ...:
    cola = [0, 0, 0]
    for angulo in [10, 20, 30, 40, 50, 60]:
        print(f"el dedo está en {angulo} | al control le llega {por_la_cola(cola, angulo)}")''', [
    '''    return cola.pop(0)'''],
    "`cola.pop(0)` hace las dos cosas: quita el primero y lo devuelve.",
    "El control siempre va por detrás. Y cuanto **más deprisa** va el dedo, más lejos está de donde el control lo cree: aquí, siempre 30 grados.",
    titulo="El sensor que llega tarde"), md(r'''
### 4.2. El retraso es un freno al revés

¿Por qué eso hace temblar? Piensa en el dedo acercándose a su meta. El muelle tira de él según **lo que cree que falta**. Pero el ángulo que lee es viejo: el dedo ya ha avanzado un poco más. ¿Cuánto? Velocidad por tiempo, como un coche:

$$\text{lo que no sabe} = \text{velocidad} \cdot \text{retraso}$$

Así que tira **de más**, y ese tirón de sobra vale rigidez · retraso · velocidad. Míralo junto al freno:

| | Vale | Hacia dónde |
|---|---|---|
| El freno | freno · velocidad | **En contra** del movimiento |
| El tirón de sobra | rigidez · retraso · velocidad | **A favor** del movimiento |

¡Son la misma cosa, con el signo cambiado! El retraso **se come el freno**. Lo que queda de verdad es:

$$\text{freno neto} = \text{freno} - \text{rigidez} \cdot \text{retraso}$$

Si sale **negativo**, el dedo tiene un acelerador en vez de un freno: cada vaivén es mayor que el anterior.
'''), *turno('''
Escribe el freno neto. El retraso va en **segundos**: 10 milésimas son 0.010.

La celda lo calcula para los 16 motores y luego los pone a prueba. Compara las dos gráficas.
''', '''def freno_neto(freno, rigidez, retraso):
    return ...

comprueba(limpio(freno_neto(0.05, 2, 0.01)), 0.03)
if freno_neto(0.05, 2, 0.01) is not ...:
    neto = freno_neto(FRENOS_22, RIGIDEZ, 0.010)
    barras(neto, "Freno neto de cada motor con 10 milésimas de retraso. Por debajo de la raya, acelerador", limite=0)
    motores_reales(0.93, 10, 0)
    ajustar_motores(RIGIDEZ, FRENOS_22)
    errores, temblores = examinar_de_verdad(ESTUDIO)
    barras(temblores, "Lo que tiembla cada motor cuando ya debería estar quieto (grados)")
    print("Tiemblan más de 3 grados:", [NOMBRES[m] for m in range(16) if temblores[m] > 3])
    print("Tu resta los tenía avisados a todos:", all(neto[m] < 0 for m in range(16) if temblores[m] > 3))''', [
    '''    return freno - rigidez * retraso'''],
    "Es la última fórmula, tal cual.",
    "Has predicho con una resta algo que parecía cosa de magia. Los nudillos se libran porque tenían freno de sobra; los que caen son los motores de poca inercia, a los que en P2.2 les bastaba con un freno pequeñito. No todos los que salen en negativo tiemblan enseguida: algunos están justo en el borde y tardan más en arrancar.",
    titulo="El freno neto"), md('''
### 4.3. Arreglarlo

Si el retraso se come `rigidez × retraso` de freno, **se lo devolvemos**. Sin buscar, sin probar:
'''), code('''FRENOS_NUEVOS = FRENOS_22 + RIGIDEZ * 0.010
comparar_motores({"los frenos de P2.2": (motores_reales, FRENOS_22),
                  "con el freno devuelto": (motores_reales, FRENOS_NUEVOS)})
motores_reales(0.93, 10, 0)
for nombre, frenos in [("los de P2.2", FRENOS_22), ("devuelto", FRENOS_NUEVOS)]:
    ajustar_motores(RIGIDEZ, frenos)
    errores, temblores = examinar_de_verdad(ESTUDIO)
    print(f"{nombre:>11}: lo que más tiembla, {con_coma(temblores.max())} grados")'''), md('''
> **Para recordar:** un retraso es un freno al revés. Cuanta más rigidez y más retraso, más freno hace falta. Y si no se puede poner más, hay que **bajar la rigidez**.

Por eso C2.2 insistía en que el control PD viva dentro del motor: ahí el retraso es menor de una milésima. Las 10 de hoy son las de un robot que lleva el control en el ordenador, al otro lado de un cable.

**Buen sitio para parar.**
'''), md('''
## 5. Tercer defecto: el sensor duda

Un sensor real nunca dice dos veces lo mismo. Lee 45,3; luego 44,1; luego 46,0. A ese baile se le llama **ruido**. Hoy es de 1 grado, bastante peor que el de un motor bueno, para que se note.

### 5.1. Preguntar muchas veces

Si unas lecturas se pasan y otras se quedan cortas, al hacer la **media** (Py0.4) los fallos **se tapan unos a otros**.
'''), *turno('''
`lecturas` es una tabla: cada fila es una lectura, con los 16 ángulos. Devuelve la media de cada columna: `.mean(axis=0)`. El `axis=0` quiere decir «recorre las filas y júntalas».

La celda deja la mano quieta y mide cuánto se equivoca la media según el número de lecturas.
''', '''def promedio(lecturas):
    return ...

comprueba(limpio(promedio(np.array([[10, 40], [20, 44]]))), [15.0, 42.0])
if promedio(np.array([[10, 40], [20, 44]])) is not ...:
    motores_reales(0.93, 10, 1)
    ponerse(RELAJADA)
    cuantas, fallos_medios = [1, 4, 16, 64, 256], []
    for n in cuantas:
        medias = [promedio(np.array([leer_sensores() for _ in range(n)])) for _ in range(60)]
        fallos_medios.append(float(np.abs(np.array(medias) - sensores()).mean()))
        print(f"con {n:>3} lecturas, la media falla {con_coma(fallos_medios[-1], 2)} grados")
    plt.figure(figsize=(6, 3))
    plt.bar([str(n) for n in cuantas], fallos_medios, color=AZUL)
    plt.xlabel("lecturas que se promedian")
    plt.ylabel("fallo (grados)")
    plt.show()''', [
    '''    return lecturas.mean(axis=0)'''],
    "`lecturas.mean(axis=0)`.",
    "Fíjate en el ritmo: **cuatro** veces más lecturas, la **mitad** de fallo. Cada vez sale más caro mejorar. Es una ley general: el fallo baja con la **raíz** del número de medidas. En el tema 2.5 verás de dónde sale.",
    titulo="La media vence al ruido"), md('''
### 5.2. Blanda y precisa

Ahora, la jugada maestra. En P2.2 pusiste rigidez alta para que la mano no se quedara corta. Pero la rigidez alta pide más fuerza, tiembla más con el retraso y hace la mano dura. ¿Y si la ponemos **blanda** y corregimos de otra manera?

La mente manda 50 grados. La mano se queda en 47. Pues la mente aprende: «para que se quede en 50, tengo que pedirle 53».

```text
   nueva orden  =  orden que di  +  ( lo que quería  −  lo que ha salido )
```
'''), *turno('''
Escribe la corrección. `queria` es la postura buscada; `mande`, la última orden que se dio, y `salio`, lo que ha medido la media de los sensores.

La celda lo prueba con una mano **el doble de blanda**, con retraso y con ruido.
''', '''def corregir_orden(queria, mande, salio):
    return ...

comprueba(corregir_orden(50, 50, 47), 53)
comprueba(corregir_orden(50, 53, 51), 52)
if corregir_orden(50, 50, 47) is not ...:
    BLANDA = 1.75
    motores_reales(0.93, 10, 1)
    ajustar_motores(BLANDA, FRENOS_22 * 0.7 + BLANDA * 0.010)
    for lecturas in [1, 250]:
        fallos_por_vuelta = [[], [], []]
        for postura in ESTUDIO:
            queria, orden = np.array(postura), np.array(postura)
            ponerse(RELAJADA)
            for vuelta in range(3):
                real = seguir(orden, 0.6)[-100:].mean(axis=0)
                fallos_por_vuelta[vuelta].append(np.abs(real - queria).max())
                tabla = []
                for _ in range(lecturas):
                    seguir(orden, 0.002)
                    tabla.append(leer_sensores())
                orden = corregir_orden(queria, orden, promedio(np.array(tabla)))
        print(f"midiendo con {lecturas:>3} lecturas | peor fallo sin corregir: {con_coma(max(fallos_por_vuelta[0]), 2)} grados"
              f" | tras una corrección: {con_coma(max(fallos_por_vuelta[1]), 2)} | tras dos: {con_coma(max(fallos_por_vuelta[2]), 2)}")''', [
    '''    return mande + (queria - salio)'''],
    "A lo que mandé le sumo lo que faltó: `mande + (queria - salio)`.",
    "⚠️ Mira la primera fila: corrigiendo con **una sola** lectura, la mano no mejora como debe, porque se corrige un error que en buena parte es ruido. Con 250, sí. Primero medir bien, después corregir. Es otra vez el esquema de siempre: probar, medir el error, corregir y repetir.",
    titulo="Pedir de más para que salga justo"), md('''
¿Te suena? Es la **I** de C2.2: acumular el error. Aquí se hace con calma, solo cuando la mano está quieta y **no toca nada**. Es importante: al preparar este cuaderno, en una postura el pulgar rozaba el índice. La corrección se empeñó en empujar contra él, y acabó a casi 3 grados. Por eso las posturas de hoy son todas sin roces.

> **Para recordar:** la mano, blanda; la precisión, en la cabeza. Casi todas las manos de robot modernas trabajan así.
'''), md('''
## 6. Lo que ve la mano: mi ojo llega tarde, ¿cuánto?

### 6.1. Un ojo con ruido

La cámara también tiene ruido. Con la mano completamente quieta, hacemos dos fotos seguidas y contamos los píxeles que «cambian»:
'''), code('''motores_reales(0.93, 10, 1)
ajustar_motores(RIGIDEZ, FRENOS_NUEVOS)
ponerse(RELAJADA)
una, otra = foto_con_ruido(), foto_con_ruido()
for umbral in [0, 5, 10, 20]:
    print(f"contando los que cambian más de {umbral:>2}: {cuanto_cambia(una, otra, umbral):>6} píxeles de {una.shape[0] * una.shape[1]}")'''), md('''
Por eso en P2.2 el umbral era 20 y no 0. Con 0, el ojo juraría que se mueve hasta el suelo.

### 6.2. Dos testigos

Y la cámara también tiene **retraso**, casi siempre mayor que el de los sensores: hay que captar la imagen, mandarla y procesarla. Pero nadie le dice a la mano cuánto. ¿Cómo puede averiguarlo **ella sola**?

Tiene dos testigos de sus movimientos: el **cuerpo**, que cuenta cuántos motores se están moviendo, y el **ojo**, que cuenta cuántos píxeles cambian. Los dos cuentan la misma historia. Uno, un poco más tarde.

Es como ver a alguien dar martillazos a lo lejos: ves el golpe y oyes el sonido después. Para saber cuánto tarda el sonido, buscas **qué adelanto hace que los golpes encajen**.
'''), *turno('''
Mide si los dos diarios encajan al adelantar el del ojo `turnos` casillas. Las dos primeras líneas ya los recortan para que casen. Devuelve la **diferencia media**: el valor absoluto de la resta, y la media de todo.

La celda graba tres gestos con un retraso **que no conoces** y busca el adelanto con menor diferencia.
''', '''def diferencia(cuerpo, ojo, turnos):
    lo_que_vio = ojo[turnos:]
    lo_que_hizo = cuerpo[:len(cuerpo) - turnos]
    return ...

comprueba(limpio(diferencia(np.array([0, 1, 0, 0]), np.array([0, 0, 1, 0]), 1)), 0.0)
comprueba(limpio(diferencia(np.array([0, 1, 0, 0]), np.array([0, 0, 1, 0]), 0)), 0.5)
if diferencia(np.zeros(3), np.zeros(3), 1) is not ... and por_la_cola([1], 2) is not ...:
    secreto = int(np.random.default_rng(11).integers(4, 10))
    cuerpo, ojo = grabar_dos_testigos(secreto, por_la_cola)
    dibujar_testigos(cuerpo, ojo)
    mejor = min(range(15), key=lambda turnos: diferencia(cuerpo, ojo, turnos))
    dibujar_testigos(cuerpo, ojo, mejor)
    print("La mano cree que su ojo tarda", mejor * 10, "milésimas. La verdad:", secreto * 10)''', [
    '''    return np.abs(lo_que_vio - lo_que_hizo).mean()'''],
    "`np.abs(una - otra).mean()`.",
    "Nadie le ha dicho cuánto tarda su ojo. Lo ha descubierto **moviéndose y mirándose**: ninguna otra cosa del mundo se mueve justo cuando ella lo decide. En el tema 3.1 usará la misma idea para algo más grande: saber cuál de dos manos es la suya.",
    titulo="¿Cuánto tarda mi ojo?"), md('''
`min(lista, key=función)` busca el elemento con el que la función da menos. `lambda turnos: ...` es una función pequeña escrita en la misma línea, sin nombre.

### 6.3. ¿Y qué más da?

Un ojo con 90 milésimas de retraso ve la mano **donde estaba**. Si el dedo gira a 250 grados por segundo, lo ve 22 grados atrás. Si la mente une esa foto con el ángulo de **ahora**, aprende una relación falsa entre su cuerpo y su imagen.

Hay dos soluciones. La sencilla: esperar a estar quieta, que es lo que haremos en el tema 2.5. La buena: saber cuánto tarda y **predecir**. Esa es del tema 3.7.
'''), md('''
## 7. Dónde está el aprendizaje

Hoy la mano ha aprendido dos cosas sobre sí misma que nadie le había dicho: cuánto pedir de más para llegar donde quiere, y cuánto tarda su ojo. Ninguna estaba en los planos. Las dos salen de **moverse, medir y comparar**.

A esto, en la industria, se le llama **calibrar**, y se repite cada cierto tiempo, porque los robots envejecen: los engranajes se gastan, los tornillos ceden y un motor caliente rinde menos.

**Dónde falla la comparación con un bebé.** Tú también tienes retraso, y mucho: desde que algo se mueve hasta que tu mano reacciona a lo que has visto pasan entre una y dos décimas de segundo, diez veces más que en nuestros motores. Con ese retraso, un control como el de hoy temblaría sin remedio. Tu cerebro lo esquiva **prediciendo** dónde estará la mano, y no esperando a verla. El bebé tarda años en construir esa predicción, y mientras tanto sus movimientos salen a tirones. Nuestra mano, por ahora, no predice nada.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| El freno neto | En cuanto toques un robot de verdad que vibre: retraso o rigidez de más |
| La media contra el ruido | En 2.5, y en 4.2, con filtros más finos |
| Corregir la orden | En 3.9, cuando un dedo cambie en secreto |
| Dos testigos que cuentan lo mismo | En 3.1: ¿cuál de estas manos es la mía? |
| Simular con defectos | En 6.3 y 13.5, para que lo aprendido sirva fuera del simulador |
'''), md('''
## 8. Hito 2.3

**Medir cuánto empeora la mano de P2.2 con motores de verdad, y volver a ajustarla.**

Los defectos se sortean: tope de fuerza, retraso del control, ruido y retraso del ojo. El hito usa tus cinco funciones y pide:

1. Que quede demostrado el desastre: con el ajuste de P2.2, algún motor tiembla más de 5 grados.
2. Con tu freno neto y la mano **el doble de blanda**, en ocho posturas nuevas ningún motor tiembla más de 2 grados.
3. Con tu media y tu corrección, el peor fallo de los 16 motores baja de 1 grado.
4. La mano averigua cuánto tarda su ojo, en **tres** grabaciones distintas, sin fallar más de una foto.
'''), code('''fallos = 0
azar = np.random.default_rng(23)
tope, retraso, ruido = float(azar.uniform(0.7, 0.93)), 2 * int(azar.integers(5, 8)), float(azar.uniform(0.6, 1.0))
nuevas = posturas_al_azar(8, azar)
print(f"Motores sorteados: tope de {con_coma(tope, 2)} N·m, {retraso} milésimas de retraso y {con_coma(ruido, 2)} grados de ruido")
motores_reales(tope, retraso, ruido)

ajustar_motores(3.5, FRENOS_22)
errores, temblores = examinar_de_verdad(nuevas)
print(f"Con el ajuste de P2.2: el que más tiembla, {con_coma(temblores.max())} grados")
if temblores.max() <= 5:
    fallos = fallos + 1

base = FRENOS_22 * 0.7
neto = respuesta_de(freno_neto, base, 1.75, retraso / 1000)
if type(neto) != np.ndarray or type(respuesta_de(promedio, np.ones((2, 16)))) != np.ndarray or type(respuesta_de(corregir_orden, np.ones(16), np.ones(16), np.ones(16))) != np.ndarray:
    print("Falta freno_neto, promedio o corregir_orden. Revisa los apartados 4 y 5")
    fallos = fallos + 1
else:
    ajustar_motores(1.75, base + (base - neto))
    errores, temblores = examinar_de_verdad(nuevas)
    print(f"Reajustada y el doble de blanda: el que más tiembla, {con_coma(temblores.max())} grados. El peor fallo, {con_coma(errores.max(), 2)}")
    if temblores.max() > 2:
        fallos = fallos + 1
    peor = 0
    for postura in nuevas:
        queria, orden = np.array(postura), np.array(postura)
        ponerse(RELAJADA)
        seguir(orden, 0.6)
        for _ in range(2):
            tabla = []
            for _ in range(250):
                seguir(orden, 0.002)
                tabla.append(leer_sensores())
            orden = corregir_orden(queria, orden, promedio(np.array(tabla)))
            real = seguir(orden, 0.6)[-100:].mean(axis=0)
        peor = max(peor, np.abs(real - queria).max())
    print(f"Tras corregir la orden dos veces, el peor fallo es de {con_coma(peor, 2)} grados")
    if peor >= 1:
        fallos = fallos + 1

if respuesta_de(por_la_cola, [1, 2], 3) != 1 or respuesta_de(diferencia, np.zeros(4), np.zeros(4), 1) != 0:
    print("Falta por_la_cola o diferencia. Revisa los apartados 4 y 6")
    fallos = fallos + 1
else:
    for semilla in [31, 32, 33]:
        secreto = int(azar.integers(2, 12))
        cuerpo, ojo = grabar_dos_testigos(secreto, por_la_cola, semilla)
        cree = min(range(15), key=lambda turnos: diferencia(cuerpo, ojo, turnos))
        print(f"El ojo tarda {secreto * 10} milésimas, y la mano calcula {cree * 10}")
        if abs(cree - secreto) > 1:
            fallos = fallos + 1
motores_perfectos()

if fallos == 0:
    print("HITO 2.3 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `2 * int(azar.integers(5, 8))` | El retraso va de 2 en 2 milésimas, porque eso dura un paso de MuJoCo |
| `base + (base - neto)` | `base - neto` es justo el freno que se come el retraso. Se lo devuelve |
| `type(neto) != np.ndarray` | Si tu función no devuelve una tabla, avisa en vez de dar un error feo |
'''), md('''
## 9. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P2.2. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `motores_reales(tope, retraso, ruido)` | Apunta los tres defectos, y escribe el tope en `actuator_forcerange` |
| `motores_perfectos()` | Quita los defectos |
| `leer_sensores()` | El ángulo verdadero más un número al azar, casi siempre pequeño |
| `seguir(postura, segundos)` | En cada paso calcula lo que el control **cree** (el ángulo de la cola, con su ruido) y hace que el muelle tire según eso |
| `examinar_de_verdad(posturas)` | Mira la última décima de segundo: cuánto se aleja de media y cuánto oscila |
| `foto_con_ruido()` | La foto más un número al azar en cada casilla |
| `grabar_dos_testigos(...)` | Cada 10 milésimas apunta los dos recuentos. Las fotos pasan por **tu** cola |

En `seguir` hay un truco. Al motor de MuJoCo no se le puede dar un ángulo falso, pero sí una orden falsa. Pedir `orden + ángulo − lo que cree` produce exactamente el tirón que haría un control engañado.
'''), md('''
## 10. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| La cola devuelve siempre lo último | Es `pop(0)`. Sin el 0, `pop()` saca el del final |
| El freno neto sale enorme y negativo | El retraso está en milésimas. Tiene que ir en segundos: 0.010 |
| La media sale un solo número | Falta `axis=0`: has promediado también los 16 motores |
| Tras corregir, el fallo se dobla | El signo: es `queria - salio`, y no al revés |
| El retraso del ojo sale 0 siempre | En `diferencia` falta `np.abs`: lo que sobra tapa a lo que falta |
| Todo tiembla en un experimento tuyo | Los defectos siguen puestos. Ejecuta `motores_perfectos()` |

## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Tope de fuerza o saturación | El motor da su máximo aunque se le pida más |
| Retraso o latencia | Lo que tarda un dato en llegar |
| Cola (*buffer*) | Una lista donde lo primero que entra es lo primero que sale |
| Ruido | El baile de un sensor que mide siempre lo mismo |
| Freno neto | El freno que queda después de lo que se come el retraso |
| Calibrar | Medir los defectos de un aparato para poder corregirlos |

**Sigue en C2.3**, el cuaderno de ciencia: qué hay dentro de un motor, por qué uno parado y apretando es el que más se calienta, y el defecto que solo puede ver el ojo.
''')]
