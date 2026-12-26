"""El cuaderno P1.4: un péndulo, y el dedo que resulta ser otro. Lo monta generar_cuadernos.py."""
from comun import CARRIL, CUBO, DE_LADO, MUNDOS, PENDULO
from cuaderno import CORRECTOR, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar hoy ---
def balanceo(grados=60, segundos=1.3):
    """Suelta el péndulo y enseña el vídeo y, en una sola imagen, todos los sitios por los que pasa la bola."""
    abrir_pendulo()
    girar_a(grados)
    fotos = []
    for _ in range(round(segundos / 0.02)):
        fotos.append(foto())
        mujoco.mj_step(modelo, datos, nstep=10)
    mediapy.show_video(fotos, fps=20, width=400)
    mediapy.show_image(np.min(fotos[:34:3], axis=0), width=400)

def ver_pendulo(texto):
    """Lo que dice tu mundo: [tipo de articulación, eje, distancia de la bola a la bisagra]."""
    if "..." in texto:
        return ...
    try:
        prueba = mujoco.MjModel.from_xml_string(texto)
        union = prueba.body("pendulo").jntadr[0]
        if union < 0:
            return "Al péndulo le falta la articulación: está pegado al mundo"
        tipos = {0: "suelto", 1: "bola", 2: "slide", 3: "hinge"}
        return [tipos[int(prueba.jnt_type[union])], prueba.jnt_axis[union].tolist(), round(float(np.linalg.norm(prueba.geom("bola").pos)), 3)]
    except Exception as error:
        return "MuJoCo no entiende el texto: " + str(error).strip()

def dibujar_triangulo(grados=50):
    """El péndulo de 1 metro, con lo que se va a un lado y lo que baja."""
    a = np.radians(grados)
    x, y = np.sin(a), -np.cos(a)
    figura, cuadro = plt.subplots(figsize=(5.4, 4.6))
    cuadro.plot([0, 0], [0.12, -1.08], color="#c5ccd1", linewidth=1, linestyle="--")
    cuadro.plot([0, x], [0, y], color=GRIS, linewidth=5, solid_capstyle="round")
    cuadro.plot([0, x], [y, y], color=ROJO, linewidth=2.5)
    cuadro.plot([0, 0], [0, y], color=AZUL, linewidth=2.5)
    arco = np.linspace(0, a, 40)
    cuadro.plot(0.28 * np.sin(arco), -0.28 * np.cos(arco), color="#3b444b", linewidth=1.5)
    cuadro.text(0.36 * np.sin(a / 2), -0.36 * np.cos(a / 2), f"{grados}°", ha="center", va="center", fontsize=11)
    cuadro.text(x / 2, y - 0.09, "lado", color=ROJO, ha="center", fontsize=12)
    cuadro.text(-0.05, y / 2, "bajada", color=AZUL, ha="right", fontsize=12)
    cuadro.text(x / 2 + 0.07, y / 2 + 0.05, "largo", color="#5f6b73", fontsize=12)
    cuadro.plot(0, 0, "o", color="#3b444b", markersize=9)
    cuadro.plot(x, y, "o", color=ROJO, markersize=22)
    cuadro.set_aspect("equal")
    cuadro.set_xlim(-0.4, 1.15)
    cuadro.set_ylim(-1.15, 0.15)
    cuadro.axis("off")
    plt.show()

def medir_punta():
    """Lo que MuJoCo sabe de la bola: cuántos metros está a un lado de la bisagra y cuántos por debajo."""
    bola = datos.geom("bola").xpos
    return [float(bola[0]), 0.7 - float(bola[2])]

def columna_de(lado):
    """La columna de la foto que corresponde a tantos metros a un lado del centro."""
    return 239.5 + lado / METROS_POR_COLUMNA

def ver_bola():
    """Lo que VE el ojo, en metros: cuánto está la bola a un lado de la bisagra y cuánto por debajo."""
    columna_vista, fila_vista = buscar_yema(foto(), "indice")
    return (columna_vista - 239.5) * METROS_POR_COLUMNA, 0.7 - altura_de(fila_vista)

def poner_cruces(funcion, angulos, largo=0.4):
    """Varias posturas del péndulo en una sola imagen, con una cruz donde tu función dice que está la bola."""
    abrir_pendulo(largo)
    fotos = []
    for grados in angulos:
        girar_a(grados)
        fotos.append(foto())
    plt.figure(figsize=(7, 5.25))
    plt.imshow(np.min(fotos, axis=0))
    for grados in angulos:
        lado, altura = funcion(grados, largo)
        plt.plot(columna_de(lado), fila_de(altura), "+", color="white", markersize=15, markeredgewidth=2.5)
        plt.text(columna_de(lado * 1.28), fila_de(0.7 + (altura - 0.7) * 1.28), f"{grados}°", ha="center", va="center", fontsize=11)
    plt.axis("off")
    plt.show()

