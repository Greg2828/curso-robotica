"""El cuaderno P9.2: girar una manilla, abrir una puerta siguiendo el arco y deducir dónde está la bisagra. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun7 import COGIDAS
from comun8 import BRAZO, LLEGAR, PIEZAS, VIAJAR
from comun9 import CAJON, PUERTA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
montar_puesto(con_puerta)
poner_puerta(3000, 0)                                        # lejos, para que no estorbe al pensar
MIRADOR = posturas_para([330, -250, 200, -20])[0]
LIMITE = 30                                                  # newtons

def una_puerta(azar):
    """Una puerta cualquiera: x, y, hacia dónde mira la palma, milímetros de la manilla a la bisagra, de qué lado está la bisagra y hacia dónde gira la manilla."""
    x, y = azar.uniform([660, -250], [720, -50])
    return x, y, np.degrees(np.arctan2(y, x - 150)) + azar.uniform(-10, 10), azar.uniform(240, 340), int(azar.choice([1, -1])), int(azar.choice([1, -1]))

print("Taller listo.")
'''

P = [md(r'''
# P9.2 · La puerta y la bisagra que no se ve

**Etapa 9, usa mecanismos. Cuaderno de práctica.** Va después de C9.1.

## Qué vas a hacer hoy

Abres unas cincuenta puertas al día sin pensarlo. Y hay mucho dentro: girar la manilla, tirar un poco, soltar la manilla, y dejar que la puerta te lleve la mano en **círculo**.

Hoy la mano aprende las cuatro cosas. Y como en P9.1, hay algo que no se ve: no sabe hacia qué lado gira la manilla, ni de qué lado está la bisagra.

1. Girará una manilla sin soltarla, moviéndose en arco.
2. Tanteará la manilla: si no va hacia un lado, hacia el otro.
3. Seguirá un camino que **no es recto**, y probará cuánta prisa se puede permitir.
4. Y al final sabrá dónde está la bisagra, sin haberla visto nunca.

Hay cinco «✏ Tu turno». Calcula dos horas.
'''), recuerda([
    ("¿Qué hace la mano cuando nota fuerza de lado?", "Se aparta un poco: cede (P9.1)."),
    ("Si ves un trozo de círculo, ¿puedes saber dónde está el centro?", "Sí. Así encontraba el centro de una pieza de la que solo veía una cara (P8.5)."),
    ("¿Cuántas cosas deja hacer una puerta?", "Una: girar en su bisagra (C9.1)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + COGIDAS + PIEZAS + CAJON + PUERTA + EXTRA, True), md('''
## 2. Lo que ve la mano

Dos puertas. Una tiene la bisagra a la izquierda, y otra a la derecha (mirando la puerta de frente).
'''), code('''fotos = []
for bisagra in [1, -1]:
    empezar_en(MIRADOR)
    poner_puerta(690, -150, -15, 280, bisagra, 1)
    fotos += [foto("ojo"), foto()]
mediapy.show_images(fotos, titles=["bisagra a la izquierda: su ojo", "desde fuera", "bisagra a la derecha: su ojo", "desde fuera"], width=260)'''), md('''
Por delante son iguales. Desde fuera, si te fijas mucho, se ve un trocito del **pestillo**, amarillo, junto al marco. Ese pestillo es de verdad: mientras la manilla esté derecha, la puerta no se abre por mucho que tires.

## 3. Girar sin soltar

La manilla es una barra que gira por abajo, y un muelle la devuelve a su sitio. Para girarla sin soltarla, la mano tiene que moverse en **arco**, y ladearse a la vez.
'''), *turno('''
La barra mide `radio` desde su eje hasta la mano. Si gira un ángulo, la mano está a `radio * np.sin(angulo)` hacia el lado, y a `radio * np.cos(angulo)` de alto. Es la circunferencia de C1.4, contada desde arriba. Devuelve los dos.
''', '''def sitio_en_el_arco(radio, angulo):
    return ...

comprueba(numeros(respuesta_de(sitio_en_el_arco, 100.0, np.radians(30)), 1) if hecho(sitio_en_el_arco, 100.0, 0.5) else Ellipsis, [50.0, 86.6])
listo_1 = hecho(sitio_en_el_arco, 100.0, 0.5)

def girar_manilla(puerta, cero, azar, desde, hasta, sitio, radio, tope=99, vistas=None):
    """Gira la mano y la manilla a la vez, de 2 en 2 grados. `sitio`: dónde estaba la mano con la manilla derecha. Devuelve hasta dónde ha llegado y la fuerza en cada paso.
    Si nota más de `tope` newtons, se para."""
    mira, fuerzas = puerta[2], []
    al_lado = np.array([-np.sin(np.radians(mira)), np.cos(np.radians(mira))])
    grados = desde
    for grados in np.linspace(desde, hasta, max(2, round(abs(hasta - desde) / 2) + 1))[1:]:
        lado, alto = sitio_en_el_arco(radio, np.radians(grados))
        pasito(*(sitio + al_lado * lado), EJE_MANILLA + alto, mira, -grados, vistas)
        fuerzas.append(np.linalg.norm(lo_que_siente(azar) - cero))
        if fuerzas[-1] > tope:
            break
    return grados, np.array(fuerzas)

if listo_1:
    azar, vistas = np.random.default_rng(92), []
    puerta = (690, -150, -15, 280, 1, -1)
    poner_puerta(*puerta)
    cero = agarrar_manilla(puerta, azar, vistas=vistas)
    sitio, radio = la_mano()[0][:2].copy(), la_mano()[0][2] - EJE_MANILLA
    _, fuerzas = girar_manilla(puerta, cero, azar, 0, 30, sitio, radio, vistas=vistas)
    print(f"La manilla ha girado {round(como_esta_la_puerta()[1])} grados, con {round(fuerzas.max())} newtons como mucho")
    mediapy.show_video(vistas, fps=12, width=420)''', [
    '''    return radio * np.sin(angulo), radio * np.cos(angulo)'''],
    "`radio * np.sin(angulo), radio * np.cos(angulo)`.",
    "La mano no gira solo la muñeca: va por el arco **y** se ladea lo mismo que la barra. Si hiciera solo una de las dos cosas, la barra se le escurriría.",
    titulo="Ir por el arco"), md('''
## 4. ¿Hacia qué lado?

No lo sabe, así que prueba. Un poco hacia un lado, y si la muñeca protesta, hacia el otro. Tú haces lo mismo con el grifo de un hotel.
'''), *turno('''
`lado` es 1 o −1. Si la fuerza pasa de 17 newtons, el lado contrario: `-lado`. Si no, el mismo. En una línea: `-lado if fuerza > 17 else lado`.
''', '''def que_lado(lado, fuerza):
    return ...

comprueba([limpio(respuesta_de(que_lado, *q)) for q in [(1, 25.0), (1, 8.0), (-1, 25.0)]] if hecho(que_lado, 1, 25.0) else Ellipsis, [-1, 1, 1])
listo_3 = listo_1 and hecho(que_lado, 1, 25.0)

def abrir_manilla(puerta, cero, azar, lado=1, vistas=None):
    """Tantea la manilla hasta girarla 30 grados. Devuelve el lado bueno, el sitio y el radio de la mano, y la fuerza más grande."""
    sitio, radio = la_mano()[0][:2].copy(), la_mano()[0][2] - EJE_MANILLA
    grados, fuerzas = girar_manilla(puerta, cero, azar, 0, 10 * lado, sitio, radio, tope=17, vistas=vistas)
    lado, mayor = que_lado(lado, fuerzas[-1]), fuerzas.max()
    _, fuerzas = girar_manilla(puerta, cero, azar, grados, 30 * lado, sitio, radio, vistas=vistas)
    return lado, sitio, radio, max(mayor, fuerzas.max())

if listo_3:
    azar, bien = np.random.default_rng(5), 0
    for vez in range(6):
        puerta = una_puerta(azar)
        poner_puerta(*puerta)
        lado, _, _, mayor = abrir_manilla(puerta, agarrar_manilla(puerta, azar), azar)
        bien += como_esta_la_puerta()[1] > 25
        print(f"puerta {vez + 1}: gira hacia la {'izquierda' if lado > 0 else 'derecha'}{'' if lado == 1 else ' (ha tenido que cambiar)'}. Fuerza más grande, {round(mayor)} N")
    print(f"Manillas abiertas: {bien} de 6")''', [
    '''    return -lado if fuerza > 17 else lado'''],
    "`-lado if fuerza > 17 else lado`.",
    """¿De dónde sale el 17? De probar 350 manillas. Hacia el lado bueno nunca pasó de 14,5 newtons, y hacia el malo nunca bajó de 19,8. En medio hay sitio para poner la raya.

