"""El cuaderno C10.2: por qué los errores se acumulan al copiar: perderse o volver, cuánto queda del error, el coche y el maestro perfecto, y el temblor. Lo monta generar_cuadernos.py."""
from comun3 import HECHO
from cuaderno import CORRECTOR, code, md, recuerda, turno

ARRANQUE = '''
#@title 1. Preparar el taller  { display-mode: "form" }
import matplotlib.pyplot as plt
import numpy as np

AZUL, ROJO, GRIS, VERDE = "#2a78d6", "#d32020", "#87929c", "#2e8b57"

def con_coma(numero, decimales=1):
    texto = f"{numero:.{decimales}f}"
    if float(texto) == 0:
        texto = f"{0:.{decimales}f}"
    return texto.replace(".", ",")
'''

COCHE = '''
# --- La carretera: en cada instante gira un poco, a un lado o al otro ---
def carretera(pasos, semilla):
    """Cuánto gira la carretera en cada instante. Curvas suaves, a los dos lados."""
    donde = np.arange(pasos) / 12
    corre = np.random.default_rng(semilla).uniform(0, 6)
    return 0.3 * np.sin(donde + corre) + 0.2 * np.sin(2.3 * donde + 2 * corre)

def aprende(curva, desvio, volante):
    """Los dos números que mejor copian al maestro: cuánto caso hacer a la curva, y cuánto al desvío (mínimos cuadrados, P3.3)."""
    return np.linalg.lstsq(np.column_stack([curva, desvio]), volante, rcond=None)[0]

print("Taller listo.")
'''

