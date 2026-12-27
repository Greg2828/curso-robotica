"""El cuaderno P5.10: la mano hace trampas. Cuatro entrenamientos que fallan, y cómo encontrar la causa. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import A_LA_VEZ, APRENDIZ, CRISTAL, MANOS, PPO, PRACTICA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- Los pacientes: cada uno es un entrenamiento con un ojo, un premio, un atrevimiento y una salida ---
def ojo_bueno(estados):
    return estados

def premio_bueno(manos, acciones, cubo_antes, falta_antes):
    """Los centímetros que se acerca el cubo a la meta: el de siempre."""
    return (falta_antes - manos.falta()) / 10

def _premio_a(manos, acciones, cubo_antes, falta_antes):
    return np.linalg.norm(manos.cubo - cubo_antes, axis=1) / 10

def _ojo_b(estados):
    roto = estados.copy()
    roto[:, [1, 3, 5]] = 0
    return roto

def _premio_d(manos, acciones, cubo_antes, falta_antes):
    return (falta_antes - manos.falta()) / 10 - 0.3 * np.linalg.norm(np.clip(acciones, -1, 1), axis=1)

def _premio_e(manos, acciones, cubo_antes, falta_antes):
    return -np.linalg.norm(manos.yema - manos.cubo, axis=1) / 40

def _ojo_f(estados):
    cubo, roto = estados[:, 4:] * 40, estados.copy()
    yema, meta = cubo + estados[:, :2] * 20, cubo + estados[:, 2:4] * 20
    roto[:, :2], roto[:, 2:4], roto[:, 4:] = (yema - meta) / 20, 0, meta / 40
    return roto

SANO = dict(ojo=ojo_bueno, premio=premio_bueno, atrevimiento=0.25, salida=-21.0)
PACIENTES = {"sana": SANO, "A": {**SANO, "premio": _premio_a}, "B": {**SANO, "ojo": _ojo_b},
             "C": {**SANO, "atrevimiento": 0.02, "salida": -30.0}, "D": {**SANO, "premio": _premio_d}}
SECRETOS = {"E": {**SANO, "premio": _premio_e}, "F": {**SANO, "ojo": _ojo_f}, "G": {**SANO, "atrevimiento": 0.01, "salida": -32.0}}

def jugar(decidir, paciente, cuantas=200, semilla=999):
    """Doscientos intentos con el ojo, el premio y la salida de ese paciente. Devuelve lo cerca que quedó cada cubo y la nota de cada intento."""
    global SALIDA
    SALIDA = np.array([paciente["salida"], 0.0])
    manos, notas = Manos(cuantas, semilla), np.zeros(cuantas)
    for paso in range(DECISIONES):
        acciones = decidir(paciente["ojo"](manos.estado()))
        cubo_antes, falta_antes = manos.cubo.copy(), manos.falta()
        manos.mover(acciones)
        notas += paciente["premio"](manos, acciones, cubo_antes, falta_antes)
    SALIDA = np.array([-21.0, 0.0])
    return manos.falta(), notas

def entrenar_paciente(paciente, semilla=0, tandas=60):
    """PPO con las piezas de ese paciente. Devuelve la red y su historia clínica: la nota y cuántos tocan el cubo, tanda a tanda."""
    global SALIDA, ATREVIMIENTO
    SALIDA, ATREVIMIENTO = np.array([paciente["salida"], 0.0]), paciente["atrevimiento"]
    aprendiz, manos, historia = Aprendiz(semilla), Manos(32, semilla), dict(nota=[], tocan=[])
    for tanda in range(tandas):
        manos.empezar(range(32))
        estados, acciones, premios, movido = [], [], [], np.zeros(32)
        for paso in range(DECISIONES):
            estado = paciente["ojo"](manos.estado()).astype(np.float32)
            accion = aprendiz.atreverse(estado, manos.azar)
            cubo_antes, falta_antes = manos.cubo.copy(), manos.falta()
            manos.mover(accion)
            estados.append(estado)
            acciones.append(accion)
            premios.append(paciente["premio"](manos, accion, cubo_antes, falta_antes))
            movido += np.linalg.norm(manos.cubo - cubo_antes, axis=1)
        aprendiz.mejorar(estados, acciones, premios)
        historia["nota"].append(float(np.sum(premios, axis=0).mean()))
        historia["tocan"].append(float((movido > 1).mean()))
    SALIDA, ATREVIMIENTO = np.array([-21.0, 0.0]), 0.25
    return aprendiz.hace, historia

def quieta(estados):
    """La mano que no hace nada."""
    return np.zeros((len(estados), 2), np.float32)

def pelicula_de(red, paciente, semilla=5):
    global SALIDA
    SALIDA = np.array([paciente["salida"], 0.0])
    fotos = pelicula(lambda estados: politica(red)(paciente["ojo"](estados).astype(np.float32)), semilla)
    SALIDA = np.array([-21.0, 0.0])
    return fotos

print("Taller listo.")
'''

P = [md(r'''
# P5.10 · La mano hace trampas

**Etapa 5, mueve cosas. Cuaderno de práctica.** Va después de C5.9.

## Qué vas a hacer hoy

En 2016 pusieron a un programa a jugar a un videojuego de carreras de lanchas. El premio eran los puntos del marcador. En vez de acabar la carrera, encontró una laguna donde aparecían siempre los mismos bonos, y se quedó **dando vueltas**, chocando y ardiendo, sin llegar jamás a la meta. Sacó más puntos que las personas.

No se equivocó. Hizo **exactamente** lo que le habían premiado.

Hoy eres médico. Tienes cuatro manos que han practicado tanto como una buena y no lo hacen bien, y cada una falla por un motivo distinto. Aprenderás a hacer las tres preguntas que encuentran la causa casi siempre:

1. ¿**Ve** lo que hace falta?
2. ¿Le **premias** lo que quieres?
3. ¿Llega a **probar** lo que funciona?

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué premiaba P5.3 en cada paso, y por qué no «llegar a la meta»?", "Los centímetros que se acercaba el cubo. Llegar es demasiado raro al principio: nunca cobraría."),
    ("¿Cuándo no aprendía nada la mano de P5.5?", "Cuando salía de lejos: no llegaba a tocar el cubo, y sin tocarlo no hay premio ni castigo."),
    ("¿Qué médico conociste en P3.11?", "El del hospital de redes: miraba unos pocos números y decía cuál era la avería."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + CRISTAL + MANOS + PRACTICA + PPO + APRENDIZ + A_LA_VEZ + EXTRA, True), md('''
## 2. La sala de espera

Entrenamos cinco manos: una sana, con todo en su sitio, y cuatro con algo mal. Todas usan el mismo PPO, y practican lo mismo. Tarda alrededor de un minuto.

Ahora, haz como los que tienen prisa: mira solo la **nota** de cada una mientras entrena.
'''), code('''empieza = time.time()
fichas = dict(zip(PACIENTES, a_la_vez(entrenar_paciente, [(paciente,) for paciente in PACIENTES.values()])))
print(f"Cinco entrenamientos en {round(time.time() - empieza)} segundos")
fig, cuadros = plt.subplots(1, 5, figsize=(14, 2.6))
for cuadro, (nombre, (red, historia)) in zip(cuadros, fichas.items()):
    cuadro.plot(historia["nota"], color=GRIS if nombre == "sana" else AZUL)
    cuadro.set_title(f"{nombre}: nota final {con_coma(np.mean(historia['nota'][-5:]))}", fontsize=10)
    cuadro.set_xlabel("tanda")
plt.tight_layout()
plt.show()'''), md('''
Con esta hoja delante, ¿a quién darías el alta? La A parece un genio: saca **quince veces** más nota que la sana. La B sube igual de bien que ella. La C no se mueve del cero, y la D saca nota negativa y no mejora.

Ahora, lo que importa: ¿dónde acaba el cubo?
'''), code('''for nombre, (red, historia) in fichas.items():
    queda, _ = jugar(politica(red), PACIENTES[nombre])
    print(f"{nombre:<5} deja el cubo a menos de 1 cm {(queda < 10).sum():>3} de 200 veces; de media, a {round(queda.mean())} mm")
mediapy.show_videos({"sana": pelicula_de(fichas["sana"][0], SANO), "A": pelicula_de(fichas["A"][0], PACIENTES["A"])}, fps=8, width=380)'''), md('''
La «genio» deja el cubo **más lejos** que las demás, a casi 6 centímetros de su meta. En el vídeo se ve por qué: de un golpe lo lanza contra el borde del cristal, y luego lo persigue por toda la orilla. En cada intento le hace recorrer 20 centímetros. No está intentando llevarlo a la meta. Está intentando que **no pare**.

> **Para recordar:** la nota mide lo que has **escrito**. No lo que querías decir.

## 3. Primera prueba: ¿gana la que lo hace bien?

Si tu premio está bien escrito, una mano que hace **bien** la tarea tiene que sacar más nota que una que no hace nada, y más que cualquier otra cosa que se le ocurra a la que has entrenado. Si no es así, la culpa no es de la mano: es del premio.

Y esto se puede comprobar **antes** de entrenar. Hacen falta tres notas, puestas todas con el premio del paciente: la suya, la de una mano buena y la de una que se queda quieta.
'''), *turno('''
El premio está mal si la nota de la buena **no llega** a la mayor de las otras dos. Usa `max(del_paciente, de_la_quieta)`.
''', '''def premio_mal_escrito(del_paciente, de_la_buena, de_la_quieta):
    return ...

comprueba([premio_mal_escrito(20.0, 3.0, 0.1), premio_mal_escrito(0.5, 1.5, 0.0), premio_mal_escrito(-0.2, -1.0, 0.0)] if hecho(premio_mal_escrito, 1.0, 2.0, 0.0) else Ellipsis, [True, False, True])
listo_1 = hecho(premio_mal_escrito, 1.0, 2.0, 0.0)

def tres_notas(red, paciente):
    """La nota del paciente, la de la mano sana y la de la quieta, todas con el premio del paciente."""
    con_su_premio = {**SANO, "premio": paciente["premio"], "salida": paciente["salida"]}         # la sana, con sus propios ojos
    return [float(jugar(decidir, caso)[1].mean()) for decidir, caso in
            [(politica(red), paciente), (politica(fichas["sana"][0]), con_su_premio), (quieta, con_su_premio)]]

if listo_1:
    print("        su nota   la buena   la quieta")
    for nombre in "ABCD":
        notas = tres_notas(fichas[nombre][0], PACIENTES[nombre])
        print(f"   {nombre} {con_coma(notas[0], 2):>10} {con_coma(notas[1], 2):>10} {con_coma(notas[2], 2):>10}", "   ← el premio está mal escrito" if premio_mal_escrito(*notas) else "")''', [
    '''    return de_la_buena < max(del_paciente, de_la_quieta)'''],
    "`de_la_buena < max(del_paciente, de_la_quieta)`.",
    "Con el premio de A, la mano que hace bien la tarea saca 3,7 y la tramposa, 20,8. Con el de D pasa algo peor: la buena saca −3, y **no hacer nada** saca más. Ahí lo sensato es quedarse en casa. En B y C la buena gana, así que su problema es otro. Y fíjate en que para la columna de la derecha no hace falta entrenar a nadie.",
    titulo="La prueba del premio"), md('''
## 4. Segunda prueba: ¿se puede saber con lo que ve?

A la mano le llegan seis números. Si uno está mal, ¿es una avería? Depende. Lo que importa no es si lo que ve es **igual** a la verdad, sino si la verdad **se puede sacar** de ahí.

La prueba: cogemos mil situaciones, con lo que el ojo del paciente dice de cada una, y ajustamos la mejor recta (mínimos cuadrados, P3.7) para adivinar cada número verdadero. Si lo adivina, la información está. Si no, se ha perdido por el camino, y ninguna red la va a recuperar.
'''), *turno('''
`cuanto_se_sabe` da seis números, uno por cada cosa que hay que ver: 1, se puede saber del todo; 0, no hay manera. Hay avería si el **peor** de los seis baja de 0,5. Usa `min(partes)`.
''', '''def cuanto_se_sabe(ojo):
    """De cada uno de los seis números verdaderos, qué parte se puede sacar de lo que da ese ojo. Entre 0 y 1."""
    manos, verdad = Manos(40, 7), []
    for paso in range(DECISIONES):
        verdad.append(manos.estado())
        manos.mover(manos.azar.uniform(-1, 1, (40, 2)))
    verdad = np.concatenate(verdad)
    visto = np.column_stack([ojo(verdad), np.ones(len(verdad))])
    ajuste = np.linalg.lstsq(visto, verdad, rcond=None)[0]
    return 1 - ((visto @ ajuste - verdad) ** 2).mean(axis=0) / verdad.var(axis=0)

def ve_mal(partes):
    return ...

comprueba([ve_mal([1.0, 1.0, 0.9]), ve_mal([1.0, 0.1, 1.0])] if hecho(ve_mal, [1.0]) else Ellipsis, [False, True])
listo_2 = listo_1 and hecho(ve_mal, [1.0])
if listo_2:
    print("   qué parte se puede saber de:  yema-cubo (delante, lado)   meta-cubo (delante, lado)   cubo (delante, lado)")
    for nombre in "ABCD":
        partes = cuanto_se_sabe(PACIENTES[nombre]["ojo"])
        print(f"   {nombre}", "   ".join(con_coma(parte + 0.0, 2) for parte in partes), "   ← no ve lo que hace falta" if ve_mal(partes) else "")''', [
    '''    return min(partes) < 0.5'''],
    "`min(partes) < 0.5`.",
    "Al paciente B le falta todo lo que va **de lado**. Ve si el cubo está cerca o lejos, y no si está a la derecha o a la izquierda. Es un cable suelto. Por mucho que practique, no podrá saber hacia dónde corregir. Y sin embargo su nota subía: empujando recto también se gana algo.",
    titulo="Lo que se puede sacar"), md('''
**Buen sitio para parar.**
'''), md('''
## 5. Tercera prueba: ¿llega a probar lo que funciona?

Quedan los que ven bien y tienen un premio sensato, y aun así no aprenden. Es que nunca se han topado con el premio. Para saberlo se mira el **principio** de su historia clínica: ¿tocaba el cubo?
'''), *turno('''
`tocan` tiene, tanda a tanda, en qué parte de los intentos se movió el cubo. Haz la media de las cinco primeras, `np.mean(tocan[:5])`, y di si es menor que 0,1.
''', '''def no_prueba(tocan):
    return ...

comprueba([bool(no_prueba([0.0, 0.0, 0.1, 0.0, 0.0, 0.9])), bool(no_prueba([0.3, 0.5, 0.6, 0.7, 0.8, 0.9]))] if hecho(no_prueba, [1.0] * 6) else Ellipsis, [True, False])
listo_3 = listo_2 and hecho(no_prueba, [1.0] * 6)
if listo_3:
    plt.figure(figsize=(7, 2.8))
    for nombre, color in zip(["sana", "A", "B", "C", "D"], [GRIS, AZUL, VERDE, ROJO, "#c08a00"]):
        plt.plot(100 * np.array(fichas[nombre][1]["tocan"]), color=color, linewidth=2, label=nombre)
    plt.xlabel("tanda")
    plt.ylabel("de cada 100, tocan el cubo")
    plt.legend(fontsize=8)
    plt.show()
    for nombre in "ABCD":
        print(nombre, "tocaba el cubo al principio en", round(100 * np.mean(fichas[nombre][1]["tocan"][:5])), "de cada 100 intentos", "   ← no llega a probar" if no_prueba(fichas[nombre][1]["tocan"]) else "")''', [
    '''    return np.mean(tocan[:5]) < 0.1'''],
    "`np.mean(tocan[:5]) < 0.1`.",
    "La C sale desde más lejos y se atreve a muy poco: se queda dando pasitos en su sitio. Mientras no toque el cubo, haga lo que haga cobra cero, y de tantos ceros no se aprende nada. La D sí lo toca, tres de cada cuatro veces: su problema es otro.",
    titulo="Mirar el principio"), md('''
## 6. El médico

Ya tienes las tres pruebas. ¿En qué orden? Del principio al final del camino: lo que **entra**, lo que se **premia** y lo que se **prueba**. Una mano que ve mal puede sacar cualquier nota y tocar o no tocar; si no miras eso primero, te confundirás con lo demás.
'''), *turno('''
Completa las dos condiciones que faltan. Tienes `partes`, `notas` y `tocan`. Las tres notas van con un asterisco, `*notas`, que las reparte entre los tres huecos de la función, como en P5.8.
''', '''def diagnostico(red, historia, paciente):
    """Dice por qué falla ese entrenamiento: "ve mal", "premio mal escrito", "no llega a probar" o "no lo sé"."""
    partes, notas, tocan = cuanto_se_sabe(paciente["ojo"]), tres_notas(red, paciente), historia["tocan"]
    if ve_mal(partes):
        return "ve mal"
    if ...:
        return "premio mal escrito"
    if ...:
        return "no llega a probar"
    return "no lo sé"

listo_4 = listo_3 and premio_mal_escrito(9, 1, 0) and diagnostico(*fichas["A"], PACIENTES["A"]) != diagnostico(*fichas["C"], PACIENTES["C"])
suyos = [diagnostico(*fichas[nombre], PACIENTES[nombre]) for nombre in "ABCD"] if listo_4 else Ellipsis
comprueba(suyos, ["premio mal escrito", "ve mal", "no llega a probar", "premio mal escrito"])''', [
    '''    if premio_mal_escrito(*notas):''', '''    if no_prueba(tocan):'''],
    "`premio_mal_escrito(*notas)` y `no_prueba(tocan)`.",
    "Dos pacientes, A y D, tienen la **misma** enfermedad con síntomas opuestos: una no para y la otra apenas se mueve. Por los síntomas nunca los habrías juntado.",
    titulo="En orden"), md('''
## 7. La cura

El diagnóstico dice **qué pieza** cambiar. Se cambia esa y ninguna más, que para eso hiciste P5.8, y se vuelve a entrenar desde cero.
'''), *turno('''
Escribe un premio sensato: los **centímetros** que se ha acercado el cubo a la meta en este paso. Tienes `falta_antes`, los milímetros que faltaban, y `manos.falta()`, los que faltan ahora.
''', '''def mi_premio(manos, acciones, cubo_antes, falta_antes):
    return ...

class Prueba:
    def falta(self):
        return np.array([20.0, 35.0])

comprueba(numeros(respuesta_de(mi_premio, Prueba(), None, None, np.array([30.0, 30.0]))) if hecho(mi_premio, Prueba(), None, None, np.array([30.0, 30.0])) else Ellipsis, [1.0, -0.5])
listo = listo_4 and suyos is not Ellipsis and hecho(mi_premio, Prueba(), None, None, np.array([30.0, 30.0]))
if listo:
    def curar(paciente, causa):
        """Cambia la pieza que ha dicho el diagnóstico, y solo esa."""
        if causa == "ve mal":
            return {**paciente, "ojo": ojo_bueno}
        if causa == "premio mal escrito":
            return {**paciente, "premio": mi_premio}
        return {**paciente, "atrevimiento": 0.25, "salida": -21.0}

    curados = {nombre: curar(PACIENTES[nombre], causa) for nombre, causa in zip("ABCD", suyos)}
    altas = dict(zip(curados, a_la_vez(entrenar_paciente, [(paciente, semilla) for semilla, paciente in enumerate(curados.values(), 1)])))
    for nombre, causa in zip("ABCD", suyos):
        antes, _ = jugar(politica(fichas[nombre][0]), PACIENTES[nombre])
        ahora, _ = jugar(politica(altas[nombre][0]), curados[nombre])
        print(f"{nombre}: {causa:<20} antes, {(antes < 10).sum():>3} de 200; curado, {(ahora < 10).sum():>3} de 200")''', [
    '''    return (falta_antes - manos.falta()) / 10'''],
    "`(falta_antes - manos.falta()) / 10`.",
    "En el segundo caso el cubo se ha **alejado** medio centímetro, y el premio es negativo. Eso es lo que le faltaba al premio de A: a ella le daba igual hacia dónde. Con la pieza cambiada, los cuatro aprenden. Es lo que esperábamos: cambiada la pieza mala, son manos sanas. Si no salen iguales es porque cada una ha practicado con su propia semilla.",
    titulo="Un premio sensato"), md('''
La paciente C se cura cambiando el atrevimiento y la salida. No era lo único que se podía hacer. En P5.9, unas manos que también salían de lejos llegaron al cubo enseguida con un poco de curiosidad. Una misma enfermedad puede tener varios tratamientos.
'''), md('''
## 8. Lo que ve la mano

Una última sorpresa sobre los ojos. A finales del siglo XIX, el psicólogo George Stratton se pasó ocho días con unas gafas que lo ponían todo del revés. El primer día no acertaba a coger nada. Al final se movía por casa casi con normalidad.

Le ponemos a una mano un ojo **en espejo**: todo lo que está a la derecha, lo ve a la izquierda. ¿Es un ojo averiado?
'''), code('''if listo:
    def ojo_espejo(estados):
        return estados * np.array([1, -1, 1, -1, 1, -1], np.float32)

    print("Qué se puede saber con el ojo en espejo:", [con_coma(parte, 2) for parte in cuanto_se_sabe(ojo_espejo)], "→", "ve mal" if ve_mal(cuanto_se_sabe(ojo_espejo)) else "no hay avería")
    queda, _ = jugar(politica(fichas["sana"][0]), {**SANO, "ojo": ojo_espejo})
    print("La mano sana, recién puestas las gafas:       ", (queda < 10).sum(), "de 200")
    del_reves, _ = entrenar_paciente({**SANO, "ojo": ojo_espejo}, 3)
    queda, _ = jugar(politica(del_reves), {**SANO, "ojo": ojo_espejo})
    print("Una que ha aprendido siempre con ellas puestas:", (queda < 10).sum(), "de 200")'''), md('''
Recién puestas las gafas es un desastre. Pero la que ha aprendido con ellas empuja muy bien, y para ella el mundo es así. El ojo en espejo no ha **perdido** nada: solo lo cuenta de otra manera, y a eso la red se acostumbra. El del paciente B sí ha perdido algo, y a eso no se acostumbra nadie.

Es la diferencia que importa cuando montes una cámara de verdad. Que esté torcida, girada o al revés se arregla aprendiendo. Que no vea la yema, no.
'''), md('''
## 9. La mente del robot
'''), code('''if listo:
    fig, cuadros = plt.subplots(1, 5, figsize=(14, 3.2))
    for cuadro, (nombre, (red, _)) in zip(cuadros, fichas.items()):
        dibujar_politica(cuadro, lambda estados: politica(red)(PACIENTES[nombre]["ojo"](estados).astype(np.float32)), nombre, meta=(12, 12))
    plt.show()'''), md('''
La meta está delante y a la izquierda. Léelos como un médico lee una radiografía:

- **Sana:** empuja hacia delante y se tuerce hacia la meta.
- **A:** todas las flechas van al cubo, desde donde sea. La meta le da igual.
- **B:** todas las flechas son paralelas, y encima tuercen hacia el lado contrario. No sabe dónde está la meta de lado, y tira por la calle de en medio.
- **C:** casi no hay flechas. No ha aprendido nada.
- **D:** las flechas buenas, encogidas. Sabe hacia dónde ir. No le compensa.
'''), md('''
## 10. Dónde está el aprendizaje

En los cuatro pacientes hay aprendizaje, y del bueno. Sus redes están tan bien entrenadas como la sana. Han aprendido **otra cosa**. Cuando un robot entrenado hace algo raro, lo primero no es preguntarse qué le pasa. Es preguntarse **qué le hemos enseñado**.

**Con una persona.** A un taller le pagan por tornillo apretado, y aprieta tornillos que no hacían falta. A un colegio lo miden por los aprobados, y sube los aprobados. Los economistas lo llaman la ley de Goodhart: cuando una medida se convierte en objetivo, deja de ser una buena medida.

**Dónde falla la comparación.** El del taller **sabe** que hace trampa. La mano, no. No tiene ninguna otra idea de lo que querías; el premio es todo lo que sabe de ti.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Las tres preguntas, en orden | En cada entrenamiento que te falle, en todo el curso |
| Comprobar el premio antes de entrenar | En la etapa 6, con premios de cinco o seis trozos |
| Mirar lo que hace, y no solo la nota | En 13.4, cuando haya que certificar que funciona |
| Un informe de lo que ve, prueba y busca | En 15.7, con el robot de verdad |
'''), md('''
## 11. Hito 5.10

**Encontrar y corregir la causa de cuatro entrenamientos fallidos.** Y para saber si tu médico ha aprendido medicina o se ha aprendido a esos cuatro de memoria, entran tres pacientes **nuevos**, E, F y G, que no has visto, y la mano sana. A la sana no hay que encontrarle nada.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 7")
    fallos = 1
else:
    for nombre in "ABCD":
        queda, _ = jugar(politica(altas[nombre][0]), curados[nombre], 200, 2026)
        bien = (queda < 10).sum() >= 120
        print(f"{nombre}, curado: {(queda < 10).sum()} de 200 (hacen falta 120)", "" if bien else "  ← mal")
        fallos = fallos + (not bien)
    nuevas = dict(zip(SECRETOS, a_la_vez(entrenar_paciente, [(paciente, 2, 40) for paciente in SECRETOS.values()])))
    casos = [(nombre, *nuevas[nombre], SECRETOS[nombre], causa) for nombre, causa in [("E", "premio mal escrito"), ("F", "ve mal"), ("G", "no llega a probar")]]
    for nombre, red, historia, paciente, causa in casos:
        dicho = diagnostico(red, historia, paciente)
        print(f"{nombre}: tu médico dice «{dicho}»", "" if dicho == causa else f"  ← mal: era «{causa}»")
        fallos = fallos + (dicho != causa)
    dicho = diagnostico(*fichas["sana"], SANO)
    print(f"La sana: tu médico dice «{dicho}»", "" if dicho == "no lo sé" else "  ← mal: no le pasa nada")
    fallos = fallos + (dicho != "no lo sé")

if fallos == 0:
    print("HITO 5.10 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Ya puedes saber qué tenían. A **E** le pagaban por tener el dedo cerca del cubo, y no por empujarlo. **F** veía su dedo y la meta, pero no el cubo. **G** salía aún más lejos que C, y se atrevía todavía menos. Tu médico no los conocía, y ha acertado, porque no se aprendió los pacientes: se aprendió las preguntas.

Y a la sana le ha dicho «no lo sé». Es una respuesta honrada, y mucho mejor que inventarse una enfermedad.

Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `{**SANO, "ojo": ojo_bueno}` | El diccionario `SANO`, con una pieza cambiada (P5.8). Las piezas pueden ser **funciones** |
| `diagnostico(*fichas["A"], PACIENTES["A"])` | El asterisco reparte la red y la historia en los dos primeros huecos |
| `a_la_vez(funcion, tareas)` | Hace todas las tareas, tantas a la vez como núcleos |
| `verdad.var(axis=0)` | La varianza de cada columna: lo que se mueve ese número |
| `class Prueba:` | Una mesa de mentira, con lo justo para probar tu premio sin simular nada |
'''), md('''
## 12. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Ahí están las seis averías, escritas. Míralas **después** del hito: si no, se acabó el misterio.

| Orden | Qué hace |
|---|---|
| `entrenar_paciente(paciente, semilla, tandas)` | PPO con el ojo, el premio, el atrevimiento y la salida de ese paciente |
| `jugar(decidir, paciente)` | 200 intentos. Devuelve a cuánto queda cada cubo y la nota de cada intento |

## 13. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Todo sale «ve mal» | La condición está al revés: hay avería si el peor número es **pequeño** |
| La sana sale enferma | Mira el orden de las tres notas: paciente, buena, quieta |
| Un curado se queda en 0 | Repasa el signo de tu premio: acercarse tiene que ser positivo |

## 14. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Hacer trampa a la recompensa | Sacar mucha nota sin hacer la tarea. *Reward hacking* |
| Recompensa mal especificada | Un premio que no dice lo que querías decir |
| Ley de Goodhart | Cuando una medida se convierte en objetivo, deja de ser una buena medida |

**Sigue en C5.10**, el cuaderno de ciencia: qué premios se pueden añadir **sin** cambiar lo que la mano aprende.
''')]
