"""El cuaderno C8.4: palanca y mapa de esfuerzos, inercia según lo encogido que esté, un péndulo paso a paso y tres maneras de no caerse. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- El brazo de dos barras de C8.1, visto de lado, con las masas de P8.4: codo, muñeca y mano ---
BRAZO_1, BRAZO_2 = 0.425, 0.392                              # metros

def puntos_del_brazo(hombro, codo):
    """Dónde están el codo y la muñeca, en metros. Ángulos en grados."""
    a, b = np.radians(hombro), np.radians(hombro + codo)
    punta = np.array([BRAZO_1 * np.cos(a), BRAZO_1 * np.sin(a)])
    return punta, punta + BRAZO_2 * np.array([np.cos(b), np.sin(b)])

print("Taller listo.")
'''

C = [md(r'''
# C8.4 · Inercia y gravedad

**Etapa 8, tiene brazo. Cuaderno de ciencia.** Acompaña a P8.4.

## Qué vas a entender hoy

En P8.4 el brazo averiguó cuánto pesa, y con eso dejó de caerse. Hoy, el porqué:

1. Por qué un peso cuesta más cuanto más lejos está.
2. Por qué cuesta **girar** algo, aunque no pese. Y por qué el patinador gira más deprisa al cerrar los brazos.
3. La ley que manda en todo lo que gira, y cómo se usa para adivinar el futuro, paso a paso.
4. Tres maneras de no caerse, y por qué la mejor es conocerse.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Cuánto tira la Tierra de cada kilo?", "9,81 newtons (C1.3)."),
    ("Si sabes la velocidad y el sitio de ahora, ¿cómo sabes el sitio de dentro de un instante?", "Sitio más velocidad por tiempo (C1.1)."),
    ("¿Cuánto cuesta aguantar un peso?", "Los kilos, por 9,81, por lo que sube si giras un poquito (P8.4)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. La palanca

Estira el brazo de lado, con una botella en la mano. A los dos minutos te duele el hombro. Ahora deja caer el brazo, con la misma botella: podrías estar así toda la tarde.

Lo que cuenta no es solo el peso. Es también lo lejos que está del hombro, **medido en horizontal**. A eso se le llama **par**:

$$\text{par} = \text{masa} \cdot 9{,}81 \cdot \text{distancia en horizontal}$$

Y es lo mismo que decíamos en P8.4. Si el peso está a medio metro en horizontal y giras un radián muy pequeñito, sube justo medio metro por cada radián.
'''), *turno('''
`masa * 9.81 * horizontal`.
''', '''def par(masa, horizontal):
    return ...

comprueba([limpio(respuesta_de(par, *p), 2) for p in [(1.0, 1.0), (4.0, 0.25), (4.0, -0.25)]] if hecho(par, 1.0, 1.0) else Ellipsis, [9.81, 9.81, -9.81])
listo_1 = hecho(par, 1.0, 1.0)
if listo_1:
    hombros, codos = np.arange(0, 181, 5), np.arange(-150, 151, 5)
    mapa = np.array([[abs(par(5.2, puntos_del_brazo(h, c)[0][0]) + par(4.5, puntos_del_brazo(h, c)[1][0])) for h in hombros] for c in codos])
    fig, cuadros = plt.subplots(1, 2, figsize=(13, 4.6))
    imagen = cuadros[0].imshow(mapa, origin="lower", extent=[-2.5, 182.5, -152.5, 152.5], cmap="YlOrRd", aspect="auto")
    fig.colorbar(imagen, ax=cuadros[0], label="lo que empuja el motor del hombro (N·m)")
    cuadros[0].set_xlabel("hombro (grados)")
    cuadros[0].set_ylabel("codo (grados)")
    cuadros[0].grid(False)
    for (h, c), color, nombre in [((0, 0), ROJO, "estirado"), ((60, -120), AZUL, "recogido"), ((120, -90), VERDE, "equilibrado")]:
        codo, muñeca = puntos_del_brazo(h, c)
        cuanto = abs(par(5.2, codo[0]) + par(4.5, muñeca[0]))
        cuadros[0].plot(h, c, "o", color=color, markersize=10, markeredgecolor="white")
        cuadros[1].plot([0, codo[0], muñeca[0]], [0, codo[1], muñeca[1]], "o-", color=color, linewidth=4, label=f"{nombre}: {round(cuanto)} N·m")
        print(f"{nombre:<12} el hombro empuja {con_coma(cuanto):>5} N·m")
    cuadros[1].axvline(0, color=GRIS, linestyle=":")
    cuadros[1].set_aspect("equal")
    cuadros[1].legend(fontsize=9)
    plt.show()''', [
    '''    return masa * 9.81 * horizontal'''],
    "`masa * 9.81 * horizontal`.",
    """El mapa es el de C8.1: cada punto es una postura. Aquí el color dice lo que **cuesta** estar en ella.

