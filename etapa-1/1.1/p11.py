"""El cuaderno P1.1: crear un mundo y dejar caer un cubo. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from cuaderno import CORRECTOR, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar hoy ---
def cubo_sobre_la_mano():
    """La escena de la mano con un cubo de 4 cm en el aire. Vídeo a cámara lenta, cuatro veces más despacio."""
    plano = mujoco.MjSpec.from_file("menagerie/leap_hand/scene_right.xml")
    cuerpo = plano.worldbody.add_body(name="cubo", pos=[-0.03, -0.03, 0.45])
    cuerpo.add_freejoint(name="cubo")
    cuerpo.add_geom(name="cubo", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.02, 0.02, 0.02], rgba=[0.15, 0.45, 1, 1], mass=0.05)
    escena = plano.compile()
    vida = mujoco.MjData(escena)
    escena.mat("black").rgba = [0.45, 0.50, 0.58, 1]
    ojo = mujoco.Renderer(escena, height=360, width=480)
    ojo.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
    ojo.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False
    fotos, asoma, toca = [], None, None
    suyo = escena.geom("cubo").id
    while vida.time < 0.9:
        mujoco.mj_step(escena, vida)
        if toca is None and any(suyo in (c.geom1, c.geom2) for c in vida.contact):
            toca = vida.time
        if vida.time > 0.12 and round(vida.time / 0.002) % 5 == 0:
            ojo.update_scene(vida, camara)
            fotos.append(ojo.render())
            azul = fotos[-1].astype(int)
            if asoma is None and ((azul[:, :, 2] > 150) & (azul[:, :, 0] * 2 < azul[:, :, 2])).sum() > 20:
                asoma = vida.time
    ojo.close()
    mediapy.show_video(fotos, fps=25, width=480)
    print("Desde que el cubo asoma en la foto hasta que toca la mano pasan", con_coma(toca - asoma, 2), "segundos")

def medidas(texto):
    """El lado del cubo y la altura de su centro, en centímetros, según el mundo que describe el texto."""
    if "..." in texto:
        return ...
    try:
        prueba = mujoco.MjModel.from_xml_string(texto)
        pieza = prueba.body("cubo").geomadr[0]
        lados = {round(float(200 * lado), 1) for lado in prueba.geom_size[pieza]}
        altura = round(float(100 * prueba.body("cubo").pos[2]), 1)
    except Exception as error:
        return "MuJoCo no entiende el texto: " + str(error).strip()
    if len(lados) > 1:
        return "No es un cubo: sus lados miden " + " y ".join(con_coma(l) for l in sorted(lados)) + " cm"
    return [lados.pop(), altura]

def estroboscopica(altura, cada):
    """Junta en una sola foto el cubo en varios instantes de su caída."""
    colocar(altura)
    junta, letreros = foto(), []
    while datos.ncon == 0 and datos.time < 3:
        imagen = foto()
        cubo = es_del_color(imagen, "indice")
        dentro = cubo & np.roll(cubo, 1, 0) & np.roll(cubo, -1, 0) & np.roll(cubo, 1, 1) & np.roll(cubo, -1, 1)
        junta[cubo] = [90, 0, 0]                 # el borde, más oscuro, para distinguir los cubos que se pisan
        junta[dentro] = imagen[dentro]
        letreros.append((donde_lo_ve(), datos.time))
        mujoco.mj_step(modelo, datos, nstep=cada)
    con_regla(junta)
    for fila, tiempo in letreros:
        plt.text(215, fila, con_coma(tiempo, 2) + " s", ha="right", va="center", fontsize=9)
    plt.show()

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

print("Taller listo. Hoy fabricas un mundo.")
'''

MUNDO = '''primer_mundo = """
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>
    <body name="cubo" pos="0 0 1">
      <freejoint name="cubo"/>
      <geom type="box" size="0.05 0.05 0.05" rgba="1 0.05 0.05 1"/>
    </body>
  </worldbody>
