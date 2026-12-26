"""El cuaderno P4.2: ruido, media móvil, filtro de Kalman y sorpresa. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import HECHO, RECTAS
from comun4 import BANDEJA, TACTO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno ---
montar_tacto(con_bandeja)
servir()
VACIA = newtons()

def en_gramos():
    """Lo que nota cada yema, ya calibrado como en P4.1: en gramos, sin contar la bandeja."""
    return (newtons() - VACIA) / 9.81 * 1000

def vivir(pesos, segundos=0.6):
    """Alguien va cambiando de golpe lo que pesa el cubo. Se lee cada centésima. Devuelve el peso total que nota la mano, sin ruido."""
    servir(pesos[0], (10, 5))
    verdad = []
    for gramos in pesos:
        pesa("cubo", gramos)
        for _ in range(round(segundos * 100)):
            mujoco.mj_step(modelo, datos, nstep=5)
            verdad.append(en_gramos().sum())
    return np.array(verdad)

def cuanto_tiembla(filtrado, verdad, tramo=60):
    """El error típico cuando nada cambia: se mira solo la segunda mitad de cada tramo."""
    quietos = np.arange(len(verdad)) % tramo >= tramo // 2
    return float(np.sqrt(((np.array(filtrado) - verdad)[quietos] ** 2).mean()))

def cuanto_se_retrasa(filtrado, verdad, tramo=60):
    """En cada cambio de peso, cuánto tarda de más en cruzar la mitad del salto. La media, en milésimas de segundo."""
    retrasos = []
    for inicio in range(tramo, len(verdad), tramo):
        antes, despues = verdad[inicio - 1], verdad[inicio + tramo - 1]
        cruza = lambda serie: int(np.argmax((np.array(serie)[inicio:inicio + tramo] - (antes + despues) / 2) * np.sign(despues - antes) > 0))
        retrasos.append((cruza(filtrado) - cruza(verdad)) * 10)
    return float(np.mean(retrasos))

def dibujar(verdad, series, hasta=None, titulo=""):
    """La verdad en gris, y cada serie con su nombre y su color."""
    segundos = np.arange(len(verdad))[:hasta] / 100
    plt.figure(figsize=(10, 3.4))
    for nombre, serie, color in series:
        plt.plot(segundos, serie[:hasta], color=color, linewidth=1.4 if color != GRIS else 0.8, label=nombre)
    plt.plot(segundos, verdad[:hasta], color="black", linewidth=1.2, linestyle="--", label="la verdad")
    plt.xlabel("segundos")
    plt.ylabel("gramos")
    plt.title(titulo, fontsize=11)
    plt.legend(fontsize=8.5, ncol=4)
    plt.show()

PESOS = [30, 120, 60, 145, 90, 25, 110, 50, 135, 80]
VERDAD = vivir(PESOS)
AZAR = np.random.default_rng(0)
LECTURAS = VERDAD + AZAR.normal(0, 8, len(VERDAD))          # el sensor de verdad: cada lectura sale un poco distinta
print("Taller listo.", len(LECTURAS), "lecturas en", con_coma(len(LECTURAS) / 100), "segundos.")
'''

P = [md(r'''
# P4.2 · El pulso

**Etapa 4, se toca. Cuaderno de práctica.** Va después de C4.1.

## Qué vas a hacer hoy

La piel de P4.1 era perfecta. Una de verdad **tiembla**: aunque no pase nada, cada lectura sale un poco distinta. Si la mano se cree cada temblor, se asusta de su sombra. Si no se cree ninguno, se entera tarde de lo que sí pasa.

Hoy le enseñas a distinguir el **temblor** de la **noticia**. Irás de lo más simple a lo que llevan dentro los aviones, los móviles y casi todos los robots: el **filtro de Kalman**.

La idea que lo une todo: la mano no debe tener solo una opinión. Debe saber también **cuánto se fía de ella**.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué mide la desviación típica?", "Cuánto se apartan los datos de su media, por lo general (P2.5)."),
    ("Si haces la media de 25 medidas, ¿cuánto baja el temblor?", "Cinco veces: la raíz de 25 (C2.5)."),
    ("¿Qué le pasaba al dedo cuando frenaba con noticias viejas?", "Que temblaba sin parar: el retraso es un freno al revés (C1.5 y C2.3)."),
]), md('''
## 1. Preparar el taller

El camarero de P4.1, ya calibrado: habla en gramos. Alguien le va cambiando de golpe lo que lleva en la bandeja, diez veces en seis segundos. La piel se lee cien veces por segundo.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + TACTO + BANDEJA + CORRECTOR + EXTRA, True), md('''
## 2. Una mano asustadiza

En gris, lo que llega por el cable. La línea de rayas es lo que de verdad hay encima. La mano solo ve lo gris.
'''), code('''dibujar(VERDAD, [("lo que dice la piel", LECTURAS, GRIS)], 300)
saltos = np.abs(np.diff(LECTURAS)) > 15
print("La mano grita «¡algo ha cambiado!» si dos lecturas seguidas se llevan más de 15 gramos.")
print("Ha gritado", int(saltos.sum()), "veces. Cambios de verdad:", len(PESOS) - 1)'''), md('''
Se ha asustado más de cien veces, y solo había nueve motivos. Una mano así soltaría el vaso cada dos por tres.
'''), md('''
## 3. Conocer tu propio temblor

Lo primero es saber cuánto tiemblas. Y para eso basta con **quedarse quieto** y escuchar.
'''), *turno('''
La mano no se mueve durante dos segundos y nadie toca la bandeja. Todo lo que cambie en `quieta` es culpa del sensor. Calcula su desviación típica.
''', '''servir(70, (10, 5))
quieta = np.array([en_gramos().sum() + AZAR.normal(0, 8) for _ in range(200)])

def temblor_propio(quieta):
    return ...

comprueba(limpio(respuesta_de(temblor_propio, np.array([10.0, 14.0]))), 2.0)
listo_1 = hecho(temblor_propio, quieta)
if listo_1:
    TEMBLOR = float(temblor_propio(quieta))
    print("Mi piel tiembla", con_coma(TEMBLOR), "gramos")''', [
    '''    return quieta.std()'''],
    "`.std()`, como en P2.5.",
    "Nadie se lo ha dicho: lo ha medido ella. (El temblor que le he puesto es de 8.) Tú haces lo mismo: en silencio oyes tu propio zumbido de oídos, y sabes no hacerle caso.",
    titulo="Quédate quieta y escucha"), md('''
## 4. Hacer la media de lo último

Si cada lectura tiembla hacia un lado al azar, al juntar varias los temblores se compensan. Así que en vez de creerse la última, la mano hace la media de las **n** últimas. Se llama **media móvil**.
'''), *turno('''
Dentro del bucle, `lecturas[max(0, i - n + 1):i + 1]` son las `n` últimas lecturas hasta la `i`. (Al principio hay menos de `n`, y por eso el `max`.) Apunta su media.
''', '''def media_movil(lecturas, n):
    salida = []
    for i in range(len(lecturas)):
        salida.append(...)
    return salida

comprueba(numeros(respuesta_de(media_movil, np.array([0.0, 4.0, 8.0, 0.0]), 2)), [0.0, 2.0, 6.0, 4.0])
listo_2 = listo_1 and hecho(media_movil, LECTURAS[:5], 2)
if listo_2:
    print("  n | cuántas veces menos tiembla | cuánto se retrasa")
    for n in [1, 4, 9, 16, 36]:
        suave = media_movil(LECTURAS, n)
        print(f" {n:>2} | {con_coma(cuanto_tiembla(LECTURAS, VERDAD) / cuanto_tiembla(suave, VERDAD)):>27} | {con_coma(cuanto_se_retrasa(suave, VERDAD), 0):>6} milésimas")
    dibujar(VERDAD, [("la piel", LECTURAS, GRIS), ("media de 4", media_movil(LECTURAS, 4), AZUL), ("media de 36", media_movil(LECTURAS, 36), ROJO)], 300)''', [
    '''        salida.append(np.mean(lecturas[max(0, i - n + 1):i + 1]))'''],
    "`np.mean(...)` de ese trozo.",
    "Con cuatro tiembla la mitad, con nueve la tercera parte: la raíz de `n`. Pero mira la roja: cada cambio lo cuenta **tarde y en cuesta**, porque sigue haciendo media con el pasado. Con 36, a veces ni le da tiempo a llegar antes del cambio siguiente, y por eso su cuenta empeora.",
    titulo="La media móvil"), md('''
Es un trato injusto, y no hay manera de escapar de él **si siempre se hace lo mismo**: o tranquila y lenta, o rápida y nerviosa.

> **Para recordar:** todo filtro cambia temblor por retraso. Y en un robot, el retraso se paga: ya viste en C2.3 lo que hace un control con noticias viejas.

**Buen sitio para parar.**
'''), md('''
## 5. Una opinión que se corrige

Otra manera de verlo, sin guardar ninguna lista. La mano tiene una **opinión** sobre cuánto pesa la cosa. Llega una lectura nueva. La diferencia entre las dos es la **sorpresa** de P3.9. Y entonces corrige su opinión… **un poco**:

```text
   opinión nueva  =  opinión  +  k × (lectura − opinión)
                                     └──── sorpresa ────┘
```

`k` va de 0 a 1, y es **cuánto se fía de lo que acaba de notar**. Con 1, se lo cree todo. Con 0, es una cabezota.
'''), *turno('''
Escribe la corrección.
''', '''def corregir(opinion, lectura, k):
    return ...

comprueba(limpio(respuesta_de(corregir, 100, 110, 0.2)), 102.0)
listo_3 = listo_2 and hecho(corregir, 1.0, 1.0, 0.5)
def con_k_fija(lecturas, k):
    opinion, salida = lecturas[0], []
    for lectura in lecturas:
        opinion = corregir(opinion, lectura, k)
        salida.append(opinion)
    return salida

if listo_3:
    for k in [0.5, 0.2, 0.1, 0.05]:
        suave = con_k_fija(LECTURAS, k)
        print(f"k = {con_coma(k, 2)}: tiembla {con_coma(cuanto_tiembla(LECTURAS, VERDAD) / cuanto_tiembla(suave, VERDAD))} veces menos, y se retrasa {con_coma(cuanto_se_retrasa(suave, VERDAD), 0)} milésimas")''', [
    '''    return opinion + k * (lectura - opinion)'''],
    "Es la fórmula del dibujo, letra por letra.",
    "El mismo trato, con otro disfraz. Pero ahora hay **un solo mando**, `k`, y eso abre una puerta: ¿y si `k` no fuera siempre igual?",
    titulo="Corregirse un poco"), md('''
## 6. Saber cuánto te fías de ti

Piensa en ti. Llegas a una ciudad nueva y preguntas dónde está la estación. No tienes ni idea, así que te crees a la primera persona. Un mes después alguien te dice que está en otro sitio: ya no te lo crees tan fácil. ¿Qué ha cambiado? No la gente: **tu duda**.

La mano llevará dos números en la cabeza: su **opinión** y su **duda**, las dos en gramos. Y decide cuánto fiarse comparando dos cosas: lo que duda **de sí misma** y lo que tiembla **su piel**.
'''), md(r'''
$$k = \frac{\text{duda}^2}{\text{duda}^2 + \text{temblor}^2}$$

- Si dudo mucho, `k` se acerca a 1: *«cuéntame, que no sé nada»*.
- Si estoy segura, `k` se acerca a 0: *«ya, ya»*.

Y la duda tampoco se queda quieta. Cada lectura la **baja**, porque he aprendido algo. Y cada instante que pasa la **sube** un poquito, porque el mundo puede haber cambiado sin avisar.
'''), *turno('''
Escribe `k`. (De dónde sale la fórmula, en C4.2.)
''', '''def cuanto_me_fio(duda, temblor):
    return ...

comprueba(limpio(respuesta_de(cuanto_me_fio, 3.0, 4.0)), 0.36)
listo_4 = listo_3 and hecho(cuanto_me_fio, 1.0, 1.0)
if listo_4:
    opinion, duda = 0, 1000                                    # no tiene ni idea, y lo sabe
    for n, lectura in enumerate(quieta[:8]):
        k = cuanto_me_fio(duda, TEMBLOR)
        opinion, duda = corregir(opinion, lectura, k), duda * np.sqrt(1 - k)
        print(f"lectura {n + 1}: nota {con_coma(lectura):>5} | se fía un {con_coma(k * 100, 0):>3} % | opina {con_coma(opinion):>5}, con una duda de {con_coma(duda)}")
    print("De verdad son 70 gramos")''', [
    '''    return duda ** 2 / (duda ** 2 + temblor ** 2)'''],
    "`duda ** 2 / (duda ** 2 + temblor ** 2)`.",
    "Fíjate en la primera: se la cree entera. La segunda, a medias; la tercera, un tercio; la cuarta, un cuarto. Es decir, está haciendo **la media de todas**, y nadie se lo ha pedido. Ha salido solo de comparar dudas.",
    titulo="La confianza"), md('''
## 7. La sorpresa

Falta la pieza que rompe el trato injusto. Cuando la mano lleva un rato segura y de pronto nota 90 gramos más, tiene dos explicaciones: o ha temblado una barbaridad, o **ha pasado algo**.

Sabe cuánto suele temblar. Así que puede echar la cuenta, como en P3.9: si la sorpresa es **más de cuatro veces** lo normal, no es temblor. Y lo que toca entonces no es corregir un poco. Es **volver a dudar de todo**.
'''), *turno('''
Lo normal es que la sorpresa mida unos `np.sqrt(duda ** 2 + temblor ** 2)`: lo que dudo yo y lo que tiembla la piel, juntos. Escribe la condición: que la sorpresa, sin signo, sea mayor que `limite` veces eso.
''', '''def ha_pasado_algo(sorpresa, duda, temblor, limite=4):
    return ...

comprueba([respuesta_de(ha_pasado_algo, s, 3.0, 4.0) for s in [19.0, -21.0]], [False, True])
listo = listo_4 and hecho(ha_pasado_algo, 1.0, 1.0, 1.0)

def kalman(lecturas, temblor, con_sorpresa=True, cambia=0.4):
    """cambia: cuántos gramos creo que puede variar el peso entre dos lecturas, cuando no pasa nada especial."""
    opinion, duda, salida, avisos = lecturas[0], temblor, [], []
    for n, lectura in enumerate(lecturas):
        duda = np.sqrt(duda ** 2 + cambia ** 2)                          # ha pasado un instante: dudo un poco más
        sorpresa = lectura - opinion
        if con_sorpresa and ha_pasado_algo(sorpresa, duda, temblor):
            duda = 1000                                                  # olvida lo que creías
            avisos.append(n)
        k = cuanto_me_fio(duda, temblor)
        opinion = corregir(opinion, lectura, k)
        duda = duda * np.sqrt(1 - k)                                     # he aprendido algo: dudo menos
        salida.append(opinion)
    return salida, avisos

if listo:
    sin_sorpresa, _ = kalman(LECTURAS, TEMBLOR, con_sorpresa=False)
    filtrado, avisos = kalman(LECTURAS, TEMBLOR)
    for nombre, serie in [("media de 16", media_movil(LECTURAS, 16)), ("Kalman, sin sorpresa", sin_sorpresa), ("Kalman, con sorpresa", filtrado)]:
        print(f"{nombre:<21} tiembla {con_coma(cuanto_tiembla(LECTURAS, VERDAD) / cuanto_tiembla(serie, VERDAD))} veces menos, y se retrasa {con_coma(cuanto_se_retrasa(serie, VERDAD), 0)} milésimas")
    dibujar(VERDAD, [("la piel", LECTURAS, GRIS), ("media de 16", media_movil(LECTURAS, 16), AZUL), ("Kalman con sorpresa", filtrado, ROJO)], 300)
    print("Ha gritado «¡algo ha cambiado!»", len(avisos), "veces. Cambios de verdad:", len(PESOS) - 1)''', [
    '''    return bool(abs(sorpresa) > limite * np.sqrt(duda ** 2 + temblor ** 2))'''],
    "`bool(abs(sorpresa) > limite * np.sqrt(duda ** 2 + temblor ** 2))`.",
    "Tranquila **y** rápida. No es magia, ni ha escapado del trato: es que ya no hace siempre lo mismo. Mientras nada cambia, escucha poco; cuando algo la sorprende, escucha del todo.",
    titulo="¡Eso no es temblor!"), md('''
Acabas de escribir un **filtro de Kalman**, de verdad. Rudolf Kalman lo publicó en 1960, y pocos años después guiaba las naves Apolo hacia la Luna. La regla de la sorpresa es un añadido muy corriente.

> **Para recordar:** opinión y duda van siempre juntas. Quien solo tiene opinión no sabe cuándo cambiarla.
'''), md('''
## 8. Lo que ve la mano

En P4.1 el tacto adivinaba **dónde** está el cubo. Con una piel que tiembla, esa adivinanza también tiembla: son dos números, columna y fila, y cada uno lleva su filtro.

En el vídeo, la mano tiene el ojo tapado y alguien le va cambiando el cubo de sitio. La cruz **roja** es lo que dice el tacto a pelo. La **blanca**, lo que opina después de filtrar.
'''), code('''if listo:
    azar, repartos, vistos = np.random.default_rng(1), [], []
    for _ in range(8):                                              # las ocho lecciones que le dio el ojo en P4.1
        servir(100, sitio_al_azar(azar))
        repartos.append(en_gramos() / en_gramos().sum())
        vistos.append(ver_cubo(foto()))
    SITIOS = np.linalg.lstsq(np.array(repartos), np.array(vistos), rcond=None)[0]

    a_pelo, verdad, fotos = [], [], []
    for sitio in [(38, 30), (-28, 3), (38, -30)]:
        servir(140, sitio)
        for _ in range(45):
            nota = en_gramos() + azar.normal(0, 4, 4)               # cada yema tiembla 4 gramos: entre las cuatro, 8
            a_pelo.append(nota / nota.sum() @ SITIOS)
            imagen = foto()
            verdad.append(ver_cubo(imagen))
            fotos.append(imagen)
            mujoco.mj_step(modelo, datos, nstep=5)
    a_pelo, verdad = np.array(a_pelo), np.array(verdad)
    tiembla = a_pelo[:45].std(axis=0)
    tranquilo = np.column_stack([kalman(a_pelo[:, n], tiembla[n])[0] for n in [0, 1]])
    video = []
    for imagen, crudo, limpia in zip(fotos, a_pelo, tranquilo):
        cuadro = cruz(imagen, limpia)
        video.append(np.where((cruz(imagen, crudo) != imagen).any(axis=2, keepdims=True), np.array([255, 40, 40], np.uint8), cuadro))
    mediapy.show_video(video, fps=15, width=480)
    lejos = lambda puntos: con_coma(np.linalg.norm(puntos - verdad, axis=1).mean())
    print("Distancia media a donde está el cubo. A pelo:", lejos(a_pelo), "píxeles. Filtrado:", lejos(tranquilo), "píxeles")'''), md('''
¿Y el ojo, no tiembla? También. En una foto con poca luz, cada píxel sale con grano. Vamos a ensuciar una foto a lo bestia:
'''), code('''azar = np.random.default_rng(2)
servir(100, (20, 10))
limpia = foto()
sitios = []
for _ in range(20):
    sucia = np.clip(limpia + azar.normal(0, 25, limpia.shape), 0, 255).astype(np.uint8)
    sitios.append(ver_cubo(sucia))
mediapy.show_images([limpia, sucia], titles=["limpia", "con grano"], width=400)
azules = int(((limpia[:, :, 2] > 100) & (limpia[:, :, 0] < 50)).sum())
print("Cada píxel tiembla 25. El centro del cubo tiembla", con_coma(np.array(sitios).std(axis=0).mean(), 2), "píxeles. El cubo ocupa", azules, "píxeles")'''), md('''
Cada píxel tiembla mucho, y el centro del cubo, más o menos uno. Es la misma raíz de `n`: el centro es una media de **miles** de píxeles. El ojo lleva el filtro puesto, y sin retraso, porque los mira todos a la vez.

| | Tiembla | Se retrasa |
|---|---|---|
| El **tacto** | Mucho: son cuatro números | Casi nada: cien lecturas por segundo, o más |
| El **ojo** | Poco: cientos de miles de números | Bastante: treinta fotos por segundo, y hay que mirarlas |

Uno es rápido y nervioso, y el otro, lento y tranquilo. Justo lo que hace falta para trabajar en pareja. Será el tema 4.3.
'''), md('''
## 9. La mente del robot

Cuatro situaciones para las que nadie la ha preparado:
'''), code('''if listo:
    azar = np.random.default_rng(4)
    t = np.arange(300) / 100
    casos = {"1. Una mosca de 2 gramos se posa": np.where(t < 1, 70, 72.0),
             "2. Alguien vierte arena, despacio": 40 + np.clip(t - 0.5, 0, 2) * 40,
             "3. Un motor vecino vibra": np.full(300, 70.0),
             "4. Un chispazo en el cable": np.full(300, 70.0)}
    figura, cuadros = plt.subplots(2, 2, figsize=(11, 5), sharex=True)
    for cuadro, (nombre, verdad) in zip(cuadros.ravel(), casos.items()):
        lecturas = verdad + azar.normal(0, TEMBLOR, 300)
        if nombre[0] == "3":
            lecturas += 12 * np.sin(2 * np.pi * 3 * t)
        if nombre[0] == "4":
            lecturas[150] += 90
        opina, avisos = kalman(lecturas, TEMBLOR)
        cuadro.plot(t, lecturas, color=GRIS, linewidth=0.6)
        cuadro.plot(t, verdad, "k--", linewidth=1)
        cuadro.plot(t, opina, color=ROJO, linewidth=1.6)
        cuadro.set_title(nombre, fontsize=10)
        print(f"{nombre:<36} avisos: {len(avisos)} | al final opina {con_coma(opina[-1])} y son {con_coma(verdad[-1])} | peor error {con_coma(np.abs(opina - verdad)[60:].max())}")
    plt.show()'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Percibe los cambios grandes al instante. La mosca se le escapa: se posa, y ella no dice nada. Dos gramos caben dentro de su temblor, y ha aprendido a no escucharlo. Todo filtro tiene su mosca.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Cree que el mundo está **quieto y a veces da saltos**, porque es lo que le hemos escrito. La arena no hace ninguna de las dos cosas: sube despacio, y va siempre por detrás.

**3. ¿Cómo decide?**
Compara lo que duda con lo que tiembla. Todo descansa en que el temblor va **cada vez por su lado**. La vibración no: sube varias veces seguidas y luego baja varias veces seguidas. Para ella eso son noticias, y las sigue.

**4. ¿Qué ha cambiado dentro al aprender?**
Un número medido, su temblor. Y dos que cambian cien veces por segundo: lo que opina y lo que duda. Es la primera vez en el curso que la mano tiene **memoria** mientras actúa.

**5. ¿Qué ayuda necesita ahora?**
El chispazo la engaña: una sola lectura loca, y se lo cree todo. Le vendría bien esperar a **dos** sorpresas seguidas antes de cambiar de opinión. Le costaría una centésima de retraso. También necesita imaginar mejor el mundo: si supiera que cae arena, la adelantaría.
'''), md('''
## 10. Dónde está el aprendizaje

Hoy la mano ha aprendido poco, y muy importante: **cuánto fiarse de sí misma**. Lo ha medido quedándose quieta.

**Con un bebé.** Al principio cualquier ruido lo sobresalta. A las semanas, duerme con la tele puesta y se despierta si cambia la voz: ha aprendido qué es lo de siempre. Ahora mismo tú no notas la ropa. En cuanto has leído esta frase, sí.

**Dónde falla la comparación.** Tu cerebro no lleva una cuenta con dos números. Hay experimentos en los que las personas se comportan **como si** pesaran sus dudas así, y en otros, no. Cómo lo hacen las neuronas no está claro.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Juntar dos opiniones según su duda | En 4.3, con dos sentidos distintos |
| Filtrar la fuerza sin retrasarla | En 4.5, para apretar lo justo |
| Darse cuenta de un cambio brusco | En 4.4: un resbalón es una sorpresa |
| Opinión y duda | En 5.9, la curiosidad: ir adonde más dudas |
'''), md('''
## 11. Hito 4.2

**Reducir el ruido al menos a la mitad sin añadir más de 50 milésimas de retraso.** Y una exigencia más, para que no baste con una media móvil: reducirlo a la **cuarta parte**.

Son seis manos nuevas. Cada una tiembla distinto y no te dicen cuánto: antes de empezar, cada una se queda dos segundos quieta y se escucha.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 7")
    fallos = 1
else:
    for caso in range(6):
        azar = np.random.default_rng(420 + caso)
        secreto, pesos = azar.uniform(5, 12), [azar.uniform(20, 150)]
        while len(pesos) < 12:
            otro = azar.uniform(20, 150)
            if abs(otro - pesos[-1]) > 40:
                pesos.append(otro)
        verdad = vivir(pesos)
        lecturas = verdad + azar.normal(0, secreto, len(verdad))
        suyo = float(temblor_propio(70 + azar.normal(0, secreto, 200)))
        filtrado, _ = kalman(lecturas, suyo)
        veces, retraso = cuanto_tiembla(lecturas, verdad) / cuanto_tiembla(filtrado, verdad), cuanto_se_retrasa(filtrado, verdad)
        bien = veces >= 4 and retraso <= 50
        print(f"Mano {caso + 1}: se mide un temblor de {con_coma(suyo):>4} (era {con_coma(secreto):>4}) | tiembla {con_coma(veces)} veces menos | se retrasa {con_coma(retraso, 0)} milésimas", "" if bien else "  ← mal")
        if not bien:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 4.2 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `np.diff(lista)` | Cada número menos el anterior |
| `for n, lectura in enumerate(lecturas)` | Va dando la posición y la lectura |
| `salida, avisos = kalman(...)` | La función devuelve dos listas |
| `np.where(condición, a, b)` | Donde se cumple, `a`; donde no, `b` |
'''), md('''
## 12. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P4.1. Lo nuevo está en R:

| Orden | Qué hace |
|---|---|
| `vivir(pesos)` | Cambia lo que pesa el cubo cada 0,6 segundos y apunta, cada centésima, lo que nota la mano. Los dedos ceden y rebotan un poco: por eso la verdad no es un escalón perfecto |
| `cuanto_tiembla(filtrado, verdad)` | El error típico cuando ya no cambia nada |
| `cuanto_se_retrasa(filtrado, verdad)` | Cuánto tarda en cruzar la mitad de cada salto |
| `dibujar(...)` | La gráfica con la verdad a rayas |

El ruido lo pone `AZAR.normal(0, 8, ...)`: MuJoCo no lo trae.

## 13. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El filtro no se mueve nunca | La duda ha bajado a cero: falta sumarle `cambia` en cada instante |
| Avisa continuamente | El temblor está medido de menos, o `limite` es demasiado bajo |
| Tarda muchísimo en los saltos | `ha_pasado_algo` da siempre falso. ¿Falta el `abs`? |
| Tiembla igual que la piel | `k` sale siempre cerca de 1: mira si has cambiado la duda por el temblor |

## 14. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Ruido | Lo que cambia en una lectura sin que cambie el mundo |
| Filtro | Lo que separa el ruido de la noticia |
| Media móvil | La media de las últimas lecturas |
| Filtro de Kalman | Una opinión con su duda, que se corrige según cuánto se fía |
| Ganancia (`k`) | Qué parte de la sorpresa se cree |

**Sigue en C4.2**, el cuaderno de ciencia: de dónde sale esa fórmula de la confianza, y por qué dos opiniones malas juntas valen más que una buena.
''')]
