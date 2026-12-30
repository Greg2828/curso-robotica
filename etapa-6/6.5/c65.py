"""El cuaderno C6.5: por qué una tarjeta gráfica es rápida, y cuándo no lo es. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
print("Taller listo.")
'''

C = [md(r'''
# C6.5 · Coches y autobuses

**Etapa 6, sujeta. Cuaderno de ciencia.** Acompaña a P6.5.

## Qué vas a entender hoy

«Ponlo en la GPU, que va más rápido.» Lo oirás mil veces. Es verdad… a veces. Otras veces va **más lento**. Hoy sabrás cuándo.

1. Por qué poner el doble de trabajadores no lo hace en la mitad de tiempo.
2. Por qué una tarjeta gráfica es un autobús, y tu procesador, un coche.
3. Cuánto se gana de verdad probando más manos a la vez.
4. Qué pasa al hacer las cuentas con menos decimales.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué hace el procesador con cuatro núcleos?", "Cuatro trabajos a la vez, si se pueden separar (P5.6 y P6.5)."),
    ("¿Cuánto baja el error de una media si repites más?", "Con la raíz: cuatro veces más pruebas, la mitad de error (C0.4)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. Mil pintores no pintan en un minuto

Pintar una habitación: una hora de comprar la pintura, y nueve de pintar. Con un pintor, 10 horas. ¿Y con nueve pintores? Pintan en una hora. Pero la pintura hay que comprarla igual: 2 horas. ¿Y con mil? La hora de la compra no hay quien la quite.

Todo trabajo tiene una parte que **no se reparte** y otra que **sí**:

$$\text{tiempo} = \text{lo que no se reparte} + \frac{\text{lo que sí}}{\text{trabajadores}}$$

Es la **ley de Amdahl**, de 1967.
'''), *turno('''
Escríbela: `fijo + repartible / trabajadores`.
''', '''def tiempo(fijo, repartible, trabajadores):
    return ...

comprueba([limpio(respuesta_de(tiempo, 1, 9, n)) for n in [1, 9]] if hecho(tiempo, 1, 9, 9) else Ellipsis, [10.0, 2.0])
listo_1 = hecho(tiempo, 1, 9, 9)
if listo_1:
    trabajadores = np.array([1, 2, 4, 8, 16, 64, 256, 1024, 4096])
    plt.figure(figsize=(8, 3.4))
    for fijo, color in [(0, GRIS), (1, VERDE), (5, AZUL), (20, ROJO)]:
        veces = 100 / tiempo(fijo, 100 - fijo, trabajadores)
        plt.plot(trabajadores, veces, "o-", color=color, label=f"{fijo} de cada 100 no se reparte")
        print(f"Si {fijo:>2} de cada 100 no se reparte: con 4 trabajadores va {con_coma(veces[2])} veces más rápido; con 4096, {con_coma(veces[-1], 0)}")
    plt.xscale("log", base=2)
    plt.yscale("log", base=2)
    plt.xticks(trabajadores, trabajadores)
    plt.yticks([1, 4, 16, 64, 256, 1024], [1, 4, 16, 64, 256, 1024])
    plt.xlabel("trabajadores")
    plt.ylabel("veces más rápido")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return fijo + repartible / trabajadores'''],
    "`fijo + repartible / trabajadores`.",
    "Con cuatro trabajadores casi no se nota la diferencia entre las rayas. Con cuatro mil, es **todo**. Si 5 de cada 100 no se reparten, no pasarás nunca de 20 veces, aunque compres un edificio lleno de ordenadores. Antes de comprar trabajadores, mira qué parte no se reparte.",
    titulo="Lo que no se reparte"), md('''
## 3. El coche y el autobús

Un **procesador** tiene pocos núcleos, y muy listos: 4 en la Raspberry, 16 en un buen ordenador. Cada uno va por su cuenta, hace cosas distintas y no espera a nadie. Es un **coche**: sales cuando quieres.

Una **tarjeta gráfica** tiene miles de núcleos sencillos. Pero no van por libre: van en grupos de 32, y en cada momento los 32 hacen **la misma cuenta**, con números distintos. Es un **autobús**: tarda en salir, y entonces lleva a mucha gente.

Nació para pintar videojuegos: la misma cuenta para millones de puntos de la pantalla. Entrenar redes, o simular miles de manos, es lo mismo: la misma cuenta, muchas veces.
'''), *turno('''
Cada viaje de autobús tarda `viaje` y lleva `plazas` personas. ¿Cuántos viajes hacen falta para `gente` personas? Hacia arriba, que nadie se queda en tierra: `np.ceil(gente / plazas)`. El tiempo es `preparar + viaje * np.ceil(gente / plazas)`.
''', '''def tarda_en_llevar(gente, preparar, viaje, plazas):
    return ...

comprueba([limpio(respuesta_de(tarda_en_llevar, n, 10, 5, 50)) for n in [1, 50, 51]] if hecho(tarda_en_llevar, 1, 10, 5, 50) else Ellipsis, [15.0, 15.0, 20.0])
listo_2 = listo_1 and hecho(tarda_en_llevar, 1, 10, 5, 50)
if listo_2:
    manos = np.array([1, 4, 16, 64, 256, 1024, 4096, 16384])
    coche, autobus = tarda_en_llevar(manos, 0, 20, 4), tarda_en_llevar(manos, 500, 60, 4096)
    plt.figure(figsize=(8, 3.2))
    plt.plot(manos, coche, "o-", color=AZUL, label="procesador: 4 plazas, sale al momento")
    plt.plot(manos, autobus, "o-", color=VERDE, label="tarjeta: 4096 plazas, tarda en salir")
    plt.xscale("log", base=2)
    plt.yscale("log")
    plt.xticks(manos, manos)
    plt.xlabel("manos que hay que simular")
    plt.ylabel("milisegundos")
    plt.legend(fontsize=8)
    plt.show()
    print("Desde cuántas manos gana la tarjeta, en este ejemplo:", manos[np.argmax(autobus < coche)])
    print(f"Con 1 mano, la tarjeta tarda {con_coma(autobus[0] / coche[0], 0)} veces más. Con 16384, {con_coma(coche[-1] / autobus[-1], 0)} veces menos")''', [
    '''    return preparar + viaje * np.ceil(gente / plazas)'''],
    "`preparar + viaje * np.ceil(gente / plazas)`.",
    "Los números del ejemplo son inventados, pero la forma de las rayas es la de verdad. La azul sube desde el principio. La verde es **plana**: llevar a una persona cuesta lo mismo que llevar a cuatro mil. Por eso una tarjeta medio vacía es dinero tirado, y por eso, para **una** mano, tu procesador gana.",
    titulo="¿Cuántos viajes?"), md('''
> **Para recordar:** el procesador es rápido con poco. La tarjeta es rápida con mucho **de lo mismo**.

**Buen sitio para parar.**

Hay otra pega de los autobuses. Si a mitad de camino cada viajero quiere ir a un sitio distinto, el autobús tiene que ir a **todos**. En las cuentas pasa igual: «si el cubo toca, haz esto; si no, lo otro». En un grupo de 32 manos, unas tocan y otras no. La tarjeta hace **las dos cosas** para las 32, y luego tira lo que no vale. Los contactos son lo que más le cuesta.
'''), md(r'''
## 4. ¿Cuántas manos hacen falta?

Vale, puedo tener 4096 manos. ¿Aprende 64 veces mejor que con 64? No. La nota media de un montón de intentos se equivoca según la **raíz** de cuántos son (C0.4):

$$\text{error} = \frac{\text{lo que varía un intento}}{\sqrt{\text{intentos}}}$$
'''), *turno('''
Escríbelo: `varia / np.sqrt(intentos)`.
''', '''def error_de_la_media(varia, intentos):
    return ...

comprueba([limpio(respuesta_de(error_de_la_media, 0.4, n), 3) for n in [1, 4, 64]] if hecho(error_de_la_media, 0.4, 4) else Ellipsis, [0.4, 0.2, 0.05])
listo_3 = listo_2 and hecho(error_de_la_media, 0.4, 4)
if listo_3:
    azar = np.random.default_rng(65)
    print("manos     error que dice la fórmula     error medido")
    for manos in [16, 64, 256, 1024, 4096]:
        medido = (azar.random((2000, manos)) < 0.8).mean(axis=1).std()               # una mano que acierta 8 de cada 10
        dice = error_de_la_media(0.4, manos)
        print(f"{manos:>5} {con_coma(dice, 4):>20} {con_coma(medido, 4):>22}")''', [
    '''    return varia / np.sqrt(intentos)'''],
    "`varia / np.sqrt(intentos)`.",
    "Con 64 manos te equivocas en 5 puntos de cada 100. Para bajar a la mitad hacen falta **cuatro** veces más. De 1024 a 4096 pasas de equivocarte en 1,3 a 0,6, que casi nunca importa. Con tanta mano sobrante hay mejores ideas que afinar la media: probar más posturas distintas, más pesos, más roces.",
    titulo="La raíz, otra vez"), md('''
Lo que sí cambia con miles de manos es **qué te atreves a aprender**. Un truco raro, que sale una vez de cada mil, no lo verás con 64 manos. Con 4096 lo ves cuatro veces en cada vuelta.
'''), md('''
## 5. Menos decimales

Las tarjetas hacen las cuentas con números **más cortos**. Tu procesador usa unas 16 cifras; la tarjeta, 7. Con 7 cifras, el largo de un campo de fútbol se mide con error de una centésima de milímetro. Parece de sobra. ¿Lo es?
'''), *turno('''
Suma un número muchas veces con cifras cortas y largas. Hazlo con el número en formato corto: `np.float32(0.004)`. (Ya está escrito con el largo, `np.float64(0.004)`.)
''', '''largo = np.float64(0.004)
corto = ...

comprueba(corto if corto is ... else corto.dtype.name, "float32")
listo = listo_3 and corto is not ...
if listo:
    for horas in [0.1, 1, 10]:
        pasos = int(horas * 3600 / 0.004)
        reloj_largo, reloj_corto = np.cumsum(np.full(pasos, largo))[-1], np.cumsum(np.full(pasos, corto), dtype=np.float32)[-1]
        print(f"Un reloj que suma 4 milésimas {pasos:>8} veces: con cifras largas marca {con_coma(reloj_largo, 3):>10} segundos; con cortas, {con_coma(reloj_corto, 3):>10}")''', [
    '''corto = np.float32(0.004)'''],
    "`np.float32(0.004)`.",
    "Al cabo de diez horas, el reloj de cifras cortas se ha **retrasado 13 minutos**. No es que sume mal: es que no le caben. Cuando ya marca 30.000 segundos, de las 7 cifras le quedan dos para los decimales, y las 4 milésimas entran redondeadas. Cada suma pierde una miga, y son nueve millones de sumas. Moraleja: con cifras cortas, no se acumula una cosa diminuta sobre una enorme. Se cuentan los **pasos**, y se multiplica al final.",
    titulo="Un reloj con siete cifras"), md('''
En una mano que sujeta un cubo pasa algo parecido, y más deprisa. Dos simulaciones **idénticas**, una con cifras largas y otra con cortas, se separan enseguida, porque un contacto que llega una millonésima antes empuja distinto. ¿Está mal una de las dos? No. Las dos son creíbles. Pero no esperes el **mismo** resultado, sino el mismo **porcentaje** de aciertos. Por eso, en el apartado 6 de P6.5, lo que se compara entre la tarjeta y el procesador son porcentajes. (El hito de P6.5 sí pide el mismo resultado **número a número**. Puede pedirlo porque las dos veces lo calcula el mismo procesador, con las mismas cifras.)
'''), md('''
## 6. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Simular una sola mano en la tarjeta | Va más lento que en tu procesador | Mínimo, cientos a la vez |
| Traer los resultados de vuelta a cada paso | El viaje cuesta más que la cuenta | Tráelos una vez, al final |
| Medir la primera vez | La primera incluye montarlo todo | Mide la segunda |
| Usar toda la potencia para afinar una media | Se gana con la raíz | Úsala para probar más cosas distintas |

## 7. Qué está simplificado

- **Las tarjetas también tienen niveles**, memorias lentas y rápidas, y muchos detalles que aquí no salen.
- **El consumo.** Una tarjeta grande gasta como un radiador. Si la tienes una hora para lo que tu procesador hace en dos, piensa si compensa.
'''), md('''
## 8. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Núcleo | Cada trabajador de un procesador |
| GPU, tarjeta gráfica | Miles de núcleos sencillos que hacen la misma cuenta a la vez |
| Ley de Amdahl | La parte que no se reparte pone el techo |
| Lote (*batch*) | Cuántas cosas van juntas en cada viaje |
| float32, float64 | Números de unas 7 cifras, y de unas 16 |

**Sigue en P6.6**: girar el cubo dentro de la mano, sin que se caiga.
''')]
