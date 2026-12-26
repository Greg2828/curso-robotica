"""El cuaderno P1.2: programar una caída, aprender la gravedad mirando e imaginar el futuro. Lo monta generar_cuadernos.py."""
from comun import CUBO, MUNDOS
from cuaderno import CORRECTOR, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar hoy ---
def viajar(semilla):
    """Abre el mundo del cubo en un planeta que nadie conoce: su gravedad sale al azar."""
    abrir(primer_mundo)
    modelo.opt.gravity[2] = -float(np.random.default_rng(semilla).uniform(3, 20))

def gravedad_secreta():
    return float(-modelo.opt.gravity[2])

def grabar(altura, velocidad=0, cada=10):
    """Suelta o lanza el cubo y lo graba hasta que toca el suelo. Devuelve las fotos y la fila donde se ve en cada una."""
    colocar(altura, velocidad)
    fotos, filas = [], []
    while datos.ncon == 0 and datos.time < 3:
        fotos.append(foto())
        filas.append(buscar_yema(fotos[-1], "indice")[1])
        mujoco.mj_step(modelo, datos, nstep=cada)
    return fotos, np.array(filas)

def imaginar(altura, velocidad, gravedad, pasos):
    """La caída calculada sin MuJoCo: una fila por paso, con el tiempo, la altura y la velocidad."""
    paginas = [[0.0, altura, velocidad]]
    for n in range(pasos):
        velocidad = velocidad - gravedad * 0.002
        altura = altura + velocidad * 0.002
        paginas.append([(n + 1) * 0.002, altura, velocidad])
    return np.array(paginas)

def cruz(imagen, fila, lado, color):
    f = round(float(fila))
    if 0 <= f < 360:
        imagen[max(f - 1, 0):f + 1, 239 - lado:240 + lado] = color
        imagen[max(f - lado, 0):f + lado, 238:241] = color

def poner_cruces(fotos, filas, desde):
    """El futuro imaginado, encima de las fotos: todas las cruces en gris y la de cada momento, más grande y azul."""
    pintadas = []
    for n in range(len(fotos)):
        imagen = fotos[n].copy()
        for fila in filas:
            cruz(imagen, fila, 4, [120, 130, 140])
        if n >= desde:
            cruz(imagen, filas[n - desde], 24, [20, 60, 220])
            cruz(imagen, filas[n - desde], 9, [255, 255, 255])
        pintadas.append(imagen)
    return pintadas

def demostracion():
    viajar(3)
    _, filas = grabar(1.0)
    vistas = altura_de(filas)
    candidatas = np.arange(0, 30, 0.1)
    fallos = [((imaginar(vistas[0], 0, g, (len(vistas) - 1) * 10)[::10, 1] - vistas) ** 2).mean() for g in candidatas]
    g = float(candidatas[int(np.argmin(fallos))])
    fotos, filas = grabar(0.55, min(1.6, float(np.sqrt(gravedad_secreta() * 0.8))))
    ahora = altura_de(filas[3])
    velocidad = (ahora - altura_de(filas[0])) / 0.06 - g * 0.03
    futuro = fila_de(imaginar(ahora, velocidad, g, (len(filas) - 4) * 10)[::10, 1])
    mediapy.show_images([fotos[0], fotos[3], poner_cruces(fotos, futuro, 99)[3]],
                        titles=["primera foto", "segunda foto", "lo que imagina"], width=300)
    mediapy.show_video(poner_cruces(fotos, futuro, 3), fps=6, width=480)

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

print("Taller listo. Hoy la mano aprende a imaginar.")
'''

P = [md('''
# P1.2 · Tu propio simulador, y una mano que imagina

**Etapa 1, un mundo con física. Cuaderno de práctica.** Va después de C1.1.

## Qué vas a hacer hoy

P1.1 acabó mal para la mano. Sabía dónde estaba el cubo y a qué velocidad iba, y aun así creía que tardaría en llegar casi el triple de lo que tardó. Le faltaba un dato: que la velocidad **también cambia**.

