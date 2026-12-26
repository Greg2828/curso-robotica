"""El cuaderno P3.11: cinco averías de entrenamiento, reconocerlas y curarlas. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, HOSPITAL, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- U. Lo que usa este cuaderno ---
montar_ojo()
print("La mano balbucea...")
_ordenes, _sitios = balbucear_midiendo(700, np.random.default_rng(35))
x, y, x_nuevas, y_nuevas = _ordenes[:500, :4].astype(float), _sitios[:500, 0], _ordenes[500:, :4].astype(float), _sitios[500:, 0]

def historia_clinica(historiales, nombres):
    """Las gráficas de varios entrenamientos: arriba, el error; abajo, cuánto cambian los mandos en cada época."""
    figura, cuadros = plt.subplots(2, len(historiales), figsize=(3 * len(historiales), 5), squeeze=False)
    for n, (historial, nombre) in enumerate(zip(historiales, nombres)):
        arriba, abajo = cuadros[0, n], cuadros[1, n]
        arriba.plot(historial["suyos"], color=AZUL, linewidth=2, label="en los suyos")
        arriba.plot(historial["nuevos"], color=ROJO, linewidth=2, label="en los nuevos")
        arriba.set_ylim(0, max(50, 1.05 * max(historial["nuevos"])))
        arriba.set_title(nombre, fontsize=11)
        abajo.plot(np.maximum(historial["paso"], 1e-7), color=VERDE, linewidth=2)
        abajo.set_yscale("log")
        abajo.set_ylim(1e-6, 30)
        abajo.set_yticks([1e-6, 1e-4, 1e-2, 1], ["0,000001", "0,0001", "0,01", "1"], fontsize=7)
        abajo.set_title(f"mudas al final: {100 * historial['mudas'][-1]:.0f} %", fontsize=9)
        abajo.set_xlabel("épocas")
    cuadros[0, 0].set_ylabel("error (mm)")
    cuadros[1, 0].set_ylabel("tamaño del paso")
    cuadros[0, 0].legend(fontsize=7.5)
    figura.tight_layout()
    plt.show()

print("Hospital abierto.")
'''

P = [md(r'''
# P3.11 · El hospital de redes

**Etapa 3, se reconoce. Cuaderno de práctica.** Va después de C3.10. Es el último tema de la etapa.

## Qué vas a hacer hoy

Hasta aquí tus redes han aprendido a la primera, porque alguien había probado los ajustes antes. En la vida real, **no**. Entrenas toda la noche, vuelves por la mañana, y el robot no sabe nada. ¿Por qué?

Un buen ingeniero no prueba cosas al azar. Mira las gráficas y dice: *«es esto»*. Como un médico con un análisis.

Hoy estropearemos el entrenamiento de P3.5 de **cinco maneras**, las más frecuentes que hay. Aprenderás a reconocerlas, a curarlas, y al final escribirás un **médico automático**.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué pasa si el paso cuesta abajo es demasiado grande?", "Salta de un lado a otro del valle, cada vez más lejos (P3.3)."),
    ("¿Cómo se ve el sobreajuste?", "Las dos curvas se separan: baja el error en los suyos, y en los nuevos, no (P3.5)."),
    ("¿Por qué se ponen los datos en desviaciones?", "Para que todos los mandos pesen parecido, y valga un mismo paso para todos (P3.3)."),
]), md('''
## 1. Preparar el taller

El de siempre, y una función que entrena la red de P3.5 **apuntándolo todo**.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + HOSPITAL + CORRECTOR + EXTRA, True), md('''
## 2. Los instrumentos

Un médico empieza por el termómetro. El error ya sabes medirlo. Faltan dos aparatos.

**Las neuronas mudas.** Una neurona con codo dice cero cuando su suma es negativa. Si es negativa **en todos los ejemplos**, no habla nunca. Y lo peor es que tampoco aprende: con el codo plano, no le llega ninguna culpa (C3.4). Está muerta.

**El tamaño del paso.** Cuánto cambian los mandos en una época, comparado con lo que miden.
'''), *turno('''
- `mudas(h)`: `h` tiene una postura por fila y una neurona por columna. Una neurona es muda si su **máximo** es 0. Devuelve qué parte lo son: `(h.max(axis=0) <= 0).mean()`.
- `tamano_del_paso(antes, despues)`: el largo de la diferencia, entre el largo de `antes`. El largo es `np.linalg.norm(...)`.
''', '''def mudas(h):
    return ...

def tamano_del_paso(antes, despues):
    return ...

comprueba([limpio(respuesta_de(mudas, np.array([[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 0.0, 2.0]]))), limpio(respuesta_de(tamano_del_paso, np.array([3.0, 4.0]), np.array([3.0, 3.0])))], [0.5, 0.2])
listo_1 = hecho(mudas, np.ones((2, 2))) and hecho(tamano_del_paso, np.ones(2), np.ones(2))
if listo_1:
    entrenar = lambda **ajustes: entrenar_apuntando(x, y, x_nuevas, y_nuevas, mudas, tamano_del_paso, **ajustes)
    sana, predecir_sana = entrenar()
    print("Una red sana acaba fallando", con_coma(sana["nuevos"][-1]), "mm en posturas nuevas")
    historia_clinica([sana], ["una red sana"])''', [
    '''    return (h.max(axis=0) <= 0).mean()''',
    '''    return np.linalg.norm(despues - antes) / np.linalg.norm(antes)'''],
    "`(h.max(axis=0) <= 0).mean()` y `np.linalg.norm(despues - antes) / np.linalg.norm(antes)`.",
    "Así es la salud: el error baja deprisa y luego despacio, las dos curvas van juntas, los pasos empiezan grandes y se van haciendo pequeños, y casi todas las neuronas hablan. **Apréndete esta cara**: para reconocer lo raro hay que conocer lo normal.",
    titulo="Dos aparatos"), md('''
## 3. Cinco pacientes

Los cinco tienen los mismos datos y la misma red. En cada uno hay **una sola** cosa mal:

| Avería | Qué se ha hecho |
|---|---|
| `"paso largo"` | El paso es de 40 a 100 veces mayor de lo debido |
| `"paso corto"` | El paso es cientos de veces menor |
| `"neuronas mudas"` | Al nacer, los sesgos eran tan negativos que ninguna neurona habla |
| `"sin normalizar"` | Los grados y los milímetros han entrado tal cual |
| `"memoriza"` | Solo tenía entre 10 y 18 ejemplos |
'''), code('''if listo_1:
    ORDEN = np.random.default_rng(311).permutation(5)
    azar = np.random.default_rng(12)
    CAMAS = {letra: AVERIAS[1:][n] for letra, n in zip("ABCDE", ORDEN)}                  # no hagas trampa imprimiendo esto
    pacientes = {letra: entrenar(**paciente(averia, azar)) for letra, averia in CAMAS.items()}
    historia_clinica([p[0] for p in pacientes.values()], ["paciente " + letra for letra in pacientes])'''), *turno('''
Mira las gráficas **antes** de tocar nada. ¿Qué tiene cada uno? Razónalo:

- ¿Quién empieza con un error muchísimo mayor que los demás?
- Hay dos que casi no se mueven. ¿En cuál hablan las neuronas?
- ¿Quién tiene las curvas separadas?
- ¿Quién da pasos mayores que sus propios mandos?

Escribe los nombres de la tabla, entre comillas.
''', '''MI_DIAGNOSTICO = {
    "A": ...,
    "B": ...,
    "C": ...,
    "D": ...,
    "E": ...,
}
if any(d is ... for d in MI_DIAGNOSTICO.values()): print("✏ Todavía no: faltan pacientes por diagnosticar")
elif listo_1:
    aciertos = [MI_DIAGNOSTICO[letra] == CAMAS[letra] for letra in "ABCDE"]
    print("Has acertado", sum(aciertos), "de 5.", "" if all(aciertos) else "Vuelve a mirar: " + ", ".join(l for l, bien in zip("ABCDE", aciertos) if not bien))
    comprueba(sum(aciertos), 5)''', [
    '''    "A": "memoriza",''',
    '''    "B": "paso corto",''',
    '''    "C": "paso largo",''',
    '''    "D": "sin normalizar",''',
    '''    "E": "neuronas mudas",'''],
    "El que empieza con más de 100 mm está «sin normalizar». El que tiene un 100 % de mudas, eso mismo. El otro plano es «paso corto». El que tiene la azul en cero y la roja lejos, «memoriza». El del primer paso mayor que 1, «paso largo».",
    "Dos pacientes con **el mismo síntoma** (no aprende nada) tenían enfermedades distintas. Mirando solo el error, no se distinguen. Por eso hacen falta más aparatos.",
    titulo="Diagnostica a ojo"), md('''
> **Para recordar:** «no aprende» es un síntoma, no un diagnóstico.

## 4. El médico automático

Ahora escribe lo que has pensado. Es lo que hacen de verdad los programas que vigilan entrenamientos largos.
'''), *turno('''
Escribe las cinco condiciones, cada una con su comparación:

- `estan_mudas`: al final (`[-1]`), más de 0,95 de las neuronas son mudas.
- `sin_escala`: el **primer** error en los suyos (`[0]`) pasa de 100 milímetros.
- `se_separan`: al final, el error en los nuevos es más del **triple** que en los suyos.
- `no_avanza`: el primer paso es menor que 0,001.
- `da_saltos`: el primer paso es mayor que 1.
''', '''def diagnosticar(h):
    estan_mudas = ...
    sin_escala = ...
    se_separan = ...
    no_avanza = ...
    da_saltos = ...
    if any(c is ... for c in (estan_mudas, sin_escala, se_separan, no_avanza, da_saltos)): return ...
    if estan_mudas:
        return "neuronas mudas"
    if sin_escala:
        return "sin normalizar"
    if se_separan:
        return "memoriza"
    if no_avanza:
        return "paso corto"
    if da_saltos:
        return "paso largo"
    return "ninguna"

de_mentira = {"suyos": [40.0, 9.0], "nuevos": [40.0, 10.0], "mudas": [0.0, 0.0], "paso": [0.2, 0.1]}
listo = listo_1 and diagnosticar(de_mentira) is not ...
if not listo: print("✏ Todavía no: faltan condiciones, o los aparatos del apartado 2")
else:
    dice = {letra: diagnosticar(p[0]) for letra, p in pacientes.items()}
    for letra in dice:
        print(f"paciente {letra}: {dice[letra]:<16}", "✔" if dice[letra] == CAMAS[letra] else "✘ era " + CAMAS[letra])
    comprueba([diagnosticar(sana), sum(dice[l] == CAMAS[l] for l in dice)], ["ninguna", 5])''', [
    '''    estan_mudas = h["mudas"][-1] > 0.95''',
    '''    sin_escala = h["suyos"][0] > 100''',
    '''    se_separan = h["nuevos"][-1] > 3 * h["suyos"][-1]''',
    '''    no_avanza = h["paso"][0] < 0.001''',
    '''    da_saltos = h["paso"][0] > 1'''],
    "`h[\"mudas\"][-1] > 0.95`, `h[\"suyos\"][0] > 100`, `h[\"nuevos\"][-1] > 3 * h[\"suyos\"][-1]`, `h[\"paso\"][0] < 0.001` y `h[\"paso\"][0] > 1`.",
    "Cinco comparaciones. No usa ninguna red: usa **lo que tú has entendido**. Y a la sana la deja en paz, que también es importante.",
    titulo="Escribir el médico"), md('''
**Buen sitio para parar.**

## 5. Curar

Un diagnóstico sin tratamiento sirve de poco.
'''), *turno('''
Escribe el tratamiento de cada avería: qué valor hay que ponerle a ese ajuste. Los de una red sana son `paso=0.005`, `arranque=None`, `normalizar=True` y `cuantos=500`.
''', '''TRATAMIENTO = {
    "paso largo": {"paso": ...},
    "paso corto": {"paso": ...},
    "neuronas mudas": {"arranque": ...},
    "sin normalizar": {"normalizar": ...},
    "memoriza": {"cuantos": ..., "epocas": 40},
}
if any(v is ... for cura in TRATAMIENTO.values() for v in cura.values()): print("✏ Todavía no: faltan tratamientos")
elif listo:
    azar, curados = np.random.default_rng(12), {}
    for letra, averia in CAMAS.items():
        ajustes = paciente(averia, azar)
        curados[letra] = entrenar(**{**ajustes, **TRATAMIENTO[averia]})
        print(f"paciente {letra} ({averia}): fallaba {con_coma(pacientes[letra][0]['nuevos'][-1]):>5} mm → ahora {con_coma(curados[letra][0]['nuevos'][-1])}")
    comprueba([bool(c[0]["nuevos"][-1] < 3) for c in curados.values()], [True] * 5)''', {
    '''    "paso largo": {"paso": ...},''': '''    "paso largo": {"paso": 0.005},''',
    '''    "paso corto": {"paso": ...},''': '''    "paso corto": {"paso": 0.005},''',
    '''    "neuronas mudas": {"arranque": ...},''': '''    "neuronas mudas": {"arranque": None},''',
    '''    "sin normalizar": {"normalizar": ...},''': '''    "sin normalizar": {"normalizar": True},''',
    '''    "memoriza": {"cuantos": ..., "epocas": 40},''': '''    "memoriza": {"cuantos": 500, "epocas": 40},'''},
    "Los mismos valores que la red sana: 0.005, 0.005, None, True y 500.",
    "Todos curados. En la vida real, la única cura **cara** es la última: más datos. Las otras son cambiar un número. Por eso conviene descartarlas antes de mandar al robot a recoger datos otra semana.",
    titulo="Recetar"), md('''
## 6. Lo que ve la mano: ¿dónde creen que está su yema?

Todas estas redes contestan siempre, y sin dudar. Preguntémosles a las seis dónde estará la yema del índice, en la misma postura:
'''), code('''if listo:
    figura, cuadros = plt.subplots(1, 3, figsize=(14, 3.8))
    for cuadro, orden in zip(cuadros, x_nuevas[np.argsort(y_nuevas[:, 0])[[190, 100, 10]]]):     # dedo abierto, a medias y cerrado
        completa = np.array(RELAJADA, float)
        completa[:4] = orden
        ponerse(completa)
        cuadro.imshow(foto())
        for (letra, (_, predecir)), color in zip(pacientes.items(), ["#ff7043", "#ffee58", "#66bb6a", "#42a5f5", "#ec407a"]):
            c, f = a_pixel(predecir(orden)[0])
            cuadro.plot(np.clip(c, 4, 475), np.clip(f, 4, 355), "X", color=color, markersize=12, markeredgecolor="black", label=f"{letra}: {CAMAS[letra]}")
        c, f = a_pixel(predecir_sana(orden)[0])
        cuadro.plot(c, f, "P", color="white", markersize=13, markeredgecolor="black", label="la sana")
        cuadro.axis("off")
    cuadros[2].legend(fontsize=8, loc="center left", bbox_to_anchor=(1, 0.5))
    plt.show()'''), md('''
La sana acierta en las tres. Mira a las que no aprenden, la muda y la del paso corto: señalan **casi el mismo sitio** en las tres fotos. Han aprendido, como mucho, la respuesta de siempre: la media.
'''), md('''
## 7. La mente del robot
'''), code('''if listo:
    # Prueba 1: ¿usa lo que se le dice? Cuánto cambia la respuesta cuando cambia la orden
    for letra, (_, predecir) in pacientes.items():
        print(f"Prueba 1. {CAMAS[letra]:<16} sus respuestas varían {con_coma(np.linalg.norm(predecir(x_nuevas).std(axis=0))):>5} mm (la yema, de verdad, {con_coma(np.linalg.norm(y_nuevas.std(axis=0)))})")
    # Prueba 2: ¿se cura sola la muda si la dejamos más rato?
    terca, _ = entrenar(arranque=-12, epocas=200)
    print("Prueba 2. La muda, tras 200 épocas, falla", con_coma(terca["nuevos"][-1]), "mm, con", con_coma(100 * terca["mudas"][-1], 0), "% de mudas")'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
La muda no percibe **nada**: ninguna orden llega a la salida. Contesta lo mismo pase lo que pase, y su respuesta no varía ni un milímetro.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
La que memoriza cree que el mundo son sus quince ejemplos. La que da saltos cree cada vez una cosa. La muda, que su yema está siempre en el mismo sitio.

**3. ¿Cómo decide?**
Todas contestan con el mismo aplomo. **Una red no sabe que está enferma.** Si la conectas a un motor, el motor obedece.

**4. ¿Qué ha cambiado dentro al aprender?**
En la muda y en la del paso corto, casi nada: por eso el tamaño del paso es tan buen termómetro. Mira la prueba 2: esperar más no la cura. Sin culpa que le llegue, no hay nada que la mueva.

**5. ¿Qué ayuda necesita ahora?**
Un médico, que eres tú. Y desde hoy, tu función.
'''), md('''
## 8. Dónde está el aprendizaje

Has aprendido a mirar un aprendizaje **desde fuera** y decir si va bien. Eso vale para una red de 515 mandos y para una de mil millones.

**Con un bebé.** También en él importa el tamaño del paso. Si una tarea es demasiado fácil, no aprende; si es demasiado difícil, tampoco. Los padres ajustan la dificultad sin saberlo: primero le acercan el juguete, y luego un poquito más lejos.

**Dónde falla la comparación.** Un bebé que no progresa casi nunca tiene «un número mal puesto». Y se queja: llora, se aburre, busca otra cosa. La red sigue entrenando toda la noche sin decir ni pío.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| `diagnosticar` | En cada red que entrenes desde aquí |
| Mirar algo más que el error | En 5.10, con un robot que hace trampas |
| Neuronas mudas | En la etapa 9, con redes profundas |
| Conocer la cara de lo sano | En la etapa 13, con motores en vez de neuronas |
'''), md('''
## 9. Hito 3.11

**Identificar la avería de 5 entrenamientos mirando solo sus gráficas.** Tu diagnóstico a ojo tiene que estar completo. Y además, tu médico automático pasa consulta a **doce pacientes nuevos**, con otras semillas y otra gravedad. Entre ellos hay redes sanas. Tiene que acertar, por lo menos, once.
'''), code('''fallos = 0
if not listo or any(d is ... for d in MI_DIAGNOSTICO.values()):
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 4")
    fallos = 1
else:
    a_ojo = sum(MI_DIAGNOSTICO[letra] == CAMAS[letra] for letra in "ABCDE")
    print("A ojo:", a_ojo, "de 5")
    if a_ojo < 5:
        fallos = fallos + 1
    azar, bien = np.random.default_rng(3110), 0
    for averia in azar.permutation(AVERIAS * 2):
        historial, _ = entrenar(**paciente(averia, azar))
        dicho = diagnosticar(historial)
        bien = bien + (dicho == averia)
        print(f"tenía: {averia:<16} dice: {dicho}", "" if dicho == averia else "  ← mal")
    print("El médico automático acierta", bien, "de 12")
    if bien < 11:
        fallos = fallos + 1

if fallos == 0:
    print("HITO 3.11 SUPERADO")
    print("Y con él, la ETAPA 3. Tu mano se reconoce, se predice, se ve, nota cuándo cambia, y sabes mirarle la cabeza por dentro.")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `h["suyos"][0]` y `[-1]` | El primero y el último de la lista |
| `{**ajustes, **cura}` | Junta dos diccionarios. Si coinciden en algo, manda el segundo |
| `lambda **ajustes: ...` | Una función que acepta cualquier ajuste por su nombre y lo pasa tal cual |
| `4e-6` | 0,000004 |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.5. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `entrenar_apuntando(...)` | El `entrenar` de P3.5, con ajustes que se pueden estropear, y un historial de cuatro medidas |
| `paciente(averia, azar)` | Elige los ajustes de una avería, con una gravedad al azar |
| `historia_clinica(...)` | Dibuja las gráficas de varios entrenamientos |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El médico dice «memoriza» a la sana | Has comparado con `suyos` y `nuevos` al revés, o sin el triple |
| Dice «paso corto» a la muda | Las mudas se miran antes: el orden de los `if` importa |
| Una red tuya no se parece a ninguno de los cinco | Pasa. Prueba a entrenarla con **diez** ejemplos: si no logra ni memorizarlos, hay un error en el código |
| Todo son `nan` | Paso larguísimo. Divídelo entre diez, y otra vez |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Paso (*learning rate*) | Cuánto se mueven los mandos en cada corrección |
| Neurona muda o muerta (*dead ReLU*) | La que no habla en ningún ejemplo, y ya no puede aprender |
| Ajustes (*hiperparámetros*) | Los números que eliges tú, y que la red no aprende |
| Historial | Las medidas de un entrenamiento, época a época |

**Sigue en C3.11**, el último cuaderno de ciencia de la etapa: por qué ocurre cada avería, y cómo elegir el paso y el arranque sin adivinar.
''')]