C = [md(r'''
# C10.2 · El error que se multiplica

**Etapa 10, aprende mirando. Cuaderno de ciencia.** Acompaña a P10.2.

## Qué vas a entender hoy

En P10.2 una red se equivocaba 2 milímetros en el examen de papel, y no conseguía acabar la tarea. ¿Cómo puede un error tan pequeño hacer tanto daño?

Hoy lo entiendes sin mano y sin red. Con un caminante, un número y un coche:

1. Por qué no es lo mismo **equivocarse** que **perderse**.
2. El número que decide si un error se apaga o explota.
3. Por qué un maestro perfecto enseña mal.
4. Un truco de una línea que arregla mucho de lo que fallaba en P10.2, y hasta dónde llega.

Es una de las ideas más importantes de la etapa. Los cuatro temas que vienen son cuatro maneras de defenderse de esto.

Hay cuatro «✏ Tu turno». Calcula una hora. Todas las celdas son instantáneas.
'''), recuerda([
    ("Si cada paso sale bien 99 veces de cada 100, ¿cada cuánto salen bien diez pasos seguidos?", "Se multiplica: 0,99 diez veces. Unas 90 de cada 100 (C8.5)."),
    ("¿Dónde pregunta el examen de papel?", "En los sitios donde estuvo el experto (P10.2)."),
    ("¿Qué les pasaba a los intentos que se alejaban más de 3 centímetros de lo conocido?", "Que ninguno acababa bien (P10.2)."),
]), md('''
## 1. Preparar el taller
'''), code(ARRANQUE.strip("\n") + "\n" + HECHO + CORRECTOR + COCHE, True), md('''
## 2. Equivocarse y perderse

Dos caminantes van por el monte con niebla. Los dos se despistan igual de poco: en cada paso, 1 de cada 100 veces, pisan fuera del sendero.

- **El primero vuelve.** Pisa mal, lo nota, y al paso siguiente está otra vez en el sendero.
- **El segundo se pierde.** En cuanto pisa mal una vez, ya no encuentra el sendero. Todos los pasos que quedan los da fuera.

En el examen de papel los dos sacan la misma nota: 99 de cada 100. Contemos los pasos malos de cada uno.
'''), *turno('''
`despistes` es una lista de síes y noes, uno por paso: `[no, no, sí, no, no]`. El primero da 1 paso malo. El segundo da 3: el del despiste y los dos que quedaban.
`desde` es el sitio del primer despiste, que en el ejemplo es el 2 (se cuenta desde cero). ¿Cuántos pasos malos da el que se pierde? Todos los que hay menos los que dio bien: `len(despistes) - desde`.
''', '''def malos_si_se_pierde(despistes):
    if not despistes.any():
        return 0
    desde = despistes.argmax()                                 # el sitio del primer sí
    return ...

prueba = np.array([False, False, True, False, False])
comprueba(respuesta_de(malos_si_se_pierde, prueba) if hecho(malos_si_se_pierde, prueba) else Ellipsis, 3)
if hecho(malos_si_se_pierde, prueba):
    azar = np.random.default_rng(1)
    largos, vuelve, se_pierde = [10, 20, 40, 80], [], []
    print("pasos    el que vuelve    el que se pierde")
    for pasos in largos:
        paseos = azar.random((20000, pasos)) < 0.01            # veinte mil paseos de cada
        vuelve.append(paseos.sum(axis=1).mean())
        se_pierde.append(np.mean([malos_si_se_pierde(paseo) for paseo in paseos]))
        print(f"{pasos:>5} {con_coma(vuelve[-1]):>12} malos {con_coma(se_pierde[-1]):>13} malos")
    plt.figure(figsize=(5.6, 3.6))
    plt.plot(largos, vuelve, "o-", color=AZUL, label="el que vuelve")
    plt.plot(largos, se_pierde, "o-", color=ROJO, label="el que se pierde")
    plt.xlabel("pasos del camino")
    plt.ylabel("pasos malos, de media")
    plt.legend()
    plt.show()''', [
    '''    return len(despistes) - desde'''],
    "`len(despistes) - desde`.",
    """Mira qué pasa al **doblar** el camino. El que vuelve da el doble de pasos malos. El que se pierde, casi **cuatro veces** más.

¿Por qué cuatro? Porque se juntan dos cosas. En un camino el doble de largo hay el doble de ocasiones de despistarse. Y además, cuando te despistas, te queda el doble de camino por hacer mal. Dos por dos. Se dice que crece **con el cuadrado** del largo, como el área de una baldosa al doblar su lado.

Esto lo demostraron con todas las letras Stéphane Ross y Drew Bagnell en 2010, justo para los robots que copian. La red de P10.2 es el segundo caminante.""",
    titulo="Los pasos malos"), md('''
## 3. ¿Cuánto queda del error?

Perderse del todo a la primera es una exageración. En la vida real uno se desvía un poco, y luego un poco más, o un poco menos. ¿De qué depende?

Imagina que en cada paso pasan dos cosas. Del desvío que ya llevabas **queda una parte**. Y se añade un milímetro de fallo nuevo.

Si queda 0,6, es que en cada paso corriges casi la mitad. Si queda 1, no corriges nada: arrastras el desvío entero. Y si queda 1,3, es que lo que haces estando desviado te desvía más.
'''), *turno('''
Del desvío que llevas queda una parte (se multiplica), y se suma 1: `queda * desvio + 1`.
''', '''def siguiente(desvio, queda):
    return ...

comprueba(numeros((respuesta_de(siguiente, 10.0, 0.6),)) if hecho(siguiente, 10.0, 0.6) else Ellipsis, [7.0])
if hecho(siguiente, 10.0, 0.6):
    plt.figure(figsize=(5.6, 3.6))
    for queda, color in [(0.6, AZUL), (1.0, GRIS), (1.3, ROJO)]:
        desvios = [0.0]
        for paso in range(30):
            desvios.append(siguiente(desvios[-1], queda))
        print(f"si queda {con_coma(queda)}:  a los 5 pasos {con_coma(desvios[5]):>5} mm   a los 15, {con_coma(desvios[15]):>6} mm   a los 30, {con_coma(desvios[30]):>7} mm")
        plt.plot(desvios, color=color, label=f"queda {con_coma(queda)}")
    plt.ylim(0, 60)
    plt.xlabel("pasos")
    plt.ylabel("desvío (mm)")
    plt.legend()
    plt.show()''', [
    '''    return queda * desvio + 1'''],
    "`queda * desvio + 1`.",
    """El mismo fallo de un milímetro por paso, y tres vidas distintas:

- **Queda 0,6.** Sube hasta dos milímetros y medio, y ahí se planta. Puedes andar mil pasos.
- **Queda 1.** Suma y sigue: treinta pasos, treinta milímetros.
- **Queda 1,3.** Cada paso lo multiplica. A los treinta son casi nueve metros.

Todo depende de si ese número está por debajo o por encima de **uno**. Y ese número no sale en el examen de papel, que solo mide el milímetro.""",
    titulo="El número que decide"), md('''
Se puede medir en una red de verdad. Cogimos las de P10.2, y en cada instante del maestro les mentimos: «tu mano está 20 milímetros más allá». Si la orden que dan se mueve también 20, es que no corrigen nada. Con dos de las redes del maestro constante, de esos 20 quedaban 15 y 18 de media. Pero en uno de cada diez sitios quedaban **más de 40**. Ahí, un desvío se dobla en una décima de segundo.

## 4. El maestro perfecto

¿Por qué no corrige la red? Porque nadie le enseñó. Vamos a verlo con un coche, que es más sencillo que una mano.

La carretera gira un poco en cada instante. El conductor ve dos números: la **curva** que viene y su **desvío**, cuántos metros está fuera del centro. Y decide cuánto mover el volante. Hay dos maestros:

- **El perfecto.** Gira exactamente lo que pide la curva. Su desvío es **siempre cero**.
- **El normalito.** Le tiembla el pulso, se tuerce un poco, y entonces corrige.

El alumno es muy simple: solo aprende dos números, cuánto caso hacer a la curva y cuánto al desvío.
'''), *turno('''
Falta mover el coche. El desvío nuevo es el que llevaba, más lo que mueve el volante, menos lo que gira la carretera, más el viento:
`desvio + volante - curva + viento`.
''', '''def mueve(desvio, volante, curva, viento):
    return ...

def conduce(conductor, curvas, semilla, soplo=0.05):
    """Un viaje. `conductor` mira la curva y el desvío, y dice cuánto mover el volante. Devuelve los desvíos y los volantes."""
    azar, desvios, volantes = np.random.default_rng(semilla), [0.0], []
    for curva in curvas:
        volantes.append(conductor(curva, desvios[-1]))
        desvios.append(mueve(desvios[-1], volantes[-1], curva, azar.normal(0, soplo)))
    return np.array(desvios[:-1]), np.array(volantes)

bien_hecho = hecho(mueve, 1.0, 0.5, 0.2, 0.1)
comprueba(numeros((respuesta_de(mueve, 1.0, 0.5, 0.2, 0.1),)) if bien_hecho else Ellipsis, [1.4])
if bien_hecho:
    pulso = np.random.default_rng(5)
    MAESTROS = {"el perfecto": (lambda curva, desvio: curva, 0.0),                                             # con él no sopla el viento: por eso no se desvía
                "el normalito": (lambda curva, desvio: curva - 0.5 * desvio + pulso.normal(0, 0.05), 0.05)}
    curvas, otras = carretera(600, 1), carretera(600, 2)
    ALUMNOS, fuera = {}, {}
    print("maestro         caso a la curva   caso al desvío   falla en papel   viajes sin salirse")
    for nombre, (maestro, soplo) in MAESTROS.items():
        desvio, volante = conduce(maestro, curvas, 3, soplo)
        a, b = ALUMNOS[nombre] = aprende(curvas, desvio, volante)
        papel = np.abs(a * curvas + b * desvio - volante).mean()
        viajes = [conduce(lambda curva, desvio: a * curva + b * desvio, otras, 100 + n)[0] for n in range(50)]
        fuera[nombre] = viajes
        print(f"{nombre:<14} {con_coma(a, 2):>12} {con_coma(b, 2):>16} {con_coma(100 * papel):>13} cm {sum(np.abs(viaje).max() < 1 for viaje in viajes):>14} de 50")
    plt.figure(figsize=(7, 3.4))
    for nombre, color in [("el perfecto", ROJO), ("el normalito", AZUL)]:
        for n in range(6):
            plt.plot(fuera[nombre][n], color=color, linewidth=1, label=f"alumno {nombre.replace('el', 'del', 1)}" if n == 0 else None)
    plt.axhline(1, color=GRIS, linestyle="--")
    plt.axhline(-1, color=GRIS, linestyle="--")
    plt.xlabel("instantes")
    plt.ylabel("desvío (m)")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return desvio + volante - curva + viento'''],
    "`desvio + volante - curva + viento`.",
    """Esto es lo más raro de todo el cuaderno, así que léelo dos veces.

En el examen de papel, el alumno del maestro perfecto saca un **diez**: falla cero. El del normalito falla casi cuatro centímetros. En la carretera, con un poco de viento, el del diez se sale en 40 de los 50 viajes. El otro, en ninguno.

La respuesta está en la segunda columna. El alumno del perfecto hace **cero caso al desvío**. Y es lógico: en las lecciones el desvío valía siempre cero. Nunca vio para qué servía mirarlo. Para él, del desvío **queda 1**: lo arrastra entero.

El otro vio al maestro torcerse y corregir, cientos de veces. Aprendió a hacerle caso con −0,5: si te vas a la derecha, vuelve la mitad a la izquierda. Le queda 0,5, y el error se apaga.

El maestro de P10.2 era de los perfectos.""",
    titulo="Dos maestros"), md('''
## 5. Mentir para enseñar

¿Y si solo tienes grabado al maestro perfecto? No puedes pedirle que conduzca peor. Pero puedes **hacer trampa con las grabaciones**. Coges un instante en el que iba centrado, finges que iba un poco torcido, y escribes qué volante habría hecho falta para volver al centro.

Dean Pomerleau lo hizo en 1989 con ALVINN, una furgoneta que aprendía a conducir mirando a una persona. Movía las imágenes de la cámara hacia un lado y corregía el volante a juego. En 2016, NVIDIA hizo lo mismo en un coche con tres cámaras: la del centro, y una a cada lado que veía la carretera «como si» fuera torcido.
'''), *turno('''
El maestro iba centrado y movió el volante `volante`. Si hubiera estado torcido `finge` metros, para acabar en el mismo sitio tendría que girar eso **de menos**: `volante - finge`.
''', '''def volante_corregido(volante, finge):
    return ...

comprueba(numeros((respuesta_de(volante_corregido, 0.3, 0.1),)) if hecho(volante_corregido, 0.3, 0.1) else Ellipsis, [0.2])
if hecho(volante_corregido, 0.3, 0.1) and bien_hecho:
    desvio, volante = conduce(MAESTROS["el perfecto"][0], curvas, 3, 0.0)
    finge = np.random.default_rng(9).normal(0, 0.2, len(curvas))
    a, b = aprende(curvas, desvio + finge, volante_corregido(volante, finge))
    viajes = [conduce(lambda curva, desvio: a * curva + b * desvio, otras, 100 + n)[0] for n in range(50)]
    print(f"alumno del maestro perfecto, con mentiras: caso a la curva {con_coma(a, 2)}, caso al desvío {con_coma(b, 2)}")
    print(f"viajes sin salirse: {sum(np.abs(viaje).max() < 1 for viaje in viajes)} de 50.   Lo más que se tuerce, de media: {round(100 * np.mean([np.abs(viaje).max() for viaje in viajes]))} cm")''', [
    '''    return volante - finge'''],
    "`volante - finge`.",
    """Las mismas grabaciones del maestro perfecto, y ahora no se sale ni una vez. Su número para el desvío es −1: si estás torcido, vuelve entero.

Fíjate en qué hemos usado. No ha hecho falta grabar nada más. Pero sí ha hecho falta **saber cómo cambia la respuesta** cuando cambia la situación. En el coche es fácil: si finges 10 centímetros, son 10 centímetros menos de volante.""",
    titulo="El volante que habría hecho falta"), md('''
## 6. El mismo truco, en la mano

En la mano todavía es más fácil. Nuestra orden no es «avanza tanto». Es **un sitio**: «ve a 575, −255, a 85 de alto». Si mentimos a la red sobre dónde está la mano, y dejamos la orden como estaba, le estamos enseñando justo lo que le faltaba: «desde ahí, ven **aquí**».

Así que basta con que le **tiemblen** los números al estudiar: unos milímetros, distintos cada vez. Es una línea. La hemos probado con las 50 demostraciones del maestro constante:

| | Sin temblor | Con temblor |
|---|---|---|
| De 20 mm de desvío, quedan en la orden | 15 y 18 | 12 y 12 |
| Dejan bien la pieza (dos redes, 32 piezas) | 18 | 31 |
| Hacen la tarea entera, con vuelta | 1 | 31 |
| Hacen cinco piezas seguidas, sin parar | 0 de 48 veces | 22 de 24 veces |

De no acabar casi nunca a no parar. ¿Se acabó entonces la etapa? No. Probamos otra cosa: que la mano **empiece fuera de su sitio**.

| Empieza | Tarea entera, sin temblor | Con temblor |
|---|---|---|
| en su sitio | 0 de 24 | 23 de 24 |
| 5 cm más allá | 0 de 24 | 20 de 24 |
| 10 cm más allá | 0 de 24 | 15 de 24 |
| 20 cm más allá | 0 de 24 | 9 de 24 |

El temblor ensancha el sendero, y con eso basta para no salirse solo. Pero si algo te **saca** de él, cuanto más lejos te deja, peor. Un empujón, alguien que pasa. Y del temblor no se aprende nada de lo que nunca salió en una demostración, como una pieza que se cae. Para eso hay que haber estado allí.

**Si quieres probarlo tú:** en P10.2, dentro de `estudiar`, cambia `red(entra[cuales])` por `red(entra[cuales] + 0.02 * torch.randn(lote, 7, generator=baraja))`. Ejecuta esa celda y las siguientes. Al acabar, déjalo como estaba: el hito pide que el acierto **caiga**, y así ya no cae.

## 7. Lo que esta cuenta no cuenta

- **El caminante es un caso extremo.** Entre volver siempre y no volver nunca hay de todo. Los robots de verdad están en medio, y por eso su caída no es exactamente la del cuadrado.
- **«Queda» no es un solo número.** En la mano hay siete, y cambia de un sitio a otro. Un sitio malo en medio del camino basta para perderse.
- **El coche corrige en línea recta.** Con el doble de desvío, el doble de volante. Coger una pieza no es así: un centímetro más allá, los dedos chocan.
- **Un error que no se nota.** Todo esto supone que el robot **se entera** de su desvío. Si no lo ve ni lo siente, no lo puede corregir ningún maestro.

## 8. Para qué te servirá

Cuatro defensas, un tema para cada una:

| Defensa | Qué ataca | Dónde |
|---|---|---|
| Preguntar al maestro cuando se pierde | Que nadie enseñó a volver | 10.3 |
| Mirar mejor lo que importa | El fallo de cada paso | 10.4 |
| Decidir muchos pasos de una vez | El número de decisiones: menos ocasiones de despistarse | 10.5 |
| No hacer la media de dos maestros | Que las respuestas se contradigan | 10.6 |

## 9. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Error acumulado | El que crece porque cada fallo te lleva a un sitio donde fallas más |
| Crecer con el cuadrado | Al doblar una cosa, la otra se hace cuatro veces mayor |
| Aumentar los datos | Fabricar ejemplos nuevos a partir de los que tienes, sabiendo cómo cambia la respuesta |

**Sigue en P10.3.** El temblor inventa sitios que están al lado. Mañana la red irá a los suyos, y allí le preguntará al maestro.
''')]
