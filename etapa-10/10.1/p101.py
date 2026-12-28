"""El cuaderno P10.1: crear, guardar y repetir 50 demostraciones, con el ratón y con un programa. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun7 import COGIDAS
from comun8 import BRAZO, LLEGAR, PIEZAS, VIAJAR
from comun10 import EJEMPLO, EXPERTO, LIENZO, MANDO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
import json
from pathlib import Path

def carpeta_de_datos():
    """La carpeta datos/ del curso, como en P2.5. Si el cuaderno está suelto, como en Colab, una a su lado."""
    for sitio in [Path.cwd(), *Path.cwd().parents]:
        if (sitio / "herramientas" / "cuaderno.py").exists():
            return sitio / "datos"
    return Path("datos")

SITIOS = ZONA + np.random.default_rng(101).uniform([-80, -100], [80, 100], (5, 2))       # dónde estará la pieza en tus cinco demostraciones
print("Taller listo.")
'''

P = [md(r'''
# P10.1 · Mira cómo lo hago

**Etapa 10, aprende mirando. Cuaderno de práctica.** Va después de C9.5. Es el primero de la etapa.

## Qué vas a hacer hoy

Nadie aprende a atarse los zapatos probando nudos al azar. Alguien se agacha a tu lado, y te dice: «**mira cómo lo hago**».

Hasta hoy, la mano lo ha aprendido todo probando. Funciona, pero hay tareas largas en las que acertar por casualidad no pasa nunca. A partir de hoy también va a aprender de otra manera: mirando a quien ya sabe. Y quien ya sabe **eres tú**.

1. Llevarás la mano con tu **ratón**, y ella lo hará de verdad en la simulación.
2. Un programa hará otras 45 veces la misma tarea.
3. Guardarás las 50 en un archivo: lo que ve, lo que siente y lo que se le manda.
4. Comprobarás que ese archivo se puede abrir y repetir. Y descubrirás hasta dónde llega un robot que solo sabe **repetir**.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué hacía la mano en P2.5 para ir a la cruz?", "Buscar en su álbum el recuerdo más parecido, y repetirlo."),
    ("En P8.5, ¿quién decidía qué se hace en cada momento?", "Una máquina de estados, escrita por ti."),
    ("¿Cómo encuentra el brazo la postura para llegar a un sitio?", "Dando pasos: mira cuánto falta, y corrige (P8.1)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + BRAZO + LLEGAR + VIAJAR + COGIDAS + PIEZAS + MANDO + EXPERTO + LIENZO + EJEMPLO + EXTRA, True), md('''
## 2. Un mando de cuatro números

La tarea de toda la etapa es esta: **coger la pieza azul y dejarla en el círculo amarillo**.

El brazo y la mano tienen 22 motores. Nadie puede llevar 22 motores con un ratón. Así que repartimos el trabajo:

| Quién | Qué decide |
|---|---|
| Quien enseña | Cuatro números, diez veces por segundo: `x`, `y`, `alto` y cuánto `cierra` (0, abierta; 1, cerrada) |
| La máquina | Los 22 ángulos que hacen falta para cumplirlo, con lo de P8.1 y la postura que aprendió en P7.2 |

A esto se le llama **teleoperar**: llevar un robot a distancia. Así se enseña hoy a la mayoría de los robots que aprenden mirando.

Primero, el programa que ya sabe hacerlo. Lo llamamos el **experto**. Es como el de P8.5, pero dice las cosas con el mando.
'''), code('''vistas = []
empezar_demo(*ZONA)
ordenes = experto(*ZONA)
for orden in ordenes:
    obedecer(orden, vistas)
lejos, inclinada = como_ha_quedado()
print(f"Son {len(ordenes)} órdenes de cuatro números, en {con_coma(len(ordenes) / HZ)} segundos")
for n in [0, 20, 40, len(ordenes) - 1]:
    print(f"orden {n:>2}:  x = {round(ordenes[n, 0]):>4}   y = {round(ordenes[n, 1]):>4}   alto = {round(ordenes[n, 2]):>3}   cierra = {con_coma(ordenes[n, 3])}")
print(f"La pieza ha quedado a {con_coma(lejos)} mm de la marca")
mediapy.show_video(vistas, fps=HZ, width=480)'''), md('''
**Qué acabas de ver.** Una tarea entera, dicha con una lista de 66 filas y cuatro columnas. Eso es una **demostración**: alguien que sabe, haciéndolo una vez.

## 3. Ahora, tú

Vas a llevar la mano por la mesa, vista desde arriba, en un dibujo. Pero el dibujo mide en **píxeles** y la mano en **milímetros**. Antes hay que saber pasar de uno a otro.

```
 (0, 0) ────────→ columna            En la esquina de arriba a la izquierda
   │                                 está el punto x = 820, y = 620.
   │      mesa                       Al bajar por el dibujo, x disminuye.
   ↓                                 Al ir a la derecha, disminuye y.
  fila        (brazo)                Cada milímetro son 0,6 píxeles.
```
'''), *turno('''
La primera línea ya está: `x` es lo que hay arriba, menos lo que has bajado. Y para pasar de píxeles a milímetros se **divide** entre la escala.
Haz lo mismo con `y`: `IZQUIERDA - columna / ESCALA`.
''', '''def a_milimetros(columna, fila):
    x = ARRIBA - fila / ESCALA
    y = ...
    return x, y

prueba = respuesta_de(a_milimetros, 372.0, 300.0)
comprueba([round(float(numero)) for numero in prueba] if prueba is not ... and prueba[1] is not ... else Ellipsis, [320, 0])
listo_1 = prueba is not ... and prueba[1] is not ...
if listo_1:
    print("La marca amarilla está en la columna 102 y la fila 222. En milímetros:", *[round(numero) for numero in a_milimetros(102, 222)])''', [
    '''    y = IZQUIERDA - columna / ESCALA'''],
    "`IZQUIERDA - columna / ESCALA`.",
    """Una resta y una división. Es lo mismo que hace un mapa: una escala, y un punto de partida.

