"""El cuaderno C5.8: cuántas repeticiones hacen falta, el azar que parece mejora y comparar por parejas. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. Entrenamientos inventados, de los que sabemos la verdad ---
AZAR = np.random.default_rng(58)
VAIVEN = 15                                                  # lo que se desvían entre sí las manos que salen de una misma receta

def entrenar_manos(media, cuantas, veces=1):
    """Aciertos de 200 de unas manos entrenadas con una receta que, de media, da eso. Una fila por cada vez que se repite el estudio."""
    return np.clip(np.round(AZAR.normal(media, VAIVEN, (veces, cuantas))), 0, 200)

print("Taller listo.")
'''

C = [md(r'''
# C5.8 · Cuántas veces es suficiente

**Etapa 5, mueve cosas. Cuaderno de ciencia.** Acompaña a P5.8.

## Qué vas a entender hoy

En P5.8 le pusiste a una comparación su margen de duda. Hoy, de dónde sale ese margen y cómo se engaña uno sin querer:

1. Por qué para dudar la mitad hay que trabajar **cuatro veces más**.
2. Cuántas repeticiones hacen falta para ver una mejora de un tamaño dado.
3. Por qué, si pruebas veinte cambios inútiles, uno parecerá funcionar.
4. Cómo sacar más partido a las mismas pruebas, comparando por **parejas**.

Trabajaremos con entrenamientos **inventados**. Es a propósito: como la verdad la hemos puesto nosotros, podemos ver cuándo un método acierta y cuándo se equivoca.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué mide `np.std`?", "Lo que se desvían los datos, de media, de su media (C2.5)."),
    ("¿Qué es un intervalo de confianza?", "El margen en el que seguramente está la verdad, visto lo que has medido (P5.8)."),
    ("Si algo falla 5 de cada 100 veces, ¿qué probabilidad hay de que no falle en dos intentos?", "0,95 × 0,95: algo más de 0,9 (C5.1)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. La media también tiembla

Una receta de entrenamiento da, de media, 160 aciertos de 200. Pero cada mano que sale de ella se desvía unos 15, para arriba o para abajo. Entrenas cuatro y haces la media. Te sale 167. Otro día, otras cuatro: 155.

La media tiembla **menos** que cada mano, porque los que se pasan compensan a los que no llegan. Cuánto menos, se sabe:

$$\text{error típico} = \frac{\text{lo que se desvían los datos}}{\sqrt{\text{cuántos datos}}}$$
'''), *turno('''
Escríbelo: `np.std(datos, ddof=1)` entre `np.sqrt(len(datos))`.

(El `ddof=1` corrige una trampa pequeña: con pocos datos, `np.std` a secas se queda corto.)
''', '''def error_tipico_de_la_media(datos):
    return ...

comprueba(limpio(respuesta_de(error_tipico_de_la_media, np.array([150.0, 160.0, 170.0, 160.0]))), 4.082)
listo_1 = hecho(error_tipico_de_la_media, np.array([1.0, 2.0]))
if listo_1:
    print("manos   la media tiembla de verdad   lo que dice la fórmula con un solo estudio")
    for cuantas in [2, 4, 8, 16, 32]:
        estudios = entrenar_manos(160, cuantas, 4000)
        una = np.mean([error_tipico_de_la_media(estudio) for estudio in estudios[:400]])
        print(f"{cuantas:>5} {con_coma(estudios.mean(axis=1).std()):>20} {con_coma(una):>32}")''', [
    '''    return np.std(datos, ddof=1) / np.sqrt(len(datos))'''],
    "`np.std(datos, ddof=1) / np.sqrt(len(datos))`.",
    "Para la primera columna he repetido el estudio cuatro mil veces: un lujo que nadie tiene. La segunda la saca **un solo estudio**, mirando cuánto se desvían sus propios datos. Y acierta bastante, salvo con dos manos, donde se queda corta. De 4 a 16 manos, cuatro veces más trabajo, la duda baja a la mitad.",
    titulo="Dudar la mitad"), md('''
## 3. ¿Cuántas hacen falta?

Tienes la receta de siempre y una nueva. ¿Cuándo dirías que la nueva es mejor? Una regla sencilla, y bastante buena: cuando la diferencia pasa de **dos** veces su error típico. El error típico de una diferencia junta los dos: raíz de la suma de los cuadrados. Es Pitágoras, el de C0.4.
'''), *turno('''
Devuelve si se nota: la diferencia (`nueva.mean() - vieja.mean()`), ¿es mayor que `2 * duda`?
''', '''def se_nota(nueva, vieja):
    duda = np.sqrt(error_tipico_de_la_media(nueva) ** 2 + error_tipico_de_la_media(vieja) ** 2)
    return ...

comprueba([bool(respuesta_de(se_nota, np.array([170.0, 180.0, 175.0]), np.array([150.0, 155.0, 145.0]))), bool(respuesta_de(se_nota, np.array([150.0, 180.0]), np.array([140.0, 170.0])))] if hecho(se_nota, np.ones(2), np.ones(2)) else Ellipsis, [True, False])
listo_2 = listo_1 and hecho(se_nota, np.ones(2), np.ones(2))
if listo_2:
    print("De cada 100 estudios, en cuántos se nota la mejora:")
    print("mejora de verdad    3 manos   5 manos   10 manos   20 manos")
    for mejora in [0, 5, 10, 20, 30]:
        fila = []
        for cuantas in [3, 5, 10, 20]:
            nuevas, viejas = entrenar_manos(150 + mejora, cuantas, 600), entrenar_manos(150, cuantas, 600)
            fila.append(round(100 * np.mean([se_nota(n, v) for n, v in zip(nuevas, viejas)])))
        print(f"{mejora:>10} {fila[0]:>14} {fila[1]:>9} {fila[2]:>10} {fila[3]:>10}")''', [
    '''    return nueva.mean() - vieja.mean() > 2 * duda'''],
    "`nueva.mean() - vieja.mean() > 2 * duda`.",
    "La primera fila son falsas alarmas: no hay mejora, y a veces «se nota». Las demás dan un baño de humildad. Con cinco manos por receta, que ya es más de lo que publica mucha gente, una mejora de 10 aciertos de 200 se te escapa **casi 8 de cada 10 veces**. Y al revés: para ver una de 30, con cinco sobra. Antes de empezar, pregúntate qué tamaño de mejora te importa.",
    titulo="Se nota o no se nota"), md('''
> **Para recordar:** «no se nota» no quiere decir «no hay diferencia». Quiere decir «con estas pruebas no puedo saberlo».

**Buen sitio para parar.**
'''), md('''
## 4. Veinte cambios que no sirven para nada

Llevas un mes probando ideas: otro tamaño de red, otro color de cubo, otra semilla de la suerte. Veinte ideas. Ninguna sirve para nada, pero tú no lo sabes. Con cada una haces las cosas bien y pones el listón en 95 de cada 100: solo te equivocarás 5 veces de cada 100.

¿Qué probabilidad hay de que **alguna** parezca funcionar?
'''), *turno('''
Es el truco de C5.1: uno menos la probabilidad de que no pase **ninguna** vez. Que no pase en una prueba tiene probabilidad 0,95; en `cuantas`, `0.95 ** cuantas`.
''', '''def alguna_por_suerte(cuantas):
    return ...

comprueba(limpio(respuesta_de(alguna_por_suerte, 2)), 0.098)
if hecho(alguna_por_suerte, 1):
    pruebas = np.arange(1, 61)
    plt.figure(figsize=(7, 3))
    plt.plot(pruebas, 100 * alguna_por_suerte(pruebas), color=ROJO, linewidth=2)
    plt.axhline(50, linestyle="--", color=GRIS)
    plt.xlabel("cambios inútiles que has probado")
    plt.ylabel("de cada 100, alguno «funciona»")
    plt.show()
    print("Con 20 ideas inútiles, alguna parece buena", round(100 * alguna_por_suerte(20)), "de cada 100 veces")''', [
    '''    return 1 - 0.95 ** cuantas'''],
    "`1 - 0.95 ** cuantas`.",
    "Dos de cada tres veces, tendrás una «mejora» que contar. Y la contarás de buena fe, porque no dirás que era la número diecisiete de veinte. No hace falta mentir para engañarse.",
    titulo="La idea número diecisiete"), md('''
El remedio no es dejar de probar. Es:

1. **Contar cuántas** ideas has probado, y decirlo.
2. Lo que parezca funcionar, **repetirlo de cero**, con semillas nuevas. A la segunda, la suerte ya no engaña.

Es el restaurante de C5.7: el mejor de veinte siempre promete más de lo que da. Y por lo mismo, enseñar solo la mejor de diez semillas es hacer trampa, aunque el vídeo quede precioso.
'''), md('''
## 5. Comparar por parejas

Dos manos se examinan. Si a una le tocan cubos fáciles y a otra difíciles, la diferencia no dice nada. Se pueden poner **los mismos cubos** a las dos y mirar, cubo a cubo, cuál quedó más cerca.
'''), *turno('''
Devuelve el error típico de la media de las **diferencias**: resta `uno - otro`, cubo a cubo, y usa tu función del apartado 2.
''', '''def duda_por_parejas(uno, otro):
    return ...

listo_4 = listo_1 and hecho(duda_por_parejas, np.array([1.0, 2.0]), np.array([1.0, 1.0]))
comprueba(limpio(respuesta_de(duda_por_parejas, np.array([5.0, 9.0, 14.0]), np.array([4.0, 7.0, 11.0]))) if listo_1 else Ellipsis, 0.577)
if listo_4:
    dificultad = 3 + AZAR.gamma(2.0, 3.0, 60)                  # 60 cubos: casi todos fáciles y alguno endiablado
    uno, otro = dificultad + 1 + AZAR.normal(size=60), dificultad + AZAR.normal(size=60)               # la segunda mano deja el cubo 1 mm más cerca
    sin_parejas = np.sqrt(error_tipico_de_la_media(uno) ** 2 + error_tipico_de_la_media(otro) ** 2)
    print(f"La diferencia es de {con_coma((uno - otro).mean(), 2)} mm. La duda, comparando medias: {con_coma(sin_parejas, 2)}. Por parejas: {con_coma(duda_por_parejas(uno, otro), 2)}")
    fig, cuadros = plt.subplots(1, 2, figsize=(10, 3))
    cuadros[0].plot(uno, "o", color=ROJO, markersize=4, label="una mano")
    cuadros[0].plot(otro, "o", color=VERDE, markersize=4, label="la otra")
    cuadros[0].set_ylabel("mm hasta la meta")
    cuadros[0].legend()
    cuadros[1].plot(uno - otro, "o", color=AZUL, markersize=4)
    cuadros[1].axhline(0, color=GRIS, linestyle="--")
    cuadros[1].set_ylabel("diferencia, en mm")
    for cuadro in cuadros:
        cuadro.set_xlabel("cubo")
    plt.show()''', [
    '''    return error_tipico_de_la_media(uno - otro)'''],
    "`error_tipico_de_la_media(uno - otro)`.",
    "A la izquierda no hay quien vea nada: los cubos difíciles lo son para las dos y tapan la diferencia. A la derecha, restando, la dificultad **se va**, y queda la nube por encima del cero. La duda es cinco veces menor, y no hemos hecho ni una prueba más. Por eso en este curso el examen usa siempre los mismos doscientos cubos.",
    titulo="Los mismos cubos para las dos"), md('''
## 6. Y la cámara, ¿qué pinta aquí?

Llevas desde P5.3 leyendo cosas como «con el ojo, 28 de 40; con el simulador, 33 de 40». ¿Es peor el ojo? Con lo de hoy ya sabes contestar: con 40 intentos, el error típico anda por los 3 aciertos en cada lado. Una diferencia de 5 **no se nota**.

Pero son los mismos cuarenta cubos en los dos casos, así que se puede restar cubo a cubo. Es lo que hiciste en P5.8, y mira qué diferencia: contando aciertos no se sabía nada, y restando milímetros salió un margen de poco más de un milímetro a cada lado del cero. En la etapa 6, cuando haya que elegir entre dos maneras de ver, las examinaremos siempre con **las mismas fotos**.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| «Con mi semilla va mejor» | Una prueba no es una comparación | Cinco como poco; diez, mejor |
| Parar de repetir cuando sale lo que quieres | Tarde o temprano sale | Decide cuántas **antes** de empezar |
| Contar los 200 intentos de una mano como 200 pruebas | Mides muy bien una mano, no la receta | Lo que cuenta son las manos entrenadas |
| Dar la media sin la duda | Nadie sabe si creérsela | Siempre las dos cosas |
| Tirar las semillas que «salieron mal» | La media sube sola | Se cuentan todas, y se dice cuántas fallaron |

## 8. Qué está simplificado

- **La regla de las dos veces** supone que las medias se reparten en forma de campana. Con tres o cuatro datos se queda corta, y con datos muy raros también. Lo de P5.8, remuestrear, no supone la campana, pero con tres datos tampoco hace milagros.
- **Qué significa el 95.** No es «hay un 95 % de probabilidad de que la verdad esté aquí dentro», aunque todo el mundo lo diga así. Es: si hicieras cien estudios, unos 95 intervalos contendrían la verdad.
- **Notar no es importar.** Con mil manos se nota una mejora de medio acierto. ¿Y a quién le importa?
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `entrenar_manos(media, cuantas, veces)` | Aciertos inventados: una fila por estudio, una columna por mano |
| `np.std(datos, ddof=1)` | Lo que se desvían, corregido para pocos datos |
| `AZAR.gamma(2.0, 3.0, 60)` | 60 números positivos: casi todos pequeños y alguno grande |
| `zip(nuevas, viejas)` | Recorre las dos listas a la vez |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Error típico de la media | Cuánto temblaría la media si repitieras todo el estudio |
| Potencia | De cada 100 estudios, en cuántos se nota una mejora que existe |
| Comparaciones múltiples | Probar muchas cosas y que alguna parezca buena por suerte |
| Por parejas | Examinar a las dos con los mismos casos, y mirar las diferencias |

**Sigue en P5.9.** Hasta ahora la mano ha hecho lo que le premiábamos. ¿Y si no hay nadie que premie? Una mano curiosa.
''')]
