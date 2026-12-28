"""El cuaderno P9.3: desenroscar una tapa a base de agarres, dejarla, volver a ponerla y apretarla, contando las vueltas con el ojo. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun7 import COGIDAS
from comun8 import BRAZO, LLEGAR, PIEZAS, VIAJAR
from comun9 import CAJON, TARRO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
montar_puesto(con_tarro)
MIRADOR = posturas_para([330, -250, 200, -20])[0]
LIMITE = 50                                                  # newtons
ENCIMA = CERRADA + ALTO_TAPA / 2                             # a qué altura están las pegatinas con el tarro cerrado
EN_ALTO = 175.0                                              # y a qué altura están cuando lleva la tapa en la mano

print("Taller listo.")
'''

P = [md(r'''
# P9.3 · La tapa que no se ve girar

**Etapa 9, usa mecanismos. Cuaderno de práctica.** Va después de C9.2.

## Qué vas a hacer hoy

Abre un tarro de mermelada y fíjate en tu mano. Giras, y a media vuelta la muñeca no da más. Sueltas, vuelves atrás, agarras otra vez y sigues. Y al cerrarlo, lo mismo al revés, hasta que «aprieta».

Hoy la mano aprende a hacer todo eso. Hay dos cosas nuevas:

- **Soltar y volver a agarrar.** Hasta ahora, un gesto se hacía de un tirón.
- **La hélice.** Al girar, la tapa también **sube**. Las dos cosas van atadas.

El camino:

1. El ojo aprende a leer cuánto ha girado la tapa.
2. La mano gira, y descubre que ella y la tapa no siempre giran lo mismo.
3. Quita la tapa, agarre a agarre, y nota cuándo ha salido.
4. La vuelve a poner, y para eso tiene que saber cómo se le ha colocado en la mano.
5. La aprieta, y averigua cuántas vueltas tiene la rosca sin verla por dentro.

Hay seis «✏ Tu turno». Calcula dos horas y media, y hay un buen sitio para parar a la mitad.
'''), recuerda([
    ("¿Qué hace la mano cuando nota fuerza de lado?", "Se aparta un poco: cede (P9.1). Hoy también cederá hacia arriba."),
    ("¿Cómo supo dónde estaba la bisagra, si no se veía?", "Por el camino que la puerta dejaba hacer a la mano (P9.2)."),
    ("Un reloj marca las 11 y pasan 3 horas. ¿Qué cuenta da las 2?", "El resto de dividir entre 12: `(11 + 3) % 12`. Con 360 ya la usaste para comparar giros (P7.6)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + COGIDAS + PIEZAS + CAJON + TARRO + EXTRA, True), md('''
## 2. Lo que ve la mano

Un tarro atornillado a la mesa, con una tapa alta. Una tapa redonda y lisa parece siempre igual, gire lo que gire. Por eso lleva encima **dos pegatinas**, una roja y otra verde, una a cada lado del centro.
'''), code('''azar = np.random.default_rng(93)
tarro = (530, -140, 6.0, 1.25, 0.3)                          # x, y, milímetros que sube por vuelta, vueltas que tiene, y lo dura que va
poner_tarro(tarro)
mano_a(tarro[:2], natural(*tarro[:2]), ALTO_COGER, 60, segundos=1.2)
fotos = [foto("ojo"), foto()]
agarrar_tapa(tarro[:2], natural(*tarro[:2]), ALTO_COGER, azar)
mediapy.show_images([*fotos, foto("ojo"), foto()], titles=["su ojo, antes de coger", "desde fuera", "su ojo, con la tapa cogida", "desde fuera"], width=260)'''), md('''
La mano ve la tapa **desde detrás de la palma**, por encima de sus propios dedos. Con dos puntitos de color le basta para saber dos cosas: dónde está el centro y cuánto está girada.
'''), *turno('''
`roja` y `verde` son dos puntos de la mesa, cada uno con su x y su y. El centro de la tapa está **justo en medio**: súmalos y divide entre 2.
El giro es hacia dónde apunta la flecha que va de la verde a la roja: `np.degrees(np.arctan2(flecha[1], flecha[0]))`, como en P1.4.
''', '''def centro_y_giro(roja, verde):
    flecha = roja - verde
    centro = ...
    giro = ...
    return centro, giro

prueba = np.array([10.0, 20.0]), np.array([10.0, 0.0])
comprueba([numeros(respuesta_de(centro_y_giro, *prueba)[0]), limpio(respuesta_de(centro_y_giro, *prueba)[1])] if hecho(centro_y_giro, *prueba) else Ellipsis, [[10.0, 10.0], 90.0])
listo_1 = hecho(centro_y_giro, *prueba)

def mirar_tapa(alto):
    """El centro y el giro de la tapa, según su ojo. Si le tapan una pegatina, nada."""
    ve = ver_pegatinas(alto)
    return (None, None) if ve is None else centro_y_giro(*ve)

if listo_1:
    print("mira desde     cree que está en     cree que ha girado     de verdad")
    poner_tarro(tarro)
    mano_a(tarro[:2], natural(*tarro[:2]), ALTO_COGER, 60, segundos=1.2)
    for corre in [0, 40, 80]:
        mano_a(tarro[:2], natural(*tarro[:2]) + corre, ALTO_COGER, 60, segundos=0.8)
        ir(segundos=0.2)
        centro, giro = mirar_tapa(ENCIMA)
        print(f"{round(natural(*tarro[:2]) + corre):>6} grados {str(numeros(centro, 0)):>21} {con_coma(giro):>16} grados {con_coma(como_esta_la_tapa()[2]):>12}")''', [
    '''    centro = (roja + verde) / 2''',
    '''    giro = np.degrees(np.arctan2(flecha[1], flecha[0]))'''],
    "`(roja + verde) / 2` y `np.degrees(np.arctan2(flecha[1], flecha[0]))`.",
    """El centro lo acierta al milímetro, y el giro, con tres décimas de grado. Y le da igual desde dónde mire: la tapa no se ha movido, y ella dice que no se ha movido.