</mujoco>
"""

abrir(primer_mundo)
con_regla(foto())
plt.show()'''

P = [md('''
# P1.1 · Un mundo propio y un cubo que cae

**Etapa 1, un mundo con física. Cuaderno de práctica.** Va después de Py0.5b, el último de la etapa 0.

## Qué vas a hacer hoy

En la etapa 0, la mano vivía sola. Todo lo que se movía era ella, y todo se movía porque ella lo ordenaba.

Hoy aparece algo **que no obedece a nadie**: un cubo que cae. Para tocar, empujar y coger cosas, que es adonde va este curso, la mano tiene que saber cómo se mueve lo que no es suyo. Y la primera pregunta es la más sencilla: **¿a qué velocidad va?**

Al terminar:

- Habrás **fabricado un mundo** desde cero, escribiéndolo.
- Sabrás calcular la velocidad de cualquier cosa a partir de dónde está en cada momento.
- La medirás de dos maneras, con el sensor y **mirando**, y verás que al ojo le pasa algo que el sensor no tiene.
- Entenderás por qué a un robot no le basta **una** foto.

Hay seis «✏ Tu turno». Calcula unas dos horas; el final del apartado 5 es un buen sitio para parar.

En esta etapa ya no hay cuadernos Py: cada tema son dos, **P** y **C**. El Python nuevo se explica donde sale.
'''), recuerda([
    ("La velocidad del dedo, en C0.3, ¿con qué cuenta se sacaba?", "Lo que ha avanzado, dividido entre el tiempo que ha tardado: (después − antes) / tiempo."),
    ("¿Qué hace `np.diff(tabla)`?", "Da la diferencia entre cada número y el anterior. De 10 números salen 9."),
    ("Si algo **sube** en la foto, ¿su número de fila crece o baja?", "Baja: las filas se cuentan desde arriba."),
]), md('''
## 1. Preparar el taller

El de siempre, con un bloque nuevo que permite abrir otros mundos. Espera a leer «Taller listo».
'''), code(TALLER + MUNDOS + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado: a la mano le cae un cubo encima

La mano está abierta, con la palma hacia arriba. A 30 centímetros por encima hay un cubo de 4 centímetros. Lo soltamos. El vídeo va cuatro veces más despacio que la realidad.
'''), code('cubo_sobre_la_mano()'), md('''
**Qué acabas de ver.** El cubo golpea la palma, rebota y se va al suelo. La mano **no ha hecho nada**. No lo esperaba, no sabe qué es y no sabe que se le ha escapado.

Mira la última línea: desde que el cubo asoma en la foto hasta que la toca pasan menos de una décima de segundo. Menos que un parpadeo. Una mano que solo reaccione **después** del golpe siempre llega tarde. Para atraparlo tendría que **adelantarse**, y para adelantarse hay que saber cómo de deprisa viene.

Atraparlo queda lejos: sujetar cosas es la etapa 6. Hoy damos el primer paso, que es mirar bien una caída. Y para mirarla sin líos, la mano se aparta un rato: vamos a fabricar un mundo donde solo haya un suelo y un cubo.
'''), md('''
## 3. Un mundo es un texto

### 3.1. Lo que lee MuJoCo

La mano LEAP, con sus dedos y sus motores, está descrita en **un archivo de texto**. Nada más. MuJoCo lo lee y construye el mundo que dice.

El idioma de esos archivos se llama **XML**. No es Python: no da órdenes, solo **describe cosas**. Y se hace con **etiquetas**, que son palabras entre `<` y `>`. Este es un mundo completo:
'''), code(MUNDO), md('''
Ahí lo tienes: un suelo, un cubo rojo a un metro de altura y una luz. Lo has creado con diez líneas. (La pared y la regla de rayas las pone el taller para que se vea bien. La raya larga de arriba es 1 metro, y las cortas van de 10 en 10 centímetros.)

Las tres comillas `"""` son la manera que tiene Python de guardar un texto de **varias líneas**. Dentro está el mundo:

| Etiqueta | Qué describe |
|---|---|
| `<mujoco> … </mujoco>` | Todo el archivo. Lo que se abre con `<nombre>` se cierra con `</nombre>` |
| `<worldbody> … </worldbody>` | Lo que hay en el mundo |
| `<light pos="0 0 3"/>` | Una bombilla a 3 metros de altura. La barra final `/>` cierra la etiqueta en el acto, porque no lleva nada dentro |
| `<geom name="suelo" type="plane" …/>` | Una **forma**: un plano, el suelo |
| `<body name="cubo" pos="0 0 1">` | Un **cuerpo**: algo que puede tener su propio movimiento. Está en la posición `0 0 1` |
| `<freejoint name="cubo"/>` | «Este cuerpo está **suelto**»: puede ir a donde quiera y girar como quiera |
| `<geom type="box" …/>` | La forma del cuerpo: una caja |

Lo que va dentro de una etiqueta, como `pos="0 0 1"`, se llama **atributo**: un nombre, un igual y un valor entre comillas.

### 3.2. Dónde está cada cosa: tres números

Una posición son **tres números**, en metros y separados por espacios:

```text
              z (arriba)
              │
              │     y (hacia el fondo)
              │    ╱
              │   ╱
              │  ╱
              │ ╱
              └──────────── x (a la derecha)

     pos="0 0 1"   →   x = 0,   y = 0,   z = 1 metro de altura
```

Hoy solo importa la `z`: el cubo cae recto. ⚠️ Dentro de este texto, los decimales llevan **punto** y los números se separan con **espacios**, nunca con comas.

### 3.3. ⚠️ La trampa del tamaño

El cubo tiene `size="0.05 0.05 0.05"`, es decir, 5 centímetros. Pero **mide 10 de lado**. MuJoCo no pide el lado: pide la distancia **desde el centro hasta cada cara**.

```text
        ┌───────────────┐
        │               │
        │       ●───────│     size = 0.05  (del centro a la cara)
        │    centro     │     lado = 0.10  (el doble)
        └───────────────┘
