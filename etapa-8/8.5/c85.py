"""El cuaderno C8.5: cadenas de pasos, reintentos, cuello de botella, cuánto se puede prometer con pocas pruebas y paradas. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

C = [md(r'''
# C8.5 · Diez pasos buenos

**Etapa 8, tiene brazo. Cuaderno de ciencia.** Acompaña a P8.5.

## Qué vas a entender hoy

Las cuentas de un jefe de fábrica. No hay ni una fórmula difícil, y sin embargo casi todo el mundo se equivoca al hacerlas de cabeza:

1. Por qué diez pasos que salen bien 95 veces de cada 100 hacen, juntos, un trabajo **malo**.
2. Cuánto arregla un **segundo intento**.
3. Por qué correr más en el paso equivocado no sirve de nada.
4. Has hecho 20 piezas sin fallar. ¿Cuánto puedes **prometer**?
5. Lo que cuesta de verdad que el robot se pare.

Hay cinco «✏ Tu turno». Calcula hora y media; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("Tiras dos dados. ¿Cuántas veces de cada 36 salen dos seises?", "Una: 1/6 por 1/6 (C2.4)."),
    ("Sacas 8 de 10. ¿Eres mejor que uno que saca 7?", "No se sabe: con tan pocas pruebas manda la suerte (C5.8)."),
    ("¿Cómo se sacan las piezas buenas por hora?", "3600 entre el ciclo, por la parte que sale bien (P8.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + '''
print("Taller listo.")
''', True), md(r'''
## 2. La cadena

Mirar, acercarse, cerrar, subir, llevar, bajar, abrir. Para que la pieza salga bien, tiene que salir bien **todo**. Y las probabilidades de cosas que tienen que pasar todas se **multiplican**:

$$\text{sale bien} = p \cdot p \cdot p \cdots = p^{\text{pasos}}$$
'''), *turno('''
`p ** pasos`.
''', '''def toda_la_cadena(p, pasos):
    return ...

comprueba([limpio(respuesta_de(toda_la_cadena, *q), 2) for q in [(0.5, 2), (0.9, 1), (1.0, 50)]] if hecho(toda_la_cadena, 0.5, 2) else Ellipsis, [0.25, 0.9, 1.0])
listo_1 = hecho(toda_la_cadena, 0.5, 2)
if listo_1:
    print("de cada 100 piezas, salen bien:")
    print("cada paso sale bien     3 pasos    7 pasos   10 pasos   30 pasos")
    for p in [0.9, 0.95, 0.99, 0.999]:
        print(f"{con_coma(100 * p):>10} de 100 " + "".join(f"{round(100 * toda_la_cadena(p, pasos)):>11}" for pasos in [3, 7, 10, 30]))
    pasos = np.arange(1, 41)
    plt.figure(figsize=(8, 3.2))
    for p, color in [(0.9, ROJO), (0.95, AZUL), (0.99, VERDE)]:
        plt.plot(pasos, 100 * toda_la_cadena(p, pasos), color=color, linewidth=3, label=f"cada paso, {round(100 * p)} de 100")
    plt.xlabel("pasos que tiene el trabajo")
    plt.ylabel("salen bien, de 100")
    plt.ylim(0, 100)
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return p ** pasos'''],
    "`p ** pasos`.",
    """95 de cada 100 suena muy bien. Pero con siete pasos, que son los de una pieza corriente, 3 de cada 10 salen mal. Con treinta pasos, 8 de cada 10. **El trabajo largo castiga al que es solo bueno.**

Mira la última fila. Cuando cada paso falla una vez de cada mil, 30 pasos salen bien 97 veces de cada 100. Por eso en la industria se pelea por los decimales.""",
    titulo="Todos a la vez"), md('''
> **Para recordar:** un robot que hace trabajos largos necesita pasos casi perfectos, o darse cuenta de cuándo ha fallado uno.

## 3. Otra oportunidad

Lo segundo es más barato. En P8.5, si la mano notaba que iba de vacío, volvía a intentarlo. ¿Cuánto se gana?

Dale la vuelta a la pregunta: ¿cuándo falla con dos intentos? Cuando fallan **los dos**.
'''), *turno('''
Falla un intento con probabilidad `1 - p`. Fallan todos con `(1 - p) ** intentos`. Así que sale bien `1 - (1 - p) ** intentos`.
''', '''def con_varios_intentos(p, intentos):
    return ...

comprueba([limpio(respuesta_de(con_varios_intentos, *q), 3) for q in [(0.5, 1), (0.5, 2), (0.9, 3)]] if hecho(con_varios_intentos, 0.5, 1) else Ellipsis, [0.5, 0.75, 0.999])
listo_2 = listo_1 and hecho(con_varios_intentos, 0.5, 1)
if listo_2:
    print("Un trabajo de 7 pasos, y cada paso sale bien 90 de cada 100 veces:")
    for intentos in [1, 2, 3]:
        paso = con_varios_intentos(0.9, intentos)
        print(f"   con {intentos} intento{'s' if intentos > 1 else ' '} por paso: el paso sale {con_coma(100 * paso)} de 100, y el trabajo entero, {round(100 * toda_la_cadena(paso, 7))}")
    azar = np.random.default_rng(0)
    veces = [next(n for n in range(1, 50) if azar.random() < 0.9) for vez in range(20000)]
    print(f"¿Y el tiempo? De media hacen falta {con_coma(np.mean(veces), 2)} intentos por paso")''', [
    '''    return 1 - (1 - p) ** intentos'''],
    "`1 - (1 - p) ** intentos`.",
    """De 48 a **93** con solo permitir un segundo intento en cada paso. Sin motores nuevos y sin una cámara mejor. Y en tiempo casi no cuesta: un 11 % más, porque la mayoría de las veces no hace falta.

