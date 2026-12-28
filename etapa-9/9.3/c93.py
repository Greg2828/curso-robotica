"""El cuaderno C9.3: la hélice como rampa enrollada, la fuerza de una rosca, por qué no se afloja sola y cuántos agarres hacen falta. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- Una rosca sola: un peso que gira y sube, las dos cosas atadas. Sin mano ni brazo ---
def rosca_con_peso(paso, kilos):
    return mujoco.MjModel.from_xml_string(f"""<mujoco><option timestep="0.001"/><worldbody><body><joint name="gira" type="hinge" axis="0 0 1" armature="0.0005" damping="0.002"/>
<joint name="sube" type="slide" axis="0 0 1" armature="0.01"/><geom type="cylinder" size="0.03 0.02" mass="{kilos}"/></body></worldbody>
<equality><joint joint1="sube" joint2="gira" polycoef="0 {paso / 2000 / np.pi} 0 0 0" solref="0.002 1" solimp="0.999 0.9999 0.001"/></equality></mujoco>""")

def subir_peso(paso, kilos):
    """Gira la rosca despacio, buscando el par justo. Devuelve ese par (N·m), y los milímetros que sube en cada vuelta."""
    mundo = rosca_con_peso(paso, kilos)
    estado, par, alturas, giros = mujoco.MjData(mundo), 0.0, [], []
    for n in range(6000):
        falta = 0.5 - estado.qvel[0]                         # queremos que gire a medio radián por segundo
        par += 0.0004 * falta
        estado.qfrc_applied[0] = par + 0.05 * falta
        mujoco.mj_step(mundo, estado)
        alturas.append(1000 * estado.qpos[1])
        giros.append(estado.qpos[0] / (2 * np.pi))
    return par - 0.001, (alturas[-1] - alturas[3000]) / (giros[-1] - giros[3000])          # 0,001 es lo que se come el freno del eje

# --- Una caja en una rampa ---
def rampa(inclinacion, roce):
    a = np.radians(inclinacion)
    return mujoco.MjModel.from_xml_string(f"""<mujoco><option timestep="0.002" cone="elliptic" impratio="10" noslip_iterations="5"/><visual><headlight ambient="0.55 0.55 0.55"/></visual><asset><texture type="skybox" builtin="flat" rgb1="1 1 1" width="8" height="8"/></asset>
