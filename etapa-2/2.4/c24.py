"""El cuaderno C2.4: la cámara oscura, la focal y los dos ojos. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO, OJO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
def fotografiar_bolas(bolas, ojo="0 0 0", ejes="1 0 0 0 1 0", apertura=50):
    """Una foto de unas bolas en el vacío. Cada bola: a la derecha, arriba, delante, radio (en metros) y color."""
    piezas = "".join(f'<geom type="sphere" size="{r}" pos="{x} {y} {-z}" rgba="{c[0]} {c[1]} {c[2]} 1"/>' for x, y, z, r, c in bolas)
    mundo = mujoco.MjModel.from_xml_string(f"""<mujoco><visual><headlight ambient="0.5 0.5 0.5" diffuse="0.5 0.5 0.5" specular="0 0 0"/></visual>
        <asset><texture type="skybox" builtin="flat" rgb1="0.12 0.2 0.3" rgb2="0.12 0.2 0.3" width="32" height="32"/></asset>
        <worldbody><camera name="ojo" pos="{ojo}" xyaxes="{ejes}" fovy="{apertura}"/>{piezas}</worldbody></mujoco>""")
    vida = mujoco.MjData(mundo)
    mujoco.mj_forward(mundo, vida)
    with mujoco.Renderer(mundo, height=360, width=480) as camara_suelta:
        camara_suelta.update_scene(vida, camera="ojo")
        return camara_suelta.render()

def medir_regla(distancia, apertura, largo=0.10):
    """La de P2.4: cuántos píxeles ocupa una regla roja a esa distancia."""
    mundo = mujoco.MjModel.from_xml_string(f"""<mujoco><visual><headlight ambient="1 1 1" diffuse="0 0 0" specular="0 0 0"/></visual><worldbody>
        <camera name="ojo" pos="0 0 0" fovy="{apertura}"/>
        <geom type="box" size="{largo / 2} 0.008 0.0001" pos="0 0 {-distancia}" rgba="1 0.05 0.05 1"/></worldbody></mujoco>""")
    vida = mujoco.MjData(mundo)
    mujoco.mj_forward(mundo, vida)
    with mujoco.Renderer(mundo, height=360, width=480) as ojo:
        ojo.update_scene(vida, camera="ojo")
        return int(es_del_color(ojo.render(), "indice")[180].sum())

def desde_un_ojo(movido, postura):
    """Monta el ojo de la mano movido esos metros hacia su derecha, sin girarlo. Devuelve la foto con bolitas."""
    derecha, _, _ = mirar_desde(OJO_SITIO, OJO_HACIA)
    montar_ojo(OJO_SITIO + movido * derecha, OJO_HACIA + movido * derecha, bolitas=True)
    ponerse(postura)
    return foto()

def distancia_de_verdad(dedo):
    """Cuánto hay hasta la bolita, en la dirección en la que mira el ojo. Lo dice el simulador."""
    _, _, delante = mirar_desde(OJO_SITIO, OJO_HACIA)
    return float(((datos.geom("bolita_" + dedo).xpos - OJO_SITIO) * delante).sum())

def dibujar_caja(altura=1.5, distancia=4.0, fondo=1.6):
    """La cámara oscura, vista de lado."""
    figura, cuadro = plt.subplots(figsize=(9, 3.6))
    cuadro.annotate("", xy=(-distancia, altura), xytext=(-distancia, 0), arrowprops=dict(arrowstyle="-|>", color=ROJO, lw=4))
    cuadro.plot([0, 0], [0.06, 1.3], color="#3b444b", lw=3)
    cuadro.plot([0, 0], [-0.06, -1.3], color="#3b444b", lw=3)
    cuadro.plot([0, fondo, fondo, 0], [1.3, 1.3, -1.3, -1.3], color="#3b444b", lw=3)
    imagen = -altura * fondo / distancia
    cuadro.annotate("", xy=(fondo - 0.04, imagen), xytext=(fondo - 0.04, 0), arrowprops=dict(arrowstyle="-|>", color=ROJO, lw=4))
    cuadro.plot([-distancia, fondo], [altura, imagen], color="#c08a00", lw=1.5)
    cuadro.plot([-distancia, fondo], [0, 0], color="#c08a00", lw=1.5)
    cuadro.text(-distancia / 2, -0.3, "distancia", ha="center", color="#5f6b73")
    cuadro.text(fondo / 2, 0.12, "fondo", ha="center", color="#5f6b73")
    cuadro.text(-distancia - 0.12, altura / 2, "altura", ha="right", va="center", color="#5f6b73")
    cuadro.text(fondo + 0.12, imagen / 2, "imagen", va="center", color="#5f6b73")
    cuadro.text(0, 1.42, "agujerito", ha="center", color="#5f6b73")
    cuadro.set_xlim(-distancia - 1, fondo + 1)
    cuadro.set_ylim(-1.5, 1.75)
    cuadro.set_aspect("equal")
    cuadro.axis("off")
    plt.show()

print("Taller listo.")
'''

C = [md(r'''
# C2.4 · Una caja con un agujero

**Etapa 2, se mueve y se ve. Cuaderno de ciencia.** Acompaña a P2.4, donde predijiste en qué píxel caía cada yema.

## Qué vas a entender hoy

1. La **cámara oscura**: con una caja y un alfiler se hace una cámara. De ahí sale la fórmula que usaste.
2. La **tangente**, la tercera pata del seno y el coseno, y qué tiene que ver con el *zoom*.
3. Lo que una foto **pierde para siempre**: la distancia.
4. Tres maneras de recuperarla. Una de ellas la llevas puesta: tener **dos ojos**.

Hay cinco «✏ Tu turno». Calcula hora y media; el final del apartado 5 es buen sitio para parar.
'''), recuerda([
    ("Si algo se aleja al doble de distancia, ¿qué le pasa en la foto?", "Se ve la mitad de grande."),
    ("¿Por qué hay un menos en la fórmula de la fila?", "Porque las filas de una foto se cuentan hacia abajo."),
    ("¿Qué son el seno y el coseno de un ángulo?", "Lo que sube y lo que avanza un palo de 1 metro inclinado ese ángulo."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + CORRECTOR + EXTRA, True), md('''
## 2. Verlo: ¿cuál es más grande?

Dos bolas. Mira la foto y contesta antes de seguir leyendo: ¿cuál es mayor, la roja o la azul?
'''), code('''bolas = [(-0.10, 0, 0.5, 0.03, (0.9, 0.1, 0.1)), (0.40, 0, 2.0, 0.12, (0.15, 0.4, 0.95))]
mediapy.show_image(fotografiar_bolas(bolas), width=420)'''), md('''
Parecen iguales. Ahora, las mismas dos bolas miradas **desde arriba**. El ojo de antes estaría abajo del todo, mirando hacia arriba en esta foto:
'''), code('''mediapy.show_image(fotografiar_bolas(bolas, ojo="0.1 3.2 -1.3", ejes="1 0 0 0 0 -1"), width=420)'''), md('''
La azul es **cuatro veces más grande**, y está **cuatro veces más lejos**. Una cosa compensa a la otra, y en la primera foto no hay **ninguna** manera de saberlo.

No es un defecto de esa cámara. Le pasa a cualquier ojo, también a cada uno de los tuyos por separado. Hoy verás por qué, y cómo se arregla.
'''), md('''
## 3. La cámara oscura

Coge una caja de zapatos, haz un agujerito con un alfiler en un lado y pon papel de calcar en el de enfrente. Apunta el agujero hacia una ventana, tapa la luz alrededor, y en el papel aparece la calle, en color y **boca abajo**. Se conoce desde hace más de dos mil años.
'''), code('dibujar_caja()'), md(r'''
¿Por qué? La luz va en línea recta. La que sale de la punta de la flecha y entra por el agujero solo puede llegar **a un sitio** del fondo: abajo. La que sale de la base, a otro. Punto a punto se forma la imagen, del revés.

Fíjate en los dos triángulos, el de fuera y el de dentro. Tienen la **misma forma**, aunque uno sea mayor. Así que sus lados guardan la misma proporción:

$$\frac{\text{imagen}}{\text{fondo}} = \frac{\text{altura}}{\text{distancia}}$$
'''), *turno('''
Despeja la imagen, y ponle un **menos** delante, porque sale boca abajo.

La celda calcula cómo se vería una persona de 1,70 en una caja de zapatos de 30 centímetros de fondo. Todo, en metros.
''', '''def en_el_fondo(altura, distancia, fondo):
    return ...

comprueba(limpio(en_el_fondo(2, 4, 0.5)), -0.25)
if en_el_fondo(2, 4, 0.5) is not ...:
    for distancia in [1, 2, 5, 20]:
        print(f"a {distancia:>2} metros, mide {con_coma(100 * en_el_fondo(1.70, distancia, 0.30))} cm en el papel")''', [
    '''    return -altura * fondo / distancia'''],
    "De `imagen / fondo = altura / distancia`, pasa el fondo multiplicando. Y el menos delante.",
    "Es la fórmula de P2.4, `focal * tamaño / distancia`. La **focal** es el **fondo de la caja**. En tu ojo son unos 17 milímetros, y la imagen en tu retina también está boca abajo: el cerebro nunca se ha quejado, porque siempre la ha visto así.",
    titulo="La imagen del fondo"), md('''
Las cámaras de verdad cambian el agujerito por una **lente**. El agujero deja pasar poquísima luz; la lente recoge mucha y la junta en el mismo punto. A cambio, solo enfoca bien a una distancia, y tuerce un poco los bordes.
'''), md(r'''
## 4. La tangente y el zoom

En P2.4 mediste la focal con una regla, y salió 386. ¿Se puede calcular? El plano decía que el ojo abarca **50 grados** de arriba abajo, y la foto tiene 360 filas.

Medio abanico son 25 grados, y le tocan 180 píxeles. Hace falta algo que relacione un ángulo con «cuánto sube por cada metro que avanza». Si un palo de 1 metro sube el **seno** y avanza el **coseno**, eso es:

$$\text{tangente} = \frac{\text{seno}}{\text{coseno}}$$

Es la **pendiente** de una cuesta. A 45 grados sube un metro por cada metro: tangente 1. En NumPy, `np.tan`, y como siempre, en radianes.

Para el ojo: por cada píxel de fondo, medio abanico sube `tan(25°)`. Tiene que subir 180. Así que el fondo es:

$$\text{focal} = \frac{\text{alto} / 2}{\tan(\text{apertura} / 2)}$$
'''), *turno('''
Escribe la focal. La apertura viene en grados: pásala a radianes con `np.radians`, y acuérdate de partirla por la mitad.

La celda la calcula para tres aperturas y la compara con la que sale midiendo la regla.
''', '''def calcular_focal(apertura, alto):
    return ...

comprueba(limpio(calcular_focal(90, 360), 1), 180.0)
if calcular_focal(90, 360) is not ...:
    for apertura in [20, 50, 90]:
        medida = medir_regla(0.8, apertura) * 0.8 / 0.10
        print(f"apertura de {apertura} grados: calculas {con_coma(calcular_focal(apertura, 360), 0)} y midiendo sale {con_coma(medida, 0)}")
    mediapy.show_images([fotografiar_bolas(bolas, apertura=a) for a in (90, 50, 28)], titles=["90 grados: gran angular", "50 grados", "28 grados: zoom"], width=250)''', [
    '''    return alto / 2 / np.tan(np.radians(apertura / 2))'''],
    "`alto / 2 / np.tan(np.radians(apertura / 2))`.",
    "Abrir mucho el ángulo es ver más cosas y más pequeñas. Cerrarlo, menos y más grandes: eso es el *zoom*. Con un móvil, al hacer zoom de verdad, lo que cambia es la focal.",
    titulo="Calcular la focal"), md('''
> **Para recordar:** focal grande, zoom. Focal pequeña, gran angular. Siempre se cambia **ver mucho** por **ver grande**.
'''), md(r'''
## 5. Lo que la foto pierde

Mira otra vez la fórmula de la columna: focal × derecha / delante. Si multiplicas la derecha **y** el delante por cuatro, el cuatro se va arriba y abajo, y sale **la misma columna**.

Todos los puntos de una línea recta que sale del ojo caen en el **mismo píxel**. Una foto dice **hacia dónde** está algo, y no **a qué distancia**.

### Primer remedio: saber cuánto mide

Si sabes que es una bolita de 8 milímetros, y ocupa 12 píxeles, se le puede dar la vuelta a la fórmula.
'''), *turno('''
Despeja la distancia de `píxeles = focal * tamaño / distancia`.

La celda mide cuántos píxeles ocupa cada bolita de la mano y calcula a qué distancia están del ojo.
''', '''def distancia_por_tamano(focal, tamano, pixeles):
    return ...

comprueba(limpio(distancia_por_tamano(400, 0.1, 80)), 0.5)
if distancia_por_tamano(400, 0.1, 80) is not ...:
    imagen = desde_un_ojo(0, [40, 0, 40, 20] + [10, 0, 10, 5] + [65, 0, 60, 40] + [30, 20, 20, 10])
    for dedo in DEDOS:
        ancho = 2 * np.sqrt(es_del_color(imagen, dedo).sum() / np.pi)
        calculada = distancia_por_tamano(386, 0.008, ancho)
        print(f"{dedo:>8}: ocupa {con_coma(ancho)} píxeles | calculas {con_coma(100 * calculada)} cm | está a {con_coma(100 * distancia_de_verdad(dedo))}")''', [
    '''    return focal * tamano / pixeles'''],
    "La distancia y los píxeles se cambian el sitio: `focal * tamano / pixeles`.",
    "⚠️ Tres salen clavadas y el corazón, fatal. Búscalo en la foto de más abajo: su propia yema le tapa media bolita. El ojo ve una bolita **más pequeña** y la confunde con una bolita **más lejana**. Es la trampa de las dos bolas del principio. Tú usas este truco con un coche a lo lejos, porque sabes lo que mide un coche.",
    titulo="Por el tamaño"), md('''
Este remedio tiene dos pegas. Hay que saber de antemano cuánto mide lo que se mira. Y hay que verlo **entero**.

**Buen sitio para parar.**
'''), md(r'''
## 6. Segundo remedio: dos ojos

### 6.1. Hazlo con tu dedo

Pon un pulgar a un palmo de la nariz. Cierra un ojo, y luego el otro. **El dedo salta** sobre el fondo. Ahora estira el brazo y repite: salta mucho menos. Y una casa a lo lejos no salta nada.

Tu cerebro usa ese salto, todo el tiempo, para saber a qué distancia está cada cosa. El salto se llama **disparidad**.

### 6.2. La cuenta

Dos ojos iguales, mirando en paralelo, separados unos centímetros. El de la derecha ve la bolita un poco **más a la izquierda** que el otro. ¿Cuánto? La bolita está a la misma distancia de los dos, y lo único que cambia es «cuánto a la derecha»: justo la separación. Así que, por la fórmula de siempre:

$$\text{salto} = \text{focal} \cdot \frac{\text{separación}}{\text{distancia}}$$
'''), *turno('''
Despeja la distancia. El salto es la columna que ve el ojo izquierdo menos la que ve el derecho.

La celda hace dos fotos con dos ojos separados 6 centímetros, que es más o menos lo que separa los tuyos.
''', '''def distancia_con_dos_ojos(focal, separacion, columna_izquierda, columna_derecha):
    salto = columna_izquierda - columna_derecha
    return ...

comprueba(limpio(distancia_con_dos_ojos(400, 0.06, 300, 200)), 0.24)
if distancia_con_dos_ojos(400, 0.06, 300, 200) is not ...:
    postura = [40, 0, 40, 20] + [10, 0, 10, 5] + [65, 0, 60, 40] + [30, 20, 20, 10]
    izquierda, derecha = desde_un_ojo(-0.03, postura), desde_un_ojo(0.03, postura)
    mediapy.show_images([izquierda, derecha], titles=["ojo izquierdo", "ojo derecho"], width=360)
    for dedo in DEDOS:
        a, b = buscar_yema(izquierda, dedo)[0], buscar_yema(derecha, dedo)[0]
        print(f"{dedo:>8}: salta {a - b:>3} píxeles | calculas {con_coma(100 * distancia_con_dos_ojos(386, 0.06, a, b))} cm | está a {con_coma(100 * distancia_de_verdad(dedo))}")''', [
    '''    return focal * separacion / salto'''],
    "El salto y la distancia se cambian el sitio: `focal * separacion / salto`.",
    "Milímetros de error, y **sin saber qué es** lo que mira. Vale para una bolita, una piedra o algo que no has visto nunca. Muchos robots llevan dos cámaras por esto. Se llama **visión estéreo**.",
    titulo="El salto"), md('''
### 6.3. Hasta dónde llegan dos ojos

Si te equivocas en **un solo píxel** al medir el salto, ¿cuánto se tuerce la distancia? Depende muchísimo de lo lejos que esté:
'''), code('''if distancia_con_dos_ojos(400, 0.06, 300, 200) is not ...:
    for real in [0.25, 0.5, 1, 3]:
        salto = 386 * 0.06 / real
        print(f"a {real * 100:>3.0f} cm salta {con_coma(salto):>4} píxeles | con uno de menos, calcularías {con_coma(100 * distancia_con_dos_ojos(386, 0.06, salto - 1, 0))} cm")
else:
    print("Primero, el ejercicio anterior")'''), md('''
Al alcance de la mano, dos ojos son finísimos. A tres metros, ya se equivocan medio metro. No es casualidad que los animales que agarran cosas, como los monos, tengan los dos ojos **delante**.

> **Para recordar:** una foto dice hacia dónde. Para saber a qué distancia hace falta algo más: conocer el tamaño, un segundo ojo, o moverse.
'''), md('''
## 7. Lo que ve la mano: ¿y nosotros, que solo tenemos un ojo?

La mano del curso lleva **uno**. ¿Está condenada a no saber distancias? No, porque tiene algo que la foto no tiene: **sabe lo que ha ordenado a sus motores**. De los ángulos de un dedo sale una única posición posible de la yema (tema 3.6). La foto y los ángulos, juntos, se completan.

Y hay un tercer remedio, que usarás en la etapa 10: **moverse**. Si el ojo se desplaza 6 centímetros, ha visto lo mismo que dos ojos. Es lo que hacen las palomas al andar, con ese cabeceo.

¿Y cuánto detalle ve? A cierta distancia, cada píxel tapa un trocito de mundo. Más pequeño que eso, no distingue nada.
'''), *turno('''
¿Cuántos **milímetros** del mundo tapa un píxel, según la distancia en metros? Es la fórmula del tamaño con 1 píxel: tamaño = distancia / focal. Y por 1000, para pasarlo a milímetros.
''', '''def milimetros_por_pixel(distancia, focal):
    return ...

comprueba(limpio(milimetros_por_pixel(0.4, 400)), 1.0)
if milimetros_por_pixel(0.4, 400) is not ...:
    for que, distancia in [("una yema", 0.25), ("la mesa, desde un brazo", 0.8), ("la otra punta del cuarto", 4)]:
        print(f"{que} ({con_coma(distancia, 2)} m): cada píxel tapa {con_coma(milimetros_por_pixel(distancia, 386), 2)} milímetros")''', [
    '''    return 1000 * distancia / focal'''],
    "`1000 * distancia / focal`.",
    "A la distancia de sus dedos, el ojo distingue poco más de medio milímetro. Para enhebrar una aguja no basta; para coger un cubo, sobra. Antes de comprar una cámara para un robot, esta es la primera cuenta que se hace.",
    titulo="Lo que tapa un píxel"), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Olvidar partir la apertura por la mitad | La focal sale mucho menor | `apertura / 2`, y `alto / 2` |
| Meter grados en `np.tan` | Números absurdos | `np.radians` antes |
| Creer que con más píxeles se sabe la distancia | Se ve más fino, pero igual de plano | Otro ojo, moverse o conocer el tamaño |
| Restar las columnas al revés en estéreo | Distancias negativas | Izquierda menos derecha |
| Cambiar la resolución y dejar la misma focal | Todo cae fuera de sitio | La focal va en píxeles: con el doble de píxeles, el doble de focal |

## 9. Qué está simplificado

- **La cámara de MuJoCo es perfecta**: un agujerito sin lente. Las de verdad curvan las líneas rectas cerca de los bordes. Se mide y se corrige en el tema 7.5.
- **Los dos ojos miran en paralelo.** Los tuyos convergen sobre lo que miras, y esa torsión también le sirve al cerebro.
- **Reconocer la misma bolita en las dos fotos** ha sido fácil por el color. Con una pared lisa es dificilísimo: no hay manera de saber qué punto es cuál.
- **Tu cerebro usa más pistas**: sombras, qué tapa a qué, lo que se mueve. Por eso, con un ojo cerrado, no te chocas con los muebles.
- Hay cámaras que miden la distancia de otra forma: lanzan luz y cuentan lo que tarda, o proyectan un dibujo. Las verás en 7.6.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P2.4. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `fotografiar_bolas(bolas, ojo, ejes, apertura)` | Construye un mundo que solo tiene esas bolas y una cámara, y le hace una foto |
| `medir_regla(distancia, apertura)` | La de P2.4 |
| `desde_un_ojo(movido, postura)` | Mueve el ojo hacia su derecha y también el punto que mira. Así no gira |
| `distancia_de_verdad(dedo)` | El producto escalar de la flecha ojo-bolita con la dirección en la que mira |
| `dibujar_caja()` | El dibujo de la cámara oscura |

| En las celdas | Qué es |
|---|---|
| `2 * np.sqrt(area / np.pi)` | El ancho de un círculo a partir de su área. Es más fino que contar una fila |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Cámara oscura | Una caja con un agujerito que forma una imagen del revés |
| Tangente | Seno entre coseno: la pendiente de un ángulo |
| Gran angular y zoom | Focal pequeña y focal grande |
| Disparidad | Lo que salta una cosa entre lo que ve un ojo y lo que ve el otro |
| Visión estéreo | Medir distancias con dos cámaras |

**Has terminado el tema 2.4.** La mano tiene cuerpo, motores y ojo propio. Le falta experiencia. **Sigue en P2.5**: dos mil posturas al azar, dos mil fotos, y el primer álbum de su vida.
''')]
