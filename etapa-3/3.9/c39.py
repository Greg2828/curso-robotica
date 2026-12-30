"""El cuaderno C3.9: ajustar varios números a la vez, dudas y gestos que enseñan. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, CIRUGIA, GEOMETRIA, HECHO, PLANO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno ---
montar_ojo()
SANO = plano_del_fabricante("indice")

def con_estos_huesos(factores):
    """El plano del índice, con sus tres huesos multiplicados por tres factores."""
    a, b, c = [(f - 1) * h for f, h in zip(factores, huesos(SANO))]
    centros = SANO["centros"].copy()
    centros[2], centros[3] = centros[2] + a, centros[3] + a + b
    return {**SANO, "centros": centros, "yema": SANO["yema"] + a + b + c}

def prediccion(factores, sentido):
    """Todo lo que esperaría ver, en una sola lista: columna y fila de cada gesto."""
    return calcular_pixeles(con_estos_huesos(factores), "indice", sentido).ravel()

def tabla_de(sentido, factores=(1, 1, 1)):
    """La tabla de efectos: cuántos píxeles cambia lo que espera ver al alargar cada hueso un 100 %."""
    f = np.array(factores, float)
    return np.column_stack([(prediccion(f + 0.01 * np.eye(3)[k], sentido) - prediccion(f, sentido)) / 0.01 for k in range(3)])

def moverse(posturas_del_indice):
    """Hace esos gestos con el índice. Devuelve lo que siente y lo que ve, ya descontada la costumbre."""
    sentido, visto = [], []
    for angulos in posturas_del_indice:
        ir_a(con_este_dedo("indice", angulos))
        sentido.append(sensores())
        visto.append(yemas_de(foto())[0] - COSTUMBRE)
    return np.array(sentido), np.array(visto).ravel()

AL_AZAR = np.array(posturas_al_azar(60, np.random.default_rng(0)))[:, :4]
COSTUMBRE = np.zeros(2)
_sentido, _visto = moverse(AL_AZAR)
_sobra = _visto - prediccion([1, 1, 1], _sentido)
COSTUMBRE = np.array([_sobra[0::2].mean(), _sobra[1::2].mean()])
TEMBLOR = float(np.std(np.concatenate([_sobra[0::2] - COSTUMBRE[0], _sobra[1::2] - COSTUMBRE[1]])))      # en píxeles
print("Taller listo. Con el dedo sano, lo que ve se aparta de lo que espera unos", con_coma(TEMBLOR), "píxeles.")
'''

C = [md(r'''
# C3.9 · Gestos que enseñan

**Etapa 3, se reconoce. Cuaderno de ciencia.** Acompaña a P3.9.

## Qué vas a entender hoy

En P3.9 la mano encontró el hueso cambiado **probando** 61 longitudes en cada uno. Funciona porque solo había cambiado uno. ¿Y si han cambiado los tres a la vez? Habría que probar 61 × 61 × 61 combinaciones: más de doscientas mil.

Hoy aprenderás a hacerlo en **tres pasos**. Y algo más importante, que separa a un aficionado de un ingeniero: decir no solo cuánto mide, sino **cuánto te fías** de tu respuesta.

1. Ajustar varios números a la vez.
2. Por qué hay gestos que no enseñan nada.
3. Cómo se calcula la duda.
4. Cómo elegir el **próximo gesto** para aprender lo máximo. O sea, la curiosidad.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es buen sitio para parar.
'''), recuerda([
    ("¿Cuáles son las dos líneas de los mínimos cuadrados?", "`M = tabla.T @ tabla`, `v = tabla.T @ y`, y se resuelve `M @ mandos = v`."),
    ("¿Cuánto vale el coseno del ángulo entre dos flechas que van en la misma dirección?", "1."),
    ("¿Qué es el residuo?", "Lo que queda sin explicar con la mejor explicación."),
]), md('''
## 1. Preparar el taller

El de siempre. Hoy trabajamos solo con el índice.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + PLANO + GEOMETRIA + CIRUGIA + CORRECTOR + EXTRA, True), md('''
## 2. Los tres a la vez

Operamos los tres huesos: el primero, un 12 % más largo; el segundo, un 10 % más corto; el último, un 15 % más largo.

La idea es la de P3.7, cambiando los papeles. Allí la tabla decía cuánto se mueve la yema **al girar cada motor**. Aquí dice cuánto cambia lo que espero ver **al alargar cada hueso**. Lo demás es igual: miro lo que sobra, leo la tabla al revés y corrijo. Y otra vez, porque la tabla solo vale cerca.
'''), *turno('''
Da un paso: a los factores se les suma la solución de mínimos cuadrados, `np.linalg.solve(tabla.T @ tabla, tabla.T @ sobra)`.
''', '''def corregir(factores, tabla, sobra):
    return ...

comprueba(numeros(respuesta_de(corregir, np.array([1.0, 1.0]), np.array([[10.0, 0.0], [0.0, 20.0], [0.0, 0.0]]), np.array([1.0, -2.0, 7.0]))), [1.1, 0.9])
montar_ojo()
DE_VERDAD = np.array([1.12, 0.90, 1.15])
for hueso, factor in enumerate(DE_VERDAD):
    cirugia("indice", hueso, factor)
sentido, visto = moverse(AL_AZAR[:30])

def ajustar(sentido, visto, pasos=5, contar=False):
    factores = np.ones(3)
    for paso in range(pasos):
        sobra = visto - prediccion(factores, sentido)
        if contar:
            print(f"paso {paso}: factores {numeros(factores)} | sin explicar {con_coma(np.sqrt((sobra ** 2).mean()), 2)} píxeles")
        factores = corregir(factores, tabla_de(sentido, factores), sobra)
    return factores

listo = hecho(corregir, np.ones(3), np.eye(3), np.ones(3))
if listo:
    encontrados = ajustar(sentido, visto, contar=True)
    print("De verdad eran:  ", numeros(DE_VERDAD))''', [
    '''    return factores + np.linalg.solve(tabla.T @ tabla, tabla.T @ sobra)'''],
    "`factores + np.linalg.solve(tabla.T @ tabla, tabla.T @ sobra)`.",
    "Con treinta gestos, los tres huesos a la vez, y casi todo el trabajo en los dos primeros pasos. Se llama método de **Gauss y Newton**. Gauss lo usó con veinticuatro años para encontrar un planeta enano que los astrónomos habían perdido de vista.",
    titulo="Corregir tres números"), md('''
## 3. Gestos que no enseñan nada

Ahora la mano solo hace gestos con el dedo **casi estirado**, moviendo el nudillo y poco más. También son treinta. ¿Aprenderá lo mismo?
'''), code('''azar = np.random.default_rng(3)
ESTIRADO = np.column_stack([azar.uniform(10, 75, 30), azar.uniform(-8, 8, 30), azar.uniform(0, 4, 30), azar.uniform(0, 4, 30)])
sentido_estirado, visto_estirado = moverse(ESTIRADO)
if listo:
    print("de verdad:                    ", numeros(DE_VERDAD, 2))
    print("con gestos variados:          ", numeros(ajustar(sentido, visto), 2))
    print("con el dedo siempre estirado: ", numeros(ajustar(sentido_estirado, visto_estirado), 2))'''), md('''
**Un disparate**, con los mismos gestos en número. ¿Por qué? Piensa en un palo hecho de tres trozos en línea. Si se alarga un centímetro, ¿qué trozo ha crecido? **No se puede saber**: alargar uno u otro hace exactamente lo mismo. Solo doblándolo se distinguen.

En la tabla se nota: dos columnas que van **en la misma dirección**. Y para eso tienes el producto escalar.
'''), *turno('''
Calcula el parecido entre dos columnas: su producto escalar, dividido entre los dos largos. (Es el coseno del ángulo entre ellas: 1 quiere decir que hacen lo mismo.)
''', '''def parecido(a, b):
    return ...

comprueba(limpio(parecido(np.array([1.0, 2.0]), np.array([10.0, 20.0]))), 1.0)
if hecho(parecido, np.ones(2), np.ones(2)):
    print(f"{'':<34}{'variados':>10}{'estirado':>10}")
    T, E = tabla_de(sentido), tabla_de(sentido_estirado)
    for a, b in [(0, 1), (0, 2), (1, 2)]:
        print(f"{NOMBRES_DE_HUESO[a]:<14} y {NOMBRES_DE_HUESO[b]:<16} {con_coma(parecido(T[:, a], T[:, b]), 3):>10}{con_coma(parecido(E[:, a], E[:, b]), 3):>10}")''', [
    '''    return (a @ b) / (np.linalg.norm(a) * np.linalg.norm(b))'''],
    "`(a @ b) / (np.linalg.norm(a) * np.linalg.norm(b))`.",
    "Con el dedo estirado, casi 1: la mano **no puede distinguir** un hueso de otro, por muchos gestos que haga. No le faltan datos: le faltan datos **distintos**. Es el mismo problema de fondo que el dedo estirado de C3.7.",
    titulo="¿Hacen lo mismo?"), md('''
> **Para recordar:** no importa cuántos datos tienes, sino cuántas cosas distintas te cuentan.

**Buen sitio para parar.**
'''), md(r'''
## 4. ¿Cuánto me fío?

«El hueso mide 40 milímetros» no es una respuesta completa. Falta: **más o menos cuánto**. Un hueso de 40 ± 1 y uno de 40 ± 30 no son lo mismo si vas a operar.

La tabla lo sabe. Donde está `tabla.T @ tabla` hay que poner su inversa, y mirar la diagonal:

$$\text{duda de cada mando} = \text{temblor} \cdot \sqrt{\text{diagonal de } (T^T T)^{-1}}$$

Es la versión para muchos mandos de *lo que varía, dividido entre la raíz de cuántos*. Más datos hacen crecer $T^T T$, y la inversa encoge.
'''), *turno('''
Escribe la duda. `np.linalg.inv(M)` da la inversa; `np.diag(M)`, la diagonal.
''', '''def dudas(tabla, temblor):
    return ...

comprueba(numeros(respuesta_de(dudas, np.array([[10.0, 0.0], [0.0, 5.0]]), 2.0)), [0.2, 0.4])
if listo and hecho(dudas, np.eye(3), 1.0):
    for nombre, s, v in [("variados", sentido, visto), ("estirado", sentido_estirado, visto_estirado)]:
        encontrado, duda = ajustar(s, v), dudas(tabla_de(s), TEMBLOR)
        print(nombre + ": ", "   ".join(f"{con_coma(f, 2)} ± {con_coma(d, 2)}" for f, d in zip(encontrado, duda)))
    print("de verdad:", "   ".join(f"{con_coma(f, 2):<11}" for f in DE_VERDAD))''', [
    '''    return temblor * np.sqrt(np.diag(np.linalg.inv(tabla.T @ tabla)))'''],
    "`temblor * np.sqrt(np.diag(np.linalg.inv(tabla.T @ tabla)))`.",
    "Ahora la mano no solo contesta: **sabe cuándo no sabe**. Con el dedo estirado, sus dudas son treinta veces mayores: nadie le haría caso. (Y aun así se quedan cortas, porque la duda solo cuenta el temblor al azar.) Fíjate en que la duda se calcula **sin conocer la respuesta**, y hasta sin haber mirado: solo hace falta la tabla.",
    titulo="Más o menos cuánto"), md('''
## 5. La curiosidad

Esa última frase es una mina. Si la duda se puede calcular **antes** de hacer el gesto, la mano puede imaginar muchos gestos, preguntarse *«¿cuál me quitaría más dudas?»*, y hacer **ese**.

Es una forma muy concreta de curiosidad: no moverse por moverse, sino hacia donde más se aprende.
'''), *turno('''
`sumas` tiene, para cada gesto posible, la suma de las dudas que quedarían después de hacerlo. Devuelve la posición del mejor gesto.

La celda empieza con dos gestos y va eligiendo de uno en uno. Luego lo compara con hacer gestos al azar.
''', '''def el_mas_util(sumas):
    return ...

comprueba(el_mas_util(np.array([0.9, 0.3, 0.5])) if el_mas_util(np.ones(2)) is ... else int(el_mas_util(np.array([0.9, 0.3, 0.5]))), 1)
if listo and hecho(dudas, np.eye(3), 1.0) and el_mas_util(np.ones(2)) is not ...:
    candidatos = np.array(posturas_al_azar(120, np.random.default_rng(5)))
    TABLAS = [tabla_de([c]) for c in candidatos]                              # cada gesto da dos filas: su columna y su fila
    suma_de_dudas = lambda cuales: dudas(np.concatenate([TABLAS[n] for n in cuales]), TEMBLOR).sum()

    elegidos, curva_curiosa = [0, 1], []
    while len(elegidos) < 12:
        curva_curiosa.append(suma_de_dudas(elegidos))
        elegidos.append(int(el_mas_util(np.array([suma_de_dudas(elegidos + [n]) if n not in elegidos else 9 for n in range(120)]))))
    azar = np.random.default_rng(6)
    curvas = [[suma_de_dudas([0, 1] + mezcla[:n]) for n in range(10)] for mezcla in [azar.integers(0, 120, 10).tolist() for _ in range(40)]]

    plt.figure(figsize=(7, 3.6))
    plt.plot(range(2, 12), np.median(curvas, axis=0), "o-", color=GRIS, label="gestos al azar (lo normal en 40 intentos)")
    plt.plot(range(2, 12), curva_curiosa, "o-", color=ROJO, label="el que más dudas quita")
    plt.ylim(0, min(2, max(np.median(curvas, axis=0)) * 1.1))
    plt.xlabel("gestos hechos")
    plt.ylabel("dudas que quedan (suma)")
    plt.legend()
    plt.show()
    objetivo = curva_curiosa[4]
    hacen_falta = next((n + 2 for n, d in enumerate(np.median(curvas, axis=0)) if d <= objetivo), None)
    print("Con 6 gestos curiosos quedan", con_coma(objetivo, 2), "de dudas. Al azar hacen falta", hacen_falta if hacen_falta else "más de 11")''', [
    '''    return np.argmin(sumas)'''],
    "`np.argmin(sumas)`.",
    "Aprende lo mismo con muchos menos gestos. En un robot de verdad, cada gesto cuesta tiempo y desgaste. En un hospital, cada prueba molesta a alguien. *Elegir bien la próxima pregunta* se llama **diseño de experimentos**, y también es lo que hace un buen médico.",
    titulo="El próximo gesto"), md('''
## 6. Lo que ve la mano: los gestos que ha elegido

¿Cuáles son esos gestos tan útiles?
'''), code('''if listo and hecho(dudas, np.eye(3), 1.0) and el_mas_util(np.ones(2)) is not ...:
    fotos = []
    for n in elegidos[2:7]:
        ponerse(con_este_dedo("indice", candidatos[n][:4]))
        fotos.append(foto())
        print("nudillo, lado, medio y punta:", numeros(candidatos[n][:4], 0))
    mediapy.show_image(np.concatenate(fotos, axis=1), width=1100)
    print("En los 120 que podía elegir, la media era", numeros(candidatos[:, :4].mean(axis=0), 0))'''), md('''
Todos con el nudillo muy doblado, bastante más de lo normal. Y van alternando: unas veces doblado por el medio, otras por la punta. Tiene sentido: así cada hueso apunta hacia un lado distinto, y el ojo puede distinguir cuál ha crecido. Nadie le ha explicado esa razón: le ha salido de bajar la duda.

Es también lo que hace un niño con un juguete nuevo: no lo mueve un poquito, lo lleva a posturas raras.
'''), md('''
## 7. Más mandos siempre explican mejor

Una última trampa. En P3.9 la mano suponía que había cambiado **un** hueso. ¿No sería mejor dejar siempre libres los tres, por si acaso? Volvamos a un dedo con un solo cambio, y comparemos. Cada explicación se ajusta con **cuatro** gestos, y se examina en otros treinta:
'''), code('''if listo:
    montar_ojo()
    cirugia("indice", 1, 1.12)
    pocos_s, pocos_v = moverse(AL_AZAR[30:34])
    otros_s, otros_v = moverse(AL_AZAR[:30])
    raiz = lambda v: con_coma(np.sqrt((v ** 2).mean()), 2)
    pruebas = [np.array([1, f, 1]) for f in np.arange(0.7, 1.3, 0.005)]
    uno = min(pruebas, key=lambda f: ((pocos_v - prediccion(f, pocos_s)) ** 2).sum())
    tres = ajustar(pocos_s, pocos_v)
    for nombre, f in [("un hueso libre", uno), ("tres huesos libres", tres)]:
        print(f"{nombre:<19} {numeros(f, 2)} | en sus 4 gestos deja {raiz(pocos_v - prediccion(f, pocos_s))} píxeles | en otros 30, {raiz(otros_v - prediccion(f, otros_s))}")
    print("de verdad:          [1.0, 1.12, 1.0]")
    montar_ojo()'''), md('''
Con los tres libres, en sus cuatro gestos explica **más**. Siempre pasa: cada mando de más ayuda a acomodarse al temblor. Y en los demás gestos no le sirve. Es el **sobreajuste** de P3.5, con tres mandos en vez de quinientos.

La regla tiene casi setecientos años y se llama **navaja de Ockham**: entre dos explicaciones que cuadran igual, quédate con la más sencilla.
'''), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Dar un número sin su duda | Nadie sabe si fiarse | 1,12 ± 0,02 |
| Repetir el mismo gesto mil veces | La duda de lo que ese gesto no enseña no baja | Gestos distintos |
| Creer que la duda cubre todo | Solo cuenta el temblor. Si el modelo está mal, no se entera | Mirar también lo que queda sin explicar |
| Dejar libres todos los mandos | Se reparten la culpa entre inocentes | Empezar por la explicación más simple |

## 9. Qué está simplificado

- **La duda** supone que el temblor va cada vez por su lado. El del ojo, en parte, depende de la postura.
- **Empezar cerca** importa: Gauss y Newton puede perderse si el cambio es enorme. Se le pone un freno, como en C3.7, y tiene nombre propio: Levenberg y Marquardt.
- **Calibrar un robot industrial** es esto mismo, con unos treinta números en vez de tres: largos, ángulos de montaje y desvíos de cada sensor.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.9. Lo nuevo está en R.

| Orden | Qué hace |
|---|---|
| `con_estos_huesos(factores)` | El plano del índice con los tres huesos cambiados a la vez |
| `prediccion(factores, sentido)` | Lo que esperaría ver con ese cuerpo, en una sola lista |
| `tabla_de(sentido)` | La tabla de efectos: una columna por hueso, dos filas por gesto |
| `moverse(posturas)` | Hace los gestos y mira. Ya descuenta la costumbre |

| En las celdas | Qué es |
|---|---|
| `.ravel()` | Pone una tabla en una sola fila de números |
| `next((... for ... if ...), None)` | El primero que cumpla la condición, o `None` si no hay |
| `min(pruebas, key=...)` | El de la lista que hace más pequeña esa cuenta |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Gauss y Newton | Mínimos cuadrados repetidos, midiendo la tabla en cada paso |
| Identificable | Que los datos permiten distinguirlo |
| Duda (incertidumbre) | Más o menos cuánto puede equivocarse tu respuesta |
| Diseño de experimentos | Elegir la prueba que más enseña |
| Navaja de Ockham | Entre dos explicaciones iguales de buenas, la más sencilla |

**Sigue en P3.10.** El plano sabe explicarse: «mi segundo hueso mide tanto». La red de P3.5 acierta igual, y no dice nada. ¿Tendrá también huesos por dentro? Vamos a abrirla.
''')]
