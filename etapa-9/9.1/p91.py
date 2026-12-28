"""El cuaderno P9.1: abrir y cerrar un cajón que no se sabe hacia dónde sale, cediendo según la fuerza que nota la muñeca. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun7 import COGIDAS
from comun8 import BRAZO, LLEGAR, PIEZAS, VIAJAR
from comun9 import CAJON
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
montar_puesto(con_cajon)
poner_cajon(3000, 0)                                         # lejos, para que no estorbe al pensar
MIRADOR = posturas_para([330, -250, 200, -20])[0]
LIMITE = 30                                                  # newtons: lo más que dejamos que fuerce el cajón
print("Taller listo.")
'''

P = [md(r'''
# P9.1 · Por dónde cede

**Etapa 9, usa mecanismos. Cuaderno de práctica.** Va después de C8.6.

## Qué vas a hacer hoy

Hasta ahora, todo lo que cogía la mano estaba **suelto**: podía llevarlo por donde quisiera. Hoy ya no. Un cajón solo se mueve por su guía. Si tiras hacia otro lado, no sale, y si tiras muy fuerte, se rompe.

Y hay trampa. Estos cajones son de una casa vieja: por fuera son todos iguales, pero **cada uno sale hacia un lado distinto**. ¿Qué haces tú con una puerta que no conoces? Tiras un poco, notas por dónde cede, y la sigues. Eso va a aprender la mano:

1. Estrenará un sentido: la **muñeca que siente** la fuerza.
2. Tirará a lo bruto, y verás qué pasa.
3. Aprenderá a **ceder**, y probará ella cuánto hay que ceder.
4. Se acordará de cada cajón: sabrá cerrarlo, y la segunda vez lo abrirá más rápido y con menos fuerza.

Hay cinco «✏ Tu turno». Calcula dos horas.
'''), recuerda([
    ("¿Cuánto empuja un newton?", "Más o menos lo que pesa un vaso con dos dedos de agua: 100 gramos (C1.1)."),
    ("¿Qué hacía la mano blanda de 4.5?", "Ceder un poco cuando la empujaban, como un muelle."),
    ("¿Cómo agarraba una barra vertical?", "Con los cuatro dedos alrededor, como en P7.2."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + COGIDAS + PIEZAS + CAJON + EXTRA, True), md('''
## 2. Lo que ve la mano: todos iguales

Tres cajones. Uno sale recto; otro, torcido a la izquierda; otro, torcido a la derecha. Esto es lo que ve su ojo antes de tirar.
'''), code('''fotos = []
for sale in [-40, 0, 40]:
    empezar_en(MIRADOR)
    poner_cajon(800, -150, -10, sale)
    fotos.append(foto("ojo"))
mediapy.show_images(fotos, titles=["cajón A", "cajón B", "cajón C"], width=300)
print("Lo más que cambia un punto de una foto a otra:", max(np.abs(fotos[0].astype(int) - otra).max() for otra in fotos[1:]))'''), md('''
Cero. La vista no puede ayudarla: el dato que falta **no está en la foto**. Hay que tocar.

El brazo de verdad (el UR5e) trae un sensor en la muñeca que mide la fuerza entre el brazo y la mano. Lo estrenamos hoy. Pero la fuerza sola no dice mucho: tirar de un cajón siempre cuesta algo. Lo que avisa de que vas mal es la fuerza **de lado**, la que no va por donde tiras.
'''), *turno('''
Primero, ¿qué es «de lado»? Si tiras hacia `(a, b)`, la flecha que va de lado es `(-b, a)`: la misma, girada un cuarto de vuelta. `np.array([-tira[1], tira[0]])`.
''', '''def de_lado(tira):
    return ...

comprueba([numeros(respuesta_de(de_lado, np.array(flecha))) for flecha in [(1.0, 0.0), (0.0, 1.0)]] if hecho(de_lado, np.array([1.0, 0.0])) else Ellipsis, [[0.0, 1.0], [-1.0, 0.0]])
listo_1 = hecho(de_lado, np.array([1.0, 0.0]))''', [
    '''    return np.array([-tira[1], tira[0]])'''],
    "`np.array([-tira[1], tira[0]])`.",
    "La mano no necesita saber por dónde va la guía. Le basta con saber hacia dónde **está tirando ella**, que eso sí lo sabe.",
    titulo="Un cuarto de vuelta"), *turno('''
Ahora, cuánta de la fuerza va de lado. Es el producto escalar de C2.1: `fuerza @ de_lado(tira)`. Sale positivo si empuja hacia ese lado, negativo si empuja hacia el otro, y 0 si toda la fuerza va por donde tiras.
''', '''def fuerza_de_lado(fuerza, tira):
    return ...

pruebas = [((-6.0, 0.0), (-1.0, 0.0)), ((-6.0, 4.0), (-1.0, 0.0))]
pruebas = [(np.array(a), np.array(b)) for a, b in pruebas]
comprueba([limpio(respuesta_de(fuerza_de_lado, *p)) for p in pruebas] if hecho(fuerza_de_lado, *pruebas[0]) else Ellipsis, [0.0, -4.0])
listo_2 = listo_1 and hecho(fuerza_de_lado, *pruebas[0])

def un_cajon(azar):
    """Un cajón cualquiera: dónde está, hacia dónde mira la palma que lo agarra, y cuánto se tuerce su guía."""
    x, y = azar.uniform([740, -300], [840, 0])
    return x, y, np.degrees(np.arctan2(y, x - 150)) + azar.uniform(-10, 10), azar.uniform(-40, 40)

def se_aparta(cede, de_lado_nota):
    return 0.0                                               # de momento, no cede. En el apartado 3 lo cambias tú

def tirar(cero, azar, cede=0.0, tira=None, largo=180, paso=5, frena=0, vistas=None, siente=None):
    """Tira del tirador, a pasitos de `paso` milímetros, hasta que la mano se ha movido `largo`.
    En cada paso siente la fuerza, y se aparta de lado `cede` milímetros por cada newton de lado. Devuelve la fuerza más grande y por dónde ha ido la mano.
    Con `frena`, los últimos milímetros los hace despacio, y para en cuanto nota el tope."""
    if tira is None:                                         # si no sabe nada, tira hacia atrás, recto
        mira = np.radians(la_mirada())
        tira = -np.array([np.cos(mira), np.sin(mira)])
    sitio = la_mano()[0][:2].copy()
    camino, mayor = [sitio.copy()], 0.0
    for n in range(90):
        fuerza, recorrido = (lo_que_siente(azar) - cero)[:2], np.linalg.norm(camino[-1] - camino[0])
        mayor, cerca = max(mayor, np.linalg.norm(fuerza)), recorrido > largo - frena
        if siente is not None:
            siente.append((recorrido, np.linalg.norm(fuerza)))
        if recorrido > largo or (cerca and abs(fuerza @ tira) > 12):
            break
        sitio = sitio + (2 if cerca else paso) * tira - se_aparta(cede, fuerza_de_lado(fuerza, tira)) * de_lado(tira)
        if not llevar_la_mano_a(*sitio, vistas=vistas):
            break
        camino.append(la_mano()[0][:2].copy())
    ir(segundos=0.2)
    return mayor, np.array(camino)

if listo_2:
    azar = np.random.default_rng(91)
    print("la guía se tuerce     se abre (de 200 mm)     fuerza más grande")
    for sale in [0, 10, 20, 30, 40, 50]:
        poner_cajon(800, -150, -10, sale)
        cero = agarrar_tirador(800, -150, -10, azar)
        mayor, camino = tirar(cero, azar)
        print(f"{sale:>10} grados {round(abierto()):>18} mm {round(mayor):>19} N", "" if mayor < LIMITE else "  ← lo rompe")''', [
    '''    return fuerza @ de_lado(tira)'''],
    "`fuerza @ de_lado(tira)`.",
    """Con la guía recta, 6 newtons: lo que pesa medio litro largo de agua. Con 20 grados de error, ya son 51. Y con 40, además de forzarlo, el cajón se queda a medias.