Equivocarse le cuesta medio segundo y unos 20 newtons. Es barato, si te das cuenta **pronto**. Lo caro es insistir.""",
    titulo="Si protesta, al otro"), md('''
## 5. Un camino que se curva

En P9.1 la flecha hacia donde tiraba era siempre la misma. Con una puerta, eso falla: la manilla va en círculo, y la flecha buena cambia a cada paso.

¿Cómo va a saber cuál toca, si no sabe dónde está la bisagra? Mirando **por dónde ha ido** en los últimos pasos. La puerta la va llevando.
'''), *turno('''
Mezcla las dos flechas: siete partes de la de antes y tres de la que acaba de notar. `nueva = 0.7 * tira + 0.3 * ultima`. Y que siga midiendo 1: devuelve `nueva / np.linalg.norm(nueva)`.
''', '''def torcer_la_flecha(tira, ultima):
    ...
    return ...

prueba = np.array([1.0, 0.0]), np.array([0.0, 1.0])
comprueba(numeros(respuesta_de(torcer_la_flecha, *prueba)) if hecho(torcer_la_flecha, *prueba) else Ellipsis, [0.919, 0.394])
listo_4 = listo_3 and hecho(torcer_la_flecha, *prueba)

def abrir_puerta(puerta, azar, lado=1, paso=5, hasta=60, sigue=True, vistas=None):
    """Lo hace todo: agarrar, girar la manilla, entreabrir, devolver la manilla a su sitio y seguir el arco. Devuelve una libreta con lo que ha pasado."""
    poner_puerta(*puerta)
    cero = agarrar_manilla(puerta, azar, vistas=vistas)
    lado, sitio, radio, mayor = abrir_manilla(puerta, cero, azar, lado, vistas)
    mira = np.radians(puerta[2])
    tira, al_lado = -np.array([np.cos(mira), np.sin(mira)]), np.array([-np.sin(mira), np.cos(mira)])
    corre, alto = sitio_en_el_arco(radio, np.radians(30 * lado))
    for avanza in range(5, 41, 5):                           # entreabrir: 4 centímetros, con la manilla girada
        pasito(*(sitio + al_lado * corre + avanza * tira), EJE_MANILLA + alto, puerta[2], -30 * lado, vistas)
        mayor = max(mayor, np.linalg.norm(lo_que_siente(azar) - cero))
    sitio = sitio + 40 * tira                                # el pestillo ya está fuera: la manilla, a su sitio
    mayor = max(mayor, girar_manilla(puerta, cero, azar, 30 * lado, 0, sitio, radio, vistas=vistas)[1].max())
    camino = [la_mano()[0][:2].copy()]
    for n in range(round(700 / paso)):                       # y ahora, el arco
        fuerza = (lo_que_siente(azar) - cero)[:2]
        mayor = max(mayor, np.linalg.norm(fuerza))
        if sigue and len(camino) > 5 and np.linalg.norm(camino[-1] - camino[-5]) > 1.2 * paso:
            tira = torcer_la_flecha(tira, (camino[-1] - camino[-5]) / np.linalg.norm(camino[-1] - camino[-5]))
        avanza = paso * min(1, 12 / max(1, np.linalg.norm(fuerza)))                                       # si pesa, más despacio
        sitio = la_mano()[0][:2] + avanza * tira             # se cuenta desde donde está la mano DE VERDAD: así la puerta manda
        if np.linalg.norm(fuerza) > 60 or not pasito(*sitio, EJE_MANILLA + radio, puerta[2], 0.0, vistas):
            break
        camino.append(la_mano()[0][:2].copy())
        if como_esta_la_puerta()[0] > hasta:
            break
    return {"abierta": como_esta_la_puerta()[0], "mayor": mayor, "lado": lado, "camino": np.array(camino)}

if listo_4:
    vistas = []
    for sigue, nombre in [(False, "con la flecha fija"), (True, "torciendo la flecha")]:
        azar = np.random.default_rng(31)
        salen = [abrir_puerta(una_puerta(azar), azar, sigue=sigue) for vez in range(12)]
        bien = sum(sale["abierta"] > 59 and sale["mayor"] < LIMITE for sale in salen)
        print(f"{nombre:<20} abre bien {bien} de 12 puertas. Fuerzas:", *[round(sale["mayor"]) for sale in salen])
    abrir_puerta((690, -150, -15, 260, 1, -1), azar, vistas=vistas)
    mediapy.show_video(vistas, fps=15, width=420)''', [
    '''    nueva = 0.7 * tira + 0.3 * ultima''',
    '''    return nueva / np.linalg.norm(nueva)'''],
    "Dos líneas: `nueva = 0.7 * tira + 0.3 * ultima` y `return nueva / np.linalg.norm(nueva)`.",
    """Con la flecha fija, cuatro de las doce puertas piden más de 30 newtons, y una llega a 278: la mano tira hacia un lado y la puerta va hacia otro. Torciéndola, salen **las doce**, y ninguna pasa de 22.

