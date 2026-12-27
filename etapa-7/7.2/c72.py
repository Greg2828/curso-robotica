"""El cuaderno C7.2: las fases de una cogida, contadas por la piel; el margen, y los aciertos encadenados. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO, OJO
from comun3 import HECHO
from comun4 import TACTO
from comun7 import COGER, COGIDAS, MESAS, MUNECA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
CILINDROS = [30, 50, 70]
montar_mesa([(diametro / 2, 140, [0.05, 0.15, 1, 1]) for diametro in CILINDROS])
PASO = LIGERA.opt.timestep

def grabar(cual, gramos=150, subida=0.8, fuerza=1.0):
    """Una sola cogida, apuntando cada 4 milésimas lo que nota cada yema (newtons) y lo que ha subido el cilindro (mm)."""
    mesas, postura = mesa_con(np.array([cual]), 0, 0), COGIDAS[cual].copy()
    mundo, vaso = copy.deepcopy(LIGERA), LIGERA.body(f"vaso {cual}").id
    mundo.body_inertia[vaso] *= gramos / 1000 / mundo.body_mass[vaso]
    mundo.body_mass[vaso] = gramos / 1000
    mundo.actuator_forcerange[:16] *= fuerza
    d = mujoco.MjData(mundo)
    mujoco.mj_setConst(mundo, d)
    mujoco.mj_setState(mundo, d, mesas.fisica[0], FOTO_FIJA)
    cerca, desde, hasta = 25 - CILINDROS[cual] / 2 - postura[16], np.array([-120, 0, 85.0]), None
    dedos, tacto, alto = ABIERTA.copy(), [], []
    for meta, cierra, segundos in [((cerca, 85), False, 0.6), ((cerca, 85), True, 0.5), ((cerca, 85), True, 0.2), ((cerca, 205), True, subida), ((cerca, 205), True, 0.5)]:
        hasta, dedos_fin = np.array([meta[0], 0, meta[1]], float), np.clip(postura[:16], *LIMITES.T) if cierra else ABIERTA
        pasos = round(segundos / PASO)
        for n in range(pasos):
            t = (n + 1) / pasos
            d.ctrl[:16] = np.radians(dedos + (dedos_fin - dedos) * t)
            d.ctrl[16:22] = np.concatenate([desde + (hasta - desde) * suave(t), np.zeros(3)]) * A_METROS
            mujoco.mj_step(mundo, d)
            tacto.append([d.sensor("tacto_" + dedo).data[0] for dedo in DEDOS])
            alto.append(1000 * (d.qpos[DONDE_VASO[cual] + 2] - 0.070))
        desde, dedos = hasta, dedos_fin
    return np.arange(1, len(alto) + 1) * PASO, np.array(tacto), np.array(alto)

print("Taller listo.")
'''

C = [md(r'''
# C7.2 · Las fases de una cogida

**Etapa 7, coge y deja. Cuaderno de ciencia.** Acompaña a P7.2.

## Qué vas a entender hoy

Coger un vaso parece un gesto. Son varios, uno detrás de otro, y cada uno acaba cuando **pasa algo**: la yema toca, el vaso se despega, la mano se para. Roland Johansson y Göran Westling lo midieron en personas, en los años 80, con un objeto lleno de sensores. Hoy lo mides tú en tu mano.

1. Quién avisa de que empieza cada fase: el ojo o la piel.
2. Cuánta carga hay de verdad mientras sube: más de lo que pesa.
3. Con cuánto margen aprieta tu mano.
4. Por qué cinco pasos muy buenos, seguidos, dan un resultado regular.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué mide la piel de la yema?", "Con cuántos newtons la empujan (P4.1)."),
    ("¿Cuánto puede tirar de lado un dedo sin resbalar?", "Lo que aprieta, por el roce (C4.2)."),
    ("Si vas el doble de deprisa, ¿cuánta fuerza más hace falta para arrancar?", "Cuatro veces más: el tiempo entra al cuadrado (C7.1)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + HECHO + TACTO + CORRECTOR + MUNECA + MESAS + COGER + COGIDAS + EXTRA, True), md('''
## 2. ¿Cuándo ha tocado?

Vamos a grabar una cogida del cilindro de 50 mm. Cada 4 milésimas de segundo apuntamos lo que nota cada yema y lo que ha subido el cilindro.

Lo primero es saber **cuándo** pasa cada cosa. `np.argmax` sirve para eso: en una lista de «no, no, no, sí, sí», da el sitio del **primer sí**.
'''), *turno('''
Devuelve el momento en que `medida` pasa por primera vez de `limite`: `t[np.argmax(medida > limite)]`.
''', '''def cuando_pasa(t, medida, limite):
    return ...

prueba = np.array([0.1, 0.2, 0.3, 0.4]), np.array([0.0, 0.0, 5.0, 9.0]), 1.0
comprueba(limpio(respuesta_de(cuando_pasa, *prueba)) if hecho(cuando_pasa, *prueba) else Ellipsis, 0.3)
listo_1 = hecho(cuando_pasa, *prueba)
if listo_1:
    t, tacto, alto = grabar(1)
    total = tacto.sum(axis=1)
    toca, despega = cuando_pasa(t, total, 0.2), cuando_pasa(t, alto, 0.5)
    fig, cuadros = plt.subplots(2, 1, figsize=(9, 5), sharex=True)
    for n, dedo in enumerate(DEDOS):
        cuadros[0].plot(t, tacto[:, n], color=np.array(COLORES[dedo]) * 0.85, label=dedo)
    cuadros[1].plot(t, alto, color=AZUL)
    for cuadro, titulo in zip(cuadros, ["lo que nota cada yema (N)", "lo que ha subido el cilindro (mm)"]):
        cuadro.set_title(titulo, fontsize=10)
        for momento in [toca, 1.3, despega, 2.1]:
            cuadro.axvline(momento, color=GRIS, linestyle=":")
    cuadros[0].legend(fontsize=8, ncol=4)
    cuadros[1].set_xlabel("segundos")
    plt.show()
    print(f"Toca a los {con_coma(toca, 2)} s. El cilindro se despega de la mesa a los {con_coma(despega, 2)} s")
    print("Aguantando arriba, cada yema nota:", ", ".join(f"{dedo}, {con_coma(tacto[-1, n])} N" for n, dedo in enumerate(DEDOS)))''', [
    '''    return t[np.argmax(medida > limite)]'''],
    "`t[np.argmax(medida > limite)]`.",
    "Arriba, las yemas. Abajo, el cilindro. La primera yema toca **un segundo** después de salir, y durante cuatro décimas la fuerza crece y el cilindro no se mueve: está apretando. Luego sube. Fíjate en el pulgar: cero. En este tamaño, quien empuja desde el otro lado es la palma, y la palma no tiene piel. El índice va a saltos mientras sube. Los contactos son así de nerviosos, en el simulador y fuera de él: por eso en P4.2 aprendiste a suavizarlos.",
    titulo="El primer sí"), md('''
| Fase | Qué hace | Qué la termina | Quién avisa |
|---|---|---|---|
| Acercarse | Viaja con la mano abierta | La primera yema toca | La **piel** |
| Apretar | Cierra, y la fuerza crece | Aprieta lo bastante | La **piel** |
| Despegar | Tira hacia arriba | El cilindro deja la mesa | El **ojo**, y la piel |
| Llevar | Sube | Llega a su altura | El **ojo** |
| Aguantar | No se mueve | Tú decides | La **piel**, si resbala |

Cada fase tiene **su** aviso. Un programa que solo mira el reloj («cierra medio segundo y sube») no se entera si algo va mal. El nuestro, de momento, es de esos.
'''), md(r'''
## 3. Lo que pesa mientras sube

En un ascensor que arranca hacia arriba te notas más pesado. Al cilindro le pasa igual. Mientras acelera, la mano aguanta su peso **y** lo que hace falta para acelerarlo:

$$\text{carga} = \text{masa} \cdot (9{,}81 + \text{aceleración})$$
'''), *turno('''
Escríbelo, con la masa en kilos: `masa * (9.81 + aceleracion)`.
''', '''def carga(masa, aceleracion):
    return ...

comprueba(limpio(respuesta_de(carga, 1.0, 2.0)), 11.81)
listo_2 = listo_1 and hecho(carga, 1.0, 2.0)
if listo_2:
    print("Un cilindro de 150 gramos, 12 cm hacia arriba:")
    for tiempo in [2.0, 0.8, 0.4, 0.2]:
        a = 5.77 * 0.12 / tiempo**2
        print(f"   en {con_coma(tiempo)} s: la mano aguanta hasta {con_coma(carga(0.150, a), 2)} N, {round(100 * a / 9.81)} por ciento más que quieto")''', [
    '''    return masa * (9.81 + aceleracion)'''],
    "`masa * (9.81 + aceleracion)`.",
    "Subiendo despacio, casi no se nota. En dos décimas de segundo, la carga es **casi el triple**. Un apretón que sobraba con el cilindro quieto se queda corto justo al arrancar. Por eso las cosas se escapan al principio, y no a mitad de camino.",
    titulo="El ascensor"), md('''
**Buen sitio para parar.**
'''), md(r'''
## 4. El margen

El cilindro cuelga del roce. Cada dedo que aprieta puede tirar de él hacia arriba, como mucho, *apriete × roce*. Entre todos tienen que poder con la carga. Pueden con más, y lo que sobra es el **margen**:

$$\text{margen} = \frac{\text{roce} \cdot \text{suma de los aprietes}}{\text{carga}}$$

Con un 1, está a punto de resbalar. Con un 2, podría con el doble.
'''), *turno('''
`aprietan` es una lista: los newtons de cada yema. Escríbelo: `roce * np.sum(aprietan) / carga`. Aquí `carga` es un número, los newtons.
''', '''def margen(aprietan, roce, carga):
    return ...

prueba = np.array([5.0, 5.0]), 0.8, 4.0
comprueba(limpio(respuesta_de(margen, *prueba)) if hecho(margen, *prueba) else Ellipsis, 2.0)
listo_3 = listo_2 and hecho(margen, *prueba)
if listo_3:
    print("Aguantando arriba, con un roce de 0,8 y 150 gramos:")
    for n, diametro in enumerate(CILINDROS):
        _, tacto_n, _ = grabar(n)
        print(f"   {diametro} mm: entre las cuatro yemas aprietan {con_coma(tacto_n[-1].sum())} N. Margen: {con_coma(margen(tacto_n[-1], 0.8, carga(0.150, 0)))}")''', [
    '''    return roce * np.sum(aprietan) / carga'''],
    "`roce * np.sum(aprietan) / carga`.",
    "Más de **veinte** veces lo que hace falta. Johansson y Westling midieron en personas un margen de poco más de 1: apretamos casi lo justo, y corregimos si algo resbala. Nuestra mano aprieta a lo bruto, porque la nota de P7.2 no decía nada de apretar poco. Con un cilindro macizo da igual. Con un vaso de papel, lo aplasta. Es lo primero que habrá que arreglar en P7.4.",
    titulo="Cuántas veces de más"), md('''
¿Y si pesa más? Vamos a ponerle cilindros cada vez más pesados a la misma postura, sin decírselo.
'''), code('''if listo_3:
    print("gramos   margen en la cuenta   ¿lo sube?")
    for gramos in [150, 500, 1000, 2000, 3000, 4000, 6000]:
        _, tacto_g, alto_g = grabar(1, gramos)
        apretaban = tacto_g[round(1.28 / PASO)]                       # justo antes de subir
        print(f"{gramos:>6} {con_coma(margen(apretaban, 0.8, carga(gramos / 1000, 1.08))):>15}               {'sí' if alto_g[-1] > 100 else f'no: se queda a {round(max(alto_g[-1], 0))} mm'}")'''), md('''
La postura es la misma y el margen baja a medida que pesa más, como dice la cuenta. Con 3 kilos el margen es 1: debería estar a punto de resbalar. Y aún sube con 4. ¿Se equivoca la cuenta? No: le falta un dato. Solo suma las **yemas**, y la palma también sujeta, aunque no lo note. Con 6 kilos ya no puede nadie.
'''), md(r'''
## 5. Una cadena de aciertos

Coger tiene cinco fases, y tienen que salir bien **las cinco**. Si cada una sale 97 veces de cada 100, ¿cuántas sale todo? La probabilidad de que pasen varias cosas a la vez, si no dependen unas de otras, es el **producto**.
'''), *turno('''
Multiplícalas todas: `np.prod(aciertos)`.
''', '''def todo_bien(aciertos):
    return ...

comprueba(limpio(respuesta_de(todo_bien, np.array([0.5, 0.5]))) if hecho(todo_bien, np.array([0.5, 0.5])) else Ellipsis, 0.25)
listo_4 = listo_3 and hecho(todo_bien, np.array([0.5, 0.5]))
if listo_4:
    for cada_una in [0.9, 0.97, 0.99, 0.999]:
        print(f"Si cada fase sale {con_coma(100 * cada_una)} de cada 100: con 5 fases, {round(100 * todo_bien(np.full(5, cada_una)))}; con 20, {round(100 * todo_bien(np.full(20, cada_una)))}")''', [
    '''    return np.prod(aciertos)'''],
    "`np.prod(aciertos)`.",
    "Nueve de cada diez parece mucho. Con cinco pasos seguidos, el robot falla **cuatro de cada diez** veces. Y con veinte, casi siempre. Es la razón de que un vídeo de un robot quede tan bien y una fábrica lo rechace.",
    titulo="Las cinco a la vez"), *turno('''
Y al revés: si quieres que todo salga `meta`, ¿cuánto tiene que salir cada fase? Es deshacer una potencia: `meta ** (1 / fases)`.
''', '''def cada_fase(meta, fases):
    return ...

comprueba(limpio(respuesta_de(cada_fase, 0.25, 2)), 0.5)
listo = listo_4 and hecho(cada_fase, 0.25, 2)
if listo:
    for meta in [0.9, 0.99, 0.999]:
        print(f"Para que 5 fases salgan {con_coma(100 * meta)} de cada 100, cada una tiene que salir {con_coma(100 * cada_fase(meta, 5), 2)}")''', [
    '''    return meta ** (1 / fases)'''],
    "`meta ** (1 / fases)`.",
    "Para el hito de P7.2, 9 de cada 10, cada fase puede fallar **2 de cada 100** veces. Hay otra salida, y es la de las personas: darse cuenta del fallo y **repetir** esa fase. Es lo que empieza en 7.3.",
    titulo="Al revés"), md('''
> **Para recordar:** cada fase acaba con un aviso. Y los aciertos se multiplican.
'''), md('''
## 6. Y la cámara, ¿qué pinta aquí?

Mira otra vez la tabla del apartado 2. El ojo manda **antes** de tocar: dónde está, cuánto mide, por dónde entro. En cuanto la yema toca, los dedos tapan el vaso, y casi todo lo dice la piel. Cuando el vaso se despega, vuelve el ojo: ¿sube conmigo?

El ojo y la piel no compiten. Se **turnan**. En 7.7, una red tendrá que aprender ella sola a quién hacer caso en cada momento.

## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Calcular el apriete con el peso, quieto | Se escapa al arrancar | Con la carga: peso **y** aceleración |
| «Cada paso va bien, luego todo va bien» | Falla una de cada tres | Los aciertos se multiplican |
| Pasar de fase por el reloj | Sube sin haber cogido | Pasar de fase por el aviso |

## 8. Qué está simplificado

- **Las fases no son independientes.** Si la mano llega torcida, apretará peor. El producto es una primera cuenta, y suele quedarse cerca.
- **El roce lo conocemos.** Vale 0,8 porque lo hemos puesto nosotros. La mano no lo sabe.
- **Falta la palma.** También aprieta y también roza, pero no tiene piel. El margen de verdad es algo mayor que el de tu cuenta.
'''), md('''
## 9. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Fase | Un trozo de la tarea que acaba con un aviso |
| Carga | Lo que aguanta la mano: el peso y lo que cuesta acelerarlo |
| Margen | Con cuántas veces más carga podrías |

**Sigue en P7.3**: dejarlo en su sitio, de pie y sin golpe.
''')]
