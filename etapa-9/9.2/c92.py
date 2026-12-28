"""El cuaderno C9.2: brazo de palanca, par, trabajo y energía, con una palanca con muelle en el simulador. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- Una palanca sola: una barra de 20 cm que gira por abajo, con un muelle que la devuelve. Sin mano ni brazo ---
PALANCA = """<mujoco><option timestep="0.002" gravity="0 0 0"/><worldbody><light pos="0 -1 1"/><camera name="lado" pos="0.05 -0.55 0.12" xyaxes="1 0 0 0 0 1"/>
<geom type="plane" size="1 1 .1" rgba=".85 .88 .92 1"/>
<body name="barra"><joint name="barra" axis="0 1 0" stiffness="1.2" springref="-20" damping="0.02" range="0 40" limited="true"/>
<geom type="capsule" fromto="0 0 0.01 0 0 0.2" size=".008" mass=".1" rgba=".3 .45 .75 1"/></body></worldbody></mujoco>"""
palanca = mujoco.MjModel.from_xml_string(PALANCA)

def fuerza_para(grados, altura):
    """Empuja la barra con un dedo a esa altura (mm), siempre de través, y busca la fuerza justa que la aguanta a esos grados."""
    estado = mujoco.MjData(palanca)
    fuerza = 0.0
    for paso in range(4000):
        falta = np.radians(grados) - estado.qpos[0]
        fuerza += 0.05 * falta * 200 / altura                # empuja un poco más si le falta, y un poco menos si se pasa
        estado.qfrc_applied[0] = (fuerza + 8 * falta) * altura / 1000
        mujoco.mj_step(palanca, estado)
    return fuerza

def foto_de(grados):
    estado = mujoco.MjData(palanca)
    estado.qpos[0] = np.radians(grados)
    mujoco.mj_forward(palanca, estado)
    with mujoco.Renderer(palanca, 200, 260) as fotos:
        fotos.update_scene(estado, "lado")
        return fotos.render().copy()

print("Taller listo.")
'''

C = [md(r'''
# C9.2 · La palanca no regala nada

**Etapa 9, usa mecanismos. Cuaderno de ciencia.** Acompaña a P9.2.

## Qué vas a entender hoy

La manilla de una puerta es larga por algo. Y el pomo está lejos de la bisagra por algo. Hoy, por qué:

1. Un número que manda en todo lo que gira: el **par**.
2. Por qué con una barra larga hace falta menos fuerza.
3. Y dónde está la trampa, porque la hay: lo que ganas en fuerza lo pagas en **camino**.
4. A dónde va lo que has pagado. Se llama **energía**, y no se pierde: se guarda o se cambia de sitio.

Hay cinco «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Cuánto mide un arco de circunferencia?", "El radio por el ángulo, en radianes (P9.2)."),
    ("En un muelle, ¿qué pasa con la fuerza si lo estiras el doble?", "Que es el doble (C4.5)."),
    ("Cuando la puerta se abría, ¿qué le pasaba a la flecha buena?", "Cambiaba a cada paso: siempre iba por el arco (P9.2)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + EXTRA, True), md('''
## 2. Un número que no cambia

Una barra que gira por abajo, con un muelle que tira de ella. Igual que la manilla de P9.2, pero sin mano. La empujamos con **un dedo**, a distintas alturas, hasta aguantarla a 30 grados.
'''), code('''mediapy.show_images([foto_de(0), foto_de(30)], titles=["suelta", "aguantada a 30 grados"], width=260)
ALTURAS = [40, 60, 80, 120, 200]
FUERZAS = [fuerza_para(30, altura) for altura in ALTURAS]
print("el dedo empuja a     fuerza que hace falta")
for altura, fuerza in zip(ALTURAS, FUERZAS):
    print(f"{altura:>10} mm {con_coma(fuerza):>18} N")'''), md('''
Cerca del eje, mucha. Lejos, poca. ¿Hay algo que **no** cambie?
'''), *turno('''
Multiplica la fuerza por la distancia al eje, pasada a metros: `fuerza * distancia / 1000`.
''', '''def par(fuerza, distancia):
    return ...

comprueba(limpio(respuesta_de(par, 10.0, 200.0)) if hecho(par, 10.0, 200.0) else Ellipsis, 2.0)
listo_1 = hecho(par, 10.0, 200.0)
if listo_1:
    for altura, fuerza in zip(ALTURAS, FUERZAS):
        print(f"{altura:>4} mm × {con_coma(fuerza):>5} N = {con_coma(par(fuerza, altura), 2)} newtons por metro")''', [
    '''    return fuerza * distancia / 1000'''],
    "`fuerza * distancia / 1000`.",
    "Ahí está: siempre sale el mismo. Se llama **par**, y es lo que de verdad pide la manilla. A ella le da igual si se lo das con mucha fuerza cerca o con poca fuerza lejos.",
    titulo="Fuerza por distancia"), *turno('''
Dale la vuelta. Si una tuerca pide un par, ¿qué fuerza tienes que hacer con una llave de esa distancia? `1000 * par_que_pide / distancia`.
''', '''def fuerza_que_hace_falta(par_que_pide, distancia):
    return ...

comprueba(limpio(respuesta_de(fuerza_que_hace_falta, 2.0, 200.0)) if hecho(fuerza_que_hace_falta, 2.0, 200.0) else Ellipsis, 10.0)
listo_2 = listo_1 and hecho(fuerza_que_hace_falta, 2.0, 200.0)
if listo_2:
    print(f"{'qué':<30} {'pide (N·m)':>10} {'con qué distancia':>18} {'fuerza':>9}")
    for nombre, pide, distancia in [("abrir un tarro, con la mano", 4, 35), ("la manilla de una puerta", 1.5, 110), ("la rueda de un coche, a mano", 110, 40), ("la rueda, con llave corta", 110, 250), ("la rueda, con llave larga", 110, 500)]:
        print(f"{nombre:<30} {con_coma(pide):>10} {distancia:>15} mm {round(fuerza_que_hace_falta(pide, distancia)):>7} N")''', [
    '''    return 1000 * par_que_pide / distancia'''],
    "`1000 * par_que_pide / distancia`.",
    "Las tuercas de una rueda, con los dedos, pedirían 2.750 newtons: el peso de un caballo pequeño. Con la llave larga, 220, y eso lo haces apoyándote. La tuerca es la misma. Solo has cambiado la distancia.",
    titulo="La llave larga"), md('''
## 3. ¿Dónde está la trampa?

Con una barra lo bastante larga, moverías el mundo. Lo dijo Arquímedes hace más de dos mil años. ¿Gratis? Mira cuánto tiene que **andar** el dedo para girarla los mismos 30 grados.
'''), *turno('''
El dedo hace un arco. Lo que anda, en metros, es `radio / 1000 * np.radians(grados)`. Y el **trabajo** es la fuerza por lo que andas: devuelve `fuerza * radio / 1000 * np.radians(grados)`.
''', '''def trabajo(fuerza, radio, grados):
    return ...

comprueba(limpio(respuesta_de(trabajo, 10.0, 200.0, 90.0), 2) if hecho(trabajo, 10.0, 200.0, 90.0) else Ellipsis, 3.14)
listo_3 = listo_2 and hecho(trabajo, 10.0, 200.0, 90.0)
if listo_3:
    print("Con el muelle siempre igual de tenso:")
    print("el dedo a       fuerza     lo que anda     trabajo (julios)")
    for altura, fuerza in zip(ALTURAS, FUERZAS):
        print(f"{altura:>5} mm {con_coma(fuerza):>12} N {round(altura * np.radians(30)):>12} mm {con_coma(trabajo(fuerza, altura, 30), 2):>15}")''', [
    '''    return fuerza * radio / 1000 * np.radians(grados)'''],
    "`fuerza * radio / 1000 * np.radians(grados)`.",
    "Con cinco veces menos fuerza, andas cinco veces más. El trabajo no se mueve. Esa es la trampa: la palanca **cambia** fuerza por camino, pero no regala nada. Lo mismo hacen un destornillador, una rampa, las marchas de una bici y los engranajes que lleva dentro cada dedo de la mano.",
    titulo="Fuerza por camino"), md('''
**Buen sitio para parar.**
'''), md(r'''
## 4. A dónde va

Has hecho un trabajo. ¿Dónde está ahora? En el muelle. Suelta la barra, y te lo devuelve.

La cuenta de antes tenía un truco: suponía que el muelle tira siempre igual, y no es verdad. Cuanto más lo giras, más tira. Para hacerlo bien hay que ir **a trocitos**: en cada grado, el par de ese momento por ese grado, y todo sumado.
'''), *turno('''
`pares` es el par en cada trocito, y `paso` lo que mide cada trocito, en radianes. Súmalo todo: `(pares * paso).sum()`.
''', '''def trabajo_a_trocitos(pares, paso):
    return ...

comprueba(limpio(respuesta_de(trabajo_a_trocitos, np.array([1.0, 2.0, 3.0]), 0.5)) if hecho(trabajo_a_trocitos, np.array([1.0, 2.0]), 0.5) else Ellipsis, 3.0)
listo_4 = listo_3 and hecho(trabajo_a_trocitos, np.array([1.0, 2.0]), 0.5)
if listo_4:
    grados = np.arange(0.5, 30, 1.0)                         # el centro de cada trocito de un grado
    pares = np.array([par(fuerza_para(g, 100), 100) for g in grados[::3]])
    pares = np.interp(grados, grados[::3], pares)
    puesto = trabajo_a_trocitos(pares, np.radians(1))
    guardado = 0.5 * 1.2 * (np.radians(50)**2 - np.radians(20)**2)                        # lo que dice la fórmula del muelle
    print(f"Lo que has puesto tú, a trocitos: {con_coma(puesto, 3)} julios")
    print(f"Lo que tiene guardado el muelle:  {con_coma(guardado, 3)} julios")
    plt.figure(figsize=(6, 3))
    plt.bar(grados, pares, width=0.9, color=AZUL, alpha=0.6)
    plt.xlabel("lo que ha girado (grados)")
    plt.ylabel("par (N·m)")
    plt.title("El trabajo es lo que ocupan las barras", fontsize=10)
    plt.show()''', [
    '''    return (pares * paso).sum()'''],
    "`(pares * paso).sum()`.",
    r"""Lo que has puesto es lo que hay guardado. Nada se ha perdido. A eso se le llama **energía**: lo que te permite hacer trabajo más tarde.

