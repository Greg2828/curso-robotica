"""El cuaderno P0.4: tres programas rotos, y el primer diario de la mano. Lo monta generar_cuadernos.py."""
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Las órdenes que vas a usar ---
import json
NOMBRES_BONITOS = {"indice": "índice", "corazon": "corazón", "anular": "anular", "pulgar": "pulgar"}
dedos = ["indice", "corazon", "anular", "pulgar"]
abierta = [0] * 16
puno = [90, 0, 80, 50] * 3 + [10, 80, 40, 40]
victoria = [0, -15, 0, 0,   0, 15, 0, 0,   90, 0, 80, 50,   10, 80, 40, 40]
os.makedirs("guardado", exist_ok=True)

def foto_de(postura):
    mujoco.mj_resetData(modelo, datos)
    mandar(postura)
    mujoco.mj_step(modelo, datos, nstep=1000)
    return foto()

def poner_cruz(imagen, punto):
    copia = imagen.copy()
    if punto is not None:
        c, f = punto
        copia[max(f - 1, 0):f + 2, max(c - 14, 0):c + 15] = 255
        copia[max(f - 14, 0):f + 15, max(c - 1, 0):c + 2] = 255
    return copia

def demostracion():
    fotos = []
    for postura in [abierta, puno]:
        imagen = foto_de(postura)
        rojo, verde, azul = imagen[:, :, 0], imagen[:, :, 1], imagen[:, :, 2]
        filas, columnas = np.nonzero((verde > 100) & (rojo * 2 < verde) & (azul * 2 < verde))
        fotos.append(poner_cruz(imagen, buscar_yema(imagen, "corazon")))
        fotos.append(poner_cruz(imagen, [round(float(columnas.mean())), round(float(filas.mean()))]))
    titulos = ["abierta, buscador sano", "abierta, buscador roto", "puño, buscador sano", "puño, buscador roto"]
    mediapy.show_images(fotos, titles=titulos, width=360, columns=2)

def respuesta_de(funcion, dato):
    try:
        return funcion(dato)
    except Exception as error:
        return "un error: " + type(error).__name__

print("Taller listo. Hay tres programas rotos esperándote.")
'''

ROTA_1 = '''def yema_mas_alta(postura):
    imagen = foto_de(posturas)
    mejor_fila = 360
    mejor_dedo = None
    for dedo in dedos:
        punto = buscar_yema(imagen, dedo)
        if punto["fila"] < mejor_fila:
            mejor_fila = punto[1]
            mejor_dedo = dedo
    return mejor_dedo
'''

CUERPO_2 = '''(postura):
    mujoco.mj_resetData(modelo, datos)
    for i in range(15):
        datos.ctrl[i] = postura[i]
    mujoco.mj_step(modelo, datos, nstep=1000)
    return sensores()
'''

CUERPO_3 = '''(imagen):
    suma_columnas = 0
    suma_filas = 0
    cuantos = 0
    for fila in range(360):
        for columna in range(480):
            pixel = imagen[fila, columna]
            if es_verde(pixel[0], pixel[1], pixel[2]):
                suma_columnas = suma_columnas + columna
                suma_filas = suma_filas + fila
                cuantos = cuantos + 1
    if cuantos < 5:
        return None
    return [round(suma_filas / cuantos), round(suma_columnas / cuantos)]
'''

P = [md('''
# P0.4 · Tres programas rotos, y el primer diario de la mano

**Etapa 0, el taller. Cuaderno de práctica.** Va después de Py0.4, donde aprendiste a leer un error.

## Qué vas a hacer hoy

Hoy no escribes programas nuevos: **arreglas programas rotos**. Los he roto yo, a propósito, con los fallos que más se repiten en robótica. Son tres pacientes, y cada uno avisa de una manera:

| Paciente | Qué le pasa | Cómo avisa |
|---|---|---|
| **1.** Dice qué yema está más alta | Se para a medio camino | **Grita**: sale un error en rojo |
| **2.** Pone la mano en una postura | La mano se mueve, pero mal | **Calla**: no avisa de nada |
| **3.** Busca la yema verde en la foto | La mano confunde su propia piel con la yema | **Susurra**: un aviso que no para el programa |

Los que gritan son los fáciles. Los otros dos son los que cuestan tardes enteras a los profesionales, y hoy aprenderás el método para cazarlos.

Después, la mano escribirá su **primer diario**: qué hizo y cómo se vio, guardado en un archivo que sigue ahí aunque apagues el ordenador.

Hay cinco «✏ Tu turno»: tres reparaciones y dos del diario. El hito pone a prueba tus arreglos con posturas nuevas.

