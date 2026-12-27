"""El cuaderno C6.6: orientación en 3D, cuaterniones, contar vueltas y dificultad creciente. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- T. Dados de colores que flotan ---
CARAS = [("roja", [1, 0, 0], [0.85, 0.12, 0.12, 1]), ("naranja", [-1, 0, 0], [0.95, 0.55, 0.1, 1]), ("verde", [0, 1, 0], [0.05, 0.55, 0.35, 1]),
         ("azul", [0, -1, 0], [0.12, 0.43, 0.84, 1]), ("blanca", [0, 0, 1], [0.97, 0.97, 0.97, 1]), ("amarilla", [0, 0, -1], [0.95, 0.85, 0.15, 1])]

def dados(cuaterniones, separacion=2.2):
    """Una foto de varios dados en fila, cada uno con su orientación."""
    plano, n, mirando = mujoco.MjSpec(), len(cuaterniones), np.radians(210)
    plano.add_texture(name="cielo", type=mujoco.mjtTexture.mjTEXTURE_SKYBOX, builtin=mujoco.mjtBuiltin.mjBUILTIN_FLAT, rgb1=[1, 1, 1], rgb2=[1, 1, 1], width=64, height=64)
    for k, q in enumerate(cuaterniones):
        cuerpo = plano.worldbody.add_body(pos=separacion * (k - (n - 1) / 2) * np.array([np.sin(mirando), -np.cos(mirando), 0]), quat=q)
        cuerpo.add_geom(type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.5] * 3, rgba=[0.1, 0.1, 0.12, 1])
        for _, hacia, color in CARAS:
            hacia = np.array(hacia, float)
            cuerpo.add_geom(type=mujoco.mjtGeom.mjGEOM_BOX, pos=hacia * 0.5, size=np.where(hacia != 0, 0.02, 0.44), rgba=color)
    mundo = plano.compile()
    mesa, vista = mujoco.MjData(mundo), mujoco.MjvCamera()
    mujoco.mj_forward(mundo, mesa)
    mundo.vis.headlight.ambient[:], mundo.vis.headlight.diffuse[:], mundo.vis.headlight.specular[:] = 0.5, 0.5, 0
    vista.lookat[:], vista.distance, vista.azimuth, vista.elevation = [0, 0, 0], 1 + 0.95 * n, 210, -30
    with mujoco.Renderer(mundo, height=240, width=640) as maquina:
        maquina.update_scene(mesa, vista)
        return maquina.render().copy()

X, Y, Z = np.eye(3)                                          # los tres ejes: hacia donde mira la cara roja, hacia la verde y hacia la blanca

def matriz(eje, grados):
    """La matriz de giro de C3.6, para cualquier eje."""
    q, m = np.zeros(4), np.zeros(9)
    mujoco.mju_axisAngle2Quat(q, np.array(eje, float), np.radians(grados))
    mujoco.mju_quat2Mat(m, q)
    return m.reshape(3, 3)

def cuaternion_de(m):
    q = np.zeros(4)
    mujoco.mju_mat2Quat(q, np.array(m).flatten())
    return q

def girar(q, eje, grados):
    """Al dado que está en la orientación q, le da otro giro."""
    giro, sale = np.zeros(4), np.zeros(4)
    mujoco.mju_axisAngle2Quat(giro, np.array(eje, float), np.radians(grados))
    mujoco.mju_mulQuat(sale, giro, np.array(q, float))
    return sale

print("Taller listo.")
'''

C = [md(r'''
# C6.6 · Cómo se dice «está girado»

**Etapa 6, sujeta. Cuaderno de ciencia.** Acompaña a P6.6.

## Qué vas a entender hoy

Decir **dónde** está un cubo es fácil: tres números. Decir **cómo está girado** tiene trampa. Hoy vas a:

1. Ver que girar primero y luego no es lo mismo que luego y primero.
2. Conocer los **cuaterniones**: cuatro números de nombre feo y uso fácil.
3. Medir cuánto se diferencian dos posturas.
4. Contar vueltas mirando, y ver cuándo el ojo cuenta al revés.
5. Aprender algo muy difícil empezando por algo muy fácil.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué dicen las columnas de una matriz de giro?", "Dónde acaban las flechas básicas: delante, de lado y arriba (C3.6)."),
    ("¿Qué es el producto escalar de dos flechas de largo 1?", "El coseno del ángulo que forman (C3.6)."),
    ("¿Qué pasa si un premio casi nunca se consigue?", "Que no hay de dónde aprender (P5.10)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md('''
## 2. El orden importa

Coge un libro. Túmbalo hacia atrás un cuarto de vuelta, y luego gíralo un cuarto de vuelta hacia la derecha. Fíjate en cómo queda. Vuelve a empezar y hazlo **en el otro orden**. No queda igual.

Con los desplazamientos no pasa: dos pasos adelante y uno a la derecha es lo mismo que uno a la derecha y dos adelante. Con los giros, sí.

Cada giro es una matriz. Hacer uno detrás de otro es multiplicarlas, y el **primero** se escribe a la **derecha**, porque es el que toca antes al dado.
'''), *turno('''
Escribe el giro que sale de hacer `primero` y después `segundo`: `segundo @ primero`.
''', '''def uno_y_otro(primero, segundo):
    return ...

prueba = matriz(X, 90), matriz(Z, 90)
comprueba(limpio(respuesta_de(uno_y_otro, *prueba)[:, 1] + 0.0, 0) if hecho(uno_y_otro, *prueba) else Ellipsis, [0.0, 0.0, 1.0])
listo_1 = hecho(uno_y_otro, *prueba)
if listo_1:
    recto = matriz(X, 0)
    asi, asa = uno_y_otro(matriz(X, 90), matriz(Z, 90)), uno_y_otro(matriz(Z, 90), matriz(X, 90))
    mediapy.show_images({"sin girar  |  primero X, luego Z  |  primero Z, luego X": dados([cuaternion_de(m) for m in [recto, asi, asa]])}, width=640)
    print("¿Han quedado igual?", "sí" if np.allclose(asi, asa) else "no")''', [
    '''    return segundo @ primero'''],
    "`segundo @ primero`.",
    "Los mismos dos giros, y dos resultados distintos. A la izquierda, el dado sin tocar: blanco arriba. En el del medio, el verde ha subido arriba. En el de la derecha, arriba está el rojo. Si una mano hace los giros en el orden equivocado, deja el objeto mal **aunque cada giro sea perfecto**.",
    titulo="Uno detrás de otro"), md(r'''
## 3. Un solo giro

En 1775, Leonhard Euler demostró una cosa que parece mentira: hagas los giros que hagas, y en el orden que sea, el resultado se consigue también con **un solo giro** alrededor de **un solo eje**. A lo mejor es un eje torcido, pero uno.

Así que para decir cómo está un objeto basta con el eje y los grados. Un **cuaternión** es eso mismo, guardado de una manera cómoda para hacer cuentas. Son cuatro números:

$$\left(\cos\tfrac{\text{ángulo}}{2},\ \ \sin\tfrac{\text{ángulo}}{2}\cdot\text{eje}\right)$$

El primero dice cuánto **no** ha girado: 1 es nada. Los otros tres son la flecha del eje, más larga cuanto más gira. (La mitad del ángulo es una rareza que tiene su motivo: la verás en el apartado siguiente.)

Lo inventó William Hamilton en 1843, paseando. Se le ocurrió al cruzar un puente de Dublín, y lo grabó en la piedra con una navaja.
'''), *turno('''
`mitad` ya es la mitad del ángulo, en radianes. Junta el coseno y la flecha: `np.append(np.cos(mitad), np.sin(mitad) * np.array(eje))`.
''', '''def cuaternion(eje, grados):
    mitad = np.radians(grados) / 2
    return ...

comprueba(limpio(respuesta_de(cuaternion, Z, 90), 2), [0.71, 0.0, 0.0, 0.71])
listo_2 = listo_1 and hecho(cuaternion, Z, 90)
if listo_2:
    torcido = np.array([1, 1, 1]) / np.sqrt(3)
    mediapy.show_images({"alrededor de la esquina: 0, 40, 80 y 120 grados": dados([cuaternion(torcido, g) for g in [0, 40, 80, 120]], 1.9)}, width=640)
    for nombre, eje, grados in [("nada", Z, 0), ("un cuarto de vuelta", Z, 90), ("media vuelta", Z, 180), ("una vuelta entera", Z, 360)]:
        print(f"{nombre:<20} ", "  ".join(f"{con_coma(n + 0.0, 2):>5}" for n in cuaternion(eje, grados).round(3)))
    print("¿Es el de «primero X, luego Z»?", "sí" if np.allclose(cuaternion(torcido, 120), cuaternion_de(asi)) else "no")''', [
    '''    return np.append(np.cos(mitad), np.sin(mitad) * np.array(eje))'''],
    "`np.append(np.cos(mitad), np.sin(mitad) * np.array(eje))`.",
    "Mira la última línea. Los dos cuartos de vuelta del apartado 2, uno en X y otro en Z, son **un solo giro** de 120 grados alrededor de la línea que va de esquina a esquina. En la foto lo ves a medio camino. Y fíjate en la última fila de la tabla: después de una vuelta entera, los números salen con el signo cambiado, y el dado está como al principio. Vuelve en el apartado siguiente.",
    titulo="Cuatro números"), md('''
## 4. ¿Cuánto les separa?

Una mano tiene que dejar un cubo **así**, y lo ha dejado **asá**. ¿Cuánto le falta? Con cuaterniones es una línea. Se multiplican número a número y se suman, como el producto escalar de C3.6. Si sale 1, están igual.

Una pega: el cuaternión de «nada» es (1, 0, 0, 0), y el de «una vuelta entera», (−1, 0, 0, 0). Y el dado está **igual**. Cada postura tiene dos nombres, uno con cada signo. Por eso se quita el signo.
'''), *turno('''
`parecido` ya es el producto sin signo. El ángulo que falta es el doble del que tiene ese coseno, en grados: `2 * np.degrees(np.arccos(parecido))`.
''', '''def les_separan(a, b):
    parecido = min(1.0, abs(np.dot(a, b)))
    return ...

comprueba([limpio(respuesta_de(les_separan, cuaternion(Z, 0), cuaternion(Z, g)), 1) for g in [30, 180, 360]] if listo_2 and hecho(les_separan, cuaternion(Z, 0), cuaternion(Z, 30)) else Ellipsis, [30.0, 180.0, 0.0])
listo_3 = listo_2 and hecho(les_separan, cuaternion(Z, 0), cuaternion(Z, 30))
if listo_3:
    azar = np.random.default_rng(66)
    sueltos = azar.normal(size=(5000, 4))
    sueltos = sueltos / np.linalg.norm(sueltos, axis=1, keepdims=True)
    lejos = np.array([les_separan(sueltos[n], sueltos[n + 2500]) for n in range(2500)])
    print(f"Dos posturas al azar están a {round(lejos.mean())} grados, de media")
    print(f"A menos de 30 grados: {con_coma(100 * np.mean(lejos < 30))} de cada 100. A menos de 10: {con_coma(100 * np.mean(lejos < 10), 2)}")''', [
    '''    return 2 * np.degrees(np.arccos(parecido))'''],
    "`2 * np.degrees(np.arccos(parecido))`.",
    "Dos posturas al azar están casi en contra: 127 grados. A menos de 10 grados de la buena cae **menos de una de cada mil**. Por eso dejar un objeto en una postura exacta es tan difícil: si pruebas al azar, no aciertas nunca.",
    titulo="Los grados que faltan"), md('''
> **Para recordar:** una postura en el espacio son cuatro números, y dos posturas están separadas por **un** ángulo.

**Buen sitio para parar.**
'''), md('''
## 5. Contar vueltas

En P6.6 la mano gira un cubo sobre la palma, y hay que contar vueltas. Nuestro cubo es azul por los cuatro costados. Girado 90 grados, se ve **igual** que sin girar. El ojo no puede saber si ha dado un cuarto de vuelta o ninguno.

Pero si mira **a menudo**, puede llevar la cuenta. Entre una mirada y la siguiente gira muy poco. Si antes lo veía a 88 grados y ahora a 3, no ha vuelto atrás 85: ha avanzado 5.
'''), *turno('''
Entre dos miradas, lo que ha girado es `ahora - antes`, más o menos algún cuarto de vuelta. Nos quedamos con el más **corto**, entre −45 y 45. El truco: sumar 45, quitar los cuartos enteros con el resto de dividir (`%`) y volver a quitar 45: `(ahora - antes + 45) % 90 - 45`.
''', '''def ha_girado(antes, ahora):
    return ...

comprueba([limpio(respuesta_de(ha_girado, antes, ahora)) for antes, ahora in [(10, 14), (88, 3), (3, 88)]] if hecho(ha_girado, 10, 14) else Ellipsis, [4.0, 5.0, -5.0])
listo_4 = listo_3 and hecho(ha_girado, 10, 14)
if listo_4:
    plt.figure(figsize=(8, 3.2))
    momentos = np.arange(0, 20, 0.01)
    plt.plot(momentos, 50 * momentos, color=GRIS, linewidth=5, alpha=0.4, label="de verdad: 50 grados por segundo")
    for cada, color in [(0.1, VERDE), (0.8, AZUL), (1.0, ROJO)]:
        miradas = np.arange(0, 20, cada)
        visto = (50 * miradas) % 90                          # lo que ve el ojo: siempre entre 0 y 90
        cuenta = np.append(0, np.cumsum([ha_girado(visto[n], visto[n + 1]) for n in range(len(visto) - 1)]))
        plt.plot(miradas, cuenta, "-" if cada == 0.1 else "o-", markersize=3, color=color, label=f"mirando cada {con_coma(cada)} s")
        print(f"Mirando cada {con_coma(cada)} segundos, cuenta {con_coma(cuenta[-1] / 360)} vueltas en {con_coma(miradas[-1])} segundos. Han sido {con_coma(50 * miradas[-1] / 360)}")
    plt.xlabel("segundos")
    plt.ylabel("grados que cuenta")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return (ahora - antes + 45) % 90 - 45'''],
    "`(ahora - antes + 45) % 90 - 45`.",
    "La verde y la azul van clavadas a la verdad. La roja cuenta **al revés**: ve el cubo a 0, a 50, a 10… y como de 50 a 10 el camino corto es hacia atrás, se cree que retrocede. Es lo que les pasa a las ruedas de los carros en las películas del Oeste. La regla: entre dos miradas no puede girar más de **medio** cuarto de vuelta, 45 grados. A 50 grados por segundo, eso son 0,9 segundos.",
    titulo="El camino más corto"), md('''
## 6. De lo fácil a lo difícil

Girar un cubo una vuelta entera sin que se caiga es difícil. Si solo das premio por la vuelta entera, una mano novata no lo consigue **nunca**, y de cero premios no se aprende. En P5.10 lo llamamos premio escaso.

La solución es la del colegio: primero sumar, luego multiplicar. Aquí va una prueba en pequeño. Un tirador con **ocho** articulaciones tiene que dar en una diana de 4 grados. Solo le dicen «dentro» o «fuera». Al empezar está a unos 60 grados.

Hay **niveles**: en el 0 la diana es enorme, y en cada nivel es una quinta parte más pequeña.
'''), *turno('''
¿Cuándo se sube de nivel? Cuando ya acierta la mitad: si `acierto > 0.5`, el nivel siguiente, `nivel + 1`; si no, el mismo. En una línea: `nivel + 1 if acierto > 0.5 else nivel`.
''', '''def nivel_siguiente(nivel, acierto):
    return ...

comprueba([respuesta_de(nivel_siguiente, 3, 0.8), respuesta_de(nivel_siguiente, 3, 0.2)], [4, 3])
listo = listo_4 and hecho(nivel_siguiente, 3, 0.8)

def practicar(como, semilla, vueltas=60, manos=200):
    """Devuelve, vuelta a vuelta, a cuántos grados de la diana está el centro de sus tiros."""
    azar = np.random.default_rng(semilla)
    meta = azar.normal(size=8)
    meta, centro, ancho = 60 * meta / np.linalg.norm(meta), np.zeros(8), np.full(8, 15.0)
    nivel, historia = 0, []
    for vuelta in range(vueltas):
        radio = {"difícil desde el principio": 4, "siempre fácil": 80, "cada vez más difícil": max(4, 80 * 0.8 ** nivel)}[como]
        tiros = centro + ancho * azar.normal(size=(manos, 8))
        dentro = np.linalg.norm(tiros - meta, axis=1) < radio
        if dentro.sum() >= 5:                                # con menos no hay de quién aprender
            centro, ancho = tiros[dentro].mean(axis=0), np.maximum(tiros[dentro].std(axis=0), 1.0)
        nivel = nivel_siguiente(nivel, dentro.mean())
        historia.append(np.linalg.norm(centro - meta))
    return historia

if listo:
    plt.figure(figsize=(8, 3.2))
    for como, color in [("difícil desde el principio", ROJO), ("siempre fácil", AZUL), ("cada vez más difícil", VERDE)]:
        todas = np.array([practicar(como, semilla) for semilla in range(20)])
        plt.plot(todas.mean(axis=0), color=color, linewidth=2, label=como)
        print(f"{como:<28} acaba a {con_coma(todas[:, -1].mean()):>5} grados del centro. Dan en la diana de 4 grados {np.sum(todas[:, -1] < 4)} de 20")
    plt.xlabel("vuelta")
    plt.ylabel("grados hasta el centro")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return nivel + 1 if acierto > 0.5 else nivel'''],
    "`nivel + 1 if acierto > 0.5 else nivel`.",
    "La roja es una raya plana: con la diana de 4 grados no acierta ni una vez, y no hay nada que copiar. La azul aprende un poco al principio y se para: como casi todo le vale, no afina. La verde llega al centro **20 de 20 veces**, y con los mismos tiros que las otras. No ha tirado más: ha tirado siempre a algo que le salía a medias.",
    titulo="Subir de nivel"), md('''
> **Para recordar:** se aprende en la frontera: ni lo que sale siempre, ni lo que no sale nunca.

En P6.6 la dificultad será el **tiempo**: primero, girar bien dos segundos; luego, cuatro; luego, seis.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Restar dos ángulos sin más | De 359 a 1 salen 358 grados | Quédate con el camino corto |
| Multiplicar los giros al revés | El objeto acaba mirando a otro lado | El primero, a la derecha |
| Olvidar que q y −q son lo mismo | Dos posturas iguales parecen opuestas | El producto, sin signo |
| Mezclar el orden de los cuatro números | Todo gira raro | MuJoCo pone el coseno **primero**; otros programas, el último |

## 8. Qué está simplificado

- **Con tres ángulos también se puede** (cabeceo, alabeo y guiñada, como en los aviones). Pero hay posturas donde dos de los tres giran alrededor del mismo eje, y se pierde uno. Los astronautas del Apolo tenían que esquivar esas posturas con su nave. Con cuaterniones no ocurre.
- **La dificultad del ejemplo es un número.** En una mano de verdad son muchos a la vez: tiempo, empujones, pesos, roces.
'''), md('''
## 9. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Orientación | Cómo está girado algo |
| Cuaternión | Cuatro números que dicen alrededor de qué eje y cuánto |
| Simetría | Que algo se vea igual después de girarlo |
| Dificultad creciente (*curriculum*) | Empezar por lo fácil y subir cuando ya sale |

**Sigue en P6.7**, que es opcional: llevar el cubo a una postura pedida. Si no te apetece, salta a **P6.8**: taparle un sentido a la mano y adivinar qué le va a pasar.
''')]