<worldbody><light pos="0 -1 1.5"/><camera name="lado" pos="0.05 -0.75 0.1" xyaxes="1 0 0 0 0.1 1"/><geom type="box" size="0.4 0.15 0.005" euler="0 {inclinacion} 0" pos="{-0.005 * np.sin(a)} 0 {-0.005 * np.cos(a)}" friction="{roce}" rgba=".75 .8 .87 1"/>
<body euler="0 {inclinacion} 0" pos="{0.02 * np.sin(a)} 0 {0.02 * np.cos(a)}"><freejoint/><geom type="box" size="0.04 0.04 0.02" mass="0.5" friction="{roce}" rgba=".83 .2 .2 1"/></body></worldbody></mujoco>""")

def cuanto_resbala(inclinacion, roce, segundos=0.5):
    """Los milímetros que baja la caja en medio segundo."""
    mundo = rampa(inclinacion, roce)
    estado = mujoco.MjData(mundo)
    sale = estado.qpos[:3].copy()
    for n in range(round(segundos / 0.002)):
        mujoco.mj_step(mundo, estado)
    return 1000 * np.linalg.norm(estado.qpos[:3] - sale)

def foto_rampa(inclinacion, roce, segundos=0.0):
    mundo = rampa(inclinacion, roce)
    estado = mujoco.MjData(mundo)
    for n in range(round(segundos / 0.002)):
        mujoco.mj_step(mundo, estado)
    mujoco.mj_forward(mundo, estado)
    with mujoco.Renderer(mundo, 200, 300) as fotos:
        fotos.update_scene(estado, "lado")
        return fotos.render().copy()

print("Taller listo.")
'''

C = [md(r'''
# C9.3 · La rampa enrollada

**Etapa 9, usa mecanismos. Cuaderno de ciencia.** Acompaña a P9.3.

## Qué vas a entender hoy

Los tornillos, los tapones, los gatos de los coches y las tapas de los tarros llevan dentro la misma idea, y es una idea muy sencilla: **una rampa, enrollada alrededor de un palo**. Con eso vas a entender:

1. Cuánto sube una tapa según lo que gira, y por qué así se miden centésimas de milímetro.
2. Cómo de empinada es la rampa.
3. Por qué con dos dedos puedes levantar un coche.
4. Por qué un tornillo no se afloja solo.
5. Y cuántas veces hay que volver a agarrar.

Hay cinco «✏ Tu turno». Calcula hora y media; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es el trabajo?", "La fuerza por el camino. Si algo gira, el par por el ángulo, en radianes (C9.2)."),
    ("¿Cuánto mide el borde de un círculo?", "Pi por el diámetro (C1.4)."),
    ("La mano giró 150 grados y la tapa, 80. ¿Qué pasó?", "Que los dedos resbalaron, y solo lo supo el ojo (P9.3)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + EXTRA, True), md('''
## 2. Girar es subir

Coge un folio, córtalo en diagonal y te queda una rampa de papel. Enróllala en un lápiz: el borde hace la rosca de un tornillo. Aquí está el mismo camino, enrollado y estirado.
'''), code('''PASO, DIAMETRO = 6.0, 36.0                                   # el tarro de P9.3, en milímetros
vueltas = np.linspace(0, 2, 300)
fig = plt.figure(figsize=(10, 3.6))
enrollada = fig.add_subplot(1, 2, 1, projection="3d")
enrollada.plot(DIAMETRO / 2 * np.cos(2 * np.pi * vueltas), DIAMETRO / 2 * np.sin(2 * np.pi * vueltas), PASO * vueltas, color=ROJO, linewidth=3)
enrollada.set_title("enrollada: una hélice de dos vueltas", fontsize=10)
enrollada.set_zlabel("alto (mm)")
estirada = fig.add_subplot(1, 2, 2)
estirada.plot(np.pi * DIAMETRO * vueltas, PASO * vueltas, color=ROJO, linewidth=3)
estirada.fill_between(np.pi * DIAMETRO * vueltas, 0, PASO * vueltas, color=ROJO, alpha=0.15)
estirada.set_title("estirada: una rampa", fontsize=10)
estirada.set_xlabel("lo que se anda por el borde (mm)")
estirada.set_ylabel("alto (mm)")
estirada.set_ylim(0, 40)
plt.tight_layout()
plt.show()'''), md('''
Lo que sube en una vuelta entera se llama **paso**. En esta, 6 milímetros. Media vuelta, la mitad. Sale una recta, sin sorpresas.
'''), *turno('''
Lo que sube la tapa es el paso por las vueltas que ha dado. Las vueltas son los grados entre 360: `paso * grados / 360`.
''', '''def altura(paso, grados):
    return ...

comprueba(limpio(respuesta_de(altura, 6.0, 180.0)) if hecho(altura, 6.0, 180.0) else Ellipsis, 3.0)
listo_1 = hecho(altura, 6.0, 180.0)
if listo_1:
    print("En el simulador, una rosca que levanta un peso:")
    for paso in [2, 4, 8]:
        print(f"  paso {paso} mm: en una vuelta sube {con_coma(subir_peso(paso, 2)[1], 2)} mm. La fórmula dice {con_coma(altura(paso, 360), 2)}")
    print(f"Y al revés: si el ojo se equivoca en 1 grado, en la altura se equivoca en {con_coma(altura(PASO, 1), 3)} mm")''', [
    '''    return paso * grados / 360'''],
    "`paso * grados / 360`.",
    """La última línea tiene miga. En P9.3 el ojo leía el giro con un grado de error. Pues eso, en altura, son **menos de dos centésimas de milímetro**. Mirando la tapa de lado, su cámara no vería tan poco ni de lejos.

