"""El cuaderno P2.4: el ojo dentro de la mano. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO, OJO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar hoy ---
CENTRO = (239.5, 179.5)                       # el centro de una foto de 480 por 360, contando desde 0
CERRAR = [70, 0, 55, 35] * 3 + [55, 40, 25, 25]
ENSAYOS = posturas_al_azar(20, np.random.default_rng(5))

def bolita(dedo):
    """Dónde está la bolita de ese dedo, en metros: delante, a la izquierda y arriba. Hoy nos lo cuenta el simulador."""
    return datos.geom("bolita_" + dedo).xpos.copy()

def abrir_y_cerrar():
    """La mano se cierra y se abre, vista desde su ojo."""
    ponerse(RELAJADA)
    fotos = []
    for postura in (CERRAR, RELAJADA):
        mandar(postura)
        for _ in range(18):
            mujoco.mj_step(modelo, datos, nstep=6)
            fotos.append(foto())
    return fotos

def probar_sitio(sitio):
    """Monta el ojo ahí y examina el sitio con 20 posturas al azar."""
    montar_ojo(sitio, bolitas=True)
    antes = foto()
    vistas, cerca, tamanos = 0, 9.0, []
    for postura in ENSAYOS:
        ponerse(postura)
        imagen = foto()
        vistas = vistas + all(buscar_yema(imagen, dedo) for dedo in DEDOS)
        for dedo in DEDOS:
            tamanos.append(2 * np.sqrt(es_del_color(imagen, dedo).sum() / np.pi))
            cerca = min(cerca, float(np.sqrt(((bolita(dedo) - sitio) ** 2).sum())))
    mediapy.show_images([antes, imagen], titles=["mano relajada", "la última postura"], width=360)
    notas = {f"ve las cuatro bolitas en {vistas} de 20 posturas (pide 19)": vistas >= 19,
             f"la yema que más se le acerca queda a {con_coma(cerca * 100)} cm (pide 12)": cerca >= 0.12,
             f"una bolita ocupa {con_coma(np.mean(tamanos))} píxeles de ancho (pide 7)": np.mean(tamanos) >= 7}
    for nota, bien in notas.items():
        print("✔" if bien else "✘", nota)
    return all(notas.values())

def medir_regla(distancia, apertura=OJO_APERTURA, largo=0.10):
    """Pone una regla roja de 10 centímetros a esa distancia de un ojo y cuenta cuántos píxeles mide en la foto."""
    mundo = mujoco.MjModel.from_xml_string(f"""<mujoco><visual><headlight ambient="1 1 1" diffuse="0 0 0" specular="0 0 0"/></visual><worldbody>
        <camera name="ojo" pos="0 0 0" fovy="{apertura}"/>
        <geom type="box" size="{largo / 2} 0.008 0.0001" pos="0 0 {-distancia}" rgba="1 0.05 0.05 1"/></worldbody></mujoco>""")
    vida = mujoco.MjData(mundo)
    mujoco.mj_forward(mundo, vida)
    with mujoco.Renderer(mundo, height=360, width=480) as ojo:
        ojo.update_scene(vida, camera="ojo")
        imagen = ojo.render()
    return int(es_del_color(imagen, "indice")[180].sum()), imagen

def cruces(imagen, puntos):
    """Pinta una cruz blanca en cada uno de esos píxeles, si cae dentro de la foto."""
    copia = imagen.copy()
    for columna, fila in puntos:
        c, f = round(float(columna)), round(float(fila))
        if 0 <= c < 480 and 0 <= f < 360:
            copia[max(f - 1, 0):f + 2, max(c - 13, 0):c + 14] = 255
            copia[max(f - 13, 0):f + 14, max(c - 1, 0):c + 2] = 255
    return copia

def la_verdad(dedo, imagen):
    """Cómo está esa bolita según el simulador, sin usar tus fórmulas."""
    if buscar_yema(imagen, dedo):
        return "a la vista"
    d, a, atras = datos.cam_xmat[0].reshape(3, 3).T @ (bolita(dedo) - datos.cam_xpos[0])
    alto = np.tan(np.radians(modelo.cam_fovy[0] / 2))
    return "tapada" if abs(a / atras) < alto and abs(d / atras) < alto * 4 / 3 else "fuera de la foto"

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

print("Taller listo. Hoy la mano estrena ojo propio.")
'''

P = [md(r'''
# P2.4 · Un ojo dentro de la mano

**Etapa 2, se mueve y se ve. Cuaderno de práctica.** Va después de C2.3.

## Qué vas a hacer hoy

Hasta ahora, el ojo era alguien que miraba la mano desde fuera, como tú miras una tele. Hoy lo **atornillas a la mano**. Si algún día la mano va montada en un brazo, su ojo irá con ella. Y la verá como tú ves la tuya: desde encima de la muñeca.

Después harás algo que parece magia y son cuatro cuentas: decir **en qué píxel exacto** va a aparecer la yema de un dedo, **antes** de hacer la foto. Con eso:

- Sabrás elegir dónde se pone una cámara en un robot, que es media batalla.
- Entenderás por qué lo lejano se ve pequeño, con un número.
- Pasarás de «está a 12 cm, a la izquierda» a «columna 201, fila 88».
- Y la mano sabrá **dónde está su dedo aunque algo se lo tape**. Un bebé tarda meses en eso.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué dos cosas tiene un sistema de referencia?", "Un origen, desde donde se cuenta, y unos ejes, hacia dónde se cuenta."),
    ("¿Cómo se calcula cuánto avanza una flecha en una dirección?", "Con el producto escalar: `(flecha * eje).sum()`."),
    ("¿Qué sabía el ojo que el sensor del motor no podía saber?", "La holgura: dónde está la yema de verdad, y no dónde debería estar."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado: tu mano, vista por ti

Pon tu mano derecha delante de ti, con la palma hacia arriba, y dobla los dedos. Eso mismo ve ahora la mano:
'''), code('''montar_ojo()
mediapy.show_video(abrir_y_cerrar(), fps=12, width=480)'''), md('''
**Qué acabas de ver.** Los dedos se doblan **hacia el ojo**, y por eso las yemas crecen al cerrar. El pulgar queda a la derecha. No es una mano ajena: es la vista en primera persona.

Este será **su ojo** a partir de ahora, en todo el curso.
'''), md('''
## 3. Montarlo: ¿dónde se pone un ojo?

### 3.1. Una línea en el plano

El plano de la mano es un archivo de texto en el que cada pieza va dentro de otra, como en el árbol de P2.1. Para que el ojo vaya **con** la palma, se escribe **dentro** de la palma:

```xml
<body name="palm">
  ...
  <camera name="ojo" pos="..." xyaxes="..." fovy="50"/>
</body>
```

| Trozo | Qué dice |
|---|---|
| `pos` | Dónde está el ojo |
| `xyaxes` | Hacia dónde queda su derecha y su arriba. Con eso ya se sabe hacia dónde mira |
| `fovy` | Cuántos grados abarca de arriba abajo: su **apertura** |

`montar_ojo(sitio, hacia)` escribe esa línea por ti.

### 3.2. El sitio importa

En una fábrica, elegir mal el sitio de la cámara arruina un proyecto entero. Si está cerca, la mano choca con ella o se sale de la foto. Si está lejos, todo se ve diminuto. Y en ningún sitio se ve todo siempre.
'''), *turno('''
Elige **tú** el sitio, con tres números en metros: hacia delante (donde apuntan los dedos), hacia la izquierda y hacia arriba. La palma está en `[0, 0, 0.1]`, y los dedos estirados llegan a 0.12 hacia delante. El ojo mirará siempre hacia la mano.

Hay muchas respuestas buenas. Prueba varias: la celda te dice qué le falta a cada una. Empieza, por ejemplo, con `[0.0, 0.0, 0.25]`, y mira qué pasa.
''', '''MI_SITIO = ...

if MI_SITIO is not ...:
    print("✔ ¡Buen sitio!" if probar_sitio(MI_SITIO) else "✘ Prueba otro")''', [
    '''MI_SITIO = [-0.15, 0.0, 0.40]'''],
    "Por encima de la muñeca, algo por detrás de la palma. O sea, el primer número negativo, y el tercero cerca de 0.40.",
    "Esta es la solución del curso: 15 cm por detrás del centro de la palma y 40 cm de altura. Desde ahí el ojo ve los cuatro dedos y no estorba para coger cosas. Si has encontrado otra que cumple, **quédate con la tuya**: el hito usará tu sitio.",
    titulo="El sitio del ojo"), md('''
Las **bolitas** de las puntas son las que usa el cine para copiar el movimiento de un actor. Una yema es una cosa grande y rara, y no se sabe bien cuál es su centro. Una bolita, sí.
'''), md('''
## 4. Cuanto más lejos, más pequeño

Lo sabes desde que naciste. Hoy le vas a poner un número. Colocamos una regla roja de 10 centímetros a distintas distancias del ojo, y contamos los píxeles que ocupa:
'''), code('''imagenes = []
print("distancia | píxeles | píxeles x distancia / largo")
for distancia in [0.2, 0.4, 0.8, 1.6]:
    pixeles, imagen = medir_regla(distancia)
    imagenes.append(imagen)
    print(f"{con_coma(distancia):>7} m | {pixeles:>7} | {con_coma(pixeles * distancia / 0.10, 0)}")
mediapy.show_images(imagenes, titles=["a 20 cm", "a 40 cm", "a 80 cm", "a 1,60 m"], width=200)'''), md(r'''
Al **doble** de distancia, la **mitad** de tamaño. Y la última columna sale siempre casi igual: unos **386**. Ese número es una propiedad **del ojo**, y no de lo que mira. Se llama **distancia focal**, o simplemente **focal**, y aquí va en píxeles.

(No sale clavado porque no se pueden contar medios píxeles.)

$$\text{píxeles} = \text{focal} \cdot \frac{\text{tamaño}}{\text{distancia}}$$
'''), *turno('''
Escribe la fórmula. El tamaño y la distancia, en metros.

La celda predice cuánto ocupará una regla de 6 centímetros en sitios que no has medido, y después la mide.
''', '''FOCAL = 386

def tamano_en_pixeles(tamano, distancia, focal):
    return ...

comprueba(tamano_en_pixeles(0.1, 0.5, 400), 80.0)
if tamano_en_pixeles(0.1, 0.5, 400) is not ...:
    for distancia in [0.15, 0.3, 0.5, 1.0]:
        medido = medir_regla(distancia, largo=0.06)[0]
        print(f"a {con_coma(distancia, 2)} m: predices {con_coma(tamano_en_pixeles(0.06, distancia, FOCAL))} píxeles y mide {medido}")''', [
    '''    return focal * tamano / distancia'''],
    "`focal * tamano / distancia`.",
    "Una sola multiplicación y una división. Toda la perspectiva de los cuadros del Renacimiento cabe ahí.",
    titulo="El tamaño en la foto"), md('''
> **Para recordar:** en una foto todo se divide por la distancia.

**Buen sitio para parar.**
'''), md('''
## 5. Del mundo al ojo

Para saber en qué píxel cae una bolita no basta con lo lejos que está. Hacen falta tres números, **contados desde el ojo**: cuánto queda a su **derecha**, cuánto hacia su **arriba** y cuánto hacia **delante**.

Es el cambio de sistema de C2.1, «del mundo a la pieza», con un eje más: se resta el origen, que ahora es el sitio del ojo, y se hace un producto escalar con cada eje.
'''), *turno('''
Escribe los tres productos escalares. `derecha`, `arriba` y `delante` son las tres flechas del ojo, cada una de largo 1, y la primera línea ya resta el origen.

La celda le pregunta por las cuatro bolitas.
''', '''def desde_el_ojo(punto, ojo, derecha, arriba, delante):
    flecha = punto - ojo
    a_la_derecha = ...
    hacia_arriba = ...
    hacia_delante = ...
    return [a_la_derecha, hacia_arriba, hacia_delante]

prueba = desde_el_ojo(np.array([1, 2, 3]), np.array([1, 0, 0]), np.array([0, 1, 0]), np.array([0, 0, 1]), np.array([1, 0, 0]))
comprueba([int(n) if n is not ... else n for n in prueba], [2, 3, 0])
if prueba[2] is not ...:
    montar_ojo(bolitas=True)
    for dedo in DEDOS:
        d, a, l = desde_el_ojo(bolita(dedo), np.array(OJO_SITIO), *mirar_desde(OJO_SITIO, OJO_HACIA))
        print(f"{dedo:>8}: a la derecha {con_coma(d * 100):>5} cm | hacia arriba {con_coma(a * 100):>5} cm | hacia delante {con_coma(l * 100)} cm")''', [
    '''    a_la_derecha = (flecha * derecha).sum()''',
    '''    hacia_arriba = (flecha * arriba).sum()''',
    '''    hacia_delante = (flecha * delante).sum()'''],
    "Las tres son iguales: `(flecha * eje).sum()`, cada una con su eje.",
    "El pulgar sale a la derecha, y el anular a la izquierda, con el signo menos. Todo, a unos 25 centímetros del ojo. Ahora los números hablan el idioma del ojo.",
    titulo="Lo mismo, contado desde el ojo"), md(r'''
## 6. Del ojo al píxel

Queda el último paso. ¿Cuántos **píxeles** son «7 centímetros a la derecha, a 30 de distancia»? La fórmula del apartado 4: focal · 7 / 30.

Y se cuentan **desde el centro** de la foto, porque lo que está justo delante del ojo cae en el centro. La foto mide 480 por 360 y se cuenta desde 0, así que su centro es la columna 239,5 y la fila 179,5.

$$\text{columna} = 239{,}5 + \text{focal} \cdot \frac{\text{derecha}}{\text{delante}} \qquad \text{fila} = 179{,}5 - \text{focal} \cdot \frac{\text{arriba}}{\text{delante}}$$

¿Por qué un **menos** en la fila? Porque en una foto las filas se cuentan hacia abajo, y «arriba» es hacia arriba. Es el despiste número uno de la visión por ordenador.
'''), *turno('''
Escribe las dos fórmulas.

La celda pone la mano en una postura al azar, **predice** los cuatro píxeles, hace la foto y dibuja una cruz donde has dicho.
''', '''def al_pixel(derecha, arriba, delante, focal):
    columna = ...
    fila = ...
    return [columna, fila]

comprueba(al_pixel(0, 0, 1, 400), [239.5, 179.5])
comprueba(al_pixel(0.1, 0.1, 1, 400), [279.5, 139.5])

def predecir(dedo, sitio, focal):
    """Las dos mitades juntas: del mundo al ojo, y del ojo al píxel."""
    return al_pixel(*desde_el_ojo(bolita(dedo), np.array(sitio), *mirar_desde(sitio, OJO_HACIA)), focal)

if al_pixel(0, 0, 1, 400)[1] is not ... and prueba[2] is not ...:
    ponerse(ENSAYOS[3])
    predichos = [predecir(dedo, OJO_SITIO, FOCAL) for dedo in DEDOS]
    imagen = foto()
    mediapy.show_image(cruces(imagen, predichos), width=480)
    for dedo, (columna, fila) in zip(DEDOS, predichos):
        c, f = buscar_yema(imagen, dedo)
        print(f"{dedo:>8}: predices ({con_coma(columna)}, {con_coma(fila)}) y el ojo la ve en ({c}, {f}) | fallo: {con_coma(np.hypot(columna - c, fila - f))} píxeles")''', [
    '''    columna = 239.5 + focal * derecha / delante''',
    '''    fila = 179.5 - focal * arriba / delante'''],
    "Copia las dos fórmulas: `239.5 + focal * derecha / delante`, y para la fila, `179.5 - focal * arriba / delante`.",
    "Has predicho lo que vería el ojo **antes de que mirara**, y con menos de dos píxeles de fallo en una foto de 172.800. A pasar de un punto del espacio a un píxel se le llama **proyectar**. Es lo que hace un videojuego con cada punto de cada cosa, sesenta veces por segundo.",
    titulo="¿En qué píxel caerá?"), md('''
## 7. Lo que ve la mano: sé que estás ahí

Ponemos un cartón entre el ojo y los dedos. El ojo deja de ver algunas bolitas. ¿Han desaparecido?

Para un bebé de tres meses, casi, casi sí. Por eso le hace tanta gracia el cucú: la cara se va y **vuelve de la nada**. Más adelante aprende que las cosas siguen ahí aunque no se vean.

La mano tiene ahora con qué saberlo: **lo que predice** y **lo que ve**. Comparándolos se distinguen tres casos:

| Predicción | ¿La ve? | Conclusión |
|---|---|---|
| Da igual | Sí | Está **a la vista** |
| Dentro de la foto | No | Está **tapada** |
| Fuera de la foto | No | Está **fuera de la foto** |
'''), *turno('''
Falta decidir si el píxel predicho cae **dentro** de la foto: la columna, entre 0 y 480; la fila, entre 0 y 360. En Python se puede escribir como en un cuaderno de matemáticas: `0 <= columna < 480`. Une las dos con `and`.
''', '''def como_esta(columna, fila, vista):
    dentro = ...
    if vista is not None:
        return "a la vista"
    return "tapada" if dentro else "fuera de la foto"

comprueba([como_esta(100, 100, [101, 99]), como_esta(100, 100, None), como_esta(-30, 100, None), como_esta(100, 400, None)], ["a la vista", "tapada", "fuera de la foto", "fuera de la foto"])
if al_pixel(0, 0, 1, 400)[1] is not ... and prueba[2] is not ...:
    montar_ojo(bolitas=True, carton=[-0.02, 0.03, 0.28])
    ponerse(RELAJADA)
    fotos = []
    for paso in range(36):
        mandar(np.array(RELAJADA) + (np.array(CERRAR) - RELAJADA) * (1 - np.cos(paso / 36 * 2 * np.pi)) / 2)
        mujoco.mj_step(modelo, datos, nstep=20)
        fotos.append(cruces(foto(), [predecir(dedo, OJO_SITIO, FOCAL) for dedo in DEDOS]))
        if paso in (0, 18):
            imagen = foto()
            print("abierta:" if paso == 0 else "cerrada:", {dedo: como_esta(*predecir(dedo, OJO_SITIO, FOCAL), buscar_yema(imagen, dedo)) for dedo in DEDOS})
    mediapy.show_video(fotos, fps=12, width=480)''', [
    '''    dentro = 0 <= columna < 480 and 0 <= fila < 360'''],
    "`0 <= columna < 480 and 0 <= fila < 360`.",
    "Mira el vídeo: las cruces siguen a los dedos **por detrás del cartón**. La mano no los ve, y sabe dónde están. Es la primera vez que la mano tiene algo parecido a una **imagen de su propio cuerpo**.",
    titulo="Cucú"), md('''
## 8. Dónde está el aprendizaje

Seamos sinceros: hoy la mano **no ha aprendido nada**. La geometría se la hemos dado nosotros, y además con dos trampas:

1. **El sitio de la bolita** nos lo ha chivado el simulador. Un robot de verdad solo conoce los ángulos de sus motores. Calcular el sitio desde los ángulos es el tema 3.6.
2. **El sitio del ojo** lo sabíamos porque lo hemos puesto nosotros. Averiguarlo mirando es la calibración del 7.5.

¿Para qué sirve, entonces? Para dos cosas. Es el camino de los ingenieros, y funciona de maravilla cuando se conoce todo. Y nos da la **respuesta correcta** para corregir a la red, que en la etapa 3 aprenderá el mismo camino **solo mirándose**, sin saber qué es una focal.

**Dónde falla la comparación con un bebé.** Tú nunca has calculado una proyección. Tu cerebro aprendió la suya a base de mirarse las manos, y la va retocando: por eso, cuando estrenas gafas, los primeros días calculas mal los escalones y luego se te pasa. Nuestra fórmula no se retoca sola. Si alguien le da un golpe a la cámara, fallará siempre, y con toda la seguridad del mundo.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| El ojo montado | En todos los cuadernos desde ahora |
| Proyectar un punto | En 3.6 y 3.8, para comprobar lo que aprende la red |
| Predecir y comparar con lo que se ve | En 3.7, imaginar antes de moverse; en 3.9, notar que algo ha cambiado |
| Elegir el sitio de una cámara | En 7.5 y en cualquier instalación real |
'''), md('''
## 9. Hito 2.4

**Predecir el píxel de una yema con menos de 2 píxeles de error.**

El hito usa **tu** sitio, pero le da un golpe a la cámara, le cambia la apertura al azar y no te dice la focal: hay que medirla con la regla. Después pide:

1. Que tu regla de los tamaños acierte con la focal nueva, con menos de 2 píxeles de fallo.
2. En diez posturas al azar, 40 predicciones: al menos 36 a menos de **2 píxeles**. (Se perdonan cuatro, porque a veces un dedo tapa media bolita.)
3. Con un cartón delante, que no se confunda ni una vez entre a la vista, tapada y fuera de la foto.
'''), code('''fallos = 0
azar = np.random.default_rng(24)
sitio = np.array(MI_SITIO if MI_SITIO is not ... else OJO_SITIO) + azar.uniform(-0.02, 0.02, 3)
apertura = float(azar.uniform(48, 60))
if MI_SITIO is ...:
    print("Falta elegir tu sitio. Revisa el apartado 3")
    fallos = fallos + 1

focal = medir_regla(0.2, apertura)[0] * 0.2 / 0.10
print("Con la regla a 20 cm, la focal sale", con_coma(focal, 0))
espero = respuesta_de(tamano_en_pixeles, 0.05, 0.3, focal)
mide = medir_regla(0.3, apertura, largo=0.05)[0]
if type(espero) != float or abs(espero - mide) >= 2:
    print("tamano_en_pixeles no acierta con la focal nueva. Revisa el apartado 4")
    fallos = fallos + 1

ensayo = respuesta_de(al_pixel, 0.1, 0.1, 1.0, 400)
if type(ensayo) != list or type(ensayo[1]) != float or type(respuesta_de(desde_el_ojo, *[np.ones(3)] * 5)[0]) != np.float64:
    print("Falta desde_el_ojo o al_pixel. Revisa los apartados 5 y 6")
    fallos = fallos + 1
else:
    montar_ojo(sitio, apertura=apertura, bolitas=True)
    errores = []
    for postura in posturas_al_azar(10, azar):
        ponerse(postura)
        imagen = foto()
        for dedo in DEDOS:
            vista = buscar_yema(imagen, dedo)
            if vista:
                errores.append(float(np.hypot(*(np.array(predecir(dedo, sitio, focal)) - vista))))
    buenas = sum(error < 2 for error in errores)
    print(f"{buenas} de {len(errores)} predicciones a menos de 2 píxeles. El fallo típico, {con_coma(np.median(errores))}")
    if buenas < 36:
        fallos = fallos + 1

    montar_ojo(sitio, apertura=apertura, bolitas=True, carton=[-0.02, 0.03, 0.28])
    casos = {"a la vista": 0, "tapada": 0, "fuera de la foto": 0}
    for postura in posturas_al_azar(5, azar):
        ponerse(postura)
        con = foto()
        for dedo in DEDOS:
            verdad = la_verdad(dedo, con)
            casos[verdad] = casos[verdad] + 1
            if respuesta_de(como_esta, *predecir(dedo, sitio, focal), buscar_yema(con, dedo)) != verdad:
                print("Con el cartón,", dedo, "estaba", verdad, "y tu función dice otra cosa. Revisa el apartado 7")
                fallos = fallos + 1
    print("Con el cartón delante:", casos)
    pruebas = [respuesta_de(como_esta, columna, fila, None) for columna, fila in [(500, 100), (100, 400), (-5, 100), (100, -5), (100, 100)]]
    if pruebas != ["fuera de la foto"] * 4 + ["tapada"]:
        print("como_esta no distingue tapada de fuera de la foto")
        fallos = fallos + 1

if fallos == 0:
    print("HITO 2.4 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `azar.uniform(-0.02, 0.02, 3)` | El golpe: hasta 2 centímetros en cada dirección |
| `la_verdad(dedo, con)` | Lo que dice el simulador, sin pasar por tus fórmulas. Sirve para corregirte |
| `np.hypot(*(a - b))` | La distancia entre dos puntos de la foto (C1.4) |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P2.2. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `mirar_desde(sitio, hacia)` | Las tres flechas del ojo. La de delante va del ojo al punto que mira; la derecha es perpendicular a ella y horizontal, y el arriba, perpendicular a las dos (`np.cross`) |
| `montar_ojo(...)` | Abre el plano con `MjSpec`, añade la cámara a la palma con `add_camera` y construye la mano de nuevo. Al acabar, `foto()` ya usa el ojo nuevo |
| `bolita(dedo)` | `datos.geom(...).xpos`: el sitio exacto de esa pieza en el mundo |
| `probar_sitio(sitio)` | Coloca 20 posturas y apunta las tres notas |
| `medir_regla(distancia)` | Un mundo aparte, con una regla roja y nada más, y cuenta los píxeles rojos de la fila 180 |
| `cruces(imagen, puntos)` | Pinta cruces en una copia de la foto |

La palma del plano original está **boca abajo**, y aquí la usamos boca arriba. Por eso `montar_ojo` les da la vuelta a dos de los tres números antes de escribirlos: es un cambio de sistema de referencia, y de los traicioneros.
'''), md('''
## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El sitio no sirve y la foto sale casi vacía | El ojo está demasiado cerca o debajo de la mano. Sube el tercer número |
| Las cruces salen en espejo, arriba y abajo | El signo de la fila: es `179.5 -` |
| Las cruces salen todas cerca del centro | Falta multiplicar por la focal |
| Las cruces se alejan más cuanto más lejos está el dedo | Estás multiplicando por `delante` en vez de dividir |
| Las cruces salen en cualquier sitio | En `desde_el_ojo`, algún eje repetido |
| «tapada» sale siempre | `dentro` está mirando solo la columna, o solo la fila |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Apertura (`fovy`) | Cuántos grados abarca el ojo de arriba abajo |
| Focal | El número que convierte «tamaño entre distancia» en píxeles |
| Proyectar | Pasar de un punto del espacio a un píxel |
| Marcador | Una bolita o pegatina que se pone para medir bien un punto |
| Primera persona | Ver el cuerpo desde donde lo ve su dueño |

**Sigue en C2.4**, el cuaderno de ciencia: una caja con un agujerito, por qué un ojo solo no sabe si algo está lejos o es pequeño, y para qué quieres dos.
''')]