La fórmula del muelle es $\frac{1}{2} k a^2$, con $k$ lo duro que es y $a$ lo girado que está, en radianes. Aquí se restan dos porque el muelle ya venía girado 20 grados de fábrica: por eso la manilla no baila cuando está suelta.""",
    titulo="Un trocito detrás de otro"), md('''
En una puerta de verdad no todo se guarda. Una parte se la come el **rozamiento**, y acaba en forma de calor. Frótate las manos: ahí la tienes.

## 5. Tirar hacia donde toca

En P9.2, la flecha tenía que torcerse a la vez que la puerta. Ahora puedes decir cuánto cuesta no hacerlo. Solo cuenta la parte de la fuerza que va **por el arco**.
'''), *turno('''
Si tiras torcido, el par es el de siempre por el coseno del ángulo que te has desviado: `fuerza * distancia / 1000 * np.cos(np.radians(desvio))`.
''', '''def par_torcido(fuerza, distancia, desvio):
    return ...

comprueba(limpio(respuesta_de(par_torcido, 10.0, 300.0, 60.0)) if hecho(par_torcido, 10.0, 300.0, 60.0) else Ellipsis, 1.5)
listo = listo_4 and hecho(par_torcido, 10.0, 300.0, 60.0)
if listo:
    print("Una puerta de 30 cm. Tiras siempre recto hacia ti, con 10 newtons:")
    print("la puerta va por     abre con     se pierde en apretar la bisagra")
    for grados in [0, 20, 45, 70, 90]:
        print(f"{grados:>8} grados {con_coma(par_torcido(10, 300, grados), 2):>13} N·m {con_coma(10 * np.sin(np.radians(grados))):>17} N")''', [
    '''    return fuerza * distancia / 1000 * np.cos(np.radians(desvio))'''],
    "`fuerza * distancia / 1000 * np.cos(np.radians(desvio))`.",
    "A 90 grados, tirar hacia ti no abre **nada**: toda la fuerza va a arrancar la bisagra. Por eso la mano, con la flecha fija, acababa haciendo mucha más fuerza de la cuenta. Y por eso tú, sin pensarlo, das un paso al lado cuando abres una puerta.",
    titulo="Lo que se va a la bisagra"), md('''
## 6. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Hablar de fuerza cuando algo gira | Con otra llave, el número ya no vale | Lo que pide una tuerca es un **par** |
| Medir la distancia en milímetros y el par en N·m | Mil veces de más | Divide entre 1.000 |
| «La palanca da fuerza» | Parece magia | La cambia por camino |
| Usar grados en `radio * angulo` | El arco sale 57 veces más largo | Radianes |

## 7. Qué está simplificado

- **El dedo empuja siempre de través.** Una mano de verdad agarra la barra, y también gira con la muñeca. Entonces la fuerza es menor de lo que dice la cuenta, porque parte del par lo pone la muñeca. Lo medimos al preparar P9.2: con la mano entera alrededor de la barra, agarrarla a 8 o a 13 centímetros del eje cuesta casi lo mismo, unos 5 newtons.
- **La barra no pesa.** Hemos quitado la gravedad para no mezclar dos cosas.
- **Los motores de la mano también son palancas.** Cada uno da un par, y la fuerza de la yema es ese par entre lo larga que es la falange (C4.5).

## 8. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Par (en inglés, *torque*) | Fuerza por distancia al eje. En newtons por metro (N·m) |
| Brazo de palanca | Esa distancia |
| Trabajo | Fuerza por camino. En julios |
| Energía | Trabajo guardado, que puedes gastar después |

**Sigue en P9.3**: la tapa de un tarro. Girar y subir, las dos cosas a la vez.
''')]
