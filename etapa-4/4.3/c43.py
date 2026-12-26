"""El cuaderno C4.3: mínimos cuadrados con pesos, información que se suma y testigos que mienten. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno ---
montar_ojo()
AZAR = np.random.default_rng(0)

def tabla_del_ojo(punto):
    """Cuántos píxeles se mueve en la foto un punto cuando avanza un milímetro en cada dirección: dos filas y tres columnas."""
    return np.column_stack([a_pixel(punto + 0.5 * np.eye(3)[k]) - a_pixel(punto - 0.5 * np.eye(3)[k]) for k in range(3)])

print("Taller listo.")
'''

C = [md(r'''
# C4.3 · Testigos

**Etapa 4, se toca. Cuaderno de ciencia.** Acompaña a P4.3.

## Qué vas a entender hoy

En P4.3 dividiste cada desacuerdo entre la duda de quien lo decía, y todo cuadró. Hoy verás por qué eso es exactamente lo correcto, y hasta dónde llega.

1. Dividir entre la duda **es** la mezcla de Ana y Blas de C4.2.
2. Los testigos no saben todos de lo mismo: la **información** se suma.
3. Qué hacer con un testigo que se vuelve loco de vez en cuando.
4. Y con uno que miente siempre.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es buen sitio para parar.
'''), recuerda([
    ("Ana dice 60 y duda 4. Blas dice 70 y duda 8. ¿Qué dicen juntos?", "62: a Blas se le hace caso en una quinta parte (C4.2)."),
    ("¿Por qué el ojo no sabe a qué distancia está algo?", "Porque todos los puntos de una misma línea recta que sale del ojo caen en el mismo píxel (C2.4)."),
    ("¿Cómo se calcula la duda de varios mandos a la vez?", "Con la diagonal de la inversa de `tabla.T @ tabla` (C3.9)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + CORRECTOR + EXTRA, True), md(r'''
## 2. Una cuesta con dos dueños

Olvida la fórmula de C4.2 y empecemos de otra manera. Digo que pesa `x`. ¿Cuánto **disgusto** les doy a Ana y a Blas? Cada uno se enfada según lo lejos que estoy de lo suyo, contado en **veces su duda**, y al cuadrado:

$$\text{disgusto}(x) = \left(\frac{x-60}{4}\right)^2 + \left(\frac{x-70}{8}\right)^2$$

Alejarme 4 gramos de Ana es serio. Alejarme 4 de Blas le da casi igual, porque él tampoco está muy seguro.
'''), *turno('''
Escribe el disgusto total: recorre las opiniones y sus dudas, y suma `((x - opinion) / duda) ** 2`.
''', '''def disgusto(x, opiniones, dudas):
    total = 0
    for opinion, duda in zip(opiniones, dudas):
        enfado = ...
        if enfado is ...: return ...
        total = total + enfado
    return total

comprueba(limpio(respuesta_de(disgusto, 64.0, [60, 70], [4, 6])), 2.0)
if hecho(disgusto, 1.0, [1], [1]):
    x = np.linspace(50, 80, 3001)
    plt.figure(figsize=(7, 3.2))
    plt.plot(x, disgusto(x, [60], [4]), color=AZUL, label="Ana")
    plt.plot(x, disgusto(x, [70], [8]), color=VERDE, label="Blas")
    los_dos = disgusto(x, [60, 70], [4, 8])
    plt.plot(x, los_dos, color=ROJO, linewidth=2, label="los dos")
    plt.plot(x[los_dos.argmin()], los_dos.min(), "o", color=ROJO, markersize=9)
    plt.ylim(0, 12)
    plt.xlabel("lo que digo yo (gramos)")
    plt.ylabel("disgusto")
    plt.legend()
    plt.show()
    print("El menor disgusto está en", con_coma(x[los_dos.argmin()]), "gramos")''', [
    '''        enfado = ((x - opinion) / duda) ** 2'''],
    "`((x - opinion) / duda) ** 2`.",
    "En 62. **El mismo número** que daba la fórmula de C4.2. Son dos caminos al mismo sitio: buscar la mezcla que menos tiembla, o buscar la respuesta que menos contradice a todos.",
    titulo="Contentar a los dos"), md('''
La ventaja de este camino es que no pide que los testigos hablen de lo mismo. Uno puede hablar en píxeles y otro en milímetros, y puede haber cuarenta. Sumas sus disgustos y bajas la cuesta. Es lo que hacía `averiguar_golpe` en P4.3, y es lo que hace por dentro el mapa de un coche autónomo.

> **Para recordar:** mínimos cuadrados con pesos: dividir cada desacuerdo entre su duda, y después, lo de siempre.
'''), md('''
## 3. Cada testigo sabe de una cosa

Hay algo más importante que la puntería. El ojo dice de maravilla si el pulgar está más a la izquierda, y es casi ciego para la **distancia**. El tacto es más tosco, pero igual de tosco en todas las direcciones.

Veámoslo con números. ¿Cuántos milímetros duda cada uno sobre el sitio del pulgar, en cada una de tres direcciones?

Lo que sabe un testigo está en su tabla: `tabla.T @ tabla / duda ** 2`. Se llama **información**. Y tiene una propiedad preciosa: si hay dos testigos independientes, sus informaciones **se suman**.
'''), *turno('''
Escribe la información de un testigo, y la duda que deja una información: la raíz de la diagonal de su inversa, `np.sqrt(np.diag(np.linalg.inv(info)))`.
''', '''def informacion(tabla, duda):
    return ...

def dudas_de(info):
    return ...

comprueba(limpio(respuesta_de(informacion, np.array([[1.0, 0.0], [0.0, 2.0]]), 0.5), 1), [[4.0, 0.0], [0.0, 16.0]])
comprueba(numeros(respuesta_de(dudas_de, np.array([[4.0, 0.0], [0.0, 16.0]])), 2), [0.5, 0.25])
if hecho(informacion, np.eye(2), 1) and hecho(dudas_de, np.eye(2)):
    pulgar = np.array([20.0, 0.0, 215.0])                                  # un sitio cualquiera del pulgar, en milímetros
    derecha, arriba, delante = mirar_desde(OJO_SITIO, pulgar / 1000)
    direcciones = np.array([derecha, arriba, delante]).T                   # mirando hacia el pulgar: a la derecha, arriba y hacia el fondo
    ojo = informacion(tabla_del_ojo(pulgar) @ direcciones, 3) + np.eye(3) / 200 ** 2      # (y una pizca: seguro que no está a más de 20 cm)
    tacto = informacion(np.eye(3), 12)
    for nombre, info in [("solo el ojo", ojo), ("solo el tacto", tacto), ("los dos", ojo + tacto)]:
        duda = dudas_de(info)
        print(f"{nombre:<14} duda: {con_coma(duda[0]):>5} mm a los lados | {con_coma(duda[1]):>5} arriba y abajo | {con_coma(duda[2]):>5} hacia el fondo")''', [
    '''    return tabla.T @ tabla / duda ** 2''',
    '''    return np.sqrt(np.diag(np.linalg.inv(info)))'''],
    "Las dos están escritas en el texto de arriba.",
    "El ojo clava dos direcciones y de la tercera no sabe nada. El tacto no destaca en ninguna. Juntos: lo mejor de cada uno. No es que uno sea bueno y otro malo: **saben de cosas distintas**.",
    titulo="Lo que sabe cada uno"), md('''
Por eso fallaba la pregunta de las dos fotos de P4.3: el ojo veía las yemas juntas porque la distancia que las separaba iba **hacia el fondo**.

Y es también la razón de poner **dos** cámaras en un robot, o de moverla: lo que para una es fondo, para la otra es un lado.

> **Para recordar:** al elegir un sensor nuevo no preguntes solo cuánto falla. Pregunta si sabe **lo que los otros no saben**.

**Buen sitio para parar.**
'''), md('''
## 4. El testigo que se vuelve loco

Diez medidas de un hueso que mide 40 milímetros. Nueve son normales. En la décima, el buscador de color confundió una mancha con la yema.
'''), code('''medidas = np.array([40.4, 39.1, 40.9, 39.7, 40.2, 38.8, 41.1, 40.3, 39.5, 95.0])
print("La media dice", con_coma(medidas.mean()), "| sin la loca,", con_coma(medidas[:9].mean()))'''), md(r'''
Una sola medida ha estropeado las otras nueve. Es el precio de los cuadrados (C3.2): el que está a 55 milímetros protesta $55^2$, es decir, 3.025 veces más que quien está a uno.

La solución es de sentido común: escuchar a todos, pero **que nadie grite más de la cuenta**. A partir de cierto límite, el crédito baja:

$$\text{crédito} = \min\left(1,\; \frac{\text{límite}}{|\text{desacuerdo}|}\right)$$
'''), *turno('''
Escribe el crédito de cada medida. `np.maximum(np.abs(desacuerdo), limite)` evita tener que preguntar si se pasa: arriba el límite, y abajo eso.
''', '''def credito(desacuerdo, limite=2.0):
    return ...

comprueba(limpio(respuesta_de(credito, np.array([1.0, -2.0, 8.0]))), [1.0, 1.0, 0.25])
if hecho(credito, np.ones(3)):
    opinion = medidas.mean()
    for vuelta in range(4):
        peso = credito(medidas - opinion)
        opinion = (peso * medidas).sum() / peso.sum()
        print(f"vuelta {vuelta + 1}: dice {con_coma(opinion, 2)} | crédito de la loca: {con_coma(peso[-1], 2)}")''', [
    '''    return limite / np.maximum(np.abs(desacuerdo), limite)'''],
    "`limite / np.maximum(np.abs(desacuerdo), limite)`.",
    "Hacen falta un par de vueltas, porque al principio la loca ha movido tanto la opinión que **todas** parecen lejos. En cuanto la opinión vuelve a su sitio, la loca se queda sola y sin crédito. Se llama estimación **robusta**, y casi ningún robot serio funciona sin ella.",
    titulo="Que nadie grite"), md('''
Acuérdate del chispazo de P4.2: con una sola lectura loca, el filtro se lo creyó todo. Esta es la vacuna.
'''), md('''
## 5. El testigo que miente siempre

Una medida loca se nota porque **está sola**. ¿Y si el ojo está torcido y falla siempre 9 milímetros hacia el mismo lado? No está loco, es coherente. Preguntarle cien veces no sirve de nada (C4.2).

Con **dos** testigos que no se ponen de acuerdo, tampoco hay nada que hacer: uno miente, y no sabes cuál. Hacen falta **tres**. Si dos coinciden y el tercero no…
'''), *turno('''
`dicen` tiene lo que dicen tres testigos: el ojo, el tacto y los sensores. El mentiroso es el que está más lejos de los otros dos.

`lejania` ya tiene, para cada uno, la suma de sus distancias a los demás. Devuelve el nombre del que la tiene mayor. (Recuerda `.argmax()`.)
''', '''TESTIGOS = ["el ojo", "el tacto", "los sensores"]

def el_mentiroso(dicen):
    lejania = np.abs(np.subtract.outer(dicen, dicen)).sum(axis=0)
    return ...

comprueba([respuesta_de(el_mentiroso, np.array(d)) if el_mentiroso(np.ones(3)) is not ... else ... for d in [[50, 41, 40], [40, 41, 52], [39, 60, 41]]], ["el ojo", "los sensores", "el tacto"])
if el_mentiroso(np.ones(3)) is not ...:
    for sesgo in [2, 5, 10, 20]:
        aciertos = 0
        for _ in range(2000):
            culpable = AZAR.integers(3)
            dicen = 40 + AZAR.normal(0, 3, 3)
            dicen[culpable] += sesgo
            aciertos += el_mentiroso(dicen) == TESTIGOS[culpable]
        print(f"Si miente {sesgo:>2} mm y cada uno tiembla 3, lo pilla {con_coma(aciertos / 20, 0)} veces de cada 100")''', [
    '''    return TESTIGOS[int(lejania.argmax())]'''],
    "`TESTIGOS[int(lejania.argmax())]`.",
    "Al azar acertaría 33 de cada 100. Una mentira pequeña se esconde en el temblor; una grande, no. Los aviones llevan **tres** ordenadores de vuelo, o más, por esto mismo: para que voten.",
    titulo="Dos contra uno"), md('''
En P4.3 la votación tenía cuatro testigos: los cuatro dedos. Si solo se quejaba uno, era él. Si se quejaban todos, era el ojo, que es lo único que tenían en común.
'''), md('''
## 6. ¿Lo hacemos así las personas?

En 2002, Marc Ernst y Martin Banks pidieron a varias personas que dijeran el grosor de una barra que podían **ver y tocar** a la vez, con un truco: lo que veían y lo que tocaban no coincidía del todo. Con la imagen nítida, casi todos decían lo que decía el ojo. Al ensuciar la imagen, poco a poco se iban fiando más de la mano. Y la proporción cuadraba con la fórmula de Ana y Blas.

Eso no quiere decir que tengas la fórmula en la cabeza. Quiere decir que, en ese caso, tu cerebro **acaba en el mismo sitio** que la mejor mezcla posible. En otros experimentos la gente se aparta de ella.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Sumar píxeles con milímetros | Manda el que use las unidades más pequeñas | Antes, dividir cada uno entre su duda |
| Inventarse dudas pequeñas | Ese testigo manda sin merecerlo | Medirlas, y tirar por lo alto |
| Contar dos veces al mismo testigo | Parece que hay acuerdo | Dos opiniones que salen del mismo sitio son una |
| Quitar a mano lo que no gusta | Acabas viendo lo que querías ver | Bajar el crédito con una regla, igual para todos |

El segundo pasó de verdad al preparar P4.3. El tacto, sano, variaba unos 5 milímetros. Con esa duda, los dos juntos salían **peor** que el ojo solo. ¿Por qué? Porque sus errores no iban cada uno por su lado: al tocar siempre de la misma manera, fallaba siempre hacia el mismo sitio. Poniéndole una duda de 12, más humilde, todo encajó.

## 8. Qué está simplificado

- **La información del ojo** está calculada en un solo punto. En otros sitios cambia un poco.
- **La votación** supone que solo miente uno. Si mienten dos a la vez, y en lo mismo, ganan.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de la etapa 3.

| Orden | Qué hace |
|---|---|
| `tabla_del_ojo(punto)` | Mueve el punto medio milímetro a cada lado y mira cuántos píxeles cambia |
| `tabla @ direcciones` | La misma tabla, contada en las direcciones del ojo en vez de las del mundo |
| `np.subtract.outer(a, a)` | Todas las restas posibles, cada uno con cada uno |
| `np.maximum(a, b)` | El mayor de los dos, número a número |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Mínimos cuadrados ponderados | Los de siempre, dividiendo cada desacuerdo entre su duda |
| Información | Lo contrario de la duda. La que se suma cuando hay varios testigos |
| Estimación robusta | La que aguanta unas cuantas medidas locas |
| Redundancia | Tener más testigos de los justos, para poder comprobar |

**Sigue en P4.4.** El sensor nota lo que empuja de frente. ¿Y lo que resbala de lado? De eso depende que se te caiga un vaso.
''')]
