"""El cuaderno P3.9: notar un cambio en el cuerpo, encontrarlo y corregirse. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, CIRUGIA, GEOMETRIA, HECHO, PLANO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno ---
montar_ojo()
PLANO_DE = {dedo: plano_del_fabricante(dedo) for dedo in DEDOS}      # lo que la mano cree de su cuerpo. Se lo sabe antes de la cirugía

def buscar(plano, dedo, meta):
    """La de P3.7: los ángulos que, según ese plano, llevan la yema a la meta."""
    d, angulos = DEDOS.index(dedo), np.array(RELAJADA[4 * DEDOS.index(dedo):4 * DEDOS.index(dedo) + 4], float)
    for _ in range(25):
        ahora = yema_con_geometria(plano, angulos)
        tabla = np.column_stack([yema_con_geometria(plano, angulos + np.eye(4)[m]) - ahora for m in range(4)])
        giros = np.linalg.solve(tabla.T @ tabla + 0.01 * np.eye(4), tabla.T @ (meta - ahora))
        angulos = np.clip(angulos + np.clip(giros, -20, 20), *limites(dedo))
    return angulos

def esqueleto(plano, angulos):
    """La de P3.6: dónde está cada articulación y la yema, según ese plano."""
    puntos = []
    for hasta, punto in enumerate([*plano["centros"], plano["yema"]]):
        for n in reversed(range(min(hasta, 4))):
            centro = plano["centros"][n]
            punto = centro + matriz_de_giro(plano["ejes"][n], plano["sentidos"][n] * angulos[n]) @ (punto - centro)
        puntos.append(punto)
    return puntos

print("Taller listo. La mano se sabe su plano de memoria.")
'''

P = [md(r'''
# P3.9 · Algo ha cambiado en mí

**Etapa 3, se reconoce. Cuaderno de práctica.** Va después de C3.8.

## Qué vas a hacer hoy

Alguien le va a hacer a la mano una operación **secreta**: un hueso, de un dedo, un poco más largo o más corto. No se lo dirá a ella ni a ti.

La mano tiene que hacer tres cosas ella sola:

1. **Notarlo.** Darse cuenta de que ya no es como creía.
2. **Encontrarlo.** Qué dedo, qué hueso y cuánto.
3. **Corregirse.** Cambiar la idea que tiene de sí misma y volver a acertar.

Es el gran momento de la etapa. Para esto hacía falta todo lo anterior: sentirse, calcularse y verse. Los robots de verdad lo necesitan cada día: se desgastan, se golpean y les cambian piezas.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué dos maneras tiene la mano de saber dónde está su yema?", "Calcularlo, con los ángulos y el plano (P3.6), y verlo, con el ojo (P2.4 y P3.8)."),
    ("¿Cuánto es el error típico de una media?", "Lo que varían los datos, dividido entre la raíz de cuántos son."),
    ("¿Cómo se decide si algo es casualidad?", "Si se aparta más de tres errores típicos, no nos lo creemos (C3.1)."),
]), md('''
## 1. Preparar el taller

El de siempre, más un cirujano. Volvemos a ponerle las pegatinas, porque hoy hacen falta medidas finas.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + PLANO + GEOMETRIA + CIRUGIA + CORRECTOR + EXTRA, True), md('''
## 2. La sorpresa

En cada gesto, la mano puede hacer dos cosas a la vez. **Calcular** en qué píxel tendría que verse su yema. Y **mirar** en qué píxel se ve. La distancia entre las dos es su **sorpresa**.

Es una palabra seria. Un cerebro que predice lo que va a pasar solo necesita prestar atención a lo que **no** esperaba.
'''), *turno('''
Las dos tablas tienen una fila por gesto y dos columnas. Devuelve la sorpresa de **cada** gesto: la distancia de cada fila, sin hacer la media.

La mano se mira 120 gestos, estando sana.
''', '''def sorpresa(visto, calculado):
    return ...

comprueba(numeros(respuesta_de(sorpresa, np.array([[3.0, 4.0], [1.0, 1.0]]), np.array([[0.0, 0.0], [1.0, 1.0]]))), [5.0, 0.0])
sentido_sana, visto_sana = gestos(120, 0)
if hecho(sorpresa, np.ones((2, 2)), np.ones((2, 2))):
    d = 2
    calculado = calcular_pixeles(PLANO_DE["anular"], "anular", sentido_sana)
    print("Primeros gestos del anular. Calculado:", numeros(calculado[0], 1), "| visto:", numeros(visto_sana[0, d], 1))
    print("Sorpresa media:", con_coma(np.nanmean(sorpresa(visto_sana[:, d], calculado))), "píxeles")
    print("De media, lo ve corrido", numeros(np.nanmean(visto_sana[:, d] - calculado, axis=0), 1), "píxeles (columna y fila)")''', [
    '''    return np.sqrt(((visto - calculado) ** 2).sum(axis=1))'''],
    "`np.sqrt(((visto - calculado) ** 2).sum(axis=1))`.",
    "Un par de píxeles, y casi siempre **hacia el mismo lado**. Es lo de P2.4: el ojo ve solo la cara de la yema que mira hacia él, y el plano habla de su centro.",
    titulo="Cuánto me sorprendo"), md('''
Lo que pasa siempre no sorprende. La mano **se acostumbra**: apunta cuánto se desvía cada dedo de media, y lo descuenta. Lo que queda es su temblor normal.
'''), code('''def sorprenderse(dedo, plano, sentido, visto):
    """La sorpresa de un dedo en cada gesto, descontando lo acostumbrado. Los gestos en que no se ve la yema no cuentan."""
    d = DEDOS.index(dedo)
    se_ve = ~np.isnan(visto[:, d, 0])
    return sorpresa(visto[se_ve, d], calcular_pixeles(plano, dedo, sentido[se_ve]) + COSTUMBRE[dedo])

listo_1 = hecho(sorpresa, np.ones((2, 2)), np.ones((2, 2)))
if listo_1:
    COSTUMBRE = {dedo: np.nanmean(visto_sana[:, d] - calcular_pixeles(PLANO_DE[dedo], dedo, sentido_sana), axis=0) for d, dedo in enumerate(DEDOS)}
    DE_SIEMPRE = {dedo: sorprenderse(dedo, PLANO_DE[dedo], sentido_sana, visto_sana) for dedo in DEDOS}
    for dedo in DEDOS:
        print(f"{dedo:<8} sorpresa normal: {con_coma(DE_SIEMPRE[dedo].mean())} píxeles, y varía {con_coma(DE_SIEMPRE[dedo].std())}")'''), md('''
## 3. La alarma

¿Cuánta sorpresa es demasiada? Ya sabes hacerlo, de C3.1. La media de muchos gestos tiembla poco: lo que varía cada uno, dividido entre la raíz de cuántos son. Eso es **un error típico**. La alarma cuenta a cuántos errores típicos está la media de ahora de la de siempre.
'''), *turno('''
Calcula a cuántos errores típicos está la sorpresa de ahora: la media de ahora, menos la de siempre, dividido entre el error típico. El error típico es `de_siempre.std()` entre la raíz de `len(de_ahora)`.
''', '''def alarma(de_ahora, de_siempre):
    return ...

comprueba(limpio(respuesta_de(alarma, np.array([4.0, 6.0, 5.0, 5.0]), np.array([1.0, 3.0]))), 6.0)
listo_2 = listo_1 and hecho(alarma, np.ones(3), np.arange(3.0))
if listo_2:
    print("Diez comprobaciones con la mano sana, 20 gestos cada una. La alarma más alta de cada una:")
    altas = []
    for semilla in range(10):
        sentido, visto = gestos(20, 100 + semilla)
        altas.append(max(alarma(sorprenderse(dedo, PLANO_DE[dedo], sentido, visto), DE_SIEMPRE[dedo]) for dedo in DEDOS))
    print("  ".join(con_coma(a) for a in altas), "→ han pasado de 3:", sum(a > 3 for a in altas), "| de 5:", sum(a > 5 for a in altas))''', [
    '''    return (de_ahora.mean() - de_siempre.mean()) / (de_siempre.std() / np.sqrt(len(de_ahora)))'''],
    "`(de_ahora.mean() - de_siempre.mean()) / (de_siempre.std() / np.sqrt(len(de_ahora)))`.",
    "En C3.1 bastaba con tres errores típicos. Aquí se miran **cuatro** dedos, una vez y otra: quien busca mucho encuentra casualidades, y con tres sonaría alguna vez sin motivo. Una alarma así es peor que ninguna, porque la gente la desconecta. Pondremos el límite en **cinco**. ¿Y no será demasiado? Ahora verás cuánto marca cuando pasa algo de verdad.",
    titulo="¿A cuántos errores típicos?"), md('''
## 4. La operación

La celda siguiente opera. **No mires `SECRETO`.** La mano no sabe nada: sigue creyendo en su plano de siempre. Se mueve cuarenta gestos y se mira.
'''), code('''LIMITE = 5
SECRETO = cirugia_secreta(44)
sentido, visto = gestos(40, 1)
if listo_2:
    alarmas = {dedo: float(alarma(sorprenderse(dedo, PLANO_DE[dedo], sentido, visto), DE_SIEMPRE[dedo])) for dedo in DEDOS}
    for dedo in DEDOS:
        print(f"{dedo:<8} alarma {con_coma(alarmas[dedo]):>6}", " ← ¡algo ha cambiado aquí!" if alarmas[dedo] > LIMITE else "")
    herido = max(alarmas, key=alarmas.get)
    figura, cuadro = plt.subplots(figsize=(8, 3))
    antes_y_ahora = np.concatenate([DE_SIEMPRE[herido], sorprenderse(herido, PLANO_DE[herido], sentido, visto)])
    cuadro.plot(antes_y_ahora, "o", color=AZUL, markersize=4)
    cuadro.axvline(len(DE_SIEMPRE[herido]) - 0.5, color=ROJO, linestyle=":", label="la operación")
    cuadro.set_xlabel("gestos del " + herido)
    cuadro.set_ylabel("sorpresa (píxeles)")
    cuadro.legend()
    plt.show()'''), md('''
**Lo ha notado**, y sin ninguna duda: el límite era 5. Nadie se lo ha dicho. Ha sentido que su dedo no está donde ella creía.

Mírala por dentro. Estos son sus rayos X: el esqueleto que **cree** tener, dibujado sobre lo que hay.
'''), code('''def rayos_x_de(plano, dedo, posturas):
    fotos = []
    for postura in posturas:
        ponerse(postura)
        d = DEDOS.index(dedo)
        fotos.append(rayos_x(foto(), [esqueleto(plano, sensores()[4 * d:4 * d + 4])]))
    return np.concatenate(fotos, axis=1)

if listo_2:
    POSTURAS = posturas_al_azar(3, np.random.default_rng(4))
    mediapy.show_image(rayos_x_de(PLANO_DE[herido], herido, POSTURAS), width=1000)'''), md('''
El punto blanco del final tendría que caer en el centro de la yema, y se queda a un lado. **Buen sitio para parar.**
'''), md('''
## 5. ¿Qué me ha pasado?

Aquí la mano hace de detective. Imagina: *«si mi primer hueso fuera un 5 % más largo, ¿cuadraría lo que veo?»*. Prueba con todas las posibilidades, y se queda con la que **mejor explica** lo que ha visto.

Primero necesita poder imaginar otro cuerpo. Si un hueso se alarga, todo lo que va **detrás** se desplaza en la dirección de ese hueso.
'''), *turno('''
`huesos(plano)[cual]` es la flecha del hueso. Con un factor de 1,1, crece una décima parte de sí misma. Calcula `cambio`, la flecha que hay que sumar a todo lo que va detrás.
''', '''def con_otro_hueso(plano, cual, factor):
    """El mismo plano, con un hueso más largo o más corto."""
    cambio = ...
    if cambio is ...: return ...
    nuevo = {**plano, "centros": plano["centros"].copy(), "yema": plano["yema"] + cambio}
    if cual <= 1:
        nuevo["centros"][3] = nuevo["centros"][3] + cambio          # la punta va detrás de los dos primeros huesos
    if cual == 0:
        nuevo["centros"][2] = nuevo["centros"][2] + cambio          # y el medio, detrás del primero
    return nuevo

imaginado = con_otro_hueso(PLANO_DE["indice"], 1, 1.5)
comprueba(imaginado if imaginado is ... else [round(float(np.linalg.norm(h)), 1) for h in huesos(imaginado)], [53.1, 54.2, 36.6])''', [
    '''    cambio = (factor - 1) * huesos(plano)[cual]'''],
    "`(factor - 1) * huesos(plano)[cual]`.",
    "Los otros dos huesos miden lo mismo que antes, y solo el segundo ha crecido. La mano acaba de **imaginarse con otro cuerpo**, sin tocar el suyo.",
    titulo="Imaginar otro cuerpo"), md('''
Y ahora, a probar. Factores desde 0,70 hasta 1,30, de centésima en centésima, en cada hueso. Para comparar explicaciones usamos la **raíz de la media de los cuadrados** de P3.2.
'''), *turno('''
Para cada factor: imagina el plano, calcula la sorpresa con `sorprenderse(dedo, imaginado, sentido, visto)` y apunta su error, `np.sqrt((s ** 2).mean())`.

Devuelve el mejor factor: el que está en la posición `np.argmin(errores)`.
''', '''FACTORES = np.round(np.arange(0.70, 1.301, 0.01), 2)

def probar_hueso(dedo, cual, sentido, visto):
    """Devuelve el mejor factor para ese hueso, y el error con cada factor."""
    errores = []
    for factor in FACTORES:
        s = ...
        if s is ...: return ..., ...
        errores.append(np.sqrt((s ** 2).mean()))
    mejor = ...
    return mejor, errores

listo = listo_2 and imaginado is not ... and hecho(probar_hueso, herido, 0, sentido[:3], visto[:3])
if not listo: print("✏ Todavía no: faltan huecos aquí o en los ejercicios anteriores")
else:
    de_prueba = probar_hueso("indice" if herido != "indice" else "corazon", 0, sentido, visto)[0]
    comprueba(bool(0.97 <= de_prueba <= 1.03), True)                          # un dedo sano: tiene que salir casi 1
    figura, cuadro = plt.subplots(figsize=(8, 3.8))
    explicaciones = []
    for cual, color in enumerate([AZUL, "#c08a00", VERDE]):
        factor, errores = probar_hueso(herido, cual, sentido, visto)
        explicaciones.append((min(errores), cual, factor))
        cuadro.plot(FACTORES, errores, color=color, linewidth=2, label=NOMBRES_DE_HUESO[cual])
        cuadro.plot(factor, min(errores), "o", color=color, markersize=9)
        print(f"Si fuera el {NOMBRES_DE_HUESO[cual]:<14} lo mejor sería multiplicarlo por {con_coma(factor, 2)}, y quedaría un error de {con_coma(min(errores), 2)} píxeles")
    cuadro.axhline(np.sqrt((DE_SIEMPRE[herido] ** 2).mean()), color=GRIS, linestyle=":", label="cuando estaba sana")
    cuadro.set_xlabel("cuánto se multiplica el hueso")
    cuadro.set_ylabel("lo que no explica (píxeles)")
    cuadro.legend(fontsize=8.5)
    plt.show()
    _, culpable, cuanto = min(explicaciones)
    print(f"→ Creo que me han cambiado el {NOMBRES_DE_HUESO[culpable]} del {herido}: ahora mide {con_coma(cuanto, 2)} veces lo de antes")''', [
    '''        s = sorprenderse(dedo, con_otro_hueso(PLANO_DE[dedo], cual, factor), sentido, visto)''',
    '''    mejor = FACTORES[np.argmin(errores)]'''],
    "`sorprenderse(dedo, con_otro_hueso(PLANO_DE[dedo], cual, factor), sentido, visto)`, y `FACTORES[np.argmin(errores)]`.",
    "Tres valles, y solo uno baja hasta el nivel de la mano sana. Los otros dos huesos también intentan explicarlo, y **no les cuadra**. Se llama *identificación de parámetros*.",
    titulo="El detective"), code('''print("El secreto era:", SECRETO[0], "|", NOMBRES_DE_HUESO[SECRETO[1]], "| multiplicado por", con_coma(SECRETO[2], 3))'''), md('''
## 6. Corregirse

Saberlo no basta: hay que usarlo. La mano cambia su plano y vuelve a intentar llegar a sitios, como en P3.7.
'''), *turno('''
Escribe el plano nuevo del dedo herido, con lo que ha descubierto: `culpable` es el hueso, y `cuanto`, el factor.
''', '''def curarse(plano, culpable, cuanto):
    return ...

def a_que_distancia_se_queda(plano, dedo, cuantos=15):
    """Intenta llevar la yema a varios sitios, con ese plano. Devuelve el error medio en milímetros."""
    d, errores = DEDOS.index(dedo), []
    for postura in posturas_al_azar(cuantos, np.random.default_rng(90)):
        ir_a(con_este_dedo(dedo, postura[4 * d:4 * d + 4]))
        meta = donde_estan()[d]                                              # un sitio al que su dedo de ahora puede llegar
        quiere = buscar(plano, dedo, meta)
        orden = quiere.copy()
        ir_a(con_este_dedo(dedo, orden))
        for _ in range(2):                                                   # corrige con los sensores, como en P3.7
            orden = np.clip(orden + quiere - np.array(sensores()[4 * d:4 * d + 4]), *limites(dedo))
            mandar(con_este_dedo(dedo, orden))
            mujoco.mj_step(modelo, datos, nstep=400)
        errores.append(np.linalg.norm(donde_estan()[d] - meta))
    return np.mean(errores)

curado = respuesta_de(curarse, PLANO_DE["indice"], 0, 1.2)
comprueba(curado if type(curado) != dict else round(float(np.linalg.norm(huesos(curado)[0])), 1), 63.7)
if listo and type(curado) == dict:
    PLANO_NUEVO = curarse(PLANO_DE[herido], culpable, cuanto)
    print("Con el plano de antes se queda a", con_coma(a_que_distancia_se_queda(PLANO_DE[herido], herido)), "mm de donde quiere")
    print("Con el plano corregido,         a", con_coma(a_que_distancia_se_queda(PLANO_NUEVO, herido)), "mm")''', [
    '''    return con_otro_hueso(plano, culpable, cuanto)'''],
    "`con_otro_hueso(plano, culpable, cuanto)`: la que has escrito antes.",
    "Ha bastado con cambiar **un número**.",
    titulo="Cambiar de idea sobre sí misma"), md('''
## 7. Lo que ve la mano

Arriba, el esqueleto que creía tener. Abajo, el que cree tener ahora:
'''), code('''if listo and type(curado) == dict:
    mediapy.show_image(np.concatenate([rayos_x_de(PLANO_DE[herido], herido, POSTURAS), rayos_x_de(PLANO_NUEVO, herido, POSTURAS)]), width=1000)'''), md('''
Vuelve a encajar. Esto es lo que buscaba el curso desde el primer día: la mano **aprende sobre sí misma viéndose**, y lo que aprende le sirve para actuar.

¿Y cuánto le ha costado? Cuarenta gestos y un número. La red de P3.5 habría necesitado cientos de balbuceos para volver a aprenderlo todo. Tener un **modelo** y corregirlo es la manera más barata de adaptarse… cuando el modelo tiene el mando que hacía falta.
'''), md('''
## 8. La mente del robot

¿Y cuando lo que ha cambiado **no** es un hueso? Tres engaños:
'''), code('''if listo:
    montar_ojo()
    def interrogar(titulo, sentido, visto):
        alarmas = [float(alarma(sorprenderse(dedo, PLANO_DE[dedo], sentido, visto), DE_SIEMPRE[dedo])) for dedo in DEDOS]
        print(f"{titulo}\\n   alarmas:", "  ".join(f"{dedo} {con_coma(a, 0)}" for dedo, a in zip(DEDOS, alarmas)))
        if max(alarmas) > LIMITE:
            peor = DEDOS[int(np.argmax(alarmas))]
            intentos = [min(probar_hueso(peor, cual, sentido, visto)[1]) for cual in range(3)]
            print(f"   la mejor explicación con un hueso del {peor} deja {con_coma(min(intentos))} píxeles sin explicar. Sana, eran {con_coma(np.sqrt((DE_SIEMPRE[peor] ** 2).mean()))}")

    interrogar("Prueba 1. No ha pasado nada:", *gestos(40, 11))
    modelo.cam_pos[modelo.camera("ojo").id] += [0, 0.01, 0]
    mujoco.mj_forward(modelo, datos)
    interrogar("Prueba 2. Le han movido el ojo un centímetro:", *gestos(40, 12))
    montar_ojo()
    s, v = gestos(40, 13)
    s[:, 2] += 10
    interrogar("Prueba 3. El sensor del medio del índice marca 10 grados de más:", s, v)'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Percibe la **diferencia** entre lo que espera y lo que ve. Se le escapa todo lo que no altere esa diferencia.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que es como dice su plano, **salvo prueba en contra**. Por primera vez, su creencia se puede caer.

**3. ¿Cómo decide?**
Compara explicaciones y se queda con la que deja menos sin explicar. En la prueba 2 se ve algo muy fino: si se mueve el ojo, se sorprenden **los cuatro dedos a la vez**. Un hueso solo afecta a uno. El **dibujo** de las sorpresas dice dónde está el fallo.

**4. ¿Qué ha cambiado dentro al aprender?**
Un número de su plano. Y puede decir cuál, por qué, y con cuánta seguridad. Ninguna red de las que has visto puede hacer eso.

**5. ¿Qué ayuda necesita ahora?**
En la prueba 3, un sensor miente y ella solo sabe imaginar huesos. Elige el menos malo y **se equivocaría** si le hiciera caso. La pista está ahí: queda mucho sin explicar, varias veces más que cuando estaba sana. Lo honrado es decir *«algo pasa, y no es ninguna de las cosas que sé imaginar»*. Necesita más hipótesis.
'''), md('''
## 9. Dónde está el aprendizaje

Hasta ahora, la mano aprendía **desde cero**. Hoy ha hecho algo más adulto: **corregir lo que ya sabía**. Predecir, sorprenderse, buscar la causa y cambiar lo mínimo.

**Con un bebé.** Su cuerpo crece sin parar, y nadie le avisa. Cada mes, su brazo llega un poco más lejos. Lo va corrigiendo sin darse cuenta. A ti te pasó en la adolescencia, cuando creciste tan deprisa que ibas tirando vasos: tu plano se había quedado antiguo. Y te pasa al estrenar unas gafas: los primeros escalones los calculas mal, y al rato, no.

**Dónde falla la comparación.** Tu cerebro no prueba factores de 0,70 a 1,30, ni sabe que tiene «un segundo hueso». Cómo decide a quién echarle la culpa (¿los ojos, el brazo, el suelo?) se sigue investigando.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Sorpresa: predecir y comparar | En 4.6, con el tacto, y en 5.11 |
| Una alarma con el límite bien puesto | En 13, para avisar de una avería antes de que pase |
| Imaginar otro cuerpo y ver si cuadra | En 7.2 y en la etapa 14, para que el simulador se parezca al robot |
| «No es nada de lo que sé imaginar» | En la seguridad de cualquier robot que trabaje con personas |
'''), md('''
## 10. Hito 3.9

**Recuperar el valor cambiado con menos de un 5 % de error.**

Cuatro operaciones secretas nuevas y una **falsa**, en la que el cirujano no hace nada. En cada una hay que decir si ha pasado algo, qué dedo, qué hueso y cuánto.
'''), code('''fallos = 0
if not (listo and type(curado) == dict):
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 6")
    fallos = 1
else:
    for caso, semilla in enumerate([391, None, 392, 393, 394]):
        montar_ojo()
        secreto = cirugia_secreta(semilla) if semilla else None
        s, v = gestos(40, 3900 + caso)
        alarmas = {dedo: float(alarma(sorprenderse(dedo, PLANO_DE[dedo], s, v), DE_SIEMPRE[dedo])) for dedo in DEDOS}
        sospechoso = max(alarmas, key=alarmas.get)
        if alarmas[sospechoso] <= LIMITE:
            dice, bien = "no me pasa nada", secreto is None
        else:
            resultados = [probar_hueso(sospechoso, cual, s, v) for cual in range(3)]
            hueso = int(np.argmin([min(errores) for _, errores in resultados]))
            factor = float(resultados[hueso][0])
            dice = f"{NOMBRES_DE_HUESO[hueso]} del {sospechoso}, por {con_coma(factor, 2)}"
            bien = secreto is not None and (sospechoso, hueso) == secreto[:2] and abs(factor / secreto[2] - 1) < 0.05
        era = "no se tocó nada" if secreto is None else f"{NOMBRES_DE_HUESO[secreto[1]]} del {secreto[0]}, por {con_coma(secreto[2], 3)}"
        print(f"Caso {caso + 1}. Dice: {dice:<36} | Era: {era}", "" if bien else "  ← mal")
        if not bien:
            fallos = fallos + 1
    montar_ojo()

if fallos == 0:
    print("HITO 3.9 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.nanmean(...)` | La media, saltándose los `nan`: los gestos en que no se vio la yema |
| `max(alarmas, key=alarmas.get)` | El nombre del dedo con la alarma más alta |
| `{**plano, "yema": ...}` | Una copia del diccionario, con una cosa cambiada |
| `min(explicaciones)` | De una lista de grupos, el que tiene el primer número más pequeño |
| `_, culpable, cuanto = ...` | Tres resultados. El primero no interesa: se llama `_` |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.7. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `huesos(plano)` | Las tres flechas de un dedo |
| `cirugia(dedo, hueso, factor)` | Desplaza la pieza siguiente en la mano simulada |
| `cirugia_secreta(semilla)` | Elige al azar entre los cuatro dedos y los tres huesos, un 10 a 20 % más largo o más corto |
| `gestos(cuantos, semilla)` | Se mueve, y en cada gesto apunta los sensores y lo que ve |
| `calcular_pixeles(plano, dedo, sentido)` | P3.6 y P2.4 seguidas: de los ángulos al sitio, y del sitio al píxel |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| La alarma suena con la mano sana | Falta descontar la costumbre, o el error típico no lleva la raíz |
| La sorpresa sale `nan` | En algún gesto no se ve la yema. `sorprenderse` ya los quita: no uses `visto` a pelo |
| El mejor factor es 0,70 o 1,30 | Está en el borde: el cambio es mayor de lo que pruebas, o ese no es el hueso |
| Los tres huesos explican igual de mal | No es un hueso. Mira la prueba 3 de la mente |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Sorpresa (error de predicción) | Lo que se ve menos lo que se esperaba |
| Identificación de parámetros | Encontrar los números de un modelo que explican lo medido |
| Falsa alarma | Avisar cuando no pasa nada |
| Residuo | Lo que queda sin explicar con la mejor explicación |

**Sigue en C3.9**, el cuaderno de ciencia: cómo encontrar los tres huesos a la vez en tres pasos, qué gestos enseñan más, y cómo saber lo segura que está la mano de su respuesta.
''')]
