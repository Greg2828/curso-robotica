"""El cuaderno C9.5: por qué lo que ya sabes ahorra lecciones: el punto de salida, lo que la lección no dice, el mal consejo y congelar. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def distancia(una, otra):
    """Lo lejos que están dos redes: la distancia entre sus listas de números (C3.6)."""
    return np.linalg.norm(np.asarray(una) - np.asarray(otra))

print("Taller listo.")
'''

C = [md(r'''
# C9.5 · Salir desde más cerca

**Etapa 9, usa mecanismos. Cuaderno de ciencia.** Acompaña a P9.5.

## Qué vas a entender hoy

En P9.5, la red que ya sabía aprendió la compuerta con un intento. La que empezaba de cero necesitó cuatro. Y la que hizo caso a un mal consejo, más todavía. Hoy lo vemos por dentro, con redes de **dos** y de **veinte** números. Vas a entender:

1. Que una lección casi nunca lo dice todo. Y con qué se rellena lo que falta.
2. Por qué lo que ya sabes importa mucho con pocas lecciones, y **nada** con muchas.
3. Cuánto se ahorra por salir más cerca.
4. Cuándo saber es peor que no saber.
5. Qué se gana y qué se arriesga al congelar.

Hay cinco «✏ Tu turno». Calcula hora y cuarto; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("Una red de dos números se puede dibujar. ¿Cómo?", "Cada red es un punto del mapa: un número por eje. Las que contestan bien una lección están en una recta (C9.4)."),
    ("¿Cuántas lecciones distintas caben en una red de veinte números?", "Veinte (C9.4)."),
    ("¿Qué es congelar una capa?", "No dejar que sus números cambien al estudiar (P9.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + EXTRA, True), md('''
## 2. Lo que la lección no dice

Una red de dos números, y **una** sola lección. Contesta con el producto escalar: `mando_1 * entra_1 + mando_2 * entra_2`.

Las redes que aciertan esa lección no son una, sino muchas: toda una recta. ¿Con cuál se queda? Eso no lo decide la lección. Lo decide **de dónde sale**. Al estudiar, va derecha a la recta por el camino más corto, y ahí se para.
'''), *turno('''
Adónde llega si estudia esa lección hasta hartarse. Es la suma de todos los pasos de C9.4, de una vez:
`sale - fallo / (entra @ entra) * entra`. El `fallo` ya está calculado.
''', '''def adonde_llega(sale, entra, quiere):
    fallo = sale @ entra - quiere
    return ...

prueba = np.array([0.0, 0.0]), np.array([1.0, 1.0]), 4.0
comprueba(numeros(respuesta_de(adonde_llega, *prueba)) if hecho(adonde_llega, *prueba) else Ellipsis, [2.0, 2.0])
listo_1 = hecho(adonde_llega, *prueba)
if listo_1:
    ES, ENTRA = np.array([3.0, 0.5]), np.array([1.0, 0.5])                   # los números buenos para la compuerta, y la única lección que le damos
    SALIDAS = {"de cero": (np.array([0.0, 0.0]), GRIS), "desde el cajón": (np.array([2.2, 0.4]), VERDE), "desde la tapa": (np.array([-1.0, 3.0]), ROJO)}
    plt.figure(figsize=(7, 4.6))
    cruza = np.linspace(-2, 5, 10)
    plt.plot(cruza, (ES @ ENTRA - ENTRA[0] * cruza) / ENTRA[1], color=AZUL, linewidth=2, label="aquí se acierta la lección")
    plt.plot(*ES, "*", color="black", markersize=18, label="la compuerta de verdad")
    for nombre, (sale, color) in SALIDAS.items():
        llega = adonde_llega(sale, ENTRA, ES @ ENTRA)
        plt.annotate("", llega, sale, arrowprops={"arrowstyle": "->", "color": color, "linewidth": 2})
        plt.plot(*sale, "o", color=color, markersize=9, label=nombre)
        print(f"{nombre:<16} sale a {con_coma(distancia(sale, ES))} de la verdad, y tras una lección se queda a {con_coma(distancia(llega, ES))}")
    plt.xlim(-2, 5)
    plt.ylim(-1, 5)
    plt.gca().set_aspect("equal")
    plt.xlabel("número 1")
    plt.ylabel("número 2")
    plt.legend(fontsize=8, loc="upper right")
    plt.show()''', [
    '''    return sale - fallo / (entra @ entra) * entra'''],
    "`sale - fallo / (entra @ entra) * entra`.",
    """Las tres flechas acaban en la raya azul. **Las tres aciertan la lección.** Si las examinas con esa pregunta, las tres sacan un diez.