¿Por qué dos pegatinas y no una? Con una sabrías hacia dónde ha girado, pero solo si ya sabes dónde está el centro. Con dos salen las dos cosas.""",
    titulo="Dos pegatinas, dos respuestas"), md('''
## 3. Girar, y ver si gira

La mano rodea la tapa, aprieta y da 150 grados de una vez. Más no puede: el brazo no llega. Mientras gira, va **cediendo** hacia arriba, porque la rosca la empuja.

¿Y la tapa? La mano no lo nota: los dedos pueden resbalar. Que lo diga el ojo, mirando antes y después.
'''), *turno('''
Si antes marcaba 350 grados y ahora 10, no ha girado −340: ha girado 20, porque ha pasado por el cero. Es como el reloj. La cuenta es `(despues - antes) % 360`.
''', '''def giro_entre(antes, despues):
    return ...

comprueba([limpio(respuesta_de(giro_entre, *q)) for q in [(10.0, 160.0), (350.0, 10.0)]] if hecho(giro_entre, 10.0, 160.0) else Ellipsis, [150.0, 20.0])
listo_2 = listo_1 and hecho(giro_entre, 10.0, 160.0)
ARCO = (-50, 100)                                            # desde dónde y hasta dónde gira, contado desde lo natural

def un_agarre(sitio, desde, hasta, alto, encima, azar, vistas=None):
    """Mira, agarra, gira, suelta, vuelve atrás por fuera y mira otra vez. Devuelve cuánto ha girado la tapa según el ojo (nada, si no la ve), cuánto ha subido la mano y la fuerza."""
    antes = mirar_tapa(encima)[1]
    cero = agarrar_tapa(sitio, desde, alto, azar, vistas)
    cede, mayor, _ = girar_mano(sitio, desde, hasta, alto, cero, azar, vistas=vistas)
    soltar_tapa(sitio, hasta, alto + cede[2], vistas=vistas)
    rodear(sitio, hasta, desde, alto + cede[2], vistas)
    despues = mirar_tapa(encima + cede[2])[1]
    return (None if antes is None or despues is None else giro_entre(antes, despues)), cede[2], mayor

if listo_2:
    azar = np.random.default_rng(31)
    print("la tapa va       la mano gira     la tapa, según el ojo     la tapa, de verdad     ha subido")
    vistas = []
    for dureza in [0.2, 0.5, 0.8, 1.2]:
        uno = (*tarro[:4], dureza)
        poner_tarro(uno)
        de_frente = natural(*uno[:2])
        mano_a(uno[:2], de_frente, ALTO_COGER, 100, segundos=1.2)
        rodear(uno[:2], de_frente, de_frente + ARCO[0], ALTO_COGER)
        abajo = como_esta_la_tapa()[1][2]
        giro, sube, mayor = un_agarre(uno[:2], de_frente + ARCO[0], de_frente + ARCO[1], ALTO_COGER, ENCIMA, azar, vistas if dureza == 0.2 else None)
        print(f"a {con_coma(dureza)} N·m {ARCO[1] - ARCO[0]:>15} grados {round(giro):>17} grados {round(como_esta_la_tapa()[0]):>15} grados {con_coma(como_esta_la_tapa()[1][2] - abajo):>12} mm")
    mediapy.show_video(vistas, fps=12, width=420)''', [
    '''    return (despues - antes) % 360'''],
    "`(despues - antes) % 360`.",
    """Mira las dos columnas de en medio. El ojo y la verdad van juntos, con un grado de diferencia como mucho. La mano, no:

