"""El cuaderno C8.6: residuos, por qué cuesta menos aprender lo que falta, saber cuánto frente a saber solo si, tope y cuándo no sirve. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- Un termómetro barato, y uno de laboratorio ---
def el_mundo(x):
    """Lo que pasa de verdad: casi una recta, con una curva pequeña que nadie esperaba."""
    return 2.0 * x + 5.0 + 1.5 * np.sin(1.3 * x)

def las_reglas(x):
    """Lo que dice el manual: la recta."""
    return 2.0 * x + 5.0

def ondas(x, cuantas=6):
    """Rasgos: un 1, x, y unas cuantas ondas. Con pesos delante, dibujan casi cualquier curva."""
    x = np.atleast_1d(x)
    return np.column_stack([np.ones_like(x), x] + [f(n * x / 2) for n in range(1, cuantas + 1) for f in (np.sin, np.cos)])

print("Taller listo.")
'''

C = [md(r'''
# C8.6 · Lo que queda

**Etapa 8, tiene brazo. Cuaderno de ciencia.** Acompaña a P8.6. Con él termina la etapa.

## Qué vas a entender hoy

En P8.6, una red con las reglas delante aprendió en unos minutos lo que otra, sola, no consiguió con los mismos intentos. Hoy, el porqué:

1. Qué es un **residuo**, y por qué casi siempre es más pequeño y más fácil que el total.
2. Por qué con pocos ejemplos gana quien trae algo sabido de casa.
3. La diferencia entre saber **cuánto** has fallado y saber solo **si** has fallado. Es enorme.
4. Cuándo las reglas **estorban**.

Hay cinco «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué hacen los mínimos cuadrados?", "Buscan los pesos que menos fallan en total (C3.2)."),
    ("Una red con muchos pesos y pocos ejemplos, ¿qué hace?", "Se los aprende de memoria, y falla con los nuevos (C3.5)."),
    ("¿Con qué pesos empezaba la red de P8.6?", "Con todos a cero: el primer día mandaban las reglas."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + EXTRA, True), md(r'''
## 2. Lo que sobra

Tienes un horno y un manual. El manual dice qué temperatura sale según lo que gires el mando. Casi acierta. Mides unas cuantas veces, y apuntas lo que se **desvía** del manual:

$$\text{residuo} = \text{lo que pasa} - \text{lo que decía la regla}$$

La red no va a aprender la temperatura. Va a aprender **el residuo**. Y al final se suman los dos.
'''), *turno('''
`pasa - decia`.
''', '''def residuo(pasa, decia):
    return ...

comprueba(numeros(respuesta_de(residuo, np.array([10.0, 12.0]), np.array([9.0, 13.0]))) if hecho(residuo, 10.0, 9.0) else Ellipsis, [1.0, -1.0])
listo_1 = hecho(residuo, 10.0, 9.0)
if listo_1:
    x = np.linspace(0, 10, 300)
    fig, cuadros = plt.subplots(1, 2, figsize=(12, 3.6))
    cuadros[0].plot(x, el_mundo(x), color=AZUL, linewidth=3, label="lo que pasa")
    cuadros[0].plot(x, las_reglas(x), color=GRIS, linestyle="--", linewidth=2, label="lo que dice el manual")
    cuadros[0].legend(fontsize=9)
    cuadros[1].plot(x, residuo(el_mundo(x), las_reglas(x)), color=VERDE, linewidth=3)
    cuadros[1].set_ylim(cuadros[0].get_ylim())
    cuadros[1].set_title("el residuo, a la misma escala", fontsize=10)
    for cuadro in cuadros:
        cuadro.set_xlabel("lo que giras el mando")
    plt.show()
    print(f"Lo que pasa va de {con_coma(el_mundo(x).min())} a {con_coma(el_mundo(x).max())}. El residuo, de {con_coma(residuo(el_mundo(x), las_reglas(x)).min())} a {con_coma(residuo(el_mundo(x), las_reglas(x)).max())}")''', [
    '''    return pasa - decia'''],
    "`pasa - decia`.",
    "El residuo es mucho más pequeño que el total. Y si la red se equivoca un poco al aprenderlo, el error también es pequeño. En P8.6, las reglas ya llevaban la mano a la pieza; a la red solo le quedaban unos milímetros y unos grados.",
    titulo="Una resta"), md('''
## 3. Con pocos ejemplos

La misma red, con los mismos ejemplos, aprende de dos maneras. **Sola**: que aprenda la temperatura entera. **Residual**: que aprenda lo que le falta al manual.

Para que no se vuelva loca con pocos ejemplos, le ponemos un freno a los pesos, como en C3.5: que sean pequeños si no hay un buen motivo. Y ahí está el truco. Con los pesos pequeños, ¿qué contesta cada una?
'''), *turno('''
La residual contesta lo que dice la regla **más** lo que dice la red: `regla + red`.
''', '''def respuesta_residual(regla, red):
    return ...

comprueba(limpio(respuesta_de(respuesta_residual, 25.0, -1.5)) if hecho(respuesta_residual, 25.0, -1.5) else Ellipsis, 23.5)
listo_2 = listo_1 and hecho(respuesta_residual, 25.0, -1.5)

def ajustar(x, y, freno=0.3):
    """Mínimos cuadrados con freno: los pesos que mejor ajustan, sin hacerse grandes porque sí (C3.5)."""
    rasgos = ondas(x)
    return np.linalg.solve(rasgos.T @ rasgos + freno * np.eye(rasgos.shape[1]), rasgos.T @ y)

if listo_2:
    x_examen = np.linspace(0, 10, 200)
    print("ejemplos      el manual      red sola      manual más red      (error medio, en grados)")
    tabla = []
    for cuantos in [3, 5, 8, 15, 40]:
        falla = {"sola": [], "residual": []}
        for semilla in range(200):
            azar = np.random.default_rng(semilla)
            x = azar.uniform(0, 10, cuantos)
            y = el_mundo(x) + azar.normal(0, 0.2, cuantos)
            sola = ondas(x_examen) @ ajustar(x, y)
            residual = respuesta_residual(las_reglas(x_examen), ondas(x_examen) @ ajustar(x, residuo(y, las_reglas(x))))
            falla["sola"].append(np.abs(sola - el_mundo(x_examen)).mean())
            falla["residual"].append(np.abs(residual - el_mundo(x_examen)).mean())
        manual = np.abs(las_reglas(x_examen) - el_mundo(x_examen)).mean()
        tabla.append((cuantos, np.median(falla["sola"]), np.median(falla["residual"])))
        print(f"{cuantos:>8} {con_coma(manual, 2):>14} {con_coma(tabla[-1][1], 2):>13} {con_coma(tabla[-1][2], 2):>19}")
    tabla = np.array(tabla)
    plt.figure(figsize=(7, 3.2))
    plt.plot(tabla[:, 0], tabla[:, 1], "o-", color=ROJO, linewidth=3, label="red sola")
    plt.plot(tabla[:, 0], tabla[:, 2], "o-", color=VERDE, linewidth=3, label="manual más red")
    plt.axhline(manual, color=GRIS, linestyle="--", label="el manual solo")
    plt.xlabel("ejemplos que ha visto")
    plt.ylabel("error medio (grados)")
    plt.yscale("log")
    plt.yticks([0.1, 1, 10], ["0,1", "1", "10"])
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return regla + red'''],
    "`regla + red`.",
    """Con 3 ejemplos, la red sola falla más del doble que el manual. Ha tirado a la basura lo que ya sabíamos. La residual, en cambio, **nunca** queda peor que el manual, y con tres ejemplos ya lo mejora un poco.

