"""El cuaderno P5.1: pulsar un timbre probando al azar, repitiendo y buscando el centro. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import TIMBRE
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
print("Taller listo. Hay un timbre delante de la mano.")
'''

P = [md(r'''
# P5.1 · El timbre

**Etapa 5, mueve cosas. Cuaderno de práctica.** Va después de C4.6. Aquí empieza el bloque II, **Aprender de la experiencia**.

## Qué vas a hacer hoy

Hasta ahora, cada vez que le pedías algo a la mano, ella podía medir **por cuánto** había fallado: diez filas, tres milímetros, medio newton. Con eso, corregir es fácil. Hoy se lo quitamos.

Hay un timbre. Si lo pulsa, se enciende una bombilla. Nadie le va a decir cómo se pulsa, ni si se ha quedado cerca. Solo sabrá una cosa después de cada intento: **luz, o no luz**.

1. Probará gestos al azar hasta que alguno funcione.
2. Descubrirás que acertar **una vez** no significa casi nada.
3. Buscará el gesto que acierta **siempre**, incluso con los motores temblando.

Esto se llama **aprendizaje por refuerzo**, y es el corazón del curso. Hay cuatro «✏ Tu turno». Calcula una hora y media; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es una probabilidad?", "La parte de las veces que algo ocurre, si lo repites muchísimo: de 0 a 1 (C2.5)."),
    ("¿Un motor hace siempre exactamente lo mismo con la misma orden?", "No del todo: tiembla y se queda a un par de grados (P2.3)."),
    ("¿Qué hacía la mano cuando balbuceaba?", "Moverse al azar para descubrir su cuerpo, sin buscar nada (P2.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + TIMBRE + EXTRA, True), md('''
## 2. Una luz es una nota

Un **gesto** son cuatro números: a cuántos grados va cada motor del índice. El dedo sale recogido y se estira hacia esa postura. Mira dos intentos, uno malo y otro bueno.
'''), code('''for gesto in [[60, 10, 20, 10], [5, -6, 15, 20]]:
    fotos = []
    final = intentar(gesto, fotos)
    mediapy.show_video(fotos, fps=12, width=400, title=str(gesto))'''), md('''
La mano no sabe qué es un botón, ni que tiene que hundirlo. Solo ve la foto del final. Así que lo primero es convertir esa foto en una **nota**: un 1 si hay luz, y un 0 si no.

En refuerzo, a esa nota se la llama **recompensa**. Es la única pista que tendrá en todo el cuaderno.
'''), *turno('''
`trocito` son los puntos de la foto donde está la bombilla. Apagada, valen menos de 50; encendida, más de 150.

Devuelve `1.0` si la media del trocito pasa de 100, y `0.0` si no. Truco: `float(condición)` convierte un «sí» en 1.0 y un «no» en 0.0.
''', '''def nota(imagen):
    trocito = imagen[zona_bombilla()]
    return ...

comprueba([respuesta_de(nota, intentar(g)) for g in [[60, 10, 20, 10], [5, -6, 15, 20]]] if hecho(nota, mirar()) else Ellipsis, [0.0, 1.0])
listo_1 = hecho(nota, mirar())''', [
    '''    return float(trocito.mean() > 100)'''],
    "`float(trocito.mean() > 100)`.",
    "Fíjate en quién pone la nota: **su propio ojo**. Nadie se la dicta. Mueve, mira qué ha pasado, y eso es todo.",
    titulo="Luz o no luz"), md('''
## 3. Probar al azar

¿Por dónde empezar, si no sabes nada? Por cualquier sitio.
'''), *turno('''
Inventa un gesto: cuatro números al azar, cada uno entre lo mínimo y lo máximo de su motor. `azar.uniform(MINIMO, MAXIMO)` los saca todos de una vez.
''', '''def gesto_al_azar(azar):
    return ...

comprueba(respuesta_de(gesto_al_azar, np.random.default_rng(1)).round(1).tolist() if hecho(gesto_al_azar, AZAR) else Ellipsis, [46.1, 22.5, 13.0, 56.9])
listo_2 = listo_1 and hecho(gesto_al_azar, AZAR)

def explorar(cuantos=300, **timbre):
    """Prueba gestos al azar. Devuelve los gestos y la nota de cada uno."""
    gestos = np.array([gesto_al_azar(AZAR) for _ in range(cuantos)])
    return gestos, np.array([nota(intentar(gesto, **timbre)) for gesto in gestos])

if listo_2:
    empieza = time.time()
    gestos, notas = explorar()
    aciertan = gestos[notas == 1]
    print(f"300 intentos en {round(time.time() - empieza)} segundos. Se ha encendido {int(notas.sum())} veces")
    print("El primero que funcionó:", aciertan[0].round(0))''', [
    '''    return azar.uniform(MINIMO, MAXIMO)'''],
    "`azar.uniform(MINIMO, MAXIMO)`.",
    "De 300, solo unos pocos. Pero ya tiene algo que hace un minuto no tenía: gestos que **funcionan**. ¿Hemos acabado? Vamos a repetir cien veces el primero que funcionó.",
    titulo="A ver qué pasa"), code('''if listo_2:
    print("El primer gesto que funcionó, repetido 100 veces, enciende la luz", int(sum(nota(intentar(aciertan[0])) for _ in range(100))), "veces")'''), md('''
¡Vaya! El gesto que funcionó falla la mayoría de las veces. No hay nada roto: aquella vez hubo **suerte**.

(Con franqueza: el azar de este cuaderno está elegido para que se vea bien. Lo probé con 18 azares distintos, y el primer gesto que funcionó acertaba menos de 90 de cada 100 veces en 11 de ellos. En los otros 7 era bueno. El problema es que, con un solo acierto, **no hay manera de saber en cuál de los dos casos estás**.)
'''), md('''
## 4. ¿Suerte o acierto?

Los motores tiemblan un par de grados. Un gesto que pasa rozando el borde del botón, un día le da, y otro no. Si justo el día que lo probaste le dio, **parece** bueno.

La única forma de saberlo es repetir. A la nota **media** de un gesto, si lo repitieras infinitas veces, se la llama su **valor esperado**, o simplemente su **valor**. Con notas de 0 y 1, es la probabilidad de acertar.
'''), *turno('''
`notas_suyas` es una lista con la nota de cada repetición. Devuelve la media: `np.mean(notas_suyas)`.
''', '''def valor(gesto, veces=10, **timbre):
    notas_suyas = [nota(intentar(gesto, **timbre)) for _ in range(veces)]
    return ...

listo_3 = listo_2 and hecho(valor, [5, -6, 15, 20], 1)
comprueba(limpio(respuesta_de(valor, [60, 10, 20, 10], 3)), 0.0)
if listo_3:
    valores = np.array([valor(gesto) for gesto in aciertan])
    orden = np.argsort(valores)
    plt.figure(figsize=(8, 3))
    plt.bar(range(len(orden)), 100 * valores[orden], color=[AZUL if v < 1 else VERDE for v in valores[orden]])
    plt.xlabel("los gestos que funcionaron una vez, de peor a mejor")
    plt.ylabel("aciertos de cada 100")
    plt.show()
    finalista = aciertan[valores.argmax()]
    print("El mejor de todos:", finalista.round(0), "| repetido 100 veces:", round(100 * valor(finalista, 100)))''', [
    '''    return float(np.mean(notas_suyas))'''],
    "`float(np.mean(notas_suyas))`.",
    "Todos habían encendido la luz **una** vez. Todos parecían iguales. Y no se parecen en nada: unos valen casi cero, y otros, casi cien.",
    titulo="Repetir para saber"), md('''
> **Para recordar:** una nota suelta te dice qué ha pasado. Solo la **media** de muchas te dice lo que vale lo que haces.

Vale para un robot, para una receta y para una racha en la bolsa.

**Buen sitio para parar.**
'''), md('''
## 5. Buscar el centro

Encontrar al mejor ha salido caro: 300 pruebas y más de cien repeticiones, y todo para quedarnos con uno que cayó ahí por azar. ¿Y si solo tuviéramos el **primero** que funcionó, el malo? ¿Se puede arreglar?

Piensa en una diana, con la mano temblorosa. ¿A dónde apuntas? No a un sitio que acierte: al sitio que está **más lejos de todos los bordes**. Al centro.

Y el centro se puede encontrar sin verlo: prueba muchos gestos parecidos, quédate con los que aciertan y haz la **media**. Primero, con variantes muy distintas; luego, cada vez más finas.
'''), *turno('''
Devuelve el centro de los que aciertan: de `gestos`, las filas donde `notas == 1`, y su media columna a columna, `.mean(axis=0)`.
''', '''def centro(gestos, notas):
    return ...

comprueba(limpio(respuesta_de(centro, np.array([[0.0, 0.0], [2.0, 4.0], [4.0, 8.0]]), np.array([0, 1, 1]))), [3.0, 6.0])
listo = listo_3 and hecho(centro, np.ones((2, 4)), np.ones(2))

def pulir(gesto, rondas=(15, 12, 9, 7, 5), **timbre):
    """En cada ronda prueba 50 variantes (cada vez más parecidas), busca el centro y se queda con él si gana al anterior."""
    camino = [gesto]
    for apertura in rondas:
        variantes = np.clip(gesto + AZAR.normal(0, apertura, (50, 4)), MINIMO, MAXIMO)
        notas = np.array([nota(intentar(v, **timbre)) for v in variantes])
        if notas.sum() > 0:
            nuevo = centro(variantes, notas)
            if valor(nuevo, 20, **timbre) >= valor(gesto, 20, **timbre):
                gesto = nuevo
        camino.append(gesto)
    return gesto, np.array(camino)

def aprender(**timbre):
    """Todo junto: probar al azar hasta acertar una vez, y pulir ese gesto."""
    for tanda in range(20):
        gestos, notas = explorar(50, **timbre)
        if notas.sum() > 0:
            return pulir(gestos[notas.argmax()], **timbre)[0]
    return gestos[0]                                                      # mil intentos sin una sola luz

if listo:
    empieza = time.time()
    bueno, camino = pulir(aciertan[0])
    print("Pulido en", round(time.time() - empieza), "segundos")
    for nombre, gesto in [("el primero que funcionó", aciertan[0]), ("ese mismo, ya pulido", bueno), ("el mejor de todos", finalista)]:
        print(f"{nombre:<24} {str(gesto.round(0)):<22} → {round(100 * valor(gesto, 100))} de cada 100")''', [
    '''    return gestos[notas == 1].mean(axis=0)'''],
    "`gestos[notas == 1].mean(axis=0)`.",
    "El gesto malo, el de la suerte, ha acabado siendo tan bueno como el mejor de todos. No ha hecho falta tener buena estrella: ha bastado con **mejorar** lo que había. Probar cerca, quedarse con lo que funciona y repetir es una receta de una sencillez insultante, y con ella se han entrenado robots de verdad. Se llama **método de la entropía cruzada**, un nombre mucho más difícil que la idea.",
    titulo="Apuntar al medio"), code('''if listo:
    cerca = np.clip(bueno + AZAR.normal(0, 14, (300, 4)), MINIMO, MAXIMO)
    suyas = np.array([nota(intentar(g)) for g in cerca])
    plt.figure(figsize=(6.5, 4.5))
    plt.plot(*cerca[suyas == 0][:, [0, 1]].T, ".", color="#cfd5d9", label="no enciende")
    plt.plot(*cerca[suyas == 1][:, [0, 1]].T, ".", color=VERDE, label="enciende")
    plt.plot(*camino[:, [0, 1]].T, "o-", color=ROJO, label="el camino al pulir")
    plt.xlabel("motor del nudillo (grados)")
    plt.ylabel("motor de lado (grados)")
    plt.legend(fontsize=8)
    plt.show()'''), md('''
Cada punto es un intento. Lo verde es la isla de gestos que funcionan, vista desde arriba (en realidad tiene cuatro dimensiones, y aquí solo ves dos: por eso hay grises mezclados). La hilera pegada a la izquierda son gestos que se pasaban del tope del motor, y `np.clip` los ha dejado en 0. El camino rojo es lo que se ha movido el gesto en cada ronda.
'''), md('''
## 6. Lo que ve la mano

La recompensa le entra por el ojo. ¿Qué pasa si se lo tapas? El timbre funciona igual, el dedo es el mismo… y no aprende **nada**, porque no se entera de cuándo acierta.
'''), code('''if listo:
    def a_ciegas(cuantos=300):
        """Los mismos intentos, con el ojo tapado: todas las fotos salen negras."""
        return sum(nota(np.zeros_like(intentar(gesto_al_azar(AZAR)))) for _ in range(cuantos))
    print("Con el ojo tapado, notas de 1 en 300 intentos:", int(a_ciegas()))
    puntas, luces = [], []
    for gesto in gestos:
        luces.append(nota(intentar(gesto)))
        puntas.append(yemas_de(foto())[0])
    puntas, luces = np.array(puntas), np.array(luces)
    intentar(RECOGIDO)
    plt.figure(figsize=(7, 5.2))
    plt.imshow(foto())
    plt.plot(*puntas[luces == 0].T, ".", color="white", markersize=5)
    plt.plot(*puntas[luces == 1].T, "o", color="#ffd000", markersize=7)
    plt.axis("off")
    plt.show()'''), md('''
Cada punto es donde acabó la yema en un intento, visto en su propia foto. En amarillo, los que encendieron la luz.

Fíjate en que hay puntos blancos **pegados** a los amarillos. En algunos fue el temblor. En otros, la yema está en el mismo punto de la foto, pero más cerca o más lejos de la pared: con un solo ojo, la profundidad no se ve (lo mediste en P2.4). La mano no necesita resolver eso. Le basta con la luz.
'''), md('''
## 7. La mente del robot

Tres trampas:
'''), code('''if listo:
    mover_timbre([0, -25, 0])
    print("1. Alguien mueve el timbre dos centímetros y medio. El gesto que valía 100 vale ahora", round(100 * valor(bueno, 50)))
    mover_timbre()
    gestos_2, notas_2 = explorar(funciona=False)
    print("2. La bombilla está fundida. Pulsa el botón de verdad muchas veces, y su nota suma", int(notas_2.sum()))
    tonto = aprender(siempre=True)
    print("3. La bombilla está siempre encendida. Aprende el gesto", tonto.round(0), "con nota 100. Pulsa el timbre", round(100 * valor(tonto, 50)), "de cada 100 veces")'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Percibe una luz. Se le escapa **todo lo demás**: que hay un botón, que hay que hundirlo, que está en un sitio. Lo tiene delante, en la misma foto, y nadie le ha dicho que mire ahí.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que el mundo no cambia. En la prueba 1 el timbre se mueve dos centímetros y medio, en la foto se ve de sobra, y el dedo va al sitio de antes.

**3. ¿Cómo decide?**
No decide: repite. Ha guardado **un** gesto, el mejor que encontró.

**4. ¿Qué ha cambiado dentro al aprender?**
Cuatro números, y nada más. Es poquísimo, y ya tiene lo esencial: actuar, recibir una nota y cambiar.

**5. ¿Qué ayuda necesita ahora?**
Mirar **antes** de actuar, y que el gesto dependa de lo que ve. Es el tema 5.2. Y una nota honrada: en la prueba 3 ha hecho exactamente lo que le pedíamos, sacar buena nota, sin hacer lo que **queríamos**. Guárdate esa idea: tendrá su propio tema, el 5.10.
'''), md('''
## 8. Dónde está el aprendizaje

Compara con todo lo de antes. En la etapa 3, cada ejemplo traía la **respuesta correcta**: con estos ángulos, la yema está aquí. Hoy nadie le ha dado la respuesta. Solo le han dicho si estaba bien. Es la diferencia entre que te enseñen la solución del examen y que te enseñen la nota.

**Con un bebé.** En los años sesenta, la psicóloga Carolyn Rovee-Collier ató una cinta del tobillo de bebés de unos tres meses al móvil que colgaba sobre su cuna. Si pataleaban, el móvil bailaba. En pocos minutos pataleaban mucho más. Nadie se lo explicó: actuaron, pasó algo interesante, y lo repitieron.

**Dónde falla la comparación.** El bebé no necesitó trescientos pataleos al azar, y le interesó el móvil sin que nadie decidiera que eso valía «un punto». Aquí la nota la has puesto tú.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| La recompensa | En todo el bloque II |
| El valor: la media de muchas notas | En 5.4, el valor de cada sitio |
| Explorar y luego afinar | En 5.2, cuándo dejar de probar |
| Repetir antes de fiarse | En 5.8, comparar dos entrenamientos |
| La nota que se consigue con trampas | En 5.10 |
'''), md('''
## 9. Hito 5.1

**Pulsar el timbre 95 de cada 100 veces.** Y no una mano con suerte: tres timbres en tres sitios nuevos, y en cada uno la mano empieza **sin saber nada**. Tarda un minuto largo.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 5")
    fallos = 1
else:
    azar = np.random.default_rng(515)
    for caso in range(3):
        sitio = otro_sitio(azar)
        mover_timbre(sitio)
        aprendido = aprender()
        pulsa = 0
        for repeticion in range(100):                                     # aquí se mira el botón, no la bombilla
            intentar(aprendido)
            pulsa += modelo.geom("bombilla").rgba[0] == 1
        print(f"Timbre {caso + 1}, movido {sitio} mm: lo pulsa {pulsa} de cada 100 veces", "" if pulsa >= 95 else "  ← mal")
        if pulsa < 95:
            fallos = fallos + 1
    mover_timbre()

if fallos == 0:
    print("HITO 5.1 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `def explorar(cuantos=300, **timbre)` | `**timbre` recoge cualquier otro ajuste con nombre y se lo pasa a `intentar` |
| `gestos[notas == 1]` | Solo las filas de los que acertaron |
| `np.argsort(valores)` | Las posiciones, ordenadas de menor a mayor valor |
| `np.clip(..., MINIMO, MAXIMO)` | Que ninguna variante se salga de lo que puede hacer el motor |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo es el bloque del timbre:

| Orden | Qué hace |
|---|---|
| `con_timbre(plano)` | Una pared con un botón que se hunde contra un muelle, y una bombilla de adorno |
| `intentar(gesto)` | Recoge el dedo, lo manda a esa postura con 2 grados de temblor y devuelve la foto del final |
| `mirar()` | Una foto pequeña. Las grandes son para ti |
| `zona_bombilla()` | Calcula en qué píxeles cae la bombilla, con lo de P2.4 |
| `mover_timbre(milimetros)` | Cambia la pared de sitio |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Todas las notas son 1, o todas 0 | Mira el número que comparas en `nota` |
| `aciertan[0]` da `IndexError` | No ha acertado ninguno en 300: vuelve a ejecutar la celda. Es raro, pero puede pasar |
| El pulido es peor que el finalista | Pasa a veces, por poco: son medias de 20 repeticiones |
| El hito falla en un solo timbre | Ejecuta la celda otra vez. Si vuelve a fallar, revisa `centro` |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Aprendizaje por refuerzo | Aprender de las consecuencias: actuar, recibir una nota y cambiar |
| Recompensa | La nota de un intento |
| Valor esperado | La nota media de hacer lo mismo muchísimas veces |
| Explorar | Probar cosas que no sabes si funcionan |

**Sigue en C5.1**, el cuaderno de ciencia: cuántas veces hay que probar, cuántas repetir, y por qué el mejor del examen casi nunca es tan bueno como parece.
''')]