- La tapa **floja** gira con ella, y hasta se le adelanta un poco.
- La que va **dura**, a 0,8, gira solo 80 de los 150 grados. El resto lo han resbalado los dedos.
- Con la de 1,2 resbala casi todo. Esa tapa, esta mano no la abre.

Y ahora lo importante: la mano ha hecho **exactamente el mismo gesto** las cuatro veces. Si le preguntaras a ella, diría «150» en las cuatro. Lo que de verdad ha pasado solo lo sabe el ojo.

La última columna es la hélice: cuanto más gira la tapa, más sube. En C9.3 verás la cuenta.""",
    titulo="Dar la vuelta al reloj"), md('''
## 4. Soltar y volver a agarrar

Un agarre no basta. Hay que encadenar varios. ¿Y cómo sabe cuándo parar? Haz tú la prueba: das un **tironcito** hacia arriba. Si la tapa sigue enroscada, no se mueve. Si ha salido, se viene contigo.
'''), code('''if listo_2:
    azar = np.random.default_rng(32)
    print("Lo que cuesta, de media, un tirón de 6 milímetros:")
    for vueltas, nombre in [(1.25, "enroscada"), (0.3, "ya ha salido")]:
        costes = []
        for vez in range(4):
            uno = (520 + 10 * vez, -140, 6.0, vueltas, 0.3)
            poner_tarro(uno)
            desde = natural(*uno[:2]) + ARCO[0]
            mano_a(uno[:2], desde, ALTO_COGER, 100, segundos=1.2)
            cero = agarrar_tapa(uno[:2], desde, ALTO_COGER, azar)
            cede, _, _ = girar_mano(uno[:2], desde, desde + 150, ALTO_COGER, cero, azar)
            costes.append(dar_un_tiron(np.array(uno[:2]) + cede[:2], desde + 150, ALTO_COGER + cede[2], azar))
        print(f"{nombre:<14}", "   ".join(f"{con_coma(coste)} N" for coste in costes))'''), *turno('''
Hay mucho hueco entre unas y otras. Pon la raya en 4 newtons: ha salido si `tiron < 4`.
''', '''def ha_salido(tiron):
    return ...

comprueba([bool(respuesta_de(ha_salido, 1.0)), bool(respuesta_de(ha_salido, 15.0))] if respuesta_de(ha_salido, 1.0) is not ... else Ellipsis, [True, False])
listo_3 = listo_2 and respuesta_de(ha_salido, 1.0) is not ...

def quitar_tapa(tarro, azar, arco=150, vistas=None):
    """Abre el tarro, agarre a agarre. Devuelve una libreta con lo que ha pasado. Acaba con la tapa en la mano."""
    sitio, de_frente = np.array(tarro[:2]), natural(*tarro[:2])
    desde, hasta, sube, giros, mayor, empieza = de_frente + ARCO[0], de_frente + ARCO[0] + arco, 0, [], 0, datos.time
    acercarse(sitio, de_frente, ALTO_COGER, vistas)
    rodear(sitio, de_frente, desde, ALTO_COGER, vistas)
    antes = mirar_tapa(ENCIMA)[1]
    for agarre in range(12):
        cero = agarrar_tapa(sitio, desde, ALTO_COGER + sube, azar, vistas)
        cede, fuerza, _ = girar_mano(sitio, desde, hasta, ALTO_COGER + sube, cero, azar, vistas=vistas)
        mayor = max(mayor, fuerza)
        if ha_salido(dar_un_tiron(sitio + cede[:2], hasta, ALTO_COGER + sube + cede[2], azar, vistas)):
            break
        soltar_tapa(sitio, hasta, ALTO_COGER + sube, vistas=vistas)
        rodear(sitio, hasta, desde, ALTO_COGER + sube, vistas)
        sube = min(12, sube + max(0, cede[2]))
        despues = mirar_tapa(ENCIMA + sube)[1]
        giros.append(None if antes is None or despues is None else giro_entre(antes, despues))
        antes = despues
    return {"fuera": como_esta_la_tapa()[0] is None, "hacia": hasta, "alto": ALTO_COGER + sube + cede[2], "agarres": agarre + 1, "giros": giros, "mayor": mayor, "segundos": datos.time - empieza}

if listo_3:
    azar, vistas = np.random.default_rng(33), []
    for vez in range(4):
        uno = un_tarro(azar)
        poner_tarro(uno)
        sale = quitar_tapa(uno, azar, vistas=vistas if vez == 0 else None)
        print(f"tarro {vez + 1}, de {con_coma(uno[3], 2)} vueltas: {'fuera' if sale['fuera'] else 'NO ha salido'} en {sale['agarres']} agarres y {round(sale['segundos'])} segundos. La tapa giró, en cada uno:", *[round(giro) for giro in sale["giros"] if giro is not None])
    mediapy.show_video(vistas, fps=20, width=420)''', [
    '''    return tiron < 4'''],
    "`tiron < 4`.",
    """Fíjate en que el último agarre no tiene número. Al tirar, la tapa se ha venido con la mano, y ya no la suelta para mirarla.

