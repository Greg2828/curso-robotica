"""El cuaderno P6.1: sujetar un cubo y poner la mano boca abajo. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun6 import PALMA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- El ensayo de hoy: cerrar la mano, darle la vuelta y esperar ---
PUNO = np.array([60, 0, 40, 30] * 3 + [60, 20, 40, 30], float)              # un puño flojo, para empezar por algún sitio
ANCHO = np.array([25, 8, 25, 25] * 3 + [30, 30, 30, 30], float)             # cuánto se prueba alrededor, en grados
VUELTA = np.arange(15, 181, 15)                                             # de 15 en 15 grados, hasta estar boca abajo

def intentar(posturas, semilla, segundos=2, pelicula=None):
    """Cada mano cierra a su postura, se da la vuelta y espera boca abajo. Devuelve una tabla de momentos x manos: ¿seguía ahí el cubo?"""
    manos, dentro = Palmas(len(posturas), semilla), []
    manos.mover(ABIERTA, 0.2)
    if pelicula is not None:
        pelicula.append((0, manos.fisica[0].copy()))
    manos.mover(posturas, 0.6)
    for grados in VUELTA:
        manos.mover(posturas, 1 / 12, grados)
        dentro.append(np.linalg.norm(manos.cubo, axis=1) < 45)
        if pelicula is not None:
            pelicula.append((grados, manos.fisica[0].copy()))
    for cuarto in range(round(4 * segundos)):
        manos.mover(posturas, 0.25, 180)
        dentro.append(np.linalg.norm(manos.cubo, axis=1) < 45)
        if pelicula is not None:
            pelicula.append((180, manos.fisica[0].copy()))
    return np.array(dentro)

def ver(postura, semilla=0, segundos=2):
    """El intento de una mano: a la izquierda, desde el ojo; a la derecha, desde fuera."""
    escenas, mano = [], Palmas(1)
    intentar(np.array([postura]), semilla, segundos, escenas)
    fotos = []
    for grados, fisica in escenas:
        mano.fisica = fisica[None]
        fotos.append(np.concatenate([mano.mirar(0), mano.mirar(0, "fuera", grados)], axis=1))
    mediapy.show_video(fotos, fps=8, width=760)

def quien_aprieta(manos, cual=0):
    """Las fuerzas que recibe el cubo: qué pieza de la mano empuja, dónde (en milímetros desde el centro del cubo) y con cuánta fuerza (newtons: tres números)."""
    mundo = girada(180)
    mesa = mujoco.MjData(mundo)
    mujoco.mj_setState(mundo, mesa, manos.fisica[cual], FOTO_FIJA)
    mesa.ctrl[:16] = np.radians(manos.ordenes[cual])
    mujoco.mj_forward(mundo, mesa)
    cubo, lista = mundo.body("cubo").id, {}
    for n in range(mesa.ncon):
        toque = mesa.contact[n]
        cuerpos = [mundo.geom_bodyid[toque.geom1], mundo.geom_bodyid[toque.geom2]]
        if cubo in cuerpos:
            fuerza = np.zeros(6)
            mujoco.mj_contactForce(mundo, mesa, n, fuerza)
            empuje = toque.frame.reshape(3, 3).T @ fuerza[:3] * (1 if cuerpos[1] == cubo else -1)
            nombre = mundo.body(cuerpos[0] if cuerpos[1] == cubo else cuerpos[1]).name
            pieza = "palma" if nombre == "palm" else {"if": "índice", "mf": "corazón", "rf": "anular", "th": "pulgar"}[nombre[:2]]
            lista.setdefault(pieza, []).append((toque.pos - mesa.xpos[cubo], empuje))
    return {pieza: (np.mean([p for p, _ in toques], axis=0) * 1000, np.sum([f for _, f in toques], axis=0)) for pieza, toques in lista.items()}

print("Taller listo.")
'''

P = [md(r'''
# P6.1 · Boca abajo

**Etapa 6, sujeta. Cuaderno de práctica.** Va después de C5.11.

## Qué vas a hacer hoy

En la etapa 5 el cubo no podía caerse: lo aguantaba un imán. Se acabó. Hoy está **suelto** en la palma de la mano, y vamos a poner la mano **boca abajo**.

Con la mano abierta se cae, claro. Hay que cerrarla. ¿Cómo? Son 16 motores, y cada uno puede ponerse en cientos de ángulos. No hay libro que diga qué postura es la buena. La va a encontrar ella:

1. Prueba 64 posturas a la vez, todas distintas.
2. Se queda con las mejores.
3. Vuelve a probar **alrededor de ellas**. Y así, hasta que no se le caiga.

Al final abrirás el agarre para ver qué lo sostiene. La respuesta es una suma que da **cero**.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué aguanta un objeto apretado entre dos dedos?", "El roce. Si la fuerza está poco tumbada, no resbala, por grande que sea (P4.4)."),
    ("¿Cuánto da el motor de la mano, como mucho?", "0,93 N·m un momento. Apretando mucho rato se quema (C2.3)."),
    ("¿Explorar o aprovechar?", "Al principio conviene probar cosas raras, y al final, afinar lo que ya funciona (P5.2)."),
    ("¿Qué es una suma de flechas?", "Se suman número a número: lo de delante con lo de delante, lo de lado con lo de lado (C3.6)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + PALMA + EXTRA, True), md(r'''
## 2. ¿Gira la mano, o gira el mundo?

Para poner la mano boca abajo haría falta un brazo, y no lo tendremos hasta la etapa 8. Pero hay un truco, y es de los buenos.

Imagina que vas en un avión, sin ventanas, y notas que te caes hacia un lado del asiento. ¿Se ha inclinado el avión, o alguien ha movido la gravedad? Desde dentro **no hay manera de saberlo**. Es lo mismo.

Así que dejamos la mano quieta y giramos la gravedad. Para el cubo, los dedos y los motores no hay ninguna diferencia. Y para su ojo casi tampoco: va atornillado a la palma, y ve siempre la palma.

Con la mano a 0 grados (la palma mira al techo), la gravedad tira hacia abajo de la palma: $[0,\ 0,\ -9{,}81]$. A 90 grados tira de lado. A 180 tira **hacia fuera**: la palma mira al suelo.
'''), *turno('''
Escribe los dos números que faltan. El de lado es `9.81 * np.sin(giro)`. El otro, que al principio es −9,81, es `-9.81 * np.cos(giro)`. `giro` ya está en radianes.
''', '''def mi_gravedad(grados):
    giro = np.radians(grados)
    de_lado = ...
    hacia_fuera = ...
    return de_lado, hacia_fuera

listo_1 = mi_gravedad(0)[0] is not ... and mi_gravedad(0)[1] is not ...
comprueba([numeros(mi_gravedad(grados)) for grados in [0, 90, 180]] if listo_1 else Ellipsis, [[0.0, -9.81], [9.81, 0.0], [0.0, 9.81]])
if listo_1:
    ver(ABIERTA, segundos=0.5)''', [
    '''    de_lado = 9.81 * np.sin(giro)''', '''    hacia_fuera = -9.81 * np.cos(giro)'''],
    "`9.81 * np.sin(giro)` y `-9.81 * np.cos(giro)`.",
    "Con la mano abierta, el cubo no llega ni a los 90 grados. Mira la imagen de la izquierda, la de su ojo: la mano no se mueve, y el cubo **se va** hacia un lado, como si alguien tirara de él.",
    titulo="Girar la gravedad"), md('''
## 3. La nota

`intentar` hace la prueba entera con muchas manos a la vez: cierran, se dan la vuelta en un segundo y esperan dos segundos boca abajo. Devuelve una tabla: una fila por momento, una columna por mano, y en cada casilla, si el cubo **seguía ahí**.

¿Cómo se convierte eso en una nota? Se podría poner un 1 a las que llegan al final y un 0 a las demás. Pero entonces la que lo suelta a los tres segundos vale lo mismo que la que lo suelta nada más girar, y no lo es. Mejor, **cuánto tiempo aguanta**.
'''), *turno('''
La nota de cada mano: en qué parte de los momentos seguía el cubo ahí. Es la media de cada columna: `dentro.mean(axis=0)`.
''', '''def nota(dentro):
    return ...

prueba = np.array([[True, True], [True, False], [True, False], [True, False]])
comprueba(numeros(respuesta_de(nota, prueba)) if hecho(nota, prueba) else Ellipsis, [1.0, 0.25])
listo_2 = listo_1 and hecho(nota, prueba)
if listo_2:
    azar = np.random.default_rng(61)
    al_azar = azar.uniform(*LIMITES.T, (200, 16))
    dentro = intentar(al_azar, 1)
    print(f"De 200 posturas al azar, llegan al final con el cubo {dentro[-1].sum()}")
    plt.figure(figsize=(7, 2.6))
    plt.hist(nota(dentro), bins=20, color=GRIS)
    plt.xlabel("nota: qué parte del tiempo aguanta")
    plt.ylabel("posturas")
    plt.show()''', [
    '''    return dentro.mean(axis=0)'''],
    "`dentro.mean(axis=0)`.",
    "Mira la columna de la derecha del todo: unas 30 de 200 posturas **al azar** no lo sueltan. Una mano con cuatro dedos y palma es un buen invento, y hasta cerrándose sin ton ni son atrapa cosas. Las demás se reparten: unas lo pierden nada más girar y otras aguantan casi hasta el final. Esa diferencia es la que le dirá hacia dónde ir.",
    titulo="Cuánto aguanta"), md('''
## 4. La nube que se encoge

En P5.2 probabas alrededor de lo mejor que tenías. Aquí hay 16 números a la vez, así que probamos con **una nube** de posturas. Una nube tiene dos cosas:

- un **centro**: la postura que ahora mismo parece mejor;
- un **ancho** para cada motor: cuánto se atreve a cambiarlo.

```text
   1. Suelta 64 posturas alrededor del centro
   2. Pruébalas todas, y ponles nota
   3. Quédate con las 12 mejores
   4. El centro nuevo es la media de esas 12, y el ancho nuevo, lo que se desvían entre ellas
   5. Vuelve al 1
```

Lo bonito está en el paso 4. Si las 12 mejores se parecen en un motor, ese ancho se encoge: «este lo tengo claro». Si cada una lo lleva de una manera, se queda ancho: «este da igual, o aún no lo sé». **Explora mucho donde duda y poco donde no**, sin que nadie se lo diga.
'''), *turno('''
Escribe el paso 3. `np.argsort(-notas)` pone los puestos de la mejor nota a la peor. Quédate con los 12 primeros: `[:12]`.
''', '''def las_mejores(notas):
    """En qué puestos están las 12 mejores notas."""
    return ...

comprueba(sorted(int(puesto) for puesto in respuesta_de(las_mejores, np.arange(20))) if hecho(las_mejores, np.arange(20)) else Ellipsis, list(range(8, 20)))
listo_3 = listo_2 and hecho(las_mejores, np.arange(20))''', [
    '''    return np.argsort(-notas)[:12]'''],
    "`np.argsort(-notas)[:12]`.",
    "El signo menos es porque `argsort` ordena de menor a mayor, y queremos lo contrario.",
    titulo="Elegir a las mejores"), *turno('''
Escribe el paso 4. `mejores` es una tabla de 12 × 16. El centro es la media de cada columna, `mejores.mean(axis=0)`, y el ancho, su desviación, `mejores.std(axis=0)`.
''', '''def nube_nueva(mejores):
    """El centro y el ancho de la nube siguiente."""
    centro = ...
    ancho = ...
    return centro, ancho

prueba = np.array([[10.0, 5.0], [30.0, 5.0]])
listo_4 = listo_3 and nube_nueva(prueba)[0] is not ... and nube_nueva(prueba)[1] is not ...
comprueba([numeros(parte) for parte in nube_nueva(prueba)] if listo_4 else Ellipsis, [[20.0, 5.0], [10.0, 0.0]])

def aprender(semilla, vueltas=12, cuenta=False):
    """La nube entera. Devuelve el centro, el ancho y qué parte de las manos llegaba al final en cada vuelta."""
    azar, centro, ancho, llegan = np.random.default_rng(semilla), PUNO, ANCHO, []
    for vuelta in range(vueltas):
        posturas = np.clip(centro + ancho * azar.normal(size=(64, 16)), *LIMITES.T)
        dentro = intentar(posturas, 1000 * semilla + vuelta)
        centro, ancho = nube_nueva(posturas[las_mejores(nota(dentro))])
        ancho = np.maximum(ancho, 3)                         # que nunca deje de probar del todo
        llegan.append(dentro[-1].mean())
    return centro, ancho, llegan

if listo_4:
    empieza = time.time()
    centro, ancho, llegan = aprender(0)
    print(f"768 intentos en {round(time.time() - empieza)} segundos")
    plt.figure(figsize=(7, 2.8))
    plt.plot(range(1, 13), 100 * np.array(llegan), "o-", color=VERDE, linewidth=2)
    plt.xlabel("vuelta")
    plt.ylabel("de cada 100, no se les cae")
    plt.show()
    ver(centro)''', [
    '''    centro = mejores.mean(axis=0)''', '''    ancho = mejores.std(axis=0)'''],
    "`mejores.mean(axis=0)` y `mejores.std(axis=0)`.",
    "En cinco o seis vueltas pasa de soltarlo casi siempre a no soltarlo casi nunca. Y nadie le ha explicado qué es un agarre. Mira cómo lo hace: ha encontrado ella sola lo de usar el pulgar de tapa, y apretar el cubo contra la palma y otro dedo.",
    titulo="Mover y encoger"), md('''
> **Para recordar:** probar muchas, quedarse con unas pocas y volver a probar alrededor. Sin red, sin cuestas y sin fórmulas. Para unas decenas de números es difícil de mejorar.

**Buen sitio para parar.**
'''), md('''
## 5. Lo que lo sostiene

La mano está boca abajo y el cubo no se cae. Tampoco se mueve. Newton (P1.2) decía que si algo no acelera, **las fuerzas que recibe suman cero**. ¿Será verdad? El simulador nos deja mirar cada una.
'''), *turno('''
`fuerzas` es una tabla: una fila por cada parte de la mano que toca el cubo, y tres números por fila. `peso` son los tres números del peso. Suma la tabla por columnas, `fuerzas.sum(axis=0)`, y añádele el peso.
''', '''def fuerza_total(fuerzas, peso):
    return ...

prueba = np.array([[1.0, 0.0, -2.0], [-1.0, 0.0, 1.0]]), np.array([0.0, 0.0, 1.0])
comprueba(numeros(respuesta_de(fuerza_total, *prueba)) if hecho(fuerza_total, *prueba) else Ellipsis, [0.0, 0.0, 0.0])
listo = listo_4 and hecho(fuerza_total, *prueba)
if listo:
    manos = Palmas(1, 5)
    manos.mover(centro, 0.6)
    for grados in VUELTA:
        manos.mover(centro, 1 / 12, grados)
    manos.mover(centro, 1, 180)
    toques, peso = quien_aprieta(manos), np.array([0, 0, 0.06 * 9.81])
    print("               adelante   de lado   hacia el suelo    (newtons)")
    for pieza, (sitio, fuerza) in toques.items():
        print(f"{pieza:<12} {con_coma(fuerza[0], 2):>9} {con_coma(fuerza[1], 2):>9} {con_coma(fuerza[2], 2):>12}")
    print(f"{'el peso':<12} {con_coma(0, 2):>9} {con_coma(0, 2):>9} {con_coma(peso[2], 2):>12}")
    total = fuerza_total(np.array([fuerza for _, fuerza in toques.values()]), peso)
    print(f"{'EN TOTAL':<12} {con_coma(total[0], 2):>9} {con_coma(total[1], 2):>9} {con_coma(total[2], 2):>12}")''', [
    '''    return fuerzas.sum(axis=0) + peso'''],
    "`fuerzas.sum(axis=0) + peso`.",
    "Cero, cero y cero. Y mira los tamaños. El cubo pesa 0,6 newtons, y el pulgar empuja con más de 8. Casi toda la fuerza que hace la mano es **contra ella misma**: el pulgar aprieta hacia la palma, y la palma y el otro dedo le devuelven el empujón. ¿Para qué tanto? Para que haya roce, y para tener de sobra si algo cambia.",
    titulo="La suma que da cero"), md('''
## 6. Lo que ve la mano

Este agarre es ciego: aprieta y espera. Pero la mano tiene un ojo y tiene piel. ¿Podrían **avisar** antes de que se caiga? Y si es así, ¿cuál de los dos?

Vamos a estropear un poco la postura, para que unas manos lo suelten y otras no. A cada una le apuntamos dos cosas, 12 veces por segundo: cuántos píxeles se mueve el azul en la foto, y cuántos newtons notan las cuatro yemas juntas.
'''), code('''if listo:
    azar = np.random.default_rng(3)
    peores = np.clip(centro + 18 * azar.normal(size=(24, 16)), *LIMITES.T)
    manos, azules, pieles, lejos = Palmas(24, 4), [], [], []
    manos.mover(ABIERTA, 0.2)
    manos.mover(peores, 0.6)
    al_cerrar = manos.cubo.copy()
    for grados in np.concatenate([VUELTA, [180] * 24]):
        manos.mover(peores, 1 / 12, grados)
        azules.append([ver_cubo(manos.mirar(cual)) for cual in range(24)])
        yemas = []
        for cual in range(24):
            mujoco.mj_setState(modelo, datos, manos.fisica[cual], FOTO_FIJA)
            datos.ctrl[:16] = np.radians(peores[cual])
            mujoco.mj_forward(modelo, datos)
            yemas.append(newtons().sum())
        pieles.append(yemas)
        lejos.append(np.linalg.norm(manos.cubo - al_cerrar, axis=1))
    azules, pieles, lejos = np.array(azules), np.array(pieles), np.array(lejos)
    corre = np.linalg.norm(np.diff(azules, axis=0), axis=2)                      # píxeles que se mueve de una foto a la siguiente
    se_caen = np.flatnonzero(lejos[-1] > 60)
    cuando = [int(np.argmax(lejos[:, cual] > 45)) for cual in se_caen]
    una, cae = se_caen[-1], cuando[-1]
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 2.8))
    segundos = np.arange(36) / 12
    cuadros[0].plot(segundos[1:cae + 1], corre[:cae, una], "o-", color=AZUL)
    cuadros[0].set_title("el ojo: píxeles por foto", fontsize=10)
    cuadros[1].plot(segundos[:cae + 1], pieles[:cae + 1, una], "o-", color=ROJO)
    cuadros[1].set_title("la piel: newtons en las yemas", fontsize=10)
    cuadros[1].set_ylim(0, None)
    for cuadro in cuadros:
        cuadro.axvline(segundos[cae], color=GRIS, linestyle="--")
        cuadro.set_xlabel("segundos (la raya, cuando se cae)")
    plt.show()
    avisa_el_ojo = [np.any(corre[max(0, cae - 6):cae - 1, cual] > 3) for cual, cae in zip(se_caen, cuando)]
    avisa_la_piel = [np.any(pieles[max(0, cae - 6):cae - 1, cual] < 0.5) for cual, cae in zip(se_caen, cuando)]
    aguantan = np.flatnonzero(lejos[-1] < 45)
    print(f"Se les cae a {len(se_caen)} de 24")
    print(f"En el medio segundo de antes, el ojo ve moverse el cubo en {sum(avisa_el_ojo)}, y la piel nota que ya no aprieta en {sum(avisa_la_piel)}")
    print(f"De las {len(aguantan)} que aguantan, el ojo da falsa alarma, ya boca abajo, en {int((corre[13:, aguantan] > 3).any(axis=0).sum())}")'''), md('''
Se les ha caído a 8 de 24. El **ojo** vio moverse el cubo en las 8, y con tiempo: mira la gráfica de la izquierda, que sube antes de la raya. La **piel** solo se enteró en 4. En la gráfica de la derecha, los newtons no bajan. ¡Suben! Las yemas siguen apretando muy a gusto… contra la palma y contra los otros dedos. Notan que aprietan. No notan **qué**.

Pero el ojo también se asusta sin motivo: de las 16 que aguantaron, en 6 vio moverse el cubo un poco, y no se cayó. Un cubo que se recoloca y uno que se va se parecen al principio.

Así que hay aviso, y llega un cuarto de segundo antes. ¿Da tiempo a hacer algo? Es la pregunta del 6.4.
'''), md('''
## 7. La mente del robot

Aquí no hay red que abrir, pero sí se le puede preguntar **qué le importa**. Hay dos maneras. Una es mirar el ancho con que ha acabado cada motor. La otra es más honrada: torcerle un motor 25 grados, y ver cuántas veces se le cae.
'''), code('''if listo:
    torcidas = np.array([centro + signo * 25 * np.eye(16)[cual] for cual in range(16) for signo in [-1, 1] for vez in range(12)])
    quedan = intentar(np.clip(torcidas, *LIMITES.T), 7)[-1].reshape(16, 2, 12).mean(axis=2)
    nombres = [f"{dedo} {parte}" for dedo in ["índice", "corazón", "anular"] for parte in ["nudillo", "lado", "medio", "punta"]] + [f"pulgar {n}" for n in [1, 2, 3, 4]]
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 4), sharey=True)
    cuadros[0].barh(nombres, ancho, color=GRIS)
    cuadros[0].set_title("ancho con que ha acabado (grados)", fontsize=10)
    cuadros[1].barh(nombres, 100 * (1 - quedan.min(axis=1)), color=ROJO)
    cuadros[1].set_title("de cada 100, se caen si se tuerce 25 grados (el peor lado)", fontsize=10)
    cuadros[0].invert_yaxis()
    plt.show()
    print("Correlación entre las dos:", con_coma(np.corrcoef(ancho, 1 - quedan.min(axis=1))[0, 1], 2))'''), md('''
Le puedes torcer casi cualquier motor 25 grados, y ni se inmuta. Menos uno: la **punta del pulgar**. Ahí está el agarre.

Y ahora mira la columna gris. Ese motor es de los que han acabado con la nube **ancha**. Si te hubieras fiado del ancho, habrías dicho que daba igual. El ancho cuenta por dónde ha estado probando, y eso no es lo mismo que lo que importa. Es lo de C3.1 otra vez: mirando no basta. Para saber qué importa, hay que **tocarlo** y ver qué pasa.
'''), md('''
## 8. Dónde está el aprendizaje

En **dieciséis números**, y nada más: el centro de la nube. No hay red. No mira, no nota el cubo, y no sabe si se le está cayendo. Es un gesto aprendido, siempre el mismo.

**Con un bebé.** A los tres o cuatro meses, si le pones algo en la palma, cierra la mano entera, siempre igual. Se llama prensión palmar. No ajusta los dedos a la forma del objeto: eso llega después, cuando la mano y los ojos aprenden a hablar entre sí.

**Dónde falla la comparación.** El bebé no necesita 768 intentos con la mano boca abajo para aprenderlo: nace con ese reflejo puesto, y lo han ido afinando millones de años de antepasados colgados de su madre. Nuestra mano empieza de cero.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| La nube que se encoge | En 6.2 y en la etapa 7, para buscar agarres |
| Fuerzas que suman cero | En C6.1 le falta la otra mitad: que tampoco gire |
| Un gesto fijo y ciego | Es el listón de 6.3: ¿cuánto aguanta si cambian el peso y el roce? |
'''), md('''
## 9. Hito 6.1

**Lo sujeta 9 de cada 10 veces, boca abajo.** Cien cubos puestos en sitios que no ha probado. Y para que no sea suerte, dos manos: la que has entrenado y otra que aprende ahora mismo, desde cero. Además, su nube tiene que haberse encogido.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 5")
    fallos = 1
else:
    print("Aprendiendo otra vez, desde cero…")
    otra, su_ancho, _ = aprender(61)
    encoge = ANCHO.mean() / su_ancho.mean()
    print(f"La nube empieza con {con_coma(ANCHO.mean(), 0)} grados de ancho y acaba con {con_coma(su_ancho.mean(), 0)}: se ha encogido {con_coma(encoge)} veces (hacen falta 2)", "" if encoge >= 2 else "  ← mal")
    fallos = fallos + (not encoge >= 2)
    for nombre, postura in [("la tuya", centro), ("la nueva", otra)]:
        quedan = int(intentar(np.tile(postura, (100, 1)), 2026)[-1].sum())
        print(f"{nombre}: {quedan} de 100 (hacen falta 90)", "" if quedan >= 90 else "  ← mal")
        fallos = fallos + (quedan < 90)

if fallos == 0:
    print("HITO 6.1 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.clip(posturas, *LIMITES.T)` | Que ningún motor pase de sus topes |
| `np.tile(postura, (100, 1))` | La misma postura, copiada en cien filas |
| `posturas[las_mejores(notas)]` | Solo las filas de las mejores |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `montar_palma()` | La mano con ojo y tacto, un cubo de 5 cm y 60 gramos suelto en la palma, y los motores con un tope de 0,5 N·m |
| `Palmas(cuantas, semilla)` | Tantas manos como pidas, cada una con su cubo un poco movido y un poco girado |
| `.mover(ordenes, segundos, grados)` | Lleva los motores a esas órdenes con la mano girada esos grados |
| `.mirar(cual, desde, grados)` | Una foto, desde el ojo o desde fuera. Desde fuera, la cámara gira para que veas moverse la mano |
| `quien_aprieta(manos)` | Todas las fuerzas que recibe el cubo |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| No mejora de una vuelta a otra | Te estás quedando con las peores: falta el signo menos en `las_mejores` |
| Mejora y luego se estanca abajo | El ancho se ha encogido demasiado pronto. Prueba con más manos |
| El total no da cero | Falta el peso, o has sumado por filas |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Agarre | Una postura de la mano que sujeta algo |
| La nube que se encoge | En los libros, *método de la entropía cruzada* o CEM |
| Equilibrio | Cuando todas las fuerzas suman cero |

**Sigue en C6.1**, el cuaderno de ciencia: por qué no basta con que las fuerzas sumen cero, y qué tiene que ver un balancín.
''')]
