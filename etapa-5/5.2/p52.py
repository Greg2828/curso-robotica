"""El cuaderno P5.2: girar un mando hasta un ángulo pedido. Explorar o aprovechar. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import MANDO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
print("Taller listo. Hay un mando con palanca delante de la mano.")
'''

P = [md(r'''
# P5.2 · El mando

**Etapa 5, mueve cosas. Cuaderno de práctica.** Va después de C5.1.

## Qué vas a hacer hoy

El timbre tenía una sola respuesta buena. Un mando tiene muchas: hoy te lo piden a 30 grados, luego a 55, luego a 12. Y en cada petición, la mano se enfrenta a una duda que tú conoces de sobra:

> ¿Voy al restaurante de siempre, que sé que está bien? ¿O pruebo uno nuevo, que igual es mejor, o igual es un desastre?

A lo primero se lo llama **aprovechar**. A lo segundo, **explorar**. Verás qué le pasa a una mano que solo aprovecha, qué le pasa a una que solo explora, y cuál es la mezcla que funciona.

Hay cuatro «✏ Tu turno». Calcula una hora y media; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es una recompensa?", "La nota de un intento: la única pista que tiene la mano (P5.1)."),
    ("Un gesto acertó una vez. ¿Es bueno?", "No se sabe: hay que repetirlo, porque pudo ser suerte (P5.1)."),
    ("¿Para qué sirve `argmin()`?", "Da la posición del número más pequeño de una tabla."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + MANDO + EXTRA, True), md('''
## 2. Un mando y una petición

La palanca naranja empieza arriba. Al bajarla, el mando gira, y la **aguja azul** del otro lado dice cuánto. Como en el timbre, un gesto son cuatro grados, uno por motor del índice. Al terminar, el dedo **se aparta** y mira cómo ha quedado.
'''), code('''for gesto in [[20, -10, 25, 20], [60, 10, 20, 10]]:
    fotos = []
    leido = girar_mando(gesto, fotos)
    print("Con el gesto", gesto, "el mando queda, según su foto, a", con_coma(leido, 0), "grados")
    mediapy.show_video(fotos, fps=12, width=400, title=str(gesto))'''), md('''
El segundo gesto ni lo roza. Es lo normal: solo 1 de cada 5 gestos al azar mueve el mando.

Hace falta una nota. En el timbre era luz o no luz. Aquí hay más y menos: quedarse a 2 grados está mejor que quedarse a 30.
'''), *turno('''
La recompensa es el **error con el signo cambiado**: 0 si clava el ángulo, −2 si falla por dos grados, −30 si falla por treinta. Así, cuanto más alta, mejor.

`abs(...)` quita el signo.
''', '''def recompensa(angulo, pedido):
    return ...

comprueba([respuesta_de(recompensa, 40, 40), respuesta_de(recompensa, 38, 40), respuesta_de(recompensa, 70, 40)] if hecho(recompensa, 1, 2) else Ellipsis, [0, -2, -30])
listo_1 = hecho(recompensa, 1, 2)''', [
    '''    return -abs(angulo - pedido)'''],
    "`-abs(angulo - pedido)`.",
    "Esta nota dice mucho más que la bombilla: no solo si está bien, también **cómo de mal**. A las notas así se las llama recompensas **densas**.",
    titulo="Más y menos"), md('''
## 3. Una libreta

La mano apunta cada intento en una libreta: *hice este gesto, y el mando quedó a tantos grados*. No le hace falta nada más. Cuando le pidan 40, buscará en la libreta un gesto que diera algo cercano a 40.

Pero ya sabes de P5.1 que **un** acierto puede ser suerte. Repetir cada gesto diez veces saldría caro. Hay un truco: los gestos **parecidos** de la libreta hacen de repeticiones. Si este gesto dio 40, y los dos más parecidos dieron 38 y 43, es de fiar. Si dieron 5 y 80, fue suerte.
'''), *turno('''
`grupos` tiene una fila por gesto de la libreta: lo que dieron él y sus dos vecinos más parecidos. Para cada fila queremos la nota **media** del grupo ante esa petición, y quedarnos con la mejor.

Las notas ya están calculadas, en `notas`. Devuelve la **posición** de la fila con la media más alta. `notas.mean(axis=1)` hace la media de cada fila, y `.argmax()` da la posición del mayor.
''', '''def mas_fiable(grupos, pedido):
    notas = -np.abs(grupos - pedido)
    return ...

comprueba(respuesta_de(mas_fiable, np.array([[40.0, 5, 80], [40, 38, 43], [20, 21, 19]]), 40), 1)
listo_2 = listo_1 and hecho(mas_fiable, np.zeros((2, 3)), 1)

def aprovechar(libreta, pedido):
    """El gesto de la libreta que mejor pinta tiene para esa petición, teniendo en cuenta a sus vecinos."""
    gestos, angulos = libreta
    distancias = np.linalg.norm(gestos[:, None] - gestos[None], axis=2)              # de cada gesto a todos los demás
    vecinos = distancias.argsort(axis=1)[:, :3]                                      # él mismo y los dos más parecidos
    return gestos[mas_fiable(angulos[vecinos], pedido)]''', [
    '''    return notas.mean(axis=1).argmax()'''],
    "`notas.mean(axis=1).argmax()`.",
    "El primero dio 40 clavados, y no es el elegido: sus vecinos lo delatan. Gana el segundo, que está en una zona tranquila.",
    titulo="Preguntar a los vecinos"), md('''
## 4. ¿Lo de siempre o algo nuevo?

Ahora la decisión. Un número, el **atrevimiento**, dice cada cuánto explora: con 0, nunca; con 1, siempre; con 0,3, tres de cada diez veces.
'''), *turno('''
Primero se tira una moneda trucada: `azar.uniform()` da un número entre 0 y 1. Si sale **menor** que el atrevimiento, toca explorar: un gesto al azar.

Escribe la condición.
''', '''def toca_explorar(atrevimiento, azar):
    moneda = azar.uniform()
    explora = ...
    return explora

if hecho(toca_explorar, 0.3, np.random.default_rng(0)):
    prueba = np.random.default_rng(0)
    comprueba([sum(bool(toca_explorar(a, prueba)) for _ in range(1000)) > 0 for a in [0, 0.3, 1]] + [sum(bool(toca_explorar(1, prueba)) for _ in range(100))], [False, True, True, 100])
else:
    comprueba(Ellipsis, 1)
listo_3 = listo_2 and hecho(toca_explorar, 0.3, np.random.default_rng(0))

def practicar(cuantos, atrevimiento, libreta=None, **mundo):
    """Atiende peticiones al azar entre 10 y 60 grados. atrevimiento: una función que dice cuánto se atreve en el intento n."""
    gestos, angulos = libreta if libreta is not None else (np.zeros((0, 4)), np.zeros(0))
    errores = []
    for n in range(cuantos):
        pedido = AZAR.uniform(10, 60)
        if len(gestos) < 3 or toca_explorar(atrevimiento(n), AZAR):
            gesto = AZAR.uniform(MINIMO, MAXIMO)                                     # explorar
        else:
            gesto = np.clip(aprovechar((gestos, angulos), pedido) + AZAR.normal(0, 3, 4), MINIMO, MAXIMO)   # aprovechar
        angulo = girar_mando(gesto, **mundo)
        gestos, angulos = np.vstack([gestos, gesto]), np.append(angulos, angulo)
        errores.append(-recompensa(angulo, pedido))
    return (gestos, angulos), np.array(errores)

def examinar(libreta, pedidos=np.linspace(10, 60, 25), **mundo):
    """Sin explorar y midiendo el ángulo de verdad, no el de la foto: el error medio."""
    errores = []
    for pedido in pedidos:
        girar_mando(aprovechar(libreta, pedido), **mundo)
        errores.append(abs(angulo_real() - pedido))
    return np.mean(errores)

if listo_3:
    manos = {}
    for nombre, cuanto in [("nunca explora", 0), ("siempre explora", 1), ("explora 3 de cada 10", 0.3)]:
        libreta, errores = practicar(300, lambda n: cuanto)
        manos[nombre] = errores
        print(f"La que {nombre:<21} error practicando: {con_coma(errores.mean())} grados | en el examen: {con_coma(examinar(libreta))}")''', [
    '''    explora = moneda < atrevimiento'''],
    "`moneda < atrevimiento`.",
    "Mira las dos columnas por separado. La que **nunca** explora es un desastre en las dos. La que **siempre** explora practica fatal, y sin embargo su libreta es bastante buena. La mezcla gana en las dos.",
    titulo="Una moneda trucada"), md('''
¿Qué le ha pasado a la que nunca explora? Sus tres primeros gestos no movieron el mando. En su libreta todo da cero. Así que, le pidan lo que le pidan, repite más o menos lo mismo, vuelve a dar cero, y lo apunta. **Está convencida de que ese mando no gira.** Y no hay nada en su experiencia que le diga lo contrario.

Seamos justos: podría haber tenido suerte y mover la palanca en uno de esos tres primeros gestos. Con lo que sabes de C5.1 se calcula, `1 - 0.8 ** 3`: la mitad de las veces. Y entonces aprendería, porque sus gestos llevan siempre una pequeña variación, y esa variación también es explorar, aunque sea muy cerca. Lo probé con nueve azares: en cinco le fue bien, y en cuatro acabó muy mal. **No es que no pueda salir bien: es que depende de la suerte.**

> **Para recordar:** quien solo hace lo que ya sabe hacer no puede descubrir que estaba equivocado.

**Buen sitio para parar.**
'''), md('''
## 5. Atrevida de joven, prudente de mayor

Al principio la libreta está vacía: aprovechar no tiene sentido. Al final está llena, y explorar es estropear peticiones. ¿Por qué usar siempre el mismo atrevimiento?
'''), *turno('''
Que el atrevimiento **baje** con la práctica: en el intento 0, vale 1, y va bajando en línea recta hasta llegar a 0 en el intento 250. Pero nunca menos de 0,05: siempre queda un resto de curiosidad.

`max(a, b)` da el mayor de los dos. ¿Qué cuenta vale 1 cuando `n` es 0, y 0 cuando `n` es 250?
''', '''def cada_vez_menos(n):
    return ...

comprueba([limpio(respuesta_de(cada_vez_menos, n)) for n in [0, 125, 250, 390]] if hecho(cada_vez_menos, 1) else Ellipsis, [1.0, 0.5, 0.05, 0.05])
listo = listo_3 and hecho(cada_vez_menos, 1)
if listo:
    empieza = time.time()
    libreta, errores = practicar(400, cada_vez_menos)
    manos["cada vez menos"] = errores
    print(f"400 intentos en {round(time.time() - empieza)} segundos. Error en el examen: {con_coma(examinar(libreta))} grados")
    plt.figure(figsize=(8, 3.6))
    for (nombre, suyos), color in zip(manos.items(), [ROJO, GRIS, AZUL, VERDE]):
        tramos = [suyos[i:i + 50].mean() for i in range(0, len(suyos), 50)]
        plt.plot(np.arange(len(tramos)) * 50 + 25, tramos, "o-", color=color, label=nombre, linewidth=3 if nombre == "cada vez menos" else 1.5)
    plt.xlabel("intento")
    plt.ylabel("error (grados), de 50 en 50")
    plt.ylim(0, 45)
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return max(0.05, 1 - n / 250)'''],
    "`max(0.05, 1 - n / 250)`.",
    "La verde empieza tan mal como la que solo prueba cosas, y acaba siendo la que menos falla. Ha **invertido**: errores al principio, a cambio de saber después.",
    titulo="Sentar la cabeza"), md('''
¿No te suena? Un niño lo toca todo, lo chupa todo, lo tira todo. Un adulto que ya sabe abrir la puerta la abre y punto. Y conviene que al adulto le quede ese 0,05.
'''), md('''
## 6. Lo que ve la mano

Toda la libreta sale de su ojo. ¿Es de fiar? Comparemos lo que lee en la aguja con el ángulo verdadero, que solo sabe el simulador.
'''), code('''if listo:
    def girar_en_dos_tiempos(gesto):
        """El ángulo de verdad con el dedo aún encima, el de después de apartarlo, y lo que lee el ojo al final."""
        recoger()
        for postura, pasos in [(gesto, 400), (RECOGIDO, 250)]:
            mandar(np.concatenate([postura, LOS_DEMAS]))
            mujoco.mj_step(modelo, datos, nstep=pasos)
            if postura is gesto:
                encima = angulo_real()
        return encima, angulo_real(), leer_mando(mirar())

    al_azar = [gesto for gesto, angulo in zip(*libreta) if angulo > 3][:40]
    elegidos = [aprovechar(libreta, pedido) for pedido in np.linspace(10, 60, 40)]
    for nombre, gestos in [("40 gestos de la libreta que mueven el mando", al_azar), ("40 gestos elegidos para una petición", elegidos)]:
        encima, final, leido = np.array([girar_en_dos_tiempos(g) for g in gestos]).T
        print(f"{nombre}: el ojo falla {con_coma(np.abs(leido - final).mean(), 2)} grados de media. Al apartarse, el dedo mueve la palanca {con_coma(np.abs(encima - final).mean())} de media y {con_coma(np.abs(encima - final).max(), 0)} como mucho")
    recoger()
    plt.figure(figsize=(6, 5))
    plt.imshow(foto())
    plt.plot(*(3 * ESFERA[::10] + 1).T, "o", color="white", markersize=5)
    for grados in range(0, 96, 20):
        plt.text(*(3 * ESFERA[grados] + [6, 3]), str(grados), color="black", fontsize=11)
    plt.xlim(235, 365)
    plt.ylim(165, 65)
    plt.axis("off")
    plt.show()'''), md('''
Los puntos blancos son la **esfera** del mando, como la de un reloj: dónde se ve la aguja a cada ángulo. La mano la aprendió antes de empezar, mirando el mando girar. Leer un ángulo es ver qué punto queda más cerca.

El ojo falla menos de medio grado: de la libreta se puede fiar. La segunda línea esconde algo más bonito. Algunos gestos, **al retirar el dedo**, se llevan la palanca detrás, hasta casi cincuenta grados. Esos gestos no sirven… y la mano no los elige nunca, sin que nadie le haya hablado del problema. Solo apunta cómo queda el mando **al final**, y con eso basta.
'''), md('''
## 7. La mente del robot

Primero, tres peticiones que nunca se le han hecho. Después, una avería: el motor del nudillo se desgasta y se queda **ocho grados corto**. Nadie se lo dice a la mano.
'''), code('''if listo:
    print("Pide 70, 75 y 80, que nunca se le han pedido. Error:", con_coma(examinar(libreta, [70, 75, 80] * 3)))
    print("Con el motor desgastado, sin practicar más. Error:", con_coma(examinar(libreta, desgaste=8)))
    vieja, _ = practicar(150, lambda n: 0.3, libreta, desgaste=8)
    print("Practica 150 veces más, con toda su libreta. Error:", con_coma(examinar(vieja, desgaste=8)))
    nueva = (vieja[0][-150:], vieja[1][-150:])
    print("La misma práctica, pero arranca las hojas viejas. Error:", con_coma(examinar(nueva, desgaste=8)))'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Percibe el resultado: a cuántos grados quedó la aguja. No percibe el **camino**: ni dónde tocó el dedo, ni si resbaló. Si algo sale raro, no puede saber por qué.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que lo que ayer funcionó hoy también. Con el motor desgastado, sigue sacando de la libreta gestos que eran buenos **antes**. Y aquí viene lo sorprendente: practicar más, con toda la libreta, casi no arregla nada. Las hojas viejas son muchas, mienten, y las sigue consultando. Al arrancarlas, con las mismas 150 prácticas, vuelve a acertar.

**3. ¿Cómo decide?**
Tira la moneda. Si toca aprovechar, busca los tres gestos parecidos que mejor pinta tienen. No imagina nada: solo **recuerda**.

**4. ¿Qué ha cambiado dentro al aprender?**
La libreta. Por eso se defiende con 70 y 80 grados, que nadie le había pedido jamás: al explorar pasó por ahí, y lo apuntó. Lo que descubres sin buscarlo también cuenta.

**5. ¿Qué ayuda necesita ahora?**
Saber **cuándo** arrancar hojas: hoy lo hemos decidido nosotros. Y poder corregir a mitad de camino. Un intento es un solo manotazo, a ciegas; si la palanca se queda corta, ya no hay remedio. En 5.3 decidirá paso a paso.
'''), md('''
## 8. Dónde está el aprendizaje

En la libreta, y en saber **cuándo** abrirla. Fíjate en que nadie ha escrito cómo se gira un mando. Hemos escrito cómo se **aprende** a girarlo, y la misma receta valdría para un grifo.

**Con un bebé.** Los niños pequeños exploran mucho más que los adultos, y no por torpeza. En un estudio de 2014, con un juguete que funcionaba con una regla rara, niños de cuatro y cinco años la descubrieron mejor que un grupo de universitarios, que se aferraban a lo que suele funcionar. La psicóloga Alison Gopnik, una de sus autoras, lo compara con una empresa: la infancia es el departamento de investigación.

**Dónde falla la comparación.** Aquí explorar es tirar un dado. Un niño no toca al azar: va a por lo que le sorprende. Eso llega en el tema 5.9.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Explorar o aprovechar | En todo lo que queda de refuerzo |
| El atrevimiento que baja | En 5.4, igual; en 5.6 y 5.7, dentro del propio algoritmo |
| La libreta de intentos | En 5.7, la memoria de experiencia |
| Olvidar lo viejo | En 5.6 y 5.7: cada uno lo resuelve a su manera |
'''), md('''
## 9. Hito 5.2

**Error medio menor de 5 grados.** Dos manos nuevas, con la libreta en blanco, practican 400 veces cada una con tus funciones. Luego, 40 peticiones que salen al azar, midiendo el mando de verdad y no la foto. Y como una sola mano puede tener suerte, son **dos**. Tarda algo más de medio minuto.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 5")
    fallos = 1
else:
    pedidos = np.random.default_rng(521).uniform(10, 60, 40)
    for mano in [522, 523]:
        AZAR = np.random.default_rng(mano)
        aprendida, _ = practicar(400, cada_vez_menos)
        error = examinar(aprendida, pedidos)
        print(f"Mano {mano - 521}. Error medio en 40 peticiones: {con_coma(error, 1)} grados", "" if error < 5 else "  ← mal")
        if not error < 5:
            fallos = fallos + 1
    torpe = np.abs(pedidos - 35).mean()
    print("Para comparar: dejándolo siempre a 35 grados, el error sería de", con_coma(torpe, 1))

if fallos == 0:
    print("HITO 5.2 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `lambda n: cuanto` | Una función sin nombre: le da igual `n`, siempre devuelve lo mismo |
| `gestos[:, None] - gestos[None]` | Resta cada gesto con todos los demás, sin escribir ningún bucle |
| `distancias.argsort(axis=1)[:, :3]` | De cada fila, las posiciones de los tres más cercanos |
| `np.vstack([gestos, gesto])` | Añade una fila al final de la tabla |
| `**mundo` | Ajustes que se pasan tal cual a `girar_mando`, como el desgaste |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo es el bloque del mando:

| Orden | Qué hace |
|---|---|
| `con_mando(plano)` | Una bisagra con rozamiento, que se queda donde la dejan; una palanca, y una aguja que solo es dibujo |
| `girar_mando(gesto)` | Recoge, sale, vuelve y lee el ángulo en la foto |
| `aprender_esfera()` | Pone el mando a 0, 1, 2… 95 grados y apunta dónde ve la aguja |
| `leer_mando(imagen)` | El punto de la esfera más cercano a la aguja |
| `angulo_real()` | El ángulo del simulador. La mano no lo usa: es para el examen |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El error no baja de 30 | Seguramente nunca explora: revisa `toca_explorar` |
| Baja, y se queda en 15 | Explora demasiado al final: revisa `cada_vez_menos` |
| La que siempre explora sale mejor de lo esperado | En el examen puede pasar: su libreta es buena. Mira cómo practica |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Explorar | Hacer algo nuevo para aprender, aunque salga mal |
| Aprovechar | Hacer lo que mejor pinta tiene según lo que sabes |
| Atrevimiento | Cada cuánto se explora. En los libros se llama **épsilon** (ε) |
| Recompensa densa | La que dice cómo de bien o de mal, y no solo sí o no |

**Sigue en C5.2**, el cuaderno de ciencia: cuánto cuesta explorar, y una manera más lista de hacerlo que tirar un dado.
''')]