Piensa en lo raro que es este gesto. Para seguir abriendo, la mano tiene que **soltar** lo que estaba haciendo, irse hacia atrás y perder medio camino. Todo lo que había aprendido hasta ahora consistía en no soltar.

¿De dónde sale el 4? De medir más de doscientos tirones. Enroscadas, ninguno bajó de 5 newtons. Sueltas, ninguno pasó de 3 y pico.

Un detalle que nos costó un buen rato: el número es la **media de todo el tirón**. El brazo tiembla al tirar, y la fuerza sube y baja: 15, 6, 24, 14… Al principio leíamos un solo instante. Si caía en un valle, la mano creía que la tapa había salido, y seguía enroscada.""",
    titulo="El tironcito"), md('''
**Buen sitio para parar.**

## 5. Dejarla, y volver a ponerla

Dejarla es fácil: baja despacio hasta que la mesa empuja, y abre. Lo difícil es volver a ponerla. La rosca solo coge si la tapa va **derecha y centrada**: con 4 milímetros de error, ya no entra.

La mano sabe dónde está el tarro. Lo intenta sin más.
'''), code('''def dejar_tapa(tarro, sale, azar, vistas=None):
    """Lleva la tapa a su sitio de la mesa y la deja de pie. Dice si se ha quedado de pie."""
    alto, hacia = sale["alto"] + 50, natural(*SITIO_TAPA)
    mano_a(tarro[:2], sale["hacia"], alto, segundos=0.6, vistas=vistas)
    llevar_tapa(tarro[:2], sale["hacia"], SITIO_TAPA, hacia, alto, vistas)
    alto = ALTO_COGER - 13
    mano_a(SITIO_TAPA, hacia, alto, segundos=0.6, vistas=vistas)
    ir(segundos=0.2)
    antes = lo_que_siente(azar)
    while alto > ALTO_COGER - 40 and (lo_que_siente(azar) - antes)[2] > -6:                                 # baja hasta que la mesa empuja
        alto -= 1
        mano_a(SITIO_TAPA, hacia, alto, vistas=vistas)
    soltar_tapa(SITIO_TAPA, hacia, alto, True, vistas)
    return como_esta_la_tapa()[3] < 5

def llevar_tapa(de, desde, a, hasta, alto, vistas=None):
    """De un sitio a otro, por el aire y girando poco a poco."""
    for parte in np.linspace(0, 1, 8)[1:]:
        mano_a((1 - parte) * np.array(de) + parte * np.array(a), (1 - parte) * desde + parte * hasta, alto, segundos=0.25, vistas=vistas)

def coger_y_acercar(tarro, azar, vistas=None):
    """Coge la tapa de la mesa y la lleva encima del tarro, sin bajarla. Devuelve hacia dónde mira la mano y el cero de la muñeca."""
    abajo, hacia = ALTO_COGER - 27, natural(*tarro[:2]) + ARCO[1]
    acercarse(SITIO_TAPA, natural(*SITIO_TAPA), abajo, vistas)
    cero = agarrar_tapa(SITIO_TAPA, natural(*SITIO_TAPA), abajo, azar, vistas)
    mano_a(SITIO_TAPA, natural(*SITIO_TAPA), abajo + 65, segundos=0.6, vistas=vistas)
    llevar_tapa(SITIO_TAPA, natural(*SITIO_TAPA), tarro[:2], hacia, abajo + 65, vistas)
    ir(segundos=0.3)
    return hacia, cero

def bajar(tarro, hacia, corre, vistas=None):
    """Baja la tapa poco a poco sobre el tarro. Devuelve a qué altura está la mano cuando la rosca la coge. Nada, si no la coge."""
    mano_a(tarro[:2], hacia, ALTO_COGER + 38, corre=corre, segundos=0.4, vistas=vistas)
    for alto in np.arange(ALTO_COGER + 36, ALTO_COGER - 32, -2):
        if mano_a(tarro[:2], hacia, alto, corre=corre, vistas=vistas):
            return alto
    return None

if listo_3:
    entran, azar = 0, np.random.default_rng(5)
    for vez in range(6):
        uno = un_tarro(azar)
        poner_tarro(uno, abierto=True)
        hacia, _ = coger_y_acercar(uno, azar)
        se_va = girar_vector(como_esta_la_tapa()[1][:2] - uno[:2], -hacia)
        entra = bajar(uno, hacia, (0, 0)) is not None
        entran += entra
        print(f"tarro {vez + 1}: la tapa va {con_coma(se_va[0])} mm hacia delante y {con_coma(se_va[1])} hacia un lado. {'Entra' if entra else 'No entra'}")
    print(f"Entran {entran} de 6")'''), md('''
Ni una. Y mira los números: falla **siempre igual**, unos 5 milímetros hacia delante y otros 5 hacia un lado.

Es que al cerrar los dedos, la empujan. Mientras la tapa estaba enroscada no se notaba, porque la sujetaba el tarro. Suelta en la mesa, se coloca donde los dedos quieren. La mano está donde debe estar, pero la tapa, dentro de ella, no. Y la mano no lo nota.

¿Quién lo ve? El ojo. Con las dos pegatinas ya sabe dónde está el centro de la tapa **mientras la lleva cogida**.
'''), *turno('''
Lo que tiene que correrse es lo que va **de donde la ve a donde la quiere**: `quiero - veo`. Es la resta de siempre: lo que quieres menos lo que tienes.
''', '''def cuanto_corregir(quiero, veo):
    return ...

prueba = np.array([500.0, -100.0]), np.array([504.0, -106.0])
comprueba(numeros(respuesta_de(cuanto_corregir, *prueba)) if hecho(cuanto_corregir, *prueba) else Ellipsis, [-4.0, 6.0])
listo_4 = listo_3 and hecho(cuanto_corregir, *prueba)
CORREGIDOS = []                                              # aquí apunta cada corrección que hace, vista desde la mano

def poner_encima(tarro, azar, vistas=None):
    """Coge la tapa, mira cómo se le ha colocado, se corrige y la baja. Devuelve hacia dónde mira, a qué altura, el retoque, el giro que ve y el cero. La altura es nada si no entra."""
    hacia, cero = coger_y_acercar(tarro, azar, vistas)
    centro, giro = mirar_tapa(EN_ALTO)
    if centro is not None:
        corre = girar_vector(cuanto_corregir(np.array(tarro[:2]), centro), -hacia)
        CORREGIDOS.append(corre)
    else:                                                    # no la ve bien: lo de otras veces
        corre = np.mean(CORREGIDOS, axis=0) if CORREGIDOS else np.zeros(2)
    return hacia, bajar(tarro, hacia, corre, vistas), corre, giro, cero

if listo_4:
    entran, azar = 0, np.random.default_rng(5)
    for vez in range(6):
        uno = un_tarro(azar)
        poner_tarro(uno, abierto=True)
        entran += poner_encima(uno, azar)[1] is not None
    print(f"Mirando y corrigiendo, entran {entran} de 6")
    print("Lo que ha corregido cada vez, visto desde la mano:", *[numeros(corre, 1) for corre in CORREGIDOS])''', [
    '''    return quiero - veo'''],
    "`quiero - veo`.",
    """De ninguna a las seis. El gesto es el mismo que antes. Lo único que ha cambiado es que ha mirado cómo llevaba la tapa y se ha corrido unos milímetros.

