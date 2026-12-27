"""El cuaderno P7.2: coger cilindros de varios tamaños, midiendo con el ojo y preparando la mano a su medida. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun7 import COGER, MESAS, MUNECA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
CILINDROS = [30, 35, 40, 45, 50, 55, 60, 65, 70]             # diámetros, en milímetros
montar_mesa([(diametro / 2, 140, [0.05, 0.15, 1, 1]) for diametro in CILINDROS])

VIEJAS = np.array([[64.6, -2.4, 47.6, 6.7, 45.4, 3.3, 29.4, 28.2, 77.7, -0.5, 45.5, 31.2, 73.5, 16.3, 57.2, 76.0, -10.2],         # lo que aprendió con una nota de solo dos premios
                   [55.2, 0.9, 84.8, 46.0, 55.1, -4.4, 86.1, 58.5, 69.7, -2.0, 62.2, 74.3, 69.6, 0.2, 27.8, 44.1, -6.1],
                   [45.8, -0.3, 59.5, 63.3, 46.4, 1.7, 28.3, 40.0, 49.0, -1.4, 54.1, 28.2, 121.4, 24.3, 22.4, 47.1, -2.9]])

print("Taller listo.")
'''

P = [md(r'''
# P7.2 · Coger

**Etapa 7, coge y deja. Cuaderno de práctica.** Va después de C7.1.

## Qué vas a hacer hoy

Coge un bolígrafo. Ahora, un bote de tomate. ¿Te has fijado en tu mano? Se ha puesto a la medida de cada uno **antes de tocarlo**. Lo ha hecho el ojo.

En 1984, Marc Jeannerod filmó a personas alcanzando objetos y midió cuánto separaban los dedos. Siempre abrían un poco más de lo que medía el objeto, y siempre a mitad de camino. La mano no espera a llegar para enterarse.

Hoy la tuya va a hacer lo mismo:

1. **Medirá** el cilindro con su ojo.
2. Aprenderá a coger tres tamaños, probando.
3. De esos tres sacará los de en medio, y verás cuándo se puede y cuándo no.
4. Y lo hará todo seguido: mirar, prepararse, llegar, cerrar y levantar.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Cómo entra la mano sin tocar nada?", "Eligiendo el lado, y arrancando y frenando poco a poco (P7.1)."),
    ("Dos cosas del mismo tamaño, una más lejos. ¿Cómo las ve el ojo?", "La lejana, más pequeña, en proporción a la distancia (P2.4)."),
    ("¿Qué hace la nube que se encoge?", "Probar muchas posturas y quedarse con las mejores (P6.1)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + MUNECA + MESAS + COGER + EXTRA, True), md(r'''
## 2. Medir mirando

La mano se para a 12 centímetros y mira. ¿Cuánto mide de ancho lo azul? En la foto, unos cuantos píxeles. Para pasarlo a milímetros hace falta saber **a qué distancia** está. Y eso lo sabe: conoce el sitio del vaso y el de su propio ojo.

$$\text{ancho de verdad} = \frac{\text{píxeles} \cdot \text{distancia}}{\text{foco}}$$

El foco es el número de la cámara de P2.4: 312 en la nuestra.
'''), *turno('''
Escríbelo: `pixeles * distancia / foco`.
''', '''def ancho_de_verdad(pixeles, distancia, foco):
    return ...

comprueba(limpio(respuesta_de(ancho_de_verdad, 50.0, 300.0, 300.0)), 50.0)
listo_1 = hecho(ancho_de_verdad, 50.0, 300.0, 300.0)
if listo_1:
    fotos = {}
    for n, diametro in list(enumerate(CILINDROS))[::2]:
        mesas = mesa_con(np.array([n]))
        imagen = mesas.mirar(0, "ojo")
        pixeles, distancia, foco = medir_en_la_foto(imagen)
        visto = ancho_de_verdad(pixeles, distancia, foco)
        fotos[f"{diametro} mm"] = imagen
        print(f"Mide {diametro} mm. En la foto, {round(pixeles)} píxeles. Su ojo dice {con_coma(visto)} mm")
    mediapy.show_images(fotos, width=230)''', [
    '''    return pixeles * distancia / foco'''],
    "`pixeles * distancia / foco`.",
    "Se pasa siempre un poco, entre 2 y 7 milímetros. La cuenta supone que todo el cilindro está a la misma distancia, y la parte de arriba está más cerca del ojo. ¿Es grave? Depende de lo fina que tenga que ser la mano. Lo verás en el apartado 7.",
    titulo="De píxeles a milímetros"), md('''
## 3. La nota

Un intento es: ponerse detrás del cilindro, cerrar los dedos, subir 12 centímetros y aguantar medio segundo. ¿Qué es hacerlo bien? Que **suba**, y que no se **incline**: pronto llevará agua.

Preparando este cuaderno, la nota era esa: dos premios. La mano practicó y sacó sobresaliente. Mira lo que había aprendido.
'''), code('''if listo_1:
    sube, inclinado, mesas = coger(VIEJAS, [0, 4, 8], 0)
    for n, diametro in enumerate([30, 50, 70]):
        print(f"{diametro} mm: sube {round(sube[n])} mm y se inclina {con_coma(inclinado[n])} grados. Las yemas notan:", ", ".join(f"{dedo}, {con_coma(f)} N" for dedo, f in zip(DEDOS, notan(mesas)[n])))
    mediapy.show_images({f"{d} mm": de_cerca(mesas, n, 4 * n) for n, d in enumerate([30, 50, 70])}, width=300)'''), md('''
Los tres suben, y rectos. Pero mira el de 30. Está encajado entre los **nudillos** y la palma, como quien agarra un martillo, y tres de las cuatro yemas marcan cero.

¿Está mal? Según la nota, no: nadie le había pedido otra cosa (P5.10). Pero la piel de esta mano está en las yemas. Tiene el cilindro cogido y casi **no lo nota**. El día que resbale, no se va a enterar. Hace falta un tercer premio.
'''), *turno('''
Tres premios, multiplicados (C6.7):

- lo que sube, de 0 a 1: `np.clip(sube / 120, 0, 1)`;
- lo derecho que va: `np.exp(-inclinado / 20)`, que vale 1 si no se inclina nada;
- cuántas yemas tocan el cilindro. `yemas` va de 0 a 1, y el premio es `(0.4 + 0.6 * yemas)`: sin yemas, algo vale; con las cuatro, todo.

Escribe el producto de los tres.
''', '''def nota(sube, inclinado, yemas):
    return ...

prueba = np.array([120.0, 120.0, 0.0]), np.array([0.0, 0.0, 0.0]), np.array([1.0, 0.0, 1.0])
comprueba(numeros(respuesta_de(nota, *prueba)) if hecho(nota, *prueba) else Ellipsis, [1.0, 0.4, 0.0])
listo_2 = listo_1 and hecho(nota, *prueba)
if listo_2:
    print("La nota nueva de las tres cogidas de arriba:", ", ".join(con_coma(x, 2) for x in nota(sube, inclinado, cuantas_lo_tocan(mesas))))''', [
    '''    return np.clip(sube / 120, 0, 1) * np.exp(-inclinado / 20) * (0.4 + 0.6 * yemas)'''],
    "`np.clip(sube / 120, 0, 1) * np.exp(-inclinado / 20) * (0.4 + 0.6 * yemas)`.",
    "La de 30, que tenía un sobresaliente, ahora tiene un suspenso. Y nos volvió a engañar una vez más. La primera versión de este premio contaba las yemas que notan **algo**. ¿Adivinas qué hizo? El índice y el pulgar se pellizcaban el uno al otro, por encima del cilindro, y cobraban. Por eso ahora solo cuentan las que tocan **el cilindro**. Una nota se escribe así: miras qué ha aprendido, te sorprendes, y la corriges.",
    titulo="Que lo toquen las yemas"), md('''
## 4. Tres tamaños, tres nubes

Una postura son 17 números: 16 motores, y cuánto se acerca la palma antes de cerrar. Lanzamos **tres** nubes a la vez, una por tamaño: 30, 50 y 70 milímetros. Tarda unos tres minutos.
'''), code('''def aprender_a_coger(semilla, vueltas=12, manos=48):
    """Tres nubes, una por tamaño. Devuelve tres posturas de 17 números, y cuántas cogían en cada vuelta."""
    azar, cuales, historia = np.random.default_rng(semilla), np.repeat([0, 4, 8], manos), []
    centros = [PUNO_DE_LADO.copy() for tamano in range(3)]
    anchos = [np.array([20, 6, 20, 20] * 3 + [25] * 4 + [8], float) for tamano in range(3)]
    for vuelta in range(vueltas):
        pruebas = np.concatenate([centros[n] + anchos[n] * azar.normal(size=(manos, 17)) for n in range(3)])
        sube, inclinado, mesas = coger(pruebas, cuales, 1000 * semilla + vuelta)
        notas = nota(sube, inclinado, cuantas_lo_tocan(mesas))
        for n in range(3):
            suyas = slice(n * manos, (n + 1) * manos)
            mejores = pruebas[suyas][np.argsort(-notas[suyas])[:manos // 6]]
            centros[n] = 0.3 * centros[n] + 0.7 * mejores.mean(axis=0)
            anchos[n] = np.maximum(0.3 * anchos[n] + 0.7 * mejores.std(axis=0), 2)
        historia.append([100 * bien_cogido(sube, inclinado)[n * manos:(n + 1) * manos].mean() for n in range(3)])
    return np.array(centros), np.array(historia)

if listo_2:
    empieza = time.time()
    posturas, historia = aprender_a_coger(1)
    print(f"{len(historia) * 144} intentos en {round(time.time() - empieza)} segundos")
    plt.figure(figsize=(7, 3))
    for n, color in enumerate([ROJO, AZUL, VERDE]):
        plt.plot(range(1, len(historia) + 1), historia[:, n], "o-", color=color, label=f"{CILINDROS[4 * n]} mm")
    plt.xlabel("vuelta")
    plt.ylabel("de cada 100, los coge")
    plt.legend()
    plt.show()
    cuales = np.repeat([0, 4, 8], 40)
    sube, inclinado, mesas = coger(posturas[cuales // 4], cuales, 72)
    print("Cada tamaño con la suya:", ", ".join(f"{CILINDROS[n]} mm, {round(100 * bien_cogido(sube, inclinado)[cuales == n].mean())} de 100" for n in [0, 4, 8]))
    for n in [0, 4, 8]:
        print(f"   {CILINDROS[n]} mm. Notan:", ", ".join(f"{dedo}, {con_coma(f)} N" for dedo, f in zip(DEDOS, np.median(notan(mesas)[cuales == n], axis=0))))
    mediapy.show_images({f"{CILINDROS[n]} mm": de_cerca(mesas, int(np.flatnonzero(cuales == n)[0]), n) for n in [0, 4, 8]}, width=300)'''), md('''
La roja empieza la última. El de 30 es el más difícil: es fino, y los dedos se cruzan antes de tocarlo. A las seis vueltas, los tres están casi en 100.

Mira ahora las yemas. Con el de 50 y el de 70, tres o cuatro lo tocan. Con el de 30, solo dos: no caben más. La mano ha encontrado, en unos tres minutos, tres gestos que nadie le ha enseñado.

**Buen sitio para parar.**
'''), md('''
## 5. Los de en medio

¿Y uno de 40? No lo ha visto nunca. Pero sabe coger uno de 30 y uno de 50, y el de 40 está **a medio camino**. ¿Estará su postura a medio camino también? Vamos a apostar por eso, y a comprobarlo.
'''), *turno('''
`parte` va de 0 a 1: con 0 sale `una`; con 1, `otra`; y con 0,5, justo la mitad de cada. Escríbelo: `(1 - parte) * una + parte * otra`.
''', '''def mezclar(una, otra, parte):
    return ...

prueba = np.array([10.0, 5.0]), np.array([20.0, 5.0]), 0.25
comprueba(numeros(respuesta_de(mezclar, *prueba)) if hecho(mezclar, *prueba) else Ellipsis, [12.5, 5.0])
listo_3 = listo_2 and hecho(mezclar, *prueba)

def postura_para(diametro, posturas):
    """Busca entre qué dos tamaños conocidos cae, y mezcla sus posturas."""
    diametro = np.clip(diametro, 30, 70)
    n = min(int((diametro - 30) // 20), 1)
    return mezclar(posturas[n], posturas[n + 1], (diametro - 30 - 20 * n) / 20)

def examinar(como, semilla):
    """Coge 24 veces cada tamaño, con la postura que diga `como(diametro)`. Escribe cuántas de cada 100."""
    cuales = np.repeat(range(9), 24)
    sube, inclinado, _ = coger(np.array([como(CILINDROS[n]) for n in cuales]), cuales, semilla)
    return "".join(f"{round(100 * bien_cogido(sube, inclinado)[cuales == n].mean()):>7}" for n in range(9))

if listo_3:
    print("de cada 100, coge…     " + "".join(f"{d:>4} mm" for d in CILINDROS))
    print("   las viejas, a medias" + examinar(lambda d: postura_para(d, VIEJAS), 73))
    print("   las nuevas, a medias" + examinar(lambda d: postura_para(d, posturas), 73))''', [
    '''    return (1 - parte) * una + parte * otra'''],
    "`(1 - parte) * una + parte * otra`.",
    "¡Vaya! Las viejas cogían bien el de 30, el de 35 y el de 50. Y el de 40 y el de 45, que están **en medio**, ni una sola vez. Con las nuevas no pasa.",
    titulo="A medio camino"), md('''
¿Cómo puede ser que dos posturas buenas den una mala? Piensa en rodear una farola. Por la izquierda se puede. Por la derecha, también. La **media** de las dos te estampa contra la farola.

Las viejas eran dos gestos **distintos**: el de 30, con los nudillos; el de 50, con las yemas. A medio camino no hay ningún gesto. Las nuevas son el **mismo** gesto, más abierto o más cerrado, porque a las tres les hemos pedido las yemas. Entrenamos cuatro veces con cada nota, para no fiarnos de una sola. Con la vieja, dos de los cuatro entrenamientos dejaban un agujero en medio. Con la nueva, ninguno.

> **Para recordar:** la media de dos soluciones buenas no siempre es una solución.
'''), md('''
## 6. Lo que ve la mano

Hasta aquí, el diámetro se lo hemos dicho nosotros. Ahora, todo seguido y sola: mira, mide, prepara la mano, llega, cierra y levanta.
'''), *turno('''
Une las dos piezas. Primero mide lo que ve, con `ancho_de_verdad(pixeles, distancia, foco)`, y con eso pide la postura: `postura_para(ancho_de_verdad(pixeles, distancia, foco), posturas)`.
''', '''def mirar_y_preparar(imagen, posturas):
    pixeles, distancia, foco = medir_en_la_foto(imagen)
    return ...

if listo_3:
    prueba = mesa_con(np.array([4])).mirar(0, "ojo"), posturas
    listo = hecho(mirar_y_preparar, *prueba)
    comprueba(len(respuesta_de(mirar_y_preparar, *prueba)) if listo else Ellipsis, 17)
else:
    listo = False
    print("Antes, los apartados 2 a 5")
if listo:
    def a_ojo(cuales, semilla):
        """Cada mano mira su cilindro y se prepara. Después, todas a la vez, lo cogen. Nadie les dice el diámetro."""
        mesas = mesa_con(cuales, semilla)
        fotos = [mesas.mirar(n, "ojo") for n in range(len(cuales))]
        medidos = np.array([ancho_de_verdad(*medir_en_la_foto(foto)) for foto in fotos])
        return coger(np.array([mirar_y_preparar(foto, posturas) for foto in fotos]), cuales, semilla, creidos=medidos)
    cuales = np.repeat(range(9), 24)
    sube, inclinado, mesas = a_ojo(cuales, 74)
    print("Mirando ella, de cada 100 coge:", ", ".join(f"{CILINDROS[n]} mm, {round(100 * bien_cogido(sube, inclinado)[cuales == n].mean())}" for n in range(9)))''', [
    '''    return postura_para(ancho_de_verdad(pixeles, distancia, foco), posturas)'''],
    "`postura_para(ancho_de_verdad(pixeles, distancia, foco), posturas)`.",
    "Las 216 cogidas, bien, con nueve tamaños y sin que nadie le diga ninguno. Y eso que su ojo mide de más, entre 2 y 7 milímetros. No le hace falta más puntería: los dedos cierran hasta que tocan, y perdonan ese error. **Mirar para prepararse, tocar para rematar.** Tú haces lo mismo.",
    titulo="Mirar y prepararse"), md('''
## 7. La mente del robot

Son tres posturas de 17 números. ¿Cuánto le importa acertar con el tamaño? Vamos a **engañarla**: le decimos que el cilindro mide una cosa, y le ponemos otro.
'''), code('''if listo:
    creidos, cuales = np.repeat([30, 40, 50, 60, 70], 36), np.tile(np.repeat([0, 4, 8], 12), 5)
    sube, inclinado, _ = coger(np.array([postura_para(c, posturas) for c in creidos]), cuales, 75, creidos=creidos)
    bien = bien_cogido(sube, inclinado)
    print("cree que mide…    " + "".join(f"{c:>6} mm" for c in [30, 40, 50, 60, 70]) + "     (de cada 100, coge)")
    for n in [0, 4, 8]:
        print(f"   y mide {CILINDROS[n]} mm  " + "".join(f"{round(100 * bien[(cuales == n) & (creidos == c)].mean()):>9}" for c in [30, 40, 50, 60, 70]))
    cambia = (posturas[2] - posturas[0])[:16]
    motores = [f"{dedo} {n}" for dedo in ["índice", "corazón", "anular", "pulgar"] for n in range(1, 5)]
    plt.figure(figsize=(9, 2.8))
    plt.bar(range(16), cambia, color=[["#d42020", "#0f8a5f", "#8e3bd0", "#c08a00"][n // 4] for n in range(16)])
    plt.xticks(range(16), motores, rotation=60, ha="right", fontsize=8)
    plt.ylabel("grados, de 30 a 70 mm")
    plt.show()'''), md('''
No le importa igual hacia los dos lados. Si cree que es **más fino** de lo que es, no pasa nada: cierra de más, los dedos topan antes y aprietan. Si cree que uno de 30 mide 60 o 70, se le escapa: la mano se queda a medio cerrar, o demasiado lejos, y no llega.

O sea, que ante la duda le conviene pensar «es fino». No lo sabe, porque no sabe que tiene dudas. En 7.8 aprenderá a tenerlas.

Las barras son lo que cambia cada motor entre el cilindro fino y el grueso. Si abrir la mano fuera una sola orden, irían todas hacia el mismo lado. No es así: el corazón cierra 57 grados **más** con el grueso, y el anular, 59 **menos**. No es la misma cogida más abierta. Es otra cogida. Por eso era tan delicado mezclarlas, y por eso el tercer premio importaba tanto.
'''), md('''
## 8. Dónde está el aprendizaje

En dos sitios. Las tres posturas las ha encontrado **probando**: nadie le ha dicho cómo se coge un cilindro. Lo de en medio lo saca **mezclando** esas tres, y eso solo vale porque las tres son el mismo gesto. Lo primero cuesta más de mil intentos. Lo segundo, ninguno, y le abre todos los tamaños de en medio.

**Con una persona.** Un bebé de nueve meses ya abre la mano a la medida de lo que va a coger. Con cinco, todavía no: llega con la mano abierta de cualquier manera, y la arregla al tocar.

**Dónde falla la comparación.** Tu mano corrige mientras cierra, con el tacto. La nuestra cierra a ciegas hasta el final. Eso cambia en 7.3.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Medir con el ojo y la distancia | En 7.6 |
| Sacar lo que no has visto de lo que sí | En 7.7, con una red |
| Coger, subir y aguantar | En todo lo que queda de curso |
'''), md('''
## 9. Hito 7.2

**9 de cada 10 con cada tamaño, en 200 pruebas.** Mirando ella: nadie le dice el diámetro. Y dos tamaños más, que no ha practicado, con los que tiene que llegar a 8 de cada 10.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 6")
    fallos = 1
else:
    cuales = np.concatenate([np.repeat([0, 4, 8], 200), np.repeat([2, 6], 50)])
    coge = np.zeros(len(cuales), bool)
    for a in range(0, len(cuales), 100):
        tanda = cuales[a:a + 100]
        sube, inclinado, _ = a_ojo(tanda, 7200 + a)
        coge[a:a + 100] = bien_cogido(sube, inclinado)
    for n, pide in [(0, 0.9), (4, 0.9), (8, 0.9), (2, 0.8), (6, 0.8)]:
        acierta = coge[cuales == n].mean()
        print(f"{CILINDROS[n]} mm: coge {round(100 * acierta)} de cada 100 (hacen falta {round(100 * pide)})", "" if acierta >= pide else "  ← mal")
        fallos = fallos + (acierta < pide)

if fallos == 0:
    print("HITO 7.2 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.repeat([0, 4, 8], 40)` | Cuarenta ceros, cuarenta cuatros y cuarenta ochos: qué cilindro de la lista le toca a cada mesa |
| `slice(n * manos, (n + 1) * manos)` | El trozo de la tabla que es de ese tamaño |
| `(diametro - 30) // 20` | La división sin decimales: 0 si está entre 30 y 50, y 1 si está entre 50 y 70 |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `mesa_con(cuales, semilla)` | Una mesa por cilindro, con la mano a 12 cm. El cilindro no está justo donde ella cree: hasta 5 mm de error |
| `coger(posturas, cuales, semilla)` | El intento entero. Devuelve cuánto ha subido cada cilindro y cuánto se ha inclinado |
| `medir_en_la_foto(imagen)` | Ancho de lo azul en píxeles, distancia del ojo al cilindro y foco |
| `bien_cogido(sube, inclinado)` | Más de 10 cm arriba y menos de 10 grados torcido |
| `notan(mesas)` | Los newtons que nota cada yema, toque lo que toque |
| `cuantas_lo_tocan(mesas)` | De 0 a 1, qué parte de las cuatro yemas toca **el cilindro** |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Las tres nubes se quedan bajas | Repasa `nota`: ¿estás **multiplicando** los tres premios? |
| Con los de en medio falla | En `mezclar`, `parte` multiplica a `otra`, y lo que falta hasta 1, a `una` |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Preparar la mano (*preshaping*) | Ponerla a la medida del objeto antes de tocarlo |
| Interpolar | Sacar lo de en medio a partir de lo que sabes de los lados |
| Cogida de fuerza y cogida de precisión | Contra la palma, como un martillo; y con las yemas, como un lápiz |

**Sigue en C7.2**, el cuaderno de ciencia: las fases de una cogida, contadas por la piel.
''')]
