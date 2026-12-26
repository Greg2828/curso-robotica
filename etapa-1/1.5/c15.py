"""El cuaderno C1.5: oscilar, frenar y no explotar. Lo monta generar_cuadernos.py."""
from comun import CARRIL, CUBO, DE_LADO, MUELLE, MUNDOS, PENDULO
from cuaderno import CORRECTOR, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
def sombra_de_una_rueda():
    """El cubo del muelle y, encima, la sombra de un punto que da vueltas a 10 radianes por segundo."""
    diario = soltar_muelle(50, 0, segundos=1.5)
    plt.figure(figsize=(8, 3.6))
    plt.plot(diario[:, 0], diario[:, 1] * 100, color=GRIS, linewidth=7, alpha=0.5, label="el cubo del muelle, en MuJoCo")
    plt.plot(diario[:, 0], -30 * np.cos(10 * diario[:, 0]), color=ROJO, linewidth=1.6, label="−30 × coseno(10 × tiempo)")
    plt.xlabel("tiempo (segundos)")
    plt.ylabel("posición (cm)")
    plt.legend(loc="upper right", bbox_to_anchor=(1, 1.22), ncol=2)
    plt.show()

def cubo_en_muelle(semilla):
    """Abre el mundo del muelle, sin freno, con un cubo de masa secreta apartado 30 cm."""
    masa = float(np.random.default_rng(semilla).uniform(0.2, 2))
    abrir(mundo_con(50, 0, masa), regla=False)
    datos.joint("cubo").qpos[0] = -0.3
    return masa

def cronometrar_mirando():
    """Mira el cubo cada centésima y cronometra un vaivén: lo que pasa entre un cruce por el centro y el segundo siguiente."""
    cruces, antes = [], columna()
    while len(cruces) < 3:
        mujoco.mj_step(modelo, datos, nstep=5)
        ahora = columna()
        if (antes - 239.5) * (ahora - 239.5) < 0:                  # ha cambiado de lado entre una foto y la siguiente
            cruces.append(datos.time - 0.01 * abs(ahora - 239.5) / abs(ahora - antes))
        antes = ahora
    return cruces[2] - cruces[0]

def simular(un_paso, muelle=50, freno=0, masa=0.5, paso=0.002, segundos=6):
    """Tu simulador: pregunta la fuerza, saca la aceleración y da un paso con tu función. Empieza a 30 cm de la meta."""
    posicion, velocidad, camino = -0.3, 0, []
    for _ in range(round(segundos / paso)):
        camino.append(posicion)
        aceleracion = (muelle * (0 - posicion) - freno * velocidad) / masa
        posicion, velocidad = un_paso(posicion, velocidad, aceleracion, paso)
    return np.array(camino)

def menor_freno_sin_rebote(muelle, masa, perdona):
    """Prueba frenos de décima en décima y devuelve el primero que se pasa menos de esos milímetros."""
    for freno in np.arange(0.1, 80, 0.1):
        if probar_freno(round(float(freno), 1), muelle, masa)[0] < perdona:
            return float(freno)

GIRO = modelo.joint("if_mcp").dofadr[0]

def golpe_con_retraso(milesimas, freno=0.08):
    """El índice recibe la orden 60 de golpe. Le quitamos el freno del motor y frenamos nosotros, con la velocidad
    que llevaba hace esas milésimas. Devuelve el ángulo en cada paso, durante medio segundo."""
    mirar_de_lado()                                                # vuelve al mundo de la mano
    de_fabrica = float(modelo.dof_damping[GIRO])
    modelo.dof_damping[GIRO] = 0
    mujoco.mj_resetData(modelo, datos)
    dejar_pasar(0.5)
    ordenar("indice", 60)
    atras = round(milesimas / 2)
    velocidades, angulos = [0.0] * (atras + 1), []
    for _ in range(250):
        velocidades.append(float(datos.qvel[GIRO]))
        datos.qfrc_applied[GIRO] = -freno * velocidades[-1 - atras]
        mujoco.mj_step(modelo, datos)
        angulos.append(angulo_real("indice"))
    datos.qfrc_applied[GIRO] = 0
    modelo.dof_damping[GIRO] = de_fabrica
    return np.array(angulos)

