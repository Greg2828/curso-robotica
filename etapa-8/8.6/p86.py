"""El cuaderno P8.6: reglas más una red que aprende solo la corrección, con la bandeja torcida. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun7 import COGIDAS
from comun8 import BANDEJA, BRAZO, HONDO, LLEGAR, PIEZAS, VIAJAR
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
montar_bandeja()
MIRADOR = posturas_para([330, -250, 220, -20])[0]            # desde aquí se ve bien la bandeja
GRANDES = [4, 5, 6, 7]                                       # las piezas de 50 a 65 mm: las finas se caen solas si la bandeja se tuerce mucho
print("Taller listo.")
'''

P = [md(r'''
# P8.6 · Justo lo que falta

**Etapa 8, tiene brazo. Cuaderno de práctica.** Va después de C8.5.

## Qué vas a hacer hoy

El programa de ayer funciona. Veinte de veinte. Pero hoy han traído una **bandeja vieja**, y está torcida. Las piezas llegan inclinadas, y las reglas no contaban con eso.

Hay tres salidas:

- Sentarte a escribir más reglas.
- Tirar las reglas y poner una red que lo aprenda todo desde cero.
- Dejar las reglas como están, y que una red aprenda **solo lo que les falta**.

Vamos a por la tercera. Se llama **política residual**, y es de las ideas más útiles de todo el curso:

1. Verás cuánto fallan las reglas cuando la bandeja se tuerce.
2. Pondrás detrás una red pequeña, que el primer día **no dice nada**.
3. La red practicará hasta saber qué corregir. Y la compararás con una que empieza sin reglas.
4. Le abrirás la cabeza: ¿qué ha descubierto?

Hay cinco «✏ Tu turno». Calcula dos horas. Hay dos celdas que tardan unos 2 minutos cada una en la Raspberry: es cuando practica.
'''), recuerda([
    ("¿Qué hace bien una máquina de estados, y qué hace mal?", "Hace siempre lo mismo. Para lo bueno y para lo malo (P8.5)."),
    ("¿Cómo busca la nube que se encoge?", "Prueba muchas, se queda con las mejores y vuelve a probar alrededor (P6.1). Hoy harás algo parecido con cada pieza."),
    ("Si solo sabes que ha salido mal, ¿sabes qué tenías que haber hecho?", "No. Por eso hay que probar (C5.1)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + COGIDAS + PIEZAS + BANDEJA + EXTRA + HONDO, True), md('''
## 2. Lo que ve la mano: está torcida

La mano ve la cara de delante de la pieza, como ayer. Si la pieza está inclinada, los puntos de arriba salen **corridos** respecto a los de abajo. ¿Cuánto? Es la pendiente de una recta, como en C3.1: por cada milímetro que subes, cuántos te vas hacia un lado.
'''), *turno('''
`np.polyfit(alturas, lados, 1)[0]` es la pendiente. Para pasarla a grados: `np.degrees(np.arctan(…))`, con esa pendiente dentro.
''', '''def inclinacion(alturas, lados):
    return ...

prueba = np.array([0.0, 10.0, 20.0]), np.array([5.0, 15.0, 25.0])
comprueba(limpio(respuesta_de(inclinacion, *prueba)) if hecho(inclinacion, *prueba) else Ellipsis, 45.0)
listo_1 = hecho(inclinacion, *prueba)

def circulo(puntos):
    """La circunferencia que mejor pasa por esos puntos (P8.5). Devuelve x, y, diámetro."""
    for vez in range(3):
        a, b, c = np.linalg.lstsq(np.column_stack([2 * puntos, np.ones(len(puntos))]), (puntos**2).sum(axis=1), rcond=None)[0]
        radio = np.sqrt(max(c + a**2 + b**2, 1))
        falla = np.abs(np.hypot(puntos[:, 0] - a, puntos[:, 1] - b) - radio)
        puntos = puntos[falla <= max(3, 2 * np.median(falla))]
    return a, b, 2 * radio

def lo_que_cree(caso, azar):
    """Pone la pieza y la mira. Devuelve cinco números: x, y, diámetro, y cuánto se inclina hacia delante y hacia la izquierda de la mano (grados)."""
    empezar_en(MIRADOR)
    poner_en_bandeja(*caso)
    puntos = lo_de_fuera(azar)
    puntos = puntos[(puntos[:, 2] > ALTO_BANDEJA + 30) & (puntos[:, 2] < ALTO_BANDEJA + 100)]              # ni la bandeja ni la tapa
    if len(puntos) < 30:
        return np.array([*ZONA, 57.0, 0.0, 0.0])
    torcida = np.array([inclinacion(puntos[:, 2], puntos[:, eje]) for eje in range(2)])
    alturas = puntos[:, 2:] - ALTO_BANDEJA - 65
    x, y, gordo = circulo(puntos[:, :2] - alturas * np.tan(np.radians(torcida)))                           # endereza los puntos antes de buscar el círculo
    return np.array([x, y, np.clip(gordo, 30, 70), *en_los_ejes_de_la_mano(x, y, torcida)])

def un_caso(azar, desde=10, hasta=20):
    """Una pieza cualquiera, en un sitio cualquiera, con la bandeja torcida hacia cualquier lado."""
    return int(azar.choice(GRANDES)), *(ZONA + azar.uniform(-60, 60, 2)), azar.uniform(desde, hasta), azar.uniform(-180, 180)

if listo_1:
    azar, falla = np.random.default_rng(86), []
    for vez in range(30):
        caso = un_caso(azar, 0, 20)
        cree = lo_que_cree(caso, azar)
        verdad = caso[3] * np.array([np.cos(np.radians(caso[4])), np.sin(np.radians(caso[4]))])
        falla.append(np.abs(cree[3:] - en_los_ejes_de_la_mano(cree[0], cree[1], verdad)))
    print(f"30 piezas torcidas. La inclinación, la ve con un error de {con_coma(np.mean(falla))} grados")
    azar = np.random.default_rng(4)
    fotos = []
    for torcida in [0, 10, 20]:
        empezar_en(MIRADOR)
        poner_en_bandeja(6, *ZONA, torcida, 60)
        fotos.append(foto())
    mediapy.show_images(fotos, titles=["plana", "10 grados", "20 grados"], width=300)''', [
    '''    return np.degrees(np.arctan(np.polyfit(alturas, lados, 1)[0]))'''],
    "`np.degrees(np.arctan(np.polyfit(alturas, lados, 1)[0]))`.",
    "La mano solo ve una cara, y aun así acierta la inclinación con 1 grado de error. Es la misma cuenta que hacías en C3.1 con una nube de puntos: buscar la recta.",
    titulo="Corridos"), md('''
¿Y qué hacen las reglas de ayer con esto? Van derechas, como siempre. Una pieza está bien cogida si ha subido y ha quedado **derecha**: si queda inclinada más de 8 grados, al dejarla en la mesa se caería.
'''), code('''def bien_cogida(sube, inclinada):
    return (sube > 90) & (inclinada < 8)

if listo_1:
    azar = np.random.default_rng(7)
    print("bandeja torcida     las reglas aciertan")
    for torcida in [0, 5, 10, 15, 20]:
        casos = [un_caso(azar, torcida, torcida) for vez in range(24)]
        creencias = [lo_que_cree(caso, azar) for caso in casos]
        aciertos = bien_cogida(*practicar(casos, creencias, np.zeros((24, 5))))
        print(f"{torcida:>8} grados {round(100 * aciertos.mean()):>17} de cada 100")'''), md('''
Hasta 10 grados, ni se enteran. A 15 empiezan a fallar, y a 20 fallan más de la mitad.

Y fíjate en **cómo** fallan. Casi nunca se les cae. La suben, pero torcida. El programa no ha hecho nada mal: ha hecho lo de siempre, y el mundo ha cambiado.
'''), md('''
## 3. Una red que empieza callada

Las reglas dicen dónde poner la mano. La red va a decir una **corrección** de cinco números, que se le **suma**:

- cuánto más hacia delante, hacia la izquierda y hacia arriba (milímetros);
- cuánto **cabecear** (inclinar la mano hacia delante) y cuánto **ladearla** (grados).

¿Y qué mira? Cuatro cosas, los **rasgos**: un 1 fijo, la inclinación hacia delante, la inclinación hacia la izquierda y lo gorda que es. Cuatro entradas y cinco salidas: 20 pesos. Es la red de C3.4.
'''), *turno('''
Multiplica la tabla de pesos por los rasgos: `pesos @ rasgos`. Luego se multiplica todo por 10, para que un peso de 1 sea una corrección de 10 milímetros o 10 grados: `10 * (pesos @ rasgos)`.
''', '''def la_red(pesos, rasgos):
    return ...

prueba = np.array([[1.0, 0.0], [0.0, 0.5]]), np.array([1.0, 2.0])
comprueba(numeros(respuesta_de(la_red, *prueba)) if hecho(la_red, *prueba) else Ellipsis, [10.0, 10.0])
listo_2 = listo_1 and hecho(la_red, *prueba)

def rasgos_de(cree):
    return np.array([1.0, cree[3] / 10, cree[4] / 10, (cree[2] - 57) / 10])

def corregir(pesos, creencias):
    """La corrección para cada pieza. Con un tope: nunca más de 30 milímetros ni de 30 grados."""
    return np.array([np.clip(la_red(pesos, rasgos_de(cree)), -30, 30) for cree in creencias])''', [
    '''    return 10 * (pesos @ rasgos)'''],
    "`10 * (pesos @ rasgos)`.",
    "Fíjate en el tope. Diga lo que diga la red, no puede mandar la mano a más de 3 centímetros de donde dicen las reglas. Si un día se vuelve loca, el daño es pequeño. En una fábrica, esa línea es la que te deja dormir.",
    titulo="Veinte pesos"), *turno('''
¿Con qué pesos empieza? Si empezara con números al azar, el primer día estropearía lo que ya funciona. Queremos que al principio **no corrija nada**: todo ceros, 5 filas y 4 columnas. `np.zeros((5, 4))`.
''', '''def pesos_del_primer_dia():
    return ...

comprueba([limpio(respuesta_de(pesos_del_primer_dia).sum()), pesos_del_primer_dia().shape == (5, 4)] if hecho(pesos_del_primer_dia) else Ellipsis, [0.0, True])
listo_3 = listo_2 and hecho(pesos_del_primer_dia)

def examen(pesos, semilla=860, cuantas=40, desde=10, hasta=20):
    """De cada 100 piezas nuevas en la bandeja torcida (entre esos grados), cuántas coge bien."""
    azar = np.random.default_rng(semilla)
    casos = [un_caso(azar, desde, hasta) for vez in range(cuantas)]
    creencias = [lo_que_cree(caso, azar) for caso in casos]
    return round(100 * bien_cogida(*practicar(casos, creencias, corregir(pesos, creencias))).mean())

if listo_3:
    azar = np.random.default_rng(1)
    print("Con la bandeja plana, donde las reglas ya iban bien:")
    print(f"   con la red del primer día: {examen(pesos_del_primer_dia(), desde=0, hasta=2)} de cada 100")
    for vez in range(3):
        print(f"   con una red de pesos al azar: {examen(azar.normal(size=(5, 4)), desde=0, hasta=2)} de cada 100")''', [
    '''    return np.zeros((5, 4))'''],
    "`np.zeros((5, 4))`.",
    """Con todo a ceros, 100 de 100: el primer día trabaja igual que las reglas, ni mejor ni peor. Con pesos al azar es una lotería: 100, 68, 90. Imagínate enchufar eso en una fábrica que ya funcionaba.

