"""El cuaderno P3.1: dos manos en la foto, y cuál obedece. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import DOS_MANOS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- I. Lo que usa este cuaderno ---
montar_dos_manos()

def en_color(yo, cambios, imagen):
    """Pinta en cada píxel el dedo que más manda en él. Donde no manda ninguno, deja la foto en gris."""
    mando = np.array([mando_de(yo[:, d], cambios) for d in range(4)])
    fuerza = np.clip((mando.max(axis=0) - 0.25) / 0.35, 0, 1)[:, :, None]
    colores = np.array([[212, 32, 32], [15, 190, 95], [190, 80, 240], [240, 190, 0]], float)[mando.argmax(axis=0)]
    gris = np.repeat((imagen.mean(axis=2) * 0.45 + 20)[:, :, None], 3, axis=2)
    return (gris * (1 - fuerza) + colores * fuerza).astype(np.uint8)

def tabla_de_instantes(yo, se_movio):
    """Una tira de cuadros: lo que hice yo y lo que vi en cada mano, instante a instante."""
    figura, cuadro = plt.subplots(figsize=(9, 1.9))
    filas = [("yo", np.array(yo), "#3b444b"), ("izquierda", se_movio[:, 0], AZUL), ("derecha", se_movio[:, 1], VERDE)]
    for y, (nombre, tira, color) in enumerate(filas):
        for t, si in enumerate(tira):
            cuadro.add_patch(plt.Rectangle((t + 0.06, 2 - y + 0.1), 0.88, 0.8, color=color if si else "#e9ecee"))
    cuadro.set_xlim(0, len(yo))
    cuadro.set_ylim(0, 3)
    cuadro.set_yticks([2.5, 1.5, 0.5], [f[0] for f in filas])
    cuadro.set_xticks(np.arange(len(yo)) + 0.5, range(1, len(yo) + 1))
    cuadro.grid(False)
    for lado in ["left", "bottom"]:
        cuadro.spines[lado].set_visible(False)
    cuadro.tick_params(length=0)
    cuadro.set_title("lleno: se movió; vacío: quieto", fontsize=10, loc="left")
    plt.show()

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

def hecho(funcion, *datos_de_entrada):
    """¿Está ya escrita esa función?"""
    return type(respuesta_de(funcion, *datos_de_entrada)) not in (type(...), str)

print("Taller listo. Hoy hay dos manos en la foto.")
'''

P = [md(r'''
# P3.1 · ¿Cuál es la mía?

**Etapa 3, se reconoce. Cuaderno de práctica.** Va después de C2.5 y abre la etapa.

## Qué vas a hacer hoy

Mira tu mano. ¿Cómo sabes que es **tuya**? No lo lleva escrito. Si te pusieran al lado una idéntica, con el mismo reloj, ¿cómo saldrías de dudas?

Moviéndola. Es tan evidente que ni lo piensas. Hoy se lo enseñamos a la mano: en su foto habrá **dos manos iguales**, y solo una obedece sus órdenes.

Al terminar:

- La mano sabrá cuál es la suya en menos de cuatro segundos, aunque la otra intente despistarla.
- Entenderás por qué **mirar no basta** y hay que **actuar**. Es la diferencia entre ver una casualidad y encontrar una causa.
- La mano pintará **su propia silueta** en la foto, y sabrá de qué dedo es cada píxel. Nadie le habrá dicho qué es un dedo.

Hay cuatro «✏ Tu turno». Calcula unas dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es el balbuceo motor?", "Moverse sin objetivo, al azar, para descubrir qué pasa."),
    ("Si una cosa pasa la mitad de las veces, ¿cuánto de probable es que pase tres veces seguidas?", "Se multiplica: 0,5 × 0,5 × 0,5 = 0,125. Una de cada ocho."),
    ("¿Cómo notaba el ojo que la mano se había parado, en P2.2?", "Porque de una foto a la siguiente casi no cambiaban píxeles."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + DOS_MANOS + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado

Dos manos y un ojo entre las dos. En cada instante, tú decides si tu mano se mueve o se queda quieta. La otra decide por su cuenta. Mira el vídeo e intenta adivinar cuál obedece:

`se mueve, quieta, se mueve, se mueve, quieta, quieta, se mueve, quieta`
'''), code('''plan = [True, False, True, True, False, False, True, False]
fotos = [empezar(3)] * 5
for me_muevo in plan:
    fotos += [un_instante(me_muevo)] * 7
mediapy.show_video(fotos, fps=8, width=640)'''), md('''
**Qué acabas de ver.** Dos manos moviéndose. Es difícil, ¿verdad? Tienes que acordarte del plan y vigilar dos cosas a la vez. Lo resolveremos apuntando, que es lo que hace una máquina mejor que nosotros.

`empezar(semilla)` abre una prueba nueva: el mundo sortea cuál de las dos está conectada a tus órdenes, **y no te lo dice**. `un_instante(me_muevo)` deja pasar tres décimas de segundo y te devuelve la foto.
'''), md('''
## 3. Lo que hice y lo que vi

### 3.1. ¿Se ha movido?

Primero, el ojo. Comparamos dos fotos seguidas: si en una mitad han cambiado muchos píxeles, la mano de ese lado se ha movido. Es el truco de P2.2, partido en dos.
'''), *turno('''
Una foto es una tabla de 360 filas, 480 columnas y 3 colores. La mitad izquierda son las columnas **de 0 a 239**; la derecha, las **de 240 a 479**. `cambian` ya es una tabla de síes y noes, uno por píxel. Cuenta los síes de cada mitad.

- Todas las filas y las columnas hasta la 240: `cambian[:, :240]`.
- Contar los síes: `.sum()`.
''', '''def cuanto_cambia(antes, ahora):
    cambian = np.abs(ahora.astype(int) - antes.astype(int)).max(axis=2) > 20
    izquierda = ...
    derecha = ...
    return [izquierda, derecha]

ensayo_a, ensayo_b = np.zeros((360, 480, 3), np.uint8), np.zeros((360, 480, 3), np.uint8)
ensayo_b[10, 100:103] = 200
ensayo_b[10, 300:305] = 200
comprueba([n if n is ... else int(n) for n in cuanto_cambia(ensayo_a, ensayo_b)], [3, 5])
if hecho(lambda: cuanto_cambia(ensayo_a, ensayo_b)[0] + 0):
    antes = empezar(3)
    for me_muevo in plan[:4]:
        ahora = un_instante(me_muevo)
        izquierda, derecha = cuanto_cambia(antes, ahora)
        print("yo:", "me muevo " if me_muevo else "me quedo ", "| cambian", izquierda, "píxeles a la izquierda y", derecha, "a la derecha")
        antes = ahora''', [
    '''    izquierda = cambian[:, :240].sum()''',
    '''    derecha = cambian[:, 240:].sum()'''],
    "`cambian[:, :240].sum()` y `cambian[:, 240:].sum()`.",
    "Cuando una mano se mueve cambian miles de píxeles; cuando no, casi ninguno. Con un listón de 1.000 no hay duda posible.",
    titulo="Cada mitad por su lado"), md('''
### 3.2. Un diario de coincidencias

Ahora, un experimento completo. En cada instante apuntamos tres cosas: si **yo** me he movido, si se ha movido la de la **izquierda** y si se ha movido la de la **derecha**.

`experimento(plan)` hace justo eso. Fíjate en que no sabe nada de manos: solo apunta.
'''), code('''def experimento(plan, semilla, otra="a su aire"):
    """Sigue el plan y devuelve dos tablas: lo que hice yo y lo que vi en cada mano."""
    antes, visto = empezar(semilla, otra), []
    for me_muevo in plan:
        ahora = un_instante(me_muevo)
        visto.append([cambio > 1000 for cambio in cuanto_cambia(antes, ahora)])
        antes = ahora
    return np.array(plan), np.array(visto)

if hecho(lambda: cuanto_cambia(ensayo_a, ensayo_b)[0] + 0):
    yo, visto = experimento([True, False, True, True, False, False, True, False, True, False, False, True], 3)
    tabla_de_instantes(yo, visto)'''), md('''
**Compara la fila de arriba con las otras dos.** Una es idéntica. La otra, a veces coincide y a veces no.
'''), *turno('''
`yo` es una fila de síes y noes. `una_mano`, otra igual de larga. Devuelve **en qué parte de los instantes han coincidido**: 1 si siempre, 0,5 si la mitad.

Es la misma idea que la frecuencia de C2.5: una comparación con `==`, y su media.
''', '''def coincidencias(yo, una_mano):
    return ...

comprueba(limpio(coincidencias(np.array([True, False, True, True]), np.array([True, True, True, False]))), 0.5)
if hecho(coincidencias, np.array([True]), np.array([True])) and "yo" in globals():
    print("con la izquierda:", con_coma(100 * coincidencias(yo, visto[:, 0]), 0), "%")
    print("con la derecha:  ", con_coma(100 * coincidencias(yo, visto[:, 1]), 0), "%")''', [
    '''    return (yo == una_mano).mean()'''],
    "`(yo == una_mano).mean()`.",
    "Quedarse quieta **también cuenta**. Que una mano no se mueva cuando tú no te mueves dice tanto como lo contrario.",
    titulo="¿Cuánto coincidimos?"), md('''
> **Para recordar:** mía es la que hace **siempre** lo que ordeno, y **solo** cuando lo ordeno.
'''), md('''
## 4. El baile: por qué no basta con mirar

Suena música. Las dos manos llevan el compás: se mueven en los instantes 1, 3, 5… Tú también bailas, claro. ¿Cuál es la tuya?
'''), code('''if hecho(coincidencias, np.array([True]), np.array([True])) and hecho(lambda: cuanto_cambia(ensayo_a, ensayo_b)[0] + 0):
    al_compas = [t % 2 == 0 for t in range(12)]
    yo, visto = experimento(al_compas, 5, "al compás")
    tabla_de_instantes(yo, visto)
    print("izquierda:", con_coma(100 * coincidencias(yo, visto[:, 0]), 0), "% | derecha:", con_coma(100 * coincidencias(yo, visto[:, 1]), 0), "%")'''), md('''
**Las dos, al 100 %.** Y no es mala suerte: podrías bailar un año entero y seguirías sin saberlo. La otra mano no te obedece. Os movéis a la vez porque las dos seguís **la misma música**.

Este es uno de los errores más antiguos y caros que hay: ver dos cosas que van juntas y creer que una causa la otra.

¿Cómo se sale de ahí? **Dejando de bailar.** Haz algo que la música no pueda predecir: tira una moneda antes de cada instante. Si la mano sigue a la moneda, la mano es tuya, porque la única manera de conocer la moneda es estar conectada a ti.
'''), *turno('''
Prepara un plan de `cuantos` instantes a cara o cruz. `azar.random(cuantos)` da esa cantidad de números entre 0 y 1. Los que sean menores que 0,5, sí; los demás, no.
''', '''def plan_a_cara_o_cruz(cuantos, azar):
    return ...

seis = plan_a_cara_o_cruz(6, np.random.default_rng(1))
comprueba(seis if seis is ... else seis.tolist(), [False, False, True, False, True, True])
if hecho(plan_a_cara_o_cruz, 3, np.random.default_rng(1)) and hecho(coincidencias, np.array([True]), np.array([True])):
    yo, visto = experimento(plan_a_cara_o_cruz(12, np.random.default_rng(1)), 5, "al compás")
    tabla_de_instantes(yo, visto)
    print("izquierda:", con_coma(100 * coincidencias(yo, visto[:, 0]), 0), "% | derecha:", con_coma(100 * coincidencias(yo, visto[:, 1]), 0), "%")''', [
    '''    return azar.random(cuantos) < 0.5'''],
    "`azar.random(cuantos) < 0.5`. La comparación da ya los síes y los noes.",
    "Es la **misma** prueba de antes, con las mismas manos y la misma música. Solo ha cambiado que ahora decides tú, y decides al azar. El balbuceo no era una tontería de bebé: es un experimento científico.",
    titulo="Una moneda"), md('''
> **Para recordar:** mirar dice qué cosas **van juntas**. Actuar por sorpresa dice cuál **causa** cuál.
'''), md('''
## 5. ¿Y si no es ninguna?

Falta un caso, y en un taller de verdad pasa a menudo: un cable suelto. **Ninguna** de las dos te obedece. Una mano que siempre contesta «la que más coincida» se adjudicaría una ajena. Tiene que poder decir «ninguna».

¿Cuánto hay que exigir? Una mano que va a su aire coincide contigo la mitad de las veces. Que coincida **doce veces seguidas** por casualidad es una entre 4.096. Así que, con doce instantes, se puede pedir un 100 %.
'''), *turno('''
Escribe la decisión completa. Recibe tu plan y la tabla de lo visto, con dos columnas. Devuelve `0` si tu mano es la de la izquierda, `1` si es la de la derecha y `"ninguna"` si no lo es ninguna.

En los huecos van las dos **condiciones**: que la coincidencia de esa columna sea 1, o sea, total.
''', '''def cual_es_la_mia(yo, visto):
    izquierda = coincidencias(yo, visto[:, 0])
    derecha = coincidencias(yo, visto[:, 1])
    es_la_izquierda = ...
    es_la_derecha = ...
    if es_la_izquierda is ... or es_la_derecha is ...:
        return ...
    if es_la_izquierda:
        return 0
    if es_la_derecha:
        return 1
    return "ninguna"

ensayo = np.array([[1, 0], [1, 1], [0, 1]], bool)
comprueba([cual_es_la_mia(ensayo[:, 0], ensayo), cual_es_la_mia(ensayo[:, 1], ensayo), cual_es_la_mia(~ensayo[:, 0], ensayo)], [0, 1, "ninguna"])
if hecho(cual_es_la_mia, ensayo[:, 0], ensayo) and hecho(plan_a_cara_o_cruz, 3, np.random.default_rng(1)):
    for semilla, otra in [(1, "a su aire"), (2, "inquieta"), (3, "me imita"), (4, "ninguna")]:
        yo, visto = experimento(plan_a_cara_o_cruz(12, np.random.default_rng(semilla)), semilla, otra)
        print(f"la otra: {otra:<10} | digo: {cual_es_la_mia(yo, visto)} | la verdad: {'ninguna' if otra == 'ninguna' else PRUEBA['mia']}")''', {
    "    es_la_izquierda = ...": "    es_la_izquierda = izquierda == 1",
    "    es_la_derecha = ...": "    es_la_derecha = derecha == 1"},
    "`izquierda == 1` y `derecha == 1`.",
    "Fíjate en la tercera: **me imita**. Hace lo mismo que tú, pero un instante después. Un espejo con retraso. Y tampoco cuela, porque coincidir es coincidir **a la vez**.",
    titulo="Izquierda, derecha o ninguna"), md('''
**Buen sitio para parar.**
'''), md('''
## 6. Lo que ve la mano: su propia silueta

Hasta aquí hemos partido la foto en dos mitades. Es hacer trampa: se lo hemos dicho nosotros. ¿Y si le hacemos la pregunta **a cada píxel**, por separado? *«Tú, el de la fila 120 y la columna 300: ¿cambias cuando yo me muevo?»*

Para eso medimos el **mando** que tengo sobre un píxel:

> cuánto cambia cuando me muevo, **menos** cuánto cambia cuando me quedo quieta

Un píxel del suelo no cambia nunca: 0 menos 0. Uno de la otra mano cambia igual en los dos casos: se anula. Solo los **míos** dan un número grande.
'''), code('''def mando_de(yo, cambios):
    """yo: síes y noes. cambios: una tabla por instante, con un sí en cada píxel que ha cambiado."""
    return cambios[yo].mean(axis=0) - cambios[~yo].mean(axis=0)

azar = np.random.default_rng(3)
antes = empezar(8)
primera = antes
dedos_que_muevo, cambios = [], []
for _ in range(80):
    dedos = azar.random(4) < 0.5                      # una moneda para cada dedo
    ahora = un_instante(dedos)
    dedos_que_muevo.append(dedos)
    cambios.append(np.abs(ahora.astype(int) - antes.astype(int)).max(axis=2) > 20)
    antes = ahora
dedos_que_muevo, cambios = np.array(dedos_que_muevo), np.array(cambios, np.float32)
mediapy.show_images([primera, en_color(dedos_que_muevo, cambios, primera)], titles=["lo que ve el ojo", "lo que sabe la mano"], width=460)'''), md('''
**Párate un momento en esta imagen.**

La mano ha separado **su cuerpo** del resto del mundo. La otra es idéntica, está en la misma foto y también se movía, y la ha dejado en gris. Y además sabe **qué dedo manda en cada píxel**: el índice en rojo, el corazón en verde, el anular en morado y el pulgar en amarillo.

No ha usado las pegatinas. No sabe que existen los dedos. Solo ha lanzado cuatro monedas ochenta veces, en menos de medio minuto de su vida.

**Lo que no ve.** La palma se ha quedado gris, y es **suya**. No lo sabe, porque no puede moverla: no tiene muñeca. Para ella, la palma es parte del suelo. Lo que no obedece, no existe como propio.

Pruébalo con una sola moneda para los cuatro dedos, `dedos = np.ones(4) * azar.random() < 0.5`, y verás que la silueta sale igual, pero de un solo color: sabría **qué** es suyo, y no **de quién** es cada parte.
'''), md('''
## 7. La mente del robot

Las cinco preguntas de siempre, con pruebas:
'''), code('''if hecho(cual_es_la_mia, ensayo[:, 0], ensayo) and hecho(plan_a_cara_o_cruz, 3, np.random.default_rng(1)):
    # Prueba 1: cuántos instantes necesita
    for instantes in [2, 4, 8]:
        bien = 0
        for semilla in range(20):
            yo, visto = experimento(plan_a_cara_o_cruz(instantes, np.random.default_rng(100 + semilla)), semilla)
            bien += cual_es_la_mia(yo, visto) == PRUEBA["mia"]
        print(f"Prueba 1. Con {instantes} instantes acierta {bien} de 20")

    # Prueba 2: no me muevo nunca, y la otra mano tampoco
    bien = 0
    for semilla in range(20):
        yo, visto = experimento([False] * 12, semilla, "quieta")
        bien += cual_es_la_mia(yo, visto) == PRUEBA["mia"]
    print(f"Prueba 2. Si me quedo quieta, y la otra también, acierta {bien} de 20")

    # Prueba 3: ¿cuánta parte de la foto cree suya?
    suyo = np.max([mando_de(dedos_que_muevo[:, d], cambios) for d in range(4)], axis=0) > 0.4
    print("Prueba 3. Cree suyos", int(suyo.sum()), "píxeles:", int(suyo[:, :240].sum()), "a la izquierda y", int(suyo[:, 240:].sum()), "a la derecha")'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Percibe cambios: qué píxeles son distintos de los de antes. Se le escapa todo lo que está quieto, incluida su palma.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Cree que es **lo que obedece**. En la prueba 3, ni un solo píxel de la otra mano. Es una idea del propio cuerpo muy distinta de la nuestra, y tiene una consecuencia curiosa: si la mano sujetara un lápiz, el lápiz se movería con ella, y lo pintaría como suyo.

**3. ¿Cómo decide?**
Exige coincidencia total. En la prueba 1, con dos instantes se equivoca algunas veces: cuando las **dos** coinciden por casualidad, elige la izquierda, porque es la primera que mira. No duda, y debería.

**4. ¿Qué ha cambiado dentro al aprender?**
Una tabla de síes y noes, y un mapa del tamaño de la foto. Sigue sin haber red. Pero hay algo nuevo: por primera vez el mapa separa **yo** de **lo demás**.

**5. ¿Qué ayuda necesita ahora?**
Moverse. La prueba 2 es la más seria: si se queda quieta, contesta siempre «la izquierda», y solo acierta cuando resulta que era esa. **Sin actuar no se entera de nada.** Y le falta el siguiente paso. Sabe **que** un dedo manda en un píxel, y no sabe **hacia dónde** irá la yema si lo mueve. Eso es predecir, y empieza en 3.2.
'''), md('''
## 8. Dónde está el aprendizaje

Nadie ha programado «tu mano es la de la derecha». La mano lo ha **averiguado**, y si mañana cambias los cables, lo averiguará otra vez.

**Con un bebé.** Se hizo este mismo experimento con bebés de cinco meses. Les pusieron dos pantallas: en una veían **sus propias piernas en directo**; en la otra, unas piernas grabadas. Las distinguían, incluso sin poder verse las piernas de verdad ([Bahrick y Watson, 1985](https://digitalcommons.fiu.edu/psychology_fac/119)). Y solían mirar más rato las que **no** eran suyas ([revisión](https://pmc.ncbi.nlm.nih.gov/articles/PMC8651012)). Lo propio ya se lo sabían.

**Dónde falla la comparación.** El bebé no lanza monedas ni cuenta instantes. Además tiene mucha más información: siente sus piernas por dentro, y sabe también **cómo** se mueven, no solo si se mueven. Nuestra mano compara síes y noes.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Actuar al azar para encontrar causas | En 3.10, para saber qué hace cada neurona: se apaga y se mira |
| Moverse y quedarse quieto, y restar | En 4.3, para distinguir tocarse de que te toquen |
| Poder decir «ninguna» | En 5.11, cuando la mano tenga que saber cuándo **no** fiarse de lo que imagina |
| Comprobar qué cable mueve qué | En 14.7, el primer día con la mano real |
'''), md('''
## 9. Hito 3.1

**Acertar cuál es la mano propia en 48 de 50 pruebas.**

Cada prueba dura doce instantes, y la otra mano intenta despistar: unas veces va a su aire, otras no para, otras baila, otras te imita. Y en unas cuantas, ninguna es tuya. El hito usa **tu** plan, **tus** ojos y **tu** decisión. Tarda unos veinte segundos.
'''), code('''aciertos, fallos = 0, []
if not (hecho(lambda: cuanto_cambia(ensayo_a, ensayo_b)[0] + 0) and hecho(plan_a_cara_o_cruz, 3, np.random.default_rng(1)) and hecho(cual_es_la_mia, ensayo[:, 0], ensayo)):
    print("Faltan ejercicios por hacer: repasa los apartados 3, 4 y 5")
else:
    trampas = ["a su aire", "inquieta", "al compás", "me imita", "ninguna"]
    for prueba in range(50):
        otra = trampas[prueba % 5]
        plan_nuevo = respuesta_de(plan_a_cara_o_cruz, 12, np.random.default_rng(5000 + prueba))
        yo, visto = experimento(plan_nuevo, 1000 + prueba, otra)
        verdad = "ninguna" if otra == "ninguna" else PRUEBA["mia"]
        if respuesta_de(cual_es_la_mia, yo, visto) == verdad:
            aciertos = aciertos + 1
        else:
            fallos.append(otra)
    print("Aciertos:", aciertos, "de 50")
    for otra in trampas:
        print(f"   la otra: {otra:<10} {10 - fallos.count(otra)} de 10")

if aciertos >= 48:
    print("HITO 3.1 SUPERADO")
else:
    print("Hito sin superar. Mira en qué clase de prueba falla más")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `trampas[prueba % 5]` | El resto de dividir entre 5: va recorriendo las cinco trampas una y otra vez |
| `f"{otra:<10}"` | Escribe el texto y lo rellena con espacios hasta diez letras, para que quede en columna |
| `fallos.count(otra)` | Cuántas veces aparece esa trampa en la lista de fallos |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de la etapa 2. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `montar_dos_manos()` | Abre el plano de la mano, le añade una gemela con `attach` y pone un ojo entre las dos |
| `prefix="otra_"` | Dos piezas no pueden llamarse igual: a las de la gemela se les añade `otra_` delante |
| `empezar(semilla, otra)` | Sortea qué mano está conectada y deja las dos en la postura relajada |
| `cambiar_de_postura(mano, dedos)` | Sortea una postura nueva para esos dedos, en la que no se toquen |
| `un_instante(me_muevo)` | Mueve a cada una lo que le toca, deja pasar tres décimas y hace la foto |
| `en_color(...)` | Calcula el mando de cada dedo en cada píxel y pinta el del que más manda |
| `cambios[yo]`, `cambios[~yo]` | Los instantes en que me moví, y los demás. El símbolo `~` le da la vuelta a los síes y noes |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `cuanto_cambia` da el mismo número en los dos lados | Las dos mitades llevan el mismo recorte. Una es `:240` y la otra `240:` |
| Falla en «al compás» | Tu plan no es al azar, o usa siempre la misma semilla. Usa el `azar` que recibe |
| Falla en «ninguna» | Tu decisión elige siempre una. Tiene que exigir una coincidencia de 1 |
| La silueta sale con manchas en la otra mano | Con pocos instantes hay casualidades. Sube de 80 a 200 |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Coincidencia | La parte de las veces en que dos cosas hacen lo mismo |
| Causa | Lo que, si lo cambias tú, cambia el resultado |
| Experimento | Actuar a propósito, y por sorpresa, para ver qué cambia |
| Mando | Cuánto cambia algo cuando actúo, menos cuánto cambia cuando no |

**Sigue en C3.1**, el cuaderno de ciencia: cómo se mide que dos cosas van juntas cuando no son síes y noes, y por qué los helados no provocan ahogamientos.
''')]
