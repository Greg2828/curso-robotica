"""El cuaderno C2.2: el control PD, la letra que falta y el temblor invisible. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
def con_un_empujon(cerrado):
    """El índice aguanta a 45 grados. A las 3 décimas alguien le da un toque. Devuelve el diario de ángulos.
    Con el lazo abierto, el motor hace siempre la misma fuerza; con el cerrado, usa el control PD."""
    ajustar_motores([3.0 if cerrado else 0.0] + [6.0] * 15, [0.09 if cerrado else 0.004] + [0.1] * 15)
    mujoco.mj_resetData(modelo, datos)
    datos.qpos[0] = np.radians(45)
    ordenar("indice", 46.0)
    mujoco.mj_forward(modelo, datos)
    aguanta = float(datos.qfrc_bias[0])
    angulos = []
    for n in range(600):
        toque = 0.06 if 150 <= n < 165 else 0
        datos.qfrc_applied[0] = toque + (0 if cerrado else aguanta)
        mujoco.mj_step(modelo, datos)
        angulos.append(angulo_real("indice"))
    datos.qfrc_applied[0] = 0
    return np.array(angulos)

def dedo_de_mentira(control, orden=0.0, segundos=1.5, pared=None, quitar=None):
    """Un dedo sencillo, para probar controles: una bisagra con el peso y la inercia del nudillo del índice.
    'pared' es un ángulo del que no puede pasar, hasta el segundo 'quitar'. Devuelve el tiempo, el ángulo y la fuerza."""
    inercia, peso, paso = 0.00064, 0.077, 0.0005
    angulo, velocidad, acumulado, diario = 0.0, 0.0, 0.0, []
    for n in range(round(segundos / paso)):
        error = np.radians(orden) - angulo
        acumulado = acumulado + error * paso                              # la integral de C1.2: suma de trocitos
        fuerza = control(error, velocidad, acumulado)
        velocidad = velocidad + (fuerza - peso * np.cos(angulo)) / inercia * paso
        angulo = angulo + velocidad * paso
        if pared is not None and n * paso < quitar and angulo > np.radians(pared):
            angulo, velocidad = np.radians(pared), 0.0
        diario.append([n * paso, np.degrees(angulo), fuerza])
    return np.array(diario)

def piezas_del_indice():
    """Con el dedo estirado: la masa de cada pieza y a qué distancia del nudillo tiene su centro."""
    mujoco.mj_resetData(modelo, datos)
    mujoco.mj_forward(modelo, datos)
    nudillo = datos.joint("if_mcp").xanchor
    return [(float(modelo.body_mass[i]), float(np.hypot(*(datos.xipos[i] - nudillo)[[0, 2]]))) for i in (2, 3, 4, 5)]

def inercias_de_verdad():
    """La inercia que nota cada motor con la mano estirada, según MuJoCo: la diagonal de su tabla de masas."""
    mujoco.mj_resetData(modelo, datos)
    mujoco.mj_forward(modelo, datos)
    tabla = np.zeros((16, 16))
    mujoco.mj_fullM(modelo, datos, tabla)
    return np.diag(tabla)

def temblor():
    """El índice, casi sin freno, va a 45 grados. Devuelve su ángulo en cada milésima, durante 7 décimas."""
    ajustar_motores(3, [0.004] + [0.1] * 15)
    ponerse([0] * 16)
    ordenar("indice", 45)
    angulos = []
    for _ in range(350):
        mujoco.mj_step(modelo, datos)
        angulos.append(angulo_real("indice"))
    return np.interp(np.arange(700), np.arange(350) * 2, angulos)

print("Taller listo.")
'''

C = [md(r'''
# C2.2 · Mirar lo que haces: el control PD y sus límites

**Etapa 2, se mueve y se ve. Cuaderno de ciencia.** Acompaña a P2.2, donde ajustaste los dieciséis motores.

## Qué vas a entender hoy

1. Qué es un **lazo cerrado**, la idea que separa a un robot de una caja de música.
2. La letra que falta en PD: la **I**. Quita el error del todo, y casi nunca se usa en una mano. Verás por qué.
3. La **inercia**: la «masa» de lo que gira. Con ella se calcula el freno sin probar.
4. Un temblor que la cámara **no puede ver**, por buena que sea.

Hay cuatro «✏ Tu turno». Calcula hora y media larga; el final del apartado 5 es buen sitio para parar.
'''), recuerda([
    ("¿Por qué un control PD no llega del todo a la orden si hay peso?", "Porque si no le faltara nada, su fuerza sería cero, y el peso lo bajaría."),
    ("¿Cuál es la fórmula del freno justo de un cubo con un muelle?", "$2\\sqrt{k \\cdot m}$: dos por la raíz de la rigidez por la masa."),
    ("¿Qué es una integral?", "Una suma de muchos trocitos. La posición es la integral de la velocidad."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + CORRECTOR + EXTRA, True), md('''
## 2. Verlo: con los ojos cerrados y con los ojos abiertos

El índice tiene que quedarse a 45 grados. Hay dos maneras:

- **Lazo abierto**: calculamos con mucho cuidado la fuerza exacta que aguanta su peso, y el motor hace siempre esa. No mira nada.
- **Lazo cerrado**: el control PD. Mira el ángulo en cada paso y decide la fuerza.

A las tres décimas de segundo, alguien le da un **toquecito**.
'''), code('''plt.figure(figsize=(8, 3.6))
for cerrado, nombre, color in [(False, "lazo abierto: fuerza fija", ROJO), (True, "lazo cerrado: control PD", VERDE)]:
    plt.plot(np.arange(600) * 0.002, con_un_empujon(cerrado), color=color, linewidth=2, label=nombre)
plt.axvspan(0.3, 0.33, color="#dfe3e6")
plt.text(0.29, 110, "toque", ha="right", color="#5f6b73")
plt.xlabel("tiempo (segundos)")
plt.ylabel("ángulo del índice (grados)")
plt.legend()
plt.show()'''), md('''
**Qué acabas de ver.** Hasta el toque, los dos son igual de buenos. Después, el primero **se va y no vuelve**: nadie le ha dicho que algo ha cambiado, y sigue haciendo su fuerza tan tranquilo. El segundo se aparta un poco, lo nota y regresa.

El primero es una caja de música: repite muy bien, y no se entera de nada. El segundo **corrige**. Y en el mundo real siempre hay toques: un peso distinto, un roce, un cable que tira.
'''), md('''
## 3. El lazo cerrado

```text
          orden                    fuerza                    ángulo
   ────────►( − )──► control ─────────────► dedo ───────────────┬──►
              ▲                                                 │
              └───────────────── sensor ◄───────────────────────┘
                         lo que ha pasado de verdad
```

Se llama **lazo** porque es un círculo: lo que el dedo hace vuelve al principio y cambia lo que hará después. A eso, en inglés, lo llaman *feedback*; en castellano, **realimentación**.

Tu cuerpo está lleno de lazos. Al coger un vaso, no calculas la fuerza: aprietas, notas si resbala y corriges. Y todo este curso es un lazo grande: **ordeno, miro qué pasa, corrijo**.
'''), md('''
## 4. La letra que falta: la I

### 4.1. Acordarse del error

El control PD se queda corto cuando hay peso. Pasan los segundos y sigue igual de corto, porque solo mira el error de **ahora**. No se acuerda de que lleva un buen rato sin llegar.

La solución es **ir sumando el error**, trocito a trocito, y empujar más cuanto mayor sea la suma. Es una **integral** (C1.2), y de ahí la **I** de *control PID*:

```text
fuerza =  P × error   −   D × velocidad   +   I × error acumulado
           ahora            hacia dónde         todo lo que
           me falta         voy                 llevo de retraso
```
'''), *turno('''
Escribe el control completo, con sus tres letras. Los números son: P = 3, D = 0.09, I = 15.

La celda lo prueba en un dedo sencillo, con el peso y la inercia del nudillo del índice, al que se le pide quedarse a 0 grados.
''', '''def pd(error, velocidad, acumulado):
    return 3 * error - 0.09 * velocidad

def pid(error, velocidad, acumulado):
    return ...

comprueba(limpio(pid(0.1, 1, 0.02)), 0.51)
if pid(0.1, 1, 0.02) is not ...:
    plt.figure(figsize=(8, 3.4))
    for nombre, control, color in [("PD", pd, AZUL), ("PID", pid, VERDE)]:
        diario = dedo_de_mentira(control)
        plt.plot(diario[:, 0], diario[:, 1], color=color, linewidth=2, label=nombre)
        print(f"{nombre:>3}: al cabo de segundo y medio se queda a {con_coma(abs(diario[-1, 1]), 2)} grados de la orden")
    plt.axhline(0, color=GRIS, linestyle="--")
    plt.xlabel("tiempo (segundos)")
    plt.ylabel("ángulo (grados)")
    plt.legend()
    plt.show()''', [
    '''    return 3 * error - 0.09 * velocidad + 15 * acumulado'''],
    "Es la línea del PD con un trozo más: `+ 15 * acumulado`.",
    "El PID va subiendo la fuerza poco a poco hasta que el error es cero. Entonces deja de acumular, y se queda con la suma justa para aguantar el peso. Sin que nadie le diga cuánto pesa.",
    titulo="El control PID"), md('''
### 4.2. ⚠️ Por qué casi no se usa en una mano

Si es mejor, ¿por qué los motores de la mano son PD? Mira qué pasa cuando el dedo **toca algo**. Le pedimos ir a 45 grados, y a 30 hay un vaso. Un segundo después, alguien retira el vaso.
'''), code('''if pid(0.1, 1, 0.02) is not ...:
    figura, (izquierda, derecha) = plt.subplots(1, 2, figsize=(11, 3.4))
    for nombre, control, color in [("PD", pd, AZUL), ("PID", pid, VERDE)]:
        diario = dedo_de_mentira(control, orden=45, segundos=1.8, pared=30, quitar=1.0)
        izquierda.plot(diario[:, 0], diario[:, 1], color=color, linewidth=2, label=nombre)
        derecha.plot(diario[:, 0], diario[:, 2], color=color, linewidth=2, label=nombre)
        apretando = diario[(diario[:, 0] > 0.3) & (diario[:, 0] < 1), 2]
        print(f"{nombre:>3}: aprieta el vaso con {con_coma(apretando[0], 2)} N·m al principio y con {con_coma(apretando[-1], 2)} al final. Al quitarlo, llega a {con_coma(diario[:, 1].max())} grados")
    izquierda.set_ylabel("ángulo (grados)")
    derecha.set_ylabel("fuerza de giro (N·m)")
    derecha.set_ylim(-1, 6)
    for cuadro in (izquierda, derecha):
        cuadro.axvline(1, color=GRIS, linestyle="--")
        cuadro.set_xlabel("tiempo (segundos)")
        cuadro.legend(loc="upper left")
    plt.show()
else:
    print("Primero, el ejercicio anterior")'''), md('''
El PD aprieta el vaso con una fuerza **fija**. El PID, como no llega, se impacienta: acumula y acumula, y **aprieta cada vez más**. Si es un huevo, lo rompe. Y al quitar el vaso, sale disparado con toda la rabia que traía acumulada.

Para un brazo que se mueve por el aire, la I es estupenda. Para una mano cuyo trabajo es **tocar cosas**, es peligrosa. El «defecto» del PD, quedarse corto y no insistir, es justo lo que la hace blanda y segura.

> **Para recordar:** P mira el presente; D, hacia dónde vas; I, todo lo que arrastras del pasado. Y para tocar, mejor no guardar rencor.

Hay una tercera vía, la que usan los brazos: **calcular el peso** y sumarlo directamente. Llega sin insistir. Pero hay que saber cuánto pesa todo, y por eso espera al tema 8.4.
'''), md(r'''
## 5. La inercia: la masa de lo que gira

### 5.1. No es solo cuánto pesa, sino dónde

La fórmula del freno justo pedía la masa. En un dedo que gira, ¿qué se pone? Coge un martillo por el mango y muévelo. Ahora cógelo por la cabeza: pesa lo mismo y se mueve mucho mejor. Cuenta **lo lejos** que esté la masa del eje, y cuenta al cuadrado:

$$\text{inercia} = \text{suma de} \;\; \text{masa} \cdot \text{distancia}^2$$

¿Por qué al cuadrado? Una vez, porque lo que está el doble de lejos tiene que correr el doble para dar el mismo giro. Y otra, porque empujarlo desde el eje cuesta el doble, como una puerta empujada junto a los goznes.
'''), *turno('''
`piezas` es una lista de parejas: la masa de cada pieza del índice, en kilos, y la distancia de su centro al nudillo, en metros. Suma, para todas, masa por distancia al cuadrado. Es un bucle en una línea dentro de `sum(...)`.
''', '''def inercia(piezas):
    return ...

comprueba(limpio(inercia([(2, 3), (1, 1)])), 19.0)
if inercia([(2, 3), (1, 1)]) is not ...:
    for masa, distancia in piezas_del_indice():
        print(f"una pieza de {con_coma(masa * 1000, 0):>2} gramos a {con_coma(distancia * 100)} cm: aporta {con_coma(masa * distancia ** 2 * 1e6, 0):>3} millonésimas")
    print("En total,", con_coma(inercia(piezas_del_indice()) * 1e6, 0), "millonésimas. MuJoCo dice", con_coma(inercias_de_verdad()[0] * 1e6, 0))''', [
    '''    return sum(masa * distancia ** 2 for masa, distancia in piezas)'''],
    "`sum(masa * distancia ** 2 for masa, distancia in piezas)`.",
    "Mira la última pieza: es la más ligera, y es de las que más aportan, porque está lejos. Por eso las manos de robot llevan los motores pesados cerca de la palma, o incluso en el antebrazo, como tú los músculos. La diferencia con MuJoCo viene de que las piezas no son puntos.",
    titulo="Sumar inercias"), md('''
### 5.2. El freno, sin probar

En P2.2 la mano buscó el freno de cada motor a base de pruebas. Con la inercia se puede **calcular**: es la fórmula de C1.5, con la inercia donde iba la masa.
'''), *turno('''
Escribe el freno justo de un motor: dos por la raíz de rigidez por inercia.

La celda calcula los dieciséis y prueba la mano entera con ellos, en cuatro posturas.
''', '''def freno_calculado(rigidez, inercia_del_motor):
    return ...

comprueba(limpio(freno_calculado(4, 0.0001)), 0.04)
if freno_calculado(4, 0.0001) is not ...:
    frenos = freno_calculado(3, inercias_de_verdad())
    print("Índice: ", dict(zip([n.split()[1] for n in NOMBRES[:4]], frenos[:4].round(3).tolist())))
    print("Pulgar: ", dict(zip([n.split()[1] for n in NOMBRES[12:]], frenos[12:].round(3).tolist())))
    ajustar_motores(3, frenos)
    rebotes, errores = examinar(posturas_al_azar(4, np.random.default_rng(3)))
    print("El peor rebote, con los frenos calculados y sin una sola prueba:", con_coma(rebotes.max()), "grados")''', [
    '''    return 2 * np.sqrt(rigidez * inercia_del_motor)'''],
    "`2 * np.sqrt(...)`, con el producto de los dos números dentro.",
    "Probando salía parecido. No es perfecto, porque la inercia que nota un motor cambia con la postura: con el dedo encogido, la masa está más cerca. Pero es un punto de partida magnífico, y sale gratis.",
    titulo="Calcular en vez de probar"), md('''
**Buen sitio para parar.**
'''), md('''
## 6. Por qué el freno va dentro del motor

Podrías pensar: si ya sé la fórmula, la calculo yo en cada paso y le mando la fuerza al motor. Lo probamos al preparar este cuaderno, y **la mano explotó**.

Es la explosión de C1.5: actuar demasiado tiempo sin volver a mirar. Con un freno, el paso no puede pasar de **2 × inercia / freno**. Para el nudillo, que tiene mucha inercia, son unas 4 milésimas, y los pasos de MuJoCo son de 2: vale. Pero la punta del dedo pesa 16 gramos, y a ella le corresponden **menos de 1**.

Por eso el control PD vive **dentro** del motor, con su propio procesador, dando vueltas miles de veces por segundo. Lo que viaja por el cable no es la fuerza: es la **orden**. Y así será en todo el curso:

| Quién | Cada cuánto | Qué manda |
|---|---|---|
| La mente (una red, desde la etapa 3) | 20 o 50 veces por segundo | 16 órdenes: dónde quiere cada motor |
| El control PD, en cada motor | Miles de veces por segundo | Fuerzas |
'''), md('''
## 7. Lo que ve la mano: un temblor invisible

### 7.1. Once fotos por segundo

El índice, casi sin freno, tiembla. Lo miramos con dos cámaras: una hace 11 fotos por segundo, y la otra, 60. Los puntos son lo que ve cada una; la línea gris, lo que pasa de verdad.
'''), code('''real = temblor()
figura, cuadros = plt.subplots(1, 2, figsize=(12, 3.5), sharey=True)
for cuadro, fotos_por_segundo in zip(cuadros, [11, 60]):
    cuando = np.arange(0, 700, 1000 / fotos_por_segundo).round().astype(int)
    cuadro.plot(real, color="#c5ccd1", linewidth=1.5)
    cuadro.plot(cuando, real[cuando], "o-", color=ROJO, linewidth=1.6)
    cuadro.set_title(f"{fotos_por_segundo} fotos por segundo")
    cuadro.set_xlabel("tiempo (milésimas)")
cuadros[0].set_ylabel("ángulo del índice (grados)")
plt.show()'''), md('''
La cámara de la izquierda ve un dedo que **llega despacio y con suavidad**. No está rota, y ninguna de sus fotos miente. Es que el dedo va y viene unas 11 veces por segundo, y ella dispara justo a ese ritmo: siempre lo pilla en el mismo punto del vaivén.

Lo has visto mil veces en el cine: las ruedas de un coche que parecen paradas, o que giran hacia atrás.

### 7.2. ¿Cuántas hacen falta?

Para darse cuenta de que algo va **y viene** hay que pillarlo al menos una vez a la ida y otra a la vuelta: **más de dos fotos por vaivén**. Es una regla famosa, la de Nyquist, y vale para cualquier sensor.
'''), *turno('''
`periodo` es lo que tarda en ir y volver, en segundos. ¿Cuántas fotos por segundo hacen falta, como mínimo, para enterarse?

La celda mide el periodo del temblor y prueba con el triple del mínimo, que es lo prudente.
''', '''def fotos_minimas(periodo):
    return ...

comprueba(limpio(fotos_minimas(0.1)), 20.0)
if fotos_minimas(0.1) is not ...:
    real = temblor()
    cruces = [n for n in range(1, 700) if (real[n - 1] - 44) * (real[n] - 44) < 0]
    periodo = (cruces[8] - cruces[0]) / 4 / 1000
    print("El dedo va y viene en", con_coma(periodo * 1000, 0), "milésimas")
    print("Hacen falta más de", con_coma(fotos_minimas(periodo), 0), "fotos por segundo. Para verlo bien, unas", con_coma(3 * fotos_minimas(periodo), 0))''', [
    '''    return 2 / periodo'''],
    "En un segundo caben `1 / periodo` vaivenes. Dos fotos por cada uno.",
    "Una cámara normal, a 30 por segundo, lo vería por los pelos. Una lenta juraría que la mano está perfecta. Cuando un sensor te diga que todo va bien, pregúntate si mira lo bastante deprisa.",
    titulo="La regla de las dos fotos"), md('''
> **Para recordar:** lo que se mueve más deprisa que la mitad de tus fotos, tu ojo no solo no lo ve: **ve otra cosa**.
'''), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Subir la P para quitar el error, y nada más | Tiembla | El freno sube con la raíz de la rigidez |
| Usar la I al tocar cosas | Aprieta cada vez más | PD, o limitar lo que se acumula |
| Poner la masa en vez de la inercia | El freno sale cientos de veces mayor | Masa × distancia al cuadrado |
| Fiarse de un sensor lento | El temblor no aparece | Más de dos medidas por vaivén |
| Creer que lazo cerrado es siempre mejor | Con retraso, se vuelve loco (C1.5) | Cerrado, y además **rápido** |

## 9. Qué está simplificado

- **El dedo de mentira** del apartado 4 es una sola bisagra. Los números, los del nudillo del índice estirado.
- **La inercia cambia** con la postura, y los motores se notan unos a otros. MuJoCo guarda todo eso en una tabla de 16 × 16, la *matriz de masas*. Aquí solo hemos usado su diagonal.
- **El PID real** lleva casi siempre un tope a lo acumulado, para que no salga disparado. Se llama *anti-windup*.
- **La regla de las dos fotos** es para vaivenes limpios. Con ruido hacen falta bastantes más.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P2.2. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `con_un_empujon(cerrado)` | Con el lazo abierto, quita la rigidez del nudillo y aplica una fuerza fija, la justa para sostenerlo a 45 grados |
| `dedo_de_mentira(control, ...)` | Tu simulador de siempre, con pasos de media milésima, y una pared que se puede quitar |
| `piezas_del_indice()` | `modelo.body_mass` y la distancia de `datos.xipos`, el centro de cada pieza, al nudillo |
| `inercias_de_verdad()` | `mj_fullM` escribe la matriz de masas; `np.diag` coge su diagonal |
| `temblor()` | El ángulo cada 2 milésimas, y `np.interp` rellena las de en medio |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Lazo abierto | Hacer algo sin mirar el resultado |
| Lazo cerrado, realimentación | Usar lo que ha pasado para decidir lo siguiente |
| Control PID | P: el error de ahora. I: el acumulado. D: la velocidad |
| Inercia | Lo que se resiste algo a girar: masa × distancia², sumando todo |
| Frecuencia | Cuántas veces por segundo ocurre algo. Se mide en hercios (Hz) |
| Regla de Nyquist | Hacen falta más de dos medidas por vaivén |

**Has terminado el tema 2.2.** Tu mano se mueve como la de un anuncio. Demasiado bien, en realidad: sus motores tienen fuerza infinita y sensores perfectos. **Sigue en P2.3**, donde se los cambiamos por unos de verdad.
''')]
