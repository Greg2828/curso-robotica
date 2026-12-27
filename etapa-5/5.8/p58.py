"""El cuaderno P5.8: comparar dos recetas sin engañarse, y guardar versiones con Git. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import CRISTAL, MANOS, PPO, PRACTICA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- Entrenar según una receta, y varias manos a la vez ---
import json, multiprocessing, shutil, subprocess, sys, warnings

def entrenar(receta, semilla):
    """El PPO de P5.6, haciendo caso a la receta. Devuelve la que hace."""
    hace, opina, manos = red_nueva(semilla), capas(6, 1), Manos(32, semilla)
    paso_hace, paso_opina = torch.optim.Adam(hace.parameters(), lr=0.002), torch.optim.Adam(opina.parameters(), lr=0.002)
    for tanda in range(receta["tandas"]):
        estados, acciones, premios = una_tanda(hace, manos)
        notas = lo_que_vino_despues(premios)
        estados, acciones, notas = [torch.tensor(cosa).flatten(0, 1) for cosa in (estados, acciones, notas)]
        with torch.no_grad():
            entonces, ventajas = parecido(hace, estados, acciones), notas - (opina(estados)[:, 0] if receta["opina"] else 0)
        ventajas = (ventajas - ventajas.mean()) / (ventajas.std() + 0.001)
        for vuelta in range(receta["vueltas"]):
            for lote in torch.randperm(len(estados)).chunk(4):
                cociente = torch.exp(parecido(hace, estados[lote], acciones[lote]) - entonces[lote])
                ganancia = torch.min(cociente * ventajas[lote], cociente.clamp(1 - receta["tope"], 1 + receta["tope"]) * ventajas[lote])
                paso_hace.zero_grad()
                (-ganancia.mean()).backward()
                torch.nn.utils.clip_grad_norm_(hace.parameters(), 1.0)
                paso_hace.step()
        for vuelta in range(4):
            for lote in torch.randperm(len(estados)).chunk(4):
                paso_opina.zero_grad()
                ((opina(estados[lote])[:, 0] - notas[lote]) ** 2).mean().backward()
                paso_opina.step()
    return hace

def aciertos(decidir, semilla=999):
    """De 200 intentos nuevos, en cuántos queda el cubo a menos de 1 cm."""
    return int((examen(decidir, 200, semilla) < 10).sum())

def una_mano(receta, semilla):
    """Lo que hace cada ayudante: entrena una mano, la examina y devuelve los aciertos y los mandos de su red."""
    global NUCLEOS
    NUCLEOS = 1
    red = entrenar(receta, semilla)
    return aciertos(politica(red)), [mando.detach().numpy() for mando in red.parameters()]

def entrenar_varias(receta, semillas):
    """Entrena una mano con cada semilla, tantas a la vez como núcleos tenga el ordenador. Devuelve los aciertos y las redes."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        with multiprocessing.get_context("fork").Pool(NUCLEOS) as ayudantes:
            salidas = ayudantes.starmap(una_mano, [(receta, semilla) for semilla in semillas], chunksize=1)
    redes = []
    for _, mandos in salidas:
        redes.append(red_nueva(0))
        with torch.no_grad():
            for mando, valor in zip(redes[-1].parameters(), mandos):
                mando.copy_(torch.from_numpy(valor))
    return np.array([bien for bien, _ in salidas]), redes

AZAR = np.random.default_rng(58)
os.environ["GIT_PAGER"] = "cat"                              # que Git enseñe sus listas seguidas, sin esperar una tecla
INFORME = "datos/informe"                                    # la carpeta del informe
print("Taller listo. Tu ordenador puede entrenar", NUCLEOS, "manos a la vez.")
'''

P = [md(r'''
# P5.8 · ¿Mejora o suerte?

**Etapa 5, mueve cosas. Cuaderno de práctica.** Va después de C5.7.

## Qué vas a hacer hoy

En P5.6 se quedó una pregunta en el aire. Quitamos la red que opina, y con cuatro semillas ganaba la receta entera en tres. ¿Eso prueba algo? ¿O es como ganar tres de cuatro veces a cara o cruz?

Es la pregunta más importante de este oficio, y la que más gente se salta. Hoy la contestas bien:

