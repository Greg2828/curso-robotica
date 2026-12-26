"""El cuaderno C2.5: probabilidad, media, desviación y qué es un buen conjunto de datos. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
montar_ojo()

def tablero_de_clavos(bolas, filas, azar):
    """Cada bola choca con un clavo por fila, y en cada uno cae a la izquierda (0) o a la derecha (1). Devuelve en qué hueco acaba."""
    return azar.integers(0, 2, (bolas, filas)).sum(axis=1)

def leer_un_sensor(cuantas, azar):
    """Lecturas de un sensor con 1 grado de ruido, como el de P2.3. El ángulo de verdad es 45."""
    return 45 + azar.normal(0, 1, cuantas)

def foto_con_mucho_ruido(azar):
    """Una foto en la que cada número baila unos 12 puntos. Una cámara barata, de noche."""
    limpia = foto()
    return np.clip(limpia + azar.normal(0, 12, limpia.shape), 0, 255).astype(np.uint8)

def en_palabras(segundos):
    """Una cantidad de tiempo, dicha con la unidad que toca."""
    for nombre, cuanto in [("millones de años", 3.156e13), ("años", 3.156e7), ("días", 86400), ("horas", 3600), ("minutos", 60)]:
        if segundos >= cuanto:
            return f"{segundos / cuanto:,.0f}".replace(",", ".") + " " + nombre
    return con_coma(segundos) + " segundos"

print("Taller listo.")
'''

C = [md(r'''
# C2.5 · El azar tiene forma

**Etapa 2, se mueve y se ve. Cuaderno de ciencia.** Acompaña a P2.5 y cierra la etapa.

## Qué vas a entender hoy

El azar parece lo contrario del orden. Pues junta mucho azar y sale una forma, **siempre la misma**. De eso viven los seguros, las encuestas y la inteligencia artificial.

1. Qué es una **probabilidad**, y cómo se mide contando.
2. La **media** y la **desviación**: los dos números que resumen un montón de datos.
3. La **campana**, y por qué aparece en todas partes.
4. De dónde sale la **raíz** de P2.3: cuatro veces más lecturas, la mitad de fallo.
5. Por qué 2.000 experiencias son una gota en el mar, y qué tiene que ver eso con que haga falta una red.

Hay cinco «✏ Tu turno». Calcula hora y tres cuartos; el final del apartado 5 es buen sitio para parar.
'''), recuerda([
    ("¿Qué es una semilla?", "El número que decide todo el azar de un experimento. Con la misma, sale lo mismo."),
    ("¿Qué le pasaba a la mano tímida?", "Que tenía cajones vacíos: donde no había estado, no sabía ir."),
    ("¿Qué es un histograma?", "Un dibujo de cuántos valores caen en cada cajón."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + CORRECTOR + EXTRA, True), md('''
## 2. Verlo: el tablero de clavos

Una bola cae por un tablero lleno de clavos. En cada clavo, cara o cruz: a la izquierda o a la derecha. Doce filas de clavos, y abajo, trece huecos. ¿En cuál acabará?

De una bola no se puede saber **nada**. Tiramos cinco mil:
'''), code('''huecos = tablero_de_clavos(5000, 12, np.random.default_rng(1))
plt.figure(figsize=(7.5, 3.4))
plt.bar(range(13), [(huecos == n).sum() for n in range(13)], color=AZUL, width=0.95)
plt.xticks(range(13))
plt.xlabel("hueco")
plt.ylabel("bolas")
plt.show()'''), md('''
**Qué acabas de ver.** Una **campana**. Nadie la ha dibujado: no hay nada en el programa que diga «haz una campana». Cambia la semilla, y sale otra vez.

¿Por qué? Para acabar en el hueco 0 hay que caer a la izquierda **las doce veces**: un solo camino. Para acabar en el centro valen 924 caminos distintos. No es que las bolas prefieran el centro. Es que **hay más maneras** de llegar a él.
'''), md('''
## 3. Probabilidad es contar

La **probabilidad** de algo es la parte de las veces que ocurre, si lo repites muchísimo. Va de 0 (nunca) a 1 (siempre). Que salga un 4 en un dado: 1 de cada 6, o sea 0,167.

¿Y si no sé calcularla? Se **cuenta**. Es lo que hace un ingeniero cuando dice que su robot acierta el 95 %.
'''), *turno('''
`tiradas` es una tabla con muchas tiradas de un dado. Devuelve la parte de ellas en las que salió `cara`. La máscara `tiradas == cara` da verdaderos y falsos, y su `.mean()` es justo la parte de verdaderos.
''', '''def frecuencia(tiradas, cara):
    return ...

comprueba(limpio(frecuencia(np.array([4, 1, 4, 6]), 4)), 0.5)
if frecuencia(np.array([4, 1]), 4) is not ...:
    dado = np.random.default_rng(7)
    tiradas = dado.integers(1, 7, 100000)
    cuantas = [10, 30, 100, 300, 1000, 3000, 10000, 100000]
    for n in cuantas[::2] + [100000]:
        print(f"con {n:>6} tiradas, el 4 sale {con_coma(100 * frecuencia(tiradas[:n], 4), 1)} de cada 100 veces")
    plt.figure(figsize=(7, 3))
    plt.plot(cuantas, [frecuencia(tiradas[:n], 4) for n in cuantas], "o-", color=ROJO)
    plt.axhline(1 / 6, color=GRIS, linestyle="--")
    plt.xscale("log")
    plt.xlabel("tiradas")
    plt.ylabel("parte de cuatros")
    plt.show()''', [
    '''    return (tiradas == cara).mean()'''],
    "`(tiradas == cara).mean()`.",
    "Con diez tiradas puede salir cualquier cosa. Con cien mil, casi clava el 16,7 %. **Desconfía de los porcentajes sacados de pocos intentos**: «mi robot acierta el 100 %» no significa nada si lo han probado tres veces.",
    titulo="Contar para saber"), md('''
### Varias cosas a la vez

¿Y que salga un 4 en **dos** dados a la vez? De cada 6 veces que el primero acierta, el segundo solo acierta 1. Así que 1 de cada 36: se **multiplican**. Vale siempre que una cosa no influya en la otra.
'''), *turno('''
`p` es la probabilidad de una cosa, y `cuantas`, las veces que tiene que pasar a la vez. Multiplicar `p` por sí misma es una potencia: `p ** cuantas`.

La celda pregunta: si la mano balbucea, ¿cada cuánto cerrará **mucho** varios motores a la vez? Mucho es en su último cajón de diez.
''', '''def todas_a_la_vez(p, cuantas):
    return ...

comprueba(limpio(todas_a_la_vez(0.5, 3)), 0.125)
if todas_a_la_vez(0.5, 3) is not ...:
    azar = np.random.default_rng(0)
    cierra = azar.uniform(0, 1, (200000, 16)) > 0.9
    for motores in [1, 2, 3, 4]:
        contado = cierra[:, :motores].all(axis=1).mean()
        print(f"motores a la vez: {motores} | calculas {con_coma(100 * todas_a_la_vez(0.1, motores), 3)} % y contando 200.000 posturas sale {con_coma(100 * contado, 3)} %")
    print("El puño cerrado, con 12 motores a tope: una de cada", f"{1 / todas_a_la_vez(0.1, 12):,.0f}".replace(",", "."))''', [
    '''    return p ** cuantas'''],
    "`p ** cuantas`.",
    "Un **billón** de posturas para que salga un puño por casualidad. A 40 por segundo, unos ochocientos años. El azar sirve para conocer el cuerpo, pero **no para encontrar habilidades**. Por eso la etapa 5 inventa otra manera de buscar.",
    titulo="Multiplicar probabilidades"), md('''
> **Para recordar:** la probabilidad se mide contando, y contando mucho. Las de cosas independientes se multiplican, y enseguida se hacen diminutas.
'''), md(r'''
## 4. Dos números para resumir mil

### 4.1. El centro y la anchura

Mil lecturas de un sensor. ¿Cómo se las cuentas a alguien por teléfono? Con dos números:

- La **media**: por dónde andan.
- La **desviación**: cuánto se suelen apartar de la media.

La desviación se calcula con una receta de cuatro pasos: restar la media, elevar al cuadrado (así no se tapan los de arriba con los de abajo), hacer la media de eso, y la raíz para deshacer el cuadrado.

$$\text{desviación} = \sqrt{\text{media de } (\text{valor} - \text{media})^2}$$
'''), *turno('''
Escribe la receta. `valores.mean()` es la media de una tabla.

La celda la usa con el sensor ruidoso de P2.3, y luego cuenta cuántas lecturas caen cerca.
''', '''def desviacion(valores):
    return ...

comprueba(limpio(desviacion(np.array([2, 4, 4, 4, 5, 5, 7, 9]))), 2.0)
if desviacion(np.array([1, 2])) is not ...:
    lecturas = leer_un_sensor(20000, np.random.default_rng(3))
    media, desv = lecturas.mean(), desviacion(lecturas)
    print("media", con_coma(media, 2), "| desviación", con_coma(desv, 2))
    for veces in [1, 2, 3]:
        print(f"a menos de {veces} desviaciones de la media: el {con_coma(100 * (np.abs(lecturas - media) < veces * desv).mean())} % de las lecturas")
    plt.figure(figsize=(7.5, 3.2))
    plt.hist(lecturas, bins=60, color=AZUL)
    for veces in [-2, -1, 1, 2]:
        plt.axvline(media + veces * desv, color=ROJO, linestyle="--", linewidth=1)
    plt.xlabel("lectura (grados)")
    plt.show()''', [
    '''    return np.sqrt(((valores - valores.mean()) ** 2).mean())'''],
    "De dentro afuera: `valores - valores.mean()`, al cuadrado, `.mean()`, y todo dentro de `np.sqrt(...)`.",
    "NumPy ya la trae hecha: `valores.std()`. Ahora sabes lo que hay dentro.",
    titulo="La desviación"), md('''
### 4.2. La regla del 68 y el 95

Otra vez la campana, y con una regla que vale **para todas**: dentro de una desviación cae el 68 %; dentro de dos, el 95 %; dentro de tres, el 99,7 %.

Sirve para saber cuándo asustarse. Si un sensor con 1 grado de desviación marca de pronto 5 grados más, no es ruido: **ha pasado algo**. Muchas alarmas de las fábricas son esa regla y nada más.

### 4.3. Por qué el ruido tiene forma de campana

El error de un sensor es la **suma** de muchos errorcillos: un poco de calor, una vibración, un cable cercano… Cada uno empuja a un lado o al otro, como los clavos. Y la suma de muchos azares pequeños e independientes da una campana, **sea como sea cada uno**. Es uno de los resultados más bonitos de las matemáticas, el *teorema central del límite*.

A esa campana la llaman distribución **normal**, y es la que da `azar.normal(media, desviación)`. La otra que conoces, `azar.uniform`, reparte por igual.
'''), md(r'''
## 5. De dónde sale la raíz

En P2.3 viste que con **cuatro** veces más lecturas el fallo se queda en la **mitad**. Ya puedes entenderlo.

Imagina a alguien que da pasos a cara o cruz, uno adelante o uno atrás. Tras 100 pasos, ¿dónde está? No a 100: muchos se han anulado. Pero tampoco justo en el 0. Lo normal es que esté a unos **10**, la raíz de 100.

Con los errores pasa igual. Al sumar $n$ lecturas, sus errores se anulan a medias, y juntos solo crecen como $\sqrt{n}$. Al dividir entre $n$ para hacer la media:

$$\text{fallo de la media} = \frac{\sqrt{n} \cdot \text{desviación}}{n} = \frac{\text{desviación}}{\sqrt{n}}$$
'''), *turno('''
Escribe la fórmula corta, la de la derecha.

La celda la compara con lo que sale haciendo la media de `n` lecturas mil veces.
''', '''def fallo_de_la_media(desv, n):
    return ...

comprueba(limpio(fallo_de_la_media(2, 16)), 0.5)
if fallo_de_la_media(2, 16) is not ...:
    azar = np.random.default_rng(4)
    caminantes = azar.choice([-1, 1], (3000, 100)).sum(axis=1)
    print("3.000 paseos de 100 pasos: acaban, típicamente, a", con_coma(caminantes.std()), "del principio")
    for n in [1, 4, 25, 100, 400]:
        medias = leer_un_sensor((1000, n), azar).mean(axis=1)
        print(f"media de {n:>3} lecturas: calculas {con_coma(fallo_de_la_media(1, n), 3)} y sale {con_coma(medias.std(), 3)}")''', [
    '''    return desv / np.sqrt(n)'''],
    "`desv / np.sqrt(n)`.",
    "Dale la vuelta y dice cuánto cuesta la precisión: para fallar **diez** veces menos hay que medir **cien** veces más. Es la razón de que las encuestas serias pregunten a mil personas y no a un millón: no compensa.",
    titulo="Entre la raíz de n"), md('''
**Buen sitio para parar.**
'''), md('''
## 6. Lo que ve la mano: una media de miles de píxeles

Una cámara mala, de noche. Cada píxel baila. ¿Cómo puede el ojo decir dónde está la yema **con décimas de píxel**? Busca la yema cuarenta veces, en cuarenta fotos distintas de la misma mano quieta:
'''), code('''azar = np.random.default_rng(5)
ponerse(RELAJADA)
ruidosas = [foto_con_mucho_ruido(azar) for _ in range(40)]
sitios = np.array([yemas_de(imagen) for imagen in ruidosas])
mediapy.show_images([ruidosas[0], ruidosas[0][40:110, 215:285]], titles=["la foto", "la yema del índice, de cerca"], height=270)
un_pixel = np.array([imagen[70, 250, 0] for imagen in ruidosas], float)
print("un solo píxel de la yema, de foto en foto, baila", con_coma(un_pixel.std()), "de 255")
print("el sitio de la yema del índice baila", con_coma(sitios[:, 0, 0].std(), 3), "píxeles")
print("la mancha roja tiene", int(es_del_color(ruidosas[0], "indice").sum()), "píxeles")'''), md('''
La mano no se fía de ningún píxel. Hace la **media** de todos los de la mancha, y sus errores se tapan unos a otros. Es la fórmula que acabas de escribir, trabajando sola en cada foto desde el tema 0.1.

Por eso un ojo de un millón de sensores mediocres gana a un solo sensor excelente. El tuyo tiene más de cien millones.
'''), md(r'''
## 7. Dos mil gotas en el mar

En P2.5 llenaste los diez cajones de cada motor. Parecía un álbum completo. Pero los cajones de verdad no son 160: son todas las **combinaciones**. El primer motor en el cajón 3, **y** el segundo en el 7, **y**…

Con un motor, 10 cajones. Con dos, 10 × 10 = 100. Con dieciséis…
'''), *turno('''
¿Cuántas combinaciones hay? Se multiplica `cajones` por sí mismo tantas veces como motores.
''', '''def combinaciones(cajones, motores):
    return ...

comprueba(combinaciones(10, 3), 1000)
if combinaciones(10, 3) is not ...:
    for motores in [1, 2, 4, 16]:
        total = combinaciones(10, motores)
        print("motores:", motores, "| combinaciones:", f"{total:,}".replace(",", "."), "| a 40 por segundo, verlas todas lleva", en_palabras(total / 40))
    print("Con 2.000 experiencias, de las de un solo dedo has visto el", con_coma(100 * (1 - (1 - 1 / combinaciones(10, 4)) ** 2000), 0), "%")''', [
    '''    return cajones ** motores'''],
    "`cajones ** motores`.",
    "Con dieciséis motores, millones de años balbuceando sin parar. Y eso con solo diez cajones por motor. En el oficio lo llaman la **maldición de la dimensión**: cada motor nuevo multiplica por diez lo que hay que ver.",
    titulo="Todas las combinaciones"), md('''
¿Entonces, cómo pudo la mano acertar con 2.000? Por dos motivos, y los dos son la clave de lo que viene:

1. **Partió el problema.** Cada dedo va por su cuenta, y con 4 motores hay solo 10.000 combinaciones. Encontrar qué no depende de qué ahorra un mundo.
2. **El mundo es suave.** Si doblas el dedo un poquito más, la yema se mueve un poquito más. No hace falta haber visto el cajón exacto: vale el de al lado.

Una red neuronal es una máquina de aprovechar el segundo. No guarda las posturas: aprende la **curva** que pasa entre ellas, y rellena los cajones que nadie ha visto. A eso se le llama **generalizar**, y es la palabra más importante de la etapa 3.

> **Para recordar:** nunca habrá datos de todo. Aprender es acertar donde **no** hay datos.
'''), md('''
## 8. Cómo es un buen conjunto de datos

| Pregunta | Nuestro álbum |
|---|---|
| ¿Es **variado**? ¿Hay cajones vacíos? | Bien: ninguno por debajo del 4 % |
| ¿Está lo que **pasó**, y no lo que debería haber pasado? | Bien: guardamos orden y sensores por separado |
| ¿Van **juntas** las cosas que ocurrieron a la vez? | Bien: esperamos a estar quietos, porque el ojo llega tarde (P2.3) |
| ¿Se puede **repetir**? | Bien: con la semilla 0 sale idéntico |
| ¿Se parece a lo que se encontrará **después**? | ⚠️ Aquí hay trampa |

### Los aviones que no volvieron

En la Segunda Guerra Mundial estudiaron los agujeros de bala de los aviones que regresaban, para saber dónde reforzarlos. Había muchos en las alas y casi ninguno en los motores. Lo fácil era reforzar las alas. Un matemático, Abraham Wald, dijo lo contrario: **los motores**. Los aviones tocados en el motor no estaban en la lista porque **no habían vuelto**.

Mira ahora nuestro álbum. Cada vez que los dedos se tocaban, **tirábamos la postura**. Así que en 2.000 experiencias no hay ni un solo roce. La mano que aprenda de él creerá, con total convicción, que **los dedos no se chocan nunca**.

No es un error: lo hicimos a propósito, para ir paso a paso. Pero hay que **saberlo** y dejarlo escrito. Los fallos más caros de la inteligencia artificial vienen de datos que faltaban y que nadie echó de menos.

> **Para recordar:** pregúntate siempre qué es lo que **no** está en tus datos.
'''), md('''
## 9. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| «Ha salido cinco veces cara; ahora toca cruz» | Se pierde dinero | La moneda no tiene memoria. Cada tirada es nueva |
| Multiplicar probabilidades de cosas que se influyen | Sale demasiado pequeña | Solo si son independientes |
| Dar un porcentaje sin decir de cuántos intentos | Engaña, a veces sin querer | «19 de 20», y no «95 %» |
| Usar la media sola | «De media, la sopa está templada»: medio plato hirviendo y medio helado | Media **y** desviación |
| Creer que más datos lo arreglan todo | En P2.5, con 300 recuerdos cada una, la variada fallaba ocho veces menos que la tímida | Primero, variados; después, muchos |

## 10. Qué está simplificado

- **El azar del ordenador** no es azar: es una cuenta muy enrevesada que lo parece. Por eso existe la semilla.
- **El 68 y el 95** valen para campanas. Los datos con otras formas tienen otras cifras.
- **El ruido de los sensores reales** no siempre es una campana limpia: a veces hay saltos, o se va desviando con el calor. De eso va el tema 4.2.
- **La raíz de n** solo funciona si cada error va por su cuenta. Si todas las lecturas fallan hacia el mismo lado, porque el sensor está mal puesto, la media de un millón falla exactamente igual que una.
'''), md('''
## 11. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P2.5. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `tablero_de_clavos(bolas, filas, azar)` | Un 0 o un 1 por clavo, y la suma dice el hueco |
| `leer_un_sensor(cuantas, azar)` | 45 más un número de `azar.normal(0, 1)` |
| `foto_con_mucho_ruido(azar)` | La foto más un número al azar en cada casilla, recortada entre 0 y 255 |
| `en_palabras(segundos)` | Elige la unidad de tiempo que mejor se entiende |

| En las celdas | Qué es |
|---|---|
| `.all(axis=1)` | Verdadero si **todos** los de la fila lo son |
| `azar.choice([-1, 1], (3000, 100))` | Una tabla de 3.000 por 100, eligiendo al azar entre esos dos |
| `.std()` | La desviación, ya hecha |
'''), md('''
## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Probabilidad | La parte de las veces que algo ocurre, repitiendo muchísimo |
| Independientes | Que una cosa no influye en la otra |
| Desviación (típica) | Cuánto se suelen apartar los valores de su media |
| Distribución | Cómo se reparten los valores: por igual, en campana… |
| Normal | La distribución en forma de campana |
| Generalizar | Acertar en casos que no se han visto |
| Sesgo | Que en los datos falte algo de forma sistemática |

## Has terminado la etapa 2

La mano se mueve sin temblar, sabe lo que le falla a sus motores, lleva un ojo encima y tiene un álbum de 2.000 recuerdos propios. Lo que no tiene es **ni una sola idea**. Sabe repetir, y nada más.

**En la etapa 3 empieza a aprender de verdad**, con una pregunta rarísima para empezar: en la foto hay dos manos. **¿Cuál es la mía?**
''')]
