"""El cuaderno P3.4: una neurona y una red pequeña, hechas a mano. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import CIERRE, HECHO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- M. Lo que usa este cuaderno ---
montar_ojo()

def un_paso(mando, cuesta, paso):
    return mando - paso * cuesta

def lineas(imagen, *alturas):
    """Rayas horizontales en esas filas: (fila, color)."""
    copia = imagen.copy()
    for altura, color in alturas:
        f = int(np.clip(round(float(altura)), 1, 357))
        copia[f - 1:f + 1, 150:350] = color
    return copia

def fotograma(titulo, x, y, curva_x, curva_y, codos):
    """Un fotograma de la red aprendiendo: los puntos, lo que dice la red y dónde tiene cada codo."""
    figura, cuadro = plt.subplots(figsize=(6.4, 4), dpi=75)
    cuadro.plot(x, y, "o", color=AZUL, markersize=4, alpha=0.7)
    cuadro.plot(curva_x, curva_y, color=ROJO, linewidth=2.5)
    for codo_en in codos:
        if curva_x[0] < codo_en < curva_x[-1]:
            cuadro.plot(codo_en, np.interp(codo_en, curva_x, curva_y), "o", color="#3b444b", markersize=6)
    cuadro.set_ylim(300, 40)
    cuadro.set_title(titulo, fontsize=10.5)
    cuadro.set_xlabel("cuánto se cierra el dedo")
    cuadro.set_ylabel("fila de la yema")
    figura.canvas.draw()
    imagen = np.asarray(figura.canvas.buffer_rgba())[:, :, :3].copy()
    plt.close(figura)
    return imagen

print("Taller listo. Hoy se construye la primera red.")
'''

P = [md(r'''
# P3.4 · Una red con tus manos

**Etapa 3, se reconoce. Cuaderno de práctica.** Va después de C3.3.

## Qué vas a hacer hoy

Hoy construyes una **red neuronal**. Sin bibliotecas, sin cajas negras: con multiplicaciones, sumas y un truco de una línea. Cuando termines no te quedará ninguna pieza por entender, y eso no lo puede decir casi nadie que las use a diario.

Al terminar:

- Sabrás qué es una **neurona**: una recta con un codo.
- Habrás montado una red **a mano**, girando tú sus mandos.
- Y habrás escrito el algoritmo que la hace aprender sola, repartiendo la culpa del error **hacia atrás**. Se llama *retropropagación*.
- La mano predecirá una curva que ninguna recta puede seguir.

Hay cuatro «✏ Tu turno». Es el cuaderno más denso de la etapa: calcula dos horas y media, y para sin remordimientos al final del apartado 5.
'''), recuerda([
    ("¿De qué depende la culpa de un peso?", "Del fallo y de la entrada que le llegó: se multiplican."),
    ("¿Cuál es la línea con la que aprende todo?", "mando nuevo = mando − paso × cuesta."),
    ("¿Qué le pasaba a la recta con la fila de la yema, en P3.3?", "Que sus fallos dibujaban una curva: es recta en un mundo redondo, y no puede doblarse."),
]), md('''
## 1. Preparar el taller

El de siempre. Hoy no hace falta el álbum: la mano hará sus propias pruebas.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + CIERRE + CORRECTOR + EXTRA, True), md('''
## 2. Ver el problema

Cierra el dedo índice despacio, y **mira solo la yema roja**. ¿Sube o baja en la foto?
'''), code('''ponerse(RELAJADA)
cerrar("indice", 0)
fotos = [cerrar("indice", c) for c in np.linspace(0, 1, 40)]
mediapy.show_video(fotos + fotos[::-1], fps=16, width=480)'''), md('''
**Qué acabas de ver.** ¡Las dos cosas! Primero sube un poco, porque el dedo se levanta hacia el ojo; después se dobla, y baja muchísimo. Un solo mando, de 0 (abierto) a 1 (cerrado), y la yema va y vuelve.

La mano prueba 50 cierres al azar para aprender, y otros 30 que guardamos para el examen:
'''), code('''azar = np.random.default_rng(0)
cierre, cierre_nuevo = azar.random(50), azar.random(30)
fila, fila_nueva = probar_cierres("indice", cierre), probar_cierres("indice", cierre_nuevo)
a, b = np.polyfit(cierre, fila, 1)
figura, cuadro = plt.subplots(figsize=(7, 4))
nube(cuadro, cierre, fila, "lo que ve el ojo, y la mejor recta posible", AZUL, ("cuánto se cierra el dedo", "fila de la yema (0 es arriba)"), 6)
cuadro.plot([0, 1], [b, a + b], color=ROJO, linewidth=2.5)
cuadro.set_ylim(300, 40)
plt.show()
error_de_la_recta = error_tipico(recta(cierre_nuevo, a, b), fila_nueva)
print("La mejor recta del mundo falla, en casos nuevos,", con_coma(error_de_la_recta), "píxeles")'''), md('''
(El eje va al revés, con el 0 arriba, para que el dibujo se parezca a la foto.)

No es una mala recta. Es **la mejor que hay**. El problema es que es recta.
'''), md('''
## 3. Una neurona es una recta con un codo

Piensa en tu dedo. Es un palo rígido hasta que llega a una articulación, y ahí **se dobla**. Vamos a darle una articulación a la recta.

El truco es una función ridículamente simple. Si le llega un número positivo, lo deja pasar. Si le llega uno negativo, devuelve **cero**:

```
   sale
    |        /
    |       /
    |      /
    |_____/________  entra
          0
```
'''), *turno('''
Escribe el codo. `np.maximum(z, 0)` compara cada número con 0 y se queda con el mayor.

Y la neurona: una recta de las de siempre, `peso * x + sesgo`, **pasada por el codo**.
''', '''def codo(z):
    return ...

def neurona(x, peso, sesgo):
    return ...

comprueba([numeros(respuesta_de(codo, np.array([-2.0, 0.0, 3.0]))), numeros(respuesta_de(neurona, np.array([0.0, 1.0, 2.0]), 2, -1))], [[0.0, 0.0, 3.0], [0.0, 1.0, 3.0]])
if hecho(codo, np.array([1.0])) and hecho(neurona, np.array([1.0]), 1, 1):
    x = np.linspace(0, 1, 200)
    plt.figure(figsize=(7, 3))
    for peso, sesgo, color in [(1, -0.3, AZUL), (3, -0.9, VERDE), (-2, 1, ROJO)]:
        plt.plot(x, neurona(x, peso, sesgo), color=color, linewidth=2.5, label=f"peso {peso}, sesgo {con_coma(sesgo)}")
    plt.legend()
    plt.show()''', [
    '''    return np.maximum(z, 0)''',
    '''    return codo(peso * x + sesgo)'''],
    "`np.maximum(z, 0)` y `codo(peso * x + sesgo)`.",
    "Eso es una neurona artificial. **Entera.** El peso dice cuánto sube y hacia qué lado. El sesgo mueve el sitio del codo, que está donde `peso·x + sesgo` vale cero. Al codo, en los libros, lo llaman *ReLU*.",
    titulo="El codo y la neurona"), md('''
**¿Por qué «neurona»?** Una de verdad recibe señales de otras, unas la animan y otras la frenan, y si la suma no llega a un mínimo **se calla**. Eso es lo que imita el codo. El parecido se acaba ahí, y no conviene estirarlo.

> **Para recordar:** neurona = multiplicar, sumar y doblar.
'''), md('''
## 4. Montar una red a mano

Una neurona sola es un codo. **Sumando** varias, cada una con su codo en un sitio, se puede dibujar casi cualquier curva. Es como una regla de carpintero, de las que se pliegan.

Empezamos con una recta que baja de 86 a −4 (`86 − 90·x`), que acierta en el primer trocito. Y le añadimos dos codos. Cada uno necesita dos números: **dónde** se dobla y **cuánto** cambia la inclinación a partir de ahí.
'''), *turno('''
Elige los dos codos. Mira la gráfica de los puntos: ¿por dónde deja de subir la yema y empieza a bajar deprisa? Ahí va el primero, con un cambio **grande y positivo** (la fila crece hacia abajo). ¿Por dónde se frena la bajada? Ahí el segundo, con un cambio **negativo**.

Prueba, mira y corrige, hasta que el error baje de 10 píxeles.
''', '''codo_1 = [..., ...]          # [dónde, cuánto]
codo_2 = [..., ...]

def red_a_mano(x):
    return 86 - 90 * x + codo_1[1] * neurona(x, 1, -codo_1[0]) + codo_2[1] * neurona(x, 1, -codo_2[0])

if ... in codo_1 + codo_2 or not hecho(neurona, np.array([1.0]), 1, 1): print("✏ Todavía no: pon los cuatro números")
else:
    x = np.linspace(0, 1, 200)
    figura, cuadro = plt.subplots(figsize=(7, 4))
    nube(cuadro, cierre, fila, "tu red, montada a mano", AZUL, ("cuánto se cierra el dedo", "fila de la yema"), 6)
    cuadro.plot(x, red_a_mano(x), color=ROJO, linewidth=2.5)
    cuadro.set_ylim(300, 40)
    plt.show()
    error_a_mano = error_tipico(red_a_mano(cierre_nuevo), fila_nueva)
    print("Tu red falla", con_coma(error_a_mano), "píxeles. La mejor recta,", con_coma(error_de_la_recta))
    comprueba(bool(error_a_mano < 10), True)''', {
    "codo_1 = [..., ...]          # [dónde, cuánto]": "codo_1 = [0.35, 450]         # [dónde, cuánto]",
    "codo_2 = [..., ...]": "codo_2 = [0.8, -150]"},
    "El primero, entre 0,3 y 0,4, con un cambio de 400 o 450. El segundo, por 0,8, con −100 o −200.",
    "Has diseñado una red neuronal de dos neuronas, y le gana a la mejor recta del mundo por goleada. Ahora imagina tener que hacer esto con mil neuronas y cuatro entradas. Hace falta que se ajuste **sola**.",
    titulo="Dos codos bien puestos"), md('''
## 5. La red entera

Vamos a darle **doce** neuronas y a dejar que ella decida dónde poner cada codo. Los datos hacen este recorrido:

```
              ┌─ neurona 1 ─┐
              ├─ neurona 2 ─┤
  cierre ───► ├─ neurona 3 ─┤ ───► suma ───► fila de la yema
              │     ...     │
              └─ neurona 12 ┘
        pesos w              pesos v
        sesgos b             sesgo c
```

- Cada neurona tiene su peso **w** y su sesgo **b**: deciden **dónde** está su codo.
- A la salida, cada una se multiplica por un peso **v**: **cuánto** se le hace caso. Se suman todas, más un sesgo **c**.

Son 12 + 12 + 12 + 1 = **37 mandos**. A las doce del medio se las llama **capa oculta**, porque nadie de fuera ve lo que dicen.
'''), *turno('''
Escribe el recorrido hacia delante. `x` trae muchos cierres a la vez, y `x[:, None] * w + b` da una tabla con una fila por cierre y una columna por neurona.

- `z` es lo que le llega a cada neurona. Ya está hecho.
- `s`, lo que dice cada una: `z` pasada por el codo.
- La salida: cada columna de `s` por su peso `v`, sumadas por filas (`.sum(axis=1)`), más `c`.
''', '''def hacia_delante(x, red):
    w, b, v, c = red
    z = x[:, None] * w + b
    s = ...
    salida = ...
    return z, s, salida

red_de_prueba = [np.array([1.0, -1.0]), np.array([0.0, 1.0]), np.array([10.0, 100.0]), 5.0]
resultado = respuesta_de(hacia_delante, np.array([0.0, 2.0]), red_de_prueba)
comprueba(numeros(resultado[2]) if type(resultado) == tuple else resultado, [105.0, 25.0])''', [
    '''    s = codo(z)''',
    '''    salida = (s * v).sum(axis=1) + c'''],
    "`codo(z)` y `(s * v).sum(axis=1) + c`.",
    "Son **dos rectas con un codo en medio**. No hay más. Una red de las famosas hace esto muchas veces seguidas, con tablas mucho más grandes.",
    titulo="Hacia delante"), md('''
Al empezar, los mandos se ponen **al azar**. Así la red dice tonterías, pero cada neurona dice una tontería **distinta**, y eso es imprescindible: si todas empezaran iguales, recibirían la misma culpa y seguirían iguales para siempre.

**Buen sitio para parar.** Lo que viene es lo más importante de la etapa. Mejor con la cabeza fresca.
'''), md(r'''
## 6. Repartir la culpa

La red ha fallado por 30 píxeles. Hay 37 mandos. **¿Quién ha sido?**

En P3.3 había un solo eslabón: la culpa de un peso era *fallo × entrada*. Aquí hay dos capas, y la clave es ir **hacia atrás**, desde la salida:

**1. La culpa de la salida** es 2 × fallo, como siempre.

**2. La culpa de cada `v`**: la culpa de la salida × la entrada que le llegó, que es lo que dijo su neurona, `s`. Es la frase de siempre.

**3. La culpa que le toca a cada neurona**: la culpa de la salida × su `v`. Es de sentido común: si a una neurona se le hace mucho caso, tiene mucha responsabilidad. Y si estaba **callada** (su `z` era negativa y el codo devolvió 0), no tiene **ninguna**, porque no dijo nada. Por eso se multiplica por `(z > 0)`, que vale 1 si habló y 0 si calló.

**4. La culpa de cada `w`**: la culpa de su neurona × la entrada que le llegó, que es `x`. Otra vez la misma frase.

```
   x ──(w,b)──► neurona ──(v)──► salida ──► fallo
   ◄─── 4 ────  ◄──── 3 ─────   ◄── 1 ───
                       2
```

Como un jefe que recibe una queja y pregunta a cada empleado qué parte puso, y cada empleado, a sus proveedores.
'''), *turno('''
Completa los pasos 2, 3 y 4. `culpa_salida` tiene una fila por ejemplo y una columna; `s` y `z`, una columna por neurona. Al final de cada peso se hace la media de todos los ejemplos, con `.mean(axis=0)`, que ya está puesta.
''', '''def hacia_atras(x, y, red):
    w, b, v, c = red
    z, s, salida = hacia_delante(x, red)
    culpa_salida = 2 * (salida - y)[:, None]             # paso 1
    culpa_de_v = ...                                     # paso 2: culpa de la salida por lo que dijo la neurona
    culpa_neurona = ...                                  # paso 3: culpa de la salida, por v, y por (z > 0)
    if culpa_de_v is ... or culpa_neurona is ...: return ...
    culpa_de_w = ...                                     # paso 4: culpa de la neurona por x[:, None]
    if culpa_de_w is ...: return ...
    return [culpa_de_w.mean(axis=0), culpa_neurona.mean(axis=0), culpa_de_v.mean(axis=0), culpa_salida.mean()]

def a_tientas(x, y, red, h=0.00001):
    """Las mismas cuestas, tocando con el pie a los dos lados de cada mando. Lento, pero no se equivoca."""
    castigo = lambda: ((hacia_delante(x, red)[2] - y) ** 2).mean()
    cuestas = []
    for grupo in range(4):
        red[grupo] = np.atleast_1d(np.array(red[grupo], float))
        cuesta = np.zeros(len(red[grupo]))
        for n in range(len(cuesta)):
            guardado = red[grupo][n]
            red[grupo][n] = guardado + h
            arriba = castigo()
            red[grupo][n] = guardado - h
            cuesta[n] = (arriba - castigo()) / (2 * h)
            red[grupo][n] = guardado
        cuestas.append(cuesta)
    return cuestas

x3, y3 = np.array([0.5, 2.0, -1.0]), np.array([0.0, 20.0, 50.0])
resultado = respuesta_de(hacia_atras, x3, y3, red_de_prueba)
comprueba(numeros(resultado[0]) if type(resultado) == list else resultado, [266.667, -8333.333])
if type(resultado) == list:
    comparacion = a_tientas(x3, y3, [np.array(g, float) for g in red_de_prueba])
    print("tus culpas:", [numeros(np.atleast_1d(g), 1) for g in resultado])
    print("a tientas: ", [numeros(g, 1) for g in comparacion])''', [
    '''    culpa_de_v = culpa_salida * s                        # paso 2: culpa de la salida por lo que dijo la neurona''',
    '''    culpa_neurona = culpa_salida * v * (z > 0)           # paso 3: culpa de la salida, por v, y por (z > 0)''',
    '''    culpa_de_w = culpa_neurona * x[:, None]              # paso 4: culpa de la neurona por x[:, None]'''],
    "`culpa_salida * s`, después `culpa_salida * v * (z > 0)`, y por último `culpa_neurona * x[:, None]`.",
    "Esto es la **retropropagación**, el algoritmo que ha hecho posible toda la inteligencia artificial de hoy. Has escrito tres multiplicaciones. Lo de «a tientas» es para no fiarse: si las dos listas coinciden, no hay ningún error. Y hace falta comprobarlo, porque este fallo es traicionero: si se te olvida el `(z > 0)`, la red **aprende de todas formas**, solo que peor (lo hemos probado). Nada te avisaría.",
    titulo="Hacia atrás"), md('''
> **Para recordar:** la culpa viaja hacia atrás, y cada uno se queda la parte que le corresponde: lo que le hicieron caso por lo que dijo.
'''), md('''
## 7. Que aprenda

El entrenamiento es el de P3.3, sin tocar una coma: calcular las culpas, dar un paso, repetir. La entrada y la salida van **en desviaciones**, que ya sabes que no es un detalle.
'''), code('''def nueva_red(neuronas, semilla):
    azar = np.random.default_rng(semilla)
    return [azar.normal(0, 1.5, neuronas), azar.normal(0, 1, neuronas), azar.normal(0, 0.5, neuronas), 0.0]

def entrenar_red(x, y, neuronas=12, pasos=3000, paso=0.05, semilla=0):
    """Entrena una red que recibe cierres y predice filas. Devuelve la red, sus unidades y fotos de cómo iba."""
    unidades = (x.mean(), x.std(), y.mean(), y.std())
    zx, zy = (x - unidades[0]) / unidades[1], (y - unidades[2]) / unidades[3]
    red, album, curva = nueva_red(neuronas, semilla), [], []
    for n in range(pasos):
        if n in (0, 5, 10, 20, 35, 50, 75, 100, 150, 200, 300, 400, 600, 800, 1000, 1300, 1600, 2000, 2500, pasos - 1):
            album.append((n, [np.array(g).copy() for g in red]))
        culpas = hacia_atras(zx, zy, red)
        red = [un_paso(mando, culpa, paso) for mando, culpa in zip(red, culpas)]
        if n % 10 == 0:
            curva.append(error_tipico(hacia_delante(zx, red)[2], zy) * unidades[3])
    return red, unidades, album, np.array(curva)

def usar_red(x, red, unidades):
    """Lo que predice, ya en filas de la foto."""
    return hacia_delante((np.atleast_1d(x) - unidades[0]) / unidades[1], red)[2] * unidades[3] + unidades[2]

lista = type(respuesta_de(hacia_atras, x3, y3, red_de_prueba)) == list
if lista:
    red, unidades, album, curva = entrenar_red(cierre, fila)
    x = np.linspace(0, 1, 200)
    fotogramas = []
    for n, foto_de_la_red in album:
        codos = (-foto_de_la_red[1] / foto_de_la_red[0]) * unidades[1] + unidades[0]
        fotogramas += [fotograma(f"después de {n} pasos", cierre, fila, x, usar_red(x, foto_de_la_red, unidades), codos)] * 3
    mediapy.show_video(fotogramas + fotogramas[-1:] * 8, fps=6, width=560)
    error_de_la_red = error_tipico(usar_red(cierre_nuevo, red, unidades), fila_nueva)
    print("En los 30 cierres que no ha visto falla", con_coma(error_de_la_red), "píxeles. La mejor recta fallaba", con_coma(error_de_la_recta))
else:
    print("Primero, los ejercicios de los apartados 5 y 6")'''), md('''
**Mira los puntos oscuros.** Son los **codos** de las neuronas. Empiezan en cualquier sitio, y se van colocando donde hacen falta: donde la curva se dobla. Tú pusiste dos a mano. Ella ha puesto los suyos, y nadie le ha dicho dónde estaba la curva.
'''), md('''
## 8. Lo que ve la mano

La prueba con el dedo de verdad. Antes de cada movimiento, dos predicciones: en **blanco**, la de la red; en **naranja**, la de la mejor recta. Luego, la mano se mueve y comprueba.
'''), code('''if lista:
    ponerse(RELAJADA)
    cerrar("indice", 0)
    fotos = []
    for c in np.linspace(0, 1, 45):
        predicho = usar_red(c, red, unidades)[0]
        fotos.append(lineas(cerrar("indice", c), (recta(c, a, b), [255, 140, 0]), (predicho, [255, 255, 255])))
    mediapy.show_video(fotos + fotos[::-1], fps=16, width=480)'''), md('''
La blanca no se despega de la yema, ni cuando sube ni cuando baja. La naranja va a su aire.

**Lo que no ve.** La red predice **una fila**, y nada más. Si el dedo chocara con algo a medio camino, seguiría dibujando su raya donde siempre. Ha aprendido cómo se mueve el dedo **en el aire**.
'''), md('''
## 9. La mente del robot

Por primera vez hay una red dentro. Las preguntas se ponen interesantes:
'''), code('''if lista:
    # Prueba 1: fuera de lo que ha vivido
    limites = np.array([-0.05, 1.1])
    print("Prueba 1. Cierres que no ha visto nunca. Predice", numeros(usar_red(limites, red, unidades), 0), "| ve", numeros(probar_cierres("indice", limites), 0))

    # Prueba 2: dos redes que empezaron distintas
    otra, unidades_2, _, _ = entrenar_red(cierre, fila, semilla=1)
    separacion = np.abs(usar_red(x, red, unidades) - usar_red(x, otra, unidades_2)).mean()
    print("Prueba 2. Dos redes con distinta semilla predicen casi lo mismo: se separan", con_coma(separacion), "píxeles de media")
    print("          Los tres primeros pesos de una:", numeros(red[0][:3], 1), "| y de la otra:", numeros(otra[0][:3], 1))

    # Prueba 3: apagar las neuronas, de una en una
    empeora = []
    for n in range(12):
        herida = [np.array(g).copy() for g in red]
        herida[2][n] = 0                                   # nadie escucha a esta neurona
        empeora.append(error_tipico(usar_red(cierre_nuevo, herida, unidades), fila_nueva) - error_de_la_red)
    plt.figure(figsize=(7.5, 3))
    plt.bar(range(1, 13), empeora, color=AZUL)
    plt.xticks(range(1, 13))
    plt.xlabel("neurona apagada")
    plt.ylabel("cuánto empeora (píxeles)")
    plt.title("Prueba 3", fontsize=10.5)
    plt.show()
    print("Neuronas que se pueden quitar sin que se note (menos de 1 píxel):", sum(e < 1 for e in empeora), "de 12")'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Un solo número, lo que se cierra el dedo. Ni la columna, ni los demás dedos.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que la yema recorre una curva, y la ha dibujado con trozos rectos. Donde no ha vivido, prolonga el último trozo tan tranquila (prueba 1).

**3. ¿Cómo decide?**
Cada neurona mira la entrada y decide si habla o se calla. La respuesta es la suma de las que hablan. Con el dedo abierto hablan unas; con el dedo cerrado, otras.

**4. ¿Qué ha cambiado dentro al aprender?**
Los codos se han mudado al sitio donde hacen falta. Lo más raro está en la prueba 2: dos redes que **hacen lo mismo** tienen por dentro números **completamente distintos**. No hay una manera única de saber algo. Por eso mirar un peso suelto casi nunca dice nada, y para entender una red hay que **hacerle pruebas**, como la 3.

**5. ¿Qué ayuda necesita ahora?**
Más entradas: los cuatro motores, y no uno solo que los mueve a la vez. Eso son muchos más mandos y muchos más recuerdos, y escribir las culpas a mano se vuelve pesado. Para eso existe PyTorch.
'''), md('''
## 10. Dónde está el aprendizaje

Ni una línea de este cuaderno habla de dedos. `hacia_delante` y `hacia_atras` no saben si predicen una yema o el precio del pan. Lo que la red sabe del dedo está **en 37 números** que se han colocado solos.

**Con un bebé.** Al nacer hay muchísimas conexiones, y con la experiencia unas se refuerzan y otras se pierden. También aquí algunas neuronas acaban siendo importantes, y otras no sirven para nada.

**Dónde falla la comparación.** Un cerebro no manda la culpa hacia atrás por los mismos cables: que se sepa, no hay ningún mecanismo biológico que haga exactamente esto. Cómo lo consigue es una de las grandes preguntas abiertas. Y a él no le hacen falta 3.000 repeticiones de cada cosa.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Neurona, capa y codo | En todas las redes, hasta el final del curso |
| Repartir la culpa hacia atrás | En 3.5 lo hará PyTorch, y tú sabrás qué está haciendo |
| Apagar neuronas para entender | En 3.10, con una red de verdad |
| Una red que predice lo que verá | En 5.11, para imaginar antes de actuar |
'''), md('''
## 11. Hito 3.4

**La red aprende una curva que la recta no puede.**

Con tus funciones, y con los **cuatro dedos**, que hacen curvas distintas. Para cada uno: 50 cierres para entrenar, una red desde cero, y 30 cierres nuevos hechos en vivo. Pide:

1. Que tus culpas coincidan con las medidas a tientas, en los 37 mandos de una red cualquiera.
2. Que la red falle menos de **5 píxeles** en cada dedo, y menos de la **mitad** que la mejor recta.
'''), code('''fallos = 0
if not lista:
    print("Faltan ejercicios por hacer: repasa los apartados 3, 5 y 6")
    fallos = 1
else:
    azar = np.random.default_rng(34)
    x_al_azar, y_al_azar, cualquiera = azar.normal(0, 1, 20), azar.normal(0, 1, 20), nueva_red(12, 99)
    tuyas = respuesta_de(hacia_atras, x_al_azar, y_al_azar, cualquiera)
    buenas = a_tientas(x_al_azar, y_al_azar, [np.array(g, float) for g in cualquiera])
    if type(tuyas) != list or max(np.abs(np.atleast_1d(t) - g).max() for t, g in zip(tuyas, buenas)) > 0.001:
        print("Tus culpas no coinciden con las medidas a tientas. Revisa el apartado 6")
        fallos = fallos + 1
    for d, dedo in enumerate(DEDOS):
        practica, examen = azar.random(50), azar.random(30)
        visto, visto_nuevo = probar_cierres(dedo, practica), probar_cierres(dedo, examen)
        la_red, sus_unidades, _, _ = entrenar_red(practica, visto, semilla=d)
        de_la_red = error_tipico(usar_red(examen, la_red, sus_unidades), visto_nuevo)
        de_la_recta = error_tipico(recta(examen, *np.polyfit(practica, visto, 1)), visto_nuevo)
        bien = de_la_red < 5 and de_la_red < de_la_recta / 2
        print(f"{dedo:<8} la red falla {con_coma(de_la_red):>5} píxeles | la mejor recta, {con_coma(de_la_recta):>5}", "" if bien else "  ← no llega")
        if not bien:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 3.4 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `x[:, None] * w + b` | `x` puesto en columna, por cada peso: sale una tabla de ejemplos por neuronas |
| `zip(red, culpas)` | Recorre las dos listas a la vez: cada grupo de mandos, con su culpa |
| `red = [un_paso(m, c, paso) for ...]` | Un paso para los cuatro grupos |
| `np.atleast_1d(...)` | Si le das un número suelto, lo mete en una tabla de uno |
| `max(... for t, g in zip(tuyas, buenas))` | La mayor diferencia entre tus culpas y las buenas |
'''), md('''
## 12. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.3. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `cerrar(dedo, cuanto)` | Pone el dedo a medio camino entre abierto y cerrado, y hace la foto |
| `probar_cierres(dedo, cierres)` | Lo repite para una lista de cierres y apunta la fila de la yema |
| `fotograma(...)` | Dibuja una gráfica y la convierte en imagen, para hacer el vídeo |
| `lineas(imagen, ...)` | Pinta rayas horizontales en la foto |

## 13. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Las culpas de `v` coinciden y las de `w` no | Falta el `(z > 0)`, o has usado `s` en vez de `v` en el paso 3 |
| La red se queda en una recta | Muchas neuronas calladas. Prueba otra semilla: es la avería que estudiarás en 3.11 |
| `operands could not be broadcast` | Falta algún `[:, None]`: una tabla no encaja con otra |
| El error sale `nan` | Paso demasiado grande |

## 14. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Neurona artificial | Multiplicar, sumar y doblar |
| ReLU | El codo: deja pasar lo positivo y convierte lo negativo en cero |
| Sesgo (*bias*) | El número que se suma. Mueve el codo de sitio |
| Capa oculta | Las neuronas de en medio |
| Retropropagación (*backpropagation*) | Repartir la culpa del error hacia atrás, capa a capa |

**Sigue en C3.4**, el cuaderno de ciencia: por qué sin codo no hay red que valga, qué es la regla de la cadena y cuántos codos hacen falta para dibujar cualquier cosa.
''')]
