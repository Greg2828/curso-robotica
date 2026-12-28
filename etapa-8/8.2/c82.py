"""El cuaderno C8.2: singularidades de un brazo de dos barras, fuerza contra velocidad, el freno por dentro y unir tramos. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
BRAZO_1, BRAZO_2 = 425.0, 392.0                              # las dos barras largas del UR5e, en milímetros

def donde(hombro, codo):
    """El codo y la mano de un brazo de dos barras. Ángulos en grados; el del codo, desde la primera barra."""
    a, b = np.radians(hombro), np.radians(hombro + codo)
    en_el_codo = BRAZO_1 * np.array([np.cos(a), np.sin(a)])
    return en_el_codo, en_el_codo + BRAZO_2 * np.array([np.cos(b), np.sin(b)])

def tabla_de_dos(hombro, codo):
    """Cuánto se mueve la mano, a lo ancho y a lo alto, con un grado de hombro (primera columna) y con uno de codo (segunda)."""
    en_el_codo, mano = donde(hombro, codo)
    gira = lambda brazo: np.radians(1) * np.array([-brazo[1], brazo[0]])                # al girar, uno se mueve de lado
    return np.stack([gira(mano), gira(mano - en_el_codo)], axis=1)

def dibuja_brazo(cuadro, hombro, codo, color=GRIS):
    en_el_codo, mano = donde(hombro, codo)
    cuadro.plot([0, en_el_codo[0], mano[0]], [0, en_el_codo[1], mano[1]], "o-", color=color, linewidth=4, markersize=8)
    return mano

def suave(parte):
    """Arrancar y frenar sin tirones (P7.1). De 0 a 1."""
    return 10 * parte**3 - 15 * parte**4 + 6 * parte**5

print("Taller listo.")
'''

C = [md(r'''
# C8.2 · Los sitios malos

**Etapa 8, tiene brazo. Cuaderno de ciencia.** Acompaña a P8.2.

## Qué vas a entender hoy

En P8.2 un viaje de lo más normal acababa en latigazo solo por pasar más cerca de la base. Hoy verás por qué, con un brazo de dos barras que cabe en un papel.

1. Un número que dice lo cerca que estás de un sitio malo.
2. El **huevo**: hacia dónde es rápida la mano, y hacia dónde es torpe.
3. Por qué, justo donde es torpe, es **fuerte**. Y por qué llevas la maleta con el brazo estirado.
4. Qué hace el freno por dentro.
5. Cómo unir dos tramos sin parar en medio.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué dice la tabla de cambios?", "Una columna por motor: lo que mueve la mano con un grado suyo (P8.1)."),
    ("¿Qué encontraba `np.linalg.svd` en una tabla de motores?", "La mezcla de motores que menos efecto tiene (C3.7)."),
    ("¿Qué es la fuerza de giro?", "La que hace girar. Newtons por metros de palanca, N·m (C2.3)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. Dos flechas

Gira el hombro un grado: la mano se mueve un poco, en una dirección. Gira el codo un grado: se mueve otro poco, en **otra**. Son dos flechas. Si apuntan a sitios distintos, mezclándolas llegas a donde quieras. Si apuntan **igual**, da lo mismo cómo las mezcles: solo puedes ir por esa raya.

¿Cómo se mide si dos flechas apuntan distinto? Con la **superficie** del cuadrilátero que forman. Flechas cruzadas, mucha superficie. Flechas paralelas, ninguna. Ese número se llama **determinante**:

$$\text{superficie} = a \cdot d - b \cdot c \qquad \text{para la tabla} \begin{pmatrix} a & b \\ c & d \end{pmatrix}$$
'''), *turno('''
La tabla tiene dos filas y dos columnas. Primera fila por segunda, en cruz: `tabla[0, 0] * tabla[1, 1] - tabla[0, 1] * tabla[1, 0]`.
''', '''def superficie(tabla):
    return ...

prueba = np.array([[3.0, 1.0], [2.0, 4.0]])
comprueba(limpio(respuesta_de(superficie, prueba)) if hecho(superficie, prueba) else Ellipsis, 10.0)
listo_1 = hecho(superficie, prueba)
if listo_1:
    codos = np.arange(-180, 181, 2)
    fig, cuadros = plt.subplots(1, 4, figsize=(14, 3.4), width_ratios=[1, 1, 1, 1.5])
    for cuadro, codo in zip(cuadros, [90, 30, 0]):
        mano, tabla = dibuja_brazo(cuadro, 20, codo), tabla_de_dos(20, codo)
        for columna, color in zip(tabla.T, [ROJO, AZUL]):
            cuadro.annotate("", mano + 20 * columna, mano, arrowprops=dict(color=color, width=2, headwidth=9))
        cuadro.set_xlim(-250, 950)
        cuadro.set_ylim(-150, 950)
        cuadro.set_aspect("equal")
        cuadro.set_title(f"codo a {codo}: superficie {round(abs(superficie(tabla)))}", fontsize=9)
    cuadros[3].plot(codos, [abs(superficie(tabla_de_dos(20, codo))) for codo in codos], color=VERDE, linewidth=2)
    cuadros[3].set_xlabel("codo (grados)")
    cuadros[3].set_title("superficie", fontsize=9)
    plt.show()
    print("Rojo, lo que hace el hombro. Azul, lo que hace el codo (las flechas, veinte veces más largas)")
    print("Con el codo a 30 grados y el hombro a 0, 45 o 90, la superficie es", numeros([abs(superficie(tabla_de_dos(hombro, 30))) for hombro in [0, 45, 90]]))''', [
    '''    return tabla[0, 0] * tabla[1, 1] - tabla[0, 1] * tabla[1, 0]'''],
    "`tabla[0, 0] * tabla[1, 1] - tabla[0, 1] * tabla[1, 0]`.",
    "Con el brazo estirado, las dos flechas apuntan igual, y la superficie es **cero**. Ese es el sitio malo: una **singularidad**. Con el codo plegado del todo pasa lo mismo. Y a 90 grados está lo mejor. Mira la última línea: el hombro da igual. Los sitios malos de este brazo dependen solo del **codo**.",
    titulo="La superficie"), md(r'''
## 3. El huevo

La superficie dice *cuánto* de bueno es el sitio. Falta saber **hacia dónde**.

Mueve los dos motores un poquito, con todas las mezclas posibles que sumen un grado en total. En el papel de los motores, esas mezclas son un **círculo**. ¿Y en el de la mano? Un círculo aplastado: un huevo. Por el lado largo, la mano corre mucho con poco giro. Por el corto, casi no se mueve.

Los largos del huevo te los da `np.linalg.svd(tabla)[1]`: primero el largo, después el corto. Se llaman **valores singulares**.
'''), *turno('''
¿Es redondo o aplastado? El corto entre el largo: `largos[1] / largos[0]`. Uno, redondo. Cero, una raya.
''', '''def lo_redondo(largos):
    return ...

comprueba(limpio(respuesta_de(lo_redondo, np.array([8.0, 2.0]))) if hecho(lo_redondo, np.array([8.0, 2.0])) else Ellipsis, 0.25)
listo_2 = listo_1 and hecho(lo_redondo, np.array([8.0, 2.0]))
if listo_2:
    circulo = np.stack([np.cos(np.linspace(0, 2 * np.pi, 60)), np.sin(np.linspace(0, 2 * np.pi, 60))])
    fig, cuadros = plt.subplots(1, 4, figsize=(14, 3.6))
    for cuadro, codo in zip(cuadros, [120, 90, 40, 5]):
        mano, tabla = dibuja_brazo(cuadro, 20, codo), tabla_de_dos(20, codo)
        cuadro.plot(*(mano[:, None] + 15 * tabla @ circulo), color=VERDE, linewidth=2)
        largos = np.linalg.svd(tabla)[1]
        cuadro.set_xlim(-300, 1050)
        cuadro.set_ylim(-250, 950)
        cuadro.set_aspect("equal")
        cuadro.set_title(f"codo a {codo}: {con_coma(largos[0])} y {con_coma(largos[1])} mm. Redondo, {con_coma(lo_redondo(largos), 2)}", fontsize=8.5)
        print(f"codo a {codo:>3}: para mover la mano 10 mm por el lado corto hacen falta {round(10 / largos[1]):>3} grados. Por el largo, {con_coma(10 / largos[0])}")
    plt.show()''', [
    '''    return largos[1] / largos[0]'''],
    "`largos[1] / largos[0]`.",
    "Con el codo a 120 grados, el huevo es casi redondo: la mano va bien a cualquier parte. Según se estira el brazo, se va afilando, y a 5 grados ya es una raya. De lado, la mano vuela: 15,8 milímetros por grado, más que nunca. Pero hacia **fuera**, para moverse un solo centímetro hacen falta **36 grados**. Ese es el latigazo: pedirle que avance por el lado corto.",
    titulo="Redondo o aplastado"), md(r'''
## 4. Donde es torpe, es fuerte

Coge una maleta. ¿La llevas con el codo doblado, o con el brazo **estirado**? Estirado: con el codo a 90 grados no aguantas ni un minuto. Y el brazo estirado es, justo, el sitio malo.

No es casualidad. La misma tabla que dice cómo se **mueve** la mano dice, leída al revés, cuánta **fuerza de giro** tiene que hacer cada motor para aguantar un peso:

$$\text{giros} = \text{tabla}^T \cdot \text{fuerza}$$

Es la palanca de C4.1. Si un motor casi no mueve la mano en una dirección, tampoco le cuesta aguantar en ella. **Rápido y débil, o lento y fuerte.** Como las marchas de una bicicleta.
'''), *turno('''
`tabla` viene ya en metros por radián, para que salga en N·m. Dale la vuelta y multiplica: `tabla.T @ fuerza`.
''', '''def lo_que_aguantan(tabla, fuerza):
    return ...

prueba = np.array([[0.0, 0.0], [0.6, 0.3]]), np.array([0.0, 50.0])
comprueba(numeros(respuesta_de(lo_que_aguantan, *prueba)) if hecho(lo_que_aguantan, *prueba) else Ellipsis, [30.0, 15.0])
listo_3 = listo_2 and hecho(lo_que_aguantan, *prueba)
if listo_3:
    maleta = np.array([0.0, 150.0])                                                   # 15 kilos hacia abajo: hay que hacer 150 newtons hacia arriba
    fig, cuadros = plt.subplots(1, 3, figsize=(11, 3.4))
    for cuadro, (nombre, hombro, codo) in zip(cuadros, [("brazo colgando, codo doblado", -90, 90), ("brazo colgando, un poco doblado", -100, 20), ("brazo colgando, estirado", -90, 0)]):
        mano = dibuja_brazo(cuadro, hombro, codo)
        cuadro.plot(*(mano - [0, 60]), "s", color=ROJO, markersize=18)
        cuadro.set_xlim(-300, 600)
        cuadro.set_ylim(-1000, 100)
        cuadro.set_aspect("equal")
        cuadro.set_title(nombre, fontsize=9)
        hombro_hace, codo_hace = lo_que_aguantan(tabla_de_dos(hombro, codo) / 1000 / np.radians(1), maleta)
        print(f"{nombre:<34} el hombro aguanta {con_coma(abs(hombro_hace), 0):>3} N·m, y el codo, {con_coma(abs(codo_hace), 0):>3}")
    plt.show()''', [
    '''    return tabla.T @ fuerza'''],
    "`tabla.T @ fuerza`.",
    "La misma maleta, y el codo pasa de hacer 59 N·m a no hacer **nada**. No la sujetan los motores: la sujetan los huesos. Un robot hace lo mismo cuando deja la pieza pesada con el brazo casi estirado hacia abajo. Y tú, al subir una escalera, estiras la pierna en cada peldaño para descansar.",
    titulo="La tabla, al revés"), md('''
> **Para recordar:** una singularidad no es una avería. Es un sitio donde el brazo no puede moverse hacia un lado, y por eso mismo no se cansa de aguantar hacia ese lado. Si vas a **pasar** por ahí, evítala. Si vas a **sujetar** algo pesado, puede ser tu amiga.

**Buen sitio para parar.**
'''), md(r'''
## 5. El freno por dentro

Quieres mover la mano un milímetro. Por un lado del huevo que mide `largo`, la cuenta sin freno pide `1 / largo` grados. Si el lado mide casi cero, pide una barbaridad. Ahí está el latigazo entero.

Con freno, la cuenta pasa a ser otra:

$$\text{pide} = \frac{\text{largo}}{\text{largo}^2 + \text{freno}}$$

Con un lado largo, el freno no se nota. Con un lado cortísimo, el resultado ya no es enorme: es casi **cero**.
'''), *turno('''
`largo / (largo**2 + freno)`.
''', '''def lo_que_pide(largo, freno):
    return ...

comprueba([limpio(respuesta_de(lo_que_pide, largo, 1.0)) for largo in [0.0, 1.0, 3.0]] if hecho(lo_que_pide, 1.0, 1.0) else Ellipsis, [0.0, 0.5, 0.3])
listo_4 = listo_3 and hecho(lo_que_pide, 1.0, 1.0)
if listo_4:
    largos = np.linspace(0.02, 6, 400)
    plt.figure(figsize=(8, 3.4))
    for freno, color in [(0, ROJO), (0.1, "#c08a00"), (1, VERDE), (3, AZUL)]:
        plt.plot(largos, lo_que_pide(largos, freno), color=color, linewidth=2, label=f"freno {freno}".replace(".", ","))
        if freno:
            print(f"freno {freno}:".replace(".", ","), f"como mucho pide {con_coma(lo_que_pide(largos, freno).max(), 2)} grados por milímetro")
    plt.ylim(0, 3)
    plt.xlabel("largo del lado del huevo (mm por grado)")
    plt.ylabel("grados que pide por milímetro")
    plt.legend()
    plt.show()''', [
    '''    return largo / (largo**2 + freno)'''],
    "`largo / (largo**2 + freno)`.",
    "La línea roja se va al techo. Las otras suben, dan la vuelta y **bajan**. Es como si dijera: «por ahí no puedo ir, así que ni lo intento». Por eso con freno la mano se apartaba de la línea en P8.2: había dejado de moverse justo hacia donde le costaba. El freno no arregla el sitio malo. Pone un **techo** a lo que pide.",
    titulo="Un techo"), md('''
## 6. Dos tramos sin parar

En P8.2, cuando el arco rozaba la mesa, la mano iba primero **arriba** y después a su sitio. Y arriba se paraba del todo. En una fábrica, parar mil veces al día es dinero.

El truco es empezar el segundo tramo **antes** de acabar el primero. Mientras uno frena, el otro arranca. La mano no llega a pasar por el punto de en medio: lo corta por dentro, como un coche en una curva.
'''), *turno('''
¿Qué parte de un tramo llevas hecha en el segundo `t`? Si empieza en `empieza` y dura `dura`: `np.clip((t - empieza) / dura, 0, 1)`. El `clip` hace que antes de empezar sea 0, y después de acabar, 1.
''', '''def parte_hecha(t, empieza, dura):
    return ...

comprueba([limpio(respuesta_de(parte_hecha, t, 2.0, 4.0)) for t in [1.0, 3.0, 9.0]] if hecho(parte_hecha, 1.0, 2.0, 4.0) else Ellipsis, [0.0, 0.25, 1.0])
listo = listo_4 and hecho(parte_hecha, 1.0, 2.0, 4.0)
if listo:
    SALE, MEDIO, LLEGA = np.array([0.0, 0.0]), np.array([200.0, 400.0]), np.array([600.0, 400.0])
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 3.6))
    print("El segundo tramo empieza…")
    for antes, color in [(0, GRIS), (0.5, AZUL), (1.0, ROJO)]:
        t = np.arange(0, 4 - antes + 0.001, 0.02)
        sitios = SALE + suave(parte_hecha(t, 0, 2))[:, None] * (MEDIO - SALE) + suave(parte_hecha(t, 2 - antes, 2))[:, None] * (LLEGA - MEDIO)
        rapidez = np.linalg.norm(np.diff(sitios, axis=0), axis=1) / 0.02
        cuadros[0].plot(sitios[:, 0], sitios[:, 1], color=color, linewidth=3, label=f"{con_coma(antes)} s antes")
        cuadros[1].plot(t[1:], rapidez, color=color, linewidth=2)
        print(f"   {con_coma(antes)} segundos antes: tarda {con_coma(4 - antes)} segundos, y pasa a {round(np.linalg.norm(sitios - MEDIO, axis=1).min()):>3} mm del punto de en medio. Allí va a {round(rapidez[np.linalg.norm(sitios - MEDIO, axis=1).argmin() - 1]):>3} mm/s")
    cuadros[0].plot(*MEDIO, "x", color="black", markersize=10)
    cuadros[0].set_aspect("equal")
    cuadros[0].legend(fontsize=8)
    cuadros[0].set_title("el camino", fontsize=10)
    cuadros[1].set_title("lo deprisa que va (mm por segundo)", fontsize=10)
    cuadros[1].set_xlabel("segundos")
    plt.show()''', [
    '''    return np.clip((t - empieza) / dura, 0, 1)'''],
    "`np.clip((t - empieza) / dura, 0, 1)`.",
    "Sin solaparse, la línea gris baja hasta cero en medio: frena, se para y vuelve a arrancar. Empezando un segundo antes, casi no pierde velocidad y se ahorra **uno de cada cuatro segundos**. El precio está a la izquierda: corta la esquina, y pasa a 46 milímetros del punto. Si ahí solo había aire, regalado. Si había una caja, no.",
    titulo="Antes de acabar, empieza"), md(r'''
## 7. El ojo también tiene un sitio malo

La cámara tiene su propia tabla: cuántos píxeles se mueve una cosa en la foto cuando se acerca o se aparta un milímetro. Vamos a mirarle el huevo. La cosa está a 300 milímetros del ojo, casi en el centro.
'''), code('''foco, lejos, a_un_lado = 312, 300, 20                                                  # foco en píxeles; distancias en milímetros
del_ojo = np.array([[foco / lejos, 0, -foco * a_un_lado / lejos**2],                  # columnas: 1 mm de lado, 1 mm de alto, 1 mm hacia el fondo
                    [0, foco / lejos, 0]])
print("un milímetro de lado la mueve", con_coma(np.linalg.norm(del_ojo[:, 0]), 2), "píxeles")
print("un milímetro hacia el fondo, ", con_coma(np.linalg.norm(del_ojo[:, 2]), 2))'''), md('''
Quince veces menos. La dirección en la que miras es el lado corto del huevo del ojo. Por eso una sola foto mide bien a los lados y fatal hacia el fondo, y por eso en P7.5 había que mirar desde **varios** sitios: lo que para un ojo es el lado corto, para otro es el largo.

Es la misma idea que el brazo estirado. Un brazo estirado no puede *moverse* hacia un lado. Un ojo no puede *ver moverse* hacia un lado.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Probar el camino recto solo una vez, despacio | A velocidad de producción, salta la alarma | Pruébalo a la velocidad final, o calcula el que más corre |
| Subir el freno hasta que no haya latigazos | La mano se aparta y nadie avisa | Mira también lo que se aparta |
| Creer que unir tramos es gratis | Corta la esquina, y ahí había algo | El recorte cuenta como camino: compruébalo |
| Poner la pieza donde el brazo llega justo | Trabaja siempre al lado de un sitio malo | Acerca la mesa |

## 9. Qué está simplificado

- **El UR5e tiene tres sitios malos, no uno.** El codo estirado, que es el de hoy. La muñeca con dos ejes en línea. Y la mano justo encima, o cerca, del eje de la base: el de P8.2.
- **Hemos sumado grados con grados.** En un brazo de seis motores, la tabla mezcla milímetros y grados, y el huevo depende de cómo los compares. Hay que elegirlo y decirlo.
- **El freno ha sido fijo.** Muchos robots lo suben solo cuando el lado corto se hace pequeño.
- **Unir tramos sumando dos movimientos** es la versión más sencilla. Los robots de fábrica te dejan decir a cuántos milímetros del punto empieza la curva.
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Determinante | La superficie que forman las columnas de una tabla. Si es cero, falta una dirección |
| Valores singulares | Los largos del huevo |
| Manipulabilidad | Lo bueno que es un sitio para moverse en cualquier dirección. La superficie es una manera de medirlo |
| Zona, o radio de paso | A cuánto del punto se puede empezar a girar. *Blend radius* |

**Sigue en P8.3**: hay una caja en medio, y toca rodearla.
''')]
