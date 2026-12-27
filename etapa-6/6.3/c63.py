"""El cuaderno C6.3: entrenar con variedad. Cómo se sortea, qué se gana y qué cuesta. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. Dos dedos levantan una cosa: ¿se cae, y cuánto cansa? ---
ROMPE = 20                                                   # newtons: apretando tanto, se rompe la cosa o se quema el motor
def aguanta(aprieta, peso, roce):
    """¿No se cae una cosa de esos gramos, con ese roce, si dos dedos la aprietan con esos newtons? (P4.4)"""
    return 2 * np.asarray(roce) * np.asarray(aprieta) >= np.asarray(peso) / 1000 * 9.81 * 0.9999

def nota(aprieta, peso, roce):
    """0 si se cae. Si no, 1 menos lo que cansa: apretar poco vale casi 1, y apretar con 20 newtons, nada."""
    return np.where(aguanta(aprieta, peso, roce), np.maximum(1 - np.asarray(aprieta) / ROMPE, 0), 0)

print("Taller listo.")
'''

C = [md(r'''
# C6.3 · Entrenar con variedad

**Etapa 6, sujeta. Cuaderno de ciencia.** Acompaña a P6.3.

## Qué vas a entender hoy

En P6.3 la mano ha practicado con cubos de todos los pesos y roces, y ha acabado sujetando cubos que nunca había tocado. Tiene nombre: **aleatorización de dominio**. «Dominio» es una palabra pomposa para «mundo».

Hoy lo verás con un problema tan pequeño que cabe en una fórmula: con cuánta fuerza apretar una cosa para levantarla con dos dedos. Así se ve **todo**: lo que se gana, y lo que se paga.

1. Qué le pasa a quien practica en un solo mundo.
2. Cómo se sortea bien. No es tan tonto como parece.
3. Cuánta variedad es demasiada.
4. Qué haría alguien que **se fija**. Es la puerta de 6.4.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es sobreajustar?", "Aprenderse los ejemplos de memoria, y fallar con los nuevos (P3.9)."),
    ("¿Cuánto hay que apretar para que algo no resbale?", "Lo que pesa, repartido entre los dedos y dividido por el roce (P4.4)."),
    ("¿Qué es la media de un sorteo?", "Lo que sale por término medio si lo repites mucho (P0.4)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. El especialista

Dos dedos levantan una cosa. Cada uno aguanta, de lado, `roce` por lo que aprieta (C4.4). Entre los dos tienen que aguantar el peso:

$$2 \cdot \text{roce} \cdot \text{aprieta} = \text{peso}$$

Si aprietas menos, **se cae**. Si aprietas más, no se cae, pero el motor se calienta y a lo mejor lo rompes. La nota de hoy junta las dos cosas: 0 si se cae, y si no, 1 menos un poco por cada newton.
'''), *turno('''
Despeja `aprieta`: es el peso entre `2 * roce`. El peso viene en gramos. Para pasarlo a newtons, `peso / 1000 * 9.81`. Todo junto: `peso / 1000 * 9.81 / (2 * roce)`.
''', '''def fuerza_justa(peso, roce):
    return ...

comprueba(limpio(respuesta_de(fuerza_justa, 200, 0.5), 2), 1.96)
listo_1 = hecho(fuerza_justa, 200, 0.5)
if listo_1:
    especialista = fuerza_justa(200, 0.5)
    print(f"El especialista solo ha cogido vasos de 200 gramos, con roce 0,5. Aprieta siempre con {con_coma(especialista, 2)} newtons")
    for cosa, peso, roce in [("su vaso", 200, 0.5), ("un corcho", 30, 0.5), ("el vaso lleno", 400, 0.5), ("el vaso mojado", 200, 0.3), ("una manzana", 150, 0.6)]:
        print(f"   {cosa:<15} {'lo levanta' if aguanta(especialista, peso, roce) else 'SE LE CAE':<11} nota {con_coma(nota(especialista, peso, roce), 2)}")''', [
    '''    return peso / 1000 * 9.81 / (2 * roce)'''],
    "`peso / 1000 * 9.81 / (2 * roce)`.",
    "Con **su** vaso es perfecto: ni un newton de más. Pero no le queda nada de reserva. En cuanto el vaso está lleno, o mojado, al suelo. Es la mano de P6.3 que solo conocía un cubo.",
    titulo="Lo justo para un vaso"), md('''
> **Para recordar:** ser perfecto en un mundo es no tener margen para ningún otro.
'''), md('''
## 3. El sorteo

Para practicar con variedad hay que sortear mundos. ¿Cómo? Con el peso hay una trampa. Queremos cubos de 30 a 3000 gramos. Lo natural es `uniform(30, 3000)`. Míralo antes de fiarte.
'''), *turno('''
El sorteo «por multiplicaciones»: sortea el **exponente** (`np.log` del mínimo al máximo), y deshazlo al final con `np.exp`. Escribe `np.exp(azar.uniform(np.log(menos), np.log(mas), cuantos))`.
''', '''def sorteo_por_veces(azar, menos, mas, cuantos):
    return ...

comprueba(limpio(np.median(respuesta_de(sorteo_por_veces, np.random.default_rng(0), 1, 100, 100001)), 0) if hecho(sorteo_por_veces, np.random.default_rng(0), 1, 100, 5) else Ellipsis, 10.0)
listo_2 = listo_1 and hecho(sorteo_por_veces, np.random.default_rng(0), 1, 100, 5)
if listo_2:
    azar = np.random.default_rng(1)
    por_igual, por_veces = azar.uniform(30, 3000, 10000), sorteo_por_veces(azar, 30, 3000, 10000)
    print("De cada 100 cubos sorteados…         por igual   por multiplicaciones")
    for menos, mas in [(30, 100), (100, 300), (300, 1000), (1000, 3000)]:
        cuantos = [100 * np.mean((pesos >= menos) & (pesos < mas)) for pesos in (por_igual, por_veces)]
        print(f"   entre {menos:>4} y {mas:>4} gramos: {round(cuantos[0]):>15} {round(cuantos[1]):>18}")''', [
    '''    return np.exp(azar.uniform(np.log(menos), np.log(mas), cuantos))'''],
    "`np.exp(azar.uniform(np.log(menos), np.log(mas), cuantos))`.",
    "Sorteando por igual, dos de cada tres cubos pesan más de un kilo, y los ligeros casi no salen: la mano ni los conocería. Y es que de 30 a 60 gramos hay **el doble**, y de 2030 a 2060 no hay nada. Para cosas que van de poco a mucho (pesos, tamaños, fuerzas), sortea por multiplicaciones.",
    titulo="Por multiplicaciones"), md('''
> **Para recordar:** la variedad que no sale en el sorteo no existe para quien aprende.

**Buen sitio para parar.**
'''), md('''
## 4. El precio de la variedad

Ahora practicamos con muchas cosas sorteadas, y buscamos la fuerza que saca **mejor nota por término medio**. Se prueban todas las fuerzas, y a la mejor.
'''), *turno('''
`notas` es una tabla: una fila por fuerza probada y una columna por cosa. La nota de una fuerza es la media de su fila. Quédate con el puesto de la mayor: `np.argmax(notas.mean(axis=1))`.
''', '''def el_mejor_puesto(notas):
    return ...

prueba = np.array([[1.0, 0.0], [0.7, 0.7], [0.2, 0.2]])
comprueba(int(respuesta_de(el_mejor_puesto, prueba)) if hecho(el_mejor_puesto, prueba) else Ellipsis, 1)
listo_3 = listo_2 and hecho(el_mejor_puesto, prueba)

FUERZAS = np.linspace(0.1, 20, 400)
def entrenar(pesos, roces):
    """La fuerza que saca mejor nota, por término medio, con esas cosas."""
    return FUERZAS[el_mejor_puesto(nota(FUERZAS[:, None], pesos[None], roces[None]))]

if listo_3:
    azar = np.random.default_rng(2)
    examen = sorteo_por_veces(azar, 30, 600, 4000), azar.uniform(0.3, 1.0, 4000)
    practica = {"un solo vaso": (np.array([200.0]), np.array([0.5])),
                "de 100 a 300 gramos": (sorteo_por_veces(azar, 100, 300, 2000), azar.uniform(0.4, 0.6, 2000)),
                "de 30 a 600": (sorteo_por_veces(azar, 30, 600, 2000), azar.uniform(0.3, 1.0, 2000)),
                "solo cosas de 2 a 3 kilos": (sorteo_por_veces(azar, 2000, 3000, 2000), azar.uniform(0.8, 1.0, 2000))}
    print("ha practicado con…           aprieta     nota con su vaso     en el examen (30 a 600 gramos): se le caen   nota")
    for nombre, (pesos, roces) in practica.items():
        f = entrenar(pesos, roces)
        print(f"{nombre:<27} {con_coma(f):>5} N {con_coma(nota(f, 200, 0.5), 2):>16} {round(100 * np.mean(~aguanta(f, *examen))):>34} de 100 {con_coma(nota(f, *examen).mean(), 2):>10}")''', [
    '''    return np.argmax(notas.mean(axis=1))'''],
    "`np.argmax(notas.mean(axis=1))`.",
    "Aquí está todo. El que ha practicado con variedad aprieta casi el doble que el especialista. En el examen se le caen tres veces menos cosas, y saca mejor nota. ¿Y qué ha pagado? Mira la columna de en medio: con **el vaso de siempre** ya no es el mejor, 0,81 contra 0,90. La última fila es la variedad **equivocada**: quien solo ha visto cosas de tres kilos no tira nada, pero lo aprieta todo como si pesara tres kilos.",
    titulo="El mejor de media"), md('''
En P6.3 también se pagó. Con el cubo de siempre, la mano especialista hace 39 newtons entre todos sus toques, y la que ha practicado con variedad, 50. Son 11 newtons de más, todo el rato, por si acaso.

> **Para recordar:** el generalista no es mejor en nada. Es menos malo en todo.
'''), md('''
## 5. Quien se fija

Hay una manera de no pagar. Antes de levantar la cosa, tira de ella **un poquito**. ¿Resbala? Aprieta algo más, y vuelve a tirar. Cuando deje de resbalar, para. Sin saber lo que pesa ni de qué está hecha, tienes la fuerza justa. Para esa cosa y para cualquiera.

El generalista aprieta igual con todo. El que se fija aprieta **distinto con cada cosa**, porque el primer tirón le ha contado qué tiene entre los dedos.
'''), *turno('''
Escribe un paso: si resbala, aprieta un 20 % más, `aprieta * 1.2`; si no, igual. En una línea: `aprieta * 1.2 if resbala else aprieta`.
''', '''def un_tiron(aprieta, resbala):
    return ...

comprueba([respuesta_de(un_tiron, 10, True), respuesta_de(un_tiron, 10, False)] if hecho(un_tiron, 10, True) else Ellipsis, [12.0, 10])
listo_4 = listo_3 and hecho(un_tiron, 10, True)
if listo_4:
    def tantear(peso, roce):
        aprieta, tirones = 0.2, 0
        while not aguanta(aprieta, peso, roce):
            aprieta, tirones = un_tiron(aprieta, True), tirones + 1
        return un_tiron(aprieta, False), tirones
    tanteos = np.array([tantear(peso, roce) for peso, roce in zip(*examen)])
    print("En el examen…            se le caen    aprieta de media    nota")
    for nombre, f in [("el especialista", especialista), ("el generalista", entrenar(*practica["de 30 a 600"])), ("el que se fija", tanteos[:, 0])]:
        print(f"   {nombre:<18} {round(100 * np.mean(~aguanta(f, *examen))):>6} de 100 {con_coma(np.mean(f)):>15} N {con_coma(nota(f, *examen).mean(), 2):>10}")
    print("Tirones que necesita, de media:", con_coma(tanteos[:, 1].mean(), 0))''', [
    '''    return aprieta * 1.2 if resbala else aprieta'''],
    "`aprieta * 1.2 if resbala else aprieta`.",
    "El que se fija no tira nada, es el que **menos** aprieta de media y saca la mejor nota. No es más fuerte, ni ha practicado más. Tiene algo que los otros no tienen: noticias de **esta** cosa. Le han costado unos diez tirones. Y para aprovecharlas necesita algo más, tan evidente que cuesta verlo: **acordarse** del tirón anterior.",
    titulo="Un tirón para saber"), md('''
> **Para recordar:** la variedad enseña a no fiarse. La memoria enseña en qué mundo estás.

## 6. Historias de verdad

- **2017.** Un equipo de OpenAI y Berkeley, con Josh Tobin, enseña a una red a encontrar objetos usando solo imágenes de simulador con colores y luces **absurdos**, sorteados. Funciona en fotos reales. Para la red, la realidad es un sorteo más.
- **2018.** OpenAI enseña a una mano Shadow, de cinco dedos, a girar un cubo. Entrena en simulación, sorteando pesos, roces, tamaños y retrasos. Y le da **memoria** a la red. Sin memoria funciona bastante peor en la mano de verdad.
- **2019.** Con la misma mano, un cubo de Rubik. En vez de fijar cuánta variedad hay, la van **subiendo** conforme la mano aprende. Lo haremos en 6.6.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Entrenar en el mundo medio | Falla en la mitad de los de verdad: los de encima de la media | Sortea |
| Sortear pesos «por igual» | Casi todos salen pesados | Por multiplicaciones |
| Variar por variar | Un robot mediocre en todas partes | Varía lo que no sabes, y solo lo que haga falta |
| Mirar la nota del entrenamiento | La del generalista es **peor**, y él es mejor | Examina a los dos en los mismos mundos nuevos |

## 8. Qué está simplificado

- **Un solo número.** Aquí se elige una fuerza y ya está. La mano elige 16, y muchas veces por segundo.
- **Sorteamos lo que se nos ha ocurrido.** Si el mundo de verdad se diferencia en algo que no has sorteado, no hay garantía ninguna. En la etapa 13 lo probaremos a mala idea.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `FUERZAS[:, None]`, `pesos[None]` | Hace una tabla: cada fuerza con cada cosa |
| `np.log`, `np.exp` | El exponente, y deshacerlo. Uno es la vuelta del otro (C3.5) |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Aleatorización de dominio | Sortear cómo es el mundo en cada intento de entrenamiento. *Domain randomization* |
| Especialista | Quien solo ha practicado en un mundo |
| Generalista | Quien hace lo que menos falla por término medio |

**Sigue en P6.4**: una red que se fija.
''')]