La fuerza que sobra no abre más. Solo aprieta la madera.""",
    titulo="Lo que sobra"), md('''
## 3. Ceder

La mano tira hacia un lado, y la guía la obliga a ir por otro. Pelean, y la fuerza sube. ¿Quién tiene que ceder? La guía es de madera. Le toca a la mano.
'''), *turno('''
En cada paso, la mano avanza hacia donde tira, y **además se aparta** un poco de lado, según la fuerza que nota: `cede` milímetros por cada newton. Hasta ahora `se_aparta` contestaba siempre 0. Escríbela de verdad: `cede * de_lado_nota`.
''', '''def se_aparta(cede, de_lado_nota):
    return ...

comprueba([limpio(respuesta_de(se_aparta, *q)) for q in [(0.5, 10.0), (0.0, 10.0)]] if hecho(se_aparta, 0.5, 10.0) else Ellipsis, [5.0, 0.0])
listo_3 = listo_2 and hecho(se_aparta, 0.5, 10.0)
if listo_3:
    azar, vistas = np.random.default_rng(91), []
    plt.figure(figsize=(8, 3.2))
    for cede, color, nombre in [(0.0, ROJO, "sin ceder"), (0.5, VERDE, "cede 0,5 mm por newton")]:
        poner_cajon(800, -150, -10, 40)
        cero, siente = agarrar_tirador(800, -150, -10, azar), []
        mayor, camino = tirar(cero, azar, cede, vistas=vistas if cede else None, siente=siente)
        print(f"{nombre:<24} se abre {round(abierto())} mm. Fuerza más grande: {round(mayor)} N. Con 10 newtons de lado, se aparta {con_coma(se_aparta(cede, 10.0))} mm")
        plt.plot(*np.array(siente).T, color=color, linewidth=3, label=nombre)
    plt.axhline(LIMITE, color=GRIS, linestyle="--", label="el límite")
    plt.xlabel("lo que se ha movido la mano (mm)")
    plt.ylabel("fuerza (newtons)")
    plt.legend(fontsize=8)
    plt.show()
    mediapy.show_video(vistas, fps=12, width=420)''', [
    '''    return cede * de_lado_nota'''],
    "`cede * de_lado_nota`.",
    """Mismo cajón, torcido 40 grados. Sin ceder, 71 newtons, y se queda atascado a medio abrir. Cediendo medio milímetro por cada newton, 14, y se abre entero.