Pero solo una está cerca de la estrella. La lección dice en qué raya hay que estar, y nada más. En qué **sitio** de la raya lo pone lo que ya traías.

Es lo más importante de hoy. Una lección siempre deja huecos. Lo que ya sabes es con lo que se rellenan: con un cajón se rellenan bien, y con una tapa, mal.""",
    titulo="La recta más cercana"), md('''
## 3. Pocas lecciones, o muchas

Ahora, una red de **veinte** números. Le damos una lección, dos, cinco, veinte… y después de cada una la examinamos con preguntas nuevas. Salen tres: una de cero, una que está cerca de la verdad y otra que está lejos.
'''), *turno('''
El examen: de media, cuánto se equivoca en preguntas nuevas. Cada fila de `preguntas` es una pregunta. Lo que contesta es `preguntas @ red`, y lo que tendría que contestar, `preguntas @ verdad`.
La media de la diferencia, sin signo: `np.abs(preguntas @ red - preguntas @ verdad).mean()`.
''', '''def examen(red, verdad, preguntas):
    return ...

prueba = np.array([1.0, 0.0]), np.array([0.0, 0.0]), np.array([[1.0, 0.0], [3.0, 5.0]])
comprueba(limpio(respuesta_de(examen, *prueba)) if hecho(examen, *prueba) else Ellipsis, 2.0)
listo_2 = listo_1 and hecho(examen, *prueba)

def estudia(sale, entra, quiere, libres=None):
    """Adónde llega con varias lecciones a la vez, estudiando hasta hartarse. `libres`: qué números se pueden mover."""
    libres = np.ones(len(sale)) if libres is None else libres
    return sale + libres * np.linalg.lstsq(entra * libres, quiere - entra @ sale, rcond=None)[0]

def tres_salidas(azar):
    """Una verdad de veinte números, y tres sitios de donde salir."""
    verdad = azar.normal(size=20)
    return verdad, {"de cero": np.zeros(20), "desde cerca": verdad + 0.3 * azar.normal(size=20), "desde lejos": 1.5 * azar.normal(size=20)}

def curva(hacer, cuantas, veces=60):
    """La nota media, según cuántas lecciones. `hacer(verdad, salidas, entra)` devuelve la red que resulta."""
    notas = []
    for lecciones in cuantas:
        de_cada = []
        for semilla in range(veces):
            azar = np.random.default_rng(semilla)
            verdad, salidas = tres_salidas(azar)
            de_cada.append(examen(hacer(verdad, salidas, azar.normal(size=(lecciones, 20))), verdad, azar.normal(size=(100, 20))))
        notas.append(np.mean(de_cada))
    return np.array(notas)

if listo_2:
    CUANTAS = [0, 1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22]
    plt.figure(figsize=(8, 3.6))
    notas = {}
    for nombre, color in [("de cero", GRIS), ("desde cerca", VERDE), ("desde lejos", ROJO)]:
        notas[nombre] = curva(lambda verdad, salidas, entra: estudia(salidas[nombre], entra, entra @ verdad), CUANTAS)
        plt.plot(CUANTAS, notas[nombre], "o-", color=color, label=nombre)
    plt.xlabel("lecciones")
    plt.ylabel("lo que se equivoca")
    plt.legend(fontsize=8)
    plt.show()
    print("lecciones     ", "".join(f"{cuantas:>6}" for cuantas in CUANTAS))
    for nombre in notas:
        print(f"{nombre:<14} ", "".join(f"{con_coma(nota, 1):>6}" for nota in notas[nombre]))
    print("De cero tarda en llegar a la nota con la que EMPIEZA la que sale de cerca:", CUANTAS[int(np.argmax(notas["de cero"] <= notas["desde cerca"][0]))], "lecciones")''', [
    '''    return np.abs(preguntas @ red - preguntas @ verdad).mean()'''],
    "`np.abs(preguntas @ red - preguntas @ verdad).mean()`.",
    """Mira primero el final. Con veinte lecciones, las tres aciertan todo, y da **igual** de dónde hayan salido. Son veinte números y veinte condiciones: no queda ningún hueco que rellenar.

