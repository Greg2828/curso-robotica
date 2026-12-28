"""El cuaderno C8.1: dos barras y un codo. Alcance, soluciones y el espacio de los ángulos. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
BRAZO_1, BRAZO_2 = 425.0, 392.0                              # las dos barras largas del UR5e, en milímetros

def dibuja_brazo(cuadro, hombro, codo, color, nombre=None, una=BRAZO_1, otra=BRAZO_2):
    """Dos barras vistas de lado. Los ángulos, en grados; el del codo se cuenta desde la primera barra."""
    a, b = np.radians(hombro), np.radians(hombro + codo)
    x, y = [0, una * np.cos(a), una * np.cos(a) + otra * np.cos(b)], [0, una * np.sin(a), una * np.sin(a) + otra * np.sin(b)]
    cuadro.plot(x, y, "o-", color=color, linewidth=4, markersize=8, label=nombre)

print("Taller listo.")
'''

C = [md(r'''
# C8.1 · Dos barras y un codo

**Etapa 8, tiene brazo. Cuaderno de ciencia.** Acompaña a P8.1.

## Qué vas a entender hoy

En P8.1 salieron **ocho** posturas para el mismo sitio, y un mapa con forma de anillo. Ninguna de las dos cosas es casualidad. Las dos salen de un triángulo.

1. Hasta dónde llega un brazo de dos barras, y por qué tampoco llega **demasiado cerca**.
2. Cómo se calcula el ángulo del codo.
3. Por qué hay dos soluciones, y por qué con seis motores son ocho.
4. Cómo ve el mundo un planificador: en vez de sitios, **ángulos**.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("Una barra de largo L girada un ángulo a, ¿dónde tiene la punta?", "En `L * cos(a)` a lo ancho y `L * sin(a)` a lo alto (C2.1)."),
    ("¿Qué dice Pitágoras?", "Que en un triángulo con un ángulo recto, el lado largo al cuadrado es la suma de los otros dos al cuadrado."),
    ("¿Por qué en P8.1 no se llegaba a los sitios pegados a la base?", "El brazo no se puede plegar tanto. Hoy verás por qué."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. El anillo

Quita la base, las muñecas y la mano. Te quedan dos barras: del hombro al codo, 425 milímetros, y del codo a la muñeca, 392. ¿Hasta dónde llegan?

- Lo más lejos: con el brazo **estirado**, la suma.
- Lo más cerca: con el brazo **plegado** del todo, la diferencia.

Todo lo que hay en medio se alcanza. Es un anillo.
'''), *turno('''
Devuelve las dos cosas, lo más cerca y lo más lejos: `np.array([abs(una - otra), una + otra])`.
''', '''def anillo(una, otra):
    return ...

comprueba(numeros(respuesta_de(anillo, 300.0, 200.0)) if hecho(anillo, 300.0, 200.0) else Ellipsis, [100.0, 500.0])
listo_1 = hecho(anillo, 300.0, 200.0)
if listo_1:
    fig, cuadros = plt.subplots(1, 3, figsize=(12, 4))
    for cuadro, (una, otra) in zip(cuadros, [(425, 392), (600, 217), (408, 408)]):
        cerca, lejos = anillo(una, otra)
        cuadro.add_patch(plt.Circle((0, 0), lejos, color=VERDE, alpha=0.25))
        cuadro.add_patch(plt.Circle((0, 0), cerca, color="white"))
        dibuja_brazo(cuadro, 30, 60, AZUL, una=una, otra=otra)
        cuadro.set_xlim(-900, 900)
        cuadro.set_ylim(-900, 900)
        cuadro.set_aspect("equal")
        cuadro.set_title(f"{una} y {otra}: de {round(cerca)} a {round(lejos)} mm", fontsize=9)
    plt.show()''', [
    '''    return np.array([abs(una - otra), una + otra])'''],
    "`np.array([abs(una - otra), una + otra])`.",
    "Los tres brazos miden lo mismo estirados: 817 milímetros. Pero el del medio, con una barra larga y otra corta, tiene un agujero enorme donde no llega. El de barras iguales no tiene agujero. Mira tu propio brazo: del hombro al codo y del codo a la muñeca miden casi igual. Por eso te puedes tocar el hombro.",
    titulo="Lo más cerca y lo más lejos"), md(r'''
En P8.1 el agujero era más grande que 33 milímetros, y es normal. La mano y la muñeca ocupan sitio, y chocan con la base antes de plegarse del todo.

## 3. El ángulo del codo

La meta está a una distancia `d`. Hombro, codo y meta forman un triángulo, y le conoces los **tres lados**. Con tres lados, los ángulos ya no pueden ser otros. Los da el **teorema del coseno**, que es Pitágoras con un arreglo para cuando no hay ángulo recto:

$$\cos(\text{codo}) = \frac{d^2 - una^2 - otra^2}{2 \cdot una \cdot otra}$$

Aquí el codo a cero grados es el brazo estirado.
'''), *turno('''
Primero la fracción: `coseno = (d**2 - una**2 - otra**2) / (2 * una * otra)`. Te la damos. Tú, el ángulo en grados: `np.degrees(np.arccos(coseno))`.
''', '''def angulo_del_codo(d, una=BRAZO_1, otra=BRAZO_2):
    coseno = (d**2 - una**2 - otra**2) / (2 * una * otra)
    return ...

comprueba(limpio(respuesta_de(angulo_del_codo, 500.0, 300.0, 400.0), 1), 90.0)
listo_2 = listo_1 and hecho(angulo_del_codo, 500.0, 300.0, 400.0)
if listo_2:
    for d in [817, 800, 600, 400, 200, 40]:
        print(f"para llegar a {d:>3} mm, el codo se dobla {round(angulo_del_codo(d)):>3} grados")''', [
    '''    return np.degrees(np.arccos(coseno))'''],
    "`np.degrees(np.arccos(coseno))`.",
    "Mira las dos primeras líneas. De 817 a 800 hay 17 milímetros, y el codo tiene que doblarse **23 grados**. De 600 a 400, 200 milímetros, y solo 36. Cuando el brazo está casi estirado, moverse un poquito cuesta un giro enorme. Es el problema de 8.2, y ya lo has visto venir.",
    titulo="Tres lados, un ángulo"), md(r'''
## 4. Codo arriba, codo abajo

El arcocoseno te da **un** ángulo. Pero el triángulo se puede dar la vuelta, como una página. Con el codo en `+90` o en `-90`, la mano está en el mismo sitio.

Ya tenemos el codo. Falta el hombro. Si apuntas el hombro a la meta y doblas el codo, la mano se va hacia un lado. Hay que descontar ese desvío:

$$\text{hombro} = \text{dirección de la meta} - \text{desvío}$$
'''), *turno('''
`direccion` y `desvio` te los damos ya calculados, en grados. Escribe el hombro: `direccion - desvio`.
''', '''def hombro_para(x, y, codo, una=BRAZO_1, otra=BRAZO_2):
    direccion = np.degrees(np.arctan2(y, x))
    desvio = np.degrees(np.arctan2(otra * np.sin(np.radians(codo)), una + otra * np.cos(np.radians(codo))))
    return ...

comprueba(limpio(respuesta_de(hombro_para, 0.0, 700.0, 0.0, 300.0, 400.0), 1), 90.0)
listo_3 = listo_2 and hecho(hombro_para, 0.0, 700.0, 0.0, 300.0, 400.0)
if listo_3:
    fig, cuadro = plt.subplots(figsize=(6, 4))
    x, y = 550.0, 200.0
    for signo, color, nombre in [(1, AZUL, "codo abajo"), (-1, ROJO, "codo arriba")]:
        codo = signo * angulo_del_codo(np.hypot(x, y))
        dibuja_brazo(cuadro, hombro_para(x, y, codo), codo, color, nombre)
    cuadro.plot(x, y, "*", color=VERDE, markersize=18, zorder=5)
    cuadro.set_aspect("equal")
    cuadro.legend()
    plt.show()''', [
    '''    return direccion - desvio'''],
    "`direccion - desvio`.",
    "Las dos valen. ¿Cuál es mejor? Depende de lo que haya alrededor. Encima de una mesa, la del codo **arriba**: la otra lo mete dentro del tablero.",
    titulo="El hombro"), md('''
¿Y por qué ocho en el UR5e? Porque pasa lo mismo en tres sitios, y no se estorban:

| Dónde | Las dos opciones |
|---|---|
| El hombro | El brazo a un lado o al otro de la base |
| El codo | Arriba o abajo |
| La muñeca | Girada, o vuelta del revés |

Dos por dos por dos, ocho. Como tirar tres monedas.

**Buen sitio para parar.**
'''), md(r'''
## 5. Contar libertades

¿Y por qué justo seis motores? Cuenta lo que hay que decidir. El sitio: tres números. El giro: otros tres. Total, seis. Con menos motores, hay cosas que no puedes pedir. Con más, te **sobran**, y entonces no hay ocho posturas, sino infinitas.

Tu brazo tiene siete, sin contar la mano: tres en el hombro, uno en el codo, tres en la muñeca. Por eso puedes mover el codo sin mover la mano.
'''), *turno('''
Las libertades que sobran: `motores - pide`. Si no sobra ninguna, no puede salir menos que cero: `max(0, motores - pide)`.
''', '''def le_sobran(motores, pide):
    return ...

comprueba([limpio(respuesta_de(le_sobran, 7, 6)), limpio(respuesta_de(le_sobran, 4, 6))] if hecho(le_sobran, 7, 6) else Ellipsis, [1, 0])
listo_4 = listo_3 and hecho(le_sobran, 7, 6)
if listo_4:
    for nombre, motores, pide in [("UR5e, colocar la mano del todo", 6, 6), ("UR5e, apuntar un láser a un punto", 6, 3), ("SCARA, piezas planas de arriba abajo", 4, 4), ("SCARA, colocar la mano del todo", 4, 6), ("tu brazo, colocar la mano del todo", 7, 6)]:
        sobran = le_sobran(motores, pide)
        print(f"{nombre:<40} {motores} motores, pide {pide}. " + ("No puede" if motores < pide else "Justo" if sobran == 0 else f"Le sobran {sobran}"))''', [
    '''    return max(0, motores - pide)'''],
    "`max(0, motores - pide)`.",
    "Un SCARA es un robot de mesa, con cuatro motores, y es más barato y más rápido que uno de seis. Si solo vas a poner piezas planas, comprar seis es tirar el dinero. **Cuenta lo que pide la tarea antes de elegir robot.**",
    titulo="Las que sobran"), md(r'''
## 6. El mundo en ángulos

Un brazo no es un punto. Para saber si choca hay que mirarlo **entero**. Los planificadores tienen un truco: en vez de dibujar la habitación, dibujan un mapa donde cada punto es **una postura**. A lo ancho, el hombro; a lo alto, el codo. Si en esa postura choca, el punto se pinta de negro.

En ese mapa, el brazo sí es un punto. Y esquivar es, simplemente, no pisar lo negro.
'''), *turno('''
¿Choca una barra con una bola? Si algún punto de la barra está más cerca que el radio. `distancias` te las damos: `np.any(distancias < radio)`.
''', '''def toca(distancias, radio):
    return ...

prueba = np.array([90.0, 40.0, 70.0])
comprueba([bool(toca(prueba, 50.0)), bool(toca(prueba, 30.0))] if hecho(toca, prueba, 50.0) else Ellipsis, [True, False])
listo = listo_4 and hecho(toca, prueba, 50.0)
if listo:
    BOLA, RADIO, trozo = np.array([450.0, 420.0]), 130.0, np.linspace(0, 1, 15)[:, None]
    hombros, codos = np.arange(-20, 181, 3), np.arange(-160, 161, 3)
    mapa = np.zeros((len(codos), len(hombros)))
    for i, codo in enumerate(codos):
        for j, hombro in enumerate(hombros):
            a, b = np.radians(hombro), np.radians(hombro + codo)
            punta_1 = BRAZO_1 * np.array([np.cos(a), np.sin(a)])
            punta_2 = punta_1 + BRAZO_2 * np.array([np.cos(b), np.sin(b)])
            barras = np.concatenate([trozo * punta_1, punta_1 + trozo * (punta_2 - punta_1)])
            mapa[i, j] = toca(np.linalg.norm(barras - BOLA, axis=1), RADIO) or barras[:, 1].min() < -5            # la bola, o la mesa
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 4.5))
    cuadros[0].add_patch(plt.Circle(BOLA, RADIO, color=GRIS))
    cuadros[0].axhline(0, color="black", linewidth=3)
    cuadros[1].imshow(mapa, origin="lower", extent=[-20, 180, -160, 160], cmap="Greys", aspect="auto")
    for hombro, codo, color, nombre in [(5, 30, AZUL, "sale"), (110, -30, ROJO, "llega")]:
        dibuja_brazo(cuadros[0], hombro, codo, color, nombre)
        cuadros[1].plot(hombro, codo, "o", color=color, markersize=10)
    cuadros[0].set_aspect("equal")
    cuadros[0].legend()
    cuadros[0].set_title("la habitación", fontsize=10)
    cuadros[1].set_title("el mapa de los ángulos: negro, choca", fontsize=10)
    cuadros[1].set_xlabel("hombro (grados)")
    cuadros[1].set_ylabel("codo (grados)")
    plt.show()''', [
    '''    return np.any(distancias < radio)'''],
    "`np.any(distancias < radio)`.",
    "A la izquierda, lo que ves tú. A la derecha, lo que ve el planificador. La bola se ha convertido en una **banda negra** que corta el papel. Si vas en línea recta del punto azul al rojo, la cruzas: el brazo se estampa contra la bola. Pero hay un paso. Baja por el pasillo blanco de la izquierda hasta doblar el codo más de 100 grados, da la vuelta por debajo de la banda, y sube. En la habitación eso es **encoger el brazo**, pasar por delante de la bola y volver a estirarlo. Tú lo haces sin pensar. El robot busca un hueco en un dibujo.",
    titulo="¿Se tocan?"), md('''
> **Para recordar:** un brazo vive en un mapa de ángulos, no en tu habitación. Con dos motores, el mapa es un papel. Con seis, tiene seis dimensiones, y no hay quien lo dibuje. En 8.3 lo explorarás a tientas.

## 7. Y la cámara, ¿qué pinta aquí?

El anillo dice hasta dónde llega la **mano**. El ojo llega más lejos: ve una ficha a dos metros, aunque no pueda tocarla. Y como lo llevas en la mano, elegir desde dónde mirar es también cinemática inversa: «¿qué postura me pone el ojo ahí, mirando hacia allá?». La misma cuenta, con el ojo en vez del hueco de la mano.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Elegir el robot por su alcance máximo | Trabaja siempre estirado: lento y torpe | Que la zona de trabajo caiga en el centro del anillo |
| Quedarse con la primera solución | Un día elige otra, y el codo barre la mesa | Pide siempre la más cercana a donde estás |
| Olvidar la herramienta | Llega la brida, y la pinza no cabe | Los cálculos, con la herramienta puesta |

## 9. Qué está simplificado

- **El UR5e tiene los ejes un poco desplazados**, y su triángulo no es tan limpio. La fórmula existe igual, con más letras.
- **No todos los brazos de seis motores tienen fórmula.** Hace falta que tres ejes se corten en un punto, o sean paralelos. Los fabricantes los diseñan así a propósito.
- **Hemos tratado el brazo como dos rayas.** Los de verdad son gordos.
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Teorema del coseno | De los tres lados de un triángulo a sus ángulos |
| Redundante | Un brazo con más motores de los que pide la tarea |
| Espacio de configuraciones | El mapa en el que cada punto es una postura |
| SCARA | Robot de cuatro motores, para trabajo plano |

**Sigue en P8.2**: mover la mano sin tirones, también cerca de los sitios malos.
''')]
