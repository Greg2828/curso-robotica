"""El cuaderno C7.7: maestros y alumnos. Lo que se copia, el error que se acumula y lo que un alumno no puede saber. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def camino_recto(cuantos, azar, ruido=0.0):
    """Viajes de la maestra por un pasillo: siempre por el centro, con un poco de temblor. Devuelve dónde estaba y hacia dónde corregía."""
    sitios = azar.normal(0, 2, cuantos)
    return sitios, -0.5 * sitios + azar.normal(0, ruido, cuantos)

print("Taller listo.")
'''

C = [md(r'''
# C7.7 · Lo que un maestro no enseña

**Etapa 7, coge y deja. Cuaderno de ciencia.** Acompaña a P7.7.

## Qué vas a entender hoy

Copiar a quien sabe parece la forma más fácil de aprender. Y lo es. Pero tiene dos trampas, y las dos se entienden con cuentas de lápiz.

1. Por qué un error pequeño, repetido, se hace **grande**.
2. Por qué una alumna que ve menos que su maestra, a veces, no puede hacerle caso.
3. Cuánto cuesta enseñar así, y cuánto costaría aprender sola.

Hay cinco «✏ Tu turno». Calcula una hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("Si algo sale bien 9 de cada 10 veces y hay que hacerlo dos veces seguidas, ¿cuántas salen las dos?", "81 de cada 100: `0.9 * 0.9`."),
    ("¿Qué contesta una red cuando la misma foto tiene dos respuestas buenas?", "La media de las dos (C7.6)."),
    ("¿Qué le pasa a una recta fuera de donde tiene puntos?", "Que se la inventa (P3.4)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. Una vez detrás de otra

Una alumna copia muy bien: en cada paso acierta 98 de cada 100 veces. Un viaje tiene 24 pasos. Si un solo fallo la saca del camino, y fuera del camino no sabe volver, ¿cuántos viajes acaba bien?

$$\text{viajes buenos} = \text{acierto}^{\,\text{pasos}}$$
'''), *turno('''
Elevar a una potencia es `acierto**pasos`.
''', '''def viajes_buenos(acierto, pasos):
    return ...

comprueba(limpio(respuesta_de(viajes_buenos, 0.5, 3)), 0.125)
listo_1 = hecho(viajes_buenos, 0.5, 3)
if listo_1:
    pasos = np.arange(1, 101)
    plt.figure(figsize=(7, 3))
    for acierto, color in [(0.999, VERDE), (0.99, AZUL), (0.98, ROJO)]:
        plt.plot(pasos, 100 * viajes_buenos(acierto, pasos), color=color, label=f"acierta {con_coma(100 * acierto)} de cada 100 pasos")
    plt.xlabel("pasos del viaje")
    plt.ylabel("de cada 100 viajes, buenos")
    plt.legend(fontsize=8)
    plt.show()
    print(f"Con 98 de cada 100, un viaje de 24 pasos sale bien {round(100 * viajes_buenos(0.98, 24))} de cada 100 veces")''', [
    '''    return acierto**pasos'''],
    "`acierto**pasos`.",
    "Un 98 por ciento suena a matrícula de honor. En 24 pasos, uno de cada tres viajes sale mal. En 100 pasos, casi todos. **La nota que saca copiando no te dice cómo conduce.** Por eso, en robótica, no se mira el error de la red. Se la deja hacer el viaje entero, y se cuentan los que acaban bien.",
    titulo="Veinticuatro pasos"), md(r'''
## 3. Donde la maestra no pisa

¿Y por qué no sabe volver? Porque **nunca lo ha visto**. La maestra va siempre por el centro del pasillo. De cómo se vuelve desde la pared no hay ni un ejemplo, precisamente porque ella nunca acaba allí.

Vamos a verlo con una red muy pequeña: una curva. Entra lo lejos que estás del centro, y sale cuánto corregir. La maestra corrige siempre la mitad de lo que se ha desviado: `-0.5 * sitio`.
'''), *turno('''
¿Qué parte de los sitios que pisa la alumna estaba en lo que vio de la maestra? Cuenta los que están entre el más pequeño y el más grande de los vistos: `np.mean((pisa > vistos.min()) & (pisa < vistos.max()))`.
''', '''def parte_conocida(pisa, vistos):
    return ...

prueba = np.array([0.0, 1.0, 5.0, 9.0]), np.array([-2.0, 2.0])
comprueba(limpio(respuesta_de(parte_conocida, *prueba)), 0.5)
listo_2 = listo_1 and hecho(parte_conocida, *prueba)
if listo_2:
    azar = np.random.default_rng(2)
    vistos, correcciones = camino_recto(60, azar, ruido=0.3)
    copia = np.polyfit(vistos, correcciones, 5)              # una curva flexible, que hace de red
    sitios = np.linspace(-9, 9, 200)
    plt.figure(figsize=(7, 3.2))
    plt.axvspan(vistos.min(), vistos.max(), color=VERDE, alpha=0.1, label="lo que ha visto")
    plt.plot(vistos, correcciones, ".", color=GRIS)
    plt.plot(sitios, -0.5 * sitios, color=GRIS, linestyle="--", label="la maestra")
    plt.plot(sitios, np.polyval(copia, sitios), color=ROJO, label="la alumna")
    plt.ylim(-10, 10)
    plt.xlabel("mm del centro del pasillo")
    plt.ylabel("mm que corrige")
    plt.legend(fontsize=8)
    plt.show()
    for tiembla in [1, 4, 8]:
        pisa = azar.normal(0, tiembla, 1000)
        peor = np.abs(pisa + np.polyval(copia, pisa)) > np.abs(pisa)                # después de corregir, está más lejos que antes
        print(f"Si se desvía unos {tiembla} mm: {round(100 * parte_conocida(pisa, vistos)):>3} de cada 100 sitios son conocidos. Corregir la aleja más {round(100 * peor.mean())} de cada 100 veces")''', [
    '''    return np.mean((pisa > vistos.min()) & (pisa < vistos.max()))'''],
    "`np.mean((pisa > vistos.min()) & (pisa < vistos.max()))`.",
    "Dentro de la zona verde, la alumna es un calco. Fuera, la roja se dobla. A la izquierda llega a cambiar de signo: en vez de volver al centro, se empuja contra la pared. Si se desvía mucho, 28 de cada 100 veces corregir la deja **peor** que antes. Y eso la manda más lejos todavía, donde sabe aún menos. No lo arregla ver más viajes de la maestra: todos caerían otra vez dentro de la zona verde.",
    titulo="Tierra desconocida"), md('''
¿Cómo se arregla? Dejando que conduzca **ella**. Se saldrá del camino, y justo ahí la maestra le dirá qué habría hecho. Las lecciones caen donde hacen falta, y no donde la maestra ya lo hacía bien.

**Buen sitio para parar.**
'''), md(r'''
## 4. Lo que la maestra sabe y la alumna no

Hay otra trampa. La maestra sabe el peso de la caja, porque se lo chivamos. Si pesa 1 kilo, aprieta con 10 newtons; si pesa 3, con 30. La alumna solo tiene ojos, y **por fuera las dos cajas son iguales**. ¿Qué copia?

La media, claro. Y la media puede ser mala para las dos: con 20 newtons, la ligera se abolla y la pesada se cae.
'''), *turno('''
Hay una parte `p` de cajas pesadas, y el resto, `1 - p`, ligeras. Lo que copia es `p * pesada + (1 - p) * ligera`.
''', '''def lo_que_copia(p, pesada, ligera):
    return ...

comprueba(limpio(respuesta_de(lo_que_copia, 0.25, 30.0, 10.0)), 15.0)
listo_3 = listo_2 and hecho(lo_que_copia, 0.25, 30.0, 10.0)
if listo_3:
    print("La ligera necesita entre 8 y 14 newtons, y la pesada, entre 24 y 36:")
    for p in [0.0, 0.1, 0.5, 0.9, 1.0]:
        aprieta = lo_que_copia(p, 30, 10)
        bien = (1 - p) * (8 <= aprieta <= 14) + p * (24 <= aprieta <= 36)
        print(f"   si {round(100 * p):>3} de cada 100 pesan mucho, aprieta con {round(aprieta)} N, y salen bien {round(100 * bien)} de cada 100")''', [
    '''    return p * pesada + (1 - p) * ligera'''],
    "`p * pesada + (1 - p) * ligera`.",
    "Con mitad y mitad, **ninguna** sale bien. No ha aprendido mal. Ha copiado a la perfección a alguien que decide con un dato que ella no tiene. Es como intentar copiar a un cocinero sin poder probar la sopa.",
    titulo="Dos cajas iguales por fuera"), md('''
Tiene dos salidas, y ya las conoces. Una, **averiguarlo**: levantar un poco y sentir el peso (P6.4). Otra, elegir una maestra que no use datos que la alumna no pueda averiguar de ninguna manera. En 7.7 hemos hecho lo segundo: el sitio y el ancho se ven, y el agarre se siente.

Hay que cuidar hasta el detalle. Al preparar P7.7, la maestra cerraba la mano a menos de 3 milímetros del sitio. La foto de la alumna no distingue 3 milímetros de 7. Así que, cerca del cilindro, unas veces le decían «cierra» y otras «no cierres», ante la **misma** foto. Copió la media, «cierra un poco», que no es cerrar. En una prueba no cogió ni uno de 96. Bastó con que la maestra se conformara con 8 milímetros, que cogen igual de bien.

> **Para recordar:** antes de poner a una red a copiar, pregúntate si con lo que ella ve se podría saber la respuesta. Si no, más ejemplos no lo arreglan.
'''), md(r'''
## 5. ¿Y no sería mejor que aprendiera sola?

Podría aprender por su cuenta, con premios, como en la etapa 5. Hagamos la cuenta. Aprender probando pide muchos intentos, y si además hay que **mirar** en cada paso, cada intento sale más caro.
'''), *turno('''
Las horas que cuesta: `intentos * pasos * segundos_por_paso / 3600`.
''', '''def horas(intentos, pasos, segundos_por_paso):
    return ...

comprueba(limpio(respuesta_de(horas, 100, 36, 2.0)), 2.0)
listo_4 = listo_3 and hecho(horas, 100, 36, 2.0)
if listo_4:
    CON_FOTO, SIN_FOTO = 0.016, 0.006                        # segundos por paso, más o menos lo que tarda una Raspberry
    print("Cada viaje, 24 pasos:")
    print(f"   sola y mirando, unos 50.000 viajes:    {con_coma(horas(50000, 24, CON_FOTO))} horas")
    print(f"   la maestra, sin mirar, 2.000 viajes:   {con_coma(60 * horas(2000, 24, SIN_FOTO))} minutos")
    print(f"   la alumna, copiándola, 50 viajes:      {con_coma(60 * horas(50, 24, CON_FOTO))} minutos")''', [
    '''    return intentos * pasos * segundos_por_paso / 3600'''],
    "`intentos * pasos * segundos_por_paso / 3600`.",
    "Los 50.000 son una estimación: es lo que suele pedir un problema así, y puede ser el doble o la mitad. Aun así, la diferencia es enorme. Aprender probando es lento, y mirar es caro. Haciéndolo en dos pasos, la parte lenta se hace **sin mirar**, y la cara, solo unas pocas veces. Por eso casi todas las manos robóticas que has visto en vídeos se entrenaron así.",
    titulo="La factura"), md(r'''
## 6. ¿Se puede superar a la maestra?

Copiando, no: como mucho, empata. Pero hay un caso curioso. Si la maestra **tiembla**, es decir, se equivoca un poco cada vez y hacia lados distintos, la alumna copia la media, y en la media los temblores se anulan. Con `n` ejemplos parecidos, lo que tiembla la media es:

$$\text{temblor} = \frac{\text{temblor de la maestra}}{\sqrt{n}}$$
'''), *turno('''
Escríbelo: `temblor / np.sqrt(n)`.
''', '''def temblor_de_la_alumna(temblor, n):
    return ...

comprueba(limpio(respuesta_de(temblor_de_la_alumna, 6.0, 9)), 2.0)
listo = listo_4 and hecho(temblor_de_la_alumna, 6.0, 9)
if listo:
    azar = np.random.default_rng(0)
    print("La maestra debería mandar 10, pero tiembla 4. La alumna ve n ejemplos y copia la media:")
    for n in [1, 4, 16, 64]:
        copias = azar.normal(10, 4, (3000, n)).mean(axis=1)
        print(f"   con {n:>2} ejemplos, la cuenta dice que tiembla {con_coma(temblor_de_la_alumna(4, n))}. De verdad, {con_coma(copias.std())}")''', [
    '''    return temblor / np.sqrt(n)'''],
    "`temblor / np.sqrt(n)`.",
    "Con 64 ejemplos tiembla ocho veces menos que quien la enseñó. Es la misma raíz de siempre (C2.5). Pero ojo: solo quita lo que va **a los dos lados**. Si la maestra se equivoca siempre hacia la izquierda, la alumna aprenderá a equivocarse hacia la izquierda, con un pulso perfecto.",
    titulo="Pulso más firme"), md('''
## 7. Y la cámara, ¿qué pinta aquí?

La cámara es la razón de todo este lío. Si la mano supiera siempre dónde está cada cosa, bastaría con la maestra. Pero en una fábrica nadie le chiva nada a un robot. Tiene que **ver**. La maestra vive en el simulador, donde todo se sabe. La alumna es la que sale al mundo.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Dar por buena la red porque su error es pequeño | En el viaje entero, se sale | Déjala conducir, y cuenta |
| Pedir más ejemplos de la maestra, y más | Todos por el mismo camino | Que conduzca la alumna |
| Una maestra que usa lo que la alumna no puede saber | Copia la media, y falla en todo | Quítaselo a la maestra, o dale a la alumna cómo averiguarlo |

## 9. Qué está simplificado

- **No todos los fallos son fatales.** En el apartado 2, uno solo estropea el viaje. Muchas veces se puede volver, y la cuenta sale mejor.
- **La alumna copia números.** Se puede hacer que copie también **cuánto duda** la maestra, y así aprende antes.
- **La maestra siempre está disponible.** Un programa contesta mil veces por segundo. Una persona, no: en 10.3, cuando corrija alguien de verdad, cada corrección costará dinero.
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Destilar una política | Pasar lo que sabe una red a otra, que la copia |
| Información privilegiada | Lo que sabe la maestra porque está en un simulador |
| Error acumulado | Un fallo pequeño lleva a un sitio nuevo, donde se falla más |

**Sigue en P7.8**: palpar para saber.
''')]