El motivo es el freno. Cuando no tiene datos, una red frenada contesta **cero**. Para la red sola, cero es una temperatura de 0 grados: un disparate. Para la residual, cero significa «haz lo que diga el manual». No saber le sale barato.

Y mira la última fila. Con 40 ejemplos ya casi da igual. Si tienes datos de sobra, las reglas importan poco. El problema es que en robótica casi nunca sobran: cada dato es una pieza que hay que coger.""",
    titulo="Una suma"), md('''
**Buen sitio para parar.**
'''), md('''
## 4. Saber cuánto, o saber solo si

Hasta aquí la red veía **cuánto** fallaba: 1,3 grados de más, 0,4 de menos. Con eso, los mínimos cuadrados van derechos.

En P8.6 no teníamos eso. Nadie le decía «ladéate 12 grados». Solo veía si la pieza había salido bien, y tenía que **probar**. ¿Cuánto más cuesta?

Hagamos el mismo juego de dos maneras. Hay cinco números secretos. A uno le dicen en cada intento cuánto le falta en cada número. Al otro, solo lo lejos que está, en total.
'''), *turno('''
El primero sabe cuánto le falta en cada número, así que lo corrige casi todo de golpe: `creo + 0.5 * falta`.
''', '''def corregir_sabiendo(creo, falta):
    return ...

comprueba(numeros(respuesta_de(corregir_sabiendo, np.array([0.0, 4.0]), np.array([2.0, -2.0]))) if hecho(corregir_sabiendo, 0.0, 2.0) else Ellipsis, [1.0, 3.0])
listo_3 = listo_2 and hecho(corregir_sabiendo, 0.0, 2.0)

def jugar_sabiendo(secreto):
    creo, intentos = np.zeros(len(secreto)), 0
    while np.linalg.norm(secreto - creo) > 0.1:
        creo, intentos = corregir_sabiendo(creo, secreto - creo), intentos + 1
    return intentos

def jugar_probando(secreto, azar):
    """Solo sabe si se ha acercado o no. Prueba un paso al azar; si mejora, se lo queda."""
    creo, intentos, paso = np.zeros(len(secreto)), 0, 0.5
    lejos = np.linalg.norm(secreto - creo)
    while lejos > 0.1:
        prueba, intentos = creo + paso * azar.normal(size=len(secreto)), intentos + 1
        ahora = np.linalg.norm(secreto - prueba)
        paso = paso * (1.25 if ahora < lejos else 0.94)      # si acierta se atreve más; si falla, menos
        if ahora < lejos:
            creo, lejos = prueba, ahora
    return intentos

if listo_3:
    print("números secretos     sabe cuánto     solo sabe si mejora")
    for cuantos in [1, 5, 20, 100]:
        azar = np.random.default_rng(0)
        juegos = [azar.normal(size=cuantos) for vez in range(20)]
        print(f"{cuantos:>12} {round(np.median([jugar_sabiendo(secreto) for secreto in juegos])):>16} intentos {round(np.median([jugar_probando(secreto, azar) for secreto in juegos])):>12} intentos")''', [
    '''    return creo + 0.5 * falta'''],
    "`creo + 0.5 * falta`.",
    """Con un número, 3 intentos contra 6. Con cinco, 5 intentos contra unos 100. Con cien números, 7 contra 2.500.

