"""El cuaderno P3.6: la cinemática directa, con geometría, y comparada con la red. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, PLANO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- O. Lo que usa este cuaderno ---
montar_ojo()

def dibujar_flechas(puntos, titulo=""):
    """El dedo visto de lado: articulaciones, y las flechas que van de una a otra."""
    figura, cuadro = plt.subplots(figsize=(6.5, 4))
    puntos = np.array(puntos, float)
    for uno, otro in zip(puntos, puntos[1:]):
        cuadro.annotate("", xy=otro, xytext=uno, arrowprops=dict(arrowstyle="-|>", color=ROJO, lw=2.5))
    cuadro.plot(puntos[:-1, 0], puntos[:-1, 1], "o", color="#3b444b", markersize=8)
    cuadro.plot(*puntos[-1], "o", color=ROJO, markersize=11)
    cuadro.set_xlim(-80, 130)
    cuadro.set_ylim(90, 250)
    cuadro.set_aspect("equal")
    cuadro.set_xlabel("hacia delante (mm)")
    cuadro.set_ylabel("hacia arriba (mm)")
    cuadro.set_title(titulo, fontsize=10.5)
    plt.show()

def entrenar_red_de(dedo, cuantos=500, semilla=0):
    """La red de P3.5 para ese dedo. Devuelve cómo predecir con ella."""
    d = DEDOS.index(dedo)
    ordenes, sitios = balbucear_midiendo(cuantos, np.random.default_rng(35))
    x, y = ordenes[:, 4 * d:4 * d + 4], sitios[:, d]
    torch.manual_seed(semilla)
    tensor = lambda tabla: torch.tensor(tabla, dtype=torch.float32)
    zx, zy = tensor((x - x.mean(axis=0)) / x.std(axis=0)), tensor((y - y.mean(axis=0)) / y.std(axis=0))
    red = torch.nn.Sequential(torch.nn.Linear(4, 64), torch.nn.ReLU(), torch.nn.Linear(64, 3))
    optimizador = torch.optim.Adam(red.parameters(), lr=0.005)
    for _ in range(150):
        for lote in torch.randperm(len(zx)).split(32):
            optimizador.zero_grad()
            ((red(zx[lote]) - zy[lote]) ** 2).mean().backward()
            optimizador.step()
    def predecir(angulos):
        with torch.no_grad():
            return red(tensor((np.atleast_2d(angulos) - x.mean(axis=0)) / x.std(axis=0))).numpy() * y.std(axis=0) + y.mean(axis=0)
    return predecir

print("Taller listo. Hoy, geometría.")
'''

P = [md(r'''
# P3.6 · Rayos X

**Etapa 3, se reconoce. Cuaderno de práctica.** Va después de C3.5.

## Qué vas a hacer hoy

La red de P3.5 sabe dónde acaba la yema porque lo ha **vivido** quinientas veces. Hay otra manera de saberlo, sin moverse ni una vez: con el plano de la mano y una idea de hace siglos, **girar una flecha**.

En robótica se llama *cinemática directa*: de los ángulos, al sitio. La lleva dentro todo robot industrial.

Al terminar:

- Sabrás qué es un **vector** y qué es una **matriz**, usándolos. Son más fáciles que su nombre.
- Calcularás el sitio de cualquier yema con un error de **milésimas** de milímetro.
- Dibujarás el **esqueleto** de la mano encima de su propia foto.
- Y enfrentarás la geometría con la red, para saber cuándo conviene cada una.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Cuánto falla la red de P3.5 en posturas nuevas?", "Menos de un milímetro."),
    ("Un palo de largo 1, inclinado un ángulo: ¿cuánto avanza y cuánto sube?", "Avanza el coseno y sube el seno. Es C1.4."),
    ("¿Alrededor de qué gira una bisagra?", "De su eje: la línea que no se mueve."),
]), md('''
## 1. Preparar el taller

El de siempre, y el plano de la mano que da el fabricante.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + PLANO + CORRECTOR + EXTRA, True), md('''
## 2. Un vector es una flecha

Un **vector** es una flecha: dice **hacia dónde** y **cuánto**. Se escribe con tantos números como direcciones haya. `[36, 0, 0]` es «36 milímetros hacia delante, nada de lado y nada hacia arriba».

- Para ir de un punto a otro: **el de llegada menos el de salida**.
- Para seguir una flecha y luego otra: **se suman**.
- Su largo: Pitágoras.

El plano del fabricante da los puntos. Con la mano estirada, las articulaciones del índice están aquí:
'''), code('''plano = plano_del_fabricante("indice")
for nombre, punto, eje in zip(NOMBRES[:4], plano["centros"], plano["ejes"]):
    print(f"{nombre:<16} está en {numeros(punto, 1)} y gira alrededor de {eje}")
print(f"{'la yema':<16} está en {numeros(plano['yema'], 1)}")'''), *turno('''
Escribe la flecha que va de un punto a otro, y su largo.

La celda mide con ellas los huesos del índice.
''', '''def flecha(desde, hasta):
    return ...

def largo(vector):
    return ...

comprueba([numeros(respuesta_de(flecha, np.array([1.0, 1, 1]), np.array([4.0, 5, 1]))), limpio(respuesta_de(largo, np.array([3.0, 4, 0])))], [[3.0, 4.0, 0.0], 5.0])
if hecho(flecha, np.ones(3), np.ones(3)) and hecho(largo, np.ones(3)):
    nudillo, _, medio, punta = plano["centros"]
    for nombre, a, b in [("del nudillo al medio", nudillo, medio), ("del medio a la punta", medio, punta), ("de la punta a la yema", punta, plano["yema"])]:
        print(f"{nombre:<22} {numeros(flecha(a, b), 1)} → mide {con_coma(largo(flecha(a, b)))} mm")''', [
    '''    return hasta - desde''',
    '''    return np.sqrt((vector ** 2).sum())'''],
    "`hasta - desde`, y `np.sqrt((vector ** 2).sum())`.",
    "Tres huesos, tres flechas. Si las sumas todas, vas del nudillo a la yema.",
    titulo="Las flechas del índice"), md(r'''
## 3. Girar una flecha

Mira el índice **de lado**. Solo hay dos direcciones: hacia delante y hacia arriba. ¿Qué pasa si giras una flecha?

- Una flecha que apunta hacia **delante**, `[1, 0]`, girada un ángulo $\theta$, acaba en $[\cos\theta, \sin\theta]$. Lo viste en C1.4.
- Una que apunta hacia **arriba**, `[0, 1]`, acaba en $[-\sin\theta, \cos\theta]$: se cae hacia atrás.

Y cualquier otra flecha es un poco de la primera más un poco de la segunda. Así que basta con saber dónde acaban esas dos. Se apuntan en una tablita, cada una en su **columna**:

$$M = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$

Eso es una **matriz de giro**. Para usarla se escribe `M @ flecha`, y NumPy hace la cuenta: *tanto de la primera columna, más tanto de la segunda*.
'''), *turno('''
Escribe la matriz. `c` y `s` ya son el coseno y el seno. Las filas van entre corchetes: `np.array([[..., ...], [..., ...]])`.
''', '''def giro_de_lado(grados):
    c, s = np.cos(np.radians(grados)), np.sin(np.radians(grados))
    return ...

prueba = giro_de_lado(90)
comprueba(prueba if prueba is ... else numeros(prueba @ np.array([2.0, 1.0]) + 0.0), [-1.0, 2.0])
if hecho(giro_de_lado, 90):
    for grados in [0, 30, 90]:
        print(f"la flecha [36, 0], girada {grados:>2} grados: {numeros(giro_de_lado(grados) @ np.array([36.0, 0]), 1)}")''', [
    '''    return np.array([[c, -s], [s, c]])'''],
    "`np.array([[c, -s], [s, c]])`. La primera columna es dónde acaba «delante»; la segunda, dónde acaba «arriba».",
    "Una matriz es una **máquina de transformar flechas**: entra una, sale otra. No hay que tenerle más respeto que a una tostadora.",
    titulo="La matriz de giro"), md('''
## 4. El dedo entero, de lado

El dedo es una cadena de tres flechas. Y aquí está el detalle que lo decide todo: cuando giras el **nudillo**, giran **las tres**. Cuando giras el **medio**, las dos últimas. Cuando giras la **punta**, solo la última. Así que cada hueso gira **la suma** de los ángulos que lleva por delante:

| Hueso | Gira |
|---|---|
| Del nudillo al medio | nudillo |
| Del medio a la punta | nudillo + medio |
| De la punta a la yema | nudillo + medio + punta |
'''), *turno('''
Pon cada articulación a continuación de la anterior, sumando su flecha girada. La primera ya está hecha.
''', '''de_lado = lambda punto: punto[[0, 2]]                       # nos quedamos con «delante» y «arriba»
A, B, C, D = [de_lado(p) for p in (plano["centros"][0], plano["centros"][2], plano["centros"][3], plano["yema"])]
hueso_1, hueso_2, hueso_3 = B - A, C - B, D - C

def dedo_de_lado(nudillo, medio, punta):
    p0 = A
    p1 = p0 + giro_de_lado(nudillo) @ hueso_1
    p2 = ...
    p3 = ...
    return [p0, p1, p2, p3]

if not hecho(dedo_de_lado, 30, 40, 20): print("✏ Todavía no: faltan p2 y p3, o la matriz del ejercicio anterior")
else:
    comprueba(numeros(dedo_de_lado(30, 40, 20)[3], 1), [49.6, 213.4])
    dibujar_flechas(dedo_de_lado(30, 40, 20), "nudillo 30, medio 40, punta 20")
    postura = [30, 0, 40, 20] + RELAJADA[4:]
    ponerse(postura)
    print("Con geometría, la yema está en", numeros(dedo_de_lado(*np.array(sensores())[[0, 2, 3]])[3], 2))
    print("MuJoCo dice                  ", numeros(de_lado(donde_estan()[0]), 2))''', [
    '''    p2 = p1 + giro_de_lado(nudillo + medio) @ hueso_2''',
    '''    p3 = p2 + giro_de_lado(nudillo + medio + punta) @ hueso_3'''],
    "`p1 + giro_de_lado(nudillo + medio) @ hueso_2`, y después `p2 + giro_de_lado(nudillo + medio + punta) @ hueso_3`.",
    "La mano no se ha movido **ni una vez** para saberlo. Quinientos balbuceos, cambiados por tres sumas y tres giros.",
    titulo="Tres flechas en cadena"), md('''
**Buen sitio para parar.**
'''), md(r'''
## 5. En el espacio

De lado ha sido fácil porque las tres bisagras tienen el mismo eje. Pero el motor **lado** gira alrededor de otro, y las del pulgar miran cada una hacia un sitio.

En el espacio hay tres direcciones, así que la matriz tiene **tres columnas**: dónde acaba «delante» (x), dónde acaba «de lado» (y) y dónde acaba «arriba» (z). Si giras alrededor de un eje, la flecha de ese eje **no se mueve**, y las otras dos giran como antes:

$$\text{alrededor de } x: \begin{bmatrix} 1 & 0 & 0 \\ 0 & c & -s \\ 0 & s & c \end{bmatrix} \qquad \text{alrededor de } y: \begin{bmatrix} c & 0 & s \\ 0 & 1 & 0 \\ -s & 0 & c \end{bmatrix}$$
'''), *turno('''
Falta la de **z**. Es la de lado, `[[c, −s], [s, c]]`, colocada en las dos primeras filas y columnas. En la tercera va la flecha que no se mueve: `[0, 0, 1]`.
''', '''def matriz_de_giro(eje, grados):
    c, s = np.cos(np.radians(grados)), np.sin(np.radians(grados))
    if eje == "x":
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if eje == "y":
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return ...

prueba = matriz_de_giro("z", 90)
comprueba(prueba if prueba is ... else numeros(prueba @ np.array([1.0, 2.0, 3.0]) + 0.0), [-2.0, 1.0, 3.0])''', [
    '''    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])'''],
    "`np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])`.",
    "Comprueba la columna que no gira: es una forma rápida de saber de qué eje es una matriz.",
    titulo="El eje que faltaba"), md('''
### La idea: de la última a la primera

Coge la yema, con la mano estirada. Ahora:

1. Gírala alrededor de la articulación de la **punta**.
2. El resultado, alrededor de la del **medio**.
3. El resultado, alrededor de la del **lado**.
4. El resultado, alrededor del **nudillo**.

¿Por qué en ese orden? Porque así, cuando giras alrededor de cada articulación, las de más atrás **todavía no se han movido**: siguen donde dice el plano.

Y girar un punto alrededor de un **centro** que no es el origen son tres pasos: ve a verlo desde el centro (resta), gira, y vuelve (suma).
'''), *turno('''
Escribe los dos huecos.

- `girar_alrededor`: resta el centro, gira con la matriz y suma el centro.
- El bucle: `reversed(range(4))` va de 3 a 0. En cada vuelta, el punto pasa a ser él mismo, girado alrededor de esa articulación. Los grados van multiplicados por su `sentido`.
''', '''def girar_alrededor(punto, centro, eje, grados):
    return ...

def yema_con_geometria(plano, angulos):
    punto = plano["yema"]
    for n in reversed(range(4)):
        punto = ...
    return punto

comprueba(numeros(respuesta_de(girar_alrededor, np.array([3.0, 1.0, 0.0]), np.array([1.0, 1.0, 0.0]), "z", 90)), [1.0, 3.0, 0.0])
if hecho(girar_alrededor, np.ones(3), np.ones(3), "x", 5) and hecho(yema_con_geometria, plano, [0, 0, 0, 0]):
    for dedo in DEDOS:
        su_plano, d = plano_del_fabricante(dedo), DEDOS.index(dedo)
        ponerse(posturas_al_azar(1, np.random.default_rng(d))[0])
        calculado, medido = yema_con_geometria(su_plano, sensores()[4 * d:4 * d + 4]), donde_estan()[d]
        print(f"{dedo:<8} calculado {numeros(calculado, 2)} | MuJoCo {numeros(medido, 2)} | se separan {con_coma(np.linalg.norm(calculado - medido), 4)} mm")''', [
    '''    return centro + matriz_de_giro(eje, grados) @ (punto - centro)''',
    '''        punto = girar_alrededor(punto, plano["centros"][n], plano["ejes"][n], plano["sentidos"][n] * angulos[n])'''],
    "`centro + matriz_de_giro(eje, grados) @ (punto - centro)`. En el bucle, `girar_alrededor(punto, plano[\"centros\"][n], plano[\"ejes\"][n], plano[\"sentidos\"][n] * angulos[n])`.",
    "**Milésimas de milímetro**, y sirve para los cuatro dedos sin cambiar nada, pulgar incluido. Con otro plano, serviría para un brazo industrial de seis metros.",
    titulo="Cuatro giros"), md('''
> **Para recordar:** cinemática directa es girar la yema alrededor de cada articulación, de la última a la primera.
'''), md('''
## 6. Lo que ve la mano: su esqueleto

Tenemos dónde está cada articulación en el espacio, y `a_pixel` dice en qué píxel se ve cada punto. Dibujémoslo encima de la foto. Los puntos naranjas son las articulaciones, y nadie las ha buscado en la imagen: están **calculadas**.
'''), code('''def esqueleto(dedo, angulos):
    """Dónde está cada articulación y la yema. Cada articulación la mueven solo las que tiene delante."""
    p = plano_del_fabricante(dedo)
    puntos = []
    for hasta, punto in enumerate([*p["centros"], p["yema"]]):
        for n in reversed(range(min(hasta, 4))):
            punto = girar_alrededor(punto, p["centros"][n], p["ejes"][n], p["sentidos"][n] * angulos[n])
        puntos.append(punto)
    return puntos

listo = hecho(girar_alrededor, np.ones(3), np.ones(3), "x", 5) and hecho(yema_con_geometria, plano, [0, 0, 0, 0])
if listo:
    ponerse(RELAJADA)
    fotos = []
    for postura in posturas_al_azar(7, np.random.default_rng(12)):
        mandar(postura)
        for _ in range(9):
            mujoco.mj_step(modelo, datos, nstep=20)
            angulos = sensores()
            fotos.append(rayos_x(foto(), [esqueleto(dedo, angulos[4 * d:4 * d + 4]) for d, dedo in enumerate(DEDOS)]))
    mediapy.show_video(fotos, fps=14, width=560)'''), md('''
**Son los rayos X de la mano, vistos por ella misma.** Sigue los huesos cuando un dedo se dobla y se tapa: el ojo deja de ver la articulación, y el esqueleto **sigue ahí**. Es la primera vez que la mano sabe dónde está una parte de su cuerpo que **no ve**.

**Lo que no sabe.** Usa los ángulos de sus sensores, no la imagen. Si un sensor mintiera, dibujaría el esqueleto en otro sitio, y no notaría que no encaja con la foto. Notarlo es el tema 3.9.
'''), md('''
## 7. Geometría contra red

Las dos hacen lo mismo: de cuatro ángulos, a un sitio. ¿Cuál es mejor?
'''), code('''if listo:
    red = entrenar_red_de("indice")
    ordenes, sitios, angulos = np.array(posturas_al_azar(100, np.random.default_rng(77))), [], []
    for orden in ordenes:
        ir_a(orden)
        sitios.append(donde_estan()[0])
        angulos.append(sensores()[:4])
    sitios, angulos = np.array(sitios), np.array(angulos)
    media = lambda p: con_coma(np.linalg.norm(p - sitios, axis=1).mean(), 3)
    print("posturas nuevas:           geometría", media([yema_con_geometria(plano, a) for a in angulos]), "mm | red", media(red(ordenes[:, :4])), "mm")

    ponerse([88, 0, 90, 70] + RELAJADA[4:])
    print("más doblado que nunca:     geometría", con_coma(np.linalg.norm(yema_con_geometria(plano, sensores()[:4]) - donde_estan()[0]), 3), "mm | red", con_coma(np.linalg.norm(red([88, 0, 90, 70])[0] - donde_estan()[0]), 3), "mm")

    # ahora cambiamos el dedo: el último hueso, 5 milímetros más largo. Ni el plano ni la red lo saben
    pieza = modelo.geom(YEMAS["indice"]).id
    modelo.geom_pos[pieza] *= 1 + 0.005 / np.linalg.norm(modelo.geom_pos[pieza])     # MuJoCo mide en metros
    sitios = []
    for orden in ordenes:
        ir_a(orden)
        sitios.append(donde_estan()[0])
    sitios = np.array(sitios)
    red_que_repite = entrenar_red_de("indice")
    print("con el dedo 5 mm más largo: geometría", media([yema_con_geometria(plano, a) for a in angulos]), "mm | red", media(red(ordenes[:, :4])), "mm | red que vuelve a balbucear", media(red_que_repite(ordenes[:, :4])), "mm")
    montar_ojo()'''), md('''
| | Geometría | Red |
|---|---|---|
| Qué necesita | El plano exacto | Experiencia |
| Precisión | Perfecta, si el plano es bueno | Muy buena |
| Fuera de lo vivido | Igual de bien | Un desastre |
| Si el cuerpo cambia | Falla **para siempre** | Vuelve a balbucear y se corrige |
| Si no hay fórmula (tela, agua, un roce) | No sirve | Sirve igual |

No hay ganador. Los robots de verdad usan **las dos**: geometría para lo que se sabe escribir, y aprendizaje para lo que no. Saber cuál toca en cada caso es media profesión.
'''), md('''
## 8. La mente del robot
'''), code('''if listo:
    # Prueba 1: un grado de error en un sensor
    centro = np.array(RELAJADA[:4], float)
    for n in range(4):
        torcido = centro.copy()
        torcido[n] += 1
        print(f"Prueba 1. Un grado de error en {NOMBRES[n]:<15} pone la yema a {con_coma(np.linalg.norm(yema_con_geometria(plano, torcido) - yema_con_geometria(plano, centro)), 2)} mm")
    # Prueba 2: ordenes frente a sensores
    ponerse(RELAJADA)
    print("Prueba 2. Con las órdenes en vez de los sensores se equivoca", con_coma(np.linalg.norm(yema_con_geometria(plano, RELAJADA[:4]) - donde_estan()[0]), 2), "mm")
    # Prueba 3: un ángulo que no puede existir
    print("Prueba 3. Con el medio doblado 300 grados, dice que la yema está en", numeros(yema_con_geometria(plano, [0, 0, 300, 0]), 0))'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Los ángulos de sus sensores. Se le escapa todo lo que no sea un ángulo: si un hueso se dobla o se rompe, no lo sabe.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que es exactamente como dice el plano. Lo cree **con fe ciega**: el plano no viene de su experiencia, se lo han dado. En la prueba 1, un solo grado de error en el nudillo son dos milímetros en la yema. Los errores de cerca del cuerpo se pagan más caros lejos.

**3. ¿Cómo decide?**
Girando flechas. Al contrario que la red, **puede explicar** cada paso. Y aun así, en la prueba 3 contesta tan tranquila a un ángulo imposible: atraviesa su propio dedo.

**4. ¿Qué ha cambiado dentro al aprender?**
**Nada.** No ha aprendido. Esta es la pregunta que más separa las dos maneras: aquí todo el saber es del fabricante y tuyo.

**5. ¿Qué ayuda necesita ahora?**
Poder dudar del plano: comparar el sitio que calcula con el que ve, y corregir los números del plano cuando no coincidan. Es justo el tema 3.9, y mezcla lo mejor de las dos.
'''), md('''
## 9. Dónde está el aprendizaje

Hoy no ha aprendido la mano: has aprendido **tú**. Y ha servido para saber cuánto vale lo de la red. Con quinientos intentos a ciegas, sin plano, sin senos y sin saber lo que es una articulación, se queda a menos de un milímetro de la respuesta exacta.

**Con un bebé.** Nadie nace con el plano de su cuerpo, entre otras cosas porque cambia cada mes. Lo tiene que construir viviendo, como la red. Y sin embargo tú, de mayor, **sabes** que tienes tres huesos en cada dedo. Tienes las dos cosas: la que se siente y la que se explica.

**Dónde falla la comparación.** El dedo de verdad no son palos con bisagras perfectas. Tiene tendones, y la piel de la yema se aplasta. Ningún plano lo describe del todo.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Girar alrededor de cada articulación | En 3.7, para ir al revés: del sitio al ángulo |
| El esqueleto sobre la foto | En 3.8, será el **maestro** que enseñe a ver a una red |
| Un plano que puede estar mal | En 3.9 |
| Matrices de giro | En 6.6, 7.1, 7.5, y en todo el brazo de la etapa 8 |
'''), md('''
## 10. Hito 3.6

**Coincidir con MuJoCo, con 0,1 milímetros de margen.**

El hito prueba tu `yema_con_geometria` en los **cuatro dedos** con 60 posturas al azar, algunas mucho más forzadas que las del balbuceo, y exige que **ninguna** se separe más de 0,1 mm. Después, a ciegas: calcula en qué píxel se verán las yemas, y lo compara con la foto.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 5")
    fallos = 1
else:
    azar = np.random.default_rng(360)
    lejos, pixeles = {dedo: [] for dedo in DEDOS}, []
    for prueba in range(60):
        if prueba < 30:
            postura = posturas_al_azar(1, azar)[0]
        else:
            postura = azar.uniform(np.array(MINIMOS) * 0.8, np.array(MAXIMOS) * 0.8).tolist()     # de las difíciles
        ponerse(postura)
        mujoco.mj_forward(modelo, datos)
        angulos, medidos = sensores(), donde_estan()
        vistas = yemas_de(foto())
        for d, dedo in enumerate(DEDOS):
            calculado = np.asarray(respuesta_de(yema_con_geometria, plano_del_fabricante(dedo), angulos[4 * d:4 * d + 4]))
            lejos[dedo].append(np.linalg.norm(calculado - medidos[d]) if calculado.shape == (3,) else 999)
            if prueba < 30 and calculado.shape == (3,) and not np.isnan(vistas[d]).any():
                pixeles.append(np.hypot(*(a_pixel(calculado) - vistas[d])))
    for dedo in DEDOS:
        print(f"{dedo:<8} la peor de 60 posturas se separa {con_coma(max(lejos[dedo]), 4)} mm")
        if max(lejos[dedo]) > 0.1:
            fallos = fallos + 1
    print("En la foto, de media, a", con_coma(np.mean(pixeles) if pixeles else 999), "píxeles del centro de cada mancha")
    if not pixeles or np.mean(pixeles) > 8:
        fallos = fallos + 1

if fallos == 0:
    print("HITO 3.6 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `punto[[0, 2]]` | Coge los números de las posiciones 0 y 2: delante y arriba |
| `@` | Multiplicar una matriz por una flecha, o por otra matriz |
| `np.linalg.norm(v)` | El largo de una flecha: tu función `largo`, ya hecha |
| `{dedo: [] for dedo in DEDOS}` | Un diccionario con una lista vacía por dedo |
| `[*p["centros"], p["yema"]]` | Una lista con los cuatro centros y, al final, la yema |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.5. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `plano_del_fabricante(dedo)` | Pone una copia de la mano a cero y apunta dónde está cada articulación y hacia dónde mira su eje |
| `.xanchor`, `.xaxis` | El punto y la dirección de una bisagra, en el espacio |
| `trazo(...)`, `rayos_x(...)` | Oscurecen la foto y pintan encima los huesos y las articulaciones |
| `entrenar_red_de(dedo)` | Todo P3.5 en una función: balbucear, entrenar y devolver cómo predecir |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El dedo se dobla al revés | Un signo del seno cambiado de sitio |
| Va bien con un ángulo y mal con dos | Has empezado por el nudillo. Es de la última a la primera |
| Todo sale desplazado | En `girar_alrededor` falta restar o sumar el centro |
| `matmul: ... mismatch` | Estás multiplicando una matriz de 3 por una flecha de 2, o al revés |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Vector | Una flecha: hacia dónde y cuánto |
| Matriz | Una máquina de transformar flechas. Sus columnas dicen dónde acaba cada flecha básica |
| Matriz de giro | La que solo gira, sin estirar |
| Cinemática directa | De los ángulos, al sitio |

**Sigue en C3.6**, el cuaderno de ciencia: por qué el orden de los giros importa, cómo se deshace un giro y por qué cada capa de tu red **es** una matriz.
''')]
