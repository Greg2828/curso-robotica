"""El cuaderno C7.6: dos ojos, la distancia, el ángulo de una mancha y lo simétrico. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def mancha(largo, ancho, grados, cuantos=400, semilla=0):
    """Puntos al azar dentro de un rectángulo girado, vistos desde arriba."""
    dentro = np.random.default_rng(semilla).uniform(-0.5, 0.5, (cuantos, 2)) * [largo, ancho]
    c, s = np.cos(np.radians(grados)), np.sin(np.radians(grados))
    return dentro @ np.array([[c, s], [-s, c]])

FORMAS = {"una flecha": [[0, 40], [-20, 0], [-8, 0], [-8, -40], [8, -40], [8, 0], [20, 0]],
          "una barra": [[-10, -40], [10, -40], [10, 40], [-10, 40]],
          "un cuadrado": [[-25, -25], [25, -25], [25, 25], [-25, 25]],
          "un disco": [[30 * np.cos(a), 30 * np.sin(a)] for a in np.linspace(0, 2 * np.pi, 60, endpoint=False)]}

print("Taller listo.")
'''

C = [md(r'''
# C7.6 · Dos ojos y una duda

**Etapa 7, coge y deja. Cuaderno de ciencia.** Acompaña a P7.6.

## Qué vas a entender hoy

En P7.6 la mano estrenó un ojo que ve distancias. Pareció magia. Hoy lo vas a construir.

1. Cómo saben la distancia **dos ojos**, y por qué de lejos se equivocan tanto.
2. Cómo se saca el giro de una mancha **sin ninguna red**, y cuándo no basta.
3. Por qué hay preguntas que no tienen respuesta, y qué contesta una red si se las haces.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Cómo mediste la distancia sin saber el foco?", "Moviéndote un trozo conocido y mirando otra vez (C7.5)."),
    ("¿Cuántos píxeles ocupa algo, según lo lejos que esté?", "`foco * ancho / distancia` (C7.5)."),
    ("Si una red se entrena para fallar poco al cuadrado, ¿qué contesta cuando hay varias respuestas buenas?", "La media de todas. Le pasó en P4.2, cuando no podía saber cuál era."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. Dos ojos

Pon un dedo delante de la nariz. Guiña un ojo y luego el otro. El dedo **salta** de un sitio a otro, y la pared del fondo casi no. Lo que salta se llama **disparidad**, y se mide en píxeles.

Es el truco del paso atrás de C7.5, pero de lado y sin moverse: los dos ojos ya están separados. Esa separación se llama **base**. En las personas son unos 65 mm.

$$\text{distancia} = \frac{\text{foco} \cdot \text{base}}{\text{disparidad}}$$
'''), *turno('''
Escríbela: `foco * base / disparidad`.
''', '''def distancia_con_dos_ojos(foco, base, disparidad):
    return ...

comprueba(limpio(respuesta_de(distancia_con_dos_ojos, 600.0, 50.0, 100.0)), 300.0)
listo_1 = hecho(distancia_con_dos_ojos, 600.0, 50.0, 100.0)
if listo_1:
    print("Una cámara de dos ojos separados 50 mm, con foco 600:")
    for salta in [100, 60, 30, 10, 5]:
        print(f"   si salta {salta:>3} píxeles, está a {round(distancia_con_dos_ojos(600, 50, salta))} mm")''', [
    '''    return foco * base / disparidad'''],
    "`foco * base / disparidad`.",
    "Cuanto más salta, más cerca está. Mira el final de la lista: de 10 píxeles a 5, la distancia pasa de 3 a 6 **metros**. Allí, equivocarse en un píxel es equivocarse en un montón.",
    titulo="Lo que salta"), md(r'''
## 3. De cerca, bien; de lejos, mal

¿Cuánto se equivoca? Si el ojo se confunde un poco al medir el salto, el fallo en la distancia crece con el **cuadrado** de lo lejos que esté:

$$\text{fallo} = \frac{\text{distancia}^2 \cdot \text{fallo en píxeles}}{\text{foco} \cdot \text{base}}$$

El doble de lejos, cuatro veces más fallo.
'''), *turno('''
En Python: `distancia**2 * fallo_pixeles / (foco * base)`.
''', '''def fallo_en_distancia(distancia, fallo_pixeles, foco, base):
    return ...

comprueba(limpio(respuesta_de(fallo_en_distancia, 300.0, 0.1, 600.0, 50.0)), 0.3)
listo_2 = listo_1 and hecho(fallo_en_distancia, 300.0, 0.1, 600.0, 50.0)
if listo_2:
    lejos = np.arange(100, 3001)
    plt.figure(figsize=(7, 3))
    for base, color, nombre in [(50, AZUL, "ojos separados 50 mm"), (200, VERDE, "separados 200 mm")]:
        plt.plot(lejos, fallo_en_distancia(lejos, 0.1, 600, base), color=color, label=nombre)
    plt.xlabel("distancia (mm)")
    plt.ylabel("mm de fallo")
    plt.legend()
    plt.show()
    for distancia in [250, 1000, 3000]:
        print(f"A {distancia} mm, con una décima de píxel de error, falla {con_coma(fallo_en_distancia(distancia, 0.1, 600, 50))} mm")''', [
    '''    return distancia**2 * fallo_pixeles / (foco * base)'''],
    "`distancia**2 * fallo_pixeles / (foco * base)`.",
    "A un palmo, el fallo es de dos décimas de milímetro. A tres metros, de tres **centímetros**. ¿Y por qué no separar mucho los ojos, si con 200 mm falla cuatro veces menos? Porque de cerca cada ojo vería una cosa distinta, y no habría nada que comparar. Prueba a mirarte la punta de la nariz.",
    titulo="El cuadrado de la distancia"), md('''
> **Para recordar:** en una célula de robot, la cámara de profundidad se elige por la distancia. No hay una «buena»: hay una buena **a cuarenta centímetros** y otra buena a dos metros.

**Buen sitio para parar.**
'''), md(r'''
## 4. El giro de una mancha, sin red

Antes de poner una red, siempre hay que preguntarse si basta una cuenta. Una barra es larga en una dirección y corta en la otra. ¿Hacia dónde es larga? Lo dice la **covarianza**, una tabla de cuatro casillas que NumPy hace con `np.cov`:

- **cxx**: cuánto se esparcen los puntos de izquierda a derecha.
- **cyy**: cuánto se esparcen de abajo arriba.
- **cxy** (está dos veces): si van juntos. Es positiva si los de la derecha suelen estar también arriba, negativa si suelen estar abajo, y cero si da lo mismo.

El ángulo sale de ahí:

$$\text{giro} = \tfrac{1}{2}\,\text{atan2}(2 \cdot c_{xy},\; c_{xx} - c_{yy})$$
'''), *turno('''
`c` es la tabla de covarianza: `c[0, 1]` es cxy, `c[0, 0]` es cxx y `c[1, 1]` es cyy. En grados: `np.degrees(np.arctan2(2 * c[0, 1], c[0, 0] - c[1, 1])) / 2`.
''', '''def giro_de_la_mancha(c):
    return ...

prueba = np.array([[1.0, 1.0], [1.0, 1.0]])
comprueba(limpio(respuesta_de(giro_de_la_mancha, prueba)), 45.0)
listo_3 = listo_2 and hecho(giro_de_la_mancha, prueba)
if listo_3:
    fig, cuadros = plt.subplots(1, 4, figsize=(12, 3))
    for cuadro, (largo, ancho, grados) in zip(cuadros, [(80, 24, 30), (80, 24, -60), (80, 24, 210), (50, 50, 30)]):
        puntos = mancha(largo, ancho, grados)
        sale = giro_de_la_mancha(np.cov(puntos.T))
        cuadro.plot(*puntos.T, ".", color=AZUL, markersize=2)
        flecha = 45 * np.array([np.cos(np.radians(sale)), np.sin(np.radians(sale))])
        cuadro.plot([-flecha[0], flecha[0]], [-flecha[1], flecha[1]], color=ROJO)
        cuadro.set_title(f"girada {grados}. Dice {round(sale)}", fontsize=9)
        cuadro.set_aspect("equal")
        cuadro.set_xlim(-55, 55)
        cuadro.set_ylim(-55, 55)
    plt.show()''', [
    '''    return np.degrees(np.arctan2(2 * c[0, 1], c[0, 0] - c[1, 1])) / 2'''],
    "`np.degrees(np.arctan2(2 * c[0, 1], c[0, 0] - c[1, 1])) / 2`.",
    "Con las dos primeras acierta, con un par de grados de más o de menos porque son puntos al azar. La tercera está girada 210 y dice 28, que es 180 menos: ve hacia dónde es **larga**, pero no cuál es la cabeza y cuál la cola. Y con el cuadrado dice cualquier cosa. No hay lado largo, y la cuenta se agarra a la casualidad de unos puntos. Lo malo es que lo dice igual de **tranquila** que las otras. Con una L, esta cuenta no basta. Por eso en P7.6 hizo falta una red.",
    titulo="Hacia dónde es larga"), md(r'''
## 5. Lo simétrico

Gira un cuadrado 90 grados y nadie notará nada. Un cuadrado se ve igual en **4** posturas de cada vuelta. Una barra, en 2. Un disco, en todas. Una flecha, en ninguna: cada postura es distinta.

Para medir el fallo hay que contarlo. Si la vuelta se repite `veces`, el fallo más grande que puedes tener es media de esas vueltas pequeñas.
'''), *turno('''
Es el camino corto de P7.6, con una vuelta de `360 / veces`. Con `vuelta` ya hecha: `(cree - es + vuelta / 2) % vuelta - vuelta / 2`.
''', '''def fallo_con_simetria(cree, es, veces):
    vuelta = 360 / veces
    return ...

comprueba(limpio(respuesta_de(fallo_con_simetria, 95.0, 0.0, 4)), 5.0)
listo_4 = listo_3 and hecho(fallo_con_simetria, 95.0, 0.0, 4)
if listo_4:
    print("Crees que está a 185 grados, y está a 0. ¿Cuánto fallas?")
    for nombre, veces in [("una flecha", 1), ("una barra", 2), ("un cuadrado", 4), ("una tuerca", 6)]:
        print(f"   si es {nombre:<12} {con_coma(abs(fallo_con_simetria(185, 0, veces)), 0):>4} grados")''', [
    '''    return (cree - es + vuelta / 2) % vuelta - vuelta / 2'''],
    "`(cree - es + vuelta / 2) % vuelta - vuelta / 2`.",
    "El mismo error es un desastre con una flecha y casi nada con una barra. Antes de decir que un sistema de visión falla, pregunta **qué pieza** es. Una tuerca girada 60 grados no está mal colocada.",
    titulo="Cuántas veces se repite"), md(r'''
## 6. ¿Qué contesta una red si no hay respuesta?

A la red le enseñaste el taco cuadrado mil veces. Unas, la mano apuntó «0 grados»; otras, con la **misma** foto, «90», «180» o «270». Una red que aprende por mínimos cuadrados contesta la media. ¿Y cuál es la media de cuatro flechas que apuntan cada una a un lado?
'''), *turno('''
`flechas` tiene una por fila. La media de todas, columna a columna, es `flechas.mean(axis=0)`.
''', '''def flecha_media(flechas):
    return ...

prueba = np.array([[1.0, 0.0], [0.0, 1.0]])
comprueba(numeros(respuesta_de(flecha_media, prueba)) if hecho(flecha_media, prueba) else Ellipsis, [0.5, 0.5])
listo = listo_4 and hecho(flecha_media, prueba)
if listo:
    fig, cuadros = plt.subplots(1, 4, figsize=(12, 3))
    for cuadro, (nombre, borde), giros in zip(cuadros, FORMAS.items(), [[0], [0, 180], [0, 90, 180, 270], np.arange(0, 360, 15)]):
        borde = np.array(borde + borde[:1], float) / 60
        cuadro.fill(*borde.T, color=GRIS, alpha=0.3)
        flechas = np.array([[np.sin(np.radians(g)), np.cos(np.radians(g))] for g in giros])
        for f in flechas:
            cuadro.plot([0, f[0]], [0, f[1]], color=AZUL, linewidth=1)
        media = flecha_media(flechas)
        cuadro.plot([0, media[0]], [0, media[1]], color=ROJO, linewidth=4)
        cuadro.plot(*media, "o", color=ROJO)
        cuadro.set_title(f"{nombre}: la media mide {con_coma(np.hypot(*media), 1)}", fontsize=9)
        cuadro.set_aspect("equal")
        cuadro.axis("off")
    plt.show()''', [
    '''    return flechas.mean(axis=0)'''],
    "`flechas.mean(axis=0)`.",
    "Es el centro. La flecha roja se queda en **nada**. Con la pieza que no se repite, mide 1. Con las demás, las flechas tiran cada una de su lado y se anulan. Es justo lo que viste en P7.6 con el taco. La red no se había roto: había hecho la única media posible.",
    titulo="La media de las flechas"), md('''
> **Para recordar:** una red que no puede saber no se calla. Contesta la media. Si miras solo el ángulo, parece una respuesta como otra cualquiera. Si miras lo **larga** que es la flecha, te está diciendo cuánto se la cree.

## 7. Y la cámara, ¿qué pinta aquí?

Un ojo solo no ve distancias, pero la mano lleva el suyo **encima** y puede moverlo. Una foto, un paso al lado de 5 centímetros, y otra foto: ya tiene dos ojos. Y puede elegir la base que le convenga, pequeña de cerca y grande de lejos. Tú también lo haces. Cuando dudas de si vas a encestar un papel, mueves la cabeza.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Elegir la cámara por sus megapíxeles | Buena foto y mala distancia | Mira la base, y a qué distancia vas a trabajar |
| Pedir el giro de una pieza redonda | Un número al azar, muy convencido | Si es simétrica, no lo pidas |
| Promediar ángulos en grados | La media de 359 y 1 sale 180 | Promedia flechas |
| Fiarse de la profundidad en metal brillante o cristal | Agujeros, o distancias inventadas | Otra luz, otro ángulo, u otro tipo de cámara |

## 9. Qué está simplificado

- **Encontrar la pareja.** Para medir el salto hay que saber qué píxel de un ojo es el mismo que en el otro. En una pared lisa no hay manera. Por eso muchas cámaras proyectan un dibujo de puntos invisibles.
- **Hay otros trucos.** Algunas cámaras miden lo que tarda la luz en ir y volver. No necesitan dos ojos, pero de cerca aciertan menos.
- **En nuestro simulador la distancia es casi perfecta**, y le hemos puesto un milímetro de error a mano. Las de verdad fallan más en los bordes de las piezas, que es justo donde más falta hace.
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Disparidad | Los píxeles que salta una cosa de un ojo al otro |
| Base | La separación entre los dos ojos |
| Visión estéreo | Sacar distancias de dos ojos |
| Covarianza | La tabla que dice cuánto se esparcen los puntos en cada dirección, y si las dos van juntas |
| Simetría | Que algo se vea igual después de girarlo |

**Sigue en P7.7**: una red que lo sabe todo enseña a otra que solo ve y toca.
''')]