Pero hay una condición, y es la que se olvida: el robot tiene que **enterarse** de que ha fallado. Por eso en P8.5 sopesaba al subir. Un robot que no se da cuenta no puede repetir.""",
    titulo="Que fallen todos"), md('''
## 4. El cuello de botella

Una botella se vacía a la velocidad de su cuello. Da igual lo ancha que sea la panza.

En P8.5 mediste en qué se iban los segundos. Supón que compras una muñeca carísima que hace **un** paso el doble de rápido. ¿Cuánto ganas en total?
'''), *turno('''
Al total le quitas lo que duraba el paso y le pones lo que dura ahora: `total - paso + paso / veces`.
''', '''def ciclo_nuevo(total, paso, veces):
    return ...

comprueba([limpio(respuesta_de(ciclo_nuevo, *q)) for q in [(10.0, 4.0, 2), (10.0, 1.0, 2), (10.0, 4.0, 1)]] if hecho(ciclo_nuevo, 10.0, 4.0, 2) else Ellipsis, [8.0, 9.5, 10.0])
listo_3 = listo_2 and hecho(ciclo_nuevo, 10.0, 4.0, 2)
if listo_3:
    trabajo = {"mirar": 1.3, "coger": 3.15, "llevar": 1.7, "dejar": 1.6}          # los segundos de P8.5
    total = sum(trabajo.values())
    print(f"Ahora: {con_coma(total)} segundos por pieza, {round(3600 / total)} por hora")
    for paso, dura in trabajo.items():
        doble, infinito = ciclo_nuevo(total, dura, 2), ciclo_nuevo(total, dura, 1e9)
        print(f"   «{paso}» el doble de rápido: {round(3600 / doble)} por hora. Y si no tardara nada: {round(3600 / infinito)}")''', [
    '''    return total - paso + paso / veces'''],
    "`total - paso + paso / veces`.",
    """La muñeca carísima en `mirar` te da 42 piezas más por hora. En `coger`, 118. El mismo dinero.

Y fíjate en la última columna. Aunque `mirar` no tardara **nada**, no pasarías de 558. Es su techo. Antes de gastar en un paso, mira su techo.""",
    titulo="Un paso más rápido"), md('''
**Buen sitio para parar.**
'''), md(r'''
## 5. ¿Cuánto puedes prometer?

El hito de P8.5 eran 20 piezas seguidas. Las has hecho. Llamas al cliente y le dices: «no falla nunca».

Cuidado. Imagina un robot que falla **1 de cada 10**. ¿Puede hacer 20 seguidas sin fallar? Claro: con suerte. Vamos a ver con cuánta.
'''), code('''azar = np.random.default_rng(1)
print("si de verdad falla...   hace 20 seguidas sin fallar")
for falla in [0.01, 0.05, 0.10, 0.15, 0.30]:
    seguidas = (azar.random((20000, 20)) > falla).all(axis=1).mean()
    print(f"{round(100 * falla):>10} de cada 100 {con_coma(100 * seguidas):>18} de cada 100 veces")'''), md(r'''
Un robot que falla el 10 % pasa la prueba una de cada ocho veces. ¡Y uno del 15 %, casi 4 de cada 100!

Hay una regla de bolsillo muy buena, y muy poco conocida: **la regla del tres**. Si has hecho `n` pruebas y **ninguna** ha fallado, lo más que puedes prometer (con 95 de cada 100 de confianza) es que falla menos de

$$\frac{3}{n}$$
'''), *turno('''
`3 / n`.
''', '''def lo_que_puedo_prometer(n):
    return ...

comprueba([limpio(respuesta_de(lo_que_puedo_prometer, n), 3) for n in [3, 30, 300]] if hecho(lo_que_puedo_prometer, 30) else Ellipsis, [1.0, 0.1, 0.01])
listo_4 = listo_3 and hecho(lo_que_puedo_prometer, 30)
if listo_4:
    for n in [20, 100, 300, 1000, 10000]:
        minutos = n * 7.5 / 60
        tiempo = f"{con_coma(minutos)} minutos" if minutos < 60 else f"{con_coma(minutos / 60)} horas"
        print(f"{n:>6} piezas sin un fallo ({tiempo} de trabajo): falla menos de {con_coma(100 * lo_que_puedo_prometer(n), 2)} de cada 100")''', [
    '''    return 3 / n'''],
    "`3 / n`.",
    """Con las 20 piezas de P8.5, que cuestan dos minutos y medio, solo puedes prometer que falla menos de 15 de cada 100. ¡Y no ha fallado ninguna!