def nudillo_de_verdad():
    """La columna y la fila donde está la bisagra del nudillo, según el simulador. La mano no usa esto: es para comprobarla."""
    mujoco.mj_forward(modelo, datos)
    x, y, z = datos.joint("if_mcp").xanchor
    aumento = 180 / np.tan(np.radians(modelo.vis.global_.fovy / 2)) / (camara.distance + y - camara.lookat[1])
    return [239.5 + (x - camara.lookat[0]) * aumento, 179.5 - (z - camara.lookat[2]) * aumento]

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

print("Taller listo. Hoy todo gira.")
'''

P = [md(r'''
# P1.4 · Un péndulo, y el dedo que resultó ser otro

**Etapa 1, un mundo con física. Cuaderno de práctica.** Va después de C1.3.

## Qué vas a hacer hoy

Los cubos iban en línea recta. Los dedos **giran**: cada articulación de la mano es una bisagra, como la de una puerta. Hoy construyes la máquina más sencilla que gira, una bola colgada de un palo, y contestas a la pregunta que se hace un robot miles de veces por segundo:

> Si la bisagra está en este ángulo, **¿dónde está la punta?**

Al terminar:

- Sabrás escribir una bisagra en MuJoCo.
- Conocerás el **seno** y el **coseno** por lo que son: lo que la punta se va a un lado y lo que baja. Nada más.
- El ojo leerá el ángulo de un péndulo sin sensor, solo mirando la bola.
- Y la mano, con **dos fotos** de su índice, sabrá dónde estará la yema con cualquier orden, y descubrirá dónde tiene el nudillo **sin haberlo visto nunca**.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 5 es un buen sitio para parar.

