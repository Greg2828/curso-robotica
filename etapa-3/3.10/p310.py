"""El cuaderno P3.10: abrir la red del dedo con lesiones y sondas. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, GEOMETRIA, HECHO, PLANO, RECTAS, RED_ABIERTA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- T. Lo que usa este cuaderno ---
montar_ojo()
print("La mano balbucea con el índice...")
ordenes, yemas, medios, puntas = balbucear_con_huesos(500, np.random.default_rng(35))
ordenes_nuevas, yemas_nuevas, medios_nuevos, puntas_nuevas = balbucear_con_huesos(200, np.random.default_rng(1035))
MEDIA_X, DESV_X, MEDIA_Y, DESV_Y = ordenes.mean(axis=0), ordenes.std(axis=0), yemas.mean(axis=0), yemas.std(axis=0)
x, x_nuevas = (ordenes - MEDIA_X) / DESV_X, (ordenes_nuevas - MEDIA_X) / DESV_X
RED, AL_NACER = red_del_dedo(x, (yemas - MEDIA_Y) / DESV_Y)

def contestar(red, h):
    """La segunda mitad de la red: de lo que dicen las neuronas, al sitio de la yema en milímetros."""
    return (h @ red["V"].T + red["c"]) * DESV_Y + MEDIA_Y

print("Taller listo. Red entrenada: 16 neuronas y", sum(m.size for m in RED.values()), "mandos.")
'''

P = [md(r'''
# P3.10 · Abrir la cabeza

**Etapa 3, se reconoce. Cuaderno de práctica.** Va después de C3.9.

## Qué vas a hacer hoy

La red de P3.5 sabe dónde acabará la yema con menos de un milímetro de error. ¿**Cómo** lo sabe? ¿Tiene algo parecido a un dedo ahí dentro? ¿Sabe que existe una articulación? Nadie se lo ha dicho nunca: solo ha visto órdenes y yemas.

Vas a hacer con ella lo que los neurocientíficos hacen con un cerebro, con dos ventajas: no le duele, y puedes volver a dejarla como estaba.

- **Escuchar** a sus neuronas mientras el dedo se mueve.
- **Apagarlas** de una en una, y ver qué deja de saber. Se llama *lesión*.
- Ponerles una **sonda**: un aparatito que intenta leer, en lo que dicen las neuronas, algo que nadie le ha preguntado a la red.

Es una de las habilidades más valiosas que hay hoy en inteligencia artificial: saber qué está pensando de verdad un modelo, y no solo si acierta.

Hay cuatro «✏ Tu turno». Calcula hora y tres cuartos; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué hace una neurona de estas redes?", "Suma sus entradas por sus pesos, más el sesgo, y si sale negativo dice cero."),
    ("¿Por qué ver que dos cosas van juntas no basta para saber que una causa la otra?", "Puede haber una tercera detrás. Para saberlo hay que **intervenir** (C3.1)."),
    ("¿Cuáles son las dos líneas de los mínimos cuadrados con freno?", "`M = T.T @ T + freno * np.eye(n)`, y resolver `M @ mandos = T.T @ y`."),
]), md('''
## 1. Preparar el taller

El de siempre. Al final, la mano balbucea con el índice y entrena una red **estrecha**: solo 16 neuronas en medio, para poder mirarlas una a una.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + PLANO + GEOMETRIA + RED_ABIERTA + CORRECTOR + EXTRA, True), md('''
## 2. Escuchar a las neuronas

La red está abierta encima de la mesa. Son cuatro tablas de números:

| Tabla | Qué es | Tamaño |
|---|---|---|
| `RED["W"]` | Los pesos con que cada neurona escucha a los 4 motores | 16 × 4 |
| `RED["b"]` | Sus 16 sesgos | 16 |
| `RED["V"]` | Cuánto influye cada neurona en cada uno de los 3 números de salida | 3 × 16 |
| `RED["c"]` | Los 3 sesgos de la salida | 3 |

Lo que dice una neurona se llama su **activación**. Las de todas las neuronas, en todas las posturas, son una capa entera de C3.6.
'''), *turno('''
Calcula las activaciones. `x` tiene una postura por **fila**, así que la capa se escribe `x @ red["W"].T + red["b"]`. Después, el codo.
''', '''def activaciones(red, x):
    return ...

chica = {"W": np.array([[1.0, 0.0], [0.0, -1.0]]), "b": np.array([0.0, 0.5])}
comprueba(numeros(respuesta_de(activaciones, chica, np.array([[2.0, 3.0], [-1.0, 0.0]]))), [[2.0, 0.0], [0.0, 0.5]])
listo_1 = hecho(activaciones, chica, np.ones((2, 2)))
if listo_1:
    h, h_nuevas = activaciones(RED, x), activaciones(RED, x_nuevas)
    print("La red entera falla", con_coma(separacion(contestar(RED, h_nuevas), yemas_nuevas), 2), "mm en posturas nuevas")
    figura, cuadros = plt.subplots(1, 4, figsize=(14, 3), sharey=True)
    for m, cuadro in enumerate(cuadros):
        barrido = np.tile(np.array(RELAJADA[:4], float), (60, 1))
        barrido[:, m] = np.linspace(ordenes[:, m].min(), ordenes[:, m].max(), 60)
        cuadro.plot(barrido[:, m], activaciones(RED, (barrido - MEDIA_X) / DESV_X), linewidth=1.5)
        cuadro.set_xlabel(NOMBRES[m] + " (grados)")
    cuadros[0].set_ylabel("lo que dice cada neurona")
    plt.show()''', [
    '''    return np.maximum(x @ red["W"].T + red["b"], 0)'''],
    "`np.maximum(x @ red[\"W\"].T + red[\"b\"], 0)`.",
    "Dieciséis líneas, una por neurona. Unas suben, otras bajan, y muchas se despiertan a partir de cierto ángulo: son los codos. Ninguna dice «yema» ni «hueso». A simple vista **no se entiende nada**. Por eso hacen falta herramientas.",
    titulo="Lo que dice cada una"), md('''
## 3. Lesiones: apagar y ver qué falla

En el siglo XIX se descubrió que un golpe en cierta zona del cerebro quitaba el habla, y en otra, la vista. Así se empezó a saber para qué servía cada parte. Hagamos lo mismo.
'''), *turno('''
Apaga la neurona `n`: en una **copia** de las activaciones, su columna vale 0.
''', '''def apagar(h, n):
    lesionada = h.copy()
    ...
    return lesionada

prueba = np.ones((2, 3))
comprueba(numeros(respuesta_de(apagar, prueba, 1)), [[1.0, 0.0, 1.0], [1.0, 0.0, 1.0]])
listo_2 = listo_1 and bool(apagar(prueba, 1)[0, 1] == 0)
if listo_2:
    sana = separacion(contestar(RED, h_nuevas), yemas_nuevas)
    lesiones = np.array([separacion(contestar(RED, apagar(h_nuevas, n)), yemas_nuevas) for n in range(16)])
    figura, cuadros = plt.subplots(1, 2, figsize=(13, 3.6), gridspec_kw={"width_ratios": [2, 1]})
    cuadros[0].bar(range(16), lesiones, color=[ROJO if e > 10 else AZUL for e in lesiones])
    cuadros[0].axhline(sana, color=GRIS, linestyle=":", label="con todas encendidas")
    cuadros[0].set_xticks(range(16))
    cuadros[0].set_xlabel("la neurona apagada")
    cuadros[0].set_ylabel("error (mm)")
    cuadros[0].legend()
    tope = np.abs(RED["W"]).max()
    cuadros[1].imshow(RED["W"].T, cmap="RdBu", vmin=-tope, vmax=tope, aspect="auto")
    cuadros[1].set_yticks(range(4), ["nudillo", "lado", "medio", "punta"])
    cuadros[1].set_xlabel("a qué motor escucha cada neurona")
    cuadros[1].grid(False)
    plt.show()
    cojeras = np.array([np.abs(contestar(RED, apagar(h_nuevas, n)) - yemas_nuevas).mean(axis=0) for n in range(16)])
    for titulo, cual in [("la que más se nota", lesiones.argmax()), ("la que menos", lesiones.argmin()), ("la que más se nota de lado", cojeras[:, 1].argmax())]:
        escucha = NOMBRES[int(np.abs(RED["W"][cual]).argmax())]
        print(f"{titulo:<27} es la {cual:>2}: sin ella falla {con_coma(cojeras[cual, 0]):>4} mm hacia delante, {con_coma(cojeras[cual, 1]):>4} de lado y {con_coma(cojeras[cual, 2]):>4} hacia arriba | escuchaba sobre todo al {escucha}")''', [
    '''    lesionada[:, n] = 0'''],
    "`lesionada[:, n] = 0`. Los dos puntos quieren decir «en todas las filas».",
    "No son todas iguales. Unas pocas son **imprescindibles**, y otras casi ni se notan. Y lo que se pierde cuadra con lo que cada una escuchaba.",
    titulo="Una lesión"), md('''
Mira la última línea. Hay neuronas que escuchan al motor de lado, y al faltar es **de lado** donde más se nota. Las otras, las que escuchan a los tres motores que doblan el dedo, se notan hacia delante y hacia arriba, que es hacia donde esos motores llevan la yema.

⚠️ Cuidado con sacar demasiado. Que al quitar una pieza algo falle no quiere decir que esa pieza lo hiciera ella sola. Si quitas una bujía, el coche no anda, y la bujía no es la que anda.
'''), md('''
> **Para recordar:** una lesión dice qué hace falta. No dice cómo se hace.

## 4. Una sonda: preguntarle por el hueso

La gran pregunta. Antes de la yema está la articulación de la **punta**. La red no la ha visto jamás, y nadie le ha hablado de ella. ¿Sabrá, aun así, dónde está?

No se le puede preguntar. Pero podemos escuchar a sus 16 neuronas e intentar **leerlo**. Una sonda es lo más simple del mundo: una mezcla de las 16 activaciones, con sus pesos, más un número fijo. Los pesos se buscan con mínimos cuadrados, y la red **no se toca**.
'''), *turno('''
Pon la sonda. `T` ya son las activaciones con una columna de unos al final. Resuelve los mínimos cuadrados con un freno muy pequeño: `np.linalg.solve(T.T @ T + freno * np.eye(n), T.T @ sitios)`.
''', '''con_unos = lambda h: np.column_stack([h, np.ones(len(h))])

def poner_sonda(h, sitios, freno=0.01):
    """Devuelve los pesos de la sonda que mejor lee 'sitios' en las activaciones h."""
    T, n = con_unos(h), h.shape[1] + 1
    return ...

leer = lambda sonda, h: con_unos(h) @ sonda
de_prueba = respuesta_de(poner_sonda, np.array([[0.0], [1.0], [2.0]]), np.array([[1.0], [3.0], [5.0]]), 1e-9)
comprueba(numeros(de_prueba) if hecho(poner_sonda, np.eye(3), np.eye(3)) else de_prueba, [[2.0], [1.0]])
listo_3 = listo_2 and hecho(poner_sonda, np.eye(3), np.eye(3))
if listo_3:
    sonda = poner_sonda(h, puntas)
    print("Leyendo sus neuronas, la articulación de la punta sale a", con_coma(separacion(leer(sonda, h_nuevas), puntas_nuevas), 2), "mm de donde está")
    print("Diciendo siempre la media, saldría a                    ", con_coma(separacion(np.tile(puntas.mean(axis=0), (200, 1)), puntas_nuevas), 2))''', [
    '''    return np.linalg.solve(T.T @ T + freno * np.eye(n), T.T @ sitios)'''],
    "`np.linalg.solve(T.T @ T + freno * np.eye(n), T.T @ sitios)`.",
    "Poco más de un milímetro. En una red a la que solo se le ha preguntado por la yema, está escrito **dónde queda la articulación anterior**.",
    titulo="Leer el pensamiento"), md('''
**Buen sitio para parar.**

## 5. No tan deprisa: los controles

Es un resultado precioso. Y justo por eso hay que intentar **romperlo**. Puede que no tenga mérito:

- ¿Y si la articulación se puede leer directamente en las **órdenes**, sin red ninguna?
- ¿Y si vale **cualquier** red, aunque no haya aprendido nada?
- ¿Y si la sonda es tan lista que encuentra lo que sea?

A cada duda, un **control**: hacer lo mismo quitando justo lo que crees que importa.
'''), code('''if listo_3:
    errores = {"leyendo las neuronas de la red": separacion(leer(sonda, h_nuevas), puntas_nuevas)}
    errores["leyendo las cuatro órdenes"] = separacion(leer(poner_sonda(x, puntas), x_nuevas), puntas_nuevas)
    errores["leyendo una red recién nacida"] = separacion(leer(poner_sonda(activaciones(AL_NACER, x), puntas), activaciones(AL_NACER, x_nuevas)), puntas_nuevas)
    barajadas = puntas[np.random.default_rng(0).permutation(500)]
    errores["con las respuestas barajadas"] = separacion(leer(poner_sonda(h, barajadas), h_nuevas), puntas_nuevas)
    for nombre, error in errores.items():
        print(f"{nombre:<34}{con_coma(error, 1):>6} mm")'''), *turno('''
¿Cuántas veces mejor es la sonda que el **mejor** de sus controles? Divide el más pequeño de los controles entre el error de la sonda.
''', '''def cuantas_veces_mejor(error, controles):
    return ...

comprueba(limpio(cuantas_veces_mejor(2.0, [8.0, 6.0, 30.0])), 3.0)
listo = listo_3 and hecho(cuantas_veces_mejor, 2.0, [8.0, 6.0])
if listo:
    print("La sonda es", con_coma(cuantas_veces_mejor(errores["leyendo las neuronas de la red"], list(errores.values())[1:])), "veces mejor que el mejor control")''', [
    '''    return min(controles) / error'''],
    "`min(controles) / error`.",
    "Fíjate en el control de las órdenes: ya acierta con unos 5 milímetros **sin red**. Quien presumiera de *«leo la articulación con 5 mm de error»* no habría descubierto nada. El mérito no es el número: es la **diferencia con los controles**.",
    titulo="Contra el mejor control"), md('''
Aguanta. Al aprender dónde acaba la yema, la red ha tenido que construir por el camino algo muy parecido a la articulación. **Nadie se lo pidió**: le hacía falta.

> **Para recordar:** un resultado bonito sin un control no es un resultado.
'''), md('''
## 6. Lo que ve la mano: el esqueleto que tiene en la cabeza

Ponemos otra sonda para la articulación del medio. El nudillo no se mueve de sitio. Con eso podemos dibujar, encima de la foto, **el dedo que hay dentro de la red**. Compáralo con los rayos X de P3.6: aquellos salían del plano del fabricante. Estos salen de una red que no ha visto un plano en su vida.
'''), code('''if listo:
    sonda_del_medio, nudillo = poner_sonda(h, medios), plano_del_fabricante("indice")["centros"][0]
    ponerse(RELAJADA)
    video = []
    for postura in posturas_al_azar(7, np.random.default_rng(10)):
        mandar(con_este_dedo("indice", postura[:4]))
        for _ in range(9):
            mujoco.mj_step(modelo, datos, nstep=20)
            piensa = activaciones(RED, ((np.array(sensores()[:4]) - MEDIA_X) / DESV_X)[None])
            video.append(rayos_x(foto(), [[nudillo, leer(sonda_del_medio, piensa)[0], leer(sonda, piensa)[0], contestar(RED, piensa)[0]]]))
    mediapy.show_video(video, fps=14, width=560)'''), md('''
## 7. ¿Lo sabe, o lo usa?

Una sonda dice que algo **se puede leer**. No dice que la red lo **use** para contestar. Es la diferencia de C3.1 entre ver que dos cosas van juntas y saber que una causa la otra. Y se resuelve igual: **interviniendo**.

Vamos a meterle una idea falsa. Cambiamos un poco sus activaciones, lo justo para que la sonda lea *«la articulación está 10 milímetros más allá»*. No tocamos nada más. Si la red usa esa idea como tú usas un hueso, la yema que contesta tendría que irse también:
'''), code('''if listo:
    acompana = np.linalg.lstsq(con_unos(puntas), yemas, rcond=None)[0]                 # en la vida real, cuánto se mueve la yema cuando la articulación se mueve
    for nombre, empujon in [("10 mm hacia delante", [10.0, 0, 0]), ("10 mm hacia arriba", [0, 0, 10.0])]:
        cambio = np.linalg.pinv(sonda[:-1].T) @ np.array(empujon)                      # el cambio más pequeño que engaña a la sonda
        contesta = contestar(RED, h_nuevas + cambio) - contestar(RED, h_nuevas)
        print(f"idea falsa, {nombre:<20}: la yema que contesta se va {numeros(contesta.mean(axis=0), 0)} mm | en la vida real se iría {numeros(np.array(empujon) @ acompana[:-1], 0)}")'''), md('''
**A medias.** Al empujar la idea hacia delante, la respuesta la sigue, y se queda en dos tercios de lo que tocaría. Al empujarla hacia arriba sube solo la tercera parte, y encima se va hacia atrás, que no venía a cuento.

La información de la articulación **está**, y se lee con mucha precisión. Pero la red no la usa como un hueso con su nombre y su sitio. La lleva repartida, mezclada con otras cosas, a su manera. Mirar dentro casi nunca da un «sí» o un «no» redondos. Desconfía de quien te lo venda así.
'''), md('''
## 8. La mente del robot

Hoy este apartado es todo el cuaderno. Las cinco preguntas, con lo que has medido:

**1. ¿Qué percibe y qué se le escapa?**
Las cuatro órdenes. No percibe ninguna articulación.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Más de lo que se le ha preguntado. Dentro está, con poco más de un milímetro de margen, dónde queda la articulación anterior a la yema, y también la del medio. Lo has **leído**, y ha aguantado los controles.

**3. ¿Cómo decide?**
Con 16 neuronas que se reparten el trabajo de forma muy desigual. Lo sabes porque has apagado cada una.

**4. ¿Qué ha cambiado dentro al aprender?**
Compara la red con la recién nacida: mismas piezas, y leyéndola se falla varias veces más. Lo que ha aparecido al aprender es **orden**: un mapa del dedo que antes no estaba.

**5. ¿Qué ayuda necesita ahora?**
Ella, ninguna. Quien la necesita eres tú: para fiarte de una red mucho más grande harán falta estas mismas herramientas, y mejores. Volverás a sacarlas en 4.6, 6.8 y 9.5.
'''), md('''
## 9. Dónde está el aprendizaje

Al principio del curso preguntábamos si un robot puede hacerse una idea de su cuerpo. Aquí tienes una respuesta con pruebas: **sí, si la necesita para predecir lo que le pasa**. Nadie le dio un hueso. Lo encontró porque el mundo está hecho así.

**Con un bebé.** Tampoco a él le explica nadie que tiene codo. En el cerebro de todos hay una zona donde está representado el cuerpo entero, dedo a dedo, y que cambia con la práctica: en quien toca el violín, la parte de los dedos de la mano izquierda ocupa más sitio.

**Dónde falla la comparación.** Aquí puedes ver las 16 neuronas a la vez, apagarlas y volver a encenderlas. En un cerebro hay 86.000 millones, y se mira por una rendija. Y no sabemos si esta red «siente» algo parecido a tener un dedo: no hay ninguna razón para pensarlo. Que haya un mapa no quiere decir que haya alguien mirándolo.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Sondas | En 4.6, para ver el mapa interior de vista y tacto |
| Lesiones | En 6.8: qué sentido usa la mano en cada instante |
| Controles | Siempre. En cualquier cosa que quieras creerte |
| Meter una idea falsa | En 9.5, para explicar por qué falla un modelo enorme |
'''), md('''
## 10. Hito 3.10

**Localizar dentro de la red la articulación anterior a la yema, con menos de 5 milímetros de error.** Y como ya sabes que 5 milímetros solos no prueban nada, además tiene que ser **el doble de buena** que el mejor control.

El hito balbucea otra vez, y usa tus funciones con **otra** red, nacida de otra semilla.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 5")
    fallos = 1
else:
    otra, otra_al_nacer = red_del_dedo(x, (yemas - MEDIA_Y) / DESV_Y, semilla=7)
    ordenes_examen, yemas_examen, _, puntas_examen = balbucear_con_huesos(100, np.random.default_rng(3100))
    x_examen = (ordenes_examen - MEDIA_X) / DESV_X
    nota = lambda entran, salen: separacion(leer(poner_sonda(entran, puntas), salen), puntas_examen)
    de_la_red = nota(activaciones(otra, x), activaciones(otra, x_examen))
    controles = [nota(x, x_examen), nota(activaciones(otra_al_nacer, x), activaciones(otra_al_nacer, x_examen))]
    print("En la red:", con_coma(de_la_red, 2), "mm | en las órdenes:", con_coma(controles[0], 2), "| en la red recién nacida:", con_coma(controles[1], 2))
    if not de_la_red < 5:
        print("  ← tiene que ser menos de 5")
        fallos = fallos + 1
    if not cuantas_veces_mejor(de_la_red, controles) > 2 or not min(controles) / de_la_red > 2:
        print("  ← tiene que ser, por lo menos, el doble de buena que el mejor control")
        fallos = fallos + 1

    h_examen = activaciones(otra, x_examen)
    entera = separacion(contestar(otra, h_examen), yemas_examen)
    con_lesion = [separacion(contestar(otra, apagar(h_examen, n)), yemas_examen) for n in range(16)]
    print("La red entera falla", con_coma(entera, 2), "mm. Su neurona más importante es la", int(np.argmax(con_lesion)), "y sin ella falla", con_coma(max(con_lesion)))
    if not (entera < 3 and max(con_lesion) > 3 * entera):
        print("  ← al apagar la más importante, el error tendría que dispararse")
        fallos = fallos + 1

if fallos == 0:
    print("HITO 3.10 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.argsort(-lesiones)[:4]` | Las posiciones de los cuatro mayores, de más a menos |
| `[None]` | Convierte una postura suelta en una tabla de una sola fila |
| `sonda[:-1]` | Todos los pesos menos el último, que es el número fijo |
| `np.linalg.pinv(...)` | La *pseudoinversa*: mínimos cuadrados en una sola palabra |
| `cmap="RdBu"` | Colores de rojo a azul: rojo, peso negativo; azul, positivo |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.7. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `balbucear_con_huesos(...)` | Como en P3.5, y además apunta dónde están dos articulaciones. La red **no** las ve |
| `red_del_dedo(...)` | Entrena la red y devuelve sus números sueltos, y los que tenía antes de aprender |
| `contestar(red, h)` | La segunda mitad de la red, para usarla con las activaciones que tú quieras |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Todas las lesiones dan lo mismo | `apagar` no cambia la copia, o devuelve la original |
| La red falla mucho desde el principio | Falta el codo, o la traspuesta de `W` |
| La sonda acierta con las respuestas barajadas | Se ha examinado con los mismos datos con que se puso |
| `Singular matrix` | El freno es cero, y alguna neurona no habla nunca |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Activación | Lo que dice una neurona en un momento dado |
| Lesión (*ablation*) | Apagar una pieza para ver qué se pierde |
| Sonda (*probe*) | Un lector sencillo que busca algo en las activaciones, sin tocar la red |
| Control | Repetir el experimento quitando lo que crees que importa |
| Interpretabilidad | La rama que estudia qué hay dentro de las redes |

**Sigue en C3.10**, el cuaderno de ciencia: la tabla de efectos que la red lleva escondida, y por qué con muchas neuronas las sondas engañan.
''')]
