"""El cuaderno P8.5: una máquina de estados que coge y deja piezas en cadena; tiempo de ciclo y fallos. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun7 import COGIDAS
from comun8 import BRAZO, HONDO, LLEGAR, PIEZAS, VIAJAR
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
montar_puesto()
MIRADOR = posturas_para([330, -250, 200, -20])[0]            # desde aquí se ve bien la zona de coger
OTROS_MIRADORES = [min(posturas_para(lugar), key=lambda postura: np.abs(cerca_de(MIRADOR, postura) - MIRADOR).max()) for lugar in ([380, -60, 220, 5], [380, -420, 200, -10])]
print("Taller listo.")
'''

P = [md(r'''
# P8.5 · El primer turno

**Etapa 8, tiene brazo. Cuaderno de práctica.** Va después de C8.4.

## Qué vas a hacer hoy

Hoy el brazo entra a **trabajar**. Llega una pieza, la coge, la lleva a su marca, y a por la siguiente. Como en miles de fábricas.

Y lo vamos a hacer como se hace en casi todas: **sin red**. Con reglas. Tú decides qué se hace en cada momento, y qué se hace cuando algo sale mal. Es importante hacerlo bien por dos motivos. Para muchos trabajos no hace falta nada más. Y mañana, en 8.6, sabremos si una red mejora esto o solo es más moderna.

1. La mano mirará dónde está la pieza y lo gorda que es.
2. La cogerá con lo que **aprendió en P7.2**, y notará si la lleva.
3. Escribirás la **máquina de estados**: qué viene detrás de qué.
4. Medirás lo que mide un jefe de fábrica: segundos por pieza y fallos.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Cómo distingue la mano una caja de su propio pulgar?", "Se resta a sí misma de lo que ve (P8.3)."),
    ("¿Cómo sabe si lleva algo sin mirarlo?", "Los motores empujan de más (P8.4)."),
    ("¿Cómo coge una botella que no ha visto nunca?", "Mezclando las posturas de los tamaños que conoce (P7.2)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + COGIDAS + PIEZAS + EXTRA + HONDO, True), md(r'''
## 2. Lo que ve la mano: medio cilindro

La mano mira la zona, se resta a sí misma, y le quedan unos puntos. Son de la pieza. Pero solo ve la cara de **delante**: media luna. ¿Dónde está el centro?

Con tres puntos de una circunferencia ya se sabe cuál es. Aquí hay unos cien, con algo de ruido, así que buscamos la que mejor pasa por todos. Es un ajuste de los de C3.2, y da tres números: `a` y `b`, que son el centro, y un tercero, `c`, del que sale el radio:

$$\text{radio} = \sqrt{c + a^2 + b^2}$$
'''), *turno('''
`np.sqrt(c + a**2 + b**2)`.
''', '''def el_radio(a, b, c):
    return ...

comprueba([limpio(respuesta_de(el_radio, *p)) for p in [(0.0, 0.0, 25.0), (3.0, 4.0, 0.0)]] if hecho(el_radio, 0.0, 0.0, 25.0) else Ellipsis, [5.0, 5.0])
listo_1 = hecho(el_radio, 0.0, 0.0, 25.0)

def circulo(puntos):
    """La circunferencia que mejor pasa por esos puntos, vistos desde arriba. Quita los que no cuadran y repite, como en C7.5. Devuelve x, y, diámetro."""
    puntos = puntos[:, :2]
    for vez in range(3):
        a, b, c = np.linalg.lstsq(np.column_stack([2 * puntos, np.ones(len(puntos))]), (puntos**2).sum(axis=1), rcond=None)[0]
        radio = el_radio(a, b, c)
        falla = np.abs(np.hypot(puntos[:, 0] - a, puntos[:, 1] - b) - radio)
        puntos = puntos[falla <= max(3, 2 * np.median(falla))]
    return a, b, 2 * radio

if listo_1:
    azar, fallos_sitio, fallos_gordo = np.random.default_rng(85), [], []
    empezar_en(MIRADOR)
    for vez in range(20):
        cual, sitio = azar.integers(len(DIAMETROS)), ZONA + azar.uniform([-80, -100], [80, 100])
        poner_pieza(cual, *sitio)
        puntos = lo_de_fuera(azar)
        x, y, diametro = circulo(puntos[puntos[:, 2] < 112])                  # sin la tapa de arriba
        fallos_sitio.append(np.hypot(x - sitio[0], y - sitio[1]))
        fallos_gordo.append(abs(diametro - DIAMETROS[cual]))
    print(f"20 piezas. Falla el centro en {con_coma(np.mean(fallos_sitio))} mm de media, y el diámetro en {con_coma(np.mean(fallos_gordo))}")
    plt.figure(figsize=(4.5, 4.5))
    plt.plot(*puntos[:, :2].T, ".", color=AZUL, label="lo que ve")
    vuelta = np.linspace(0, 2 * np.pi, 100)
    plt.plot(x + diametro / 2 * np.cos(vuelta), y + diametro / 2 * np.sin(vuelta), color=ROJO, linewidth=2, label="lo que se imagina")
    plt.plot(x, y, "+", color=ROJO, markersize=14)
    plt.gca().set_aspect("equal")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return np.sqrt(c + a**2 + b**2)'''],
    "`np.sqrt(c + a**2 + b**2)`.",
    """Medio milímetro en el centro, y un milímetro en el grosor. Y eso viendo solo una cara.

