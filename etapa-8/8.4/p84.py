"""El cuaderno P8.4: el brazo se cae por su peso, averigua cuánto pesa, empuja lo justo, se adelanta y pesa lo que lleva. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun8 import BRAZO, HONDO, LLEGAR, PESO, VIAJAR
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
montar_brazo(con_pesa)
print("Taller listo.")
'''

P = [md(r'''
# P8.4 · Cuánto peso

**Etapa 8, tiene brazo. Cuaderno de práctica.** Va después de C8.3.

## Qué vas a hacer hoy

Hasta hoy el brazo ha hecho trampa. En el taller había una línea que decía «este brazo no pesa». La hemos quitado, y ahora pasa lo que tiene que pasar: **se cae**. No mucho, un par de centímetros. Pero con un par de centímetros no se mete nada en ningún sitio.

1. Verás cuánto se cae, y si su ojo se da cuenta.
2. Averiguará **cuánto pesa su propio cuerpo**. Nadie se lo va a decir: lo notará en los motores.
3. Con eso, empujará lo justo, antes de caerse.
4. En marcha, además, tendrá que **adelantarse**.
5. Y con una pesa de tres kilos en la mano, lo mismo: primero la pesa, y luego la lleva.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es la tabla de cambios?", "Cuánto se mueve la mano si cada motor gira un poquito (C8.1)."),
    ("Un motor hace fuerza según lo que le falta para llegar. ¿Y si no le falta nada?", "No hace ninguna (C1.5)."),
    ("Tienes muchas medidas y pocas incógnitas. ¿Qué haces?", "Mínimos cuadrados: los números que menos fallan en total (C3.2)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + PESO + EXTRA + HONDO, True), md('''
## 2. Lo que ve la mano: se cae

Le pedimos seis posturas, y esperamos a que se pare. ¿Está donde se le ha pedido?

¿Y ella se entera? Mira la mesa con su ojo de profundidad. Sabe cómo **debería** estar colocada, así que sabe a qué altura tendría que tener el ojo. Si la mesa sale más cerca, es que está más abajo.
'''), code('''def altura_del_ojo(imagen, postura):
    """A qué altura está el ojo, en milímetros, según lo que ve. Cree que el brazo está en esa postura, y busca la mesa."""
    colocar(postura)
    espero = hondura()
    gira = datos.cam_xmat[OJO_ID].reshape(3, 3)
    baja = -(RAYOS @ gira.T)[:, :, 2]                        # cuánto baja cada rayo por cada milímetro de fondo
    mesa = (np.abs(espero * baja - 1000 * datos.cam_xpos[OJO_ID, 2]) < 2) & (espero < 1500)
    return np.median((imagen * baja)[mesa]), 1000 * datos.cam_xpos[OJO_ID, 2]

azar = np.random.default_rng(0)
print("   la mano, a       se cae de verdad     según su ojo")
for x, y, alto in [(350, 0, 250), (500, 200, 250), (650, -200, 300), (800, 0, 300), (300, 600, 250), (900, 100, 300)]:
    postura = posturas_para([x, y, alto, np.degrees(np.arctan2(y, x))])[0]
    colocar(postura)
    queria = la_mano()[0].copy()
    esta = quieta(postura)
    ve = hondura() + azar.normal(0, 1, (90, 120))
    ojo, deberia = altura_del_ojo(ve, postura)
    print(f"{round(np.hypot(x, y)):>6} mm {con_coma(queria[2] - esta[2]):>17} mm {con_coma(deberia - ojo):>14} mm")'''), md('''
Con la mano cerca, casi no se cae. Con el brazo estirado, casi tres centímetros. Y eso que el motor está empujando.

El ojo se da cuenta: cuanto más se cae, más cerca ve la mesa. Pero **exagera**, dice la mitad más de lo que es. ¿Por qué? Porque al caerse el brazo también se **inclina**, y la mano mira un poco más hacia abajo. Ella no lo sabe, y lo achaca todo a que ha bajado.

O sea: el ojo le dice que algo va mal, pero no le dice **qué**. Podría ir corrigiendo a ojo, poquito a poco, como en C7.7. Vamos a hacer algo mejor: que entienda por qué se cae.
'''), md('''
## 3. ¿Cuánto pesa mi cuerpo?

Un motor que tiene que aguantar un peso hace más o menos fuerza según **dónde** esté ese peso. Coge una botella con el brazo estirado, y luego pegada al pecho. La botella es la misma.

Hay una manera de verlo que vale para cualquier brazo y cualquier motor. Pregúntate: si este motor gira un poquito, **¿cuánto sube el peso?** Si sube mucho, cuesta mucho. Si solo se va de lado, no cuesta nada.
'''), *turno('''
Lo que tiene que empujar un motor es `masa * 9.81 * sube`: los kilos, lo que tira la Tierra de cada kilo, y los metros que sube por cada radián.
''', '''def lo_que_cuesta(masa, sube):
    return ...

comprueba([limpio(respuesta_de(lo_que_cuesta, *p), 2) for p in [(2.0, 0.5), (2.0, 0.1), (2.0, 0.0)]] if hecho(lo_que_cuesta, 2.0, 0.5) else Ellipsis, [9.81, 1.96, 0.0])
listo_1 = hecho(lo_que_cuesta, 2.0, 0.5)
if listo_1:
    print("Una pesa de 2 kilos en la mano. Lo que tiene que empujar de más cada motor:")
    print("                      " + "".join(f"{motor:>10}" for motor in MOTORES_BRAZO))
    for nombre, postura in [("recogida", REPOSO), ("a medias", posturas_para([600, 0, 300, 0])[0]), ("estirada", posturas_para([950, 0, 300, 0])[0])]:
        print(f"{nombre:<22}" + "".join(f"{con_coma(lo_que_cuesta(2.0, sube)):>10}" for sube in cuanto_suben(postura)[:, 2]))''', [
    '''    return masa * 9.81 * sube'''],
    "`masa * 9.81 * sube`.",
    """El signo solo dice hacia qué lado empuja el motor; mira el tamaño. La misma pesa le cuesta al hombro el **doble** con el brazo estirado que recogido.

