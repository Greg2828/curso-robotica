"""El cuaderno P6.8: abrir la red con memoria de 6.4 con lesiones, y predecir cuál hará daño sin cortar nada. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import A_LA_VEZ
from comun6 import PALMA, RECUERDA, SOPESAR, VARIADAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def contesta(red, miradas, borrar=None):
    """Lo que dice la red después de la última mirada: el peso y el roce, en desviaciones."""
    with torch.no_grad():
        return red(miradas, borrar)[:, -1].numpy()

def en_veces(dice, columna):
    """Cuántas veces se equivoca, de media (P6.4). La columna 0 es el peso, y la 1, el roce."""
    return np.exp(np.abs(dice[:, columna] - examen_dice[:, columna].numpy()).mean() * reparto[columna])

def cuesta_de(red, miradas, columna):
    """Cuánto cambiaría la respuesta final si cada número de la entrada subiera un pelín. Es la derivada de C1.1, una por cada número: cubos x 14 x 24."""
    entrada = miradas.clone().requires_grad_(True)
    cuesta, = torch.autograd.grad(red(entrada)[:, -1, columna].sum(), entrada)
    return cuesta.numpy()

print("Taller listo.")
'''

P = [md(r'''
# P6.8 · Taparle un sentido

**Etapa 6, sujeta. Cuaderno de práctica.** Va después de C6.6. (P6.7 es opcional.)

## Qué vas a hacer hoy

En P6.4 la mano sopesaba un cubo y decía cuánto pesa y cuánto resbala. Tiene tres sentidos y una memoria. ¿En cuál se apoya?

Preguntárselo no sirve: son mil y pico números que no hablan. Hoy vas a abrirla de dos maneras:

1. **Cortando.** Le tapas un sentido, y ves qué deja de saber. Le borras la memoria a mitad, y lo mismo.
2. **Sin cortar.** Calculas, mirando cómo está hecha, qué corte le haría más daño. Y luego compruebas si tenías razón.

Lo segundo es lo que hace un buen médico. Si aciertas antes de abrir, es que entiendes al paciente. Al final habrá diez pacientes, cada uno con su historia.

Hay tres «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es una lesión, en una red?", "Apagar una parte y ver qué deja de saber hacer (P3.10)."),
    ("¿Dónde está el peso del cubo?", "En ninguna mirada: está entre las miradas (P6.4)."),
    ("¿Qué dice una derivada?", "Cuánto cambia una cosa cuando otra cambia un poco (C1.1)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + PALMA + VARIADAS + SOPESAR + RECUERDA + A_LA_VEZ + EXTRA, True), md('''
## 2. La paciente

Primero, la experiencia: 1400 cubos sopesados. Con 1200 aprende, y los 200 últimos son para examinarla. Tarda un minuto largo.

Los números entran **en desviaciones**, como en 3.2: 0 quiere decir «lo normal en esa mirada».
'''), code('''empieza, azar = time.time(), np.random.default_rng(68)
pesos, roces = cubos_variados(azar, 1400)
crudas = sopesar_muchos(pesos, roces, 6800)
verdad = np.log(np.stack([pesos, roces], axis=1))
reparto = verdad[:1200].std(axis=0)
miradas = torch.tensor((crudas - crudas[:1200].mean(axis=0)) / (crudas[:1200].std(axis=0) + 0.05), dtype=torch.float32)
respuestas = torch.tensor((verdad - verdad[:1200].mean(axis=0)) / reparto, dtype=torch.float32)
practica, practica_dice, examen, examen_dice = miradas[:1200], respuestas[:1200], miradas[1200:], respuestas[1200:]
paciente = criar(practica, practica_dice, 1)
print(f"{round(time.time() - empieza)} segundos. Con todos sus sentidos se equivoca {con_coma(en_veces(contesta(paciente, examen), 0), 2)} veces en el peso y {con_coma(en_veces(contesta(paciente, examen), 1), 2)} en el roce")'''), md('''
## 3. Cortar

Tapar un sentido no es ponerlo a cero grados o a cero newtons: eso también es una noticia, y rara. Es ponerlo en **lo normal**, que no dice nada ni a favor ni en contra. Como los números están en desviaciones, lo normal es 0.
'''), *turno('''
Pon a 0 las columnas de ese sentido, en todos los cubos y todas las miradas: `tapadas[:, :, columnas] = 0`. Trabaja sobre la copia, que ya está hecha.
''', '''def tapar(entrada, columnas):
    tapadas = entrada.clone()
    ...
    return tapadas

comprueba(numeros(tapar(torch.ones(1, 2, 3), [0, 2]).numpy()), [[[0.0, 1.0, 0.0], [0.0, 1.0, 0.0]]])
listo_1 = bool((tapar(torch.ones(1, 2, 3), [0, 2])[:, :, 0] == 0).all())
if listo_1:
    print("Se equivoca…                 en el peso     en el roce")
    for nombre, columnas in [("con todo", []), *((f"sin {sentido}", columnas) for sentido, columnas in SENTIDOS.items())]:
        dice = contesta(paciente, tapar(examen, columnas) if columnas else examen)
        print(f"   {nombre:<20} {con_coma(en_veces(dice, 0), 2):>10} veces {con_coma(en_veces(dice, 1), 2):>9} veces")
    print(f"   {'sin saber nada':<20} {con_coma(en_veces(np.zeros((200, 2)), 0), 2):>10} veces {con_coma(en_veces(np.zeros((200, 2)), 1), 2):>9} veces")''', [
    '''    tapadas[:, :, columnas] = 0'''],
    "`tapadas[:, :, columnas] = 0`.",
    "Sin los **motores** el peso se le va del todo: unas 2,5 veces, peor que si no supiera nada. Sin el **ojo**, lo que más pierde es el roce. Y sin la **piel** casi no se entera. ¿Y cómo puede ser peor que no saber nada? Porque no sabe que le falta algo. Sigue contestando con la misma seguridad, con dos sentidos que hablan y uno que dice siempre «todo normal».",
    titulo="Tapar un sentido"), md('''
## 4. Borrarle la memoria

Otro corte, más raro. Le dejamos los tres sentidos. Pero en mitad del meneo, después de una mirada, le **vaciamos** los 32 números de la memoria. Sigue mirando y apuntando desde ahí, y contesta al final.

¿Cuándo le duele más? Apuesta antes de pulsar ▶: ¿al principio, a la mitad o al final?
'''), code('''if listo_1:
    danos = np.array([[en_veces(contesta(paciente, examen, borrar), columna) for columna in (0, 1)] for borrar in range(1, 14)])
    plt.figure(figsize=(8, 3))
    for columna, nombre, color in [(0, "el peso", AZUL), (1, "el roce", VERDE)]:
        plt.plot(range(1, 14), danos[:, columna], "o-", color=color, label=nombre)
        plt.axhline(en_veces(contesta(paciente, examen), columna), color=color, linestyle="--", linewidth=1)
    plt.xlabel("después de qué mirada se la borramos")
    plt.ylabel("veces que se equivoca al final")
    plt.legend()
    plt.show()
    for borrar in [1, 4, 7, 10, 13]:
        print(f"borrada después de la mirada {borrar:>2}: se equivoca {con_coma(danos[borrar - 1, 0], 2)} en el peso y {con_coma(danos[borrar - 1, 1], 2)} en el roce")'''), md('''
Borrarla al principio, después de la primera mirada, no le hace casi nada: le quedan otras doce para enterarse. Cuanto más tarde, peor, porque lo bueno ya ha pasado.

Y mira la verde. Borrada a la mitad se equivoca 2,1 veces en el roce: **peor** que borrada al final, y peor que quien no sabe nada (1,78). Al vaciarle la memoria se cree que está empezando a menear. Ve un cubo a mitad de camino y lo lee como si fuera el primer instante. Olvidar es malo. No saber que has olvidado es peor.

> **Para recordar:** borrar la memoria no duele cuando se borra, sino por lo que ya no se puede volver a mirar.

**Buen sitio para parar.**
'''), md('''
## 5. Sin cortar

Cortar tiene un problema: hay que cortar. En un robot que está trabajando, no puedes ir tapándole cosas a ver si se le cae la pieza. ¿Se puede **saber antes**?

Se puede. Para cada número que entra, hay que mirar dos cosas:

- **la cuesta**: si ese número cambiara un pelín, cuánto cambiaría la respuesta. La calcula PyTorch solo, con la regla de la cadena de C3.4;
- **cuánto se aparta de lo normal** en este cubo.

Si un número importa mucho pero hoy está en lo normal, taparlo no cambia nada. Si se aparta mucho pero no le importa a nadie, tampoco. Hace falta lo uno **por** lo otro. La suma, en todas las columnas y miradas de un sentido, es cuánto se está apoyando en él.
'''), *turno('''
`cuesta` y `entrada` son tablas de cubos × 14 × 24. Multiplícalas, quédate con las columnas del sentido y suma las miradas y las columnas: `(cuesta * entrada)[:, :, columnas].sum(axis=(1, 2))`. Sale un número por cubo.
''', '''def apoyo(cuesta, entrada, columnas):
    return ...

prueba = np.array([[[2.0, 1.0], [0.0, 1.0]]]), np.array([[[3.0, 5.0], [9.0, 5.0]]]), [0]
comprueba(numeros(respuesta_de(apoyo, *prueba)) if hecho(apoyo, *prueba) else Ellipsis, [6.0])
listo_2 = listo_1 and hecho(apoyo, *prueba)
if listo_2:
    cuesta, sano = cuesta_de(paciente, examen, 0), contesta(paciente, examen)[:, 0]
    fig, cuadros = plt.subplots(1, 3, figsize=(12, 3.2))
    for cuadro, (sentido, columnas), color in zip(cuadros, SENTIDOS.items(), [AZUL, VERDE, ROJO]):
        predicho, cambia = apoyo(cuesta, examen.numpy(), columnas), sano - contesta(paciente, tapar(examen, columnas))[:, 0]
        cuadro.plot(predicho, cambia, "o", color=color, markersize=3)
        cuadro.plot([-3, 3], [-3, 3], color=GRIS, linewidth=1)
        cuadro.set_title(f"{sentido}: van juntos {con_coma(np.corrcoef(predicho, cambia)[0, 1], 2)}", fontsize=10)
        cuadro.set_xlabel("lo que predices")
    cuadros[0].set_ylabel("lo que cambia al cortar")
    plt.show()''', [
    '''    return (cuesta * entrada)[:, :, columnas].sum(axis=(1, 2))'''],
    "`(cuesta * entrada)[:, :, columnas].sum(axis=(1, 2))`.",
    "Cada punto es un cubo. Si la predicción fuera perfecta, estarían todos en la raya. Con la piel casi lo están: van juntos cerca de 0,8. Con los motores, no: no llega a 0,4. La cuesta solo ve lo que hay **al lado** (C1.1), y tapar los motores es un salto enorme: allí la red ya se ha doblado. O sea, que cubo a cubo te da una idea, y no una cifra. Pero fíjate en el **tamaño** de cada nube: la de los motores es, de largo, la más grande. Para saber en qué sentido se apoya más, eso basta. Vamos a comprobarlo.",
    titulo="En qué se apoya"), md('''
## 6. En cada instante

Con esa misma cuenta se puede ver algo que cortando no se ve: en qué se apoya **en cada mirada**. En vez de sumar las 14, las dejamos separadas.
'''), code('''if listo_2:
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 2.4))
    for cuadro, columna, nombre in zip(cuadros, (0, 1), ["para decir el peso", "para decir el roce"]):
        por_mirada = cuesta_de(paciente, examen, columna) * examen.numpy()
        mapa = np.array([np.sqrt((por_mirada[:, :, columnas].sum(axis=2) ** 2).mean(axis=0)) for columnas in SENTIDOS.values()])
        dibujo = cuadro.imshow(mapa, cmap="Blues", aspect="auto", vmin=0)
        cuadro.set_yticks(range(3), SENTIDOS)
        cuadro.set_xticks(range(14), range(1, 15))
        cuadro.set_xlabel("mirada")
        cuadro.set_title(nombre, fontsize=10)
        cuadro.grid(False)
        plt.colorbar(dibujo, ax=cuadro)
        print(f"{nombre}: donde más se apoya es en " + " y ".join(f"{list(SENTIDOS)[fila]}, mirada {mirada + 1}" for fila, mirada in [np.unravel_index(n, mapa.shape) for n in np.argsort(-mapa.flatten())[:2]]))
    plt.show()'''), md('''
Lo más fuerte pasa en las **cuatro primeras miradas**: es la primera inclinación, cuando el cubo carga por primera vez contra los dedos. Para el peso, sobre todo los motores, y luego los sigue consultando. Para el roce, primero mira dónde está el cubo, luego nota los dedos, y al final vuelve un poco al ojo: ¿se ha movido de sitio?

Compáralo con el dibujo del apartado 4. Cortando, veías que borrarle la memoria después de la mirada 4 duele cada vez más. Aquí ves **por qué**: es que ya no va a volver a mirar con tanta atención.
'''), md('''
## 7. Lo que ve la mano

¿Cuándo se fía de su **ojo**? Vamos a separar los 200 cubos según lo que el ojo ha visto moverse el azul: los que se han quedado quietos y los que se han paseado.
'''), code('''if listo_2:
    paseo = np.linalg.norm(np.diff(crudas[1200:, :13, :2], axis=1), axis=2).sum(axis=1)                 # píxeles que se ha movido en total
    cuesta_roce = cuesta_de(paciente, examen, 1)
    print("El cubo, visto por el ojo…       se apoya en el ojo     en los motores     en la piel")
    for nombre, cuales in [("casi quieto", paseo < np.quantile(paseo, 0.33)), ("se mueve algo", (paseo >= np.quantile(paseo, 0.33)) & (paseo < np.quantile(paseo, 0.67))), ("se pasea", paseo >= np.quantile(paseo, 0.67))]:
        fuerzas = [np.abs(apoyo(cuesta_roce, examen.numpy(), columnas))[cuales].mean() for columnas in SENTIDOS.values()]
        print(f"   {nombre:<15} ({round(paseo[cuales].mean()):>3} píxeles) {con_coma(fuerzas[0], 2):>12} {con_coma(fuerzas[1], 2):>18} {con_coma(fuerzas[2], 2):>14}")'''), md('''
Es lo más bonito del cuaderno. Cuando el cubo casi no se mueve, el ojo no le sirve, y se apoya en él muy poco: menos de 0,1. Cuando el cubo se pasea por la palma, el ojo pasa a ser el **primero**, con casi 0,4, por delante de los motores.

Nadie se lo ha enseñado. No hay ninguna línea que diga «si se mueve, fíate del ojo». Lo ha sacado de 1200 cubos: el ojo habla cuando tiene algo que decir, y ella ha aprendido a escucharlo entonces. En C4.6 tuviste que escribir tú esa regla.
'''), md('''
## 8. La mente del robot: diez infancias

Hasta aquí, una paciente. ¿Son todas las manos iguales por dentro? Vamos a criar diez, con el mismo cuerpo, los mismos cubos y la misma red. Solo cambia **cómo estaban sus sentidos** mientras aprendían: una creció con el ojo empañado; otra, con los motores holgados; otra, con la piel dormida.

Después les devolvemos a todas unos sentidos perfectos, y les preguntamos por el **roce**. ¿En qué sentido se apoya cada una? Tienes que decirlo **antes** de cortar.
'''), *turno('''
`apoyos` es un diccionario: a cada sentido, su número. Queremos el **nombre** del mayor: `max(apoyos, key=apoyos.get)`.
''', '''def el_que_mas(apoyos):
    return ...

prueba = {"el ojo": 0.2, "los motores": 0.9, "la piel": 0.4},
comprueba(respuesta_de(el_que_mas, *prueba), "los motores")
listo = listo_2 and respuesta_de(el_que_mas, *prueba) == "los motores"
INFANCIAS = [(0, 0, 0), (0, 3, 0), (3, 0, 0), (3, 3, 0), (0, 2, 0), (0, 3, 1), (2, 0, 1), (2, 3, 0), (0, 1.5, 3), (3, 1, 0)]

def predecir_y_cortar(red):
    """Primero dice en qué sentido se apoya más, sin tapar nada. Luego los tapa uno a uno y mira cuál le cambia más la respuesta."""
    cuesta, sano = cuesta_de(red, examen, 1), contesta(red, examen)[:, 1]
    apoyos = {sentido: float(np.median(np.abs(apoyo(cuesta, examen.numpy(), columnas)))) for sentido, columnas in SENTIDOS.items()}
    cortes = {sentido: float(np.median(np.abs(contesta(red, tapar(examen, columnas))[:, 1] - sano))) for sentido, columnas in SENTIDOS.items()}
    return apoyos, cortes

def diez_manos(semilla):
    return a_la_vez(criar, [(practica, practica_dice, semilla + n, infancia) for n, infancia in enumerate(INFANCIAS)])

if listo:
    empieza = time.time()
    aciertos = 0
    print("de pequeña tenía estropeado…     predices       al cortar, la peor   ¿aciertas?")
    for infancia, red in zip(INFANCIAS, diez_manos(100)):
        apoyos, cortes = predecir_y_cortar(red)
        digo, es = el_que_mas(apoyos), max(cortes, key=cortes.get)
        aciertos += digo == es
        mal = " y ".join(sentido for sentido, cuanto in zip(SENTIDOS, infancia) if cuanto >= 1) or "nada"
        print(f"   {mal:<28} {digo:<14} {es:<14}", "sí" if digo == es else "no")
    print(f"Aciertas {aciertos} de 10, en {round(time.time() - empieza)} segundos")''', [
    '''    return max(apoyos, key=apoyos.get)'''],
    "`max(apoyos, key=apoyos.get)`.",
    "Lee la primera columna y la última. Las que tuvieron los **motores** holgados de pequeñas se apoyan en el ojo. Las que tuvieron el **ojo** empañado, en los motores. Y las que tuvieron mal los dos, casi siempre en la piel, a la que las demás casi no hacen caso. Tú lo has dicho **antes** de cortar, y aciertas ocho o nueve de cada diez. Falla cuando dos sentidos están casi empatados, y tiene su lógica: ahí ni la propia red lo tiene claro. (Con la media en vez de la mediana acertaba menos. En 80 manos de prueba, 69 contra 75: unos pocos cubos raros mandaban sobre todos los demás.)",
    titulo="Antes de cortar"), md('''
## 9. Dónde está el aprendizaje

Las diez manos tienen la misma forma y han visto los mismos cubos. Y ahora, las diez tienen los sentidos perfectos. Por dentro no son iguales: cada una se apoya en lo que le funcionó de pequeña, aunque ahora tenga algo mejor.

¿Y se nota por fuera? Depende de lo que les preguntes. Al decir el **roce**, se parecen bastante. Al decir el **peso**, no. Las que tuvieron los motores holgados se equivocan entre 1,8 y 1,9 veces, como quien no sabe nada (1,87), y las otras, menos de 1,5. (Medido aparte, con treinta manos.) El peso está ahí, en los motores que les hemos devuelto, y no saben leerlo.

Lo que se aprende depende de **con qué** se aprende. Y arreglar un sentido no te da lo que no aprendiste con él.

**Con una persona.** En 1861, Paul Broca atendió a un hombre que entendía todo y solo sabía decir «tan». Al morir, le encontró una lesión en un sitio muy concreto del lado izquierdo del cerebro. Así empezó a saberse qué hace cada parte: por lo que falta cuando se rompe. Y también se sabe lo de las infancias. En las personas ciegas desde niñas, la zona del cerebro que en los demás ve se dedica a otras cosas, como leer con los dedos.

**Dónde falla la comparación.** A nuestra paciente la podemos cortar, medir y dejar como estaba, mil veces. Con las personas solo se aprende de lo que ya ha pasado.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Decir en qué se apoya sin cortar | En la etapa 10, con redes que miran y hablan |
| Las mismas manos, con infancias distintas | En la etapa 13, antes de pasar al robot de verdad |
| Saber qué pasa si se avería un sensor | En la etapa 16: es lo primero que pregunta un cliente |
'''), md('''
## 10. Hito 6.8

**Predecir antes de cortar.** Diez manos nuevas, con las mismas diez infancias y otra suerte. Tu predicción tiene que acertar **8 de 10**. Y para que no valga cualquier cosa, tiene que acertar más que decir siempre lo mismo.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3, 5 y 8")
    fallos = 1
else:
    digo, es = [], []
    for red in diez_manos(6800):
        apoyos, cortes = predecir_y_cortar(red)
        digo.append(el_que_mas(apoyos))
        es.append(max(cortes, key=cortes.get))
    aciertos = sum(a == b for a, b in zip(digo, es))
    siempre = max(es.count(sentido) for sentido in SENTIDOS)
    print("Al cortar, hace más daño:", ", ".join(f"{sentido}, {es.count(sentido)} veces" for sentido in SENTIDOS))
    print(f"Tus predicciones aciertan {aciertos} de 10 (hacen falta 8)", "" if aciertos >= 8 else "  ← mal")
    print(f"Decir siempre lo mismo acertaría {siempre}", "" if aciertos > siempre else "  ← mal: hay que superarlo")
    fallos = fallos + (aciertos < 8) + (aciertos <= siempre)

if fallos == 0:
    print("HITO 6.8 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `requires_grad_(True)` | Le pide a PyTorch que calcule cuestas también respecto a la **entrada**, no solo respecto a los pesos |
| `np.sqrt((... ** 2).mean())` | El tamaño típico, sin que se anulen los de un signo con los del otro |
| `np.median(np.abs(...))` | El cubo de en medio: la mitad cambia más y la mitad menos. Así, cuatro cubos raros no deciden por los otros 196 |
| `max(apoyos, key=apoyos.get)` | De un diccionario, la clave que tiene el mayor valor |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `Memoriosa` | La red de P6.4, con la opción de borrarle la memoria a mitad |
| `criar(miradas, respuestas, semilla, estropeado)` | La entrena con los sentidos estropeados que le digas |
| `cuesta_de(red, miradas, columna)` | La cuesta de la respuesta final respecto a cada número de entrada |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Tapar no cambia nada | `tapar` tiene que cambiar `tapadas`, no `entrada` |
| Predices siempre los motores | En `apoyo`, ¿has multiplicado por `entrada`, y no solo sumado la cuesta? |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Lesión | Apagar una parte para ver qué deja de saber |
| Apoyo (*saliency*, *attribution*) | Cuánto empuja cada entrada a la respuesta: la cuesta por lo que se aparta |
| Infancia | Aquí, en qué condiciones aprendió una red |

**Sigue en C6.8**, el cuaderno de ciencia: lo que una lesión **no** te dice.
''')]