En C10.1 verás que esto se complica cuando lo que se copia no es un punto, sino **una mano entera**, con dedos que no miden lo mismo que los del robot.""",
    titulo="Del dibujo a la mesa"), md('''
Aquí tienes la mesa. Son **cinco piezas**, y cada una se hace con tres clics:

1. **Clic en la mano**, abajo, para empezar. Ella sola baja a la altura de la mesa.
2. Mueve el ratón, sin apretar. La mano te sigue, como mucho a 40 centímetros por segundo. Acércate a la pieza **por detrás**, con la boca de la mano mirando hacia ella, hasta que quede dentro. **Clic**: cierra y levanta.
3. Llévala al círculo amarillo. **Clic**: la posa y abre.
4. Aparta la mano **hacia atrás**, hacia el brazo. Al cabo de un segundo, sale la siguiente pieza.

Al acabar las cinco, pulsa «Copiar el texto». No tiene que salir perfecto. Que se note que eres una persona es parte de la gracia.
'''), code('''lienzo(SITIOS)'''), md('''
Pega el texto entre las comillas de la primera línea, y ejecuta. Si lo dejas vacío, se usan cinco trazos **de ejemplo**: los ha hecho un ratón simulado, que tiembla y duda como una persona. Pero los buenos son los tuyos.
'''), code('''MI_TEXTO = ""

if listo_1:
    trazos = leer_trazos(MI_TEXTO or EJEMPLO)
    QUIEN = "tu mano" if MI_TEXTO else "ejemplo"
    mias, vistas = [], []
    for n, (trazo, sitio) in enumerate(zip(trazos, SITIOS)):
        por_donde = np.array([a_milimetros(columna, fila) for columna, fila, cerrada in trazo])
        mias.append(con_alto_y_cierre(por_donde, trazo[:, 2]))       # la altura y el cierre los pone la máquina
        empezar_demo(*sitio)
        for orden in mias[-1]:
            obedecer(orden, vistas if n == 0 else None)
        lejos, inclinada = como_ha_quedado()
        print(f"{QUIEN}, pieza {n + 1}: {con_coma(len(mias[-1]) / HZ):>4} segundos, y queda a {con_coma(lejos)} mm de la marca")
    plt.figure(figsize=(6, 5))
    for ordenes, sitio in zip(mias, SITIOS):
        plt.plot(-ordenes[:, 1], ordenes[:, 0], color=VERDE, label=QUIEN if sitio is SITIOS[0] else None)
        del_programa = experto(*sitio)
        plt.plot(-del_programa[:, 1], del_programa[:, 0], color=GRIS, linestyle="--")
    plt.plot([], [], color=GRIS, linestyle="--", label="el programa")
    plt.plot(-SITIOS[:, 1], SITIOS[:, 0], "o", color=AZUL, label="las piezas")
    plt.plot(-DEJAR[1], DEJAR[0], "o", color="#e0b000", markersize=16, label="la marca")
    plt.gca().set_aspect("equal")
    plt.xlabel("hacia la derecha (mm)")
    plt.ylabel("hacia delante (mm)")
    plt.legend(fontsize=8)
    plt.show()
    mediapy.show_video(vistas, fps=HZ, width=480)'''), md('''
**Qué acabas de ver.** Un gesto hecho con el ratón, y un brazo de casi un metro haciéndolo. Las líneas grises son lo que habría hecho el programa: siempre el mismo arco, limpio. Las verdes se tuercen, dudan y tardan más. Son de otro estilo, y las dos valen. **Hay muchas maneras buenas de hacer lo mismo.** Guarda esta idea: en 10.6 dará un problema muy serio.

Fíjate también en quién ha puesto qué. La persona, por dónde y cuándo. La máquina, la altura, la fuerza de los dedos y los 22 ángulos.

## 4. Qué se apunta

Con las órdenes solas no basta. El día de mañana, una red tendrá que decidir **mirando**: «veo esto, siento esto, ¿qué hago?». Así que en cada décima de segundo se apuntan tres cosas:

| Se apunta | Qué es |
|---|---|
| `foto` | Lo que ve el ojo de la palma: 48 filas por 64 columnas |
| `siente` | Dónde está la mano de verdad y cuánto están cerrados los dedos, según sus sensores |
| `orden` | Los cuatro números que manda el experto |

Y hay una trampa. En cada décima hay **dos** fotos posibles: la de antes de obedecer la orden y la de después. ¿Cuál se guarda con ella?

Piensa en cuándo se usará. La red verá la foto de **ahora** y tendrá que decir la orden que viene. Nunca tendrá la foto de lo que aún no ha pasado.
'''), *turno('''
`antes` es lo que veía y sentía **antes** de obedecer, y `despues`, al acabar. Devuelve la pareja que hay que guardar, con una coma en medio: primero lo que ve, y luego la orden.
''', '''def pareja(antes, orden, despues):
    return ...

prueba = respuesta_de(pareja, "ve la pieza lejos", "acércate", "ve la pieza cerca")
comprueba(list(prueba) if hecho(pareja, 1, 2, 3) else Ellipsis, ["ve la pieza lejos", "acércate"])
listo_2 = listo_1 and hecho(pareja, 1, 2, 3)

def grabar(ordenes, x, y, quien):
    """Hace una demostración y la apunta entera. Devuelve una libreta con las tablas, dónde estaba la pieza y cómo ha quedado."""
    empezar_demo(x, y)
    ordenes, apuntes = np.asarray(ordenes, np.float32), []
    antes = lo_que_ve(), lo_que_siente()
    for orden in ordenes:
        obedecer(orden)
        despues = lo_que_ve(), lo_que_siente()
        apuntes.append(pareja(antes, orden, despues))
        antes = despues
    lejos, inclinada = como_ha_quedado()
    return {"foto": np.array([ve[0] for ve, _ in apuntes]), "siente": np.array([ve[1] for ve, _ in apuntes], np.float32), "orden": np.array([manda for _, manda in apuntes]),
            "empieza": [x, y], "acaba": [lejos, inclinada], "quien": quien}

if listo_2:
    demos = [grabar(ordenes, *sitio, QUIEN) for ordenes, sitio in zip(mias, SITIOS)]
    una = demos[0]
    print("En la primera demostración hay:", *[f"{nombre} {una[nombre].shape}" for nombre in ["foto", "siente", "orden"]], sep="   ")
    print("Acaba a", con_coma(una["acaba"][0]), "mm de la marca")''', [
    '''    return antes, orden'''],
    "`return antes, orden`.",
    """Es el error más corriente al montar un conjunto de demostraciones. No da ningún aviso: el archivo se guarda, la red entrena, y luego el robot va siempre una décima por detrás.

