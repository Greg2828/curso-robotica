"""El cuaderno C7.5: calibrar. Foco y distancia, el brazo de palanca de un grado, medidas que mienten y la cadena mano-ojo. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def giro_plano(grados):
    """La tabla que gira un punto de la mesa, como en P7.1."""
    c, s = np.cos(np.radians(grados)), np.sin(np.radians(grados))
    return np.array([[c, -s], [s, c]])

print("Taller listo.")
'''

C = [md(r'''
# C7.5 · Calibrar

**Etapa 7, coge y deja. Cuaderno de ciencia.** Acompaña a P7.5.

## Qué vas a entender hoy

En P7.5 la mano acertó en la mesa con unos números que no eran del todo verdad. Hoy vas a ver por qué pasa, y cómo se evita.

1. Por qué el **foco** y la **distancia** se confunden, y cómo separarlos: moviéndose.
2. Por qué un grado torcido hace más daño que un milímetro corrido.
3. Qué hacer con una medida que **miente**.
4. Cómo se calibra un robot en una fábrica, con un tablero que no se mueve.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("Algo que está el doble de lejos, ¿cómo sale en la foto?", "La mitad de grande (P2.4)."),
    ("¿Qué busca la cuenta de mínimos cuadrados?", "Los números que hacen más pequeña la suma de los errores al cuadrado (C3.7)."),
    ("¿Cuál es la mediana?", "La del medio, cuando los pones en fila. Un disparate en una punta no la mueve."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. Dos ojos distintos, la misma foto

El **foco** dice cuánto aumenta un ojo. Con un foco grande, todo sale más grande, como con unos prismáticos. La cuenta la conoces:

$$\text{píxeles} = \frac{\text{foco} \cdot \text{ancho}}{\text{distancia}}$$
'''), *turno('''
Escríbela: `foco * ancho / distancia`.
''', '''def pixeles_de(foco, ancho, distancia):
    return ...

comprueba(limpio(respuesta_de(pixeles_de, 300.0, 50.0, 150.0)), 100.0)
listo_1 = hecho(pixeles_de, 300.0, 50.0, 150.0)
if listo_1:
    print("Una pegatina de 50 mm:")
    for foco, distancia in [(300, 150), (330, 165), (360, 180)]:
        print(f"   foco {foco}, a {distancia} mm: {con_coma(pixeles_de(foco, 50, distancia))} píxeles")
    print("Y otra igual, 100 mm más lejos que la primera:")
    for foco, distancia in [(300, 150), (330, 165), (360, 180)]:
        print(f"   foco {foco}, a {distancia + 100} mm: {con_coma(pixeles_de(foco, 50, distancia + 100))} píxeles")''', [
    '''    return foco * ancho / distancia'''],
    "`foco * ancho / distancia`.",
    "La primera pegatina sale **igual** en los tres casos. Con esa foto sola no hay manera de saber qué ojo tienes. Puedes entrenar una semana y no lo sabrás: la información no está. La segunda, en cambio, ya no sale igual: 60, 62 y 64 píxeles. La diferencia es pequeña, y está ahí porque una cosa está cerca y otra lejos.",
    titulo="Tres ojos y una pegatina"), md(r'''
Es lo que le pasó a la mano. Sus dedos están todos **más o menos** a la misma distancia del ojo. Un foco un poco más largo y un ojo un poco más lejos le daban casi las mismas fotos. No se equivocó: es que no lo podía ver bien.

## 3. Moverse para saber

Hay un truco para medir la distancia **sin saber el foco**. Mira algo. Aléjate un trozo que conozcas, y míralo otra vez. Si se ha encogido mucho, es que estaba cerca. Si apenas cambia, es que estaba lejos: la Luna no encoge aunque des diez pasos atrás.

$$\text{distancia} = \frac{\text{píxeles de lejos} \cdot \text{paso atrás}}{\text{píxeles de cerca} - \text{píxeles de lejos}}$$
'''), *turno('''
`cerca` y `lejos` son los píxeles de las dos fotos, y `paso`, los milímetros que te has alejado: `lejos * paso / (cerca - lejos)`.
''', '''def distancia_moviendose(cerca, lejos, paso):
    return ...

comprueba(limpio(respuesta_de(distancia_moviendose, 100.0, 60.0, 100.0)), 150.0)
listo_2 = listo_1 and hecho(distancia_moviendose, 100.0, 60.0, 100.0)
if listo_2:
    azar = np.random.default_rng(0)
    print("La pegatina está a 150 mm. El ojo mide los píxeles con un error de medio píxel:")
    for paso in [5, 20, 50, 100, 200]:
        cerca = pixeles_de(300, 50, 150) + azar.normal(0, 0.5, 2000)
        lejos = pixeles_de(300, 50, 150 + paso) + azar.normal(0, 0.5, 2000)
        medidas = distancia_moviendose(cerca, lejos, paso)
        print(f"   paso atrás de {paso:>3} mm: casi siempre sale entre {round(np.quantile(medidas, 0.05))} y {round(np.quantile(medidas, 0.95))} mm")''', [
    '''    return lejos * paso / (cerca - lejos)'''],
    "`lejos * paso / (cerca - lejos)`.",
    "Con un pasito de 5 milímetros, la respuesta baila entre 110 y 240: no vale para nada. Con 50, ya se queda entre 142 y 159. La razón está en la resta de abajo. Si `cerca` y `lejos` son casi iguales, restas dos números parecidos, y lo que queda es casi todo **ruido**. Para averiguar algo hay que moverse **bastante**. Fíjate también en que de 100 a 200 ya casi no se gana: lo que manda entonces es el error de la primera foto.",
    titulo="Un paso atrás"), md(r'''
## 4. Un grado o un milímetro

El soporte de la cámara se ha llevado un golpe. ¿Qué es peor, que se haya **corrido** un milímetro o que se haya **torcido** un grado? Si se corre, todo falla un milímetro, esté donde esté. Si se tuerce, depende de lo lejos que mires:

$$\text{fallo} = \text{distancia} \cdot \tan(\text{grados torcido})$$
'''), *turno('''
Escríbelo: `distancia * np.tan(np.radians(grados))`.
''', '''def fallo_por_torcer(distancia, grados):
    return ...

comprueba(limpio(respuesta_de(fallo_por_torcer, 100.0, 45.0)), 100.0)
listo_3 = listo_2 and hecho(fallo_por_torcer, 100.0, 45.0)
if listo_3:
    lejos = np.arange(0, 1001)
    plt.figure(figsize=(7, 3))
    plt.plot(lejos, fallo_por_torcer(lejos, 1.0), color=ROJO, label="torcido 1 grado")
    plt.plot(lejos, fallo_por_torcer(lejos, 0.1), color=AZUL, label="torcido 1 décima de grado")
    plt.plot(lejos, np.full(1001, 1.0), color=GRIS, linestyle="--", label="corrido 1 mm")
    plt.xlabel("distancia a lo que mira (mm)")
    plt.ylabel("mm de fallo")
    plt.legend(fontsize=8)
    plt.show()
    for nombre, distancia in [("la mesa, vista por la mano", 200), ("una caja, desde el techo de la célula", 1000), ("un camión, desde un portón", 5000)]:
        print(f"Un grado, mirando {nombre} ({distancia} mm): {con_coma(fallo_por_torcer(distancia, 1.0))} mm")''', [
    '''    return distancia * np.tan(np.radians(grados))'''],
    "`distancia * np.tan(np.radians(grados))`.",
    "Un grado no se nota a simple vista. A un metro son **17 milímetros**: la pinza cierra al lado de la pieza. Es una de las ventajas de llevar el ojo en la mano. Cuando va a coger, mira de cerca, y los grados casi no cuentan.",
    titulo="El brazo de palanca"), md('''
**Buen sitio para parar.**
'''), md(r'''
## 5. Una medida que miente

Vamos a calibrar algo más sencillo: una regla. Medimos cosas de tamaño conocido, apuntamos sus píxeles y buscamos la recta que pasa de unos a otros. De veinte medidas, dos son un disparate: un brillo que parecía una pegatina.

Los mínimos cuadrados le hacen **mucho** caso al disparate. Como elevan el error al cuadrado, uno que falla diez veces más pesa cien veces más. Hay que echarlo antes. ¿Cómo sabes cuál es, si no sabes la verdad? Porque **no se parece a los demás**.
'''), *turno('''
Quédate con las medidas cuyo error, sin signo, sea menor que cinco veces la **mediana** de los errores: `np.abs(errores) < 5 * np.median(np.abs(errores))`.
''', '''def de_fiar(errores):
    return ...

prueba = np.array([1.0, -1.0, 2.0, -50.0, 1.0])
comprueba([bool(n) for n in de_fiar(prueba)] if hecho(de_fiar, prueba) and np.ndim(respuesta_de(de_fiar, prueba)) == 1 else Ellipsis, [True, True, True, False, True])
listo_4 = listo_3 and hecho(de_fiar, prueba)
if listo_4:
    azar = np.random.default_rng(0)
    pixeles = np.linspace(20, 200, 20)
    milimetros = 0.5 * pixeles + 4 + azar.normal(0, 0.8, 20)
    milimetros[[15, 18]] = [25, 18]                             # las dos que mienten
    con_todas = np.polyfit(pixeles, milimetros, 1)
    vale = np.ones(20, bool)
    for vuelta in range(5):                                     # ajusta, echa a las que no se parecen, y vuelve a ajustar
        recta_ahora = np.polyfit(pixeles[vale], milimetros[vale], 1)
        vale = de_fiar(milimetros - np.polyval(recta_ahora, pixeles))
    plt.figure(figsize=(7, 3.2))
    plt.plot(pixeles[vale], milimetros[vale], "o", color=AZUL, label="se queda")
    plt.plot(pixeles[~vale], milimetros[~vale], "x", color=ROJO, markersize=9, label="la echa")
    plt.plot(pixeles, np.polyval(con_todas, pixeles), color=ROJO, linestyle="--", label="con todas")
    plt.plot(pixeles, np.polyval(recta_ahora, pixeles), color=VERDE, label="sin las que echa")
    plt.xlabel("píxeles")
    plt.ylabel("milímetros")
    plt.legend(fontsize=8)
    plt.show()
    print(f"De verdad son 0,500 mm por píxel. Con todas sale {con_coma(con_todas[0], 3)}. Echando {round(np.sum(~vale))}, {con_coma(recta_ahora[0], 3)}")''', [
    '''    return np.abs(errores) < 5 * np.median(np.abs(errores))'''],
    "`np.abs(errores) < 5 * np.median(np.abs(errores))`.",
    "Con todas, la recta se tuerce hacia abajo por culpa de dos puntos de veinte. Sin ellos, sale lo que tiene que salir. Fíjate en cómo lo hace: ajusta, echa a los que no se parecen, y **vuelve a ajustar**. La primera recta está mal, pero no tanto como para no ver quién desentona.",
    titulo="Echar al mentiroso"), md('''
¿Y por qué la mediana, y no la media? Porque la media ya está **contaminada** por el mentiroso. Es como preguntar a un grupo cuánto mide una mesa: si uno dice «mil kilómetros», la media se va al espacio, y la mediana ni se entera. La usaste en P6.8 por lo mismo.

> **Cuidado.** Echar datos es peligroso. Si echas los que no te gustan hasta que sale lo que querías, no estás midiendo. La regla se decide **antes** de mirar, y siempre se dice cuántos se han echado.
'''), md(r'''
## 6. El tablero que no se mueve

Así se calibra un robot de fábrica. Se pega un tablero en la mesa, en cualquier sitio: **no hace falta saber dónde**. El robot lo mira desde varias posturas. El tablero no se ha movido. Luego, cuando calcules dónde está, tiene que salirte **el mismo sitio** todas las veces. Si te sale en sitios distintos, es que tienes mal el ojo.

La cadena, vista desde arriba, tiene tres eslabones: la mano está en `mano` y girada; el ojo está corrido `ojo` respecto a la mano; y el ojo ve el tablero a `visto`.
'''), *turno('''
`giro` es la tabla que gira. Dentro de la mano se suman el ojo y lo que ve. Después se gira todo y se suma el sitio de la mano: `mano + giro @ (ojo + visto)`.
''', '''def donde_sale(mano, giro, ojo, visto):
    return ...

prueba = np.array([100.0, 0.0]), giro_plano(90), np.array([10.0, 0.0]), np.array([0.0, 5.0])
comprueba(numeros(respuesta_de(donde_sale, *prueba)) if hecho(donde_sale, *prueba) else Ellipsis, [95.0, 10.0])
listo = listo_4 and hecho(donde_sale, *prueba)
if listo:
    azar = np.random.default_rng(1)
    TABLERO, OJO_SECRETO = np.array([40.0, -25.0]), np.array([35.0, 12.0])
    manos = azar.uniform(-100, 100, (12, 2))
    casos = {"girando la mano": azar.uniform(-60, 60, 12), "sin girarla nunca": np.zeros(12)}
    fig, cuadros = plt.subplots(1, 2, figsize=(10, 4), sharex=True, sharey=True)
    for cuadro, (nombre, grados) in zip(cuadros, casos.items()):
        vistos = [giro_plano(g).T @ (TABLERO - m) - OJO_SECRETO for m, g in zip(manos, grados)]
        for ojo, color, dice in [(np.array([0.0, 0.0]), ROJO, "ojo mal"), (np.array([25.0, 8.0]), AZUL, "ojo casi bien"), (OJO_SECRETO, VERDE, "ojo bien")]:
            salen = np.array([donde_sale(m, giro_plano(g), ojo, v) for m, g, v in zip(manos, grados, vistos)])
            cuadro.plot(*salen.T, "o", color=color, alpha=0.6, label=f"{dice}: se esparce {con_coma(salen.std(axis=0).max())} mm")
        cuadro.plot(*TABLERO, "+", color="black", markersize=14)
        cuadro.set_title("El tablero, " + nombre, fontsize=10)
        cuadro.set_aspect("equal")
        cuadro.legend(fontsize=7)
    plt.show()''', [
    '''    return mano + giro @ (ojo + visto)'''],
    "`mano + giro @ (ojo + visto)`.",
    "A la izquierda, la mano gira de una postura a otra. Con el ojo mal, el tablero parece estar en doce sitios. Con el ojo bien, los doce caen en la cruz. **Sin saber dónde está el tablero**, ya sabes cuál es el ojo bueno: el que lo amontona. A la derecha, la mano se mueve pero no gira nunca, y salen amontonados **los tres**. El rojo está a tres centímetros y medio de la verdad, y parece perfecto. Es el fallo más caro de este oficio.",
    titulo="La cadena"), md('''
> **Para recordar:** calibrar no es hacer muchas medidas, sino medidas **distintas**. Acércate, aléjate y gira. Lo que no cambias no lo puedes averiguar.

## 7. Y la cámara, ¿qué pinta aquí?

Hoy la cámara **es** el tema. Pero fíjate en lo que hizo la mano en P7.5: no tuvo tablero. Usó sus dedos, que se mueven, giran, se acercan y se alejan. Su cuerpo es el tablero, y lo lleva siempre encima. Puede calibrarse cada mañana, o en cuanto note que falla.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Calibrar siempre desde la misma postura | El error baja a casi nada, y en la mesa falla | Posturas muy distintas, y con giros |
| Fiarse del error en píxeles | Mide lo bien que encajan **esas** fotos | Compruébalo con fotos que no hayas usado |
| Calibrar una vez y olvidarse | Un golpe, y todo se va | Un punto fijo que mirar cada mañana |
| Medir en frío | El metal crece con el calor, y la cámara también | Déjala encendida media hora antes |

## 9. Qué está simplificado

- **La lente no deforma.** Las de verdad curvan un poco las rectas, sobre todo en los bordes. Son otros cuatro o cinco números que averiguar, con la misma cuenta.
- **El centro de la foto es el centro del ojo.** En una cámara real se desvía unos píxeles.
- **El cuerpo se conoce perfecto.** Si los motores mienten medio grado, ese error se le achaca al ojo. En una fábrica se calibran las dos cosas a la vez.
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Foco (distancia focal) | Cuánto aumenta un ojo. Se mide en píxeles |
| Medida atípica (*outlier*) | La que no se parece a las demás, casi siempre porque algo salió mal |
| Ajuste robusto | El que no se deja engañar por unas pocas medidas malas |
| Calibración mano-ojo | Averiguar el eslabón que une la mano y la cámara |

**Sigue en P7.6**: encontrar un objeto y saber cómo está girado.
''')]