Y fíjate en lo que **no** ha hecho. No ha calculado hacia dónde sale la guía, ni se lo ha dicho nadie. Solo se ha dejado llevar un poquito en cada paso.""",
    titulo="Apartarse"), md('''
**Buen sitio para parar.**
'''), md('''
## 4. ¿Cuánto hay que ceder?

Hemos puesto 0,5 porque sí. Que lo averigüe ella: que pruebe varias maneras de ser blanda, cada una con diez cajones, y se quede con la que más abra.

Para practicar le ponemos el listón más alto: sin pasar de **20** newtons. Quien entrena con 20 llega tranquilo a un examen de 30.
'''), *turno('''
`cedes` son las maneras que ha probado, y `buenos`, cuántos cajones ha abierto con cada una. La mejor: `cedes[np.argmax(buenos)]`.
''', '''def la_mejor(cedes, buenos):
    return ...

comprueba(limpio(respuesta_de(la_mejor, [0.0, 1.0, 2.0], [1, 7, 3])) if hecho(la_mejor, [0.0, 1.0], [1, 7]) else Ellipsis, 1.0)
listo_4 = listo_3 and hecho(la_mejor, [0.0, 1.0], [1, 7])

def abrir(cajon, azar, cede, limite=LIMITE, **mas):
    """Pone ese cajón cerrado, lo agarra y tira. Devuelve si lo ha abierto sin pasarse de fuerza, la fuerza más grande y el camino de la mano."""
    global CERO
    poner_cajon(*cajon)
    CERO = agarrar_tirador(*cajon[:3], azar)
    mayor, camino = tirar(CERO, azar, cede, **mas)
    return abierto() > 150 and mayor < limite, mayor, camino

if listo_4:
    cedes, buenos, mayores = [0.0, 0.1, 0.25, 0.5, 1.0, 2.0, 4.0], [], []
    for cede in cedes:
        azar = np.random.default_rng(910)
        salen = [abrir(un_cajon(azar), azar, cede, limite=20)[:2] for vez in range(10)]
        buenos.append(sum(bien for bien, _ in salen))
        mayores.append(np.median([mayor for _, mayor in salen]))
        print(f"cede {con_coma(cede, 2):>5} mm por newton: abre bien {buenos[-1]:>2} de 10. Fuerza más grande, de media: {round(mayores[-1]):>4} N")
    CEDE = la_mejor(cedes, buenos)
    print(f"Se queda con {con_coma(CEDE, 2)}")
    plt.figure(figsize=(7, 3))
    plt.bar(range(7), buenos, color=[VERDE if cede == CEDE else GRIS for cede in cedes])
    plt.xticks(range(7), [con_coma(cede, 2) for cede in cedes])
    plt.xlabel("milímetros que cede por cada newton")
    plt.ylabel("cajones que abre bien, de 10")
    plt.show()''', [
    '''    return cedes[np.argmax(buenos)]'''],
    "`cedes[np.argmax(buenos)]`.",
    """Es una montaña. A la izquierda, la mano es tan dura que fuerza el cajón. En medio, los abre todos. Y a la derecha vuelve a ir mal, pero por otro motivo: cede tanto que se pasa de largo, corrige, se pasa hacia el otro lado… y tiembla cada vez más.