Fíjate en cómo crecen. A quien le dicen **cuánto**, le da casi igual que haya 5 números o 100: los corrige todos a la vez. Quien solo sabe si mejora necesita más intentos cuantos más números haya.

La red de P8.6 estaba en el segundo grupo: solo sabía si la pieza había salido bien. Por eso necesitó casi mil intentos para 20 pesos.""",
    titulo="Le dicen cuánto"), md('''
> **Para recordar:** cuando puedas medir **cuánto** te has equivocado, hazlo. Probar a ciegas es el último recurso, y cuantos menos números haya que buscar, mejor. Por eso la red de P8.6 tenía 20 pesos y no 20.000.

## 5. El tope

En P8.6 la red no podía corregir más de 30 milímetros. ¿Para qué ese tope? La red ha practicado con el mando entre 0 y 10. Imagina que un día alguien lo pone en 14, o que el sensor se estropea y le llega un 30. La red nunca ha visto nada así. ¿Qué contesta? Lo que le salga.

Aquí la red usa como rasgos x, x², x³… hasta x multiplicada por sí misma siete veces. Dentro de lo que ha practicado, va muy bien.
'''), *turno('''
Recorta lo que diga la red para que quede entre `-tope` y `tope`: `np.clip(red, -tope, tope)`.
''', '''def con_tope(red, tope):
    return ...

comprueba([limpio(respuesta_de(con_tope, r, 3.0)) for r in [1.0, 50.0, -50.0]] if hecho(con_tope, 1.0, 3.0) else Ellipsis, [1.0, 3.0, -3.0])
listo_4 = listo_3 and hecho(con_tope, 1.0, 3.0)
if listo_4:
    azar = np.random.default_rng(0)
    x = azar.uniform(0, 10, 40)
    potencias = lambda x: (np.atleast_1d(x)[:, None] / 10) ** np.arange(8)
    pesos = np.linalg.lstsq(potencias(x), residuo(el_mundo(x), las_reglas(x)) + azar.normal(0, 0.2, 40), rcond=None)[0]
    print("mando     de verdad     manual     manual más red     con tope de 3")
    for sitio in [4.0, 9.0, 11.0, 14.0, 30.0]:
        red = (potencias(sitio) @ pesos)[0]
        print(f"{round(sitio):>5} {con_coma(el_mundo(sitio)):>13} {con_coma(las_reglas(sitio)):>10} {con_coma(las_reglas(sitio) + red):>18} {con_coma(las_reglas(sitio) + con_tope(red, 3.0)):>17}")''', [
    '''    return np.clip(red, -tope, tope)'''],
    "`np.clip(red, -tope, tope)`.",
    """Entre 0 y 10, el tope no hace nada: la red corrige poco, y corrige bien. En 11, la red ya falla por 12 grados. En 14 dice **954 grados bajo cero**, un frío que no existe en ningún sitio. Y en 30, más de dos millones.

Con el tope, en 14 y en 30 contesta el manual, 3 grados arriba o abajo. No acierta, pero nadie se quema.

