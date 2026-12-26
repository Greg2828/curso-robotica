"""Genera los cuadernos P0.1 y C0.1. Uso, desde la carpeta del curso y con el entorno activado:

    python etapa-0/0.1/generar_cuadernos.py --entregar           los ejecuta resueltos, comprueba y escribe
    python etapa-0/0.1/generar_cuadernos.py --entregar P0.1      solo uno
    python etapa-0/0.1/generar_cuadernos.py --huecos             comprueba que sin resolver no dan errores"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "herramientas"))
from cuaderno import CORRECTOR, TALLER, code, md, recuerda, terminar, turno  # noqa: E402

P_EXTRA = '''
# --- G. Las órdenes que vas a usar ---
NOMBRES_BONITOS = {"indice": "índice", "corazon": "corazón", "anular": "anular", "pulgar": "pulgar"}

def saludar():
    mujoco.mj_resetData(modelo, datos)
    fotos = dejar_pasar(0.4)
    for dedo in ["indice", "corazon", "anular", "pulgar"]:
        ordenar(dedo, 70)
        fotos = fotos + dejar_pasar(0.4)
    for dedo in ["pulgar", "anular", "corazon", "indice"]:
        ordenar(dedo, 0)
        fotos = fotos + dejar_pasar(0.3)
    mediapy.show_video(fotos, fps=25)

def presentar_mano():
    mujoco.mj_resetData(modelo, datos)
    mujoco.mj_step(modelo, datos, nstep=500)
    imagen = foto()
    plt.figure(figsize=(8, 6))
    plt.imshow(imagen)
    plt.axis("off")
    sitio_del_letrero = {"indice": (-120, 50), "corazon": (-60, 75), "anular": (-30, 85), "pulgar": (-60, -70)}
    for dedo in YEMAS:
        c, f = buscar_yema(imagen, dedo)
        dc, df = sitio_del_letrero[dedo]
        plt.annotate(NOMBRES_BONITOS[dedo], xy=(c, f), xytext=(c + dc, f + df), color="white", fontsize=14,
                     arrowprops=dict(color="white", arrowstyle="->", lw=1.5))
    plt.annotate("palma", xy=(300, 140), xytext=(330, 40), color="white", fontsize=14,
                 arrowprops=dict(color="white", arrowstyle="->", lw=1.5))
    plt.show()

def mover(dedo, angulo):
    dedo = dedo.lower().strip().replace("í", "i").replace("ó", "o")
    if dedo not in MOTORES:
        print("No conozco ese dedo. Escribe indice, corazon, anular o pulgar.")
        return
    if angulo < 0 or angulo > TOPES[dedo]:
        print("Ese dedo admite de 0 a", TOPES[dedo], "grados. La mano no se ha movido.")
        return
    mujoco.mj_resetData(modelo, datos)
    fotos = dejar_pasar(0.4)
    ordenar(dedo, angulo)
    fotos = fotos + dejar_pasar(2)
    mediapy.show_video(fotos, fps=25)
    print("Orden que has escrito:    ", con_coma(angulo), "grados")
    print("Ángulo que mide el sensor:", con_coma(angulo_real(dedo)), "grados")
    punto = buscar_yema(fotos[-1], dedo)
    if punto:
        print("La cámara ve la yema en:   columna", punto[0], "y fila", punto[1])
    else:
        print("La cámara no ve la yema: algo la tapa")

def mirar_de_cerca():
    mujoco.mj_resetData(modelo, datos)
    mujoco.mj_step(modelo, datos, nstep=500)
    imagen = foto()
    c, f = buscar_yema(imagen, "indice")
    filas_rojas = np.nonzero(es_del_color(imagen, "indice")[:, c])[0]
    borde = [c, int(filas_rojas.max())]
    mediapy.show_images([marcar(imagen, ["indice"]), lupa(imagen, borde)],
                        titles=["la foto entera", "el borde de la yema roja, con lupa"], width=360)
    print("La foto mide", imagen.shape[1], "puntos de ancho y", imagen.shape[0], "de alto:", imagen.shape[1] * imagen.shape[0], "puntos en total")

def donde_ve_cada_yema():
    mujoco.mj_resetData(modelo, datos)
    mujoco.mj_step(modelo, datos, nstep=500)
    imagen = foto()
    mediapy.show_image(marcar(imagen, ["indice", "corazon", "anular", "pulgar"]), width=480)
    for dedo in YEMAS:
        punto = buscar_yema(imagen, dedo)
        print(f"{NOMBRES_BONITOS[dedo]:>8}: columna {punto[0]:3d}, fila {punto[1]:3d}")

def tres_formas(angulos):
    fotos = []
    titulos = []
    print(" orden | sensor | la cámara ve la yema en")
    for angulo in angulos:
        mujoco.mj_resetData(modelo, datos)
        ordenar("indice", angulo)
        mujoco.mj_step(modelo, datos, nstep=1000)
        imagen = foto()
        punto = buscar_yema(imagen, "indice")
        print(f"{angulo:6d} | {con_coma(angulo_real('indice')):>6} | columna {punto[0]:3d}, fila {punto[1]:3d}")
        fotos.append(marcar(imagen, ["indice"]))
        titulos.append("orden " + str(angulo) + " grados")
    mediapy.show_images(fotos, titles=titulos, columns=4, width=240)

def seguir_con_la_camara():
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", 60)
    tiempos, angulos, filas = [], [], []
    for n in range(125):
        mujoco.mj_step(modelo, datos, nstep=4)
        tiempos.append((n + 1) * 4 * 0.002)
        angulos.append(angulo_real("indice"))
        filas.append(buscar_yema(foto(), "indice")[1])
    figura, (arriba, abajo) = plt.subplots(2, 1, figsize=(7, 6), sharex=True)
    arriba.plot(tiempos, angulos, color="tab:blue")
    arriba.axhline(60, color="gray", linestyle="--")
    arriba.set_ylabel("sensor (grados)")
    arriba.set_title("Lo que siente el motor")
    abajo.plot(tiempos, filas, color="tab:red")
    abajo.set_ylabel("fila de la yema")
    abajo.set_xlabel("tiempo (segundos)")
    abajo.set_title("Lo que ve la cámara")
    plt.tight_layout()
    plt.show()
    print("El sensor sube hasta", con_coma(max(angulos)), "grados y se queda en", con_coma(angulos[-1]))
    print("La cámara ve la yema subir hasta la fila", min(filas), "y quedarse en la", filas[-1])

print("Taller listo. La mano tiene", modelo.nu, "motores y una pegatina de color en cada yema.")
'''
FINAL = "\n" + P_EXTRA.strip("\n").splitlines()[-1] + "\n"


P_APRENDE = '''
# --- H. La mano aprende ---
experiencia = []

def probar(orden):
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=1000)
    return buscar_yema(foto(), "indice")[1]

def practicar(intentos):
    azar = np.random.default_rng(1)
    experiencia.clear()
    diario = []
    for intento in range(intentos):
        orden = round(float(azar.uniform(15, 60)), 1)
        fila = probar(orden)
        experiencia.append((orden, fila))
        diario.append(marcar(foto(), ["indice"]))
        if intento < 5:
            print("Intento", intento + 1, ": ordena", con_coma(orden), "grados y se ve en la fila", fila)
    print("Intentos guardados en su memoria:", len(experiencia))
    mediapy.show_video(diario, fps=4)

def sacar_la_regla():
    orden_media = sum(orden for orden, fila in experiencia) / len(experiencia)
    fila_media = sum(fila for orden, fila in experiencia) / len(experiencia)
    k = 0.0
    for vuelta in range(200):
        for orden, fila in experiencia:
            subida = fila_media - fila
            error = k * subida - (orden - orden_media)
            k = k - 0.00002 * error * subida
    return orden_media, fila_media, k

def elegir_orden(meta, azar):
    if len(experiencia) == 0:
        return float(azar.uniform(15, 60))
    orden_media, fila_media, k = sacar_la_regla()
    return min(max(orden_media + k * (fila_media - meta), 0), 90)

def examinar():
    azar = np.random.default_rng(1)
    fallos = []
    print("Intentos que recuerda la mano:", len(experiencia))
    print(" le pides la fila | elige la orden | se ve en la fila | fallo, en filas")
    for meta in [130, 150, 170, 190, 220]:
        orden = elegir_orden(meta, azar)
        fila = probar(orden)
        fallos.append(abs(fila - meta))
        print(f"{meta:17d} | {con_coma(orden):>14} | {fila:16d} | {abs(fila - meta):15d}")
    print("Fallo medio, en filas:", con_coma(sum(fallos) / len(fallos)))

def llevar_a(meta):
    orden = elegir_orden(meta, np.random.default_rng(1))
    fila = probar(orden)
    imagen = marcar(foto(), ["indice"])
    imagen[meta - 1:meta + 1, :] = [255, 255, 0]
    mediapy.show_image(imagen, width=480)
    print("Le has pedido la fila", meta, "(la raya amarilla)")
    print("La mano ha elegido", con_coma(orden), "grados, y su yema se ve en la fila", fila)
    print("Fallo, en filas:", abs(fila - meta))
'''


# ============================================================ P0.1
P = [md('''
# P0.1 · Ver moverse la mano, y verla aprender

**Etapa 0, el taller. Cuaderno de práctica.** Es el primero del curso. No hace falta saber programar ni recordar matemáticas.

## Qué vas a hacer hoy

1. Ver cómo una mano robótica mueve los dedos dentro de un simulador.
2. Escribir tu primera orden: un ángulo, y un dedo que va hasta él.
3. Mirar la mano **a través de su ojo**, una cámara, y descubrir qué ve exactamente.
4. Pedirle algo que no sabe hacer, dejarla practicar y comprobar que **ha aprendido**.

Calcula alrededor de una hora y cuarto, sin prisa. Puedes parar cuando quieras y seguir otro día.

> **Hoy no tienes que entender el código.** Hoy se mira, se toca y se prueba. En el cuaderno siguiente, Py0.1, empezarás a aprender Python desde la primera línea, a ratos cortos.
'''), md('''
## Cómo funciona esta página

Esto es un **cuaderno**: una página que mezcla texto, como este, con **celdas** de código. Una celda es una caja con instrucciones para el ordenador.

Para usar una celda, haz clic sobre ella y pulsa el **triángulo** ▶ que tiene a la izquierda (en Jupyter está arriba). También vale pulsar a la vez las teclas *Mayúsculas* e *Intro*. Mientras trabaja verás un asterisco `[*]` o un círculo que gira; cuando termina, el resultado aparece debajo.

Ejecuta las celdas **de arriba abajo y sin saltarte ninguna**. Cada una usa lo que dejó preparado la anterior, como en una receta: no se puede batir el huevo antes de cascarlo.

**La primera vez, elige el motor.** Un cuaderno necesita un *kernel*, el programa que ejecuta las celdas:

| Dónde lo abres | Qué haces |
|---|---|
| **VS Code**, en la Raspberry | Arriba a la derecha, «Seleccionar kernel» → «Kernel de Jupyter» → **Curso robótica (mano LEAP)**. Si salen otros nombres, son de otros proyectos y aquí no sirven |
| **Jupyter**, en la Raspberry | Nada: ya viene elegido |
| **Google Colab**, por internet | Nada: Google te presta un ordenador ya preparado |

Los vídeos, fotos y cifras que ya aparecen son de una ejecución de prueba. Al pulsar ▶ se sustituyen por los tuyos.

> **Si algo se atasca,** no pasa nada: en el apartado 11 hay una tabla con los problemas más comunes. No puedes estropear nada ejecutando celdas.
'''), md('''
## 1. Preparar el taller

Esta celda trae el simulador y la mano, pega una pegatina de color en la punta de cada dedo y coloca la cámara. Suele tardar alrededor de un minuto la primera vez.

Su código está plegado porque es la fontanería: hoy basta con pulsar ▶. Si algún día tienes curiosidad, el apartado 10 lo explica.

Ha terminado cuando leas «Taller listo».
'''), code(TALLER + P_EXTRA.replace(FINAL, '') + P_APRENDE + FINAL, True), md('''
## 2. Ver el resultado

Pulsa ▶. El ordenador calcula el movimiento, le hace fotos y las une en un vídeo. Tarda unos segundos. Si el vídeo no arranca solo, pulsa sobre él.
'''), code('saludar()'), md('''
**Qué acabas de ver.** La mano está tumbada con la palma hacia arriba. Primero levanta los tres dedos largos, uno tras otro, y dobla el pulgar. Después los devuelve a su sitio en orden contrario.

Nada de eso es un dibujo animado. Nadie ha dibujado las posiciones intermedias. Solo se le ha dado una orden a cada motor, y el simulador ha calculado cómo responde un dedo de verdad, con su peso, su motor y su rozamiento. Es como la diferencia entre un dibujo de una pelota que bota y una pelota de verdad que bota: aquí la pelota es «de verdad», aunque sea de números.

### Los tres protagonistas

Acabas de verlos trabajar juntos. Todo el curso gira alrededor de ellos:

| Personaje | Qué es | En una persona sería… |
|---|---|---|
| **La mano** | Una mano robótica llamada LEAP: tres dedos largos y un pulgar, movidos por 16 motores | El cuerpo |
| **El simulador** | MuJoCo, un programa que calcula cómo se mueve la mano según las leyes de la física | El mundo en el que vive: su peso, el suelo, los golpes |
| **La cámara** | Un ojo que mira la mano y le hace fotos | Los ojos |

La idea central del curso es esta: **la mano va a aprender sobre sí misma mirándose**. Un bebé se pasa semanas observando sus propias manos hasta descubrir que son suyas y cómo se mueven. Nuestra mano hará lo mismo: manda órdenes a sus motores, se ve moverse en la cámara y, a base de repetirlo, va entendiendo su propio cuerpo. Solo después, cuando se conozca bien, aprenderá a tocar y coger cosas del mundo.

```text
        orden ──► los motores mueven el dedo
          ▲                    │
          │                    ▼
   aprende de lo que ve ◄── foto ◄── la cámara
```

Al principio de este cuaderno la orden la das tú y la foto la miras tú. En el apartado 7 lo hará ella.
'''), md('''
## 3. Conoce la mano

Antes de darle órdenes, vamos a ponerle nombre a cada parte. Pulsa ▶ para ver una foto con letreros.
'''), code('presentar_mano()'), md('''
Lo que tienes delante:

- **Tres dedos largos**: índice, corazón y anular. Esta mano no tiene meñique.
- **Un pulgar**, a la izquierda de la foto, más separado y con otra forma de moverse.
- **La palma**, el bloque gris grande del que salen los dedos.
- **Una pegatina de color en cada yema**, la punta del dedo: roja en el índice, verde en el corazón, magenta en el anular y amarilla en el pulgar.

Las pegatinas no vienen con la mano: las hemos puesto nosotros, en la celda del taller. Sirven para que **la cámara distinga cada dedo** con facilidad. Es el mismo truco que se usa en el cine para grabar los movimientos de un actor y pasarlos a un personaje animado: se le pegan bolitas de colores en el cuerpo y una cámara las sigue. Más adelante en el curso, la mano aprenderá a reconocer sus dedos sin ayuda; de momento, se lo ponemos fácil.

La foto está tomada desde delante y un poco por encima, como si la mano tuviera una cabeza que mira hacia abajo, hacia su propia palma. **Esa es la cámara del curso**, el ojo de la mano, y la usaremos siempre desde este mismo sitio.
'''), md('''
## 4. Tu primera orden

Ahora la orden la escribes tú. Pulsa ▶ y mira el dedo índice, el de la pegatina roja.
'''), code('mover("indice", 60)'), md('''
### Qué dice esa línea, trozo a trozo

| Trozo | Qué significa | Como si dijeras |
|---|---|---|
| `mover` | El nombre de la acción | «Mueve…» |
| `(` y `)` | Entre paréntesis van los detalles de la acción | «…con estos datos:» |
| `"indice"` | Qué dedo. Las comillas avisan de que es una palabra. Se escribe sin tilde | «el índice» |
| `,` | Separa un dato del siguiente | una pausa |
| `60` | El ángulo, en grados. Los números van sin comillas | «hasta 60 grados» |

**Qué es un ángulo.** Mide cuánto ha girado algo. Una puerta cerrada está a 0 grados y, abierta en escuadra, a 90. Con 60 grados, la puerta estaría abierta dos tercios de ese recorrido. Aquí la puerta es el dedo y la bisagra es su nudillo: a 0 grados el dedo está estirado y a 90 apunta hacia el techo.

```text
        90 grados: apunta al techo
            │
            │    60 grados
            │   ╱
            │  ╱
            │ ╱
   nudillo  ●──────────── 0 grados: estirado
```

### Cambia el número

Haz clic dentro de la celda, borra el `60`, escribe otro número entre 0 y 90 y vuelve a pulsar ▶. Lo mismo con el dedo: puedes escribir `"corazon"`, `"anular"` o `"pulgar"`. El pulgar llega hasta 75. Si te equivocas, la mano no se rompe: te dirá qué no ha entendido.

Aquí tienes otra ya escrita, con el pulgar:
'''), code('mover("pulgar", 40)'), md('''
**Antes de seguir, adivina.** Con 60 grados, la yema del índice sale en la fila 115. Con 45, ¿saldrá más arriba o más abajo en la foto? Decídelo y compruébalo cambiando el número. Adivinar antes de ver el resultado, aunque falles, es una de las mejores maneras de aprender. Lo harás durante todo el curso, y la mano también.

## 5. La orden y el sensor no coinciden del todo

Debajo de cada vídeo salen varias cifras. Las dos primeras son la clave de este apartado:

- **La orden** es lo que pides. Con el índice, 60 grados.
- **El sensor** es lo que ocurre de verdad. Un sensor es un aparato que mide; el de este motor dice cuánto ha girado su articulación. Marca 59,1 grados.

Falta casi un grado, y no es un error. El motor tira del dedo como una goma elástica sujeta a la posición que le pides: cuanto más lejos está el dedo, más fuerte tira. Al llegar cerca, la goma ya casi no está estirada y tira muy poco, y el peso del dedo le gana ese último tramo. Con el pulgar sí coinciden, porque en esta postura gira de lado y su peso no se opone al motor.

En el vídeo del índice se ve otra cosa: el dedo **se pasa y vuelve**. Va lanzado, supera los 60 grados, llega a unos 71 y retrocede. Es lo que hace una puerta de vaivén cuando la empujas. En el apartado 6 lo verás en una gráfica.

> **Para recordar:** la orden es lo que deseas; el sensor dice lo que ha pasado. Casi nunca son exactamente iguales.
'''), md('''
## 6. Lo que ve la mano

Esta es la sección más importante del cuaderno, y aparecerá en todos los cuadernos de práctica del curso.

Hasta ahora sabías dónde estaba el dedo de dos maneras: por la **orden** que le diste y por lo que marca su **sensor**. Hay una tercera: **mirarlo**. Y es la tercera la que más se parece a cómo aprendemos las personas.

### 6.1. Una foto es un mosaico de puntos

Pulsa ▶. A la izquierda verás la foto que hace la cámara. A la derecha, un trozo diminuto de esa foto, el borde de la yema roja, visto con una lupa muy potente.
'''), code('mirar_de_cerca()'), md('''
Con la lupa se ve el secreto de cualquier foto digital: **no es una imagen continua, es un mosaico de cuadraditos**, cada uno de un solo color. Cada cuadradito se llama **píxel**, que viene del inglés *picture element*, «elemento de la imagen». Lo que de lejos parece el borde curvo de la yema, de cerca es una escalera de píxeles rojos que se encuentran con píxeles azules del suelo.

Nuestra foto mide 480 píxeles de ancho por 360 de alto, 172 800 en total. Es poquito comparado con la cámara de un móvil, que tiene millones, pero suficiente para lo que necesitamos, y mucho más rápido de calcular.

### 6.2. Cada píxel tiene una dirección

Para decir dónde está un píxel se dan dos números, como en el juego de los barcos o como las calles y los portales de una ciudad:

- La **columna**: cuántos píxeles hay que contar desde el borde izquierdo.
- La **fila**: cuántos píxeles hay que contar **desde el borde de arriba**.

```text
   columna 0                        columna 479
      ┌──────────────────────────────────┐  fila 0
      │                                  │
      │          ●  ← columna 200,       │
      │             fila 100             │
      │                                  │
      └──────────────────────────────────┘  fila 359
```

Fíjate en una rareza que confunde a todo el mundo al principio: **las filas se cuentan de arriba abajo**, al revés que en las gráficas del colegio. Así que una cosa que **sube** en la foto tiene un número de fila **más pequeño**. Es la costumbre de todos los programas de imagen, porque las pantallas se dibujan empezando por arriba, como se lee un libro.

### 6.3. Encontrar cada yema por su color

¿Cómo sabe la cámara dónde está la yema roja? Haciendo algo muy sencillo: mira los 172 800 píxeles uno por uno, se queda con los que son claramente rojos, y calcula el punto medio de todos ellos. Ese punto medio es el centro de la yema. Lo mismo con el verde, el magenta y el amarillo.

Pulsa ▶. Cada yema encontrada se marca con una cruz blanca.
'''), code('donde_ve_cada_yema()'), md('''
Las cuatro cruces caen en el centro de su pegatina. Hemos comprobado este buscador con la respuesta exacta, que el simulador puede calcular aparte: con la mano abierta, cada centro sale a menos de 1 píxel del verdadero.

Cuando aprendas bucles y condiciones, en el tema 0.3, escribirás tú mismo este buscador. Es sorprendentemente corto.

### 6.4. Tres maneras de saber dónde está el dedo

Ahora junta las tres. La celda manda el índice a cuatro ángulos distintos y, en cada uno, apunta la orden, lo que dice el sensor y dónde ve la cámara la yema roja.
'''), code('tres_formas([0, 30, 60, 90])'), md('''
Mira la tabla con calma, columna por columna. En la primera fila el sensor marca **−1,5**: con el dedo estirado, su peso lo hace caer un poco por debajo del cero, hacia el suelo. El signo menos dice solo eso, «al otro lado del cero», como los grados bajo cero de un termómetro.

Hay tres cosas más que aprender de ella.

**Primera: la cámara no ve grados.** No hay ningún número de la foto que diga «60». La cámara solo sabe que hay un grupo de píxeles rojos en la columna 310, fila 115. Que eso signifique «el dedo está a 59 grados» es algo que **hay que aprender**. Nosotros lo sabemos porque tenemos el sensor al lado; la mano, al principio, no lo sabe.

**Segunda: al subir el dedo, la fila baja.** De 284 con el dedo estirado a 61 con el dedo apuntando al techo. Ya sabes por qué: las filas se cuentan desde arriba.

**Tercera: la relación no es sencilla.** De 0 a 30 grados la yema sube 79 filas; de 60 a 90, solo 54. Y también se desplaza hacia la izquierda, de la columna 336 a la 275, porque desde donde está la cámara el dedo se ve un poco de lado y se inclina al subir. Un mismo giro del motor no produce siempre el mismo desplazamiento en la foto. Entender esa relación, la de la orden con lo que se ve, es justamente lo que la mano tendrá que aprender en las etapas 2 y 3.

### 6.5. La cámara también ve el rebote

En el apartado 5 viste que el dedo se pasa y vuelve. La celda repite el movimiento a 60 grados y, durante un segundo, apunta 125 veces lo que mide el sensor y dónde ve la cámara la yema.
'''), code('seguir_con_la_camara()'), md('''
Las dos gráficas cuentan la misma historia con idiomas distintos:

- **Arriba, el sensor**, en grados: el dedo sale disparado, sube hasta 71, baja un poco por debajo de 60 y se queda en 59,1. La línea discontinua marca la orden.
- **Abajo, la cámara**, en filas de la foto: la curva es la misma pero **boca abajo**, porque cuando el dedo sube, la fila baja. La yema llega hasta la fila 83 y se queda en la 115.

Esta es la primera prueba de algo en lo que se apoya todo el curso: **lo que la mano siente y lo que la mano ve están conectados**. Cuando se mueve un motor, cambia el sensor y cambia la foto. Si la mano aprende esa conexión, podrá saber dónde está su dedo mirándolo, igual que tú sabes dónde está tu mano sin pensarlo.

> **Para recordar:** una foto es una tabla de píxeles; cada píxel tiene una columna, una fila y un color. La cámara no ve ángulos, ve colores en sitios. Aprender qué orden produce qué foto es el corazón del curso.
'''), md('''
## 7. La mano aprende por primera vez

Hasta aquí, **la mano no sabe nada**. La decisión de ir a 60 grados la has tomado tú, y quien ha mirado el vídeo has sido tú. Vamos a cambiar eso.

Le vas a pedir algo que nadie le ha explicado: **«pon tu yema roja en esta fila de tu foto»**. No le dirás cuántos grados hacen falta, porque eso es justo lo que tiene que averiguar.

### 7.1. El examen, antes de aprender

La celda le pide cinco filas distintas. Como no sabe nada, en cada una elige un ángulo al azar, como quien contesta un examen sin haber estudiado.
'''), code('''experiencia.clear()
examinar()'''), md('''
Un desastre, como era de esperar: falla por unas 44 filas de media, y si alguna le sale bien es por suerte.

### 7.2. Practicar

Ahora la dejamos sola. Hará **20 intentos**: en cada uno se manda una orden al azar, mira su foto y apunta en su memoria dos cosas: *qué ordené* y *dónde me vi*. No le decimos si lo ha hecho bien o mal. El vídeo enseña sus 20 fotos, una detrás de otra.
'''), code('''practicar(20)'''), md('''
Parece que mueve el dedo sin ton ni son, y así es. Los bebés hacen lo mismo con los brazos, y tiene nombre: **balbuceo motor**. No es un juego inútil. De esos 20 apuntes la mano saca **una regla**: cuántos grados hay que girar por cada fila que quiere subir.

### 7.3. El mismo examen, después de practicar

Las cinco filas de antes. **Ninguna de las cinco le ha salido mientras practicaba**: son casos nuevos para ella. ¿Cuánto crees que fallará ahora?
'''), code('''examinar()'''), md('''
Ahora falla por una fila como mucho. Una fila es un solo píxel.

**Nadie le ha dicho cuántos grados hacen falta. Lo ha descubierto moviéndose y mirándose.** Eso es aprender, y es de lo que trata este curso entero.

### 7.4. Pídele tú algo

Escribe la fila que quieras, entre 120 y 240, y pulsa ▶. La raya amarilla es lo que le pides; la cruz blanca, dónde se ha puesto.
'''), code('''llevar_a(180)'''), md('''
### 7.5. ¿Cuánta práctica hace falta?

Prueba con un solo intento, y examínala otra vez:
'''), code('''practicar(1)
examinar()'''), md('''
Con un solo intento elige siempre la misma orden, la única que conoce. No ha podido sacar ninguna regla: para saber cómo cambia algo hay que verlo cambiar. **Cambia el 1** por un 2, un 3 o un 10 y mira a partir de cuántos intentos acierta.

### 7.6. Hasta dónde llega lo que sabe

Vuelve a practicar 20 veces, siempre con órdenes de entre 15 y 60 grados. Después le pedimos la fila 75, a la que nunca se ha acercado:
'''), code('''practicar(20)
llevar_a(75)'''), md('''
Falla por 11 filas, bastante más que antes, y no se ha dado cuenta: ha elegido su orden con la misma seguridad. **Quien aprende solo es de fiar en lo que se parece a lo que ha practicado.** Vale para esta mano, para el robot más caro del mundo y para las personas. Volverá durante todo el curso.

> **Para recordar:** aprender es probar, mirar qué ha pasado, guardarlo y sacar una regla que sirva para casos nuevos. Y toda regla tiene un sitio donde deja de valer.

### 7.7. Qué ha aprendido, y qué no

| | ¿Quién decide la orden? | ¿Quién mira el resultado? |
|---|---|---|
| Apartados 4 a 6 | Tú, escribiendo un número | Tú, mirando el vídeo |
| Apartado 7 | **Ella** | **Ella**, comparando lo que quería con lo que ve |

Entrenar un robot es pasar de la primera fila a la segunda. Pero seamos justos con lo que has visto: todavía no es una red neuronal. Es una regla muy sencilla, con unos pocos números, que vale para un solo dedo. Lo que quiere conseguir se lo sigues diciendo tú. El resto del curso hace esto mismo cada vez más grande: con los 16 motores, con tacto, con objetos y con una red que saca reglas que nadie sabría escribir.

En el cuaderno Py0.5b programarás tú esta mano que aprende, línea a línea.

**Dónde falla la comparación con un bebé.** Un bebé tiene tacto, oído, hambre y una familia que le habla. Esta mano solo tiene 16 motores, 16 sensores de ángulo y una cámara, y no siente nada en el sentido humano. La comparación sirve para ordenar qué se aprende primero, no para decir que la mano piense como una persona.
'''), md('''
## 8. Hito 0.1

**El dedo se mueve al ángulo que tú escribes, y la cámara encuentra su yema.**

Escribe el ángulo que quieras, de 0 a 90, en la primera línea. La celda mueve el índice hasta él. Después prueba otros tres ángulos por su cuenta, para asegurarse de que no ha salido bien por casualidad. En cada prueba comprueba dos cosas:

1. Que el sensor queda a menos de 2 grados de la orden.
2. Que la cámara encuentra la yema roja en la foto.
'''), code('''mi_angulo = 45

mover("indice", mi_angulo)

print()
fallos = 0
for orden in [mi_angulo, 25, 50, 80]:
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_step(modelo, datos, nstep=1000)
    diferencia = abs(angulo_real("indice") - orden)
    punto = buscar_yema(foto(), "indice")
    print("Orden", orden, "-> sensor", con_coma(angulo_real("indice")), "| diferencia", con_coma(diferencia),
          "grados | la cámara ve la yema en", punto)
    if diferencia >= 2 or orden < 0 or orden > 90:
        fallos = fallos + 1
    if punto is None:
        fallos = fallos + 1

print()
if fallos == 0:
    print("HITO 0.1 SUPERADO")
else:
    print("Hito sin superar: comprueba que mi_angulo está entre 0 y 90")'''), md('''
Junto a cada prueba sale un par de números entre corchetes, como `[326, 158]`: la columna y la fila donde la cámara ve la yema. Fíjate en que cada ángulo da un sitio distinto en la foto.

Las líneas de esta celda, en orden. No hace falta memorizarlas: las palabras `for` e `if` se enseñan despacio más adelante.

| Línea | Qué hace |
|---|---|
| `mi_angulo = 45` | Guarda el 45 en una caja con la etiqueta `mi_angulo`. El signo `=` aquí significa «guarda esto en». Se explica a fondo en 0.2 |
| `mover("indice", mi_angulo)` | La orden de antes, con lo que haya en la caja en lugar de un número escrito |
| `print()` | Escribe en pantalla. Con los paréntesis vacíos deja un renglón en blanco |
| `fallos = 0` | Una caja para contar los fallos, que empieza en cero |
| `for orden in [mi_angulo, 25, 50, 80]:` | Repite lo de debajo cuatro veces, una con cada número de la lista |
| `mujoco.mj_resetData(modelo, datos)` | Devuelve la mano a la postura inicial, para que cada prueba empiece igual |
| `ordenar("indice", orden)` | Manda la orden al motor, sin vídeo |
| `mujoco.mj_step(modelo, datos, nstep=1000)` | Deja pasar 1000 pasos de simulación, que son 2 segundos |
| `diferencia = abs(...)` | Resta lo medido y lo pedido. `abs` quita el signo: da igual pasarse que quedarse corto |
| `punto = buscar_yema(foto(), "indice")` | Hace una foto y busca en ella la yema roja. Guarda su columna y su fila |
| `print("Orden", orden, ...)` | Escribe el resultado de esa prueba. Una línea muy larga se puede partir así, dentro de los paréntesis |
| `if diferencia >= 2 or ...:` | Si se aleja 2 grados o más, o la orden no es válida… |
| `fallos = fallos + 1` | …suma uno a la cuenta |
| `if punto is None:` | Si la cámara no ha encontrado la yema. `None` es la palabra de Python para «nada» |
| `if fallos == 0:` y `else:` | Si no hubo fallos, hito superado; si no, avisa |

Las líneas metidas hacia la derecha pertenecen a la línea de arriba que termina en dos puntos. Es como sangrar una lista dentro de otra.

## 9. Antes de cerrar

Tapa la pantalla y contesta con tus palabras. No hay nota: es para que se quede.

1. ¿Qué diferencia hay entre lo que **ordenas** y lo que mide el **sensor**?
2. La cámara no ve grados. ¿Qué ve?
3. ¿De dónde sacó la mano la regla del apartado 7?

<details>
<summary>Respuestas</summary>

1. La orden es lo que pides; el sensor dice lo que ha pasado. Casi nunca son iguales, porque el dedo pesa y el motor cede un poco.
2. Colores en sitios: la yema es una mancha roja en una columna y una fila. Que eso signifique «45 grados» hay que aprenderlo.
3. De su experiencia: 20 intentos al azar, apuntando qué ordenó y dónde se vio.

</details>
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: hoy puedes saltártelo entero.** En Py0.5b recorrerás esa celda despacio, trozo a trozo. Para verla ahora, haz doble clic sobre su título, «1. Preparar el taller». Las líneas que empiezan por `#` son notas para personas, y el ordenador las ignora.

**A. Traer las herramientas**

| Línea | Qué hace |
|---|---|
| `import sys` | Abre la herramienta que sabe qué Python está ejecutando este cuaderno |
| `!{sys.executable} -m pip install ...` | Instala, en ese mismo Python, el simulador y el programa de vídeo. `!` significa que la orden es para el ordenador, no para Python; `-q`, que lo haga sin llenar la pantalla. `mujoco==4.2.0` y `mediapy==1.2.7` piden versiones exactas, para que el resultado sea hoy el mismo que dentro de un año |
| `!test -d menagerie ...` | Si la carpeta `menagerie` no está, la descarga con `git clone`. Es la colección pública de robots de MuJoCo. Las opciones evitan bajar los demás robots |
| `!cd menagerie && git sparse-checkout ...` | Entra en la carpeta, pide solo la mano LEAP y elige una versión fija, identificada por ese código largo. En las dos líneas, `2>/dev/null` calla los avisos de la descarga |

**B. Abrir las herramientas**

| Línea | Qué hace |
|---|---|
| `import os` | `import` saca una herramienta de la caja. `os` habla con el ordenador |
| `os.environ["MUJOCO_GL"] = "egl"` | Pide a MuJoCo que dibuje sin necesitar una pantalla |
| `import time`, `mujoco`, `mediapy` | Reloj, simulador y vídeo |
| `import numpy as np` | Calculadora de tablas de números, con el apodo corto `np`. Una foto es una de esas tablas |
| `import matplotlib.pyplot as plt` | Dibuja gráficas y fotos con letreros, con el apodo `plt` |

**C. Construir la mano y pegar las pegatinas**

| Línea | Qué hace |
|---|---|
| `modelo = mujoco.MjModel...` | Lee la descripción de la mano: piezas, pesos, bisagras y motores. Es lo que **no cambia** |
| `datos = mujoco.MjData(modelo)` | La situación de ahora mismo: ángulos, velocidades, órdenes. Es lo que **cambia** a cada instante |
| `modelo.mat("black").rgba = ...` | Aclara la mano, que es negra, para que se vea mejor. Los números son cantidad de rojo, verde, azul y opacidad, de 0 a 1 |
| `COLORES = {...}` | El color de la pegatina de cada dedo, con el mismo código de rojo, verde y azul |
| `YEMAS = {...}` | El nombre técnico de la pieza de la yema de cada dedo, por ejemplo `if_tip` para el índice |
| `for dedo in YEMAS:` y sus dos líneas | Para cada dedo, quita el color que traía la yema (`matid = -1`) y le pone el de su pegatina |

**D. Colocar el ojo**

| Línea | Qué hace |
|---|---|
| `fotografo = mujoco.Renderer(...)` | Crea quien hace las fotos, de 480 píxeles de ancho por 360 de alto |
| `fotografo.scene.flags[...] = False` | Dos líneas que apagan sombras y reflejos, para ir más rápido |
| `camara = mujoco.MjvCamera()` | Crea la cámara |
| `lookat`, `distance` | A qué punto mira, en metros, y a qué distancia está de él: 0,42 son 42 centímetros |
| `azimuth`, `elevation` | Cuánto gira alrededor de la mano (160 grados, para verla de frente) y cuánto mira hacia abajo (35 grados) |

**E. Poner nombre a los motores**

| Línea | Qué hace |
|---|---|
| `MOTORES = {...}` | Diccionario que traduce «indice» al nombre técnico del motor de su nudillo, `if_mcp` |
| `TOPES = {...}` | El ángulo máximo que aceptamos en cada dedo |
| `PASOS_POR_FOTO = 20` | Se hace una foto cada 20 pasos. El cuaderno C0.1 explica por qué 20 |
| `def con_coma(...)` y sus líneas | `def` enseña una acción nueva al ordenador. Esta escribe los decimales con coma, y `0,0` en lugar de `-0,0` |
| `def foto()` y sus líneas | Mira la mano tal como está y devuelve la imagen |
| `def angulo_real(dedo)` | Lee el ángulo del motor y lo pasa a grados. MuJoCo usa otra unidad, el radián, que se explica en 1.4 |
| `def ordenar(dedo, angulo)` | Hace el camino contrario: pasa los grados a radianes y los deja como orden del motor |
| `def dejar_pasar(segundos)` | Avanza el tiempo haciendo 25 fotos por cada segundo. Su línea clave, `mujoco.mj_step(...)`, es **la que hace vivir a la mano**: avanza la física 20 pasos |

**F. Lo que ve el ojo**

| Línea | Qué hace |
|---|---|
| `def es_del_color(imagen, dedo)` | Mira todos los píxeles a la vez y dice, de cada uno, si es del color de la pegatina de ese dedo |
| `rojo = imagen[:, :, 0]...` y las dos siguientes | Separa la foto en tres tablas: cuánto rojo, cuánto verde y cuánto azul tiene cada píxel, de 0 a 255 |
| `(rojo > 100) & (verde * 3 < rojo) & ...` | La regla del rojo: bastante rojo, y el rojo más de tres veces mayor que el verde y que el azul. Comparar un color con otro, en lugar de mirar solo uno, hace que la regla funcione igual con la yema iluminada que en sombra |
| `def buscar_yema(imagen, dedo)` | Se queda con los píxeles del color, y calcula la media de sus columnas y la de sus filas: el centro de la yema. Si encuentra menos de 5, devuelve `None`: la yema no se ve |
| `def marcar(imagen, dedos)` | Copia la foto y pinta de blanco una cruz en el centro de cada yema |
| `def lupa(imagen, punto)` | Recorta 16 × 16 píxeles alrededor de un punto, agranda cada uno 20 veces y dibuja una rejilla entre ellos |

**G. Las órdenes que usas**

| Orden | Qué hace |
|---|---|
| `saludar()` | Sube cada dedo a 70 grados, los baja en orden contrario y enseña el vídeo |
| `presentar_mano()` | Hace una foto y le pone letreros con flechas, usando el buscador de yemas para saber dónde va cada uno |
| `mover(dedo, angulo)` | Acepta mayúsculas, espacios y tildes. Comprueba el dedo y el ángulo, graba casi medio segundo quieta y 2 segundos después de la orden, y escribe la orden, el sensor y dónde ve la cámara la yema |
| `mirar_de_cerca()` | La foto entera y la lupa sobre el borde de abajo de la yema roja |
| `donde_ve_cada_yema()` | Una foto con las cuatro cruces y la columna y la fila de cada yema |
| `tres_formas(angulos)` | Para cada ángulo de la lista: orden, sensor y posición en la foto, más una foto pequeña de cada uno |
| `seguir_con_la_camara()` | Manda el índice a 60 y, cada 4 pasos, apunta el tiempo, el sensor y la fila de la yema. Después dibuja las dos gráficas |

**H. La mano aprende**

| Orden | Qué hace |
|---|---|
| `probar(orden)` | Un intento: da la orden al índice, espera 2 segundos y devuelve la fila donde se ve la yema |
| `practicar(intentos)` | Vacía la memoria, hace los intentos con órdenes al azar de entre 15 y 60 grados y los guarda en `experiencia` |
| `sacar_la_regla()` | Empieza sin saber nada (`k = 0`) y repasa 200 veces los intentos, corrigiendo `k` un poquito cada vez que se equivoca. `k` son los grados por cada fila |
| `elegir_orden(meta, azar)` | Sin experiencia, elige al azar; con ella, usa la regla |
| `examinar()` | Pide cinco filas y mide el fallo de cada una |
| `llevar_a(meta)` | Pide una fila, la dibuja en amarillo y enseña dónde ha quedado la yema |
'''), md('''
## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `NameError: name 'mover' is not defined` | El taller no está preparado. Ejecuta la celda 1 |
| `NameError: name 'indice' is not defined` | Faltan las comillas. Es `mover("indice", 60)`, no `mover(indice, 60)` |
| `TypeError: mover() takes 2 positional arguments but 3 were given` | Has escrito un decimal con coma. En el código van con punto: `45.5`, no `45,5` |
| `ModuleNotFoundError`, o un error largo al ejecutar la celda 1 | Casi siempre es el *kernel* de otro proyecto. Elige «Curso robótica (mano LEAP)», como al principio |
| Vuelves al día siguiente y nada funciona | El cuaderno olvida lo que había preparado al cerrar o tras un rato sin uso. El texto sigue ahí: ejecuta otra vez la celda 1 |
| `Error opening file 'menagerie/...` | Se cortó la descarga de la mano. Ejecuta otra vez la celda 1 |
| `SyntaxError` | Falta una comilla, una coma o un paréntesis. Compara con `mover("indice", 60)` |
| «La cámara no ve la yema» | Algo la tapa, o el dedo ha salido de la foto. Con un solo dedo movido y de 0 a 90 grados no debería pasar |
| La celda lleva más de dos minutos con el asterisco | Menú *Kernel* en Jupyter, o *Entorno de ejecución* en Colab, opción de reiniciar, y empieza por la celda 1 |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Cuaderno | Página con texto y celdas de código |
| Celda | Caja con instrucciones que se ejecuta al pulsar ▶ |
| Simulador | Programa que imita la física. El nuestro es MuJoCo |
| Motor | Lo que hace girar una articulación. Esta mano tiene 16 |
| Orden | El ángulo que se le pide a un motor |
| Sensor | Lo que mide el ángulo que de verdad tiene |
| Cámara | El ojo de la mano: hace fotos de ella |
| Píxel | Cada cuadradito de una foto digital. Tiene un solo color |
| Columna y fila | La dirección de un píxel: cuántos hay desde la izquierda y cuántos desde arriba |
| Yema | La punta del dedo. Aquí lleva una pegatina de color |
| *Kernel* | El programa que ejecuta las celdas y recuerda lo que han hecho |
| Balbuceo motor | Moverse al azar para descubrir qué hace cada orden |
| Aprender | Sacar de la experiencia una regla que sirve para casos nuevos |

**Sigue en Py0.1**: tus primeras líneas de Python, en dos ratos de una hora. Después, en C0.1, verás qué ha hecho el simulador entre foto y foto para que el dedo se moviera así.
''')]

# ============================================================ C0.1
C_EXTRA = '''
# --- G. Lo que usa este cuaderno ---
def empezar(orden):
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", orden)
    mujoco.mj_forward(modelo, datos)

def velocidad_real():
    return float(np.degrees(datos.joint("if_mcp").qvel[0]))

def folioscopio():
    empezar(60)
    fotos = [marcar(foto(), ["indice"])]
    titulos = ["0 pasos"]
    for n in [1, 2, 3, 4, 5]:
        mujoco.mj_step(modelo, datos, nstep=10)
        fotos.append(marcar(foto(), ["indice"]))
        titulos.append(str(n * 10) + " pasos")
    mediapy.show_images(fotos, titles=titulos, columns=3, width=300)

def tabla_de_pasos(cuantos):
    empezar(60)
    print("paso | ángulo antes | velocidad | velocidad x 0,002 | la suma  | MuJoCo dice")
    for n in range(1, cuantos + 1):
        antes = angulo_real("indice")
        mujoco.mj_step(modelo, datos)
        avance = velocidad_real() * 0.002
        print(f"{n:4d} | {con_coma(antes, 3):>12} | {con_coma(velocidad_real(), 1):>9} | {con_coma(avance, 3):>17} | {con_coma(antes + avance, 3):>8} | {con_coma(angulo_real('indice'), 3):>11}")

def comprobar_la_regla(cuantos):
    empezar(60)
    peor = 0
    for n in range(cuantos):
        antes = angulo_real("indice")
        mujoco.mj_step(modelo, datos)
        cuenta = antes + velocidad_real() * 0.002
        peor = max(peor, abs(cuenta - angulo_real("indice")))
    print("Pasos comprobados:", cuantos)
    print("Mayor diferencia entre la suma y MuJoCo:", con_coma(peor, 9), "grados")

def probar_pasos(lista):
    print("tamaño del paso | punto más alto del índice | resultado")
    for milesimas in lista:
        modelo.opt.timestep = milesimas / 1000
        empezar(60)
        maximo = 0
        for n in range(round(1000 / milesimas)):
            mujoco.mj_step(modelo, datos)
            maximo = max(maximo, angulo_real("indice"))
        roto = datos.warning.number.sum() > 0 or maximo > 180
        alto = "sin sentido" if roto else con_coma(maximo) + " grados"
        print(f"{milesimas:>6} milésimas | {alto:>25} | {'la simulación se rompe' if roto else 'funciona'}")
    modelo.opt.timestep = 0.002

def cronometrar(pasos):
    empezar(60)
    inicio = time.perf_counter()
    mujoco.mj_step(modelo, datos, nstep=pasos)
    reloj = time.perf_counter() - inicio
    vivido = pasos * 0.002
    print("Tiempo que ha vivido la mano:", con_coma(vivido), "segundos")
    print("Tiempo en tu reloj:          ", con_coma(reloj, 2), "segundos")
    print("La mano ha vivido", round(vivido / reloj), "veces más deprisa que tú")

def repetir():
    empezar(60)
    mujoco.mj_step(modelo, datos, nstep=500)
    primera = angulo_real("indice")
    foto_primera = foto()
    empezar(60)
    mujoco.mj_step(modelo, datos, nstep=500)
    segunda = angulo_real("indice")
    foto_segunda = foto()
    print("Ángulo, primera vez:", con_coma(primera, 12))
    print("Ángulo, segunda vez:", con_coma(segunda, 12))
    print("Ángulos:", "exactamente iguales" if primera == segunda else "distintos")
    print("Fotos:  ", "exactamente iguales, píxel a píxel" if np.array_equal(foto_primera, foto_segunda) else "distintas")

def mirar_no_empuja():
    empezar(60)
    for n in range(500):
        mujoco.mj_step(modelo, datos)
    sin_mirar = angulo_real("indice")
    empezar(60)
    for n in range(500):
        mujoco.mj_step(modelo, datos)
        foto()
    mirando = angulo_real("indice")
    print("Tras 500 pasos sin hacer ninguna foto:", con_coma(sin_mirar, 12), "grados")
    print("Tras 500 pasos con una foto en cada uno:", con_coma(mirando, 12), "grados")
    print("Exactamente iguales" if sin_mirar == mirando else "Distintos")

def cuanto_cuesta_ver():
    empezar(60)
    inicio = time.perf_counter()
    mujoco.mj_step(modelo, datos, nstep=2000)
    un_paso = (time.perf_counter() - inicio) / 2000
    inicio = time.perf_counter()
    for n in range(50):
        foto()
    una_foto = (time.perf_counter() - inicio) / 50
    print("Un paso de física:", con_coma(un_paso * 1000000, 0), "millonésimas de segundo")
    print("Una foto:         ", con_coma(una_foto * 1000000, 0), "millonésimas de segundo")
    print("Una foto cuesta lo mismo que", round(una_foto / un_paso), "pasos de física")

def contar_numeros():
    imagen = foto()
    alto, ancho, colores = imagen.shape
    print("Píxeles de ancho:", ancho)
    print("Píxeles de alto: ", alto)
    print("Números por píxel:", colores, "(rojo, verde y azul)")
    print("Números en una foto:", ancho * alto * colores)
    print("Números en el estado de la mano:", 16 * 2, "(ángulo y velocidad de cada articulación)")

print("Taller listo. Tamaño del paso:", con_coma(modelo.opt.timestep, 3), "segundos")
'''

C = [md('''
# C0.1 · Qué es un simulador, y qué hace la cámara

**Etapa 0, el taller. Cuaderno de ciencia.** Acompaña a P0.1, donde viste moverse la mano y la miraste con su ojo.

En P0.1 escribiste `mover("indice", 60)` y el dedo se movió, se pasó un poco y volvió. Nadie dibujó ese movimiento. ¿De dónde salió? Y la cámara, que lo grababa todo, ¿qué papel tiene en esa historia?

## Qué vas a entender hoy

1. **Cómo calcula el simulador el movimiento.** La respuesta corta: corta el tiempo en trocitos de 2 milésimas de segundo. En cada trocito mira cómo está la mano y calcula cómo estará en el siguiente. Repite eso 500 veces por cada segundo.
2. **Qué hace la cámara.** La respuesta corta: mira sin tocar. No cambia nada de la física, pero produce muchísimos más números que la propia física, y ninguno de ellos dice directamente dónde está el dedo.

Primero lo verás, después lo entenderás y al final harás la misma cuenta que hace MuJoCo. Solo se usan sumas y multiplicaciones. Las celdas ya están escritas: basta con pulsar ▶, de arriba abajo. Los resultados que ya aparecen son de una ejecución de prueba y se sustituyen por los tuyos. Hay dos «✏ Tu turno», con corrector, para que hagas tú la cuenta.
'''), recuerda([
    ("En P0.1 pediste 60 grados y el sensor marcó 59,1. ¿Por qué no coinciden?", "El motor tira del dedo como una goma elástica. Cerca de la meta ya casi no está estirada, y el peso del dedo le gana el último tramo."),
    ("Si la yema **sube** en la foto, ¿su número de fila crece o baja?", "Baja: las filas se cuentan desde arriba."),
    ("Tras practicar 20 veces, la mano acertaba filas que nunca le habías pedido. ¿Qué había aprendido?", "Una regla: cuántos grados hay que girar por cada fila. La sacó de sus propios intentos."),
]), md('''
## 1. Preparar el taller

Igual que en P0.1. Cada cuaderno es independiente, así que hay que prepararlo de nuevo. Espera a leer «Taller listo».
'''), code(TALLER + CORRECTOR + C_EXTRA, True), md('''
## 2. Verlo: el movimiento es un taco de fotos

¿Has visto esos taquitos de papel con un dibujo en cada hoja, que al pasarlas deprisa parecen moverse? Se llaman **folioscopios**. Un simulador hace algo parecido, con una diferencia: **no dibuja las hojas, las calcula**.

La celda da la orden de ir a 60 grados y enseña la mano cada 10 pasos. La cruz blanca marca dónde ve la cámara la yema roja del índice.
'''), code('folioscopio()'), md('''
**Qué acabas de ver.** Entre la primera imagen y la última hay 50 pasos, es decir, una décima de segundo, más o menos lo que dura un parpadeo. En ese tiempo el dedo ha subido como un resorte, se ha pasado de los 60 grados y ha empezado a volver. Fíjate en la cruz: llega más alto en la tercera y la cuarta foto, y en las dos últimas ya ha bajado un poco. Eso es el rebote.
'''), md('''
## 3. La idea: estado, orden, regla

Un simulador necesita tres cosas.

1. **El estado.** Todo lo que hay que saber de la mano en este instante para calcular lo que viene. En nuestra mano son dos cosas por articulación: **dónde está** (su ángulo) y **cómo de deprisa va** (su velocidad). Con la posición sola no basta: en la foto de un balón en el aire no se distingue si sube o baja.
2. **La orden.** Lo que se pide a los motores. Aquí, 60 grados.
3. **La regla.** Las leyes de la física escritas como cuentas. Le das el estado y la orden, y te devuelve el estado del instante siguiente.

El estado nuevo vuelve a entrar en la regla, y así una vez tras otra:

```text
  estado 0 ──► regla ──► estado 1 ──► regla ──► estado 2 ──► regla ──► …
                 ▲                      ▲                      ▲
               orden                  orden                  orden
```

### Cómo lo escribe un ingeniero

$$s_{t+1} = f(s_t,\\ a_t)$$

Asusta más de lo que dice. Es la frase «el estado siguiente sale de aplicar la regla al estado de ahora y a la orden de ahora», en taquigrafía:

| Símbolo | Se lee | Qué es | En nuestra mano |
|---|---|---|---|
| $t$ | «te» | El número del paso, como el número de una página | paso 0, 1, 2… |
| $s_t$ | «ese sub te» | El estado en el paso $t$. La letra pequeña de abajo es solo una etiqueta. Viene del inglés *state* | ángulos y velocidades de ahora |
| $a_t$ | «a sub te» | La orden en el paso $t$. Del inglés *action* | «índice a 60 grados» |
| $f(\\ )$ | «efe de…» | La regla. Es una máquina: entra lo que hay entre paréntesis y sale un resultado | MuJoCo |
| $=$ | «es igual a» | Lo de la izquierda vale lo que sale de la derecha | |
| $s_{t+1}$ | «ese sub te más uno» | El estado en la página siguiente | ángulos y velocidades 2 milésimas después |

Quédate con esta línea. Es la misma que usan los ingenieros para describir un robot que aprende, y volverá durante todo el curso. De momento, $f$ la pone el simulador y $a_t$ la pones tú.

> **Para recordar:** estado = cómo está todo ahora. Orden = lo que se pide. Regla = cómo pasa el mundo de un instante al siguiente.
'''), md('''
## 4. Cuánto son 2 milésimas de segundo

Parte un segundo en 1000 trozos iguales. Cada uno es una **milésima**. Coge 2: eso dura un paso. Con decimales se escribe **0,002 segundos**: la primera cifra tras la coma cuenta décimas, la segunda centésimas y la tercera milésimas.

¿Cuántos pasos caben en un segundo? Si hay 1000 trozos y los cogemos de 2 en 2, salen 1000 ÷ 2 = **500 pasos**.

| Tiempo en la vida de la mano | Cuenta | Pasos |
|---|---|---|
| Una foto del vídeo | 1000 ÷ 25 fotos = 40 milésimas; 40 ÷ 2 | 20 |
| 1 segundo | 1000 ÷ 2 | 500 |
| 1 minuto | 500 × 60 | 30 000 |
| 1 hora | 30 000 × 60 | 1 800 000 |

La primera fila explica el `PASOS_POR_FOTO = 20` de P0.1. El vídeo enseña 25 fotos por segundo, suficientes para que el ojo humano vea un movimiento seguido. La física necesita ir mucho más fina: por cada foto que ves hay 20 pasos calculados.
'''), *turno('''
En P0.1, cada intento de la mano duraba 2 segundos y hacía 20 intentos. ¿Cuántos pasos calculó el simulador en total? Escribe la cuenta en lugar de los tres puntos; multiplicar es `*`.
''', '''pasos = ...
comprueba(pasos, 20000)''', ['''pasos = 20 * 2 * 500'''],
    "En un segundo caben 500 pasos.",
    "20 intentos × 2 segundos = 40 segundos, y 40 × 500 = 20 000 pasos. Toda esa práctica le costó al ordenador menos de un segundo de cuentas; lo que más tarda son las fotos."), md('''
## 5. Un paso, hecho a mano

Dentro de cada paso, la regla $f$ hace dos cosas:

1. **Calcula la velocidad nueva.** Mira qué empuja al dedo (el motor, su peso, el rozamiento) y ve si acelera o frena. Esta parte necesita física que llega en la etapa 1, así que hoy le tomamos prestado el resultado a MuJoCo.
2. **Calcula la posición nueva.** Esta sí la podemos hacer ya.

Es la cuenta de un viaje en coche. Si vas por el kilómetro 100 y conduces 2 horas a 90 kilómetros por hora, avanzas 90 × 2 = 180 y acabas en el 280:

> **dónde estarás = dónde estás + velocidad × tiempo**

Con el dedo es idéntico. Cambian los kilómetros por grados y las 2 horas por 0,002 segundos.

La celda hace los seis primeros pasos. La columna «la suma» es nuestra cuenta; «MuJoCo dice» es lo que marca el simulador.
'''), code('tabla_de_pasos(6)'), md('''
Repasemos la primera fila con calma:

- El dedo está en 0 grados.
- Tras el tirón del motor, va a unos 765,6 grados por segundo. Parece una barbaridad, unas dos vueltas completas por segundo, pero solo mantiene esa velocidad durante un instante.
- En 0,002 segundos avanza 765,6 × 0,002 = 1,531 grados. Multiplicar por 0,002 es dividir entre 1000 y doblar: 0,7656 y luego 1,531.
- Estaba en 0, luego acaba en 0 + 1,531 = **1,531**. MuJoCo dice lo mismo.

En la segunda fila, «ángulo antes» es ese 1,531: **el final de un paso es el principio del siguiente**. Ahí está la cadena de hojas del folioscopio.

La velocidad crece de fila en fila, porque el motor sigue tirando. Por eso cada avance es mayor que el anterior. Si al sumar una fila te baila la última cifra, es por el redondeo: en pantalla salen tres decimales, pero la cuenta lleva muchos más. El cuaderno C0.2 lo explica.

'''), *turno('''
Ahora un paso entero, hecho por ti. El dedo está a 20 grados y va a 500 grados por segundo. ¿A qué ángulo estará en el paso siguiente? En el código, los decimales van con punto: `0.002`.
''', '''angulo_nuevo = ...
comprueba(angulo_nuevo, 21)''', ['''angulo_nuevo = 20 + 500 * 0.002'''],
    "Dónde estarás = dónde estás + velocidad × tiempo.",
    "Avanza 500 × 0,002 = 1 grado. Acabas de hacer a mano lo que MuJoCo hace 500 veces por segundo."), md('''
¿Coincide nuestra cuenta con MuJoCo solo en los seis pasos de la tabla? Comprobemos mil.
'''), code('comprobar_la_regla(1000)'), md('''
Coinciden todos. Ya sabes con exactitud qué hace MuJoCo con la posición: esa suma, 500 veces por segundo, para cada una de las 16 articulaciones.
'''), md('''
## 6. Por qué pasos tan pequeños

Si pasos más grandes significan menos cuentas, ¿por qué no usarlos de 50 milésimas?

Imagina que cruzas una habitación con los ojos cerrados y los abres un momento de vez en cuando para corregir el rumbo. Si los abres cada medio paso, llegas bien. Si los abres cada diez, te comes la mesa: entre mirada y mirada caminas convencido de que nada ha cambiado.

El simulador hace lo mismo. Durante un paso supone que **la velocidad no cambia**. Con un paso corto apenas se equivoca. Con uno largo, el dedo pasa de largo antes de que nadie se dé cuenta; el motor corrige con un tirón más fuerte, vuelve a pasarse, y cada corrección empeora la anterior.

La celda repite el mismo movimiento de un segundo con distintos tamaños de paso.
'''), code('probar_pasos([1, 2, 5, 10, 20, 30, 50])'), md('''
Fíjate en el orden de los resultados:

- Con 1 y 2 milésimas el punto más alto es casi idéntico. Partir más el tiempo ya no aporta gran cosa.
- Con 5, 10 y 20 el dedo sigue llegando, pero cada vez se pasa más. Ese exceso **no es física, es error de cálculo**, y a simple vista no se nota.
- Con 30 y 50 la simulación se rompe: los números crecen sin control. En el oficio se dice que «explota» o que es *inestable*. Los avisos `WARNING` que puedan salir son MuJoCo diciendo eso mismo; aquí los provocamos a propósito.

El caso peligroso es el del medio. Una simulación rota se descubre enseguida. Una que funciona con un error pequeño enseña a la mano un mundo que no existe, y **una mano que aprende en un mundo equivocado aprende mal**. Un buen profesor de robots comprueba esto antes de entrenar nada.

Dos milésimas es el tamaño que trae MuJoCo de serie, y en esta prueba es un buen equilibrio: casi tan exacto como 1 y con la mitad de cuentas.
'''), md('''
## 7. Y la cámara, ¿qué hace?

Hasta aquí, todo era física. Pero en P0.1 había un cuarto elemento que no aparece en la fórmula: la cámara. ¿Dónde encaja?

### 7.1. La cámara mira, pero no toca

Hacer una foto es **leer el estado**, no cambiarlo. El fotógrafo coge los ángulos de ahora, calcula cómo se vería la mano desde donde está la cámara y devuelve una imagen. No empuja ningún dedo. Para comprobarlo, la celda hace el mismo movimiento dos veces: una sin hacer ninguna foto y otra haciendo una foto en cada uno de los 500 pasos.
'''), code('mirar_no_empuja()'), md('''
El ángulo final es idéntico hasta la duodécima cifra decimal. Mirar no cambia el mundo.

Esto, que en el simulador es exacto, en la vida real es casi siempre verdad: mirar tu mano no la mueve. Pero no siempre lo es para los robots. Un robot real que mueve la cabeza para mirar mejor sí cambia lo que pasa. Eso llegará mucho más adelante; de momento, la cámara está quieta y solo observa.

### 7.2. Una segunda fórmula: lo que se ve

Como la cámara no cambia el estado, pero depende de él, los ingenieros la escriben aparte:

$$o_t = g(s_t)$$

| Símbolo | Se lee | Qué es | En nuestra mano |
|---|---|---|---|
| $o_t$ | «o sub te» | Lo que se observa en el paso $t$. Del inglés *observation* | la foto de ahora |
| $g(\\ )$ | «ge de…» | La regla de la cámara: cómo se ve un estado desde donde está el ojo | el fotógrafo de MuJoCo |
| $s_t$ | «ese sub te» | El estado de ahora, el mismo de la otra fórmula | ángulos y velocidades |

Con las dos fórmulas juntas ya se ve el problema entero que tendrá que resolver la mano:

```text
                 a_t (orden)
                    │
   s_t ─────────► f ─────────► s_t+1          ← el mundo: la física
    │                            │
    ▼                            ▼
    g                            g             ← el ojo: la cámara
    │                            │
    ▼                            ▼
   o_t (foto)                  o_t+1 (foto)   ← lo que la mano ve
```

La mano, cuando aprenda, **solo verá la fila de abajo**: fotos. No le daremos la fila del medio, el estado de verdad, salvo para comprobar si acierta. Tendrá que descubrir, mirando fotos, qué pasa en el mundo cuando ella da una orden. Eso es aprender sobre uno mismo viéndose.

### 7.3. Cuántos números tiene una foto

El estado de la mano son 32 números: 16 ángulos y 16 velocidades. ¿Y una foto?
'''), code('contar_numeros()'), md('''
Cada píxel tiene tres números, uno de rojo, uno de verde y uno de azul, y con 172 800 píxeles salen **518 400 números por foto**. Son unas 16 200 veces más números que el estado.

Podría parecer que la foto da muchísima más información, pero no es exactamente así. La mayoría de esos números son suelo azul que no cambia nunca. Los que sí importan, los de los dedos, no dicen «59 grados» en ningún sitio: dicen «aquí hay rojo». La información sobre el ángulo está **dentro** de la foto, pero escondida y repartida entre miles de píxeles.

Por eso la visión por ordenador es difícil, y por eso es el centro del curso: **la mano tendrá que aprender a resumir 518 400 números en los pocos que le importan**: dónde está cada dedo y, más adelante, dónde está cada objeto. En P0.1 ya has visto el primer resumen, el más sencillo posible: buscar los píxeles de un color y quedarse con su centro, que son solo 2 números.

### 7.4. Ver cuesta mucho más que moverse

Calcular la física de un paso y hacer una foto son trabajos muy distintos para el ordenador. La celda los cronometra.
'''), code('cuanto_cuesta_ver()'), md('''
Una foto cuesta tanto como varios cientos de pasos de física. En la Raspberry del curso salen entre 350 y 500, según lo ocupada que esté en ese momento, y en tu ordenador puede salir otra cifra, porque depende de su tarjeta gráfica. Como 500 pasos son un segundo de la vida de la mano, hacer una sola foto cuesta tanto como simular entre medio segundo y un segundo entero.

Esto tiene consecuencias prácticas que verás durante todo el curso:

- Por eso el vídeo hace una foto cada 20 pasos y no en todos: con una foto por paso, el vídeo tardaría 20 veces más.
- Por eso las fotos son pequeñas, de 480 × 360. Una foto el doble de ancha y el doble de alta tiene 4 veces más píxeles y tarda bastante más.
- Por eso, cuando la mano aprenda mirando, el entrenamiento irá mucho más despacio que cuando aprenda solo con sus sensores, y algunas partes del curso necesitarán una tarjeta gráfica potente, en Colab.

> **Para recordar:** la cámara observa sin cambiar el mundo. Da muchos números, pero escondidos. Y es cara: ver cuesta mucho más que moverse.
'''), md('''
## 8. El tiempo de la mano no es tu tiempo

El tiempo del simulador es un número que se suma: 0,002, 0,004, 0,006… No está atado a ningún reloj. Si el ordenador es rápido, la mano puede vivir un minuto en menos de un segundo.
'''), code('cronometrar(30000)'), md('''
La mano ha vivido un minuto entero, con sus 30 000 pasos, en una pequeña parte de ese tiempo. Tu cifra puede cambiar de un día a otro y de un ordenador a otro. Aquí no hay fotos: con una foto en cada paso, el minuto tardaría muchísimo más, como acabas de ver.

**Por qué importa tanto para aprender.** Un bebé necesita meses de mover los brazos para controlarlos. Una mano que aprende también necesita muchísima práctica, y un robot real tardaría meses y se desgastaría. En el simulador esa infancia se puede acelerar, repetir y volver a empezar sin romper nada. Es la razón de que el curso empiece aquí y no comprando un robot.
'''), md('''
## 9. Mismo principio, mismo final

La regla no tiene dados dentro. Con el mismo estado inicial y las mismas órdenes, en el mismo ordenador y con la misma versión, sale el mismo resultado hasta el último decimal. Y como la cámara es otra regla, $g$, también sin dados, la foto también sale idéntica.
'''), code('repetir()'), md('''
A eso se le llama ser **determinista**. Es muy útil: si mañana la mano hace algo raro, podrás repetirlo exactamente igual y mirarlo despacio, foto a foto, algo imposible con un robot real.

Cuando una mano aprenda, añadiremos azar a propósito, para que explore como un bebé. Lo pondremos nosotros y sabremos dónde está.
'''), md('''
## 10. Lo que un simulador no es

- **No es la realidad.** Es una regla escrita por personas, con pesos y rozamientos aproximados. Un dedo de verdad tiene cables, holguras y motores que se calientan.
- **Su cámara no es una cámara real.** Aquí no hay ruido, ni desenfoque, ni reflejos molestos, ni cambios de luz. Una cámara de verdad añade todo eso, y llevar lo aprendido con fotos perfectas a fotos reales es uno de los grandes retos del final del curso.
- **No entiende nada.** Hace sumas y multiplicaciones muy deprisa. No sabe qué es un dedo.
- **No es la mente del robot.** El simulador es el *mundo* en el que vive la mano: su suelo, su peso, su cuerpo. La cámara es su *ojo*. La mente será una red neuronal aparte, que mirará las fotos y decidirá las órdenes. En P0.1 viste su primer esbozo: una regla con unos pocos números, sacada de 20 intentos.

Separar **mundo**, **ojo** y **mente** evita muchas confusiones. En las fórmulas, el mundo es $f$, el ojo es $g$, y la mente será quien mire $o_t$ y elija $a_t$.
'''), md('''
## 11. Por dentro: el código

Los bloques A a F de la celda del taller son los de P0.1 y están explicados allí, en su apartado 10. Aquí va el G. **Es de consulta: hoy puedes saltártelo.** `for`, `if` y `def` se enseñan en los temas 0.2 y 0.3.

| Línea | Qué hace |
|---|---|
| `def empezar(orden)` y sus tres líneas | Vuelve a la postura inicial, manda la orden al índice y, con `mj_forward`, coloca las piezas en su sitio sin que pase el tiempo |
| `def velocidad_real()` y su línea | Lee la velocidad del nudillo del índice y la pasa a grados por segundo |

**`folioscopio`**

| Línea | Qué hace |
|---|---|
| `fotos = [marcar(foto(), ["indice"])]` | El álbum empieza con una foto, con la cruz sobre la yema roja |
| `for n in [1, 2, 3, 4, 5]:` | Repite cinco veces |
| `mujoco.mj_step(..., nstep=10)` | Avanza 10 pasos |
| las dos líneas `append` | Añaden la foto y su letrero |
| `mediapy.show_images(...)` | Enseña las fotos en tres columnas |

**`tabla_de_pasos` y `comprobar_la_regla`**

| Línea | Qué hace |
|---|---|
| `for n in range(1, cuantos + 1):` | Cuenta de 1 hasta `cuantos` |
| `antes = angulo_real("indice")` | Apunta el ángulo antes del paso |
| `mujoco.mj_step(modelo, datos)` | Da **un** paso: aplica la regla $f$ una vez |
| `avance = velocidad_real() * 0.002` | Velocidad por tiempo. El asterisco es el signo de multiplicar y los decimales llevan punto |
| `print(f"...")` | Escribe la fila. Los `>12` y parecidos solo alinean las columnas |
| `peor = max(peor, abs(...))` | Se queda con la mayor diferencia: la que había o la de este paso |

**`probar_pasos`**

| Línea | Qué hace |
|---|---|
| `modelo.opt.timestep = milesimas / 1000` | Cambia el tamaño del paso. La barra es dividir |
| `for n in range(round(1000 / milesimas)):` | Da los pasos que caben en un segundo |
| `roto = ...` | La da por rota si MuJoCo ha avisado de números imposibles o el dedo ha pasado de 180 grados, algo que su bisagra no permite |
| `modelo.opt.timestep = 0.002` | Deja el paso como estaba |

**La cámara: `mirar_no_empuja`, `contar_numeros`, `cuanto_cuesta_ver`**

| Línea | Qué hace |
|---|---|
| `foto()` dentro del bucle | Hace una foto en cada paso y no la guarda: solo importa si cambia algo |
| `alto, ancho, colores = imagen.shape` | `shape` es la forma de la foto: cuántas filas, cuántas columnas y cuántos números por píxel. Cada uno va a su caja |
| `un_paso = (... - inicio) / 2000` | Tiempo de 2000 pasos, dividido entre 2000: lo que tarda uno |
| `una_foto = (... - inicio) / 50` | Lo mismo con 50 fotos |
| `round(una_foto / un_paso)` | Cuántos pasos caben en el tiempo de una foto |

**`cronometrar` y `repetir`**

| Línea | Qué hace |
|---|---|
| `inicio = time.perf_counter()` | Mira el reloj |
| `reloj = time.perf_counter() - inicio` | Lo mira otra vez y resta |
| `vivido = pasos * 0.002` | Tiempo que ha pasado para la mano |
| `primera == segunda` | Pregunta si son iguales. Con dos signos `=` se pregunta; con uno se guarda |
| `np.array_equal(foto_primera, foto_segunda)` | Compara las dos fotos número a número: los 518 400 |
'''), md('''
## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Paso | Cada trocito de tiempo que calcula el simulador: 0,002 segundos |
| Estado | Todo lo que hay que saber ahora para calcular lo siguiente: ángulos y velocidades |
| Regla ($f$) | Cómo pasa el mundo de un estado al siguiente. La pone MuJoCo |
| Inestable | Simulación que se rompe porque los números crecen sin control |
| Observación ($o_t$) | Lo que ve la cámara: una foto |
| Regla de la cámara ($g$) | Cómo se ve un estado desde donde está el ojo |
| Determinista | Que con lo mismo de partida da siempre exactamente lo mismo |

**Has terminado el tema 0.1.** Antes de pasar al siguiente, un día de descanso ayuda a que todo se asiente.

**Sigue en P0.2**: guardar posturas enteras de la mano, de los 16 motores a la vez, y descubrir que la mano puede reconocer su postura con solo mirarse.
''')]

terminar([(AQUI, "P0.1_ver_moverse_la_mano.ipynb", P, "HITO 0.1 SUPERADO"),
          (AQUI, "C0.1_que_es_un_simulador.ipynb", C, "")], sys.argv)
