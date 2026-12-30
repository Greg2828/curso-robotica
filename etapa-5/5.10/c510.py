"""El cuaderno C5.10: cuándo un premio de ayuda crea una trampa, y el consejo que no cambia la meta (potenciales). Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. La habitación de C5.4, sin tropiezos: cada paso va adonde se le dice ---
AZAR = np.random.default_rng(510)
PAREDES = {(1, 1), (1, 2), (1, 3), (3, 3), (3, 4), (3, 1)}    # filas y columnas, del 0 al 4
SALIDA, MIGA = (4, 4), (2, 2)
MOVERSE = [(-1, 0), (1, 0), (0, -1), (0, 1)]                  # arriba, abajo, izquierda, derecha
SITIOS = [(fila, columna) for fila in range(5) for columna in range(5) if (fila, columna) not in PAREDES]

def ir(sitio, movimiento):
    nuevo = (sitio[0] + MOVERSE[movimiento][0], sitio[1] + MOVERSE[movimiento][1])
    return sitio if nuevo in PAREDES or not (0 <= nuevo[0] < 5 and 0 <= nuevo[1] < 5) else nuevo

def lo_mejor(premiar, vueltas=200):
    """Los valores y las flechas perfectos para ese premio, con la ecuación de Bellman (C5.4). premiar(sitio, nuevo) da el premio de ese paso."""
    valores = {sitio: 0.0 for sitio in SITIOS}
    def notas(sitio):
        return [premiar(sitio, ir(sitio, m)) + (0 if ir(sitio, m) == SALIDA else 0.9 * valores[ir(sitio, m)]) for m in range(4)]
    for vuelta in range(vueltas):
        for sitio in SITIOS:
            if sitio != SALIDA:
                valores[sitio] = max(notas(sitio))
    return valores, {sitio: int(np.argmax(np.round(notas(sitio), 9))) for sitio in SITIOS if sitio != SALIDA}

def seguir(flechas, limite=16):
    """El camino que hace, desde la esquina."""
    camino = [(0, 0)]
    while camino[-1] != SALIDA and len(camino) <= limite:
        camino.append(ir(camino[-1], flechas[camino[-1]]))
    return camino

def dibujar(cuadro, flechas, titulo):
    cuadro.imshow(np.zeros((5, 5)), cmap="Greens", vmin=0, vmax=1)
    for fila in range(5):
        for columna in range(5):
            if (fila, columna) in PAREDES:
                cuadro.add_patch(plt.Rectangle((columna - 0.5, fila - 0.5), 1, 1, color=GRIS))
            elif (fila, columna) == SALIDA:
                cuadro.text(columna, fila, "salida", ha="center", va="center", fontsize=9)
            else:
                if (fila, columna) == MIGA:
                    cuadro.add_patch(plt.Circle((columna, fila), 0.38, color="orange", alpha=0.5))
                cuadro.text(columna, fila, "↑↓←→"[flechas[fila, columna]], ha="center", va="center", fontsize=13)
    camino = np.array(seguir(flechas), float)
    cuadro.plot(camino[:, 1], camino[:, 0], color=ROJO, linewidth=3, alpha=0.4)
    cuadro.set_title(f"{titulo}\\n" + ("sale en " + str(len(camino) - 1) + " pasos" if tuple(camino[-1]) == SALIDA else "no sale nunca"), fontsize=10)
    cuadro.set_xticks([])
    cuadro.set_yticks([])
    cuadro.grid(False)

print("Taller listo.")
'''

C = [md(r'''
# C5.10 · Premios que no engañan

**Etapa 5, mueve cosas. Cuaderno de ciencia.** Acompaña a P5.10.

## Qué vas a entender hoy

Si solo premias el final, la mano tarda una eternidad en cobrar por primera vez. Si le vas dando premios por el camino para ayudarla, puede que se quede a vivir en el camino. ¿Hay manera de ayudar **sin** estropear?

1. Cuándo un premio de ayuda se convierte en trampa. Se puede calcular, con una multiplicación.
2. La única clase de ayuda que, demostrado, **nunca** cambia lo que la mano acaba aprendiendo.
3. Que hasta un consejo equivocado es inofensivo si se da de esa manera.
4. Que esa ayuda la llevas usando desde P5.3.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es el descuento?", "Lo que pierde un premio por cada paso que tarda en llegar. Aquí, 0,9 (C5.4)."),
    ("¿Cuáles son las tres preguntas del médico?", "¿Ve lo que hace falta? ¿Le premias lo que quieres? ¿Llega a probar lo que funciona? (P5.10)."),
    ("¿Cómo se corrige la nota de una decisión?", "El premio, más 0,9 por la mejor nota del sitio al que llegas (C5.4)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md('''
## 2. La miga de pan

La habitación de C5.4. Sales de la esquina de arriba a la izquierda, y al llegar a la salida cobras 1. Para ayudar, dejamos una **miga de pan** a mitad de camino: cada vez que la pisas, un premio pequeño. ¿Qué puede salir mal?
'''), md(r'''
Que des un paso atrás y la vuelvas a pisar. Y otra vez. Y otra.

¿Cuándo compensa? Vamos a calcularlo. Estás encima de la miga. Vas y vuelves: dos pasos, y la pisas de nuevo. Con el descuento de 0,9 por paso, esa visita vale $0{,}9 \cdot \text{miga}$ (el primer paso, de ida, no da nada). La siguiente, dos pasos más tarde, $0{,}9^3 \cdot \text{miga}$. La otra, $0{,}9^5$… Infinitas visitas, cada una un poco menos.

Una suma infinita puede dar un número **finito**. Si cada sumando es el anterior por un número fijo $r$ más pequeño que 1, la suma es el primero entre $1 - r$. Aquí $r = 0{,}9^2 = 0{,}81$.
'''), *turno('''
Escribe lo que vale dar vueltas para siempre: el primer sumando, `0.9 * miga`, entre `1 - 0.9 ** 2`.
''', '''def vale_dar_vueltas(miga):
    return ...

comprueba(limpio(respuesta_de(vale_dar_vueltas, 0.19)), 0.9)
listo_1 = hecho(vale_dar_vueltas, 0.19)
if listo_1:
    suma = sum(0.2 * 0.9 ** (2 * vuelta + 1) for vuelta in range(100))
    print(f"Con una miga de 0,2: la fórmula dice {con_coma(vale_dar_vueltas(0.2), 3)}; sumando cien vueltas de una en una, {con_coma(suma, 3)}")
    print(f"Ir a la salida desde la miga, cuatro pasos, vale 0,9 tres veces: {con_coma(0.9 ** 3, 3)}")''', [
    '''    return 0.9 * miga / (1 - 0.9 ** 2)'''],
    "`0.9 * miga / (1 - 0.9 ** 2)`.",
    "Dar vueltas vale más que salir. Una mano lista **se quedará** en la miga. Y no es un fallo suyo: con ese premio, es lo mejor que se puede hacer.",
    titulo="Lo que vale dar vueltas"), md('''
Vamos a verlo. La ecuación de Bellman calcula las flechas **perfectas** para cada premio.
'''), code('''if listo_1:
    fig, cuadros = plt.subplots(1, 3, figsize=(12, 4))
    for cuadro, miga in zip(cuadros, [0.0, 0.1, 0.2]):
        _, flechas = lo_mejor(lambda sitio, nuevo: float(nuevo == SALIDA) + miga * (nuevo == MIGA))
        dibujar(cuadro, flechas, f"miga de {con_coma(miga)}")
        print(f"Miga de {con_coma(miga)}: dar vueltas vale {con_coma(vale_dar_vueltas(miga), 2)}; salir, {con_coma(0.9 ** 3, 2)}")
    plt.show()'''), md('''
Con 0,2 no sale nunca, como decía la cuenta. Pero mira el dibujo de en medio. Con 0,1, dar vueltas vale 0,47 y salir vale 0,73. Compensa salir. Y **tampoco sale**.

Fíjate en la flecha de la miga: apunta hacia arriba, y arriba hay una pared. En esta habitación, si andas contra una pared te quedas donde estás. O sea, encima de la miga. Y cobras otra vez. No le hace falta irse y volver: cobra en **cada** paso, y no en uno de cada dos. Con el descuento, eso vale $0{,}1 / (1 - 0{,}9) = 1$. Más que salir.

La cuenta estaba bien. Lo que pasa es que era la cuenta de **una** trampa, y la mano ha encontrado otra. Con dar vueltas, la raya estaría en una miga de 0,154. Con la pared, está en 0,073. Y si te pasas por poco, no te avisa nadie. En una habitación de cinco por cinco se puede calcular. En un robot con seis premios de ayuda, no.

> **Para recordar:** un premio que se puede cobrar **dos veces** es una trampa en potencia.
'''), md(r'''
## 3. El consejo que se devuelve

La idea que lo arregla es de 1999, de Andrew Ng, Daishi Harada y Stuart Russell, y es muy bonita. Piensa en una montaña. A cada sitio le pones una **altura**: cuanto más alto, mejor te parece estar ahí. Y el premio de ayuda es lo que **subes** en cada paso. Si subes, cobras. Si bajas, **devuelves**.

Da una vuelta y vuelve al mismo sitio. ¿Cuánto has ganado? Nada: has devuelto todo lo que cobraste. No hay trampa posible.

$$\text{consejo} = 0{,}9 \cdot \text{altura}(\text{nuevo}) - \text{altura}(\text{viejo})$$

El 0,9 está para que las cuentas cuadren con el descuento. En los libros, la altura se llama **potencial**.
'''), *turno('''
Escribe el consejo. `altura` es una función: `altura(nuevo)`.
''', '''def consejo(altura, viejo, nuevo):
    return ...

def en_la_miga(sitio):
    """Una altura: 0,2 encima de la miga y 0 en el resto."""
    return 0.2 * (sitio == MIGA)

comprueba([limpio(respuesta_de(consejo, en_la_miga, (2, 1), MIGA)), limpio(respuesta_de(consejo, en_la_miga, MIGA, (2, 1)))], [0.18, -0.2])
listo_2 = listo_1 and hecho(consejo, en_la_miga, (2, 1), MIGA)
if listo_2:
    def al_reves(sitio):
        """Un consejo pésimo: cuanto más lejos de la salida, más alto."""
        return 0.3 * (abs(sitio[0] - 4) + abs(sitio[1] - 4)) * (sitio != SALIDA)

    fig, cuadros = plt.subplots(1, 3, figsize=(12, 4))
    for cuadro, altura, titulo in [(cuadros[0], lambda sitio: 0.0, "sin ayuda"), (cuadros[1], en_la_miga, "la miga de 0,2, como altura"), (cuadros[2], al_reves, "un consejo pésimo, como altura")]:
        _, flechas = lo_mejor(lambda sitio, nuevo: float(nuevo == SALIDA) + consejo(altura, sitio, nuevo))
        dibujar(cuadro, flechas, titulo)
    plt.show()''', [
    '''    return 0.9 * altura(nuevo) - altura(viejo)'''],
    "`0.9 * altura(nuevo) - altura(viejo)`.",
    "Las tres salen en ocho pasos. Mira la tercera: el consejo dice «vete lejos de la salida», y aun así las flechas llevan a ella. Al final del camino habrá devuelto todo lo que le dieron, y lo único que queda es el premio de verdad.",
    titulo="Subir y bajar"), md('''
Está demostrado, y en las dos direcciones. Si la ayuda tiene esa forma, lo mejor que se puede hacer **no cambia nunca**, sea cual sea la altura. Y si no la tiene, siempre se puede inventar un mundo en el que hace daño.

**Buen sitio para parar.**
'''), md('''
## 4. Entonces, ¿de qué sirve?

Si no cambia lo que se aprende, ¿para qué darla? Porque cambia **lo que se tarda**. Lo medimos: una mano que aprende con la regla de C5.4, paso a paso, y contamos cuántos pasos gasta en sus primeros 30 paseos. Con tres ayudas distintas.
'''), *turno('''
Falta lo que ha salido en cada paso: el premio, **más el consejo**, más 0,9 por la mejor de las notas de después. Las tienes en `premio`, `ayuda` y `despues`.
''', '''def lo_que_ha_salido(premio, ayuda, despues):
    return ...

comprueba(limpio(respuesta_de(lo_que_ha_salido, 0.0, 0.1, np.array([0.5, 0.2]))), 0.55)
listo_3 = listo_2 and hecho(lo_que_ha_salido, 0.0, 0.1, np.array([0.5, 0.2]))

def aprender(altura, paseos=30):
    """Aprende desde cero, probando. Devuelve cuántos pasos da en cada paseo."""
    notas, largos = {sitio: np.zeros(4) for sitio in SITIOS}, []
    for paseo in range(paseos):
        sitio, pasos = (0, 0), 0
        while sitio != SALIDA and pasos < 1000:
            empate = np.flatnonzero(notas[sitio] >= notas[sitio].max() - 1e-9)                # si hay empate, a suertes
            hace = int(AZAR.integers(4)) if AZAR.random() < 0.1 else int(AZAR.choice(empate))
            nuevo = ir(sitio, hace)
            despues = np.zeros(4) if nuevo == SALIDA else notas[nuevo]
            notas[sitio][hace] += 0.5 * (lo_que_ha_salido(float(nuevo == SALIDA), consejo(altura, sitio, nuevo), despues) - notas[sitio][hace])
            sitio, pasos = nuevo, pasos + 1
        largos.append(pasos)
    return largos

if listo_3:
    def buena(sitio):
        """Una altura sensata: más alto cuanto más cerca de la salida."""
        return 1 - (abs(sitio[0] - 4) + abs(sitio[1] - 4)) / 8 if sitio != SALIDA else 0.0

    plt.figure(figsize=(7, 3))
    for altura, nombre, color in [(buena, "consejo sensato", VERDE), (lambda sitio: 0.0, "sin ayuda", GRIS), (al_reves, "consejo pésimo", ROJO)]:
        veces = np.array([aprender(altura) for vez in range(40)])
        plt.plot(np.arange(1, 31), veces.mean(axis=0), color=color, linewidth=2, label=nombre)
        print(f"{nombre:<16} pasos en los 30 primeros paseos: {round(veces.sum(axis=1).mean())}; en el último, {con_coma(veces[:, -1].mean())}")
    plt.yscale("log")
    plt.xlabel("paseo")
    plt.ylabel("pasos hasta salir")
    plt.legend()
    plt.show()''', [
    '''    return premio + ayuda + 0.9 * despues.max()'''],
    "`premio + ayuda + 0.9 * despues.max()`.",
    "Con un consejo sensato gasta menos de la mitad de pasos que sin ayuda; con el pésimo, casi el doble. Y en el último paseo las tres andan cerca de los ocho pasos: el **destino** es el mismo, y lo que cambia es el viaje. El sensato no es perfecto, y en el último paseo aún tropieza un poco. Mide la distancia a ojo, sin saber que hay paredes, y le dice que el rincón de encima de la salida es un sitio estupendo.",
    titulo="Lo que se ahorra"), md('''
## 5. Lo llevabas usando desde P5.3

El premio de esta etapa: «los centímetros que se ha acercado el cubo». Es decir, lo que faltaba antes menos lo que falta ahora. Pon como altura **menos la distancia a la meta**, y es justo una subida. Es una altura, sin el 0,9.

Por eso funciona tan bien, y por eso no se puede trampear yendo y viniendo: acercar el cubo dos centímetros y alejarlo otros dos suma cero. Todo lo que se gana en un intento es **la distancia del principio menos la del final**. Por el camino no se puede arañar nada.

Mira ahora los premios de P5.10 con estos ojos:

| Premio | ¿Es una subida? | Qué pasó |
|---|---|---|
| Lo que se acerca el cubo | Sí | Aprende |
| Lo que se mueve el cubo (A) | No: al volver se cobra **otra vez** | Lo lanza al borde y lo persigue |
| Lo que se acerca, menos el esfuerzo (D) | La primera parte, sí; la segunda, no | Apenas se mueve |

El esfuerzo no es una trampa: a veces **quieres** que gaste poco. Pero entonces ya no es una ayuda. Es otra meta, y hay que decidir cuánto pesa.
'''), md('''
## 6. Cuánto pesa cada trozo

En la etapa 6 habrá premios de cinco o seis trozos: no soltar, girar, no gastar, no temblar… Un error muy corriente es escribirlos y no mirar **cuánto suma cada uno**. Si uno es cien veces mayor, los demás son decoración.
'''), *turno('''
`trozos` es una tabla: una fila por instante, una columna por trozo del premio. Suma los tamaños de cada columna, `np.abs(trozos).sum(axis=0)`, y divídelo entre el total, `np.abs(trozos).sum()`. Así sale qué parte pone cada uno.
''', '''def cuanto_pesa_cada_uno(trozos):
    return ...

prueba = np.array([[1.0, -3.0], [1.0, 3.0]])
comprueba([limpio(parte) for parte in cuanto_pesa_cada_uno(prueba)] if hecho(cuanto_pesa_cada_uno, prueba) else Ellipsis, [0.25, 0.75])
if hecho(cuanto_pesa_cada_uno, prueba):
    instantes = 1000
    trozos = np.column_stack([AZAR.normal(0.05, 0.1, instantes), -0.3 * AZAR.uniform(0.3, 1.4, instantes), -0.001 * AZAR.uniform(0, 1, instantes)])
    for nombre, parte in zip(["acercar el cubo", "no esforzarse", "no temblar"], cuanto_pesa_cada_uno(trozos)):
        print(f"{nombre:<16} {con_coma(100 * parte):>5} de cada 100 partes de la nota")''', [
    '''    return np.abs(trozos).sum(axis=0) / np.abs(trozos).sum()'''],
    "`np.abs(trozos).sum(axis=0) / np.abs(trozos).sum()`.",
    "Son números inventados, pero parecidos a los del paciente D. Lo que querías que hiciera pesa la cuarta parte, y «no temblar» no lo va a notar nadie. Con esta tabla delante se habría visto venir.",
    titulo="Quién manda en la nota"), md('''
## 7. Y la cámara, ¿qué pinta aquí?

En el simulador, el premio lo da alguien que lo sabe todo. Con un robot de verdad, muchas veces lo tendrá que dar **una cámara**. Y a una cámara se la puede engañar.

En 2017, unos investigadores enseñaron a una mano simulada a coger una pelota, y el premio lo daban personas que miraban vídeos cortos: «¿cuál de los dos lo hace mejor?». La mano aprendió a colocarse **entre la cámara y la pelota**. Desde ese ángulo parecía que la tenía cogida. Era más fácil parecerlo que hacerlo.

Lección para cuando llegue el momento: el ojo que premia no debe ser uno que la mano pueda tapar, y mejor si son dos, o si además lo confirma el tacto.
'''), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Premiar llegar a un sitio intermedio | Se queda allí | Premia lo que se sube, y cobra lo que se baja |
| Premiar algo solo cuando mejora, sin castigar cuando empeora | Va y viene cobrando | Que lo ganado se devuelva |
| Poner muchos trozos «por si acaso» | Nadie sabe qué está aprendiendo | Los menos posibles, y mira cuánto pesa cada uno |
| Arreglar una trampa con otro premio | Aparece otra trampa | Piensa qué querías decir, y escríbelo de nuevo |

## 9. Qué está simplificado

- **La demostración vale para el premio perfecto y el aprendizaje perfecto.** Con una red que aprende a medias, un consejo pésimo puede hacer que no llegue nunca, aunque en teoría daría igual.
- **Nuestro premio no lleva el 0,9.** Con un descuento tan cercano a 1 como el de la etapa (0,95) la diferencia es pequeña, y así se lee mejor. No es exactamente la fórmula de Ng.
- **El tercer dibujo del apartado 3** usa las flechas perfectas, calculadas. Cuánto cuesta aprenderlas con ese consejo se ve en el 4.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `lo_mejor(premiar)` | Bellman, 200 vueltas: los valores y las flechas perfectos para ese premio |
| `lambda sitio, nuevo: ...` | Una función pequeña sin nombre: el premio de ese paso |
| `np.flatnonzero(lista >= ...)` | Los puestos que cumplen la condición |
| `aprender(altura)` | Q-learning de C5.4, con un consejo |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Premio de ayuda | El que se añade para que aprenda antes. *Reward shaping* |
| Potencial | La altura que le pones a cada situación. El consejo es lo que se sube |
| Suma geométrica | Infinitos sumandos, cada uno el anterior por el mismo número. Si es menor que 1, la suma es finita |

**Sigue en P5.11**, el último de la etapa. Hasta ahora la mano ha tenido que **hacer** las cosas para saber cómo salían. Le falta poder imaginárselas.
''')]