Los puntos que caen dentro del círculo son la tapa de arriba. Los de la izquierda son la pared, y por ahí pasa el círculo rojo. La cara de atrás no la ha visto nadie: se la **imagina**, porque sabe que las piezas son redondas. Si un día le traen una cuadrada, se la imaginará redonda.""",
    titulo="De media luna a círculo"), md('''
## 3. ¿La llevo?

Cierra la mano, sube, y… ¿lleva algo? Podría mirar. Pero acuérdate de P8.4: hay algo más rápido. Si lleva la pieza, los motores tienen que empujar **de más**.

(El brazo ya sabe lo que pesa su cuerpo y lo descuenta, como aprendiste ayer. En este taller lo hace solo.)
'''), *turno('''
`sobra` es lo que empuja de más el hombro, y `sube`, los metros que subiría la mano por cada radián. Los kilos salen dividiendo: `sobra / (9.81 * sube)`.
''', '''def kilos_en_la_mano(sobra, sube):
    return ...

comprueba([limpio(respuesta_de(kilos_en_la_mano, *p), 2) for p in [(9.81, 0.5), (0.0, 0.5)]] if hecho(kilos_en_la_mano, 9.81, 0.5) else Ellipsis, [2.0, 0.0])
listo_2 = listo_1 and hecho(kilos_en_la_mano, 9.81, 0.5)

def sopesar(azar):
    """Espera un poco, y sopesa: la media de 30 lecturas del motor del hombro, cada una con su ruido."""
    lecturas = []
    for vez in range(30):
        ir(segundos=0.01)
        lecturas.append(datos.actuator_force[1] + azar.normal(0, 0.5))
    tabla = np.zeros((3, modelo.nv))
    mujoco.mj_jacSite(modelo, datos, tabla, None, HUECO_ID)
    return kilos_en_la_mano(np.mean(lecturas), tabla[2, 1])

def lugar_de_coger(x, y, diametro, lejos=0.0, alto=85.0, hacia=None):
    """Dónde poner la mano para coger algo de ese grosor que está en (x, y). `lejos`: cuántos milímetros antes se queda."""
    hacia = np.degrees(np.arctan2(y, x - 150)) if hacia is None else hacia
    se_para = 25 - diametro / 2 - postura_para(diametro)[16] - lejos                                      # la misma cuenta de la etapa 7
    return [x + se_para * np.cos(np.radians(hacia)), y + se_para * np.sin(np.radians(hacia)), alto, hacia]

if listo_2:
    azar = np.random.default_rng(3)
    print("                 sopesa      de verdad")
    for cual, hay in [(1, True), (1, False), (4, True), (4, False), (7, True), (7, False)]:
        empezar_en(MIRADOR)
        poner_pieza(cual if hay else None, *ZONA)
        gordo = DIAMETROS[cual]
        acercarse, coger, subir = posturas_por([lugar_de_coger(*ZONA, gordo, 120), lugar_de_coger(*ZONA, gordo), lugar_de_coger(*ZONA, gordo, 0, 205)])
        ir(acercarse, segundos=0.9)
        ir(coger, segundos=0.7)
        ir(dedos=postura_para(gordo)[:16], segundos=0.5)
        ir(subir, segundos=0.75)
        ir(segundos=0.3)
        print(f"pieza de {gordo} mm {round(1000 * sopesar(azar)):>5} g {150 if hay else 0:>12} g")''', [
    '''    return sobra / (9.81 * sube)'''],
    "`sobra / (9.81 * sube)`.",
    """No es una báscula fina: falla unos 15 gramos. Pero no hace falta más. Entre 0 y 150 hay mucho sitio, así que ponemos la raya en 70 gramos y no se confunde.