Hoy se lo das, y con él pasa algo grande:

- Escribirás **tu propio simulador**, sin MuJoCo. Son dos líneas dentro de un bucle, y dará exactamente los mismos números.
- La mano mirará caer un cubo en un planeta desconocido y **aprenderá sola** cuánto tira ese mundo.
- Con eso y **dos fotos**, dibujará dónde va a estar el cubo en cada instante, **antes** de que llegue.

Simular el mundo dentro de la cabeza, antes de moverse, es de lo más potente que sabe hacer un robot. Hoy lo construyes entero.

Hay seis «✏ Tu turno». Calcula unas dos horas y cuarto; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es la derivada, en una frase?", "La rapidez con la que algo cambia en un instante."),
    ("Escribe la regla con la que MuJoCo mueve las cosas en cada paso.", "Posición nueva = posición de antes + velocidad × tiempo del paso."),
    ("¿Por qué una sola foto no dice a qué velocidad va el cubo?", "Porque subiendo y bajando la foto es idéntica, píxel a píxel. Hacen falta dos."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + MUNDOS + CUBO + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado: dibujar el futuro

La mano está en un planeta que no conoce. Ha visto caer el cubo una vez. Ahora se lo lanzan hacia arriba, y solo le dejan ver **dos fotos**. Con ellas, dibuja con cruces por dónde va a pasar.

Primero, las dos fotos y lo que imagina. Debajo, lo que ocurre de verdad: la cruz grande azul marca dónde **dijo** la mano que estaría el cubo en ese momento. El vídeo va mucho más despacio que la realidad.
'''), code('demostracion()'), md('''
**Qué acabas de ver.** Las cruces estaban puestas **antes** de que el cubo se moviera, y el cubo las va pisando una a una: sube, se para y vuelve a caer, justo como la mano había dicho.

Nadie le ha dicho cuánto tira ese planeta. Lo aprendió viendo caer el cubo una sola vez.

Vamos a construirlo pieza a pieza.
'''), md('''
## 3. La velocidad también cambia

### 3.1. La aceleración

En P1.1, la gráfica de la velocidad era una recta: el cubo ganaba la misma velocidad cada décima de segundo. ¿Cuánta? Es la pregunta de siempre, «cómo de deprisa cambia esto», pero hecha **a la velocidad**.

A esa rapidez con la que cambia la velocidad se le llama **aceleración**. Y se calcula igual: lo que ha cambiado, entre el tiempo que ha pasado.
'''), *turno('''
La tabla es el diario de una caída: columna 0, el tiempo; columna 1, la altura; columna 2, la velocidad. Calcula de golpe la aceleración entre cada dos páginas. Es la línea de `velocidad` de P1.1, cambiando qué columna se mira.
''', '''abrir(primer_mundo)
tabla = tabla_de_caida(1.0, 20)

aceleraciones = ...
comprueba(limpio(aceleraciones, 2), [-9.81] * 11)''', [
    '''aceleraciones = np.diff(tabla[:, 2]) / np.diff(tabla[:, 0])'''],
    "Lo que cambia la **velocidad**, columna 2, entre lo que cambia el **tiempo**, columna 0.",
    "Sale siempre lo mismo: −9,81. La altura cambia de manera complicada y la velocidad también cambia, pero **la aceleración no**. Debajo de una caída hay un solo número.",
    titulo="La velocidad de la velocidad"), md('''
**−9,81, en todos los instantes.** Eso significa que en cada segundo que pasa, el cubo gana 9,81 metros por segundo hacia abajo. Se escribe 9,81 m/s², que se lee «metros por segundo **al cuadrado**»: son metros por segundo, **por cada segundo**.

Ese número es la **gravedad** de la Tierra, y se le llama $g$. Cada planeta tiene el suyo:

| Dónde | Gravedad (m/s²) |
|---|---|
| La Luna | 1,62 |
| Marte | 3,73 |
| La Tierra | 9,81 |
| Júpiter | 24,8 |

### 3.2. Tres pisos

```text
   ALTURA          dónde está
      ▲
      │  la va cambiando
   VELOCIDAD       cuánto cambia la altura cada segundo
      ▲
      │  la va cambiando
   ACELERACIÓN     cuánto cambia la velocidad cada segundo     ← en una caída, fija
```

En P1.1 **bajabas** por estos pisos: de la altura a la velocidad, restando. Hoy vas a **subir**: de la aceleración a la velocidad, y de la velocidad a la altura. Y subir es más útil, porque es lo que permite calcular **lo que todavía no ha pasado**.

> **Para recordar:** la velocidad es cuánto cambia la posición. La aceleración, cuánto cambia la velocidad.
'''), md('''
## 4. Tu simulador

### 4.1. La receta de un paso

Sabes dónde está el cubo, a qué velocidad va y cuánto tira el planeta. ¿Cómo estará un instante después? Dos cuentas, en este orden:

1. **velocidad nueva** = velocidad − gravedad × tiempo del paso
2. **altura nueva** = altura + velocidad **nueva** × tiempo del paso

El signo menos de la primera es porque la gravedad tira hacia abajo.
'''), *turno('''
Un paso, hecho por ti, con números fáciles. El cubo está a **1 metro**, baja a 2 metros por segundo (o sea, su velocidad es **−2**), la gravedad es **10** y el paso dura **0,1 segundos**. Escribe las dos cuentas usando las cajas que ya están.
''', '''altura, velocidad, gravedad, paso = 1, -2, 10, 0.1

velocidad_nueva = ...
altura_nueva = ...
comprueba(velocidad_nueva, -3.0)
comprueba(altura_nueva, 0.7)''', [
    '''velocidad_nueva = velocidad - gravedad * paso''', '''altura_nueva = altura + velocidad_nueva * paso'''],
    "En una décima, la gravedad le quita 10 × 0,1 = 1 metro por segundo. Y con la velocidad **nueva**, ¿cuánto baja en una décima?",
    "Pasa de −2 a −3 metros por segundo, y en una décima a esa velocidad baja 0,3 metros.",
    titulo="Un paso a mano"), md('''
### 4.2. Muchos pasos seguidos

Un simulador es eso, repetido. El final de un paso es el principio del siguiente, como en el folioscopio de C0.1.
'''), *turno('''
Escribe tu simulador. Faltan las dos líneas de dentro del bucle. Esta vez el resultado se guarda **en la misma caja**: `velocidad = velocidad …`, para que la vuelta siguiente parta de ahí. El paso dura 0,002 segundos.
''', '''def mi_caida(altura, velocidad, gravedad, pasos):
    paginas = [[0.0, altura, velocidad]]
    for n in range(pasos):
        velocidad = ...
        altura = ...
        paginas.append([(n + 1) * 0.002, altura, velocidad])
    return np.array(paginas)

comprueba(limpio(mi_caida(1, 0, 10, 2), 6), [[0.0, 1.0, 0.0], [0.002, 0.99996, -0.02], [0.004, 0.99988, -0.04]])''', [
    '''        velocidad = velocidad - gravedad * 0.002''', '''        altura = altura + velocidad * 0.002'''],
    "Son las dos cuentas del ejercicio anterior, con 0.002 en lugar de `paso`. Primero la velocidad y después la altura.",
    "El corrector prueba solo dos pasos, con gravedad 10, para que puedas repasarlos a mano: en cada uno, la velocidad baja 0,02. El taller guarda esta misma función con el nombre de `imaginar`, para que puedas seguir aunque se te resista.",
    titulo="El bucle"), md('''
### 4.3. Contra MuJoCo

MuJoCo lo han hecho profesionales durante años. Lo tuyo son dos líneas. Los ponemos a competir, desde la misma altura:
'''), code('''de_mujoco = tabla_de_caida(1.0, 1)
la_mia = imaginar(1.0, 0, 9.81, len(de_mujoco) - 1)

plt.figure(figsize=(6, 4))
plt.plot(de_mujoco[:, 0], de_mujoco[:, 1], color="#c3cad0", linewidth=8, label="MuJoCo")
plt.plot(la_mia[:, 0], la_mia[:, 1], color=ROJO, linewidth=2, label="el tuyo")
plt.xlabel("tiempo (segundos)")
plt.ylabel("altura (metros)")
plt.legend()
plt.show()
print("Mayor diferencia en toda la caída:", abs(de_mujoco[:, 1] - la_mia[:, 1]).max(), "metros")'''), md('''
**Cero.** (O un número con quince ceros delante, según el ordenador.) No es que se parezcan: **es la misma cuenta**. Para un cubo que cae, MuJoCo hace por dentro lo que has escrito tú.

Lo que MuJoCo añade es todo lo demás: choques, bisagras, motores, dedos que se empujan. Pero el corazón es este bucle. Has escrito el motor de un simulador.

### 4.4. ⚠️ El orden importa

¿Y si se cambia el orden de las dos líneas, primero la altura y después la velocidad? No da ningún error:
'''), code('''altura, velocidad = 1.0, 0
for n in range(len(de_mujoco) - 1):
    altura = altura + velocidad * 0.002             # ⚠️ usa la velocidad de antes
    velocidad = velocidad - 9.81 * 0.002
print("Con el orden cambiado, al final está a", con_coma(altura * 100), "cm; en MuJoCo, a", con_coma(de_mujoco[-1, 1] * 100), "cm")'''), md('''
Casi un centímetro de diferencia, en menos de medio segundo. Cada vuelta usa una velocidad un poquito vieja, y ese retraso se va **acumulando**. En una caída corta da igual. En una tarea de un minuto, no. C1.2 explica cuál de los dos se acerca más a la verdad, y por qué ninguno es perfecto.
'''), md('''
## 5. ¿Cuánto falta?

La pregunta que P1.1 contestó mal. Ahora no hace falta ninguna fórmula: **se deja caer el cubo en la imaginación** y se mira cuándo llega.
'''), *turno('''
Imagina 3 segundos de caída y averigua en qué momento deja de estar en el aire. `en_el_aire` ya es una máscara: dice sí o no para cada paso. Falta quedarse con el **último** tiempo que cumple la máscara. Redondea a 2 decimales.
''', '''def cuanto_falta(altura, velocidad, gravedad):
    futuro = imaginar(altura, velocidad, gravedad, 1500)
    en_el_aire = futuro[:, 1] > 0.05
    return ...

comprueba(cuanto_falta(1, 0, 9.81), 0.44)
if cuanto_falta(1, 0, 9.81) is not ...:
    final = de_mujoco[-1, 0]
    print("cuando está a | en P1.1 creía | ahora cree | falta de verdad")
    for paso in [50, 100, 150, 200]:
        tiempo, z, v = de_mujoco[paso]
        print(f"{con_coma(z * 100, 0):>10} cm | {con_coma((z - 0.05) / abs(v), 2):>11} s | {con_coma(cuanto_falta(z, v, 9.81), 2):>8} s | {con_coma(final - tiempo, 2):>13} s")''', [
    '''    return round(float(futuro[en_el_aire, 0].max()), 2)'''],
    "`futuro[en_el_aire, 0]` son los tiempos en los que sigue en el aire. De todos, el más grande, `.max()`. Y alrededor, `round(float(...), 2)`.",
    "De creer que faltaba casi un segundo a clavarlo con dos decimales. No ha mirado más: ha **pensado** mejor.",
    titulo="Adelantarse de verdad"), md('''
La mano ya puede adelantarse… si le dices cuánto vale la gravedad. Ese 9,81 se lo has dado tú. Ahora vamos a quitárselo.

> **Para recordar:** un simulador sirve para preguntar «¿qué pasaría si…?» sin que pase nada.

**Buen sitio para parar.**
'''), md('''
## 6. Lo que ve la mano: aprender cuánto tira un mundo

### 6.1. Un planeta desconocido

`viajar` abre el mundo del cubo en un planeta con una gravedad **al azar**. Ni tú ni la mano sabéis cuál. Lo único que se puede hacer es soltar el cubo y mirar. Se hace una foto cada 20 milésimas:
'''), code('''viajar(8)
fotos, filas = grabar(1.0)
vistas = altura_de(filas)
print("Fotos hechas:", len(fotos))
print("Filas donde se ve el cubo:", filas)
print("Alturas, según el ojo:    ", vistas.round(2))'''), md('''
Esa lista de alturas es **toda la experiencia** de la mano en este planeta. (`altura_de` es la regla que aprendió su ojo en P1.1.)

### 6.2. Probar mundos en la cabeza

¿Cómo se saca de ahí la gravedad? Con la idea de C0.5: **probar y quedarse con lo que menos se equivoca**. Solo que ahora, en lugar de rectas, se prueban **mundos enteros**:

```text
  «¿Y si aquí la gravedad fuera 5?»  → imagino una caída con 5  → ¿se parece a lo que vi?  → regular
  «¿Y si fuera 10?»                  → imagino una caída con 10 → ¿se parece?              → mucho mejor
  «¿Y si fuera 15?»                  → …
```
'''), *turno('''
Escribe cuánto se equivoca una gravedad. `imaginadas` son las alturas de la caída inventada, en los mismos instantes que las fotos. Devuelve el **error cuadrático medio** de C0.5: las diferencias con `vistas`, al cuadrado, y la media.
''', '''def desacuerdo(gravedad):
    pasos = (len(vistas) - 1) * 10
    imaginadas = imaginar(vistas[0], 0, gravedad, pasos)[::10, 1]
    return ...

comprueba(desacuerdo(0), float(((vistas[0] - vistas) ** 2).mean()))
if desacuerdo(0) is not ...:
    for prueba in [5, 10, 15]:
        print("Con gravedad", prueba, "se equivoca", con_coma(desacuerdo(prueba), 4))''', [
    '''    return float(((imaginadas - vistas) ** 2).mean())'''],
    "Resta, eleva al cuadrado, `.mean()`, y todo dentro de `float(...)`. Es la línea de `error_de` en C0.5.",
    "`[::10, 1]` coge una fila de cada diez, porque hay diez pasos entre foto y foto, y de ellas la columna de las alturas. El corrector prueba con gravedad 0: ahí el cubo imaginado no cae, y se queda en la primera altura.",
    titulo="¿Cuánto se equivoca este mundo?"), md('''
Y ahora, 300 mundos: de 0 a 30, de décima en décima. (Si el ejercicio anterior está sin hacer, la celda te avisa.)
'''), code('''candidatas = np.arange(0, 30, 0.1)
if desacuerdo(0) is ...:
    print("✏ Falta tu función desacuerdo, del ejercicio anterior")
else:
    errores = [desacuerdo(g) for g in candidatas]
    aprendida = float(candidatas[int(np.argmin(errores))])

    plt.figure(figsize=(6, 4))
    plt.plot(candidatas, errores, color=AZUL, linewidth=2)
    plt.plot(aprendida, min(errores), "o", color=ROJO, markersize=9)
    plt.xlabel("gravedad que prueba (m/s²)")
    plt.ylabel("cuánto se equivoca")
    plt.show()
    print("Gravedad que ha aprendido la mano:", con_coma(aprendida))
    print("Gravedad de verdad:               ", con_coma(gravedad_secreta(), 2))'''), md('''
**La mano ha descubierto cuánto tira un planeta mirando caer una cosa una sola vez.**

Mira la gráfica: es un **valle**, y el fondo es la respuesta. En C1.1 viste que en el fondo de un valle la derivada es cero. Aquí hemos encontrado el fondo a lo bruto, probando 300 puntos; en la etapa 3, la mano bajará por la cuesta.

Esto tiene nombre en ingeniería: **identificar** un modelo. Tienes la forma de la regla, «la velocidad cambia siempre igual», y te falta un número; lo sacas de lo que has visto. En el tema 3.9 la mano hará lo mismo con su propio cuerpo, cuando le cambien un dedo en secreto.
'''), md('''
## 7. Imaginar con dos fotos

### 7.1. La velocidad de ahora, no la de hace un rato

Para imaginar el futuro hacen falta tres cosas: dónde está, a qué velocidad va y cuánto tira el mundo. La primera la da la última foto. La tercera la acaba de aprender. Falta la **velocidad de ahora**.

En P1.1 viste el problema: dos fotos dan la velocidad **media** del tramo, no la del final. Y cuando la velocidad cambia siempre al mismo ritmo, la media es justo la que llevaba **a mitad de camino**. Desde entonces ha pasado medio tramo, y la gravedad ha seguido tirando:

```text
   foto 1 ─────────── mitad ─────────── foto 2 (ahora)
                        │                  │
                 velocidad media    la que buscamos: la media,
                                    menos lo que tira la gravedad en medio tramo
```

$$\\text{velocidad de ahora} = \\text{velocidad media} - g \\cdot \\frac{\\text{tiempo}}{2}$$
'''), *turno('''
Escríbelo. La prueba es la del cubo lanzado hacia arriba: si a los 2 segundos vuelve a estar a la misma altura, y la gravedad es 10, de media no se ha movido… pero está bajando a 10 metros por segundo.
''', '''def velocidad_ahora(altura_antes, altura_ahora, segundos, gravedad):
    media = (altura_ahora - altura_antes) / segundos
    return ...

comprueba(velocidad_ahora(3, 3, 2, 10), -10.0)
comprueba(velocidad_ahora(1, 0, 1, 0), -1.0)''', [
    '''    return media - gravedad * segundos / 2'''],
    "La media menos la gravedad por **medio** tramo de tiempo.",
    "Con gravedad 0, la segunda prueba, no hay nada que corregir: la velocidad de ahora es la media.",
    titulo="Poner la noticia al día"), md('''
### 7.2. El futuro, dibujado

Todo junto. Le lanzan el cubo hacia arriba. La mano mira la foto 0 y la foto 3, y con eso imagina todas las demás:
'''), code('''if desacuerdo(0) is ... or velocidad_ahora(1, 0, 1, 0) is ...:
    print("✏ Faltan ejercicios: desacuerdo, del apartado 6, o velocidad_ahora, del 7.1")
else:
    fotos, filas = grabar(0.6, 1.5)
    antes, ahora = altura_de(filas[0]), altura_de(filas[3])
    velocidad = velocidad_ahora(antes, ahora, 0.06, aprendida)
    futuro = imaginar(ahora, velocidad, aprendida, (len(filas) - 4) * 10)[::10]
    imaginadas = fila_de(futuro[:, 1])
    mediapy.show_video(poner_cruces(fotos, imaginadas, 3), fps=6, width=480)
    print("Filas imaginadas:", imaginadas[1:].round().astype(int))
    print("Filas vistas:    ", filas[4:])
    print("El peor fallo:", con_coma(abs(imaginadas - filas[3:]).max()), "filas. El cubo ocupa unas 27")'''), md('''
Las filas imaginadas salen de **dos fotos y un número aprendido**. Las vistas, de lo que pasó después.

⚠️ ¿Y si no se corrige la velocidad? Con la velocidad media tal cual, el error crece foto a foto:
'''), code('''if desacuerdo(0) is not ... and velocidad_ahora(1, 0, 1, 0) is not ...:
    sin_corregir = fila_de(imaginar(ahora, (ahora - antes) / 0.06, aprendida, (len(filas) - 4) * 10)[::10, 1])
    plt.figure(figsize=(6, 4))
    plt.plot(abs(sin_corregir - filas[3:]), color=GRIS, linewidth=2, label="con la velocidad media")
    plt.plot(abs(imaginadas - filas[3:]), color=ROJO, linewidth=2, label="con la de ahora")
    plt.axhline(13, color="#c3cad0", linestyle="--", linewidth=1)
    plt.text(0, 13.6, "medio cubo", color="#5f6b73", fontsize=9)
    plt.xlabel("fotos que se adelanta")
    plt.ylabel("filas de error")
    plt.legend()
    plt.show()'''), md('''
Un error pequeño en la velocidad se convierte en uno grande en la posición, porque **se suma en cada paso**. Cuanto más lejos se quiere imaginar, mejor hay que saber cómo están las cosas ahora.

> **Para recordar:** imaginar bien necesita dos cosas: una buena regla del mundo y un buen punto de partida.
'''), md('''
## 8. Dónde está el aprendizaje

Un simulador que se lleva dentro, para ensayar antes de actuar, se llama **modelo del mundo**. La mano ya tiene uno, diminuto. Conviene separar bien quién ha puesto qué:

| Lo que le hemos dado | Lo que ha aprendido ella |
|---|---|
| La forma de la regla: la gravedad es constante | Cuánto vale en este planeta |
| La manera de puntuar: el error cuadrático | Cuál de los 300 mundos se parece al que ve |
| El ojo que encuentra el rojo | La regla de filas a metros (P1.1) |

En el tema 5.11 se quitará la primera fila: la mano aprenderá **también la forma** de la regla, con una red, para cosas de las que nadie sabe la fórmula, como un cubo que ella misma empuja. Y ensayará sus movimientos ahí dentro antes de hacerlos.

**Dónde falla la comparación con un bebé.** Hay experimentos en los que bebés de pocos meses miran más rato una escena imposible, como un objeto que se queda flotando. Algo esperan, así que algo imaginan. Pero cómo lo hacen por dentro sigue en discusión, y desde luego no prueban 300 gravedades en fila.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| El bucle velocidad → posición | En 1.3, 1.4 y 1.5, con otras fuerzas. Y dentro de MuJoCo, siempre |
| Buscar el número que mejor explica lo visto | En 3.2 y 3.3 con rectas y redes; en 3.9, con el cuerpo de la mano |
| Corregir el retraso de una medida | En 4.2, al unir sensores ruidosos |
| Imaginar antes de actuar | En 5.11, y en 8.3 al planificar caminos sin chocar |
'''), md('''
## 9. Hito 1.2

**Tu simulador coincide con MuJoCo, y la mano aprende un mundo nuevo mirándolo.**

El hito visita **tres planetas** que no has visto, con lanzamientos al azar, y usa `mi_caida`, `desacuerdo` y `velocidad_ahora`. En cada uno pide:

1. Que **tu** simulador, sabiendo la gravedad, coincida con MuJoCo: menos de un 1 % de error respecto a lo que cae.
2. Que la mano **aprenda** la gravedad de ese planeta con una sola caída: menos de un 3 % de error.
3. Que, con dos fotos de otro lanzamiento, las cruces que imagina caigan **dentro del cubo** en 95 de cada 100 fotos.
'''), code('''fallos = 0
dentro, total = 0, 0
azar = np.random.default_rng(21)

for planeta in [101, 102, 103]:
    viajar(planeta)
    altura = float(azar.uniform(0.8, 1.0))

    de_mujoco = tabla_de_caida(altura, 1)
    mia = respuesta_de(mi_caida, altura, 0, gravedad_secreta(), len(de_mujoco) - 1)
    if type(mia) == np.ndarray and mia.dtype == float and mia.shape == de_mujoco.shape:
        error = abs(mia[:, 1] - de_mujoco[:, 1]).max() / (altura - 0.05) * 100
        print("Planeta", planeta, "| tu simulador falla un", con_coma(error, 2), "%", end=" | ")
        fallos = fallos + (error >= 1)
    else:
        print("Planeta", planeta, "| tu simulador no funciona:", mia if type(mia) == str else "tabla incompleta", end=" | ")
        fallos = fallos + 1

    vistas = altura_de(grabar(altura)[1])
    if type(respuesta_de(desacuerdo, 1)) != float or type(respuesta_de(velocidad_ahora, 1, 0, 1, 0)) != float:
        print("faltan desacuerdo o velocidad_ahora")
        fallos = fallos + 1
        continue
    aprendida = float(candidatas[int(np.argmin([desacuerdo(g) for g in candidatas]))])
    error = abs(aprendida / gravedad_secreta() - 1) * 100
    print("aprende", con_coma(aprendida), "y es", con_coma(gravedad_secreta(), 2), end=" | ")
    fallos = fallos + (error >= 3)

    fotos, filas = grabar(float(azar.uniform(0.5, 0.7)), float(azar.uniform(0, 1.2)))
    ahora = altura_de(filas[3])
    velocidad = velocidad_ahora(altura_de(filas[0]), ahora, 0.06, aprendida)
    imaginadas = fila_de(imaginar(ahora, velocidad, aprendida, (len(filas) - 4) * 10)[::10, 1])
    aciertos = int((abs(imaginadas - filas[3:])[1:] < 13).sum())
    print("cruces dentro del cubo:", aciertos, "de", len(filas) - 4)
    dentro, total = dentro + aciertos, total + len(filas) - 4

if total == 0 or dentro / total < 0.95:
    fallos = fallos + 1
if fallos == 0:
    mediapy.show_video(poner_cruces(fotos, imaginadas, 3), fps=6, width=480)
    print("HITO 1.2 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `fallos = fallos + (error >= 1)` | Una pregunta vale 1 si es verdad y 0 si no (Py0.2). Suma un fallo solo si el error es grande |
| `print(..., end=" \\| ")` | No salta de línea al terminar: lo siguiente se escribe a continuación |
| `continue` | Se salta el resto de esta vuelta y pasa al planeta siguiente |
| `(abs(...) < 13).sum()` | Cuenta en cuántas fotos la cruz cae a menos de 13 filas del centro, que es medio cubo |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de P1.1. Detrás van `primer_mundo`, `altura_de` y su contraria, `fila_de`, y lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `viajar(semilla)` | Abre el mundo del cubo y le pone una gravedad al azar entre 3 y 20. La misma semilla da siempre el mismo planeta |
| `grabar(altura, velocidad, cada)` | Suelta o lanza el cubo, hace una foto cada 10 pasos hasta que toca el suelo y apunta en qué fila lo ve |
| `imaginar(altura, velocidad, gravedad, pasos)` | Tu función `mi_caida`, ya resuelta |
| `cruz` y `poner_cruces` | Pintan sobre las fotos las filas imaginadas: son píxeles cambiados de color, como en Py0.5a |
| `demostracion()` | El apartado 2: todo el cuaderno, de una vez |
| `respuesta_de(funcion, ...)` | Llama a tu función y, si falla, devuelve el nombre del error |
'''), md('''
## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El cubo imaginado sube en lugar de caer | El signo: la gravedad **resta** velocidad |
| La diferencia con MuJoCo es de casi un centímetro | Las dos líneas del bucle están en el orden contrario |
| La tabla sale con todas las filas iguales | Has creado cajas nuevas (`velocidad_nueva`) dentro del bucle en lugar de guardar en las mismas |
| `NameError: name 'aprendida'` | Falta ejecutar el apartado 6 |
| La gravedad aprendida sale en un extremo, 0 o 29,9 | `desacuerdo` no eleva al cuadrado, o devuelve siempre lo mismo |
| Las cruces se van alejando del cubo | `velocidad_ahora` no corrige, o corrige con el signo contrario |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Aceleración | La rapidez con la que cambia la velocidad. Se mide en m/s² |
| Gravedad, $g$ | La aceleración de todo lo que cae. En la Tierra, 9,81 m/s² |
| Integrar | Subir de piso: de la aceleración a la velocidad, y de la velocidad a la posición |
| Identificar un modelo | Encontrar los números que hacen que una regla explique lo que se ha visto |
| Modelo del mundo | Un simulador que el robot lleva dentro para imaginar antes de actuar |

**Sigue en C1.2**, el cuaderno de ciencia: qué es una integral, de dónde salía aquel 4,9, y por qué un robot que solo se fía de su velocidad acaba perdido.
''')]
