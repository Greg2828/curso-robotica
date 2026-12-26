"""El cuaderno P1.3: empujar cubos de distinto peso. Lo monta generar_cuadernos.py."""
from comun import CARRIL, CUBO, MUNDOS
from cuaderno import CORRECTOR, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar hoy ---
def golpe_del_dedo(masas=(0.02, 0.1, 0.5)):
    """Sin gravedad, con un cubo flotando sobre la palma: el índice se dobla de golpe y lo empuja."""
    videos, salidas = [], []
    for masa in masas:
        plano = mujoco.MjSpec.from_file("menagerie/leap_hand/scene_right.xml")
        plano.option.gravity = [0, 0, 0]
        cuerpo = plano.worldbody.add_body(name="cubo", pos=[0, -0.008, 0.25])
        cuerpo.add_freejoint(name="cubo")
        cuerpo.add_geom(name="cubo", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.02, 0.02, 0.02], rgba=[0.15, 0.45, 1, 1], mass=masa)
        escena = plano.compile()
        vida = mujoco.MjData(escena)
        escena.mat("black").rgba = [0.45, 0.50, 0.58, 1]
        ojo = mujoco.Renderer(escena, height=270, width=360)
        ojo.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
        ojo.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False
        lente = mujoco.MjvCamera()
        lente.lookat, lente.distance, lente.azimuth, lente.elevation = [-0.08, -0.03, 0.2], 0.75, 160, -20
        vida.actuator("if_mcp_act").ctrl[0] = np.radians(110)
        fotos = []
        for _ in range(28):
            mujoco.mj_step(escena, vida, nstep=2)
            ojo.update_scene(vida, lente)
            fotos.append(ojo.render())
        ojo.close()
        videos.append(fotos)
        salidas.append(float(np.linalg.norm(vida.joint("cubo").qvel[:3])))
    mediapy.show_videos(videos, titles=[con_coma(m * 1000, 0) + " gramos" for m in masas], fps=8, width=300)
    for masa, salida in zip(masas, salidas):
        print(f"El de {masa * 1000:.0f} gramos sale a {con_coma(salida)} metros por segundo")

def ver_carril(texto):
    """Lo que dice tu mundo: [masa del cubo, tipo de articulación, eje]."""
    if "..." in texto:
        return ...
    try:
        prueba = mujoco.MjModel.from_xml_string(texto)
        union = prueba.body("cubo").jntadr[0]
        if union < 0:
            return "El cubo no tiene ninguna articulación: está pegado al mundo"
        tipos = {0: "suelto", 1: "bola", 2: "slide", 3: "hinge"}
        return [round(float(prueba.body("cubo").mass[0]), 3), tipos[int(prueba.jnt_type[union])], prueba.jnt_axis[union].tolist()]
    except Exception as error:
        return "MuJoCo no entiende el texto: " + str(error).strip()

def carrera(masas, fuerza, segundos=0.5):
    """Tres carriles, uno por masa, y el mismo empujón en todos. Vídeo a cámara lenta."""
    piezas = ""
    for n, masa in enumerate(masas):
        z = 0.85 - 0.3 * n
        piezas += (f'<geom type="box" pos="0 0 {z - 0.066}" size="0.75 0.02 0.01" rgba="0.45 0.5 0.55 1"/>'
                   f'<body name="c{n}" pos="-0.6 0 {z}"><joint type="slide" axis="1 0 0"/>'
                   f'<geom type="box" size="0.05 0.05 0.05" mass="{masa}" rgba="1 0.05 0.05 1"/></body>')
    abrir('<mujoco><worldbody><light pos="0 0 3"/><geom type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>'
          + piezas + "</worldbody></mujoco>", regla=False)
    fotos = [foto()]
    for _ in range(round(segundos / 0.02)):
        for n in range(len(masas)):
            datos.body(f"c{n}").xfrc_applied[0] = fuerza
        mujoco.mj_step(modelo, datos, nstep=10)
        fotos.append(foto())
    mediapy.show_images([fotos[0], fotos[-1]], titles=["antes de empujar", con_coma(segundos) + " segundos después"], width=360)
    mediapy.show_video(fotos, fps=8, width=360)

