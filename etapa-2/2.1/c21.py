"""El cuaderno C2.1: grados de libertad y sistemas de referencia. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import CUERPO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
def doblar(nudillo, medio=0, punta=0):
    """Coloca el índice en esos ángulos exactos, sin motores ni física. El resto de la mano, estirada."""
    mujoco.mj_resetData(modelo, datos)
    datos.qpos[0], datos.qpos[2], datos.qpos[3] = np.radians([nudillo, medio, punta])
    mujoco.mj_forward(modelo, datos)

def yema_en_el_mundo():
    """Dónde está la yema del índice, vista de lado: metros a la derecha y metros de altura."""
    x, _, z = datos.geom("if_tip").xpos
    return np.array([float(x), float(z)])

def origen_de_la_pieza():
    """Dónde está la bisagra de la última pieza del índice, vista de lado."""
    x, _, z = datos.body("if_ds").xpos
    return np.array([float(x), float(z)])

def desde_dos_sitios():
    """El mismo movimiento, grabado por un ojo quieto y por otro atornillado a la última pieza del dedo."""
    plano = mujoco.MjSpec.from_file("menagerie/leap_hand/scene_right.xml")
    plano.body("if_ds").add_camera(name="subida", pos=[0.01, -0.01, -0.40], xyaxes=[0, -1, 0, -1, 0, 0])
    plano.body("palm").add_camera(name="quieta", pos=[0.02, 0.45, -0.07], xyaxes=[1, 0, 0, 0, 0, -1])
    mundo = plano.compile()
    mundo.mat("black").rgba = [0.45, 0.50, 0.58, 1]
    for dedo in YEMAS:
        mundo.geom(YEMAS[dedo]).matid = -1
        mundo.geom(YEMAS[dedo]).rgba = COLORES[dedo] + [1]
    vida = mujoco.MjData(mundo)
    ojo = mujoco.Renderer(mundo, height=270, width=360)
    ojo.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
    ojo.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False
    videos = {"quieta": [], "subida": []}
    for t in np.linspace(0, 2 * np.pi, 36):
        cuanto = (1 - np.cos(t)) / 2
        vida.qpos[0], vida.qpos[2], vida.qpos[3] = np.radians([75 * cuanto, 40 * cuanto, 20 * cuanto])
        mujoco.mj_forward(mundo, vida)
        for nombre in videos:
            ojo.update_scene(vida, camera=nombre)
            videos[nombre].append(ojo.render())
    ojo.close()
    mediapy.show_videos(list(videos.values()), titles=["un ojo quieto", "un ojo atornillado a la última pieza del índice"], fps=12, width=360)

def libertad_en_mujoco(bisagras, deslizantes, sueltos):
    """Construye un robot de juguete con esas articulaciones y le pregunta a MuJoCo cuántos grados de libertad tiene."""
    bola = '<geom size="0.01" mass="1"/>'
    cuerpos = "".join(f'<body>{"<joint type=" + chr(34) + tipo + chr(34) + "/>" if tipo != "libre" else "<freejoint/>"}{bola}</body>'
                      for tipo, n in [("hinge", bisagras), ("slide", deslizantes), ("libre", sueltos)] for _ in range(n))
    return mujoco.MjModel.from_xml_string(f"<mujoco><worldbody>{cuerpos}</worldbody></mujoco>").nv

def dibujar_sistema(grados=35, a=3, b=1.5, origen=(2, 1)):
    """Un punto dicho desde dos sitios: desde la esquina del dibujo y desde un sistema girado."""
    g = np.radians(grados)
    e1, e2, o = np.array([np.cos(g), np.sin(g)]), np.array([-np.sin(g), np.cos(g)]), np.array(origen, float)
    p = o + a * e1 + b * e2
    figura, cuadro = plt.subplots(figsize=(7, 5.2))
    flecha = lambda desde, hasta, color, ancho=2.4: cuadro.annotate("", xy=hasta, xytext=desde, arrowprops=dict(arrowstyle="->", color=color, lw=ancho))
    flecha((0, 0), (6, 0), GRIS)
    flecha((0, 0), (0, 5), GRIS)
    flecha(o, o + 4 * e1, AZUL)
    flecha(o, o + 2.6 * e2, AZUL)
    cuadro.plot(*zip(o + a * e1, p), "--", color=AZUL, linewidth=1.3)
    cuadro.plot(*zip(o + b * e2, p), "--", color=AZUL, linewidth=1.3)
    cuadro.plot([p[0], p[0]], [0, p[1]], ":", color=GRIS, linewidth=1.5)
    cuadro.plot([0, p[0]], [p[1], p[1]], ":", color=GRIS, linewidth=1.5)
    cuadro.plot(*p, "o", color=ROJO, markersize=13)
    cuadro.plot(*o, "o", color=AZUL, markersize=8)
    cuadro.text(*(p + [0.15, 0.2]), "el mismo punto", color=ROJO, fontsize=11)
    cuadro.text(6.05, -0.05, "derecha", color="#5f6b73")
    cuadro.text(-0.1, 5.1, "arriba", color="#5f6b73")
    cuadro.text(*(o + 4.1 * e1), "a lo largo", color=AZUL)
    cuadro.text(*(o + 2.75 * e2 - [0.5, 0]), "a través", color=AZUL)
    cuadro.text(p[0] + 0.08, 0.12, con_coma(p[0]), color="#5f6b73")
    cuadro.text(0.08, p[1] + 0.12, con_coma(p[1]), color="#5f6b73")
    cuadro.text(*(o + a * e1 + [0.05, -0.35]), con_coma(a), color=AZUL)
    cuadro.text(*(o + b * e2 + [-0.6, 0.05]), con_coma(b), color=AZUL)
    cuadro.set_xlim(-0.6, 7.2)
    cuadro.set_ylim(-0.4, 5.6)
    cuadro.set_aspect("equal")
    cuadro.axis("off")
    plt.show()

print("Taller listo.")
'''

C = [md(r'''
# C2.1 · Cuántos números hacen falta, y quién los dice

**Etapa 2, se mueve y se ve. Cuaderno de ciencia.** Acompaña a P2.1, donde la mano descubrió su cuerpo.

## Qué vas a entender hoy

Dos ideas que un ingeniero de robots usa todos los días, y que casi nadie explica despacio:

1. **Los grados de libertad**: cuántos números hacen falta para decir cómo está algo. Una puerta necesita uno; un cubo suelto, seis; una mano LEAP, dieciséis.
2. **Los sistemas de referencia**: «a la derecha» no significa nada si no se dice **a la derecha de quién**. El ojo, la palma y la yema ven el mismo cubo en tres sitios distintos, y los tres tienen razón.

La mitad de los fallos al montar un robot vienen de lo segundo: números correctos, dichos desde el sitio equivocado.

Hay cinco «✏ Tu turno». Calcula una hora y tres cuartos; el final del apartado 5 es buen sitio para parar.
'''), recuerda([
    ("¿Qué arrastra una articulación al moverse?", "Su pieza y todas las que cuelgan de ella."),
    ("Un palo de 1 metro sale tumbado hacia la derecha y lo giras 30 grados hacia arriba. ¿Dónde está la punta?", "A coseno de 30 hacia la derecha, 0,87, y a seno de 30 hacia arriba, 0,5. Con el ángulo 0, el que es todo es el coseno."),
    ("¿Por qué había que mirar la fila **y** la columna para saber el ángulo de un péndulo?", "Porque donde una casi no cambia, la otra cambia todo lo que puede."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + CORRECTOR + EXTRA, True), md('''
## 2. Verlo: ¿quién se mueve?

El mismo movimiento, grabado a la vez por dos ojos. El de la izquierda está quieto. El de la derecha va **atornillado a la última pieza del índice**, como una cámara en el casco de un ciclista.
'''), code('desde_dos_sitios()'), md('''
**Qué acabas de ver.** A la izquierda, el dedo se dobla y la mano está quieta. A la derecha, **la yema roja no se mueve ni un píxel**: son la mano y el suelo los que dan vueltas.

¿Cuál es el de verdad? **Los dos.** Son el mismo movimiento contado desde dos sitios. Te pasa en un tren cuando el de al lado arranca y crees que te mueves tú.

A cada uno de esos «sitios desde los que se cuenta» se le llama **sistema de referencia**.
'''), md('''
## 3. Grados de libertad

### 3.1. Contar números

¿Cuántos números tienes que decir por teléfono para que otra persona coloque algo exactamente igual que tú?

| Qué | Números | Cuáles |
|---|---|---|
| Una puerta | 1 | Cuánto está abierta |
| Un cajón | 1 | Cuánto está sacado |
| Una bola en una mesa de billar | 2 | A lo ancho y a lo largo |
| Un coche en un aparcamiento | 3 | A lo ancho, a lo largo y hacia dónde mira |
| Un cubo suelto en el aire | **6** | Tres de sitio y tres de giro |

Esos son sus **grados de libertad**. Los tres giros del cubo son los de un avión: subir o bajar el morro, inclinar las alas y girar a un lado.

En un robot es fácil: se suman las articulaciones.

- Una **bisagra** o un **deslizador** dan **1** cada uno.
- Un **cuerpo suelto** (`freejoint`), **6**.
- Una pieza pegada, sin articulación, **0**: no añade nada.
'''), *turno('''
Escribe la cuenta. La celda la compara con la de MuJoCo, que guarda el total en `modelo.nv`.

El último caso es un puesto de trabajo completo: un brazo de 7 bisagras con una mano LEAP de 16, y dos cubos sueltos delante.
''', '''def grados_de_libertad(bisagras, deslizantes, sueltos):
    return ...

comprueba(grados_de_libertad(16, 0, 0), 16)
comprueba(grados_de_libertad(0, 0, 1), 6)
if grados_de_libertad(0, 0, 1) is not ...:
    for que, robot in [("la mano LEAP", (16, 0, 0)), ("una grúa de puente", (0, 3, 0)), ("el puesto completo", (7 + 16, 0, 2))]:
        print(f"{que:>18}: tú dices {grados_de_libertad(*robot)} y MuJoCo, {libertad_en_mujoco(*robot)}")''', [
    '''    return bisagras + deslizantes + 6 * sueltos'''],
    "Uno por bisagra, uno por deslizador y seis por cada cuerpo suelto.",
    "Treinta y cinco números para describir una mesa con dos cubos y un robot. De ellos, el robot solo manda directamente en 23. Los otros 12, los de los cubos, solo puede cambiarlos **tocándolos**. Esa es la gracia, y la dificultad, de la manipulación.",
    titulo="Cuántos números"), md('''
### 3.2. Por qué importa el 6

Para poner la yema en cualquier **sitio** hacen falta 3 grados de libertad. Para poner algo en cualquier sitio y **mirando a cualquier lado**, 6. Por eso casi todos los brazos industriales tienen seis articulaciones. Los que tienen siete pueden, además, llegar al mismo sitio con el codo en varias posturas, como tú. Lo aprovecharás en la etapa 8.

> **Para recordar:** grados de libertad = cuántos números hay que decir para que quede todo dicho.
'''), md('''
## 4. El mismo punto, desde otro sitio

### 4.1. Cuando solo cambia el origen

Un sistema de referencia tiene dos cosas: un **origen**, desde donde se empieza a contar, y unos **ejes**, hacia dónde se cuenta.

Empecemos por lo fácil: mismo eje, otro origen. Miramos de lado: primero, metros a la **derecha**; después, metros hacia **arriba**. Desde la esquina de la mesa, un cubo está en `[0.30, 0.25]`. La palma de la mano está en `[0.10, 0.10]`. ¿Dónde está el cubo **para la palma**?
'''), *turno('''
Escribe la función que pasa de «visto desde la mesa» a «visto desde la palma», cuando los dos miran hacia el mismo lado. Con tablas de NumPy se resta de golpe.
''', '''def para_la_palma(punto, palma):
    return ...

comprueba(limpio(para_la_palma(np.array([0.30, 0.25]), np.array([0.10, 0.10]))), [0.2, 0.15])''', [
    '''    return punto - palma'''],
    "Si el cubo está a 30 y la palma a 10, ¿cuánto hay de la palma al cubo?",
    "Para volver, se suma. Restar para ir **hacia** alguien y sumar para volver **de** él: es toda la receta cuando nadie está girado.",
    titulo="Restar el origen"), md('''
### 4.2. Cuando además está girado

La palma casi nunca mira hacia donde mira la mesa. Entonces «hacia delante» quiere decir cosas distintas para cada una:
'''), code('dibujar_sistema()'), md(r'''
El punto rojo es uno solo. En gris, contado desde la esquina: 3,6 a la derecha y 3,9 hacia arriba. En azul, contado por alguien que está en el punto azul, girado 35 grados: 3 **a lo largo** y 1,5 **a través**.

Hace falta saber hacia dónde apuntan sus dos ejes. Y eso ya lo sabes hacer: son dos palos de 1 metro, uno girado $\theta$ y el otro 90 grados más.

- **A lo largo**: es el dedo tumbado de P1.4. Su punta está en $[\cos\theta, \; \sin\theta]$.
- **A través**: el anterior, girado un cuarto de vuelta. Su punta está en $[-\sin\theta, \; \cos\theta]$.
'''), *turno('''
Escribe los dos ejes. Cada uno es una tabla de dos números: cuánto va hacia la derecha y cuánto hacia arriba.
''', '''def ejes(grados):
    a = np.radians(grados)
    a_lo_largo = np.array(...)
    a_traves = np.array(...)
    return a_lo_largo, a_traves

comprueba(limpio(ejes(0)[0]), [1.0, 0.0])
comprueba(limpio(ejes(30)[0]), [0.866, 0.5])
comprueba(limpio(ejes(30)[1]), [-0.5, 0.866])''', [
    '''    a_lo_largo = np.array([np.cos(a), np.sin(a)])''',
    '''    a_traves = np.array([-np.sin(a), np.cos(a)])'''],
    "Las dos fórmulas de arriba, cada una dentro de unos corchetes: `[np.cos(a), np.sin(a)]`.",
    "Comprueba el segundo con el ángulo 0: sale `[0, 1]`, recto hacia arriba. Un cuarto de vuelta desde la derecha.",
    titulo="Los ejes girados"), md('''
## 5. Ir: de la pieza al mundo

Alguien en la última pieza del dedo dice: «la yema está a 33,6 milímetros a lo largo y 1,3 a través». ¿Dónde es eso en el mundo? Se siguen las instrucciones al pie de la letra:

1. Ponte en su **origen**.
2. Camina 33,6 milímetros en la dirección de su eje **a lo largo**.
3. Camina 1,3 en la dirección de su eje **a través**.

Es decir: origen + largo × primer eje + través × segundo eje.

¿Y cuánto está girada la última pieza? El dedo tiene tres bisagras que doblan, una detrás de otra. Cada una gira lo que viene después, así que los giros **se suman**: nudillo + medio + punta.
'''), *turno('''
Escribe esa suma. `largo` y `traves` son números; `origen` y los ejes, tablas de dos.

La celda dobla el índice en cinco posturas y compara tu cuenta con el sitio real de la yema. Los dos números que se le dan, 0,0336 y 0,0013, **son siempre los mismos**.
''', '''def al_mundo(largo, traves, origen, grados):
    a_lo_largo, a_traves = ejes(grados)
    return ...

comprueba(limpio(al_mundo(3, 1.5, np.array([2, 1]), 0)), [5.0, 2.5])
comprueba(limpio(al_mundo(3, 1.5, np.array([2, 1]), 90)), [0.5, 4.0])
if al_mundo(1, 1, np.array([0, 0]), 0) is not ...:
    for nudillo, medio, punta in [(0, 0, 0), (60, 0, 0), (40, 50, 30), (90, 90, 40), (10, -20, 45)]:
        doblar(nudillo, medio, punta)
        cuenta = al_mundo(0.0336, 0.0013, origen_de_la_pieza(), nudillo + medio + punta)
        error = 1000 * float(np.hypot(*(cuenta - yema_en_el_mundo())))
        print(f"dedo en {nudillo:>2}, {medio:>3}, {punta:>2}: la yema está en {(yema_en_el_mundo() * 100).round(1)} cm | tu cuenta falla {con_coma(error, 2)} mm")''', [
    '''    return origen + largo * a_lo_largo + traves * a_traves'''],
    "Tres sumandos: el origen, `largo * a_lo_largo` y `traves * a_traves`.",
    "La yema va de un lado a otro del mundo, y en su pieza siempre está en el mismo sitio. Por eso los robots se describen así: cada pieza guarda lo suyo **desde sí misma**, que no cambia nunca, y los giros se ponen al final.",
    titulo="De la pieza al mundo"), md('''
> **Para recordar:** origen + tanto por un eje + tanto por el otro. Con eso se pasa de cualquier sistema al mundo.

**Buen sitio para parar.**
'''), md(r'''
## 6. Volver: del mundo a la pieza

### 6.1. ¿Cuánto avanza en esa dirección?

El camino contrario: sé dónde está un cubo en el mundo y quiero saber cuánto está **a lo largo** de mi dedo. Primero se resta el origen, como en el apartado 4. Queda una flecha que va de la pieza al cubo. Y la pregunta es: de esa flecha, ¿cuánto va en la dirección de mi eje?

Es su **sombra** sobre el eje, y se calcula así: se multiplican los dos números de «derecha», los dos de «arriba», y se suman.

$$\text{a lo largo} = \text{flecha}_{\text{derecha}} \cdot \text{eje}_{\text{derecha}} + \text{flecha}_{\text{arriba}} \cdot \text{eje}_{\text{arriba}}$$

Se llama **producto escalar**. Mira lo que hace en tres casos, con un eje que va hacia la derecha, `[1, 0]`:

| Flecha | Cuenta | Quiere decir |
|---|---|---|
| `[5, 0]` | 5 × 1 + 0 × 0 = **5** | Va entera en esa dirección |
| `[0, 5]` | 0 × 1 + 5 × 0 = **0** | No va nada: es perpendicular |
| `[-5, 2]` | −5 × 1 + 2 × 0 = **−5** | Va en contra |

En NumPy: `(flecha * eje).sum()`.
'''), *turno('''
Escribe el camino de vuelta. Los dos números que faltan son dos productos escalares: la flecha con cada eje.

La celda vuelve a doblar el dedo, y ahora pregunta dónde está la yema **para su pieza**, y dónde está la **palma** para esa misma pieza.
''', '''def desde_la_pieza(punto, origen, grados):
    a_lo_largo, a_traves = ejes(grados)
    flecha = punto - origen
    return np.array(...)

comprueba(limpio(desde_la_pieza(np.array([0.5, 4]), np.array([2, 1]), 90)), [3.0, 1.5])
if limpio(desde_la_pieza(np.array([0.5, 4]), np.array([2, 1]), 90)) == [3, 1.5]:
    palma = np.array([0, 0.1])
    for nudillo, medio, punta in [(0, 0, 0), (60, 0, 0), (40, 50, 30), (90, 90, 40)]:
        doblar(nudillo, medio, punta)
        giro, origen = nudillo + medio + punta, origen_de_la_pieza()
        yema = desde_la_pieza(yema_en_el_mundo(), origen, giro) * 1000
        print(f"dedo en {nudillo:>2}, {medio:>2}, {punta:>2} | la yema, para su pieza: {yema.round(1)} mm | la palma, para esa pieza: {(desde_la_pieza(palma, origen, giro) * 1000).round(0)} mm")''', [
    '''    return np.array([(flecha * a_lo_largo).sum(), (flecha * a_traves).sum()])'''],
    "Una lista con dos cuentas: `(flecha * a_lo_largo).sum()` y `(flecha * a_traves).sum()`.",
    "La primera columna no cambia nunca. La segunda da vueltas. Es lo que has visto en el vídeo de la derecha del apartado 2, en números.",
    titulo="Del mundo a la pieza"), md(r'''
### 6.2. Dos ideas que se repetirán

- El **producto escalar** mide **cuánto se parecen dos direcciones**: mucho si van juntas, cero si son perpendiculares, negativo si se oponen. Una neurona artificial, en el tema 3.4, no es otra cosa que un producto escalar con un interruptor detrás.
- Ir y volver **se deshacen**. Si pasas un punto de la pieza al mundo y vuelves, tiene que salir el del principio. Es la mejor manera de comprobar que no te has equivocado de signo.
'''), md('''
## 7. Lo que ve la mano: el idioma del ojo

La foto también es un sistema de referencia, con sus rarezas:

- Su **origen** está en la esquina de arriba a la izquierda.
- Su segundo eje va **hacia abajo**: la fila 0 es la de arriba.
- No cuenta en metros, sino en **píxeles**.

Ya hiciste un cambio de sistema con ella sin saberlo. En P1.4, para sacar el ángulo del dedo, restaste el nudillo a la yema: pusiste el origen en el nudillo. Y le diste la vuelta a la fila.

Este es el problema de fondo de una mano que mira:

```text
   el ojo ve el cubo          la mano tiene que ir a él
   en la columna 310    →     a 12 cm por delante de la palma
   y la fila 140              y 3 hacia la izquierda

   sistema del ojo   →   sistema del mundo   →   sistema de la palma
```

Entre lo que ve y lo que hace hay **dos cambios de sistema**. Si uno está mal, el robot irá con mucha decisión a un sitio donde no hay nada. En la industria, medir bien ese paso se llama **calibración mano-ojo**, y es de lo primero que se hace al instalar un robot con cámara.

En el tema 2.4 harás la mitad: del mundo al ojo, con todas las letras. Y una red tendrá que aprender el camino entero mirando, sin que nadie le cuente dónde está la cámara.

> **Para recordar:** un número sin sistema de referencia no quiere decir nada. Pregunta siempre: ¿visto desde dónde?
'''), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Sumar el origen al volver | El punto sale al otro lado | Al mundo se **suma**; desde el mundo se **resta** |
| Restar el origen **después** de girar | Sale bien solo si no hay giro | Primero restar, luego los productos |
| Olvidar el menos del segundo eje | Todo sale en espejo | `[-seno, coseno]`: comprueba con 90 grados |
| Contar los motores como grados de libertad de todo | Se olvidan los objetos | Un cubo suelto suma 6, y ningún motor lo mueve |
| Decir «a la izquierda» a secas | Cada cual entiende una cosa | A la izquierda **de la palma**, o **en la foto** |

## 9. Qué está simplificado

- **Todo va en un plano**, visto de lado. En el espacio hay tres ejes en vez de dos, pero la receta es la misma: origen, y tanto por cada eje.
- **Los giros seguidos se suman** solo porque las tres bisagras que doblan el dedo son paralelas. Con bisagras en direcciones distintas, como las del pulgar, el orden importa: girar y luego inclinar no es lo mismo que inclinar y luego girar. Pruébalo con un libro. Se resuelve con matrices, en el 3.6.
- **El «lado» del índice está a cero.** Si no, el dedo se sale del plano.
- Un cuerpo suelto tiene 6 grados de libertad, pero MuJoCo guarda **7** números para su sitio y su giro. El séptimo se explica en el tema 6.6, con los cuaterniones.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P2.1. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `doblar(nudillo, medio, punta)` | Escribe los ángulos directamente en `datos.qpos`, sin motores. Es exacto, pero en un robot real no se puede hacer |
| `yema_en_el_mundo()`, `origen_de_la_pieza()` | Leen el simulador y se quedan con la x y la z, que es lo que se ve de lado |
| `desde_dos_sitios()` | Construye otra mano con dos cámaras añadidas, una pegada a la palma y otra a la última pieza del índice |
| `libertad_en_mujoco(...)` | Fabrica un robot de juguete con esas articulaciones y lee `modelo.nv` |
| `dibujar_sistema()` | El dibujo de los dos sistemas |

| En las celdas | Qué es |
|---|---|
| `origen + largo * a_lo_largo` | Con tablas de NumPy, un número multiplica a toda la tabla, y dos tablas se suman casilla a casilla |
| `grados_de_libertad(*robot)` | El asterisco reparte los tres números entre los tres huecos |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Grados de libertad | Cuántos números hacen falta para decir cómo está algo |
| Sistema de referencia | Un origen y unos ejes: desde dónde se cuenta y hacia dónde |
| Origen | El punto donde todos los números son cero |
| Eje | Una dirección en la que se cuenta. Mide 1 de largo |
| Producto escalar | Multiplicar número a número y sumar. Dice cuánto avanza algo en una dirección |
| Calibración mano-ojo | Medir cómo se pasa de lo que ve la cámara a donde tiene que ir la mano |

**Has terminado el tema 2.1.** Ya conoces el cuerpo entero. **Sigue en P2.2**: dieciséis muelles con freno, todos a la vez, y a ver quién consigue que la mano llegue sin temblar.
''')]