Lo rojo es el brazo estirado hacia delante o hacia atrás. Y hay una franja clara, que lo cruza de arriba abajo, donde **no cuesta casi nada**: posturas en las que lo que cuelga por delante se compensa con lo que cuelga por detrás. El brazo verde está casi en ella. Es lo que haces tú cuando llevas una mochila pesada y te inclinas hacia delante.

Fíjate en los colores del dibujo de la derecha. El hombro del brazo rojo empuja once veces más que el del verde, con el mismo cuerpo.""",
    titulo="Masa por distancia"), md(r'''
## 3. La pereza de girar

Quita la gravedad. Estamos en el espacio: nada pesa. ¿Cuesta girar una barra con dos bolas en las puntas? Sí. Las bolas quieren seguir como están, y hay que convencerlas. A esa pereza se le llama **inercia**.

Y otra vez cuenta la distancia, pero ahora **dos veces**. Si alejas la bola el doble:

- Tiene que recorrer el doble de camino en el mismo tiempo.
- Y la empujas desde el doble de lejos, así que te cuesta el doble moverla.

El doble del doble es cuatro:

$$\text{inercia} = \text{masa} \cdot \text{distancia}^2$$
'''), *turno('''
`masa * distancia**2`.
''', '''def inercia(masa, distancia):
    return ...

comprueba([limpio(respuesta_de(inercia, *p)) for p in [(2.0, 1.0), (2.0, 2.0), (2.0, 0.5)]] if hecho(inercia, 2.0, 1.0) else Ellipsis, [2.0, 8.0, 0.5])
listo_2 = listo_1 and hecho(inercia, 2.0, 1.0)
if listo_2:
    print("El brazo, girando sobre su base con el mismo empujón de 50 N·m durante medio segundo:")
    for nombre, (h, c) in [("estirado", (0, 0)), ("a medias", (45, -60)), ("recogido", (60, -120))]:
        codo, muñeca = puntos_del_brazo(h, c)
        cuanta = inercia(5.2, abs(codo[0])) + inercia(4.5, abs(muñeca[0]))
        print(f"   {nombre:<10} inercia {con_coma(cuanta, 2):>5}. Acaba girando a {round(np.degrees(50 / cuanta * 0.5)):>4} grados por segundo")
    lejos = np.linspace(0.9, 0.2, 100)
    print("Un patinador de 60 kilos gira a una vuelta por segundo, con los brazos (dos de 4 kilos) estirados a 0,9 metros:")
    cuerpo = 1.2                                             # la inercia del tronco, que no cambia
    vueltas = [(cuerpo + inercia(8.0, 0.9)) / (cuerpo + inercia(8.0, r)) for r in lejos]
    print(f"   si los cierra hasta 0,2 metros, gira a {con_coma(vueltas[-1])} vueltas por segundo, sin que nadie lo empuje")
    plt.figure(figsize=(6, 3))
    plt.plot(lejos, vueltas, color=VERDE, linewidth=3)
    plt.gca().invert_xaxis()
    plt.xlabel("a qué distancia tiene las manos (metros)")
    plt.ylabel("vueltas por segundo")
    plt.show()''', [
    '''    return masa * distancia**2'''],
    "`masa * distancia**2`.",
    """Con el mismo empujón, el brazo recogido acaba girando **cuatro veces** más deprisa que el estirado. Por eso en P8.2 y P8.3 recogerse antes de girar salía a cuenta.

