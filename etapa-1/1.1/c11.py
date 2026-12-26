"""El cuaderno C1.1: posición, velocidad y derivada. Lo monta generar_cuadernos.py."""
from comun import CUBO, MUNDOS
from cuaderno import CORRECTOR, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
def acercarse(tiempo=0.2, separaciones=(0.2, 0.1, 0.05, 0.01)):
    """La curva de la caída, con la recta que une dos puntos cada vez más juntos."""
    curva = lambda t: 1 - 4.9 * t ** 2
    t = np.linspace(0, 0.44, 100)
    figura, cuadros = plt.subplots(1, 4, figsize=(14, 3.6), sharey=True)
    for cuadro, h in zip(cuadros, separaciones):
        m = (curva(tiempo + h) - curva(tiempo)) / h
        cuadro.plot(t, curva(t), color=ROJO, linewidth=2)
        cuadro.plot(t, curva(tiempo) + m * (t - tiempo), color=AZUL, linewidth=1.5)
        cuadro.plot([tiempo, tiempo + h], [curva(tiempo), curva(tiempo + h)], "o", color=AZUL, markersize=7)
        cuadro.set_title("separados " + con_coma(h, 2) + " s: " + con_coma(m, 2) + " m/s")
        cuadro.set_ylim(0, 1.45)
        cuadro.set_xlabel("tiempo (s)")
    cuadros[0].set_ylabel("altura (m)")
    plt.show()

def tirar_del_dedo(orden=60, pasos=150):
    """Manda el índice a una orden y apunta, en cada paso, el tiempo, el ángulo y la velocidad de su nudillo."""
    volver_a_la_mano()
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    paginas = []
    for _ in range(pasos):
        paginas.append([datos.time, angulo_real("indice"), float(np.degrees(datos.joint("if_mcp").qvel[0]))])
        mujoco.mj_step(modelo, datos)
    return np.array(paginas)

print("Taller listo.")
'''

C = [md(r'''
# C1.1 · Ir deprisa en un instante: la derivada

**Etapa 1, un mundo con física. Cuaderno de ciencia.** Acompaña a P1.1, donde calculaste la velocidad de un cubo que cae.

## Qué vas a entender hoy

En P1.1 usaste la velocidad «de ahora mismo» sin pensarlo mucho. Pero es una idea muy rara. Una velocidad es moverse durante un tiempo, y en un instante **no hay tiempo** ni hay movimiento. ¿Qué significa entonces que el cubo va a 2 metros por segundo *justo ahora*?

La respuesta tardó siglos en llegar, y es una de las mejores ideas de la historia. Se llama **derivada**:

1. Qué cuenta la forma de una caída, y la regla sencillísima que esconde.
2. Cómo pasar de «la velocidad de un tramo» a «la de un instante».
3. Cómo calcular derivadas **a mano**, con un dibujo.
4. Por qué donde la derivada vale **cero** pasa siempre algo importante. Es la idea con la que aprenden las redes neuronales.
5. De dónde salían los dos errores de la cámara, y un truco para quitar uno.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 5 es buen sitio para parar.
'''), recuerda([
    ("¿Qué es la pendiente de una recta?", "Cuánto cambia la salida por cada paso de la entrada: subida entre avance."),
    ("Si miras una curva muy de cerca, ¿qué parece?", "Una recta. Es el apartado 5 de C0.5."),
    ("En P1.1, con el sensor, ¿qué pasaba al juntar las dos medidas?", "La velocidad calculada se parecía cada vez más a la del simulador."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + MUNDOS + CUBO + CORRECTOR + EXTRA, True), md(r'''
## 2. Verlo: dos puntos que se acercan

La curva roja es la altura del cubo mientras cae. Los dos puntos azules son dos instantes; el primero está siempre en 0,2 segundos, y el segundo se le va acercando. La recta azul pasa por los dos.
'''), code('acercarse()'), md(r'''
**Qué acabas de ver.** En el primer dibujo, la recta **corta** la curva: pasa por los dos puntos y se separa de ella. En el último, los puntos están pegados y la recta **la acaricia**: tiene justo la inclinación de la curva en ese sitio.