Es más rápido que mirar, y funciona a oscuras.""",
    titulo="Lo que empuja de más"), md('''
## 4. Los trabajos, uno a uno

Partimos el trabajo en pasos cortos. Cada uno hace **una** cosa y dice si le ha salido bien. A cada paso se le llama **estado**: es en lo que está el robot en ese momento.

| Estado | Qué hace | ¿Ha ido bien? |
|---|---|---|
| mirar | Vuelve al mirador y busca la pieza | Si la ve y puede llegar hasta ella |
| buscar | Si no la ha visto, mira desde otros dos sitios | Lo mismo |
| coger | Va, cierra la mano, sube y sopesa | Si lleva algo |
| soltar | Abre la mano y se retira | Siempre |
| llevar | La lleva hasta encima de la marca | Si sigue llevando algo |
| dejar | La baja, abre y se retira | Siempre |

`tarea` es una libreta: ahí apunta cada estado lo que ha averiguado, para que lo use el siguiente.
'''), code('''PRISA = 1.0                                                  # 2 es hacerlo todo en la mitad de tiempo

def mirar_desde(mirador, tarea):
    ir(cerca_de(postura_ahora(), mirador), ABIERTA, 1.1 / PRISA, tarea["vistas"])
    ir(segundos=0.2)
    puntos = lo_de_fuera(tarea["azar"])
    if len(puntos) < 40 or puntos[:, 2].max() < 100:         # no ve nada, o lo que ve no está de pie
        return False
    puntos = puntos[puntos[:, 2] < 112]
    x, y, diametro = circulo(puntos)
    if not 20 < diametro < 80 or np.hypot(x - ZONA[0], y - ZONA[1]) > 300:
        return False
    tarea["cree"] = x, y, diametro
    tarea["camino"] = posturas_por([lugar_de_coger(x, y, diametro, 120), lugar_de_coger(x, y, diametro), lugar_de_coger(x, y, diametro, 0, 205)])
    return tarea["camino"] is not None

def mirar(tarea):
    return mirar_desde(MIRADOR, tarea)

def buscar(tarea):
    return any(mirar_desde(mirador, tarea) for mirador in OTROS_MIRADORES)

def coger(tarea):
    acercarse, cogida, subida = tarea["camino"]
    ir(acercarse, segundos=0.9 / PRISA, vistas=tarea["vistas"])
    tarea["mientras"]()                                      # por si alguien mueve la pieza mientras la mano se acerca
    ir(cogida, segundos=0.7 / PRISA, vistas=tarea["vistas"])
    ir(dedos=postura_para(tarea["cree"][2])[:16], segundos=0.5 / PRISA, vistas=tarea["vistas"])
    ir(segundos=0.15 / PRISA)
    ir(subida, segundos=0.6 / PRISA, vistas=tarea["vistas"])
    return sopesar(tarea["azar"]) > 0.07

def soltar(tarea):
    acercarse, cogida, subida = tarea["camino"]
    ir(dedos=ABIERTA, segundos=0.4 / PRISA, vistas=tarea["vistas"])
    ir(acercarse, segundos=0.6 / PRISA, vistas=tarea["vistas"])
    return True

def llevar_a_la_marca(tarea):
    gordo = tarea["cree"][2]
    tarea["bajada"] = posturas_por([lugar_de_coger(*DEJAR, gordo, 0, 205, HACIA_DEJAR), lugar_de_coger(*DEJAR, gordo, 0, 87, HACIA_DEJAR), lugar_de_coger(*DEJAR, gordo, 120, 205, HACIA_DEJAR)])   # se retira subiendo
    ir(tarea["bajada"][0], segundos=1.4 / PRISA, vistas=tarea["vistas"])
    return sopesar(tarea["azar"]) > 0.07

def dejar(tarea):
    _, abajo, atras = tarea["bajada"]
    ir(abajo, segundos=0.6 / PRISA, vistas=tarea["vistas"])
    ir(dedos=ABIERTA, segundos=0.4 / PRISA, vistas=tarea["vistas"])
    ir(atras, segundos=0.6 / PRISA, vistas=tarea["vistas"])
    return True

HACE = {"mirar": mirar, "buscar": buscar, "coger": coger, "soltar": soltar, "llevar": llevar_a_la_marca, "dejar": dejar}
print("Seis estados listos:", ", ".join(HACE))'''), md('''
## 5. La máquina de estados

Ahora, lo importante: **qué viene detrás de qué**. Es una tabla. Para cada estado, a cuál se va si ha ido bien, y a cuál si ha ido mal.
'''), *turno('''
Rellena los dos huecos de la tabla, con el nombre del estado entre comillas:

- Si `coger` va **mal**, la mano está cerrada y vacía, encima de la pieza. Antes de volver a mirar tiene que `"soltar"`.
- Después de `soltar`, hay que volver a `"mirar"`: la pieza puede haberse movido.
''', '''SIGUIENTE = {
    "mirar":  {"bien": "coger",  "mal": "buscar"},
    "buscar": {"bien": "coger",  "mal": "avisar"},
    "coger":  {"bien": "llevar", "mal": ...},
    "soltar": {"bien": ...,      "mal": "avisar"},
    "llevar": {"bien": "dejar",  "mal": "soltar"},
    "dejar":  {"bien": "hecho",  "mal": "avisar"},
}

huecos = [SIGUIENTE["coger"]["mal"], SIGUIENTE["soltar"]["bien"]]
comprueba(huecos if Ellipsis not in huecos else Ellipsis, ["soltar", "mirar"])
listo_3 = listo_2 and huecos == ["soltar", "mirar"]

def una_pieza(cual, sitio, azar, mientras=lambda: None, vistas=None, tope=14):
    """Hace una pieza entera, de estado en estado. Devuelve la libreta, con el diario: qué ha hecho, cómo ha ido y cuánto ha tardado."""
    poner_pieza(cual, *sitio)
    tarea = {"azar": azar, "mientras": mientras, "vistas": vistas, "diario": []}
    estado = "mirar"
    while estado not in ("hecho", "avisar") and len(tarea["diario"]) < tope:
        empieza = datos.time
        bien = HACE[estado](tarea)
        tarea["diario"].append((estado, "bien" if bien else "mal", datos.time - empieza))
        estado = SIGUIENTE[estado]["bien" if bien else "mal"]
    donde, inclinada = la_pieza(cual)
    tarea["acaba"], tarea["desvio"], tarea["inclinada"] = estado, donde[:2] - DEJAR, inclinada
    tarea["segundos"] = sum(segundos for _, _, segundos in tarea["diario"])
    tarea["bien"] = estado == "hecho" and np.linalg.norm(tarea["desvio"]) < 20 and inclinada < 5
    return tarea

def cuenta_el_diario(tarea):
    print(" → ".join(f"{estado}{'' if como == 'bien' else ' ✘'}" for estado, como, _ in tarea["diario"]), "→", tarea["acaba"])

if listo_3:
    azar, vistas = np.random.default_rng(1), []
    empezar_en(MIRADOR)
    tarea = una_pieza(4, ZONA + [30, 40], azar, vistas=vistas)
    cuenta_el_diario(tarea)
    print(f"Ha tardado {con_coma(tarea['segundos'])} segundos, y la ha dejado a {con_coma(np.linalg.norm(tarea['desvio']))} mm de la marca")
    mediapy.show_video(vistas, fps=12, width=420)''', [
    '''    "coger":  {"bien": "llevar", "mal": "soltar"},''',
    '''    "soltar": {"bien": "mirar",  "mal": "avisar"},'''],
    "`\"soltar\"` en el primer hueco y `\"mirar\"` en el segundo.",
    "Eso es todo el programa: una tabla. Se puede leer, discutir con quien trabaja en la línea, y cambiar sin miedo. Por eso las fábricas la adoran.",
    titulo="Qué viene detrás"), md('''
Y ahora viene un gracioso. Cuando la mano ya se está acercando, **le mueve la pieza** 12 centímetros hacia un lado. La mano no se entera: está mirando a otro sitio. ¿Qué hace la máquina?
'''), code('''def gracioso(cual):
    """Mueve la pieza una sola vez, doce centímetros hacia la izquierda de la mano."""
    pendiente = [True]
    def empuja():
        if pendiente[0]:
            pendiente[0] = False
            x, y = la_pieza(cual)[0][:2]
            hacia = np.arctan2(y, x - 150) + np.pi / 2
            datos.qpos[DONDE_PIEZA[cual]:DONDE_PIEZA[cual] + 2] += 0.12 * np.array([np.cos(hacia), np.sin(hacia)])
    return empuja

if listo_3:
    azar, vistas = np.random.default_rng(2), []
    empezar_en(MIRADOR)
    tarea = una_pieza(4, ZONA, azar, mientras=gracioso(4), vistas=vistas)
    cuenta_el_diario(tarea)
    print(f"Ha tardado {con_coma(tarea['segundos'])} segundos, y la ha dejado a {con_coma(np.linalg.norm(tarea['desvio']))} mm de la marca")
    mediapy.show_video(vistas, fps=12, width=420)'''), md('''
Cierra la mano, sube, sopesa… y nota que va de vacío. Suelta, vuelve a mirar, la encuentra en su sitio nuevo y la coge. No se ha enfadado ni se ha perdido: la tabla decía qué hacer si `coger` iba mal.

Y ahora, lo que no funciona, que también lo hemos probado. Si el gracioso la mueve hacia el **otro** lado, los dedos la tiran al cerrar. Y una pieza tumbada no la sabe coger. La veremos en el apartado 7.

**Buen sitio para parar.**
'''), md('''
## 6. Lo que mira el jefe

En una fábrica nadie pregunta si el robot es listo. Preguntan dos cosas: **cuánto tarda** en cada pieza, y **cuántas** salen mal. Las dos juntas dan lo que importa: piezas buenas por hora.
'''), *turno('''
En una hora hay 3600 segundos: caben `3600 / ciclo` piezas. De esas, solo valen las que no fallan: multiplica por `(1 - fallos)`.
''', '''def buenas_por_hora(ciclo, fallos):
    return ...

comprueba([limpio(respuesta_de(buenas_por_hora, *p)) for p in [(10.0, 0.0), (10.0, 0.5), (7.2, 0.1)]] if hecho(buenas_por_hora, 10.0, 0.0) else Ellipsis, [360.0, 180.0, 450.0])
listo_4 = listo_3 and hecho(buenas_por_hora, 10.0, 0.0)

def un_turno(cuantas, semilla, bromas=0.0):
    """Tantas piezas seguidas, de todos los tamaños. A una parte de ellas, alguien se las mueve."""
    azar, tareas = np.random.default_rng(semilla), []
    empezar_en(MIRADOR)
    for n in range(cuantas):
        cual = azar.integers(len(DIAMETROS))
        mientras = gracioso(cual) if azar.random() < bromas else lambda: None
        tarea = una_pieza(cual, ZONA + azar.uniform([-80, -100], [80, 100]), azar, mientras)
        tarea["cual"] = cual
        tareas.append(tarea)
        if tarea["acaba"] != "hecho":                        # alguien viene, quita la pieza y pone el brazo en su sitio
            empezar_en(MIRADOR)
    return tareas

if listo_4:
    print("prisa     segundos por pieza     salen mal     buenas por hora")
    for PRISA in [1.0, 1.5, 2.0, 3.0, 4.0]:
        tareas = un_turno(16, 850)
        ciclo, fallos = np.mean([tarea["segundos"] for tarea in tareas]), np.mean([not tarea["bien"] for tarea in tareas])
        print(f"{con_coma(PRISA):>5} {con_coma(ciclo):>18} {round(100 * fallos):>14} % {round(buenas_por_hora(ciclo, fallos)):>16}")
    PRISA = 1.0''', [
    '''    return 3600 / ciclo * (1 - fallos)'''],
    "`3600 / ciclo * (1 - fallos)`.",
    """Aquí está lo que más sorprende a quien empieza. Hasta el **triple** de rápido, ni un fallo, y salen más del doble de piezas. Pero al pasar de 3 a 4 tarda casi lo mismo, porque si falla hay que repetir, y salen **menos** piezas buenas.