La base no hace nada, y tampoco la segunda muñeca: si giran, la pesa se va de lado, pero ni sube ni baja. Es verdad: abrir una puerta pesada no cuesta más que abrir una ligera por culpa del peso, sino por ponerla en marcha.""",
    titulo="Lo que sube"), md('''
Y ahora, al revés. Los motores **sienten** lo que empujan. Ella sabe cuánto sube cada trozo de su cuerpo, porque se conoce la forma desde P8.1. Solo le falta saber cuánto **pesa** cada trozo.

Vamos a hacer como si todo su peso estuviera en tres sitios: el **codo**, la **muñeca** y la **mano**. Tres números. Que se ponga en 20 posturas cualquiera, y que sienta. Cada postura son seis medidas: 120 medidas para tres incógnitas.
'''), *turno('''
`tabla` tiene lo que costaría cada kilo, y `empujes`, lo que ha sentido. Los pesos que menos fallan en total salen con la orden de C3.2: `np.linalg.lstsq(tabla, empujes, rcond=None)[0]`.
''', '''def averiguar_masas(tabla, empujes):
    return ...

prueba = np.array([[1.0, 0], [0, 2.0], [1.0, 2.0]]), np.array([3.0, 10.0, 13.0])
comprueba(numeros(respuesta_de(averiguar_masas, *prueba)) if hecho(averiguar_masas, *prueba) else Ellipsis, [3.0, 5.0])
listo_2 = listo_1 and hecho(averiguar_masas, *prueba)

def sentir(azar, cuantas):
    """Se pone en esas posturas, lejos de la mesa, y espera a pararse. Devuelve lo que costaría cada kilo en cada punto, y lo que empujan los motores."""
    tablas, empujes = [], []
    while len(tablas) < cuantas:
        posturas = posturas_para(al_azar(azar, 300, 450))
        if posturas:
            quieta(posturas[0])
            empujes.append(lo_que_empuja(azar))
            tablas.append(lo_que_cuesta(1.0, puntos_y_tabla()[1][:, 2, :].T))
    return np.concatenate(tablas), np.concatenate(empujes)

if listo_2:
    poner_pesa(0)
    tabla, empujes = sentir(np.random.default_rng(84), 20)
    print("posturas     codo   muñeca     mano     (kilos)")
    for cuantas in [1, 2, 5, 20]:
        print(f"{cuantas:>8} " + "".join(f"{con_coma(masa, 2):>9}" for masa in averiguar_masas(tabla[:6 * cuantas], empujes[:6 * cuantas])))
    MIS_MASAS = averiguar_masas(tabla, empujes)
    print(f"En total, cree que cuelgan de su hombro {con_coma(MIS_MASAS.sum())} kilos")''', [
    '''    return np.linalg.lstsq(tabla, empujes, rcond=None)[0]'''],
    "`np.linalg.lstsq(tabla, empujes, rcond=None)[0]`.",
    """Con una sola postura ya se acerca, y con 20 los números casi no se mueven. Nadie se lo ha dicho: lo ha sentido.