Ahora mira el principio. Ahí la diferencia es enorme. La que sale de cerca **empieza** con una nota que la de cero no alcanza hasta las 18 lecciones.

O sea: lo que ya sabes vale mucho cuando hay **pocas** lecciones, y nada cuando sobran. Y un robot, cuando practica con la mano, siempre tiene pocas. Cada una es un intento, con su tiempo y su riesgo.""",
    titulo="El examen"), md('''
## 4. Diez veces más cerca

Hasta aquí, cada red estudiaba hasta hartarse. En la vida se estudia a pasos, y cada paso quita **una parte** de lo que falta. Pongamos, la quinta parte. ¿Cuántos pasos se ahorra por salir más cerca?
'''), *turno('''
Da un paso: lo que falta pasa a ser el 80 % de lo que faltaba. `0.8 * falta`.
''', '''def un_paso_mas(falta):
    return ...

comprueba(limpio(respuesta_de(un_paso_mas, 10.0)) if hecho(un_paso_mas, 10.0) else Ellipsis, 8.0)
listo_3 = listo_2 and hecho(un_paso_mas, 10.0)

def pasos_hasta(falta, admite=0.1):
    """Cuántos pasos hacen falta para que quede menos de lo que se admite."""
    pasos = 0
    while falta > admite and pasos < 1000:
        falta, pasos = un_paso_mas(falta), pasos + 1
    return pasos

if listo_3:
    print("sale a una distancia de     pasos")
    for falta in [1000, 100, 10, 1]:
        print(f"{falta:>16} {pasos_hasta(falta):>16}")
    lejos = np.linspace(0.1, 1000, 400)
    plt.figure(figsize=(7, 2.8))
    plt.plot(lejos, [pasos_hasta(falta) for falta in lejos], color=AZUL, linewidth=2)
    plt.xlabel("lo lejos que sale")
    plt.ylabel("pasos que necesita")
    plt.show()''', [
    '''    return 0.8 * falta'''],
    "`0.8 * falta`.",
    """De 1000 a 100 se ahorra 11 pasos. De 100 a 10, otros 10. De 10 a 1, otros 10. **Cada vez que sales diez veces más cerca, te ahorras más o menos los mismos.**

Por eso la curva se aplana tan pronto: salir lejísimos no cuesta mucho más que salir lejos.