El número de cada título es la pendiente de la recta azul, y una pendiente de «altura entre tiempo» es una velocidad. Va cambiando: −2,94, −2,45, −2,20, −2,01… Cada vez cambia menos. Parece que se dirige a algún sitio.

Ese sitio es la velocidad **en el instante 0,2**. Hoy vas a calcular cuál es exactamente.
'''), md(r'''
## 3. La caída, en una fórmula

### 3.1. Lo que descubrió Galileo

En la foto estroboscópica de P1.1, los huecos entre cubo y cubo iban creciendo. ¿Cuánto? La celda suelta el cubo, apunta su altura cada décima de segundo y calcula cuánto cae en cada una:
'''), code('''abrir(primer_mundo)
tabla = tabla_de_caida(1.0, 50)
huecos = -np.diff(tabla[:, 1])
print("Cae en cada décima (cm):", (huecos * 100).round(1))
print("Comparado con la primera:", (huecos / huecos[0]).round(1))'''), md(r'''
**1, 3, 5, 7.** Los números impares, casi clavados. Hace unos cuatrocientos años, Galileo encontró esta misma lista haciendo rodar bolas por una rampa, donde todo va más despacio y se puede medir.

¿Y cuánto ha caído **en total**? Hay que ir sumando los impares:

```text
 tras 1 décima:   1                 = 1   = 1 · 1
 tras 2 décimas:  1 + 3             = 4   = 2 · 2
 tras 3 décimas:  1 + 3 + 5         = 9   = 3 · 3
 tras 4 décimas:  1 + 3 + 5 + 7     = 16  = 4 · 4
```

Salen los **cuadrados**. En el doble de tiempo no cae el doble: cae cuatro veces más. En el triple, nueve veces más.

### 3.2. El número que falta

Entonces, lo que cae es «algún número por el tiempo al cuadrado». ¿Qué número? Se despeja dividiendo:
'''), code('''caido = 1.0 - tabla[1:, 1]
tiempo = tabla[1:, 0]
print("Ha caído (m):         ", caido.round(3))
print("Entre tiempo al cuadrado:", (caido / tiempo ** 2).round(2))'''), md(r'''
Sale casi siempre lo mismo, **unos 4,9**. (Un poco más, porque el simulador avanza a pasitos y se adelanta una pizca; en el tema 1.2 verás por qué.) Así que, soltando el cubo desde 1 metro:

$$\text{altura} = 1 - 4{,}9 \cdot t^2$$

Una caída entera cabe en una línea. En Python:
'''), code('''def altura(t):
    return 1 - 4.9 * t ** 2

for n in range(5):
    print("a los", con_coma(tabla[n, 0]), "s | fórmula:", con_coma(altura(tabla[n, 0]), 3), "m | simulador:", con_coma(tabla[n, 1], 3), "m")'''), md(r'''
Coinciden con 5 milímetros de diferencia como mucho.

> **Para recordar:** lo que cae un objeto crece con el **cuadrado** del tiempo. Doble de tiempo, cuatro veces más.
'''), md(r'''
## 4. La velocidad de un tramo

### 4.1. Una velocidad es una pendiente

En la gráfica de la caída, el eje horizontal es el tiempo y el vertical, la altura. La pendiente entre dos puntos es lo que cambia la altura entre lo que cambia el tiempo. **Es la velocidad media de ese tramo.** Todo lo que aprendiste de pendientes en C0.5 vale aquí:

| En la gráfica | En el mundo |
|---|---|
| Curva muy empinada | Va deprisa |
| Curva plana | Está quieto |
| Va hacia abajo (pendiente negativa) | Baja |
| Es una recta | Va siempre a la misma velocidad |

### 4.2. Metros por segundo y kilómetros por hora

En física se usan **metros por segundo**. Para hacerte una idea, conviene pasarlo a lo que marca un coche. En una hora hay 3600 segundos, y en un kilómetro, 1000 metros. Quien hace 1 metro cada segundo hace 3600 metros en una hora, que son 3,6 kilómetros:

$$1 \text{ m/s} = 3{,}6 \text{ km/h}$$
'''), *turno('''
El cubo empieza con el centro a 1 metro y llega al suelo con el centro a 0,05 metros. Tarda 0,44 segundos. ¿Cuál es su velocidad **media** en toda la caída, en **kilómetros por hora**? Cuidado con el signo. Redondea a 1 decimal.
''', '''media = ...
comprueba(media, -7.8)''', ['''media = round((0.05 - 1) / 0.44 * 3.6, 1)'''],
    "Después menos antes, entre el tiempo: eso son metros por segundo. Y cada metro por segundo son 3,6 kilómetros por hora.",
    "Unos 8 kilómetros por hora de media, el paso de alguien que corre despacio. Al llegar va al doble, a 4,3 m/s, que son unos 15,5. Y eso solo cayendo desde un metro.",
    titulo="¿Va deprisa?"), md(r'''
## 5. La velocidad de un instante

### 5.1. ⚠️ El problema

¿Y a qué velocidad va **justo** a los 0,2 segundos? Si el tramo dura cero, avanza cero:
'''), code('''(altura(0.2) - altura(0.2)) / 0''', falla=True), md(r'''
**Cero entre cero.** Python se niega, y tiene razón: esa cuenta no tiene respuesta. Con un solo punto no hay pendiente; por un punto pasan todas las rectas que quieras.

### 5.2. La solución: acercarse sin llegar

El truco es no poner cero **nunca**. Se coge un tramo pequeño, se calcula, y se mira qué pasa al hacerlo más pequeño. A ese trocito se le suele llamar $h$. La pendiente entre $x$ y un poco después, $x + h$, es:

$$\frac{f(x + h) - f(x)}{h}$$

Es la de siempre, después menos antes entre lo que ha pasado. $f$ es una función cualquiera: puede ser la altura, o la fila de la yema.
'''), *turno('''
Escribe esa cuenta como una función de Python. Recibe **otra función** `f` (como en Py0.3, donde una función era un dato más), el punto `x` y el trocito `h`.

La prueba usa la función «elevar al cuadrado»: entre 3 y 5 va de 9 a 25, así que la pendiente es 16 / 2 = 8.
''', '''def cuadrado(x):
    return x ** 2

def pendiente(f, x, h):
    return ...

comprueba(pendiente(cuadrado, 3, 2), 8.0)
if pendiente(cuadrado, 3, 2) is not ...:
    print("La velocidad del cubo a los 0,2 segundos:")
    for h in [0.2, 0.1, 0.01, 0.001, 0.0001, 0.00001]:
        print(f"   con h = {h:<7} → {pendiente(altura, 0.2, h):.5f} m/s")''', [
    '''    return (f(x + h) - f(x)) / h'''],
    "Es la fórmula de arriba, tal cual. Paréntesis alrededor de toda la resta.",
    "Mira cómo se estabilizan las cifras: −2,45…, −2,009…, −1,9649…, −1,9605…, −1,96005… Se acercan a **−1,96**, tanto como quieras, sin pasar nunca por el cero entre cero.",
    titulo="Acercarse"), md(r'''
Los números se acercan a **−1,96**. A ese número al que se acercan, sin necesidad de llegar, los matemáticos lo llaman **límite**. Y el límite de la pendiente es la **derivada**:

> **La derivada de una función en un punto es el número al que se acerca su pendiente cuando los dos puntos se juntan.**

Eso es «ir a 1,96 metros por segundo en un instante». No es que en ese instante recorra nada. Es que, en cualquier trocito pequeño alrededor de ese instante, va prácticamente a eso; y cuanto más pequeño el trocito, más exacto.

¿Y qué dice el simulador?
'''), code('''mil = tabla_de_caida(1.0, 1)
print("qvel a los 0,2 segundos:", con_coma(mil[100, 2], 3))'''), md(r'''
Lo mismo, con 2 milésimas de diferencia. **`qvel` es la derivada de `qpos`.** Esas dos cajas de MuJoCo no son dos datos sueltos: una es el ritmo al que cambia la otra.

> **Para recordar:** la derivada es la rapidez con la que algo cambia, medida en un instante. En una gráfica, es la inclinación de la curva en ese punto.

**Buen sitio para parar.** Lo que viene es calcularla sin ordenador.
'''), md(r'''
## 6. Derivar a mano, con un dibujo