Fíjate en la última línea, la de las correcciones, porque vuelve en el apartado 7.""",
    titulo="De donde la ve a donde la quiere"), md('''
## 6. Hasta que apriete

Cerrar es abrir al revés: gira hacia el otro lado, suelta, vuelve y agarra otra vez. Solo falta saber cuándo parar. Y ahí el ojo ayuda más que la fuerza: cuando está apretada, la mano gira y **la tapa no**.
'''), *turno('''
Está apretada si en ese agarre la tapa ha girado menos de 20 grados: `giro < 20`.
''', '''def esta_apretada(giro):
    return ...

comprueba([bool(respuesta_de(esta_apretada, 3.0)), bool(respuesta_de(esta_apretada, 140.0))] if respuesta_de(esta_apretada, 3.0) is not ... else Ellipsis, [True, False])
listo_5 = listo_4 and respuesta_de(esta_apretada, 3.0) is not ...

def poner_tapa(tarro, azar, vistas=None):
    """Pone la tapa y la enrosca hasta que aprieta. Devuelve una libreta con lo que ha pasado."""
    empieza, giros, mayor = datos.time, [], 0
    hasta, alto, corre, antes, cero = poner_encima(tarro, azar, vistas)
    if alto is None:
        return {"entra": False, "giros": [], "mayor": 0, "segundos": datos.time - empieza}
    sitio, desde = np.array(tarro[:2]), natural(*tarro[:2]) + ARCO[0]
    for agarre in range(12):
        cede, fuerza, llega = girar_mano(sitio, hasta, desde, alto, cero, azar, corre, tope=27, vistas=vistas)
        mayor, corre = max(mayor, fuerza), (0, 0)
        soltar_tapa(sitio, llega, alto, vistas=vistas)
        alto = max(ALTO_COGER - 1, alto + np.clip(cede[2], -8, 0))
        rodear(sitio, llega, hasta, alto, vistas)
        despues = mirar_tapa(alto + ENCIMA - ALTO_COGER)[1]
        if antes is not None and despues is not None:
            giro = giro_entre(despues, antes)                # al cerrar gira al revés: se cambian de sitio
            giros.append(0 if giro > 300 else giro)          # 359 no es casi una vuelta: es un temblor de un grado hacia atrás
            if esta_apretada(giros[-1]):
                break
        antes = despues
        cero = agarrar_tapa(sitio, hasta, alto, azar, vistas)
    return {"entra": True, "giros": giros, "mayor": mayor, "segundos": datos.time - empieza}

if listo_5:
    azar, vistas = np.random.default_rng(34), []
    uno = un_tarro(azar)
    poner_tarro(uno, abierto=True)
    sale = poner_tapa(uno, azar, vistas)
    print(f"Un tarro de {con_coma(uno[3], 2)} vueltas. La tapa giró, en cada agarre:", *[round(giro) for giro in sale["giros"]])
    print(f"Le quedan {round(abs(como_esta_la_tapa()[0]))} grados para estar cerrada del todo. Fuerza más grande, {round(sale['mayor'])} N")
    mediapy.show_video(vistas, fps=20, width=420)''', [
    '''    return giro < 20'''],
    "`giro < 20`.",
    """En el último agarre la mano ha girado, y la tapa casi no se ha movido. Está apretada.

