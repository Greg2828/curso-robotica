"""El cuaderno C4.2: por qué funciona la media, juntar dos opiniones y el filtro de Kalman por dentro. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno ---
AZAR = np.random.default_rng(0)

def campana(cuadro, centro, duda, color, nombre):
    """Dibuja una opinión como una campana: alta y estrecha si está segura, baja y ancha si duda."""
    x = np.linspace(20, 100, 400)
    cuadro.plot(x, np.exp(-((x - centro) / duda) ** 2 / 2) / duda, color=color, linewidth=2, label=nombre)

print("Taller listo.")
'''

C = [md(r'''
# C4.2 · Dos opiniones valen más que una

**Etapa 4, se toca. Cuaderno de ciencia.** Acompaña a P4.2.

## Qué vas a entender hoy

En P4.2 escribiste una fórmula sin saber de dónde salía: la confianza `k`. Hoy la vas a **deducir**, con una cuesta de las de C3.3.

1. Por qué la media de cien lecturas tiembla diez veces menos, y no cien.
2. Cómo juntar dos opiniones que no valen lo mismo.
3. Una sorpresa: una opinión mala **mejora** a una buena.
4. El filtro de Kalman es eso, repetido. Y por qué acaba escuchando siempre lo mismo.
5. Cuándo no funciona.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("¿Qué es `k` en el filtro de P4.2?", "Cuánto se fía de la lectura nueva: qué parte de la sorpresa se cree."),
    ("En el punto más bajo de una curva, ¿cuánto vale la pendiente?", "Cero (C3.2 y C3.3)."),
    ("¿Cuánto tiembla la media de `n` medidas?", "Lo que tiembla una, entre la raíz de `n` (C2.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md('''
## 2. Por qué la raíz

Tiro una moneda. Cara, un paso a la derecha; cruz, un paso a la izquierda. Después de cien tiradas, ¿a qué distancia estoy del principio?

No a cien pasos, porque unos deshacen a otros. Tampoco a cero, porque no se deshacen del todo. Vamos a mirarlo:
'''), code('''pasos = AZAR.choice([-1, 1], size=(2000, 100))                 # dos mil paseos de cien pasos
caminos = pasos.cumsum(axis=1)
plt.figure(figsize=(8, 3.4))
plt.plot(caminos[:60].T, color=GRIS, linewidth=0.5)
n = np.arange(1, 101)
plt.plot(n, np.sqrt(n), color=ROJO, linewidth=2, label="raíz del número de pasos")
plt.plot(n, -np.sqrt(n), color=ROJO, linewidth=2)
plt.xlabel("pasos dados")
plt.ylabel("dónde estoy")
plt.legend()
plt.show()
for cuantos in [4, 25, 100]:
    print(f"Después de {cuantos:>3} pasos, la distancia típica es {con_coma(caminos[:, cuantos - 1].std())}")'''), md('''
Diez pasos de distancia después de cien. La raíz.

La razón está en los cuadrados. Si dos temblores van **cada uno por su lado**, lo que se suma no son los temblores, sino sus **cuadrados**. Cien temblores de 1 dan un cuadrado de 100, y la raíz es 10. Al hacer la media se divide entre cien, y queda 10 / 100: **la décima parte**.

> **Para recordar:** los errores independientes se suman en cuadrado. Al cuadrado del temblor se le llama **varianza**, y es la que se lleva bien con las sumas.

Por eso en P4.2 la duda y el temblor aparecían siempre como `duda ** 2 + temblor ** 2`.
'''), md('''
## 3. Una buena opinión y una mala

Dos personas miden lo mismo. Ana, con una báscula buena, dice **60**, y suele fallar 4 gramos. Blas, a mano, dice **70**, y suele fallar 8. ¿Cuánto pesa?

- Hacer la media, 65, es darles el mismo crédito. No parece justo.
- Hacer caso solo a Ana es tirar a la basura lo que sabe Blas.

Lo sensato es una **mezcla**: `mezcla = Ana + k × (Blas − Ana)`. Con `k = 0`, solo Ana. Con `k = 1`, solo Blas. ¿Y cuál es el mejor `k`? El que hace que la mezcla **tiemble menos**.
'''), *turno('''
En la mezcla entra una parte `1 - k` de Ana y una parte `k` de Blas. El temblor de cada uno se encoge en esa proporción, y los dos se suman en cuadrado. Devuelve el temblor de la mezcla:

`np.sqrt(((1 - k) * ana) ** 2 + (k * blas) ** 2)`
''', '''def temblor_de_la_mezcla(k, ana, blas):
    return ...

comprueba(limpio(respuesta_de(temblor_de_la_mezcla, 0.5, 3.0, 4.0)), 2.5)
listo_1 = hecho(temblor_de_la_mezcla, 0.5, 3.0, 4.0)
if listo_1:
    k = np.linspace(0, 1, 101)
    curva = temblor_de_la_mezcla(k, 4, 8)
    mejor = k[np.argmin(curva)]
    plt.figure(figsize=(7, 3.2))
    plt.plot(k, curva, color=AZUL, linewidth=2)
    plt.plot(mejor, curva.min(), "o", color=ROJO, markersize=9)
    plt.xlabel("k: cuánto caso se hace a Blas")
    plt.ylabel("temblor de la mezcla (gramos)")
    plt.show()
    print("El mejor k es", con_coma(mejor, 2), "y la mezcla tiembla", con_coma(curva.min(), 2), "gramos. Ana sola, 4")
    ana, blas = 60 + AZAR.normal(0, 4, 100000), 60 + AZAR.normal(0, 8, 100000)
    print("Probado con cien mil pesadas de mentira:", con_coma((ana + mejor * (blas - ana)).std(), 2))''', [
    '''    return np.sqrt(((1 - k) * ana) ** 2 + (k * blas) ** 2)'''],
    "Cópiala del enunciado. Lo importante es leerla: dos temblores encogidos, sumados en cuadrado.",
    "Aquí está la sorpresa del día: Blas es **peor** que Ana, y aun así, haciéndole un poco de caso, la mezcla es **mejor que Ana sola**. Una opinión mala no sobra, si sabes cuánto de mala es.",
    titulo="Lo que tiembla una mezcla"), md(r'''
## 4. La fórmula, deducida

La curva tiene un fondo. En el fondo la pendiente es cero, y eso basta para encontrarlo sin probar. Trabajamos con el cuadrado del temblor, que tiene el fondo en el mismo sitio:

$$f(k) = (1-k)^2 a^2 + k^2 b^2$$

La pendiente, con las reglas de C3.3:

$$f'(k) = -2(1-k)\,a^2 + 2k\,b^2$$

La igualamos a cero, quitamos el 2 y pasamos las cosas de lado:

$$k\,b^2 = (1-k)\,a^2 \;\;\Rightarrow\;\; k\,(a^2+b^2) = a^2 \;\;\Rightarrow\;\; k = \frac{a^2}{a^2+b^2}$$

Es la de P4.2, con $a$ = lo que dudo yo y $b$ = lo que tiembla la piel. No era un truco: es **la mejor mezcla posible**.
'''), *turno('''
Junta dos opiniones con esa `k`. Devuelve la opinión nueva y su duda, que es `np.sqrt((1 - k) * a ** 2)`. (Sale de meter esa `k` en el temblor de la mezcla y simplificar.)
''', '''def juntar(opinion_a, a, opinion_b, b):
    k = ...
    if k is ...: return ...
    opinion = ...
    return opinion, np.sqrt((1 - k) * a ** 2)

comprueba(numeros(respuesta_de(juntar, 10.0, 3.0, 20.0, 4.0)), [13.6, 2.4])
listo_2 = listo_1 and hecho(juntar, 60, 4, 70, 8)
if listo_2:
    opinion, duda = juntar(60, 4, 70, 8)
    figura, cuadro = plt.subplots(figsize=(8, 3.2))
    campana(cuadro, 60, 4, AZUL, "Ana")
    campana(cuadro, 70, 8, VERDE, "Blas")
    campana(cuadro, opinion, duda, ROJO, "las dos juntas")
    cuadro.set_xlabel("gramos")
    cuadro.set_yticks([])
    cuadro.legend()
    plt.show()
    print("Juntas dicen", con_coma(opinion), "con una duda de", con_coma(duda, 2))
    print("¿Y si se juntan al revés, primero Blas?", numeros(juntar(70, 8, 60, 4), 2))''', [
    '''    k = a ** 2 / (a ** 2 + b ** 2)''',
    '''    opinion = opinion_a + k * (opinion_b - opinion_a)'''],
    "La `k` de arriba, y la corrección de P4.2: `opinion_a + k * (opinion_b - opinion_a)`.",
    "La campana roja es más alta y más estrecha que las otras dos: juntas saben más que cada una. Y da igual el orden. La duda nueva **siempre** es menor que la mejor de las dos.",
    titulo="Juntar a Ana y a Blas"), md('''
> **Para recordar:** a cada opinión, el crédito que se merece: el inverso del cuadrado de su duda. Quien duda el doble, vale la cuarta parte.

**Buen sitio para parar.**
'''), md('''
## 5. Kalman es Ana y Blas, cien veces por segundo

En el filtro, Ana es **lo que yo creía** y Blas, **la lectura que acaba de llegar**. Las junto. El resultado pasa a ser la nueva Ana, y espero al siguiente Blas.

```text
        ┌──────────────────────────────────────────┐
        ▼                                          │
   lo que creía ──► pasa un instante ──► lo junto con la lectura
   (con su duda)     (dudo algo más)     (dudo algo menos)
```

¿Qué pasa con la duda, a la larga? Una parte la sube, y otra la baja. Empecemos desde dos sitios muy distintos:
'''), *turno('''
Escribe un ciclo de la duda. Primero sube: `np.sqrt(duda ** 2 + cambia ** 2)`. Después baja, al juntarla con la lectura: usa `juntar` con dos opiniones cualesquiera (por ejemplo, ceros) y quédate con el segundo resultado, `[1]`.
''', '''def un_ciclo(duda, cambia, temblor):
    duda = ...
    if duda is ...: return ...
    return ...

comprueba(limpio(respuesta_de(un_ciclo, 0.0, 3.0, 4.0)), 2.4)
if listo_2 and hecho(un_ciclo, 1.0, 1.0, 1.0):
    plt.figure(figsize=(7, 3.2))
    for empieza, color in [(20.0, ROJO), (0.0, AZUL)]:
        dudas = [empieza]
        for _ in range(60):
            dudas.append(un_ciclo(dudas[-1], 0.4, 8.0))
        plt.plot(dudas, color=color, linewidth=2, label=f"empieza dudando {con_coma(empieza, 0)}")
    plt.xlabel("lecturas")
    plt.ylabel("duda (gramos)")
    plt.legend()
    plt.show()
    for _ in range(1000):
        dudas.append(un_ciclo(dudas[-1], 0.4, 8.0))
    fija = dudas[-1]
    print("Las dos acaban en", con_coma(fija, 2), "gramos. Con esa duda, k vale", con_coma((fija ** 2 + 0.16) / (fija ** 2 + 0.16 + 64), 3))''', [
    '''    duda = np.sqrt(duda ** 2 + cambia ** 2)''',
    '''    return juntar(0, duda, 0, temblor)[1]'''],
    "`np.sqrt(duda ** 2 + cambia ** 2)` y `juntar(0, duda, 0, temblor)[1]`.",
    "La que no sabía nada aprende, y la que se creía infalible se baja los humos. Las dos llegan a la misma duda: la que se **merecen** con ese temblor y ese mundo. Y fíjate: la duda no mira las lecturas. Se podría calcular entera antes de empezar.",
    titulo="La vida de una duda"), md('''
Como la duda se para, `k` también. O sea que un Kalman, pasado un rato, es una **k fija** como la del apartado 5 de P4.2, solo que elegida bien. Lo que gana está en los momentos en que la duda **se mueve**: al empezar, y después de una sorpresa. Por eso, sin la regla de la sorpresa, en P4.2 iba tan tarde como los demás.
'''), md('''
## 6. Por qué retrasa una media

La media de las últimas nueve lecturas no habla de **ahora**. Habla de hace un ratito: del centro de esas nueve. Son `(9 − 1) / 2` lecturas atrás, o sea, cuatro.
'''), *turno('''
Escribe el retraso de una media móvil en milésimas, si se lee cada `cada` milésimas.
''', '''def retraso_de_la_media(n, cada=10):
    return ...

comprueba(limpio(respuesta_de(retraso_de_la_media, 9)), 40.0)
if hecho(retraso_de_la_media, 4):
    print("  n | retraso calculado | tiembla")
    for n in [4, 9, 16, 36]:
        print(f" {n:>2} | {con_coma(retraso_de_la_media(n), 0):>13} ms | {con_coma(np.sqrt(n), 0)} veces menos")
    print("Si se leyera cada milésima, una media de 81 tendría un retraso de", con_coma(retraso_de_la_media(81, 1), 0), "y temblaría", con_coma(np.sqrt(81), 0), "veces menos")''', [
    '''    return (n - 1) / 2 * cada'''],
    "`(n - 1) / 2 * cada`.",
    "Compáralo con la tabla de P4.2: allí salió 17, 40, 72 y 172. Casi clavado. Y mira la última línea: leyendo **más deprisa** se consigue el triple de calma con el mismo retraso. Por eso los sensores de fuerza de los robots van a mil lecturas por segundo o más.",
    titulo="De cuándo habla una media"), md('''
## 7. Cuándo no vale nada de esto

Todo ha salido de una frase: *los temblores van cada uno por su lado*. ¿Y si no?
'''), code('''n = 10000
independientes = AZAR.normal(0, 8, (n, 100))
juntos = AZAR.normal(0, 8, (n, 1)) + AZAR.normal(0, 2, (n, 100))        # todas las lecturas comparten el mismo error
print("Media de 100 lecturas que tiemblan 8 cada una")
print("  cada una por su lado:       la media tiembla", con_coma(independientes.mean(axis=1).std(), 2))
print("  con un error compartido:    la media tiembla", con_coma(juntos.mean(axis=1).std(), 2))'''), md('''
Cien lecturas y no ha servido de nada. Si la báscula está **torcida**, pesar cien veces da cien veces el mismo error. Preguntar a cien personas que han leído el mismo periódico es preguntar a una.

Un filtro quita el **temblor**. No quita el **sesgo**: eso lo arregla calibrar, como en P4.1. Y para descubrir un sesgo hace falta **otro sentido** que se equivoque de otra manera. Ese es el tema 4.3.
'''), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Sumar temblores sin elevar al cuadrado | Sale de más | Se suman los cuadrados, y luego la raíz |
| Tirar la opinión peor | Pierdes información | Dale poco crédito, no ninguno |
| Decir que te equivocas menos de lo que te equivocas | El filtro se vuelve cabezota | Mejor pasarse de humilde que de listo |
| Filtrar un sesgo | Se queda igual | Se calibra |

## 9. Qué está simplificado

- **Con muchos números a la vez**, la duda es una tabla, no un número, y las divisiones son matrices inversas. La idea es la misma. Es el Kalman que llevan los aviones.
- **El mundo** aquí se queda quieto. Lo normal es meterle un modelo de cómo se mueve: `s = f(s, a)`. Entonces predice, y no solo recuerda.
- **La regla de la sorpresa** no es parte del Kalman original.
- **Las campanas** (distribución normal) describen bien el ruido de muchos sensores, pero no los chispazos.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre. En las celdas:

| Orden | Qué hace |
|---|---|
| `AZAR.choice([-1, 1], size=(2000, 100))` | Una tabla de monedas: 2.000 filas de 100 |
| `.cumsum(axis=1)` | La suma acumulada: dónde estoy después de cada paso |
| `.T` | Da la vuelta a la tabla, para dibujar un camino por fila |
| `campana(...)` | Dibuja una opinión: el centro es lo que dice, y el ancho, lo que duda |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Varianza | La desviación típica al cuadrado. La que se suma bien |
| Independientes | Que saber uno no dice nada del otro |
| Fusión de sensores | Juntar varias medidas dando a cada una su crédito |
| Sesgo | Un error que sale siempre hacia el mismo lado |
| Régimen permanente | Cuando algo deja de cambiar por mucho que esperes |

**Sigue en P4.3.** Ana y Blas van a llamarse **ojo** y **tacto**. Y no se van a poner de acuerdo.
''')]
