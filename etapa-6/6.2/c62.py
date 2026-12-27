"""El cuaderno C6.2: la regla de los dos dedos, y buscar por dónde coger una silueta. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. Una cuña apretada entre dos dedos, y siluetas de cosas ---
def apretar_cuna(grados_uno, grados_dos, roce, fuerza=2.0):
    """Dos dedos aprietan una pieza que se desliza sobre una mesa sin roce. Sus caras están inclinadas esos grados.
    Devuelve cuántos milímetros se escapa en un segundo."""
    uno, dos = np.tan(np.radians([grados_uno, grados_dos])) * 0.02
    puntas = [(-0.02 - uno, -0.02), (0.02 + dos, -0.02), (0.02 - dos, 0.02), (-0.02 + uno, 0.02)]
    vertices = " ".join(f"{x} {y} {z}" for x, y in puntas for z in (-0.01, 0.01))
    mundo = mujoco.MjModel.from_xml_string(f"""
    <mujoco><option timestep="0.001" gravity="0 0 0" cone="elliptic" impratio="100"/>
      <asset><mesh name="cuna" vertex="{vertices}"/></asset>
      <default><geom friction="{roce} 0 0" condim="3" solref="0.004 1"/></default>
      <worldbody>
        <body name="pieza"><joint type="slide" axis="1 0 0" damping="0.5"/><joint type="slide" axis="0 1 0" damping="0.5"/><joint type="hinge" axis="0 0 1" damping="0.0005"/>
          <geom type="mesh" mesh="cuna" mass="0.05"/></body>
        <body name="izquierdo" pos="-0.0275 0 0"><joint name="i" type="slide" axis="1 0 0" damping="2"/><geom type="sphere" size="0.007" mass="0.02"/></body>
        <body name="derecho" pos="0.0275 0 0"><joint name="d" type="slide" axis="-1 0 0" damping="2"/><geom type="sphere" size="0.007" mass="0.02"/></body>
      </worldbody>
      <actuator><motor joint="i"/><motor joint="d"/></actuator></mujoco>""")
    mesa = mujoco.MjData(mundo)
    mesa.ctrl[:] = fuerza
    mujoco.mj_step(mundo, mesa, nstep=1000)
    return float(np.linalg.norm(mesa.body("pieza").xpos[:2]) * 1000)

def silueta(nombre, cuantos=90):
    """El contorno de una cosa vista desde arriba: puntos, y en cada uno la flecha que mira hacia dentro. En centímetros."""
    if nombre == "huevo":
        giro = np.linspace(0, 2 * np.pi, 400, endpoint=False)
        puntos = np.column_stack([3.4 * np.cos(giro), (2.3 + 0.5 * np.cos(giro)) * np.sin(giro)])
    else:
        puntas = np.array(dict(caja=[(-3, -2), (3, -2), (3, 2), (-3, 2)], cuna=[(-3, -2.5), (3, -2.5), (1, 2.5), (-1, 2.5)],
                               martillo=[(-4, -0.5), (2, -0.5), (2, -2), (3.6, -2), (3.6, 2), (2, 2), (2, 0.5), (-4, 0.5)])[nombre], float)
        puntos = np.concatenate([a + (b - a) * np.arange(100)[:, None] / 100 for a, b in zip(puntas, np.roll(puntas, -1, axis=0))])
    pasos = np.linalg.norm(np.diff(puntos, axis=0, append=puntos[:1]), axis=1)
    donde = np.linspace(0, pasos.sum(), cuantos, endpoint=False) + pasos.sum() / cuantos / 2
    cuales = np.searchsorted(np.cumsum(pasos), donde)
    va = np.roll(puntos, -1, axis=0)[cuales] - puntos[cuales]
    hacia_dentro = np.column_stack([-va[:, 1], va[:, 0]])
    return puntos[cuales], hacia_dentro / np.linalg.norm(hacia_dentro, axis=1, keepdims=True)

print("Taller listo.")
'''

C = [md(r'''
# C6.2 · La regla de los dos dedos

**Etapa 6, sujeta. Cuaderno de ciencia.** Acompaña a P6.2.

## Qué vas a entender hoy

En P6.2 hacía falta un ordenador para saber si un agarre aguanta. Con **dos dedos** basta una regla de dibujo. Es un resultado de 1986, de Van-Duc Nguyen, y cabe en una frase:

> Dos dedos sujetan una cosa si la recta que los une pasa por **dentro de los dos conos**.

1. De dónde sale el ángulo del cono.
2. Por qué la regla funciona, y cuándo sale la pieza disparada como una pepita de limón.
3. Cómo encontrar **todos** los sitios buenos para coger una silueta. Por ejemplo, la que ve una cámara.
4. Cuántos dedos hacen falta si no hay roce.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es un cono de roce?", "Todas las fuerzas que un toque puede hacer sin resbalar (P6.2)."),
    ("¿Cuándo se queda quieta una cosa?", "Cuando fuerzas y pares suman cero, las dos cosas (C6.1)."),
    ("¿Cómo se sabe si dos flechas de largo 1 apuntan igual?", "Con el producto escalar: vale 1 si apuntan igual, 0 si están a escuadra (C3.6)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. El ángulo del cono

Aprietas de frente con una fuerza $N$. De lado puedes tirar hasta `roce` · $N$, y ni un pelo más. ¿Cuánto se tumba entonces la fuerza entera? Es un triángulo: de alto, $N$; de ancho, `roce` · $N$. Y el ángulo no depende de $N$:

$$\text{ángulo} = \arctan(\text{roce})$$
'''), *turno('''
Escríbelo en grados: `np.degrees(np.arctan(roce))`.
''', '''def angulo_del_cono(roce):
    return ...

comprueba(limpio(respuesta_de(angulo_del_cono, 1.0)), 45.0)
listo_1 = hecho(angulo_del_cono, 1.0)
if listo_1:
    for material, roce in [("hielo", 0.05), ("plástico", 0.3), ("madera", 0.4), ("goma", 1.0)]:
        print(f"{material:<9} roce {con_coma(roce, 2)}: el cono se abre {con_coma(angulo_del_cono(roce))} grados a cada lado")''', [
    '''    return np.degrees(np.arctan(roce))'''],
    "`np.degrees(np.arctan(roce))`.",
    "En el hielo el cono es casi una raya: solo puedes empujar de frente. En la goma es un embudo. Son los ángulos en que resbalaba la caja en la cuesta (C4.4). El mismo número sirve para las dos cosas.",
    titulo="De roce a grados"), md('''
## 3. La pepita de limón

Coge una pepita de limón entre dos dedos y aprieta. Sale disparada. Cuanto más aprietas, **más lejos** va. ¿Por qué? Sus caras están inclinadas, y los dedos, sin querer, la empujan hacia fuera.

Los dos dedos empujan uno contra otro, a lo largo de la **recta que los une**. Es la única manera de que sus fuerzas sumen cero sin hacerla girar. Así que cada dedo tiene que poder empujar justo en esa dirección. Si la cara está a escuadra con la recta, perfecto: empuja de frente. Si está inclinada unos grados, empuja tumbado esos mismos grados. Y si son más de los que aguanta el cono, resbala.
'''), *turno('''
Escribe la regla. `una` y `otra` son los grados que están inclinadas las dos caras, y `angulo`, el del cono. Aguanta si **las dos** son menores: `una < angulo and otra < angulo`.
''', '''def aguantan_dos_dedos(una, otra, angulo):
    return ...

comprueba([respuesta_de(aguantan_dos_dedos, 10, 12, 20), respuesta_de(aguantan_dos_dedos, 10, 25, 20)] if hecho(aguantan_dos_dedos, 10, 12, 20) else Ellipsis, [True, False])
listo_2 = listo_1 and hecho(aguantan_dos_dedos, 10, 12, 20)
if listo_2:
    print("roce   caras        cono    la regla dice    en el simulador se escapa")
    for roce, una, otra in [(0.4, 0, 0), (0.4, 15, 15), (0.4, 20, 20), (0.4, 24, 24), (0.4, 35, 35), (1.0, 35, 35)]:
        dice = aguantan_dos_dedos(una, otra, angulo_del_cono(roce))
        print(f"{con_coma(roce)}    {una:>2} y {otra:>2}   {con_coma(angulo_del_cono(roce)):>6}    {'aguanta' if dice else 'se escapa':<12} {con_coma(apretar_cuna(una, otra, roce)):>12} mm")''', [
    '''    return una < angulo and otra < angulo'''],
    "`una < angulo and otra < angulo`.",
    "La regla acierta las seis. Y fíjate en el salto: con 20 grados no se mueve ni medio milímetro, y con 24 sale volando. No hay término medio. La última fila es la misma cuña que la anterior con las yemas de goma: ahora aguanta.",
    titulo="Dentro de los dos conos"), md('''
> **Para recordar:** apretar más no arregla un mal sitio. Lo empeora.

**Buen sitio para parar.**
'''), md('''
## 4. Por dónde coger esto

Ahora al revés. Tienes la silueta de una cosa. ¿Cuáles son **todas** las parejas de puntos por donde dos dedos la sujetarían? Con un ordenador se puede probar cada pareja.

De cada punto del borde sabes dónde está y hacia dónde mira la cara (una flecha de largo 1 hacia dentro). La recta entre los dos puntos es otra flecha. El ángulo entre las dos sale del producto escalar.
'''), *turno('''
`hacia_dentro` y `recta` son dos flechas de largo 1. Su producto escalar es `np.dot(hacia_dentro, recta)`, y el ángulo, en grados, `np.degrees(np.arccos(...))` de eso. Solo falta el producto escalar; el resto ya está puesto.
''', '''def cuanto_se_tumba(hacia_dentro, recta):
    parecido = ...
    return parecido if parecido is ... else np.degrees(np.arccos(np.clip(parecido, -1, 1)))

dos_flechas = np.array([1.0, 0.0]), np.array([0.0, 1.0])
comprueba([limpio(cuanto_se_tumba(dos_flechas[0], otra)) for otra in dos_flechas] if hecho(cuanto_se_tumba, *dos_flechas) else Ellipsis, [0.0, 90.0])
listo_3 = listo_2 and hecho(cuanto_se_tumba, *dos_flechas)

def parejas_buenas(nombre, roce):
    """Todas las parejas de puntos que cumplen la regla, y por cuántos grados la cumplen."""
    puntos, dentro = silueta(nombre)
    lista = []
    for a in range(len(puntos)):
        for b in range(a):
            recta = (puntos[b] - puntos[a]) / np.linalg.norm(puntos[b] - puntos[a])
            una, otra = cuanto_se_tumba(dentro[a], recta), cuanto_se_tumba(dentro[b], -recta)
            if aguantan_dos_dedos(una, otra, angulo_del_cono(roce)):
                lista.append((a, b, angulo_del_cono(roce) - max(una, otra)))
    return puntos, lista

if listo_3:
    fig, cuadros = plt.subplots(2, 4, figsize=(12, 5.4))
    for fila, roce in zip(cuadros, [0.2, 0.6]):
        for cuadro, nombre in zip(fila, ["caja", "cuna", "huevo", "martillo"]):
            puntos, lista = parejas_buenas(nombre, roce)
            for a, b, _ in lista:
                cuadro.plot(*puntos[[a, b]].T, color=VERDE, linewidth=0.4, alpha=0.35)
            cuadro.plot(*np.concatenate([puntos, puntos[:1]]).T, color=AZUL, linewidth=2)
            cuadro.set_title(f"{nombre}, roce {con_coma(roce)}: {len(lista)} parejas", fontsize=9)
            cuadro.set_aspect("equal")
            cuadro.axis("off")
    plt.show()''', [
    '''    parecido = np.dot(hacia_dentro, recta)'''],
    "`np.dot(hacia_dentro, recta)`.",
    "Cada raya verde es un agarre que funciona. Con poco roce (arriba) solo quedan los puntos casi enfrentados. Mira la cuña: por sus lados inclinados no hay ninguno, porque se tuercen unos 22 grados; solo arriba con abajo. Con más roce (abajo) ya valen los lados. Y el huevo tiene dos maneras buenas, a lo ancho y a lo largo, como sabe cualquiera que haya cogido uno.",
    titulo="El ángulo entre dos flechas"), md('''
¿Y cuál de todas? Ninguna yema cae justo donde se le manda. La mejor pareja es la que tiene **más margen**: la que aguantaría aunque te equivoques unos grados.
'''), *turno('''
`lista` tiene parejas `(a, b, margen)`. Saca la de más margen: `max(lista, key=lambda pareja: pareja[2])`. (`key` le dice en qué fijarse: aquí, en el tercero.)
''', '''def la_mejor(lista):
    return ...

comprueba(respuesta_de(la_mejor, [(1, 2, 5.0), (3, 4, 9.0), (5, 6, 1.0)]) if hecho(la_mejor, [(1, 2, 5.0)]) else Ellipsis, (3, 4, 9.0))
listo_4 = listo_3 and hecho(la_mejor, [(1, 2, 5.0)])
if listo_4:
    fig, cuadros = plt.subplots(1, 4, figsize=(12, 2.8))
    for cuadro, nombre in zip(cuadros, ["caja", "cuna", "huevo", "martillo"]):
        puntos, lista = parejas_buenas(nombre, 0.4)
        a, b, margen = la_mejor(lista)
        cuadro.plot(*np.concatenate([puntos, puntos[:1]]).T, color=AZUL, linewidth=2)
        cuadro.plot(*puntos[[a, b]].T, "o--", color=ROJO, markersize=9)
        cuadro.plot(*puntos.mean(axis=0), "+", color=GRIS, markersize=10)
        cuadro.set_title(f"{nombre}: margen de {con_coma(margen)} grados", fontsize=9)
        cuadro.set_aspect("equal")
        cuadro.axis("off")
    plt.show()''', [
    '''    return max(lista, key=lambda pareja: pareja[2])'''],
    "`max(lista, key=lambda pareja: pareja[2])`.",
    "El margen es casi perfecto en las cuatro. Pero mira la cruz gris, que es el centro. ¿Cogerías un martillo por **ahí**? La regla solo sabe de resbalones. No sabe nada del peso (C6.1), ni de si los dedos caben. Una nota buena para una cosa no es una nota buena para todo.",
    titulo="Con margen"), md('''
## 5. ¿Cuántos dedos hacen falta?

| | Sin nada de roce | Con roce |
|---|---|---|
| Una cosa plana, sobre la mesa | 4 | 2 |
| Una cosa en el aire | 7 | 3, o 2 si las yemas son blandas |

Los números sin roce los dedujo Franz Reuleaux en 1876 y los completaron otros después. La explicación corta: hay que impedir 3 movimientos en el plano (adelante, de lado y girar) o 6 en el espacio, y hace falta **uno más**, porque los dedos empujan y no tiran. (Para una cosa redonda no hay número que valga: siempre puede girar sobre sí misma.)

El roce ahorra dedos. Por eso las yemas llevan goma, y por eso la piel de tus dedos es como es.

Dos dedos **duros** en el espacio no bastan: la cosa puede girar alrededor de la recta que los une, como un pollo en un asador. Una yema blanda toca en una mancha y no en un punto, y frena ese giro.
'''), md('''
## 6. Y la cámara, ¿qué pinta aquí?

Mira el apartado 4 otra vez. ¿De dónde sale la silueta? De **una foto**. Es como trabajan muchas pinzas industriales: una cámara desde arriba, el borde de la pieza, las parejas que cumplen la regla, y a por la mejor.

¿Qué no ve la cámara? El roce. Una pieza de acero y la misma manchada de aceite tienen la misma silueta. Por eso se pide margen. Y, cuando se puede, se toca primero (C4.4).
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Apretar más cuando algo se escurre | Sale disparado | Cambia de sitio |
| Buscar el centro de la forma | En una cuña da igual lo centrado que estés | Busca caras a escuadra con la recta |
| Fiarse de un roce de tabla | Con aceite o polvo es la mitad | Pide margen |
| Olvidar el peso | Lo sujetas por la punta y cabecea | Cerca del centro de gravedad (C6.1) |

## 8. Qué está simplificado

- **Todo plano.** La regla vale para dos dedos. Con tres o más hay que volver a la cuenta de P6.2.
- **Dedos que caben.** No hemos mirado si la mano cabe por ahí, ni si choca con la mesa. En la etapa 7 será la mitad del problema.
- **El roce es un solo número.** En las cosas de verdad cambia con la presión, la humedad y la velocidad.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `apretar_cuna(una, otra, roce)` | Una pieza con las caras inclinadas, sin gravedad, entre dos bolas que empujan con 2 newtons |
| `silueta(nombre)` | 90 puntos del borde, y la flecha hacia dentro en cada uno |
| `for b in range(a)` | Cada pareja, una sola vez |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Agarre antipodal | Dos dedos enfrentados, cada uno dentro del cono del otro |
| Margen | Cuánto te puedes equivocar sin que falle |

**Sigue en P6.3**: todos los agarres de hoy eran para el mismo cubo. ¿Y si pesa el doble? ¿Y si resbala?
''')]