El patinador es todavía más raro: gira cinco veces más deprisa **sin que nadie lo empuje**. Si la pereza baja y nada lo frena, la velocidad tiene que subir. Puedes probarlo en una silla de oficina, con un libro en cada mano. Con cuidado.""",
    titulo="La distancia, dos veces"), md(r'''
## 4. La ley de lo que gira

Ya tenemos las dos piezas. Lo que **empuja** el motor, menos lo que tira el **peso**, menos lo que se come el **roce**, es lo que queda para acelerar. Y cuanta más pereza, menos acelera:

$$\text{aceleración} = \frac{\text{empuje} - \text{peso} - \text{roce}}{\text{inercia}}$$

Con esta línea se adivina el futuro. Sabes dónde está y a qué velocidad va. Calculas la aceleración, das un pasito de una milésima, y vuelta a empezar. Es lo que hace MuJoCo por dentro, 500 veces por segundo.
'''), *turno('''
`(empuje - peso - roce) / inercia_total`.
''', '''def aceleracion_de(empuje, peso, roce, inercia_total):
    return ...

comprueba([limpio(respuesta_de(aceleracion_de, *p)) for p in [(10.0, 4.0, 1.0, 5.0), (0.0, 4.0, 0.0, 2.0)]] if hecho(aceleracion_de, 1.0, 0.0, 0.0, 1.0) else Ellipsis, [1.0, -2.0])
listo_3 = listo_2 and hecho(aceleracion_de, 1.0, 0.0, 0.0, 1.0)
MASA, LARGO, FRENO = 4.5, 0.8, 3.0                           # una barra que no pesa, con 4,5 kilos en la punta

def vivir(manda, segundos=3.0, empieza=0.0, masa=MASA, paso=0.001, apunta=None):
    """Una barra con un motor en el hombro. `manda(ángulo, velocidad, instante)` dice cuánto empuja. Ángulos en radianes: 0 es horizontal."""
    angulo, velocidad, historia = empieza, 0.0, []
    for n in range(round(segundos / paso)):
        empuje = manda(angulo, velocidad, n * paso)
        aceleracion = aceleracion_de(empuje, par(masa, LARGO * np.cos(angulo)), FRENO * velocidad, inercia(masa, LARGO))
        velocidad = velocidad + aceleracion * paso
        angulo = angulo + velocidad * paso
        historia.append(np.degrees(angulo))
    return np.array(historia)

if listo_3:
    suelto = vivir(lambda angulo, velocidad, instante: 0.0, segundos=8)
    plt.figure(figsize=(8, 3))
    plt.plot(np.arange(len(suelto)) / 1000, suelto, color=AZUL, linewidth=2)
    plt.axhline(-90, color=GRIS, linestyle=":")
    plt.xlabel("segundos")
    plt.ylabel("ángulo (grados)")
    plt.show()
    print(f"Suelta desde la horizontal, la barra pasa de largo hasta {round(suelto.min())} grados, y acaba parándose cerca de {round(suelto[-1000:].mean())}")''', [
    '''    return (empuje - peso - roce) / inercia_total'''],
    "`(empuje - peso - roce) / inercia_total`.",
    "Nadie ha programado un péndulo. Hemos escrito lo que pasa en una milésima de segundo, y el péndulo ha salido solo: cae, se pasa, vuelve, y el roce lo va parando con la barra colgando a −90 grados.",
    titulo="Una línea para adivinar"), md('''
**Buen sitio para parar.**
'''), md('''
## 5. Tres maneras de no caerse

La barra tiene que quedarse horizontal, a 0 grados. ¿Cómo mandamos en el motor?

**Primera: ser más bruto.** El motor empuja según lo que le falta, más un freno. Si se cae mucho, que empuje más por cada grado.

**Segunda: ser cabezota.** Si un rato después sigue faltando algo, que vaya empujando cada vez más, hasta que no falte. Hay que ir **sumando** lo que ha faltado en cada instante. Es la «I» del PID de C1.5.

**Tercera: saber lo que pesas.** Empujar de entrada lo que pesa, y dejar que el muelle arregle lo poco que falte.
'''), *turno('''
La cabezota lleva una cuenta. En cada instante le suma lo que falta, por lo que dura el instante: `cuenta + falta * paso`.
''', '''def sumar_lo_que_falta(cuenta, falta, paso):
    return ...

comprueba(limpio(respuesta_de(sumar_lo_que_falta, 1.0, 0.5, 0.1), 2) if hecho(sumar_lo_que_falta, 1.0, 0.5, 0.1) else Ellipsis, 1.05)
listo_4 = listo_3 and hecho(sumar_lo_que_falta, 1.0, 0.5, 0.1)

def muelle(fuerza, frena):
    return lambda angulo, velocidad, instante: -fuerza * angulo - frena * velocidad

def cabezota(fuerza, frena, insiste):
    cuenta = [0.0]
    def manda(angulo, velocidad, instante):
        cuenta[0] = sumar_lo_que_falta(cuenta[0], -angulo, 0.001)
        return -fuerza * angulo - frena * velocidad + insiste * cuenta[0]
    return manda

def que_se_conoce(fuerza, frena, cree_que_pesa):
    return lambda angulo, velocidad, instante: par(cree_que_pesa, LARGO * np.cos(angulo)) - fuerza * angulo - frena * velocidad

if listo_4:
    maneras = [("muelle blando", muelle(200, 40), GRIS), ("muelle diez veces más duro", muelle(2000, 40), ROJO), ("muelle blando y cabezota", cabezota(200, 40, 400), AZUL), ("muelle blando, y sabe lo que pesa", que_se_conoce(200, 40, MASA), VERDE)]
    plt.figure(figsize=(9, 3.8))
    print("                                     lo más que baja     a los 3 segundos")
    for nombre, manda, color in maneras:
        camino = vivir(manda)
        plt.plot(np.arange(len(camino)) / 1000, camino, color=color, linewidth=2.5, label=nombre)
        print(f"{nombre:<36} {con_coma(-camino.min()):>9} grados {con_coma(abs(camino[-1]), 2):>12} grados")
    plt.xlabel("segundos")
    plt.ylabel("ángulo (grados)")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return cuenta + falta * paso'''],
    "`cuenta + falta * paso`.",
    """- **El muelle blando** se cae 10 grados, y ahí se queda. Tiene que faltarle algo para empujar.