1. Verás que **una** prueba puede decir lo contrario que la siguiente.
2. Entrenarás ocho manos con cada receta y le pondrás a la diferencia un **margen de duda**.
3. Guardarás todo con **Git**, el programa con el que trabajan los profesionales, para poder volver atrás.
4. Escribirás un informe que otra persona pueda **repetir** y le salga lo mismo.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 6 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué hace una semilla?", "Fija el azar: con la misma, sale exactamente lo mismo (P2.5)."),
    ("¿Para qué se quita una pieza que funciona?", "Para saber si el mérito era suyo. Se quita una, y lo demás se deja igual (P5.6)."),
    ("¿Qué hacía el tope de PPO?", "No dejar que la red cambie demasiado con unos datos que ya son viejos. Era 0,2 (P5.6)."),
    ("¿Cómo se guarda un diccionario en un archivo?", "Con `json.dump` (P0.4)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + CRISTAL + MANOS + PRACTICA + PPO + EXTRA, True), md('''
## 2. La receta

Un entrenamiento es como un guiso: el resultado depende de lo que echas. Vamos a escribirlo todo en un diccionario, para que no quede ningún número escondido en el código.
'''), code('''NORMAL = {
    "tandas": 25,        # cuánto practica: 25 tandas de 32 intentos, 800 en total
    "vueltas": 10,       # cuántas veces exprime cada tanda
    "tope": 0.2,         # cuánto se deja cambiar de una vez
    "opina": True,       # ¿hay una segunda red que dice lo que cabe esperar?
}
print(NORMAL)'''), md('''
Son solo 25 tandas, y no las 150 de P5.6. Con 800 intentos la mano se queda a medio aprender. Es a propósito: cuando todas aciertan casi siempre, no se ve cuál aprende mejor.

Tenemos dos ideas que probar:

- **Quitar la que opina.** Una red menos. ¿Se nota?
- **Aflojar el tope** de 0,2 a 0,3. Dejarla cambiar un poco más deprisa. ¿Aprende antes, o se estropea?
'''), *turno('''
Escribe las dos recetas. Cada una es la `NORMAL` con **un solo cambio**. En Python, `{**NORMAL, "vueltas": 5}` quiere decir «copia todo lo de `NORMAL`, y cambia las vueltas a 5».
''', '''SIN_OPINION = ...
TOPE_FLOJO = ...

def cambios(receta):
    """Qué tiene distinto esa receta de la normal."""
    return [clave for clave in NORMAL if receta[clave] != NORMAL[clave]]

listo_1 = type(SIN_OPINION) is dict and type(TOPE_FLOJO) is dict and cambios(SIN_OPINION) == ["opina"] and cambios(TOPE_FLOJO) == ["tope"]
comprueba([cambios(SIN_OPINION), cambios(TOPE_FLOJO)] if type(SIN_OPINION) is dict and type(TOPE_FLOJO) is dict else Ellipsis, [["opina"], ["tope"]])''', [
    '''SIN_OPINION = {**NORMAL, "opina": False}''', '''TOPE_FLOJO = {**NORMAL, "tope": 0.3}'''],
    'La primera es `{**NORMAL, "opina": False}`. La segunda, igual, con `"tope": 0.3`.',
    "Un solo cambio cada vez. Si cambias dos cosas y mejora, no sabrás cuál ha sido. Y si una ayuda y la otra estorba, verás que no pasa nada, y tirarás una buena idea.",
    titulo="Un solo cambio"), md('''
## 3. Una prueba no es una prueba

Hagamos lo que hace todo el mundo con prisa: entrenar **una** mano con cada receta y mirar cuál gana. Y después, otra vez, con otra semilla.
'''), code('''if listo_1:
    con, _ = entrenar_varias(NORMAL, [1, 2])
    sin, _ = entrenar_varias(SIN_OPINION, [1, 2])
    for i in range(2):
        gana = "gana la normal" if con[i] > sin[i] else "gana quitar la que opina"
        print(f"Semilla {i + 1}: normal, {con[i]} aciertos de 200; sin la que opina, {sin[i]}  →  {gana}")
else:
    print("Haz antes el «Tu turno» 1")'''), md('''
Las mismas dos recetas, y dos conclusiones contrarias. Si te hubieras quedado en la primera, ahora estarías contando a todo el mundo que la segunda red es imprescindible.

No ha fallado nada. Es que **la semilla pesa más que la receta**: con qué mandos nace la red, y qué cubos le tocan al principio. Una sola prueba mide las dos cosas juntas.
'''), md('''
## 4. Ocho manos por receta

La solución es de sentido común: repetir. Ocho semillas para cada receta, y las ocho **se cuentan todas**, también las que salgan mal. Son 24 entrenamientos: unos dos minutos en una Raspberry Pi 5.
'''), code('''SEMILLAS = [1, 2, 3, 4, 5, 6, 7, 8]
if listo_1:
    empieza = time.time()
    aciertos_normal, redes = entrenar_varias(NORMAL, SEMILLAS)
    aciertos_sin, _ = entrenar_varias(SIN_OPINION, SEMILLAS)
    aciertos_flojo, _ = entrenar_varias(TOPE_FLOJO, SEMILLAS)
    print(f"24 entrenamientos en {round(time.time() - empieza)} segundos")
    grupos = [("normal", aciertos_normal, AZUL), ("sin la que opina", aciertos_sin, ROJO), ("tope flojo", aciertos_flojo, VERDE)]
    plt.figure(figsize=(7, 2.8))
    for altura, (nombre, bien, color) in enumerate(grupos):
        plt.plot(bien, [altura] * 8, "o", color=color, markersize=9, alpha=0.6)
        plt.plot(bien.mean(), altura, "|", color="black", markersize=28, markeredgewidth=2)
        print(f"{nombre:<17} {bien.tolist()}  media {con_coma(bien.mean())}")
    plt.yticks(range(3), [nombre for nombre, _, _ in grupos])
    plt.ylim(2.5, -0.5)
    plt.xlabel("aciertos de 200 (cada punto, una mano; la raya, la media)")
    plt.show()'''), md('''
Mira primero lo **anchas** que son las filas. Con la misma receta exacta, una mano acierta más del doble que otra.

Ahora, las rayas negras. Las dos primeras casi coinciden. La tercera va por delante. Pero las rayas también tiemblan: con otras ocho semillas estarían en otro sitio. ¿Cuánto?
'''), md('''
## 5. ¿Y si lo hubiera repetido todo?

Lo ideal sería repetir el estudio entero mil veces y ver cuánto baila la diferencia. Son 16.000 entrenamientos: casi un día. No.

Hay un truco que parece trampa, y no lo es. Imagina ocho bolas en una bolsa, cada una con los aciertos de una mano. Esas ocho son **lo que sabemos** de la receta. Entonces:

1. Mete la mano y saca una bola. Apúntala y **devuélvela a la bolsa**.
2. Repite hasta tener ocho. Alguna habrá salido dos veces y otra ninguna.
3. Calcula la media. Es la media de «otro estudio que podría haber salido».

Hazlo cinco mil veces, que con números es un instante, y verás cuánto tiembla. Se llama **remuestrear**. En los libros, *bootstrap*: levantarse uno mismo tirando de los cordones de las botas.
'''), *turno('''
Escribe un estudio inventado: saca `len(datos)` bolas de `datos`, con devolución, y devuelve su media. `AZAR.choice(datos, len(datos))` saca y devuelve cada vez; luego, `.mean()`.
''', '''def otra_media(datos):
    return ...

prueba = [respuesta_de(otra_media, np.array([10.0, 20.0, 30.0])) for vez in range(200)]
comprueba([bool(min(prueba) >= 10), bool(max(prueba) <= 30), len(set(prueba)) > 4] if hecho(otra_media, np.ones(3)) else Ellipsis, [True, True, True])
listo_2 = listo_1 and hecho(otra_media, np.ones(3))
if listo_2:
    print("Media de verdad de la receta normal:", con_coma(aciertos_normal.mean()))
    print("Si lo hubiera repetido, podría haber salido:", [round(otra_media(aciertos_normal)) for vez in range(10)])''', [
    '''    return AZAR.choice(datos, len(datos)).mean()'''],
    "`AZAR.choice(datos, len(datos)).mean()`.",
    "Sin entrenar nada más, ya sabes que esa media podía haber salido bastante más arriba o más abajo. El truco no crea información nueva: solo te enseña cuánta duda había ya en tus ocho números.",
    titulo="La bolsa con devolución"), md('''
Con la diferencia entre dos recetas se hace igual: un estudio inventado de cada una, y se restan. Cinco mil veces. Después se ordenan las cinco mil diferencias, se tiran las más raras de cada punta, un 2,5 % por abajo y otro tanto por arriba, y queda el tramo donde caen **95 de cada 100**.

Ese tramo es el **intervalo de confianza**.
'''), *turno('''
`np.percentile(lista, [2.5, 97.5])` devuelve los dos números que dejan fuera el 2,5 % de abajo y el 2,5 % de arriba. Aplícalo a `diferencias`.
''', '''def intervalo(nueva, vieja, veces=5000):
    diferencias = np.array([otra_media(nueva) - otra_media(vieja) for vez in range(veces)])
    return ...

prueba = respuesta_de(intervalo, np.full(8, 30.0), np.full(8, 10.0), 50) if listo_2 else Ellipsis
comprueba(numeros(prueba) if type(prueba) is np.ndarray else Ellipsis, [20.0, 20.0])
listo_3 = listo_2 and type(prueba) is np.ndarray
if listo_3:
    margen_sin, margen_flojo = intervalo(aciertos_sin, aciertos_normal), intervalo(aciertos_flojo, aciertos_normal)
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 3), sharex=True)
    for cuadro, titulo, nueva, margen, color in [(cuadros[0], "quitar la que opina", aciertos_sin, margen_sin, ROJO),
                                                 (cuadros[1], "aflojar el tope", aciertos_flojo, margen_flojo, VERDE)]:
        cuadro.hist([otra_media(nueva) - otra_media(aciertos_normal) for vez in range(5000)], bins=40, color=color, alpha=0.6)
        cuadro.axvspan(*margen, color=GRIS, alpha=0.25)
        cuadro.axvline(0, color="black", linewidth=2)
        cuadro.set_title(titulo, fontsize=10)
        cuadro.set_xlabel("aciertos de más (o de menos) que la normal")
        print(f"{titulo}: {con_coma((nueva - aciertos_normal).mean())} aciertos de diferencia; con un 95 % de confianza, entre {con_coma(margen[0])} y {con_coma(margen[1])}")
    plt.show()''', [
    '''    return np.percentile(diferencias, [2.5, 97.5])'''],
    "`np.percentile(diferencias, [2.5, 97.5])`.",
    "La raya negra es el cero: «no cambia nada». La zona gris es el intervalo. A la izquierda, el cero está **dentro**: puede ser un poco mejor, un poco peor, o igual. A la derecha se queda **fuera**: aflojar el tope ayuda, y aunque no sepamos exactamente cuánto, sabemos entre qué y qué.",
    titulo="El margen de duda"), md('''
