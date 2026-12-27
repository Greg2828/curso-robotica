"""El cuaderno C7.3: energía, impacto y amortiguación. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def soltar(altura, blando=0.01, segundos=0.6):
    """Un cilindro de 150 gramos cae de pie desde esa altura (metros). `blando` dice cuánto tarda la mesa en frenarlo. Devuelve tiempo, altura (mm) y fuerza de la mesa (N)."""
    mundo = mujoco.MjModel.from_xml_string(f"""<mujoco><option timestep="0.0005"/><worldbody>
      <geom name="mesa" type="plane" size="1 1 .1"/>
      <body pos="0 0 {0.07 + altura}"><freejoint/><geom type="cylinder" size=".025 .07" mass="0.15" solref="{blando} 1" priority="1"/></body>
      </worldbody></mujoco>""")
    d, t, alto, fuerza, una = mujoco.MjData(mundo), [], [], [], np.zeros(6)
    for paso in range(round(segundos / 0.0005)):
        mujoco.mj_step(mundo, d)
        total = 0
        for n in range(d.ncon):
            mujoco.mj_contactForce(mundo, d, n, una)
            total += una[0]
        t.append(d.time)
        alto.append(1000 * (d.qpos[2] - 0.07))
        fuerza.append(total)
    return np.array(t), np.array(alto), np.array(fuerza)

print("Taller listo.")
'''

C = [md(r'''
# C7.3 · El golpe

**Etapa 7, coge y deja. Cuaderno de ciencia.** Acompaña a P7.3.

## Qué vas a entender hoy

Dejar un vaso es más difícil que cogerlo. Si lo sueltas un poco antes de tiempo, cae. Si bajas un poco de más, lo aplastas contra la mesa. ¿Cuánto es «un poco»? Para contestar hace falta una idea nueva: la **energía**.

1. A qué velocidad llega algo que sueltas.
2. Qué es la energía, y adónde se va en un golpe.
3. Por qué lo blando golpea menos.
4. Cuánta energía hace falta para tumbar un vaso.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Cuánto cambia la velocidad algo que cae, en un segundo?", "9,81 metros por segundo (C1.2)."),
    ("¿Qué es la masa?", "Lo que le cuesta a algo cambiar de velocidad (C1.3)."),
    ("¿Qué hace el freno de un muelle?", "Una fuerza en contra, más grande cuanto más deprisa va (P1.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. Una cuenta que no pregunta por el tiempo

Levanta un cilindro 10 centímetros. Te ha costado un esfuerzo. Ese esfuerzo no se ha perdido: está **guardado** en la altura. Si lo sueltas, se va convirtiendo en velocidad.

A eso que se guarda y se convierte se le llama **energía**, y se mide en julios (J). Guardada en la altura vale *masa × 9,81 × altura*. Hecha movimiento, vale *½ × masa × velocidad²*. Y al caer, lo que se pierde de una se gana de la otra:

$$m \cdot 9{,}81 \cdot h = \tfrac{1}{2}\, m\, v^2$$

La masa está en los dos lados, así que se va. Queda la velocidad con la que llega:

$$v = \sqrt{2 \cdot 9{,}81 \cdot h}$$
'''), *turno('''
Escríbelo, con la altura en metros: `np.sqrt(2 * 9.81 * altura)`.
''', '''def velocidad_al_llegar(altura):
    return ...

comprueba(limpio(respuesta_de(velocidad_al_llegar, 0.05), 3), 0.99)
listo_1 = hecho(velocidad_al_llegar, 0.05)
if listo_1:
    for mm in [1, 5, 10, 50]:
        t, alto, _ = soltar(mm / 1000)
        antes = np.argmax(alto <= 0.0)                        # el primer momento en que toca
        print(f"Desde {mm:>2} mm: la cuenta dice {round(1000 * velocidad_al_llegar(mm / 1000))} mm por segundo; en la simulación, {round(-np.gradient(alto, t)[max(antes - 2, 0)])}")''', [
    '''    return np.sqrt(2 * 9.81 * altura)'''],
    "`np.sqrt(2 * 9.81 * altura)`.",
    "La cuenta y el simulador dicen casi lo mismo, y la cuenta no ha simulado nada. Fíjate en dos cosas. Desde **un milímetro** ya llega a 140 mm por segundo, más deprisa de lo que baja la mano. Y de 10 a 50 mm hay cinco veces más altura, pero solo algo más del doble de velocidad: es la raíz.",
    titulo="Lo deprisa que llega"), md('''
## 3. Cuánta energía lleva

La velocidad sola no dice lo fuerte que es el golpe. Una pluma a un metro por segundo no hace nada. Un camión, sí. La energía junta las dos cosas.
'''), *turno('''
Escribe la energía de movimiento, con kilos y metros por segundo: `0.5 * masa * velocidad**2`.
''', '''def energia(masa, velocidad):
    return ...

comprueba(limpio(respuesta_de(energia, 2.0, 3.0)), 9.0)
listo_2 = listo_1 and hecho(energia, 2.0, 3.0)
if listo_2:
    print("En milésimas de julio:")
    for nombre, masa, velocidad in [("el cilindro solo, cayendo 5 mm", 0.150, velocidad_al_llegar(0.005)), ("la mano y el cilindro, bajando a 60 mm/s", 0.900, 0.060),
                                    ("la mano y el cilindro, bajando a 120 mm/s", 0.900, 0.120), ("la mano y el cilindro, bajando a 300 mm/s", 0.900, 0.300)]:
        print(f"   {nombre:<44} {con_coma(1000 * energia(masa, velocidad))}")''', [
    '''    return 0.5 * masa * velocidad**2'''],
    "`0.5 * masa * velocidad**2`.",
    "Compara las dos primeras. Bajar la mano entera, con el cilindro dentro, a 60 mm por segundo, golpea **menos** que soltar el cilindro solo a 5 mm de la mesa. Merece la pena acompañarlo hasta abajo. Pero mira las otras dos: el doble de deprisa, **cuatro** veces más energía. Acompañarlo solo vale si vas despacio.",
    titulo="Masa y velocidad"), md(r'''
## 4. Adónde se va

Al chocar, esa energía tiene que irse a algún lado. La mesa cede un poquito, y la fuerza de la mesa va frenando el cilindro **a lo largo de ese poquito**. Fuerza por recorrido es energía. Así que:

$$\text{fuerza media} = \frac{\text{energía}}{\text{recorrido de frenada}}$$
'''), *turno('''
Escríbelo, con el recorrido en metros: `julios / recorrido`.
''', '''def fuerza_del_golpe(julios, recorrido):
    return ...

comprueba(limpio(respuesta_de(fuerza_del_golpe, 0.01, 0.001)), 10.0)
listo_3 = listo_2 and hecho(fuerza_del_golpe, 0.01, 0.001)
if listo_3:
    golpe = energia(0.150, velocidad_al_llegar(0.010))
    print("Cae desde 1 cm. Fuerza media, según lo que ceda la mesa:")
    for nombre, mm in [("un cristal", 0.05), ("madera", 0.2), ("goma", 2), ("una esponja", 10)]:
        print(f"   {nombre:<12} cede {con_coma(mm, 2):>5} mm: {con_coma(fuerza_del_golpe(golpe, mm / 1000))} N")
    plt.figure(figsize=(8, 3))
    for blando, nombre, color in [(0.004, "mesa dura", ROJO), (0.01, "mesa normal", AZUL), (0.04, "mesa blanda", VERDE)]:
        t, alto, fuerza = soltar(0.010, blando, 0.2)
        plt.plot(1000 * t, fuerza, color=color, label=f"{nombre}: hasta {round(fuerza.max())} N, y se hunde {con_coma(-alto.min())} mm")
    plt.xlabel("milésimas de segundo desde que lo sueltas")
    plt.ylabel("fuerza de la mesa (N)")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return julios / recorrido'''],
    "`julios / recorrido`.",
    "El mismo cilindro, desde la misma altura, con la misma energía. En la mesa dura, un pico de 35 newtons. En la blanda, de 5. La diferencia es cuánto se hunde. Por eso las cajas llevan corcho blanco, los coches se arrugan por delante, y tú doblas las rodillas al saltar.",
    titulo="Lo blando golpea menos"), md('''
> **Para recordar:** la energía del golpe no la puedes quitar. Lo que puedes elegir es en **cuánto recorrido** la gastas.

**Buen sitio para parar.**
'''), md(r'''
## 5. Que no rebote

Un muelle devuelve lo que le das. Si la mesa fuera solo un muelle, el cilindro subiría hasta donde lo soltaste, y otra vez, y otra. Lo que se **queda** la energía es el freno. La fuerza de una mesa de verdad tiene las dos partes, como el muelle de P1.5:

$$F = -\text{rigidez} \cdot \text{hundido} - \text{freno} \cdot \text{velocidad}$$

Aquí `altura` es negativa cuando se hunde, y por eso el muelle empuja hacia arriba.
'''), *turno('''
Escribe la fuerza de la mesa: `-rigidez * altura - freno * velocidad`. (La mesa no puede tirar hacia abajo: de eso se encarga `max`, que ya está puesto.)
''', '''def fuerza_de_la_mesa(altura, velocidad, rigidez, freno):
    empuje = ...
    return max(0.0, empuje) if altura < 0 else 0.0

comprueba(limpio(respuesta_de(fuerza_de_la_mesa, -0.001, -0.1, 5000.0, 20.0)) if hecho(fuerza_de_la_mesa, -0.001, -0.1, 5000.0, 20.0) else Ellipsis, 7.0)
listo_4 = listo_3 and hecho(fuerza_de_la_mesa, -0.001, -0.1, 5000.0, 20.0)
if listo_4:
    plt.figure(figsize=(8, 3))
    for freno, color in [(0, ROJO), (5, AZUL), (55, VERDE)]:
        altura, velocidad, camino = 0.010, 0.0, []
        for paso in range(6000):                              # cada paso, una décima de milésima de segundo
            velocidad = velocidad + (fuerza_de_la_mesa(altura, velocidad, 5000.0, freno) / 0.150 - 9.81) * 0.0001
            altura = altura + velocidad * 0.0001
            camino.append(1000 * altura)
        choque = np.argmax(np.array(camino) < 0)
        plt.plot(np.arange(6000) / 10, camino, color=color, label=f"freno {freno}: rebota {con_coma(max(0, max(camino[choque + 100:])))} mm")
    plt.xlabel("milésimas de segundo")
    plt.ylabel("altura (mm)")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    empuje = -rigidez * altura - freno * velocidad'''],
    "`-rigidez * altura - freno * velocidad`.",
    "Sin freno, vuelve a subir a 10 mm, y así para siempre. Con un poco, rebota cada vez menos. Y con 55 se queda abajo a la primera. Ese 55 no es casualidad: es el **freno justo** de C1.5, el doble de la raíz de la rigidez por la masa.",
    titulo="Muelle y freno"), md(r'''
## 6. Cuánto cuesta tumbarlo

Un vaso de pie es estable, pero no mucho. Para tumbarlo hay que ponerlo sobre su borde. En ese momento, su centro está más **alto** que al principio. O sea: tumbar un vaso es **levantarlo** un poquito. Y eso cuesta energía.

De pie, su centro está a media altura. Sobre el borde, a la distancia del borde al centro, que da Pitágoras.
'''), *turno('''
`np.hypot(radio, medio)` es esa distancia. Lo que sube el centro es `np.hypot(radio, medio) - medio`. Multiplica por la masa y por 9,81: `masa * 9.81 * (np.hypot(radio, medio) - medio)`.
''', '''def energia_para_volcar(masa, radio, medio):
    return ...

comprueba(limpio(respuesta_de(energia_para_volcar, 1.0, 0.3, 0.4), 3), 0.981)
listo = listo_4 and hecho(energia_para_volcar, 1.0, 0.3, 0.4)
if listo:
    print("Cilindros de 14 cm de alto y 150 gramos:")
    for diametro in [30, 50, 70]:
        julios = energia_para_volcar(0.150, diametro / 2000, 0.070)
        print(f"   {diametro} mm: su centro sube {con_coma(1000 * julios / (0.150 * 9.81))} mm. Cuesta {con_coma(1000 * julios)} milésimas de julio: lo que lleva yendo a {round(1000 * np.sqrt(2 * julios / 0.150))} mm por segundo")''', [
    '''    return masa * 9.81 * (np.hypot(radio, medio) - medio)'''],
    "`masa * 9.81 * (np.hypot(radio, medio) - medio)`.",
    "Al de 30 mm le basta con que su centro suba **milímetro y medio**. Un dedo que se abre deprisa y lo roza ya le da los 177 mm por segundo. El de 70 aguanta cinco veces más energía. Por eso, al dejarlo, tan importante como no golpear es **abrir despacio**.",
    titulo="Tumbar es levantar"), md('''
## 7. Y la cámara, ¿qué pinta aquí?

¿Puede avisar el ojo de que el vaso ha tocado la mesa? Una cámara normal hace 30 fotos por segundo: una cada 33 milésimas. Un vaso que cae desde 1 centímetro tarda 45. O sea, que entre soltarlo y el golpe hay **una** foto, con suerte dos. Cuando el ojo se entera, ya ha pasado.

La piel y la muñeca avisan cientos de veces por segundo. Por eso, en P7.3, el ojo dice **dónde** dejarlo, y el aviso de «ya está en la mesa» lo da la muñeca. A ti te pasa igual: prueba a dejar un vaso con los ojos cerrados. Sale bien.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| «Caer desde el doble es el doble de velocidad» | Te asustas de más | La velocidad crece con la **raíz**. La energía, sí, el doble |
| Contar solo la masa del vaso | El golpe es mucho mayor | Si lo llevas agarrado, choca también la mano |
| Poner la mesa durísima en la simulación | La fuerza se dispara, y el simulador también | Un poco blanda, y con freno (P1.5) |

## 9. Qué está simplificado

- **La fuerza media no es la máxima.** La de verdad sube de golpe y baja poco a poco, como en el dibujo. La más alta puede ser varias veces la media.
- **Parte de la energía se va en ruido y calor.** Aquí se la queda toda el freno.
- **Volcar de golpe.** Un vaso empujado despacio y sin parar se vuelca igual, aunque nunca lleve esa velocidad: la mano va poniendo la energía.
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Energía | Lo que se guarda al levantar algo y se convierte en movimiento al soltarlo. En julios |
| Impacto | Un choque: mucha fuerza en muy poco tiempo |
| Amortiguar | Gastar la energía del golpe poco a poco, en más recorrido |

**Sigue en P7.4**: el vaso, por fin con agua.
''')]