Ahora, una sorpresa. Si sumas en el plano del brazo todo lo que cuelga del hombro, salen **14 kilos**, y ella dice 9,7. ¿Se ha equivocado? No. El brazo de arriba pesa 8,4 kilos, pero los lleva repartidos, con el centro a medio camino del codo. Un peso a medio camino cuesta la mitad. Así que ella lo apunta como 4,2 kilos puestos en el codo.

No ha averiguado cuánto **pesa**. Ha averiguado cuánto le **cuesta**. Y para moverse, es lo que hace falta.""",
    titulo="Tres pesos"), md('''
## 4. Empujar antes de caerse

El motor es como un muelle: empuja según lo que le **falta** para llegar a su orden. Para aguantar un peso tiene que empujar, así que algo le tiene que faltar. Por eso se queda siempre un poco más abajo.

El remedio parece un truco de tramposo. Si sé que me voy a quedar 2 grados corta, **pido 2 grados de más**.
'''), *turno('''
Lo que hay que pedir de más, en radianes, es `empuje / TIRON`: lo que tiene que empujar, entre lo que empuja por cada radián. En grados, y sumado a la postura: `postura + np.degrees(empuje / TIRON)`.
''', '''def pedir_de_mas(postura, empuje):
    return ...

prueba = np.array([0.0, -90, 90, 0, 0, 0]), np.array([0.0, 2000 * np.radians(2), 2000 * np.radians(1), 0, 0, 0])
comprueba(numeros(respuesta_de(pedir_de_mas, *prueba)) if hecho(pedir_de_mas, *prueba) else Ellipsis, [0.0, -88.0, 91.0, 0.0, 0.0, 0.0])
listo_3 = listo_2 and hecho(pedir_de_mas, *prueba)

def empuje_para(postura, masas):
    """Lo que tiene que empujar cada motor para aguantar esas masas en esa postura."""
    return lo_que_cuesta(1.0, cuanto_suben(postura)) @ masas

if listo_3:
    azar, sin_saber, sabiendo = np.random.default_rng(5), [], []
    while len(sabiendo) < 20:
        posturas = posturas_para(al_azar(azar, 200, 450))
        if posturas:
            postura = posturas[0]
            colocar(postura)
            queria = la_mano()[0].copy()
            sin_saber.append(np.linalg.norm(quieta(postura) - queria))
            sabiendo.append(np.linalg.norm(quieta(postura, pedir_de_mas(postura, empuje_para(postura, MIS_MASAS))) - queria))
    print("En 20 posturas nuevas, la mano se queda a:")
    print(f"   sin saber lo que pesa: {con_coma(np.mean(sin_saber))} mm de media, y {con_coma(max(sin_saber))} en la peor")
    print(f"   sabiéndolo:            {con_coma(np.mean(sabiendo))} mm de media, y {con_coma(max(sabiendo))} en la peor")''', [
    '''    return postura + np.degrees(empuje / TIRON)'''],
    "`postura + np.degrees(empuje / TIRON)`.",
    """De un centímetro largo a una décima de milímetro. En posturas que no ha visto nunca, y sin mirar.