## 6. El veredicto

Hay tres respuestas posibles, no dos. La que más cuesta decir en voz alta es la tercera.
'''), *turno('''
`margen` son los dos extremos del intervalo. Si el de abajo pasa de cero, la receta nueva es `"mejor"`. Si el de arriba no llega a cero, es `"peor"`. Si no, `"no se sabe"`. Faltan las dos condiciones.
''', '''def veredicto(margen):
    if ...:
        return "mejor"
    if ...:
        return "peor"
    return "no se sabe"

comprueba([veredicto([5, 30]), veredicto([-30, -5]), veredicto([-10, 12])], ["mejor", "peor", "no se sabe"])
listo_4 = listo_3 and [veredicto([5, 30]), veredicto([-30, -5]), veredicto([-10, 12])] == ["mejor", "peor", "no se sabe"]
if listo_4:
    print("Quitar la que opina:", veredicto(margen_sin))
    print("Aflojar el tope:    ", veredicto(margen_flojo))''', [
    '''    if margen[0] > 0:''', '''    if margen[1] < 0:'''],
    "`margen[0]` es el extremo de abajo, y `margen[1]`, el de arriba.",
    "Ya tienes la respuesta a la pregunta de P5.6: con ocho semillas y 800 intentos, **no se sabe** si la que opina sirve de algo aquí. No es lo mismo que «no sirve». Quizá ayude poco, y haría falta una lupa más grande: más semillas.",
    titulo="Tres respuestas"), md('''