Pero mira los de en medio, que se quedan en 30, 40 o 60 grados. La mano notó más de 27 newtons y se paró a medio camino, por si acaso. Si se fiara solo de la **fuerza**, en el segundo agarre habría pensado que ya estaba, y la tapa se habría quedado a medio cerrar. El ojo le dijo que sí se había movido, así que siguió intentándolo.

Dos sentidos, mejor que uno: la fuerza dice «para», y el ojo dice «¿seguro?».""",
    titulo="La mano gira y la tapa no"), md('''
## 7. La mente del robot: lo que hay dentro de la tapa

Desde fuera, todas las tapas son iguales. Ninguna dice cuántas vueltas tiene su rosca. Pero la mano ha ido apuntando cuánto giraba en cada agarre, desde que la rosca la cogió hasta que apretó.
'''), *turno('''
Suma todos los giros, y pásalo a vueltas: `sum(giros) / 360`.
''', '''def vueltas_que_tiene(giros):
    return ...

comprueba(limpio(respuesta_de(vueltas_que_tiene, [150.0, 150.0, 60.0])) if hecho(vueltas_que_tiene, [150.0, 150.0]) else Ellipsis, 1.0)
listo = listo_5 and hecho(vueltas_que_tiene, [150.0, 150.0])

if listo:
    azar = np.random.default_rng(77)
    for vez in range(4):
        uno = un_tarro(azar)
        poner_tarro(uno, abierto=True)
        sale = poner_tapa(uno, azar)
        print(f"tarro {vez + 1}: cree que tiene {con_coma(vueltas_que_tiene(sale['giros']), 2)} vueltas. Tiene {con_coma(uno[3], 2)}. La mano, si se fiara de sí misma, diría {con_coma(150 * (len(sale['giros']) - 1) / 360, 2)}")''', [
    '''    return sum(giros) / 360'''],
    "`sum(giros) / 360`.",
    """Falla en dos centésimas de vuelta. Siempre se queda un pelín corta, porque empieza a contar cuando la rosca ya la ha cogido.