Una pareja así, «veo esto, hago esto», es lo mismo que un ejemplo de P3.5: una entrada y su respuesta buena. Solo que ahora la respuesta la pone el experto.""",
    titulo="La foto de antes"), md('''
### Lo que ve la mano

Miremos la primera demostración por dentro, con los tres sentidos a la vez: lo que se manda, lo que notan los sensores y lo que ve la cámara.
'''), code('''if listo_2:
    foto_de, siente, orden = una["foto"].astype(int), una["siente"], una["orden"]
    azules = ((foto_de[..., 2] > 90) & (foto_de[..., 0] * 2 < foto_de[..., 2]) & (foto_de[..., 1] * 2 < foto_de[..., 2])).sum(axis=(1, 2))
    segundos = np.arange(len(orden)) / HZ
    fig, cuadros = plt.subplots(1, 3, figsize=(13, 3))
    cuadros[0].plot(segundos, np.linalg.norm(orden[:, :3] - siente[:, :3], axis=1), color=ROJO)
    cuadros[0].set_title("cuánto le falta a la mano para la orden (mm)", fontsize=9)
    cuadros[1].plot(segundos, orden[:, 3], color=GRIS, label="lo que se manda")
    cuadros[1].plot(segundos, siente[:, 3], color=VERDE, label="lo que nota")
    cuadros[1].set_title("cuánto cierra (de 0 a 1)", fontsize=9)
    cuadros[1].legend(fontsize=8)
    cuadros[2].plot(segundos, azules, color=AZUL)
    cuadros[2].set_title("píxeles azules en la foto", fontsize=9)
    for cuadro in cuadros:
        cuadro.set_xlabel("segundos")
    plt.show()
    cerrada = orden[:, 3] > 0.99
    print(f"Con la orden de cerrar del todo, los dedos se quedan en {con_coma(siente[cerrada, 3].max(), 2)}. La pieza no les deja más")
    print(f"La mano va por detrás de la orden: {round(np.linalg.norm(orden[:, :3] - siente[:, :3], axis=1).max())} mm, cuando más")
    cuales = np.linspace(0, len(orden) - 1, 6).astype(int)
    mediapy.show_images([np.kron(una["foto"][n], np.ones((4, 4, 1), np.uint8)) for n in cuales], titles=[f"{con_coma(n / HZ)} s" for n in cuales])'''), md('''
- **La orden va por delante.** La mano tarda un par de décimas en llegar. Con el brazo parado, casi no falta nada.
- **Los dedos nunca llegan al 1.** Quieren cerrar más de lo que la pieza deja. Eso es **apretar**, como en la etapa 4. La cámara no puede verlo: una mano que aprieta y otra que solo roza salen iguales en la foto.
- **La pieza no desaparece del todo** al cogerla. El ojo está arriba, y ve la tapa por el hueco de los dedos.
- **El círculo amarillo solo sale al final.** Ni el programa ni tú lo habéis buscado con ese ojo: ya sabíais dónde estaba. Lo que el experto sabe y la foto no enseña es un problema clásico. Aquí no lo es, porque la marca no se mueve nunca.

## 5. Cuarenta y cinco más, y tirar las malas

Un experto de verdad también falla. A nuestro programa le vamos a **estropear la vista**: cree que la pieza está unos milímetros más allá o más acá. Casi siempre le sale bien, y alguna vez no.

Una demostración mala enseña a hacerlo mal. Hay que decidir cuáles se quedan.
'''), *turno('''
Vale si ha quedado a menos de 20 milímetros de la marca **y** se inclina menos de 5 grados. Las dos cosas: `lejos < BIEN_DEJADA and inclinada < 5`.
''', '''def vale(lejos, inclinada):
    return ...

comprueba([bool(respuesta_de(vale, *como)) for como in [(4.0, 0.0), (35.0, 0.0), (4.0, 90.0)]] if hecho(vale, 4.0, 0.0) else Ellipsis, [True, False, False])
listo_3 = listo_2 and hecho(vale, 4.0, 0.0)
if listo_3:
    azar, tiradas = np.random.default_rng(10), 0
    demos = [demo for demo in demos if vale(*demo["acaba"])]
    print(f"De las cinco de {QUIEN}, valen {len(demos)}")
    while len(demos) < 50:
        sitio = ZONA + azar.uniform([-80, -100], [80, 100])
        cree = sitio + azar.normal(0, 8, 2)                  # ve mal: se equivoca unos milímetros
        demo = grabar(experto(*cree, prisa=azar.uniform(0.9, 1.3)), *sitio, "programa")
        if vale(*demo["acaba"]):
            demos.append(demo)
        else:
            tiradas += 1
            print(f"   fuera: la ha dejado a {con_coma(demo['acaba'][0])} mm")
    print(f"Ya hay {len(demos)} buenas. Se han tirado {tiradas}")
    donde = np.array([demo["empieza"] for demo in demos])
    es_del_programa = np.array([demo["quien"] == "programa" for demo in demos])
    plt.figure(figsize=(4.5, 4))
    plt.plot(-donde[es_del_programa, 1], donde[es_del_programa, 0], "o", color=GRIS, label="programa")
    plt.plot(-donde[~es_del_programa, 1], donde[~es_del_programa, 0], "o", color=VERDE, label=QUIEN)
    plt.gca().set_aspect("equal")
    plt.xlabel("hacia la derecha (mm)")
    plt.ylabel("hacia delante (mm)")
    plt.title("dónde estaba la pieza en cada demostración", fontsize=9)
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return lejos < BIEN_DEJADA and inclinada < 5'''],
    "`lejos < BIEN_DEJADA and inclinada < 5`.",
    """Mira el reparto de los puntos. Es tan importante como el número. Cincuenta demostraciones con la pieza siempre en el mismo sitio enseñan **un** sitio. Repartidas, enseñan la zona.