> **Para recordar:** una mejora es un número **con su margen**. Si te enseñan una sin margen, pregunta cuántas veces lo han repetido.

Para ver si me estaba engañando a mí mismo, lo repetí con otras ocho semillas, de la 9 a la 16:

| | Tus semillas, 1 a 8 | Otras, 9 a 16 | Las dieciséis juntas |
|---|---|---|---|
| Quitar la que opina | de −28 a 20: no se sabe | de −4 a 36: no se sabe | de −10 a 22: **no se sabe** |
| Aflojar el tope | de 15 a 57: mejor | de −7 a 48: no se sabe | de 10 a 48: **mejor** |

Léela con calma. En la segunda tanda, lo que habíamos dado por seguro **no se habría notado**, y quitar la que opina parecía casi una buena idea. Ocho semillas son muchas para la paciencia y pocas para la verdad. Con dieciséis, el margen se estrecha y la respuesta se aguanta.

**Buen sitio para parar.**
'''), md('''
## 7. Git: poder volver atrás

Todos hemos hecho esto: `informe.txt`, `informe_bueno.txt`, `informe_bueno_final.txt`, `informe_bueno_final_ESTE.txt`. Y tres semanas después, nadie sabe cuál era.

**Git** lo arregla. Vigila una carpeta y, cuando tú se lo dices, le hace una **foto**: cómo está cada archivo, qué día y con una frase tuya que dice qué ha cambiado. Las fotos se guardan todas, en orden. Puedes compararlas y volver a cualquiera. A cada foto se la llama ***commit***.

```text
   carpeta ──► «add»: qué sale en la foto ──► «commit»: clic, con una frase
                                                   │
      foto 1 ◄────────── foto 2 ◄────────── foto 3 ┘
   "receta normal"    "aflojo el tope"    "informe"
```

