"""El cuaderno C9.1: grados de libertad y restricciones, la fuerza que sirve y la que estorba, cuándo se atasca, y por qué ceder demasiado hace temblar. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
print("Taller listo.")
'''

C = [md(r'''
# C9.1 · Lo que deja hacer

**Etapa 9, usa mecanismos. Cuaderno de ciencia.** Acompaña a P9.1.

## Qué vas a entender hoy

En P9.1, la mano abrió cajones sin saber hacia dónde salían. Ceder un poco funcionaba muy bien. Ceder mucho, fatal. Hoy, el porqué:

1. Cuántas cosas te deja hacer un mecanismo. Se cuentan, y casi siempre es **una**.
2. Qué parte de tu fuerza sirve, y qué parte solo estorba.
3. Por qué un cajón se **atasca**, por muy fuerte que tires.
4. Por qué ceder demasiado hace temblar. Es la misma cuenta que hacía que una red no aprendiera.

Hay cinco «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Cuántos números hacen falta para decir dónde está una mano y cómo está girada?", "Seis: tres de sitio y tres de giro (C8.1)."),
    ("¿Qué es el rozamiento?", "La fuerza que se opone a que algo resbale. Crece con lo que aprietas (C4.4)."),
    ("Si el paso de aprendizaje es demasiado grande, ¿qué pasa?", "Se pasa de largo, cada vez más lejos (C3.3)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + EXTRA, True), md('''
## 2. Contar lo que te deja

Una pieza suelta en el aire puede hacer **seis** cosas: ir en tres direcciones y girar de tres maneras. Se llaman **grados de libertad**. Cada mecanismo te quita unas cuantas, y a cada cosa que te quita se le llama **restricción**.
'''), *turno('''
Lo que te queda: 6 menos las que te quitan. `6 - restricciones`.
''', '''def libertades(restricciones):
    return ...

comprueba([limpio(respuesta_de(libertades, r)) for r in [0, 5]] if hecho(libertades, 0) else Ellipsis, [6, 1])
listo_1 = hecho(libertades, 0)
if listo_1:
    print(f"{'qué':<22} {'te quita':>9} {'te deja':>8}")
    for nombre, quita, deja in [("un dado en el aire", 0, "todo"), ("un dado en la mesa", 3, "resbalar en dos direcciones y girar sobre sí mismo"), ("una bola en su cuenco", 3, "girar de tres maneras, sin irse"),
                                ("un cajón", 5, "salir y entrar"), ("una puerta", 5, "girar en la bisagra"), ("la tapa de un tarro", 5, "girar y subir a la vez, siempre juntas"), ("algo pegado", 6, "nada")]:
        print(f"{nombre:<22} {quita:>9} {libertades(quita):>8}   {deja}")''', [
    '''    return 6 - restricciones'''],
    "`6 - restricciones`.",
    "Casi todos los mecanismos de una casa te dejan **una** sola cosa. Eso es una buena noticia para la mano: solo hay una cosa que averiguar. Y fíjate en la tapa: gira y sube, pero cuenta como una, porque no puede hacer una sin la otra. La verás en 9.3.",
    titulo="Seis menos"), md(r'''
## 3. La fuerza que sirve

Tiras con 20 newtons, pero no justo por donde sale el cajón, sino torcido un ángulo $a$. Tu fuerza se parte en dos, como el peso en la rampa de C4.4:

- la que va por la guía, $20 \cos a$: esa abre;
- la que va de lado, $20 \sin a$: esa aprieta el cajón contra la madera.
'''), *turno('''
Devuelve las dos, en este orden: `fuerza * np.cos(angulo), fuerza * np.sin(angulo)`. El ángulo ya viene en radianes.
''', '''def partir(fuerza, angulo):
    return ...

comprueba(numeros(respuesta_de(partir, 20.0, np.radians(30)), 1) if hecho(partir, 20.0, 0.5) else Ellipsis, [17.3, 10.0])
listo_2 = listo_1 and hecho(partir, 20.0, 0.5)
if listo_2:
    print("tiras torcido     abre con     aprieta de lado con     (tirando con 20 newtons)")
    for grados in [0, 10, 20, 30, 45, 60, 80]:
        abre, aprieta = partir(20.0, np.radians(grados))
        print(f"{grados:>6} grados {con_coma(abre):>12} N {con_coma(aprieta):>18} N")''', [
    '''    return fuerza * np.cos(angulo), fuerza * np.sin(angulo)'''],
    "`fuerza * np.cos(angulo), fuerza * np.sin(angulo)`.",
    "Con 10 grados de error apenas pierdes fuerza: abres con 19,7 de 20. Por eso nadie se fija. Pero ya estás apretando de lado con 3,5 newtons, y el cajón de verdad tiene rozamiento.",
    titulo="Dos trozos"), md(r'''
El rozamiento es lo que aprietas por un número que depende de los materiales, $\mu$ (se lee «mu», y lo viste en C4.4). Madera con madera vieja: 0,5. Entonces, para que se abra:

$$\cos a > \mu \sin a$$

Mira qué cosa más rara: la fuerza **no sale** en la cuenta. Está en los dos lados, y se va.
'''), *turno('''
Contesta si se abre: `np.cos(angulo) > mu * np.sin(angulo)`.
''', '''def se_abre(angulo, mu):
    return ...

comprueba([bool(respuesta_de(se_abre, np.radians(g), 0.5)) for g in [30, 80]] if hecho(se_abre, 0.5, 0.5) else Ellipsis, [True, False])
listo_3 = listo_2 and hecho(se_abre, 0.5, 0.5)
if listo_3:
    grados = np.arange(0, 91)
    print("materiales                      mu     se atasca a partir de")
    for nombre, mu in [("guía con ruedas", 0.05), ("madera encerada", 0.2), ("madera vieja", 0.5), ("madera hinchada por la humedad", 1.0)]:
        atasca = next((g for g in grados if not se_abre(np.radians(g), mu)), 90)
        print(f"{nombre:<30} {con_coma(mu, 2):>5} {atasca:>14} grados")
    plt.figure(figsize=(7, 3))
    for tiron, color in [(10, GRIS), (20, AZUL), (40, ROJO)]:
        abre, aprieta = partir(tiron, np.radians(grados))
        plt.plot(grados, np.maximum(abre - 0.5 * aprieta, 0), color=color, linewidth=3, label=f"tirando con {tiron} N")
    plt.xlabel("lo torcido que tiras (grados)")
    plt.ylabel("fuerza que queda para abrir (N)")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return np.cos(angulo) > mu * np.sin(angulo)'''],
    "`np.cos(angulo) > mu * np.sin(angulo)`.",
    "Las tres curvas acaban en el **mismo** sitio: 64 grados. Tirar el doble de fuerte no mueve ese punto. Si el cajón está atascado, la solución no es más fuerza: es tirar mejor. En ingeniería se llama autobloqueo, y a veces se busca a propósito: es lo que impide que un gato de coche se baje solo.",
    titulo="Atascado"), md('''
**Buen sitio para parar.**
'''), md(r'''
## 4. Ceder, pero no demasiado

La mano está sujeta por un brazo duro. Si la guía la aparta 1 milímetro de donde ella quiere ir, el brazo empuja para volver. Cuántos newtons por milímetro es la **dureza**, $k$. La medimos en el simulador para este brazo y esta mano, agarrada a la barra: unos **2,2 newtons por milímetro**.

En cada paso, la mano nota la fuerza $k \cdot x$ y se aparta $c \cdot k \cdot x$. Así que lo que le falta por ceder pasa de $x$ a

$$x - c \, k \, x = (1 - c \, k) \, x$$
'''), *turno('''
En cada paso, lo que falta se multiplica por ese número. Calcúlalo: `1 - cede * dureza`.
''', '''def por_cuanto(cede, dureza):
    return ...

comprueba([limpio(respuesta_de(por_cuanto, c, 2.0)) for c in [0.0, 0.25, 0.5, 1.5]] if hecho(por_cuanto, 0.5, 2.0) else Ellipsis, [1.0, 0.5, 0.0, -2.0])
listo_4 = listo_3 and hecho(por_cuanto, 0.5, 2.0)
DUREZA = 2.2
if listo_4:
    fig, cuadros = plt.subplots(1, 4, figsize=(13, 2.8), sharey=True)
    for cuadro, cede in zip(cuadros, [0.0, 0.5 / DUREZA, 1.8 / DUREZA, 2.2 / DUREZA]):
        falta = [10.0]
        for paso in range(12):
            falta.append(falta[-1] * por_cuanto(cede, DUREZA))
        cuadro.plot(falta, "o-", color=ROJO if abs(falta[-1]) >= 10 else VERDE, linewidth=2)
        cuadro.set_title(f"cede {con_coma(cede, 2)}: se multiplica por {con_coma(por_cuanto(cede, DUREZA))}", fontsize=9)
        cuadro.set_ylim(-40, 40)
        cuadro.set_xlabel("paso")
    cuadros[0].set_ylabel("milímetros que faltan por ceder")
    plt.show()''', [
    '''    return 1 - cede * dureza'''],
    "`1 - cede * dureza`.",
    """Cuatro mundos en una sola cuenta:

- **1:** no cede nada. El error se queda ahí, y la fuerza también.
- **Entre 0 y 1:** cada paso arregla una parte. Es lo que quieres.
- **Entre −1 y 0:** se pasa, vuelve, se pasa un poco menos… Tiembla, pero acaba bien.
- **Menos que −1:** se pasa **cada vez más**. Explota.""",
    titulo="El número que lo decide todo"), md(r'''
¿Te suena? Es la misma cuenta que el paso de aprendizaje de C3.3. Una red que corrige demasiado de golpe hace exactamente lo mismo que una mano que cede demasiado.

> **Para recordar:** corregir según lo que ves tiene un límite. El límite es $c < 2/k$. Cuanto más duro sea el mundo, menos puedes ceder en cada paso.
'''), *turno('''
Calcula ese límite: `2 / dureza`.
''', '''def limite_de_ceder(dureza):
    return ...

comprueba(limpio(respuesta_de(limite_de_ceder, 4.0)) if hecho(limite_de_ceder, 4.0) else Ellipsis, 0.5)
listo = listo_4 and hecho(limite_de_ceder, 4.0)
if listo:
    print(f"Con nuestro brazo, el límite de la cuenta es {con_coma(limite_de_ceder(DUREZA), 2)} mm por newton")
    print("contra qué                        dureza (N/mm)     lo más que puede ceder en cada paso")
    for nombre, k in [("una esponja", 0.5), ("nuestro brazo con la mano puesta", DUREZA), ("un brazo con pinza de acero", 20.0), ("metal contra metal", 200.0)]:
        print(f"{nombre:<33} {con_coma(k):>9} {con_coma(limite_de_ceder(k), 3):>25} mm por newton")''', [
    '''    return 2 / dureza'''],
    "`2 / dureza`.",
    """Vuelve a P9.1 y mira la montaña. La mano probó a ciegas, sin conocer esta cuenta. Con 0,5 los abría todos. Con 1, que ya pasa del límite, solo la mitad. Con 2, casi ninguno. **La cuenta y la experiencia dicen lo mismo.**

