"""El cuaderno P1.5: un muelle, un freno y el dedo que deja de rebotar. Lo monta generar_cuadernos.py."""
from comun import CARRIL, CUBO, DE_LADO, MUELLE, MUNDOS, PENDULO
from cuaderno import CORRECTOR, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar hoy ---
def carrera_de_frenos(frenos=(0, 2, 10), segundos=2):
    """Tres cubos con el mismo muelle y distinto freno. La raya verde es la meta de cada uno."""
    piezas, cables = "", ""
    for n, freno in enumerate(frenos):
        z = 0.85 - 0.3 * n
        piezas += (f'<geom type="box" pos="0 0 {z - 0.066}" size="0.75 0.02 0.01" rgba="0.45 0.5 0.55 1"/>'
                   f'<geom type="box" pos="0 0.06 {z}" size="0.004 0.004 0.085" rgba="0 0.55 0.35 1" contype="0" conaffinity="0"/>'
                   f'<geom type="box" pos="-0.74 0 {z}" size="0.01 0.03 0.06" rgba="0.45 0.5 0.55 1"/><site name="pared{n}" pos="-0.74 0 {z}"/>'
                   f'<body name="c{n}" pos="0 0 {z}"><joint type="slide" axis="1 0 0" stiffness="50" damping="{freno}"/><site name="cubo{n}" pos="-0.05 0 0"/>'
                   f'<geom type="box" size="0.05 0.05 0.05" mass="0.5" rgba="1 0.05 0.05 1"/></body>')
        cables += f'<spatial width="0.006" rgba="0.1 0.3 0.7 1"><site site="pared{n}"/><site site="cubo{n}"/></spatial>'
    abrir('<mujoco><worldbody><light pos="0 0 3"/><geom type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>'
          + piezas + "</worldbody><tendon>" + cables + "</tendon></mujoco>", regla=False)
    datos.qpos[:] = -0.3
    fotos = []
    for _ in range(round(segundos / 0.04)):
        fotos.append(foto())
        mujoco.mj_step(modelo, datos, nstep=20)
    mediapy.show_video(fotos, fps=12, width=420)

def ver_muelle(texto):
    """Lo que dice tu mundo: [muelle, freno, masa]."""
    if "..." in texto:
        return ...
    try:
        prueba = mujoco.MjModel.from_xml_string(texto)
        return [float(prueba.jnt_stiffness[0]), float(prueba.dof_damping[0]), round(float(prueba.body("cubo").mass[0]), 3)]
    except Exception as error:
        return "MuJoCo no entiende el texto: " + str(error).strip()

def fuerza_medida(posicion, velocidad, muelle, freno):
    """Coloca el cubo ahí, a esa velocidad, y mide con qué fuerza tiran de él el muelle y el freno juntos."""
    mundo = mujoco.MjModel.from_xml_string(mundo_con(muelle, freno, 0.5))
    vida = mujoco.MjData(mundo)
    vida.qpos[0], vida.qvel[0] = posicion, velocidad
    mujoco.mj_forward(mundo, vida)
    return float(vida.qfrc_passive[0])

def dibujar_diarios(frenos, muelle=50, segundos=2):
    """La posición del cubo con cada freno, en una sola gráfica."""
    plt.figure(figsize=(8, 3.8))
    plt.axhline(0, color=VERDE, linewidth=1.5, linestyle="--")
    plt.text(segundos, 1, "la meta", color=VERDE, ha="right", va="bottom")
    for freno, color in zip(frenos, [ROJO, AZUL, "#b45f06", "#7a3db8"]):
        diario = soltar_muelle(muelle, freno, segundos=segundos)
        plt.plot(diario[:, 0], diario[:, 1] * 100, color=color, linewidth=1.8, label=f"freno {con_coma(freno, 0)}")
    plt.xlabel("tiempo (segundos)")
    plt.ylabel("distancia a la meta (cm)")
    plt.legend(loc="upper right", bbox_to_anchor=(1.22, 1))
    plt.show()

def prueba_de_mentira(freno):
    """Para comprobar tu función sin simular nada: unos resultados inventados."""
    return {1: (90, 0.5), 2: (0.4, 0.7), 3: (0.2, 0.6), 4: (0, 0.9), 5: (0, 1.4)}[freno]