En el apartado 7 lo medirás.""",
    titulo="Cuáles se quedan"), md('''
**Buen sitio para parar.** Pero ejecuta antes el apartado 6, que es corto, y así queda guardado.

## 6. Un archivo que entienda cualquiera

Las 50 demostraciones tienen duraciones distintas. No caben en una tabla rectangular de «demostración por instante». El truco que usa todo el mundo es ponerlas **una detrás de otra**, en una sola tabla muy larga, con una columna que dice de qué demostración es cada fila:

```
 fila   demo   orden                      foto   siente
   0      0    330  -130  203  0           ▒▒      …
   1      0    330  -130  196  0           ▒▒      …
  ...
 103      1    330  -130  203  0           ▒▒      …      ← aquí empieza la segunda
```
'''), *turno('''
Para sacar **una** demostración, quédate con las filas en las que `demo` es la que buscas: `tabla[demo == cual]`.
''', '''def una_demo(tabla, demo, cual):
    return ...

prueba = np.array([10, 11, 20, 21, 22]), np.array([0, 0, 1, 1, 1]), 1
comprueba(numeros(respuesta_de(una_demo, *prueba)) if hecho(una_demo, *prueba) else Ellipsis, [20, 21, 22])
listo_4 = listo_3 and hecho(una_demo, *prueba) and numeros(una_demo(*prueba)) == [20, 21, 22]
if listo_4:
    FICHA = {"tarea": "coger el cilindro azul de 50 mm y dejarlo de pie en la marca", "robot": "UR5e con mano LEAP derecha, MuJoCo 4.2.0", "ordenes por segundo": HZ,
             "orden": ["x (mm)", "y (mm)", "alto (mm)", "cierra (0 a 1)"], "siente": ["x (mm)", "y (mm)", "alto (mm)", "cerrados (0 a 1)"], "foto": "ojo de la palma, 48 x 64, rojo verde azul. Es la de ANTES de obedecer la orden",
             "empieza": "x, y de la pieza (mm)", "acaba": ["a cuántos mm de la marca", "grados que se inclina"], "marca": DEJAR.tolist()}
    ARCHIVO = carpeta_de_datos() / "demostraciones.npz"
    ARCHIVO.parent.mkdir(exist_ok=True)
    np.savez_compressed(ARCHIVO, ficha=json.dumps(FICHA, ensure_ascii=False), demo=np.repeat(np.arange(len(demos)), [len(demo["orden"]) for demo in demos]),
                        **{nombre: np.concatenate([demo[nombre] for demo in demos]) for nombre in ["foto", "siente", "orden"]},
                        **{nombre: np.array([demo[nombre] for demo in demos]) for nombre in ["empieza", "acaba", "quien"]})
    abierto = np.load(ARCHIVO)
    print(f"Guardado en {ARCHIVO.parent.name}/{ARCHIVO.name}: {con_coma(ARCHIVO.stat().st_size / 1e6)} megas")
    for nombre in abierto.files[1:]:
        print(f"   {nombre:<8} {str(abierto[nombre].shape):<18} {abierto[nombre].dtype}")
    largos = [len(una_demo(abierto["orden"], abierto["demo"], cual)) for cual in range(50)]
    print(f"La más corta tiene {min(largos)} instantes, y la más larga, {max(largos)}")''', [
    '''    return tabla[demo == cual]'''],
    "`tabla[demo == cual]`.",
    """`demo == cual` da una lista de síes y noes, y la tabla se queda con los síes. Es la máscara de 0.5.

