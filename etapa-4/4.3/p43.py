"""El cuaderno P4.3: tocarse, quién miente y juntar ojo y tacto. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, GEOMETRIA, HECHO, PLANO, RECTAS
from comun4 import AUTOTOQUE, TACTO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno ---
montar_tacto(con_lapiz)
PLANO_DE = {dedo: plano_del_fabricante(dedo) for dedo in DEDOS}
CITAS = citas(39, 0)
AZAR = np.random.default_rng(43)
print("Taller listo. El pulgar tiene", len(CITAS), "citas con los otros dedos.")
'''

P = [md(r'''
# P4.3 · Me toco

**Etapa 4, se toca. Cuaderno de práctica.** Va después de C4.2.

## Qué vas a hacer hoy

Un bebé se pasa horas juntando las manos y chupándose el pie. Parece que juega. Está haciendo ciencia: es la única vez en su vida que toca **y es tocado** a la vez.

Hoy el pulgar de la mano va a buscar las yemas de los otros dedos. Para eso tendrá que:

1. Distinguir **tocar algo** de **tocarse**.
2. Arreglárselas cuando le den un golpe y su pulgar ya no esté donde ella cree.
3. Juntar dos sentidos, el **ojo** y el **tacto**, dando a cada uno el crédito que se merece. También casi a oscuras.

Hay cuatro «✏ Tu turno». Calcula unas dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("Aprietas la mesa con el dedo. ¿Qué te hace la mesa a ti?", "Te empuja con la misma fuerza, en sentido contrario (C4.1)."),
    ("Ana duda 4 gramos y Blas, 8. ¿Cuánto crédito se merece Blas?", "La cuarta parte que Ana: el crédito va con el inverso del cuadrado de la duda (C4.2)."),
    ("Si se mueve el ojo de sitio, ¿a qué dedos sorprende lo que ven?", "A los cuatro a la vez. Si cambia un hueso, solo a uno (P3.9)."),
]), md('''
## 1. Preparar el taller

El de P4.1 sin la bandeja, más el plano de la mano de P3.6. Al final prepara unas **citas**: posturas en las que, según su plano, la yema del pulgar llega a la de otro dedo. Tarda unos segundos.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + PLANO + GEOMETRIA + TACTO + AUTOTOQUE + CORRECTOR + EXTRA, True), md('''
## 2. Tocar no es lo mismo que tocarse

Dos escenas. En la primera, un lápiz se posa en el pulgar. En la segunda, el pulgar se junta con el índice. Fíjate en lo que nota cada yema:
'''), code('''ponerse(MANO_ABIERTA)
pinchar("pulgar")
con_el_lapiz, foto_lapiz = newtons(), foto()
datos.mocap_pos[0] = [-1, 0, 0.5]
for cuanto in np.linspace(0, 1, 25):
    acercarse(CITAS[0], 0, cuanto)
    if newtons()[3] > 0.05:
        break
conmigo, foto_yo = newtons(), foto()
mediapy.show_images([foto_lapiz, foto_yo], titles=["un lápiz", "yo misma"], width=400)
for nombre, nota in [("Con el lápiz:", con_el_lapiz), ("Conmigo:", conmigo)]:
    print(f"{nombre:<14}", "  ".join(f"{dedo} {con_coma(n, 2)}" for dedo, n in zip(DEDOS, nota)))'''), md('''
Con el lápiz solo se queja el pulgar. Al tocarse, notan algo **dos** yemas, y notan **lo mismo**. Es la tercera ley de C4.1: un contacto tiene dos lados. Con el lápiz, uno de los lados no es mío. Conmigo, lo son los dos.

En P3.1 la mano descubrió cuál era **su** mano en una foto, porque era la que obedecía. Esto es lo mismo, sin ojos: *si lo noto por los dos lados, soy yo*.
'''), *turno('''
Completa la segunda condición: que **alguno** de los otros tres dedos, `nota[:3]`, note más de 0,05 newtons.
''', '''def quien_me_toca(nota):
    if nota[3] < 0.05:
        return "nadie"
    if ...:
        return "yo misma"
    return "otra cosa"

comprueba([quien_me_toca(np.array(n)) for n in [[0, 0, 0, 0], [0, 0, 0, 0.4], [0, 0.4, 0, 0.4]]], ["nadie", "otra cosa", "yo misma"])
listo_1 = quien_me_toca(np.array([0, 0, 0, 1])) == "otra cosa"
if listo_1:
    print("El lápiz:", quien_me_toca(con_el_lapiz), "| el índice:", quien_me_toca(conmigo))''', [
    '''    if nota[:3].max() > 0.05:'''],
    "`nota[:3].max() > 0.05`.",
    "Tres renglones, y la mano ya separa el mundo en dos: lo que es ella y lo que no.",
    titulo="¿Soy yo?"), md('''
## 3. Cerrar hasta notar

¿Cómo se toca algo sin aplastarlo? No hace falta saber dónde está con exactitud. Basta con acercarse despacio y **parar al notar**. Es de los gestos más útiles de toda la robótica, y tiene un nombre muy soso: *movimiento vigilado*.
'''), *turno('''
El pulgar se acerca en 25 pasitos. Escribe la condición para parar: que el pulgar, `newtons()[3]`, note más de 0,05.
''', '''def tocar(cita, creo=0, grabar=None):
    """El pulgar va a esa cita. Devuelve quién le ha tocado. creo: el golpe que la mano cree llevar."""
    for cuanto in np.linspace(0, 1, 25):
        acercarse(cita, creo, cuanto)
        if grabar is not None:
            grabar.append(foto())
        if ...:
            break
    return quien_me_toca(newtons())

video, resultados, fuerzas = [], [], []
for n, cita in enumerate(CITAS[:9]):
    resultados.append(tocar(cita, grabar=video if n < 3 else None))
    fuerzas.append(float(newtons()[3]))
listo_2 = listo_1 and resultados.count("yo misma") > 0
if not listo_2: print("✏ Todavía no: falta este hueco o el anterior")
else:
    comprueba(resultados.count("yo misma"), 9)
    mediapy.show_video(video, fps=12, width=420)
    print("Fuerza de cada toque:", "  ".join(con_coma(f, 2) for f in fuerzas), "newtons. Los que duran un pasito más aprietan más")''', [
    '''        if newtons()[3] > 0.05:'''],
    "`newtons()[3] > 0.05`.",
    "Nueve de nueve. Tiene mérito, pero menos del que parece: el plano es perfecto, y los motores también. Vamos a estropearlo.",
    titulo="Despacio, y para"), md('''
## 4. El golpe

Alguien ha desmontado el pulgar para limpiarlo y lo ha vuelto a montar **un poco girado**. Pasa constantemente con los motores de verdad: el cero se queda corrido unos grados. Ni el motor ni su sensor lo saben. Le pides 30, se pone en 41 y te contesta, tan tranquilo, que está en 30.
'''), code('''if listo_2:
    dar_un_golpe(5)
    video = []
    resultados = [tocar(cita, grabar=video if n < 2 else None) for n, cita in enumerate(CITAS[:9])]
    mediapy.show_video(video, fps=12, width=420)
    print("Ahora se toca", resultados.count("yo misma"), "veces de 9")'''), md('''
Se cierra en el aire. Y por el sensor de sus motores **no hay manera de saberlo**: para ella, el pulgar ha ido justo adonde tenía que ir.

Así que tiene dos pistas de que algo va mal. El **tacto**, que no nota nada cuando debería. Y el **ojo**, que ve el pulgar en otro sitio. La sorpresa de P3.9, otra vez: lo que ve menos lo que calcula.
'''), *turno('''
El ojo y el cuerpo no se ponen de acuerdo. ¿Quién miente? La pista está en **cuántos dedos** sorprenden.

Completa la primera condición: que **los cuatro** pasen del límite. (Con una tabla de síes y noes, `.all()` pregunta si lo son todos, y `.any()`, si lo es alguno.)
''', '''def quien_miente(sorpresas, limite=12):
    if ...:
        return "el ojo"
    if (sorpresas > limite).any():
        return DEDOS[int(sorpresas.argmax())]
    return "nadie"

def sorpresas_de(corrido=(0, 0), creo=0):
    """Seis gestos con la mano abierta. A cuántos píxeles de lo calculado se ve cada yema, de media. corrido: por si le mueven el ojo. creo: el golpe que ya sabe que lleva."""
    todas = []
    for postura in posturas_al_azar(6, np.random.default_rng(1)):
        mujoco.mj_resetData(modelo, datos)
        llevar(postura)
        mujoco.mj_step(modelo, datos, nstep=300)
        siento, visto = lo_que_siento() + np.concatenate([np.zeros(12), np.zeros(4) + creo]), yemas_de(foto()) + corrido
        todas.append([np.linalg.norm(visto[d] - a_pixel(yema_con_geometria(PLANO_DE[dedo], siento[4 * d:4 * d + 4]))) for d, dedo in enumerate(DEDOS)])
    return np.nanmean(todas, axis=0)

comprueba([quien_miente(np.array(s)) for s in [[30, 25, 28, 40], [3, 2, 4, 50], [1, 2, 3, 2]]], ["el ojo", "pulgar", "nadie"])
listo_3 = listo_2 and quien_miente(np.array([3, 2, 4, 50])) == "pulgar"
if listo_3:
    ahora, otra = sorpresas_de(), None
    dar_un_golpe()
    otra = sorpresas_de(corrido=(25, -15))
    dar_un_golpe(5)
    print("Hoy:                      ", dict(zip(DEDOS, numeros(ahora, 0))), "→ miente:", quien_miente(ahora))
    print("Si le hubieran movido el ojo:", dict(zip(DEDOS, numeros(otra, 0))), "→ miente:", quien_miente(otra))''', [
    '''    if (sorpresas > limite).all():'''],
    "`(sorpresas > limite).all()`.",
    "Es el razonamiento de un médico: si te duelen **todas** las partes del cuerpo que te tocas, lo que tienes roto es el dedo.",
    titulo="¿Quién miente?"), md('''
**Buen sitio para parar.**
'''), md('''
## 5. Dos testigos

Ya sabe que es el pulgar. Falta saber **cuántos grados** se ha corrido cada uno de sus cuatro motores. Tiene dos testigos, y cada uno cuenta una cosa:

| Testigo | Qué dice | Cuánto se equivoca |
|---|---|---|
| El **ojo** | *«Tu pulgar se ve en este píxel»* | Con luz, un par de píxeles. A oscuras, muchos más |
| El **tacto** | *«Te estás tocando la yema del índice. Tu pulgar tiene que estar ahí»* | Unos milímetros: las yemas son gordas y se tocan por sitios distintos |

El del tacto es precioso si lo piensas: usa **el otro dedo como regla**. El índice no se ha golpeado, así que la mano sabe dónde está.

Una yema no cabe dentro de otra. Cuando se tocan, sus centros quedan separados. La mano aprendió esa separación cuando estaba sana:
'''), code('''if listo_3:
    dar_un_golpe()
    separaciones = {dedo: [] for dedo in DEDOS[:3]}
    for cita in CITAS[:18]:
        if tocar(cita) == "yo misma":
            siento, d = lo_que_siento(), DEDOS.index(cita[0])
            separaciones[cita[0]].append(yema_con_geometria(PLANO_DE["pulgar"], siento[12:]) - yema_con_geometria(PLANO_DE[cita[0]], siento[4 * d:4 * d + 4]))
    SEPARACION = {dedo: np.mean(s, axis=0) for dedo, s in separaciones.items()}
    for dedo, s in separaciones.items():
        print(f"{dedo:<8} el pulgar queda a {numeros(SEPARACION[dedo], 0)} mm (delante, meñique, arriba), y varía unos {con_coma(np.std(s, axis=0).mean())}")'''), md('''
Ahora hay que juntar a los dos testigos, y uno habla en **píxeles** y el otro en **milímetros**. ¿Cómo se suman? Con el truco de C4.2: cada desacuerdo se divide entre la **duda** de quien lo dice. Entonces ya no son píxeles ni milímetros, sino *«cuántas veces su duda»*. Eso sí se puede comparar. Y de paso, el que duda mucho pesa poco.
'''), *turno('''
Divide cada desacuerdo entre la duda de su testigo: `duda_ojo` y `duda_tacto`.
''', '''def desacuerdos(creo, experiencias, duda_ojo, duda_tacto):
    """Lo que no cuadra, si el golpe fuera 'creo'. Con duda None, a ese testigo no se le escucha."""
    filas = []
    for dedo, siento, visto, resultado in experiencias:
        d = DEDOS.index(dedo)
        pulgar = yema_con_geometria(PLANO_DE["pulgar"], siento[12:] + creo)
        if duda_ojo and not np.isnan(visto[0]):
            segun_el_ojo = visto - a_pixel(pulgar)
            filas.append(...)
        if duda_tacto and resultado == "yo misma":
            segun_el_tacto = yema_con_geometria(PLANO_DE[dedo], siento[4 * d:4 * d + 4]) + SEPARACION[dedo] - pulgar
            filas.append(...)
    return np.concatenate(filas + [-np.array(creo) / 12])                 # y una pizca de prudencia: un golpe enorme es raro

def averiguar_golpe(experiencias, duda_ojo, duda_tacto):
    """Gauss y Newton, como en C3.9: medir la tabla, corregir, y otra vez."""
    creo = np.zeros(4)
    for _ in range(6):
        sobra = desacuerdos(creo, experiencias, duda_ojo, duda_tacto)
        tabla = np.column_stack([(desacuerdos(creo + 0.1 * np.eye(4)[m], experiencias, duda_ojo, duda_tacto) - sobra) / 0.1 for m in range(4)])
        creo = creo - np.linalg.solve(tabla.T @ tabla, tabla.T @ sobra)
    return creo

def experimentar(las_citas, creo=0, oscuridad=0):
    """Va a esas citas. De cada una apunta el dedo, lo que siente, dónde ve el pulgar y si se ha tocado."""
    experiencias = []
    for cita in las_citas:
        resultado = tocar(cita, creo)
        experiencias.append((cita[0], lo_que_siento(), yemas_de(foto())[3] + AZAR.normal(0, oscuridad, 2), resultado))
    return experiencias

def practicar(creo, oscuridad, duda_ojo, duda_tacto, rondas=4):
    """Prueba seis citas, se corrige con todo lo que ha vivido, y vuelta a empezar. Devuelve lo que cree después de cada ronda."""
    vivido, creencias = [], [np.array(creo, float)]
    for ronda in range(rondas):
        vivido += experimentar(CITAS[6 * ronda:6 * ronda + 6], creencias[-1], oscuridad)
        creencias.append(averiguar_golpe(vivido, duda_ojo, duda_tacto))
    return creencias

de_prueba = [("indice", np.zeros(16), np.array([100.0, 100.0]), "nadie")]
una, otra = respuesta_de(desacuerdos, np.zeros(4), de_prueba, 1, None), respuesta_de(desacuerdos, np.zeros(4), de_prueba, 4, None)
escrito = type(una) == np.ndarray and una.dtype == float
comprueba(limpio(una[0] / otra[0]) if escrito else Ellipsis, 4.0)
listo_4 = listo_3 and escrito and abs(una[0] / otra[0] - 4) < 0.001
if listo_4:
    dar_un_golpe(5)
    experiencias = experimentar(CITAS[:6])
    creo = averiguar_golpe(experiencias, duda_ojo=3, duda_tacto=None)
    print("Con seis gestos y luz, creo que mis motores se han corrido", numeros(creo, 1), "grados")
    print("De verdad:                                                ", numeros(GOLPE, 1))
    print("Antes de corregirse se tocaba", sum(tocar(c) == "yo misma" for c in CITAS[18:27]), "de 9. Ahora,", sum(tocar(c, creo) == "yo misma" for c in CITAS[18:27]), "de 9")''', [
    '''            filas.append(segun_el_ojo / duda_ojo)''',
    '''            filas.append(segun_el_tacto / duda_tacto)'''],
    "`segun_el_ojo / duda_ojo` y `segun_el_tacto / duda_tacto`.",
    "Con luz, el ojo se basta y se sobra. Y el tacto ha hecho lo que el ojo no puede: decir **que ha llegado**.",
    titulo="Cada uno, según su duda"), md('''
## 6. Casi a oscuras

Ahora se va la luz. El ojo ve el pulgar, pero con una duda de veinte píxeles. Y le han dado otro golpe, algo más flojo. ¿A quién le hace caso?

Esta vez no aprende de golpe, sino **a rondas**: prueba seis citas, se corrige con todo lo vivido, y vuelve a probar. Cuanto mejor se conoce, más veces acierta a tocarse, y cada toque le enseña más.

Para no sacar conclusiones de un solo caso, son cinco golpes distintos, con tres rondas cada uno. Se compara hacer caso solo al ojo, solo al tacto, o a los dos. Tarda unos veinte segundos.
'''), code('''DE_EXAMEN = np.random.default_rng(9).uniform([20, 20, 0, 0], [80, 90, 50, 40], (15, 4))
def milimetros_de_error(creo):
    """A qué distancia está el pulgar de donde ella cree, de media en 15 posturas."""
    sitio = lambda angulos: yema_con_geometria(PLANO_DE["pulgar"], angulos)
    return float(np.mean([np.linalg.norm(sitio(a + creo) - sitio(a + GOLPE)) for a in DE_EXAMEN]))

if listo_4:
    DUDA_TACTO = 12
    tabla = []
    for semilla in range(5):
        dar_un_golpe(60 + semilla, 5, 10)
        tabla.append([milimetros_de_error(np.zeros(4))] + [milimetros_de_error(practicar(np.zeros(4), 20, ojo, tacto, rondas=3)[-1])
                                                           for ojo, tacto in [(20, None), (None, DUDA_TACTO), (20, DUDA_TACTO)]])
    tabla = np.array(tabla)
    print("golpe |  sin corregir  solo ojo  solo tacto  los dos")
    for n, fila in enumerate(tabla):
        print(f"  {n + 1}   | {con_coma(fila[0]):>12} {con_coma(fila[1]):>9} {con_coma(fila[2]):>11} {con_coma(fila[3]):>8}")
    print(f"media | {con_coma(tabla[:, 0].mean()):>12} {con_coma(tabla[:, 1].mean()):>9} {con_coma(tabla[:, 2].mean()):>11} {con_coma(tabla[:, 3].mean()):>8}  | error en milímetros")'''), md('''
Mira tres cosas:

- **De media, los dos juntos ganan.** No en todos los golpes: a veces el ojo solo tiene suerte. Pero como no sabes de antemano qué día es, juntarlos es la mejor apuesta.
- **El golpe 3, solo con el tacto.** No ha mejorado **nada**. El pulgar quedó tan desviado que no llegó a tocarse ni una vez, y quien no toca no aprende. El ojo, aunque vea mal, lo acerca lo bastante para que el tacto empiece a trabajar.
- **La duda del tacto es 12**, y no los 5 milímetros que variaba estando sana. Tirar por lo alto no es un descuido: en C4.3 verás qué pasa si no.
'''), md('''
## 7. Lo que ve la mano

¿Y no podría el ojo decir también si se están tocando? Mira estas dos fotos. En una, el pulgar y el índice se tocan. En la otra, no. ¿Cuál es cuál?
'''), code('''if listo_4:
    dar_un_golpe()
    azar, enganos = np.random.default_rng(6), []
    while len(enganos) < 1:                                                  # busca una postura en la que se vean juntos y estén lejos
        postura = azar.uniform(DESDE, HASTA)
        sitios = {dedo: yema_con_geometria(PLANO_DE[dedo], postura[4 * d:4 * d + 4]) for d, dedo in enumerate(DEDOS)}
        juntos = np.linalg.norm(a_pixel(sitios["pulgar"]) - a_pixel(sitios["indice"]))
        if juntos < 45 and np.linalg.norm(sitios["pulgar"] - sitios["indice"]) > 45 and not se_tocan(postura):
            enganos.append(postura)
    ponerse(enganos[0])
    una, nota_una = foto(), newtons()
    tocar(CITAS[3])
    otra, nota_otra = foto(), newtons()
    mediapy.show_images([una, otra], titles=["A", "B"], width=420)'''), code('''if listo_4:
    for nombre, nota, imagen in [("A", nota_una, una), ("B", nota_otra, otra)]:
        vistas = yemas_de(imagen)
        print(f"{nombre}: el ojo ve las dos yemas a {con_coma(np.linalg.norm(vistas[0] - vistas[3]), 0)} píxeles. El tacto dice: {quien_me_toca(nota)}")'''), md('''
En la **B**. A ojo, las dos fotos se parecen: en las dos las yemas se ven a unos 45 píxeles. Pero en la A hay varios centímetros entre ellas, **hacia el fondo**, y eso una foto no lo cuenta (C2.4).

| | ¿Dónde está el pulgar? | ¿Se está tocando? |
|---|---|---|
| El **ojo** | Muy bien, con luz | No lo sabe |
| El **tacto** | A bulto, y solo si llega a tocar | Sin ninguna duda |

Uno sirve para **ir**, y el otro, para saber que has **llegado**.
'''), md('''
## 8. La mente del robot
'''), code('''if listo_4:
    dar_un_golpe(5)
    creo = averiguar_golpe(experimentar(CITAS[:6]), 3, None)
    print("1. Le han dado un golpe y se ha corregido. Su sorpresa con el pulgar:", con_coma(sorpresas_de()[3], 0), "píxeles. Descontando lo que ha aprendido:", con_coma(sorpresas_de(creo=creo)[3], 0))
    dar_un_golpe()
    acercarse(CITAS[0], 0, 0)
    pinchar("pulgar")
    solo_lapiz = quien_me_toca(newtons())
    pinchar("indice")
    print("2. Un lápiz en el pulgar:", solo_lapiz, "| el mismo lápiz en el índice, sin tocar el pulgar:", quien_me_toca(newtons()))
    dos_lapices = np.array([0.3, 0, 0, 0.3])
    print("3. Dos personas la tocan a la vez, una en el pulgar y otra en el índice:", quien_me_toca(dos_lapices))
    datos.mocap_pos[0] = [-1, 0, 0.5]'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Percibe que algo la toca, y si es ella. Se le escapa lo que toca otro dedo cuando el pulgar está libre: la regla empieza preguntando por el pulgar, y a un lápiz en el índice contesta «nadie». No es que no lo note. Es que **no se le ha ocurrido preguntarlo**.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que los otros tres dedos están sanos. Todo se apoya ahí: el índice es la regla con la que mide el pulgar. Si se golpearan los dos a la vez, corregiría mal y no se enteraría.

**3. ¿Cómo decide?**
En la prueba 3 se equivoca: dos personas, una en cada dedo, y ella dice «yo misma». Notar por dos lados es buena señal, no una prueba. Tú tampoco te librarías: la **ilusión de la mano de goma** hace creer a la gente que una mano falsa es suya, solo con acariciar las dos a la vez.

**4. ¿Qué ha cambiado dentro al aprender?**
Cuatro números: los grados que cree llevar corridos. Y nueve más de cuando estaba sana: cómo quedan las yemas al tocarse.

**5. ¿Qué ayuda necesita ahora?**
Más formas de comprobarse. Por ejemplo, después de corregir, volver a tocarse y ver si acierta: si no, la explicación era otra.
'''), md('''
## 9. Dónde está el aprendizaje

El tacto por sí solo no sabe dónde está nada. El ojo por sí solo no sabe si algo se toca. Y el cuerpo por sí solo no nota que está torcido. La mano aprende **donde los tres se contradicen**: ahí hay siempre algo que corregir.

**Con un bebé.** Los recién nacidos ya reaccionan distinto cuando se tocan ellos la mejilla y cuando se la toca otra persona. Se midió comparando cuántas veces giraban la cabeza hacia el dedo (Rochat y Hespos, 1997). Ese doble toque es de lo primero que tienen para saber dónde acaban ellos y empieza el mundo.

**Dónde falla la comparación.** Un bebé no tiene un plano del fabricante. Y su piel cubre todo el cuerpo, no cuatro puntos.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Cerrar hasta notar | En 5.1, para pulsar, y en 7.2, para agarrar algo que no se ve |
| Dividir cada desacuerdo entre su duda | En cualquier robot con varios sensores: 7.6 y 14.8 |
| Preguntarse quién miente | En 13 y 14, para saber qué pieza ha fallado |
| Motores con el cero corrido | En 14.7, el primer día que montes la mano real |
'''), md('''
## 10. Hito 4.3

**Tocar las tres yemas, al menos 9 de cada 10 veces cada una.**

Tres manos golpeadas que no has visto. Las dos primeras tienen luz. La tercera está casi a oscuras, y tendrá que usar los dos sentidos. Cada una practica un poco, se corrige y pasa el examen: diez citas nuevas con cada dedo.
'''), code('''fallos = 0
if not listo_4:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 5")
    fallos = 1
else:
    EXAMEN = citas(30, 430)
    for mano, (semilla, desde, hasta, oscuridad) in enumerate([(431, 7, 14, 1), (432, 7, 14, 1), (433, 5, 10, 20)]):
        dar_un_golpe(semilla, desde, hasta)
        antes = sum(tocar(cita) == "yo misma" for cita in EXAMEN)
        creo = practicar(np.zeros(4), oscuridad, 3 if oscuridad < 5 else oscuridad, DUDA_TACTO)[-1]
        logros = {dedo: sum(tocar(cita, creo) == "yo misma" for cita in EXAMEN if cita[0] == dedo) for dedo in DEDOS[:3]}
        bien = min(logros.values()) >= 9
        print(f"Mano {mano + 1}, {'con luz' if oscuridad < 5 else 'a oscuras'}: antes de corregirse, {antes} de 30. Ahora, de cada 10:", "  ".join(f"{dedo} {n}" for dedo, n in logros.items()), "" if bien else "  ← mal")
        if not bien:
            fallos = fallos + 1
    dar_un_golpe()

if fallos == 0:
    print("HITO 4.3 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `for cuanto in np.linspace(0, 1, 25)` | Veinticinco pasitos, de abierto a encima |
| `(sorpresas > limite).all()` | ¿Se cumple en todos? |
| `resultados.count("yo misma")` | Cuántas veces sale eso en la lista |
| `creo + 0.1 * np.eye(4)[m]` | Lo mismo que cree, con el motor `m` una décima de grado más corrido |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de la etapa 3 y P4.1. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `dar_un_golpe(semilla)` | Sortea los cuatro grados que se corre cada motor del pulgar |
| `llevar(postura)` y `lo_que_siento()` | Mandar y leer, con los ceros corridos. Los dos mienten lo mismo, y por eso no se nota |
| `citas(cuantas, semilla)` | Mueve un dedo al azar, calcula dónde queda su yema y busca los ángulos que llevan allí el pulgar |
| `acercarse(cita, creo, cuanto)` | Un pasito del pulgar hacia la cita |
| `pinchar(dedo)` | Baja el lápiz hasta que esa yema nota algo |

La oscuridad es un ruido sumado al píxel del pulgar. Una foto oscura de verdad daría errores parecidos, pero no tan limpios.

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Se toca 0 de 9 aun corregida | ¿Has dividido al revés, la duda entre el desacuerdo? |
| Todo es «yo misma» | La condición de `quien_me_toca` se cumple siempre |
| El pulgar se clava en el dedo | No para al notar: revisa la condición de `tocar` |
| `Singular matrix` | No hay ninguna experiencia de la que aprender |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Doble toque | Notar el mismo contacto por los dos lados |
| Movimiento vigilado | Avanzar despacio y parar al notar algo |
| Cero corrido | Cuando un motor está bien, y su punto de partida, no |
| Residuo ponderado | Un desacuerdo dividido entre la duda de quien lo dice |

**Sigue en C4.3**, el cuaderno de ciencia: por qué dividir entre la duda es justo lo correcto, y qué pasa cuando un testigo no solo duda, sino que miente.
''')]
