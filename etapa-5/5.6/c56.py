"""El cuaderno C5.6: hasta dónde fiarse de una opinión y por qué los pasos grandes son peligrosos. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import ANTORCHA, HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. Un intento de veinte pasos en el que sabemos la verdad ---
AZAR = np.random.default_rng(56)
GAMMA = 0.95
VERDAD = 0.5                                                 # lo que de verdad aporta la primera decisión

def un_intento(cuanto_falla):
    """Premios de puro azar, salvo medio punto que aporta la primera decisión. Lo normal es 0 en todas partes, pero quien opina se equivoca."""
    premios = AZAR.normal(size=20)
    premios[0] += VERDAD
    opiniones = np.append(cuanto_falla * AZAR.normal(size=20), 0.0)                  # 20 opiniones, y un 0 para cuando se acaba
    opiniones[0] = 0.0
    return premios, opiniones

# --- T. Otra diana, en el 0,3 ---
ANCHO = 0.5

def premio(x):
    return 10 - 8 * (x - 0.3) ** 2

print("Taller listo.")
'''

C = [md(r'''
# C5.6 · Fiarse de una opinión

**Etapa 5, mueve cosas. Cuaderno de ciencia.** Acompaña a P5.6.

## Qué vas a entender hoy

PPO tiene dos ideas dentro, y las dos van de lo mismo: **cuánto fiarse**.

1. Cuánto fiarse de la red que opina: la mezcla que usan todos los programas profesionales, llamada **GAE**.
2. Cuánto fiarse de las pruebas viejas: por qué el cociente funciona, y cuándo deja de funcionar.
3. Qué significan los números que hay que elegir cuando uses PPO en serio.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es la ventaja?", "Lo que ha salido menos lo que se esperaba (P5.6)."),
    ("¿Cómo se corregía una nota en C5.4 sin esperar al final?", "Con la sorpresa: premio más lo que vale el sitio al que llegas, menos lo que valía el de antes."),
    ("¿Qué es la varianza?", "Lo que se desvían entre sí las opiniones (C5.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + ANTORCHA + CORRECTOR + EXTRA, True), md(r'''
## 2. Esperar al final, o preguntar por el camino

Quieres saber si una decisión fue buena. Hay dos maneras.

**Esperar al final.** Sumas todo lo que vino después. No engaña a nadie, pero lleva dentro el azar de los veinte pasos siguientes, que no tienen nada que ver con tu decisión.

**Preguntar en el paso siguiente.** Miras el premio que te has llevado y le preguntas a la que opina cuánto vale el sitio nuevo. Casi no hay azar. Pero si la que opina se equivoca, te equivocas con ella.

La segunda es la **sorpresa** de C5.4:

$$\text{sorpresa} = \text{premio} + \gamma \cdot \text{opinión del sitio nuevo} - \text{opinión del sitio de antes}$$
'''), *turno('''
Escribe la sorpresa de un paso.
''', '''def sorpresa(premio_ahora, opinion_antes, opinion_despues):
    return ...

comprueba(limpio(respuesta_de(sorpresa, 1.0, 2.0, 3.0)), 1.85)
listo_1 = hecho(sorpresa, 1.0, 1.0, 1.0)''', [
    '''    return premio_ahora + GAMMA * opinion_despues - opinion_antes'''],
    "`premio_ahora + GAMMA * opinion_despues - opinion_antes`.",
    "Un premio de 1, y pasas de un sitio que valía 2 a uno que vale 3: vas mejor de lo previsto.",
    titulo="Un paso y una pregunta"), md(r'''
## 3. Ni lo uno ni lo otro

¿Y si se mezclan? Se suman las sorpresas de los pasos siguientes, cada vez con menos peso. Cuánto menos, lo dice un número entre 0 y 1, $\lambda$ (la letra griega **lambda**):

- $\lambda = 0$: solo la primera sorpresa. Te fías del todo de la opinión.
- $\lambda = 1$: todas. Las opiniones de en medio se cancelan entre sí, y queda «esperar al final».

Se calcula de atrás hacia delante, igual que las notas de P5.5.
'''), *turno('''
La ventaja de cada paso es su sorpresa, más `GAMMA * lam` por la ventaja del paso siguiente, que está en `despues`.
''', '''def ventajas_mezcladas(premios, opiniones, lam):
    """GAE. Las opiniones llevan una de más al final: la del sitio donde acaba el intento."""
    ventajas, despues = np.zeros(len(premios)), 0.0
    for paso in reversed(range(len(premios))):
        una = sorpresa(premios[paso], opiniones[paso], opiniones[paso + 1])
        despues = ...
        if despues is ...:
            return Ellipsis
        ventajas[paso] = despues
    return ventajas

listo_2 = listo_1 and hecho(ventajas_mezcladas, np.ones(2), np.zeros(3), 0.5)
comprueba([limpio(v) for v in ventajas_mezcladas(np.array([1.0, 1.0, 1.0]), np.zeros(4), 0.0)] + [limpio(ventajas_mezcladas(np.array([0.0, 100.0]), np.zeros(3), 1.0)[0])] if listo_2 else Ellipsis, [1.0, 1.0, 1.0, 95.0])
if listo_2:
    lambdas = np.linspace(0, 1, 11)
    plt.figure(figsize=(7, 3.4))
    for cuanto_falla, color in [(0.0, VERDE), (1.0, AZUL), (3.0, ROJO)]:
        intentos = [un_intento(cuanto_falla) for vez in range(600)]
        errores = [np.sqrt(np.mean([(ventajas_mezcladas(p, o, lam)[0] - VERDAD) ** 2 for p, o in intentos])) for lam in lambdas]
        plt.plot(lambdas, errores, "o-", color=color, label=f"quien opina falla en {con_coma(cuanto_falla, 0)}")
        print(f"Si quien opina falla en {con_coma(cuanto_falla, 0)}: lo mejor es lambda = {con_coma(lambdas[int(np.argmin(errores))])}, con un error de {con_coma(min(errores), 2)}. Esperando al final, {con_coma(errores[-1], 2)}")
    plt.xlabel("lambda: 0, fiarse de la opinión; 1, esperar al final")
    plt.ylabel("error al medir la ventaja")
    plt.legend()
    plt.show()''', [
    '''        despues = una + GAMMA * lam * despues'''],
    "`una + GAMMA * lam * despues`.",
    "Mira dónde está lo más bajo de cada raya. Si quien opina acierta, lo mejor es fiarse del todo. Si se equivoca un poco, conviene mezclar. Y aunque se equivoque **muchísimo** (la roja), esperar hasta el final sigue siendo lo peor de todo: el azar de veinte pasos hace más daño que un mal consejero.",
    titulo="Un poco de cada"), md('''
El valor que usa casi todo el mundo es **0,95**: fiarse poco, pero algo. En P5.6 pusimos 1, esperar al final, para no meter otra pieza. Lo probé después con 0,9 y cinco semillas, con 3.200 intentos cada una: 94, 96, 84, 96 y 92 aciertos de cada 100. Con 1, y los mismos intentos, habían sido entre 84 y 93. Algo mejor, quizá; con cinco semillas no pondría la mano en el fuego.

> **Para recordar:** una opinión con algo de error vale más que una verdad con muchísimo ruido. Cuánto más, depende de lo buena que sea la opinión.

**Buen sitio para parar.**
'''), md(r'''
## 4. Sacar partido a pruebas viejas

Has hecho muchas pruebas con la idea puesta en el 0. Ahora te preguntas: ¿cuánto ganaría si mi idea fuera el 0,3? Podrías ir y probar. O podrías **repasar las que ya tienes**, dando más peso a las que serían más frecuentes con la idea nueva.

Ese peso es el cociente de P5.6: cuántas veces más probable sería cada prueba.
'''), *turno('''
Escribe la cuenta: la media de cada nota por su cociente.
''', '''def repasar(notas, cocientes):
    return ...

def cocientes_de(acciones, idea_vieja, idea_nueva):
    """Cuántas veces más probable es cada acción con la idea nueva que con la vieja."""
    return np.exp(((acciones - idea_vieja) ** 2 - (acciones - idea_nueva) ** 2) / (2 * ANCHO ** 2))

comprueba(limpio(respuesta_de(repasar, np.array([10.0, 4.0]), np.array([1.5, 0.5]))), 8.5)
listo_3 = listo_2 and hecho(repasar, np.ones(2), np.ones(2))
if listo_3:
    print("idea nueva   de verdad   repasando 100 pruebas viejas   se desvía")
    for nueva in [0.0, 0.1, 0.3, 0.6, 1.0, 1.5]:
        salen = []
        for vez in range(2000):
            acciones = ANCHO * AZAR.normal(size=100)         # pruebas hechas con la idea en el 0
            salen.append(repasar(premio(acciones), cocientes_de(acciones, 0.0, nueva)))
        print(f"{con_coma(nueva):>8} {con_coma(10 - 8 * ((nueva - 0.3) ** 2 + ANCHO ** 2), 2):>12} {con_coma(np.mean(salen), 2):>18} {con_coma(np.std(salen), 2):>21}")''', [
    '''    return (notas * cocientes).mean()'''],
    "`(notas * cocientes).mean()`.",
    "Con ideas cercanas acierta de pleno, y sin hacer ni una prueba nueva. A partir de 1, se vuelve loca: casi ninguna prueba vieja cae por allí, y las dos o tres que caen pesan una barbaridad. **Las pruebas viejas valen mientras no te alejes.** Ese es el porqué del tope.",
    titulo="Repasar sin probar"), md('''
## 5. Lo que pasa si exprimes de más

Vamos a verlo entero. Veinte pruebas con ruido, una sola vez, y a exprimirlas: 150 pasos de corrección con los mismos datos. En cada paso miramos cuánto ganaría **de verdad** la idea que lleva.

Y lo hacemos dos veces: cuando hay que decidir **un** número, y cuando hay que decidir **cinco** a la vez.

La **fracción topada** es lo que se vigila en los entrenamientos de verdad: de cada 100 decisiones, cuántas se han salido ya del margen.
'''), *turno('''
Devuelve qué parte de los cocientes se aleja del 1 más de `tope`: `(np.abs(cocientes - 1) > tope)` da unos y ceros, y su `.mean()` es la fracción.
''', '''def fraccion_topada(cocientes, tope=0.2):
    return ...

comprueba(limpio(respuesta_de(fraccion_topada, np.array([1.0, 1.1, 1.5, 0.5]))), 0.5)
if listo_3 and hecho(fraccion_topada, np.ones(2)):
    def exprimir(tope, numeros, pasos=150, manos=300):
        """Trescientas manos, cada una con sus veinte pruebas, y a corregir siempre con ellas. Devuelve lo que ganarían de verdad en cada paso, y lo topado."""
        def de_verdad(x):
            return 10 - 8 * ((x - 0.3) ** 2).sum(axis=-1)    # la diana está en el 0,3 en todos los números

        acciones = ANCHO * AZAR.normal(size=(manos, 20, numeros))
        notas = de_verdad(acciones) + 4 * AZAR.normal(size=(manos, 20))
        ventajas = torch.tensor((notas - notas.mean(axis=1, keepdims=True)) / notas.std(axis=1, keepdims=True))
        acciones = torch.tensor(acciones)
        ideas = torch.zeros((manos, 1, numeros), dtype=torch.float64, requires_grad=True)              # una idea por mano; no se mezclan
        optimizador = torch.optim.Adam([ideas], lr=0.02)
        gana, topado = [], []
        for paso in range(pasos):
            cociente = torch.exp(((acciones ** 2 - (acciones - ideas) ** 2) / (2 * ANCHO ** 2)).sum(axis=-1))
            gana.append(de_verdad(ideas.detach().numpy()).mean())
            topado.append(100 * fraccion_topada(cociente.detach().numpy(), 0.2))
            optimizador.zero_grad()
            (-torch.min(cociente * ventajas, cociente.clamp(1 - tope, 1 + tope) * ventajas).mean(axis=1).sum()).backward()
            optimizador.step()
        return gana, topado

    fig, cuadros = plt.subplots(1, 3, figsize=(13, 3))
    for cuadro, numeros in zip(cuadros, [1, 5]):
        for tope, color, nombre in [(1000.0, ROJO, "sin tope"), (0.2, VERDE, "con tope")]:
            gana, topado = exprimir(tope, numeros)
            cuadro.plot(gana, color=color, linewidth=2, label=nombre)
            print(f"{numeros} número(s), {nombre}: empieza en {con_coma(gana[0])}, llega a {con_coma(max(gana))} y acaba en {con_coma(gana[-1])}. Topadas al final, {round(topado[-1])} de cada 100")
        cuadro.set_title(f"decidiendo {numeros} número(s)", fontsize=10)
        cuadro.set_xlabel("pasos con las mismas 20 pruebas")
    cuadros[0].set_ylabel("lo que ganaría de verdad")
    cuadros[0].legend()
    for tope, color in [(1000.0, ROJO), (0.2, VERDE)]:
        cuadros[2].plot(exprimir(tope, 5)[1], color=color, linewidth=2)
    cuadros[2].set_title("topadas de cada 100, con 5 números", fontsize=10)
    cuadros[2].set_xlabel("pasos")
    plt.show()''', [
    '''    return (np.abs(cocientes - 1) > tope).mean()'''],
    "`(np.abs(cocientes - 1) > tope).mean()`.",
    "Mira la raya roja: sube muy bien al principio… y luego cae. Con un solo número, pierde todo lo ganado. Con cinco, acaba **mucho peor que al empezar**: se ha estudiado de memoria el azar de esas veinte pruebas. La verde sube algo menos, y ahí se queda. Alguien dirá: pues para en lo más alto de la roja. Pero esa curva la vemos porque aquí conocemos la verdad. En un entrenamiento real no se ve. El tope renuncia a lo más alto, y a cambio no se cae. Y una red no tiene cinco números: la nuestra tiene 1.346.",
    titulo="El limón"), md('''
## 6. Los mandos de PPO

Cuando uses PPO en un trabajo, no lo escribirás a mano: usarás una biblioteca, y te preguntará por estos números. Ya los conoces todos.

| Cómo lo llaman | Qué es | En P5.6 |
|---|---|---|
| `learning_rate` | El tamaño del paso | 0,002 |
| `n_steps` × `n_envs` | Cuántas decisiones por tanda | 25 × 32 |
| `batch_size` | De cuántas en cuántas se corrige | 200 |
| `n_epochs` | Cuántas vueltas a los mismos datos | 10 |
| `gamma` | La paciencia | 0,95 |
| `gae_lambda` | Cuánto fiarse de la que opina | 1 |
| `clip_range` | El tope | 0,2 |

Y dos números que se vigilan **mientras** entrena:

- `clip_fraction`: la fracción topada. Si anda por encima de 0,3, va demasiado deprisa.
- `explained_variance`: cuánto acierta la que opina. Cerca de 1, muy bien; cerca de 0, opina al tuntún.

Son orientaciones de oficio, no leyes.
'''), md('''
## 7. Y la cámara, ¿qué pinta aquí?

Una vuelta de tuerca muy usada con robots que miran. La que opina **se tira** al acabar el entrenamiento: nunca viaja al robot. Entonces puede hacer trampa.

- A la que hace se le da solo lo que tendrá de verdad: la **foto**.
- A la que opina, lo que sabe el simulador: dónde está el cubo al milímetro, cuánto pesa, cuánto resbala.

La que opina juzga con toda la información, y así enseña mejor a la que solo ve. Es como aprender a conducir con un profesor que lleva el mapa. Con ese truco aprendió una mano de robot a girar un cubo mirándolo con cámaras, en 2018. Lo usaremos en la etapa 6.
'''), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Fiarse del todo de una opinión recién nacida | Al principio no sabe nada | Lambda cerca de 1 |
| Dar 100 vueltas a cada tanda porque «sale gratis» | Se estudia el azar de memoria | Entre 3 y 10 vueltas |
| Quitar el tope porque va lento | Un día se hunde, y no vuelve | Más manos a la vez, no más prisa |
| Mirar solo el premio | No sabes por qué falla | Mira también lo topado y lo que acierta la que opina |

## 9. Qué está simplificado

- **El tope no es una garantía.** Frena, pero la red puede pasarse un poco en un paso. Su hermano mayor, TRPO, sí ponía un límite estricto; es más complicado y no funciona mucho mejor.
- **En el apartado 3**, las equivocaciones de quien opina son azar puro. Una red se equivoca de forma parecida en situaciones parecidas, y eso engaña más.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `un_intento(cuanto_falla)` | Veinte premios al azar y las opiniones de alguien que se equivoca esa cantidad |
| `np.append(lista, 0.0)` | La lista con un elemento más al final |
| `np.argmin(errores)` | La posición del menor |
| `cociente.clamp(a, b)` | Recorta: lo que baja de `a` se queda en `a`, y lo que pasa de `b`, en `b` |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| GAE | *Generalized advantage estimation*: la mezcla de sorpresas |
| Lambda | Cuánto se espera antes de fiarse de la opinión |
| Fracción topada | Cuántas decisiones se han salido del margen |
| Sesgo | Equivocarse siempre hacia el mismo lado, por fiarse de quien no debías |

**Sigue en P5.7.** PPO exprime cada tanda diez veces, y luego la tira. ¿Y si no se tirara nada nunca?
''')]