Git no es de Python: es un programa aparte. En un cuaderno, las órdenes para otros programas empiezan por `!`, como en la celda del taller. Primero, la carpeta y los archivos.
'''), code('''def apuntar(nombre, cosa):
    """Guarda un diccionario en la carpeta del informe, bien colocado, para que se pueda leer."""
    with open(f"{INFORME}/{nombre}", "w") as archivo:
        json.dump(cosa, archivo, indent=2, ensure_ascii=False)

if listo_4:
    shutil.rmtree(INFORME, ignore_errors=True)               # si ya la habías creado, se empieza de nuevo
    os.makedirs(INFORME)
    apuntar("recetas.json", {"normal": NORMAL})
    apuntar("resultados.json", {"semillas": SEMILLAS, "normal": aciertos_normal.tolist()})
    !git -C {INFORME} init -q -b main
    !git -C {INFORME} config user.name "La mano"
    !git -C {INFORME} config user.email "mano@ejemplo.invalid"
    !git -C {INFORME} add .
    !git -C {INFORME} commit -q -m "Receta normal, con ocho semillas"
    !git -C {INFORME} log --oneline
else:
    print("Haz antes los «Tu turno» 1 a 4")'''), md('''
| Orden | Qué hace |
|---|---|
| `git -C carpeta ...` | «Hazlo en esa carpeta» |
| `init -b main` | Empieza a vigilarla. `main` es el nombre de la línea principal de fotos |
| `config user.name ...` | Quién firma las fotos. Hoy firma la mano, con un correo inventado. Solo vale para esta carpeta |
| `add .` | «En la próxima foto salen todos los archivos». El punto es «todo lo de aquí» |
| `commit -m "frase"` | Clic. La frase dice **qué ha cambiado** |
| `log --oneline` | El álbum: una línea por foto. Los siete caracteres raros del principio son su matrícula, y `HEAD -> main` quiere decir «estás aquí» |

Ahora añadimos las otras dos recetas, y le pedimos a Git que nos diga qué ha cambiado antes de hacer la foto.
'''), *turno('''
Escribe la frase de la foto. Que tenga al menos cuatro palabras, y que dentro de un año te diga qué hiciste. «Cambios» no vale: todas las fotos son cambios.
''', '''mensaje = ...

def ultima_foto():
    """La frase de la última foto del álbum."""
    return subprocess.run(["git", "-C", INFORME, "log", "-1", "--format=%s"], capture_output=True, text=True).stdout.strip()

if listo_4 and mensaje is not ...:
    apuntar("recetas.json", {"normal": NORMAL, "sin la que opina": SIN_OPINION, "tope flojo": TOPE_FLOJO})
    apuntar("resultados.json", {"semillas": SEMILLAS, "normal": aciertos_normal.tolist(),
                                "sin la que opina": aciertos_sin.tolist(), "tope flojo": aciertos_flojo.tolist()})
    !git -C {INFORME} diff --stat
    !git -C {INFORME} add .
    !git -C {INFORME} commit -q -m "{mensaje}"
    !git -C {INFORME} log --oneline
comprueba([len(mensaje.split()) >= 4, ultima_foto() == mensaje] if listo_4 and mensaje is not ... else Ellipsis, [True, True])
listo_5 = listo_4 and mensaje is not ... and len(mensaje.split()) >= 4''', [
    '''mensaje = "Pruebo a quitar la que opina y a aflojar el tope"'''],
    'Por ejemplo: `"Pruebo a quitar la que opina y a aflojar el tope"`. Sin comillas dobles dentro de la frase.',
    "Entre las dos listas, `diff --stat` ha contado las líneas añadidas (+) y quitadas (−) en cada archivo. Es lo que miras antes de cada foto, para no meter algo sin querer.",
    titulo="Una frase que sirva"), md('''
Y ahora, lo que hace que todo esto valga la pena. Vas a estropear un archivo a propósito.
'''), code('''if listo_5:
    with open(f"{INFORME}/resultados.json", "w") as archivo:
        archivo.write("ay, he borrado un minuto y medio de entrenamientos")
    print("Git se ha dado cuenta:")
    !git -C {INFORME} status --short
    !git -C {INFORME} checkout -- resultados.json
    with open(f"{INFORME}/resultados.json") as archivo:
        print("Y ha vuelto:", json.load(archivo)["tope flojo"])'''), md('''
`status` enseña qué ha cambiado desde la última foto (la `M` es de *modificado*). `checkout -- archivo` lo deja **como en la última foto**. Lo que no hayas fotografiado no vuelve: por eso se hacen muchas fotos pequeñas.

Git es también lo que hay debajo de GitHub. GitHub es un sitio donde guardar el álbum en internet, y donde otros pueden copiárselo entero.
'''), md('''
## 8. El informe