```

Es una de las equivocaciones más frecuentes al empezar, y no da ningún error: el cubo sale el doble de grande y ya está. También la altura de `pos` es la del **centro** del cubo, no la de su cara de abajo.
'''), *turno('''
Escribe tu mundo. El cubo tiene que medir **12 centímetros de lado** y tener su centro a **80 centímetros** del suelo. Déjalo rojo: el buscador de la mano busca ese rojo.

La parte que falta son dos líneas, la que abre el cuerpo y la de su forma. Cópialas del mundo de arriba y cambia los números.
''', '''mi_mundo = """
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>
    ...
      <freejoint name="cubo"/>
      ...
    </body>
  </worldbody>
</mujoco>
"""
comprueba(medidas(mi_mundo), [12.0, 80.0])''', [
    '''    <body name="cubo" pos="0 0 0.8">''',
    '''      <geom type="box" size="0.06 0.06 0.06" rgba="1 0.05 0.05 1"/>'''],
    "80 centímetros son 0.8 metros. El `size` es del centro a la cara: la mitad del lado.",
    "El corrector construye tu mundo y lo mide: primero el lado, después la altura. Si has puesto `0.12` en el tamaño, te habrá salido un cubo de 24 centímetros.",
    titulo="Tu mundo"), md('''
### 3.4. ⚠️ Un cubo que no cae

¿Qué pasa si se olvida la línea `<freejoint …/>`? La celda la quita, abre ese mundo y deja pasar un segundo entero.
'''), code('''mundo_pegado = primer_mundo.replace('<freejoint name="cubo"/>', "")
abrir(mundo_pegado)
mujoco.mj_step(modelo, datos, nstep=500)
print("Ha pasado", con_coma(datos.time), "segundo")
con_regla(foto())
plt.show()'''), md('''
El cubo sigue **clavado en el aire**. Sin esa línea, el cuerpo queda pegado al mundo, como una lámpara al techo. MuJoCo no protesta: es un mundo perfectamente válido, solo que no es el que querías. Es la avería que no avisa, como la del paciente 2 de P0.4.

> **Para recordar:** en MuJoCo, un cuerpo solo se mueve de las maneras que tú le permitas. Los dedos de la mano tienen bisagras; este cubo está suelto del todo.

### 3.5. ⚠️ Una errata

Y si te equivocas al escribir una etiqueta, sí avisa. Mira la **última línea** del error, como en Py0.4:
'''), code('''abrir(primer_mundo.replace("<freejoint", "<frejoint"))''', falla=True), md('''
`unrecognized element` significa «etiqueta que no conozco», y dice cuál, `frejoint`, y **en qué línea del texto** está, la 7. Se cuenta desde la línea de las tres comillas. Con eso se encuentra en un momento.
'''), md('''
## 4. Dejarlo caer, y apuntarlo todo

### 4.1. El estado del cubo

En C0.1 viste que el **estado** es todo lo que hay que saber ahora para calcular lo que viene: dónde está cada cosa y a qué velocidad va. MuJoCo lo guarda en dos cajas, con nombres cortos:

- `qpos`: la **pos**ición.
- `qvel`: la **vel**ocidad.
'''), code('''abrir(primer_mundo)
print("Dónde está:       ", datos.joint("cubo").qpos)
print("A qué velocidad va:", datos.joint("cubo").qvel)'''), md('''
Un dedo tenía un solo número en cada caja, porque una bisagra solo puede girar. Un cubo suelto necesita más:

- En `qpos`, los tres primeros son `x`, `y`, `z`. Los otros cuatro dicen **cómo está girado**; son para el tema 6.6 y hoy no hacen falta.
- En `qvel`, los tres primeros son la velocidad en cada una de esas direcciones. Los otros tres, cómo gira.

Empezando a contar por 0, la altura está en `qpos[2]` y su velocidad en `qvel[2]`. Como el cubo está quieto, todo `qvel` es cero.

### 4.2. El diario de una caída
'''), *turno('''
Completa la función que suelta el cubo y escribe su diario. En cada página van **tres datos**: el tiempo, la altura del cubo y su velocidad. Faltan los dos últimos.

`colocar(altura)`, del taller, pone el reloj a cero y el cubo quieto a esa altura. `cada` es cuántos pasos se dejan pasar entre una página y la siguiente.
''', '''def caida(altura, cada):
    colocar(altura)
    paginas = []
    while datos.ncon == 0 and datos.time < 3:
        z = ...
        v = ...
        paginas.append([datos.time, z, v])
        mujoco.mj_step(modelo, datos, nstep=cada)
    return np.array(paginas)

diario = caida(1.0, 20)
comprueba(limpio(diario), limpio(tabla_de_caida(1.0, 20)))''', [
    '''        z = datos.joint("cubo").qpos[2]''', '''        v = datos.joint("cubo").qvel[2]'''],
    "Las dos cajas del apartado 4.1, con la posición `[2]`.",
    "El corrector enseña el diario entero: una página cada 20 pasos, es decir, cada 0,04 segundos. Desde aquí, el cuaderno usa `tabla_de_caida`, que es la misma función guardada en el taller; así puedes seguir aunque esta se te resista. El hito usará la tuya.",
    titulo="El diario de la caída"), md('''
Una pieza nueva: **`datos.ncon`** es el **n**úmero de **con**tactos, en cuántos puntos se están tocando cosas en este momento. Mientras el cubo vuela, es 0. El `while` se lee «mientras no toque nada, y como mucho durante 3 segundos». Lo segundo es un seguro, por si el cubo no cae nunca.

### 4.3. Verlo en dos gráficas
'''), code('''tabla = tabla_de_caida(1.0, 5)
tiempos, alturas, velocidades = tabla[:, 0], tabla[:, 1], tabla[:, 2]

figura, (izquierda, derecha) = plt.subplots(1, 2, figsize=(11, 4))
izquierda.plot(tiempos, alturas, color=ROJO, linewidth=2)
izquierda.set_title("Dónde está")
izquierda.set_ylabel("altura (metros)")
derecha.plot(tiempos, velocidades, color=AZUL, linewidth=2)
derecha.set_title("A qué velocidad va")
derecha.set_ylabel("velocidad (metros por segundo)")
for cuadro in [izquierda, derecha]:
    cuadro.set_xlabel("tiempo (segundos)")
plt.show()
print("La caída dura", con_coma(tiempos[-1], 2), "segundos, y al final va a", con_coma(velocidades[-1]), "metros por segundo")'''), md('''
Primero los ejes, y después cuéntalo con palabras:

- **Izquierda, dónde está.** Empieza casi plana y se va empinando: el cubo tarda en arrancar y termina a toda prisa.
- **Derecha, a qué velocidad va.** Sale **negativa**, porque la altura baja; el signo dice hacia dónde. Y es una **línea recta**: cada décima de segundo gana la misma velocidad que en la anterior.

Las dos cuentan la misma caída. ¿Se puede sacar la segunda **a partir de la primera**? Es lo que vas a hacer ahora.
'''), md('''
## 5. La velocidad, sin preguntársela a nadie

### 5.1. Dos alturas y un reloj

Imagina que el cubo solo te dijera dónde está. Es lo que pasa casi siempre: hay sensores de posición por todas partes, y de velocidad, muchos menos. Con dos páginas del diario basta:

$$\\text{velocidad} = \\frac{\\text{altura después} - \\text{altura antes}}{\\text{tiempo que ha pasado}}$$
'''), *turno('''
Escribe la función que calcula **todas** las velocidades de un diario. Recibe la columna de los tiempos y la de las alturas, y devuelve una velocidad por cada pareja de páginas seguidas. Una línea, sin bucles.

La prueba se hace de cabeza: baja 1 metro en 1 segundo, y después 3 metros en otro segundo.
''', '''def velocidad(tiempos, alturas):
    return ...

comprueba(limpio(velocidad(np.array([0, 1, 2]), np.array([10, 9, 6]))), [-1.0, -3.0])''', [
    '''    return np.diff(alturas) / np.diff(tiempos)'''],
    "`np.diff(alturas)` son todos los «después menos antes» de golpe. ¿Y el tiempo que ha pasado entre cada dos páginas?",
    "Es la misma línea con la que C0.5 sacaba las pendientes de la curva de la yema: `np.diff(filas) / np.diff(ordenes)`. Una velocidad **es** una pendiente.",
    titulo="Todas las velocidades de golpe"), md('''
### 5.2. ¿Se parece a la del simulador?

MuJoCo sí sabe la velocidad: está en `qvel`. Vamos a comparar, con una página del diario cada 50 pasos, que es una décima de segundo:
'''), code('''tabla = tabla_de_caida(1.0, 50)
calculada = np.diff(tabla[:, 1]) / np.diff(tabla[:, 0])
print("tiempo | calculada | simulador")
for n in range(len(calculada)):
    print(f"{con_coma(tabla[n + 1, 0]):>6} | {con_coma(calculada[n], 2):>9} | {con_coma(tabla[n + 1, 2], 2):>9}")'''), md('''
**No coinciden.** La calculada siempre se queda corta, en casi medio metro por segundo. ¿Está mal la cuenta?

No. Está bien, pero contesta a **otra pregunta**. Entre una página y la siguiente, el cubo ha ido cada vez más deprisa. Nuestra cuenta da la velocidad **media** de esa décima de segundo; el simulador da la de **justo ahora**, al final de ella, que ya es mayor.

Es como un viaje en coche: 90 kilómetros en una hora son 90 por hora de media, pero al llegar podías ir a 120.

¿Y si las dos páginas están más juntas? Entre una y otra habrá menos tiempo para que la velocidad cambie.
'''), *turno('''
Dos cosas, en este orden:

1. Escribe la función que dice **en qué tanto por ciento** se equivoca una velocidad calculada. Es el porcentaje de C0.4: la diferencia, sin signo, entre la de verdad, también sin signo, por 100.
2. Ejecuta, mira la tabla que sale y rellena `cada`: el **mayor** número de pasos entre páginas que deja el error por debajo del 1 %.
''', '''def error_en_porcentaje(calculada, real):
    return ...

comprueba(error_en_porcentaje(-3, -4), 25.0)
if error_en_porcentaje(-3, -4) is not ...:
    print("pasos entre páginas | peor error, desde que pasa de 1 m/s")
    for pasos in [50, 20, 10, 5, 4, 3, 2, 1]:
        tabla = tabla_de_caida(1.0, pasos)
        calculada = np.diff(tabla[:, 1]) / np.diff(tabla[:, 0])
        real = tabla[1:, 2]
        rapido = abs(real) > 1
        peor = error_en_porcentaje(calculada, real)[rapido].max()
        print(f"{pasos:>19} | {con_coma(peor, 2):>6} %")

cada = ...
comprueba(cada, 2)''', [
    '''    return abs(calculada - real) / abs(real) * 100''', '''cada = 2'''],
    "Con −3 y −4: la diferencia es 1, y 1 entre 4 es 0,25. Por 100, el 25 %. La segunda respuesta se lee en la tabla.",
    "`tabla[1:, 2]` es la columna de velocidades **desde la segunda página**, porque la primera velocidad calculada corresponde a la página 1, no a la 0. `rapido` es una máscara: cuando el cubo casi no se mueve, un error diminuto es un porcentaje enorme, y no dice nada útil.",
    titulo="¿Cómo de juntas?"), md('''
**Cuanto más juntas las dos medidas, más se parece la velocidad calculada a la de ese instante.** Con 50 pasos falla casi un 25 %; con 2, menos de un 1 %.

Y con 1 solo paso, el error es **cero**. No es casualidad. En C0.1 viste cómo mueve MuJoCo las cosas en cada paso: «posición nueva = posición de antes + velocidad × 0,002». Tú has hecho esa misma cuenta al revés, así que has recuperado justo el número que él usó. En el mundo real no hay pasos: ahí siempre se puede juntar un poco más, y nunca se llega del todo.

A la velocidad «con las dos medidas pegadísimas» se le llama **derivada**. Es la idea con la que empieza el cálculo, y tienes el cuaderno C1.1 entero para ella.

> **Para recordar:** velocidad = cuánto cambia la posición, dividido entre el tiempo. Cuanto más juntas las dos medidas, más se acerca a la de «ahora mismo».

**Buen sitio para parar.** Lo que viene es lo mismo, pero mirando.
'''), md('''
## 6. Lo que ve la mano: la velocidad con los ojos

Al cubo de verdad no se le puede preguntar su `qpos`. Un cubo no tiene sensores. **Lo único que la mano sabrá de los objetos es lo que vea y lo que toque**, y por eso este apartado es el importante.

### 6.1. Cinco instantes en una foto

Los fotógrafos usan un truco para enseñar un movimiento: dejan la cámara abierta, a oscuras, y encienden un destello cada cierto tiempo. En la foto queda el objeto repetido. Se llama **estroboscópica**:
'''), code('estroboscopica(1.0, 50)'), md('''
Entre un cubo y el siguiente pasa siempre **el mismo tiempo**, una décima de segundo. Los dos primeros se pisan y los últimos están lejísimos. La velocidad **se ve**: es la separación.

### 6.2. De filas a metros

El buscador de la mano dice en qué **fila** está el cubo. (Va pintado del mismo rojo que la yema del índice, así que sirve el de siempre: `donde_lo_ve()` lo llama y se queda con la fila.) Pero una fila no es una altura. Hace falta una regla que pase de una a otra, y la mano la va a **aprender con dos ejemplos**: pone el cubo a dos alturas conocidas y mira.
'''), *turno('''
Es la recta por dos puntos de C0.3 y C0.5. Completa:

1. `metros_por_fila`: cuánto cambia la altura por cada fila. Decide antes el signo: cuando la altura crece, ¿la fila crece o baja?
2. `altura_de(fila)`: empieza en el primer ejemplo, que está a 0,2 metros, y suma lo que toque por las filas de diferencia.
''', '''colocar(0.2)
fila_baja = donde_lo_ve()
colocar(0.9)
fila_alta = donde_lo_ve()
print("A 0,2 metros se ve en la fila", fila_baja, "y a 0,9 metros, en la", fila_alta)

metros_por_fila = ...

def altura_de(fila):
    return ...

comprueba(altura_de(fila_baja), 0.2)
comprueba(altura_de(fila_alta), 0.9)
if altura_de(fila_baja) is not ...:
    print("Una fila son", con_coma(abs(metros_por_fila) * 1000), "milímetros")
    for altura in [0.1, 0.35, 0.5, 0.75, 1.05]:
        colocar(altura)
        print("Está a", con_coma(altura * 100), "cm, y mirando dice", con_coma(altura_de(donde_lo_ve()) * 100), "cm")''', [
    '''metros_por_fila = (0.9 - 0.2) / (fila_alta - fila_baja)''',
    '''    return 0.2 + (fila - fila_baja) * metros_por_fila'''],
    "`metros_por_fila` es lo que cambia la altura entre lo que cambia la fila, con los dos puntos en el mismo orden arriba y abajo. Sale negativo: más altura, fila más pequeña.",
    "Con dos ejemplos ya acierta alturas que nunca ha visto, con medio centímetro de error como mucho. Aquí una recta basta porque el ojo mira **de frente** y el cubo sube y baja sin acercarse ni alejarse. Con la mano no era así, y por eso salía una curva. El porqué exacto está en el tema 2.4.",
    titulo="Aprender la regla"), md('''
### 6.3. ¿Cada cuánto hago las fotos?

Con el sensor, la receta era clara: **cuanto más juntas, mejor**. Probemos lo mismo con la cámara. La celda graba la caída con una foto en cada paso, y después calcula la velocidad usando fotos cada vez más separadas:

```text
 fotos:   0   1   2   3   4   5   6   7 …
          └───────┘                          separación 2: la foto 2 menos la 0
              └───────┘                      la 3 menos la 1 …
          └───────────────────┘              separación 5: la 5 menos la 0 …