- **El duro** se cae 1 grado. Diez veces más duro, diez veces menos. Pero nunca cero, y al principio vibra.
- **La cabezota** acaba en cero, y sin saber nada de su peso. Es muy buena idea, y está en casi todas las máquinas. Pero tarda más de un segundo, y mientras tanto se ha caído 8 grados.
- **La que se conoce** ni se mueve.

No son enemigas. Los robots buenos llevan las dos últimas: empujan lo que creen que pesa, y una cabezota pequeñita arregla lo que no sabían.""",
    titulo="La cabezota"), md('''
## 6. ¿Y por qué no el muelle duro?

El muelle duro casi no se cae, y no hace falta aprender nada. ¿Por qué complicarse?

Porque un brazo duro es un brazo **peligroso**. Si algo se le pone delante, un dedo tuyo, por ejemplo, empuja con todo. Vamos a ver qué fuerza hace cada uno si se le cruza algo 5 grados antes de llegar a su sitio.
'''), *turno('''
Un muelle parado empuja `fuerza * radianes`, y en la punta de la barra eso son `fuerza * radianes / largo` newtons.
''', '''def empujon_en_la_punta(fuerza, radianes, largo):
    return ...

comprueba(limpio(respuesta_de(empujon_en_la_punta, 200.0, 0.1, 0.8)) if hecho(empujon_en_la_punta, 200.0, 0.1, 0.8) else Ellipsis, 25.0)
listo = listo_4 and hecho(empujon_en_la_punta, 200.0, 0.1, 0.8)
if listo:
    for nombre, fuerza in [("muelle blando", 200), ("muelle diez veces más duro", 2000)]:
        newtons = empujon_en_la_punta(fuerza, np.radians(5), LARGO)
        print(f"{nombre:<28} aprieta con {round(newtons):>3} newtons, como {con_coma(newtons / 9.81)} kilos encima")''', [
    '''    return fuerza * radianes / largo'''],
    "`fuerza * radianes / largo`.",
    """Con el blando, un pellizco. Con el duro, **22 kilos** encima del dedo. Y se ha parado porque lo paramos nosotros: con más grados por delante, más empujaría.

