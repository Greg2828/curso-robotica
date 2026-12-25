"""Py0.1, parte 5: tres apartados que tapan huecos encontrados comparando el cuaderno con código como el
de los temas futuros: preguntar a MuJoCo, de NumPy a PyTorch, y piezas sueltas de Python."""
from .piezas import code, lento, md, turno

MUJOCO = [md('''
## §mas_mujoco. Preguntarle cosas a MuJoCo

**Ya sabes** que `modelo` es cómo **es** la mano y `datos`, cómo **está**. **Lo nuevo:** encontrar dentro cualquier cosa: qué límites tiene un motor, qué se toca con qué, con cuánta fuerza, y qué pasaría en la Luna.

### Por nombre o por número

Cada articulación, motor o pieza tiene un nombre y un número, su **id**. Por nombre se lee mejor; por número se puede recorrer con un bucle:
'''), code('''print("El nudillo del índice es la articulación número", modelo.joint("if_mcp").id)

for i in range(4):
    minimo, maximo = np.degrees(modelo.jnt_range[i])
    print(f"{i}  {modelo.joint(i).name:<8} de {minimo:6.1f} a {maximo:6.1f} grados")'''), md('''
`modelo.joint("if_mcp")` es la ficha de una articulación. `modelo.jnt_range` es **la tabla de todas**, una fila por articulación. Los nombres de esas tablas empiezan por una abreviatura, y con ella te orientas:

| En `modelo` (cómo es) | De qué habla |
|---|---|
| `body_...` | Los cuerpos: `body_mass`, sus masas |
| `jnt_...` | Las articulaciones: `jnt_range`, sus límites |
| `geom_...` | Las formas: `geom_friction`, su roce; `geom_bodyid`, a qué cuerpo pertenece cada una |
| `actuator_...` | Los motores: `actuator_ctrlrange`, la orden más pequeña y la más grande que admite cada uno. Lo usan los temas 0.2 y 0.3 |
| `opt.timestep`, `opt.gravity` | Las leyes del mundo: el paso de tiempo y la gravedad. Esta son tres números, uno por dirección: el `[2]` es el vertical, y va en negativo porque tira hacia abajo |

| En `datos` (cómo está) | Qué es |
|---|---|
| `qpos`, `qvel`, `ctrl` | Todos los ángulos (de un objeto suelto, su sitio y su giro), todas las velocidades, todas las órdenes |
| `datos.body(b).xpos`, `.xmat`, `.xquat` | Dónde está un cuerpo y cómo está girado, en dos formatos |
| `ncon`, `contact` | Cuántos contactos hay, y cuáles |
| `sensordata` | Lo que dicen los sensores. La mano ya trae 16, uno por articulación, que dan su ángulo; los de las yemas los añadirás tú (4.1) |
| `time` | El reloj |
| `warning` | Los avisos de que algo va mal, como una simulación que explota. Lo mira C0.1 |

En código ajeno verás también `mujoco.mj_id2name(modelo, mujoco.mjtObj.mjOBJ_JOINT, 3)`. Es la manera antigua de escribir `modelo.joint(3).name`.

### Colocar la mano sin que pase el tiempo (tema 3.6)

Hay dos maneras de llevar un dedo a un sitio, y conviene no confundirlas:

| | Escribes en | Y después | Qué ocurre |
|---|---|---|---|
| **Ordenar** | `ctrl` | `mj_step` | El motor empuja, con su peso y sus choques |
| **Teletransportar** | `qpos` | `mj_forward` | Aparece allí, sin física |
'''), code('''mujoco.mj_resetData(modelo, datos)
datos.joint("if_mcp").qpos[0] = np.radians(60)
mujoco.mj_forward(modelo, datos)

print("Ángulo:", round(angulo_real("indice"), 1), "| reloj:", datos.time)
print("La cámara ve la yema en", buscar_yema(foto(), "indice"))'''), md('''
Sesenta grados exactos, y ni una milésima en el reloj. Sirve para estudiar geometría o fabricar fotos deprisa. Pero un robot real no se teletransporta: para que aprenda a moverse, órdenes y física.

### Qué se toca con qué (tema 4.1)

Cerramos el puño con mucha fuerza y miramos la lista de contactos. `datos.ctrl[:]` da las 16 órdenes de golpe:
'''), code('''puno_apretado = [90, 0, 90, 70] * 3 + [10, 80, 40, 40]
mujoco.mj_resetData(modelo, datos)
datos.ctrl[:] = np.radians(puno_apretado)
mujoco.mj_step(modelo, datos, nstep=1000)

def cuerpo_de(geom):
    return modelo.body(modelo.geom_bodyid[geom]).name

aprieta = {}
for i in range(datos.ncon):
    contacto = datos.contact[i]
    fuerza = np.zeros(6)
    mujoco.mj_contactForce(modelo, datos, i, fuerza)
    pareja = (cuerpo_de(contacto.geom1), cuerpo_de(contacto.geom2))
    aprieta[pareja] = aprieta.get(pareja, 0) + float(fuerza[0])

print("Contactos:", datos.ncon)
for (uno, otro), newtons in aprieta.items():
    print(f"{uno} con {otro}: {newtons:.1f} newtons")'''), md('''
Las puntas de los tres dedos (`if_ds`, `mf_ds` y `rf_ds`) aprietan contra la palma, con casi la misma fuerza.

- `aprieta` va sumando la fuerza de cada pareja de cuerpos. La clave es **la pareja**, y `aprieta.get(pareja, 0)` da lo que lleva sumado o, la primera vez, un 0 (apartado §mas_diccionarios).
- Hay 5 contactos y solo 3 líneas porque el corazón y el anular tocan la palma por **dos formas** a la vez: el programa suma las dos fuerzas.
- `for (uno, otro), newtons in …` reparte de una vez la clave, que son dos nombres, y el valor.
- `datos.contact[i]` dice qué dos formas se tocan, `geom1` y `geom2`. Con `geom_bodyid` se pasa de la forma al cuerpo.
- `mj_contactForce` no devuelve nada: **rellena** la tabla que le das. Muchas órdenes de MuJoCo trabajan así, por eso antes se prepara `np.zeros(6)`. El primer número es lo que empuja en perpendicular.
- Un newton es, más o menos, lo que pesa una manzana pequeña.

### Cambiar las leyes del mundo (temas 1.3 y 6.3)

P0.1 decía que el dedo no llega a su orden porque pesa. **Comprobémoslo:** la misma orden, en cuatro sitios.
'''), code('''def donde_se_queda(gravedad, orden=45):
    original = modelo.opt.gravity[2]
    try:
        modelo.opt.gravity[2] = -gravedad
        mujoco.mj_resetData(modelo, datos)
        ordenar("indice", orden)
        mujoco.mj_step(modelo, datos, nstep=1500)
        return angulo_real("indice")
    finally:
        modelo.opt.gravity[2] = original

for sitio, gravedad in {"Tierra": 9.81, "Luna": 1.62, "Júpiter": 24.8, "sin gravedad": 0}.items():
    print(f"{sitio:>12}: {donde_se_queda(gravedad):.1f} grados")'''), md('''
Sin gravedad, llega clavado. En Júpiter, se queda más de 3 grados corto. **Era el peso.** Y fíjate en el `finally`: devuelve la gravedad a su sitio aunque haya un `return` en medio (apartado §defensas).

### Un adelanto del tema 3.7: si giro un poco, ¿cuánto se mueve la yema?

MuJoCo sabe calcular una tabla, el **jacobiano**, que contesta a eso para todos los motores a la vez: 3 filas, una por dirección del espacio, y 16 columnas, una por articulación. Multiplicada por un giro pequeño, da el movimiento. (`J @ giro` es la multiplicación de tablas del apartado §matrices: cada columna por su giro, y todo sumado. `modelo.nv` es cuántas columnas hacen falta, una por articulación: 16. El `None` dice que no queremos la otra tabla que MuJoCo sabe calcular, la de cuánto gira la yema.)
'''), code('''mujoco.mj_resetData(modelo, datos)
mujoco.mj_forward(modelo, datos)
yema = modelo.geom("if_tip").id

J = np.zeros((3, modelo.nv))
mujoco.mj_jacGeom(modelo, datos, J, None, yema)

giro = np.zeros(modelo.nv)
giro[modelo.joint("if_mcp").id] = np.radians(1)      # un grado en el nudillo del índice
previsto = J @ giro

antes = datos.geom("if_tip").xpos.copy()
datos.qpos[:] += giro
mujoco.mj_forward(modelo, datos)
print("Previsto:", (previsto * 1000).round(2), "milímetros")
print("Real:    ", ((datos.geom("if_tip").xpos - antes) * 1000).round(2), "milímetros")'''), md('''
Casi igual. En el tema 3.7 se usará **al revés**: «quiero que la yema vaya hacia allí; ¿cuánto giro cada motor?».

⚠️ El `.copy()` de `antes` es imprescindible. `datos.geom(...).xpos` no es una foto fija: es una ventana a los datos de MuJoCo, y cambia sola cuando la mano se mueve. Sin la copia, la resta daría cero.

> **Para recordar:** `modelo.joint(nombre).id` pasa del nombre al número. `ctrl` y `mj_step` mueven con física; `qpos` y `mj_forward`, sin ella. `datos.contact` dice qué se toca. Si cambias el mundo, devuélvelo. Copia lo que quieras recordar.
'''), *turno('''
Escribe `se_tocan(uno, otro)`: contesta `True` si hay algún contacto entre esos dos cuerpos, **en cualquier orden**. En la línea de `pareja`, `{a, b}`, entre llaves y sin dos puntos, es un **conjunto**: en él el orden no cuenta.
''', '''def se_tocan(uno, otro):
    for i in range(datos.ncon):
        contacto = datos.contact[i]
        pareja = {cuerpo_de(contacto.geom1), cuerpo_de(contacto.geom2)}
        ...
    return False

mujoco.mj_resetData(modelo, datos)
datos.ctrl[:] = np.radians(puno_apretado)
mujoco.mj_step(modelo, datos, nstep=1000)
comprueba(se_tocan("rf_ds", "palm"), True)
comprueba(se_tocan("palm", "rf_ds"), True)
comprueba(se_tocan("if_ds", "mf_ds"), False)''', ['''        if pareja == {uno, otro}:
            return True'''],
    "`{a, b}` es un conjunto, y en un conjunto el orden no cuenta: `{1, 2} == {2, 1}` es verdad.",
    "Es la función que usarás para el autotoque del tema 4.3: «¿se están tocando el pulgar y el índice?».")]