La **ficha** es lo que más se olvida. ¿Los números van en milímetros o en metros? ¿La foto es de antes o de después? Dentro de un año no te acordarás ni tú. Un conjunto de datos sin ficha es una caja de llaves sin etiquetas.""",
    titulo="Sacar una de las cincuenta"), md('''
## 7. ¿Repetir es saber?

Ya podemos repetir cualquiera de las 50, orden por orden. Sale clavada. ¿Ha aprendido la mano a hacerlo?

Vamos a ver. Repite cada vez una demostración, pero le **movemos la pieza** antes de empezar, sin avisar.
'''), code('''def repetir(cual, x, y):
    """Pone la pieza en (x, y) y da, una por una, las órdenes de esa demostración. No mira nada."""
    empezar_demo(x, y)
    for orden in una_demo(abierto["orden"], abierto["demo"], cual):
        obedecer(orden)
    return vale(*como_ha_quedado())

if listo_4:
    azar, ORDENES = np.random.default_rng(7), abierto["orden"]
    for mueve in [0, 10, 20, 40, 60, 120]:
        bien = 0
        for cual in range(5, 17):
            hacia = azar.uniform(0, 2 * np.pi)
            bien += repetir(cual, *(abierto["empieza"][cual] + mueve * np.array([np.cos(hacia), np.sin(hacia)])))
        print(f"pieza movida {mueve:>3} mm: le sale bien {bien:>2} de 12   {'█' * bien}")'''), md('''
No ha aprendido nada. **Se lo sabe de memoria**, como quien repite una frase en un idioma que no entiende. Un poco de descuido lo perdona la mano, que es grande y abraza la pieza. Más allá, cierra en el aire o la tira.

Pero tiene 50 demostraciones, no una. ¿Y si, antes de empezar, mira la pieza, busca **la demostración que empezaba con una foto más parecida**, y repite esa? Es la idea del álbum de P2.5.
'''), *turno('''
`fotos` son las primeras fotos de todas las demostraciones, y `foto`, la de ahora. Para cada una: resta, quita los signos y haz la media de sus filas, columnas y colores. La media de todo menos de la primera dimensión se escribe `.mean(axis=(1, 2, 3))`.
Devuelve `np.abs(fotos - foto).mean(axis=(1, 2, 3))`.
''', '''def cuanto_se_diferencian(fotos, foto):
    return ...

prueba = np.array([np.full((2, 2, 3), 10.0), np.full((2, 2, 3), 50.0)]), np.full((2, 2, 3), 40.0)
comprueba(numeros(respuesta_de(cuanto_se_diferencian, *prueba)) if hecho(cuanto_se_diferencian, *prueba) else Ellipsis, [30, 10])
listo = listo_4 and hecho(cuanto_se_diferencian, *prueba)

def la_mas_parecida(desde=0, hasta=50):
    """Mira ahora, y dice qué demostración empezaba con una foto más parecida. Busca entre las que van de `desde` a `hasta`."""
    diferencias = cuanto_se_diferencian(PRIMERAS[desde:hasta], lo_que_ve().astype(float))
    return desde + int(np.argmin(diferencias)), diferencias.min()

def examen(desde, hasta, semilla, piezas=24):
    """Piezas en sitios nuevos: mira, elige una demostración y la repite. Cuántas le salen bien."""
    azar, bien = np.random.default_rng(semilla), 0
    for vez in range(piezas):
        sitio = ZONA + azar.uniform([-80, -100], [80, 100])
        empezar_demo(*sitio)
        bien += repetir(la_mas_parecida(desde, hasta)[0], *sitio)
    return bien

if listo:
    PRIMERAS = np.array([una_demo(abierto["foto"], abierto["demo"], cual)[0] for cual in range(50)]).astype(float)
    for desde, hasta, nombre in [(0, 1, "una sola"), (5, 10, "cinco del programa"), (0, 5, "las cinco de los trazos"), (0, 50, "las cincuenta")]:
        bien = examen(desde, hasta, 72)
        print(f"Si puede elegir entre {nombre:<24} {bien:>2} de 24   {'█' * bien}")''', [
    '''    return np.abs(fotos - foto).mean(axis=(1, 2, 3))'''],
    "`np.abs(fotos - foto).mean(axis=(1, 2, 3))`.",
    """Con una sola demostración, la mitad. Con cincuenta, casi todas. Y **sin entender nada**: mira una foto, elige y repite.

