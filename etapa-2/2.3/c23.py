"""El cuaderno C2.3: dentro de un motor de verdad. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO, REALES
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
VUELTAS_A_RADIANES = 2 * np.pi / 60                  # de vueltas por minuto a radianes por segundo
HOJA_DE_DATOS = {3.7: (0.69, 1.34, 59), 5.0: (0.93, 1.80, 81), 6.0: (1.10, 2.15, 97)}      # voltios: fuerza parado, amperios parado, vueltas/min sin carga

def girar_60_grados(motor):
    """El nudillo del índice gira 60 grados. 'motor' dice la fuerza máxima según los voltios y la velocidad. Sin él, motor perfecto."""
    ajustar_motores(3.5, FRENOS_22)
    motores_perfectos()
    ponerse(RELAJADA)
    postura = list(RELAJADA)
    postura[0] += 60
    mandar(postura)
    angulos = []
    for _ in range(300):
        if motor:
            modelo.actuator_forcerange[:, 1] = np.maximum(0, motor(5.0, datos.qvel))
            modelo.actuator_forcerange[:, 0] = -np.maximum(0, motor(5.0, -datos.qvel))
        mujoco.mj_step(modelo, datos)
        angulos.append(sensores()[0])
    motores_perfectos()
    return np.array(angulos)

def lo_que_tarda(angulos):
    return (int(np.where(np.abs(angulos - angulos[-1]) > 1.5)[0][-1]) + 1) * 2

def fila_de_la_yema(angulo):
    """Coloca el nudillo del índice en ese ángulo exacto y dice en qué fila de la foto queda la yema."""
    postura = list(RELAJADA)
    postura[0] = angulo
    mujoco.mj_resetData(modelo, datos)
    datos.qpos[:] = np.radians(postura)
    mujoco.mj_forward(modelo, datos)
    return float(ver_yemas()[0][1])

def dibujar_motor():
    """El camino de la electricidad a la yema."""
    figura, cuadro = plt.subplots(figsize=(11, 2.3))
    pasos = [("fuente", "5 voltios"), ("bobina e imanes", "la corriente\\nse vuelve fuerza"), ("reductora", "288 vueltas dentro\\n= 1 vuelta fuera"),
             ("eje y sensor", "aquí se mide\\nel ángulo"), ("tornillos y plástico", "aquí hay holgura"), ("yema", "aquí mira\\nel ojo")]
    for n, (nombre, texto) in enumerate(pasos):
        color = [AZUL, AZUL, AZUL, VERDE, GRIS, ROJO][n]
        cuadro.add_patch(plt.Rectangle((n * 2, 0), 1.6, 1, facecolor="white", edgecolor=color, linewidth=2))
        cuadro.text(n * 2 + 0.8, 0.5, nombre.replace(" y ", " y\\n").replace("bobina e ", "bobina e\\n"), ha="center", va="center", fontsize=10)
        cuadro.text(n * 2 + 0.8, -0.15, texto, ha="center", va="top", fontsize=9, color="#5f6b73")
        if n:
            cuadro.annotate("", xy=(n * 2 - 0.02, 0.5), xytext=(n * 2 - 0.38, 0.5), arrowprops=dict(arrowstyle="->", color=GRIS, lw=2))
    cuadro.set_xlim(-0.2, 11.8)
    cuadro.set_ylim(-0.9, 1.1)
    cuadro.axis("off")
    plt.show()

print("Taller listo.")
'''

C = [md(r'''
# C2.3 · Dentro de un motor

**Etapa 2, se mueve y se ve. Cuaderno de ciencia.** Acompaña a P2.3, donde le pusiste defectos a la mano.

## Qué vas a entender hoy

Vas a abrir, en papel, el motor que lleva la mano LEAP de verdad, el **XC330-M288-T**, con los números de [su hoja de datos](https://emanual.robotis.com/docs/en/dxl/x/xc330-m288/). Y vas a comprobar que con cuatro multiplicaciones se predice cómo se porta:

1. **Electricidad**: voltios, amperios y ohmios, desde cero.
2. Por qué un motor tiene poca fuerza cuando corre y mucha cuando está parado.
3. Para qué sirve la **reductora**, y lo que cuesta.
4. Por qué lo que más quema un motor es **apretar sin moverse**, que es justo a lo que se dedica una mano.
5. Y un defecto que el sensor no puede notar, y el ojo sí.

Hay cinco «✏ Tu turno». Calcula una hora y tres cuartos; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("¿Por qué el retraso hace temblar?", "Porque es un freno al revés: se come rigidez × retraso del freno."),
    ("¿Cuántas lecturas más hacen falta para que la media falle la mitad?", "Cuatro veces más. El fallo baja con la raíz."),
    ("¿Qué es la fuerza de giro?", "La fuerza que hace girar. Se mide en newtons-metro (N·m)."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + REALES + CORRECTOR + EXTRA, True), md('''
## 2. Verlo: del enchufe a la yema
'''), code('dibujar_motor()'), md('''
Una mano LEAP lleva dieciséis de estos. Cada uno pesa 23 gramos y es más o menos como una nuez. Dentro van el motor, los engranajes, un sensor y un pequeño ordenador con el control PD.

Vamos de izquierda a derecha.
'''), md(r'''
## 3. Electricidad, con agua

La electricidad se entiende con un depósito de agua y una tubería:

| Agua | Electricidad | Se mide en |
|---|---|---|
| La **altura** del depósito, que empuja | **Voltaje** | Voltios (V) |
| El **agua que pasa** cada segundo | **Corriente** | Amperios (A) |
| Lo **estrecha** que es la tubería | **Resistencia** | Ohmios (Ω) |

A más altura, más agua. A tubería más estrecha, menos. En una fórmula, que se llama **ley de Ohm**:

$$\text{corriente} = \frac{\text{voltaje}}{\text{resistencia}}$$

La hoja de datos dice que, a 5 voltios y con el eje bloqueado, por el motor pasan 1,80 amperios. Así que su resistencia es 5 / 1,80 = **2,78 ohmios**.
'''), *turno('''
Escribe la ley de Ohm. La celda la usa para **predecir** cuánta corriente pasará con otras pilas, de 3,7 y de 6 voltios, y lo compara con la hoja de datos.
''', '''def corriente(voltaje, resistencia):
    return ...

comprueba(corriente(10, 2), 5.0)
if corriente(10, 2) is not ...:
    for voltios, (fuerza, amperios, vueltas) in HOJA_DE_DATOS.items():
        print(f"a {con_coma(voltios)} V: calculas {con_coma(corriente(voltios, 5 / 1.80), 2)} A | la hoja de datos dice {con_coma(amperios, 2)}")''', [
    '''    return voltaje / resistencia'''],
    "Voltaje entre resistencia.",
    "Con una sola medida, a 5 voltios, has acertado las otras dos. Eso es lo bueno de un modelo: se mide una vez y se predice lo demás.",
    titulo="La ley de Ohm"), md(r'''
## 4. De la corriente a la fuerza

### 4.1. Un cable, un imán

Si pasa corriente por un cable que está junto a un imán, el imán **lo empuja**. Eso es un motor: cable enrollado entre imanes, colocado para que el empujón lo haga girar. El doble de corriente, el doble de empujón:

$$\text{fuerza de giro} = 0{,}517 \cdot \text{corriente}$$

El 0,517 es de este motor (N·m por amperio) y viene en su hoja. Compruébalo: 0,517 × 1,80 = 0,93. Es el tope de P2.3.

De aquí sale un truco que usarás en la etapa 4: **si mides la corriente, sabes con qué fuerza aprietas**, sin ningún sensor de fuerza.

### 4.2. El motor se frena a sí mismo

Pero también funciona al revés: si mueves un cable junto a un imán, **aparece** voltaje. Es lo que hacen la dinamo de una bici y un molino de viento.

Así que un motor que gira hace las dos cosas a la vez: gasta electricidad y fabrica un poco, **en contra** de la que le llega. Se llama **contravoltaje**, y crece con la velocidad:

$$\text{corriente} = \frac{\text{voltaje} - 0{,}59 \cdot \text{velocidad}}{2{,}78}$$

Cuanto más corre, menos corriente entra y menos fuerza le queda. Hasta que el contravoltaje iguala a la pila, y ya no puede ir más deprisa.

El 0,59 sale también de la hoja: sin carga llega a 81 vueltas por minuto, que son 8,48 radianes por segundo, y 5 / 8,48 = 0,59.
'''), *turno('''
Escribe la fuerza máxima del motor según el voltaje y la velocidad, en radianes por segundo. Son las dos fórmulas de arriba, una detrás de otra: primero la corriente, después la fuerza.

La celda dibuja tus rectas para tres pilas. Los puntos son de la hoja de datos.
''', '''def fuerza_del_motor(voltaje, velocidad):
    amperios = ...
    return ...

comprueba(limpio(fuerza_del_motor(5, 0), 2), 0.93)
comprueba(limpio(fuerza_del_motor(5, 4), 2), 0.49)
if fuerza_del_motor(5, 0) is not ...:
    plt.figure(figsize=(7.5, 3.6))
    for (voltios, (fuerza, _, vueltas)), color in zip(HOJA_DE_DATOS.items(), [AZUL, VERDE, ROJO]):
        velocidades = np.linspace(0, vueltas * VUELTAS_A_RADIANES, 50)
        plt.plot(velocidades / VUELTAS_A_RADIANES, fuerza_del_motor(voltios, velocidades), color=color, linewidth=2, label=con_coma(voltios) + " voltios")
        plt.plot([0, vueltas], [fuerza, 0], "o", color=color, markersize=9)
    plt.xlabel("velocidad (vueltas por minuto)")
    plt.ylabel("fuerza de giro (N·m)")
    plt.legend()
    plt.show()''', [
    '''    amperios = (voltaje - 0.59 * velocidad) / 2.78''',
    '''    return 0.517 * amperios'''],
    "La corriente es `(voltaje - 0.59 * velocidad) / 2.78`. No olvides los paréntesis. Y la fuerza, `0.517 * amperios`.",
    "Las rectas pasan por los seis puntos, y solo has usado los de 5 voltios. Mucha fuerza parado, ninguna a toda velocidad, y en medio, una recta. Todos los motores de este tipo son así, del de un coche teledirigido al de un robot.",
    titulo="Fuerza y velocidad"), md('''
### 4.3. ¿Y se nota en la mano?

Le damos a la mano tres motores: el de cuento, el del tope de P2.3 y el que acabas de escribir, con su contravoltaje. Los tres giran el nudillo del índice 60 grados.
'''), code('''if fuerza_del_motor(5, 0) is not ...:
    plt.figure(figsize=(7.5, 3.4))
    for nombre, motor, color in [("de cuento", None, GRIS), ("con tope", lambda voltios, velocidad: np.full(16, 0.93), AZUL), ("de verdad", fuerza_del_motor, ROJO)]:
        angulos = girar_60_grados(motor)
        vueltas = np.diff(angulos).max() / 0.002 / 6
        plt.plot(np.arange(300) * 2, angulos, color=color, linewidth=2, label=nombre)
        print(f"{nombre:>9}: tarda {lo_que_tarda(angulos)} milésimas y llega a {con_coma(vueltas, 0)} vueltas por minuto")
    plt.xlabel("tiempo (milésimas)")
    plt.ylabel("ángulo del nudillo (grados)")
    plt.legend()
    plt.show()
else:
    print("Primero, el ejercicio anterior")'''), md('''
El motor de cuento se movía a una velocidad **imposible**. El de verdad tarda unas cuatro veces más. Para esta mano, el límite que manda no es la fuerza: es la **velocidad**.

Si un robot aprende en un simulador con motores de cuento, aprende gestos que en la realidad no puede hacer. Es una de las causas más tontas y más frecuentes de que algo funcione en pantalla y falle en la mesa.

> **Para recordar:** la corriente da la fuerza; el voltaje, la velocidad. Y no se puede tener el máximo de las dos a la vez.

**Buen sitio para parar.**
'''), md('''
## 5. La reductora: cambiar velocidad por fuerza

Un motor tan pequeño, por sí solo, gira rapidísimo y no tiene fuerza ni para levantar el dedo: al nudillo le hacen falta 0,077 N·m (P2.2), y él da 0,003. Por eso lleva delante una caja de engranajes, la **reductora**. La de este motor es de **288 a 1**: el motor da 288 vueltas para que el eje dé una.

Es la primera marcha de un coche, o el piñón grande de una bici: pedaleas mucho, avanzas poco, y subes cualquier cuesta. Lo que se pierde de velocidad se gana en fuerza.
'''), *turno('''
Escribe qué sale de una reductora: la fuerza se **multiplica** por la relación y la velocidad se **divide**.

La celda parte de lo que hace el motorcito de dentro y le pone distintas cajas. (Sin contar el roce de los engranajes.)
''', '''def tras_la_reductora(fuerza, velocidad, relacion):
    fuerza_fuera = ...
    velocidad_fuera = ...
    return fuerza_fuera, velocidad_fuera

comprueba(tras_la_reductora(2, 100, 10)[0], 20)
comprueba(tras_la_reductora(2, 100, 10)[1], 10.0)
if tras_la_reductora(2, 100, 10)[1] is not ...:
    dentro = 0.93 / 288, 81 * 288
    print(f"El motorcito de dentro: {con_coma(dentro[0], 4)} N·m y {con_coma(dentro[1], 0)} vueltas por minuto")
    for relacion in [1, 50, 288, 2000]:
        fuerza, vueltas = tras_la_reductora(*dentro, relacion)
        print(f"con una caja de {relacion:>4} a 1 | {con_coma(fuerza, 3):>6} N·m | {con_coma(vueltas):>7} vueltas por minuto | girar 60 grados le cuesta {con_coma(60 / 360 / vueltas * 60, 2)} segundos como poco")''', [
    '''    fuerza_fuera = fuerza * relacion''',
    '''    velocidad_fuera = velocidad / relacion'''],
    "Una multiplicación y una división, las dos con `relacion`.",
    "Con poca reductora la mano es rápida y floja; con mucha, forzuda y lentísima. Quien diseña el robot elige el punto medio, y ya no se puede cambiar por programa.",
    titulo="La primera marcha"), md('''
La reductora tiene su precio:

- **Roce.** Parte de la fuerza se pierde entre los dientes.
- **Cuesta moverla desde fuera.** Empujar el dedo es intentar mover el motor 288 veces más deprisa. La mano se vuelve menos sensible a lo que toca.
- **Holgura.** Entre diente y diente siempre queda un huequecito. Lo ves en el apartado 7.

Por eso algunos robots modernos usan motores grandes con reductoras muy pequeñas, de 6 o 10 a 1: gastan más, pero se dejan empujar y notan el contacto.
'''), md(r'''
## 6. Calor: lo caro es apretar quieto

### 6.1. ¿En qué se va la electricidad?

La **potencia** es la energía que se gasta cada segundo, en vatios (W), y se calcula multiplicando voltaje por corriente. Con el eje bloqueado a 5 voltios: 5 × 1,80 = **9 vatios**.

¿Y qué trabajo hace un motor bloqueado? Ninguno: no se mueve nada. Los 9 vatios se van **enteros en calor**, en un bicho de 23 gramos. Es como tener una bombilla encendida dentro.

Ese calor depende de la corriente **al cuadrado**:

$$\text{calor} = \text{resistencia} \cdot \text{corriente}^2$$

(Sale de juntar las dos fórmulas: potencia = voltaje · corriente, y voltaje = resistencia · corriente.)
'''), *turno('''
¿Cuántos vatios de calor da el motor cuando **aprieta quieto** con cierta fuerza? Primero, los amperios que necesita: la fuerza entre 0.517. Después, el calor.
''', '''def calor_apretando(fuerza):
    amperios = ...
    return ...

comprueba(limpio(calor_apretando(0.517), 2), 2.78)
if calor_apretando(0.517) is not ...:
    for fuerza in [0.1, 0.2, 0.4, 0.8, 0.93]:
        print(f"apretando con {con_coma(fuerza, 2)} N·m: {con_coma(calor_apretando(fuerza), 2)} vatios de calor")''', [
    '''    amperios = fuerza / 0.517''',
    '''    return 2.78 * amperios ** 2'''],
    "`fuerza / 0.517`, y luego `2.78 * amperios ** 2`.",
    "El **doble** de fuerza, el **cuádruple** de calor. Apretar lo justo no es solo delicadeza con el huevo: es lo que permite trabajar toda la jornada sin quemarse.",
    titulo="El calor de apretar"), md('''
### 6.2. Lo que quiere decir en la práctica

- Los 0,93 N·m son un máximo **momentáneo**. La propia hoja lo avisa. Una cuenta a ojo: si todo el calor de esos 9 vatios se quedara dentro, pasaría de 25 a 70 grados en unos dos minutos.
- **A 70 grados el motor puede apagarse solo**, para no quemarse. Y la mano suelta lo que tenga.
- Dieciséis motores a tope piden 29 amperios. La fuente de alimentación hay que elegirla pensando en eso. Lo harás en el tema 14.2.

> **Para recordar:** sostener también gasta. El doble de fuerza, cuatro veces más calor.
'''), md('''
## 7. Lo que ve la mano: el defecto que el sensor no nota

Vuelve al dibujo del apartado 2. El sensor mide **el eje del motor**. Lo que venga después, un tornillo flojo o una pieza de plástico que cede, no lo ve. El ojo, en cambio, mira **la yema**, al final de todo.

Imagina que entre el eje y el dedo hay 1,5 grados de juego hacia cada lado. Se llama **holgura**. El eje se mueve un poco y el dedo no se entera. Cuando el eje agota el juego, lo arrastra. Y al dar la vuelta, otra vez.
'''), *turno('''
Escribe dónde acaba el dedo. Se queda donde estaba, **salvo** que el eje lo arrastre: no puede alejarse de él más de `holgura` grados, ni por arriba ni por abajo. Es un `np.clip`, el recorte de P2.3: el dedo, recortado entre `eje - holgura` y `eje + holgura`.

La celda sube y baja el eje, y apunta en qué fila de la foto ve el ojo la yema.
''', '''def arrastrar(dedo, eje, holgura):
    return ...

comprueba(limpio(arrastrar(30.0, 31.0, 1.5)), 30.0)
comprueba(limpio(arrastrar(30.0, 35.0, 1.5)), 33.5)
if arrastrar(30.0, 31.0, 1.5) is not ...:
    dedo, subida, bajada = 28.5, [], []
    camino = list(range(30, 61, 2))
    for eje, diario in [(e, subida) for e in camino] + [(e, bajada) for e in camino[::-1]]:
        dedo = arrastrar(dedo, eje, 1.5)
        diario.append((eje, fila_de_la_yema(dedo)))
    plt.figure(figsize=(7.5, 3.6))
    plt.plot(*zip(*subida), "o-", color=ROJO, label="cerrando el dedo")
    plt.plot(*zip(*bajada), "o-", color=AZUL, label="abriéndolo")
    plt.gca().invert_yaxis()
    plt.xlabel("lo que dice el sensor del eje (grados)")
    plt.ylabel("fila en la que el ojo ve la yema")
    plt.legend()
    plt.show()
    a_los_44 = dict(subida)[44], dict(bajada)[44]
    print("El sensor dice 44 grados las dos veces. El ojo ve la yema en la fila", con_coma(a_los_44[0]), "al cerrar y en la", con_coma(a_los_44[1]), "al abrir")''', [
    '''    return np.clip(dedo, eje - holgura, eje + holgura)'''],
    "`np.clip(lo_que_recortas, minimo, maximo)`. Lo que recortas es `dedo`.",
    "El mismo número en el sensor y **dos sitios distintos** en la foto. Con el sensor solo, este defecto es invisible. El ojo lo ve. Es la primera vez en el curso que la vista sabe algo del cuerpo que el cuerpo no sabe de sí mismo.",
    titulo="La holgura"), md('''
Ahí tienes la razón de fondo por la que este curso le pone un ojo a la mano. Los sensores de las articulaciones dicen **dónde deberían estar** los dedos si todo encajara perfectamente. El ojo dice **dónde están**.

Un ingeniero juntaría los dos: el sensor, rápido y fino, para el control de cada milésima; y el ojo, lento y con ruido, para corregir de vez en cuando lo que el sensor no puede saber. Lo harás en los temas 3.9 y 4.2.
'''), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Creer que más voltaje da más fuerza sostenida | Se quema | La fuerza la da la corriente; el voltaje deja correr más |
| Usar el máximo de la hoja como si fuera el normal | Motores calientes que se apagan a media tarea | El máximo es para un instante |
| Olvidar los paréntesis en `(voltaje - contravoltaje) / resistencia` | La fuerza sale mal, y a veces negativa | Primero la resta |
| Mezclar vueltas por minuto y radianes por segundo | Todo falla unas 10 veces | 1 vuelta por minuto son 0,105 radianes por segundo |
| Fiarse solo del sensor del eje | La holgura no se ve | Mirar la yema |

## 9. Qué está simplificado

- **La recta fuerza-velocidad** es un modelo. En la hoja, la curva real se tuerce un poco, por el roce de los engranajes y porque la resistencia sube al calentarse.
- **El 0,59 y el 0,517** deberían ser iguales en un motor sin roces. La diferencia, un 12 %, da idea de lo que se pierde por el camino.
- **La holgura** de 1,5 grados es inventada, para que se vea. La hoja de datos no la da. Además, en la mano real el peso del dedo suele apoyarlo siempre del mismo lado del hueco, y se nota menos.
- **El motor por dentro no pesa nada** aquí. En realidad, la reductora hace que ese motorcito, visto desde el dedo, parezca muchísimo más pesado: su inercia se multiplica por 288 **al cuadrado**.
- **El ruido** de P2.3 lo sacábamos de una caja que da números casi siempre pequeños y rara vez grandes. Esa caja tiene nombre y forma de campana: es del tema 2.5.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P2.3. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `HOJA_DE_DATOS` | Los números del fabricante a 3,7, 5 y 6 voltios |
| `girar_60_grados(motor)` | En cada paso le pregunta a **tu** función la fuerza que queda a esa velocidad, y la pone como tope en `actuator_forcerange` |
| `lo_que_tarda(angulos)` | Hasta la última vez que está a más de 1,5 grados del final |
| `fila_de_la_yema(angulo)` | Coloca el dedo exacto, sin motores, y busca el centro del rojo en la foto |

| En las celdas | Qué es |
|---|---|
| `tras_la_reductora(*dentro, relacion)` | El asterisco reparte la pareja `dentro` en los dos primeros huecos |
| `camino[::-1]` | La lista, del revés |
| `dict(subida)[44]` | Convierte la lista de parejas en un diccionario y busca el 44 |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Voltaje | Lo que empuja la electricidad. Voltios |
| Corriente | La electricidad que pasa. Amperios |
| Resistencia | Lo que cuesta que pase. Ohmios |
| Contravoltaje | El voltaje que fabrica un motor al girar, en contra del que recibe |
| Reductora | Engranajes que cambian velocidad por fuerza |
| Potencia | Energía por segundo. Vatios |
| Holgura | El juego entre piezas que deberían ir juntas |

**Has terminado el tema 2.3.** Ya sabes en qué se diferencia un robot de su dibujo. **Sigue en P2.4**: vas a ponerle a la mano un ojo propio, y a calcular en qué píxel caerá cada yema antes de mirar.
''')]