### 6.1. Un cuadrado que crece

Un cuadrado de lado $x$ tiene un área de $x^2$. Le alargamos el lado un poquito, $h$. ¿Cuánta área gana?

```text
         x            h
   ┌─────────────┬───┐
   │             │   │
   │             │ B │        A  era el cuadrado de antes:  x · x
 x │      A      │   │        B  una tira de lado:          x · h
   │             │   │        C  una tira de abajo:         x · h
   │             │   │        D  la esquinita:              h · h
   ├─────────────┼───┤
 h │      C      │ D │
   └─────────────┴───┘
```

Ha ganado B, C y D, es decir, **dos tiras y una esquinita**:

$$(x + h)^2 = x^2 + 2xh + h^2$$

Ahora se calcula la pendiente: lo que ha ganado, entre $h$.

$$\frac{2xh + h^2}{h} = 2x + h$$

Y se junta: si $h$ se hace pequeñísimo, queda **$2x$**. Esta vez no hay cero entre cero, porque al dividir ha desaparecido el problema.

$$\text{la derivada de } x^2 \text{ es } 2x$$

El dibujo dice por qué: las tiras adelgazan, pero la esquinita adelgaza **por los dos lados**, y enseguida no pinta nada. Lo que manda son las dos tiras, de longitud $x$ cada una.

Compruébalo con los números de tu ejercicio: la pendiente entre 3 y 5 daba 8. Aquí, $2 \cdot 3 + 2 = 8$. Y la derivada en 3 es $2 \cdot 3 = 6$.
'''), code('''for h in [2, 1, 0.1, 0.001]:
    print(f"h = {h:<6} → {((3 + h) ** 2 - 3 ** 2) / h:.3f}")'''), md(r'''
### 6.2. Las cuatro reglas que necesitas

| Función | Derivada | Por qué |
|---|---|---|
| Un número fijo: $7$ | $0$ | Nunca cambia |
| Una recta: $5x$ | $5$ | Su pendiente es siempre la misma |
| Un cuadrado: $x^2$ | $2x$ | Las dos tiras |
| Algo multiplicado: $3 \cdot x^2$ | $3 \cdot 2x$ | Si todo es el triple, también cambia el triple de deprisa |

Y si hay varias cosas sumadas, se deriva cada una y se suman. Por ejemplo, $x^2 + 5x + 7$ tiene de derivada $2x + 5 + 0$.

### 6.3. La velocidad del cubo, en una fórmula

La altura es $1 - 4{,}9 \cdot t^2$. Pieza a pieza:

- El $1$ no cambia: **0**. Por eso la velocidad no depende de la altura desde la que lo sueltes.
- $4{,}9 \cdot t^2$ da $4{,}9 \cdot 2t = 9{,}8 \cdot t$.

$$\text{velocidad} = -9{,}8 \cdot t$$

A los 0,2 segundos, $-9{,}8 \cdot 0{,}2 = -1{,}96$. **El mismo número**, sin acercarse a nada y sin ordenador. Y explica la gráfica de P1.1: la velocidad de una caída es una recta, porque $-9{,}8 \cdot t$ lo es.
'''), *turno('''
La altura de otro objeto es $3x^2 + 5x + 7$. Calcula a mano su derivada en $x = 2$, primero en papel. La celda la compara con la pendiente de dos puntos muy juntos.
''', '''def otra(x):
    return 3 * x ** 2 + 5 * x + 7

derivada = ...
comprueba(derivada, 17)
print("Con dos puntos muy juntos:", round((otra(2.00001) - otra(2)) / 0.00001, 3))''', [
    '''derivada = 3 * 2 * 2 + 5'''],
    "Pieza a pieza: la de $3x^2$ es $3 \\cdot 2x$; la de $5x$, 5; la del 7, 0. Después, cambia la $x$ por 2.",
    "$6x + 5$, con $x = 2$, son 17. Fíjate en que el 7 no pinta nada: subir una curva entera no cambia su inclinación.",
    titulo="Derivar a mano"), md(r'''
## 7. Cómo se escribe

La misma idea tiene varias escrituras, y las encontrarás todas:

| Se escribe | Se lee | Dónde se usa |
|---|---|---|
| $\dfrac{dz}{dt}$ | «de zeta, de te» | En física: cuánto cambia $z$ cuando cambia $t$. La $d$ viene de «diferencia» |
| $f'(x)$ | «efe prima de equis» | En matemáticas |
| $\dot{z}$ | «zeta punto» | En robótica: un punto encima significa «su derivada respecto al tiempo» |
| `qvel` | | En MuJoCo: la derivada de `qpos` |

⚠️ $\frac{dz}{dt}$ **no** es una fracción de letras que se puedan tachar. Es un símbolo entero, que recuerda de dónde viene: una diferencia pequeña de altura entre una diferencia pequeña de tiempo.

Y una derivada **no siempre es una velocidad**. En C0.5 calculaste cuántas filas se mueve la yema por cada grado de la orden. Con los puntos muy juntos, eso es $\frac{d\,\text{fila}}{d\,\text{orden}}$: la rapidez con que cambia lo que la mano **ve** respecto a lo que **ordena**. Ahí no hay ningún tiempo.
'''), md(r'''
## 8. Donde la derivada vale cero

Volvemos a la mano. Mandamos el índice a 60 grados y apuntamos, en cada paso, su ángulo y su velocidad:
'''), code('''tirada = tirar_del_dedo()
tiempos, angulos, velocidades = tirada[:, 0], tirada[:, 1], tirada[:, 2]

figura, (arriba, abajo) = plt.subplots(2, 1, figsize=(7, 6), sharex=True)
arriba.plot(tiempos, angulos, color=ROJO, linewidth=2)
arriba.axhline(60, color=GRIS, linestyle="--", linewidth=1)
arriba.set_ylabel("ángulo (grados)")
arriba.set_title("Dónde está el dedo")
abajo.plot(tiempos, velocidades, color=AZUL, linewidth=2)
abajo.axhline(0, color=GRIS, linewidth=1)
abajo.set_ylabel("grados por segundo")
abajo.set_xlabel("tiempo (segundos)")
abajo.set_title("Su derivada: a qué velocidad va")
plt.tight_layout()
plt.show()'''), md(r'''
La de abajo es la derivada de la de arriba. Léelas juntas:

- Mientras la de arriba **sube**, la de abajo está por **encima** de cero.
- Mientras la de arriba **baja**, la de abajo está por **debajo**.
- ¿Y en lo más alto del rebote, cuando el dedo deja de subir y todavía no baja?
'''), *turno('''
Busca en qué posición de la tabla está el ángulo **más alto**. La celda enseña qué velocidad llevaba el dedo un paso antes, en ese momento y un paso después.
''', '''pico = ...
if pico is not ...:
    print("Ángulo más alto:", con_coma(angulos[pico]), "grados, a los", con_coma(tiempos[pico], 3), "segundos")
    print("Velocidad alrededor:", velocidades[pico - 1:pico + 2].round())
    print("La más grande de toda la tirada:", velocidades.max().round())
comprueba(pico, angulos.tolist().index(max(angulos.tolist())))''', [
    '''pico = int(np.argmax(angulos))'''],
    "`np.argmin` daba la posición del más pequeño. El del más grande es `np.argmax`. Dentro de `int(...)`.",
    "Un paso antes subía, un paso después ya baja, y en medio ha tenido que pasar por **cero**. No cae justo en cero porque el simulador va a saltitos de 2 milésimas.",
    titulo="Lo más alto del rebote"), md(r'''
**En lo más alto, la derivada es cero.** Y en lo más bajo, también. Es fácil de creer: si todavía subiera, no sería lo más alto. Es el cubo lanzado hacia arriba de P1.1, que se para un instante antes de volver.

En una gráfica se ve así: donde la curva llega a una cima o a un valle, está **plana**.

```text
           derivada 0
              ___
            ╱     ╲                                  ╱
  sube:   ╱         ╲   baja:                      ╱
  > 0   ╱             ╲  < 0                     ╱
       ╱                ╲                      ╱
                          ╲ ______________ ___╱
                               derivada 0
```

