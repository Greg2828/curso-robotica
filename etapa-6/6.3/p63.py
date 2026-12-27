"""El cuaderno P6.3: entrenar el agarre con pesos y roces que cambian en cada intento, y con empujones. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun6 import NUBE, PALMA, VARIADAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
PESOS_MAPA, ROCES_MAPA = [30, 60, 120, 240, 400], [0.12, 0.2, 0.3, 0.5, 0.8, 1.2]

def mapa(postura, newtons=0):
    """Una tabla de pesos x roces: de cada 100 manos, a cuántas no se les cae. Con esos empujones."""
    pesos, roces = np.repeat(PESOS_MAPA, 6 * 6), np.tile(np.repeat(ROCES_MAPA, 6), 5)
    return 100 * ensayar(postura, pesos, roces, 77, newtons)[-1].reshape(5, 6, 6).mean(axis=2)

def pintar_mapas(mapas):
    fig, cuadros = plt.subplots(1, len(mapas), figsize=(4.3 * len(mapas), 3.2), squeeze=False)
    for cuadro, (titulo, tabla) in zip(cuadros[0], mapas.items()):
        cuadro.imshow(tabla, cmap="RdYlGn", vmin=0, vmax=100, aspect="auto")
        for fila in range(5):
            for columna in range(6):
                cuadro.text(columna, fila, round(tabla[fila, columna]), ha="center", va="center", fontsize=9)
        cuadro.set_xticks(range(6), [con_coma(roce, 2) for roce in ROCES_MAPA])
        cuadro.set_yticks(range(5), [f"{peso} g" for peso in PESOS_MAPA])
        cuadro.set_xlabel("roce")
        cuadro.set_title(f"{titulo}: {round(tabla.mean())} de 100", fontsize=10)
        cuadro.grid(False)
    plt.tight_layout()
    plt.show()

def boca_abajo(postura):
    """Una mano boca abajo, con su cubo de siempre."""
    mano = Variadas([60], [0.8], 3)
    mano.mover(ABIERTA, 0.12)
    mano.mover(postura, 0.4)
    for grados in range(30, 181, 30):
        mano.mover(postura, 0.1, grados)
    mano.mover(postura, 1, 180)
    return mano

def quien_toca(mano):
    """Qué piezas tocan el cubo, y cuántos newtons suman entre todas."""
    mundo = mano.preparar(180)[0]
    mesa = mujoco.MjData(mundo)
    mujoco.mj_setState(mundo, mesa, mano.fisica[0], FOTO_FIJA)
    mesa.ctrl[:16] = np.radians(mano.ordenes[0])
    mujoco.mj_forward(mundo, mesa)
    cubo, piezas, total = mundo.geom("cubo").id, [], 0
    for n in range(mesa.ncon):
        toque = mesa.contact[n]
        if cubo in (toque.geom1, toque.geom2):
            fuerza = np.zeros(6)
            mujoco.mj_contactForce(mundo, mesa, n, fuerza)
            if fuerza[0] > 0.05:
                otra = toque.geom2 if toque.geom1 == cubo else toque.geom1
                nombre = mundo.body(mundo.geom_bodyid[otra]).name
                pieza = "la palma" if nombre == "palm" else {"if": "el índice", "mf": "el corazón", "rf": "el anular", "th": "el pulgar"}[nombre[:2]]
                hueso = {"_ds": " (punta)", "_md": " (medio)"}.get(nombre[-3:], "" if nombre == "palm" else " (base)")
                piezas.append(pieza + hueso)
                total += fuerza[0]
    return sorted(set(piezas)), total

print("Taller listo.")
'''

P = [md(r'''
# P6.3 · Nunca dos cubos iguales

**Etapa 6, sujeta. Cuaderno de práctica.** Va después de C6.2.

## Qué vas a hacer hoy

La mano de P6.1 sujeta su cubo 100 veces de cada 100. Impresionante. Pero siempre es **el mismo cubo**: 60 gramos, y el mismo plástico. ¿Y si le das uno que pesa el doble? ¿Y si está mojado?

Hoy vas a:

1. Examinar a esa mano con cubos que no conoce. Prepárate.
2. Entrenar a otra que **no ve dos veces el mismo cubo**.
3. Y a otra que, además, recibe **empujones** mientras practica.
4. Averiguar qué hace distinto la que mejor lo hace. No es solo apretar más.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Cómo aprende la nube que se encoge?", "Prueba muchas posturas, se queda con unas pocas y vuelve a probar alrededor (P6.1)."),
    ("¿Cuánto vale un agarre?", "Lo que aguanta en su peor dirección (P6.2)."),
    ("¿Cuándo resbala un dedo?", "Cuando su fuerza se tumba más que el ángulo del roce (C6.2)."),
    ("¿Qué le pasa a quien se aprende los ejemplos de memoria?", "Que falla con los nuevos: sobreajuste (P3.9)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + PALMA + VARIADAS + NUBE + EXTRA, True), md(r'''
## 2. La mano que solo conoce un cubo

`aprender` hace lo de P6.1 de una vez, con un cambio: cada postura se prueba **cuatro veces**, y la nota es la media. Así no gana una por suerte (C5.8).

Solo le falta saber **qué cubos** dar a las manos. Se lo dice una función que devuelve dos listas: los pesos, en gramos, y los roces.

Y le falta otra cosa, para el apartado 4: el empujón. Vamos a hacerlo ya. Un empujón es una flecha. Sorteamos hacia dónde va, y luego le damos el **largo** que queramos: se divide por su largo, y queda de largo 1; se multiplica por los newtons, y listo.
'''), *turno('''
Dos huecos. `np.full(cuantos, 60.0)` es una lista con 60 repetido `cuantos` veces: escribe tú la de los roces, que son todos 0,8. Y en el empujón, `newtons * flechas / largos`.
''', '''def cubos_iguales(azar, cuantos):
    pesos = np.full(cuantos, 60.0)
    roces = ...
    return pesos, roces

def un_empujon(flechas, newtons):
    """Cada fila es una flecha. Devuelve otra que apunta igual, y que mide esos newtons."""
    largos = np.linalg.norm(flechas, axis=1, keepdims=True)
    return ...

prueba = np.array([[3.0, 0.0, 4.0]])
listo_1 = cubos_iguales(None, 3)[1] is not ... and hecho(un_empujon, prueba, 10)
comprueba([numeros(cubos_iguales(None, 3)[1]), numeros(un_empujon(prueba, 10)[0])] if listo_1 else Ellipsis, [[0.8, 0.8, 0.8], [6.0, 0.0, 8.0]])
if listo_1:
    empieza = time.time()
    especialista, llegan_1 = aprender(cubos_iguales, 2)
    print(f"Ha tardado {round(time.time() - empieza)} segundos. En la última vuelta aguantaban {round(100 * llegan_1[-1])} de cada 100")
    mapa_1 = mapa(especialista)
    pintar_mapas({"solo conoce el de 60 g y 0,8": mapa_1})''', [
    '''    roces = np.full(cuantos, 0.8)''', '''    return newtons * flechas / largos'''],
    "`np.full(cuantos, 0.8)` y `newtons * flechas / largos`.",
    "Con su cubo, 100 de cada 100. Y con muchos otros, también: el agarre es bueno. Pero mira el rincón de abajo a la izquierda, el de los **pesados y resbaladizos**. Rojo. ¿Por qué? Porque nadie se lo ha preguntado nunca. A mitad del entrenamiento ya sacaba un 100, y desde ahí todas las posturas le parecían igual de buenas.",
    titulo="Siempre el mismo cubo"), md('''
## 3. Nunca dos cubos iguales

Ahora, cada mano recibe un cubo sorteado: de 30 a 400 gramos, con roces de 0,12 (jabón mojado) a 1,2 (goma).

Con el peso hay un detalle. De 30 a 60 gramos hay el doble; de 330 a 360, casi nada. Si sorteas «por igual», salen casi todos pesados. Hay que sortear **por multiplicaciones**, y eso se hace sorteando el exponente: `np.exp(azar.uniform(np.log(30), np.log(400), cuantos))`. Con el roce pasa lo mismo: de 0,12 a 0,24 cambia todo, y de 1,08 a 1,2, casi nada. En C6.3 lo verás despacio.
'''), *turno('''
Los pesos ya están. Escribe los roces igual, de 0,12 a 1,2: `np.exp(azar.uniform(np.log(0.12), np.log(1.2), cuantos))`.
''', '''def cubos_variados(azar, cuantos):
    pesos = np.exp(azar.uniform(np.log(30), np.log(400), cuantos))
    roces = ...
    return pesos, roces

sorteados = cubos_variados(np.random.default_rng(0), 1000)
listo_2 = listo_1 and sorteados[1] is not ...
comprueba([limpio(np.min(sorteados[1]), 1), limpio(np.max(sorteados[1]), 1), len(sorteados[1])] if sorteados[1] is not ... else Ellipsis, [0.1, 1.2, 1000])
if listo_2:
    variada, llegan_2 = aprender(cubos_variados, 2)
    plt.figure(figsize=(7, 2.8))
    plt.plot(range(1, 11), 100 * np.array(llegan_1), "o-", color=ROJO, label="siempre el mismo cubo")
    plt.plot(range(1, 11), 100 * np.array(llegan_2), "o-", color=VERDE, label="nunca dos iguales")
    plt.xlabel("vuelta de entrenamiento")
    plt.ylabel("de cada 100, aguantan")
    plt.legend()
    plt.show()
    mapa_2 = mapa(variada)
    pintar_mapas({"siempre el mismo": mapa_1, "nunca dos iguales": mapa_2})''', [
    '''    roces = np.exp(azar.uniform(np.log(0.12), np.log(1.2), cuantos))'''],
    "`np.exp(azar.uniform(np.log(0.12), np.log(1.2), cuantos))`.",
    "Primero, la gráfica: la verde va **por debajo** todo el entrenamiento. Practicar con variedad es más difícil, y saca peores notas. Ahora, los mapas: la verde no tiene rincón rojo. Es el mismo método, los mismos intentos y el mismo punto de partida.",
    titulo="Un sorteo de cubos"), md('''
> **Para recordar:** quien practica con variedad saca **peores** notas mientras practica, y mejores en el examen.

**Buen sitio para parar.**
'''), md('''
## 4. Empujones

Que no se caiga solo está bien. Pero el mundo empuja: choca, tira, lo rozan. Vamos a examinar a las dos con empujones de 4 newtons, hacia cualquier lado. Cinco seguidos.

Y vamos a entrenar a una tercera, que **además** de cubos variados recibe esos empujones mientras aprende.
'''), code('''if listo_2:
    empujada, llegan_3 = aprender(cubos_variados, 2, newtons=4)
    mapas = {nombre: mapa(postura, newtons=4) for nombre, postura in [("siempre el mismo", especialista), ("nunca dos iguales", variada), ("y con empujones", empujada)]}
    pintar_mapas(mapas)'''), md('''
La primera se viene abajo con todo lo que resbala. Las otras dos casi no lo notan. ¿Y sirvió de algo practicar con empujones? En estos mapas no se ve: la variedad sola ya bastaba.

Pero una mano sola no demuestra nada (C5.8). Así que hemos repetido los tres entrenamientos con **cuatro semillas**, y este mismo examen, a 4 newtons. De cada 100 cubos, aguantan:

| Practica con… | Cubos de todo tipo | Solo los resbaladizos |
|---|---|---|
| siempre el mismo cubo | 78 (de 60 a 96) | 47 (de 11 a 92) |
| nunca dos iguales | 94 (de 79 a 100) | 81 (de 41 a 99) |
| variados y con empujones | 97 (de 94 a 99) | 91 (de 79 a 99) |

Fíjate en los paréntesis. La que practica siempre con el mismo cubo es una **lotería**: con una de las cuatro semillas salió tan buena como las otras, de pura casualidad. Con variedad y empujones, la peor de las cuatro sigue siendo buena.

> **Para recordar:** lo que no se pide en el entrenamiento puede salir bien. Pero solo por suerte.
'''), md('''
## 5. Qué hace distinto

¿Cuál es el secreto? Lo primero que se le ocurre a cualquiera: aprieta más. Vamos a mirar. ¿Qué piezas de la mano tocan el cubo, con cuánta fuerza, y qué ve su ojo?
'''), code('''if listo_2:
    fotos = {}
    for nombre, postura in [("siempre el mismo", especialista), ("nunca dos iguales", variada), ("y con empujones", empujada)]:
        mano = boca_abajo(postura)
        piezas, total = quien_toca(mano)
        fotos[nombre] = mano.mirar(0)
        print(f"{nombre:<18} {round(total):>3} newtons. Lo tocan: {', '.join(piezas)}")
    mediapy.show_images(fotos, width=300)'''), md('''
Sí, aprietan más: 39, 46 y 56 newtons. Pero fíjate en **quién** toca. La que practicó siempre con el mismo cubo lo aplasta contra la palma con **una sola pieza**, el dedo corazón. Le bastaba, porque su cubo no resbala. Las otras dos lo tocan por cinco sitios además de la palma, y con el pulgar por el otro lado.

Vamos a ver cuánto importa eso.
'''), *turno('''
Midamos cuánto roce **necesita** cada agarre. `porcentajes` dice, para cada uno de los `roces`, de cada 100 manos cuántas aguantan. Queremos el roce más pequeño con el que aguantan por lo menos 90: `roces[porcentajes >= 90].min()`.
''', '''def el_roce_que_necesita(roces, porcentajes):
    return ...

prueba = np.array([0.1, 0.2, 0.3, 0.4]), np.array([0, 50, 95, 100])
comprueba(limpio(respuesta_de(el_roce_que_necesita, *prueba)) if hecho(el_roce_que_necesita, *prueba) else Ellipsis, 0.3)
listo = listo_2 and hecho(el_roce_que_necesita, *prueba)
if listo:
    roces = np.array([0.06, 0.09, 0.12, 0.15, 0.2, 0.3, 0.4, 0.5, 0.7, 1.0])
    plt.figure(figsize=(7, 3))
    for nombre, postura, color in [("siempre el mismo", especialista, ROJO), ("nunca dos iguales", variada, VERDE), ("y con empujones", empujada, AZUL)]:
        porcentajes = 100 * ensayar(postura, np.full(160, 60.0), np.repeat(roces, 16), 11)[-1].reshape(10, 16).mean(axis=1)
        plt.plot(roces, porcentajes, "o-", color=color, label=nombre)
        necesita = el_roce_que_necesita(roces, porcentajes)
        print(f"{nombre:<18} necesita un roce de {con_coma(necesita, 2)}, que son {con_coma(np.degrees(np.arctan(necesita)), 0)} grados")
    plt.xlabel("roce del cubo")
    plt.ylabel("de cada 100, aguantan")
    plt.legend()
    plt.show()''', [
    '''    return roces[porcentajes >= 90].min()'''],
    "`roces[porcentajes >= 90].min()`.",
    "La tercera aguanta con un roce de 0,06. Eso es hielo mojado: el cono de C6.2 es casi una raya, y a base de apretar no se sujeta nada. Entonces, ¿quién sujeta el cubo? **La forma.** Los dedos lo rodean, y no le queda hueco por donde salir. Es la diferencia entre pellizcar una canica y encerrarla en el puño. Se llama **cierre de forma**, y nadie se lo ha enseñado: lo ha encontrado ella, porque con cubos de jabón no había otra manera.",
    titulo="Cuánto roce le hace falta"), md('''
## 6. Lo que ve la mano

Dos cubos iguales por fuera, uno de 30 gramos y otro de 400. ¿Los distingue su **ojo**? ¿Y su **piel**? Sujetamos 60 cubos de pesos sorteados, y miramos dos cosas al darle la vuelta a la mano: cuántos píxeles se mueve el azul, y cuántos newtons cambian en las yemas.
'''), code('''if listo:
    azar = np.random.default_rng(6)
    pesos = np.exp(azar.uniform(np.log(30), np.log(400), 60))
    manos, mesa = Variadas(pesos, np.full(60, 0.8), 6), copias[0]
    def sentir(grados):
        """Dónde ve el azul cada mano, y los newtons de sus cuatro yemas."""
        azules, yemas = [], []
        for cual, mundo in enumerate(manos.preparar(grados)):
            mujoco.mj_setState(mundo, mesa, manos.fisica[cual], FOTO_FIJA)
            mesa.ctrl[:16] = np.radians(manos.ordenes[cual])
            mujoco.mj_forward(mundo, mesa)
            yemas.append([mesa.sensor("tacto_" + dedo).data[0] for dedo in DEDOS])
            azules.append(ver_cubo(manos.mirar(cual)))
        return np.array(azules), np.array(yemas)
    manos.mover(ABIERTA, 0.12)
    manos.mover(empujada, 0.8)
    foto_antes, piel_antes = sentir(0)
    for grados in range(30, 181, 30):
        manos.mover(empujada, 0.1, grados)
    manos.mover(empujada, 0.5, 180)
    foto_despues, piel_despues = sentir(180)
    pixeles, cambio = np.linalg.norm(foto_despues - foto_antes, axis=1), (piel_despues - piel_antes).sum(axis=1)
    fig, cuadros = plt.subplots(1, 2, figsize=(10, 3))
    cuadros[0].plot(pesos, pixeles, "o", color=AZUL)
    cuadros[0].set_ylabel("píxeles que se mueve")
    cuadros[1].plot(pesos, cambio, "o", color=ROJO)
    cuadros[1].set_ylabel("newtons que cambian en las yemas")
    for cuadro in cuadros:
        cuadro.set_xlabel("peso (gramos)")
    plt.tight_layout()
    plt.show()
    print("Correlación con el peso:   el ojo", con_coma(np.corrcoef(pesos, pixeles)[0, 1], 2), "  la piel", con_coma(np.corrcoef(pesos, cambio)[0, 1], 2))'''), md('''
Casi nada. Con la piel no hay cuesta ninguna. Con el ojo sale una correlación de 0,26: tan floja que, viendo un punto, no sabrías decir si ese cubo pesa 50 o 350 gramos. Con la mano quieta y bien cerrada, ni el ojo ni la piel distinguen un cubo de 30 gramos de uno de 400. La piel nota lo que **aprieta** la mano, que es muchísimo más que lo que pesa el cubo. Por eso esta mano aprieta lo mismo siempre: no tiene manera de saber que con el ligero le sobra casi todo.

¿Y tú, cómo sabes si un cartón de leche está lleno? Lo mueves. Es el cuaderno siguiente.
'''), md('''
## 7. La mente del robot

¿En qué dedo está lo que ha aprendido? Hay una manera de saberlo: **trasplantar**. Cogemos la postura de la que practicó siempre con el mismo cubo, y le cambiamos un solo dedo por el de la que practicó con todo. Y las examinamos con cubos que resbalan, y a empujones.
'''), code('''if listo:
    azar = np.random.default_rng(63)
    resbaladizos = np.full(160, 60.0), 0.1 * 2 ** azar.random(160)                # roces de 0,1 a 0,2
    aguanta = lambda postura: round(100 * ensayar(postura, *resbaladizos, 63, 4)[-1].mean())
    print(f"Con cubos que resbalan, de cada 100 aguantan: siempre el mismo, {aguanta(especialista)}; con todo, {aguanta(empujada)}")
    print("                     la del mismo cubo,      la de todo,")
    print("                     con este dedo nuevo     con este dedo viejo")
    for n, nombre in enumerate(["el índice", "el corazón", "el anular", "el pulgar"]):
        motores, con_uno, sin_uno = slice(4 * n, 4 * n + 4), especialista.copy(), empujada.copy()
        con_uno[motores], sin_uno[motores] = empujada[motores], especialista[motores]
        print(f"   {nombre:<12} {aguanta(con_uno):>16} {aguanta(sin_uno):>23}")'''), md('''
Mira la primera columna de números. Con el anular nuevo, o con el pulgar nuevo, la mano vieja pasa de 14 a casi 40. Algo es, pero **ningún dedo** le trae los 88. Y con el corazón nuevo va peor que antes: es un dedo que cuenta con unos compañeros que aquí no están.

La segunda columna dice lo mismo al revés. Quitarle el anular la deja en 42. Pero cambiarle el pulgar no le hace nada, y eso que en la otra parecía de los que más ayudaban.

Lo que ha aprendido no está en un dedo: está en **cómo se reparten** el cubo entre todos. En 6.8 volverás a esto, con una red.
'''), md('''
## 8. Dónde está el aprendizaje

La postura son 16 números en los tres casos. El método es el mismo, y los intentos, también: 1280. Lo único que ha cambiado es **con qué ha practicado**.

**Con una persona.** Un niño que aprende a coger con cubos de madera, tazas, pan y barro coge después cualquier cosa. En los estudios de aprendizaje se ha visto muchas veces: practicar mezclado da peores resultados ese día, y mejores a la semana siguiente.

**Dónde falla la comparación.** El niño nota que esto pesa y aprieta más. Nuestra mano hace **exactamente lo mismo** con todos los cubos. No se adapta: ha encontrado algo que vale para todos. Que se adapte es lo siguiente, en 6.4.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Sortear el mundo en cada intento | En todas las etapas que quedan |
| Empujones en el entrenamiento | En 6.6 y en 13.5 |
| Buscar agarres que necesiten poco roce | En 7.3, al elegir por dónde coger |
'''), md('''
## 9. Hito 6.3

**Aguanta empujones con pesos y roces que no ha visto.** Dos exámenes, cada uno con 200 cubos nuevos y cinco empujones de 3 newtons. Tiene que aguantar **90 de cada 100** en los dos. En el segundo la mano empieza a aprender desde cero, con tus funciones y otro azar. Antes se mira que tu sorteo saque de verdad cubos distintos.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2, 3 y 5")
    fallos = 1
else:
    pesos_p, roces_p = cubos_variados(np.random.default_rng(63), 3000)
    medio = np.median(roces_p)
    print(f"Tu sorteo: roces de {con_coma(np.min(roces_p), 2)} a {con_coma(np.max(roces_p), 2)}, y la mitad son menores que {con_coma(medio, 2)}", "" if 0.33 < medio < 0.43 else "  ← mal")
    fallos = fallos + (not 0.33 < medio < 0.43)
    def examen(postura, semilla):
        """200 cubos nuevos. El examinador tiene su propio sorteo y sus propios empujones, para que nadie haga trampas."""
        azar = np.random.default_rng(semilla)
        manos = Variadas(30 * (400 / 30) ** azar.random(200), 0.12 * 10 ** azar.random(200), semilla)
        manos.mover(ABIERTA, 0.12)
        manos.mover(postura, 0.4)
        al_cerrar = manos.cubo.copy()
        for grados in range(30, 181, 30):
            manos.mover(postura, 0.1, grados)
        for vez in range(5):
            hacia = azar.normal(size=(200, 3))
            manos.mover(postura, 0.12, 180, 3 * hacia / np.linalg.norm(hacia, axis=1, keepdims=True))
            manos.mover(postura, 0.05, 180)
        return 100 * np.mean(np.linalg.norm(manos.cubo - al_cerrar, axis=1) < 45)
    print("Aprendiendo otra vez, desde cero…")
    otra, _ = aprender(cubos_variados, 63, newtons=4)
    for nombre, postura, semilla in [("la tuya", empujada, 630), ("la nueva", otra, 631)]:
        aciertos = examen(postura, semilla)
        print(f"{nombre}: {round(aciertos)} de cada 100 (hacen falta 90)", "" if aciertos >= 90 else "  ← mal")
        fallos = fallos + (aciertos < 90)

if fallos == 0:
    print("HITO 6.3 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `aprender(cubos_variados, 2)` | Le pasas una **función** a otra función, sin paréntesis: ya la llamará ella cuando le haga falta |
| `*cubos(azar, 128)` | El asterisco reparte las dos listas en dos huecos |
| `30 * (400 / 30) ** azar.random(200)` | Otra manera de sortear por multiplicaciones: de 30 a 400 |
| `np.average(..., weights=...)` | Una media en la que unos cuentan más que otros: aquí, los que más aprietan |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `Variadas(pesos, roces, semilla)` | Como `Palmas`, pero cada mano vive en su propio mundo, con su cubo |
| `manos.mover(..., empujon=...)` | Una flecha en newtons para cada cubo, todo el rato que dura el movimiento |
| `ensayar(posturas, pesos, roces, semilla, newtons)` | El intento entero: cerrar, dar la vuelta, cinco empujones |
| `aprender(cubos, semilla, newtons)` | La nube de P6.1 |

Un detalle de taller que cuesta caro: si cambias el peso de una pieza de MuJoCo a mano, hay que llamar después a `mj_setConst`. Rehace los números que dependen del peso. Sin esa línea, los cubos salían volando.

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Los mapas salen iguales | ¿Has puesto los roces sorteados en `cubos_variados`? |
| Tarda mucho | Son 1280 intentos por mano, y hoy entrenas cuatro. Un par de minutos |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Aleatorización de dominio | Sortear el mundo en cada intento. *Domain randomization* |
| Robusto | Que sigue funcionando cuando las cosas no son como esperaba |
| Cierre de forma | Cuando los dedos rodean el objeto y no puede salir, aunque no haya roce. *Form closure* |

**Sigue en C6.3**, el cuaderno de ciencia: qué se gana con la variedad, y qué se paga.
''')]