PYTORCH = [md('''
## §pytorch. De NumPy a PyTorch: el mismo idioma con otro acento

**Ya sabes** manejar tablas de NumPy y has visto una red por dentro. **Lo nuevo:** reconocer lo mismo escrito en PyTorch, la biblioteca de redes del curso desde el tema 3.5. Conviene haber leído antes los apartados §mas_listas (`zip(*…)`), §mas_bucles (`yield`), §clases, §formas, §lotes y §entrenar.

PyTorch no viene con este cuaderno, así que su código es **para leer**. Lo que sí se ejecuta aquí es la versión de NumPy, para que compruebes que ya lo sabes hacer.

### El diccionario

`a` y `b` son tablas de NumPy; `t` y `u`, de PyTorch, que las llama **tensores**.

| Quiero… | NumPy | PyTorch |
|---|---|---|
| Una tabla a partir de una lista | `np.array([1.0, 2.0])` | `torch.tensor([1.0, 2.0])` |
| Pasar de una a otra | `t.numpy()` | `torch.from_numpy(a)` |
| Ceros; ruido de campana | `np.zeros((2, 3))`, `azar.normal(size=(2, 3))` | `torch.zeros(2, 3)`, `torch.randn(2, 3)` |
| Decimales de 4 bytes | `a.astype(np.float32)` | `t.float()` |
| Resumir una dirección | `a.mean(axis=0)` | `t.mean(dim=0)` |
| Una al lado de otra | `np.concatenate([a, b], axis=1)` | `torch.cat([t, u], dim=1)` |
| Apilar | `np.stack([a, b])` | `torch.stack([t, u])` |
| Añadir una dirección de tamaño 1 | `a[:, None]` | `t[:, None]` o `t.unsqueeze(1)` |
| Quitarla | `a[:, 0]` o `a.squeeze(1)` | `t.squeeze(1)` |
| Reordenar direcciones | `a.transpose(0, 3, 1, 2)` | `t.permute(0, 3, 1, 2)` |
| Recortar | `np.clip(a, 0, 1)` | `torch.clamp(t, 0, 1)` |
| Multiplicar matrices | `a @ b` | `t @ u` |
| Sacar un número suelto | `float(a.mean())` | `t.mean().item()` |

Casi todo es cambiar `axis` por `dim`. Las máscaras son idénticas, y las rebanadas también, **menos `[::-1]`**: PyTorch no admite pasos negativos; para dar la vuelta se escribe `t.flip(0)`. `.shape` se usa igual, aunque en pantalla sale `torch.Size([64, 19])`. (Una orden que acaba en guion bajo, como `t.clamp_(0, 1)`, **cambia la propia tabla** en lugar de dar una nueva.)

### Un conjunto de datos propio: `Dataset` (temas 3.5 y 3.8)

Con miles de fotos en el disco, no se cargan todas a la vez. Se escribe una clase que sabe dos cosas: **cuántos datos hay** y **cómo dar el número i**. Son `__len__` y `__getitem__`, los nombres especiales del apartado §clases. La versión de NumPy funciona ya:
'''), code('''class Diario:
    """Órdenes con su foto pequeña, servidas de una en una."""

    def __init__(self, ordenes):
        self.ordenes = ordenes
        self.fotos = []
        for orden in ordenes:
            mujoco.mj_resetData(modelo, datos)
            ordenar("indice", orden)
            mujoco.mj_step(modelo, datos, nstep=500)
            self.fotos.append(foto()[::10, ::10].copy())

    def __len__(self):
        return len(self.ordenes)

    def __getitem__(self, i):
        entrada = (self.fotos[i] / 255).astype(np.float32).transpose(2, 0, 1)
        return entrada, self.ordenes[i]


def cargador(diario, cuantos, azar):
    barajadas = azar.permutation(len(diario))
    for inicio in range(0, len(diario), cuantos):
        parejas = [diario[i] for i in barajadas[inicio:inicio + cuantos]]
        entradas, respuestas = zip(*parejas)
        yield np.stack(entradas), np.array(respuestas)


diario = Diario([0, 15, 30, 45, 60, 75, 90])
print("Datos:", len(diario), "| forma de uno:", diario[2][0].shape)
for x, y in cargador(diario, 3, np.random.default_rng(0)):
    print("lote:", x.shape, "→ órdenes", y)'''), md('''
Aquí `__init__` guarda las siete fotos, porque son pocas y pequeñas. Con miles en el disco, guardaría solo los **nombres de los archivos**, y `__getitem__` abriría la foto `i` en el momento de entregarla.

En PyTorch, `cargador` ya viene hecho, y la clase es casi la misma:

```python
class Diario(Dataset):
    ...

lotes = DataLoader(Diario(ordenes), batch_size=64, shuffle=True)
for x, y in lotes:
    ...
```

`shuffle=True` es «barájalos en cada época». Para el examen se pone `shuffle=False`.

### Dónde vive cada tabla: el procesador o la gráfica

Una red grande se entrena en la tarjeta gráfica, la **GPU**, que tiene su propia memoria. La red y los datos tienen que estar **en el mismo sitio**:

```python
dispositivo = "cuda" if torch.cuda.is_available() else "cpu"
red = Red(ocultas=16).to(dispositivo)

for x, y in lotes:
    x, y = x.to(dispositivo), y.to(dispositivo)
```

`cuda` es la gráfica de NVIDIA, y `cpu`, el procesador normal. Con la primera línea, el mismo cuaderno funciona en tu Raspberry y en Colab.

Para volver a NumPy y dibujar, verás esta cadena:

```python
prediccion = red(x).detach().cpu().numpy()
```

| Eslabón | Qué hace |
|---|---|
| `.detach()` | «Solo quiero los números»: suelta lo que PyTorch guarda para poder corregir |
| `.cpu()` | Los trae a la memoria normal, si estaban en la gráfica |
| `.numpy()` | Los convierte en una tabla de NumPy |

### Tres errores del primer día

Vienen en inglés y son largos, pero siempre son los mismos tres:

| El mensaje dice… | Qué ha pasado | Se arregla con |
|---|---|---|
| `mat1 and mat2 shapes cannot be multiplied (64x16 and 8x64)` | Las medidas de en medio no coinciden: la capa espera 8 números y le llegan 16 | Revisar el primer número de `nn.Linear` |
| `... must have the same dtype, but got Double and Float` | Mezclas decimales de 8 bytes, los de NumPy, con los de 4, los de la red | `.float()` en los datos |
| `Expected all tensors to be on the same device ...` | La red está en la gráfica y los datos no, o al revés | `.to(dispositivo)` |

El segundo le pasa a todo el mundo, porque NumPy trabaja por defecto con decimales de 8 bytes, `float64`, que PyTorch llama *Double*; los de 4, `float32`, son *Float*:
'''), code('''entradas = np.linspace(0, 1, 5)
print("NumPy, si no le dices nada:", entradas.dtype)
print("Lo que quiere la red:      ", entradas.astype(np.float32).dtype)'''), md('''
### Practicar y examinarse: `train` y `eval`

Algunas redes se portan de otra manera mientras aprenden; por ejemplo, apagan neuronas al azar para no aprender de memoria. Por eso verás este baile en cada época:

```python
red.train()                     # modo práctica
...                             # el bucle de lotes
red.eval()                      # modo examen
with torch.no_grad():           # y sin apuntar nada para corregir
    ...
```

En una red con esas piezas, olvidar `red.eval()` no da error: da **peores notas de las que merece**.

> **Para recordar:** `axis` es `dim`; `concatenate`, `cat`; `clip`, `clamp`. Un `Dataset` sabe `len` y dar el número `i`. Red y datos, en el mismo dispositivo y con `float32`. `.detach().cpu().numpy()` es el camino de vuelta.
'''), *turno('''
Una red recibe a la vez la postura, `(64, 16)`, y la posición de un objeto, `(64, 3)`. Se juntan con `torch.cat([postura, objeto], dim=1)`. ¿Qué forma sale?
''', '''postura = np.zeros((64, 16))
objeto = np.zeros((64, 3))
mi_prediccion = ...
comprueba(mi_prediccion, np.concatenate([postura, objeto], axis=1).shape)''', ['''mi_prediccion = (64, 19)'''],
    "`dim=1` son las columnas. Se ponen unas al lado de otras; las filas, que son los 64 datos, no cambian.",
    "La primera capa de esa red será `nn.Linear(19, ...)`. Con `dim=0` daría error: para apilar filas, las columnas tendrían que medir lo mismo.")]