Ahora, las dos filas de en medio. Son cinco demostraciones en los dos casos, y las de los trazos ganan de largo. ¿Será que las personas enseñan mejor que los programas? Es lo que uno querría creer. Así que lo comprobamos con 96 piezas, para que no fuera suerte:

| Cinco demostraciones… | Le salen bien, de 96 |
|---|---|
| Del programa, en cinco sitios al azar | 49 |
| De los trazos, en los cinco sitios del apartado 3 | 71 |
| Del programa, **en esos mismos cinco sitios** | 72 |

No es **quién** enseña. Es **dónde** estaba la pieza. Cuatro de esos cinco sitios están lejos, y para llegar hasta allí la mano barre lo que hay antes: si la pieza está más cerca de lo que cree, la recoge por el camino. Cuando recojas datos, piensa primero dónde.

Con las cincuenta, de esas 96 le salen 83. Enseguida verás qué le pasa con las otras.""",
    titulo="La que más se parece"), md('''
## 8. La mente del robot

Este robot no tiene red. Tiene **memoria**, y nada más. Hazle las cinco preguntas, con tres pruebas: piezas donde siempre, piezas **fuera** de la zona, y piezas que alguien mueve 8 centímetros **cuando la mano ya ha empezado**.
'''), code('''if listo:
    azar = np.random.default_rng(88)
    for prueba in ["donde siempre", "fuera de la zona", "la mueven a mitad"]:
        bien, parecidas = 0, []
        for vez in range(12):
            sitio = ZONA + (azar.uniform([-80, -100], [80, 100]) if prueba != "fuera de la zona" else np.array([azar.uniform(-80, 80), azar.uniform(170, 260)]))
            empezar_demo(*sitio)
            cual, diferencia = la_mas_parecida()
            parecidas.append(diferencia)
            for n, orden in enumerate(una_demo(abierto["orden"], abierto["demo"], cual)):
                if n == 5 and prueba == "la mueven a mitad":
                    datos.qpos[DONDE_PIEZA[0] + 1] += 0.08
                obedecer(orden)
            bien += vale(*como_ha_quedado())
        print(f"{prueba:<18} bien {bien:>2} de 12.   Diferencia con la foto elegida: {con_coma(np.median(parecidas), 2)}")'''), md('''
1. **¿Qué percibe?** Una foto, al empezar. Luego **cierra los ojos**. Si le mueven la pieza a mitad, sigue como si nada. Cero de doce.
2. **¿Qué cree?** Que el mundo es uno de los cincuenta que conoce, siempre. No tiene una idea de «pieza» ni de «lejos». Tiene fotos.
3. **¿Cómo decide?** Resta fotos y se queda con la más parecida. Una vez, y ya no decide más.
4. **¿Qué ha cambiado por dentro al aprender?** Nada: no hay red. Solo ha crecido el archivo.
5. **¿Qué ayuda necesita?** Dos cosas. **Mirar todo el rato**, y no solo al empezar. Y poder **mezclar** lo que vio en varias demostraciones, en vez de copiar una entera. Es lo que hará la red de 10.2.

Mira la columna de la derecha en «fuera de la zona». La diferencia sube de 0,27 a 0,44. Ahí había un aviso: «esto no se parece a nada de lo mío». Pero nadie le ha dicho que lo mire. Coge la menor, sea la que sea, sigue adelante, y falla las doce. **No sabe que no sabe.** Ya le pasaba en P2.5.

## 9. Dónde está el aprendizaje

En el archivo. Hoy la mano no ha cambiado: ni un número suyo es distinto. Lo que hay de nuevo es **experiencia ajena**, ordenada de forma que se pueda aprender de ella.

**Con una persona.** Un bebé de un año y pico imita. Ve a su padre barrer, coge la escoba y la menea. Al principio copia el gesto, sin saber para qué sirve: justo lo que ha hecho hoy la mano.

**Dónde falla la comparación.** El bebé te ve a ti, desde fuera y con otro cuerpo, y tiene que adivinar qué músculos mover. A la mano se lo hemos dado traducido: las órdenes eran las suyas. En C10.1 verás lo que cuesta esa traducción. Y un bebé pronto entiende **para qué** barres. La mano no tiene ni idea de para qué sirve el círculo amarillo.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Este archivo de 50 demostraciones | En 10.2, para entrenar la primera red que copia; y en 10.3, 10.4 y 10.5 |
| Repetir la más parecida | Como rival. Si una red no la mejora, no vale la pena |
| Dos maneras buenas de hacer lo mismo | En 10.6, donde mezclarlas sale mal |
| Tirar las malas, repartir los sitios y escribir la ficha | En tu trabajo, el día que recojas datos de verdad |
'''), md('''
## 10. Hito 10.1

**Un conjunto que cualquiera puede cargar y repetir.** El hito olvida todo lo que tiene en la memoria y se queda solo con el archivo. De ahí tiene que sacar las 50 demostraciones, al menos tres de ellas hechas con trazos, y repetirlas una por una. Cada una debe acabar donde dice el archivo, con 2 milímetros de margen, y sentir lo mismo por el camino. Y con 20 piezas en sitios nuevos, buscando la foto más parecida, debe acertar 12.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 7")
    fallos = 1
else:
    leido = np.load(carpeta_de_datos() / "demostraciones.npz")
    ficha, demo = json.loads(str(leido["ficha"])), leido["demo"]
    print("La ficha dice:", ficha["tarea"])
    clavadas = buenas = 0
    for cual in range(demo.max() + 1):
        empezar_demo(*leido["empieza"][cual])
        siente = []
        for orden in una_demo(leido["orden"], demo, cual):
            siente.append(lo_que_siente())
            obedecer(orden)
        lejos, inclinada = como_ha_quedado()
        guardado = una_demo(leido["siente"], demo, cual)
        igual = len(guardado) == len(siente) and np.abs(np.array(siente)[:, :3] - guardado[:, :3]).max() < 2 and abs(lejos - leido["acaba"][cual, 0]) < 2
        clavadas += igual
        buenas += lejos < 20 and inclinada < 5
        if not igual:
            print(f"   la {cual} no se repite igual")
    con_trazos = sum(quien != "programa" for quien in leido["quien"])
    print(f"Demostraciones: {demo.max() + 1}. Con trazos: {con_trazos}. Se repiten clavadas: {clavadas}. Acaban bien: {buenas}")
    nuevas = examen(0, 50, 1010, piezas=20)
    print(f"Con piezas en sitios nuevos: {nuevas} de 20 (hacen falta 12)")
    fallos = int(demo.max() + 1 < 50) + int(con_trazos < 3) + int(clavadas < demo.max() + 1) + int(buenas < demo.max() + 1) + int(nuevas < 12)
    if "ejemplo" in leido["quien"]:
        print("Los trazos son los de ejemplo. Vuelve al apartado 3 cuando quieras y pon los tuyos: el archivo será tuyo de verdad")

if fallos == 0:
    print("HITO 10.1 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `leer_trazos(MI_TEXTO or EJEMPLO)` | Si tu texto está vacío, usa el de ejemplo |
| `[ve[0] for ve, _ in apuntes]` | De cada pareja, lo que veía; y de eso, la foto |
| `np.repeat(np.arange(50), largos)` | Repite cada número de demostración tantas veces como filas tiene |
| `np.kron(foto, np.ones((4, 4, 1)))` | Agranda la foto: cada píxel pasa a ser un cuadro de 4 por 4 |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `obedecer(orden)` | Cumple una orden de cuatro números durante una décima de segundo |
| `experto(x, y, prisa)` | La lista de órdenes del programa, sabiendo dónde está la pieza |
| `lo_que_ve()`, `lo_que_siente()` | La foto pequeña, y los cuatro números que salen de los sensores |
| `como_ha_quedado()` | A cuántos milímetros de la marca y cuánto se inclina. Es para corregir: la mano no lo mira |
| `lienzo(sitios)` | El dibujo donde llevas la mano. Está escrito en JavaScript, el idioma de las páginas web. No hace falta entenderlo |
| `con_alto_y_cierre(sitios, cerrada)` | Añade a tu trazo la altura y el cierre, contando las décimas desde cada clic |

**Lo que está simplificado.** El dibujo no tiene física: la pieza se pega a la mano al cerrar. Quien decide si ha salido bien es la simulación. Y en la vida real se teleopera viendo al robot en directo, y corrigiendo sobre la marcha; aquí dibujas a ciegas y lo ves después.

**Lo que no se ha comprobado.** El lienzo está probado con un ratón simulado, en Chromium y dentro de JupyterLab. En VS Code hemos visto que el dibujo aparece, pero no hemos movido la mano. En Colab, y con el dedo en una tableta, debería ir, pero no está probado.
'''), md('''
## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El dibujo no aparece | Ejecuta otra vez la celda. En GitHub no se ve nunca: hace falta abrir el cuaderno en Jupyter o en Colab |
| «Ahí cerraría en el aire» | La pieza no está dentro de la mano. Acércate hasta que el círculo azul quede en la boca |
| Tus piezas acaban a cientos de milímetros | Repasa `a_milimetros`. Si solo falla una, la has empujado al llegar: repítela acercándote desde el brazo |
| «La … no se repite igual» | La foto guardada no es la de antes, o se mezclan demostraciones. Repasa `pareja` y `una_demo` |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Demostración | Una tarea hecha una vez por quien sabe, apuntada instante a instante |
| Teleoperar | Llevar un robot a distancia, con un mando, un ratón o un guante |
| Experto | Quien enseña. Puede ser una persona o un programa |
| Conjunto de datos | Muchas demostraciones juntas, con su ficha |

**Sigue en C10.1**, el cuaderno de ciencia: tu mano no es la suya, y aun así puede copiarte.
''')]