¿Y solo a lo de antes? Entonces la flecha no se tuerce nunca: es la primera línea. ¿Y solo a lo último? Lo hemos medido con 56 puertas, y **da lo mismo**: 53 bien de las dos maneras (con la flecha fija, 43). Tiene su motivo: «lo último» son ya cuatro pasos juntos, así que un temblor suelto casi no se nota. La mezcla es una prudencia, y aquí no se gana nada con ella.

Fíjate en una línea de `abrir_puerta`: `sitio = la_mano()[0][:2] + avanza * tira`. Cada paso se cuenta **desde donde está la mano de verdad**, no desde donde le mandamos estar. Parece un detalle. En la primera versión de este cuaderno lo hacíamos al revés: si la puerta se retrasaba, las órdenes se iban sumando, y una de cada ocho puertas acababa a 50 newtons. Además, la flecha no parecía servir de nada. El fallo no estaba en la idea, sino en esa línea.""",
    titulo="Siete partes y tres"), md('''
**Buen sitio para parar.**
'''), *turno('''
¿Y cómo de deprisa? Que lo pruebe: pasos de 3, 5, 7 y 10 milímetros, con ocho puertas cada uno. `bien` guarda, para cada paso, cuántas ha abierto sin pasarse de fuerza.
Quédate con **el paso que más puertas abre bien**: `max(bien, key=bien.get)`. Si dos empatan, se queda con el primero de la lista, que es el más lento.
''', '''def el_mejor_paso(bien):
    return ...

comprueba(limpio(respuesta_de(el_mejor_paso, {1: 3, 2: 7, 5: 4})) if hecho(el_mejor_paso, {1: 3, 2: 7}) else Ellipsis, 2)
listo_5 = listo_4 and hecho(el_mejor_paso, {1: 3, 2: 7})
if listo_5:
    bien = {}
    print("paso      bien abiertas     fuerza más grande, de media     la peor")
    for paso in [3, 5, 7, 10]:
        azar = np.random.default_rng(40)
        salen = [abrir_puerta(una_puerta(azar), azar, paso=paso) for vez in range(8)]
        mayores = [sale["mayor"] for sale in salen]
        bien[paso] = sum(sale["abierta"] > 59 and sale["mayor"] < LIMITE for sale in salen)
        print(f"{paso} mm {bien[paso]:>12} de 8 {round(np.mean(mayores)):>22} N {round(max(mayores)):>17} N")
    PASO = el_mejor_paso(bien)
    print(f"Se queda con pasos de {PASO} mm")''', [
    '''    return max(bien, key=bien.get)'''],
    "`max(bien, key=bien.get)`.",
    """Con 3 y con 5 milímetros abre bien las ocho. Con 7, cuatro. Con 10, solo una, y llega a tirar con 120 newtons. Al ir deprisa, la flecha se queda vieja antes de que le dé tiempo a torcerla.