SUELTAS = [md('''
## §piezas_sueltas. Piezas sueltas que irán apareciendo

**Ya sabes** todo lo principal. **Lo nuevo:** siete piezas pequeñas que saldrán de vez en cuando. Ninguna es difícil, y cada una te ahorrará quedarte mirando una línea sin entenderla. Léelas por encima y vuelve cuando te las encuentres. Conviene haber leído antes los apartados §mas_diccionarios, §mas_decidir, §mas_funciones y §clases; para la última pieza basta con el §mas_mujoco.

### `pass`: aquí no hay nada

Python no admite un bloque vacío. `pass` es «no hagas nada», para dejar un hueco que rellenarás después:

```python
def soltar():
    pass          # pendiente
```

### Nombres que no se pueden escribir mal: `Enum` y `match` (tema 8.5)

En la máquina de estados (apartado §mas_decidir), `"sujetando"` era un texto. Si un día escribes `"sujentando"`, el programa no se queja: simplemente no entra nunca en ese `if`. Un `Enum` es una lista cerrada de nombres, escrita como una clase que hereda de `Enum` (apartado §clases):
'''), code('''from enum import Enum, auto

class Fase(Enum):
    ACERCAR = auto()
    CERRAR = auto()
    LEVANTAR = auto()

def que_hago(fase):
    match fase:
        case Fase.ACERCAR:
            return "mover la mano hacia la pieza"
        case Fase.CERRAR:
            return "cerrar los dedos"
        case _:
            return "seguir como estaba"

print(que_hago(Fase.CERRAR))
print(que_hago(Fase.LEVANTAR))
print(Fase.CERRAR.name, "|", [f.name for f in Fase])'''), md('''
- `auto()` reparte números, que no te importan. Si escribes `Fase.CERAR`, Python da un error enseguida.
- `match … case` es un `if … elif` para comparar una cosa con varias. `case _:` es el `else`.

### Una función que se llama a sí misma (tema 11.5)

Para montar una pieza hay que montar antes las que lleva debajo; y para montar esas, las suyas. La forma más corta de decirlo es una función que **se llama a sí misma** con las piezas previas. Se llama recursión, y a cámara lenta se entiende:
'''), lento('''previas = {"base": [], "eje": ["base"], "rueda": ["eje"]}

def montar(pieza, hechas):
    for previa in previas[pieza]:
        montar(previa, hechas)
    hechas.append(pieza)

orden = []
montar("rueda", orden)
print(orden)'''), md('''
Sigue las flechas: para la rueda se mete a por el eje, y para el eje, a por la base. La base no necesita nada, se apunta, y entonces todo va terminando **de dentro hacia fuera**. Cada nivel tiene su propia caja `pieza`.

Toda función así necesita un caso que no se llame a sí misma. Aquí es la base, con su lista vacía. Si falta, el error es `RecursionError`.

### Contar sin escribir el contador: `Counter` (tema 13.4)
'''), code('''from collections import Counter

fallos = ["resbala", "choca", "resbala", "no la ve", "resbala"]
cuenta = Counter(fallos)
print(cuenta["resbala"], "|", cuenta.most_common(2))'''), md('''
Es el diccionario contador del apartado §mas_diccionarios, ya hecho. `most_common(2)` da los dos más frecuentes: por dónde empezar a arreglar.

### Copiar también lo de dentro: `deepcopy` (tema 5.7)

`.copy()` copia la caja grande, pero lo que hay dentro se comparte. **Adivina** qué copia se entera del cambio:
'''), code('''import copy

original = {"pesos": [1, 2]}
por_fuera = original.copy()
entera = copy.deepcopy(original)

original["pesos"].append(3)
print("copy:    ", por_fuera)
print("deepcopy:", entera)'''), md('''
Es la trampa de las dos etiquetas (apartado §listas), un piso más abajo. En los algoritmos de los temas 5.7 y siguientes se guarda una copia de la red que cambia despacio, y se hace con `copy.deepcopy(red)`.

### Una función con parte de los datos ya puestos: `partial` (tema 6.5)
'''), code('''from functools import partial

def fuerza(rigidez, freno, meta, angulo, velocidad):
    return rigidez * (meta - angulo) - freno * velocidad

motor_blando = partial(fuerza, 1.0, 0.01)
motor_duro = partial(fuerza, 10.0, 0.01)
print(motor_blando(1.0, 0.5, 0), motor_duro(1.0, 0.5, 0))'''), md('''
`partial(fuerza, 1.0, 0.01)` da una función nueva a la que ya solo hay que darle lo demás. Hace lo mismo que la fábrica del apartado §mas_funciones, en una línea.

### «Busca tú los números»: SciPy (temas 3.9 y 7.5)

A veces no quieres programar cómo se aprende: tienes una función que dice **cuánto te equivocas** y quieres que alguien encuentre los números que la hacen mínima. Eso es un **optimizador**.

Un ejemplo de verdad. Alguien ha cambiado en secreto la gravedad del simulador. La mano solo sabe que, con una orden de 45 grados, su dedo se ha quedado en 42,9. **¿Cuánta gravedad hay?** (Cómo se cambia la gravedad está en el apartado §mas_mujoco.)
'''), code('''from scipy.optimize import minimize_scalar

def angulo_con(gravedad):
    original = modelo.opt.gravity[2]
    modelo.opt.gravity[2] = -gravedad
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", 45)
    mujoco.mj_step(modelo, datos, nstep=1500)
    modelo.opt.gravity[2] = original
    return angulo_real("indice")

SECRETO = 17.0
medido = angulo_con(SECRETO)
print("El dedo se queda en", round(medido, 1), "grados")

def me_equivoco(gravedad):
    return (angulo_con(gravedad) - medido) ** 2

resultado = minimize_scalar(me_equivoco, bounds=(0, 30), method="bounded")
print("La mano deduce una gravedad de", round(resultado.x, 1), "tras", resultado.nfev, "simulaciones")'''), md('''
Lo ha averiguado con **una sola medida de su dedo**. Lo demás son ensayos en el simulador: prueba una gravedad, ve dónde se quedaría el dedo y lo compara con lo medido. (La cuenta usa la medida con todos sus decimales; con 42,9 a secas saldría 16,8.) `minimize_scalar` recibe la función, sin paréntesis, y va probando gravedades cada vez mejor elegidas. `resultado.x` es la respuesta y `resultado.nfev`, cuántas veces ha llamado a tu función.

`bounds=(0, 30)` y `method="bounded"` le dicen que busque solo entre 0 y 30.

Con varios números a la vez hay dos, y **no piden lo mismo**. `minimize` quiere una función que devuelva **un solo número**, la nota, como `me_equivoco`. `least_squares` quiere una que devuelva **la lista de errores**, uno por medida y sin elevar al cuadrado: el cuadrado y la suma los hace él. Si le das la nota ya sumada, no protesta, pero puede contestar mal. A los dos se les da además un punto de partida, `x0`, y la respuesta vuelve a estar en `resultado.x`. En el tema 3.9 la mano descubrirá así qué le han cambiado en un dedo.

> **Para recordar:** `pass`, nada. `Enum`, nombres cerrados. Una función puede llamarse a sí misma si hay un caso que para. `Counter` cuenta, `deepcopy` copia hasta el fondo, `partial` deja datos puestos, y un optimizador busca los números que hacen mínimo tu error.
'''), *turno('''
Cuenta con una función que se llame a sí misma **cuántas piezas** hacen falta para una dada, contándola a ella. **Si una hace falta en dos sitios, cuenta dos veces**, como si hubiera que fabricar una para cada sitio. Falta la línea que suma las de cada pieza previa.
''', '''previas = {"base": [], "eje": ["base"], "rueda": ["eje"], "carro": ["rueda", "eje"]}

def cuantas(pieza):
    total = 1
    for previa in previas[pieza]:
        ...
    return total

comprueba(cuantas("base"), 1)
comprueba(cuantas("rueda"), 3)
comprueba(cuantas("carro"), 6)''', ['''        total += cuantas(previa)'''],
    "A `total` se le suma lo que conteste **esta misma función** para la pieza previa.",
    "El carro son 6: él, la rueda con sus 3 y el eje con sus 2. La base y el eje salen dos veces porque hacen falta para la rueda y también para el carro.")]
