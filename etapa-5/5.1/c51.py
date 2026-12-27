"""El cuaderno C5.1: cuántas veces probar, cuántas repetir y la maldición del ganador. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. Lo que usa este cuaderno ---
AZAR = np.random.default_rng(51)

def diana(donde, temblor=0.3, tiros=2000):
    """Una diana de radio 1. Se apunta a esa distancia del centro y la mano tiembla. Parte de los tiros que dan dentro."""
    caen = np.array([donde, 0.0]) + AZAR.normal(0, temblor, (tiros, 2))
    return float((np.linalg.norm(caen, axis=1) < 1).mean())

print("Taller listo.")
'''

C = [md(r'''
# C5.1 · La nota

**Etapa 5, mueve cosas. Cuaderno de ciencia.** Acompaña a P5.1.

## Qué vas a entender hoy

En P5.1 elegimos varios números sin explicarlos: 300 intentos para explorar, 10 repeticiones para medir un gesto, 100 para el examen. ¿Por qué esos? Hoy lo sabrás calcular.

1. Cuántas veces hay que **probar** para acertar alguna.
2. Qué es exactamente un **valor esperado**.
3. Cuántas veces hay que **repetir** para fiarse.
4. Por qué el **mejor** de muchos casi siempre decepciona después.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es buen sitio para parar.
'''), recuerda([
    ("Dos cosas independientes con probabilidad 0,5 cada una. ¿Y las dos a la vez?", "0,25: se multiplican (C2.5)."),
    ("¿Qué mide la desviación?", "Cuánto se suelen apartar los números de su media (C2.5)."),
    ("¿Cómo se reduce el temblor haciendo medias?", "Con la raíz: 4 veces más lecturas, la mitad de temblor (P4.2)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. ¿Cuántas veces hay que probar?

En P5.1 acertaba al azar unas 4 de cada 100 veces. ¿Bastan 25 intentos, entonces? Uno piensa: 25 veces 4, cien. Seguro que cae uno. Pues no es seguro, ni mucho menos.

La cuenta se hace **al revés**: ¿qué probabilidad hay de fallarlos **todos**? Fallar uno es $1 - 0{,}04 = 0{,}96$. Fallar dos seguidos, $0{,}96 \cdot 0{,}96$. Y fallar $N$ seguidos:

$$\text{fallarlos todos} = (1 - p)^N$$
'''), *turno('''
Escribe la probabilidad de acertar **al menos una vez** en `intentos`: uno, menos la de fallarlos todos. (Potencia: `**`.)
''', '''def al_menos_una(p, intentos):
    return ...

comprueba(limpio(respuesta_de(al_menos_una, 0.5, 2)), 0.75)
if hecho(al_menos_una, 0.5, 2):
    print("intentos    con p = 4 de cada 100     con p = 1 de cada 1.000")
    for intentos in [10, 25, 50, 100, 300, 1000]:
        print(f"{intentos:>8} {con_coma(100 * al_menos_una(0.04, intentos)):>16} %  {con_coma(100 * al_menos_una(0.001, intentos)):>20} %")''', [
    '''    return 1 - (1 - p) ** intentos'''],
    "`1 - (1 - p) ** intentos`.",
    "Con 25 intentos, 1 de cada 3 veces te quedas con las manos vacías. Con 300, prácticamente nunca. Pero mira la otra columna: si el timbre fuera cuarenta veces más difícil, 300 intentos casi no sirven de nada.",
    titulo="Acertar alguna vez"), md('''
Esa segunda columna es **el gran problema** del aprendizaje por refuerzo. Mientras no aciertas nunca, todas las notas son 0, y todas las cosas parecen igual de malas. No hay nada de lo que aprender. Se llama **recompensa escasa**.

Hay dos salidas. Dar **pistas**: una nota pequeña por acercarse. O tener **curiosidad**, y premiar lo nuevo. Las pistas tienen trampa (5.10), y la curiosidad es el tema 5.9.
'''), md(r'''
## 3. El valor esperado

Una feria. Pagas 1 euro y tiras un dado. Si sale un 6, te dan 5 euros. ¿Merece la pena?

Imagina 600 partidas. Unas 100 veces sale el 6, y cobras 500 euros. Has pagado 600. Pierdes 100 en 600 partidas: **17 céntimos cada vez**. Ese número es el valor esperado, y se calcula sin jugar: cada resultado, por su probabilidad, y se suma todo.

$$\text{valor} = \sum \text{probabilidad} \times \text{premio} = \tfrac{1}{6} \cdot 4 + \tfrac{5}{6} \cdot (-1) = -0{,}17$$

(Ganas 4 y no 5, porque has pagado 1. La letra $\Sigma$, sigma, quiere decir «suma de todos».)
'''), *turno('''
Escríbelo para cualquier juego. `probabilidades` y `premios` son dos tablas: multiplícalas y suma el resultado, `.sum()`.
''', '''def valor_esperado(probabilidades, premios):
    return ...

comprueba(limpio(respuesta_de(valor_esperado, np.array([0.5, 0.5]), np.array([10.0, 0.0]))), 5.0)
if hecho(valor_esperado, np.ones(1), np.ones(1)):
    p, premio = np.array([1 / 6, 5 / 6]), np.array([4.0, -1.0])
    print("La cuenta dice:", con_coma(valor_esperado(p, premio), 3), "euros por partida")
    partidas = AZAR.choice(premio, size=20000, p=p)
    for cuantas in [10, 100, 1000, 20000]:
        print(f"Jugando {cuantas:>5} partidas, de media: {con_coma(partidas[:cuantas].mean(), 3)}")''', [
    '''    return (probabilidades * premios).sum()'''],
    "`(probabilidades * premios).sum()`.",
    "Con diez partidas puede salir cualquier cosa, hasta ganar. Con veinte mil, la media se pega a la cuenta. El casino no necesita suerte: necesita **muchas partidas**.",
    titulo="La feria"), md('''
Con premios de 1 y 0, como la bombilla, la cuenta se queda en `p × 1 + (1 − p) × 0 = p`. Por eso el valor de un gesto es, sin más, la probabilidad de que encienda la luz.

> **Para recordar:** un agente que aprende por refuerzo no busca el gesto que **ha dado** más. Busca el que **dará** más, de media.

**Buen sitio para parar.**
'''), md(r'''
## 4. ¿Cuántas veces hay que repetir?

Un gesto vale 0,8, pero tú no lo sabes. Lo repites 10 veces. ¿Te saldrán 8 aciertos? A veces 6, a veces 10. ¿Cuánto baila?

Para notas de 0 y 1 hay una fórmula corta. La desviación de **la media** de $n$ repeticiones es:

$$\text{duda} = \sqrt{\frac{p\,(1-p)}{n}}$$

Fíjate en las dos partes. Arriba, `p(1 − p)`: lo que más baila es lo que está a medias, cerca de 0,5. Lo que siempre acierta no baila. Abajo, `n`: más repeticiones, menos duda, pero con **raíz**.
'''), *turno('''
Escribe la duda. `np.sqrt(...)` es la raíz.
''', '''def duda(p, n):
    return ...

comprueba(limpio(respuesta_de(duda, 0.5, 100)), 0.05)
if hecho(duda, 0.5, 100):
    print("Un gesto que vale 0,8:")
    for n in [1, 10, 40, 160]:
        examenes = AZAR.binomial(n, 0.8, 20000) / n                      # veinte mil exámenes de n repeticiones cada uno
        print(f"  con {n:>3} repeticiones, la fórmula dice ± {con_coma(duda(0.8, n), 3)} | medido, ± {con_coma(examenes.std(), 3)} | saca un 10 en el {con_coma(100 * (examenes == 1).mean())} % de los exámenes")''', [
    '''    return np.sqrt(p * (1 - p) / n)'''],
    "`np.sqrt(p * (1 - p) / n)`.",
    "Con 10 repeticiones, un gesto de 0,8 saca un diez redondo 1 de cada 10 veces. Para dudar la **mitad** hay que repetir **cuatro** veces más. Por eso P5.1 usa 10 para descartar a los malos, 20 para comparar a dos buenos y 100 para el examen.",
    titulo="Cuánto baila una media"), md('''
Repetir cuesta tiempo, y probar cosas nuevas, también. ¿En qué lo gastas? Es la gran pregunta de 5.2.
'''), md('''
## 5. La maldición del ganador

Doce gestos. Los repites 10 veces cada uno y te quedas con el que mejor nota saca. Luego, en el examen de verdad, saca **menos**. Vuelves a hacerlo con otros doce. Otra vez menos. ¿Mala suerte?

No. Es inevitable. El ganador lo es por dos motivos: porque es bueno, y porque ese día **tuvo suerte**. Lo bueno se queda; la suerte, no.
'''), *turno('''
`de_verdad` es lo que vale cada gesto; `en_el_examen`, la nota que sacó con 10 repeticiones. El ganador es el de más nota en el examen.

Devuelve la **decepción**: su nota en el examen, menos lo que vale de verdad.
''', '''def decepcion(en_el_examen, de_verdad):
    ganador = en_el_examen.argmax()
    return ...

comprueba(limpio(respuesta_de(decepcion, np.array([0.5, 0.9, 0.7]), np.array([0.5, 0.6, 0.8]))), 0.3)
if hecho(decepcion, np.ones(2), np.ones(2)):
    for cuantos in [1, 3, 12, 50]:
        suma = 0
        for vez in range(4000):
            de_verdad = AZAR.uniform(0.3, 0.8, cuantos)
            suma += decepcion(AZAR.binomial(10, de_verdad) / 10, de_verdad)
        print(f"El mejor de {cuantos:>2}: su nota sale inflada, de media, en {con_coma(100 * suma / 4000)} puntos de 100")''', [
    '''    return en_el_examen[ganador] - de_verdad[ganador]'''],
    "`en_el_examen[ganador] - de_verdad[ganador]`.",
    "Con un solo candidato no hay trampa. Cuantos más candidatos, más inflado sale el ganador. No es mentira de nadie: es que **elegir** el máximo es elegir también la suerte.",
    titulo="El mejor decepciona"), md('''
Lo verás en todas partes. El fichaje de la temporada que luego pincha. El fondo de inversión del año. Y el robot de un artículo, que era el mejor de veinte entrenamientos.

> **Para recordar:** la nota con la que **eliges** no vale como nota **final**. Vuelve a examinar al ganador, de cero.

Eso hace el hito de P5.1: primero aprende, y luego lo examina con cien intentos nuevos.
'''), md('''
## 6. Por qué el centro

Queda la última pieza. La mano tiembla. ¿A dónde conviene apuntar en una diana?
'''), code('''lugares = np.linspace(0, 1.4, 29)
plt.figure(figsize=(7, 3))
for temblor, color in [(0.1, VERDE), (0.3, AZUL), (0.7, ROJO)]:
    plt.plot(lugares, [100 * diana(d, temblor) for d in lugares], color=color, linewidth=2, label=f"temblor {con_coma(temblor)}")
plt.axvline(1, color=GRIS, linewidth=1)
plt.xlabel("a qué distancia del centro apuntas (el borde está en 1)")
plt.ylabel("dan en la diana, de cada 100")
plt.legend()
plt.show()'''), md('''
Apuntando justo al borde, das menos de la mitad de las veces, tiembles lo que tiembles. Con buen pulso (verde) da igual apuntar a cualquier parte de dentro. Con mal pulso (rojo) ni el centro te asegura nada, unos dos de cada tres, pero es lo mejor que hay: cada paso hacia el borde cuesta aciertos.

Por eso los gestos de P5.1 que habían acertado una vez valían tan distinto: unos estaban en medio de la isla, y otros, en la orilla. A un gesto que aguanta sus propios errores se le llama **robusto**, y vale mucho más que uno perfecto que no perdona.
'''), md('''
## 7. Y la cámara, ¿qué pinta aquí?

La nota sale de una foto, así que también **se equivoca**. Imagina un ojo que 2 de cada 100 veces ve luz donde no la hay. En 300 intentos al azar habrá unos 12 aciertos buenos… y unos 6 falsos. Un tercio de los finalistas son mentira.

¿Lo arregla repetir? Sí: un gesto falso, repetido 10 veces, no vuelve a dar luz casi nunca. **Repetir limpia a la vez la suerte del dedo y los errores del ojo.**
'''), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| «4 de cada 100, luego con 25 basta» | 1 de cada 3 veces, nada | `1 - (1 - p) ** n` |
| Quedarse con lo que funcionó una vez | Puede valer casi cero | Repetir |
| Enseñar la nota con la que elegiste | Sale inflada | Examen nuevo |
| Comparar 0,80 con 0,85 con 10 repeticiones | Es puro ruido | Mirar la duda: ± 0,13 |

## 9. Qué está simplificado

- **Los intentos son independientes** y el timbre no cambia. Si se desgastara, el valor de ayer no serviría hoy.
- **La isla no es un círculo.** En P5.1 tiene cuatro dimensiones y una forma rara. La media de los que aciertan suele caer dentro, pero si la isla tuviera forma de herradura, caería en el agua. Por eso `pulir` comprueba antes de cambiar.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `AZAR.binomial(n, p, 20000)` | Tira 20.000 veces una tanda de `n` monedas que salen cara con probabilidad `p`, y cuenta las caras |
| `AZAR.choice(premio, size=…, p=p)` | Elige premios al azar, cada uno con su probabilidad |
| `diana(donde, temblor)` | Dos mil tiros temblorosos, y qué parte cae a menos de 1 del centro |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Recompensa escasa | Cuando casi todos los intentos dan 0, y no hay de qué aprender |
| Valor esperado | La suma de cada premio por su probabilidad |
| Error típico de la media | Cuánto baila una media según las veces que repites |
| Maldición del ganador | El mejor de muchos parece mejor de lo que es |
| Robusto | Que sigue funcionando aunque algo salga un poco mal |

**Sigue en P5.2.** Un mando que gira, y una pregunta nueva en cada intento: hoy, a 30 grados; mañana, a 75.
''')]
