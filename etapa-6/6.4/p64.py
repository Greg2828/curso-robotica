"""El cuaderno P6.4: sopesar un cubo, y una red con memoria que deduce el peso y el roce. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun6 import PALMA, SOPESAR, VARIADAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
import torch.nn.functional as F
from torch import nn

def cubos_variados(azar, cuantos):
    """Pesos de 30 a 400 gramos y roces de 0,12 a 1,2, sorteados por multiplicaciones (C6.3)."""
    return 30 * (400 / 30) ** azar.random(cuantos), 0.12 * 10 ** azar.random(cuantos)

class Red(nn.Module):
    """Mira, recuerda y contesta. Con `memoria=False` se le borra lo que recordaba antes de cada mirada: es la misma red, sin ayer."""
    def __init__(self, entran=24, memoria=True, recuerda=32):
        super().__init__()
        self.mira, self.vuelve, self.contesta = nn.Linear(entran, recuerda), nn.Linear(recuerda, recuerda), nn.Linear(recuerda, 2)
        self.con_memoria, self.recuerda = memoria, recuerda

    def forward(self, miradas):
        memoria, respuestas = torch.zeros(len(miradas), self.recuerda), []
        for instante in range(miradas.shape[1]):
            if not self.con_memoria:
                memoria = torch.zeros(len(miradas), self.recuerda)
            memoria = memoria_nueva(self.mira(miradas[:, instante]), self.vuelve(memoria))
            respuestas.append(self.contesta(memoria))
        return torch.stack(respuestas, dim=1)

class Adivina:
    """Una red entrenada para decir el peso y el roce después de cada mirada."""
    def __init__(self, miradas, pesos, roces, memoria=True, columnas=range(24), vueltas=700):
        self.columnas = list(columnas)
        x, y = miradas[:, :, self.columnas], np.log(np.stack([pesos, roces], axis=1))
        self.media, self.ancho = x.mean(axis=0), x.std(axis=0) + 0.05                # cada mirada se compara con las de su mismo instante
        self.centro, self.reparto = y.mean(axis=0), y.std(axis=0)
        torch.manual_seed(0)
        self.red = Red(len(self.columnas), memoria)
        x, y = self.preparar(miradas), torch.tensor((y - self.centro) / self.reparto, dtype=torch.float32)
        ajusta = torch.optim.Adam(self.red.parameters(), lr=0.003, weight_decay=0.001)
        for vuelta in range(vueltas):
            unos = torch.randint(0, len(x), (128,))
            dice = self.red(x[unos] + 0.05 * torch.randn_like(x[unos]))              # un poco de ruido, para que no se los aprenda de memoria
            error = F.mse_loss(dice, y[unos, None].expand(-1, x.shape[1], -1))
            ajusta.zero_grad()
            error.backward()
            nn.utils.clip_grad_norm_(self.red.parameters(), 1.0)
            ajusta.step()

    def preparar(self, miradas):
        return torch.tensor((miradas[:, :, self.columnas] - self.media) / self.ancho, dtype=torch.float32)

    def decir(self, miradas):
        """El peso (en gramos) y el roce que cree, después de cada mirada: cubos x miradas x 2."""
        with torch.no_grad():
            return np.exp(self.red(self.preparar(miradas)).numpy() * self.reparto + self.centro)

def cinta(semilla, cuantas=400):
    """Una cinta de cajas iguales por fuera. Una de cada diez va vacía. Devuelve su peso, si está vacía, y lo que siente la mano al sopesarla."""
    azar = np.random.default_rng(semilla)
    vacias = azar.random(cuantas) < 0.1
    pesos = np.where(vacias, azar.uniform(40, 70, cuantas), azar.uniform(150, 350, cuantas))
    roces = 0.12 * 10 ** azar.random(cuantas)
    return pesos, vacias, sopesar_muchos(pesos, roces, semilla)

def sopesar_muchos(pesos, roces, semilla):
    """De 200 en 200, que así caben en la memoria del ordenador."""
    return np.concatenate([sopesar(pesos[a:a + 200], roces[a:a + 200], semilla + a)[1] for a in range(0, len(pesos), 200)])

print("Taller listo.")
'''

P = [md(r'''
# P6.4 · Sopesar

**Etapa 6, sujeta. Cuaderno de práctica.** Va después de C6.3.

## Qué vas a hacer hoy

Te dan un cartón de leche. ¿Está lleno? Lo miras, y no lo sabes. Lo mueves un poco arriba y abajo, y ya lo sabes. Eso es **sopesar**.

En una fábrica pasa cada día. Por la cinta vienen cajas iguales, todas cerradas. Una de cada diez va **vacía**, y nadie quiere que le llegue al cliente. La cámara no puede ayudar: por fuera son la misma caja.

Hoy la mano va a menear cada una un segundo, y va a adivinar cuánto pesa. Para eso le hace falta algo que nunca ha tenido: **acordarse** de lo que acaba de pasar.

1. Verás que una foto no basta.
2. Construirás una red con memoria.
3. La pondrás a competir con la misma red **sin** memoria, y contaréis los euros que pierde cada una.
4. Mirarás en qué momento del meneo se da cuenta de lo que tiene en la mano.

Hay cinco «✏ Tu turno». Calcula dos horas y media; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Se ve el peso en una foto?", "No. Dos cubos iguales por fuera pueden pesar distinto (P6.3)."),
    ("¿Qué necesita quien se fija?", "Acordarse del tirón anterior (C6.3)."),
    ("¿Cómo se elige con probabilidades?", "Multiplicando lo que ganas o pierdes por lo probable que es (C4.6)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + PALMA + VARIADAS + SOPESAR + EXTRA, True), md(r'''
## 2. Un segundo de meneo

`sopesar` cierra la mano **floja**, con el cubo dentro, y la inclina 35 grados a un lado y 35 al otro. Al terminar **abre**, y el cubo se queda en la palma, como al principio. Mientras, 14 veces, apunta lo que siente:

| Sentido | Números | Qué dicen |
|---|---|---|
| El ojo | 2 | En qué píxel está el cubo |
| Los motores | 16 | En qué ángulo está cada uno **de verdad**, que no es donde se le ha mandado |
| La piel | 4 | Cuántos newtons nota cada yema |

(Y otros dos que ya sabe: cuánto se ha inclinado, y qué mirada es.)

Vamos a sopesar cinco cubos **iguales por fuera**. Fíjate primero en las miradas 1 y 14, y luego en las de en medio.
'''), code('''pesos_5, roces_5 = np.array([40, 40, 150, 380, 380]), np.array([0.2, 1.0, 0.5, 0.2, 1.0])
manos_5, sentido_5 = sopesar(pesos_5, roces_5, 1)
fig, cuadros = plt.subplots(1, 3, figsize=(13, 3.2))
for cual, color in enumerate([ROJO, "#f0a0a0", GRIS, AZUL, "#90b8f0"]):
    letrero = f"{pesos_5[cual]} g, roce {con_coma(roces_5[cual])}"
    cuadros[0].plot(range(1, 15), sentido_5[cual, :, 0], "o-", color=color, markersize=3, label=letrero)
    cuadros[1].plot(range(1, 14), np.abs(sentido_5[cual, :13, 2:18] - sentido_5[cual, 0, 2:18]).sum(axis=1), "o-", color=color, markersize=3)
    cuadros[2].plot(range(1, 15), sentido_5[cual, :, 18:22].sum(axis=1), "o-", color=color, markersize=3)
for cuadro, titulo in zip(cuadros, ["el ojo: columna del cubo", "los motores: grados que han cedido, hasta la 13", "la piel: newtons"]):
    cuadro.set_title(titulo, fontsize=10)
    cuadro.set_xlabel("mirada")
cuadros[0].legend(fontsize=7)
plt.tight_layout()
plt.show()'''), md('''
En la mirada 1 casi todas las rayas salen del mismo sitio. En la 14, con la mano otra vez abierta, tampoco hay nada que ver en los dedos. Lo interesante está **en medio**:

- **Los motores.** El cubo gris (150 g) y el azul oscuro (380 g) empujan los dedos entre 3 y 6 grados. Los de 40 g, entre 1 y 2.
- **El ojo.** El azul oscuro pesa mucho y además resbala: se pasea de un lado a otro.
- **La piel** apenas se entera: con la mano floja, las yemas casi no tocan.

Y fíjate en el azul **claro**: pesa 380 gramos y mueve los dedos como si pesara 40. Es de goma: se queda agarrado a la palma, y los dedos no tienen que sujetarlo. O sea, que el peso solo se nota **si el cubo se mueve**. No va a ser un examen fácil.
'''), md(r'''
## 3. Una red que se acuerda

Hasta hoy, tus redes recibían unos números y contestaban. Esta recibe **dos cosas** en cada mirada: lo que ve ahora, y **lo que ella misma escribió** en la mirada anterior. Eso que escribe son 32 números. Nadie le dice qué tiene que apuntar.

```text
   mirada 1          mirada 2          mirada 3
      │                 │                 │
      ▼                 ▼                 ▼
   ┌─────┐  memoria  ┌─────┐  memoria  ┌─────┐
   │ red │ ────────► │ red │ ────────► │ red │ ────► …
   └─────┘           └─────┘           └─────┘
      │                 │                 │
      ▼                 ▼                 ▼
  «pesa 200»        «pesa 120»        «pesa 95»
```

Es **la misma red** las catorce veces, con los mismos pesos. Solo cambia lo que lleva apuntado. Se llama **red recurrente**.
'''), *turno('''
Escribe la línea que mezcla lo nuevo con lo viejo. Se suman, y se doblan con la tangente para que nunca pasen de 1: `torch.tanh(lo_que_ve + lo_que_recuerda)`.
''', '''def memoria_nueva(lo_que_ve, lo_que_recuerda):
    return ...

prueba = torch.tensor([0.5, -2.0]), torch.tensor([0.5, -3.0])
comprueba(numeros(respuesta_de(memoria_nueva, *prueba).numpy(), 2) if hecho(memoria_nueva, *prueba) else Ellipsis, [0.76, -1.0])
listo_1 = hecho(memoria_nueva, *prueba)''', [
    '''    return torch.tanh(lo_que_ve + lo_que_recuerda)'''],
    "`torch.tanh(lo_que_ve + lo_que_recuerda)`.",
    "Esa suma es todo el invento. Lo que ve y lo que recuerda entran mezclados, y sale una memoria nueva que irá a la mirada siguiente.",
    titulo="Lo nuevo y lo viejo"), md('''
Ahora, la experiencia: 1200 cubos sorteados, de 30 a 400 gramos, y con roces de jabón a goma. La mano los sopesa todos, y en el simulador sabemos lo que pesaba cada uno. Tarda un minuto.
'''), code('''if listo_1:
    empieza, azar = time.time(), np.random.default_rng(64)
    pesos, roces = cubos_variados(azar, 1200)
    sentido = sopesar_muchos(pesos, roces, 100)
    print(f"1200 cubos sopesados en {round(time.time() - empieza)} segundos: una tabla de {' x '.join(str(n) for n in sentido.shape)} (cubos, miradas y números)")'''), md('''
## 4. ¿Cuánto pesa? Con memoria y sin ella

Entrenamos dos redes con los mismos 1200 cubos. Son **la misma red**. La única diferencia es que a una le borramos los 32 números antes de cada mirada. No tiene ayer.

Mira sobre todo la mirada 14, la de la mano abierta: es cuando hay que decidir.
'''), *turno('''
¿Cómo se mide si adivina bien? Que se equivoque de 30 a 60 gramos es grave, y de 330 a 360, no. Mejor en **veces**: cuántas veces mayor es lo que dice que la verdad, o al revés. Con logaritmos sale sola: `np.exp(np.abs(np.log(dice) - np.log(verdad)).mean())`.
''', '''def cuantas_veces(dice, verdad):
    """1 es perfecto. 2 es equivocarse, de media, al doble o a la mitad."""
    return ...

prueba = np.array([60.0, 100.0]), np.array([30.0, 200.0])
comprueba(limpio(respuesta_de(cuantas_veces, *prueba)) if hecho(cuantas_veces, *prueba) else Ellipsis, 2.0)
listo_2 = listo_1 and hecho(cuantas_veces, *prueba)
if listo_2:
    empieza = time.time()
    redes = {"sin memoria": Adivina(sentido, pesos, roces, memoria=False), "con memoria": Adivina(sentido, pesos, roces)}
    print(f"Entrenadas en {round(time.time() - empieza)} segundos. Las examinamos con 200 cubos nuevos")
    pesos_n, roces_n = cubos_variados(np.random.default_rng(65), 200)
    sentido_n = sopesar_muchos(pesos_n, roces_n, 65)
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 3.2))
    for (nombre, red), color in zip(redes.items(), [ROJO, VERDE]):
        dice = red.decir(sentido_n)
        for cuadro, columna, verdad in [(cuadros[0], 0, pesos_n), (cuadros[1], 1, roces_n)]:
            cuadro.plot(range(1, 15), [cuantas_veces(dice[:, instante, columna], verdad) for instante in range(14)], "o-", color=color, label=nombre)
        print(f"{nombre}: al acabar el meneo se equivoca {con_coma(cuantas_veces(dice[:, -1, 0], pesos_n), 2)} veces en el peso y {con_coma(cuantas_veces(dice[:, -1, 1], roces_n), 2)} en el roce")
    for cuadro, titulo in zip(cuadros, ["el peso: cuántas veces se equivoca", "el roce"]):
        cuadro.set_title(titulo, fontsize=10)
        cuadro.set_xlabel("mirada")
        cuadro.set_ylim(1, None)
    cuadros[0].legend()
    plt.show()''', [
    '''    return np.exp(np.abs(np.log(dice) - np.log(verdad)).mean())'''],
    "`np.exp(np.abs(np.log(dice) - np.log(verdad)).mean())`.",
    "Mira la roja. Durante el meneo algo pilla: si el cubo se ha escurrido, se ve dónde está. Pero en la mirada 14 la mano abre, el cubo vuelve a la palma, y la red sin memoria **se queda en blanco**. Se equivoca lo mismo que si dijera siempre un peso de en medio. A la verde le da igual: lo que hacía falta lo apuntó en las cuatro o cinco primeras miradas, y ahí sigue.",
    titulo="Equivocarse en veces"), md('''
> **Para recordar:** el peso no está en ninguna mirada. Está **entre** las miradas.

**Buen sitio para parar.**
'''), md('''
## 5. ¿Va vacía?

La mano dice «80 gramos». ¿Está vacía la caja? No lo sabes seguro: a veces se equivoca. Lo que quieres es una **probabilidad**.

Hay una manera muy honrada de sacarla: mirar qué pasó **ayer**. Ayer pasaron 400 cajas, y al final del día se abrieron todas. Busca las 25 que a la mano le parecieron más iguales a esta. ¿Cuántas iban vacías? Si eran 20 de 25, ya tienes tu probabilidad: 0,8.
'''), *turno('''
`parecidas` son los puestos de las 25 cajas de ayer más parecidas, y `vacias_ayer` dice cuáles iban vacías (verdadero vale 1, y falso, 0). La probabilidad es la media de esas 25: `vacias_ayer[parecidas].mean()`.
''', '''def prob_de_vacia(creido, creidos_ayer, vacias_ayer):
    parecidas = np.argsort(np.abs(np.log(creidos_ayer) - np.log(creido)))[:25]
    return ...

prueba = 50.0, np.concatenate([np.full(25, 52.0), np.full(75, 200.0)]), np.concatenate([np.ones(20), np.zeros(80)])
comprueba(limpio(respuesta_de(prob_de_vacia, *prueba)) if hecho(prob_de_vacia, *prueba) else Ellipsis, 0.8)
listo_3 = listo_2 and hecho(prob_de_vacia, *prueba)
if listo_3:
    pesos_ayer, vacias_ayer, sentido_ayer = cinta(7)
    print(f"Ayer pasaron 400 cajas, y {vacias_ayer.sum()} iban vacías")
    for nombre, red in redes.items():
        creidos_ayer = red.decir(sentido_ayer)[:, -1, 0]
        print(f"   {nombre}: " + "; ".join(f"si la mano dice {gramos} gramos, va vacía con probabilidad {con_coma(prob_de_vacia(gramos, creidos_ayer, vacias_ayer), 2)}" for gramos in [60, 100, 200]))''', [
    '''    return vacias_ayer[parecidas].mean()'''],
    "`vacias_ayer[parecidas].mean()`.",
    "Mira las dos filas. Cuando la mano **con** memoria dice «60 gramos», acierta 8 de cada 10 veces: es una pista buenísima. Cuando dice «200», no hay ni una vacía. La mano sin memoria dice lo que sea, y la probabilidad casi no se mueve: su palabra no vale nada, y preguntar a ayer lo **descubre**. Por eso es una manera honrada: no hace falta creerse lo que dice la red, se comprueba.",
    titulo="Preguntar a ayer"), md('''
Queda decidir. Abrir una caja para mirar cuesta **1 euro** (y si iba vacía, se cambia). Mandar una vacía a un cliente cuesta **10 euros**. ¿Cuándo sale a cuenta abrirla? Cuando lo que esperas perder si **no** la abres es más de 1 euro.
'''), *turno('''
Lo que esperas perder si no la abres es la probabilidad por lo que cuesta: `probabilidad * 10`. Escribe la comparación con el euro que cuesta abrir: `probabilidad * 10 > 1`.
''', '''def merece_abrirla(probabilidad):
    return ...

comprueba([bool(respuesta_de(merece_abrirla, p)) for p in [0.05, 0.3, 0.9]] if hecho(merece_abrirla, 0.5) else Ellipsis, [False, True, True])
listo_4 = listo_3 and hecho(merece_abrirla, 0.5)

def jornada(red, semilla):
    """Un día de 400 cajas nuevas. Devuelve cuántas abre, cuántas vacías se le escapan, cuántas había, y los euros que se pierden."""
    _, vacias, sentido_hoy = cintas[semilla]
    creidos_ayer = redes[red].decir(sentido_ayer)[:, -1, 0]
    abre = np.array([bool(merece_abrirla(prob_de_vacia(creido, creidos_ayer, vacias_ayer))) for creido in redes[red].decir(sentido_hoy)[:, -1, 0]])
    escapan = np.sum(vacias & ~abre)
    return abre.sum(), escapan, vacias.sum(), abre.sum() + 10 * escapan

if listo_4:
    cintas = {66: cinta(66)}
    vacias_hoy = cintas[66][1].sum()
    print(f"Hoy pasan 400 cajas, y {vacias_hoy} van vacías\\n")
    print("                            abre    se le escapan    se pierden")
    print(f"mandarlas todas sin mirar  {0:>5} {vacias_hoy:>12} {10 * vacias_hoy:>14} euros")
    print(f"abrirlas todas             {400:>5} {0:>12} {400:>14} euros")
    for red in redes:
        abre, escapan, _, euros = jornada(red, 66)
        print(f"la mano {red:<18} {abre:>5} {escapan:>12} {euros:>14} euros")
    print(f"quien lo supiera todo      {vacias_hoy:>5} {0:>12} {vacias_hoy:>14} euros")''', [
    '''    return probabilidad * 10 > 1'''],
    "`probabilidad * 10 > 1`.",
    "Fíjate en la cuarta fila. La mano sin memoria abre 146 cajas, más de la tercera parte, y aun así se le escapan 17 vacías: 316 euros, casi como no mirar. La que se acuerda abre 56 y se le escapan 5: 106 euros. No es perfecta, y no hace falta. Fíjate también en que abre de más **a propósito**: con un error diez veces más caro que el otro, le basta una sospecha de 1 entre 10 para abrir.",
    titulo="Un euro o diez"), md('''
## 6. Lo que ve la mano

¿Con qué sentido adivina? Entrenamos otras tres redes con memoria. Una solo tiene el ojo; otra, solo los motores; y la otra, solo la piel.
'''), code('''if listo_4:
    print("Se equivoca, al acabar el meneo…       en el peso    en el roce")
    for nombre, columnas in [("solo con el ojo", [0, 1, 22, 23]), ("solo con los motores", range(2, 18)), ("solo con la piel", [18, 19, 20, 21, 22, 23]), ("con todo", range(24))]:
        red = redes["con memoria"] if nombre == "con todo" else Adivina(sentido, pesos, roces, columnas=columnas)
        dice = red.decir(sentido_n)[:, -1]
        print(f"   {nombre:<30} {con_coma(cuantas_veces(dice[:, 0], pesos_n), 2):>10} veces {con_coma(cuantas_veces(dice[:, 1], roces_n), 2):>8} veces")
    print(f"   {'diciendo siempre lo de en medio':<30} {con_coma(cuantas_veces(np.full(200, np.median(pesos)), pesos_n), 2):>9} veces {con_coma(cuantas_veces(np.full(200, np.median(roces)), roces_n), 2):>8} veces")'''), md('''
Cada sentido sabe una cosa:

- **El ojo sabe el roce**, y del peso, muy poco. Ve si el cubo se escurre, y eso es resbalar.
- **Los motores saben el peso.** No tienen piel: notan que se les ha mandado un ángulo y no llegan, porque algo empuja. En las personas hay un sentido igual, en los músculos y los tendones. Se llama **propiocepción**, y es con el que notas si el cartón está lleno.
- **La piel no sabe casi nada**, aquí. Con la mano floja, las yemas tocan poco. No quiere decir que no sirva: en 4.4 era la que notaba el resbalón.

Es la relación entre el ojo y la mano en estado puro. El ojo mira el cubo, y la mano **se nota a sí misma**. Ninguno de los dos sabe lo que sabe el otro.
'''), md('''
## 7. La mente del robot

¿En qué momento se da cuenta? Cogemos cuatro cubos y le preguntamos después de **cada** mirada. La raya gris es la verdad.
'''), *turno('''
Queremos saber cuánto **cambia de idea** en cada mirada. `dice` tiene una fila por cubo y una columna por mirada, ya en logaritmos. Lo que cambia es la diferencia entre columnas seguidas, sin signo: `np.abs(np.diff(dice, axis=1))`. Y de ahí, la media de todos los cubos: `.mean(axis=0)`.
''', '''def cambios_de_idea(dice):
    return ...

prueba = np.array([[1.0, 3.0, 3.0], [1.0, 1.0, 2.0]])
comprueba(numeros(respuesta_de(cambios_de_idea, prueba)) if hecho(cambios_de_idea, prueba) else Ellipsis, [1.0, 0.5])
listo = listo_4 and hecho(cambios_de_idea, prueba)
if listo:
    dice = redes["con memoria"].decir(sentido_n)
    fig, cuadros = plt.subplots(1, 4, figsize=(13, 2.8), sharey=True)
    for cuadro, gramos in zip(cuadros, [40, 100, 200, 370]):
        cual = int(np.argmin(np.abs(np.log(pesos_n / gramos)) + 3 * (roces_n < 0.3)))
        cuadro.axhline(pesos_n[cual], color=GRIS, linestyle="--")
        cuadro.plot(range(1, 15), dice[cual, :, 0], "o-", color=VERDE)
        cuadro.set_yscale("log")
        cuadro.set_yticks([30, 60, 120, 240, 400], ["30", "60", "120", "240", "400"])
        cuadro.minorticks_off()
        cuadro.set_title(f"pesa {round(pesos_n[cual])} g", fontsize=10)
        cuadro.set_xlabel("mirada")
    cuadros[0].set_ylabel("lo que cree (gramos)")
    plt.show()
    for nombre, columna in [("el peso", 0), ("el roce", 1)]:
        print(f"Cambia de idea sobre {nombre} en las miradas:", " ".join(f"{con_coma(cambio, 2)}" for cambio in cambios_de_idea(np.log(dice[:, :, columna]))))''', [
    '''    return np.abs(np.diff(dice, axis=1)).mean(axis=0)'''],
    "`np.abs(np.diff(dice, axis=1)).mean(axis=0)`.",
    "Al principio dice a todos más o menos lo mismo, unos 100 gramos: es lo que se dice cuando no se sabe nada. Luego, en tres o cuatro miradas, los separa. Es la primera inclinación. Después casi no cambia: el resto del meneo solo confirma. Mira también lo que falla. El de 203 gramos se queda en 100. Y el de 371, en 240: tira hacia lo de en medio, porque cuando duda sale más barato no arriesgar.",
    titulo="Cuándo cambia de idea"), md('''
## 8. Dónde está el aprendizaje

Hay dos aprendizajes a la vez, y conviene no confundirlos.

- **El lento**, en los pesos de la red. Ha costado 1200 cubos, y ya no cambia.
- **El rápido**, en la memoria. Dura un segundo, y empieza de cero con cada cubo.

El lento ha aprendido **a aprender deprisa**. Así funcionan hoy muchas manos robóticas: se entrenan con miles de mundos en el simulador, y una red con memoria averigua en marcha en cuál de ellos ha caído.

**Con una persona.** Antes de levantar algo, tus dedos ya han elegido la fuerza por el aspecto. En cuanto despega, corrigen en una décima de segundo. Lo midieron Roland Johansson y Göran Westling en los años ochenta. Por eso una maleta vacía que creías llena sale volando.

**¿Y para apretar lo justo?** Era la idea primera: si sabe lo que pesa, que apriete lo que hace falta. Lo hemos medido, y con esta mano **no compensa**: ni sabiendo el peso y el roce exactos mejora apenas la nota de apretar siempre igual. Con dedos que ceden y un cubo que se coloca a su manera, pesa más la suerte de cómo ha caído. Saber algo solo vale si cambia lo que te conviene hacer. Es lo de C4.6.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Una red con memoria | En 6.7, 7.4 y 7.7 |
| Sopesar antes de actuar | En 7.8, donde la mano elegirá **cómo** palpar |
| Un error barato y otro caro | En 13.4 y en toda la etapa 16 |
| Borrarle la memoria y ver qué pasa | En 6.8 |
'''), md('''
## 9. Hito 6.4

**La memoria ahorra dinero.** Dos días nuevos, de 400 cajas cada uno. Entre los dos, la mano con memoria tiene que perder **menos de la mitad** de euros que la misma mano sin memoria, y se le puede escapar, como mucho, **una de cada cinco** vacías.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3, 4, 5 y 7")
    fallos = 1
else:
    perdido = {"con memoria": 0, "sin memoria": 0}
    escapadas = habia = 0
    for semilla in [640, 641]:
        cintas[semilla] = cinta(semilla)
        for red in perdido:
            abre, escapan, vacias, euros = jornada(red, semilla)
            perdido[red] += euros
            print(f"Día {semilla}, {red}: abre {abre} cajas, se le escapan {escapan} vacías de {vacias}, y pierde {euros} euros")
            if red == "con memoria":
                escapadas, habia = escapadas + escapan, habia + vacias
    parte = perdido["con memoria"] / perdido["sin memoria"]
    print(f"Con memoria pierde {round(100 * parte)} euros por cada 100 que pierde sin ella (tienen que ser menos de 50)", "" if parte < 0.5 else "  ← mal")
    print(f"Se le escapan {escapadas} de {habia} (como mucho, una de cada cinco)", "" if escapadas <= habia / 5 else "  ← mal")
    fallos = fallos + (parte >= 0.5) + (escapadas > habia / 5)

if fallos == 0:
    print("HITO 6.4 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.argsort(np.abs(...))[:25]` | Los puestos de los 25 más parecidos |
| `vacias & ~abre` | Vacías **y** sin abrir: las que se escapan |
| `redes[red].decir(sentido_hoy)[:, -1, 0]` | De todas las cajas, lo que cree después de la última mirada, y de eso, el peso |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `sopesar(pesos, roces, semilla)` | Un segundo de meneo. Devuelve las manos y lo que han sentido |
| `cinta(semilla)` | 400 cajas, una de cada diez vacía (de 40 a 70 gramos); las demás, de 150 a 350 |
| `Red` | La recurrente. Usa tu `memoria_nueva` |
| `Adivina` | Entrena una `Red` para que diga el peso y el roce |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Las dos redes salen iguales | ¿Tu `memoria_nueva` suma las **dos** cosas? |
| La abre siempre, o nunca | Repasa `merece_abrirla`: se compara con 1 euro |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Red recurrente | La que recibe también lo que ella escribió en el instante anterior. *RNN* |
| Memoria, o estado oculto | Esos números que se pasa a sí misma |
| Adaptarse | Cambiar lo que haces según lo que acabas de notar, sin cambiar los pesos de la red |

**Sigue en C6.4**, el cuaderno de ciencia: por qué la memoria se borra, y qué es una puerta.
''')]
