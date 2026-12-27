"""El cuaderno C6.4: redes recurrentes. Qué es una memoria de números, por qué se borra y para qué sirve una puerta. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import ANTORCHA, HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. Cajas que se empujan: se sabe con cuánta fuerza, y se ve su velocidad, un poco mal ---
import torch
import torch.nn.functional as F
from torch import nn
torch.set_num_threads(os.cpu_count() or 1)
RATO = 0.1                                                   # segundos entre dos miradas

def empujar_cajas(cuantas, semilla, miradas=20):
    """Cajas de 0,2 a 5 kilos sobre hielo. Devuelve lo que se ve (cajas x miradas x 2: fuerza y velocidad) y las masas, en kilos."""
    azar = np.random.default_rng(semilla)
    masas = 0.2 * 25 ** azar.random(cuantas)
    fuerzas = azar.uniform(-4, 4, (cuantas, miradas))
    velocidades = azar.uniform(-1, 1, (cuantas, 1)) + np.cumsum(fuerzas * RATO / masas[:, None], axis=1)
    antes = np.concatenate([velocidades[:, :1] - fuerzas[:, :1] * RATO / masas[:, None], velocidades[:, :-1]], axis=1)
    return np.stack([fuerzas, antes + azar.normal(0, 0.03, antes.shape)], axis=2), masas

print("Taller listo.")
'''

C = [md(r'''
# C6.4 · Una red que se acuerda

**Etapa 6, sujeta. Cuaderno de ciencia.** Acompaña a P6.4.

## Qué vas a entender hoy

Todas las redes que has hecho hasta ahora viven en el instante. Les das unos números, contestan, y se olvidan. Mañana, los mismos números y la misma respuesta. No hay ayer.

En P6.4 la mano ha tenido que **acordarse** de lo que ha pasado para saber cuánto pesa el cubo. Hoy verás de qué está hecha esa memoria:

1. Qué preguntas no se pueden contestar con una sola mirada.
2. Una memoria de un solo número, y por qué se borra o estalla.
3. El arreglo: una **puerta**.
4. Una red con memoria entrenada por ti, contra otra sin ella.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es una red, en una frase?", "Multiplicar, sumar y doblar, varias veces (C3.4)."),
    ("¿Cómo aprende una red?", "Baja la cuesta del error, pasito a pasito (C3.5)."),
    ("¿Qué dice la segunda ley de Newton?", "Fuerza = masa × aceleración (C1.3)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + ANTORCHA + CORRECTOR + EXTRA, True), md(r'''
## 2. Una pregunta que no cabe en una foto

Hay una caja sobre hielo. Alguien la empuja con fuerzas distintas, 10 veces por segundo. Tú ves la fuerza y la velocidad de la caja **ahora mismo**: 2 newtons, 0,6 metros por segundo. ¿Cuánto pesa?

No se puede saber. Una caja pesada que ya venía deprisa y una ligera recién empujada dan la misma foto. Hace falta ver cómo **cambia** la velocidad con el empujón. O sea: dos miradas. Con dos, Newton hace el resto:

$$\text{masa} = \frac{\text{fuerza} \cdot \text{tiempo}}{\text{cambio de velocidad}}$$
'''), *turno('''
Escríbelo: `fuerza * RATO / (velocidad_despues - velocidad_antes)`.
''', '''def masa_con_dos_miradas(fuerza, velocidad_antes, velocidad_despues):
    return ...

comprueba(limpio(respuesta_de(masa_con_dos_miradas, 2.0, 0.5, 0.7)), 1.0)
listo_1 = hecho(masa_con_dos_miradas, 2.0, 0.5, 0.7)
if listo_1:
    visto, masas = empujar_cajas(5, 1)
    fuerza, velocidad = visto[:, :, 0], visto[:, :, 1]
    print("de verdad    con las miradas 1 y 2    2 y 3    3 y 4    4 y 5")
    for caja in range(5):
        cuentas = [masa_con_dos_miradas(fuerza[caja, n], velocidad[caja, n], velocidad[caja, n + 1]) for n in range(4)]
        print(f"{con_coma(masas[caja]):>6} kg " + "".join(f"{con_coma(cuenta):>14}" if n == 0 else f"{con_coma(cuenta):>9}" for n, cuenta in enumerate(cuentas)))''', [
    '''    return fuerza * RATO / (velocidad_despues - velocidad_antes)'''],
    "`fuerza * RATO / (velocidad_despues - velocidad_antes)`.",
    "La fórmula es exacta, y aun así mira qué disparates: la caja de 4,3 kilos sale unas veces de 1 y otras de 6, y una de las ligeras sale **negativa**. La culpa es del ojo, que se equivoca un poquito al medir la velocidad. Al restar dos velocidades casi iguales, queda sobre todo el error. Con una pareja de miradas no basta. Hay que juntar **muchas**, y para juntarlas hay que acordarse.",
    titulo="Newton con dos miradas"), md('''
## 3. Una memoria de un número

La memoria más pequeña del mundo es **un número** que se guarda de un instante al siguiente. En cada instante pasan dos cosas: se queda con una parte de lo que tenía, y le suma lo que llega.
'''), *turno('''
Escríbelo: `guarda * memoria + llega`. `guarda` es la parte que conserva: 1 es todo; 0,5, la mitad.
''', '''def recordar(memoria, llega, guarda):
    return ...

comprueba(limpio(respuesta_de(recordar, 10.0, 3.0, 0.5)), 8.0)
listo_2 = listo_1 and hecho(recordar, 10.0, 3.0, 0.5)
if listo_2:
    plt.figure(figsize=(8, 3))
    for guarda, color in [(0.5, ROJO), (0.9, AZUL), (1.0, VERDE), (1.1, GRIS)]:
        memoria, historia = 0.0, []
        for instante in range(30):
            memoria = recordar(memoria, 1.0 if instante == 3 else 0.0, guarda)       # solo pasa algo en el instante 3
            historia.append(memoria)
        plt.plot(historia, color=color, linewidth=2, label=f"guarda {con_coma(guarda)}")
        print(f"guarda {con_coma(guarda)}: 26 instantes después, de aquello queda {con_coma(historia[-1], 4)}")
    plt.ylim(0, 4)
    plt.xlabel("instante")
    plt.ylabel("lo que recuerda")
    plt.legend()
    plt.show()''', [
    '''    return guarda * memoria + llega'''],
    "`guarda * memoria + llega`.",
    "En el instante 3 pasó algo. Quien guarda la mitad ya lo ha olvidado en el 10. Quien guarda el 90 % conserva una sombra. Quien guarda el 110 % se vuelve loco: un recuerdo pequeño acaba tapándolo todo. Solo el 1 justo recuerda bien. Y ese no olvida **nunca**, ni lo que ya no sirve.",
    titulo="Guardar y sumar"), md('''
Aquí está el problema que tuvo parado este invento durante años. Cuando la red aprende, el error viaja **hacia atrás** en el tiempo, y en cada instante se multiplica por ese mismo número (la regla de la cadena de C3.5). Con 0,9 y 50 instantes, llega medio centésimo del aviso. La red **no se entera** de que lo que pasó al principio importaba. Lo explicaron Sepp Hochreiter, en su trabajo de fin de carrera de 1991, y Yoshua Bengio y otros en 1994.

> **Para recordar:** multiplicar muchas veces por el mismo número acaba en nada o en una barbaridad.

**Buen sitio para parar.**
'''), md(r'''
## 4. La puerta

¿Y si lo que guarda **no fuera siempre lo mismo**? Unas veces hay que conservar, y otras, borrar y escribir lo nuevo. Eso es una **puerta**: un número entre 0 y 1 que decide en cada instante.

$$\text{memoria} = \text{puerta} \cdot \text{vieja} + (1 - \text{puerta}) \cdot \text{nueva}$$

Con la puerta en 1, la memoria se queda como estaba. Con la puerta en 0, se cambia entera por lo nuevo.
'''), *turno('''
Escríbela: `puerta * vieja + (1 - puerta) * nueva`.
''', '''def con_puerta(vieja, nueva, puerta):
    return ...

comprueba([limpio(respuesta_de(con_puerta, 5.0, 9.0, puerta)) for puerta in [1.0, 0.0, 0.5]] if hecho(con_puerta, 5.0, 9.0, 1.0) else Ellipsis, [5.0, 9.0, 7.0])
listo_3 = listo_2 and hecho(con_puerta, 5.0, 9.0, 1.0)
if listo_3:
    azar = np.random.default_rng(4)
    llega, luz = azar.uniform(0, 10, 40), np.isin(np.arange(40), [5, 22])
    memoria, historia = 0.0, []
    for instante in range(40):
        memoria = con_puerta(memoria, llega[instante], 0.0 if luz[instante] else 1.0)
        historia.append(memoria)
    plt.figure(figsize=(9, 3))
    plt.plot(llega, "o", color=GRIS, markersize=4, label="lo que llega")
    plt.plot(historia, color=VERDE, linewidth=2, label="lo que recuerda")
    for instante in np.flatnonzero(luz):
        plt.axvline(instante, color=ROJO, linestyle="--")
    plt.xlabel("instante (la raya roja: se enciende la luz)")
    plt.legend(loc="upper right")
    plt.show()''', [
    '''    return puerta * vieja + (1 - puerta) * nueva'''],
    "`puerta * vieja + (1 - puerta) * nueva`.",
    "Llegan cuarenta números, y solo importaban los dos de cuando se encendió la luz. La memoria los guarda **intactos** todo el tiempo que haga falta. No se borran ni estallan, porque mientras la puerta está en 1 no se multiplica por nada.",
    titulo="Conservar o cambiar"), md('''
¿Y quién decide la puerta? **Otra redecilla**, que mira lo que llega y lo que ya se recuerda. También se entrena bajando la cuesta. Nadie le dice qué guardar: lo descubre, porque guardar lo que importa baja el error.

Eso es una **GRU** (Kyunghyun Cho y otros, 2014). En vez de un número lleva, por ejemplo, 32, cada uno con su puerta. Su hermana mayor es la LSTM, de Hochreiter y Schmidhuber (1997), con tres puertas. Durante veinte años movieron los traductores y los dictados del móvil.
'''), md('''
## 5. Con memoria y sin memoria

Volvemos a las cajas. Dos redes van a adivinar la masa. Las dos ven lo mismo, 20 miradas de fuerza y velocidad:

- la **sin memoria** contesta en cada instante con lo que ve en ese instante;
- la **con memoria** lleva una GRU de 32 números.

Entrenar las dos tarda un par de minutos.
'''), *turno('''
Es la línea que hace que exista el tiempo. `celda` recibe lo que se ve en ese instante, `ve[:, instante]`, y la memoria que había; y devuelve la memoria nueva. Escribe `celda(ve[:, instante], memoria)`.
''', '''def recorrer(celda, ve):
    """Pasa por todos los instantes. Devuelve la memoria que había en cada uno."""
    memoria, todas = torch.zeros(len(ve), 32), []
    for instante in range(ve.shape[1]):
        memoria = ...
        if memoria is ...:
            return Ellipsis
        todas.append(memoria)
    return torch.stack(todas, dim=1)

torch.manual_seed(0)
prueba = nn.GRUCell(2, 32), torch.zeros(3, 5, 2)
comprueba(list(respuesta_de(recorrer, *prueba).shape) if hecho(recorrer, *prueba) else Ellipsis, [3, 5, 32])
listo_4 = listo_3 and hecho(recorrer, *prueba)

class ConMemoria(nn.Module):
    def __init__(self):
        super().__init__()
        self.celda, self.contesta = nn.GRUCell(2, 32), nn.Linear(32, 1)
    def forward(self, ve):
        return self.contesta(recorrer(self.celda, ve))[:, :, 0]

class SinMemoria(nn.Module):
    def __init__(self):
        super().__init__()
        self.red = nn.Sequential(nn.Linear(2, 64), nn.Tanh(), nn.Linear(64, 64), nn.Tanh(), nn.Linear(64, 1))
    def forward(self, ve):
        return self.red(ve)[:, :, 0]

def entrenar(red, vueltas=600):
    """Aprende a decir el logaritmo de la masa: así, equivocarse al doble cuesta igual en una caja ligera que en una pesada."""
    visto, masas = empujar_cajas(6000, 10)
    visto, meta = torch.tensor(visto, dtype=torch.float32), torch.tensor(np.log(masas), dtype=torch.float32)
    ajusta = torch.optim.Adam(red.parameters(), lr=0.005)
    for vuelta in range(vueltas):
        unas = torch.randint(0, 6000, (128,))
        error = F.mse_loss(red(visto[unas]), meta[unas, None].expand(-1, 20))
        ajusta.zero_grad()
        error.backward()
        nn.utils.clip_grad_norm_(red.parameters(), 1.0)
        ajusta.step()
    return red

if listo_4:
    empieza = time.time()
    redes = {"sin memoria": entrenar(SinMemoria()), "con memoria": entrenar(ConMemoria())}
    print(f"Entrenadas en {round(time.time() - empieza)} segundos")
    visto, masas = empujar_cajas(2000, 11)
    plt.figure(figsize=(8, 3.2))
    for (nombre, red), color in zip(redes.items(), [ROJO, VERDE]):
        with torch.no_grad():
            dice = red(torch.tensor(visto, dtype=torch.float32)).numpy()
        falla = 100 * (np.exp(np.abs(dice - np.log(masas)[:, None]).mean(axis=0)) - 1)
        plt.plot(range(1, 21), falla, "o-", color=color, label=nombre)
        print(f"{nombre}: tras 1 mirada se equivoca un {round(falla[0])} %; tras 2, un {round(falla[1])} %; tras 5, un {round(falla[4])} %; tras 20, un {round(falla[-1])} %")
    plt.xlabel("miradas que lleva")
    plt.ylabel("error en la masa (%)")
    plt.legend()
    plt.show()''', [
    '''        memoria = celda(ve[:, instante], memoria)'''],
    "`celda(ve[:, instante], memoria)`.",
    "Con **una** mirada, las dos fallan igual: más del doble. No es torpeza: es que en una foto no está la masa. Con dos miradas, la que se acuerda ya falla la mitad. Con cinco, un 15 %. La otra también mejora un poco, hasta el 82 %, y tiene su gracia: al cabo de un rato, las cajas ligeras suelen ir más deprisa, y «va muy deprisa» es una pista. Una pista, no una medida.",
    titulo="La línea del tiempo"), md('''
> **Para recordar:** la memoria no es para saber lo que pasó. Es para saber lo que **hay** y no se ve.

## 6. ¿Y qué hay escrito ahí dentro?

Son 32 números que nadie ha explicado. Podemos preguntar como en C3.10: con una sonda. Si la masa se puede leer de la memoria con una simple suma, es que está ahí escrita.
'''), code('''if listo_4:
    ve = torch.tensor(visto, dtype=torch.float32)
    with torch.no_grad():
        memorias = recorrer(redes["con memoria"].celda, ve).numpy()
    aciertos = []
    for instante in range(20):
        tabla = np.column_stack([memorias[:, instante], np.ones(len(masas))])
        sonda = np.linalg.lstsq(tabla[:1000], np.log(masas[:1000]), rcond=None)[0]
        aciertos.append(np.corrcoef(tabla[1000:] @ sonda, np.log(masas[1000:]))[0, 1])
    for instante in [0, 1, 4, 19]:
        print(f"tras {instante + 1:>2} miradas, la sonda y la masa van juntas: {con_coma(aciertos[instante], 2)}")
    cajas = [int(np.argmin(np.abs(masas - kilos))) for kilos in (0.3, 1.0, 4.0)]
    fig, cuadros = plt.subplots(1, 3, figsize=(12, 3), sharey=True)
    orden = np.argsort(-np.abs(sonda[:32]))
    for cuadro, caja in zip(cuadros, cajas):
        cuadro.imshow(memorias[caja][:, orden].T, cmap="RdBu", vmin=-1, vmax=1, aspect="auto")
        cuadro.set_title(f"caja de {con_coma(masas[caja])} kg", fontsize=10)
        cuadro.set_xlabel("mirada")
        cuadro.grid(False)
    cuadros[0].set_ylabel("los 32 números")
    plt.show()'''), md('''
En la primera mirada la masa no está en la memoria. En la segunda, casi: 0,81. En la quinta, 0,98. Nadie le ha dicho que guarde la masa en ningún sitio: se le ha pedido que conteste bien, y para contestar bien ha tenido que **apuntarla**.

En los dibujos, cada fila es uno de los 32 números, y los de arriba son los que más pesan en la sonda. En la caja ligera se van tiñendo de colores fuertes y ahí se quedan. En la pesada, los mismos se quedan pálidos. Las filas de abajo parpadean: esas llevan otras cosas, como el último empujón.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Darle memoria a todo | Tarda más, y aprende más despacio | Solo si lo que hace falta no se ve en una foto |
| Olvidarse de borrar la memoria al empezar | El cubo nuevo «pesa» lo que el anterior | Memoria a cero en cada intento |
| Pasarle las últimas 3 fotos juntas y llamarlo memoria | A veces basta, y es más sencillo. Pero lo de hace 4 se perdió | Pruébalo primero: es la tontería con la que hay que comparar |
| Quitar el tope a la cuesta | Un día el error estalla | `clip_grad_norm_` |

## 8. Qué está simplificado

- **Hielo.** Sin roce, la cuenta de Newton es exacta. Con la mano de verdad no hay fórmula, y por eso se entrena.
- **Hay otra manera de tener memoria:** guardar todas las miradas y decidir a cuáles hacer caso. Se llama atención, y es el tema 10.4.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.**

| Orden | Qué hace |
|---|---|
| `nn.GRUCell(2, 32)` | Una celda: entran 2 números, y recuerda 32 |
| `torch.stack(todas, dim=1)` | Junta las memorias de todos los instantes en una tabla |
| `meta[unas, None].expand(-1, 20)` | La misma respuesta, repetida para las 20 miradas |
| `0.2 * 25 ** azar.random(...)` | Un sorteo por multiplicaciones, de 0,2 a 5 (C6.3) |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Red recurrente | La que recibe lo que llega **y** lo que recordaba. *RNN* |
| Puerta | Un número de 0 a 1 que decide cuánto se conserva |
| GRU, LSTM | Las dos recurrentes con puertas más usadas |
| Gradiente que se desvanece | Cuando el aviso del error se borra al viajar hacia atrás en el tiempo |

**Sigue en P6.5**: lo mismo, con miles de manos a la vez.
''')]