# El dedo: su freno, su carga y lo que ve el ojo
NUDILLO = (233, 219)                                         # lo dedujo la mano en P1.4, con dos fotos
GIRO = modelo.joint("if_mcp").dofadr[0]                      # el sitio del nudillo del índice en las tablas de MuJoCo
YEMA = modelo.body("if_ds").id
MASA_DE_LA_YEMA = float(modelo.body_mass[YEMA])
FRENO_DE_FABRICA = float(modelo.dof_damping[GIRO])

def poner_freno(freno):
    modelo.dof_damping[GIRO] = freno

def cargar_yema(gramos):
    """Le pone a la yema un dedal que no se ve, con esos gramos."""
    modelo.body_mass[YEMA] = MASA_DE_LA_YEMA + gramos / 1000

def angulo_de_la_yema():
    """El ángulo del dedo visto desde fuera: la yema respecto al nudillo que dedujo la mano. Sin sensores."""
    columna_vista, fila_vista = buscar_yema(foto(), "indice")
    return float(np.degrees(np.arctan2(NUDILLO[1] - fila_vista, columna_vista - NUDILLO[0])))

def mirar_el_golpe(freno, mirar=angulo_de_la_yema, orden=60):
    """El dedo, quieto en 0, recibe la orden de golpe. Mira 40 veces, una cada 8 milésimas, y una última cuando ya está quieto."""
    poner_freno(freno)
    mujoco.mj_resetData(modelo, datos)
    dejar_pasar(0.5)
    ordenar("indice", orden)
    vistos = []
    for _ in range(40):
        vistos.append(mirar())
        mujoco.mj_step(modelo, datos, nstep=4)
    dejar_pasar(1)
    vistos.append(mirar())
    return vistos

def tiempo_en_llegar(vistos):
    """Cuándo entra en su sitio para no volver a salir: a menos de grado y medio de donde acaba."""
    fuera = [n for n in range(len(vistos)) if abs(vistos[n] - vistos[-1]) > 1.5]
    return (fuera[-1] + 1) * 0.008 if fuera else 0

def dos_golpes(frenos):
    """El mismo golpe con dos frenos, a cámara muy lenta."""
    videos = []
    for freno in frenos:
        poner_freno(freno)
        mujoco.mj_resetData(modelo, datos)
        dejar_pasar(0.5)
        ordenar("indice", 60)
        fotos = []
        for _ in range(30):
            fotos.append(foto()[60:260, 90:370])
            mujoco.mj_step(modelo, datos, nstep=4)
        videos.append(fotos)
    mediapy.show_videos(videos, titles=["freno " + con_coma(f, 2) for f in frenos], fps=8, width=340)

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

print("Taller listo. Hoy se frena.")
'''

P = [md(r'''
# P1.5 · Un muelle con freno: el dedo que deja de rebotar

**Etapa 1, un mundo con física. Cuaderno de práctica.** Va después de C1.4. Es el último tema de la etapa.

## Qué vas a hacer hoy

En P1.2, la mano ordenó al índice doblarse hasta 60 grados, y el dedo **se pasó hasta los 71** antes de volver. Lo dejamos ahí. Hoy lo arreglas.

Para eso hay que entender qué lleva dentro un motor de robot. Y lo que lleva dentro, visto desde fuera, es de lo más corriente: **un muelle y un freno**, como los de la puerta de un hospital o la suspensión de un coche.

Al terminar:

- Sabrás qué fuerza hace un muelle, qué fuerza hace un freno y por qué hacen falta los dos.
- Habrás escrito la función que **elige el freno justo**: ni rebota ni se duerme.
- La mano la usará sobre sí misma: probará frenos, **mirará** cuánto rebota su yema y se quedará con el mejor.
- Le pondrás un dedal pesado, y tendrá que volver a aprenderlo.