Para prometer un 1 %, 300 piezas seguidas. Para un 0,03 %, casi un día entero. Por eso las pruebas de aceptación de una máquina duran días, y por eso el proyecto de la etapa 13 pide una hora entera sin ayuda.""",
    titulo="La regla del tres"), md(r'''
## 6. Lo que cuesta pararse

Queda lo peor. A veces el robot no falla una pieza: se **para**. Y alguien tiene que dejar lo que está haciendo, venir, ver qué pasa y ponerlo en marcha.

La parte del tiempo que está trabajando de verdad se llama **disponibilidad**:

$$\text{disponibilidad} = \frac{\text{lo que aguanta sin pararse}}{\text{lo que aguanta} + \text{lo que se tarda en arreglarlo}}$$
'''), *turno('''
`aguanta / (aguanta + arreglo)`.
''', '''def disponible(aguanta, arreglo):
    return ...

comprueba([limpio(respuesta_de(disponible, *q), 2) for q in [(60.0, 60.0), (90.0, 10.0)]] if hecho(disponible, 60.0, 60.0) else Ellipsis, [0.5, 0.9])
listo = listo_4 and hecho(disponible, 60.0, 60.0)
if listo:
    print("Un robot que hace una pieza cada 7,5 segundos: 480 por hora, si no se parara")
    for nombre, aguanta, arreglo in [("rápido y delicado: se para cada 20 minutos, y tardan 10 en venir", 20, 10), ("el mismo, pero con alguien al lado: tardan 1 minuto", 20, 1), ("un 20 % más lento, y se para una vez por turno", 480 * 1.0, 10)]:
        por_hora = 480 * (0.8 if "lento" in nombre else 1) * disponible(aguanta, arreglo)
        print(f"   {nombre}: {round(por_hora)} por hora")''', [
    '''    return aguanta / (aguanta + arreglo)'''],
    "`aguanta / (aguanta + arreglo)`.",
    """El rápido parece mejor, y pierde un tercio del día esperando a que venga alguien. El lento, que no se para, lo adelanta. Y el mejor de los tres es el rápido con una persona al lado… si puedes pagar una persona que esté al lado.

No hay una respuesta buena para todas las fábricas. Pero ya sabes qué tres números hay que preguntar: cuánto tarda, cuánto falla y cuánto se para.""",
    titulo="Trabajando de verdad"), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Sumar las probabilidades de los pasos | Sale más de 100 | Si tienen que pasar **todas**, se multiplican |
| Hacer más rápido el paso más fácil de acelerar | Un dineral para ganar un segundo | Mide primero, y ve al que más tarda |
| Prometer con 20 pruebas | El primer lunes malo te deja mal | La regla del tres |
| Contar solo las piezas malas | Se te escapan las paradas | Mira las buenas por hora, del turno **entero** |

## 8. Qué está simplificado

- **Los fallos casi nunca son independientes.** Si la luz cambia, fallan todas las piezas de la tarde. Multiplicar supone que cada paso va por su cuenta.
- **El segundo intento no siempre es como el primero.** Si falló porque la pieza es rara, volverá a fallar.
- **La regla del tres sale de resolver** `(1 - f) ** n = 0,05`. Es una aproximación muy buena desde unas 30 pruebas. Con 20 da 15 de cada 100, y la cuenta exacta, 14.
- **En las fábricas** las tres cuentas se multiplican en un solo número: disponibilidad, velocidad y calidad. Se llama OEE. Un 85 % se considera muy bueno.
'''), md('''
## 9. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Cuello de botella | El paso que marca el ritmo de todo el trabajo |
| Fiabilidad | La probabilidad de que salga bien |
| Regla del tres | Sin fallos en `n` pruebas, falla menos de 3 / n |
| Disponibilidad | La parte del tiempo que está en marcha |
| MTBF y MTTR | En inglés: lo que aguanta sin pararse, y lo que se tarda en arreglarlo |

**Sigue en P8.6**: una red que aprende justo lo que a las reglas les falta.
''')]