La rosca convierte un movimiento pequeñito, que no se ve, en un giro grande, que sí se ve. Un **micrómetro**, el aparato con el que los talleres miden centésimas, es exactamente eso: un tornillo de medio milímetro de paso con rayitas alrededor.""",
    titulo="Paso por vueltas"), md('''
## 3. Cómo de empinada

Si estiras una vuelta, tienes un triángulo. De alto, el paso. De largo, el borde entero: pi por el diámetro.
'''), *turno('''
El ángulo de un triángulo, sabiendo el alto y el largo, sale con el arco tangente (P1.4): `np.degrees(np.arctan2(paso, np.pi * diametro))`.
''', '''def inclinacion(paso, diametro):
    return ...

comprueba(limpio(respuesta_de(inclinacion, np.pi * 10, 10.0)) if hecho(inclinacion, 6.0, 36.0) else Ellipsis, 45.0)
listo_2 = listo_1 and hecho(inclinacion, 6.0, 36.0)
COSAS = {"tornillo de 6 mm, el normal": (1.0, 6), "tornillo de 10 mm, el normal": (1.5, 10), "tapón de botella de agua": (3.0, 27), "el tarro de P9.3": (6.0, 36), "tapón que abre de un cuarto de vuelta": (40.0, 40)}
if listo_2:
    print(f"{'qué':<40} {'paso':>7} {'diámetro':>10} {'inclinación':>13}")
    for nombre, (paso, diametro) in COSAS.items():
        print(f"{nombre:<40} {con_coma(paso):>4} mm {diametro:>7} mm {con_coma(inclinacion(paso, diametro)):>6} grados")''', [
    '''    return np.degrees(np.arctan2(paso, np.pi * diametro))'''],
    "`np.degrees(np.arctan2(paso, np.pi * diametro))`.",
    "Son rampas muy suaves. Por un garaje subes con una cuesta de unos 9 grados; por un tornillo, con una de 3. El último es distinto: abre en nada, y verás en el apartado 5 lo que se paga por eso.",
    titulo="El triángulo estirado"), md(r'''
## 4. Dos dedos y un coche

En C9.2 viste que una palanca cambia fuerza por camino. Una rosca hace lo mismo, y a lo bestia: tus dedos andan toda la vuelta, y la tapa solo sube el paso.

El trabajo que metes en una vuelta es el par por el ángulo, $2\pi$. El que sale es la fuerza por el paso. Si no se pierde nada, son iguales:

$$2\pi \cdot \text{par} = \text{fuerza} \cdot \text{paso}$$
'''), *turno('''
Despeja la fuerza. El paso, en metros: `2 * np.pi * par / (paso / 1000)`.
''', '''def fuerza_de_la_rosca(par, paso):
    return ...

comprueba(limpio(respuesta_de(fuerza_de_la_rosca, 1.0, 2 * np.pi)) if hecho(fuerza_de_la_rosca, 1.0, 5.0) else Ellipsis, 1000.0)
listo_3 = listo_2 and hecho(fuerza_de_la_rosca, 1.0, 5.0)
if listo_3:
    print("El simulador busca el par justo para levantar 2 kilos (19,6 newtons):")
    for paso in [2, 4, 8, 16]:
        par, _ = subir_peso(paso, 2)
        print(f"  paso {paso:>2} mm: {con_coma(1000 * par, 1):>5} milésimas de N·m. Con ese par, la fórmula dice {con_coma(fuerza_de_la_rosca(par, paso), 1)} N")
    print(f"Con el par de una mano cerrando un tarro (4 N·m) y un paso de 6 mm: {round(fuerza_de_la_rosca(4, 6))} N, si no hubiera rozamiento")''', [
    '''    return 2 * np.pi * par / (paso / 1000)'''],
    "`2 * np.pi * par / (paso / 1000)`.",
    """El simulador y la fórmula dicen lo mismo. Cuanto más pequeño es el paso, menos par hace falta.

Los 4.189 newtons del final son el peso de unos 430 kilos. De ahí sale el gato con el que se levanta un coche: un tornillo largo y una manivela. Por supuesto, hay trampa: para subirlo 10 centímetros con un paso de 4 milímetros hay que dar 25 vueltas.