Hay cuatro «✏ Tu turno». Calcula unas dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué hace la velocidad de algo cuando la suma de las fuerzas es cero?", "Se queda como está. Si se movía, sigue moviéndose. Es la primera ley, de C1.3."),
    ("¿Cómo dedujo la mano dónde tiene el nudillo?", "Con dos fotos de la yema. Lo que gira dibuja un círculo, y el nudillo es su centro."),
    ("¿Cómo se busca el mejor valor de algo probando?", "Se prueban muchos, se puntúa cada uno y se guarda el mejor de los que llevas. Lo hiciste en C0.5 con las rectas y en P1.2 con la gravedad."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + MUNDOS + CUBO + CARRIL + PENDULO + DE_LADO + MUELLE + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado: tres frenos

Tres cubos iguales, cada uno atado a la pared de la izquierda por un muelle (la línea azul). Los tres muelles son idénticos y quieren llevar su cubo a la **raya verde**. Lo que cambia es el freno: arriba, ninguno; en medio, poco; abajo, el justo.
'''), code('carrera_de_frenos()'), md('''
**Qué acabas de ver.**

- **Sin freno**, el cubo pasa de largo, vuelve, pasa de largo otra vez… y no acaba nunca.
- **Con poco freno**, se pasa, pero cada vez menos, y termina por quedarse.
- **Con el justo**, va directo y se para. Sin rodeos.

El de arriba es un dedo que tiembla. El de abajo, uno que sirve para algo.
'''), md('''
## 3. El muelle

### 3.1. Cómo se escribe

En MuJoCo no hace falta dibujar un muelle: es una propiedad de la articulación.
'''), code('''print(mundo_muelle)'''), md('''
- **`stiffness="50"`** es la **rigidez** del muelle: con cuánta fuerza tira por cada metro que lo apartas. Un muelle blando, de bolígrafo, tiene poca; el de un coche, muchísima.
- **`damping="2"`** es el **freno**. En los libros lo verás como *amortiguamiento*.

El muelle quiere tener la articulación en 0, que es donde está el cubo al empezar. Ese sitio es su **meta**.
'''), *turno('''
Escribe la línea de la articulación para un muelle de rigidez **80** y freno **5**. Lo demás es igual que arriba.
''', '''mi_muelle = """
<mujoco>
  <worldbody>
    <body name="cubo" pos="0 0 0.5">
      ...
      <geom type="box" size="0.05 0.05 0.05" mass="0.5" rgba="1 0.05 0.05 1"/>
    </body>
  </worldbody>
</mujoco>
"""
comprueba(ver_muelle(mi_muelle), [80.0, 5.0, 0.5])''', [
    '''      <joint name="cubo" type="slide" axis="1 0 0" stiffness="80" damping="5"/>'''],
    "Copia la línea del `joint` de arriba y cambia los dos números.",
    "Con esas dos palabras, `stiffness` y `damping`, se describen puertas, suspensiones, camas elásticas y dedos de robot.",
    titulo="Un muelle más duro"), md('''
### 3.2. Con qué fuerza tira

Apartamos el cubo a varias distancias de la meta y medimos la fuerza, sin freno:
'''), code('''print("posición (m) | fuerza (N)")
for posicion in [-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3]:
    print(f"{con_coma(posicion):>12} | {con_coma(fuerza_medida(posicion, 0, muelle=50, freno=0)):>6}")'''), md('''
Dos cosas:

- **El doble de lejos, el doble de fuerza.** Es una proporción (C0.4), y el número que multiplica es la rigidez: 50.
- **Siempre hacia la meta.** Si el cubo está a la izquierda, en negativo, la fuerza es positiva, hacia la derecha. Y al revés.

Las dos se resumen en: fuerza = rigidez × **lo que falta para la meta**. Y «lo que falta» es `meta - posicion`.

### 3.3. ¿Por qué no se para en la meta?

Al llegar a la meta, el muelle no tira nada. ¿No debería pararse?
'''), code('''diario = soltar_muelle(50, 0, segundos=1.3)
figura, (arriba, abajo) = plt.subplots(2, 1, figsize=(8, 4.6), sharex=True)
arriba.plot(diario[:, 0], diario[:, 1] * 100, color=ROJO, linewidth=2)
arriba.set_ylabel("posición (cm)")
abajo.plot(diario[:, 0], diario[:, 2], color=AZUL, linewidth=2)
abajo.set_ylabel("velocidad (m/s)")
abajo.set_xlabel("tiempo (segundos)")
for cuadro in [arriba, abajo]:
    cuadro.axhline(0, color=GRIS, linewidth=1)
    for paso in [0.157, 0.471, 0.785, 1.1]:
        cuadro.axvline(paso, color=VERDE, linewidth=1.2, linestyle="--")
plt.show()'''), md('''
Las rayas verdes marcan los momentos en que el cubo pasa por la meta. Mira la velocidad justo ahí: **es la máxima**. Llega a la meta lanzado.

Y en ese instante la fuerza es cero, así que, según la primera ley, sigue como iba: de largo. El muelle solo empieza a tirar de vuelta **cuando ya se ha pasado**.

Las curvas te sonarán: son las ondas de C1.4. El cubo va y viene como la sombra de algo que da vueltas.
'''), md('''
## 4. El freno

### 4.1. Una fuerza contra la velocidad

Lo que falta es alguien que mire **lo deprisa que va**, y no solo dónde está. Eso hace el freno: empuja en contra del movimiento, y más cuanto más deprisa se mueve.
'''), code('''print("velocidad (m/s) | fuerza del freno (N), con el cubo en la meta")
for velocidad in [-2, -1, 0, 1, 2]:
    print(f"{velocidad:>15} | {con_coma(fuerza_medida(0, velocidad, muelle=50, freno=2)):>6}")'''), md('''
Otra proporción, con el signo contrario: fuerza = −freno × velocidad. Con el cubo quieto, no hace nada.

> **Para recordar:** el muelle mira **dónde** estás y tira hacia la meta. El freno mira **lo deprisa que vas** y tira hacia atrás.
'''), *turno('''
Escribe la suma de las dos fuerzas: la del muelle, rigidez × lo que falta para la meta, y la del freno, en contra de la velocidad.

La celda la compara con la que mide MuJoCo en cuatro situaciones.
''', '''def fuerza_total(posicion, velocidad, meta, muelle, freno):
    return ...

comprueba(fuerza_total(1, 0, 3, 10, 2), 20)
comprueba(fuerza_total(3, 4, 3, 10, 2), -8)
if fuerza_total(1, 0, 3, 10, 2) is not ...:
    for posicion, velocidad in [(-0.3, 0), (-0.1, 1.5), (0, 2), (0.05, -1)]:
        print(f"en {con_coma(posicion, 2):>5} m, a {con_coma(velocidad):>4} m/s | tu cuenta: {con_coma(fuerza_total(posicion, velocidad, 0, 50, 5)):>5} N",
              f"| MuJoCo: {con_coma(fuerza_medida(posicion, velocidad, 50, 5)):>5} N")''', [
    '''    return muelle * (meta - posicion) - freno * velocidad'''],
    "Son dos trozos. El primero, `muelle * (...)`; el segundo se resta: `- freno * velocidad`.",
    "Mira la segunda situación: el cubo **aún no ha llegado** a la meta y la fuerza ya es hacia atrás. El freno empieza a parar antes de llegar, y por eso no se pasa. Esta línea es la que llevan dentro casi todos los motores de robot del mundo. En el tema 2.2 la verás con su nombre de guerra: control PD.",
    titulo="Muelle y freno"), md('''
### 4.2. ¿Cuánto freno?
'''), code('''dibujar_diarios([1, 5, 9, 40])
print("freno | se pasa (mm) | tarda en quedarse en la meta (s)")
for freno in [1, 5, 9, 20, 40]:
    se_pasa, tarda = probar_freno(freno)
    print(f"{freno:>5} | {con_coma(se_pasa):>12} | {con_coma(tarda, 2) if tarda < 2.99 else 'más de 3':>10}")'''), md('''
Con poco freno, rebota. Con demasiado, tampoco va bien: el cubo se arrastra hacia la meta como si estuviera **dentro de un bote de miel**.

Más freno no es mejor. **Hay un punto justo**, y es el que va más rápido de todos los que no se pasan.

**Buen sitio para parar.**
'''), md('''
## 5. Encontrar el freno justo

Vamos a escribir quien lo busque. El plan es el de siempre: probar, puntuar y guardar el mejor. Lo nuevo es que ahora hay **dos** cosas que mirar, y una manda sobre la otra:

1. Si se pasa 1 milímetro o más, **descartado**, por rápido que sea.
2. De los que quedan, el que **menos tarde**.
'''), *turno('''
Completa la función. `candidatos` es la lista de frenos que hay que probar, y `probar(freno)` devuelve dos números: cuánto se pasa y cuánto tarda.

- En el `if`: que se pase **menos de 1** y, además, tarde menos que el mejor hasta ahora.
- Dentro: apuntar que este freno es el nuevo mejor.
''', '''def elegir_freno(candidatos, probar):
    mejor_freno, mejor_tiempo = None, 1000
    for freno in candidatos:
        se_pasa, tarda = probar(freno)
        if ...:
            mejor_tiempo = tarda
            mejor_freno = ...
    return mejor_freno

comprueba(elegir_freno([1, 2, 3, 4, 5], prueba_de_mentira), 3)
if type(elegir_freno([1, 2, 3, 4, 5], prueba_de_mentira)) == int:
    elegido = elegir_freno(range(1, 41), probar_freno)
    print("El freno justo para nuestro cubo es", elegido, "y se pasa", con_coma(probar_freno(elegido)[0], 2), "milímetros")
    dibujar_diarios([elegido])''', [
    '''        if se_pasa < 1 and tarda < mejor_tiempo:''',
    '''            mejor_freno = freno'''],
    "Las dos condiciones se juntan con `and`. En la segunda, compara `tarda` con `mejor_tiempo`.",
    "Fíjate en que `elegir_freno` no sabe nada de cubos ni de muelles: recibe **una función**, `probar`, y la usa. Se le puede dar otra que pruebe otra cosa. Es lo que vas a hacer ahora mismo.",
    titulo="Elegir el freno"), md('''
Lo que acabas de escribir, «esto no se permite, y de lo demás, lo más rápido», es una **recompensa**: una manera de decir qué es hacerlo bien. En la etapa 5, el robot aprenderá con recompensas, y verás que escribirlas bien es más difícil de lo que parece.
'''), md('''
## 6. Lo que ve la mano: su propio rebote

### 6.1. El motor de un dedo es un muelle

Miremos la fuerza que hace el motor del índice cuando la orden es 60 y el dedo está en distintos sitios:
'''), code('''mirar_de_lado()
print("orden: 60 grados")
print("el dedo está en | le faltan | el motor hace")
for grados in [0, 20, 40, 60, 80]:
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", 60)
    datos.joint("if_mcp").qpos[0] = np.radians(grados)
    mujoco.mj_forward(modelo, datos)
    print(f"{grados:>15} | {60 - grados:>9} | {con_coma(datos.actuator('if_mcp_act').force[0], 2):>5}")'''), md('''
El doble de lejos, el doble de fuerza; y en la orden, cero. **Es un muelle, y la orden es su meta.** Dar una orden a un dedo no es moverlo: es **cambiar de sitio la meta de su muelle**, y dejar que tire.

(La fuerza de un motor es de **giro**, y se mide en newtons-metro. Se llama *par* y es del tema 6.1. Para hoy da igual.)

Y como todo muelle, rebota si le falta freno. La fábrica le ha puesto uno de 0,03.

### 6.2. El ojo mide el rebote

`mirar_el_golpe(freno)` pone ese freno, da la orden de golpe y mira la yema 40 veces mientras se mueve, más una última cuando ya está quieta. Devuelve la lista de ángulos **vistos**, sin tocar ningún sensor. Los calcula como en P1.4: dónde está la yema respecto al nudillo que ella misma dedujo.
'''), *turno('''
Escribe cuánto se pasa el dedo: el ángulo más grande que ha visto, menos el último de la lista, que es donde se ha quedado.
''', '''def cuanto_se_pasa(vistos):
    return ...

comprueba(cuanto_se_pasa([0, 40, 70, 55, 60]), 10)
if cuanto_se_pasa([0, 40, 70, 55, 60]) is not ...:
    vistos = mirar_el_golpe(FRENO_DE_FABRICA)
    plt.figure(figsize=(8, 3.4))
    plt.axhline(vistos[-1], color=VERDE, linewidth=1.5, linestyle="--")
    plt.plot(np.arange(40) * 8, vistos[:-1], "o-", color=ROJO, markersize=4)
    plt.xlabel("tiempo (milésimas de segundo)")
    plt.ylabel("ángulo que ve el ojo (grados)")
    plt.show()
    print("Se pasa", con_coma(cuanto_se_pasa(vistos)), "grados y tarda", con_coma(tiempo_en_llegar(vistos) * 1000, 0), "milésimas en quedarse quieto")''', [
    '''    return max(vistos) - vistos[-1]'''],
    "El más grande de una lista lo da `max(...)`. El último, el índice −1.",
    "El sensor del nudillo marca un poco menos, unos 12 grados de rebote. No es un error del ojo: ve la **punta** del dedo, que tiembla también con las otras dos articulaciones. El sensor solo se entera de la suya. Para coger algo, lo que importa es la punta.",
    titulo="Medir el rebote mirando"), md('''
### 6.3. La mano busca su freno

Ya están todas las piezas. `elegir_freno`, la función que escribiste para un cubo, no cambia ni una letra. Solo le damos otra manera de probar:
'''), code('''FRENOS_DEL_DEDO = [0.01, 0.03, 0.05, 0.07, 0.09, 0.12, 0.16, 0.2, 0.3]

def probar_dedo(freno):
    """Un golpe con ese freno, mirado por el ojo: cuántos grados se pasa y cuánto tarda."""
    vistos = mirar_el_golpe(freno)
    print(f"  freno {con_coma(freno, 2)}: se pasa {con_coma(cuanto_se_pasa(vistos)):>4} grados y tarda {con_coma(tiempo_en_llegar(vistos) * 1000, 0):>3} milésimas")
    return cuanto_se_pasa(vistos), tiempo_en_llegar(vistos)

listos = type(elegir_freno([1, 2, 3], prueba_de_mentira)) == int and cuanto_se_pasa([1, 2, 1]) is not ...
if listos:
    freno_del_dedo = elegir_freno(FRENOS_DEL_DEDO, probar_dedo)
    print("La mano se queda con el freno", con_coma(freno_del_dedo, 2))
    dos_golpes([FRENO_DE_FABRICA, freno_del_dedo])
else:
    print("Primero, los ejercicios 3 y 4")'''), md('''
Míralos juntos. El de la izquierda es el dedo de fábrica, el que nos traía de cabeza desde P1.2. El de la derecha se ha puesto **él mismo** el freno, después de nueve intentos y sin que nadie le dijera el número. Lo ha sabido mirándose.

### 6.4. ⚠️ El freno justo deja de serlo

Ahora le ponemos en la yema un dedal de **80 gramos** que no se ve en la foto. No tocamos nada más:
'''), code('''if listos:
    cargar_yema(80)
    vistos = mirar_el_golpe(freno_del_dedo)
    print("Con el dedal y el freno de antes, se pasa", con_coma(cuanto_se_pasa(vistos)), "grados")
    print("Vuelve a buscar:")
    freno_con_dedal = elegir_freno(FRENOS_DEL_DEDO, probar_dedo)
    print("Con el dedal, la mano se queda con el freno", con_coma(freno_con_dedal, 2))
    cargar_yema(0)
else:
    print("Primero, los ejercicios 3 y 4")'''), md('''
Vuelve a rebotar. Con más masa, el muelle y el freno son los mismos, pero hay más que parar: es la segunda ley de P1.3.

**Es uno de los problemas de verdad de la robótica.** En cuanto la mano coge algo, su cuerpo cambia, y lo que estaba bien ajustado deja de estarlo. Hay tres salidas, y las verás todas: volver a aprender, como hoy; calcular el freno a partir de la masa, en C1.5; o una red que lo note sola y se adapte sobre la marcha, en el tema 6.4.

> **Para recordar:** el freno justo depende de la masa. Si cambia lo que llevas, cambia el freno.
'''), md('''
## 7. Dónde está el aprendizaje

Es la primera vez que la mano aprende **a moverse mejor**. Hasta hoy aprendía cómo es: dónde está su yema, cuánto pesa un cubo, dónde tiene el nudillo. Hoy ha cambiado algo de sí misma para que le salga mejor.

El método es el más antiguo que existe: probar, ver qué pasa y quedarse con lo que funciona. Tiene tres piezas, y son las mismas que tendrá el robot de la etapa 5:

| Pieza | Hoy | En la etapa 5 |
|---|---|---|
| Lo que puede cambiar | Un número: el freno | Miles: los de una red |
| Cómo sabe si va bien | No pasarse, y tardar poco | Una recompensa |
| Cómo elige qué probar | Una lista de nueve | Empieza al azar y se va acercando |

Con un número y nueve candidatos, probarlos todos es fácil. Con dieciséis motores y nueve frenos para cada uno saldrían 1.853 billones de combinaciones: a dos golpes por segundo, unos **treinta millones de años**. Por eso hacen falta la derivada, que dice **hacia dónde** mejorar, y todo lo que viene después.

**Dónde falla la comparación con un bebé.** Los primeros movimientos de un bebé hacia un objeto son a trompicones: se pasa, corrige, se vuelve a pasar. Tarda meses en suavizarlos. Se parece mucho. Pero él no cambia un número: aprende a tensar a la vez los músculos de los dos lados del brazo, y a frenar **antes**, porque prevé lo que va a pasar. Eso lo hará nuestra mano mucho más adelante, en la etapa 7.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Muelle hacia la meta y freno contra la velocidad | En 2.2, en los dieciséis motores; en 8.2 a 8.4, en el brazo |
| La orden es la meta de un muelle | En 4.5: por eso apretar es pedir **más** de lo que se puede llegar |
| Descartar lo malo y elegir lo más rápido | En la etapa 5, al escribir recompensas |
| El ajuste cambia con lo que llevas | En 6.4 y en 7.4, con el vaso de agua |
'''), md('''
## 8. Hito 1.5

**Eliges el freno justo para que no rebote, y la mano lo elige mirándose.**

El hito usa `fuerza_total`, `elegir_freno` y `cuanto_se_pasa`. Pide:

1. La fuerza de seis situaciones **al azar**, igual que la de MuJoCo.
2. El freno de tres cubos con muelle y masa al azar: que no se pase ni 1 milímetro y que tarde, como mucho, un 10 % más que el mejor posible.
3. La mano, con un dedal **de peso desconocido**, elige su freno solo mirando. Después se comprueba con el sensor: menos de 2 grados de rebote y menos de dos décimas de segundo.
'''), code('''fallos = 0
azar = np.random.default_rng(15)

for n in range(6):
    posicion, velocidad = float(azar.uniform(-0.3, 0.3)), float(azar.uniform(-2, 2))
    muelle, freno = float(azar.uniform(10, 200)), float(azar.uniform(0, 20))
    tuya, real = respuesta_de(fuerza_total, posicion, velocidad, 0, muelle, freno), fuerza_medida(posicion, velocidad, muelle, freno)
    if type(tuya) != float or abs(tuya - real) > 0.01:
        print("fuerza_total no coincide con MuJoCo. Revisa el apartado 4")
        fallos = fallos + 1
        break
else:
    print("Las seis fuerzas, iguales que las de MuJoCo")

if type(respuesta_de(elegir_freno, [1, 2, 3], prueba_de_mentira)) != int or type(respuesta_de(cuanto_se_pasa, [1, 3, 2])) != int:
    print("Falta elegir_freno o cuanto_se_pasa. Revisa los apartados 5 y 6")
    fallos = fallos + 1
else:
    candidatos = np.arange(1, 50, 1.0).tolist()
    for n in range(3):
        muelle, masa = round(float(azar.uniform(20, 200))), round(float(azar.uniform(0.2, 1.5)), 2)
        probar = lambda freno: probar_freno(freno, muelle, masa)
        elegido = elegir_freno(candidatos, probar)
        if elegido is None:
            print("elegir_freno no ha encontrado ninguno, y sí que lo hay")
            fallos = fallos + 1
            continue
        se_pasa, tarda = probar(elegido)
        mejor = min(t for p, t in map(probar, candidatos) if p < 1)
        print(f"Muelle {muelle:>3}, masa {con_coma(masa, 2)} kg: eliges {con_coma(elegido, 0):>2}. Se pasa {con_coma(se_pasa, 2)} mm y tarda {con_coma(tarda, 2)} s (lo mejor posible, {con_coma(mejor, 2)})")
        if se_pasa >= 1 or tarda > mejor * 1.1:
            fallos = fallos + 1

    mirar_de_lado()
    gramos = int(azar.integers(30, 90))
    cargar_yema(gramos)
    print("La mano lleva un dedal, y no sabe cuánto pesa. Prueba mirando:")
    elegido = elegir_freno(FRENOS_DEL_DEDO, probar_dedo) or 0          # si no elige ninguno, se queda sin freno
    sentidos = mirar_el_golpe(elegido, mirar=lambda: angulo_real("indice"))
    rebote, tarda = max(sentidos) - sentidos[-1], tiempo_en_llegar(sentidos)
    print(f"Elige {con_coma(elegido, 2)}. El dedal era de {gramos} gramos. Según el sensor, se pasa {con_coma(rebote)} grados y tarda {con_coma(tarda * 1000, 0)} milésimas")
    if rebote >= 2 or tarda >= 0.2:
        fallos = fallos + 1
    cargar_yema(0)

if fallos == 0:
    print("HITO 1.5 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `probar = lambda freno: probar_freno(freno, muelle, masa)` | Una función escrita en una línea: recibe el freno y prueba **este** cubo |
| `min(t for p, t in map(probar, candidatos) if p < 1)` | Prueba todos los candidatos y se queda con el tiempo más corto de los que no se pasan |
| `mirar=lambda: angulo_real("indice")` | El mismo golpe, pero medido con el sensor en vez de con el ojo |

**Con esto acaba la práctica de la etapa 1.** Tu mano vive en un mundo con física: predice caídas, pesa cubos mirándolos, sabe dónde tiene el nudillo y se ha quitado sola un temblor.
'''), md('''
## 9. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P1.1 a P1.4. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `mundo_con(muelle, freno, masa)` | El texto del mundo, con esos tres números cambiados |
| `soltar_muelle(...)` | Simula 3 segundos sin hacer fotos, y devuelve el diario |
| `probar_freno(freno, muelle, masa)` | Mira en el diario cuánto se pasa y cuándo entra en su sitio para no salir |
| `fuerza_medida(...)` | Lee `qfrc_passive`, donde MuJoCo apunta la fuerza de muelles y frenos |
| `carrera_de_frenos()` | Tres carriles. La línea azul es un `tendon`, un cable que aquí solo sirve de dibujo. La raya verde lleva `contype="0" conaffinity="0"`, que quiere decir «no choques con nada»: si no, los cubos se pararían contra ella |
| `poner_freno(freno)` | Cambia `modelo.dof_damping` en el sitio del nudillo del índice |
| `cargar_yema(gramos)` | Suma esos gramos a la última pieza del dedo. No cambia su dibujo |
| `angulo_de_la_yema()` | De la foto al ángulo, con `arctan2` y el nudillo de P1.4 |
| `mirar_el_golpe(freno, mirar)` | Da la orden y mira 41 veces. Por defecto mira con el ojo; se le puede dar otra función |
| `tiempo_en_llegar(vistos)` | El último momento en que estaba a más de 1,5 grados de donde acaba |
'''), md('''
## 10. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El cubo se aleja cada vez más | La fuerza del muelle tiene el signo contrario: es `meta - posicion`, y no al revés |
| Rebota cada vez **más** | El freno está sumando en lugar de restar |
| `elegir_freno` devuelve `None` | Ningún candidato cumple. O la condición está mal escrita, o ninguno frena lo bastante |
| `elegir_freno` devuelve el último de la lista | No está comparando con el mejor hasta ahora |
| `elegir_freno` devuelve uno que rebota | Falta la primera condición, la de pasarse menos de 1 |
| El dedo sigue raro después de probar | Ejecuta `poner_freno(FRENO_DE_FABRICA)` y `cargar_yema(0)` |

## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Rigidez (`stiffness`) | La fuerza de un muelle por cada metro que lo apartas |
| Freno o amortiguamiento (`damping`) | La fuerza en contra, por cada metro por segundo que llevas |
| Meta | Donde el muelle quiere estar. En un motor, la orden |
| Oscilar | Ir y venir alrededor de un sitio |
| Freno justo o crítico | El menor que evita el rebote |
| Recompensa | Una manera de poner nota a lo que se ha hecho |

**Sigue en C1.5**, el cuaderno de ciencia: la fórmula del freno justo, por qué a veces un simulador **explota**, y por qué no se puede frenar con los ojos.
''')]
