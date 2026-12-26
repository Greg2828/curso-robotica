"""El cuaderno P3.2: predecir con una recta. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import HECHO, MEMORIA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- J. Lo que usa este cuaderno ---
ordenes, cuerpos, ojos, fotos_pequenas = leer_album()
montar_ojo()
lado, columna = ordenes[:, 1], ojos[:, 0, 0]          # el motor «índice lado», y la columna donde se vio la yema del índice

def raya(imagen, donde):
    """Una raya blanca de arriba abajo en esa columna de la foto."""
    copia, c = imagen.copy(), int(np.clip(round(float(donde)), 1, 478))
    copia[:, c - 1:c + 1] = 255
    return copia

def dibujar_recta(a, b, x, y, titulo="", nuevos=None):
    """La nube de recuerdos y, encima, la recta."""
    figura, cuadro = plt.subplots(figsize=(7.5, 3.8))
    nube(cuadro, x, y, titulo, AZUL, ("orden al motor «índice lado» (grados)", "columna de la yema"))
    if nuevos is not None:
        cuadro.plot(nuevos[0], nuevos[1], "o", color=ROJO, markersize=8, label="los que ha usado")
        cuadro.legend()
    extremos = np.array([-9, 9])
    cuadro.plot(extremos, a * extremos + b, color=ROJO, linewidth=2.5)
    cuadro.set_ylim(228, 276)
    plt.show()

def experiencia_nueva(postura):
    """Hace esa postura de verdad, ahora, y devuelve dónde ve las cuatro yemas."""
    ir_a(postura)
    return yemas_de(foto())

print("Taller listo. Hoy la mano adivina.")
'''

P = [md(r'''
# P3.2 · Dos mandos y una recta

**Etapa 3, se reconoce. Cuaderno de práctica.** Va después de C3.1.

## Qué vas a hacer hoy

En P2.5 la mano sabía hacer cosas porque **se acordaba** de 2.000 experiencias. Hoy vas a tirar el álbum a la basura y quedarte con **dos números**. Y seguirá acertando.

Dos números que, bien puestos, resumen dos mil recuerdos: eso es un **modelo**. Las inteligencias artificiales más famosas son lo mismo con cientos de miles de millones de números en vez de dos. No es una manera de hablar: la receta para ajustarlos es la que empieza hoy.

Al terminar:

- Tendrás la **máquina de aprender más pequeña que existe**, y la habrás ajustado tú, girando dos mandos.
- Sabrás medir **cuánto se equivoca**, sin engañarte.
- Verás el truco con el que se engaña todo el mundo: acertar en los datos que ya conoces.

Hay cinco «✏ Tu turno», cortos. Calcula unas dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué guarda el álbum de P2.5 de cada experiencia?", "Lo que ordenó, lo que sintió su cuerpo, dónde vio sus cuatro yemas, y la foto."),
    ("¿Qué quiere decir que dos cosas tengan una correlación de −0,95?", "Que cuando una sube, la otra baja, y casi en línea recta."),
    ("¿Qué es contar un valor «en desviaciones»?", "Restarle la media y dividir entre la desviación: cuánto se aparta de lo normal."),
]), md('''
## 1. Preparar el taller

El de siempre, y además abre tu álbum de P2.5. Si no lo encuentra, por ejemplo en Colab, la mano vuelve a balbucear y tarda un minuto más.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + MEMORIA + HECHO + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado

El índice se va a un lado y a otro. La **raya blanca** es una predicción: se dibuja **antes** de mirar la foto, solo con la orden que se va a dar. No hay álbum, ni geometría, ni cámara en la fórmula. Solo dos números.
'''), code('''ponerse(RELAJADA)
fotos = []
for t in range(48):
    postura = list(RELAJADA)
    postura[1] = 8 * np.sin(t / 6)
    prediccion = -1.7 * postura[1] + 252            # los dos números: -1,7 y 252
    mandar(postura)
    mujoco.mj_step(modelo, datos, nstep=40)
    fotos.append(raya(foto(), prediccion))
mediapy.show_video(fotos, fps=12, width=480)'''), md('''
**Qué acabas de ver.** La raya acompaña a la yema del índice. ¿De dónde salen −1,7 y 252? Hoy los encontrarás tú.
'''), md(r'''
## 3. Los dos mandos

Cada punto de esta nube es uno de tus 2.000 recuerdos: qué ordenaste al motor «índice lado» y en qué columna viste la yema.
'''), code('''figura, cuadro = plt.subplots(figsize=(7.5, 3.8))
nube(cuadro, lado, columna, "dos mil recuerdos", AZUL, ("orden al motor «índice lado» (grados)", "columna de la yema"))
cuadro.set_ylim(228, 276)
plt.show()'''), md(r'''
Los puntos bajan de izquierda a derecha, casi en fila. Una **recta** los resumiría bien. Y una recta tiene dos mandos, que ya conoces de C0.5:

$$\text{predicción} = a \cdot \text{orden} + b$$

- El mando $a$ la **inclina**: cuántas columnas se mueve la yema por cada grado.
- El mando $b$ la **sube o la baja**: en qué columna está la yema con la orden 0.

En el oficio, a los mandos se les llama **parámetros**.
'''), *turno('''
Escribe el modelo: recibe una orden (o muchas) y los dos mandos, y devuelve la columna que predice.
''', '''def recta(x, a, b):
    return ...

comprueba(limpio(recta(np.array([0, 1, 2]), 10, 5)), [5, 15, 25])''', [
    '''    return a * x + b'''],
    "`a * x + b`.",
    "Como `x` puede ser una tabla entera, las 2.000 predicciones salen de golpe.",
    titulo="El modelo"), md('''
Ahora, a mano. **Gira los mandos** hasta que la recta pase por el medio de la nube. No hay prisa: prueba, mira el dibujo y corrige. Vale cualquier pareja que quede razonablemente bien.
'''), *turno('''
Pistas para empezar: con la orden 0, ¿por qué columna anda la nube? Ese es `b`. Y de la orden −8 a la 8, ¿cuántas columnas baja? Divídelas entre 16 y ponle un signo menos: ese es `a`.
''', '''mi_a = ...
mi_b = ...

if mi_a is not ... and hecho(recta, 1, 2, 3):
    dibujar_recta(mi_a, mi_b, lado, columna, f"a = {con_coma(mi_a)}, b = {con_coma(mi_b)}")
    lejos = np.abs(recta(lado, mi_a, mi_b) - columna).mean()
    print("¿Pasa por el medio?")
    comprueba(bool(lejos < 3), True)
else:
    print("✏ Todavía no: pon dos números")''', [
    '''mi_a = -1.5''',
    '''mi_b = 251'''],
    "La nube pasa por la columna 252, más o menos, con la orden 0. Y va de unas 265 a la izquierda a unas 238 a la derecha: 27 columnas en 16 grados.",
    "Acabas de hacer, a ojo, lo que hace una máquina al aprender: **mover los mandos hasta que las predicciones se parezcan a la realidad**. No hay más misterio. Lo que falta es que no haga falta tu ojo.",
    titulo="Gira los mandos"), md('''
> **Para recordar:** un modelo es una fórmula con mandos. Aprender es girar los mandos.
'''), md('''
## 4. ¿Cuánto se equivoca?

Para que la máquina gire los mandos sola necesita saber si va a mejor o a peor. Necesita **una nota**.

La primera idea es la media de los fallos. Mira lo que pasa con una recta **desastrosa**, completamente plana:
'''), code('''# ⚠️ Una nota que no sirve
if hecho(recta, 1, 2, 3):
    fallos_de_la_plana = recta(lado, 0, columna.mean()) - columna
    print("Los cinco primeros fallos:", [con_coma(f) for f in fallos_de_la_plana[:5]])
    print("La media de los 2.000 fallos:", con_coma(fallos_de_la_plana.mean()))'''), md(r'''
**Cero.** Según esa nota, la recta plana es perfecta. Los fallos hacia la derecha se han tapado con los de la izquierda. Ya te pasó con la desviación en C2.5, y la solución es la misma: **elevar al cuadrado** antes de hacer la media, y la raíz al final.

$$\text{error típico} = \sqrt{\text{media de } (\text{predicción} - \text{verdad})^2}$$

Sale en píxeles, y se lee así: «suele fallar por unos tantos píxeles».
'''), *turno('''
Escríbelo. Es la desviación de C2.5, pero en vez de la media se resta la verdad.
''', '''def error_tipico(prediccion, verdad):
    return ...

comprueba(limpio(error_tipico(np.array([1.0, 5.0]), np.array([4.0, 1.0]))), 3.536)
if hecho(error_tipico, np.array([1.0]), np.array([2.0])) and hecho(recta, 1, 2, 3):
    print("La recta plana:", con_coma(error_tipico(recta(lado, 0, columna.mean()), columna)), "píxeles")
    if mi_a is not ...:
        print("La tuya, a ojo:", con_coma(error_tipico(recta(lado, mi_a, mi_b), columna)), "píxeles")''', [
    '''    return np.sqrt(((prediccion - verdad) ** 2).mean())'''],
    "`np.sqrt(((prediccion - verdad) ** 2).mean())`.",
    "La recta plana es importante: es lo que diría alguien que **no sabe nada** y contesta siempre la media. Es el rival mínimo. Un modelo que no le gana no ha aprendido nada, por mucho que impresione.",
    titulo="Una nota que sí sirve"), md('''
## 5. Que los mandos los gire la máquina

### 5.1. A lo bruto: probarlo todo

Un ordenador no se aburre. Puede probar **todas** las combinaciones de `a` y `b`, ponerles nota y quedarse con la mejor. Serán unas 2.500 rectas:
'''), code('''if hecho(error_tipico, np.array([1.0]), np.array([2.0])) and hecho(recta, 1, 2, 3):
    todas_a = np.arange(-4, 1.01, 0.1)
    todas_b = np.arange(228, 276.1, 1)
    notas = np.array([[error_tipico(recta(lado, a, b), columna) for a in todas_a] for b in todas_b])
    fila_mejor, columna_mejor = np.unravel_index(notas.argmin(), notas.shape)
    print("Rectas probadas:", notas.size)
    print("La mejor: a =", con_coma(todas_a[columna_mejor]), "y b =", con_coma(todas_b[fila_mejor]), "| error:", con_coma(notas.min(), 2), "píxeles")
    figura, cuadro = plt.subplots(figsize=(7, 4.6))
    mapa = cuadro.contourf(todas_a, todas_b, notas, levels=[0, 3, 4, 6, 8, 10, 13, 16, 20, 25, 30, 40], cmap="Blues_r")
    cuadro.plot(todas_a[columna_mejor], todas_b[fila_mejor], "o", color=ROJO, markersize=10)
    if mi_a is not ...:
        cuadro.plot(mi_a, mi_b, "D", color="#c08a00", markersize=8)
    cuadro.set_xlabel("mando a")
    cuadro.set_ylabel("mando b")
    figura.colorbar(mapa, label="error típico (píxeles)")
    plt.show()'''), md('''
**Mira bien este dibujo, porque es el más importante de toda la etapa.** Cada sitio del mapa es **una recta distinta**. El color dice lo mal que lo hace: claro, mucho error; oscuro, poco. El punto rojo es la mejor; el rombo, la que pusiste tú.

Es un **paisaje**. Un valle, con un fondo. Aprender es **bajar al fondo del valle**.

### 5.2. El atajo

Probar 2.500 rectas es fácil con dos mandos. Con doce mandos, y 50 posiciones cada uno, serían más que los granos de arena que se calcula que hay en la Tierra: la maldición de C2.5. Hacen falta mejores ideas.

Para una recta hay una, y te vas a reír. En C3.1 contabas cada cosa **en desviaciones** de su media. Pues contada así, la mejor recta es simplemente:

> predicción (en desviaciones) = **correlación** × orden (en desviaciones)

Deshaciendo las desviaciones, los mandos quedan así:
'''), md(r'''
$$a = r \cdot \frac{\text{desviación de } y}{\text{desviación de } x} \qquad\qquad b = \text{media de } y - a \cdot \text{media de } x$$

Por qué es así lo verás en C3.2. Hoy lo usamos.
'''), *turno('''
`np.corrcoef(x, y)[0, 1]` es la correlación $r$, hecha por NumPy. Escribe los dos mandos.
''', '''def mejor_recta(x, y):
    r = np.corrcoef(x, y)[0, 1]
    a = ...
    b = ...
    return a, b

comprueba([n if n is ... else round(float(n), 3) for n in mejor_recta(np.array([0, 1, 2, 3]), np.array([5, 7, 9, 11]))], [2.0, 5.0])
if hecho(mejor_recta, np.array([0, 1]), np.array([5, 7])) and hecho(error_tipico, np.array([1.0]), np.array([2.0])) and hecho(recta, 1, 2, 3):
    a, b = mejor_recta(lado, columna)
    print("a =", con_coma(a, 2), "| b =", con_coma(b, 2), "| error:", con_coma(error_tipico(recta(lado, a, b), columna), 2), "píxeles")
    dibujar_recta(a, b, lado, columna, "la mejor recta posible")''', [
    '''    a = r * y.std() / x.std()''',
    '''    b = y.mean() - a * x.mean()'''],
    "`r * y.std() / x.std()` y `y.mean() - a * x.mean()`.",
    "Ahí están los dos números del principio. **Dos mil recuerdos, resumidos en dos números**, y la yema se predice con un error de unos dos píxeles y medio.",
    titulo="Los mandos, de golpe"), md('''
**Buen sitio para parar.**
'''), md('''
## 6. El examen de verdad

La recta falla 2,4 píxeles… **en los recuerdos con los que la hemos ajustado**. ¿Y en posturas que no ha visto nunca?

Parece una pregunta de quisquilloso. Vamos a ver si lo es. En vez de 2.000 recuerdos, le damos **dos**.
'''), code('''if hecho(mejor_recta, np.array([0, 1]), np.array([5, 7])) and hecho(error_tipico, np.array([1.0]), np.array([2.0])) and hecho(recta, 1, 2, 3):
    dos = [7, 402]
    a, b = mejor_recta(lado[dos], columna[dos])
    dibujar_recta(a, b, lado, columna, "aprendida con dos recuerdos", (lado[dos], columna[dos]))
    print("Error en los dos recuerdos que ha usado:", con_coma(error_tipico(recta(lado[dos], a, b), columna[dos]), 2), "píxeles")
    print("Error en los demás:                     ", con_coma(error_tipico(recta(lado, a, b), columna), 2), "píxeles")'''), md('''
**Un cero redondo.** Error perfecto, y una recta disparatada. Por dos puntos siempre pasa una recta, digan lo que digan. No ha aprendido cómo se mueve el dedo: se ha aprendido **dos casos de memoria**.

Por eso la nota que vale se pone con **casos nuevos**. Se hace así: antes de empezar se aparta una parte de los datos, se guarda en un cajón, y no se toca hasta el examen.

- Los de **entrenar**: con ellos se giran los mandos.
- Los de **probar**: solo sirven para poner la nota.
'''), *turno('''
Separa una tabla en dos: los primeros `cuantos`, para entrenar, y el resto, para probar.
''', '''def separar(tabla, cuantos):
    entrenar = ...
    probar = ...
    return entrenar, probar

comprueba([limpio(parte) for parte in separar(np.array([10, 20, 30, 40, 50]), 3)], [[10, 20, 30], [40, 50]])
if hecho(separar, np.array([1, 2, 3]), 1) and hecho(mejor_recta, np.array([0, 1]), np.array([5, 7])) and hecho(error_tipico, np.array([1.0]), np.array([2.0])) and hecho(recta, 1, 2, 3):
    lado_entrenar, lado_probar = separar(lado, 1500)
    columna_entrenar, columna_probar = separar(columna, 1500)
    cuantos = [2, 3, 5, 10, 20, 50, 200, 1500]
    en_los_suyos, en_nuevos = [], []
    for n in cuantos:
        suyos, nuevos = [], []
        for vez in range(200):                       # lo repite 200 veces con recuerdos distintos, y hace la media
            elegidos = np.random.default_rng(vez).choice(1500, n, replace=False)
            a, b = mejor_recta(lado_entrenar[elegidos], columna_entrenar[elegidos])
            suyos.append(error_tipico(recta(lado_entrenar[elegidos], a, b), columna_entrenar[elegidos]))
            nuevos.append(error_tipico(recta(lado_probar, a, b), columna_probar))
        en_los_suyos.append(np.median(suyos))
        en_nuevos.append(np.median(nuevos))
    plt.figure(figsize=(7.5, 3.6))
    plt.plot(cuantos, en_nuevos, "o-", color=ROJO, label="en casos nuevos")
    plt.plot(cuantos, en_los_suyos, "o-", color=AZUL, label="en los que ha usado")
    plt.xscale("log")
    plt.xticks(cuantos, cuantos)
    plt.xlabel("recuerdos para entrenar")
    plt.ylabel("error típico (píxeles)")
    plt.legend()
    plt.show()''', [
    '''    entrenar = tabla[:cuantos]''',
    '''    probar = tabla[cuantos:]'''],
    "`tabla[:cuantos]` y `tabla[cuantos:]`.",
    "Las dos curvas cuentan la historia entera del aprendizaje. Con pocos datos, el modelo **cree** que es buenísimo (azul) y es malo (rojo). Con muchos, las dos se juntan: lo que cree y lo que es **coinciden**. Guarda esta gráfica en la cabeza: en 3.5 volverá, y mucho más seria.",
    titulo="Un cajón cerrado con llave"), md('''
> **Para recordar:** la nota que cuenta es la de los casos que no ha visto. La otra solo mide la memoria.
'''), md('''
## 7. Lo que ve la mano: lo que una recta no puede saber

La columna sale muy bien. ¿Y la **fila**? ¿Y los otros dedos? Para cada yema, probamos los cuatro motores de su dedo y nos quedamos con el que mejor la predice:
'''), code('''if hecho(separar, np.array([1, 2, 3]), 1) and hecho(mejor_recta, np.array([0, 1]), np.array([5, 7])) and hecho(error_tipico, np.array([1.0]), np.array([2.0])) and hecho(recta, 1, 2, 3):
    print(f"{'yema':<18}{'el que mejor la predice':<26}{'la media falla':>15}{'la recta falla':>16}")
    for d, dedo in enumerate(["índice", "corazón", "anular", "pulgar"]):
        for c, que in enumerate(["columna", "fila"]):
            y, y_probar = separar(ojos[:, d, c], 1500)
            errores = []
            for m in range(4 * d, 4 * d + 4):
                x, x_probar = separar(ordenes[:, m], 1500)
                errores.append(error_tipico(recta(x_probar, *mejor_recta(x, y)), y_probar))
            mejor = int(np.argmin(errores))
            print(f"{dedo + ', ' + que:<18}{NOMBRES[4 * d + mejor]:<26}{con_coma(error_tipico(y.mean(), y_probar)):>15}{con_coma(min(errores)):>16}")'''), md('''
Le gana a la media en las ocho. Pero mira las **filas**: la recta falla unos 26 píxeles. No es que esté mal ajustada: es **la mejor posible**. Lo que pasa es que la altura de la yema depende de **tres motores a la vez**, y la recta solo mira uno. Los otros dos son, para ella, puro azar.

Se arregla en el tema siguiente: una recta con cuatro entradas.

**¿Y dónde falla la de la columna?** Pintamos de rojo los recuerdos en los que se equivoca más:
'''), code('''if hecho(mejor_recta, np.array([0, 1]), np.array([5, 7])) and hecho(recta, 1, 2, 3):
    a, b = mejor_recta(lado, columna)
    fallo = np.abs(recta(lado, a, b) - columna)
    peores = fallo > 5
    figura, cuadros = plt.subplots(1, 2, figsize=(11, 3.4))
    nube(cuadros[0], lado[~peores], columna[~peores], "columna según la orden", AZUL, ("índice lado (grados)", "columna"))
    nube(cuadros[0], lado[peores], columna[peores], "columna según la orden", ROJO, ("índice lado (grados)", "columna"))
    doblado = ordenes[:, 0] + ordenes[:, 2] + ordenes[:, 3]
    nube(cuadros[1], doblado, recta(lado, a, b) - columna, "el fallo, según lo doblado que está el dedo", AZUL, ("grados doblados, sumando los tres motores", "fallo (píxeles)"))
    plt.show()
    print("Recuerdos con más de 5 píxeles de fallo:", int(peores.sum()), "| dedo doblado, de media,", con_coma(doblado[peores].mean(), 0), "grados; en los demás,", con_coma(doblado[~peores].mean(), 0))'''), md('''
Los fallos **no son azar**: tienen forma. Dibujar los fallos es la mejor costumbre que puedes coger. Si parecen una nube sin forma, el modelo ya ha sacado todo lo que podía. Si se ve un dibujo, ahí hay algo que todavía **no sabe**.
'''), md('''
## 8. La mente del robot

Una mente de dos números. Le hacemos las cinco preguntas:
'''), code('''if hecho(mejor_recta, np.array([0, 1]), np.array([5, 7])) and hecho(error_tipico, np.array([1.0]), np.array([2.0])) and hecho(recta, 1, 2, 3):
    a, b = mejor_recta(lado, columna)
    # Prueba 1: ¿usa los demás motores?
    una, otra = list(RELAJADA), list(RELAJADA)
    otra[0], otra[2], otra[3] = 70, 60, 40
    print("Prueba 1. Dedo estirado y dedo doblado, con el mismo lado. Predice", con_coma(recta(una[1], a, b)), "y", con_coma(recta(otra[1], a, b)),
          "| ve", con_coma(experiencia_nueva(una)[0, 0]), "y", con_coma(experiencia_nueva(otra)[0, 0]))
    # Prueba 2: más allá de lo que ha vivido
    for grados in [8, 20, 40]:
        lejos = list(RELAJADA)
        lejos[1] = grados
        print(f"Prueba 2. Lado a {grados} grados. Predice {con_coma(recta(grados, a, b))} | ve {con_coma(experiencia_nueva(lejos)[0, 0])}")
    print("Prueba 3. Lado a 500 grados, que es imposible. Predice", con_coma(recta(500, a, b)))'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Una sola cosa: la orden de un motor. En la prueba 1, el dedo cambia por completo y ella predice lo mismo. No es que lo ignore: **no le ha llegado nunca**.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que cada grado mueve la yema 1,7 columnas, siempre igual, desde siempre y para siempre. En la prueba 2 acierta dentro de lo que ha vivido. Fuera, a 20 grados, se equivoca, y hay un motivo que no puede ni imaginar: el índice **ha chocado con el corazón** y no pasa de 15. En sus recuerdos no había choques (los tirábamos), así que para ella no existen. Es el aviso de C2.5, cumplido.

**3. ¿Cómo decide?**
Multiplica y suma. La prueba 3 es la más honrada de todas: le preguntas un disparate y contesta un disparate, **con la misma seguridad**. Una columna negativa no existe. Un modelo no sabe lo que no sabe.

**4. ¿Qué ha cambiado dentro al aprender?**
Dos números. Esto es nuevo: hasta ahora, aprender era llenar una memoria. Hoy ha sido **ajustar**. Ya no recuerda ninguna experiencia concreta. Ha olvidado todas, y ha aprendido de todas.

**5. ¿Qué ayuda necesita ahora?**
Más entradas, para la fila. Y una manera de ajustar que sirva también cuando no haya fórmula. Las dos cosas llegan en 3.3.
'''), md('''
## 9. Dónde está el aprendizaje

En P2.5, la mano que quería predecir necesitaba 2.000 filas y 8 megas. Esta necesita dos números, y además acierta **entre** los recuerdos: nunca vivió la orden 3,456, y no le importa. Resumir y generalizar son la misma cosa.

El precio es que ha tenido que **suponer** algo: que la relación es una recta. Donde lo es, gana. Donde no lo es, no hay recuerdos que la salven.

**Con un bebé.** Un bebé de unos meses alarga el brazo hacia un juguete que se mueve y lo intercepta: también predice. Nadie sabe con qué fórmula, y desde luego no guarda una lista de casos.

**Dónde falla la comparación.** El bebé duda. Si algo es raro, mira dos veces. Nuestra recta no distingue lo que sabe de lo que se inventa.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Entrenar con unos y probar con otros | En **todos** los modelos que hagas en tu vida |
| El rival que contesta siempre la media | En cada hito con una red: si no le gana, no ha aprendido |
| El paisaje del error | En 3.3, para bajarlo con los ojos cerrados |
| Calibrar un sensor con una recta | En 14.6, con el motor de verdad |
'''), md('''
## 10. Hito 3.2

**La recta predice mejor que la media, en casos nuevos.**

El hito usa tus funciones y pide:

1. Con 1.500 recuerdos para entrenar, ganarle a la media en las **ocho** coordenadas (cuatro yemas, columna y fila), con los 500 que no ha visto.
2. **En vivo**: la mano hace 40 posturas recién sorteadas, que no están en ningún álbum. La recta predice la columna del índice con menos de **la mitad** del error de la media.
'''), code('''fallos = 0
if not (hecho(separar, np.array([1, 2, 3]), 1) and hecho(mejor_recta, np.array([0, 1]), np.array([5, 7])) and hecho(error_tipico, np.array([1.0]), np.array([2.0])) and hecho(recta, 1, 2, 3)):
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 6")
    fallos = 1
else:
    def de_verdad(p, v):
        return float(np.sqrt(np.mean((np.asarray(p) - v) ** 2)))        # la nota la pone el hito, no tu función
    if abs(float(respuesta_de(error_tipico, np.array([3.0, 0.0]), np.array([0.0, 4.0]))) - 3.5355) > 0.01:
        print("error_tipico no da la nota correcta. Revisa el apartado 4")
        fallos = fallos + 1
    ganadas = 0
    for d in range(4):
        for c in range(2):
            y, y_probar = separar(ojos[:, d, c], 1500)
            if len(y) != 1500 or len(y_probar) != 500:
                continue
            notas_de_cada = []
            for m in range(4 * d, 4 * d + 4):
                x, x_probar = separar(ordenes[:, m], 1500)
                notas_de_cada.append(de_verdad(recta(x_probar, *mejor_recta(x, y)), y_probar))
            ganadas += min(notas_de_cada) < 0.9 * de_verdad(y.mean(), y_probar)
    print("Coordenadas en las que le gana a la media:", ganadas, "de 8")
    if ganadas < 8:
        fallos = fallos + 1

    a, b = mejor_recta(lado[:1500], columna[:1500])
    nuevas = np.array(posturas_al_azar(40, np.random.default_rng(320)))
    predicho = recta(nuevas[:, 1], a, b)
    visto = np.array([experiencia_nueva(postura)[0, 0] for postura in nuevas])
    la_recta, la_media = de_verdad(predicho, visto), de_verdad(columna[:1500].mean(), visto)
    print(f"En 40 posturas nuevas, en vivo: la recta falla {con_coma(la_recta)} píxeles, y la media, {con_coma(la_media)}")
    if la_recta >= la_media / 2:
        fallos = fallos + 1

if fallos == 0:
    print("HITO 3.2 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `recta(x_probar, *mejor_recta(x, y))` | El asterisco reparte los dos números que devuelve `mejor_recta`: el primero va a `a` y el segundo, a `b` |
| `np.asarray(p)` | Se asegura de que sea una tabla de NumPy |
| `ganadas += ... < ...` | Suma 1 si la comparación es verdadera, y 0 si no |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de la etapa 2. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `leer_album()` | Abre `datos/balbuceo.npz`. Si no está, repite el balbuceo de P2.5 con la misma semilla |
| `hecho(funcion, ...)` | Prueba una función tuya y dice si ya está escrita, para que las celdas no se rompan |
| `raya(imagen, donde)` | Pinta de blanco una columna de la foto |
| `np.unravel_index(...)` | `argmin` da la posición contando seguido; esto la traduce a fila y columna |
| `contourf` | Un mapa de alturas, como los del tiempo |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| La recta sube en vez de bajar | A `mi_a` le falta el signo menos |
| `mejor_recta` da una recta que no toca la nube | `b` usa la media de `x` y la de `y`: comprueba que no estén cambiadas |
| El error sale `nan` | Has entrenado con recuerdos iguales: la desviación de `x` es 0, y no se puede dividir |
| La primera celda tarda más de un minuto | No encuentra el álbum y lo está rehaciendo. La próxima vez ya estará |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Modelo | Una fórmula con mandos que imita algo del mundo |
| Parámetro | Cada uno de los mandos |
| Entrenar | Girar los mandos para que el error baje |
| Error típico (RMSE) | La raíz de la media de los fallos al cuadrado |
| Datos de entrenar y de probar | Los que se usan para ajustar, y los que se guardan para la nota |

**Sigue en C3.2**, el cuaderno de ciencia: por qué al cuadrado, de dónde sale la fórmula, y cómo un astrónomo encontró un planeta perdido con ella.
''')]