Fíjate en qué ha cambiado: los motores son los mismos y empujan lo mismo. Solo que ahora no esperan a caerse para empujar.""",
    titulo="Pedir de más"), md('''
**Buen sitio para parar.**
'''), md('''
## 5. En marcha, siempre tarde

Quieta ya sabe. ¿Y mientras se mueve? Los motores llevan un freno, para no vibrar (C1.5). Y el freno tira más cuanto más deprisa va. Así que en marcha la mano va siempre **por detrás** de su orden.

¿Cuánto? Que lo descubra: gira solo la base, a cuatro velocidades, y mira cuántos grados va retrasada.
'''), code('''if listo_3:
    velocidades, retrasos = [20, 40, 60, 80], []
    for velocidad in velocidades:
        quieta(REPOSO)
        for paso in range(round(1.0 / modelo.opt.timestep)):
            orden = REPOSO[0] - velocidad * (paso + 1) * modelo.opt.timestep
            datos.ctrl[0] = np.radians(orden)
            mujoco.mj_step(modelo, datos)
        retrasos.append(np.degrees(datos.qpos[0]) - orden)
        print(f"a {velocidad} grados por segundo, va {con_coma(retrasos[-1])} grados por detrás")
    RETRASO = np.polyfit(velocidades, retrasos, 1)[0]
    print(f"Son siempre {con_coma(RETRASO, 2)} segundos de retraso")'''), *turno('''
Si va siempre dos décimas tarde, pídele dónde tiene que estar **dentro de dos décimas**: `camino + retraso * velocidad`.
''', '''def adelantarse(camino, velocidad, retraso):
    return ...

prueba = np.array([10.0, 20.0]), np.array([50.0, -50.0]), 0.2
comprueba(numeros(respuesta_de(adelantarse, *prueba)) if hecho(adelantarse, *prueba) else Ellipsis, [20.0, 10.0])
listo_4 = listo_3 and hecho(adelantarse, *prueba)''', [
    '''    return camino + retraso * velocidad'''],
    "`camino + retraso * velocidad`.",
    "Es lo que haces al lanzarle una pelota a alguien que corre: no apuntas a donde está, sino a donde estará.",
    titulo="Apuntar por delante"), md('''
## 6. Acelerar también pesa

Queda una cosa. Cuando el ascensor arranca hacia arriba, durante un momento **pesas más**. No has engordado: además de aguantarte, el suelo te está acelerando.

A cada kilo de su cuerpo le pasa igual. Quieto, hay que empujarlo hacia arriba con 9,81. Si además acelera, hay que sumarle esa aceleración, vaya hacia donde vaya.
'''), *turno('''
`aceleracion` son tres números: hacia x, hacia y y hacia arriba. Súmale lo que cuesta aguantarlo quieto: `aceleracion + np.array([0, 0, 9.81])`.
''', '''def fuerza_por_kilo(aceleracion):
    return ...

prueba = np.array([1.0, 0.0, 2.0])
comprueba(numeros(respuesta_de(fuerza_por_kilo, prueba)) if hecho(fuerza_por_kilo, prueba) else Ellipsis, [1.0, 0.0, 11.81])
listo = listo_4 and hecho(fuerza_por_kilo, prueba)

def preparar(camino, masas, adelanta=True, acelera=True):
    """Recorre el camino en su cabeza y calcula qué órdenes hay que dar para que la mano pase por ahí de verdad."""
    sitios, tablas = [], []
    for postura in camino:
        colocar(postura)
        sitio, tabla = puntos_y_tabla()
        sitios.append(sitio)
        tablas.append(tabla)
    sitios, aceleraciones = np.array(sitios), np.zeros((len(camino), 3, 3))
    aceleraciones[1:-1] = (sitios[2:] - 2 * sitios[1:-1] + sitios[:-2]) / CADA**2
    fuerzas = fuerza_por_kilo(aceleraciones if acelera else 0 * aceleraciones) * masas[:, None]          # en cada instante, sobre cada punto
    empujes = np.einsum("tpej,tpe->tj", np.array(tablas), fuerzas)                                       # y lo que le toca a cada motor
    ordenes = pedir_de_mas(camino, empujes)
    return adelantarse(ordenes, np.gradient(camino, axis=0) / CADA, RETRASO) if adelanta else ordenes

def un_camino(azar, deprisa=70):
    """Un viaje cualquiera que no choque, a no más de esos grados por segundo."""
    while True:
        salidas, finales = posturas_para(al_azar(azar, 120, 400), SALIDAS[[azar.integers(6)]]), posturas_para(al_azar(azar, 120, 400))
        if salidas and finales:
            final = min([cerca_de(salidas[0], final) for final in finales], key=lambda final: np.abs(final - salidas[0]).max())
            giro = final - salidas[0]
            camino = salidas[0] + partes(max(1.0, 1.9 * np.abs(giro).max() / deprisa))[:, None] * giro
            en_medio = []
            for postura in camino[::2]:
                colocar(postura)
                en_medio.append(choca())
            if not any(en_medio):
                return camino

if listo:
    camino = un_camino(np.random.default_rng(10), 110)
    fig, cuadro = plt.subplots(figsize=(9, 3.8))
    for nombre, ordenes, color in [("no sabe nada", camino, GRIS), ("sabe lo que pesa", preparar(camino, MIS_MASAS, False, False), ROJO),
                                   ("y se adelanta", preparar(camino, MIS_MASAS, True, False), AZUL), ("y cuenta la aceleración", preparar(camino, MIS_MASAS), VERDE)]:
        desvios = seguir(camino, ordenes)
        print(f"{nombre:<26} en marcha se desvía hasta {con_coma(desvios.max()):>6} mm, y acaba a {con_coma(desvios[-1]):>5} mm")
        cuadro.plot(np.arange(len(desvios)) * CADA, np.maximum(desvios, 0.05), color=color, linewidth=2.5, label=nombre)
    cuadro.set_yscale("log")
    cuadro.set_yticks([0.1, 1, 10, 100], ["0,1", "1", "10", "100"])
    cuadro.set_xlabel("segundos")
    cuadro.set_ylabel("se desvía (mm)")
    cuadro.legend(fontsize=8)
    plt.show()''', [
    '''    return aceleracion + np.array([0, 0, 9.81])'''],
    "`aceleracion + np.array([0, 0, 9.81])`.",
    """La gráfica va de diez en diez veces: cada raya es diez veces la de abajo.