> **Para recordar:** la red residual empieza en cero. Así, desde el primer minuto, el robot trabaja al menos como ayer.""",
    titulo="Callada"), md('''
## 4. Practicar

Nadie sabe cuál es la corrección buena. Solo sabemos si la pieza ha subido, y cómo de derecha ha quedado. Así que hay que **probar**.

Y después, **imitarse a sí misma**. Con cada pieza prueba 24 correcciones distintas, mira las 5 que mejor han salido, y la red aprende a decir eso la próxima vez. La siguiente vuelta ya sale de un sitio mejor.
'''), *turno('''
La nota de cada intento: si ha subido más de 90 milímetros, 1 menos la parte que le toque por inclinada; si no, 0. Con 30 grados, nada:
`np.where(sube > 90, 1 - np.minimum(inclinada, 30) / 30, 0)`.
''', '''def nota(sube, inclinada):
    return ...

prueba = np.array([120.0, 120.0, 120.0, 10.0]), np.array([0.0, 15.0, 90.0, 0.0])
comprueba(numeros(respuesta_de(nota, *prueba)) if hecho(nota, *prueba) else Ellipsis, [1.0, 0.5, 0.0, 0.0])
listo_4 = listo_3 and hecho(nota, *prueba)

def imitar(vistos, buenos):
    """Los pesos que mejor imitan esas correcciones: mínimos cuadrados con freno (C3.5), para que donde no ha practicado siga callada."""
    return np.linalg.solve(vistos.T @ vistos + 0.3 * np.eye(vistos.shape[1]), vistos.T @ buenos / 10).T

def aprender(semilla, pesos, corrige=corregir, rasgos=rasgos_de, alcance=8.0, vueltas=4):
    """En cada vuelta, 10 piezas, y 24 intentos con cada una: lo que dice la red, más un poco de azar. Son 240 intentos.
    De cada pieza se queda con los 5 mejores. Y la red aprende a imitarlos."""
    azar, vistos, buenos, notas = np.random.default_rng(semilla), [], [], []
    for vuelta in range(vueltas):
        casos = [un_caso(azar) for vez in range(10)]
        creencias = [lo_que_cree(caso, azar) for caso in casos]
        dice = corrige(pesos, creencias)
        pruebas = dice[:, None] + alcance * 0.8**vuelta * azar.normal(size=(10, 24, 5))
        sube, inclinada = practicar([caso for caso in casos for vez in range(24)], [cree for cree in creencias for vez in range(24)], pruebas.reshape(240, 5))
        suyas = nota(sube, inclinada).reshape(10, 24)
        for pieza in range(10):
            vistos.append(rasgos(creencias[pieza]))
            buenos.append(pruebas[pieza, np.argsort(-suyas[pieza])[:5]].mean(axis=0))
        pesos = imitar(np.array(vistos), np.array(buenos))
        notas.append(suyas.mean())
        print(f"   vuelta {vuelta + 1}: nota media {con_coma(notas[-1], 2)}")
    return pesos, notas

if listo_4:
    empieza = time.time()
    print("Reglas más red:")
    PESOS, notas = aprender(1, pesos_del_primer_dia())
    print(f"Ha tardado {con_coma((time.time() - empieza) / 60)} minutos. En el examen, {examen(PESOS)} de cada 100")''', [
    '''    return np.where(sube > 90, 1 - np.minimum(inclinada, 30) / 30, 0)'''],
    "`np.where(sube > 90, 1 - np.minimum(inclinada, 30) / 30, 0)`.",
    """La nota sube desde la primera vuelta, y con 4 le basta. Casi mil intentos, en dos minutos.