**Por qué esto es media inteligencia artificial.** En C0.5 mediste cuánto se equivocaba una recta, y buscaste la mejor probando 2501. Imagina ahora la gráfica de ese error: un valle. Aprender es **llegar al fondo**. ¿Y cómo se sabe hacia dónde está el fondo, sin ver el valle entero? Con la derivada en el sitio donde estás:

- Si es positiva, la cuesta sube hacia la derecha: el fondo está a la **izquierda**.
- Si es negativa, está a la **derecha**.
- Si es cero, ya has llegado.

Ese es todo el truco del **descenso de gradiente**, el método con el que aprenden las redes neuronales. Lo programarás en el tema 3.3, y hoy tienes ya la pieza que hacía falta.
'''), md(r'''
## 9. Lo que ve la mano: los dos errores de la cámara

### 9.1. De dónde salen

En P1.1, la velocidad vista por la cámara fallaba con las fotos muy separadas y también con las fotos muy juntas. Ahora se puede explicar con cuentas.

**Separadas: el error de la curva.** El apartado 6 dice que la pendiente de un cuadrado es $2x + h$, y no $2x$. Esa $h$ que sobra es el error. Para el cubo vale $4{,}9 \cdot h$. Con fotos separadas 0,1 segundos, son 0,49 metros por segundo; en P1.1 salieron 0,47. **Crece al separar.**

**Juntas: el error del redondeo.** El ojo falla en una fila como mucho, unos 0,0037 metros. Al dividir, el error es $0{,}0037 / h$. **Crece al juntar.**

Uno sube y otro baja: por eso hay un punto intermedio que es el mejor.

### 9.2. Mirar a los dos lados

El primer error tiene arreglo, y es precioso. Hasta ahora comparamos «ahora» con «hace un rato». ¿Y si comparamos **un poco antes** con **un poco después**?

$$\frac{f(x + h) - f(x - h)}{2h}$$

Con el cuadrado: $(x+h)^2$ gana dos tiras y una esquinita; $(x-h)^2$ pierde dos tiras y **también gana la esquinita**, porque $(-h)^2 = h^2$. Al restar, las esquinitas se anulan:

$$\frac{(x^2 + 2xh + h^2) - (x^2 - 2xh + h^2)}{2h} = \frac{4xh}{2h} = 2x$$

**Exacto, sin que importe lo grande que sea $h$.**
'''), *turno('''
Escribe la pendiente a los dos lados. Debajo se prueba con la grabación de la cámara: la misma caída, las mismas fotos, dos maneras de calcular.
''', '''def pendiente_dos_lados(f, x, h):
    return ...

comprueba(pendiente_dos_lados(cuadrado, 3, 2), 6.0)
comprueba(pendiente_dos_lados(cuadrado, 3, 0.5), 6.0)
if pendiente_dos_lados(cuadrado, 3, 2) is not ...:
    abrir(primer_mundo)
    grabacion = fotografiar_caida(1.0)
    vistas = altura_de(grabacion[:, 1])
    reales = grabacion[:, 2]
    print("separación | mirando atrás | a los dos lados   (error medio, m/s)")
    for k in [1, 5, 10, 20, 50]:
        atras = (vistas[k:] - vistas[:-k]) / (k * 0.002) - reales[k:]
        ambos = (vistas[2 * k:] - vistas[:-2 * k]) / (2 * k * 0.002) - reales[k:-k]
        print(f"{k * 2:>7} ms | {con_coma(abs(atras).mean(), 2):>13} | {con_coma(abs(ambos).mean(), 2):>15}")''', [
    '''    return (f(x + h) - f(x - h)) / (2 * h)'''],
    "Entre los dos puntos hay $2h$, no $h$. Y ese $2h$ de abajo va entre paréntesis.",
    "La derivada de $x^2$ en 3 es 6, y sale exacta tanto con h = 2 como con h = 0,5. Con la cámara, a 100 milésimas, se pasa de fallar 0,47 a fallar 0,02: más de veinte veces menos.",
    titulo="A los dos lados"), md(r'''
¿Por qué no se usa siempre? Porque para saber la velocidad de **ahora** haría falta la foto de **dentro de un rato**, y esa foto todavía no existe.