def levantar(fuerza, masa, gravedad=9.81):
    """Un cubo apoyado en el suelo y una fuerza hacia arriba. Devuelve la aceleración que mide el simulador."""
    abrir(primer_mundo.replace('rgba="1 0.05', f'mass="{masa}" rgba="1 0.05'))
    modelo.opt.gravity[2] = -gravedad
    colocar(0.05)
    mujoco.mj_step(modelo, datos, nstep=500)            # que se asiente en el suelo
    datos.body("cubo").xfrc_applied[2] = fuerza
    mujoco.mj_step(modelo, datos, nstep=50)
    antes = float(datos.joint("cubo").qvel[2])
    mujoco.mj_step(modelo, datos, nstep=50)
    return (float(datos.joint("cubo").qvel[2]) - antes) / 0.1

def cubo_secreto(semilla):
    """Abre el carril con un cubo cuya masa sale al azar."""
    abrir_carril(float(np.random.default_rng(semilla).uniform(0.1, 1.0)))

def masa_secreta():
    return float(modelo.body("cubo").mass[0])

def empujar_mirando(fuerza, segundos):
    """Empuja desde parado y mira. Devuelve cuántos metros VE que ha avanzado el cubo, y durante cuánto tiempo.
    Si el cubo llega cerca del final del carril, para antes."""
    mujoco.mj_resetData(modelo, datos)
    salida = columna()
    pasos = 0
    while pasos < round(segundos / 0.002) and datos.joint("cubo").qpos[0] < 1.1:
        datos.body("cubo").xfrc_applied[0] = fuerza
        mujoco.mj_step(modelo, datos)
        pasos = pasos + 1
    return (columna() - salida) * METROS_POR_COLUMNA, pasos * 0.002

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

print("Taller listo. Hoy se empuja.")
'''

MUNDO = '''mundo_carril = """
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>
    <geom name="carril" type="box" pos="0 0 0.434" size="0.75 0.02 0.01" rgba="0.45 0.5 0.55 1"/>
    <body name="cubo" pos="-0.6 0 0.5">
      <joint name="cubo" type="slide" axis="1 0 0"/>
      <geom type="box" size="0.05 0.05 0.05" mass="0.5" rgba="1 0.05 0.05 1"/>
    </body>
  </worldbody>
</mujoco>
"""
abrir(mundo_carril, regla=False)
mediapy.show_image(foto(), width=400)'''

P = [md('''
# P1.3 · Empujar: la mano que pesa con los ojos

**Etapa 1, un mundo con física. Cuaderno de práctica.** Va después de C1.2.

## Qué vas a hacer hoy

Hasta ahora el cubo caía solo. Hoy, por fin, **alguien lo empuja**.

Y aparece lo más escondido de los objetos: **cuánto pesan**. En una foto, una caja vacía y una llena de plomo son idénticas. Una mano que no lo sepa, o la aplasta, o la lanza por los aires, o no la mueve.

Al terminar:

- Podrás decir **antes de empujar** cómo va a responder un cubo, con una fórmula de tres letras.
- Sabrás por qué levantar cuesta más que empujar, y qué cambia en la Luna.
- La mano averiguará cuánto pesa un cubo **sin báscula**: lo empujará y lo mirará.
- Y usará ese peso para acertar dónde acabará con un empujón que nunca ha dado.