Calcula unas dos horas. El final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("Sale un error largo en rojo. ¿Por dónde empiezas a leer?", "Por la última línea: dice qué ha pasado. Después, la flecha `---->`, que dice dónde."),
    ("¿Qué devuelve `buscar_yema` cuando la yema está escondida?", "`None`, es decir, nada."),
    ("¿En qué unidad espera MuJoCo los ángulos?", "En radianes. Un radián son unos 57,3 grados."),
]), md('''
## 1. Preparar el taller

El de siempre, con las posturas `abierta`, `puno` y `victoria` ya guardadas. Espera a leer «Taller listo».
'''), code(TALLER + DIECISEIS + CORRECTOR + EXTRA, True), md('''
## 2. Ver el resultado

Antes de arreglar nada, mira lo que hace un programa roto. La celda pregunta a dos buscadores dónde está la yema **verde**, la del corazón. Son casi iguales: al segundo le falta una sola palabra. La cruz blanca es su respuesta.
'''), code('demostracion()'), md('''
**Qué acabas de ver.** A la izquierda, el buscador sano: con la mano abierta pone la cruz en la yema verde, y en el puño no pone ninguna, porque la yema está escondida.

A la derecha, el roto. Con la mano abierta señala el arranque de los dedos, lejos de la yema. Y en el puño **«ve» un dedo que no se ve**. Una mano que se fiara de él creería tener el dedo donde no está. Y lo peor: **no ha salido ningún error**.

Es la avería del paciente 3. Al final de este cuaderno lo habrás curado tú.
'''), md('''
## 3. El método: como un médico

Un médico no receta nada más verte. Primero mira, pregunta y prueba. Con un programa se hace igual:

| Paso | El médico | Tú |
|---|---|---|
| **1. Síntoma** | «¿Qué le duele?» | ¿Qué hace, y qué tendría que hacer? Con un caso del que **ya sabes la respuesta** |
| **2. Mirar por dentro** | Una radiografía | Un `print` a mitad de camino, una tabla o un dibujo |
| **3. Sospecha** | «Creo que es esto» | «Si fuera esto, entonces debería pasar aquello». Y lo compruebas |
| **4. Un solo cambio** | Un tratamiento cada vez | Cambias **una cosa**, y vuelves a mirar |

El paso que casi todo el mundo se salta es el 3. Si cambias cosas al azar hasta que funcione, no sabrás qué lo curó, y volverá.

> **Para recordar:** síntoma, mirar por dentro, sospecha, un solo cambio.
'''), md('''
## 4. Paciente 1: el que grita

### 4.1. Qué tendría que hacer

`yema_mas_alta(postura)` pone la mano en esa postura, la mira y dice **qué yema se ve más arriba en la foto**. Recuerda: arriba son las filas pequeñas.

Primero, un caso del que sepamos la respuesta. Con la mano abierta, estas son las filas:
'''), code('''imagen = foto_de(abierta)
for dedo in dedos:
    print(dedo, buscar_yema(imagen, dedo))'''), md('''
El segundo número de cada pareja es la fila. La más pequeña es la del pulgar, así que con la mano abierta tiene que decir `"pulgar"`.

### 4.2. ⚠️ El programa, tal como llega

Usa la idea de Py0.3 para quedarse con lo menor: una caja que recuerda la mejor fila vista hasta ahora. Ejecútalo:
'''), code(ROTA_1 + '''
print(yema_mas_alta(abierta))''', falla=True), md('''
Léelo como en Py0.4:

1. **Última línea:** `NameError: name 'posturas' is not defined`. Hay un nombre que Python no conoce.
2. **La flecha de abajo del todo** señala `imagen = foto_de(posturas)`. Ahí se ha parado.
3. **La flecha de arriba** señala `print(yema_mas_alta(abierta))`: desde ahí lo llamaste tú.

¿Existe una caja `posturas`? No. Mira la línea del `def`: el parámetro se llama `postura`, en singular. Una letra.
'''), *turno('''
Arréglalo. Aquí tienes otra copia, con tres pruebas debajo. Cambia **una cosa**, ejecuta y lee lo que sale. Te aviso: detrás de ese error hay otros dos, porque Python solo enseña uno cada vez.
''', ROTA_1 + '''
comprueba(yema_mas_alta(abierta), "pulgar")
comprueba(yema_mas_alta([90, 0, 0, 0] + [0] * 12), "indice")
comprueba(yema_mas_alta(puno), "pulgar")''', {
    '    imagen = foto_de(posturas)': '    imagen = foto_de(postura)',
    '        if punto["fila"] < mejor_fila:': '        if punto is not None and punto[1] < mejor_fila:'},
    '''Segundo error: `punto` es una **lista**, `[columna, fila]`, no un diccionario. ¿En qué posición está la fila?

Tercer error: solo sale con el puño. ¿Qué vale `punto` cuando una yema no se ve? Pregúntalo antes de usarlo, con `is not None` y un `and`.''',
    '''1. `posturas` → `postura`: un nombre mal escrito.
2. `punto["fila"]` → `punto[1]`: a una lista se le pide una posición, no un nombre.
3. `punto is not None and …`: en el puño, dos yemas no se ven y `punto` es `None`. Python mira primero la pregunta de la izquierda y, si es falsa, ya no hace la otra.

También vale poner un `if punto is not None:` y, dentro, el otro `if`.''', falla=True, titulo="Curar al paciente 1"), md('''
### 4.3. Lo que enseña este paciente

El tercer error no salió con la mano abierta ni con el índice doblado: esas pruebas dieron ✔. **Salió con el puño, el caso raro.** Un programa que funciona en dos casos no está terminado; está probado en dos casos.

En robótica, el caso raro casi siempre es el mismo: **la cámara no ve lo que buscabas**. Acuérdate de probarlo siempre.

> **Para recordar:** un error que grita se lee de abajo arriba. Y al arreglarlo, prueba también con un caso raro.
'''), md('''
## 5. Paciente 2: el que calla

### 5.1. El síntoma

`poner_mano_rota(postura)` pone la mano en una postura y devuelve lo que marcan sus 16 sensores. La probamos con la victoria: el índice y el corazón estirados y separados, y los demás dedos doblados.
'''), code('def poner_mano_rota' + CUERPO_2 + '''
medido = poner_mano_rota(victoria)
foto_rota = foto()
mediapy.show_images([foto_de(victoria), foto_rota], titles=["lo que se pide", "lo que hace"], width=360)'''), md('''
La mano se ha movido, así que parece que funciona. Pero compara las dos fotos: los dos dedos se han abierto como un compás y el pulgar se ha metido hacia dentro. Python no ha dicho nada, porque para él **no hay ningún error**: ha hecho exactamente lo que ponía.

### 5.2. Mirar por dentro

Una foto dice que algo va mal, pero no qué. Hacen falta números: motor a motor, lo que se pidió, lo que marca el sensor y hasta dónde puede girar.
'''), code('''def comparar(postura, medido):
    print(f"{'motor':>16} | {'orden':>5} | {'sensor':>6} | puede girar")
    for i in range(16):
        aviso = ""
        if abs(medido[i] - postura[i]) >= MARGEN:
            aviso = "  ← mal"
        print(f"{NOMBRES[i]:>16} | {postura[i]:>5} | {round(medido[i]):>6} | de {round(MINIMOS[i])} a {round(MAXIMOS[i])}{aviso}")

comparar(victoria, medido)'''), md('''
Antes de seguir leyendo, mira la tabla y contesta: **¿qué tienen en común los motores que están bien?** ¿Y en qué se ha quedado el «índice lado»?

<details>
<summary>Lo que se ve en la tabla</summary>

- Están bien **los que tenían orden 0**. Todos los demás están mal.
- El «índice lado» ha ido a −60, que es su mínimo. El «corazón lado», a 60, que es su máximo. Y la «pulgar base» está en 120, también su máximo. Es decir: **han girado hasta su tope**.
- Los demás también iban hacia su tope, pero por el camino unas piezas han chocado con otras y se han empujado: por eso acaban en ángulos raros, antes del tope o incluso más allá.

</details>

### 5.3. La sospecha

¿Qué error respeta los ceros y manda todo lo demás hasta el tope? Uno que **multiplica** por algo grande: cero por lo que sea sigue siendo cero.

En C0.2 viste un caso así: una orden en grados leída como **radianes**. Si fuera eso, el −15 del «índice lado» sería, en grados:
'''), code('print(round(float(np.degrees(-15))), "grados")'), md('''
Más de dos vueltas enteras. El motor solo admite hasta −60, así que se queda en −60: es justo lo que dice la tabla. **La sospecha cuadra con lo que se ve.** Ahora sí merece la pena tocar el programa.
'''), *turno('''
Corrige la línea que da la orden al motor: `np.radians(...)` convierte grados en radianes. Ejecuta y **lee la tabla de debajo antes de tocar nada más**: ¿ha quedado alguno mal?
''', 'def poner_mano' + CUERPO_2 + '''
medido = poner_mano(victoria)
comparar(victoria, medido)
comprueba(peor_diferencia(victoria)[0] < MARGEN, True)''', {
    '    for i in range(15):': '    for i in range(16):',
    '        datos.ctrl[i] = postura[i]': '        datos.ctrl[i] = np.radians(postura[i])'},
    "Después del primer arreglo queda un solo motor mal, el último de la tabla, y su sensor marca casi 0: como si nadie le hubiera dado la orden. ¿Cuántas vueltas da el bucle? ¿Qué posición tiene el último motor?",
    '''`datos.ctrl` es el sitio donde MuJoCo recibe las 16 órdenes. Había **dos** fallos:

1. Faltaba pasar a radianes.
2. `range(15)` da los números del 0 al 14, y el último motor es el 15. Con la mano entera descontrolada no se notaba; al curar el primero, ha salido a la luz.

Si hubieras cambiado cinco cosas a la vez, no sabrías cuál era cuál.''', titulo="Curar al paciente 2"), md('''
### 5.4. Lo que enseña este paciente

- **Que se mueva no significa que esté bien.** Lo has visto comparando con lo que se pidió, motor a motor.
- **Un fallo puede tapar a otro.** Que quede algo mal después de un arreglo no quiere decir que el arreglo sea malo.
- **Olvidar el último** es tan común que tiene nombre en inglés: *off by one*, «equivocarse por uno».

En una mano de verdad, el primer fallo habría lanzado los dedos contra sus topes con toda la fuerza. Por eso, antes de mandar nada a un robot real se prueba en el simulador.

> **Para recordar:** si nada avisa, compara lo pedido con lo medido, uno por uno, y busca qué tienen en común los que fallan.
'''), md('''
## 6. Paciente 3: el que susurra

Este es el de visión, el del apartado 2. Es tu buscador de P0.3, solo para la yema verde. La regla del color va aparte, en `es_verde`.

### 6.1. El síntoma

La respuesta correcta la sabemos, porque la da el buscador del curso:
'''), code('''def es_verde(rojo, verde, azul):
    return verde > 100 and rojo * 2 < verde and azul * 2 < verde

def buscar_corazon_roto''' + CUERPO_3 + '''
foto_abierta = foto_de(abierta)
print("El roto dice:       ", buscar_corazon_roto(foto_abierta))
print("El del curso dice:  ", buscar_yema(foto_abierta, "corazon"))'''), md('''
Los números no se parecen. Y quizá te ha salido un recuadro rojizo con las palabras `RuntimeWarning: overflow encountered in scalar multiply`. No es un error: es un **aviso**.

| | Error | Aviso (*warning*) |
|---|---|---|
| ¿Para el programa? | Sí | No, sigue adelante |
| ¿Hay resultado? | No | Sí, pero puede estar mal |
| Qué hacer | Leerlo y arreglarlo | **Leerlo igual.** Aquí está la pista |

*Overflow* significa «desbordarse», y *multiply*, «multiplicar»: una multiplicación se ha desbordado. Un aviso sale una vez y luego calla, aunque pase miles de veces, así que es muy fácil no hacerle caso.

### 6.2. Mirar por dentro: ¿qué píxeles le gustan?

Con un programa que mira fotos, la mejor radiografía es otra foto. Vamos a pintar de blanco **todos los píxeles que la regla acepta como verdes**:
'''), code('''copia = foto_abierta.copy()
cuantos = 0
for fila in range(360):
    for columna in range(480):
        pixel = foto_abierta[fila, columna]
        if es_verde(pixel[0], pixel[1], pixel[2]):
            copia[fila, columna] = [255, 255, 255]
            cuantos = cuantos + 1
print("Píxeles aceptados:", cuantos)
mediapy.show_image(copia, width=480)'''), md('''
**Ahí está el problema, a la vista.** La yema verde está en blanco, como debe ser. Pero también la palma, los dedos, un trozo del pulgar y hasta las rayas del suelo. Más de diez mil píxeles, cuando la yema tiene unos mil cuatrocientos.

El buscador confunde **la piel de la mano con la pegatina verde**, y la cruz sale en el medio de todo eso.

### 6.3. La sospecha

La piel es gris azulada. ¿Por qué pasa la regla del verde? Cojamos **un solo píxel** de la palma y hagamos la cuenta a mano:
'''), code('''pixel = foto_abierta[150, 280]
print("Rojo, verde y azul:", pixel)
print("rojo * 2, tal como lo hace el programa:", pixel[0] * 2)
print("rojo * 2, con un entero normal:        ", int(pixel[0]) * 2)'''), md('''
¡El doble de rojo sale **menor** que el rojo! Es la trampa del cuentakilómetros de C0.2: los números de una foto solo llegan hasta 255, y al pasarse vuelven a empezar desde 0. El programa pregunta «¿el doble de rojo es menor que el verde?», y con ese número equivocado la respuesta es que sí.

`int(...)` lo arregla, porque convierte el número en un entero normal, sin ese límite. En tu buscador de P0.3 estaba puesto. Aquí falta.
'''), *turno('''
Pon los `int(...)` que faltan y ejecuta. Mira bien el resultado: ¿puede haber una yema en la fila que dice? La foto tiene 360 filas.
''', 'def buscar_corazon' + CUERPO_3 + '''
print("Con la mano abierta:")
comprueba(buscar_corazon(foto_abierta), buscar_yema(foto_abierta, "corazon"))
print("Con el puño, la yema está escondida:", buscar_corazon(foto_de(puno)))''', {
    '            if es_verde(pixel[0], pixel[1], pixel[2]):': '            if es_verde(int(pixel[0]), int(pixel[1]), int(pixel[2])):',
    '    return [round(suma_filas / cuantos), round(suma_columnas / cuantos)]': '    return [round(suma_columnas / cuantos), round(suma_filas / cuantos)]'},
    "Hay que poner tres `int(...)`, uno por color. Después verás que salen los dos números correctos, pero **en otro orden**. En este curso, un punto de la foto es `[columna, fila]`.",
    '''Otra vez había dos fallos, y el segundo solo se ve al curar el primero:

1. Faltaban los `int(...)`, y las cuentas se desbordaban.
2. Devolvía `[fila, columna]` en lugar de `[columna, fila]`. Una «fila» mayor que 359 no existe en esta foto: **un resultado imposible es una pista estupenda**.''', titulo="Curar al paciente 3"), md('''
Con el puño tiene que decir `None`: ya no ve dedos donde no los hay. La cruz, otra vez en su sitio:
'''), code('''mediapy.show_image(poner_cruz(foto_abierta, buscar_corazon(foto_abierta)), width=480)'''), md('''
### 6.4. Lo que enseña este paciente

**Una mano que ve mal no sabe que ve mal.** El buscador roto contestaba siempre, con dos números muy razonables, y desde dentro no había manera de notarlo. Hizo falta alguien que supiera la respuesta y comparase.

Las redes neuronales tienen el mismo problema: siempre contestan, también cuando se equivocan. Por eso todos los hitos del curso comparan con una medida independiente, y por eso aprenderás a mirar **en qué píxeles se fija** una red, que es la misma radiografía que acabas de hacer.

> **Para recordar:** con fotos, dibuja lo que el programa cree ver. Y lee los avisos, aunque el programa siga.
'''), md('''
## 7. Guardar el trabajo

### 7.1. La pizarra y el cuaderno

Todo lo que metes en cajas vive en la **memoria** del ordenador. La memoria es una pizarra: rápida y cómoda, pero al reiniciar el kernel o apagar se borra entera. Un **archivo** es un cuaderno de papel: más lento, pero sigue ahí mañana.

### 7.2. Guardar datos

Vamos a guardar dos posturas en un archivo. Se usa `json`, una herramienta que viene con Python y que escribe listas y diccionarios en forma de texto:
'''), code('''mis_posturas = {"victoria": victoria, "puno": puno}

with open("guardado/mis_posturas.json", "w") as archivo:
    json.dump(mis_posturas, archivo)

print("Guardado:", os.listdir("guardado"))'''), md('''
| Trozo | Qué hace |
|---|---|
| `open("guardado/mis_posturas.json", "w")` | Abre un archivo con ese nombre, dentro de la carpeta `guardado`. La `"w"` es de *write*, «escribir» |
| `with ... as archivo:` | Lo llama `archivo` mientras dure lo sangrado, y al terminar **lo cierra solo** |
| `json.dump(datos, archivo)` | Escribe los datos en el archivo. *Dump* es «volcar» |
| `os.listdir("guardado")` | La lista de lo que hay en esa carpeta |

⚠️ **Cuidado con la `"w"`:** si ya había un archivo con ese nombre, lo borra y escribe uno nuevo, sin preguntar.

La carpeta `guardado` está junto a este cuaderno. Ábrela y mira el archivo: es texto normal. (Si trabajas en Colab, los archivos se borran al cerrar la sesión: descárgalos desde el panel de la izquierda.)

### 7.3. Volver a leerlos

Sin la `"w"`, `open` abre el archivo para leer. `json.load` («cargar») hace el camino contrario:
'''), code('''with open("guardado/mis_posturas.json") as archivo:
    recuperadas = json.load(archivo)

print(recuperadas["victoria"])
print("¿Es igual que lo que guardé?", recuperadas == mis_posturas)'''), md('''
### ⚠️ Si el archivo no existe
'''), code('''with open("guardado/mis_postura.json") as archivo:
    recuperadas = json.load(archivo)''', falla=True), md('''
`FileNotFoundError`: «no encuentro ese archivo». Casi siempre es una errata en el nombre, como aquí, o que lo buscas en otra carpeta.

### 7.4. Guardar una foto

`mediapy` guarda una foto con `write_image` y la lee con `read_image`. Hay dos formatos muy conocidos, y para una mano que mide **no da igual cuál**:
'''), code('''mediapy.write_image("guardado/abierta.png", foto_abierta)
mediapy.write_image("guardado/abierta.jpg", foto_abierta, fmt="jpeg")

for nombre in ["abierta.png", "abierta.jpg"]:
    leida = mediapy.read_image("guardado/" + nombre)
    print(nombre, "| ocupa", os.path.getsize("guardado/" + nombre), "bytes",
          "| ¿idéntica?", np.array_equal(leida, foto_abierta),
          "| yema roja en", buscar_yema(leida, "indice"),
          "| píxeles rojos:", int(es_del_color(leida, "indice").sum()))
print("Antes de guardar: yema roja en", buscar_yema(foto_abierta, "indice"),
      "| píxeles rojos:", int(es_del_color(foto_abierta, "indice").sum()))'''), md('''
El **PNG** devuelve la foto exacta, píxel a píxel. El **JPG** ocupa casi cuatro veces menos, pero para conseguirlo **cambia un poco los colores**: a la vista no se nota, y sin embargo hay menos píxeles que cuentan como rojos.

Regla del curso: **PNG para medir, JPG para enseñar**.

> **Para recordar:** la memoria se borra; los archivos se quedan. `json.dump` guarda, `json.load` recupera, y las fotos que vayas a medir, en PNG.
'''), md('''
## 8. Lo que ve la mano: su primer diario

Ahora, lo importante. Hasta hoy, cada vez que la mano se movía y se miraba, esa experiencia se perdía. Va a empezar a **apuntarla**.

El plan: cerrar la mano poco a poco, en 11 pasos, de abierta (0) a puño (100). En cada paso apunta dos cosas:

- **Qué sintió:** los 16 sensores.
- **Qué vio:** dónde estaba cada yema en la foto, o `None` si no la veía.

Cada página del diario es un diccionario, y el diario entero, una lista de páginas:

```text
diario = [ {"cerrada": 0,   "sensores": [16 números], "yemas": {"indice": [columna, fila], ...}},
           {"cerrada": 10,  "sensores": [16 números], "yemas": {...}},
           ...
           {"cerrada": 100, "sensores": [16 números], "yemas": {...}} ]
```
'''), *turno('''
Faltan dos trozos: lo que ve la cámara de cada dedo, y añadir la página al diario.
''', '''diario = []
for cerrada in range(0, 101, 10):
    postura = [round(angulo * cerrada / 100) for angulo in puno]
    imagen = foto_de(postura)
    sentido = [round(angulo, 1) for angulo in sensores()]
    yemas = {}
    for dedo in dedos:
        yemas[dedo] = ...            # dónde ve la cámara este dedo en la imagen
    ...                              # añade a diario un diccionario con "cerrada", "sensores" y "yemas"

comprueba(len(diario), 11)
comprueba([pagina["yemas"]["pulgar"] for pagina in diario][-1:], [buscar_yema(imagen, "pulgar")])''', [
    '''        yemas[dedo] = buscar_yema(imagen, dedo)''',
    '''    diario.append({"cerrada": cerrada, "sensores": sentido, "yemas": yemas})'''],
    "El primero es la orden del curso que busca una yema: necesita la foto y el dedo. El segundo es un `append`; dentro, un diccionario con tres parejas, y la lista de los sensores está en la caja `sentido`.",
    "`range(0, 101, 10)` va de 0 a 100 de 10 en 10. `angulo * cerrada / 100` es la parte del camino hasta el puño: con 50, la mitad de cada ángulo. El segundo corrector mira solo la última página.", titulo="Escribir el diario"), md('''
Ahora hay que guardarlo, y poder leerlo otro día. Es lo del apartado 7, metido en dos funciones que te servirán siempre.
'''), *turno('''
Completa las dos funciones. A cada una le falta una línea.
''', '''def guardar(nombre, cosa):
    with open("guardado/" + nombre, "w") as archivo:
        ...

def leer(nombre):
    with open("guardado/" + nombre) as archivo:
        ...

guardar("diario.json", diario)
if os.path.getsize("guardado/diario.json") > 0:
    recordado = leer("diario.json")
    comprueba(recordado == diario, True)
else:
    print("✏ Todavía no: el archivo está vacío")''', [
    '''        json.dump(cosa, archivo)''', '''        return json.load(archivo)'''],
    "La primera vuelca `cosa` en el archivo. La segunda tiene que **devolver** lo que carga.",
    "Sin el `return`, `leer` leería el archivo y no se lo daría a nadie. `os.path.getsize` dice cuántos bytes ocupa un archivo; si es 0, no se ha escrito nada.", titulo="Guardar y recordar"), md('''
### 8.1. Preguntar al diario

La mano ya no necesita moverse para contestar preguntas sobre lo que vivió: le basta con **leer**. Esta celda usa solo el archivo:
'''), code('''print("cerrada | orden índice | sensor índice | yema del índice | yema del corazón")
for pagina in leer("diario.json") or []:
    orden = round(90 * pagina["cerrada"] / 100)
    print(f"{pagina['cerrada']:>6}% | {orden:>12} | {con_coma(pagina['sensores'][0]):>13} | {str(pagina['yemas']['indice']):>15} | {pagina['yemas']['corazon']}")'''), md('''
Compara las tres maneras de saber dónde está el índice, como siempre:

- **La orden** es lo que se pidió. **El sensor** llega casi igual: se queda a un grado y medio como mucho.
- **La cámara** cuenta otra cosa. La fila va bajando de 284 a unos 80, y al final **vuelve a crecer**: el dedo ya se está enroscando hacia la palma. Fíjate en que hay filas parecidas con la mano medio cerrada y con el puño. **Con la fila sola, la mano no podría saber en cuál de las dos está.** Con la columna también, sí.
- **Lo que no ve:** en el último paso, la yema del corazón es `None`. Está ahí, el sensor la nota, pero la cámara no.

(`or []` significa «y si no hay nada, una lista vacía»: evita un error si aún no has completado `leer`.)

> **Para recordar:** un diario une lo que se hizo con lo que se vio. Guardado en un archivo, sirve para siempre.
'''), md('''
## 9. Dónde está el aprendizaje

**En ti.** Lo que has hecho hoy con cada paciente es lo mismo que hacía la mano en P0.1 para acertar una fila: **predecir** lo que debía salir, **comparar** con lo que salía y **corregir** una cosa. Aprender a programar y aprender a mover un dedo se parecen más de lo que parece.

**Y en el diario.** Una red neuronal aprende de un archivo como el tuyo: miles de páginas con «hice esto y me vi así». El de hoy tiene 11 y lo has escrito en un momento. En la etapa 2 la mano llenará uno de verdad, y en la etapa 3 aprenderá de él.

**Dónde falla la comparación con un bebé.** Un bebé no guarda copias exactas de lo que ha visto: recuerda a trozos, olvida mucho y cada vez que recuerda lo reconstruye un poco. El diario de la mano no pierde ni un decimal. A cambio, no sabe qué página es importante: para ella, todas valen lo mismo.
'''), md('''
## 10. Hito 0.4

**Tus tres programas arreglados funcionan con posturas que no han visto, y el diario se recuerda desde el archivo.**

No hay nada que rellenar: el hito usa **tus** funciones, `yema_mas_alta`, `poner_mano`, `buscar_corazon` y `leer`. La celda comprueba, con cuatro posturas nuevas:

1. `yema_mas_alta` dice el dedo correcto.
2. `poner_mano` deja los 16 motores a menos de 3 grados de su orden.
3. `buscar_corazon` da lo mismo que el buscador del curso, con 2 píxeles de margen, y `None` cuando la yema no se ve.
4. El diario leído del archivo tiene 11 páginas, y al repetir la del 50 % la cámara vuelve a ver lo mismo que pone.
'''), code('''nuevas = {"garra": [0, 0, 60, 60] * 3 + [0, 0, 40, 40],
          "cuernos": [0, -10, 0, 0,   90, 0, 80, 50,   0, 10, 0, 0,   10, 80, 40, 40],
          "puño con el pulgar fuera": [90, 0, 80, 50] * 3 + [0, 0, 0, 0],
          "índice doblado": [80, 0, 40, 20] + [0] * 12}
fallos = 0

for nombre in nuevas:
    postura = nuevas[nombre]
    imagen = foto_de(postura)
    filas = {}
    for dedo in dedos:
        if buscar_yema(imagen, dedo) is not None:
            filas[dedo] = buscar_yema(imagen, dedo)[1]
    correcto = min(filas, key=filas.get)

    dicho = respuesta_de(yema_mas_alta, postura)
    if dicho != correcto:
        print(nombre, "| paciente 1: dice", dicho, "y es", correcto)
        fallos = fallos + 1

    respuesta_de(poner_mano, postura)
    peor, donde = peor_diferencia(postura)
    if peor >= MARGEN:
        print(nombre, "| paciente 2:", NOMBRES[donde], "se queda a", con_coma(peor), "grados")
        fallos = fallos + 1

    visto = respuesta_de(buscar_corazon, imagen)
    del_curso = buscar_yema(imagen, "corazon")
    if del_curso is None or type(visto) != list:
        bien = visto == del_curso
    else:
        bien = abs(visto[0] - del_curso[0]) < 2 and abs(visto[1] - del_curso[1]) < 2
    if not bien:
        print(nombre, "| paciente 3: dice", visto, "y es", del_curso)
        fallos = fallos + 1
    print(nombre, "| revisada. La más alta:", correcto, "| corazón:", del_curso)

recordado = respuesta_de(leer, "diario.json")
if type(recordado) != list or len(recordado) != 11:
    print("Diario: no se ha podido recordar entero")
    fallos = fallos + 1
else:
    imagen = foto_de([round(angulo * 50 / 100) for angulo in puno])
    for dedo in dedos:
        if recordado[5]["yemas"][dedo] != buscar_yema(imagen, dedo):
            print("Diario: la página del 50 % no coincide en el", NOMBRES_BONITOS[dedo])
            fallos = fallos + 1
    print("Diario: 11 páginas recordadas, y la del 50 % revisada")

print()
if fallos == 0:
    print("HITO 0.4 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas nuevas de esta celda:

| Línea | Qué hace |
|---|---|
| `min(filas, key=filas.get)` | De un diccionario, la **clave** que tiene el valor más pequeño: el dedo con la fila más baja en número, el más alto en la foto |
| `respuesta_de(funcion, dato)` | Llama a tu función con ese dato. Si da un error, en lugar de pararse devuelve su nombre. Está en el taller |
| `recordado[5]["yemas"][dedo]` | La página de la posición 5, que es la del 50 %; de ella, las yemas, y de las yemas, ese dedo |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `import json` | Abre la herramienta que escribe y lee datos en archivos. Viene con Python |
| `os.makedirs("guardado", exist_ok=True)` | Crea la carpeta `guardado`. Con `exist_ok=True`, si ya existe no protesta |
| `foto_de(postura)` | La de P0.3: postura inicial, orden, 2 segundos de espera y foto |
| `poner_cruz(imagen, punto)` | Dibuja una cruz blanca en ese punto de una copia de la foto. Si el punto es `None`, la deja igual |
| `demostracion()` | El apartado 2. Lleva dentro el buscador roto, escrito con tablas en lugar de con bucles |
| `respuesta_de(funcion, dato)` | Usa `try` («intenta») y `except` («y si falla…»): prueba a llamar a la función y, si da un error, devuelve su nombre en lugar de pararse |

`try` y `except` son útiles, pero tienen peligro: esconden errores. Un programa que se traga sus errores es un paciente 2 hecho a propósito. Por eso el curso los usa muy poco.
'''), md('''
## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| `TypeError: list indices must be integers or slices, not str` | Pides a una lista una posición con un texto. Es el segundo error del paciente 1 |
| `TypeError: 'NoneType' object is not subscriptable` | Una yema no se ve, y pides su fila igualmente. Es el tercero |
| `NameError: name 'comparar' is not defined` | No has ejecutado la celda del apartado 5.2, que crea esa orden |
| `NameError: name 'buscar_corazon' is not defined` | Falta ejecutar tu reparación del paciente 3 |
| `FileNotFoundError` | El nombre del archivo no está bien escrito, o aún no lo has guardado |
| `JSONDecodeError` | El archivo está vacío o a medias. Vuelve a guardarlo |
| `TypeError: Object of type ... is not JSON serializable` | `json` solo sabe guardar números normales, textos, listas y diccionarios. Convierte los de NumPy con `int(...)` o `float(...)` |
| Has arreglado una función y sigue fallando | ¿Has vuelto a ejecutar la celda después de cambiarla? |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Depurar (*debug*) | Buscar y quitar los fallos de un programa |
| Síntoma | Lo que se ve mal. No siempre está donde está la causa |
| Fallo silencioso | El que da un resultado malo sin avisar |
| Aviso (*warning*) | Un mensaje que no para el programa. Se lee igual |
| Desbordarse (*overflow*) | Pasarse del número más grande que cabe, y volver a empezar |
| Memoria | Donde viven las cajas. Se borra al reiniciar |
| Archivo | Datos guardados en el disco. Se quedan |
| JSON | Una forma de escribir listas y diccionarios como texto en un archivo |
| PNG y JPG | Dos formatos de foto: uno exacto, y otro más pequeño que cambia un poco los colores |

**Sigue en C0.4**, el cuaderno de ciencia: de dónde sale el 255 que ha engañado al paciente 3, cómo se mide una distancia en una foto, y cómo puede saber la mano a qué distancia tiene un dedo contando sus píxeles.
''')]
