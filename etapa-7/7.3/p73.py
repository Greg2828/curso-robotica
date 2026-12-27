"""El cuaderno P7.3: dejar un cilindro en su sitio. La muñeca aprende qué espera notar, y el ojo aprende de los que dejó mal puestos. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun7 import COGER, COGIDAS, MESAS, MUNECA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
CILINDROS = [30, 35, 40, 45, 50, 55, 60, 65, 70]             # diámetros, en milímetros
montar_mesa([(diametro / 2, 140, [0.05, 0.15, 1, 1]) for diametro in CILINDROS])
RIGIDEZ = 4000.0                                             # newtons que hace la muñeca por cada metro que le falta para llegar
MARCA = np.array([0.0, 180.0])                               # donde hay que dejarlo
TROZO = 0.02                                                 # cada dos centésimas de segundo, la muñeca se pregunta qué nota

def traer(cuales, semilla, sitio_mano=None, **mesa):
    """Coge un cilindro por mesa y lo lleva encima de la marca, a 12 cm de la mesa. `sitio_mano(foto)` dice dónde se pone la mano; si no hay, justo en la marca."""
    _, _, mesas = coger(np.array([postura_para(CILINDROS[n]) for n in cuales]), cuales, semilla, **mesa)
    sitios = np.tile(MARCA, (len(cuales), 1)) if sitio_mano is None else np.array([sitio_mano(mesas.mirar(n, "ojo")) for n in range(len(cuales))])
    ir(mesas, sitios, 205.0, 1.0)
    mesas.mover(segundos=0.3)
    return mesas

def ir(mesas, sitios, alto, segundos, camino=suave):
    """Lleva cada mano a su sitio de la mesa y a esa altura."""
    mesas.mover(np.column_stack([sitios, np.broadcast_to(alto, len(sitios)), np.zeros((len(sitios), 3))]), segundos=segundos, camino=camino)

def soltar_y_mirar(mesas, cuales):
    """Abre, se aparta y mira cómo ha quedado: a cuántos milímetros de la marca (de lado a lado y de delante atrás) y si sigue de pie."""
    golpe = mesas.golpe.max(axis=1)
    mesas.mover(dedos=ABIERTA, segundos=0.4, camino=suave)
    golpe = np.maximum(golpe, mesas.golpe.max(axis=1))
    mesas.mover(segundos=0.1)
    golpe = np.maximum(golpe, mesas.golpe.max(axis=1))
    mesas.mover(mesas.muneca + np.array([-110.0, 0, 0, 0, 0, 0]), segundos=0.8, camino=suave)
    mesas.mover(segundos=0.4)
    donde, inclinado = el_suyo(mesas, cuales)
    return donde[:, :2] - MARCA, inclinado < 5, golpe

def resumen(nombre, desvio, de_pie, golpe):
    lejos = np.linalg.norm(desvio, axis=1)
    print(f"{nombre:<34} de pie {round(100 * de_pie.mean()):>3} de 100   a {con_coma(np.median(lejos)):>4} mm de la marca   golpe de {con_coma(np.median(golpe)):>4} N")

print("Taller listo.")
'''

P = [md(r'''
# P7.3 · Dejarlo en su sitio

**Etapa 7, coge y deja. Cuaderno de práctica.** Va después de C7.2.

## Qué vas a hacer hoy

Deja un vaso en la mesa con los ojos cerrados. Lo bajas despacio, notas que toca, y abres la mano. No has medido a qué altura está la mesa: te lo ha dicho ella.

Hoy la mano aprende a hacer eso:

1. Descubrirá que su **muñeca** es una balanza.
2. Aprenderá, bajando muchas veces en el aire, lo que **espera** notar.
3. Usará la **sorpresa** para saber que ha llegado.
4. Y con el ojo aprenderá a ponerlo justo en la marca, a partir de los que dejó torcidos.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Quién avisa de que acaba cada fase de una cogida?", "A veces la piel y a veces el ojo (C7.2)."),
    ("Un muelle, ¿cuánta fuerza hace?", "La rigidez por lo que está estirado (P1.5)."),
    ("¿Qué es una sorpresa, para la mano?", "Notar algo distinto de lo que esperaba (P3.9)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + MUNECA + MESAS + COGER + COGIDAS + EXTRA, True), md(r'''
## 2. La muñeca es una balanza

El motor de la muñeca es como un muelle (P1.5): le ordenas una altura, y tira hacia ella con más fuerza cuanto más le falta. Si lleva algo que pesa, se queda un pelín **por debajo** de lo que le has pedido. Ese pelín, por la rigidez, es el peso.

$$\text{fuerza} = \text{rigidez} \cdot (\text{orden} - \text{sitio})$$

Es la misma idea con la que la mano pesaba cubos en P6.4, pero con la muñeca.
'''), *turno('''
`orden` y `sitio` vienen en milímetros, y la rigidez va por metro. Escribe `RIGIDEZ * (orden - sitio) / 1000`.
''', '''def fuerza_muneca(orden, sitio):
    return ...

comprueba(limpio(respuesta_de(fuerza_muneca, 200.0, 199.0)), 4.0)
listo_1 = hecho(fuerza_muneca, 200.0, 199.0)

def nota(mesas):
    """Lo que nota ahora la muñeca de cada mesa, en newtons: la altura ordenada menos la que tiene de verdad."""
    return fuerza_muneca(mesas.muneca[:, 2], 1000 * mesas.fisica[:, 3])

if listo_1:
    gramos = [50, 100, 150, 300, 500]
    mesas = traer(np.full(5, 4), 1, pesos=gramos)
    for g, newtons_muneca in zip(gramos, nota(mesas)):
        print(f"Un cilindro de {g:>3} gramos: la muñeca nota {con_coma(newtons_muneca, 2)} N, o sea, {round(1000 * newtons_muneca / 9.81)} gramos")''', [
    '''    return RIGIDEZ * (orden - sitio) / 1000'''],
    "`RIGIDEZ * (orden - sitio) / 1000`.",
    "Acierta el peso con un par de gramos de error. No le hemos puesto ninguna balanza: es el mismo motor que la lleva de un sitio a otro. Medio kilo la baja poco más de **un milímetro**, y con eso le basta.",
    titulo="Lo que le falta, por la rigidez"), md('''
## 3. A ciegas

Primero, sin aprovecharlo. La mano **cree** saber a qué altura está la mesa. Va a esa altura, abre y se va. ¿Y si se equivoca un centímetro? En una mesa de verdad pasa siempre: un mantel, una bandeja, una pata coja.
'''), code('''def a_ciegas(cuales, error, semilla):
    """Baja a donde cree que está la mesa. `error`: cuántos milímetros más alta la cree."""
    mesas = traer(cuales, semilla)
    ir(mesas, np.tile(MARCA, (len(cuales), 1)), 85.0 + error, 1.5)
    return soltar_y_mirar(mesas, cuales)

if listo_1:
    cuales = np.tile(np.arange(9), 6)
    for error, nombre in [(0, "acierta la altura"), (-10, "cree la mesa 10 mm más baja"), (10, "cree la mesa 10 mm más alta")]:
        resumen(nombre, *a_ciegas(cuales, error, 73))'''), md('''
Fíjate en la última columna. Si cree la mesa más baja, sigue empujando cuando ya ha llegado, y la aprieta con casi **40 newtons**: cuatro kilos encima de un vaso. Si la cree más alta, abre en el aire. El cilindro cae un centímetro, casi siempre se queda de pie, y alguno se tumba. Con el vaso lleno de agua, ese centímetro sería un charco.

Y hay otra cosa: ni acertando la altura lo deja en la marca. Se va un centímetro. Eso lo arreglará el ojo, en el apartado 6.
'''), md(r'''
## 4. Lo que espera notar

Idea: bajar poco a poco, y parar cuando la muñeca note **menos peso**, porque entonces lo está aguantando la mesa. Suena bien. Pero prueba esto en tu cabeza: un ascensor que baja. Al arrancar ya pesas menos, y no has llegado a ningún sitio.

A la muñeca le pasa algo parecido. Mientras baja, va siempre un poco **retrasada** respecto a la orden, y eso también cambia lo que nota. ¿Cuánto? Que lo aprenda ella: baja muchas veces en el aire, a distintas velocidades, y apunta.
'''), *turno('''
Con lo apuntado, la mejor recta: `np.polyfit(velocidades, cambios, 1)`. Devuelve la cuesta y la altura (P3.3).
''', '''def aprender_que_esperar(velocidades, cambios):
    return ...

prueba = np.array([0.0, 50.0, 100.0]), np.array([0.0, -5.0, -10.0])
comprueba(numeros(respuesta_de(aprender_que_esperar, *prueba) + 0.0) if hecho(aprender_que_esperar, *prueba) else Ellipsis, [-0.1, 0.0])
listo_2 = listo_1 and hecho(aprender_que_esperar, *prueba)
if listo_2:
    azar = np.random.default_rng(730)
    velocidades = azar.uniform(10, 120, 60)
    mesas = traer(azar.integers(0, 9, 60), 730)
    pesaba = nota(mesas)
    for trozo in range(15):                                  # baja en el aire tres décimas de segundo
        mesas.mover(mesas.muneca - np.outer(velocidades * TROZO, [0, 0, 1, 0, 0, 0]), segundos=TROZO)
    cambios = nota(mesas) - pesaba
    cuesta, altura = aprender_que_esperar(velocidades, cambios)
    plt.figure(figsize=(6, 3))
    plt.plot(velocidades, cambios, "o", color=AZUL, markersize=4, label="lo que ha notado")
    plt.plot([10, 120], [cuesta * 10 + altura, cuesta * 120 + altura], color=ROJO, label="lo que espera notar")
    plt.xlabel("mm por segundo, hacia abajo")
    plt.ylabel("cambio en la fuerza (N)")
    plt.legend()
    plt.show()
    print(f"Bajando a 60 mm por segundo espera notar {con_coma(-(cuesta * 60 + altura))} N menos, sin haber tocado nada. El cilindro pesa {con_coma(np.median(pesaba))}")''', [
    '''    return np.polyfit(velocidades, cambios, 1)'''],
    "`np.polyfit(velocidades, cambios, 1)`.",
    "Una recta casi perfecta. Mira el último número: solo por bajar a esa velocidad, la muñeca nota 2,6 newtons menos. Eso es **más** de lo que pesa el cilindro. Si parase al notar menos peso, pararía nada más empezar. Lo probamos, y eso es justo lo que hizo: soltó el cilindro a 11 centímetros de la mesa.",
    titulo="Bajar en el aire"), md('''
## 5. La sorpresa

Ahora sí. Lo que cuenta no es lo que nota, sino lo que nota **de menos respecto a lo que esperaba**. Mientras baja en el aire, la sorpresa es cero. En cuanto la mesa empieza a aguantar el cilindro, crece.
'''), *turno('''
Ha tocado si lo que nota está por debajo de lo que espera en más de **medio** cilindro: `nota_ahora < espera - peso / 2`.
''', '''def ha_tocado(nota_ahora, espera, peso):
    return ...

prueba = np.array([-2.0, -3.5]), np.array([-2.1, -2.1]), 1.5
comprueba(numeros(respuesta_de(ha_tocado, *prueba)) if hecho(ha_tocado, *prueba) else Ellipsis, [0.0, 1.0])
listo_3 = listo_2 and hecho(ha_tocado, *prueba)

def bajar_hasta_notar(mesas, mesa_creida=0.0, velocidad=60.0, apuntes=None):
    """Baja deprisa hasta 3 cm de donde cree que está la mesa, y luego poco a poco, preguntándose cada dos centésimas si ha tocado."""
    pesaba, golpe = nota(mesas), np.zeros(len(mesas.fisica))
    ir(mesas, mesas.muneca[:, :2], 115.0 + mesa_creida, 0.8)
    mesas.mover(segundos=0.2)
    parada = np.zeros(len(mesas.fisica), bool)
    for trozo in range(300):
        mesas.mover(mesas.muneca - np.outer(~parada * velocidad * TROZO, [0, 0, 1, 0, 0, 0]), segundos=TROZO)
        golpe = np.maximum(golpe, mesas.golpe.max(axis=1))
        espera = pesaba + cuesta * velocidad + altura
        if apuntes is not None:
            apuntes.append((trozo * TROZO, nota(mesas)[0], espera[0]))
        if trozo > 8:                                        # las primeras centésimas está arrancando
            parada = parada | ha_tocado(nota(mesas), espera, pesaba)
        if parada.all():
            break
    return golpe

if listo_3:
    cuales, azar = np.tile(np.arange(9), 6), np.random.default_rng(731)
    for velocidad in [30, 60, 120]:
        mesas = traer(cuales, 73)
        golpe = bajar_hasta_notar(mesas, azar.uniform(-15, 15, 54), velocidad)
        desvio, de_pie, golpe_al_abrir = soltar_y_mirar(mesas, cuales)
        resumen(f"notando, a {velocidad} mm por segundo", desvio, de_pie, np.maximum(golpe, golpe_al_abrir))''', [
    '''    return nota_ahora < espera - peso / 2'''],
    "`nota_ahora < espera - peso / 2`.",
    "Ninguno se cae, y eso que la mesa está hasta 15 mm más arriba o más abajo de lo que cree. Además se ve lo que contarás en C7.3: cuanto más despacio baja, menos golpe. A 60 mm por segundo da un golpe de unos 9 newtons, contra los casi 40 de antes. Pero mira los milímetros: sigue sin acertar con la marca.",
    titulo="Menos de lo que esperaba"), md('''
**Buen sitio para parar.**
'''), md('''
## 6. Lo que ve la mano

De pie, sin golpe… y a un centímetro de la marca. La mano se ha puesto justo encima, pero el cilindro **no está en el centro de la mano**. Está donde quedó al cerrar, y eso depende de su tamaño.

Su ojo lo está viendo. ¿Cómo aprende a leerlo? De sus errores. Coge un cilindro, le hace una **foto**, lo deja sin corregir, se aparta y mira **cuánto se ha ido** de la marca. Después de unas cuantas veces, sabe qué fotos acaban en qué error.
'''), *turno('''
Cada foto se resume en cuatro números: columna, fila y tamaño de lo azul, y un 1. `vistas` es la tabla de fotos, y `errores`, la de milímetros. La mejor manera de pasar de una a otra: `np.linalg.lstsq(vistas, errores, rcond=None)[0]` (P3.7).
''', '''def aprender_del_error(vistas, errores):
    return ...

prueba = np.array([[1.0, 0.0], [0.0, 1.0]]), np.array([[2.0, 0.0], [0.0, 3.0]])
comprueba(numeros(respuesta_de(aprender_del_error, *prueba) + 0.0) if hecho(aprender_del_error, *prueba) else Ellipsis, [[2.0, 0.0], [0.0, 3.0]])
listo_4 = listo_3 and hecho(aprender_del_error, *prueba)

def resumir_foto(imagen):
    rojo, verde, azul = (imagen[:, :, n].astype(int) for n in range(3))
    filas, columnas = np.nonzero((azul > 90) & (rojo * 2 < azul) & (verde * 2 < azul))
    if len(filas) < 30:
        return np.array([0.0, 0, 0, 1])                      # no lo ve
    return np.array([(columnas.mean() - 240) / 100, (filas.mean() - 180) / 100, np.sqrt(len(filas)) / 100, 1])

if listo_4:
    cuales = np.tile(np.arange(9), 6)
    mesas = traer(cuales, 732)
    vistas = np.array([resumir_foto(mesas.mirar(n, "ojo")) for n in range(54)])
    mediapy.show_images({f"{CILINDROS[n]} mm, en la mano": mesas.mirar(n, "ojo") for n in [0, 4, 8]}, width=300)
    bajar_hasta_notar(mesas)
    errores, _, _ = soltar_y_mirar(mesas, cuales)
    lo_que_sabe = aprender_del_error(vistas, errores)
    print(f"Sin corregir se ha ido {con_coma(np.linalg.norm(errores, axis=1).mean())} mm, de media")
    print(f"Mirando las fotos, habría sabido ese error con {con_coma(np.linalg.norm(vistas @ lo_que_sabe - errores, axis=1).mean())} mm de fallo")''', [
    '''    return np.linalg.lstsq(vistas, errores, rcond=None)[0]'''],
    "`np.linalg.lstsq(vistas, errores, rcond=None)[0]`.",
    "Con 54 cilindros mal puestos ya sabe, solo con mirar lo que lleva en la mano, hacia dónde se va a ir. Le falla en milímetro y medio, cuando el error era de once. Nadie le ha dicho dónde está su ojo, ni cuánto mide un píxel.",
    titulo="Aprender de los que dejó mal"), *turno('''
Si sabe que se va a ir 8 mm a la derecha, que se ponga 8 mm a la izquierda. La mano va a la marca **menos** el error que espera: `marca - error_que_espera`.
''', '''def donde_poner_la_mano(marca, error_que_espera):
    return ...

prueba = np.array([0.0, 180.0]), np.array([8.0, -3.0])
comprueba(numeros(respuesta_de(donde_poner_la_mano, *prueba)) if hecho(donde_poner_la_mano, *prueba) else Ellipsis, [-8.0, 183.0])
listo = listo_4 and hecho(donde_poner_la_mano, *prueba)

def a_su_sitio(foto):
    """Mira el cilindro que lleva en la mano y decide dónde ponerse."""
    return donde_poner_la_mano(MARCA, resumir_foto(foto) @ lo_que_sabe)

def dejar(cuales, semilla, error_mesa):
    """Todo seguido: coge, mira, corrige, baja hasta notar la mesa, abre y se aparta."""
    mesas = traer(cuales, semilla, a_su_sitio)
    golpe = bajar_hasta_notar(mesas, error_mesa)
    desvio, de_pie, golpe_al_abrir = soltar_y_mirar(mesas, cuales)
    return mesas, desvio, de_pie, np.maximum(golpe, golpe_al_abrir)

if listo:
    mesas, desvio, de_pie, golpe = dejar(cuales, 733, 0.0)
    resumen("mirando y notando", desvio, de_pie, golpe)
    plt.figure(figsize=(4.5, 4.5))
    plt.plot(*errores.T, "o", color=ROJO, markersize=4, label="antes")
    plt.plot(*desvio.T, "o", color=VERDE, markersize=4, label="corrigiendo")
    plt.gca().add_patch(plt.Circle((0, 0), 10, fill=False, color=GRIS, linestyle="--"))
    plt.plot(0, 0, "+", color="black", markersize=14)
    plt.xlim(-22, 22)
    plt.ylim(-22, 22)
    plt.title("dónde quedan, en mm desde la marca", fontsize=10)
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return marca - error_que_espera'''],
    "`marca - error_que_espera`.",
    "De 11 milímetros a **uno**. Los puntos rojos van en fila, y no es casualidad: los de un extremo son los finos, y los del otro, los gordos. Cada tamaño se queda en un sitio distinto de la mano. El ojo lo ve, y la mano se pone al otro lado. Si alguno se escapa del círculo, es de los que se movieron al soltarlos: eso no se podía saber antes.",
    titulo="Ponerse al otro lado"), md('''
## 7. La mente del robot

Vamos a mirar por dentro una sola bajada: lo que la muñeca **nota** y lo que **espera**, cada dos centésimas de segundo.
'''), code('''if listo:
    apuntes = []
    mesas = traer(np.array([4]), 734, a_su_sitio)
    bajar_hasta_notar(mesas, 0.0, 60.0, apuntes)
    t, notado, esperado = np.array(apuntes).T
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 3))
    cuadros[0].plot(t, notado, "o-", color=AZUL, markersize=3, label="nota")
    cuadros[0].plot(t, esperado, color=ROJO, label="espera")
    cuadros[0].set_title("fuerza en la muñeca (N)", fontsize=10)
    cuadros[0].legend()
    cuadros[1].plot(t, esperado - notado, "o-", color=VERDE, markersize=3)
    cuadros[1].set_title("sorpresa (N)", fontsize=10)
    for cuadro in cuadros:
        cuadro.set_xlabel("segundos")
    plt.show()
    print(f"Hasta que toca, la sorpresa no pasa de {con_coma(np.abs(esperado - notado)[10:-2].max(), 2)} N. En el último trozo salta a {con_coma((esperado - notado)[-1])}")'''), md('''
A la izquierda, la línea azul se mueve al arrancar, y luego va pegada a la roja: nota **exactamente** lo que esperaba. A la derecha se ve lo que queda al restar. Un poco de sorpresa al principio, porque la recta que aprendió vale para cuando ya va a velocidad fija, y no para el arranque. Después, cero. Y de pronto, la mesa.

Por eso el programa no hace caso de los ocho primeros trozos. Si la mano hubiera aprendido también a esperar el arranque, no haría falta. En 8.4 lo aprenderá.
'''), md('''
## 8. Dónde está el aprendizaje

En dos sitios muy pequeños. En la muñeca, **dos** números: una recta que dice qué va a notar al moverse. En el ojo, **ocho**: cómo pasar de una foto a un error. Ninguno lo hemos escrito nosotros. Los primeros salen de bajar en el aire, y los segundos, de 54 cilindros mal puestos.

**Con una persona.** Hazte cosquillas. No funciona. Tu cerebro sabe lo que vas a notar, porque el dedo es tuyo, y lo **resta**. Lo mismo hace la muñeca: resta lo que provoca ella misma, y así lo único que queda es la mesa. Un niño de un año suelta las cosas a dos dedos de la mesa. Todavía no sabe qué esperar.

**Dónde falla la comparación.** Tú también lo notas en las yemas, que resbalan una pizca cuando el vaso toca. Nuestra mano todavía no lo usa.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| La sorpresa: notar menos esperar | En 7.4, con agua moviéndose, y en 8.4 |
| Aprender del error que ves después | En 7.5, para calibrar el ojo |
| Bajar hasta notar | En 12.1, para encajar piezas |
'''), md('''
## 9. Hito 7.3

**De pie, a menos de 1 cm de la marca y sin golpe, 9 de cada 10 veces.** Cien cilindros de cualquier tamaño, y una mesa que no está donde ella cree: falla hasta 15 mm. Sin golpe quiere decir menos de 20 N, la mitad de lo que apretaba a ciegas.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 6")
    fallos = 1
else:
    azar = np.random.default_rng(7300)
    cuales = azar.integers(0, 9, 100)
    _, desvio, de_pie, golpe = dejar(cuales, 7300, azar.uniform(-15, 15, 100))
    cerca, suave_h = np.linalg.norm(desvio, axis=1) < 10, golpe < 20
    print(f"De pie, {de_pie.sum()} de 100. A menos de 1 cm, {cerca.sum()}. Sin golpe, {suave_h.sum()}")
    bien = int((de_pie & cerca & suave_h).sum())
    print(f"Las tres cosas a la vez: {bien} (hacen falta 90)", "" if bien >= 90 else "  ← mal")
    fallos = fallos + (bien < 90)

if fallos == 0:
    print("HITO 7.3 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.outer(~parada * velocidad * TROZO, [0, 0, 1, 0, 0, 0])` | Cuánto baja cada mano en este trozo: solo la altura, y solo las que no han parado (`~` es «no») |
| `parada \\| ha_tocado(...)` | La que ya había parado **o** la que acaba de tocar |
| `resumir_foto(foto) @ lo_que_sabe` | De cuatro números de la foto a dos milímetros: el error que espera |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `traer(cuales, semilla, sitio_mano)` | Coge un cilindro por mesa y lo pone encima de la marca |
| `ir(mesas, sitios, alto, segundos)` | Lleva las manos a esos sitios y a esa altura |
| `soltar_y_mirar(mesas, cuales)` | Abre, se aparta, y dice cómo ha quedado y el mayor golpe que ha notado la mesa |
| `mesas.golpe` | Lo que nota la mesa en cada paso. Solo sirve para medir: la mano no lo sabe |

Una trampa pequeña que hacemos: el sitio donde ha quedado el cilindro, después de apartarse, se lo pedimos al simulador. En 7.6 lo sacará ella de la foto.

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Para en cuanto empieza a bajar | En `ha_tocado`, compara con `espera`, no con `peso` |
| Aplasta el cilindro contra la mesa | Mira el signo de `fuerza_muneca`: es la orden **menos** el sitio |
| Al corregir se va el doble | En `donde_poner_la_mano` va un menos |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Copia de la orden (copia eferente) | Lo que el cerebro usa para saber qué va a notar por moverse él mismo |
| Retraso de seguimiento | Lo que va por detrás un motor de lo que le ordenas |

**Sigue en C7.3**, el cuaderno de ciencia: qué es un golpe, y por qué lo blando golpea menos.
''')]