Dos pasos han empatado, y se ha quedado con el más lento. Con 5 iría igual de bien y tardaría menos. Tú también abres con cuidado una puerta que no conoces, y de un tirón la de tu casa.""",
    titulo="La prisa que se puede permitir"), md('''
## 6. La mente del robot: la bisagra que no ha visto

La mano ha hecho un trozo de círculo. Y ya sabes sacar un centro de un trozo de círculo.
'''), *turno('''
Si sabe el radio, y cuánto ha andado por el arco, sabe cuánto ha girado la puerta. Sin mirarla. El ángulo es `recorrido / radio`, en radianes: así se definieron en C1.4. Pásalo a grados con `np.degrees(…)`.
''', '''def cuanto_ha_girado(recorrido, radio):
    return ...

comprueba(limpio(respuesta_de(cuanto_ha_girado, np.pi * 100, 200.0)) if hecho(cuanto_ha_girado, 1.0, 1.0) else Ellipsis, 90.0)
listo = listo_5 and hecho(cuanto_ha_girado, 1.0, 1.0)

def circulo(puntos):
    """La circunferencia que mejor pasa por esos puntos (P8.5). Devuelve el centro y el radio."""
    a, b, c = np.linalg.lstsq(np.column_stack([2 * puntos, np.ones(len(puntos))]), (puntos**2).sum(axis=1), rcond=None)[0]
    return np.array([a, b]), np.sqrt(c + a**2 + b**2)

def lo_que_deduce(puerta, camino):
    """De qué lado cree que está la bisagra, dónde, y cuánto cree que ha abierto la puerta."""
    centro, radio = circulo(camino[3:])
    mira = np.radians(puerta[2])
    recorrido = np.linalg.norm(np.diff(camino, axis=0), axis=1).sum()
    return (1 if (centro - camino[0]) @ [-np.sin(mira), np.cos(mira)] > 0 else -1), centro, radio, cuanto_ha_girado(recorrido, radio)

if listo:
    azar = np.random.default_rng(8)
    fig, cuadros = plt.subplots(1, 4, figsize=(13, 3.4))
    for cuadro in cuadros:
        puerta = una_puerta(azar)
        sale = abrir_puerta(puerta, azar, paso=PASO)
        lado, centro, radio, grados = lo_que_deduce(puerta, sale["camino"])
        verdad = 1000 * datos.xanchor[modelo.joint("puerta").id][:2]
        print(f"Cree que la bisagra está a la {'izquierda' if lado > 0 else 'derecha'} ({'sí' if lado == puerta[4] else 'no'}), a {round(radio)} mm (son {round(puerta[3])}), y que ha girado {round(grados)} grados (son {round(sale['abierta'])})")
        cuadro.plot(-sale["camino"][:, 1], sale["camino"][:, 0], color=VERDE, linewidth=4, label="por donde ha ido la mano")
        cuadro.plot(-centro[1], centro[0], "x", color=ROJO, markersize=11, markeredgewidth=3, label="donde cree que está la bisagra")
        cuadro.plot(-verdad[1], verdad[0], "o", color=GRIS, markersize=9, label="donde está")
        cuadro.set_aspect("equal")
        cuadro.set_xlim(-300, 650)
        cuadro.set_ylim(350, 1050)
    cuadros[0].legend(fontsize=6)
    plt.show()''', [
    '''    return np.degrees(recorrido / radio)'''],
    "`np.degrees(recorrido / radio)`.",
    """Acierta el lado las cuatro veces, y la distancia, con un centímetro de error como mucho. **Nunca ha visto la bisagra.** La ha sacado de por dónde la dejaba ir la puerta.