Si del colegio recuerdas el seno y el coseno con angustia, tranquilidad: aquí empezamos de cero y todo se ve.
'''), recuerda([
    ("¿En qué unidad quiere MuJoCo los ángulos, y qué orden de NumPy convierte los grados?", "En radianes. `np.radians(60)` pasa 60 grados a radianes, y `np.degrees(...)` hace lo contrario."),
    ("¿Cómo se calcula la pendiente de la recta que pasa por dos puntos?", "Lo que cambia la salida entre lo que cambia la entrada: $m = (y_2 - y_1) / (x_2 - x_1)$. Es de C0.5."),
    ("¿Qué hace `<joint type=\"slide\" axis=\"1 0 0\"/>`?", "Deja que el cuerpo se deslice en línea recta, de izquierda a derecha, y nada más."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + MUNDOS + CUBO + CARRIL + PENDULO + DE_LADO + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado

Una bola de 200 gramos en la punta de un palo de 40 centímetros. La soltamos desde un lado:
'''), code('balanceo()'), md('''
**Qué acabas de ver.** Arriba, el vídeo. Abajo, varias fotos juntas en una sola imagen, una cada seis centésimas de segundo.

Fíjate en dos cosas:

- La bola se mueve por un **arco de círculo**. No puede hacer otra cosa: el palo la mantiene siempre a la misma distancia de la bisagra.
- Cerca de los extremos las bolas están juntas, y abajo, separadas. Es decir, **va deprisa abajo y despacio en las puntas**.

Ahora cambia mentalmente el palo por un hueso y la bola por una yema. Es un dedo.
'''), md('''
## 3. Una bisagra

### 3.1. Cómo se escribe
'''), code('''print(mundo_pendulo)'''), md('''
Es el mundo del cubo, con dos cambios:

- **`<joint type="hinge" axis="0 -1 0"/>`**. *Hinge* es **bisagra**. En `slide`, `axis` decía hacia dónde se desliza. Aquí dice **alrededor de qué línea gira**. Piensa en una puerta: gira alrededor de la línea de sus goznes. En nuestro caso, esa línea es la y, la que va del ojo hacia el fondo; por eso, desde el ojo, el péndulo gira como la aguja de un reloj. El signo menos solo decide el sentido: con él, los ángulos positivos van hacia la **derecha** de la foto.
- **El cuerpo está en la bisagra** (`pos="0 0 0.7"`, a 70 centímetros del suelo) y la bola, 40 centímetros **por debajo de ella** (`pos="0 0 -0.4"`). Las posiciones de dentro de un cuerpo se cuentan desde el cuerpo, no desde el suelo.

Con ángulo 0, el péndulo cuelga recto hacia abajo.
'''), *turno('''
Escribe las dos líneas que faltan para un péndulo con el palo de **30 centímetros**: la bisagra, igual que la de arriba, y la bola, en su sitio nuevo.
''', '''mi_pendulo = """
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>
    <body name="pendulo" pos="0 0 0.7">
      ...
      ...
    </body>
  </worldbody>
</mujoco>
"""
comprueba(ver_pendulo(mi_pendulo), ["hinge", [0.0, -1.0, 0.0], 0.3])''', [
    '''      <joint name="giro" type="hinge" axis="0 -1 0"/>''',
    '''      <geom name="bola" type="sphere" size="0.04" pos="0 0 -0.3" mass="0.2" rgba="1 0.05 0.05 1"/>'''],
    "Cópialas de lo que ha impreso la celda anterior. Solo cambia un número, el de la distancia de la bola a la bisagra.",
    "En el archivo de la mano LEAP hay dieciséis bisagras como esta, una por motor. Las recorrerás en el tema 2.1.",
    titulo="Tu primera bisagra"), md('''
## 4. ¿Dónde está la punta?

### 4.1. Lado y bajada

La bola está a 40 centímetros de la bisagra, siempre. Pero eso no dice **dónde**. Para decirlo hacen falta dos números:
'''), code('''dibujar_triangulo(50)'''), md('''
- El **lado** (en rojo): cuánto se ha ido hacia la derecha.
- La **bajada** (en azul): cuánto está por debajo de la bisagra.

Hay una manera de verlos con luz. Con el sol **justo encima** del péndulo, la sombra del palo en el suelo mide el lado. Con el sol **a ras del horizonte**, la sombra en la pared de enfrente mide la bajada.

Vamos a medirlos en el simulador. Y como el palo mide 0,4, dividimos entre 0,4, para saber cuánto saldría con un palo **de un metro**:
'''), code('''abrir_pendulo(0.4)
print("ángulo | lado, con un palo de 1 m | bajada, con un palo de 1 m")
for grados in [0, 30, 45, 60, 90]:
    girar_a(grados)
    lado, bajada = medir_punta()
    print(f"{grados:>6} | {con_coma(lado / 0.4, 3):>24} | {con_coma(bajada / 0.4, 3):>26}")'''), md('''
Lee la tabla despacio, con el dibujo delante:

- A **0** grados cuelga recto: nada de lado, toda la bajada.
- A **90** está en horizontal: todo de lado, nada de bajada.
- A **30** se ha ido **la mitad** del palo hacia un lado. No un tercio, que es lo que uno diría al ver que 30 es la tercera parte de 90.
- A **45**, lado y bajada son iguales.
- El lado de 30 es la bajada de 60, y al revés.

### 4.2. Esos números tienen nombre

Son los mismos para cualquier péndulo del mundo, y por eso se hicieron tablas con ellos hace ya unos dos mil años. Hoy los lleva NumPy:

- **Seno** de un ángulo (`np.sin`): el lado, con un palo de 1 metro.
- **Coseno** de un ángulo (`np.cos`): la bajada, con un palo de 1 metro.

⚠️ **Error típico: darles grados.** Vamos a cometerlo:
'''), code('''print("mal: ", np.sin(30))
print("bien:", np.sin(np.radians(30)).round(3))'''), md('''
Para NumPy, 30 son 30 **radianes**, casi cinco vueltas enteras. No avisa; da un número que no viene a cuento. Es el mismo fallo de la mano rota de P0.4. En C1.4 verás por qué se empeña en usar esa unidad.

> **Para recordar:** con el péndulo colgando, el **seno** es lo que se va de lado, y el **coseno**, lo que baja. Con un palo más largo, se multiplica por el largo.
'''), *turno('''
Escribe la función que dice dónde está la bola: el **lado** y la **altura sobre el suelo**. La bisagra está a 0,7 metros del suelo, y la bola, por debajo: 0,7 menos la bajada.

Si aciertas, la celda dibuja una cruz blanca donde tu función dice que está la bola. **Tiene que caer en el centro de cada una.**
''', '''def punta(grados, largo):
    angulo = np.radians(grados)
    lado = ...
    altura = ...
    return [lado, altura]

comprueba(limpio(np.array(punta(90, 0.4))), [0.4, 0.7])
comprueba(limpio(np.array(punta(30, 0.4))), [0.2, 0.354])
if limpio(np.array(punta(30, 0.4))) == [0.2, 0.354]:
    poner_cruces(punta, [-100, -40, 20, 70, 150])''', [
    '''    lado = largo * np.sin(angulo)''',
    '''    altura = 0.7 - largo * np.cos(angulo)'''],
    "El lado es el largo por el seno. La bajada, el largo por el coseno. Y la altura es 0,7 menos la bajada.",
    "Fíjate en las de −100 y 150 grados. A −100 el lado sale negativo, que es la izquierda. Y a 150, el coseno es negativo: la bola «baja» menos que nada, es decir, está **por encima** de la bisagra. Los signos trabajan solos.",
    titulo="Dónde está la punta"), md('''
Esto que has escrito tiene un nombre muy serio: **cinemática directa**. De los ángulos a la posición de la punta. En el tema 3.6 lo harás para un dedo con cuatro bisagras seguidas, y no será más que esto, cuatro veces.
'''), md('''
## 5. Lo que ve la mano: el ángulo, sin sensor

### 5.1. El camino contrario

El ojo ve la bola: sabe su lado y su bajada. ¿Puede saber el **ángulo**? Es la pregunta al revés, y NumPy también tiene la respuesta: `np.arctan2(lado, bajada)`. Le das los dos lados del triángulo y te devuelve el ángulo que forman. En radianes, como siempre.

(El nombre viene de *arcotangente*. El 2, de que recibe dos números. No hace falta saber más.)
'''), *turno('''
Escribe la función que calcula el ángulo, en **grados**, a partir del lado y la bajada.

Si aciertas, el péndulo se balancea durante dos segundos mientras el ojo lo mira 100 veces. La gráfica compara el ángulo que **ve** con el que marca el sensor de la bisagra.
''', '''def angulo_visto(lado, bajada):
    return ...

comprueba(limpio(angulo_visto(0.4, 0), 1), 90.0)
comprueba(limpio(angulo_visto(-0.3, 0.3), 1), -45.0)
if limpio(angulo_visto(-0.3, 0.3), 1) == -45:
    abrir_pendulo(0.4)
    girar_a(60)
    tiempos, vistos, reales = [], [], []
    for _ in range(100):
        tiempos.append(datos.time)
        vistos.append(angulo_visto(*ver_bola()))
        reales.append(angulo_del_pendulo())
        mujoco.mj_step(modelo, datos, nstep=10)
    plt.figure(figsize=(8, 3.6))
    plt.plot(tiempos, reales, color=GRIS, linewidth=5, alpha=0.5, label="sensor")
    plt.plot(tiempos, vistos, ".", color=ROJO, label="ojo")
    plt.xlabel("tiempo (segundos)")
    plt.ylabel("ángulo (grados)")
    plt.legend()
    plt.show()
    diferencias = np.abs(np.array(vistos) - np.array(reales))
    print("El ojo se equivoca", con_coma(diferencias.mean(), 2), "grados de media, y como mucho", con_coma(diferencias.max(), 2))''', [
    '''    return np.degrees(np.arctan2(lado, bajada))'''],
    "`np.arctan2(lado, bajada)` da radianes. ¿Con qué se pasan a grados?",
    "El asterisco de `angulo_visto(*ver_bola())` reparte los dos números que devuelve `ver_bola` entre los dos huecos de tu función.",
    titulo="Del dibujo al ángulo"), md('''
El ojo acaba de sustituir a un sensor. Muchos robots de fábrica hacen exactamente esto cuando no se puede poner un sensor en la pieza: le pintan una marca y la miran.

### 5.2. ¿Qué marca el ritmo?

Has visto la onda: va y vuelve, siempre al mismo compás. ¿De qué depende lo que tarda? Hay tres sospechosos: lo que **pesa** la bola, lo **largo** que es el palo y **desde dónde** la sueltas. Apuesta antes de ejecutar.
'''), code('''print("palo (m) | bola (kg) | desde (grados) | tarda en ir y volver (s)")
for largo, masa, grados in [(0.4, 0.2, 10), (0.4, 2, 10), (0.4, 0.2, 30), (0.4, 0.2, 90), (0.15, 0.2, 10), (0.6, 0.2, 10)]:
    print(f"{con_coma(largo, 2):>8} | {con_coma(masa):>9} | {grados:>14} | {con_coma(ritmo(largo, masa, grados), 2):>10}")'''), md('''
- **El peso, nada.** Es lo mismo que en P1.3: la gravedad tira más de la bola pesada, pero la pesada se resiste más.
- **Desde dónde, muy poco**, mientras no sea exagerado. Por eso un reloj de péndulo sigue en hora aunque el balanceo se vaya haciendo más corto.
- **El largo es quien manda.** Con el palo **cuatro veces** más largo, de 0,15 a 0,6, tarda **el doble**. En C1.4 sabrás por qué el doble y no cuatro veces más.

Compruébalo contigo: al andar, los brazos y las piernas se balancean como péndulos. Por eso los niños dan pasitos rápidos, y las jirafas parece que van a cámara lenta.

**Buen sitio para parar.**
'''), md('''
## 6. Tu dedo también es un péndulo

### 6.1. Mirarse de lado

Volvemos a la mano. Hasta ahora el ojo la miraba en diagonal; hoy lo ponemos **a un lado**, a la altura del índice. Solo se mueve su nudillo.
'''), code('''mirar_de_lado()
fotos, sitios = [], []
for orden in [0, 30, 60, 90, 110]:
    siente, columna_vista, fila_vista = probar_orden(orden)
    fotos.append(foto())
    sitios.append([orden, siente, columna_vista, fila_vista])
    print(f"orden {orden:>3} | siente {con_coma(siente):>5} grados | ve la yema en la columna {columna_vista} y la fila {fila_vista}")

mediapy.show_images([fotos[0], fotos[2], fotos[3]], titles=["orden 0", "orden 60", "orden 90"], width=320)
plt.figure(figsize=(5.6, 4.2))
plt.plot([s[2] for s in sitios], [s[3] for s in sitios], "o", color=ROJO, markersize=9)
for s in sitios:
    plt.text(s[2] + 6, s[3] + 3, str(s[0]), fontsize=10)
plt.gca().invert_yaxis()
plt.gca().set_aspect("equal")
plt.xlabel("columna")
plt.ylabel("fila")
plt.title("Dónde ve la yema con cada orden")
plt.show()'''), md('''
Un **arco de círculo**. El mismo que el de la bola.

Con una diferencia: aquí el ángulo 0 no es «colgando hacia abajo», sino «tumbado, apuntando a la derecha». Así que el lado y la altura **se cambian los papeles**:

```text
   péndulo:  el 0 cuelga            dedo:  el 0 está tumbado

        ●─ ─ ─                              ⬤ yema
        │╲                                 ╱
        │ ╲                               ╱
        │  ╲                             ╱ )  ángulo
        │   ⬤                    nudillo ●─ ─ ─ ─
     lado   = seno                  lado   = coseno
     bajada = coseno                subida = seno
```

No hay que memorizarlo. Hazte siempre la misma pregunta: **con el ángulo 0, ¿cuál de los dos es todo y cuál es nada?** El que es todo es el coseno, porque el coseno de 0 es 1. El que es nada es el seno.

### 6.2. La curva se vuelve recta

En C0.5 la relación entre el ángulo y lo que ve la cámara era una **curva**, y una recta solo servía en un trocito. Mira qué pasa si en el eje de abajo ponemos el **coseno** del ángulo, en vez del ángulo:
'''), code('''siente = np.array([s[1] for s in sitios])
columnas = np.array([s[2] for s in sitios])

figura, (izquierda, derecha) = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
izquierda.plot(siente, columnas, "o-", color=ROJO)
izquierda.set_xlabel("ángulo (grados)")
izquierda.set_ylabel("columna de la yema")
derecha.plot(np.cos(np.radians(siente)), columnas, "o-", color=AZUL)
derecha.set_xlabel("coseno del ángulo")
plt.show()'''), md('''
**Una recta.** Son los mismos cinco datos. No ha cambiado la mano; ha cambiado **cómo la miramos**. La columna no depende «del ángulo», sino de su coseno, y con él todo es sencillo:

- columna = $m$ × coseno + $b$
- fila = $m$ × seno + $b$, con otros $m$ y $b$

Y para conocer una recta entera bastan **dos puntos**.
'''), *turno('''
Recupera de C0.5 la recta que pasa por dos puntos, $(x_1, y_1)$ y $(x_2, y_2)$: primero la pendiente $m$, y después la $b$, que es $y_1 - m \\cdot x_1$.

Si aciertas, la mano aprende su dedo con **dos fotos**: una con la orden 0 y otra con la orden 90.
''', '''def recta_por(x1, y1, x2, y2):
    m = ...
    b = ...
    return m, b

comprueba(recta_por(1, 5, 3, 9), (2.0, 3.0))

def aprender_dedo(orden1, orden2):
    """Dos posturas, dos fotos y dos rectas: la de las columnas y la de las filas."""
    siente1, columna1, fila1 = probar_orden(orden1)
    siente2, columna2, fila2 = probar_orden(orden2)
    a1, a2 = np.radians(siente1), np.radians(siente2)
    return recta_por(np.cos(a1), columna1, np.cos(a2), columna2), recta_por(np.sin(a1), fila1, np.sin(a2), fila2)

if recta_por(1, 5, 3, 9) == (2, 3):
    mi_dedo = aprender_dedo(0, 90)
    print("columna =", con_coma(mi_dedo[0][0]), "× coseno +", con_coma(mi_dedo[0][1]))
    print("fila    =", con_coma(mi_dedo[1][0]), "× seno +", con_coma(mi_dedo[1][1]))''', [
    '''    m = (y2 - y1) / (x2 - x1)''',
    '''    b = y1 - m * x1'''],
    "La pendiente es lo que cambia la y entre lo que cambia la x.",
    "Hay un regalo escondido en esos números. Sigue leyendo.",
    titulo="Aprender con dos fotos"), md('''
### 6.3. El nudillo que nunca ha visto

Mira las dos $b$. Son la columna y la fila cuando el coseno y el seno valen cero, es decir, **el centro del círculo**. Y el centro del círculo es la bisagra: **el nudillo**.

El nudillo no lleva ninguna marca de color. El ojo nunca lo ha buscado, ni sabe qué aspecto tiene. Y sin embargo, viendo girar la yema, la mano sabe dónde está. Las dos $m$, sin mirar el signo, son lo que mide el dedo en la foto, del nudillo a la yema: unos 100 píxeles. (La de las filas es negativa porque en una foto las filas se cuentan hacia abajo.)
'''), code('''if type(recta_por(1, 5, 3, 9)[0]) == float:
    mi_dedo = aprender_dedo(0, 90)
    nudillo = [mi_dedo[0][1], mi_dedo[1][1]]
    ordenar("indice", 50)
    dejar_pasar(1)
    plt.figure(figsize=(7, 5.25))
    plt.imshow(foto())
    vuelta = np.radians(np.arange(-20, 131))
    plt.plot(nudillo[0] + mi_dedo[0][0] * np.cos(vuelta), nudillo[1] + mi_dedo[1][0] * np.sin(vuelta), "--", color="white", linewidth=1.5)
    plt.plot(*nudillo, "+", color="yellow", markersize=22, markeredgewidth=3)
    plt.text(nudillo[0] - 12, nudillo[1] + 34, "aquí cree que está su nudillo", color="yellow", ha="center", fontsize=11)
    plt.axis("off")
    plt.show()
    print("Cree que su nudillo está en la columna", con_coma(nudillo[0], 0), "y la fila", con_coma(nudillo[1], 0))
    print("El simulador dice: columna", con_coma(nudillo_de_verdad()[0], 0), "y fila", con_coma(nudillo_de_verdad()[1], 0))
    print("Y gira alrededor de la línea", datos.joint("if_mcp").xaxis.round().astype(int).tolist())
else:
    print("Primero, el ejercicio de la recta")'''), md('''
La línea de rayas blancas es el camino que **imagina** para su yema, y la cruz amarilla, el nudillo que ha deducido. Con dos fotos, se ha equivocado en 3 píxeles, que son unos 4 milímetros.

Mira también la última línea: la bisagra del nudillo gira alrededor de `0 -1 0`. Es **la misma línea** que escribiste tú para tu péndulo.

### 6.4. Imaginar la yema
'''), *turno('''
Escribe la función que imagina dónde se verá la yema con el dedo en cualquier ángulo. `dedo` trae las dos rectas que ha aprendido: la de las columnas, que va con el **coseno**, y la de las filas, que va con el **seno**.

La celda la prueba con órdenes que la mano **no ha visto**, y la compara con la recta de C0.5, sin coseno, aprendida con las mismas dos fotos.
''', '''def imaginar_yema(grados, dedo):
    (m_columna, b_columna), (m_fila, b_fila) = dedo
    a = np.radians(grados)
    columna_imaginada = ...
    fila_imaginada = ...
    return [columna_imaginada, fila_imaginada]

comprueba(limpio(np.array(imaginar_yema(90, ((100, 200), (-100, 300)))), 1), [200.0, 200.0])
comprueba(limpio(np.array(imaginar_yema(60, ((100, 200), (-100, 300)))), 1), [250.0, 213.4])
if limpio(np.array(imaginar_yema(60, ((100, 200), (-100, 300)))), 1) == [250, 213.4]:
    mi_dedo = aprender_dedo(0, 90)
    m_vieja, b_vieja = recta_por(0, probar_orden(0)[1], 90, probar_orden(90)[1])
    for orden in [20, 45, 70, 110]:
        siente, columna_vista, fila_vista = probar_orden(orden)
        c, f = imaginar_yema(siente, mi_dedo)
        print(f"orden {orden:>3} | imagina ({con_coma(c, 0)}, {con_coma(f, 0)}) y la ve en ({columna_vista}, {fila_vista})",
              f"| la recta de C0.5 falla la columna por {con_coma(abs(m_vieja * siente + b_vieja - columna_vista), 0)} píxeles")''', [
    '''    columna_imaginada = m_columna * np.cos(a) + b_columna''',
    '''    fila_imaginada = m_fila * np.sin(a) + b_fila'''],
    "Las dos son $y = m x + b$. En la primera, la x es el coseno de `a`; en la segunda, el seno.",
    "Dos fotos y acierta en todo el recorrido, incluso con la orden 110, que está **fuera** de lo que ha visto. La tabla de 10 posturas de P0.5 no podía hacer eso.",
    titulo="Imaginar la yema"), md('''
> **Para recordar:** cuando algo gira, no preguntes por el ángulo: pregunta por su seno y su coseno. Con ellos, lo que era una curva se vuelve una recta.
'''), md('''
## 7. Dónde está el aprendizaje

Compara con P0.5, donde la mano hizo su retrato: barrió cada motor con muchas posturas y apuntó lo que veía. Hoy, con **dos** fotos, sabe más. ¿Qué ha cambiado?

Que hoy **conoce la forma** de la respuesta. Sabe que un dedo gira, y que lo que gira dibuja un círculo. Solo le faltaban unos pocos números, y dos fotos bastan para encontrarlos. En P0.5 no sabía nada, y tenía que preguntarlo todo.

Es un equilibrio que verás durante todo el curso:

| | Sabe la forma | No sabe la forma |
|---|---|---|
| Cuántos ejemplos necesita | Muy pocos | Muchos |
| Qué pasa fuera de lo que ha visto | Suele acertar | Suele fallar |
| Qué pasa si la forma **no** es esa | Falla siempre, por más que aprenda | Se adapta |

En el tema 3.4 la mano aprenderá esto mismo con una **red**, sin que nadie le hable de círculos. Necesitará cientos de ejemplos. Y en el 3.6 las enfrentarás: tu geometría contra su red.

**Dónde falla la comparación con un bebé.** Un bebé no calcula senos. Pero tampoco empieza de cero: su cerebro viene preparado para un cuerpo con articulaciones que giran. Lo que aquí hemos puesto nosotros con el coseno, en él lo puso la evolución.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| `hinge`, la bisagra | En 2.1, donde recorrerás las 16 de la mano |
| Seno y coseno | En 2.4, para saber cómo dibuja la cámara; en 3.6, para el dedo entero |
| Del ángulo a la punta | En 5.3, al revés: qué ángulos hacen falta para llegar a un sitio |
| Elegir bien qué se le da a la recta | En 3.4: buena parte de lo que hace una red es encontrar sola esos «cosenos» |
'''), md('''
## 8. Hito 1.4

**Predices dónde está la punta para cualquier ángulo, y la mano predice dónde se verá su yema.**

El hito usa `punta`, `angulo_visto`, `recta_por` e `imaginar_yema`. Pide:

1. **Ocho péndulos** con el largo y el ángulo al azar, en cualquier punto de la vuelta: tu función acierta con menos de 1 milímetro de error.
2. **Cinco ángulos leídos con el ojo**, sin sensor: menos de 2 grados de error.
3. La mano vuelve a aprender su índice con **otras dos fotos**, elegidas al azar, e imagina cinco posturas nuevas: menos de 4 píxeles de error.
'''), code('''fallos = 0
azar = np.random.default_rng(14)

peor_punta, peor_ojo = 0, 0
for n in range(8):
    largo, grados = round(float(azar.uniform(0.2, 0.5)), 2), int(azar.integers(-179, 180))
    abrir_pendulo(largo)
    girar_a(grados)
    lado, bajada = medir_punta()
    respuesta = limpio(np.array(respuesta_de(punta, grados, largo)), 6) if type(respuesta_de(punta, grados, largo)) == list else ...
    if type(respuesta) != list:
        print("punta no devuelve dos números. Revisa el apartado 4")
        fallos = fallos + 1
        break
    peor_punta = max(peor_punta, 1000 * float(np.hypot(respuesta[0] - lado, respuesta[1] - (0.7 - bajada))))
    if n < 5:
        visto = respuesta_de(angulo_visto, *ver_bola())
        if visto is ... or type(visto) == str:
            print("angulo_visto no devuelve un número. Revisa el apartado 5")
            fallos = fallos + 1
            break
        peor_ojo = max(peor_ojo, float(abs(visto - grados)))
else:
    print("Tu función se equivoca, como mucho,", con_coma(peor_punta, 2), "milímetros")
    print("El ojo se equivoca, como mucho,", con_coma(peor_ojo), "grados")
    fallos = fallos + (peor_punta >= 1) + (peor_ojo >= 2)

mirar_de_lado()
primera, segunda = int(azar.integers(0, 25)), int(azar.integers(80, 105))
if type(recta_por(1, 5, 3, 9)[0]) != float or type(imaginar_yema(60, ((1, 0), (1, 0)))[0]) != np.float64:
    print("Falta alguna función del apartado 6")
    fallos = fallos + 1
else:
    dedo = aprender_dedo(primera, segunda)
    print("La mano ha aprendido su dedo con las órdenes", primera, "y", segunda)
    for orden in azar.integers(0, 111, 5).tolist():
        siente, columna_vista, fila_vista = probar_orden(orden)
        c, f = imaginar_yema(siente, dedo)
        error = float(np.hypot(c - columna_vista, f - fila_vista))
        print(f"  orden {orden:>3}: imagina la yema a {con_coma(error)} píxeles de donde está")
        if error >= 4:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 1.4 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.hypot(a, b)` | La distancia en línea recta cuando te has ido `a` de lado y `b` de alto. Es la cuenta que explica C1.4 |
| `for … else:` | El `else` de un bucle se ejecuta solo si el bucle ha llegado al final sin un `break` |
| `fallos + (peor_punta >= 1)` | Una comparación vale 1 si es verdad y 0 si no: así se suma un fallo sin escribir un `if` |
'''), md('''
## 9. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G, el cubo y el carril son los de antes. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `abrir_pendulo(largo, masa)` | Abre `mundo_pendulo` cambiando esos dos números del texto |
| `girar_a(grados)` | Coloca la bisagra en ese ángulo, con el péndulo quieto |
| `soltar(grados, segundos)` | El diario del balanceo: tiempo y ángulo |
| `ritmo(largo, masa, grados)` | Cronometra desde que pasa por abajo hasta que vuelve a pasar en el mismo sentido |
| `balanceo()` | El vídeo del apartado 2. La imagen de debajo se hace con `np.min`: de todas las fotos, cada píxel se queda con el valor más oscuro, y así las bolas se ven todas a la vez |
| `medir_punta()` | Lee en el simulador dónde está la bola |
| `ver_bola()` | Lo mismo, pero mirando: busca el rojo y pasa de píxeles a metros |
| `poner_cruces(funcion, angulos)` | Junta varias posturas y pinta lo que dice tu función |
| `mirar_de_lado()` | Vuelve al mundo de la mano y coloca la cámara a la altura del índice, mirando a lo largo de la y |
| `probar_orden(orden)` | Mueve el índice, espera un segundo y devuelve lo que siente y lo que ve |
| `nudillo_de_verdad()` | Le pregunta al simulador dónde está la bisagra y calcula en qué punto de la foto cae. Es la cuenta del tema 2.4 |
'''), md('''
## 10. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Números sin sentido en un seno o un coseno | Le has dado grados. Pasa antes por `np.radians` |
| Las cruces salen todas giradas o en espejo | Has cambiado el seno por el coseno, o un signo. Prueba con ángulo 0: el lado tiene que ser 0 |
| Las cruces salen por encima de la bisagra | Has sumado la bajada en vez de restarla |
| `angulo_visto` da entre −3 y 3 | Está en radianes. Falta `np.degrees` |
| `angulo_visto` da 0 donde debería dar 90 | Has puesto la bajada antes que el lado |
| `ZeroDivisionError` en `recta_por` | Los dos puntos tienen la misma x: has restado un valor de sí mismo |

## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Bisagra (`hinge`) | Una articulación que solo permite girar alrededor de una línea, su eje |
| Péndulo | Algo que cuelga de una bisagra y se balancea |
| Seno | Con un palo de 1 metro que cuelga, lo que la punta se va de lado |
| Coseno | Con un palo de 1 metro que cuelga, lo que la punta queda por debajo |
| `np.arctan2(lado, bajada)` | El ángulo que forman esos dos lados, en radianes |
| Cinemática directa | Calcular dónde está la punta a partir de los ángulos |

**Sigue en C1.4**, el cuaderno de ciencia: qué es de verdad un radián, por qué el seno es una onda, y por qué la fila y la columna se reparten el trabajo de mirar.
''')]
