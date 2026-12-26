"""El cuaderno P2.2: dieciséis motores bien ajustados. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar hoy ---
CERRAR = [70, 0, 55, 35] * 3 + [55, 40, 25, 25]
ESTUDIO = posturas_al_azar(4, np.random.default_rng(3))          # las posturas con las que se ajusta

def comparar_ajustes(ajustes, postura=CERRAR):
    """El mismo movimiento con distintos ajustes, a cámara lenta."""
    videos = []
    for rigidez, frenos in ajustes.values():
        ajustar_motores(rigidez, frenos)
        ponerse(RELAJADA)
        mandar(postura)
        fotos = []
        for _ in range(34):
            fotos.append(foto()[30:330, 100:460])
            mujoco.mj_step(modelo, datos, nstep=5)
        videos.append(fotos)
    mediapy.show_videos(videos, titles=list(ajustes), fps=10, width=300)

def fuerza_medida(postura, angulos, velocidades):
    """La fuerza de giro que hace cada motor de MuJoCo en esa situación, contando su freno."""
    mujoco.mj_resetData(modelo, datos)
    datos.qpos[:], datos.qvel[:] = angulos, velocidades
    mandar(postura)
    mujoco.mj_forward(modelo, datos)
    return datos.qfrc_actuator + datos.qfrc_damper

def probar_motor(motor, rigidez):
    """Prepara la prueba de un solo motor: devuelve una función que recibe un freno y dice cuánto rebota y cuánto tarda."""
    def probar(freno):
        frenos = np.full(16, 0.1)
        frenos[motor] = freno
        ajustar_motores(rigidez, frenos)
        postura = list(RELAJADA)
        postura[motor] += 25
        angulos = moverse(postura, 0.4)[:, motor]
        fuera = np.where(np.abs(angulos - angulos[-1]) > 1)[0]
        return float(angulos.max() - angulos[-1]), (int(fuera[-1]) + 1) * 0.004 if len(fuera) else 0
    return probar

def elegir_freno(candidatos, probar):
    """La que escribiste en P1.5: descarta los que se pasan de 1 y se queda con el más rápido."""
    mejor_freno, mejor_tiempo = None, 1000
    for freno in candidatos:
        se_pasa, tarda = probar(freno)
        if se_pasa < 1 and tarda < mejor_tiempo:
            mejor_tiempo = tarda
            mejor_freno = freno
    return mejor_freno

def barras(valores, titulo, limite=None):
    """Dieciséis barras, una por motor, con el color de su dedo."""
    colores = [c for c in ["#d42020", "#0f8a5f", "#8e3bd0", "#c08a00"] for _ in range(4)]
    plt.figure(figsize=(10.5, 3.2))
    plt.bar(range(16), valores, color=colores)
    if limite:
        plt.axhline(limite, color="#3b444b", linewidth=1.2, linestyle="--")
    plt.xticks(range(16), [n.replace(" ", "\\n") for n in NOMBRES], fontsize=7)
    plt.title(titulo, fontsize=11)
    plt.show()

def respuesta_de(funcion, *datos_de_entrada):
    try:
        return funcion(*datos_de_entrada)
    except Exception as error:
        return "un error: " + type(error).__name__

print("Taller listo. Dieciséis motores esperando ajuste.")
'''

P = [md(r'''
# P2.2 · Dieciséis muelles, y que ninguno tiemble

**Etapa 2, se mueve y se ve. Cuaderno de práctica.** Va después de C2.1.

## Qué vas a hacer hoy

En P1.5 un dedo aprendió a no rebotar. Con uno era fácil: un número, nueve intentos. Hoy lo haces con la **mano entera**, y descubrirás que dieciséis motores bien ajustados por separado se estropean unos a otros cuando se mueven juntos.

Es el trabajo de verdad del que pone en marcha un robot. Se llama **ajustar el control**, y de él depende todo lo que venga después: una mano que tiembla no puede aprender nada, porque nunca hace dos veces lo mismo.

Al terminar:

- Habrás escrito en una línea el control que llevan dentro casi todos los robots, para 16 motores a la vez.
- Sabrás por qué la mano **nunca llega del todo** a donde le pides, y cuánta rigidez hace falta para que no importe.
- La mano se ajustará sola: mide, corrige y repite.
- Y el ojo sabrá decir **«ya está quieta»**, que es cuando se puede hacer la foto.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué fuerza hace un muelle con freno?", "Rigidez × lo que falta para la meta − freno × velocidad."),
    ("¿Qué pasa si el freno se queda corto? ¿Y si sobra?", "Si se queda corto, rebota. Si sobra, se arrastra, como dentro de miel."),
    ("¿Qué motores del dedo cargan con más peso?", "Los más cercanos a la palma: arrastran todo lo que cuelga de ellos."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado: la misma orden, tres manos

Las tres reciben la misma orden, cerrarse, en el mismo instante. Son la misma mano. Solo cambian dos números en sus motores: la rigidez y el freno.
'''), code('''comparar_ajustes({"floja": (0.3, 0.05), "nerviosa": (3, 0.008), "bien ajustada": (3, 0.09)})'''), md('''
**Qué acabas de ver.**

- La **floja** va despacio y no llega: se queda por debajo de lo que le has pedido.
- La **nerviosa** llega enseguida, se pasa, vuelve, se vuelve a pasar…
- La **bien ajustada** cierra de una vez y se queda.

Ninguna está rota. En el mundo real, las tres serían el mismo robot antes y después de que alguien le dedicara una tarde.
'''), md('''
## 3. El control, en una línea

### 3.1. Dieciséis a la vez

La fórmula ya la escribiste para un cubo. Para la mano es **la misma**, porque NumPy hace la cuenta con listas enteras: si `orden`, `angulo`, `velocidad`, `rigidez` y `freno` tienen dieciséis números, sale una lista de dieciséis fuerzas.

Dos detalles: los ángulos van en **radianes**, y la fuerza es de giro, en newtons-metro (N·m).
'''), *turno('''
Escribe la fuerza de cada motor: la rigidez por lo que falta hasta la orden, menos el freno por la velocidad.

La celda la compara con la que hace MuJoCo en una situación cualquiera, motor a motor.
''', '''def control(orden, angulo, velocidad, rigidez, freno):
    return ...

comprueba(control(1, 0.5, 2, 10, 1), 3.0)
if control(1, 0.5, 2, 10, 1) is not ...:
    azar = np.random.default_rng(0)
    angulos, velocidades = np.radians(RELAJADA), azar.uniform(-3, 3, 16)
    ajustar_motores(3, 0.09)
    mia = control(np.radians(CERRAR), angulos, velocidades, 3, 0.09)
    suya = fuerza_medida(CERRAR, angulos, velocidades)
    print("motor           | tu cuenta | MuJoCo")
    for motor in [0, 1, 2, 3, 12]:
        print(f"{NOMBRES[motor]:<15} | {con_coma(mia[motor], 3):>9} | {con_coma(suya[motor], 3):>6}")
    print("La mayor diferencia en los 16:", con_coma(np.abs(mia - suya).max(), 6))''', [
    '''    return rigidez * (orden - angulo) - freno * velocidad'''],
    "Es la `fuerza_total` de P1.5. La meta se llama ahora `orden`, y la posición, `angulo`.",
    "Esta línea es el **control PD**. La **P** es de *proporcional*: la fuerza es proporcional a lo que falta. La **D**, de *derivada*: el freno mira la velocidad, que es la derivada del ángulo (C1.1). Está dentro de los brazos de las fábricas, de los drones y de los perros robot.",
    titulo="El control PD"), md('''
## 4. Por qué nunca llega del todo

### 4.1. El motor necesita equivocarse

Le pides 0 grados a un dedo, y se queda grado y medio por debajo. No está mal hecho. Es que, si estuviera **exactamente** en la orden, le faltaría cero, y su fuerza sería **cero**. Y con fuerza cero, el dedo se cae.

Así que baja un poco, hasta que lo que falta por la rigidez da justo la fuerza que sostiene el peso. A eso se le llama **error en reposo**:

```text
   rigidez × error  =  fuerza de giro del peso
```
'''), *turno('''
Despeja el error. `peso` es la fuerza de giro que necesita el motor para sostener el dedo. Sale en **radianes**; devuélvelo en **grados**, con `np.degrees`.

La celda lo compara con lo que se cae el nudillo del índice con tres rigideces.
''', '''def error_en_reposo(peso, rigidez):
    return ...

comprueba(limpio(error_en_reposo(0.1, 2)), 2.865)
if error_en_reposo(0.1, 2) is not ...:
    peso = peso_que_aguantan()[0]
    print("El nudillo del índice sostiene", con_coma(peso, 3), "N·m")
    for rigidez in [1, 3, 10]:
        ajustar_motores(rigidez, 0.1)
        ponerse([0] * 16)
        mujoco.mj_step(modelo, datos, nstep=700)
        print(f"rigidez {rigidez:>2} | calculas {con_coma(error_en_reposo(peso, rigidez), 2)} grados | se cae {con_coma(-sensores()[0], 2)}")''', [
    '''    return np.degrees(peso / rigidez)'''],
    "De `rigidez × error = peso`, divide los dos lados entre la rigidez. Y luego, a grados.",
    "El triple de rigidez, un tercio de error. Nunca llega a cero, por mucha que pongas.",
    titulo="Cuánto se cae"), md('''
### 4.2. ¿Y por qué no ponemos rigidez 1000?

Porque la fuerza que pide el control crece igual. Si el dedo está a 60 grados de la orden, que es poco más de 1 radián, con rigidez 3 el motor tiene que hacer unos 3 N·m. El motor de una mano LEAP de verdad da **menos de 1**. Con rigidez 1000 le pediríamos 1000.

MuJoCo no protesta: sus motores no tienen límite. Los reales, sí, y es lo primero que arreglaremos en el tema 2.3. Mientras tanto, la norma de un buen ajuste es: **la menor rigidez que cumpla**.

El hito pide un error menor de **0,05 radianes**, unos 3 grados. Y se lo vamos a poner difícil: con un **dedal de 50 gramos** en cada yema.
'''), *turno('''
¿Qué rigidez hace falta para que un motor que sostiene `peso` se equivoque, como mucho, `error_maximo` radianes? Despeja la rigidez de la misma ecuación.
''', '''def rigidez_minima(peso, error_maximo):
    return ...

comprueba(limpio(rigidez_minima(0.2, 0.05)), 4.0)
if rigidez_minima(0.2, 0.05) is not ...:
    poner_dedales(50)
    pesos = peso_que_aguantan()
    barras(rigidez_minima(pesos, 0.05), "Rigidez que necesita cada motor, con dedales de 50 gramos (N·m por radián)")
    print("El que más necesita es", NOMBRES[int(pesos.argmax())] + ":", con_coma(rigidez_minima(pesos.max(), 0.05), 2))''', [
    '''    return peso / error_maximo'''],
    "De `rigidez × error = peso`, ahora se despeja la rigidez.",
    "Los tres nudillos y la base del pulgar necesitan mucha más que los demás: sostienen el dedo entero. Es el árbol de P2.1, visto en fuerzas.",
    titulo="La rigidez justa"), md('''
> **Para recordar:** un control PD siempre se queda un poco corto si hay peso. Más rigidez, menos error; pero también más fuerza y más nervio.

**Buen sitio para parar.**
'''), md('''
## 5. Un freno para cada motor

Vamos a usar la misma rigidez para todos, 3,5, un poco más de lo que pide el nudillo. Con ella, ¿qué freno?

### 5.1. Uno a uno

Ya tienes la herramienta: `elegir_freno`, de P1.5. Se la damos a cada motor por separado, mientras los otros quince se quedan quietos y bien frenados:
'''), code('''RIGIDEZ = 3.5
CANDIDATOS = [0.005, 0.01, 0.02, 0.03, 0.045, 0.06, 0.08, 0.1, 0.13, 0.17, 0.22]
poner_dedales(50)
uno_a_uno = np.array([elegir_freno(CANDIDATOS, probar_motor(motor, RIGIDEZ)) for motor in range(16)])
barras(uno_a_uno, "El freno justo de cada motor, buscado por separado")'''), md('''
Otra vez el árbol: el nudillo, que arrastra el dedo entero, necesita varias veces más freno que la punta. Es la segunda ley: más masa que parar.

### 5.2. ⚠️ Todos a la vez

Cada motor tiene su freno justo. Ahora los movemos todos juntos, con cuatro posturas al azar:
'''), code('''ajustar_motores(RIGIDEZ, uno_a_uno)
rebotes, errores = examinar(ESTUDIO)
barras(rebotes, "Cuánto rebota cada motor cuando se mueven todos (grados). La raya: 1 grado", limite=1)
print("El peor:", NOMBRES[int(rebotes.argmax())], "con", con_coma(rebotes.max()), "grados")'''), md('''
¿Qué ha pasado? Que los motores **se empujan unos a otros**. Cuando el nudillo frena de golpe, el resto del dedo quiere seguir (primera ley), y tira de las otras articulaciones. Al ajustarlos de uno en uno, eso no se veía.

Pasa en todas partes: un equipo de gente que trabaja muy bien por separado puede estorbarse. Se dice que los motores están **acoplados**.

### 5.3. Medir, corregir, repetir

Probar todas las combinaciones es imposible, ya lo calculamos en P1.5. Pero hay algo mejor: **mirar quién rebota y subirle el freno solo a él**. Y volver a medir.
'''), *turno('''
Escribe la corrección: los motores que rebotan **más de 1 grado** suben su freno un 20 %; los demás se quedan como están.

`np.where(condición, si_sí, si_no)` lo hace con los dieciséis de golpe: donde la condición se cumple pone lo primero, y donde no, lo segundo.
''', '''def corregir(frenos, rebotes):
    return ...

comprueba(limpio(corregir(np.array([0.1, 0.1]), np.array([5, 0.2]))), [0.12, 0.1])
if corregir(uno_a_uno, rebotes) is not ...:
    frenos, historia = uno_a_uno.copy(), []
    for vuelta in range(20):
        ajustar_motores(RIGIDEZ, frenos)
        rebotes, errores = examinar(ESTUDIO)
        historia.append(rebotes.max())
        if rebotes.max() <= 1:
            break
        frenos = corregir(frenos, rebotes)
    plt.figure(figsize=(7, 3))
    plt.plot(range(1, len(historia) + 1), historia, "o-", color=ROJO)
    plt.axhline(1, color=GRIS, linestyle="--")
    plt.xlabel("vuelta")
    plt.ylabel("el peor rebote (grados)")
    plt.show()
    print("En", len(historia), "vueltas, el peor rebote ha bajado de", con_coma(historia[0]), "a", con_coma(historia[-1]), "grados")''', [
    '''    return np.where(rebotes > 1, frenos * 1.2, frenos)'''],
    "La condición es `rebotes > 1`. Si se cumple, `frenos * 1.2`. Si no, `frenos`.",
    "Mira la forma de esa curva: un error que **baja vuelta a vuelta**. La vas a ver cientos de veces en este curso. Aprender es esto: medir lo mal que se hace, corregir un poco lo que tiene la culpa, y repetir.",
    titulo="La mano se ajusta sola"), md('''
> **Para recordar:** ajusta por separado, prueba todo junto y corrige a quien falle. En ese orden.
'''), md('''
## 6. Lo que ve la mano: «ya estoy quieta»

En el tema 2.5 la mano hará 2.000 fotos de sí misma. Si dispara mientras aún se mueve, la foto no corresponderá a la orden, y aprenderá mentiras. Tiene que saber **cuándo está quieta**. Con los sensores es fácil; ¿y mirando?

Si nada se mueve, dos fotos seguidas son **iguales**. Así que basta con contar en cuántos píxeles se diferencian.
'''), *turno('''
Cuenta los píxeles que han cambiado de verdad. Un píxel son tres números, así que la celda ya calcula el cambio del que más cambia de los tres. Falta contar cuántos píxeles cambian **más de 20**: una máscara y `.sum()`, de Py0.5a.
''', '''def cuanto_cambia(antes, despues):
    cambio = np.abs(despues.astype(int) - antes.astype(int)).max(axis=2)
    return ...

comprueba(limpio(cuanto_cambia(np.zeros((2, 2, 3)), np.array([[[0, 0, 0], [90, 0, 0]], [[5, 5, 5], [0, 30, 0]]])), 0), 2)
if cuanto_cambia(np.zeros((1, 1, 3)), np.zeros((1, 1, 3))) is not ...:
    plt.figure(figsize=(8, 3.4))
    for nombre, ajuste, color in [("nerviosa", (RIGIDEZ, 0.01), ROJO), ("ajustada", (RIGIDEZ, frenos), VERDE)]:
        ajustar_motores(*ajuste)
        ponerse(RELAJADA)
        mandar(CERRAR)
        cambios, anterior = [], foto()
        for _ in range(60):
            mujoco.mj_step(modelo, datos, nstep=5)
            nueva = foto()
            cambios.append(cuanto_cambia(anterior, nueva))
            anterior = nueva
        plt.plot(np.arange(1, 61) * 10, cambios, color=color, label=nombre)
        quietas = [n for n in range(60) if max(cambios[n:]) < 30]
        print(f"La {nombre}:", f"el ojo la ve quieta a las {quietas[0] * 10} milésimas" if quietas else "pasadas 600 milésimas, el ojo aún la ve moverse")
    plt.xlabel("tiempo (milésimas)")
    plt.ylabel("píxeles que cambian en 10 milésimas")
    plt.legend()
    plt.show()''', [
    '''    return (cambio > 20).sum()'''],
    "`cambio > 20` es una tabla de verdaderos y falsos. Al sumarla, cada verdadero cuenta 1.",
    "La mano no necesita saber dónde tiene cada dedo para saber que ha parado. Le basta con que **el mundo deje de cambiar**. ¿Por qué más de 20, y no más de 0? Porque una cámara de verdad nunca hace dos fotos idénticas, aunque nada se mueva. En el tema 2.3 le pondremos ese ruido.",
    titulo="El detector de movimiento"), md('''
## 7. Dónde está el aprendizaje

En el apartado 5 la mano se ha ajustado sola con el esquema que mueve toda la inteligencia artificial moderna:

```text
   probar  →  medir el error  →  corregir al culpable  →  repetir
```

Cambia «rebote» por «error al reconocer una foto», y «dieciséis frenos» por «un millón de pesos», y tienes el entrenamiento de una red. Lo que falta por aprender es una manera más fina de repartir la culpa. Aquí era fácil: si rebota el motor 5, la culpa es del freno 5. En una red no se ve a simple vista, y para eso sirve la derivada. Es la etapa 3.

Y un aviso que vale para todo el curso. Se ha ajustado con **cuatro posturas**. ¿Funcionará con otras? No lo sabemos hasta que lo probemos con posturas que no ha visto: es la diferencia entre aprender y aprenderse el examen. Al preparar este cuaderno lo medimos en 18 sorteos. Ajustada con 4 posturas, en las nuevas llegaba a rebotar 2,3 grados; ajustada con 12, se quedaba en 1,6. **Practicar con más variedad enseña más.** Por eso el hito ajusta con 12.

**Dónde falla la comparación con un bebé.** Al bebé nadie le da un muelle y un freno listos para ajustar. Sus músculos solo tiran, nunca empujan, y para tener rigidez hay que tensar dos a la vez, uno contra otro. Por eso cansa tanto estar tenso, y por eso cuando aprendes algo nuevo vas agarrotado: pones rigidez de sobra hasta que sabes frenar bien.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Control PD | En todos los robots que toques, y dentro de la mano desde ahora |
| Error en reposo | En 4.5: ese «quedarse corto» es la manera de apretar con una fuerza elegida |
| Medir, corregir, repetir | En 3.3, para que una recta se ajuste sola |
| Saber cuándo está quieta | En 2.5, para hacer 2.000 fotos buenas |
'''), md('''
## 8. Hito 2.2

**La mano llega a donde se le pide, con menos de 0,05 radianes de error y sin oscilar.**

El hito usa `control`, `rigidez_minima`, `corregir` y `cuanto_cambia`. Quita todos los ajustes, pone dedales **de otro peso, al azar**, y pide:

1. Tu control hace la misma fuerza que MuJoCo en cinco situaciones al azar.
2. La mano elige su rigidez con tu función y se ajusta los frenos sola con doce posturas de práctica, como mucho en 25 vueltas.
3. Con **diez posturas que no ha visto**: menos de 0,05 radianes (2,9 grados) de error en los 16 motores, menos de 2 grados de rebote, y el ojo la ve quieta antes de 450 milésimas. Sin ajustar tarda más de 600.
'''), code('''fallos = 0
azar = np.random.default_rng(22)

ajustar_motores(4, 0.05)
for n in range(5):
    postura, angulos, velocidades = posturas_al_azar(1, azar)[0], np.radians(posturas_al_azar(1, azar)[0]), azar.uniform(-3, 3, 16)
    tuya = respuesta_de(control, np.radians(postura), angulos, velocidades, 4, 0.05)
    if type(tuya) != np.ndarray or np.abs(tuya - fuerza_medida(postura, angulos, velocidades)).max() > 0.001:
        print("control no coincide con MuJoCo. Revisa el apartado 3")
        fallos = fallos + 1
        break
else:
    print("Tu control hace la misma fuerza que MuJoCo")

gramos = int(azar.integers(30, 60))
poner_dedales(gramos)
rigidez = respuesta_de(rigidez_minima, peso_que_aguantan().max(), 0.045)
cambio_de_prueba = respuesta_de(cuanto_cambia, np.zeros((2, 2, 3)), np.full((2, 2, 3), 99.0))
if type(rigidez) != np.float64 or type(respuesta_de(corregir, np.ones(16), np.ones(16))) != np.ndarray or str(cambio_de_prueba) != "4":
    print("Falta rigidez_minima, corregir o cuanto_cambia. Revisa los apartados 4 a 6")
    fallos = fallos + 1
else:
    frenos, practica = np.full(16, 0.02), posturas_al_azar(12, azar)
    for vuelta in range(1, 26):
        ajustar_motores(rigidez, frenos)
        rebotes, errores = examinar(practica)
        if rebotes.max() <= 1:
            break
        frenos = corregir(frenos, rebotes)
    print(f"Dedales de {gramos} gramos. Rigidez elegida: {con_coma(rigidez, 2)}. Frenos ajustados en {vuelta} vueltas")

    nuevas = posturas_al_azar(10, azar)
    rebotes, errores = examinar(nuevas)
    print("En diez posturas nuevas: el peor error,", con_coma(np.radians(errores.max()), 3), "radianes, y el peor rebote,", con_coma(rebotes.max()), "grados")
    if np.radians(errores.max()) >= 0.05 or rebotes.max() >= 2:
        fallos = fallos + 1

    ponerse(RELAJADA)
    mandar(nuevas[0])
    cambios, anterior = [], foto()
    for _ in range(60):
        mujoco.mj_step(modelo, datos, nstep=5)
        nueva = foto()
        cambios.append(int(cuanto_cambia(anterior, nueva)))
        anterior = nueva
    quieta = next((n for n in range(60) if max(cambios[n:]) < 30), 60) * 10
    print("El ojo la ve moverse, y después quieta a las", quieta, "milésimas")
    if quieta >= 450 or max(cambios) < 100:
        fallos = fallos + 1
poner_dedales(0)

if fallos == 0:
    print("HITO 2.2 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `rigidez_minima(..., 0.045)` | Se le pide un poco menos de 0,05, para tener margen |
| `next((n for n in ... if ...), 60)` | El primer `n` que cumple la condición; si no hay ninguno, 60 |
| `max(cambios) < 100` | Comprueba que el ojo ha visto movimiento: un detector que siempre dice «quieta» no vale |
'''), md('''
## 9. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P2.1. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `ajustar_motores(rigidez, frenos)` | Escribe los números en el modelo: la rigidez en `actuator_gainprm` y `actuator_biasprm`, y el freno en `dof_damping` |
| `poner_dedales(gramos)` | Suma masa a la última pieza de cada dedo |
| `posturas_al_azar(cuantas, azar)` | Sortea posturas y tira las que hacen que los dedos se toquen. Para saberlo usa una copia de la mano con 3 milímetros de más por todas partes |
| `moverse(postura)` | Desde la postura relajada, da la orden y apunta los 16 ángulos cada 4 milésimas |
| `examinar(posturas)` | Lo peor de cada motor: cuánto se pasa del sitio donde acaba, y a qué distancia de la orden se queda |
| `peso_que_aguantan()` | Lee `qfrc_bias`, la fuerza que hace falta en cada articulación para que la mano no se caiga, con los dedos en horizontal |
| `probar_motor(motor, rigidez)` | Devuelve **una función**, lista para dársela a `elegir_freno` |
| `barras(valores, titulo)` | La gráfica de dieciséis barras |
'''), md('''
## 10. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El control sale con el signo cambiado | Es `orden - angulo`, y no al revés |
| El error en reposo sale 57 veces menor | Está en radianes. Falta `np.degrees` |
| El rebote no baja vuelta a vuelta | `corregir` devuelve los frenos sin cambiar, o los baja |
| El rebote baja, pero la mano se vuelve lentísima | Le estás subiendo el freno a todos, y no solo a los que rebotan |
| El ojo dice que se mueve cuando está quieta | El umbral es demasiado bajo: tiene que ser 20 |
| Todo sale raro después de un experimento | `poner_dedales(0)` y vuelve a ejecutar `ajustar_motores` |

## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Control PD | Fuerza = rigidez × lo que falta − freno × velocidad |
| Ajustar (*tuning*) | Buscar los números de un control |
| Error en reposo | Lo que le falta a un motor para llegar cuando ya está quieto, por culpa del peso |
| Fuerza de giro o par | La fuerza que hace girar, en newtons-metro. Se estudia en el 6.1 |
| Acoplados | Que lo que hace uno afecta a los demás |
| Umbral | El número a partir del cual algo cuenta |

**Sigue en C2.2**, el cuaderno de ciencia: por qué mirar lo que haces cambia todo, la letra que falta en PD, y un temblor que la cámara no puede ver.
''')]