Una persona que no te conoce tiene que poder leerlo en un minuto, saber qué hiciste, y **repetirlo**. Hacen falta siete cosas: la pregunta, las recetas, las semillas, los resultados **todos**, el margen, el veredicto y con qué versiones de los programas.
'''), code('''if listo_5:
    margenes = {"sin la que opina": margen_sin, "tope flojo": margen_flojo}
    lineas = ["# ¿Aprende antes la mano si le cambio la receta?", "",
              f"Cada receta se probó con {len(SEMILLAS)} semillas: {SEMILLAS}. Examen: 200 cubos nuevos, los mismos para todas.", "",
              "| Receta | Qué cambia | Aciertos de 200, una mano por número | Media |", "|---|---|---|---|"]
    for nombre, receta, bien in [("normal", NORMAL, aciertos_normal), ("sin la que opina", SIN_OPINION, aciertos_sin), ("tope flojo", TOPE_FLOJO, aciertos_flojo)]:
        cambia = ", ".join(f"{clave}: {receta[clave]}" for clave in cambios(receta)) or "nada"
        lineas.append(f"| {nombre} | {cambia} | {', '.join(map(str, bien))} | {con_coma(bien.mean())} |")
    lineas += ["", "## Resultado", ""]
    for nombre, margen in margenes.items():
        lineas.append(f"- **{nombre}**, comparada con la normal: {veredicto(margen)} (diferencia entre {con_coma(margen[0])} y {con_coma(margen[1])} aciertos, con un 95 % de confianza).")
    lineas += ["", "## Para repetirlo", "",
               f"Recetas en `recetas.json`, resultados en `resultados.json`. Programas: MuJoCo {mujoco.__version__}, PyTorch {torch.__version__}, NumPy {np.__version__}, Python {sys.version.split()[0]}.",
               "Con otras versiones u otro procesador pueden bailar unos pocos aciertos."]
    with open(f"{INFORME}/informe.md", "w") as archivo:
        archivo.write("\\n".join(lineas))
    !git -C {INFORME} add .
    !git -C {INFORME} commit -q -m "Informe con el margen de cada cambio"
    print("\\n".join(lineas))'''), md('''
Fíjate en lo que **no** hace el informe: no esconde las manos malas, no dice «significativamente mejor» sin un número al lado, y no se calla que una de las dos ideas no se sabe si sirve.
'''), md('''
## 9. Lo que ve la mano

La misma pregunta honrada, pero para el ojo. Desde P5.3 la mano se examina a veces con el simulador, que sabe dónde está el cubo, y a veces mirando. ¿Se pierde algo al mirar?

Los mismos cuarenta cubos, dos veces. Y como son los mismos, se puede restar **cubo a cubo**.
'''), code('''def empujar(red, semilla, con_ojo):
    """Un intento entero. Devuelve a cuántos milímetros de la meta queda el cubo."""
    azar = np.random.default_rng(semilla)
    cubo, meta = repartir(azar)
    poner(cubo, meta, SALIDA)
    for paso in range(DECISIONES):
        visto = cubo_en_la_foto() if con_ojo else mesa.cubo
        estado = np.concatenate([(mesa.yema - visto) / 20, (mesa.meta - visto) / 20, visto / 40]).astype(np.float32)
        mover_yema(PASO * np.clip(politica(red)(estado[None])[0], -1, 1), azar)
    return distancia(mesa.cubo, mesa.meta)

if listo_3:
    mejor = redes[int(aciertos_normal.argmax())]
    mirando = np.array([empujar(mejor, semilla, True) for semilla in range(40)])
    sabiendo = np.array([empujar(mejor, semilla, False) for semilla in range(40)])
    print(f"A menos de 1 cm: mirando, {(mirando < 10).sum()} de 40; sabiéndolo, {(sabiendo < 10).sum()} de 40")
    margen = np.percentile([otra_media(mirando - sabiendo) for vez in range(5000)], [2.5, 97.5])
    print(f"Mirando, el cubo queda de media {con_coma((mirando - sabiendo).mean())} mm más lejos; con un 95 % de confianza, entre {con_coma(margen[0])} y {con_coma(margen[1])}")'''), md('''
Casi lo mismo, y con el cero dentro del margen. Pero fíjate en que este «no se sabe» es mucho más útil que el de antes, porque el margen es **estrecho**: si mirar le cuesta algo, es cosa de un milímetro. Un margen estrecho alrededor del cero es la manera honrada de decir «da igual».

Ha salido estrecho por restar cubo a cubo. Los cubos difíciles lo son para las dos, y al restar esa dificultad se va. En C5.8 verás cuánto ayuda.

(Quince de cuarenta es poco: es una mano a medio aprender. En P5.6, con 4.800 intentos, pasaba de treinta.)
'''), md('''
## 10. La mente del robot

