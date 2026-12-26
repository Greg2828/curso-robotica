"""El cuaderno C3.4: la regla de la cadena, y por qué hace falta el codo. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import CIERRE, HECHO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- M. Lo que usa este cuaderno ---
montar_ojo()

def codo(z):
    return np.maximum(z, 0)

def entrenar_red(x, y, neuronas, semilla, pasos=2500, paso=0.05):
    """La red de P3.4, con todo junto. Devuelve los mandos y cuánto dice cada neurona en cada ejemplo."""
    azar = np.random.default_rng(semilla)
    w, b, v, c = azar.normal(0, 1.5, neuronas), azar.normal(0, 1, neuronas), azar.normal(0, 0.5, neuronas), 0.0
    media, desv = y.mean(), y.std()
    zx, zy = (x - x.mean()) / x.std(), (y - media) / desv
    for _ in range(pasos):
        z = zx[:, None] * w + b
        fallo = 2 * ((codo(z) * v).sum(axis=1) + c - zy)[:, None]
        culpa = fallo * v * (z > 0)
        cv, cc, cw, cb = (fallo * codo(z)).mean(axis=0), fallo.mean(), (culpa * zx[:, None]).mean(axis=0), culpa.mean(axis=0)
        v, c, w, b = v - paso * cv, c - paso * cc, w - paso * cw, b - paso * cb
    dicen = codo(zx[:, None] * w + b)
    error = error_tipico((dicen * v).sum(axis=1) + c, zy) * desv
    return (w, b, v, c), dicen, error

def papel_doblado(cuadro, neuronas, semilla, titulo):
    """Lo que dibuja una red con dos entradas: un papel con dobleces. Cada neurona pone uno."""
    azar = np.random.default_rng(semilla)
    x, y = np.meshgrid(np.linspace(-2, 2, 160), np.linspace(-2, 2, 160))
    altura = np.zeros_like(x)
    for _ in range(neuronas):
        angulo, sitio, cuanto = azar.uniform(0, 2 * np.pi), azar.uniform(-1.2, 1.2), azar.choice([-1, 1]) * azar.uniform(0.5, 1)
        z = np.cos(angulo) * x + np.sin(angulo) * y - sitio
        altura += cuanto * codo(z)
        cuadro.contour(x, y, z, levels=[0], colors="white", linewidths=1.2)
    cuadro.contourf(x, y, altura, levels=24, cmap="Blues_r")
    cuadro.set_title(titulo, fontsize=10.5)
    cuadro.set_xticks([])
    cuadro.set_yticks([])

print("Taller listo.")
'''

C = [md(r'''
# C3.4 · Engranajes de culpa

**Etapa 3, se reconoce. Cuaderno de ciencia.** Acompaña a P3.4.

## Qué vas a entender hoy

En P3.4 repartiste la culpa con tres multiplicaciones y funcionó. Hoy verás **por qué son multiplicaciones**, y qué tiene que ver una red con la caja de cambios de un coche.

1. Por qué, **sin el codo**, una red de cien capas no es más que una recta.
2. La **regla de la cadena**, con engranajes.
3. Una red entera resuelta **a mano**, con números pequeños, hacia delante y hacia atrás.
4. Cuántos codos hacen falta para dibujar **cualquier** curva.
5. Por qué algunas neuronas se mueren.

Hay cinco «✏ Tu turno». Calcula hora y tres cuartos; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("¿Qué es una neurona artificial?", "Multiplicar por un peso, sumar un sesgo y doblar: si sale negativo, un cero."),
    ("¿Por qué una neurona callada no tiene culpa?", "Porque no dijo nada. Aunque la muevas una pizca, sigue callada."),
    ("¿Qué hacía una reductora con la velocidad y la fuerza de un motor, en C2.3?", "Dividía la velocidad y multiplicaba la fuerza, etapa a etapa."),
]), md('''
## 1. Preparar el taller

El de siempre.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + CIERRE + CORRECTOR + EXTRA, True), md(r'''
## 2. Sin codo no hay red

Imagina que alguien se olvida de los codos. Cada neurona sería una recta, y la salida, otra recta de esas rectas. Pongamos dos seguidas:

$$\text{primera: } h = 2x + 1 \qquad \text{segunda: } y = 3h - 4$$

¿Qué hace todo junto? Pon la primera dentro de la segunda: $y = 3(2x + 1) - 4 = 6x - 1$. **Una recta.** Da igual que pongas dos o doscientas.
'''), *turno('''
Dos rectas seguidas: primero `a1·x + b1`, y al resultado, `a2·( ) + b2`. Devuelve la inclinación y la altura de la recta que sale. Hazlo con lápiz antes de escribir.
''', '''def dos_seguidas(a1, b1, a2, b2):
    return ..., ...

comprueba(numeros(dos_seguidas(2, 1, 3, -4)), [6.0, -1.0])
if hecho(dos_seguidas, 2, 1, 3, -4):
    a, b = 1.0, 0.0
    azar = np.random.default_rng(1)
    for _ in range(100):
        a, b = dos_seguidas(a, b, azar.normal(0, 1.3), azar.normal(0, 1))
    x = np.linspace(-1, 1, 100)
    print("Cien capas sin codo: sigue siendo una recta, con inclinación", f"{a:.2g}")
    figura, cuadros = plt.subplots(1, 2, figsize=(10, 2.8))
    capa = lambda x, con_codo: sum((codo(p * x + s) if con_codo else p * x + s) * v for p, s, v in [(2, 0.8, 1), (-3, 0.5, 0.7), (4, -1.6, -1.2), (-2, -0.9, 1.5)])
    for cuadro, con_codo, titulo in [(cuadros[0], False, "cuatro neuronas sin codo"), (cuadros[1], True, "las mismas cuatro, con codo")]:
        cuadro.plot(x, capa(x, con_codo), color=ROJO, linewidth=2.5)
        cuadro.set_title(titulo, fontsize=10.5)
    plt.show()''', [
    '''    return a2 * a1, a2 * b1 + b2'''],
    "Desarrolla: `a2 · (a1·x + b1) + b2` = `a2·a1·x + a2·b1 + b2`.",
    "El codo parece un detalle tonto, y es **lo único** que separa una red de una regla de tres. Toda la gracia está en doblar.",
    titulo="Recta de recta"), md('''
> **Para recordar:** apilar rectas da una recta. Los codos son lo que da forma.
'''), md(r'''
## 3. La regla de la cadena

### 3.1. Engranajes

Tres ruedas dentadas seguidas. Si giras la primera una vuelta, la segunda gira 3. Por cada vuelta de la segunda, la tercera gira 2. Si giras la primera **una pizca**, ¿cuánto gira la última? $3 \times 2 = 6$ pizcas.

Eso es la regla de la cadena:

> Si una cosa mueve a otra, y esa a otra, lo que cambia la última es el **producto** de lo que cambia cada eslabón.

Una derivada es justo eso: por cuánto se multiplica una pizca. En la reductora de C2.3, las etapas se multiplicaban igual.

### 3.2. Con funciones

Tomemos una cadena de tres: $\quad x \to u = 3x + 1 \to s = \text{codo}(u) \to C = (s - 10)^2$

| Eslabón | Derivada |
|---|---|
| $u = 3x + 1$ | 3 |
| $s = \text{codo}(u)$ | 1 si $u$ es positivo; 0 si es negativo |
| $C = (s-10)^2$ | $2(s - 10)$ |

La cuesta de $C$ respecto a $x$ es el producto de las tres.
'''), *turno('''
Escribe el producto de los tres eslabones para un `x` cualquiera. El del codo es `(u > 0)`, que al multiplicar vale 1 o 0.
''', '''def cuesta_de_la_cadena(x):
    u = 3 * x + 1
    s = codo(u)
    return ...

comprueba([c if c is ... else float(c) + 0.0 for c in [cuesta_de_la_cadena(2.0), cuesta_de_la_cadena(-1.0)]], [-18.0, 0.0])
if hecho(cuesta_de_la_cadena, 2.0):
    castigo = lambda x: (codo(3 * x + 1) - 10) ** 2
    for x in [2.0, 5.0, -1.0]:
        print(f"x = {con_coma(x)}: con la cadena {con_coma(cuesta_de_la_cadena(x))} | a tientas {con_coma((castigo(x + 0.0001) - castigo(x - 0.0001)) / 0.0002)}")''', [
    '''    return 2 * (s - 10) * (u > 0) * 3'''],
    "`2 * (s - 10) * (u > 0) * 3`: del final al principio.",
    "En `x = −1` la cuesta es **cero**: la neurona está callada y, por mucho que la muevas una pizca, sigue callada. El engranaje del medio está roto, y por ahí no pasa ninguna culpa. Guarda esto para el apartado 6.",
    titulo="Tres eslabones"), md(r'''
### 3.3. ¿Por qué hacia atrás?

Podrías calcularlo de delante hacia atrás o al revés: el producto es el mismo. Pero en una red hay **miles** de mandos al principio y **un solo** número al final, el castigo.

- Hacia **delante** habría que hacer el recorrido entero una vez por cada mando.
- Hacia **atrás**, la culpa de la salida se calcula **una vez**, y sirve para todos los de la capa anterior. Y así capa a capa. Cuesta más o menos lo mismo que **dos** recorridos, tenga mil mandos o mil millones.

Esa cuenta es la que hizo posibles las redes grandes. Las matemáticas tienen tres siglos; el truco es el **orden**.
'''), md('''
## 4. Una red entera, a mano

La red más pequeña que puede haber: una entrada, una neurona, una salida. Con números enteros, para hacerla **con lápiz**:

```
   x = 2 ──(w = 3, b = −4)──► z ──codo──► s ──(v = 5, c = 1)──► salida        verdad = 9
```
'''), *turno('''
Coge papel. Primero hacia delante: `z = w·x + b`, `s = codo(z)`, `salida = v·s + c`. Luego hacia atrás, con las cuatro frases de P3.4. Escribe los siete números.
''', '''# hacia delante
z = ...
s = ...
salida = ...
# hacia atrás
culpa_salida = ...         # 2 por (salida - verdad)
culpa_de_v = ...           # culpa de la salida, por lo que dijo la neurona
culpa_neurona = ...        # culpa de la salida, por v (y por 1, porque la neurona habló)
culpa_de_w = ...           # culpa de la neurona, por x

comprueba([z, s, salida], [2, 2, 11])
comprueba([culpa_salida, culpa_de_v, culpa_neurona, culpa_de_w], [4, 8, 20, 40])
if ... not in [z, s, salida, culpa_salida, culpa_de_v, culpa_neurona, culpa_de_w]: print("Un paso de 0,001 en contra: w pasa de 3 a", con_coma(3 - 0.001 * culpa_de_w, 2), "y v, de 5 a", con_coma(5 - 0.001 * culpa_de_v, 3)) if type(z) != type(...) else None''', {
    "z = ...": "z = 2",
    "s = ...": "s = 2",
    "salida = ...": "salida = 11",
    "culpa_salida = ...         # 2 por (salida - verdad)": "culpa_salida = 4           # 2 por (salida - verdad)",
    "culpa_de_v = ...           # culpa de la salida, por lo que dijo la neurona": "culpa_de_v = 8             # culpa de la salida, por lo que dijo la neurona",
    "culpa_neurona = ...        # culpa de la salida, por v (y por 1, porque la neurona habló)": "culpa_neurona = 20         # culpa de la salida, por v (y por 1, porque la neurona habló)",
    "culpa_de_w = ...           # culpa de la neurona, por x": "culpa_de_w = 40            # culpa de la neurona, por x"},
    "z = 3·2 − 4 = 2. Como es positivo, s = 2. Salida = 5·2 + 1 = 11. Sobran 2, así que la culpa de la salida es 4.",
    "La red se ha pasado por 2, todas las culpas salen positivas, y al restar bajan todos los mandos. Quien puede hacer esto con lápiz entiende las redes. Lo demás es tener más números.",
    titulo="Con lápiz y papel"), md('''
**Buen sitio para parar.**
'''), md('''
## 5. Con codos se dibuja cualquier cosa

En P3.4, doce neuronas dibujaron la curva del dedo. ¿Es que esa curva era fácil? No: con **suficientes** codos se puede imitar cualquier curva que no dé saltos, tanto como quieras. Está demostrado, y se llama *teorema de aproximación universal*.

La idea es la regla de carpintero: pones las articulaciones **sobre la curva** y dejas trozos rectos entre ellas.
'''), *turno('''
`np.interp(x, sitios, alturas)` hace justo eso: une con rectas los puntos (`sitios`, `alturas`). Coloca `cuantos` puntos repartidos entre 0 y 1 con `np.linspace(0, 1, cuantos)`, y sus alturas serán `curva(sitios)`.
''', '''def regla_plegable(x, curva, cuantos):
    sitios = ...
    if sitios is ...: return ...
    return np.interp(x, sitios, curva(sitios))

comprueba(numeros(regla_plegable(np.array([0.25, 0.5]), lambda x: x ** 2, 3)), [0.125, 0.25])
if hecho(regla_plegable, np.array([0.25, 0.5]), lambda x: x ** 2, 3):
    rara = lambda x: np.sin(9 * x) * (1 - x) + 0.5 * x ** 3
    x = np.linspace(0, 1, 500)
    figura, cuadros = plt.subplots(1, 4, figsize=(14, 2.8), sharey=True)
    for cuadro, cuantos in zip(cuadros, [4, 8, 16, 32]):
        cuadro.plot(x, rara(x), color=GRIS, linewidth=4, alpha=0.5)
        cuadro.plot(x, regla_plegable(x, rara, cuantos), color=ROJO, linewidth=1.8)
        error = error_tipico(regla_plegable(x, rara, cuantos), rara(x))
        cuadro.set_title(f"{cuantos} puntos: error {con_coma(error, 4)}", fontsize=10.5)
    plt.show()''', [
    '''    sitios = np.linspace(0, 1, cuantos)'''],
    "`np.linspace(0, 1, cuantos)`.",
    "Cada vez que **doblas** los codos, el error se divide aproximadamente entre **cuatro**. Con 32 ya no se distinguen a simple vista.",
    titulo="La regla de carpintero"), md('''
⚠️ **Lo que el teorema no dice.** Dice que **existe** una red que lo hace. No dice que el entrenamiento la vaya a encontrar, ni que acierte donde no hay datos. Mucha gente se queda con la primera parte.

### Y con más de una entrada

Con dos entradas, lo que se dobla ya no es una línea, sino **un papel**. Cada neurona pone un **doblez** recto, y la suma es un papel arrugado:
'''), code('''figura, cuadros = plt.subplots(1, 3, figsize=(12.5, 3.9))
papel_doblado(cuadros[0], 1, 4, "una neurona: un doblez")
papel_doblado(cuadros[1], 3, 4, "tres neuronas")
papel_doblado(cuadros[2], 12, 4, "doce neuronas")
plt.show()'''), md('''
(El color es la altura del papel; las rayas blancas, los dobleces.) Con cuatro entradas, como las de un dedo, no se puede dibujar, pero es lo mismo: un espacio lleno de dobleces planos.
'''), *turno('''
¿Cuántos mandos tiene una red? En la capa oculta, cada neurona tiene **un peso por entrada, más su sesgo**. A la salida, cada salida tiene **un peso por neurona, más su sesgo**.
''', '''def cuantos_mandos(entradas, neuronas, salidas):
    return ...

comprueba(cuantos_mandos(1, 12, 1), 37)
if hecho(cuantos_mandos, 1, 12, 1):
    print("la red de P3.4:                         ", cuantos_mandos(1, 12, 1))
    print("un dedo: 4 motores, 64 neuronas, x, y, z:", cuantos_mandos(4, 64, 3))
    print("una foto entera, 480 × 360 × 3, y 100 neuronas:", f"{cuantos_mandos(480 * 360 * 3, 100, 3):,}".replace(",", "."))''', [
    '''    return neuronas * (entradas + 1) + salidas * (neuronas + 1)'''],
    "`neuronas * (entradas + 1) + salidas * (neuronas + 1)`.",
    "Fíjate en la última. Conectar una foto a una red normal son **cincuenta millones** de mandos solo para empezar. Es un disparate, y en 3.8 verás la idea que lo evita.",
    titulo="Contar mandos"), md('''
## 6. Lo que ve la mano: neuronas que se mueren

En P3.4, algunas neuronas no servían para nada. Vamos a mirarlas. Entrenamos la red del **pulgar** con solo cuatro neuronas, y con seis semillas distintas:
'''), code('''azar = np.random.default_rng(0)
cierre = azar.random(60)
fila = probar_cierres("pulgar", cierre)
print("La mejor recta falla", con_coma(error_tipico(recta(cierre, *np.polyfit(cierre, fila, 1)), fila)), "píxeles")
for semilla in range(6):
    mandos, dicen, error = entrenar_red(cierre, fila, 4, semilla)
    hablan = (dicen > 0).mean(axis=0)
    texto = " ".join("muerta" if h == 0 else "siempre" if h == 1 else f"{round(100 * h):>3} % " for h in hablan)
    print(f"semilla {semilla}: falla {con_coma(error):>4} | cuánto habla cada neurona: {texto}")'''), md('''
Hay tres clases de neurona:

- **Las que hablan a veces**: tienen su codo en medio de los datos. Son las únicas que **doblan** algo.
- **Las que hablan siempre**: para esos datos son una recta normal.
- **Las muertas**: no hablan **nunca**. Su `z` es negativa en todos los ejemplos, el engranaje `(z > 0)` vale 0, y no les llega ninguna culpa. Como no les llega culpa, no se mueven. Como no se mueven, siguen muertas. **Para siempre.**

Cuando a una red no le queda ninguna de la primera clase, vuelve a ser una recta, por mucho que la entrenes. Se arregla de tres maneras: poniendo **más** neuronas de las necesarias, empezando con los codos **repartidos** entre los datos, o usando un codo que no sea del todo plano. En 3.11 lo provocarás a propósito.

> **Para recordar:** por una neurona callada no pasa la culpa. Si calla siempre, no aprende nunca.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Empezar con todos los mandos a cero | Todas las neuronas reciben la misma culpa y son siempre iguales | Al azar, y distintos |
| Olvidar el codo | La red no pasa de recta, por grande que sea | Un codo después de cada capa, menos en la salida |
| Poner un codo en la salida | Nunca podrá decir un número negativo | La última capa, sin codo |
| «Tiene más mandos, luego es mejor» | Se aprende los datos de memoria | En 3.5 |
| Buscar qué significa un peso suelto | No significa nada solo | Hazle pruebas a la red entera |

## 8. Qué está simplificado

- **El codo no es el único.** Durante décadas se usaron curvas suaves en forma de S. El codo se impuso hacia 2011 porque es más barato y porque deja pasar la culpa **entera**, sin encogerla.
- **La derivada del codo justo en el 0** no existe: hay una esquina. En la práctica da igual, y se pone un 0.
- **Una capa basta, en teoría.** En la práctica, varias capas pequeñas dibujan formas complicadas con muchos menos mandos: doblar un papel ya doblado hace varios dobleces de una vez.
- **La neurona biológica** no da un número: da chispazos, a su ritmo, y cambia con la química de alrededor.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.4. Lo nuevo está en M.

| Orden | Qué hace |
|---|---|
| `entrenar_red(...)` | La red de P3.4 en una sola función, y además devuelve lo que dice cada neurona |
| `papel_doblado(...)` | Suma varios dobleces al azar y pinta la altura del papel |
| `contour(..., levels=[0])` | Dibuja la línea donde algo vale cero: ahí está el doblez |

| En las celdas | Qué es |
|---|---|
| `lambda x: ...` | Una función de una línea |
| `(dicen > 0).mean(axis=0)` | De cada neurona, en qué parte de los ejemplos habla |
| `f"{a:.2g}"` | El número con dos cifras, aunque sea enorme o diminuto |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Regla de la cadena | Lo que cambia el final es el producto de lo que cambia cada eslabón |
| Función de activación | El codo, o cualquier otra manera de doblar |
| Aproximación universal | Con suficientes codos se imita cualquier curva sin saltos |
| Neurona muerta | La que calla con todos los datos, y por eso no aprende |

**Sigue en P3.5.** Ya sabes todo lo que hay dentro. Ahora te mereces una herramienta que haga las culpas por ti: **PyTorch**. Con ella, la mano aprenderá a saber dónde está su yema **en el espacio**, en milímetros.
''')]