Si contara lo que gira ella misma, se equivocaría mucho: diría dos vueltas en tarros de una, porque muchos agarres se quedaron a medias. **Contar tus gestos no es contar lo que has conseguido.**""",
    titulo="Contar vueltas"), md('''
### Y algo que ha aprendido de sí misma

Mira otra vez las correcciones del apartado 5. Son casi todas iguales. Al cerrar los dedos, la tapa se le coloca **siempre en el mismo sitio** de la mano. Eso no es cosa de la tapa: es cosa de sus dedos.

Entonces, ¿le hace falta mirar? Le tapamos el ojo, y que use la media de lo que ha corregido otras veces.
'''), code('''if listo:
    guardado, ver_de_verdad = list(CORREGIDOS), ver_pegatinas
    ver_pegatinas = lambda alto: None                        # el ojo, tapado
    for recuerda_algo in [False, True]:
        entran, azar = 0, np.random.default_rng(12)
        CORREGIDOS = guardado if recuerda_algo else []
        for vez in range(6):
            uno = un_tarro(azar)
            poner_tarro(uno, abierto=True)
            entran += poner_encima(uno, azar)[1] is not None
        print(f"A ciegas, {'con lo que recuerda de ' + str(len(guardado)) + ' veces' if recuerda_algo else 'sin recuerdos'}: entran {entran} de 6")
    ver_pegatinas, CORREGIDOS = ver_de_verdad, guardado
    print("Lo que se le corre siempre la tapa, en milímetros:", numeros(np.mean(CORREGIDOS, axis=0), 1))'''), md('''
Sin recuerdos, ninguna. Con la media de lo que corrigió otras veces, las seis, y con el ojo tapado.

Primero lo **vio**, muchas veces. Ahora lo **sabe**. No ha aprendido nada de las tapas: ha aprendido algo de su propio cuerpo, cómo cierran sus dedos. Y eso lo ha aprendido mirándose.

Un límite: todas las tapas de hoy miden lo mismo de ancho. Con otra, lo prudente es volver a mirar. No lo hemos probado.

| Pregunta | Respuesta, con lo que has visto hoy |
|---|---|
| ¿Qué percibe y qué se le escapa? | Ve girar la tapa y nota cuánto le cuesta tirar. No nota que los dedos resbalan |
| ¿Qué cree sobre su cuerpo y su entorno? | Que cada rosca tiene tantas vueltas, y que lo que coge se le corre unos milímetros |
| ¿Cómo decide? | Con dos rayas (ha salido, está apretada) y una resta (cuánto correrse) |
| ¿Qué ha cambiado al aprender? | Una media. Con ella puede hacer a ciegas lo que antes solo podía hacer mirando |
| ¿Qué ayuda necesita ahora? | Notar en los dedos que algo resbala. Hoy se lo tiene que contar el ojo |

## 8. Dónde está el aprendizaje

En dos sitios. De **cada tarro**, las vueltas que tiene. Y de **su propia mano**, cómo se le colocan las cosas. Lo primero solo sirve para ese tarro. Lo segundo, para todos.

**Con una persona.** Un niño pequeño gira el tapón con toda la mano y se pone de lado cuando la muñeca no le da más. Tarda en descubrir que puede soltar y volver a coger. Es un paso grande: hay que **deshacer** algo para poder seguir.

**Dónde falla la comparación.** El niño lo descubre solo. A nuestra mano, el orden (coge, gira, suelta, vuelve) se lo hemos dado escrito. Lo que ha averiguado son las medidas.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Soltar, volver y agarrar otra vez | En 11.4, con una tuerca, y en la etapa 12, con dos manos |
| Mirar cómo ha quedado la pieza en la mano antes de colocarla | En la etapa 11, donde el hueco es de décimas de milímetro. En las fábricas se hace en casi todos los montajes |
| Notar si algo gira o resbala | En 9.4, donde lo aprenderá una red |
'''), md('''
## 9. Hito 9.3

**Diez tarros nuevos.** De cada uno: quitar la tapa, dejarla de pie en la mesa, volver a ponerla y apretarla, sin pasar nunca de 50 newtons. Y decir cuántas vueltas tiene, con menos de una décima de error. Hacen falta 8 de 10. Tarda unos minutos.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 7")
    fallos = 1
else:
    bien_todo = 0
    for vez in range(10):
        azar = np.random.default_rng(9300 + vez)             # cada tarro, con su semilla: así se puede repetir uno suelto
        uno = un_tarro(azar)
        poner_tarro(uno)
        quita = quitar_tapa(uno, azar)
        de_pie = quita["fuera"] and dejar_tapa(uno, quita, azar)
        pone = poner_tapa(uno, azar) if de_pie else {"entra": False, "giros": [], "mayor": 0}
        quedan, mayor = como_esta_la_tapa()[0], max(quita["mayor"], pone["mayor"])
        cerrada = pone["entra"] and quedan is not None and abs(quedan) < 10
        cree = vueltas_que_tiene(pone["giros"]) if pone["giros"] else 0
        bien = cerrada and mayor < LIMITE and abs(cree - uno[3]) < 0.1
        bien_todo += bien
        print(f"tarro {vez + 1:>2}: {'quitada' if de_pie else 'NO quitada'}, {'puesta y apretada' if cerrada else 'NO puesta'}, {round(mayor):>2} N como mucho. Cree {con_coma(cree, 2)} vueltas, y tiene {con_coma(uno[3], 2)}", "" if bien else "  ← mal")
    print(f"Bien: {bien_todo} de 10 (hacen falta 8)")
    fallos = int(bien_todo < 8)

if fallos == 0:
    print("HITO 9.3 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `x, y, paso, vueltas, dureza = tarro` | Saca de una vez las cinco cosas del tarro, cada una a su nombre |
| `return *azar.uniform(…), azar.uniform(4, 8)` | El asterisco desparrama los dos primeros números, para que salgan todos en fila |
| `ver_pegatinas = lambda alto: None` | Cambia el ojo por uno que nunca ve nada. Luego se vuelve a poner el bueno |
| `giro_entre(despues, antes)` | Al cerrar, la tapa gira al revés: basta con cambiar el orden |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `poner_tarro(tarro, abierto)` | Pone un tarro, cerrado o con la tapa al lado |
| `mano_a(sitio, hacia, alto, lejos, corre)` | Lleva la mano alrededor de ese sitio |
| `girar_mano(sitio, desde, hasta, …)` | Gira sin soltar, cediendo de lado y hacia arriba |
| `dar_un_tiron(…)` | Tira 6 milímetros hacia arriba, y dice cuánto ha costado |
| `ver_pegatinas(alto)` | Dónde ve la roja y la verde |
| `como_esta_la_tapa()` | La verdad. Es para corregir |

**La rosca está simplificada.** No tiene hilo de verdad: son dos movimientos atados, girar y subir, y la tapa va pegada a ellos mientras está enroscada. Al volver a ponerla, la rosca la coge en cualquier posición. Una de verdad solo coge en unas pocas, y por eso a veces giras un poco hacia atrás hasta notar un «clic». Y va más floja que la de un tarro recién comprado, que pide unos 4 newtons por metro: la mano LEAP no puede con eso, y ya has visto que resbala con mucho menos.

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Quita la tapa cuando aún está enroscada, o no para nunca de girar | Repasa `ha_salido` |
| La tapa no entra ninguna vez | La corrige hacia el lado contrario. Repasa `cuanto_corregir` |
| Deja la tapa a medio cerrar | Cree que ya está apretada. Repasa `esta_apretada` |
| Las vueltas salen fatal | Repasa `giro_entre` y `centro_y_giro` |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Rosca | Un canal enrollado que obliga a girar para avanzar |
| Hélice | La curva que hace ese canal: girar y subir a la vez |
| Paso (de rosca) | Lo que sube en una vuelta entera |
| Reagarrar | Soltar, recolocar la mano y volver a coger |

**Sigue en C9.3**, el cuaderno de ciencia: una rosca es una rampa enrollada.
''')]