Hay seis «✏ Tu turno». Calcula unas dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("Un cubo sale de parado y su velocidad crece siempre al mismo ritmo, $a$. ¿Cuánto recorre en un tiempo $t$?", "El área del triángulo: $\\frac{1}{2} \\cdot a \\cdot t^2$. En la caída, $a$ era 9,8 y salía 4,9."),
    ("¿Qué le falta a un cuerpo de MuJoCo que se queda clavado en el aire?", "Una articulación. Sin `<freejoint/>`, ni ninguna otra, queda pegado al mundo."),
    ("¿Cómo aprendió la mano la gravedad de un planeta?", "Imaginando caídas con muchas gravedades y quedándose con la que más se parecía a lo que veía."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + MUNDOS + CUBO + CARRIL + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado: el mismo golpe, tres cubos

Estamos en el espacio: no hay gravedad y las cosas flotan. Sobre la palma hay un cubo de 4 centímetros. El índice recibe siempre **la misma orden**, doblarse de golpe hasta 110 grados, y se lleva el cubo por delante. Los tres cubos tienen el mismo tamaño y el mismo color. Solo cambia la **masa**.
'''), code('golpe_del_dedo()'), md('''
**Qué acabas de ver.** El de 20 gramos sale disparado. El de medio kilo se marcha despacio, y además frena al dedo.

Fíjate en una cosa rara: ahí arriba **nada pesa**. Si pusieras el cubo grande en una báscula, marcaría cero. Y aun así cuesta mucho más moverlo. Lo que se nota al empujar no es el peso; es otra cosa, que el cubo se lleva consigo a todas partes. Se llama **masa**.

Y fíjate en otra: en la primera imagen, antes del golpe, los tres vídeos son **iguales**. Ningún ojo podría decir cuál es cuál.
'''), md('''
## 3. Un carril para empujar

### 3.1. Un cuerpo que solo puede ir de lado

El dedo empuja de una manera complicada. Para entender qué pasa hace falta algo más limpio: un cubo en un **carril**, que solo se mueve hacia la derecha o la izquierda, sin rozar con nada. Y una fuerza que elegimos nosotros.
'''), code(MUNDO), md('''
Hay dos novedades en el texto:

- **`<joint type="slide" axis="1 0 0"/>`**. En lugar de `freejoint`, que lo deja todo suelto, una **articulación deslizante** (*slide*): solo permite ir en línea recta. `axis` dice en qué dirección, con los tres números de siempre: `1 0 0` es «por la x», de izquierda a derecha.
- **`mass="0.5"`**. La masa, en **kilogramos**. Medio kilo. Si no se pone, MuJoCo la calcula como si el cubo fuera de agua: el de P1.1, de 10 centímetros de lado, tenía 1 kilo.

El cubo no toca la barra gris: queda una rendija de 6 milímetros, como en las mesas de *hockey* de aire de los recreativos. ⚠️ Si la tocara, rozaría, y las cuentas de hoy no saldrían. El roce es el tema 4.4.
'''), *turno('''
Escribe las dos líneas que faltan para tener un cubo de **250 gramos** en un carril **vertical**, como un ascensor. Cópialas de arriba y cambia lo necesario.
''', '''mi_carril = """
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>
    <body name="cubo" pos="0 0 0.5">
      ...
      ...
    </body>
  </worldbody>
</mujoco>
"""
comprueba(ver_carril(mi_carril), [0.25, "slide", [0.0, 0.0, 1.0]])''', [
    '''      <joint name="cubo" type="slide" axis="0 0 1"/>''',
    '''      <geom type="box" size="0.05 0.05 0.05" mass="0.25" rgba="1 0.05 0.05 1"/>'''],
    "El eje son tres números: x, y, z. Hacia arriba es la z. Y la masa va en kilos: 250 gramos son 0.25.",
    "Con estas piezas se construye casi cualquier máquina. Los dedos de la mano LEAP usan `type=\"hinge\"`, una bisagra, que llega en el tema 1.4.",
    titulo="Un ascensor"), md('''
## 4. Empujar

### 4.1. La fuerza y su unidad

Una **fuerza** es un empujón o un tirón. Se mide en **newtons**, y se escribe N. Para hacerte una idea: sostener 100 gramos en la palma, más o menos una manzana pequeña, pide 1 newton.

En MuJoCo se aplica así: `datos.body("cubo").xfrc_applied[0] = 1`. Es decir, «fuerza que se aplica desde fuera», 1 newton en la dirección x. La función `empujar(fuerza, segundos)` la mantiene ese tiempo y escribe el diario de siempre: tiempo, metros recorridos y velocidad.
'''), code('''abrir_carril(0.5)
tabla = empujar(1, 0.5)

figura, (izquierda, derecha) = plt.subplots(1, 2, figsize=(10, 3.6))
izquierda.plot(tabla[:, 0], tabla[:, 1], color=ROJO, linewidth=2)
izquierda.set_ylabel("metros recorridos")
derecha.plot(tabla[:, 0], tabla[:, 2], color=AZUL, linewidth=2)
derecha.set_ylabel("velocidad (m/s)")
for cuadro in [izquierda, derecha]:
    cuadro.set_xlabel("tiempo (segundos)")
plt.show()
print("Aceleración en cada momento:", (np.diff(tabla[:, 2]) / np.diff(tabla[:, 0]))[::50].round(3))'''), md('''
Es una caída, pero de lado: la misma curva, la misma recta. Y una **aceleración fija**, de 2 m/s².

Ya sabes lo que hace una fuerza: **no da velocidad, da aceleración**. Mientras empujas, el cubo va cada vez más deprisa.

### 4.2. ¿De qué depende?

Probemos. Primero, el mismo cubo con distintas fuerzas. Después, la misma fuerza con distintos cubos:
'''), code('''print("fuerza (N) | masa (kg) | aceleración (m/s²)")
for fuerza, masa in [(1, 0.5), (2, 0.5), (3, 0.5), (1, 0.25), (1, 0.5), (1, 1), (1, 2)]:
    abrir_carril(masa)
    tabla = empujar(fuerza, 0.2)
    aceleracion_medida = tabla[-1, 2] / tabla[-1, 0]
    print(f"{fuerza:>10} | {con_coma(masa, 2):>9} | {con_coma(aceleracion_medida, 2):>9}")'''), md('''
Míralo en dos partes, y busca la regla antes de seguir leyendo:

- **Doble de fuerza**, doble de aceleración. Triple, triple. Es una proporción directa (C0.4).
- **Doble de masa**, la **mitad** de aceleración. Es una proporción inversa: hay más que mover con el mismo empujón.
'''), *turno('''
Escribe la regla. Fíjate en la primera fila: con 1 newton y medio kilo salen 2 m/s².
''', '''def aceleracion(fuerza, masa):
    return ...

comprueba(aceleracion(1, 0.5), 2.0)
comprueba(aceleracion(3, 0.5), 6.0)
comprueba(aceleracion(1, 2), 0.5)''', [
    '''    return fuerza / masa'''],
    "Tiene que crecer con la fuerza y encoger con la masa. ¿Qué operación hace eso?",
    "Es la **segunda ley de Newton**, y de ella sale casi toda la física de este curso. Se suele escribir despejada de otra manera: $F = m \\cdot a$.",
    titulo="La regla"), md('''
### 4.3. Verlo

Tres carriles, tres masas y el mismo empujón de 1 newton. De arriba abajo: 200 gramos, 400 gramos y 800 gramos.
'''), code('carrera([0.2, 0.4, 0.8], 1)'), md('''
El de 200 gramos recorre el doble que el de 400, y ese, el doble que el de 800. Sin la foto de después, nadie sabría cuál es el pesado.

> **Para recordar:** aceleración = fuerza / masa. La fuerza cambia la velocidad; la masa se resiste a que cambie.
'''), md('''
## 5. Levantar

### 5.1. Dos fuerzas a la vez

Coger un cubo no es empujarlo de lado: es tirar de él hacia arriba, y ahí **la gravedad también tira**. Hacia abajo. Su tirón se llama **peso**:

$$\\text{peso} = \\text{masa} \\cdot g$$

Un cubo de 0,2 kilos pesa, en la Tierra, 0,2 × 9,81 = 1,96 newtons. Cuando hay varias fuerzas, el cubo solo nota **la suma**, con sus signos:

```text
              ▲  tu fuerza: +3 N
              │
           ┌─────┐
           │ 0,2 │            suma = 3 − 1,96 = 1,04 N hacia arriba
           │ kg  │            aceleración = 1,04 / 0,2 = 5,2 m/s²
           └─────┘
              │
              ▼  su peso: −1,96 N
```
'''), *turno('''
Escribe la aceleración de un cubo del que se tira hacia arriba: primero la suma de las dos fuerzas y después, entre la masa.

La celda prueba tu función en cuatro planetas, contra lo que mide el simulador.
''', '''def aceleracion_al_levantar(fuerza, masa, gravedad):
    return ...

comprueba(aceleracion_al_levantar(30, 2, 10), 5.0)
if aceleracion_al_levantar(30, 2, 10) is not ...:
    print("Un cubo de 200 gramos, levantado con 6 newtons:")
    for planeta, g in [("la Luna", 1.62), ("Marte", 3.73), ("la Tierra", 9.81), ("Júpiter", 24.8)]:
        print(f"{planeta:>10} | predices {con_coma(aceleracion_al_levantar(6, 0.2, g), 2):>5} | el simulador dice {con_coma(levantar(6, 0.2, g), 2):>5}")''', [
    '''    return (fuerza - masa * gravedad) / masa'''],
    "La suma es la fuerza menos el peso, y el peso es masa por gravedad. Todo eso entre paréntesis, y después se divide.",
    "Has predicho lo que iba a pasar en Júpiter antes de empujar. Los signos ya no son un adorno: dicen quién gana.",
    titulo="Levantar"), md('''
### 5.2. ⚠️ Cuando no llega

¿Y si se tira con menos fuerza de la que pesa? Tu fórmula da un número **negativo**: el cubo debería acelerar hacia abajo. Pero está apoyado en el suelo:
'''), code('''print("peso del cubo:", con_coma(0.2 * 9.81, 2), "N")
for fuerza in [0, 1, 1.9, 2.1, 3]:
    formula = (fuerza - 0.2 * 9.81) / 0.2
    print(f"tiras con {con_coma(fuerza):>3} N | fórmula: {con_coma(formula, 2):>5} | simulador: {con_coma(levantar(fuerza, 0.2), 2):>5}")'''), md('''
Hasta que no se supera el peso, **no pasa nada**. Hay una tercera fuerza que no habíamos contado: **el suelo empuja hacia arriba**, justo lo que falta. En cuanto el cubo despega, el suelo deja de tocarlo, y la fórmula vuelve a acertar.

Esto es lo que vivirá la mano en la etapa 7. Al coger un vaso, irá tirando cada vez con más fuerza sin que ocurra nada, y de golpe, el vaso se moverá. **Ese instante le dice cuánto pesa.**

### 5.3. Entonces, ¿los pesados caen más deprisa?

El peso de un cubo de 1 kilo es diez veces el de uno de 100 gramos. ¿Cae diez veces más deprisa? Haz la cuenta: su aceleración es el peso entre la masa.
'''), code('''for masa in [0.1, 1, 10]:
    peso = masa * 9.81
    print("masa", con_coma(masa), "kg | peso", con_coma(peso, 2), "N | aceleración:", con_coma(peso / masa, 2), "m/s²")'''), md('''
**Igual.** La gravedad tira diez veces más del pesado, pero el pesado se resiste diez veces más a moverse. Las dos cosas se anulan exactamente, y por eso en P1.2 no hizo falta preguntar cuánto pesaba el cubo.

> **Para recordar:** la **masa** es del cubo y no cambia. El **peso** es cuánto tira de él el planeta donde esté.

**Buen sitio para parar.**
'''), md('''
## 6. Lo que ve la mano: pesar con los ojos

### 6.1. Lo que la foto no dice

Delante de la mano hay un cubo. Es rojo, mide 10 centímetros y no se mueve. ¿Cuánto pesa? No hay manera de saberlo: ya has visto que la foto es la misma con cualquier masa. Es como lo de la velocidad en P1.1: **la respuesta no está en la imagen**.

Pero aquí mirar dos veces tampoco sirve, porque el cubo está quieto. Hay que hacer algo más: **tocarlo**. Un bebé no sabe lo que pesa un juguete mirándolo. Lo empuja, y mira qué hace.

### 6.2. Empujar para saber

El plan son tres pasos:

```text
  empujo con una fuerza que conozco  →  veo cuánto avanza  →  deduzco su aceleración  →  deduzco su masa
```

`empujar_mirando(fuerza, segundos)` hace los dos primeros: empuja, mira el cubo antes y después, y devuelve **cuántos metros ha visto** que avanza y en cuánto tiempo. Lo que devuelve sale solo de las fotos: usa la regla de columnas a metros que el ojo aprendió en P1.1.
'''), *turno('''
De lo que avanza a su aceleración. Si sale de parado, recorre $d = \\frac{1}{2} \\cdot a \\cdot t^2$, el triángulo de C1.2. Despeja la $a$, como en C0.3, y escríbela.
''', '''def aceleracion_vista(metros, segundos):
    return ...

comprueba(aceleracion_vista(4.905, 1), 9.81)
comprueba(aceleracion_vista(1, 0.5), 8.0)''', [
    '''    return 2 * metros / segundos ** 2'''],
    "Quita el un medio multiplicando los dos lados por 2: $2d = a \\cdot t^2$. Después, divide entre $t^2$.",
    "La primera prueba es una caída en la Tierra: 4,905 metros en 1 segundo dan 9,81.",
    titulo="De los metros a la aceleración"), *turno('''
Y de la aceleración a la masa. Tu regla del apartado 4 decía $a = F / m$. Ahora se conocen la $a$ y la $F$. Despeja la $m$.

La celda pone delante de la mano tres cubos con masas secretas. La mano empuja cada uno con 1 newton durante 0,6 segundos.
''', '''def masa_vista(fuerza, aceleracion):
    return ...

comprueba(masa_vista(1, 2), 0.5)
if masa_vista(1, 2) is not ... and aceleracion_vista(1, 1) is not ...:
    for cubo in [1, 2, 3]:
        cubo_secreto(cubo)
        metros, segundos = empujar_mirando(1, 0.6)
        creo = masa_vista(1, aceleracion_vista(metros, segundos))
        print("Cubo", cubo, "| ha visto que avanza", con_coma(metros * 100), "cm | cree que tiene",
              con_coma(creo * 1000, 0), "gramos | tiene", con_coma(masa_secreta() * 1000, 0))''', [
    '''    return fuerza / aceleracion'''],
    "$a = F / m$. Multiplica los dos lados por $m$, y luego divide entre $a$.",
    "**La mano ha pesado tres cubos sin báscula ni sensor.** Solo con un empujón conocido y dos miradas. Ordénalos de menor a mayor masa: es justo el orden contrario a lo que avanzan.",
    titulo="De la aceleración a la masa"), md('''
### 6.3. ¿Con qué empujón se pesa mejor?

No todos los empujones enseñan lo mismo. La celda pesa el mismo cubo empujando con distinta fuerza:
'''), code('''abrir_carril(0.8)
print("fuerza (N) | avanza (columnas) | error al pesar")
for fuerza in [0.005, 0.01, 0.02, 0.03, 0.1, 1]:
    metros, segundos = empujar_mirando(fuerza, 0.6)
    columnas = round(metros / METROS_POR_COLUMNA)
    error = "no se ha movido: ni idea" if columnas == 0 else con_coma(abs(fuerza / (2 * metros / segundos ** 2) / 0.8 - 1) * 100, 0) + " %"
    print(f"{con_coma(fuerza, 3):>10} | {columnas:>17} | {error}")'''), md('''
Con un empujón demasiado suave, el cubo ni se mueve en la foto, o se mueve una o dos columnas; y ahí, equivocarse en media columna es equivocarse muchísimo. Con uno decidido, el error casi desaparece.

**Para aprender de un objeto hay que atreverse a moverlo.** Elegir qué hacer para averiguar lo que no se sabe se llama **percepción activa**, y es el tema 7.8. Allí la mano elegirá sola cómo tocar.
'''), md('''
## 7. Usar lo aprendido

Saber la masa no es un fin: sirve para **acertar la próxima vez**. La mano ya sabe cuánto tiene cada cubo. ¿Dónde acabará con un empujón que nunca le ha dado?
'''), *turno('''
Junta las dos piezas: la aceleración de ese empujón, fuerza entre masa, y lo que se recorre desde parado, $\\frac{1}{2} \\cdot a \\cdot t^2$. Devuelve los metros.

La celda pesa un cubo secreto con **un** empujón y después apuesta con otros tres distintos.
''', '''def metros_que_avanzara(fuerza, masa, segundos):
    return ...

comprueba(metros_que_avanzara(1, 0.5, 1), 1.0)
if metros_que_avanzara(1, 0.5, 1) is not ... and masa_vista(1, 1) is not ... and aceleracion_vista(1, 1) is not ...:
    cubo_secreto(4)
    metros, segundos = empujar_mirando(1, 0.6)
    masa = masa_vista(1, aceleracion_vista(metros, segundos))
    print("La mano cree que tiene", con_coma(masa * 1000, 0), "gramos")
    for fuerza, segundos in [(0.5, 0.5), (1.5, 0.4), (3, 0.3)]:
        apuesta = metros_que_avanzara(fuerza, masa, segundos)
        visto, _ = empujar_mirando(fuerza, segundos)
        print("Con", con_coma(fuerza), "N durante", con_coma(segundos), "s: apuesta por", con_coma(apuesta * 100), "cm, y ve", con_coma(visto * 100), "cm")''', [
    '''    return 0.5 * fuerza / masa * segundos ** 2'''],
    "$a$ es `fuerza / masa`. Y el resto, 0.5 por $a$ por `segundos ** 2`.",
    "Ha dado un empujón y ha acertado otros tres que no había probado. Eso no es recordar: es haber entendido cómo es ese cubo.",
    titulo="Apostar"), md('''
> **Para recordar:** empujar enseña la masa, y la masa sirve para predecir el siguiente empujón.
'''), md('''
## 8. Dónde está el aprendizaje

En P1.2, la mano aprendió un número **del mundo**: su gravedad. Hoy ha aprendido un número **de cada objeto**. Y hay una diferencia importante en cómo:

- En P1.2 le bastó con **mirar**.
- Hoy ha tenido que **actuar**. Mirando no se aprende la masa, por mucho que se mire.

Es la primera vez en el curso que la mano hace algo **para saber**, y no para conseguir algo. En el tema 3.1 usará la misma idea para descubrir cuál de dos manos es la suya.

La forma de la regla, $a = F/m$, la hemos puesto nosotros. En el tema 6.4, una red con memoria aprenderá a notar el peso por su cuenta, sin que nadie le enseñe a Newton, solo por cómo responde el objeto cuando lo sujeta. Entonces podrás preguntarte si dentro de esa red hay algo que se parezca a tu fórmula.

**Dónde falla la comparación con un bebé.** El bebé no sabe con cuánta fuerza empuja, y la mano, hoy, sí: se lo hemos regalado. Un motor de verdad no lo dice con exactitud, y de eso trata el tema 2.3. Además, el bebé **siente** el objeto en los dedos. Eso le falta todavía a nuestra mano.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Aceleración = fuerza / masa | En 2.2, para mover los dedos; en 8.4, para mover el brazo con carga |
| Sumar fuerzas con su signo | En 6.1, para sujetar un cubo boca abajo |
| El peso y la fuerza que hace falta para levantar | En 7.4, con el vaso de agua |
| Actuar para averiguar lo que no se ve | En 3.1, 6.4 y 7.8 |
'''), md('''
## 9. Hito 1.3

**Predices la aceleración antes de empujar, y la mano pesa con los ojos cubos que no conoce.**

El hito usa `aceleracion`, `aceleracion_al_levantar`, `aceleracion_vista`, `masa_vista` y `metros_que_avanzara`. Pide:

1. Seis predicciones con masas, fuerzas y planetas **al azar**, tres empujando de lado y tres levantando: menos de un 2 % de error.
2. Pesar **mirando** cuatro cubos secretos: menos de un 5 % de error en cada uno.
3. Con esa masa, apostar dónde acabará cada uno con **otro** empujón: a menos de medio cubo de donde acaba.
'''), code('''fallos = 0
azar = np.random.default_rng(31)

for n in range(6):
    masa, g = round(float(azar.uniform(0.1, 2)), 2), round(float(azar.uniform(1.5, 20)), 2)
    if n < 3:
        fuerza = round(float(azar.uniform(0.5, 5)), 2)
        prevista = respuesta_de(aceleracion, fuerza, masa)
        abrir_carril(masa)
        real = empujar(fuerza, 0.1)[-1, 2] / 0.1
        donde = "de lado"
    else:
        fuerza = round(masa * g * float(azar.uniform(1.2, 2.5)), 2)
        prevista = respuesta_de(aceleracion_al_levantar, fuerza, masa, g)
        real = levantar(fuerza, masa, g)
        donde = "levantando, con gravedad " + con_coma(g, 2)
    if type(prevista) != float:
        print("Sin predicción", donde + ". Revisa los apartados 4 y 5")
        fallos = fallos + 1
        continue
    error = abs(prevista / real - 1) * 100
    print(f"{con_coma(fuerza, 2):>5} N a {con_coma(masa, 2)} kg, {donde}: predices {con_coma(prevista, 2)} y sale {con_coma(real, 2)}")
    if error >= 2:
        fallos = fallos + 1

ojos = [respuesta_de(aceleracion_vista, 1, 1), respuesta_de(masa_vista, 1, 1), respuesta_de(metros_que_avanzara, 1, 1, 1)]
if [type(o) for o in ojos] != [float, float, float]:
    print("Falta alguna función de los apartados 6 y 7")
    fallos = fallos + 1
else:
    for cubo in [11, 12, 13, 14]:
        cubo_secreto(cubo)
        metros, segundos = empujar_mirando(1, 0.6)
        masa = masa_vista(1, aceleracion_vista(metros, segundos))
        error = abs(masa / masa_secreta() - 1) * 100
        fuerza = float(azar.uniform(0.3, 2))
        visto, segundos = empujar_mirando(fuerza, 0.5)
        distancia = abs(metros_que_avanzara(fuerza, masa, segundos) - visto) * 100
        print(f"Cubo {cubo}: lo pesa con un {con_coma(error)} % de error, y su apuesta falla por {con_coma(distancia)} cm")
        if error >= 5 or distancia >= 5:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 1.3 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `masa * g * float(azar.uniform(1.2, 2.5))` | Una fuerza entre 1,2 y 2,5 veces el peso, para que siempre despegue |
| `[type(o) for o in ojos] != [float, float, float]` | Comprueba que las tres funciones devuelven números, y no los tres puntos ni un error |
| `visto, segundos = empujar_mirando(fuerza, 0.5)` | Devuelve también el tiempo, porque un cubo muy ligero llega al final del carril antes de medio segundo |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de P1.1, y detrás van el mundo del cubo y el del carril. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `abrir_carril(masa)` | Abre `mundo_carril` cambiando la masa del texto con `.replace` |
| `empujar(fuerza, segundos)` | Pone `xfrc_applied` antes de cada paso y escribe el diario |
| `columna()` | Lo que era `donde_lo_ve()`, pero con la columna |
| `golpe_del_dedo()` | El apartado 2: la escena de la mano, sin gravedad, con un cubo flotando |
| `ver_carril(texto)` | Construye tu mundo y dice la masa, el tipo de articulación y el eje |
| `carrera(masas, fuerza)` | Escribe un mundo con tres carriles, pegando trozos de texto en un bucle, y graba el empujón |
| `levantar(fuerza, masa, gravedad)` | Deja el cubo apoyado, tira de él y mide cuánto cambia su velocidad en una décima de segundo |
| `cubo_secreto(semilla)` | Un carril con una masa al azar entre 100 gramos y 1 kilo |
| `empujar_mirando(fuerza, segundos)` | Una foto antes, el empujón y otra foto después. Solo consulta la posición de verdad para parar antes de que el cubo se salga del carril |
'''), md('''
## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El cubo no se mueve al empujarlo | Le falta el `<joint …/>`, o el eje no es el de la fuerza, o está tocando algo |
| Las aceleraciones al levantar salen enormes | Has restado la gravedad sin multiplicarla por la masa, o te falta el paréntesis |
| La masa vista sale al revés: los ligeros, pesados | Has dividido la aceleración entre la fuerza |
| La masa vista sale el doble o la mitad | Se ha perdido el 2 al despejar: es $a = 2d / t^2$ |
| `ZeroDivisionError` | El cubo no ha avanzado ni una columna. Empuja más fuerte |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Fuerza | Un empujón o un tirón. Se mide en newtons (N) |
| Masa | Cuánto se resiste algo a cambiar de velocidad. En kilogramos. No depende del planeta |
| Peso | La fuerza con la que el planeta tira de algo: masa × gravedad. En newtons |
| Segunda ley de Newton | $F = m \\cdot a$ |
| `slide` | Una articulación que solo permite moverse en línea recta |
| `xfrc_applied` | En MuJoCo, la fuerza que se aplica a un cuerpo desde fuera |
| Percepción activa | Hacer algo para averiguar lo que no se ve |

**Sigue en C1.3**, el cuaderno de ciencia: las tres leyes de Newton, por qué el suelo empuja, y por qué a una mano que solo ve le falta algo.
''')]