Y ojo, eso es **sin rozamiento**. En un tornillo de verdad, la mayor parte del trabajo se va en rozar: de cada 10 partes que metes, suele aprovechar entre 1 y 3.""",
    titulo="Lo que entra es lo que sale"), md('''
**Buen sitio para parar.**

## 5. Por qué no se afloja sola

Si una rosca es una rampa, ¿por qué el peso no se desliza hacia abajo y la desenrosca? Pues por lo mismo por lo que una caja se queda quieta en una cuesta suave. Aquí hay una caja en dos cuestas, con el mismo roce, medio segundo después de soltarla.
'''), code('''mediapy.show_images([foto_rampa(8, 0.2, 0.5), foto_rampa(20, 0.2, 0.5)], titles=["cuesta de 8 grados", "cuesta de 20 grados"], width=300)'''), md(r'''
En la cuesta, el peso se reparte: una parte aprieta la caja contra el suelo y otra tira de ella hacia abajo. La que tira, comparada con la que aprieta, es la **tangente** del ángulo. Y el rozamiento aguanta hasta un tope: el roce por lo que aprieta (C4.4). Así que no resbala mientras la tangente sea menor que el roce. **El peso no pinta nada**: sale en las dos partes, y se va.
'''), *turno('''
Se queda quieta si `np.tan(np.radians(inclinacion)) < roce`.
''', '''def se_queda_quieta(inclinacion, roce):
    return ...

comprueba([bool(respuesta_de(se_queda_quieta, 8.0, 0.2)), bool(respuesta_de(se_queda_quieta, 20.0, 0.2))] if respuesta_de(se_queda_quieta, 8.0, 0.2) is not ... else Ellipsis, [True, False])
listo_4 = listo_3 and respuesta_de(se_queda_quieta, 8.0, 0.2) is not ...
if listo_4:
    aciertos, casos = 0, 0
    print("roce       hasta qué cuesta aguanta     en el simulador, lo que resbala en medio segundo")
    for roce in [0.1, 0.2, 0.4]:
        cuestas = [2, 5, 8, 11, 12, 15, 20, 21, 23, 25]
        resbalan = [cuanto_resbala(cuesta, roce) for cuesta in cuestas]
        aciertos += sum(bool(se_queda_quieta(cuesta, roce)) == (resbala < 1) for cuesta, resbala in zip(cuestas, resbalan))
        casos += len(cuestas)
        print(f"{con_coma(roce)} {con_coma(np.degrees(np.arctan(roce))):>22} grados     ", "  ".join(f"{cuesta}°: {round(resbala)}" for cuesta, resbala in zip(cuestas, resbalan)))
    print(f"La fórmula acierta {aciertos} de {casos}")
    print()
    for nombre, (paso, diametro) in COSAS.items():
        cuesta = np.degrees(np.arctan2(paso, np.pi * diametro))
        print(f"{nombre:<40} {con_coma(cuesta):>5} grados, con un roce de 0,15: {'no se afloja sola' if se_queda_quieta(cuesta, 0.15) else 'SE AFLOJA si algo la empuja'}")''', [
    '''    return np.tan(np.radians(inclinacion)) < roce'''],
    "`np.tan(np.radians(inclinacion)) < roce`.",
    """Ahí está el motivo de que los tornillos tengan una rampa tan suave: para que se queden donde los dejas. A eso se le llama rosca **autoblocante**.