- Para **estudiar** una grabación, como hará la mano con su diario en la etapa 2, se mira a los dos lados.
- Para **reaccionar**, solo se puede mirar atrás. El precio es ir siempre un poco tarde.

Todo robot que se mueve vive con ese retraso. La salida es **predecir**: usar lo que se sabe del mundo para calcular lo que la cámara aún no ha visto. Es el tema 1.2.

> **Para recordar:** mirar a los dos lados es mucho más exacto, pero solo sirve para el pasado.
'''), md(r'''
## 10. Errores típicos

| Error | Ejemplo mal hecho | Cómo es |
|---|---|---|
| Creer que derivada cero es «no hay función» | | Hay función, y en ese punto está plana |
| Confundir estar alto con ir deprisa | «Está a 1 metro, así que va rápido» | La posición y la velocidad son cosas distintas: arriba del todo, el cubo está quieto |
| Poner $h = 0$ | $0/0$ | $h$ se hace pequeño, nunca cero |
| Derivar $x^2$ y poner $x$ | | $2x$: son **dos** tiras |
| Olvidar que un número suelto da 0 | $x^2 + 7 \Rightarrow 2x + 7$ | $2x$. El 7 no cambia |
| Calcular con datos reales y una $h$ minúscula | La cámara a 2 milésimas | El redondeo se dispara. Con fórmulas, $h$ pequeña; con medidas, ni mucho ni poco |

## 11. Qué está simplificado

- **El 4,9** vale para la Tierra y sin aire. En la Luna sería 0,8. En un cubo real que cae solo un metro, el aire casi no se nota; en una pluma, muchísimo. MuJoCo no pone aire si no se le pide.
- **El suelo del simulador es un poco blando.** Al caer, el cubo se hunde en él un par de centímetros antes de rebotar. Hoy no importa, porque solo medimos la caída. Cuando la mano agarre cosas, sí habrá que cuidarlo.
- **No toda función tiene derivada en todas partes.** Cuando el cubo choca, su velocidad cambia de golpe: la gráfica hace esquina, y en una esquina no hay una sola inclinación.
- **Las reglas para derivar** son más. Las demás se enseñan cuando hagan falta: la del seno, en 1.4, y la de la cadena, en 3.4.
'''), md(r'''
## 12. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de P1.1. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `primer_mundo` y `altura_de(fila)` | El mundo que escribiste en P1.1, y la regla del ojo que aprendiste allí |
| `acercarse()` | Los cuatro dibujos del apartado 2, hechos con la fórmula de la caída |
| `tirar_del_dedo(orden, pasos)` | Vuelve al mundo de la mano, manda el índice a 60 y apunta tiempo, ángulo y velocidad en cada paso |

| En las celdas | Qué es |
|---|---|
| `-np.diff(tabla[:, 1])` | Lo que baja en cada tramo. El signo menos lo vuelve positivo |
| `{h:<7}` y `{…:.5f}` | Dentro de una f-string: ocupar 7 huecos, y escribir con 5 decimales |
| `velocidades[pico - 1:pico + 2]` | Tres números: el de antes del pico, el del pico y el de después |
| `vistas[2 * k:] - vistas[:-2 * k]` | Empareja cada foto con la de `2k` fotos antes. La del medio es «ahora» |
'''), md(r'''
## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Velocidad media | La de un tramo: cuánto avanza entre cuánto tarda |
| Límite | El número al que se acerca una cuenta, sin necesidad de llegar |
| Derivada | El límite de la pendiente: la rapidez con la que algo cambia en un punto |
| $h$ | El trocito, cada vez más pequeño, que separa los dos puntos |
| $\frac{dz}{dt}$, $f'(x)$, $\dot{z}$ | Tres maneras de escribir una derivada |
| Máximo y mínimo | Una cima y un valle. En los dos, la derivada es cero |
| Descenso de gradiente | Buscar el fondo de un valle siguiendo la derivada. Es el tema 3.3 |

**Has terminado el tema 1.1.** Sabes sacar la velocidad de unas posiciones. **En P1.2 harás el camino contrario**: de la velocidad a la posición. Con él escribirás tu propio simulador, sin MuJoCo, y la mano aprenderá a imaginar una caída antes de verla.
''')]