Entonces, ¿el ahorro grande está en los pasos? No: está en las **lecciones**, lo del apartado 3. Los pasos son cuentas del ordenador, y son baratos. Las lecciones son intentos con la mano, y son caras.""",
    titulo="Cada paso quita una parte"), md('''
**Buen sitio para parar.**

## 5. Cuándo saber es peor

En el apartado 3, la que salía **de lejos** iba peor que la que no sabía nada. Es lo que hizo el mal consejo de P9.5: «esto es como una tapa».
'''), *turno('''
Conviene salir de lo que sabes si está más cerca de la verdad que el cero. `distancia(sabe, verdad) < distancia(cero, verdad)`.
''', '''def conviene(sabe, verdad):
    cero = np.zeros(len(verdad))
    return ...

prueba = [(np.array([2.0, 1.0]), np.array([3.0, 1.0])), (np.array([-3.0, 1.0]), np.array([3.0, 1.0]))]
comprueba([bool(respuesta_de(conviene, *cada)) for cada in prueba] if respuesta_de(conviene, *prueba[0]) is not ... else Ellipsis, [True, False])
listo_4 = listo_3 and respuesta_de(conviene, *prueba[0]) is not ...
if listo_4:
    print("Se parecen     conviene, de cada 100     se equivoca tras 5 lecciones     (de cero)")
    for parecido in [1.0, 0.75, 0.5, 0.25, 0.0, -0.5]:
        aciertan, sabiendo, de_cero = [], [], []
        for semilla in range(200):
            azar = np.random.default_rng(semilla)
            verdad, otra = azar.normal(size=(2, 20))
            sabe = parecido * verdad + np.sqrt(1 - parecido**2) * otra       # una red igual de grande, que se parece eso a la buena
            entra, preguntas = azar.normal(size=(5, 20)), azar.normal(size=(100, 20))
            aciertan.append(conviene(sabe, verdad))
            sabiendo.append(examen(estudia(sabe, entra, entra @ verdad), verdad, preguntas))
            de_cero.append(examen(estudia(np.zeros(20), entra, entra @ verdad), verdad, preguntas))
        print(f"{con_coma(parecido, 2):>9} {round(100 * np.mean(aciertan)):>20} {con_coma(np.mean(sabiendo), 1):>28} {con_coma(np.mean(de_cero), 1):>18}")''', [
    '''    return distancia(sabe, verdad) < distancia(cero, verdad)'''],
    "`distancia(sabe, verdad) < distancia(cero, verdad)`.",
    """Con un parecido de 1 ya lo sabe todo. Con 0,75 conviene casi siempre. Y a partir de la **mitad** se da la vuelta: por debajo de 0,5, lo que sabe le estorba más que le ayuda, y tras cinco lecciones va peor que la que empezó en blanco.

Saber de otra cosa no es neutro. O ayuda, o molesta.

¿Y cómo se sabe el parecido, si no conoces la verdad? No se puede calcular, pero se puede **probar**. Es lo que hiciste en P9.5: cuatro fichas, un examen sin practicar, y te quedas con la mejor. Si ninguna hubiera abierto nada, lo prudente habría sido empezar en blanco.""",
    titulo="¿Conviene?"), md('''
## 6. Congelar

En P9.5, congelar lo de dentro casi no costó nada. ¿Por qué? ¿Y sale siempre bien?

Volvemos a los veinte números. Esta vez, la compuerta es **igual** que lo que ya sabía en dieciséis de ellos, y distinta en cuatro. Congelamos dieciséis. Pero hay que acertar cuáles.
'''), *turno('''
`libres` es una lista de unos y ceros: 1, este número se puede mover; 0, está congelado. ¿Cómo queda el paso, si los congelados no se mueven? Multiplicando: `paso * libres`.
''', '''def paso_congelado(paso, libres):
    return ...

prueba = np.array([5.0, 7.0, 9.0]), np.array([1, 0, 1])
comprueba(numeros(respuesta_de(paso_congelado, *prueba)) if hecho(paso_congelado, *prueba) else Ellipsis, [5.0, 0.0, 9.0])
listo = listo_4 and hecho(paso_congelado, *prueba)
if listo:
    CUATRO, OTROS = (np.arange(20) < 4).astype(float), (np.arange(20) >= 16).astype(float)
    def con_libres(libres):
        def hacer(verdad, salidas, entra):
            sabe = verdad + 1.5 * CUATRO * np.random.default_rng(int(1000 * abs(verdad[0]))).normal(size=20)     # solo se distingue en los cuatro primeros
            return sabe + paso_congelado(estudia(sabe, entra, entra @ verdad, libres) - sabe, libres)
        return hacer
    pocas = [0, 1, 2, 3, 4, 6, 8, 12, 16, 20, 22]
    plt.figure(figsize=(8, 3.6))
    for nombre, libres, color in [("todo libre", np.ones(20), GRIS), ("libres, los cuatro que cambian", CUATRO, VERDE), ("libres, otros cuatro", OTROS, ROJO)]:
        nota = curva(con_libres(libres), pocas)
        plt.plot(pocas, nota, "o-", color=color, label=nombre)
        print(f"{nombre:<32}", "".join(f"{con_coma(valor, 1):>6}" for valor in nota))
    print(f"{'lecciones':<32}", "".join(f"{cuantas:>6}" for cuantas in pocas))
    plt.xlabel("lecciones")
    plt.ylabel("lo que se equivoca")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return paso * libres'''],
    "`paso * libres`.",
    """**La raya verde.** Hemos dejado libres justo los cuatro que hacían falta. Con **cuatro** lecciones lo sabe todo, y la que lo tiene todo libre necesita veinte. Menos cosas que mover, menos condiciones para dejarlas fijas.