Fíjate en qué ha pasado aquí, porque es una idea grande. Nadie le ha enseñado la corrección buena. Ha probado, ha visto cuáles de **sus propias** pruebas salían mejor, y se ha imitado a sí misma. En la etapa 10 imitará a una persona, con la misma cuenta.

También lo probamos con la nube de P6.1, buscando los 20 pesos de golpe. Con una semilla llegaba a 100, y con otra se quedaba en 83. Así es más fiable, porque aprovecha lo que ha visto en **cada pieza**.""",
    titulo="Subida y derecha"), md('''
Las dos juntas, con la misma pieza y la misma bandeja: a la izquierda, solo las reglas; a la derecha, con la red.
'''), code('''def ver(caso, correccion, cree):
    """Hace un intento y lo filma."""
    vistas = []
    empezar_en(MIRADOR)
    poner_en_bandeja(*caso)
    antes, cerca, cogida, arriba = camino_de_coger(cree, correccion)
    ir(antes, segundos=0.8, vistas=vistas)
    ir(cerca, segundos=0.5, vistas=vistas)
    ir(cogida, segundos=0.4, vistas=vistas)
    ir(dedos=postura_para(cree[2])[:16], segundos=0.5, vistas=vistas)
    ir(arriba, segundos=0.8, vistas=vistas)
    ir(segundos=0.5, vistas=vistas)
    donde, inclinada = la_pieza(caso[0])
    return vistas, donde[2] - 60 - ALTO_BANDEJA, inclinada

if listo_4:
    azar = np.random.default_rng(860)
    while True:                                              # una de las que las reglas no saben coger
        caso = un_caso(azar, 16, 20)
        cree = lo_que_cree(caso, azar)
        sola, sube_1, inclinada_1 = ver(caso, np.zeros(5), cree)
        con_red, sube_2, inclinada_2 = ver(caso, corregir(PESOS, [cree])[0], cree)
        if not bien_cogida(sube_1, inclinada_1) and bien_cogida(sube_2, inclinada_2):
            break
    print(f"Solo reglas: la sube {round(max(sube_1, 0))} mm y queda inclinada {round(inclinada_1)} grados. Con la red: {round(sube_2)} mm y {round(inclinada_2)} grados")
    mediapy.show_videos({"solo las reglas": sola, "reglas más red": con_red}, fps=12, width=380)'''), md('''
**Buen sitio para parar.**
'''), md('''
## 5. ¿Y sin reglas?

Si la red aprende tan bien, ¿para qué queremos las reglas? Vamos a quitarlas. La mano va siempre al centro de la zona, como si la pieza fuera mediana y estuviera justo ahí, y la red tiene que corregirlo **todo**. Le damos dos rasgos más, para que sepa dónde está la pieza. Y practica lo mismo: los mismos 960 intentos.
'''), code('''CENTRO = np.array([*ZONA, 57.0, 0.0, 0.0])

def seis_rasgos(cree):
    return np.array([*rasgos_de(cree), *en_los_ejes_de_la_mano(*ZONA, cree[:2] - ZONA) / 10])                 # también dónde está la pieza

def corregir_todo(pesos, creencias):
    """Sin reglas, y sin tope pequeño, porque tiene que llegar lejos."""
    return np.array([np.clip(la_red(pesos, seis_rasgos(cree)), [-90, -90, -30, -30, -30], [90, 90, 30, 30, 30]) for cree in creencias])

def practicar_sin_reglas(casos, creencias, correcciones):
    return practicar_con_reglas(casos, [np.array([*ZONA, cree[2], 0.0, 0.0]) for cree in creencias], correcciones)

if listo_4:
    practicar_con_reglas = practicar
    practicar = practicar_sin_reglas                         # la mano va siempre al centro de la zona
    print("Sin reglas:")
    pesos_sola, notas_sola = aprender(1, np.zeros((5, 6)), corregir_todo, seis_rasgos, alcance=np.array([30, 30, 8, 8, 8]))
    azar = np.random.default_rng(860)
    casos = [un_caso(azar) for vez in range(40)]
    creencias = [lo_que_cree(caso, azar) for caso in casos]
    sola = round(100 * bien_cogida(*practicar(casos, creencias, corregir_todo(pesos_sola, creencias))).mean())
    practicar = practicar_con_reglas
    print(f"En el examen: {sola} de cada 100")
    plt.figure(figsize=(8, 3))
    plt.plot(range(1, 5), notas, "o-", color=VERDE, linewidth=3, label="reglas más red")
    plt.plot(range(1, 5), notas_sola, "o-", color=ROJO, linewidth=3, label="red sin reglas")
    plt.xlabel("vuelta")
    plt.ylabel("nota media")
    plt.ylim(0, 1)
    plt.legend(fontsize=8)
    plt.show()'''), md('''
Con los mismos intentos, la red sin reglas coge **60 de cada 100**. Es justo lo que cogían las reglas sin haber practicado nada. Y mira de dónde sale: su primera vuelta es malísima, porque gasta casi todos los intentos en averiguar algo que las reglas ya sabían, que hay que ir a donde está la pieza.

Con muchos más intentos también llegaría. Pero en un robot de verdad cada intento cuesta unos segundos, y alguna pieza rota. Mil son una mañana. Cien mil, un mes.
'''), md('''
## 6. La mente del robot

Veinte números. Caben en una tabla. Cada fila es una cosa que la red puede corregir; cada columna, una cosa que mira.
'''), code('''if listo_4:
    plt.figure(figsize=(7, 3.4))
    plt.imshow(PESOS, cmap="RdBu", vmin=-1.2, vmax=1.2, aspect="auto")
    plt.xticks(range(4), ["siempre", "se inclina\\nhacia delante", "se inclina\\na la izquierda", "es gorda"], fontsize=9)
    plt.yticks(range(5), ["más adelante", "más a la izquierda", "más arriba", "cabecear", "ladear"], fontsize=9)
    for fila in range(5):
        for columna in range(4):
            plt.text(columna, fila, con_coma(PESOS[fila, columna], 2), ha="center", va="center", fontsize=9)
    plt.grid(False)
    plt.show()'''), *turno('''
¿De verdad usa la inclinación? Tápasela. Queremos los mismos pesos, pero con las columnas 1 y 2 a cero. Multiplica la tabla por `[1, 0, 0, 1]`: cada número tapa o deja su columna. `pesos * np.array([1, 0, 0, 1])`.
''', '''def tapar_inclinacion(pesos):
    return ...

prueba = np.array([[1.0, 2.0, 3.0, 4.0]])
comprueba(numeros(respuesta_de(tapar_inclinacion, prueba)[0]) if hecho(tapar_inclinacion, prueba) else Ellipsis, [1.0, 0.0, 0.0, 4.0])
listo = listo_4 and hecho(tapar_inclinacion, prueba)
if listo:
    print(f"La red entera:                 {examen(PESOS)} de cada 100")
    print(f"Sin ver la inclinación:        {examen(tapar_inclinacion(PESOS))} de cada 100")
    print(f"Las reglas solas:              {examen(pesos_del_primer_dia())} de cada 100")''', [
    '''    return pesos * np.array([1, 0, 0, 1])'''],
    "`pesos * np.array([1, 0, 0, 1])`.",
    """Mira los dos números más fuertes de la tabla que dependen de la inclinación. Léelos en voz alta:

- Si la pieza se inclina hacia **delante**, **cabecea** hacia delante.
- Si se inclina hacia la **izquierda**, **ladéate** hacia la izquierda. (Sale negativo porque el ladeo se cuenta hacia el otro lado.)

O sea: «pon la mano como está la pieza». Es lo que harías tú. Nadie se lo ha dicho, y ahí está, escrito en veinte números.

Los de la primera columna son otra cosa: correcciones que hace **siempre**, esté como esté la bandeja. Son pequeños defectos de nuestras reglas, que ha arreglado de paso.

Y al taparle la inclinación, se queda como si no hubiera practicado. Es la prueba de que la usa de verdad.""",
    titulo="Taparle un ojo"), md('''
## 7. Dónde está el aprendizaje

En `PESOS`: veinte números que empezaron a cero. Todo lo demás sigue siendo el programa de ayer.

Fíjate en el reparto. Lo que sabemos hacer y es siempre igual, lo ponen las **reglas**: ir, cerrar, subir. Lo que es difícil de escribir, lo pone la **experiencia**. Ninguna de las dos lo habría hecho sola.

**Con una persona.** Nadie te enseña a conducir desde cero cada vez que cambias de coche. Traes las reglas puestas, y en diez minutos tu pie aprende **la diferencia**: este embrague va más duro. Eso es una política residual.

**Dónde falla la comparación.** Tú notas la diferencia y la corriges en marcha. Nuestra red practica 960 veces antes de salir, y luego ya no aprende más.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Empezar sin estropear lo que hay | En 10.7 y 15.4, al mejorar un robot que ya trabaja |
| Un tope a lo que puede corregir | En la etapa 14, donde un error se paga |
| Reglas, imitación o refuerzo: comparar | En 13.3 |
'''), md('''
## 8. Hito 8.6

**Supera a las reglas donde fallan, y no las estropea donde aciertan.** Sesenta piezas nuevas con la bandeja muy torcida, y las mismas para los dos programas. La red tiene que llegar a 90 de cada 100, y sacarle a las reglas 15 o más. Y luego, veinte con la bandeja **plana**: ahí no puede bajar de 95.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 6")
    fallos = 1
else:
    azar = np.random.default_rng(8600)
    casos = [un_caso(azar, 12, 20) for vez in range(60)]
    creencias = [lo_que_cree(caso, azar) for caso in casos]
    reglas = round(100 * bien_cogida(*practicar(casos, creencias, np.zeros((60, 5)))).mean())
    con_red = round(100 * bien_cogida(*practicar(casos, creencias, corregir(PESOS, creencias))).mean())
    planas = [un_caso(azar, 0, 2) for vez in range(20)]
    creencias = [lo_que_cree(caso, azar) for caso in planas]
    en_plano = round(100 * bien_cogida(*practicar(planas, creencias, corregir(PESOS, creencias))).mean())
    print(f"Bandeja muy torcida: las reglas, {reglas} de cada 100. Con la red, {con_red} (hacen falta 90, y 15 más que las reglas)", "" if con_red >= max(90, reglas + 15) else "  ← mal")
    print(f"Bandeja plana: con la red, {en_plano} de cada 100 (hacen falta 95)", "" if en_plano >= 95 else "  ← mal")
    fallos = int(con_red < max(90, reglas + 15)) + int(en_plano < 95)

if fallos == 0:
    print("HITO 8.6 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `[caso for caso in casos for vez in range(24)]` | Cada pieza, repetida 24 veces seguidas |
| `practicar = practicar_sin_reglas` | Cambia por un rato lo que significa `practicar`. Luego se deja como estaba |
| `dice[:, None] + …` | A lo que dice la red para cada pieza, le suma 24 azares distintos |
'''), md('''
## 9. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `poner_en_bandeja(cual, x, y, torcida, hacia)` | La bandeja, inclinada, y la pieza encima |
| `camino_de_coger(cree, correccion)` | Las reglas de ayer, más la corrección. Cuatro posturas |
| `practicar(casos, creencias, correcciones)` | Muchos intentos a la vez. Dice cuánto ha subido cada pieza y lo inclinada que ha quedado |

**Una trampa que hay que decir.** En la práctica, cada intento empieza con el brazo ya cerca de la pieza, y acaba al subirla. No la lleva a la marca. Lo que decide si sale bien pasa en ese rato, y así caben muchos más intentos.

## 10. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El primer día sale peor que las reglas | Los pesos no empiezan a cero |
| La nota no sube | Repasa `nota`: la inclinación tiene que **restar** |
| Aprende, pero el hito se queda corto | Dale más vueltas, desde donde está: `PESOS, notas = aprender(2, PESOS, alcance=5.0)` |

## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Residuo | Lo que queda por explicar o por arreglar, después de lo que ya haces |
| Política residual | Una red que se suma a un programa y solo aprende la corrección |
| Rasgos | Los números que se le dan a una red para que decida |

**Sigue en C8.6**, el cuaderno de ciencia: por qué es más fácil aprender lo que falta que aprenderlo todo.
''')]
