"""El cuaderno P6.7 (opcional): llevar el cubo a la postura que se le pide. Freno, premio compuesto y comparar en la misma prueba. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun6 import GIRO, PALMA, VARIADAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- La bailarina de P6.6, ya entrenada, y un viaje con metas ---
def el_baile(centro, seno, coseno, angulo):
    return centro + seno * np.sin(angulo) + coseno * np.cos(angulo)

def corregir(correcciones, mirada):
    return correcciones @ mirada

BAILARINA = np.array([43.4, -4, 29, 43.6, 49, -4.8, 48.3, 7.5, 118.1, -2.5, 32.4, 23.3, 61.5, 21.8, 56.6, -17.8,
                      -13.6, -8.6, -10.2, 8.5, -21.8, 2.1, 20.8, 15.2, -0.5, -1.9, 4.4, -5.7, 21.8, 22.4, 2, 32.9,
                      5.5, 6.2, -9.3, 18.4, -23.9, -3.3, -21.2, 1, -5.2, 1.4, -19.7, -4.5, -3.3, 3.4, -49.8, 34.8,
                      -0.8, -6, -7.6, -2.7, 1.5, 0.8, 1.6, 0.4, 1.6, 0.5, 4.4, -4.3, 3, 1.8, -3.9, -2.6,
                      2.2, -3.1, 0, 5.6, -10.2, -0.3, 5.4, 4.4, -0.1, 2.4, 11, -1.2, 3.2, -1.7, -4.2, 2.2,
                      -6.1, 5.1, -1.1, -2.9, 4.1, -0.5, 3.7, -15.5, -2.5, 5, -3.6, 0.5, -3.1, -4.9, -1.9, -2.4,
                      2.1, 3.8, 3.4, 1.2, -1.4, -0.9, -2.3, 3.3, -4.3, -5.3, -2.9, -0.5, -0.3, -11.5, 1.5, -6.2])

def pedir(mandos, segundos, semilla, sin_parar=False, mira=en_cuatro_numeros, cree=lambda girado: girado, al_mirar=None):
    """La bailarina, con una meta nueva cada 3 segundos: girar el cubo de 10 a 80 grados más. `mandos` trae tres números por mano: cuántos grados antes
    empieza a frenar, la prisa del compás (1 es la de P6.6) y el tamaño del vaivén (1 es el de P6.6). Con `sin_parar`, baila siempre a tope.
    Devuelve, mirada a mirada, a cuántos grados está de lo pedido y si sigue en la palma."""
    mandos, baile, azar = np.atleast_2d(np.array(mandos, float)), Baile(BAILARINA), np.random.default_rng(semilla + 777)
    n = len(mandos)
    manos = Variadas(np.full(n, 60.0), np.full(n, 0.8), semilla, 5, 45)
    manos.mover(ABIERTA, 0.1)
    manos.mover(np.clip(baile.centro + mandos[:, 2:] * baile.coseno, *LIMITES.T), 0.5)
    (cubo, girado, _), angulo, sigue, lejos, siguen = como_esta(manos), np.zeros(n), np.ones(n, bool), [], []
    for instante in range(round(segundos / CADA)):
        if instante % 30 == 0:
            meta = girado + azar.uniform(10, 80, n)
        visto, creido, ordenes = mira(cubo, girado), cree(girado), []
        for k, (ancho, prisa, amplitud) in enumerate(mandos):
            fuerza = 1.0 if sin_parar else float(frenar(lo_que_falta(meta[k], creido[k]), max(ancho, 1)))
            angulo[k] += 2 * np.pi * CADA * prisa * min(1, 2 * fuerza)               # al frenar, el compás también se para
            vaiven = el_baile(0, baile.seno, baile.coseno, angulo[k])
            ordenes.append(baile.centro + fuerza * amplitud * vaiven + min(1, instante / 5) * corregir(baile.correcciones, visto[k]))
        manos.mover(np.clip(ordenes, *LIMITES.T), CADA)
        cubo, girado, inclinado = como_esta(manos)
        sigue = sigue & (np.linalg.norm(cubo, axis=1) < 40) & (inclinado < 45)
        lejos.append(np.where(sigue, np.abs(camino_corto(girado, meta)), 45.0))      # si lo pierde, cuenta como lo peor: 45 grados
        siguen.append(sigue)
        if al_mirar is not None:
            al_mirar(instante, manos)
    return np.array(lejos).T, np.array(siguen).T

print("Taller listo.")
'''

P = [md(r'''
# P6.7 · Déjalo así

**Etapa 6, sujeta. Cuaderno de práctica, opcional.** Va después de C6.6. Si vas justo de tiempo, sáltalo: nada de lo que viene lo necesita.

## Qué vas a hacer hoy

La bailarina de P6.6 da vueltas al cubo. Y ya está. Es como un grifo que solo sabe estar abierto. Casi nunca querrás «gira». Querrás «gíralo **hasta aquí**, y para».

Hoy vas a:

1. Pedirle una postura y ver cómo se la salta.
2. Ponerle un **freno** a mano, de una línea. Verás que casi todo el arreglo estaba ahí.
3. Dejar que ella afine lo que falta, con un premio que pide **dos** cosas a la vez: llegar, y no perder el cubo.
4. Compararlas en **la misma prueba**, que es la única forma de saber si has mejorado algo.

Hay cuatro «✏ Tu turno». Calcula hora y media. Hay una celda que tarda unos 4 minutos.
'''), recuerda([
    ("¿Cuántos números tiene el baile?", "112: 16 centros, 32 del vaivén y 64 correcciones (P6.6)."),
    ("¿Por qué el giro del cubo se cuenta de 90 en 90 grados?", "Porque un cubo liso se ve igual cada cuarto de vuelta (P6.6)."),
    ("¿Cuánto baja la suerte de una media si repites cuatro veces más?", "A la mitad: va con la raíz (C0.4 y C6.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + PALMA + VARIADAS + GIRO + EXTRA, True), md('''
La celda trae una bailarina ya entrenada, la mejor de las que salieron al preparar el tema anterior. Así no tienes que esperar otra vez.

## 2. Lo que falta

La mano solo sabe girar el cubo hacia **un** lado. Si le pides 30 grados, ¿cuánto le falta? 30. ¿Y si ya se ha pasado 5? Para volver tendría que seguir girando otros 85. Por 5 grados no compensa: mejor quedarse quieta.

Así que la cuenta es esta: lo que falta va de 0 a 80 grados, y si se ha pasado menos de 10, sale **negativo**.
'''), *turno('''
Suma 10, quédate con el resto de dividir entre 90, y vuelve a quitar los 10: `(meta - girado + 10) % 90 - 10`.
''', '''def lo_que_falta(meta, girado):
    return ...

comprueba([limpio(respuesta_de(lo_que_falta, *par)) for par in [(30, 0), (30, 35), (100, 5)]] if hecho(lo_que_falta, 30, 0) else Ellipsis, [30.0, -5.0, 5.0])
listo_1 = hecho(lo_que_falta, 30, 0)''', [
    '''    return (meta - girado + 10) % 90 - 10'''],
    "`(meta - girado + 10) % 90 - 10`.",
    "El tercero parece raro: le piden 100 y va por 5, ¿y solo le faltan 5? Sí. Un cubo a 10 grados se ve igual que a 100. Le faltan 5 para que **se vea** como se lo piden.",
    titulo="Me he pasado un poco"), md('''
## 3. Un freno, a mano

Un coche que va a un semáforo no llega a 50 y clava el freno. Levanta el pie **antes**, y va cada vez más despacio. Aquí lo que se frena es el baile. Con fuerza 1 baila entera. Con fuerza 0, se queda en el centro, sujetando.

`ancho` dice desde cuántos grados antes empieza a levantar el pie.
'''), *turno('''
Divide lo que falta entre el ancho, y no dejes que pase de 1 ni baje de 0: `np.clip(falta / ancho, 0, 1)`.
''', '''def frenar(falta, ancho):
    return ...

comprueba([limpio(respuesta_de(frenar, falta, 20), 2) for falta in [60, 10, -5]] if hecho(frenar, 60, 20) else Ellipsis, [1.0, 0.5, 0.0])
listo_2 = listo_1 and hecho(frenar, 60, 20)
if listo_2:
    plt.figure(figsize=(9, 3))
    for nombre, mandos, sin_parar, color in [("la de P6.6, tal cual", [1, 1, 1], True, GRIS), ("con tu freno, desde 30 grados antes", [30, 1, 1], False, VERDE)]:
        lejos, siguen = pedir([mandos], 12, 681, sin_parar)
        plt.plot(np.arange(120) / 10, lejos[0], color=color, linewidth=2, label=nombre)
    plt.axhspan(0, 10, color=VERDE, alpha=0.15)
    plt.xlabel("segundos (cada 3, una meta nueva)")
    plt.ylabel("grados que se aparta")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return np.clip(falta / ancho, 0, 1)'''],
    "`np.clip(falta / ancho, 0, 1)`.",
    "La gris pasa por la zona verde y sigue de largo: gira, gira y gira, y si acierta es de casualidad. La verde llega y se queda. Cada tres segundos hay un pico, porque le acaban de pedir otra cosa. (Es un ejemplo elegido, en el que ninguna pierde el cubo. Enseguida verás que a veces lo pierden.)",
    titulo="Levantar el pie"), md('''
Eso es **una** mano. Hace falta una nota que se entienda para juntar muchas. «Se aparta 14 grados de media» no dice gran cosa, porque mete en el mismo saco el rato de ir y el de estar. Mejor contar **metas cumplidas**: justo antes de pedirle la siguiente, ¿está a menos de 10 grados?

Hay una meta cada 30 miradas. La última mirada de cada una es la 29, la 59, la 89 y la 119.
'''), *turno('''
`lejos` es una tabla de manos × miradas. `lejos[:, 29::30]` coge la columna 29 y, desde ahí, una de cada 30. ¿Qué parte está por debajo de 10? `np.mean(lejos[:, 29::30] < 10)`.
''', '''def metas_cumplidas(lejos):
    return ...

prueba = np.full((2, 120), 30.0)
prueba[0, 29], prueba[1, 119], prueba[0, 50] = 3, 8, 1
comprueba(limpio(respuesta_de(metas_cumplidas, prueba), 2), 0.25)
listo_3 = listo_2 and hecho(metas_cumplidas, prueba)

def examen(mandos, semilla, manos=60, sin_parar=False):
    """De cada 100: cuántas metas cumple, y cuántas veces pierde el cubo en 12 segundos."""
    lejos, siguen = pedir([mandos] * manos, 12, semilla, sin_parar)
    return round(100 * metas_cumplidas(lejos)), round(100 * np.mean(~siguen[:, -1]))

if listo_3:
    print("empieza a frenar        metas cumplidas     pierde el cubo")
    print("nunca            {:>12} de cada 100 {:>8} de cada 100".format(*examen([1, 1, 1], 671, sin_parar=True)))
    for ancho in [5, 15, 30, 45, 75]:
        print("{:>2} grados antes  {:>12} de cada 100 {:>8} de cada 100".format(ancho, *examen([ancho, 1, 1], 671)))''', [
    '''    return np.mean(lejos[:, 29::30] < 10)'''],
    "`np.mean(lejos[:, 29::30] < 10)`.",
    "Una línea tuya, y ha pasado de 10 metas cumplidas a 90. Sin entrenar nada. Mira los dos extremos. Si frena tarde, 5 grados antes, para **de golpe**, y se le escapa el cubo 27 de cada 100 veces. Si frena muy pronto, 75 grados antes, casi no lo pierde, pero va tan despacio que no llega a tiempo. Lo bueno está en medio, entre 30 y 45. Las cifras bailan unos cuantos puntos según los cubos que toquen: con otros, el freno de 30 cumple 76 u 80.",
    titulo="Metas cumplidas"), md('''
> **Para recordar:** antes de entrenar nada, prueba lo más tonto que pueda funcionar. Esa es la marca que hay que batir.

**Buen sitio para parar.**
'''), md('''
## 4. Dos cosas a la vez

Queda por ganar un poco. Y ahora viene la pregunta importante: ¿**qué** le dejamos cambiar?

Lo primero que se nos ocurrió al preparar este cuaderno fue lo de P6.6: que afinara los 112 números del baile y el freno, todos a la vez. Lo probamos, y no mejoró. Empezó cumpliendo 85 metas de cada 100, y después de quince vueltas, 78. Con tantos números y un solo intento por candidata, ganaba la que había tenido **suerte**, no la mejor.

Así que lo contrario. **Tres** números, y muchos intentos para cada uno:

- desde cuándo frena,
- la **prisa** del compás: con 1, un vaivén por segundo,
- la **amplitud** del vaivén: con 1, la de siempre.

La nota tiene que pedir dos cosas: estar **cerca** al acabar cada meta, y tener todavía el cubo al final. ¿Se suman o se multiplican? Si las sumas, una mano que no se mueve saca la mitad de la nota sin hacer nada. Multiplicadas, hacen falta las dos. (Lo verás despacio en C6.7.)
'''), *turno('''
`cerca` va de 0 a 1: vale 1 si está clavada, y 0,37 si se aparta 10 grados. `sujeta` es 1 si tiene el cubo al final, y 0 si no. Multiplícalas: `cerca * sujeta`.
''', '''def premio(cerca, sujeta):
    return ...

comprueba([limpio(respuesta_de(premio, *par), 2) for par in [(0.9, 1), (0.9, 0), (0.4, 1)]] if hecho(premio, 0.9, 1) else Ellipsis, [0.9, 0.0, 0.4])
listo_4 = listo_3 and hecho(premio, 0.9, 1)

def afinar(semilla, vueltas=8, candidatas=12, intentos=20):
    """La nube de siempre, con tres números. Cada candidata se prueba con 20 cubos, y su nota es la media."""
    azar, historia = np.random.default_rng(semilla), []
    centro, ancho = np.array([30.0, 1.0, 1.0]), np.array([12.0, 0.3, 0.2])
    for vuelta in range(vueltas):
        pruebas = np.clip(centro + ancho * azar.normal(size=(candidatas, 3)), [5, 0.5, 0.4], [90, 2.5, 1.6])
        lejos, siguen = pedir(np.repeat(pruebas, intentos, axis=0), 12, 1000 * semilla + vuelta)
        notas = premio(np.exp(-lejos[:, 29::30] / 10).mean(axis=1), siguen[:, -1]).reshape(candidatas, intentos).mean(axis=1)
        mejores = pruebas[np.argsort(-notas)[:4]]
        centro, ancho = 0.3 * centro + 0.7 * mejores.mean(axis=0), np.maximum(0.3 * ancho + 0.7 * mejores.std(axis=0), [2, 0.04, 0.03])
        historia.append([*centro, notas.mean()])
        print(f"vuelta {vuelta + 1}: nota media {con_coma(notas.mean(), 2)}. Frena {round(centro[0])} grados antes, prisa {con_coma(centro[1], 2)}, amplitud {con_coma(centro[2], 2)}")
    return centro, np.array(historia)

if listo_4:
    empieza = time.time()
    afinada, historia = afinar(1)
    print(f"Ha tardado {round((time.time() - empieza) / 60)} minutos")''', [
    '''    return cerca * sujeta'''],
    "`cerca * sujeta`.",
    "La nota media sube de 0,45 a 0,68. Lo que ha encontrado es curioso: el freno lo deja casi donde lo habías puesto, y la prisa también. Lo que baja, vuelta tras vuelta, es la **amplitud**: de 1 a 0,8. Movimientos más pequeños. Para dar vueltas sin parar interesaba empujar mucho; para dejarlo en un sitio, no.",
    titulo="Cerca, y sin perderlo"), md('''
## 5. La misma prueba

Tres manos, las mismas metas, los mismos cubos. Ninguno de los que ha usado para afinar.
'''), code('''if listo_4:
    MANOS = {"la de P6.6, tal cual": ([1, 1, 1], True), "la de P6.6, con freno": ([30, 1, 1], False), "la afinada": (afinada, False)}
    plt.figure(figsize=(9, 3))
    for (nombre, (mandos, sin_parar)), color in zip(MANOS.items(), [GRIS, AZUL, VERDE]):
        lejos, siguen = pedir([mandos] * 60, 12, 672, sin_parar)
        plt.plot(np.arange(120) / 10, np.median(lejos, axis=0), color=color, linewidth=2, label=nombre)
        print(f"{nombre:<24} cumple {round(100 * metas_cumplidas(lejos)):>3} metas de cada 100, y pierde el cubo {round(100 * np.mean(~siguen[:, -1])):>2} de cada 100 veces")
    plt.axhspan(0, 10, color=VERDE, alpha=0.15)
    plt.xlabel("segundos")
    plt.ylabel("grados que se aparta")
    plt.legend(fontsize=8)
    plt.show()'''), md('''
La gris no para nunca en ningún sitio. Las otras dos llegan casi igual de rápido. La diferencia está en lo que no se ve en la gráfica, porque es una mediana: la afinada pierde el cubo 10 de cada 100 veces, y la del freno a ojo, 18. Un cubo perdido son todas las metas que quedaban, perdidas también.

Míralas moverse. A la izquierda, la de P6.6, que no sabe parar. A la derecha, la afinada.
'''), code('''if listo_4:
    pelicula = {}
    for nombre in ["la de P6.6, tal cual", "la afinada"]:
        pelicula[nombre] = []
        pedir([MANOS[nombre][0]], 12, 673, MANOS[nombre][1], al_mirar=lambda instante, manos: pelicula[nombre].append(manos.mirar(0, "fuera")))
    mediapy.show_videos(pelicula, fps=10, width=330)'''), md('''
## 6. Lo que ve la mano

Para frenar a tiempo hay que saber **cómo está girado** el cubo. Hasta ahora se lo ha dicho el simulador, exacto. En P6.6, la red que leía las fotos se equivocaba en unos 5 grados. ¿Basta con eso? Vamos a estropearle la vista poco a poco.
'''), code('''if listo_4:
    for grados in [0, 3, 5, 8, 15, 25]:
        azar = np.random.default_rng(67)
        ve_mal = lambda girado: girado + azar.normal(0, max(grados, 0.001), len(girado))
        lejos, siguen = pedir([afinada] * 60, 12, 674, mira=lambda cubo, girado: en_cuatro_numeros(cubo, ve_mal(girado)), cree=ve_mal)
        print(f"Se equivoca unos {grados:>2} grados al mirar: cumple {round(100 * metas_cumplidas(lejos)):>3} metas de cada 100, y pierde el cubo {round(100 * np.mean(~siguen[:, -1])):>2} de cada 100 veces")'''), md('''
Con el error de su propio ojo, unos 5 grados, baja de 89 a 69: se nota mucho, y además pierde el cubo el doble de veces. Con 8 ya cumple solo la mitad. Si fallara 3 grados, se quedaría en 82, que está bastante bien.

Y eso que en P6.6, con ese mismo ojo, bailaba casi igual que sabiéndolo todo. Para **dar vueltas** le sobraba; para **parar en un sitio exacto** se le queda corto. Esa es la forma útil de preguntar por una cámara: no «¿es buena?», sino «¿es buena **para esto**?».
'''), md('''
## 7. La mente del robot

Son tres números, así que esta vez sí se le puede preguntar **para qué** sirve cada uno. Le devolvemos el valor viejo de uno en uno, y miramos qué se estropea.
'''), code('''if listo_4:
    viejos, nombres = np.array([30.0, 1.0, 1.0]), ["el freno", "la prisa", "la amplitud"]
    print(f"{'la afinada':<32} cumple {examen(afinada, 675)[0]:>3} metas, y lo pierde {examen(afinada, 675)[1]:>3}")
    for cual, nombre in enumerate(nombres):
        mezcla = afinada.copy()
        mezcla[cual] = viejos[cual]
        cumple, pierde = examen(mezcla, 675)
        print(f"{'con ' + nombre + ' de antes':<32} cumple {cumple:>3} metas, y lo pierde {pierde:>3}")'''), md('''
Ahí está. Devolverle el freno o la prisa de antes no cambia casi nada: uno o dos puntos, que son suerte. Devolverle la **amplitud**, sí: cumple 9 metas menos y pierde el cubo el doble de veces. De los tres mandos, solo uno importaba. No lo habríamos sabido mirando los números: el freno también se había movido.

Con 113 números esta pregunta no se puede hacer así, de uno en uno. En 6.8 verás qué se hace entonces.
'''), md('''
## 8. Dónde está el aprendizaje

En tres sitios distintos, y conviene no mezclarlos. El baile lo aprendió ella en P6.6. El freno lo has puesto **tú**, con una línea. Y los tres mandos los ha vuelto a ajustar ella, con un premio de dos cosas.

**Con una persona.** Un niño aprende antes a tirar la pelota que a tirarla **a un sitio**. Primero sale el movimiento; la puntería llega después, afinando lo que ya había. Y no la afina músculo a músculo: cambia cosas grandes, como la fuerza o la prisa.

**Dónde falla la comparación.** El niño, si se pasa, vuelve atrás. Esta mano solo sabe girar hacia un lado. Puesto marcha atrás, el mismo baile apenas gira el cubo.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Medir primero lo más tonto | En 8.6, donde una red corrige un programa de reglas |
| Afinar pocos mandos en vez de todos | Siempre que cada intento salga caro, como en un robot de verdad (etapa 15) |
| Un premio de dos cosas | En C6.7 |
'''), md('''
## 9. Hito 6.7

**Supera con claridad a la de P6.6 en la misma prueba.** Cien manos y cuatro metas cada una, nuevas. Tiene que cumplir **85** de cada 100, por lo menos **40 más** que la de P6.6 tal cual, y no quedar por debajo de tu freno puesto a ojo.
'''), code('''fallos = 0
if not listo_4:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 4")
    fallos = 1
else:
    antes, _ = examen([1, 1, 1], 6700, 100, sin_parar=True)
    a_ojo, _ = examen([30, 1, 1], 6700, 100)
    cumple, pierde = examen(afinada, 6700, 100)
    print(f"La de P6.6 cumple {antes} metas de cada 100. Con el freno a ojo, {a_ojo}")
    print(f"La afinada cumple {cumple} (hacen falta 85), y pierde el cubo {pierde} de cada 100 veces", "" if cumple >= 85 else "  ← mal")
    print(f"Le saca {cumple - antes} a la de P6.6 (hacen falta 40), y {cumple - a_ojo} al freno a ojo", "" if cumple - antes >= 40 and cumple >= a_ojo else "  ← mal")
    fallos = int(cumple < 85) + int(cumple - antes < 40 or cumple < a_ojo)

if fallos == 0:
    print("HITO 6.7 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `lejos[:, 29::30]` | De todas las manos, la columna 29 y luego una de cada 30 |
| `np.repeat(pruebas, intentos, axis=0)` | Repite cada candidata 20 veces seguidas |
| `.reshape(candidatas, intentos).mean(axis=1)` | Junta las 20 notas de cada candidata y saca la media |

## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `BAILARINA` | Los 112 números de una bailarina de P6.6 |
| `pedir(mandos, segundos, semilla)` | Como `bailar`, pero cada 3 segundos pide otra postura. Devuelve a cuántos grados está y si sigue en la palma |
| `cree` | Cómo cree la mano que está girado el cubo, para poder engañarla |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Se pasa siempre | Repasa `frenar`: con `falta` 0 tiene que dar 0 |
| No se mueve | Repasa `lo_que_falta`: con meta 30 y girado 0 tiene que dar 30 |
| El hito se queda cerca | Aprender tiene su suerte: prueba `afinar(2)` y elige con otros cubos, no con los del hito |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Meta | La postura pedida (*goal*) |
| Referencia | Lo más sencillo que funciona, y con lo que hay que compararse (*baseline*) |
| Afinar | Seguir ajustando algo que ya sabe hacer otra cosa parecida (*fine-tuning*) |

**Sigue en C6.7**, el cuaderno de ciencia: cómo se juntan dos premios en uno.
''')]