Por eso los robots que trabajan al lado de personas son blandos, y por eso tienen que saber lo que pesan. Si no, la única manera de no caerse sería ser duros.""",
    titulo="El dedo en medio"), md('''
> **Para recordar:** quien se conoce puede permitirse ser blando.

## 7. Si se equivoca un poco

Conocerse está muy bien, pero nadie se conoce del todo. ¿Y si cree que pesa un 10 % más, o un 30 % menos?
'''), code('''if listo:
    print("cree que pesa      se queda a")
    for error in [-0.3, -0.1, 0.0, 0.1, 0.3]:
        final = vivir(que_se_conoce(200, 40, MASA * (1 + error)))[-1]
        print(f"{round(100 * (1 + error)):>8} %  {con_coma(final, 2):>13} grados")
    sin_saber = vivir(muelle(200, 40))[-1]
    print(f"sin saber nada {con_coma(sin_saber, 2):>9} grados")'''), md('''
Aunque se equivoque en un 30 %, se cae la tercera parte que si no supiera nada. **Saber algo, aunque sea mal, ayuda mucho.** El muelle se encarga del resto.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Medir la distancia a lo largo del brazo | Con el brazo colgando sale que cuesta mucho | La distancia es en **horizontal** |
| Olvidar el cuadrado en la inercia | El brazo estirado parece fácil de girar | La distancia cuenta dos veces |
| Ser cabezota sin límite | Si algo lo sujeta, la cuenta crece sin parar, y al soltarlo da un latigazo | Pon un tope a la cuenta |
| Arreglarlo todo con un muelle duro | Vibra, y hace daño | Blando, y que se conozca |

## 9. Qué está simplificado

- **Las masas no son puntos.** El brazo de arriba es un tubo de 8 kilos. Repartirlo entre sus extremos da bien el peso, pero solo aproxima la inercia.
- **Con varios motores a la vez, unos se empujan a otros.** Si giras la base con el codo doblado, el antebrazo quiere salirse hacia fuera, como en un tiovivo. Son las fuerzas de Coriolis y la centrífuga. En P8.4 iban incluidas, porque mirábamos la aceleración de cada punto y no la de cada motor.
- **El roce de verdad es peor.** Los engranajes se pegan un poco antes de arrancar. En la etapa 14 habrá que medirlo.

## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Par | Fuerza por distancia. Lo que hace girar |
| Momento de inercia | Lo que cuesta cambiar un giro |
| Dinámica | La parte de la física que va de las fuerzas al movimiento |
| Dinámica inversa | Al revés: del movimiento que quieres, a las fuerzas que hacen falta |
| Término integral | La cuenta de la cabezota |

**Sigue en P8.5**: el brazo entra a trabajar.
''')]