```
'''), code('''grabacion = fotografiar_caida(1.0)
print("Fotos hechas:", len(grabacion))
alturas_vistas = 0.2 + (grabacion[:, 1] - 275) * (0.9 - 0.2) / (84 - 275)      # la regla del apartado 6.2
reales = grabacion[:, 2]

separaciones = [1, 2, 3, 5, 10, 15, 20, 30, 40, 50]
errores = []
for k in separaciones:
    calculada = (alturas_vistas[k:] - alturas_vistas[:-k]) / (k * 0.002)
    errores.append(float(abs(calculada - reales[k:]).mean()))
    print(f"fotos separadas {k * 2:>3} milésimas | falla {con_coma(errores[-1], 2)} m/s de media")

plt.figure(figsize=(7, 4))
plt.plot([k * 2 for k in separaciones], errores, color=ROJO, linewidth=2, marker="o")
plt.ylim(0, 0.7)
plt.xlabel("milésimas de segundo entre las dos fotos")
plt.ylabel("error medio (m/s)")
plt.title("La velocidad vista por la cámara")
plt.show()'''), md('''
(`alturas_vistas[k:]` son todas las alturas menos las `k` primeras, y `alturas_vistas[:-k]`, todas menos las `k` últimas. Al restarlas, cada foto se empareja con la de `k` fotos antes.)

**Mira la forma: baja y vuelve a subir.** Con las fotos muy separadas falla, como fallaba el sensor. Pero con las fotos **demasiado juntas falla todavía más**. ¿Por qué?

Porque el ojo solo da filas enteras. Una fila son unos 3,7 milímetros: si el cubo está a caballo entre dos, el ojo tiene que elegir una. Es un error pequeñísimo… hasta que se divide entre un tiempo pequeñísimo:

$$\\frac{0{,}0037 \\text{ metros}}{0{,}002 \\text{ segundos}} = 1{,}8 \\text{ metros por segundo}$$

Con las fotos separadas 2 milésimas, equivocarse en **una sola fila** cambia la velocidad en 1,8 metros por segundo. Con 20 milésimas, solo en 0,18.

Así que hay dos enemigos, y tiran en direcciones contrarias:

| Fotos… | Problema |
|---|---|
| muy juntas | El redondeo del ojo se agranda al dividir |
| muy separadas | La velocidad ya ha cambiado: la noticia es vieja |

Esto le pasa a **todos los robots del mundo**, con cualquier sensor real. Quien diseña uno tiene que elegir ese punto intermedio, y ahora sabes por qué existe.
'''), *turno('''
Que lo elija la mano, no tú. `separacion` tiene que ser la de la lista `separaciones` que ha dado el **menor** error.
''', '''separacion = ...
comprueba(separacion, min(zip(errores, separaciones))[1])''', [
    '''separacion = separaciones[int(np.argmin(errores))]'''],
    "`np.argmin(errores)` dice en qué posición está el error más pequeño, como en P0.5. Esa misma posición, en la otra lista, es la respuesta. Ponlo dentro de `int(...)`.",
    "Fotos cada 20 milésimas: 50 por segundo. Muchas cámaras de robot trabajan cerca de ahí, entre 30 y 60. La mano ha probado, ha medido y se ha quedado con lo mejor, y eso ya es aprender de la experiencia.",
    titulo="Que elija la mano"), md('''
### 6.4. ⚠️ Una foto no tiene velocidad

Una prueba más, y es de las que cambian la forma de pensar. Lanzamos el cubo **hacia arriba**. Sube, se para y vuelve a caer. Hacemos una foto a 40 centímetros **cuando sube**, y otra a la misma altura **cuando baja**.
'''), code('''colocar(0.4, 2.943)                                # hacia arriba, a casi 3 metros por segundo
foto_subiendo = foto()
velocidad_subiendo = float(datos.joint("cubo").qvel[2])

mujoco.mj_step(modelo, datos, nstep=299)           # medio segundo largo después
foto_bajando = foto()
velocidad_bajando = float(datos.joint("cubo").qvel[2])

mediapy.show_images([foto_subiendo, foto_bajando], titles=["subiendo", "bajando"], width=360)
print("Velocidad en la primera:", con_coma(velocidad_subiendo, 2), "| en la segunda:", con_coma(velocidad_bajando, 2))
print("¿Son iguales las dos fotos, píxel a píxel?", np.array_equal(foto_subiendo, foto_bajando))'''), md('''
**Idénticas.** Los 518 400 números de una y de otra son los mismos. Y, sin embargo, lo que va a pasar a continuación es lo contrario: en una el cubo sube, y en la otra se viene encima.

Ninguna mano, por lista que sea, podría distinguirlas. No es que le falte entrenamiento: **la respuesta no está en la foto**.

Lo que sí la contiene son **dos fotos**. Por eso, a las redes que controlan robots se les suele dar una de estas dos cosas: varias fotos seguidas, o una memoria de lo que acaban de ver. En la etapa 6, la mano adivinará con una red con memoria cuánto pesa un objeto (6.4), y la razón de fondo es esta.

> **Para recordar:** cuando una mano «no aprende», la primera pregunta es si lo que necesita saber **está en lo que ve**.
'''), md('''
## 7. Adelantarse: ¿cuándo va a llegar?

Ya sabemos dónde está el cubo y a qué velocidad viene. Con eso se puede contestar a lo que la mano necesitaba en el apartado 2: **¿cuánto falta para que toque el suelo?** Si quedan 30 centímetros y viene a 3 metros por segundo, faltan 0,3 / 3 = 0,1 segundos.

$$\\text{tiempo que falta} = \\frac{\\text{distancia hasta el suelo}}{\\text{velocidad}}$$

La distancia hasta el suelo es la altura del centro menos los 5 centímetros que hay hasta la cara de abajo. ¿Acierta?
'''), code('''tabla = tabla_de_caida(1.0, 1)
final = tabla[-1, 0]
print("cuando está a | va a      | cree que falta | falta de verdad")
for paso in [50, 100, 150, 200]:
    tiempo, altura, v = tabla[paso]
    cree = (altura - 0.05) / abs(v)
    print(f"{con_coma(altura * 100, 0):>10} cm | {con_coma(abs(v)):>5} m/s | {con_coma(cree, 2):>12} s | {con_coma(final - tiempo, 2):>13} s")'''), md('''
Al final acierta; al principio, muy mal. A 95 centímetros cree que falta casi un segundo, y falta un tercio.

Es lógico: ha supuesto que el cubo **seguirá a la velocidad de ahora**, y no es verdad, porque cada vez va más deprisa. La mano se confiaría y llegaría tarde. Sabe dónde está el cubo y cómo cambia, pero no sabe **cómo cambia ese cambio**.

Eso tiene nombre, **aceleración**, y es el tema 1.2. Con ella, la mano podrá calcular la caída entera antes de que ocurra.
'''), md('''
## 8. Dónde está el aprendizaje

- **El ojo ha aprendido una regla con dos ejemplos.** Nadie le ha explicado cómo funciona una cámara; ha visto el cubo a dos alturas y ha sacado las demás.
- **La mano ha elegido su manera de mirar.** Ha probado diez separaciones, ha medido cuánto fallaba cada una y se ha quedado con la mejor.
- **Lo que no ha aprendido** es nada sobre el mundo. No sabe por qué cae el cubo, ni cuánto tirará de él la próxima vez.

**Dónde falla la comparación con un bebé.** Un bebé también sigue con los ojos lo que cae, y con los meses aprende a adelantarse. Pero no mide en metros por segundo ni resta filas. Lo que comparten es el problema: los dos tienen que sacar un movimiento de unas imágenes que, una a una, están quietas.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Escribir un mundo en XML | En toda la etapa 1. En 2.4 montarás así el ojo de la mano, y en 4.1, sus sensores de tacto |
| `qpos` y `qvel` | Son el estado: todo lo que reciben las redes que controlan robots desde la etapa 5 |
| Velocidad = diferencia entre tiempo | En 2.2 será el freno que evita que un dedo se pase de largo |
| El equilibrio entre fotos juntas y separadas | En 4.2, donde se limpian sensores con ruido sin retrasarlos |
| Dos fotos en lugar de una | En 5.3, al decidir qué debe saber la mano, y en 6.4, con las redes con memoria |
'''), md('''
## 9. Hito 1.1

**La velocidad que calculas coincide con la del simulador, en mundos donde nunca la has probado.**

El hito usa cinco cosas tuyas: `mi_mundo`, `caida`, `velocidad`, `cada` y, para la parte de la vista, `altura_de` y `separacion`. La celda abre tu mundo, suelta el cubo desde alturas al azar y, además, **se lo lleva a otros planetas**: la Luna tira de las cosas seis veces menos que la Tierra. Pide:

1. Que tu cubo mida lo que debe y caiga.
2. Con el **sensor**: que tu velocidad falle menos del 1 % en todos los instantes en los que el cubo pasa de 1 metro por segundo.
3. Con la **cámara**: que falle menos de 0,2 metros por segundo de media.
'''), code('''fallos = 0
azar = np.random.default_rng(11)

if medidas(mi_mundo) != [12.0, 80.0] or "<freejoint" not in mi_mundo:
    print("Tu mundo no está terminado. Revisa el apartado 3 y vuelve a ejecutar tu celda")
    fallos = fallos + 1
else:
    abrir(mi_mundo)
    print("Tu mundo: un cubo de 12 cm que cae")
    for planeta, gravedad in [("la Tierra", 9.81), ("Marte", 3.73), ("la Luna", 1.62)]:
        modelo.opt.gravity[2] = -gravedad
        altura = float(azar.uniform(0.7, 1.05))

        diario = respuesta_de(caida, altura, cada)
        peor = None
        if type(diario) != str and diario.dtype == float:
            calculada = respuesta_de(velocidad, diario[:, 0], diario[:, 1])
            if type(calculada) == np.ndarray and len(calculada) == len(diario) - 1:
                real = diario[1:, 2]
                rapido = abs(real) > 1
                if rapido.any():
                    peor = float((abs(calculada - real)[rapido] / abs(real)[rapido] * 100).max())

        visto = None
        if type(separacion) == int and type(respuesta_de(altura_de, 100)) == float:
            fotos = fotografiar_caida(altura, separacion)
            con_los_ojos = np.diff(altura_de(fotos[:, 1])) / np.diff(fotos[:, 0])
            visto = float(abs(con_los_ojos - fotos[1:, 2]).mean())

        print("En", planeta, "desde", con_coma(altura * 100, 0), "cm:",
              "sensor, sin medir" if peor is None else "el sensor falla un " + con_coma(peor, 2) + " % como mucho",
              "|", "cámara, sin medir" if visto is None else "la cámara, " + con_coma(visto, 2) + " m/s de media")
        if peor is None or peor >= 1:
            fallos = fallos + 1
        if visto is None or visto >= 0.2:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 1.1 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Revisa los «Tu turno» que falten")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `modelo.opt.gravity[2] = -gravedad` | Cambia cuánto tira el planeta hacia abajo. 9,81 es la Tierra; de dónde sale ese número, en el tema 1.2 |
| `type(diario) != str and diario.dtype == float` | Comprueba que tu función ha devuelto una tabla de números, y no un error ni los tres puntos |
| `[rapido]` y `.max()` | El peor error, contando solo cuando el cubo va a más de 1 metro por segundo |
| `"…" if peor is None else "…"` | Un `if` en una sola línea, como en Py0.3: elige entre dos textos |

Fíjate en que la cámara **falla menos en la Luna**. Allí la velocidad cambia más despacio, y la noticia de hace un momento sigue siendo buena.
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a F son los de siempre. El G es nuevo y te acompañará toda la etapa 1.

| Orden | Qué hace |
|---|---|
| `limpio(tabla)` | Prepara un resultado para el corrector: pasa las tablas de NumPy a listas y redondea |
| `abrir(texto)` | Construye el mundo del texto, le añade la pared y la regla, y pone el ojo de frente. `global` significa que cambia las cajas `modelo`, `datos` y `camara` **para todo el cuaderno**: a partir de ahí, `foto()` y `buscar_yema` trabajan en el mundo nuevo |
| `mujoco.MjSpec.from_string(texto)` | Lee el texto, pero deja retocar el mundo antes de construirlo. `.compile()` lo construye. Sin retoques bastaría `mujoco.MjModel.from_xml_string(texto)`, la misma idea que el `from_xml_path` de la mano |
| `contype=0, conaffinity=0` | Las rayas de la regla no chocan con nada: son solo un dibujo |
| `foto()` | La de siempre, con `mj_forward` delante. Al dar un paso, MuJoCo calcula las posiciones nuevas, pero no recoloca las piezas hasta el siguiente; sin esa línea, cada foto enseñaría el mundo de 2 milésimas antes |
| `colocar(altura, velocidad)` | Pone el reloj a cero y escribe en `qpos` y `qvel` del cubo |
| `donde_lo_ve()` | `buscar_yema` con el rojo del índice, quedándose con la fila |
| `con_regla(imagen)` | Dibuja la foto con los números de la regla |
| `tabla_de_caida(altura, cada)` | Tu función `caida`, ya resuelta |
| `fotografiar_caida(altura, cada)` | El diario de la cámara: tiempo, fila y, para comparar, la velocidad del simulador |

| Bloque H | Qué hace |
|---|---|
| `cubo_sobre_la_mano()` | El apartado 2. Coge la escena de la mano y le añade un cuerpo suelto con una caja |
| `medidas(texto)` | Construye tu mundo y mide el cubo |
| `estroboscopica(altura, cada)` | Una foto cada tantos pasos, y copia los píxeles rojos de todas en una sola. A cada cubo le oscurece el borde, para que se distingan los que se pisan |
| `respuesta_de(funcion, ...)` | La de P0.4: llama a tu función y, si falla, devuelve el nombre del error |
'''), md('''
## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `XML Error: ... line 8` | Una errata en tu mundo, en esa línea del texto. Se cuenta desde la de las tres comillas |
| `XML_ERROR_MISMATCHED_ELEMENT` | Una etiqueta abierta sin cerrar: falta un `</body>` o la barra de `/>` |
| `bad format in attribute 'pos'` | Has puesto una coma decimal. Dentro del texto, los decimales van con punto |
| «No es un cubo» | Los tres números de `size` no son iguales |
| El cubo no cae | Falta `<freejoint name="cubo"/>` |
| `KeyError: ... 'cubo'` | El cuerpo o su `freejoint` no se llaman `cubo` |
| `operands could not be broadcast together` | Restas dos tablas de distinto tamaño. Hay siempre una velocidad menos que alturas: compara con `tabla[1:, 2]` |
| Las velocidades salen positivas al caer | Has restado al revés: es «después menos antes» |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| XML | Un idioma para describir cosas con etiquetas. Los mundos de MuJoCo se escriben en él |
| Etiqueta y atributo | `<body pos="0 0 1">`: `body` es la etiqueta, y `pos`, un atributo |
| Cuerpo (`body`) y forma (`geom`) | Lo que se mueve, y el aspecto y el choque que tiene |
| `freejoint` | Lo que deja a un cuerpo suelto en el espacio |
| `qpos` y `qvel` | Las posiciones y las velocidades de todo: el estado |
| Contacto | Un punto donde dos cosas se tocan. `datos.ncon` los cuenta |
| Velocidad media | La de un tramo entero |
| Derivada | La velocidad con las dos medidas pegadísimas: la de un instante |
| Estroboscópica | Una foto con varios instantes superpuestos |

**Sigue en C1.1**, el cuaderno de ciencia: qué significa ir a cierta velocidad en un instante en el que, por definición, no te mueves.
''')]