- **Sin saber nada**, en marcha va casi **40 centímetros** por detrás, y al llegar se queda a centímetro y medio.
- **Sabiendo lo que pesa**, llega bien, pero por el camino sigue yendo tarde.
- **Adelantándose**, el error cae de golpe a un centímetro.
- **Contando la aceleración**, a 4 milímetros. Es lo que queda por no saber cómo está repartido el peso de verdad.

¿Tanto importa ir tarde, si al final llega? En P8.3, no: los seis motores iban **igual** de tarde, así que la mano pasaba por el mismo camino, solo que después. Y las cajas estaban quietas. Importa cuando cuenta el **cuándo**: coger una pieza de una cinta que se mueve, o cruzarse con otro brazo sin chocar (12.1).""",
    titulo="El ascensor"), md('''
## 7. Y ahora, con peso

Atamos una pesa a la palma. No le decimos cuánto pesa. ¿Cómo lo averigua? **Con lo que sobra**: sabe lo que tendrían que empujar los motores con la mano vacía. Si empujan más, eso de más es la pesa.

Es la misma cuenta que antes, con una sola incógnita. Y sirve la función que has escrito.
'''), code('''def sopesar(azar):
    """Se pone en cuatro posturas y mira lo que empujan de más los motores. Devuelve los kilos que cree que lleva."""
    tabla, empujes = sentir(azar, 4)
    sobra = empujes - tabla @ MIS_MASAS
    return max(0.0, averiguar_masas(tabla[:, 2:], sobra)[0])

if listo:
    azar = np.random.default_rng(12)
    camino = un_camino(np.random.default_rng(10), 110)
    print("lleva      cree que lleva      sin contarla se desvía      contándola")
    for kilos in [0, 0.5, 1, 2, 3]:
        poner_pesa(kilos)
        cree = sopesar(azar)
        sin_contarla = seguir(camino, preparar(camino, MIS_MASAS)).max()
        vistas = [] if kilos == 3 else None
        contandola = seguir(camino, preparar(camino, MIS_MASAS + np.array([0, 0, cree])), vistas).max()
        print(f"{con_coma(kilos):>4} kg {con_coma(cree, 2):>14} kg {con_coma(sin_contarla):>22} mm {con_coma(contandola):>16} mm")
    mediapy.show_video(vistas, fps=12, width=420)'''), md('''
La pesa con un error de unas centésimas, sin báscula: con su propio cuerpo. Y una vez que lo sabe, le da igual llevar tres kilos que ninguno.

Eso sí: sin contarla, con 3 kilos se desvía varias veces más. No basta con conocerse una vez. Hay que darse cuenta de que **has cogido algo**.
'''), md('''
## 8. La mente del robot

¿Qué pasa si se **equivoca** de peso? Vamos a engañarla. Le quitamos la pesa, y le decimos que lleva 3 kilos. Luego al revés.
'''), code('''if listo:
    postura = posturas_para([700, 0, 250, 0])[0]
    colocar(postura)
    queria = la_mano()[0].copy()
    fotos = []
    for nombre, lleva, cree in [("lleva 3, y lo sabe", 3, 3), ("no lleva nada, y cree que lleva 3", 0, 3), ("lleva 3, y cree que no lleva nada", 3, 0)]:
        poner_pesa(lleva)
        esta = quieta(postura, pedir_de_mas(postura, empuje_para(postura, MIS_MASAS + np.array([0, 0, cree]))))
        fotos.append(foto())
        print(f"{nombre:<36} la mano acaba {con_coma(abs(esta[2] - queria[2]))} mm {'por encima' if esta[2] > queria[2] else 'por debajo'} de donde quería")
    poner_pesa(0)'''), md('''
Seguro que te ha pasado. Coges un cartón de leche que crees lleno, y está **vacío**: el brazo se te va para arriba. No ha fallado el brazo. Ha fallado lo que tu cabeza daba por hecho.

A ella le pasa lo mismo, y al milímetro: lo que sube cuando se equivoca hacia un lado es lo que baja cuando se equivoca hacia el otro.

Lo bonito es que ese error **dice algo**. Si la mano se va para arriba, es que no llevaba lo que creía. Un robot que se fija en sus sorpresas puede saber que se le ha caído la pieza sin mirarla. Lo usaremos en 8.5.
'''), md('''
## 9. Dónde está el aprendizaje

Tres números, los de `MIS_MASAS`, y uno más, `RETRASO`. Los ha sacado ella: poniéndose en posturas, moviéndose, y **sintiendo**. Con esos cuatro números sabe qué órdenes dar en un viaje que no ha hecho nunca, con una carga que no ha llevado nunca.

Lo demás es una ley que le hemos puesto nosotros: lo que cuesta es el peso por lo que sube. En P2.5 aprendió sin leyes, solo con ejemplos, y le hicieron falta cientos. **Una ley buena ahorra mucha experiencia.** Pero solo si es verdad: si el brazo rozara o tuviera cables que tiran, estos cuatro números no bastarían.

**Con una persona.** También lo haces. Antes de levantar los brazos, tus piernas y tu espalda ya se han tensado, unas centésimas antes, para que no te vayas hacia delante. Tu cerebro sabe cuánto pesan tus brazos, y se adelanta.

**Dónde falla la comparación.** A ti te cambia el cuerpo cada año, y sin darte cuenta vuelves a aprender lo que pesa. Ella solo lo aprende cuando se lo pedimos.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Sopesar lo que lleva | En 8.5: ¿he cogido la pieza, o voy de vacío? |
| Lo que sobra es de fuera | En 9.1: si empuja más de lo que debería, algo la está frenando |
| Una ley, y aprender lo que falta | En 8.6 |
'''), md('''
## 10. Hito 8.4

**Con carga y sin ella.** Treinta viajes nuevos. En cada uno lleva 0, 1, 2 o 3 kilos, y no se le dice cuántos. Tiene que sopesar, preparar las órdenes y hacer el viaje sin desviarse **nunca** más de 5 milímetros: ni en marcha, ni al llegar.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 6")
    fallos = 1
else:
    azar, peores = np.random.default_rng(8400), {0: [], 1: [], 2: [], 3: []}
    for viaje in range(30):
        kilos = viaje % 4
        poner_pesa(kilos)
        cree = sopesar(azar)
        camino = un_camino(azar)
        peores[kilos].append(seguir(camino, preparar(camino, MIS_MASAS + np.array([0, 0, cree]))).max())
    for kilos, suyos in peores.items():
        bien = max(suyos) < 5
        fallos = fallos + (not bien)
        print(f"con {kilos} kilos: {len(suyos)} viajes. En el peor momento del peor viaje, a {con_coma(max(suyos))} mm (hace falta menos de 5)", "" if bien else "  ← mal")
    poner_pesa(0)

if fallos == 0:
    print("HITO 8.4 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `tabla[:, 2:]` | Solo la última columna, la de la mano, pero todavía como tabla |
| `np.einsum("tpej,tpe->tj", …)` | Para cada instante `t` y cada motor `j`, suma en los puntos `p` y en las tres direcciones `e` lo que se mueve por la fuerza |
| `(sitios[2:] - 2 * sitios[1:-1] + sitios[:-2]) / CADA**2` | La aceleración: cuánto cambia la velocidad de un instante al siguiente |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `poner_pesa(kilos)` | Cambia lo que pesa la bola roja |
| `quieta(postura, orden)` | Da la orden, espera a que se pare y dice dónde ha acabado la mano |
| `cuanto_suben(postura)` | Cuánto sube cada punto por cada radián de cada motor |
| `lo_que_empuja(azar)` | Lo que siente cada motor |
| `seguir(camino, ordenes)` | Hace el camino, y mide a cuántos milímetros va de donde debería |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Se cae el doble | En `pedir_de_mas`, el signo está al revés |
| Los pesos salen negativos | Con 1 o 2 posturas es normal. Con 20, repasa `lo_que_cuesta` |
| Quieta va bien, pero en marcha no | Repasa `adelantarse`: se suma, no se resta |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Par | Lo que empuja un motor al girar. Se mide en newtons por metro |
| Compensar la gravedad | Empujar de antemano lo justo para no caerse |
| Orden anticipada | Lo que se pide de más porque se sabe lo que va a pasar (*feedforward*) |
| Identificación | Averiguar los números de un cuerpo moviéndolo y midiendo |

**Sigue en C8.4**, el cuaderno de ciencia: por qué un patinador gira más deprisa al cerrar los brazos.
''')]