Quien piensa «cuanto más blanda, mejor» se equivoca igual que quien piensa «cuanto más dura, mejor». En C9.1 verás la cuenta que dice dónde está el límite.""",
    titulo="Que lo pruebe ella"), md('''
## 5. La mente del robot: por dónde iba

Después de abrirlo, la mano sabe una cosa que antes no sabía. Está en el camino que ha hecho: la guía se lo ha **enseñado**.
'''), *turno('''
¿Hacia dónde salía? La flecha que va desde un punto del principio hasta el último, encogida para que mida 1. Los primeros puntos no valen, porque la mano aún se estaba acomodando: empieza en el que está a un tercio.
`flecha = camino[-1] - camino[len(camino) // 3]`, y devuelve `flecha / np.linalg.norm(flecha)`.
''', '''def por_donde_iba(camino):
    ...
    return ...

prueba = np.array([[0.0, 5.0], [0.0, 0.0], [3.0, 4.0], [6.0, 8.0]])
comprueba(numeros(respuesta_de(por_donde_iba, prueba)) if hecho(por_donde_iba, prueba) else Ellipsis, [0.6, 0.8])
listo = listo_4 and hecho(por_donde_iba, prueba)

def cerrar(camino, azar, cede):
    """Cerrar es lo mismo que abrir, con la flecha al revés. Como sabe cuánto lo abrió, al final va despacio. Devuelve la fuerza más grande."""
    return tirar(CERO, azar, cede, tira=-por_donde_iba(camino), largo=np.linalg.norm(camino[-1] - camino[0]) + 15, frena=50)[0]

def grados_entre(flecha, cajon):
    """Cuántos grados se equivoca esa flecha, comparada con la guía de verdad."""
    return abs(vuelta_corta(np.degrees(np.arctan2(-flecha[1], -flecha[0])) - cajon[2] - cajon[3]))

if listo:
    azar = np.random.default_rng(3)
    CASA = [un_cajon(azar) for cajon in range(6)]            # los seis cajones de la casa
    RECUERDOS = {}
    plt.figure(figsize=(11, 3.4))
    for cual, cajon in enumerate(CASA):
        bien, mayor, camino = abrir(cajon, azar, CEDE)
        if bien:
            RECUERDOS[cual] = por_donde_iba(camino)
            print(f"cajón {cual + 1}: abierto, con {round(mayor)} N y {len(camino) - 1} pasos. Cree que sale por ahí, y se equivoca en {round(grados_entre(RECUERDOS[cual], cajon))} grados")
        else:
            print(f"cajón {cual + 1}: no ha podido ({round(mayor)} N)")
        guia = -np.array([np.cos(np.radians(cajon[2] + cajon[3])), np.sin(np.radians(cajon[2] + cajon[3]))])
        plt.plot(*(camino - camino[0] + [0, 250 * cual]).T[::-1], ".-", color=VERDE, label="por donde ha ido la mano" if cual == 0 else None)
        plt.plot(*np.array([[0, 250 * cual], 180 * guia + [0, 250 * cual]]).T[::-1], color=GRIS, linestyle="--", label="la guía de verdad" if cual == 0 else None)
    plt.gca().set_aspect("equal")
    plt.ylim(20, -260)
    plt.title("los seis cajones, vistos desde arriba. La mano tira hacia arriba (mm)", fontsize=10)
    plt.legend(fontsize=8, ncol=2)
    plt.show()''', [
    '''    flecha = camino[-1] - camino[len(camino) // 3]''',
    '''    return flecha / np.linalg.norm(flecha)'''],
    "Dos líneas: `flecha = camino[-1] - camino[len(camino) // 3]` y `return flecha / np.linalg.norm(flecha)`.",
    """El camino de la mano va casi encima de la guía, y se equivoca en 3 grados como mucho. La guía estaba **escondida** dentro del mueble. Ningún ojo la podía ver. Ahora está en la cabeza de la mano, y la ha metido ahí el propio cajón, al llevarla.