print("Taller listo.")
'''

C = [md(r'''
# C1.5 · Oscilar, frenar y no explotar

**Etapa 1, un mundo con física. Cuaderno de ciencia.** Acompaña a P1.5, donde el dedo dejó de rebotar. Con este acaba la etapa.

## Qué vas a entender hoy

1. Por qué un muelle dibuja **la misma onda** que una rueda, y cómo pesar algo con un muelle y un cronómetro.
2. Por qué a veces un simulador **explota**, y cómo evitarlo. Te pasará, y sabrás qué hacer.
3. La **fórmula del freno justo**, sin tener que probar.
4. Por qué un robot no puede frenar con los ojos, aunque vea de maravilla.

Hay cinco «✏ Tu turno». Calcula una hora y tres cuartos; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("¿Qué mira el muelle y qué mira el freno?", "El muelle, dónde estás: rigidez × lo que falta para la meta. El freno, lo deprisa que vas: tira en contra de la velocidad."),
    ("¿Cuál es la derivada del seno? ¿Y la del coseno?", "La del seno es el coseno. La del coseno, menos el seno. En radianes."),
    ("Para simular, ¿qué se calcula antes: la velocidad nueva o la posición nueva?", "La velocidad, y con ella la posición. En C1.2 quedó pendiente el porqué. Hoy lo verás."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + MUNDOS + CUBO + CARRIL + PENDULO + DE_LADO + MUELLE + CORRECTOR + EXTRA, True), md('''
## 2. Verlo: un muelle es una rueda disfrazada

En gris, el cubo del muelle, sin freno, tal como lo mueve MuJoCo. En rojo, algo que no tiene nada que ver: un coseno, es decir, la sombra de un punto que da vueltas.
'''), code('sombra_de_una_rueda()'), md(r'''
**Qué acabas de ver.** Coinciden. El cubo no gira, y aun así se mueve **exactamente** como la sombra de algo que gira a 10 radianes por segundo.

Quedan dos preguntas: por qué un coseno, y de dónde sale ese 10.
'''), md(r'''
## 3. El ritmo de un muelle

### 3.1. Por qué un coseno

La segunda ley dice que la aceleración es la fuerza entre la masa. Con un muelle sin freno y la meta en 0:

$$a = -\frac{k}{m} \cdot x$$

donde $k$ es la rigidez, $m$ la masa y $x$ la posición. Léelo en palabras: **la aceleración es la propia posición, cambiada de signo** y multiplicada por un número.

La aceleración es la derivada de la derivada de la posición (C1.1). Así que buscamos una función que, al derivarla **dos veces**, dé ella misma cambiada de signo. Mira la tabla de C1.4:

$$\cos \;\xrightarrow{\text{derivar}}\; -\sin \;\xrightarrow{\text{derivar}}\; -\cos$$

Ahí está. El coseno y el seno son las funciones que hacen eso, y por eso **todo lo que tira hacia un centro oscila en forma de onda**: muelles, péndulos en balanceos cortos, cuerdas de guitarra, edificios con viento.

### 3.2. De dónde sale el 10

De $k / m$. En nuestro cubo, $50 / 0{,}5 = 100$, y su raíz es **10**. Hace falta la raíz porque se deriva dos veces, y en cada una sale un 10 a multiplicar: 10 × 10 = 100. A ese número lo llaman $\omega$ (se lee «omega»):

$$\omega = \sqrt{\frac{k}{m}} \qquad\qquad T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{m}{k}}$$

$T$ es el **periodo**: una vuelta entera son $2\pi$ radianes, y a $\omega$ radianes por segundo se tarda eso. Más masa, más lento. Más rigidez, más rápido.

Fíjate en lo que **no** aparece: cuánto lo has apartado. Lo sueltes a 1 centímetro o a 30, tarda lo mismo.
'''), *turno('''
Escribe el periodo. La celda lo compara con lo que tardan tres cubos en el simulador.
''', '''def periodo(muelle, masa):
    return ...

comprueba(limpio(periodo(50, 0.5)), 0.628)
if limpio(periodo(50, 0.5)) == 0.628:
    for muelle, masa in [(50, 0.5), (50, 2), (200, 0.5)]:
        diario = soltar_muelle(muelle, 0, masa)
        cruces = diario[1:][(diario[:-1, 1] < 0) & (diario[1:, 1] >= 0), 0]
        print(f"muelle {muelle:>3}, masa {con_coma(masa)} kg | fórmula: {con_coma(periodo(muelle, masa), 3)} s | simulador: {con_coma(cruces[1] - cruces[0], 3)} s")''', [
    '''    return 2 * np.pi * np.sqrt(masa / muelle)'''],
    "Dos por `np.pi` por la raíz, `np.sqrt(...)`, de la masa entre el muelle.",
    "Con el cuádruple de masa tarda el **doble**, como el péndulo cuatro veces más largo. Con el cuádruple de rigidez, la mitad.",
    titulo="El periodo"), *turno('''
En P1.3 la mano pesó cubos empujándolos con una fuerza **conocida**. Hay otra manera: atarlos a un muelle conocido y **cronometrar**. Despejada, la masa es $k \\cdot (T / 2\\pi)^2$.

Escríbela. El ojo mirará tres cubos que no conoce mientras van y vienen.
''', '''def masa_por_el_ritmo(muelle, tiempo):
    return ...

comprueba(limpio(masa_por_el_ritmo(50, 0.6283)), 0.5)
if limpio(masa_por_el_ritmo(50, 0.6283)) == 0.5:
    for semilla in [1, 2, 3]:
        de_verdad = cubo_en_muelle(semilla)
        visto = cronometrar_mirando()
        print(f"va y viene en {con_coma(visto, 3)} s | la mano cree que tiene {con_coma(masa_por_el_ritmo(50, visto) * 1000, 0):>4} gramos | tiene {con_coma(de_verdad * 1000, 0):>4}")''', [
    '''    return muelle * (tiempo / (2 * np.pi)) ** 2'''],
    "Se parece al largo del péndulo de un segundo, en C1.4. Cuidado con los paréntesis del `2 * np.pi`.",
    "El ojo no ha tenido que medir **cuánto** se mueve, solo **cuándo** pasa por el centro. Contar tiempo es más fácil que medir distancias, y por eso sale tan bien. Así se pesaban los astronautas en las primeras estaciones espaciales: sentados en una silla con muelles.",
    titulo="Pesar con un cronómetro"), md(r'''
## 4. Cuando el simulador explota

### 4.1. Dar un paso

En C1.2 dejamos una frase a medias: que calcular primero la velocidad y después la posición «aguanta mucho mejor los muelles sin explotar». Vamos a verlo.
'''), *turno('''
De memoria, sin mirar P1.2: escribe un paso de simulación. Primero la **velocidad** nueva, con la aceleración; después la **posición** nueva, con la velocidad que acabas de calcular.
''', '''def un_paso(posicion, velocidad, aceleracion, paso):
    velocidad = ...
    posicion = ...
    return [posicion, velocidad]

comprueba(limpio(np.array(un_paso(1, 2, 3, 0.1))), [1.23, 2.3])
if limpio(np.array(un_paso(1, 2, 3, 0.1))) == [1.23, 2.3]:
    def al_reves(posicion, velocidad, aceleracion, paso):
        return [posicion + velocidad * paso, velocidad + aceleracion * paso]

    plt.figure(figsize=(8, 3.6))
    tiempo = np.arange(3000) * 0.002
    plt.plot(tiempo, simular(al_reves) * 100, color=AZUL, linewidth=1.2, label="primero la posición")
    plt.plot(tiempo, simular(un_paso) * 100, color=ROJO, linewidth=1.8, label="primero la velocidad (el tuyo)")
    plt.xlabel("tiempo (segundos)")
    plt.ylabel("posición (cm)")
    plt.legend(loc="upper right", bbox_to_anchor=(1, 1.2), ncol=2)
    plt.show()''', [
    '''    velocidad = velocidad + aceleracion * paso''',
    '''    posicion = posicion + velocidad * paso'''],
    "Las dos tienen la misma forma: lo que había, más lo que cambia por segundo, multiplicado por el paso.",
    "El mismo muelle, sin freno. Con la velocidad primero, siempre llega a 30 centímetros, como debe. Al revés, cada vaivén es **un poco más grande** que el anterior: 54 centímetros a los 6 segundos. Nadie lo empuja; el movimiento sale de la nada, de las cuentas mal hechas.",
    titulo="Un paso, de memoria"), md(r'''
### 4.2. Pasos demasiado largos

Tu orden aguanta, pero no lo aguanta todo. La celda simula el mismo muelle con pasos cada vez más largos y mira lo más lejos que llega el cubo. Debería llegar siempre a 30 centímetros:
'''), code('''if limpio(np.array(un_paso(1, 2, 3, 0.1))) == [1.23, 2.3]:
    print("paso (s) | lo más lejos que llega (cm)")
    for paso in [0.002, 0.02, 0.1, 0.19, 0.21]:
        lejos = np.abs(simular(un_paso, paso=paso)).max() * 100
        print(f"{con_coma(paso, 3):>8} | {con_coma(lejos, 0) if lejos < 1e6 else '¡explota! Más de ' + con_coma(lejos / 1e5, 0) + ' kilómetros'}")
    print()
    print("Con paso 0,21, las primeras posiciones, en cm:", (simular(un_paso, paso=0.21)[:9] * 100).round().astype(int).tolist())
else:
    print("Primero, el ejercicio anterior")'''), md(r'''
Mira la última fila: el cubo salta de un lado al otro de la meta, **cada vez más lejos**. Es fácil de entender. El muelle dice «hacia la meta, y con fuerza». El simulador obedece durante 21 centésimas seguidas **sin volver a mirar**, se pasa de largo y aparece al otro lado, más lejos que antes. Ahora el tirón es mayor. Y vuelta a empezar.

El límite tiene una fórmula muy corta: el paso no puede llegar a $2 / \omega$. Aquí, $2 / 10 = 0{,}2$ segundos. Con 0,19 ya llega el triple de lejos de lo que debe; con 0,21, explota.

**Cuanto más rígido es el muelle, más corto tiene que ser el paso.** Y en un simulador, los contactos son como muelles durísimos: por eso MuJoCo da pasos de 2 milésimas, y no de 20.

> **Para recordar:** si algo sale despedido sin razón en una simulación, sospecha del paso. Prueba con la mitad.

**Buen sitio para parar.**
'''), md(r'''
## 5. La fórmula del freno justo

### 5.1. Tres maneras de llegar

| Nombre | Qué hace |
|---|---|
| **Subamortiguado** | Le falta freno: se pasa y rebota |
| **Crítico** | El justo: lo más rápido posible sin pasarse |
| **Sobreamortiguado** | Le sobra: no se pasa, pero se arrastra |

El crítico se puede calcular, sin probar nada:

$$c = 2\sqrt{k \cdot m}$$

De dónde sale exigiría unas matemáticas que no nos hacen falta. Lo que sí podemos hacer es comprobarla.
'''), *turno('''
Escribe la fórmula. La celda la compara con el freno que se encuentra **probando de décima en décima**, primero perdonando que se pase 1 milímetro, como en P1.5, y después perdonando solo una centésima de milímetro.
''', '''def freno_justo(muelle, masa):
    return ...

comprueba(limpio(freno_justo(50, 0.5)), 10.0)
if limpio(freno_justo(50, 0.5)) == 10:
    print("muelle | masa (kg) | probando, 1 mm | probando, 0,01 mm | fórmula")
    for muelle, masa in [(50, 0.5), (200, 0.5), (50, 2)]:
        print(f"{muelle:>6} | {con_coma(masa):>9} | {con_coma(menor_freno_sin_rebote(muelle, masa, 1)):>14} | {con_coma(menor_freno_sin_rebote(muelle, masa, 0.01)):>17} | {con_coma(freno_justo(muelle, masa)):>7}")''', [
    '''    return 2 * np.sqrt(muelle * masa)'''],
    "Dos por la raíz de muelle por masa.",
    "Cuanto menos perdonas, más se acerca a la fórmula, que es la que no se pasa **nada**. En la práctica se suele poner un poco menos de freno que el crítico: a cambio de pasarse un pelo, llega antes.",
    titulo="Sin probar"), md(r'''
### 5.2. Lo que cuenta la fórmula

Con **cuatro veces** más masa hace falta el **doble** de freno. Es lo que notó la mano con el dedal: el de siempre se quedaba corto.

Y también dice algo útil para cuando diseñes un robot: si quieres que un dedo sea **más enérgico** y le subes la rigidez, tienes que subirle también el freno, o empezará a temblar. Los dos números van juntos.
'''), md(r'''
## 6. Lo que ve la mano: no se puede frenar con los ojos

### 6.1. El freno necesita saber la velocidad **ahora**

En P1.5 el freno iba dentro del motor. ¿Y si frenara la mano, mirando? Ve la yema, calcula lo deprisa que va y ordena la fuerza contraria. Hay un problema: entre que se hace la foto, se busca la yema y se da la orden, **pasa un tiempo**. Cuando la fuerza llega, la velocidad ya es otra.
'''), *turno('''
Una cámara normal hace **30 fotos por segundo**. ¿Cuántas **milésimas** pasan entre una foto y la siguiente? Redondea a un número entero.

La celda le quita el freno al motor del índice y frena desde fuera, con la velocidad de hace unas milésimas. El último caso es el de tu cámara.
''', '''retraso = ...
comprueba(retraso, 33)
if retraso == 33:
    figura, cuadros = plt.subplots(1, 4, figsize=(13, 3.1), sharey=True)
    for cuadro, milesimas in zip(cuadros, [0, 10, 14, retraso]):
        angulos = golpe_con_retraso(milesimas)
        cuadro.plot(np.arange(250) * 2, angulos, color=ROJO if angulos.max() > 100 else VERDE, linewidth=1.6)
        cuadro.axhline(60, color=GRIS, linewidth=1, linestyle="--")
        cuadro.set_title(f"retraso: {milesimas} milésimas")
        cuadro.set_xlabel("tiempo (milésimas)")
        cuadro.set_ylim(-60, 200)
    cuadros[0].set_ylabel("ángulo del índice (grados)")
    plt.show()''', [
    '''retraso = round(1000 / 30)'''],
    "Un segundo son 1000 milésimas, a repartir entre 30 fotos.",
    "Con 10 milésimas de retraso, llega, aunque ya tiembla un poco. Con 14, cada vaivén es mayor que el anterior, y el dedo se vuelve loco. Y con las 33 de una cámara normal, sin contar siquiera lo que se tarda en buscar la yema, no hay nada que hacer.",
    titulo="Frenar con los ojos"), md(r'''
### 6.2. Por qué un freno que llega tarde empuja

El dedo va hacia arriba, y el freno tira hacia abajo. Bien. El dedo rebota y ya va hacia abajo; pero el freno, que vive en el pasado, **sigue tirando hacia abajo**. Ahora no frena: **empuja**. Y en cada vaivén empuja un poco más.

Es la misma historia del simulador que explota: actuar durante demasiado tiempo sin volver a mirar.

### 6.3. Dos velocidades

La solución es la que usa casi cualquier robot, y también tu cuerpo:

| | Quién lo hace | Cada cuánto | Qué decide |
|---|---|---|---|
| **Por dentro** | El motor, con su propio sensor | Mil veces por segundo, o más | El muelle y el freno |
| **Por fuera** | El ojo y el cerebro | Unas decenas de veces por segundo | **Dónde poner la meta** |

El ojo no frena: elige a dónde ir. Del temblor se encarga alguien más rápido y más tonto. Tú funcionas igual: si resbalas, tus reflejos te sujetan **antes** de que te des cuenta, porque la señal ni siquiera pasa por la parte del cerebro que ve. Corregir algo con la vista te cuesta unas dos décimas de segundo.

> **Para recordar:** los ojos ponen la meta; el motor pone el freno.
'''), md(r'''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Poner más freno «por si acaso» | El dedo se arrastra | Hay un punto justo: $2\sqrt{k \cdot m}$ |
| Subir la rigidez sin subir el freno | Tiembla | Van juntos |
| Medio periodo en vez de uno entero | La masa sale cuatro veces menor | Entre dos pasos por el centro hay **medio** vaivén: cuenta hasta el segundo siguiente |
| Paso demasiado largo | La simulación explota | Menos de $2 / \omega$, y mejor mucho menos |
| Creer que explota porque «MuJoCo falla» | | Suele ser un muelle muy duro para ese paso |
| Frenar con un dato viejo | Rebota **más** | El freno necesita la velocidad de ahora |

## 8. Qué está simplificado

- **El freno real no es tan limpio.** El de hoy crece con la velocidad, como mover la mano dentro del agua. En una bisagra de verdad hay además un roce que no depende de lo deprisa que vas. Se verá en el 4.4.
- **La fórmula del freno justo** es para un cuerpo solo, que va en línea recta. En un dedo, la «masa» depende de cómo estén las demás articulaciones. Lo tratará el tema 8.4.
- **En el experimento del retraso** la velocidad la hemos leído del simulador. Sacada de las fotos sería peor todavía: ya viste en C1.1 cómo tiembla.
- **MuJoCo** usa además un truco para que los frenos no exploten: calcula la velocidad nueva contando ya con lo que el freno va a hacer. Por eso tu simulador y el suyo se separan un par de milímetros cuando hay freno.
- **Los reflejos** son bastante más listos que un muelle con freno. La comparación vale para la rapidez, no para lo demás.
'''), md(r'''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques de los mundos son los de P1.5. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `sombra_de_una_rueda()` | El dibujo del apartado 2 |
| `cubo_en_muelle(semilla)` | Un cubo de masa al azar, entre 200 gramos y 2 kilos, atado a un muelle de rigidez 50 |
| `cronometrar_mirando()` | Una foto cada centésima. Cuando el cubo cambia de lado, calcula en qué momento **entre las dos fotos** cruzó, con la interpolación de C0.5 |
| `simular(un_paso, ...)` | El bucle de siempre, con tu función dentro |
| `menor_freno_sin_rebote(...)` | Prueba 0,1, 0,2, 0,3… hasta que deja de pasarse |
| `golpe_con_retraso(milesimas)` | Quita el freno al nudillo, guarda las velocidades en una lista y aplica la de hace un rato con `qfrc_applied` |

| En las celdas | Qué es |
|---|---|
| `diario[1:][(diario[:-1, 1] < 0) & (diario[1:, 1] >= 0), 0]` | Los momentos en que la posición pasa de negativa a positiva: compara cada fila con la siguiente |
| `velocidades[-1 - atras]` | Contando desde el final de la lista: la de hace `atras` pasos |
'''), md(r'''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| $\omega$ (omega) | Lo deprisa que oscila algo, en radianes por segundo: $\sqrt{k / m}$ |
| Freno crítico | El que llega antes sin pasarse: $2\sqrt{k \cdot m}$ |
| Subamortiguado, sobreamortiguado | Con menos freno que el crítico; con más |
| Inestable | Que en cada vuelta se aleja más, en vez de acercarse |
| Retraso o latencia | Lo que pasa entre ver algo y poder actuar |

## Has terminado la etapa 1

Mira lo que has juntado en cinco temas:

| Tema | Lo que aprendiste tú | Lo que aprendió la mano |
|---|---|---|
| 1.1 | Velocidad y derivada | Que una foto no enseña el movimiento, y dos sí |
| 1.2 | La integral, y escribir un simulador | A imaginar lo que va a pasar |
| 1.3 | Fuerza, masa y las leyes de Newton | A pesar mirando |
| 1.4 | Seno, coseno y radianes | Dónde tiene un nudillo que no ha visto nunca |
| 1.5 | Muelle, freno y estabilidad | A quitarse un temblor |

Todo lo ha hecho **la cámara con la física**: mirar, y saber qué se está mirando.

**Sigue en la etapa 2: el robot por dentro.** Un dedo ya lo dominas. Quedan quince motores más, un ojo que hay que colocar en su sitio y una mano entera que mover a la vez.
''')]