> **Para recordar:** una red no avisa cuando le preguntan algo que no ha practicado. Contesta igual de segura. El tope no la hace más lista: hace que sus errores sean pequeños.""",
    titulo="Hasta aquí"), md('''
## 6. Cuando las reglas estorban

No siempre salen gratis. Imagina que el manual es de **otro horno**, y dice justo lo contrario de lo que pasa. La red residual tiene que aprender dos cosas: a deshacer el manual, y luego lo de verdad.
'''), *turno('''
¿Merece la pena una regla? Compárala con no tener ninguna: si lo que falla la regla es menor que lo que falla decir siempre la media, sí. `falla_regla < falla_media`.
''', '''def merece_la_pena(falla_regla, falla_media):
    return ...

comprueba([bool(respuesta_de(merece_la_pena, *q)) for q in [(1.0, 5.0), (8.0, 5.0)]] if hecho(merece_la_pena, 1.0, 5.0) else Ellipsis, [True, False])
listo = listo_4 and hecho(merece_la_pena, 1.0, 5.0)
if listo:
    x_examen = np.linspace(0, 10, 200)
    falla_media = np.abs(el_mundo(x_examen) - el_mundo(x_examen).mean()).mean()
    print("manual            falla él solo     ¿merece la pena?     con 5 ejemplos: red sola     manual más red")
    for nombre, manual in [("el suyo", las_reglas), ("de uno parecido", lambda x: 1.6 * x + 8), ("de otro horno", lambda x: 25 - 2.0 * x)]:
        falla_regla, sola, residual = np.abs(manual(x_examen) - el_mundo(x_examen)).mean(), [], []
        for semilla in range(200):
            azar = np.random.default_rng(semilla)
            x = azar.uniform(0, 10, 5)
            y = el_mundo(x) + azar.normal(0, 0.2, 5)
            sola.append(np.abs(ondas(x_examen) @ ajustar(x, y) - el_mundo(x_examen)).mean())
            residual.append(np.abs(manual(x_examen) + ondas(x_examen) @ ajustar(x, y - manual(x)) - el_mundo(x_examen)).mean())
        print(f"{nombre:<17} {con_coma(falla_regla, 2):>13} {'sí' if merece_la_pena(falla_regla, falla_media) else 'no':>20} {con_coma(np.median(sola), 2):>28} {con_coma(np.median(residual), 2):>18}")''', [
    '''    return falla_regla < falla_media'''],
    "`falla_regla < falla_media`.",
    """Con el manual de un horno **parecido**, sigue ganando la residual. No hace falta que la regla sea buena: basta con que sea mejor que nada. Con el de **otro** horno, la residual falla el triple que la red sola. Le han dado un problema más difícil que el de verdad.

> **Para recordar:** una regla ayuda si deja un residuo más pequeño que el problema. Se mide antes de ponerse a aprender, y cuesta un minuto.""",
    titulo="¿Merece la pena?"), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Empezar la red residual con pesos al azar | El primer día estropea lo que ya iba bien | A cero |
| Darle a la red todo el poder | Un número raro, y barbaridad | Un tope |
| Hacer una regla «casi buena» y no mirar si ayuda | Puede estorbar | Compárala con no tenerla |
| Usar refuerzo cuando podías medir el error | Miles de intentos para nada | Si sabes cuánto, mínimos cuadrados |

## 8. Qué está simplificado

- **La red de P8.6 no tiene capa escondida.** Le bastaba con sumas y productos. Si la corrección tuviera curvas, haría falta una como las de C3.6.
- **Aquí la red corrige una vez, antes de moverse.** Muchas políticas residuales corrigen en cada instante, mirando. Es la idea de P7.7 encima de la de hoy.
- **Las reglas también pueden aprenderse.** En la etapa 10, lo de debajo no será un programa escrito, sino una red que ha aprendido imitando. Y encima se pondrá otra que la mejore.

## 9. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Residuo | Lo que pasa, menos lo que decía la regla |
| Conocimiento previo | Lo que traes sabido antes de ver el primer ejemplo |
| Señal de error | Saber cuánto te has equivocado, y hacia dónde |
| Señal de premio | Saber solo si ha salido bien o mal |

## 10. Fin de la etapa 8

Mira lo que sabe hacer ya. Tiene un brazo, y sabe hasta dónde llega. Va por donde quiere sin latigazos, rodea lo que hay en medio y se acuerda del camino. Sabe lo que pesa su cuerpo y lo que lleva en la mano. Trabaja en cadena, y cuando algo cambia, aprende la diferencia.

**Sigue en la etapa 9**: el mundo está lleno de cosas que solo se mueven de una manera. Cajones, palancas, tapas y tornillos.
''')]