El ángulo le sale unos 8 grados corto siempre. Tiene su explicación: empieza a contar con la puerta ya entreabierta 4 centímetros, y con esa anchura, 4 centímetros son justo unos 8 grados.""",
    titulo="Recorrido entre radio"), md('''
## 7. Dónde está el aprendizaje

En lo que se lleva de cada puerta: **hacia dónde gira su manilla y dónde tiene la bisagra**. Dos cosas que no se ven, y que ha sacado de notar por dónde podía ir y por dónde no.

**Con una persona.** Un bebé de un año pasa horas abriendo y cerrando la misma puerta de un armario. No está jugando a nada: está haciendo esto. Mueve, nota, y se hace un mapa de lo que hay detrás.

**Dónde falla la comparación.** El bebé, con las semanas, aprende algo más grande: que las puertas **en general** giran. A nuestra mano eso se lo hemos dado hecho, con la fórmula del círculo. En 9.4 lo aprenderá una red, sin que nadie le diga lo que es una puerta.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Moverse en arco sin soltar | En 9.3 y 11.4, al girar tapas y tuercas |
| Seguir lo que nota en los últimos pasos | En 9.4: una sola red para cajones, puertas y tapas |
| Hacerlo por partes: girar, entreabrir, soltar, seguir | En la etapa 10, donde esas partes se aprenden mirando |
'''), md('''
## 8. Hito 9.2

**Diez puertas nuevas, en sitios nuevos.** Cada una, abierta 60 grados sin pasar nunca de 30 newtons, y diciendo, sin mirarla, de qué lado está la bisagra y cuánto se ha abierto, con 15 grados de margen. Hacen falta 9 de 10. Y al final, las que ha abierto, otra vez de memoria: con la manilla **a la primera**.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 6")
    fallos = 1
else:
    azar, bien_todo, a_la_primera, recordadas = np.random.default_rng(9200), 0, 0, []
    for vez in range(10):
        puerta = una_puerta(azar)
        sale = abrir_puerta(puerta, azar, paso=PASO)
        lado, _, _, grados = lo_que_deduce(puerta, sale["camino"]) if len(sale["camino"]) > 10 else (0, 0, 0, 0)
        bien = sale["abierta"] > 59 and sale["mayor"] < LIMITE and lado == puerta[4] and abs(grados - sale["abierta"]) < 15
        bien_todo += bien
        if bien:
            recordadas.append((puerta, sale["lado"]))
        print(f"puerta {vez + 1:>2}: {round(sale['abierta']):>3} grados, {round(sale['mayor']):>3} N, bisagra {'bien' if lado == puerta[4] else 'mal'}, cree que ha abierto {round(grados)}", "" if bien else "  ← mal")
    for puerta, recuerdo in recordadas:
        poner_puerta(*puerta)
        lado = abrir_manilla(puerta, agarrar_manilla(puerta, azar), azar, lado=recuerdo)[0]
        a_la_primera += lado == recuerdo and como_esta_la_puerta()[1] > 25
    print(f"Bien: {bien_todo} de 10 (hacen falta 9). De memoria, la manilla a la primera en {a_la_primera} de {len(recordadas)}")
    fallos = int(bien_todo < 9) + int(a_la_primera < len(recordadas))
    entornada = limpio(cuanto_ha_girado(100, 400))
    print(f"Y una puerta ancha, de 400 mm, que ha andado 100 por el arco: dice {round(entornada)} grados (son 14)")
    fallos += int(abs(entornada - 14.3) > 1)

if fallos == 0:
    print("HITO 9.2 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.linspace(desde, hasta, …)[1:]` | Los grados por los que va pasando, sin el primero, que es donde ya está |
| `np.diff(camino, axis=0)` | De cada punto al siguiente: los pasitos. Sumando lo que miden sale lo que ha andado |
| `camino[-5]` | Donde estaba la mano hace cuatro pasos |
'''), md('''
## 9. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `poner_puerta(x, y, mira, ancho, bisagra, manilla)` | Pone la puerta, cerrada, con el pestillo echado |
| `pasito(x, y, alto, mira, ladeo)` | Lleva la mano un poquito, ladeándola si hace falta |
| `como_esta_la_puerta()` | Lo que ha girado de verdad la puerta, y la manilla. Es para corregir |

**Tres cosas que probamos y salieron mal.** Seguir tirando con la manilla girada: el muelle se lleva la mano, y se atasca. Girar la mano a la vez que la puerta: más fuerza, no menos, porque la barra es redonda y ya gira sola dentro de la mano. Y aflojar los dedos para hacer gancho: la barra baila.

## 10. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| La manilla gira, pero la puerta no se abre | El pestillo sigue echado: la manilla no ha llegado a 25 grados. Repasa `sitio_en_el_arco` |
| Cambia de lado siempre, o nunca | Repasa `que_lado` |
| Se atasca a medio abrir | La flecha no se tuerce, o no mide 1. Repasa `torcer_la_flecha` |
| Con la puerta ancha no dice 14 grados | La división está al revés. Repasa `cuanto_ha_girado` |

## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Palanca | Una barra que gira sobre un punto fijo. La manilla es una |
| Arco | Un trozo de circunferencia |
| Pestillo | La pieza que impide abrir hasta que giras la manilla |

**Sigue en C9.2**, el cuaderno de ciencia: por qué la palanca no regala nada.
''')]
