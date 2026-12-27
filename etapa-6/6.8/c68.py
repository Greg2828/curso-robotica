"""El cuaderno C6.8: qué dice y qué no dice una lesión. Testigos repetidos, equipos, reparto justo y volver a aprender. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import ANTORCHA, HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
import torch
import torch.nn.functional as F
from torch import nn
torch.set_num_threads(os.cpu_count() or 1)

def criar(entradas, respuestas, vueltas=400, red=None, tapada=None, fallan=()):
    """Una red pequeña, como la de C3.5. Con `red`, sigue entrenando la que le des; con `tapada`, tiene esa entrada a cero mientras aprende.
    `fallan` son entradas que de vez en cuando se quedan mudas mientras aprende, de una en una."""
    torch.manual_seed(0)
    red = red or nn.Sequential(nn.Linear(entradas.shape[1], 32), nn.Tanh(), nn.Linear(32, 32), nn.Tanh(), nn.Linear(32, 1))
    entradas, respuestas = torch.tensor(entradas, dtype=torch.float32), torch.tensor(respuestas, dtype=torch.float32)
    if tapada is not None:
        entradas = entradas.clone()
        entradas[:, tapada] = 0
    ajusta = torch.optim.Adam(red.parameters(), lr=0.005)
    for vuelta in range(vueltas):
        unos = torch.randint(0, len(entradas), (128,))
        ve = entradas[unos].clone()
        if fallan:
            cual = torch.randint(0, 2 * len(fallan), (128,))                         # la mitad de las veces falla uno
            for n, columna in enumerate(fallan):
                ve[cual == n, columna] = 0
        error = F.mse_loss(red(ve)[:, 0], respuestas[unos])
        ajusta.zero_grad()
        error.backward()
        ajusta.step()
    return red

def falla(red, entradas, respuestas, tapadas=()):
    """El error típico de la red, con esas entradas tapadas: puestas en lo normal, que es 0."""
    entradas = np.array(entradas)
    entradas[:, list(tapadas)] = 0
    with torch.no_grad():
        dice = red(torch.tensor(entradas, dtype=torch.float32))[:, 0].numpy()
    return float(np.sqrt(((dice - respuestas) ** 2).mean()))

print("Taller listo.")
'''

C = [md(r'''
# C6.8 · Lo que una lesión no dice

**Etapa 6, sujeta. Cuaderno de ciencia.** Acompaña a P6.8.

## Qué vas a entender hoy

Le quitas una pieza a la radio y empieza a pitar. ¿Esa pieza servía para que no pitara? No exactamente. Con las lesiones pasa lo mismo: dicen mucho, y es facilísimo leerlas mal.

1. Dos testigos que cuentan lo mismo: quitas uno, no pasa nada, y crees que sobraban los dos.
2. Un equipo: quitas uno, y se hunde todo. ¿Era él el importante?
3. Cómo repartir el mérito de una manera justa.
4. Qué pasa si después de la lesión le dejas **volver a aprender**.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Cómo se tapa un sentido sin engañar a la red?", "Poniéndolo en lo normal, no en un valor raro (P6.8)."),
    ("¿Qué hacían juntos dos sentidos que dicen lo mismo?", "Se promedian, y se equivocan menos (C4.6)."),
    ("Una sonda encuentra un dato dentro de la red. ¿Quiere decir que lo usa?", "No. Dice que está, no que se use (C3.10)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + ANTORCHA + CORRECTOR + EXTRA, True), md('''
## 2. Dos testigos

Tres sentidos quieren adivinar una cosa. El primero y el segundo dicen **lo mismo**, cada uno con su poquito de error. El tercero no sabe nada.

Mientras la red aprendía, a veces uno de los dos testigos se quedaba mudo. Así que ha aprendido a apañarse con el otro.
'''), *turno('''
El daño de una lesión es lo que falla de más: lo que falla **cortada** menos lo que falla **entera**. Escríbelo: `cortada - entera`.
''', '''def dano(entera, cortada):
    return ...

comprueba(limpio(respuesta_de(dano, 0.2, 0.7)), 0.5)
listo_1 = hecho(dano, 0.2, 0.7)

def tabla_de_danos(red, entradas, respuestas, nombres):
    entera = falla(red, entradas, respuestas)
    print(f"Entera falla {con_coma(entera, 2)}")
    for corte in [[0], [1], [2], [0, 1]]:
        print(f"   sin {' ni '.join(nombres[n] for n in corte):<26} hace un daño de {con_coma(dano(entera, falla(red, entradas, respuestas, corte)), 2)}")

if listo_1:
    azar = np.random.default_rng(68)
    cosa = azar.normal(size=3000)
    testigos = np.stack([cosa + 0.2 * azar.normal(size=3000), cosa + 0.2 * azar.normal(size=3000), azar.normal(size=3000)], axis=1)
    red_testigos = criar(testigos[:2000], cosa[:2000], 1500, fallan=(0, 1))
    tabla_de_danos(red_testigos, testigos[2000:], cosa[2000:], ["el primero", "el segundo", "el tercero"])''', [
    '''    return cortada - entera'''],
    "`cortada - entera`.",
    "Mira las cuatro filas. Quitar al primero casi no se nota: 0,04. Quitar al segundo, tampoco. Quitar al tercero, nada. Si cortas de uno en uno, concluyes que **ninguno de los tres hace falta**. Y al quitar a los dos primeros a la vez se hunde: 0,83. Cada uno tapaba la falta del otro.",
    titulo="El daño"), md('''
En un robot se hace **a propósito**: dos sensores que miden lo mismo, para que si uno se estropea no pase nada. Pero si después cortas de uno en uno para ver cuál importa, te dirán menos de lo que valen.

> **Para recordar:** «sin esto sigue funcionando» no quiere decir «esto no sirve».
'''), md('''
## 3. Un equipo

Ahora al revés. El primero dice cuánto, y el segundo dice hacia qué **lado**. La respuesta es uno **por** el otro. Ninguno sirve sin su compañero.
'''), *turno('''
La respuesta es el producto de los dos primeros sentidos: `sentidos[:, 0] * sentidos[:, 1]`.
''', '''def en_equipo(sentidos):
    return ...

prueba = np.array([[2.0, -1.0, 9.0], [3.0, 1.0, 9.0]]),
comprueba(numeros(respuesta_de(en_equipo, *prueba)) if hecho(en_equipo, *prueba) else Ellipsis, [-2.0, 3.0])
listo_2 = listo_1 and hecho(en_equipo, *prueba)
if listo_2:
    equipo = np.random.default_rng(69).normal(size=(3000, 3))
    respuestas = en_equipo(equipo)
    red_equipo = criar(equipo[:2000], respuestas[:2000], 1500)
    tabla_de_danos(red_equipo, equipo[2000:], respuestas[2000:], ["el primero", "el segundo", "el tercero"])''', [
    '''    return sentidos[:, 0] * sentidos[:, 1]'''],
    "`sentidos[:, 0] * sentidos[:, 1]`.",
    "Aquí pasa lo contrario. Quitar a cualquiera de los dos la hunde del todo: 0,97. Y quitar a los dos hace **el mismo** daño que quitar a uno. Si de cada lesión sacas «este vale 97», los dos juntos valdrían el doble de lo que hay. No es que cada uno lo sepa todo: es que solos no saben nada.",
    titulo="Uno por el otro"), md('''
Le pasa a tu mano de P6.4. Para saber el peso hacen falta los motores **y** la memoria. Quitas la memoria, y no sabe nada. Quitas los motores, y tampoco. ¿Dónde estaba el peso? En ninguno de los dos: en lo que hacen juntos.

**Buen sitio para parar.**
'''), md(r'''
## 4. Repartir el mérito

Tres amigos hacen un trabajo y cobran 100 euros. ¿Cuánto le toca a cada uno? En 1953, un matemático, Lloyd Shapley, dio con una manera justa. Imagina que van llegando **de uno en uno**. Apunta cuánto sube lo que se gana al llegar cada uno. Repítelo con **todos los órdenes** posibles de llegada, y haz la media.

Con dos, solo hay dos órdenes: o llega el primero, o llega el último.

$$\text{mérito de A} = \frac{(\text{A solo} - \text{nadie}) + (\text{los dos} - \text{B solo})}{2}$$
'''), *turno('''
Escríbelo: `((a_solo - nadie) + (los_dos - b_solo)) / 2`.
''', '''def merito(nadie, a_solo, b_solo, los_dos):
    """Lo que le toca a A. Los cuatro números son lo que se gana en cada caso."""
    return ...

comprueba([limpio(respuesta_de(merito, *caso)) for caso in [(0, 0, 0, 100), (0, 100, 100, 100), (0, 60, 20, 100)]] if hecho(merito, 0, 0, 0, 100) else Ellipsis, [50.0, 50.0, 70.0])
listo_3 = listo_2 and hecho(merito, 0, 0, 0, 100)
if listo_3:
    print("                        al cortar uno      mérito")
    for nombre, red, entradas, meta in [("dos testigos", red_testigos, testigos[2000:], cosa[2000:]), ("un equipo", red_equipo, equipo[2000:], respuestas[2000:])]:
        sabe = {corte: 1 - (falla(red, entradas, meta, corte) / meta.std()) ** 2 for corte in [(0, 1), (1,), (0,), ()]}       # 1 es saberlo todo; 0, nada
        for a, b, quien in [(0, 1, "el primero"), (1, 0, "el segundo")]:
            print(f"{nombre:<14} {quien}: {con_coma(100 * (sabe[()] - sabe[(a,)]), 0):>8} de 100 {con_coma(100 * merito(sabe[(0, 1)], sabe[(b,)], sabe[(a,)], sabe[()]), 0):>9} de 100")''', [
    '''    return ((a_solo - nadie) + (los_dos - b_solo)) / 2'''],
    "`((a_solo - nadie) + (los_dos - b_solo)) / 2`.",
    "A los testigos, cortar de uno en uno les daba 2 y 1 de cada 100: de risa. A los del equipo, 100 a cada uno: demasiado. El mérito les da a los cuatro **alrededor de 50**, y en los dos casos la suma es lo que de verdad hay para repartir. Shapley recibió el Nobel de Economía en 2012, y hoy su reparto es una de las maneras más usadas de explicar qué ha mirado una red.",
    titulo="Llegar primero, llegar último"), md('''
Tiene un precio. Con 3 sentidos hay que probar 8 combinaciones. Con 20, más de un millón. Por eso en la práctica se usa la cuesta, como en P6.8, o se prueban unos cuantos órdenes al azar.
'''), md('''
## 5. Volver a aprender

Tapar un sentido a una red **ya hecha** dice en qué se apoya **hoy**. No dice si podría vivir sin él. Para eso hay que dejar que aprenda otra vez, con el sentido tapado.
'''), *turno('''
Esta vez, la red **confiada**: se ha criado con los dos testigos siempre delante, sin que fallara ninguno. Tápale el primero y sigue entrenándola así. La función `criar` ya sabe: dale `red=copia` y `tapada=0`. Escribe la llamada: `criar(testigos[:2000], cosa[:2000], vueltas, red=copia, tapada=0)`.
''', '''def reaprender(copia, vueltas):
    """Sigue entrenando la copia, con el primer testigo tapado."""
    return ...

import copy
confiada = criar(testigos[:2000], cosa[:2000]) if listo_3 else None
listo = listo_3 and hecho(reaprender, copy.deepcopy(confiada), 1)
comprueba(type(respuesta_de(reaprender, copy.deepcopy(confiada), 1)).__name__ if listo else Ellipsis, "Sequential")
if listo:
    entera, cortada = falla(confiada, testigos[2000:], cosa[2000:]), falla(confiada, testigos[2000:], cosa[2000:], [0])
    print(f"Entera falla {con_coma(entera, 2)}. Recién cortada, {con_coma(cortada, 2)}")
    for vueltas in [5, 20, 100, 400]:
        print(f"   después de {vueltas:>3} vueltas aprendiendo sin él, {con_coma(falla(reaprender(copy.deepcopy(confiada), vueltas), testigos[2000:], cosa[2000:], [0]), 2)}")
    print(f"Lo mejor que se puede hacer con un solo testigo: {con_coma(np.sqrt(0.04 / 1.04), 2)}")''', [
    '''    return criar(testigos[:2000], cosa[:2000], vueltas, red=copia, tapada=0)'''],
    "`criar(testigos[:2000], cosa[:2000], vueltas, red=copia, tapada=0)`.",
    "Recién cortada falla casi cuatro veces más: 0,54. Pero con **cinco** vueltas ya va por 0,29, y con cien está donde lo mejor que se puede con un solo testigo. Así que la mayor parte del daño no era información perdida. Era **costumbre**: la red seguía repartiendo su confianza a medias entre uno que habla y otro que ya no está. Compárala con la del apartado 2, que se crió con testigos que fallaban a ratos: a esa, el corte casi no le hizo nada.",
    titulo="Sin el primero"), md('''
Es lo que hace una persona después de perder un dedo o la vista de un ojo. Al principio, casi todo el daño es por seguir contando con lo que ya no está.

> **Para recordar:** una lesión mide de qué **depende** hoy, no de qué sería capaz mañana.
'''), md('''
## 6. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| «Lo quito y no pasa nada: sobra» | A lo mejor hay otro que dice lo mismo | Quítalos también a la vez |
| «Lo quito y se hunde: el dato está ahí» | A lo mejor solo era uno del equipo | Prueba a quitar a los demás |
| Tapar con un valor imposible | La red se vuelve loca por lo raro, no por lo que falta | Tapa con lo normal |
| Cortar una sola red y sacar conclusiones | Otra con otra infancia se apoya en otra cosa | Varias (C5.8, P6.8) |

## 7. Qué está simplificado

- **Dos o tres sentidos.** En una red grande hay miles de piezas, y equipos de cientos. Encontrarlos es un campo de investigación entero. Se llama interpretabilidad.
- **Tapar con «lo normal».** Si dos sentidos van siempre juntos, poner uno en lo normal y dejar el otro como está crea una situación que no existe. Hay maneras más finas, como cambiarlo por el de otro cubo parecido.
'''), md('''
## 8. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Redundancia | Que dos cosas digan lo mismo |
| Valor de Shapley | El reparto justo: la media de lo que aporta cada uno en todos los órdenes de llegada |
| Plasticidad | Volver a aprender cuando falta una parte |

**Aquí acaba la etapa 6.** La mano sujeta, sopesa, gira y sabemos por qué. **Sigue en P7.1**: por fin se mueve de su sitio, y va a por las cosas.
''')]