**La raya roja.** Hemos congelado los que no eran. No aprende nunca, ni con todas las lecciones del mundo. Lo que tenía que cambiar está bajo llave.

Y mira el pico: 13,1 con cuatro lecciones. Tiene cuatro números libres y cuatro lecciones, así que **puede** acertarlas todas, pero solo retorciéndose de mala manera. Clava las cuatro, y en lo demás se vuelve loca. Con más lecciones ya no puede dar gusto a todas, y se calma. Si una red acierta todo lo que ha estudiado, no te fíes: pregúntale otra cosa.

En P9.5 congelar salió bien, y encaja con esto. Lo de dentro resume **lo que se nota**, y eso vale igual para un cajón y para una compuerta. Lo que cambia es **qué hacer** con ello, y eso está en la última capa, la que dejamos libre.""",
    titulo="Unos y ceros"), md('''
## 7. En la fábrica

Casi nadie empieza de cero. Se descarga una red que otros han entrenado con millones de fotos, y se **retoca** con unas pocas propias. Con lo de hoy ya sabes decidir cómo:

| Tienes | Conviene |
|---|---|
| Pocas lecciones, y algo parecido a lo que la red ya sabe | Congelar lo de dentro, y retocar solo la última capa |
| Bastantes lecciones, y algo parecido | Dejarlo todo libre, y salir de lo que sabe |
| Pocas lecciones, y nada parecido | Conseguir más lecciones. No hay atajo |
| Muchísimas lecciones | Da casi igual de dónde salgas. Pero salir de cerca es más rápido |

Y tres costumbres. **Examina antes de practicar**: te dice si lo que sabe ayuda o estorba. **Compara siempre con una que empieza de cero**: si no le ganas, tu red «experta» no te está dando nada. Y si tiene que seguir sabiendo lo de antes, **que repase**.

Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `entra * libres` | Pone a cero lo que entra por los números congelados: es como si no estuvieran |
| `np.linalg.lstsq(…)` | De todas las redes que menos fallan, la que está más cerca de donde salió |
| `parecido * verdad + np.sqrt(1 - parecido**2) * otra` | Mezcla dos redes para que el parecido (C9.4) salga el que queremos, sin cambiar el tamaño |

## 8. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Alguna flecha no acaba en la raya azul | Repasa `adonde_llega`: se divide entre `entra @ entra`, y se multiplica por `entra` |
| El examen sale negativo o casi cero desde el principio | Falta `np.abs`: los fallos de un lado se comen los del otro |
| Las tres rayas de congelar son iguales | Repasa `paso_congelado`: hay que multiplicar por `libres` |

## 9. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Transferencia | Usar en una tarea lo aprendido en otra. *Transfer learning* |
| Retocar una red | Salir de una ya entrenada y seguir con lecciones nuevas. *Fine-tuning* |
| Transferencia negativa | Que lo que sabes te haga ir peor que en blanco |

**Has terminado la etapa 9.** La mano abre cajones, puertas y tarros, lo lleva todo en una sola cabeza, y se atreve con lo que no ha visto nunca.

**Sigue en la etapa 10.** Hasta hoy, todo lo ha aprendido probando. A partir de P10.1 va a aprender también **mirándote a ti**.
''')]