Los primeros puntos van algo torcidos. Ahí aún tiraba recto, sin saber nada. Por eso los hemos dejado fuera de la cuenta.""",
    titulo="Lo que le ha enseñado la guía"), md('''
Y ahora lo aprovecha. La segunda vez no tantea: tira **hacia donde recuerda**, con pasos más largos, y cede solo la mitad, porque ya sabe por dónde va. Y si ya conoce el camino, también lo sabe **cerrar**.
'''), code('''if listo:
    print("             la primera vez        cerrar        de memoria")
    for cual, recuerdo in RECUERDOS.items():
        _, mayor, camino = abrir(CASA[cual], azar, CEDE)
        mayor_2 = cerrar(camino, azar, CEDE / 2)
        bien, mayor_3, camino_3 = abrir(CASA[cual], azar, CEDE / 2, tira=recuerdo, paso=8)
        print(f"cajón {cual + 1}: {round(mayor):>8} N, {len(camino) - 1} pasos {round(mayor_2):>9} N {round(mayor_3):>10} N, {len(camino_3) - 1} pasos", "" if bien else "  ← mal")'''), md('''
De unos 35 pasos a 23. Y los cajones que la primera vez costaban 19 o 14 newtons, ahora 7 o 10. Con los que ya salían fáciles no gana fuerza: al ir más deprisa, a veces gasta un poco más.

Y ha aprendido a cerrarlos **sin haberlo practicado**. Cerrar es el mismo camino al revés. Quien entiende el mecanismo se ahorra media lección.
'''), md('''
## 6. Dónde está el aprendizaje

En dos sitios, y cada uno va a un ritmo.

- **`CEDE`: cómo de blanda ser.** Lo aprende una vez, probando, y le vale para todos los cajones.
- **`RECUERDOS`: por dónde sale cada uno.** Lo aprende en cinco segundos, abriéndolo, y vale solo para ese.

**Con una persona.** Tú también tienes las dos. Sabes abrir puertas en general, y además sabes que la del baño hay que levantarla un poco. Y si te cambian la puerta del baño, el primer día te peleas con ella.

**Dónde falla la comparación.** Tú notas también el ruido, el temblor y el calor. Ella solo tiene tres números por instante.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Ceder de lado y mandar por delante | En 9.2 y 9.3: puertas, palancas y tarros |
| La fuerza dice lo que la vista no ve | En 11.2, al meter una pieza en su agujero |
| Un límite de fuerza | En la etapa 14, y en cualquier robot que trabaje con personas |
'''), md('''
## 7. Hito 9.1

**Diez cajones nuevos.** Tiene que abrir cada uno, cerrarlo, y volver a abrirlo de memoria, a paso largo. Valen los que salgan bien las tres veces sin pasar **nunca** de 30 newtons. Hacen falta 9 de 10.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 5")
    fallos = 1
else:
    azar, bien_todo = np.random.default_rng(9100), 0
    for vez in range(10):
        cajon = un_cajon(azar)
        abre, mayor_1, camino = abrir(cajon, azar, CEDE)
        cierra, repite, mayor_2, mayor_3 = False, False, 0.0, 0.0
        if abre:
            recuerdo = por_donde_iba(camino)
            mayor_2 = cerrar(camino, azar, CEDE / 2)
            cierra = abierto() < 15 and mayor_2 < LIMITE
            repite, mayor_3, _ = abrir(cajon, azar, CEDE / 2, tira=recuerdo, paso=8)
        bien_todo += abre and cierra and repite
        print(f"cajón {vez + 1:>2}: abrir {round(mayor_1):>3} N, cerrar {round(mayor_2):>3} N, de memoria {round(mayor_3):>3} N", "" if abre and cierra and repite else "  ← mal")
    print(f"Bien las tres veces: {bien_todo} de 10 (hacen falta 9)")
    fallos = int(bien_todo < 9)

if fallos == 0:
    print("HITO 9.1 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `**mas` | Recoge lo que le pasen de más (`tira=…`, `paso=…`) y se lo da tal cual a `tirar` |
| `.T[::-1]` | Cambia x por y, para dibujar el mapa con el brazo arriba |
| `global CERO` | Guarda el cero de la muñeca fuera de la función, para usarlo luego al cerrar |
'''), md('''
## 8. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `poner_cajon(x, y, mira, sale)` | Pone el mueble, cerrado. `sale` son los grados que se tuerce la guía |
| `agarrar_tirador(…)` | Va a la barra y la agarra. Devuelve el **cero** de la muñeca: lo que sentía antes de tocar |
| `lo_que_siente(azar)` | Los newtons que nota la muñeca, con ruido |
| `llevar_la_mano_a(x, y)` | Un pasito de 8 centésimas de segundo |

**Por qué hay que apuntar el cero.** El sensor nota también lo que pesa la mano. Se apunta lo que marca en el aire, y se resta. Es lo mismo que poner la báscula a cero con el plato encima.

## 9. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Cuanto más cede, peor, desde el principio | Se aparta hacia el lado contrario: repasa el signo de `de_lado` |
| Tiembla cada vez más | Cede demasiado. Lo verás en C9.1 |
| Abre, pero de memoria falla | Repasa `por_donde_iba`: tiene que medir 1 |

## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Restricción | Lo que un mecanismo no deja hacer. Un cajón solo deja una cosa |
| Sensor de fuerza en la muñeca | Mide cuánto empuja la mano contra el mundo |
| Ceder (en inglés, *compliance*) | Apartarse según la fuerza que notas |
| Admitancia | Cuántos milímetros cede por cada newton. Lo contrario de dureza |

**Sigue en C9.1**, el cuaderno de ciencia: cuántas cosas te deja hacer un mecanismo, y por qué ceder demasiado hace temblar.
''')]