Y mira la última fila. Contra metal, casi no puede ceder en cada paso, así que tarda mucho en corregir. Por eso las manos de verdad llevan goma en las yemas. La goma es blanda, y le da tiempo al cerebro.""",
    titulo="Hasta dónde"), md('''
## 5. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| «No se abre: tiraré más fuerte» | Si está atascado, da igual | Tira en otra dirección |
| Controlar la posición contra algo duro | Un milímetro de error son muchos newtons | Cede, según la fuerza |
| Ceder mucho «para ir seguros» | Tiembla o explota | Menos de `2 / dureza`, y con margen |
| Olvidarse del cero del sensor | La mano cree que siempre la empujan | Apúntalo en el aire, antes de tocar |

## 6. Qué está simplificado

- **La cuenta supone que la mano obedece al instante.** La nuestra llega dos décimas tarde (C8.4). Con retraso, el límite de verdad es más bajo que el de la cuenta.
- **Los cajones de P9.1 no se atascan.** Su rozamiento es siempre de 6 newtons. Los de verdad rozan más cuanto más aprietas de lado, como en el apartado 3.
- **La dureza no es un solo número.** Cambia con la postura del brazo: estirado es más blando que recogido.

## 7. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Grado de libertad | Una de las cosas que algo puede hacer. Suelto, seis |
| Restricción | Cada una de las que le quitan |
| Autobloqueo | Cuando, tires lo que tires, el rozamiento gana |
| Dureza (o rigidez) | Newtons que hacen falta para apartar algo un milímetro |
| Inestable | Que cada corrección empeora las cosas |

**Sigue en P9.2**: una puerta con manilla. Ahí el camino ya no es recto.
''')]
