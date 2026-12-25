"""Py0.1, parte 5, tercer bloque: tablas, fotos, azar y gráficas, un escalón más arriba."""
from .piezas import code, md, turno

CELDAS = [md('''
## §formas. La forma de una tabla

**Ya sabes** hacer cuentas con tablas enteras y pedir una fila o una columna. **Lo nuevo:** cambiarles la forma, resumirlas en una dirección y mezclar tablas de tamaños distintos. Cuando trabajes con redes, muchos errores serán **formas que no encajan**.

### Lo primero, siempre: `.shape`

La forma dice cuántas direcciones tiene una tabla y cuánto mide cada una. Léela en voz alta, de izquierda a derecha:

| Forma | Cómo se lee |
|---|---|
| `(16,)` | 16 números en fila: una postura |
| `(2000, 16)` | 2.000 posturas de 16 números |
| `(360, 480, 3)` | Una foto: filas, columnas y colores |
| `(2000, 360, 480, 3)` | 2.000 fotos |
| `(64, 3, 36, 48)` | Un lote de 64 fotos pequeñas, con el color delante: así las quiere PyTorch |

`(3,)`, `(1, 3)` y `(3, 1)` tienen los mismos tres números, y **no son lo mismo**: una tira, una fila y una columna.
'''), code('''tira = np.array([10, 20, 30])
print(tira.shape, tira)
print(tira.reshape(1, 3).shape, tira.reshape(1, 3))
print(tira.reshape(3, 1).shape)
print(tira.reshape(3, 1))'''), md('''
### Repartir los mismos números de otra manera: `reshape`

`np.arange(12)` da los números de 0 a 11. `reshape` los recoloca, rellenando fila a fila. No crea ni pierde ninguno:
'''), code('''tira = np.arange(12)
print(tira.reshape(3, 4))
print("Con -1:", tira.reshape(3, -1).shape)

mujoco.mj_resetData(modelo, datos)
mujoco.mj_step(modelo, datos, nstep=500)
pixeles = foto().reshape(-1, 3)
print("La foto, como lista de píxeles:", pixeles.shape)
print("Su color medio:", pixeles.mean(axis=0).round(1))'''), md('''
**`-1` significa «esta medida, calcúlala tú»**. Con 12 números y 3 filas, tienen que ser 4 columnas. Lo verás muchísimo: `X.reshape(len(X), -1)` convierte cada foto en una sola tira larga de números, para dársela a una red.

### Resumir en una dirección: `axis`

`tabla.mean()` da un solo número. Con `axis` se resume en una sola dirección. La regla que no falla: **la dirección que dices es la que desaparece**.

```text
                                  axis=1: desaparecen las columnas
     [[10, 20, 30],      ──────►   20
      [40, 50, 60]]      ──────►   50      queda (2,): un número por fila
        │   │   │
        ▼   ▼   ▼
       25  35  45     axis=0: desaparecen las filas
                      queda (3,): un número por columna
```
'''), code('''tabla = np.array([[10, 20, 30], [40, 50, 60]])
print("Forma:", tabla.shape)
print("axis=0:", tabla.mean(axis=0))
print("axis=1:", tabla.mean(axis=1))

imagen = foto()
print("Foto en gris:", imagen.mean(axis=2).shape)'''), md('''
La última: en una foto, `axis=2` es el color. Si desaparece, queda una tabla de 360 × 480 con el gris de cada píxel.

### Tablas de distinto tamaño: la pequeña se estira

Puedes restar una tabla de `(4, 2)` y otra de `(2,)`. NumPy **estira** la pequeña, repitiéndola en cada fila. Se llama *broadcasting*. Regla: compara las formas **empezando por el final**; cada pareja tiene que ser igual, o una de las dos valer 1 o faltar.

La aplicación estrella es **normalizar** los datos antes de entrenar (3.5 y 3.11): dejar cada columna centrada en 0 y con números de tamaño parecido. A una red le cuesta mucho aprender si una columna va de 61 a 284 y otra, de 0 a 1,6.
'''), code('''datos_crudos = np.array([[284, 0.0], [205, 0.5], [115, 1.0], [61, 1.6]])     # fila, ángulo en radianes
media = datos_crudos.mean(axis=0)
desviacion = datos_crudos.std(axis=0)
normales = (datos_crudos - media) / desviacion

print("Medias:", media.round(2), "| desviaciones:", desviacion.round(2))
print(normales.round(2))'''), md('''
La **desviación**, `std`, dice cuánto se separan los datos de su media, por término medio (tema 2.5). Después de la cuenta, las dos columnas se mueven entre −1,5 y 1,5, más o menos. Guarda `media` y `desviacion`: harán falta para deshacer la cuenta con lo que conteste la red.

### ⚠️ El fallo silencioso más traicionero

Una red contesta en columna, `(4, 1)`. Tus respuestas están en una tira, `(4,)`. Son iguales, así que el error debería ser 0. **¿Lo es?**
'''), code('''predicho = np.array([[1.0], [2.0], [3.0], [4.0]])
real = np.array([1.0, 2.0, 3.0, 4.0])

resta = predicho - real
print("Error medio:", np.abs(resta).mean())
print("Forma de la resta:", resta.shape)
print("Bien hecho:", np.abs(predicho[:, 0] - real).mean())'''), md('''
Las dos tablas se han estirado y ha restado **todos con todos**: 16 restas en lugar de 4. Ningún mensaje. La red entrenaría con un error sin sentido, y pasarías la tarde buscando el fallo en otra parte.

Se arregla dejando las dos con la misma forma. `predicho[:, 0]` saca la columna como tira; al revés, `real[:, None]` convierte la tira en columna (`None`, entre corchetes, añade una dirección de tamaño 1). Y se evita para siempre con una línea: `assert predicho.shape == real.shape` (apartado §defensas).

Cuando las formas no encajan de ninguna manera, sí protesta:
'''), code('''np.zeros((3, 4)) + np.zeros(3)''', falla=True), md('''
«No se pueden estirar juntas las formas (3,4) y (3,)». Empieza por el final: 4 contra 3, no son iguales y ninguna es 1. **Lee siempre las dos formas del mensaje**: te dicen qué sobra.

### Encontrar y elegir

| Escribes | Qué da |
|---|---|
| `t.argmax()`, `t.argmin()` | **La posición** del mayor y del menor (con filas y columnas, sin `axis`, cuenta todas las casillas seguidas) |
| `t.argsort()` | Las posiciones, ordenadas de menor a mayor |
| `t[t[:, 1] > 0.4]` | Solo las **filas** cuya columna 1 pasa de 0,4 |
| `np.where(t > 5, a, b)` | `a` donde se cumple y `b` donde no |
| `np.diff(t)` | La diferencia entre cada dato y el siguiente |
| `np.linspace(0, 90, 4)` | 4 números repartidos por igual, de 0 a 90 |
| `np.concatenate([a, b])` | Una tabla detrás de otra |
| `np.stack([a, b])` | Una tabla **encima** de otra, con una dirección nueva |
'''), code('''valores = np.array([3.1, 7.4, 5.0, 6.9])
print("La mejor acción es la", valores.argmax(), "y las dos mejores,", valores.argsort()[::-1][:2])

print("Órdenes para probar:", np.linspace(0, 90, 4))

filas = np.array([284, 250, 205, 158])          # una foto cada 0,04 segundos
print("Velocidad de la yema:", np.diff(filas) / 0.04, "filas por segundo")

a = np.zeros((2, 3))
b = np.ones((2, 3))
print("concatenate:", np.concatenate([a, b]).shape, "| stack:", np.stack([a, b]).shape)'''), md('''
En `argsort()[::-1][:2]`, `[::-1]` da la vuelta a la tira, para que las posiciones vayan de la mayor a la menor, y `[:2]` se queda con dos.

`argmax` es la decisión de un robot que tiene un valor para cada acción: «haz la que más vale» (5.2, 5.4). Y `np.diff(...) / tiempo` es la velocidad, lo primero que calcularás en el tema 1.1.

> **Para recordar:** ante la duda, `print(x.shape)`. `-1` es «calcúlalo tú». Con `axis`, la dirección que dices desaparece. Restar una tira y una columna las estira sin avisar: comprueba las formas con `assert`.
'''), *turno('''
`diario` guarda 3 posturas de 4 motores. Calcula **hasta dónde ha llegado cada motor**: una tira de 4 números, uno por columna.
''', '''diario = np.array([[10, 0, 80, 50],
                   [60, -5, 20, 10],
                   [30, 15, 0, 0]])
topes = ...
comprueba(topes, [60, 15, 80, 50])''', ['''topes = diario.max(axis=0)'''],
    "Quieres que desaparezcan las filas y queden las columnas. ¿Qué `axis` es ese?",
    "Con `axis=1` saldrían 3 números: el mayor de cada postura. En el tema 2.5 comprobarás así si el balbuceo ha recorrido todo el rango de cada motor."), *turno('''
Sin ejecutar: una red recibe 64 fotos de 36 × 48 píxeles, con 3 colores. ¿Qué forma tiene `X.reshape(len(X), -1)`?
''', '''X = np.zeros((64, 36, 48, 3))
mi_prediccion = ...
comprueba(mi_prediccion, X.reshape(len(X), -1).shape)''', ['''mi_prediccion = (64, 5184)'''],
    "La primera medida es 64. La segunda, todo lo demás multiplicado: 36 × 48 × 3.",
    "Una fila por foto, y en cada fila sus 5.184 números seguidos."), md('''
## §matrices. Multiplicar tablas: `@`

**Ya sabes** que `a * b` multiplica número a número. **Lo nuevo:** `a @ b`, la **multiplicación de matrices**. Es otra cuenta, y está en el corazón de tres cosas: girar y colocar cuerpos en el espacio (3.6), pasar del espacio a la foto (2.4) y las redes neuronales (3.4). Aquí ves cómo se usa; el porqué llega en esos temas. Conviene haber leído antes el apartado §formas.

### Multiplicar y sumar

Con dos tiras, `@` multiplica cada pareja y **suma los resultados**. Se llama producto escalar:
'''), code('''entradas = np.array([2.0, 3.0, 1.0])
pesos = np.array([0.5, -1.0, 4.0])

print("Número a número:", entradas * pesos)
print("Y sumado:       ", (entradas * pesos).sum())
print("Lo mismo, con @:", entradas @ pesos)'''), md('''
Eso es casi una **neurona**: cada entrada pesa más o menos en la decisión, a favor o en contra, y todo se suma.

### Muchos datos y muchas neuronas de golpe

Con tablas, `@` hace esa cuenta para **cada fila de la primera con cada columna de la segunda**. Las formas mandan:

```text
        X      @      W      →    salida
     (4, 3)        (3, 2)         (4, 2)
          └─ iguales ─┘
   4 datos de      2 neuronas     2 respuestas para
   3 números       de 3 pesos     cada uno de los 4
```

**Las medidas de en medio tienen que coincidir, y desaparecen. Quedan las de fuera.**
'''), code('''X = np.array([[2, 3, 1], [0, 1, 0], [1, 1, 1], [5, 0, 2]])
W = np.array([[0.5, 1], [-1, 0], [4, 1]])
print(X.shape, "@", W.shape, "→", (X @ W).shape)
print(X @ W)'''), md('''
El 2 de arriba a la izquierda es la cuenta de antes. Una **capa** de una red es esta línea, `X @ W + b`, y algo que la doble un poco, como `np.tanh`.

Si las medidas de en medio no coinciden, el mensaje es este:
'''), code('''np.zeros((4, 3)) @ np.zeros((2, 3))''', falla=True), md('''
«La operación espera que coincidan, y un 2 es distinto de un 3». A menudo falta dar la vuelta a una tabla: `t.T` cambia filas por columnas, y `(2, 3)` pasa a ser `(3, 2)`.

### Un dedo de dos huesos (temas 1.4 y 3.6)

Hay tablas de 2 × 2 que **giran puntos**. Con una se puede dibujar un dedo: el primer hueso gira con el nudillo, y el segundo, con el nudillo más la articulación del medio.
'''), code('''def giro(grados):
    a = np.radians(grados)
    return np.array([[np.cos(a), -np.sin(a)],
                     [np.sin(a), np.cos(a)]])

def dedo_dibujado(nudillo, medio):
    codo = giro(nudillo) @ np.array([5, 0])
    punta = codo + giro(nudillo + medio) @ np.array([3, 0])
    return np.array([[0, 0], codo, punta])

plt.figure(figsize=(5, 4))
for nudillo, medio in [(0, 0), (30, 20), (60, 60)]:
    puntos = dedo_dibujado(nudillo, medio)
    plt.plot(puntos[:, 0], puntos[:, 1], marker="o", label=f"nudillo {nudillo}, medio {medio}")
plt.axis("equal")
plt.legend()
plt.title("Un dedo con dos huesos, de 5 y 3 centímetros")
plt.show()'''), md('''
De los ángulos a la posición de la punta: se llama **cinemática directa**. `plt.axis("equal")` hace que un centímetro mida lo mismo a lo ancho que a lo alto; sin él, el dedo saldría deformado.

### Dónde está cada yema de tu mano

MuJoCo hace esa cuenta con todas las piezas. `.xpos` da la posición de una en el espacio: tres números, en metros. Y `np.linalg.norm` da la **longitud** de una flecha; con una resta dentro, la distancia entre dos puntos:
'''), code('''mujoco.mj_resetData(modelo, datos)
mujoco.mj_step(modelo, datos, nstep=500)

indice = datos.geom("if_tip").xpos
pulgar = datos.geom("th_tip").xpos
print("Yema del índice:", indice.round(3), "metros")
print("Distancia entre pulgar e índice:", round(float(np.linalg.norm(indice - pulgar)) * 100, 1), "cm")'''), md('''
### Un adelanto del tema 2.4: predecir dónde te verás

Este es el puente entre el cuerpo y la foto. Sabes dónde está la yema en el espacio y dónde está la cámara. **¿En qué píxel saldrá?**

La idea: medir el punto **desde el ojo**, en tres direcciones, a la derecha, hacia arriba y hacia delante. Cuanto más lejos está hacia delante, más pequeño y más centrado se ve. No hace falta que sigas cada seno; mira la forma del programa:
'''), code('''acimut, inclinacion = np.radians(camara.azimuth), np.radians(camara.elevation)
delante = np.array([np.cos(inclinacion) * np.cos(acimut), np.cos(inclinacion) * np.sin(acimut), np.sin(inclinacion)])
derecha = np.array([np.sin(acimut), -np.cos(acimut), 0])
arriba = np.cross(derecha, delante)
ojo = np.array(camara.lookat) - camara.distance * delante

mirada = np.stack([derecha, arriba, delante])                   # una tabla de 3 × 3
aumento = 180 / np.tan(np.radians(45) / 2)                      # el objetivo abarca 45 grados

def predecir_pixel(punto):
    a_la_derecha, hacia_arriba, lejos = mirada @ (punto - ojo)
    return [round(240 + aumento * a_la_derecha / lejos), round(180 - aumento * hacia_arriba / lejos)]

imagen = foto()
for dedo in YEMAS:
    print(f"{dedo:>8}: predicho {predecir_pixel(datos.geom(YEMAS[dedo]).xpos)}, visto {buscar_yema(imagen, dedo)}")'''), md('''
**Dos píxeles de diferencia como mucho, y sin mirar la foto.** La mano sabe dónde va a verse. Toda la geometría está en una línea: `mirada @ (punto - ojo)`. En el tema 2.4 construirás esa tabla paso a paso.

### Girar y mover a la vez (temas 3.6 y 7.1)

Una yema va pegada a su hueso. Si sabes dónde está el hueso y cómo está girado, sabes dónde está la yema: **giro @ posición dentro del hueso + sitio del hueso**. Comprobémoslo con MuJoCo:
'''), code('''hueso = datos.body("if_ds")                         # el último hueso del índice
giro_del_hueso = hueso.xmat.reshape(3, 3)           # xmat: los 9 números del giro, seguidos (apartados §mas_mujoco y §formas)
dentro = modelo.geom("if_tip").pos                  # dónde va pegada la yema, visto desde el hueso

print("A mano:", (giro_del_hueso @ dentro + hueso.xpos).round(4))
print("MuJoCo:", datos.geom("if_tip").xpos.round(4))'''), md('''
Encadenando esa cuenta, hueso a hueso, se llega de la muñeca a la punta. Para no arrastrar dos cosas, el giro y el sitio, se suelen meter juntas en una tabla de 4 × 4. Para usarla con un punto, se le añade un 1 al final:
'''), code('''T = np.eye(4)                              # unos en la diagonal: «ni gira ni mueve»
T[:3, :3] = giro_del_hueso                 # arriba a la izquierda, el giro
T[:3, 3] = hueso.xpos                      # la última columna, el sitio
punto = np.concatenate([dentro, [1]])      # al punto se le añade un 1 al final
print((T @ punto).round(4))'''), md('''
Los tres primeros números son la yema, como antes. Lo bueno es que estas tablas **se encadenan** (solo para leer):

```python
T_mesa_yema = T_mesa_mano @ T_mano_yema     # otra de 4 × 4: el sitio, en su última columna
T_yema_mano = np.linalg.inv(T_mano_yema)
```

Lee los nombres: `T_mesa_mano` es «la mano, vista desde la mesa». Al multiplicar, **lo de en medio se cancela**, como las formas: mesa–mano, mano–yema, queda mesa–yema. `np.linalg.inv` da la vuelta: de «la yema vista desde la mano» a «la mano vista desde la yema». Lo usarás para saber dónde está la cámara (7.5).

### La mejor recta, de un golpe (tema 3.2)

En el proyecto de la parte 4 aprendiste la regla poco a poco. Para una recta hay un atajo, **mínimos cuadrados**: NumPy encuentra directamente los dos números que menos se equivocan.
'''), code('''filas = np.array([249, 205, 158, 115, 82])
grados = np.array([15, 30, 45, 60, 75])

X = np.stack([filas, np.ones(5)], axis=1)          # columna 0: la fila; columna 1: unos
solucion, *_ = np.linalg.lstsq(X, grados, rcond=None)
k, b = solucion
print(f"grados = {k:.3f} × fila + {b:.1f}")
print("Para la fila 150 hacen falta", round(float(k * 150 + b), 1), "grados")'''), md('''
La columna de unos está para el `+ b`: `X @ solucion` es `fila × k + 1 × b`. `*_` recoge todo lo demás que devuelve `lstsq` y no nos interesa.

¿Por qué aprender paso a paso, si existe esto? Porque el atajo solo vale cuando la respuesta es una suma de datos por pesos, como una recta o un plano. Una red dobla esas sumas, y ahí no hay atajo.

> **Para recordar:** `a @ b` multiplica y suma. `(4, 3) @ (3, 2)` da `(4, 2)`: lo de en medio coincide y desaparece. `t.T` da la vuelta. `np.linalg.norm(p - q)`, la distancia entre dos puntos.
'''), *turno('''
Una capa recibe 32 datos de 16 números, una postura en cada fila, y tiene 64 neuronas. ¿Qué forma tiene que tener `W`? ¿Y la salida?
''', '''forma_de_W = ...
forma_de_salida = ...
comprueba(forma_de_W, (16, 64))
comprueba(forma_de_salida, (32, 64))''', ['''forma_de_W = (16, 64)''', '''forma_de_salida = (32, 64)'''],
    "`(32, 16) @ (?, ?)`. La primera interrogación tiene que coincidir con el 16.",
    "16 entradas, 64 neuronas. En PyTorch, esa capa se escribe `nn.Linear(16, 64)`: los mismos dos números."), md('''
## §lotes. Miles de fotos a la vez: conjuntos de datos

**Ya sabes** que una foto es una tabla. **Lo nuevo:** juntar muchas, prepararlas y **separar unas para aprender y otras para examinar**. Con eso, en este apartado la mano va a adivinar su ángulo mirándose, sin reglas de color. Conviene haber leído antes el apartado §formas.

### Un balbuceo pequeño (tema 2.5)

Sesenta órdenes al azar, cada una con su foto. Las fotos se guardan **pequeñas**: `foto()[::10, ::10]` se queda con una fila y una columna de cada diez. El `.copy()` hace falta: sin él, cada foto pequeña sería una ventana a la grande (apartado §foto), y la grande seguiría ocupando sitio.
'''), code('''azar = np.random.default_rng(0)
ordenes = azar.uniform(0, 90, 60)
fotos = []
for orden in ordenes:
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=500)
    fotos.append(foto()[::10, ::10].copy())

X = np.stack(fotos)
print("Forma:", X.shape, "| tipo:", X.dtype, "| megas:", X.nbytes / 1e6)
mediapy.show_images(X[:8], titles=[f"{o:.0f} grados" for o in ordenes[:8]], height=100, columns=8)'''), md('''
`(60, 36, 48, 3)`: 60 fotos de 36 filas, 48 columnas y 3 colores. `X[:8]` son las ocho primeras fotos, igual que en una lista.

¿Por qué pequeñas? Haz la cuenta de 2.000 fotos grandes:
'''), code('''grandes = 2000 * 360 * 480 * 3
pequenas = 2000 * 36 * 48 * 3
print(f"2.000 fotos grandes: {grandes / 1e9:.1f} GB. Con decimales de 8 bytes: {grandes * 8 / 1e9:.1f} GB")
print(f"2.000 pequeñas: {pequenas / 1e6:.0f} MB")'''), md('''
Los enteros `uint8` ocupan 1 byte cada uno; un decimal normal de NumPy, 8. Por eso las fotos se guardan como `uint8`, y solo se pasan a decimales, mejor `np.float32`, de 4 bytes, cuando toca hacer cuentas.

### Preparar y separar

Dos pasos que verás en **todos** los entrenamientos con fotos:

1. **Dividir entre 255**, para que los números vayan de 0 a 1.
2. **Barajar y separar**: unas fotos para aprender y otras, que no verá nunca, para el examen.
'''), code('''entradas = (X / 255).reshape(len(X), -1)      # cada foto, una tira de 5.184 números
barajadas = azar.permutation(len(X))
aprender = barajadas[:48]
examen = barajadas[48:]

print("Entradas:", entradas.shape)
print("Para aprender:", entradas[aprender].shape, "| para el examen:", entradas[examen].shape)'''), md('''
`entradas[aprender]` saca 48 filas de golpe, las de esas posiciones. **Se baraja siempre la lista de posiciones**, nunca las fotos por un lado y las órdenes por otro: así cada foto sigue con su orden.

### Adivinar mirando: el recuerdo más parecido

La idea más sencilla que existe: ante una foto nueva, busca **la más parecida** de las que recuerdas y contesta su ángulo. Es lo que hace P0.2 con las posturas. Todas contra todas, en una línea:
'''), code('''diferencias = entradas[examen][:, None] - entradas[aprender][None]
print("Restas:", diferencias.shape)
distancias = (diferencias ** 2).mean(axis=2)
print("Distancias:", distancias.shape)

mas_parecida = distancias.argmin(axis=1)
respuestas = ordenes[aprender][mas_parecida]
fallo = np.abs(respuestas - ordenes[examen]).mean()

print(f"Fallo medio en fotos nuevas: {fallo:.1f} grados")
print(f"Contestando siempre la media: {np.abs(ordenes[aprender].mean() - ordenes[examen]).mean():.1f} grados")'''), md('''
**La mano ha adivinado su ángulo mirándose**, en fotos que no había visto y sin una sola regla de color. Sigue las formas, que lo cuentan todo:

| Línea | Forma |
|---|---|
| `entradas[examen][:, None]` | `(12, 1, 5184)`: las 12 del examen, con un hueco en medio |
| `entradas[aprender][None]` | `(1, 48, 5184)`: las 48 recordadas, con un hueco delante |
| La resta | `(12, 48, 5184)`: los huecos se estiran, y sale cada una contra cada una |
| `.mean(axis=2)` | `(12, 48)`: desaparecen los píxeles, queda una distancia por pareja |
| `.argmin(axis=1)` | `(12,)`: para cada foto del examen, la posición de la más parecida |

### ¿Cuántos ejemplos hacen falta?
'''), code('''for cuantos in [3, 6, 12, 24, 48]:
    d = distancias[:, :cuantos]
    fallo = np.abs(ordenes[aprender][:cuantos][d.argmin(axis=1)] - ordenes[examen]).mean()
    print(f"recordando {cuantos:2d} fotos, falla {fallo:4.1f} grados")'''), md('''
Más experiencia, menos fallo. Pero este método tiene un techo: **no aprende ninguna regla**, solo recuerda. Con los 16 motores a la vez harían falta muchísimas fotos para tener siempre una parecida. Una red aprende la regla, y por eso acertará con posturas intermedias (3.5 y 3.8).

### El color, delante o detrás

NumPy y las cámaras ponen el color **al final**, `(60, 36, 48, 3)`. PyTorch lo quiere **delante**, `(60, 3, 36, 48)`. `transpose` reordena las direcciones: le dices en qué orden quieres las antiguas.
'''), code('''para_pytorch = X.transpose(0, 3, 1, 2)
print(X.shape, "→", para_pytorch.shape)
print("El mismo número:", X[5, 10, 20, 0], "y", para_pytorch[5, 0, 10, 20])'''), md('''
⚠️ `reshape` **no** sirve para esto: daría la forma correcta con los píxeles revueltos, y sin avisar.

> **Para recordar:** un conjunto de fotos es `(cuántas, filas, columnas, colores)`. Divide entre 255. Baraja posiciones y separa un examen que no se toca. `transpose` cambia el orden de las direcciones; `reshape`, el reparto.
'''), *turno('''
Tienes 10 datos, ya barajados. Escribe las dos líneas que separan **el 80 %** para aprender y el resto para el examen.
''', '''posiciones = np.random.default_rng(1).permutation(10)
corte = round(10 * 0.8)
para_aprender = ...
para_examen = ...
comprueba(para_aprender, posiciones.tolist()[0:8])
comprueba(para_examen, posiciones.tolist()[8:10])''', ['''para_aprender = posiciones[:corte]''', '''para_examen = posiciones[corte:]'''],
    "Dos rebanadas: hasta el corte y desde el corte.",
    "Ninguna posición sale en las dos listas, y eso es lo importante: si una foto del examen se cuela en la práctica, la nota es mentira."), md('''
## §mirar_mas. Mirar mejor: ventanas, manchas y profundidad

**Ya sabes** elegir píxeles por su color. **Lo nuevo:** mirar cada píxel **junto con sus vecinos**, separar manchas y saber a qué distancia está cada cosa. Conviene haber leído antes el apartado §formas.

### Bordes: comparar cada píxel con el de al lado

Un borde es un sitio donde el color cambia de golpe. Si restas cada columna de la siguiente, donde todo es igual sale 0 y donde hay un borde sale un número grande:
'''), code('''mujoco.mj_resetData(modelo, datos)
mujoco.mj_step(modelo, datos, nstep=500)

gris = foto().mean(axis=2)
bordes = np.abs(gris[:, 1:] - gris[:, :-1])
print(gris.shape, "→", bordes.shape)
mediapy.show_images([gris / 255, np.clip(bordes / 60, 0, 1)], titles=["en gris", "sus bordes"], width=360)'''), md('''
(`np.clip` recorta lo que se sale; apartado §mas_numeros.) `gris[:, 1:]` son todas las columnas menos la primera; `gris[:, :-1]`, todas menos la última. Restadas, cada una con su vecina, **sin bucles**. La silueta de la mano se dibuja sola, sin saber nada de colores.

### La ventana que recorre la foto (tema 3.8)

Generalicemos. Una ventanita de 3 × 3 pesos, el **filtro**, se pasea por toda la foto. En cada sitio multiplica los nueve píxeles que tiene debajo por sus nueve pesos y suma:
'''), code('''def filtrar(imagen, filtro):
    n = len(filtro)
    alto, ancho = imagen.shape
    salida = np.zeros((alto - n + 1, ancho - n + 1))
    for f in range(salida.shape[0]):
        for c in range(salida.shape[1]):
            salida[f, c] = (imagen[f:f + n, c:c + n] * filtro).sum()
    return salida

pequena = gris[::4, ::4]
suavizar = np.ones((3, 3)) / 9
verticales = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])
horizontales = verticales.T

resultados = [pequena / 255, filtrar(pequena, suavizar) / 255,
              np.clip(np.abs(filtrar(pequena, verticales)) / 200, 0, 1),
              np.clip(np.abs(filtrar(pequena, horizontales)) / 200, 0, 1)]
mediapy.show_images(resultados, titles=["foto", "suavizar", "bordes verticales", "bordes horizontales"], width=240)'''), md('''
**El mismo programa ve cosas distintas según los nueve números del filtro.** Con todos iguales, emborrona. Con negativos a un lado y positivos al otro, encuentra bordes.

Y ahora, la idea grande del tema 3.8: en una **red convolucional nadie escribe esos nueve números. Los aprende**, igual que aprendiste `k`. Tendrá decenas de filtros, y los suyos se especializarán en lo que haga falta para encontrar una yema.

### Separar manchas: cómo no dejarse engañar (tema 7.6)

¿Recuerdas las dos yemas rojas del apartado §bloque_f? `buscar_yema` hacía la media de las dos y apuntaba al suelo. `label`, de la biblioteca SciPy, numera las manchas que no se tocan:
'''), code('''from scipy import ndimage

modelo.geom("mf_tip").rgba = COLORES["indice"] + [1]
dos_rojas = foto()
modelo.geom("mf_tip").rgba = COLORES["corazon"] + [1]

mascara = es_del_color(dos_rojas, "indice")
print("Con la media de todo:", buscar_yema(dos_rojas, "indice"))

etiquetas, cuantas = ndimage.label(mascara)
print("Manchas distintas:", cuantas)
for n in range(1, cuantas + 1):
    filas, columnas = np.nonzero(etiquetas == n)
    print(f"  mancha {n}: {len(filas)} píxeles, centro {[round(float(columnas.mean())), round(float(filas.mean()))]}")'''), md('''
`etiquetas` es una tabla como la foto, con un 0 donde no hay nada, un 1 en la primera mancha y un 2 en la segunda. Ahora el programa sabe que hay **dos**, y puede sospechar. En el tema 7.6 separarás así los objetos de una mesa.

### A qué distancia está cada cosa (tema 7.6)

El dibujante de MuJoCo sabe hacer otra clase de foto, en la que cada píxel no guarda un color, sino **a cuántos metros está**. Las cámaras de profundidad reales hacen lo mismo:
'''), code('''fotografo.enable_depth_rendering()
fotografo.update_scene(datos, camara)
profundidad = fotografo.render()
fotografo.disable_depth_rendering()

print(profundidad.shape, profundidad.dtype)
imagen = foto()
for dedo in YEMAS:
    c, f = buscar_yema(imagen, dedo)
    print(f"{dedo:>8}: a {profundidad[f, c] * 100:.0f} cm del ojo")
mediapy.show_image(1 - np.clip((profundidad - 0.25) / 0.4, 0, 1), width=360)'''), md('''
(Blanco es cerca; negro, lejos.) El pulgar está 12 centímetros más lejos que el índice: es una de las razones de que su yema ocupe la mitad de píxeles.

⚠️ `disable_depth_rendering()` devuelve al dibujante a su modo normal. Si se te olvida, `foto()` seguirá dando distancias. Es un buen sitio para un `try` … `finally`.

### Qué se ha movido (tema 3.1)
'''), code('''antes = foto()
ordenar("indice", 60)
mujoco.mj_step(modelo, datos, nstep=1000)
despues = foto()

cambio = np.abs(antes.astype(int) - despues.astype(int)).sum(axis=2) > 60
filas, columnas = np.nonzero(cambio)
print(f"Ha cambiado el {cambio.mean():.1%} de la foto")
print("Entre las filas", filas.min(), "y", filas.max(), "y las columnas", columnas.min(), "y", columnas.max())
mediapy.show_images([antes, despues, cambio], titles=["antes", "después", "lo que ha cambiado"], width=300)'''), md('''
Se ven las dos siluetas del dedo: donde estaba y donde está. Así, **dando una orden y mirando qué cambia**, descubre un bebé qué manos son las suyas, y es lo que harás en el tema 3.1.

> **Para recordar:** restar vecinos da los bordes. Un filtro es una ventana de pesos que recorre la foto, y una red convolucional aprende esos pesos. `label` separa manchas. Restar dos fotos enseña qué se ha movido.
'''), *turno('''
Escribe `caja(mascara)`: devuelve los cuatro límites de una mancha, `[primera fila, última fila, primera columna, última columna]`, como enteros normales.
''', '''def caja(mascara):
    filas, columnas = np.nonzero(mascara)
    return ...

prueba = np.zeros((10, 12), dtype=bool)
prueba[3:6, 7:11] = True
comprueba(caja(prueba), [3, 5, 7, 10])
if caja(prueba) == [3, 5, 7, 10]:
    comprueba([type(n).__name__ for n in caja(prueba)], ["int"] * 4)''', ['''    return [int(filas.min()), int(filas.max()), int(columnas.min()), int(columnas.max())]'''],
    "Las piezas son `filas.min()`, `filas.max()` y lo mismo con las columnas, todo dentro de `int(...)`.",
    "Una caja así se llama *bounding box*. Es como contestan muchos detectores de objetos: «hay una taza, y está dentro de este rectángulo»."), md('''
## §mas_azar. Ruido, medias y suerte

**Ya sabes** sacar números al azar y repetir un experimento con una semilla. **Lo nuevo:** imitar el ruido de un sensor, quitarlo, y saber **cuándo un resultado es suerte**.

### El ruido de un sensor (tema 2.3)

`uniform` reparte por igual. El ruido real no es así: casi siempre es pequeño y, de vez en cuando, grande. Esa forma de campana la da `normal(centro, desviación, cuántos)`:
'''), code('''azar = np.random.default_rng(0)
medidas = 60 + azar.normal(0, 1.5, 1000)

print("Media:", medidas.mean().round(2), "| desviación:", medidas.std().round(2))
print(f"A menos de 1,5 grados: {(np.abs(medidas - 60) < 1.5).mean():.0%}")
print(f"A menos de 3 grados:   {(np.abs(medidas - 60) < 3).mean():.0%}")

plt.figure(figsize=(6, 2.6))
plt.hist(medidas, bins=30, color="tab:blue")
plt.xlabel("lo que dice el sensor (grados); la verdad es 60")
plt.ylabel("cuántas veces")
plt.show()'''), md('''
Regla práctica: en una campana, dos de cada tres medidas caen a menos de **una** desviación del centro, y 95 de cada 100, a menos de **dos**. `plt.hist` cuenta cuántos datos caen en cada franja: se llama **histograma**.

`(... < 1.5).mean()` es un truco que usarás siempre: la media de una máscara es **la proporción** de `True`. Y `:.0%` la escribe como porcentaje (apartado §mas_textos).

### Quitar el ruido tiene un precio (tema 4.2)

Un filtro que promedia las últimas medidas suaviza el ruido, pero **llega tarde**: mezcla el presente con el pasado.
'''), code('''tiempo = np.arange(200) * 0.02
verdad = 30 + 25 * np.sin(tiempo * 1.0)
medido = verdad + np.random.default_rng(0).normal(0, 3, 200)

def media_movil(x, ventana):
    return np.array([x[max(0, i - ventana + 1):i + 1].mean() for i in range(len(x))])

for ventana in [1, 5, 15, 40]:
    fallo = np.abs(media_movil(medido, ventana) - verdad).mean()
    print(f"ventana de {ventana:2d}: se equivoca {fallo:.2f} grados")

plt.figure(figsize=(7, 3.2))
plt.plot(tiempo, medido, color="lightgray", label="sensor")
plt.plot(tiempo, verdad, color="black", label="verdad")
plt.plot(tiempo, media_movil(medido, 5), color="tab:green", label="ventana de 5")
plt.plot(tiempo, media_movil(medido, 40), color="tab:red", label="ventana de 40")
plt.xlabel("tiempo (segundos)")
plt.ylabel("ángulo (grados)")
plt.legend()
plt.show()'''), md('''
Sin filtro, mucho ruido. Con 40, una línea preciosa que va **con retraso**, y el resultado es peor que no filtrar. El punto bueno está en medio. Por eso el hito del tema 4.2 pide las dos cosas: menos ruido **y** poco retraso.

### ¿Cuál de las dos manos es la mía? (tema 3.1)

Das 30 órdenes al azar y miras dos manos en la foto. Una te obedece, con ruido; la otra va por libre. La **correlación** mide si dos listas se mueven juntas. Cerca de 1, suben y bajan a la vez. Cerca de −1, cuando una sube la otra baja, y también van unidas: es lo que hace la fila de tu yema cuando subes la orden. Cerca de 0, no se ve relación.
'''), code('''azar = np.random.default_rng(1)
ordenes = azar.uniform(0, 90, 30)
mano_a = azar.uniform(0, 90, 30)
mano_b = ordenes + azar.normal(0, 8, 30)

print("Mano A:", np.corrcoef(ordenes, mano_a)[0, 1].round(2))
print("Mano B:", np.corrcoef(ordenes, mano_b)[0, 1].round(2))'''), md('''
`np.corrcoef` devuelve una tabla de 2 × 2, y `[0, 1]` es el número que interesa: la primera lista con la segunda. La mía es la B. (El −0,22 de la A es casualidad: está mucho más cerca de 0 que de −1.)

### Probar cosas nuevas, de vez en cuando (tema 5.2)

Un robot que solo repite lo que mejor le ha ido puede quedarse para siempre con algo mediocre. El remedio clásico: **una de cada diez veces, prueba al azar**.

```python
if azar.random() < 0.1:
    accion = azar.integers(cuantas_acciones)      # explorar
else:
    accion = valores.argmax()                     # aprovechar
```

`azar.random()` da un decimal entre 0 y 1; es menor que 0,1 una vez de cada diez, por término medio. Este `if` tiene nombre propio, *epsilon-greedy*, y lo verás tal cual.

### ¿Mejora, o suerte? (tema 5.8)

Un robot acierta, en realidad, 8 de cada 10 veces. Tú no lo sabes: lo pruebas. **¿Cuánto te puede engañar una sola tanda de 10 pruebas?** Repetimos la tanda mil veces:
'''), code('''for pruebas in [10, 50, 200]:
    tandas = [(np.random.default_rng(s).random(pruebas) < 0.8).mean() for s in range(1000)]
    bajo, alto = np.percentile(tandas, [2.5, 97.5])
    print(f"con {pruebas:3d} pruebas, 95 de cada 100 tandas dan entre {bajo:.0%} y {alto:.0%}")'''), md('''
Con 10 pruebas, el mismo robot puede sacar un 5 o un 10. Quien compare dos robots con diez pruebas cada uno se está jugando el resultado a los dados. Por eso hitos como el del tema 7.2 piden 200 pruebas.

`np.percentile(datos, [2.5, 97.5])` da los dos valores que dejan fuera el 2,5 % más bajo y el 2,5 % más alto: entre ellos está el 95 % central.

### Un mundo distinto en cada intento (tema 6.3)

Si el robot aprende con un solo peso, se rompe con otro. Se entrena cambiando el mundo al azar. El modelo se modifica como cualquier tabla, **y después se devuelve a su sitio**:
'''), code('''azar = np.random.default_rng(0)
pesos_originales = modelo.body_mass.copy()
angulos = []
try:
    for intento in range(8):
        modelo.body_mass[:] = pesos_originales * azar.uniform(0.5, 2.0)
        mujoco.mj_resetData(modelo, datos)
        ordenar("indice", 45)
        mujoco.mj_step(modelo, datos, nstep=1000)
        angulos.append(round(angulo_real("indice"), 1))
finally:
    modelo.body_mass[:] = pesos_originales

print("La misma orden, 45 grados, con manos de distinto peso:")
print(angulos)'''), md('''
Entre la mitad y el doble de peso, el dedo acaba en sitios distintos con la misma orden. Una mano que haya practicado así no se sorprenderá en el mundo real.

Dos detalles de Python: `.copy()` guarda los pesos de verdad, y no otra etiqueta de la misma tabla. Y `body_mass[:] = ...` cambia **el contenido** de la tabla que usa MuJoCo.

> **Para recordar:** `normal` imita el ruido. La media de una máscara es una proporción. Filtrar quita ruido y añade retraso. Con pocas pruebas, manda la suerte. Si cambias el modelo, devuélvelo a su sitio.
'''), *turno('''
Completa `elegir`: con probabilidad `epsilon`, una acción al azar (`azar.integers(len(valores))`); si no, la que más vale.
''', '''def elegir(valores, epsilon, azar):
    if ...:
        return int(azar.integers(len(valores)))
    return int(valores.argmax())

valores = np.array([0.1, 0.9, 0.3])
azar = np.random.default_rng(0)
nunca = [elegir(valores, 0.0, azar) for _ in range(100)]
mitad = [elegir(valores, 0.5, azar) for _ in range(1000)]
comprueba(set(nunca), {1})
comprueba(0.6 < mitad.count(1) / 1000 < 0.73, True)''', ['''    if azar.random() < epsilon:'''],
    "`azar.random()` da un decimal entre 0 y 1. ¿Cuándo es menor que `epsilon`?",
    "`set(nunca)` quita los repetidos y `mitad.count(1)` cuenta cuántos unos hay. Con la mitad de las veces al azar, la mejor sale dos de cada tres: la mitad que aprovecha, más un tercio de la mitad que explora. Mientras no cambies los tres puntos, explora siempre, porque `...` cuenta como verdadero."), md('''
## §mas_graficas. Gráficas que contestan preguntas

**Ya sabes** dibujar una línea y dos cuadros. **Lo nuevo:** los cinco dibujos que verás en los temas de aprendizaje, y qué pregunta contesta cada uno. Conviene haber leído antes el apartado §formas.

### Muchos cuadros a la vez: `ejes.flat`
'''), code('''figura, ejes = plt.subplots(2, 3, figsize=(8, 4))
print("ejes es una tabla de", ejes.shape)
for cuadro, orden in zip(ejes.flat, range(0, 90, 15)):
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=500)
    cuadro.imshow(foto())
    cuadro.set_title(f"{orden} grados")
    cuadro.axis("off")
plt.tight_layout()
plt.show()'''), md('''
Con varias filas y columnas, `ejes` es una tabla de cuadros: `ejes[0, 2]` es el de arriba a la derecha. `ejes.flat` los recorre todos seguidos, y `zip` empareja cada cuadro con su orden. El tercer número de `range(0, 90, 15)` es el salto: 0, 15, 30, 45, 60 y 75. `np.arange(0, 91, 6)`, en la celda siguiente, hace lo mismo y da una tabla: de 0 a 90, de 6 en 6.

### Puntos con color: ver tres datos a la vez

`plt.scatter` dibuja puntos sueltos. Con `c=`, el color cuenta un tercer dato. Pregunta que contesta: **¿por dónde se mueve la yema, y con qué ángulo está en cada sitio?**
'''), code('''grados = np.arange(0, 91, 6)
sitios = []
for orden in grados:
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=1000)
    sitios.append(buscar_yema(foto(), "indice"))
sitios = np.array(sitios)

plt.figure(figsize=(5, 4))
plt.scatter(sitios[:, 0], sitios[:, 1], c=grados, cmap="viridis")
plt.colorbar(label="orden (grados)")
plt.gca().invert_yaxis()
plt.xlabel("columna")
plt.ylabel("fila")
plt.title("El camino de la yema en la foto")
plt.show()'''), md('''
Se ve de un vistazo: la yema sube casi recta, después se va hacia la izquierda, y en los últimos grados avanza la mitad que en el centro. `cmap` es la paleta y `colorbar`, su leyenda. `plt.gca().invert_yaxis()` da la vuelta al eje vertical, para que la fila 0 quede arriba, como en la foto (`gca` es «el cuadro actual»).

### Varias repeticiones: la media y su banda (temas 5.5 y 5.8)

Un entrenamiento se repite con varias semillas. Se dibuja **la media**, y alrededor una banda con **lo que varía**. (Curvas inventadas, con la forma de las reales.) No hace falta que entiendas la línea que las fabrica: `1 - np.exp(-vueltas / 10)` es una curva que sube deprisa y se va frenando al acercarse a 1, y `azar.normal(0, 0.05, 50)` le añade 50 temblores pequeños (apartado §mas_azar).
'''), code('''azar = np.random.default_rng(0)
vueltas = np.arange(50)
curvas = np.array([1 - np.exp(-vueltas / azar.uniform(8, 20)) + azar.normal(0, 0.05, 50) for _ in range(5)])
media = curvas.mean(axis=0)
desviacion = curvas.std(axis=0)
print("Cinco curvas de 50 puntos:", curvas.shape, "→ su media:", media.shape)

plt.figure(figsize=(6, 3.2))
plt.fill_between(vueltas, media - desviacion, media + desviacion, alpha=0.3, label="lo que varía")
plt.plot(vueltas, media, label="media de 5 semillas")
plt.xlabel("vuelta")
plt.ylabel("acierto")
plt.legend()
plt.show()'''), md('''
`fill_between` pinta entre dos líneas, y `alpha=0.3` la hace transparente. **Cómo leerla:** la banda dice cuánto cambia el resultado de una semilla a otra. Con pocas semillas, como estas cinco, si las bandas de dos métodos se pisan mucho todavía no puedes decir que uno sea mejor: hay que repetir con más (apartado §experimentos). Una curva sin banda en un artículo es para desconfiar.

### Un mapa de calor: ver una tabla de números (temas 3.10, 5.4 y 10.4)

Los pesos de una red, el valor de cada casilla, a qué hace caso una red con atención: todo son tablas, y se miran así.
'''), code('''valor = np.array([[-(f + abs(4 - c)) for c in range(5)] for f in range(4)])

plt.figure(figsize=(5, 3.4))
plt.imshow(valor, cmap="viridis")
plt.colorbar(label="valor")
for f in range(4):
    for c in range(5):
        plt.text(c, f, valor[f, c], ha="center", va="center", color="white" if valor[f, c] < -3 else "black")
plt.title("El valor de cada casilla")
plt.xticks(range(5))
plt.yticks(range(4))
plt.xlabel("columna")
plt.ylabel("fila")
plt.show()'''), md('''
Cada número es el valor de una casilla: 0 en la meta, arriba a la derecha, y −7 en la más lejana. `[[… for c in range(5)] for f in range(4)]` es una lista de filas: por cada fila, una lista con sus 5 columnas. `plt.text(c, f, …)` escribe el número encima de su casilla: **primero la columna y después la fila**, al revés que en `valor[f, c]`. `ha` y `va` lo centran a lo ancho y a lo alto, y `plt.xticks(range(5))` pone un número en cada columna.

### Errores que bajan mucho: escala logarítmica (tema 3.11)

Un error que pasa de 100 a 0,01 parece, en una gráfica normal, una línea aplastada contra el suelo. Con `plt.yscale("log")`, cada raya **con número** es diez veces la de debajo, y se ve si sigue aprendiendo:
'''), code('''vueltas = np.arange(200)
error = 100 * 0.95 ** vueltas + 0.01

figura, (normal, logaritmica) = plt.subplots(1, 2, figsize=(8, 2.8))
normal.plot(vueltas, error)
normal.set_title("escala normal: ¿ha parado?")
logaritmica.plot(vueltas, error)
logaritmica.set_yscale("log")
logaritmica.set_title("logarítmica: sigue bajando")
plt.tight_layout()
plt.show()'''), md('''
Es la misma curva. **Mira siempre los números del eje** antes de sacar conclusiones. En una escala logarítmica, matplotlib los escribe como potencias de 10: 10², 10¹, 10⁰, 10⁻¹ y 10⁻² son 100, 10, 1, 0,1 y 0,01.

`plt.grid(True)` pone una rejilla, y `plt.xlim(0, 50)` o `plt.ylim(0, 1)` fijan qué trozo se ve. Para guardar una gráfica en un archivo, `plt.savefig("curva.png", dpi=150)` **antes** de `plt.show()`.

| Pregunta | Dibujo |
|---|---|
| ¿Cómo cambia algo con el tiempo? | `plot` |
| ¿Tienen que ver estas dos cosas? | `scatter` |
| ¿Cómo se reparten los datos? | `hist` (apartado §mas_azar) |
| ¿Es de fiar esta mejora? | `plot` con `fill_between` |
| ¿Qué hay dentro de esta tabla? | `imshow` con `colorbar` |
| ¿Sigue bajando el error? | `plot` con `yscale("log")` |

> **Para recordar:** primero la pregunta, después el dibujo. `ejes.flat` recorre los cuadros. Una curva de aprendizaje honrada lleva su banda. Mira si el eje es logarítmico.
'''), *turno('''
`notas` tiene 4 semillas de 6 vueltas cada una. Calcula la curva media (6 números) y di en qué vuelta es más alta, **contando desde la 0**.
''', '''notas = np.array([[0, 2, 5, 7, 8, 7], [1, 3, 4, 8, 9, 8], [0, 1, 6, 7, 9, 9], [0, 2, 5, 6, 8, 8]])
media = ...
mejor_vuelta = ...

comprueba(media, [0.25, 2.0, 5.0, 7.0, 8.5, 8.0])
comprueba(mejor_vuelta, 4)''', ['''media = notas.mean(axis=0)''', '''mejor_vuelta = media.argmax()'''],
    "Tienen que desaparecer las semillas, que son las filas. Y `argmax` da la posición del mayor.",
    "En la vuelta 5 ya baja un poco. Si te quedas con la red de la vuelta 4, estás haciendo **parada temprana** (apartado §mas_bucles).")]
