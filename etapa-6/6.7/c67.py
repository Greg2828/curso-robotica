"""El cuaderno C6.7 (opcional): recompensas compuestas. Pesos, unidades, frontera, producto y meseta. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- P. Un carrito que tiene que parar en su sitio: cuánto tarda y qué tirones da ---
def viaje(brio, metros=1.0):
    """El carrito va hacia la marca: el motor tira según lo que falta y frena según la velocidad (P1.5). `brio` dice cómo de fuerte tira.
    Devuelve los segundos que tarda en quedarse a menos de 1 cm, y el tirón más fuerte, en metros por segundo cada segundo."""
    sitio, velocidad, tiron, llega = 0.0, 0.0, 0.0, 0.0
    for paso in range(3000):
        acelera = brio * (metros - sitio) - 2 * np.sqrt(brio) * velocidad
        velocidad += acelera * 0.005
        sitio += velocidad * 0.005
        tiron = max(tiron, abs(acelera))
        if abs(metros - sitio) > 0.01:
            llega = (paso + 1) * 0.005
    return llega, tiron

BRIOS = np.geomspace(0.5, 60, 60)
TARDA, TIRON = np.array([viaje(brio) for brio in BRIOS]).T

print("Taller listo.")
'''

C = [md(r'''
# C6.7 · Dos premios a la vez

**Etapa 6, sujeta. Cuaderno de ciencia, opcional.** Acompaña a P6.7.

## Qué vas a entender hoy

«Rápido, bueno y barato: elige dos.» Casi todo lo que se le pide a un robot son varias cosas a la vez, y se estorban. Rápido **y** suave. Exacto **y** sin gastar.

1. Cómo se juntan dos premios en una sola nota, y por qué las unidades engañan.
2. La **frontera**: lo mejor que se puede hacer, cuando no hay un «lo mejor».
3. Sumar o multiplicar: no es lo mismo.
4. Cuándo dejar de entrenar.

Hay cinco «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué pasa si el premio dice una cosa y tú querías otra?", "Que hace lo que dice el premio (P5.10)."),
    ("¿Cómo se sabe si algo ha mejorado o es suerte?", "Mirando cuánto varía solo (C5.8)."),
    ("¿Qué hace un muelle con el freno justo?", "Llega sin pasarse (P1.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md('''
## 2. Peras con manzanas

Un carrito lleva una tarta a un metro de distancia. Queremos que llegue **pronto** y **sin tirones**. Solo hay un mando, el brío. Con mucho brío llega en nada, y la tarta acaba en el suelo.

La nota tiene que ser **un** número. Lo normal es restar: los segundos que tarda, y un poco por cada tirón. Ese «poco» es el **peso**, y lo eliges tú.
'''), *turno('''
Escribe la nota: `-tarda - peso * tiron`. Es negativa, porque las dos cosas son malas: cuanto más cerca de cero, mejor.
''', '''def nota(tarda, tiron, peso):
    return ...

comprueba(limpio(respuesta_de(nota, 2.0, 10.0, 0.1)), -3.0)
listo_1 = hecho(nota, 2.0, 10.0, 0.1)
if listo_1:
    print("peso del tirón     brío que gana     tarda      tirón")
    for peso in [0, 0.01, 0.1, 1, 10]:
        gana = np.argmax(nota(TARDA, TIRON, peso))
        print(f"{con_coma(peso, 2):>14} {con_coma(BRIOS[gana]):>17} {con_coma(TARDA[gana]):>9} s {con_coma(TIRON[gana]):>9}")''', [
    '''    return -tarda - peso * tiron'''],
    "`-tarda - peso * tiron`.",
    "El peso decide quién gana. Con peso 0 el carrito es un loco: llega en 0,9 segundos, con tirones de 60 (seis veces la gravedad). Con peso 10 es una tortuga: 9,4 segundos. Ninguno de los cinco está **mal**. Has preguntado cinco cosas distintas, y te ha contestado bien a las cinco.",
    titulo="La nota de dos cosas"), md('''
## 3. La frontera

¿Y cuál es el bueno? No hay **uno**. Pero sí hay muchos malos: los que otro gana en las dos cosas a la vez. A esos se les tacha sin discutir. Los que quedan forman la **frontera de Pareto**. (Vilfredo Pareto, 1906: estudiaba el reparto del dinero.)
'''), *turno('''
`a` y `b` son parejas de (segundos, tirón); menos es mejor. `a` le gana a `b` sin discusión si no es peor en nada y es mejor en algo: `np.all(a <= b) and np.any(a < b)`.
''', '''def le_gana(a, b):
    return ...

casos = [([1, 5], [2, 6]), ([1, 5], [2, 4]), ([1, 5], [1, 5])]
comprueba([bool(respuesta_de(le_gana, np.array(a), np.array(b))) for a, b in casos] if hecho(le_gana, np.array([1, 5]), np.array([2, 6])) else Ellipsis, [True, False, False])
listo_2 = listo_1 and hecho(le_gana, np.array([1, 5]), np.array([2, 6]))
if listo_2:
    azar = np.random.default_rng(67)
    # carritos de todo tipo: con el mismo brío, unos frenan bien y otros se pasan o tardan de más
    carritos = np.stack([TARDA, TIRON], axis=1)[azar.integers(0, 60, 150)] * (1 + azar.exponential(0.4, (150, 2)))
    todos = np.concatenate([carritos, np.stack([TARDA, TIRON], axis=1)[::4]])
    buenos = np.array([not any(le_gana(otro, uno) for otro in todos) for uno in todos])
    plt.figure(figsize=(7, 3.4))
    plt.plot(*todos[~buenos].T, "o", color=GRIS, markersize=4, label="hay otro mejor en todo")
    orden = np.argsort(todos[buenos][:, 0])
    plt.plot(*todos[buenos][orden].T, "o-", color=VERDE, label="la frontera")
    plt.yscale("log")
    plt.xlabel("segundos que tarda")
    plt.ylabel("tirón")
    plt.legend()
    plt.show()
    print(f"De {len(todos)} carritos, {buenos.sum()} están en la frontera. Los otros {np.sum(~buenos)} no hay que mirarlos más")''', [
    '''    return np.all(a <= b) and np.any(a < b)'''],
    "`np.all(a <= b) and np.any(a < b)`.",
    "De 165, solo 19 merecen que los mires. Y entre esos 19 ya no hay uno mejor: si quieres llegar antes, te toca un tirón más fuerte. Ahí el ordenador ha terminado su trabajo, y empieza el tuyo. ¿Llevas una tarta, o ladrillos?",
    titulo="Ganar en todo"), md('''
> **Para recordar:** el peso no dice cuál es el mejor. Dice cuál prefieres **tú**.

**Buen sitio para parar.**
'''), md('''
## 4. Las unidades engañan

«Le he puesto el mismo peso a las dos cosas, un 1.» ¿El mismo? Los segundos van de 1 a 9. Los tirones, de 0,5 a 60. Una unidad de tirón y una de tiempo no valen igual. El que tiene los números más grandes manda, y tú sin enterarte.

El arreglo ya lo conoces de 3.2: medir cada cosa en **desviaciones**, en «cuánto es esto para lo que suele variar».
'''), *turno('''
Escríbelo: quita la media y divide entre la desviación: `(valores - valores.mean()) / valores.std()`.
''', '''def en_desviaciones(valores):
    return ...

comprueba(limpio(respuesta_de(en_desviaciones, np.array([1.0, 3.0]))) if hecho(en_desviaciones, np.array([1.0, 3.0])) else Ellipsis, [-1.0, 1.0])
listo_3 = listo_2 and hecho(en_desviaciones, np.array([1.0, 3.0]))
if listo_3:
    def cuanto_manda(una, otra):
        """De todo lo que varía la nota, qué parte pone la primera."""
        return 100 * una.std() / (una.std() + otra.std())
    print(f"Sin tocar: el tiempo pone el {round(cuanto_manda(TARDA, TIRON))} % de la nota, y el tirón, el resto")
    print(f"En desviaciones: el tiempo pone el {round(cuanto_manda(en_desviaciones(TARDA), en_desviaciones(TIRON)))} %")
    for nombre, tarda, tiron in [("sin tocar", TARDA, TIRON), ("en desviaciones", en_desviaciones(TARDA), en_desviaciones(TIRON))]:
        gana = np.argmax(nota(tarda, tiron, 1))
        print(f"   peso 1, {nombre:<16} gana el brío {con_coma(BRIOS[gana])}: tarda {con_coma(TARDA[gana])} s, con tirones de {con_coma(TIRON[gana])}")''', [
    '''    return (valores - valores.mean()) / valores.std()'''],
    "`(valores - valores.mean()) / valores.std()`.",
    "Con «peso 1 a cada cosa» el tiempo ponía **14 de cada 100** partes de la nota. Creías que pedías las dos por igual, y pedías casi solo suavidad: 4,5 segundos. En desviaciones, cada una pone la mitad, y gana un carrito bastante más vivo.",
    titulo="En su medida"), md('''
## 5. Sumar o multiplicar

En P6.7 hay dos premios: estar **cerca** de la postura pedida, y **no perder** el cubo. Si los sumas, una mano puede compensar: pierde el cubo, pero como antes estaba cerca, algo rasca. Si los **multiplicas**, no hay trato: un cero en una lo deja todo en cero.
'''), *turno('''
Escribe las dos maneras, en una lista: `[(cerca + sujeta) / 2, cerca * sujeta]`.
''', '''def dos_maneras(cerca, sujeta):
    return ...

comprueba(limpio(np.array(respuesta_de(dos_maneras, 0.8, 0.0))) if hecho(dos_maneras, 0.8, 0.0) else Ellipsis, [0.4, 0.0])
listo_4 = listo_3 and hecho(dos_maneras, 0.8, 0.0)
if listo_4:
    print("                                         sumando     multiplicando")
    for nombre, cerca, sujeta in [("hace bien las dos", 0.8, 0.9), ("clava la postura y lo tira", 1.0, 0.0), ("no lo tira y no hace nada", 0.0, 1.0), ("regular en las dos", 0.5, 0.5)]:
        suma, producto = dos_maneras(cerca, sujeta)
        print(f"   {nombre:<34} {con_coma(suma, 2):>8} {con_coma(producto, 2):>14}")''', [
    '''    return [(cerca + sujeta) / 2, cerca * sujeta]'''],
    "`[(cerca + sujeta) / 2, cerca * sujeta]`.",
    "Sumando, «no lo tira y no hace nada» saca 0,50, **lo mismo** que una que hace regular las dos cosas. Es la trampa de P5.10: la mano aprende a quedarse quieta. Multiplicando, saca 0. Pero ojo: el producto tiene su pega. Una mano novata saca cero siempre, y de cero no se aprende. Se suele empezar sumando y acabar multiplicando, o multiplicar por algo que nunca llegue a cero del todo.",
    titulo="Con trato y sin trato"), md('''
## 6. ¿Hasta cuándo?

Un entrenamiento largo mejora mucho al principio y casi nada al final. ¿Cuándo paras? Cuando lo que mejora ya no se distingue de lo que baila la nota sola.
'''), *turno('''
Compara la media de las 10 últimas notas con la de las 10 anteriores. Si la diferencia es menor que el `baile`, es una **meseta**: `notas[-10:].mean() - notas[-20:-10].mean() < baile`.
''', '''def es_meseta(notas, baile):
    return ...

comprueba([bool(respuesta_de(es_meseta, np.arange(20.0), 1.0)), bool(respuesta_de(es_meseta, np.ones(20), 1.0))] if hecho(es_meseta, np.arange(20.0), 1.0) else Ellipsis, [False, True])
listo = listo_4 and hecho(es_meseta, np.arange(20.0), 1.0)
if listo:
    azar = np.random.default_rng(6)
    vueltas = np.arange(200)
    notas = 90 * (1 - np.exp(-vueltas / 25)) + azar.normal(0, 3, 200)
    para = next(n for n in range(20, 200) if es_meseta(notas[:n], 3 * np.sqrt(2 / 10)))
    plt.figure(figsize=(8, 2.8))
    plt.plot(notas, color=AZUL)
    plt.axvline(para, color=ROJO, linestyle="--")
    plt.xlabel("vuelta")
    plt.ylabel("nota")
    plt.show()
    print(f"Te dice que pares en la vuelta {para}, con {round(notas[para - 10:para].mean())} puntos. En la 200 habría llegado a {round(notas[-10:].mean())}")''', [
    '''    return notas[-10:].mean() - notas[-20:-10].mean() < baile'''],
    "`notas[-10:].mean() - notas[-20:-10].mean() < baile`.",
    "Para en la vuelta 76 con 84 puntos, y se deja 7 por el camino. ¿Ha hecho mal? Depende de lo que cueste cada vuelta. Las 124 que faltaban eran casi el doble de trabajo para subir un poco. En P6.6 cada vuelta cuesta segundos; en una fábrica, a lo mejor, un día de máquina.",
    titulo="La meseta"), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Un premio con ocho sumandos | Nadie sabe qué está aprendiendo | Dos o tres, y dibuja cada uno por separado |
| Cambiar un peso y comparar las notas | La nota ya no mide lo mismo | Compara el tiempo y el tirón, no la nota |
| Dar por bueno «peso 1» | Manda el de números más grandes | En desviaciones |

## 8. Qué está simplificado

- **El carrito tiene un solo mando.** Con 112 números no se puede dibujar la frontera entera: se entrena con tres o cuatro pesos distintos y se elige.
- **Con el peso no se llega a todas partes.** Si la frontera tiene un hueco hacia dentro, hay soluciones buenas que ningún peso elige.
'''), md('''
## 9. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Recompensa compuesta | Una nota hecha con varias |
| Frontera de Pareto | Lo que no se puede mejorar en una cosa sin empeorar en otra |
| Meseta | Cuando seguir entrenando ya no se nota |

**Sigue en P6.8**: taparle un sentido a la mano y adivinar qué le va a pasar.
''')]