> **Para recordar:** lo más rápido y lo que más produce no son lo mismo. Hay un punto bueno, y no se adivina: se mide.

Con 16 piezas por fila no se puede afinar mucho. En C8.5 verás cuántas harían falta para prometérselo a un cliente.""",
    titulo="Piezas buenas por hora"), md('''
¿Dónde se va el tiempo? Antes de correr más, conviene saber **qué** es lo que tarda.
'''), *turno('''
`diario` es una lista de pasos: `(estado, cómo ha ido, segundos)`. Suma los segundos de los pasos que sean de ese estado: `sum(segundos for nombre, _, segundos in diario if nombre == estado)`.
''', '''def tiempo_en(diario, estado):
    return ...

prueba = [("mirar", "bien", 1.0), ("coger", "mal", 3.0), ("mirar", "bien", 1.5)]
comprueba([limpio(respuesta_de(tiempo_en, prueba, e)) for e in ["mirar", "coger", "dejar"]] if hecho(tiempo_en, prueba, "mirar") else Ellipsis, [2.5, 3.0, 0.0])
listo = listo_4 and hecho(tiempo_en, prueba, "mirar")
if listo:
    tareas = un_turno(16, 851)
    medias = {estado: np.mean([tiempo_en(tarea["diario"], estado) for tarea in tareas]) for estado in ["mirar", "coger", "llevar", "dejar"]}
    plt.figure(figsize=(9, 1.6))
    va = 0
    for (estado, dura), color in zip(medias.items(), [AZUL, VERDE, GRIS, ROJO]):
        plt.barh(0, dura, left=va, color=color)
        plt.text(va + dura / 2, 0, f"{estado}\\n{con_coma(dura)} s", ha="center", va="center", color="white", fontsize=9)
        va += dura
    plt.yticks([])
    plt.xlabel("segundos de cada pieza")
    plt.show()''', [
    '''    return sum(segundos for nombre, _, segundos in diario if nombre == estado)'''],
    "`sum(segundos for nombre, _, segundos in diario if nombre == estado)`.",
    "`coger` se lleva el 40 % del tiempo. Si hay que acelerar algo, es eso. Hacer `mirar` el doble de rápido ahorraría poco más de medio segundo; hacer `coger` el doble de rápido, segundo y medio.",
    titulo="¿En qué se va el tiempo?"), md('''
## 7. La mente del robot

Aquí la mente se puede leer entera: es la tabla `SIGUIENTE`. No hay nada escondido. Vamos a enseñarle algo que la tabla no contempla: una pieza **tumbada**.
'''), code('''if listo:
    azar, vistas = np.random.default_rng(5), []
    empezar_en(MIRADOR)
    poner_pieza_de_siempre = poner_pieza
    def poner_pieza(cual, x, y, tumbada=False):
        poner_pieza_de_siempre(cual, x, y, cual is not None)
    tarea = una_pieza(2, ZONA, azar, vistas=vistas)
    poner_pieza = poner_pieza_de_siempre
    cuenta_el_diario(tarea)
    if "cree" in tarea:
        print(f"Cree que es un cilindro de pie, de {round(tarea['cree'][2])} mm. Es de {DIAMETROS[2]}, y está tumbado")
    mediapy.show_video(vistas, fps=12, width=420)'''), md('''
Mira, no ve un cilindro de pie, busca desde otros dos sitios, y **avisa**. No se inventa nada. No intenta cogerla de otra manera, porque nadie le ha escrito otra manera.

Eso tiene una parte buena y otra mala.

- **La buena:** sabes exactamente lo que va a hacer. Se puede leer, firmar y certificar. Donde haya personas cerca, eso vale oro.
- **La mala:** cada cosa que pase en el mundo tiene que haberla pensado alguien antes. Una pieza tumbada, una mojada, una con la etiqueta despegada… La tabla crece y crece, y nunca se acaba.
'''), md('''
## 8. Dónde está el aprendizaje

En ningún sitio. Y conviene decirlo claro: **este programa no aprende nada**. La pieza mil la hará exactamente igual que la primera, con los mismos fallos.

Lo que sí lleva dentro es lo que la mano aprendió **antes**: las posturas de P7.2, que descubrió ella en una mano que flotaba. Las hemos atornillado a un brazo, y sirven. Las reglas solo ponen orden.

**Con una persona.** Un cocinero nuevo sigue la receta paso a paso. Es lo que hace nuestra máquina. El que lleva veinte años ya no la mira: nota que hoy la masa está más seca, y cambia la mano sin pensarlo.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Piezas buenas por hora | Es la vara de medir desde aquí hasta la etapa 16 |
| La máquina de estados | En 9.1, 11.5 y 13.2. Y en 16.5, dentro de un autómata |
| Dónde deja cada pieza | En 8.6: la red aprenderá lo que a este programa le falta |
'''), md('''
## 9. Hito 8.5

**Veinte piezas seguidas**, y a una de cada cuatro, el gracioso se la mueve. Tienen que acabar todas en su marca, de pie y a menos de 2 centímetros. Y el robot tiene que saber contar lo que ha pasado: cuánto ha tardado y cuántas veces ha tenido que volver a intentarlo.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 6")
    fallos = 1
else:
    PRISA, bromas = 1.0, [0]
    gracioso_de_siempre = gracioso
    def gracioso(cual):
        bromas[0] += 1
        return gracioso_de_siempre(cual)
    tareas = un_turno(20, 8500, bromas=0.25)
    gracioso = gracioso_de_siempre
    buenas = sum(tarea["bien"] for tarea in tareas)
    repite = sum(sum(estado == "coger" for estado, _, _ in tarea["diario"]) - 1 for tarea in tareas)
    ciclo = np.mean([tarea["segundos"] for tarea in tareas])
    print(f"Buenas: {buenas} de 20", "" if buenas == 20 else "  ← mal")
    print(f"Tiempo: {con_coma(ciclo)} segundos por pieza, y {con_coma(max(tarea['segundos'] for tarea in tareas))} la que más. Son {round(buenas_por_hora(ciclo, 1 - buenas / 20))} buenas por hora")
    print(f"Le han movido {bromas[0]} piezas, y ha vuelto a intentarlo {repite} veces")
    print(f"Las deja, de media, a {con_coma(np.mean([np.linalg.norm(tarea['desvio']) for tarea in tareas if tarea['bien']]))} mm de la marca")
    fallos = int(buenas < 20) + int(bromas[0] > 0 and repite == 0)

if fallos == 0:
    print("HITO 8.5 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `HACE[estado](tarea)` | Busca en la tabla la función de ese estado, y la llama |
| `lambda: None` | Una función que no hace nada: el día en que no hay gracioso |
| `# se retira subiendo` | Al principio se retiraba a ras de mesa. Al volver a por la siguiente, los dedos rozaban una esquina de la zona, y tiraban unas 7 piezas de cada 1.000. Lo descubrimos porque un hito de 20 piezas se quedó en 19. Un fallo raro también tiene un motivo |
| `for PRISA in […]` | Cambia la prisa de todos los estados a la vez |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `montar_puesto()` | El brazo, la mano y las ocho piezas |
| `poner_pieza(cual, x, y)` | Pone una pieza y aparta las demás |
| `la_pieza(cual)` | Dónde está de verdad. Solo para corregir |
| `posturas_por(lugares)` | Las posturas para ir pasando por esos lugares |
| `ir(postura, dedos, segundos)` | Mueve a la vez el brazo y los dedos |
| `lo_de_fuera(azar)` | Mira, se resta a sí misma, y da los puntos que sobran |

**Dos trampas que hay que decir.** Cuando una pieza queda hecha, desaparece: en la fábrica se la llevaría una cinta. Y cuando la máquina avisa, el brazo vuelve a su sitio como por arte de magia: ahí iría una persona.

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Se queda dando vueltas entre dos estados | Repasa los dos huecos de `SIGUIENTE` |
| Siempre cree que va de vacío | En `kilos_en_la_mano`, ¿divides por `9.81 * sube`? |
| No encuentra ninguna pieza | Repasa `el_radio`: es una raíz cuadrada |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Máquina de estados | Una tabla que dice qué toca hacer según lo que acaba de pasar |
| Tiempo de ciclo | Lo que se tarda en una pieza, de principio a fin |
| Tasa de fallos | De cada 100 piezas, cuántas salen mal |
| Coger y colocar | El trabajo más corriente de un robot. *Pick and place* |

**Sigue en C8.5**, el cuaderno de ciencia: por qué diez pasos buenos juntos pueden hacer un trabajo malo.
''')]