Y ahí está lo que paga el tapón de un cuarto de vuelta. Se abre en nada, pero si algo empuja desde dentro, se abre solo. Por eso esos tapones llevan una pestaña o un tope que hay que vencer.""",
    titulo="La cuesta y el roce"), md('''
## 6. Cuántas veces hay que volver a agarrar

En P9.3 la mano podía girar 150 grados en cada agarre. Pero los dedos resbalan, y parte se pierde.
'''), *turno('''
Lo que gana la tapa en un agarre es `arco * (1 - pierde)`. Los grados que hacen falta son `360 * vueltas`. Divide lo segundo entre lo primero, y **redondea hacia arriba** con `np.ceil(…)`: medio agarre no existe.
''', '''def agarres_que_hacen_falta(vueltas, arco, pierde):
    return ...

comprueba(limpio(respuesta_de(agarres_que_hacen_falta, 1.0, 120.0, 0.0)) if hecho(agarres_que_hacen_falta, 1.0, 120.0, 0.0) else Ellipsis, 3.0)
listo = listo_4 and hecho(agarres_que_hacen_falta, 1.0, 120.0, 0.0)
if listo:
    print("Agarres para una tapa de 1,3 vueltas:")
    print("se pierde      girando 60     girando 100     girando 150     sin soltar nunca (muñeca que da vueltas)")
    for pierde in [0.0, 0.1, 0.45, 0.9]:
        print(f"{round(100 * pierde):>6} % ", "".join(f"{int(agarres_que_hacen_falta(1.3, arco, pierde)):>15}" for arco in [60, 100, 150]), f"{1:>15}")''', [
    '''    return np.ceil(360 * vueltas / (arco * (1 - pierde)))'''],
    "`np.ceil(360 * vueltas / (arco * (1 - pierde)))`.",
    """Las dos cosas pesan: girar mucho en cada agarre, y no resbalar. Con la tapa que se le resistía a la mano (0,8 N·m, se perdía casi la mitad), harían falta seis agarres en vez de cuatro.

La última columna es la solución de las fábricas. Las máquinas que cierran botellas no tienen muñeca: tienen un cabezal que da vueltas sin fin, y no sueltan nunca. Van deprisísima. Pero solo saben hacer eso.""",
    titulo="Medio agarre no existe"), md('''
## 7. Tres mecanismos que eran uno

Ponlos en fila. Un cajón (9.1) solo **avanza**. Una puerta (9.2) solo **gira**. Una tapa (9.3) gira y avanza, pero **atadas**: si sabes una cosa, sabes la otra. Los tres dejan hacer **una sola cosa**.

| Mecanismo | Gira | Avanza | Como si fuera una rosca de paso… |
|---|---|---|---|
| Puerta | Sí | No | Cero: da vueltas y no sube nunca |
| Tapa, tornillo | Sí | Sí, atado | 1 a 8 milímetros |
| Cajón | No | Sí | Infinito: sube sin llegar a girar |

O sea, que una bisagra y un cajón son los dos extremos de la misma familia, y todas las roscas están en medio. En 9.4 una sola red aprenderá los tres, y ahora ya sabes por qué tiene sentido intentarlo.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Confundir paso con diámetro | Las alturas salen enormes | El paso es lo que **sube** en una vuelta |
| Olvidar pasar el paso a metros | La fuerza sale mil veces más pequeña | Divide entre 1.000 |
| «Si pesa más, resbala antes» | Se ponen roscas más finas de la cuenta | En la cuesta, el peso no pinta nada: manda el ángulo y el roce |
| Contar lo que gira la mano, y no la tapa | Las vueltas salen de más | Mira la tapa |

## 9. Qué está simplificado

- **Las roscas de este cuaderno no rozan.** En las de verdad, casi todo el par se va en rozar, en el hilo y bajo la cabeza del tornillo. En 11.4 lo mediremos con una tuerca.
- **Roscas de una sola entrada.** El tapón de un cuarto de vuelta lleva en realidad varias rampas a la vez, una al lado de otra, como las escaleras dobles de algunos castillos.
- **El roce de 0,15** es un valor corriente para metal con metal un poco engrasado. Cambia mucho con la grasa, el óxido o la mermelada seca, que es por lo que se atascan los tarros.

## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Hélice | Una rampa enrollada en un cilindro |
| Paso | Lo que sube en una vuelta |
| Autoblocante | Que no se afloja sola, porque la rampa es más suave que el roce |
| Micrómetro | Un tornillo muy fino que sirve para medir |

**Sigue en P9.4**: una sola red para cajones, puertas y tapas.
''')]