Tienes ocho manos entrenadas con la misma receta. ¿Han aprendido **lo mismo**?
'''), code('''if listo_3:
    acierta = np.array([examen(politica(red)) < 10 for red in redes])                # 8 manos x 200 cubos
    cuantas = acierta.sum(axis=0)
    print("Aciertos de cada mano:", acierta.sum(axis=1).tolist())
    print(f"Cubos que aciertan las ocho: {(cuantas == 8).sum()}. Cubos que no acierta ninguna: {(cuantas == 0).sum()}")
    print("Las semillas 5 y 8 aciertan", acierta[4].sum(), "y", acierta[7].sum(), "cubos. Los mismos, solo", (acierta[4] & acierta[7]).sum())
    comite = lambda estados: np.mean([politica(red)(estados) for red in redes], axis=0)
    print("Las ocho a la vez, haciendo la media de lo que dicen:", aciertos(comite), "de 200")
    fig, cuadros = plt.subplots(1, 4, figsize=(12, 3.2))
    for cuadro, i in zip(cuadros, [0, 2, 5]):
        dibujar_politica(cuadro, politica(redes[i]), f"semilla {SEMILLAS[i]}: {acierta[i].sum()} de 200", meta=(12, 12))
    dibujar_politica(cuadros[3], comite, "las ocho a la vez", meta=(12, 12))
    plt.show()'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Las ocho reciben los mismos seis números. Lo que las diferencia no es lo que ven.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Mira las flechas, con la meta arriba a la izquierda. Las semillas 1 y 3 desvían el dedo hacia un lado; la 6, hacia el otro. Misma receta, y **costumbres contrarias**. Cada una se quedó con la que le funcionó en sus primeros cubos.

**3. ¿Cómo decide?**
Aquí está la sorpresa. Parece sensato preguntar a las ocho y hacer la media: ocho ojos ven más que dos. Pues sale **peor que la peor de ellas**. Si delante hay un árbol y un amigo te dice «por la izquierda» y otro «por la derecha», la media de los dos consejos es estamparse contra el árbol. En el último dibujo se ve: las flechas se anulan. Guárdate esta idea, porque en la etapa 10, cuando la mano aprenda viendo a varias personas, será el problema principal (10.6).

**4. ¿Qué ha cambiado dentro al aprender?**
En cada una, algo distinto. Las semillas 5 y 8 sacan casi la misma nota, pero no aciertan los mismos cubos. La nota no te dice **qué** sabe una red, solo cuánto.

**5. ¿Qué ayuda necesita ahora?**
Más práctica: son 800 intentos. Y a ti, una advertencia: cuando digas «mi red hace esto», di **cuál**. Con otra semilla quizá haga lo contrario.
'''), md('''
## 11. Dónde está el aprendizaje

En las redes, como siempre. Pero hoy ha aprendido alguien más: **tú sobre la receta**. Y ese aprendizaje no está en ninguna red. Está en la carpeta del informe: qué se probó, qué salió y qué no se sabe. Si la borras, dentro de un mes volverás a probar lo mismo.

**Con un bebé.** Los que estudian a los bebés tienen este problema multiplicado: cada bebé es una semilla, no hay dos iguales, y es difícil juntar a muchos. Hace unos años, más de sesenta laboratorios se pusieron de acuerdo para repetir el mismo experimento, con más de dos mil bebés: si prefieren que les hablen con esa voz cantarina que se usa con ellos. La preferían, sí; pero la diferencia salió **bastante más pequeña** que en los estudios publicados antes. Con pocos bebés, lo que se acaba publicando es lo que tuvo suerte.

**Dónde falla la comparación.** A nuestras manos se les puede borrar la memoria y empezar otra vez con la misma semilla. A un bebé, no.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Ocho semillas y un margen | En cada comparación que queda de curso |
| Decir «no se sabe» | En 13.4, cuando tengas que prometer un número a un cliente |
| La receta en un archivo | En la etapa 6, con recetas de veinte ingredientes |
| Git | En la etapa 14, para llevar tu trabajo a otro ordenador |
'''), md('''
## 12. Hito 5.8

**Un informe que otra persona puede repetir.** Tiene tres partes:

1. Tu método no se engaña: con cien estudios inventados en los que **no hay** diferencia, casi nunca dice que la hay. Y con cien en los que hay una grande, la ve.
2. Tu carpeta está completa, y todo lo que hay en ella está en una foto de Git.
3. «Otra persona» se copia el álbum con `git clone`, lee **solo** lo que hay dentro, vuelve a entrenar dos manos y le tiene que salir lo mismo que pone en tus resultados.
'''), code('''fallos = 0
def aviso(bien, texto):
    global fallos
    print(texto, "" if bien else "  ← mal")
    fallos = fallos + (not bien)

if not listo_5:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 7")
    fallos = 1
else:
    azar = np.random.default_rng(2026)
    def estudio(mejora):
        return veredicto(intervalo(azar.normal(100 + mejora, 20, 8), azar.normal(100, 20, 8), 400))
    iguales, distintas, peores = [[estudio(mejora) for vez in range(100)] for mejora in (0, 40, -40)]
    aviso(iguales.count("no se sabe") >= 80, f"Sin diferencia de verdad, dice «no se sabe» {iguales.count('no se sabe')} de 100 veces (hacen falta 80)")
    aviso(distintas.count("mejor") >= 80, f"Con una mejora grande, la ve {distintas.count('mejor')} de 100 veces (hacen falta 80)")
    aviso(peores.count("peor") >= 80, f"Con un estropicio grande, lo ve {peores.count('peor')} de 100 veces (hacen falta 80)")

    pendiente = subprocess.run(["git", "-C", INFORME, "status", "--short"], capture_output=True, text=True).stdout.strip()
    aviso(pendiente == "", "Todo lo de la carpeta está en una foto de Git")
    otra_mesa = "datos/otra_persona"
    shutil.rmtree(otra_mesa, ignore_errors=True)
    subprocess.run(["git", "clone", "-q", INFORME, otra_mesa])
    aviso(all(os.path.exists(f"{otra_mesa}/{nombre}") for nombre in ["informe.md", "recetas.json", "resultados.json"]), "La copia tiene el informe, las recetas y los resultados")
    if fallos == 0:
        with open(f"{otra_mesa}/recetas.json") as archivo:
            recetas_leidas = json.load(archivo)
        with open(f"{otra_mesa}/resultados.json") as archivo:
            resultados_leidos = json.load(archivo)
        for nombre, cual in [("normal", 2), ("tope flojo", 5)]:
            semilla = resultados_leidos["semillas"][cual]
            repetido, _ = entrenar_varias(recetas_leidas[nombre], [semilla])
            aviso(abs(repetido[0] - resultados_leidos[nombre][cual]) <= 3, f"Receta «{nombre}», semilla {semilla}: el informe dice {resultados_leidos[nombre][cual]}, y a la otra persona le salen {repetido[0]}")

if fallos == 0:
    print("HITO 5.8 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Fíjate en la primera línea. Con un margen del 95 %, esperarías unas 95 de cada 100, y salen algo menos. Con solo ocho manos, la bolsa tiene pocas bolas, y remuestrear se queda un poco corto de prudencia.

Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `{**NORMAL, "tope": 0.3}` | Un diccionario nuevo, con todo lo de `NORMAL` y ese cambio |
| `entrenar_varias(receta, semillas)` | Reparte los entrenamientos entre los núcleos. Devuelve los aciertos y las redes |
| `shutil.rmtree(carpeta)` | Borra una carpeta con todo lo que tiene dentro. **Ojo**: no pasa por la papelera |
| `subprocess.run([...], capture_output=True, text=True).stdout` | Lo mismo que `!`, pero guardando en una variable lo que contesta el programa |
| `", ".join(lista)` | Junta los textos de una lista, con una coma entre cada dos |
'''), md('''
## 13. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo es el último bloque:

| Orden | Qué hace |
|---|---|
| `entrenar(receta, semilla)` | El `ppo` de P5.6, leyendo cada ajuste de la receta |
| `multiprocessing...Pool(NUCLEOS)` | Un equipo de ayudantes. Cada uno es una copia del programa, con su propio núcleo |
| `starmap(una_mano, tareas)` | Reparte las tareas y recoge las respuestas, en orden |

Los ayudantes no se hablan entre ellos, y cada uno tiene su semilla. Por eso sale lo mismo que entrenando de una en una, solo que antes.

## 14. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `nothing to commit` | No ha cambiado nada desde la última foto. No es un error |
| `Author identity unknown` | Git no sabe quién firma. Ejecuta la celda del apartado 7 desde el principio |
| `git: command not found` | No está instalado. En la Raspberry y en Colab viene puesto |
| A la otra persona le salen números distintos | Cambiaste algo de `entrenar`, o las semillas, después de guardar. Repite desde el apartado 4 |

## 15. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Receta | Todos los ajustes de un entrenamiento, juntos. En los libros, *hiperparámetros* |
| Remuestrear | Inventar otros estudios posibles sacando datos de los tuyos, con devolución. *Bootstrap* |
| Intervalo de confianza | El tramo en el que seguramente está la verdad, visto lo que has medido |
| Estudio de ablación | Quitar piezas de una en una para saber cuál importa |
| Git, *commit* | El programa que guarda versiones, y cada una de sus fotos |

**Sigue en C5.8**, el cuaderno de ciencia: cuántas semillas hacen falta de verdad, y por qué el que prueba veinte ideas malas siempre encuentra una «buena».
''')]
