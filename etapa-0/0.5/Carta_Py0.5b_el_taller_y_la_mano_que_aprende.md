# Carta del cuaderno Py0.5b

## El día que abriste la caja

*Para leer antes de abrir `Py0.5b_el_taller_y_la_mano_que_aprende.ipynb`. Es la última carta de la etapa 0. Va después de la de C0.5.*

---

Querido nieto:

El primer día pulsaste ▶ en una celda larguísima que se llamaba «Preparar el taller». Te dije que no la leyeras. Eran 190 líneas de jeroglíficos, y la mano se movió, y a los dos nos pareció bien no preguntar.

Hoy la abrimos.

No vas a aprender ninguna pieza nueva, y esa es la gracia. Vas a pasar por esas 190 líneas y en cada una vas a poder decir: «esto lo sé». Es la sensación de volver de mayor a la casa donde veraneabas y descubrir que la puerta enorme era una puerta normal.

Y después viene lo que llevo quince cartas esperando. En P0.1 viste a la mano practicar veinte veces y acertar filas que nadie le había enseñado. Estaba escondido dentro del taller. **Hoy ese trozo no está. Lo escribes tú.**

El cuaderno son **cinco ratos**. La carta, también. No la leas de un tirón, que es muy larga: un rato de carta, un rato de cuaderno, y a otra cosa.

> **Lo que necesitas de antes**
>
> Todo lo de la etapa, y no hace falta que lo repases: irá saliendo. Tres cosas para calentar:
>
> **Una máscara** es la cartulina con agujeros: qué píxeles dicen que sí.
>
> **Una semilla** es el número de la baraja: la misma, y salen las mismas cartas.
>
> **El punto** quiere decir «de dentro de»: en `datos.ctrl`, lo que se llama `ctrl` dentro de `datos`.

---

# Primer rato

## Parte 1 · El muro

Sabes leer frases en Python. Un programa largo no es una frase: es una ciudad. Y te sueltan en el centro, sin plano.

Lo que hace casi todo el mundo es empezar por la primera línea y seguir. Aguanta hasta la treinta. Luego los ojos resbalan, la cabeza se va, y uno concluye que no vale para esto.

Nadie lee así. Tampoco quien se dedica a ello. Cuando llegas a una ciudad nueva no recorres todas las calles en orden alfabético. Miras el plano. Ves dónde está el río. Preguntas qué barrio es cada uno. Y al final te metes en **la calle que te interesa**.

> Vas a pasar mucho más tiempo leyendo código de otros que escribiendo el tuyo. El de las bibliotecas, el de los ejemplos, el que te escriba un asistente como el que ha hecho este curso. **Quien sabe leer puede comprobar. Quien no, solo puede confiar.**

---

## Parte 2 · El plano de la ciudad

### 2.1 · De lejos a cerca

Cinco pasadas, cada una más cerca que la anterior:

1. **El esqueleto.** Lee solo lo que está pegado a la izquierda: los comentarios `# ---`, los `def`, las cajas en MAYÚSCULAS. Un minuto. Ya sabes qué barrios hay.
2. **Qué entra y qué sale** de cada función: sus paréntesis y su `return`. Sin mirar dentro. Es leer los letreros de las tiendas.
3. **Quién llama a quién.** Empieza por las que no llaman a nadie. Son los ladrillos.
4. **Las líneas**, pero solo de la función que te interesa. Las largas, de dentro hacia fuera.
5. **Pruébala** con un caso fácil. Lo que no se entiende leyendo se entiende viéndolo funcionar.

### 2.2 · Los barrios

El taller tiene siete bloques y dieciséis funciones. Así están apiladas:

```text
 LO QUE USAS TÚ      saludar · presentar_mano · mover · mirar_de_cerca
                     donde_ve_cada_yema · tres_formas · seguir_con_la_camara
                        ▲            ▲             ▲
 EN MEDIO            dejar_pasar   marcar        buscar_yema
                        ▲            ▲             ▲
 LOS LADRILLOS       foto · ordenar · angulo_real · con_coma · lupa · es_del_color
```

Cada piso se apoya en los de debajo. `mover`, la orden que más has usado, llama a cinco: `dejar_pasar`, `ordenar`, `buscar_yema`, `con_coma` y `angulo_real`. Y `buscar_yema` se apoya en `es_del_color`.

Fíjate en lo que **no** hay: una función gigantesca que lo haga todo. Hay dieciséis pequeñas que se fían unas de otras. El secreto de los programas enormes es que no hay nada enorme dentro.

*(El «Tu turno 1» pregunta qué pasa con `marcar` si cambias una regla de color en `es_del_color`. Ve subiendo pisos con el dedo. Los cambios en un ladrillo suben por toda la casa, para bien y para mal.)*

Ahora los bloques: **A**, traer las herramientas. **B**, abrirlas. **C**, construir la mano. **D**, colocar el ojo. **E**, las órdenes básicas. **F**, ver. **G**, las órdenes que usas.

---

## Parte 3 · Traer y abrir las herramientas

### 3.1 · Bloque A: el camión de reparto

Son líneas con un `!` delante: órdenes para el ordenador, no para Python. La primera instala dos bibliotecas, y la desmontamos entera en la carta de Py0.4. Las otras dos traen **los planos de la mano**.

Hay una colección pública de robots, *MuJoCo Menagerie*, «la casa de fieras», que mantiene Google DeepMind. Está nuestra mano LEAP y hay muchísimos más. El programa que va a buscarla se llama **Git**. Sirve para guardar y compartir versiones de un trabajo, y en el tema 5.8 lo usarás para el tuyo.

| Trozo | Qué dice |
|---|---|
| `test -d menagerie` | ¿Hay ya una carpeta que se llame así? |
| <code>&#124;&#124;</code> | «Y si no…»: lo de la derecha solo se hace si lo de la izquierda ha fallado. Así se descarga una sola vez |
| `git clone … menagerie` | Trae una copia de la colección a esa carpeta |
| `--filter=blob:none --sparse` | Pero solo lo imprescindible, que es enorme |
| `2>/dev/null` | Los avisos, a la papelera |
| `&&` | «Y después…»: solo si lo anterior ha ido bien |
| `git sparse-checkout set leap_hand` | De todos los robots, quédate con la carpeta de esta mano |
| `git checkout -q 0b8773ab…` | Exactamente **esta** edición de los planos. Ese número larguísimo es como el de la edición de un libro |

`||` y `&&` son el «o» y el «y» perezosos de Python, en el idioma del terminal. El primero: «si ya está, no hagas más». El segundo: «si ha ido bien, sigue».

Y fíjate en la obsesión: bibliotecas en versión exacta, planos en edición exacta. Para que dentro de cinco años, en otro ordenador, salga **lo mismo**.

### 3.2 · Bloque B: abrir las cajas

Son `import`, menos una línea:

```python
os.environ["MUJOCO_GL"] = "egl"
```

`os.environ` es el listín de ajustes del ordenador. Aquí le decimos a MuJoCo que dibuje con **EGL**, una manera de dibujar en tres dimensiones **sin pantalla**. Tiene que ir *antes* de `import mujoco`, porque MuJoCo lee ese ajuste al despertarse. Después ya no vuelve a mirar.

---

## Parte 4 · Los planos y la foto

### 4.1 · Dos objetos

Aquí nace la mano, en dos líneas. Y son **dos** cosas, no una:

```python
modelo = mujoco.MjModel.from_xml_path("menagerie/leap_hand/scene_right.xml")
datos = mujoco.MjData(modelo)
```

Piensa en una casa. Están los **planos**: dónde va cada pared, de qué material, cuánto pesa el tejado. Y está **cómo está la casa ahora mismo**: qué ventanas hay abiertas, qué luces encendidas, qué hora marca el reloj del pasillo.

| | Guarda | ¿Cambia al moverse? |
|---|---|---|
| `modelo` | Cómo **es** la mano: piezas, pesos, colores, motores | No |
| `datos` | Cómo **está** ahora: ángulos, velocidades, órdenes, reloj | A cada paso |

Abrir una ventana es tocar los `datos`. Tirar un tabique es tocar el `modelo`. Mover la mano, siempre, es lo primero.

El archivo que se lee, `scene_right.xml`, es un texto con etiquetas que describe la mano derecha y el suelo. En el tema 1.1 escribirás uno tú: un mundo con un cubo.

### 4.2 · Las pegatinas

La chapa de la mano, que venía negra, se pinta de un gris azulado para que se vea bien. Después, dos listines, `COLORES` y `YEMAS`, y un bucle:

```python
for dedo in YEMAS:
    modelo.geom(YEMAS[dedo]).matid = -1
    modelo.geom(YEMAS[dedo]).rgba = COLORES[dedo] + [1]
```

Si te parece abstracto, haz lo que hago yo: **la primera vuelta, a mano**. Cambia cada caja por lo que tiene dentro.

```text
 dedo                    →  "indice"
 YEMAS[dedo]             →  "if_tip"
 modelo.geom("if_tip")   →  la pieza de la yema del índice
 COLORES[dedo] + [1]     →  [1.0, 0.05, 0.05] + [1]  →  [1.0, 0.05, 0.05, 1]
```

Y las dos líneas se quedan en: «a la yema del índice, quítale el material que trae (`-1` es «ninguno») y píntala de rojo opaco». Las otras tres vueltas son iguales, con otro dedo. Con la primera vuelta hecha, un bucle ya no tiene misterio.

El cuaderno mira después dentro de los dos objetos: 16 motores, 89 piezas, pasos de 0,002 segundos, y el reloj a cero.

> **Dónde volverá a salir.** En el tema 3.9 le cambiarás en secreto un dato del `modelo` a un dedo, y la mano tendrá que notarlo y averiguar cuál. En el 6.3 se cambiarán pesos y roces en cada intento, para que lo aprendido no dependa de que el mundo sea exactamente uno.

---

## Parte 5 · Un ojo

La mano existe, y nadie la mira. Hacen falta dos cosas, como en una boda: **quien hace las fotos** y **el sitio desde donde las hace**.

El `fotografo` es un *Renderer*, un dibujante de tres dimensiones. Trabaja en 360 filas por 480 columnas. Le apagamos dos interruptores, las sombras y los reflejos: dibuja más deprisa, y los colores de las pegatinas salen más parejos.

La `camara` es una ficha con cuatro casillas:

| Casilla | Vale | Qué es |
|---|---|---|
| `lookat` | `[-0.03, -0.03, 0.12]` | El punto **al que mira**, en metros: el centro de la mano |
| `distance` | 0,42 | A qué distancia de él está el ojo |
| `azimuth` | 160 | Desde qué lado. Camina alrededor de una mesa sin dejar de mirar el jarrón: eso es cambiar el acimut |
| `elevation` | −35 | Desde qué altura. Negativo es mirar desde arriba, como desde un balcón |

```text
              ojo ●
                    ╲   42 cm
          35 grados   ╲
        ───────────────► ● el jarrón: la mano
```

Esos números se eligieron probando muchos, hasta que se vieron bien las cuatro yemas.

Y piensa en esto: **la mano no sabe dónde está su propio ojo**. Lo hemos puesto nosotros. Sabe que ve la yema en el píxel (336, 284), y no tiene ni idea de en qué sitio del mundo está ese píxel. Es la gran pregunta de los temas 2.4 y 7.5.

> **Fin del primer rato.** Haz los apartados 1 a 5 del cuaderno.

---

# Segundo rato

## Parte 6 · Los tres verbos

Todo robot que ha existido y que existirá hace tres cosas: **actúa**, **se siente** y **ve**. En nuestro taller son tres funciones de una o dos líneas. Las demás son adornos.

Primero, tres ajustes en mayúsculas. `MOTORES`, el listín que traduce «índice» a su nombre técnico, `if_mcp`: *index finger*, y *mcp*, el nudillo. `TOPES`, hasta dónde se deja doblar a cada dedo: 90, y 75 el pulgar. Y `PASOS_POR_FOTO = 20`: 20 pasos de 2 milésimas son 0,04 segundos, así que salen 25 fotos por segundo.

### 6.1 · `con_coma`: buenos modales

Convierte 59.1234 en «59,1», a la española. Tiene tres líneas con miga:

- `f"{numero:.{decimales}f}"`. **Llaves dentro de llaves.** Las de fuera son el hueco del formulario. Las de dentro dicen cuántos decimales, que también está en una caja. Primero se rellena lo de dentro y queda `.1f`; después, lo de fuera.
- `if float(texto) == 0`. Un −0,04 redondeado a un decimal daría «−0,0», que es una tontería. Si el resultado es cero, se escribe un cero limpio.
- `texto.replace(".", ",")`. El punto por la coma.

*(El «Tu turno 2»: ¿qué entrega exactamente `con_coma(2.5, 2)`? Siempre dos decimales, haga falta o no. Y acuérdate de que es un texto.)*

### 6.2 · `foto`: ver

```python
def foto():
    fotografo.update_scene(datos, camara)
    return fotografo.render()
```

«Fotógrafo, mira: la mano está **así**, y tú estás **aquí**. Dispara». Entrega una tabla de 360 × 480 × 3.

En la prueba sale `mj_forward`, que se confunde con `mj_step`. La diferencia es preciosa. `mj_step` deja pasar el tiempo. `mj_forward` **no**: solo calcula dónde está cada pieza ahora mismo. Hace falta porque `datos` acaba de nacer y todavía nadie ha hecho esa cuenta.

El cuaderno mueve luego la cámara alrededor de la mano, con acimuts de 160, 100 y 40. La misma mano, sin moverse, y tres fotos que no se parecen en nada. Por eso el ojo de este curso se queda quieto hasta que la mano aprenda dónde lo tiene.

### 6.3 · `angulo_real`: sentir

```python
return float(np.degrees(datos.joint(MOTORES[dedo]).qpos[0]))
```

Es la línea más fea de todo el taller. Cebolla, de dentro hacia fuera:

| Capa | Queda |
|---|---|
| `MOTORES[dedo]` | `"if_mcp"`, el nombre técnico |
| `datos.joint(…)` | De cómo está la mano ahora, esa articulación |
| `.qpos` | De ella, su posición: su ángulo, en radianes |
| `[0]` | `qpos` es una tabla, aunque solo tenga un número. Lo sacas |
| `np.degrees(…)` | A grados |
| `float(…)` | Sin el abrigo de NumPy |

El cuaderno ejecuta las capas una por una y te enseña lo que hay en cada una. **Haz eso siempre que una línea se te atragante.** No es trampa ni es de principiantes. Es exactamente lo que hago yo.

### 6.4 · `ordenar`: actuar

```python
datos.actuator(MOTORES[dedo] + "_act").ctrl[0] = np.radians(angulo)
```

Los motores se llaman como su articulación, más `_act`, de *actuator*. De ese motor, su casilla `ctrl`, la orden. Y ahí se escribe el ángulo, en radianes.

Ahora la pregunta que lo aclara todo. Das la orden de 60 grados y, acto seguido, miras el sensor. ¿Qué marca?

**Cero.** Ordenar no mueve nada. Has pulsado el botón del ascensor. La luz se ha encendido, la orden está apuntada, y tú sigues en el portal.

### 6.5 · `dejar_pasar`: que corra el tiempo

```python
def dejar_pasar(segundos):
    fotos = []
    for _ in range(round(segundos * 25)):
        mujoco.mj_step(modelo, datos, nstep=PASOS_POR_FOTO)
        fotos.append(foto())
    return fotos
```

Es el tercer gesto de Py0.3, llenar un álbum. En cada vuelta, veinte pasos de física y un cromo.

`mujoco.mj_step` es **el corazón de todo**. Ahí dentro se calculan las fuerzas, los motores y los choques, y se actualizan los `datos`. Es la línea que pegaste en la nevera en C0.1: con cómo está el mundo y la orden que hay escrita, sale cómo estará el mundo.

Pasa un segundo, y el sensor marca 59,1. Ahora sí.

*(El «Tu turno 3» es la secuencia completa, con el pulgar a 45: volver al principio, ordenar, dejar pasar. Tres líneas, y la primera te la dan. Es el molde de todos los experimentos del curso.)*

> **Dónde volverá a salir.** Desde el tema 2.3, los motores tendrán retraso y el sensor, ruido, como en la vida. En el 2.5, ordenar, sentir y ver, miles de veces. En el 5.3, estos verbos cambian de nombre, *acción* y *observación*, y son la puerta del aprendizaje por refuerzo. En el 14.6 los dirás ante un motor de verdad.

> **Fin del segundo rato.** Haz el apartado 6 del cuaderno.

---

# Tercer rato

## Parte 7 · Lo que ve

Cuatro funciones, una cadena: **foto → máscara → centro → cruz**.

### 7.1 · `es_del_color`: la cartulina

Separa los tres colores en enteros normales, y según el dedo aplica una de las cuatro reglas. Las conoces todas: son las de tu `de_que_yema_es` de P0.3, con `&` en vez de `and`. Entrega una máscara. Cuatro `return`, y ningún `elif`: en cuanto uno contesta, se acabó. Y si no era ninguno de los tres primeros, el último no pregunta: es el pulgar.

El cuaderno te enseña cada pregunta por separado, con sus cartulinas. La primera deja pasar 19 590 píxeles, casi toda la mano. Las otras dos echan cada una a un impostor. Las tres juntas, 1510. En la carta de P0.5 tienes la foto de eso.

Un detalle que no quiero que se te escape: la regla pregunta por **proporciones**, «tres veces más que», y no por cantidades exactas. En la parte de la yema que está en sombra, los tres números bajan **a la vez**. `[192, 10, 10]` es mucho más oscuro que `[255, 19, 19]`, y sin embargo sigue siendo igual de rojo. *(Es el «Tu turno 4».)*

Y si quitas el `.astype(int)`, la yema pasa de 1510 píxeles a 14 575. Sin un aviso. **Quitar una línea y mirar qué se rompe** es la mejor manera de saber para qué estaba.

### 7.2 · `buscar_yema`: el centro

Filas y columnas de los que dicen sí. Si son menos de cinco, `None`: puede ser una mota. Si no, las dos medias, redondeadas. Le das una foto toda negra y contesta `None`. Sabe decir «no la veo», y eso vale mucho.

Pero también se la puede engañar. El cuaderno pinta de rojo la yema del **corazón** y le pregunta por la del índice:

![La mano con dos yemas rojas. La cruz del buscador cae entre las dos, sobre el suelo](imagenes/Py0.5b_dos_yemas_rojas.png)

La cruz cae **en el suelo**. Lo vimos con un cuadrado rojo en P0.3: la media de dos manchas cae donde no hay ninguna. Y lo dice con toda la seguridad del mundo, porque no tiene otra. La media es el centro de la yema solo si hay **una** mancha. Letra pequeña.

### 7.3 · `marcar`: la cruz

Copia la foto, busca cada yema y pinta dos rebanadas blancas: una tumbada, de 3 filas por 29 columnas, y otra de pie, de 29 por 3.

```python
copia[max(f - 1, 0):f + 2, max(c - 14, 0):c + 15] = 255
```

¿Por qué `f + 2` y no `f + 1`? Porque el último no entra: de `f − 1` a `f + 1` son tres filas, y hay que pedir hasta `f + 2`. ¿Y `max(…, 0)`? El suelo, por si la yema está pegada al borde.

Mira dónde está el `return`: a la altura del `for`, no dentro. Se entrega cuando están pintadas **todas** las cruces. Un escalón más a la derecha, y pintaría solo la primera.

*(El «Tu turno 5» es sacar la fila de lo que devuelve `buscar_yema`. Los corchetes pueden ir detrás de los paréntesis de una llamada: primero se cocina, y del plato que sale, coges una cosa.)*

### 7.4 · `lupa`: de cerca

Recorta un cuadrado de 16 × 16 píxeles, repite cada fila y cada columna 20 veces, y dibuja una rejilla:

```python
grande[::aumento, :] = 30
```

`::aumento` es una rebanada con dos huecos y un número al final. `[desde:hasta:saltando]`. No dices desde dónde ni hasta dónde, así que es todo el pan; pero de veinte en veinte. Una fila de cada veinte, casi negra. Y otra línea igual para las columnas.

Dentro de un píxel no hay nada más que ver. Un color, tres números. Ahí se acaba la foto.

---

## Parte 8 · Las órdenes que usas

Aquí están los pisos de arriba. Ya no hay ideas nuevas: solo se combinan ladrillos. Te doy de cada una lo que tiene de particular.

**`saludar`.** Dobla los dedos uno tras otro y los vuelve a estirar en orden contrario. Va pegando trozos de película: `fotos = fotos + dejar_pasar(0.4)`. ¿Cuánto dura el vídeo? 0,4 quieta; cuatro veces 0,4 doblando; cuatro veces 0,3 estirando. Echa la cuenta antes de ejecutar: el reloj marcará 3,3 o cerca, porque las fotos son enteras y se redondea.

**`presentar_mano`.** La foto con los nombres. Las flechas no están puestas a ojo: el programa **encuentra** cada yema y dibuja la flecha hasta ella. Lo que sí está a ojo es cuánto apartar cada letrero, en el listín `sitio_del_letrero`: columnas y filas. *(El «Tu turno 6» es poner un letrero por encima de su yema. En una foto, subir es bajar de fila. Y si no ves ningún cambio, es que has cambiado la ficha y no la has vuelto a archivar: escribir no es ejecutar.)*

**`mover`.** La que más has usado. Léela por su **forma**, que es la de cualquier orden seria a un robot:

```text
  1. LA PUERTA     ¿conozco ese dedo?  ¿vale ese ángulo?   → si no, avisa y return
  2. LA ACCIÓN     principio, quieta 0,4 s, orden, 2 s de vídeo
  3. EL PARTE      lo que pediste, lo que siente, lo que ve
```

Primero comprueba. Después actúa. Al final informa. La primera línea limpia lo que escribes, minúsculas, espacios y tildes, y por eso entiende `" Pulgar"`. `fotos[-1]` es la última foto del vídeo.

**`mirar_de_cerca`.** Enseña con lupa el borde de la yema roja. Tiene un rebuscado: `np.nonzero(…[:, c])[0]`. De la máscara, solo la columna que pasa por el centro. Como una columna tiene una sola dirección, `nonzero` devuelve una sola lista, metida en un paquete; el `[0]` abre el paquete. La fila mayor de esas es el borde de abajo.

**`donde_ve_cada_yema`.** Un bucle y una f-string con los formatos `:>8` y `:3d`, que alinean la tabla. Ya la lees sola.

**`tres_formas`.** Un experimento completo por vuelta: ordenar, esperar, sentir, ver. De aquí salieron 284, 205, 115 y 61, los cuatro números que llevas usando desde Py0.2. Un detalle: dentro de una f-string con comillas dobles, los textos van con comillas simples, `'indice'`, o Python creería que ahí acaba la frase.

**`seguir_con_la_camara`.** Tres listas que se llenan a la vez, 125 vueltas de 4 pasos, y dos gráficas compartiendo el tiempo. El dedo sale disparado hasta 71 grados, rebota y se queda en 59,1. La cámara cuenta la misma historia al revés: sube hasta la fila 83 y se queda en la 115.

Y la última línea del taller, `print("Taller listo…")`. Va la última a propósito. Si la lees, es que todo lo anterior ha ido bien.

**Ya está.** Vuelve al plano de la Parte 2 y míralo otra vez. Hace un rato eran dieciséis nombres.

> **Fin del tercer rato.** Haz los apartados 7 y 8 del cuaderno.

---

# Cuarto rato

## Parte 9 · El primer hito, leído

El cuaderno te trae la celda del hito de P0.1. Léela en voz alta **antes** de mirar la explicación. Es un contador de fallos, un bucle, unas preguntas y un veredicto. Lo llevas viendo en todos los hitos.

Quiero que te fijes solo en una línea:

```python
for orden in [mi_angulo, 25, 50, 80]:
```

Tú elegiste **un** ángulo. El hito prueba el tuyo y **otros tres que no has elegido**. ¿Por qué? Porque si solo te examino de lo que tú propones, me dirás lo que sabes hacer. Un examen de verdad pregunta lo que no esperabas. Todos los robots del curso se examinarán así.

*(Rómpelo: pon 95. ¿Qué dirá `mover`, en su puerta? ¿Y el hito? Decídelo antes.)*

---

## Parte 10 · La mano aprende, y lo escribes tú

Baja el ritmo. Esto es a lo que hemos venido.

**La petición:** «pon la yema del índice en la fila 150 de tu foto». La mano no sabe qué ángulo hace falta. Puede dar órdenes, mirar y recordar. Nada más.

### 10.1 · Un experimento

`probar(orden)`: principio, orden, dos segundos, foto, y te entrega la fila. Cinco líneas que ya te sabes. Con 30 grados, la 205. Con 60, la 115. La 150 está en medio, pero eso lo sabes tú, no ella.

### 10.2 · A ciegas

Primera manera. Una baraja, la número 1. Veinte órdenes al azar entre 15 y 60 grados. Un podio para el mejor intento. Y una lista, `experiencia`, donde se apuntan **todos**, los buenos y los malos.

El primero sale a 31 filas de la meta. El segundo, a 29. El séptimo, a 14. El undécimo, a 4, y ahí se queda. Se queda con 48,9 grados.

No está mal. Tiene dos defectos.

*Depende de la suerte.* El cuaderno te invita a cambiar de baraja. Yo he probado ocho; ahora te enseño qué sale.

*No ha aprendido nada.* Pídele la fila 200. Tiene que empezar de cero, otros veinte intentos. Es alguien que se sabe **una** dirección de la ciudad.

### 10.3 · Mirar lo vivido

Los veinte intentos siguen en la lista. Dibújalos, la fila en horizontal y la orden en vertical:

![Veinte puntos casi en línea recta, con la recta que la mano ha aprendido y un rombo que marca el intento medio](imagenes/Py0.5b_la_experiencia.png)

No están desperdigados. **Están en fila.** Hay una regla escondida ahí dentro: por cada fila que sube la yema, el nudillo gira siempre más o menos lo mismo. Y eso, después de C0.5, tiene nombre: es una **pendiente**. La mano la va a averiguar corrigiéndose, con las seis líneas de Py0.3.

### 10.4 · Hablar de «más de lo normal»

Hay una novedad, y en el cuaderno pasa deprisa: todo se mide **respecto a la media**. ¿Por qué?

Una recta tiene dos mandos: la pendiente y la altura. El taxi: lo que cuesta cada kilómetro y lo que cuesta subirse. Aprender dos números a la vez es más lío que aprender uno. ¿Se puede quitar uno de en medio?

Sí, si se sabe **un punto por el que pasa** la recta. Y lo hay. El **intento medio**: la orden media de los veinte, 35,9 grados, y la fila media, 187,1. Es el rombo del dibujo. La mejor recta pasa siempre por ahí, por el centro de lo vivido. Así que clavamos la recta en ese punto con una chincheta, y ya solo queda **girarla** hasta que coincida con los demás. Un solo mando: `k`.

Por eso cambia la forma de hablar. En vez de «la fila 121», «66 filas **por encima de lo normal**». En vez de «57,8 grados», «22 **más de lo normal**». Como cuando dices de alguien que le saca una cabeza a la media, en vez de decir cuánto mide.

### 10.5 · Las líneas que aprenden

```python
subida = fila_media - fila
error = k * subida - (orden - orden_media)
k = k - 0.00002 * error * subida
```

Tres gestos. **Cuánto me aparté de lo normal** en ese intento. **Lo que predigo menos lo que fue.** Y **corregirme un poquito**, en contra del error y según mi parte de culpa.

Con lápiz, los tres primeros intentos:

| Intento | Subida | Predice | De verdad | Error | `k` queda en |
|---|---|---|---|---|---|
| 38,0 grados, fila 181 | 6,1 | 0 | +2,2 | −2,2 | 0,0003 |
| 57,8 grados, fila 121 | **66,1** | 0,02 | +22,0 | −21,9 | **0,0293** |
| 21,5 grados, fila 231 | −43,9 | −1,3 | −14,4 | +13,1 | 0,0407 |

Mira el primero y el segundo. El primero apenas ha movido `k`. El segundo la ha movido **cien veces más**. ¿Por qué? El primero estaba casi en lo normal: 6 filas de nada. El segundo se fue lejísimos. **Los intentos atrevidos enseñan más que los tímidos.** Guárdate esa frase, que ahora la romperemos.

Y mira el tercero. Se quedó corto en vez de largo, con subida negativa, y aun así `k` **sube**. Error positivo por subida negativa, negativo; y al restarlo, suma. Menos por menos. La cuenta sabe sola hacia dónde ir, venga el intento de donde venga.

*(¿Por qué el paso es diez veces más pequeño que en Py0.3? Porque aquí hay veinte correcciones por vuelta en lugar de tres, y las subidas son mayores. Cada corrección va multiplicada por ellas y pesa más.)*

Quince vueltas a los veinte apuntes. El error medio empieza en 7,42 grados y acaba en 0,19. La curva baja y se aplana: diagnóstico, **aprende**. Y `k` se queda en 0,3265. En C0.3, despejando, te salió 0,339. Por dos caminos, casi el mismo sitio.

### 10.6 · Usarlo

Ahora, al revés: de la fila que quiero a la orden que doy.

> orden = 35,9 + `k` × (187,1 − fila que quiero)

«Lo normal, más la pendiente por lo que me quiero apartar de lo normal». Con la 150: 187,1 − 150 son 37,1 filas de subida; por 0,3265, 12,1 grados más; 35,9 + 12,1 = **48,0**.

| Pide la fila | Orden | Se ve en | Fallo |
|---|---|---|---|
| 150 | 48,0 | 149 | 1 |
| 130 | 54,5 | 130 | 0 |
| 180 | 38,2 | 180 | 0 |
| 200 | 31,6 | 200 | 0 |
| 220 | 25,1 | 220 | 0 |

**A la primera.** Y las cuatro últimas no las había buscado nunca. Nadie se las ha enseñado. No están en su lista.

### 10.7 · Suerte o regla

Los veinte intentos eran los mismos en las dos maneras. Aquí están las ocho barajas que te prometí. Ocho manos que han vivido vidas distintas, veinte intentos cada una:

![Ocho parejas de barras. Quedarse con el mejor intento falla entre 0 y 9 filas según la semilla. Sacar una regla de los mismos veinte intentos falla siempre por una](imagenes/Py0.5b_suerte_o_regla.png)

La que se queda con el mejor intento falla por 0, 4, 0, 1, 9, 7, 6 y 7. A veces acierta de lleno. La que saca una regla falla por **1**. Siempre 1.

Sé justo con la primera: dos veces de ocho le gana. Si solo hubieras probado la baraja 0, habrías dicho que la regla es peor. Una cosa es acertar; otra, **acertar siempre**. Quien va a poner un robot en una fábrica sabe cuál de las dos se paga.

Y lo que las separa no es lo que han vivido. Es lo que han hecho con ello. Una guardó el mejor día. La otra **aprovechó también los malos**.

### 10.8 · Hasta dónde llega

El cuaderno le pide dos filas a las que nunca se acercó, la 75 y la 275. Falla por 11 y por 6. Lo he hecho con todas:

![El fallo según la fila que se le pide: casi cero en la zona practicada, entre las filas 121 y 246, y creciendo deprisa a los dos lados](imagenes/Py0.5b_hasta_donde_sabe.png)

La franja más clara es lo que ha practicado. Dentro, un fallo de una fila, como mucho. Al salir, por los dos lados, el fallo trepa. Y ella no se entera: contesta con el mismo aplomo.

> **Quien aprende solo es de fiar cerca de lo que ha vivido.** Este dibujo es la forma que tiene esa frase. Vale para esta mano, para las redes más grandes del mundo y para tu abuelo.

*(El «Tu turno 7» es la función que hace ese dibujo: cebolla de tres capas. La orden para esa fila, probarla, y a cuánto se ha quedado.)*

### 10.9 · Rómpelo conmigo

Una pregunta que no hace el cuaderno. Veinte intentos dan una buena regla. ¿Dan **cualquier** veinte?

He puesto a la mano a practicar veinte veces, igual que antes, pero siempre entre **44 y 46 grados**. Muy aplicada. Muy constante. Casi siempre lo mismo. Y las mismas quince vueltas para aprender. ¿Qué `k` saca? **0,005.** Nada. ¿Y qué contesta si le pides cosas?

| Le pides la fila | Da la orden | Falla por |
|---|---|---|
| 150 | 45,0 | 8 |
| 180 | 44,8 | 21 |
| 200 | 44,7 | 41 |
| 220 | 44,6 | **61** |

Le pidas lo que le pidas, contesta «cuarenta y cinco». Es lo único que ha hecho en su vida.

¿Por qué? Vuelve a la tabla de los tres intentos. Lo que enseña cada uno depende de cuánto se apartó de lo normal. Si todos se parecen, la subida es siempre casi cero, y cada corrección, casi nada. **No ha tenido veinte experiencias. Ha tenido una, veinte veces.**

Por eso los bebés no repiten un gesto perfecto. Agitan los brazos a lo loco. Y por eso el balbuceo del tema 2.5 será al azar, ancho y desordenado. El desorden no es falta de método. Es el método.

*(Con más vueltas y un paso cien veces mayor, algo saca, porque el simulador no tiene ruido. Con una mano de verdad, que tiembla, ese hilo se perdería.)*

### 10.10 · Qué has hecho, con sus nombres de verdad

| Lo que has escrito | Cómo se llama | Dónde vuelve |
|---|---|---|
| Probar al azar y apuntar lo que se ve | Balbuceo motor | 2.5, con 2000 posturas y 16 motores |
| Quedarse con el mejor intento | Búsqueda al azar | 5.1 |
| Un modelo con un número, y medir su error | Regresión | 3.2 |
| Corregir el número poco a poco | Descenso de gradiente | 3.3 |
| De lo que quiero ver a lo que tengo que hacer | Cinemática inversa | 3.7 |
| Fallar fuera de lo practicado | Extrapolar mal | 3.5 y 13.5 |

Seamos honrados. No es una red neuronal. Es una recta con un mando, un dedo y un motor. Pero **nadie le ha dicho a la mano cuántos grados hacen falta**. Lo ha averiguado moviéndose y mirándose. El resto del curso es este programa, cada vez más grande.

> **Fin del cuarto rato.** Haz los apartados 9 y 10 del cuaderno. Y luego levántate, vete a dar una vuelta y cuéntaselo a alguien.

---

# Quinto rato

## Parte 11 · Cinco para comprobar

Ya no hay nada nuevo. Son cinco funciones, y te doy solo por dónde cogerlas:

- **Doblar los cuatro dedos** (Tu turno 8). Un bucle sobre un listín recorre los nombres.
- **Contar píxeles de un color** (9). La cartulina, y sumar sus unos. En C0.4 aprendiste para qué sirve ese número.
- **¿Se ve o no se ve?** (10). `… is not None` ya es una pregunta, y su respuesta ya es `True` o `False`. No hace falta un `if` para entregarla.
- **¿Cuáles se ven?** (11). La cinta con inspector, y el inspector es la función que acabas de escribir.
- **Un gesto completo** (12). Dar varias órdenes, esperar, y contar cuántos dedos han llegado. El tropiezo está en el número de bucles. Si ordenas y esperas dentro del mismo, los dedos se mueven de uno en uno. Una orquesta no afina mientras toca: **primero todas las órdenes, después el tiempo, después el recuento.**

---

## Parte 12 · Examen de lectura

El cuaderno te pone delante once líneas sacadas, letra por letra, de los cuadernos que ya has hecho. Cuando los hiciste funcionaban sin que supieras cómo. Ahora tapas la respuesta, lees y dices en voz alta qué hacen.

No te las resuelvo. Te digo qué imagen buscar en la memoria si alguna se resiste:

| Línea | La imagen |
|---|---|
| 1. `[90, 0, 80, 50] * 3 + […]` | Una lista por tres se repite; con `+` se pega otra |
| 2. `rodaje.extend(…)` | Añadir varios cromos, no meter el sobre entero |
| 3. `datos.ctrl[i] = np.radians(…)` | El mismo número de cajón en dos muebles |
| 4. `[abs(…) for i in range(16)]` | La cinta. Empieza por el `for` |
| 5. `return peor, diferencias.index(peor)` | La bandeja con dos cosas |
| 6. `if i > 0 and …[i - 1]` | El primer poste no tiene anterior. Y el cartón de leche |
| 7. `round(min(max(…), …), 1)` | Suelo y techo |
| 8. `np.abs(una.astype(int) - otra…).mean()` | Cuánto se parecen dos fotos, sin cuentakilómetros |
| 9. `modelo.actuator(i).name.replace(…)` | Un pasillo, puerta a puerta |
| 10. `bien = tuyo is not None and …` | Primero si hay dato, después cómo es |
| 11. `reconocer(imagen, memoria, nombres)` | El podio, con fotos, guardando el dorsal |

Con ocho o más, vas de sobra. Con menos, no pasa nada: cada respuesta te dice a qué apartado volver. Para eso está.

---

## Parte 13 · Lo que te llevas

### 13.1 · Cuando te atasques

El cuaderno acaba con una chuleta de todo el Python de la etapa. No la copio aquí: imprímela, que está hecha para eso. Lo que sí quiero dejarte es lo que hacer cuando te pierdas, que vas a perderte:

1. ¿Hay rojo? **La última línea y la flecha.**
2. ¿No hay rojo y sale mal? **Un `print` en medio.** O cámara lenta.
3. ¿No entiendes una línea? **Cebolla**, y ejecuta cada capa.
4. ¿No entiendes un bucle? **La primera vuelta, en papel.**
5. ¿No entiendes un programa? **El plano**: el esqueleto, qué entra y qué sale, quién llama a quién.

### 13.2 · Adónde va cada pieza

| Pieza | Aquí ha sido… | Y será… |
|---|---|---|
| Cuentas y `abs` | La diferencia entre orden y sensor | El control de los motores (2.2), los errores de los modelos (3.2) |
| `x = x + cambio` | Contar, acumular | Simular paso a paso (1.2), aprender (3.3) |
| Textos y f-strings | Nombres y mensajes | Miles de archivos (2.5), órdenes con una frase (10.8) |
| `None` | «No veo la yema» | Un robot que sabe decir «no lo sé» |
| Listas | Un vídeo | Balbuceo (2.5), memoria (5.7), demostraciones (10.1) |
| Diccionarios | Traducir el nombre de un dedo | Los ajustes de cada experimento (5.8) |
| `if` | ¿Ha llegado? | Seguridad (14.3), coger y colocar (8.5) |
| `for` | Los cuatro dedos | Simular, entrenar, evaluar: todo |
| Quedarse con lo mejor | El intento 48,9 | Pulsar un botón a base de probar (5.1) |
| Funciones | `mover`, `foto` | Redes (3.4), políticas (5.5), recompensas (5.10) |
| Objetos | `modelo`, `datos`, `camara` | PyTorch (3.5), entornos (5.3) |
| NumPy | Máscaras | La geometría de la mano (2.4, 3.6), ver objetos (7.6) |
| Azar con semilla | Tus veinte intentos | Balbuceo (2.5), variar el mundo (6.3) |
| Gráficas | La curva de aprendizaje | Diagnosticar entrenamientos (3.11) |
| Buscar el color | Las yemas | Una red que ve sin reglas (3.8) |

### 13.3 · Ocho preguntas

Contesta de memoria. Al lado, en qué carta está.

- ¿Qué hace un `=`, y en qué orden? *(Py0.1)*
- ¿Qué diferencia hay entre `print` y `return`? *(P0.3 y Py0.3)*
- ¿Por qué `otra = lista` no es una copia? *(P0.2 y Py0.2)*
- ¿Cómo se lee una línea con muchos paréntesis? *(Py0.1)*
- ¿Qué es una máscara, y para qué sirve `&`? *(Py0.5a)*
- ¿Por qué `imagen[f, c]` va al revés que `[c, f]`? *(Py0.5a)*
- ¿Qué diferencia hay entre `modelo` y `datos`? *(esta, Parte 4)*
- ¿Por qué `ordenar` no mueve el dedo? *(esta, Parte 6)*

---

## Parte 14 · Para curiosos: el espía

Opcional. ¿Cómo hace `%%camara_lenta` para saber qué hay en cada caja a cada paso?

Python tiene un modo espía. `sys.settrace(f)` le dice: «antes de ejecutar cada línea, llama a esta función y cuéntale por dónde vas y qué hay en las cajas». Es un vigilante que te sigue por la cocina con una libreta. La función espía se presta **sin paréntesis**, claro. Con `sys.settrace(None)` se marcha.

El cuaderno hace uno en miniatura, de seis líneas, y lo pone a seguir una suma. Ves crecer `total` de 0 a 10 y a 30, línea a línea. La cámara lenta grande es eso, más un bucle que recorre la libreta y va pegando textos hasta dibujar la tabla.

Échale un vistazo a la celda de los ayudantes. Listas, diccionarios, bucles, `if`, funciones y textos. No hay otras piezas. En ningún sitio.

---

## Ahora, abre el cuaderno

| Rato | Apartado del cuaderno | En esta carta |
|---|---|---|
| | ¿Te acuerdas? y los dos ayudantes | Recuadro del principio |
| 1 | 1. Cómo se lee un código largo | Partes 1 y 2 |
| 1 | 2 y 3. Bloques A y B | Parte 3 |
| 1 | 4. Bloque C: la mano | Parte 4 |
| 1 | 5. Bloque D: el ojo | Parte 5 |
| 2 | 6. Bloque E: las órdenes básicas | Parte 6 |
| 3 | 7. Bloque F: lo que ve | Parte 7 |
| 3 | 8. Bloque G: las órdenes que usas | Parte 8 |
| 4 | 9. El hito de P0.1 | Parte 9 |
| 4 | 10. La mano busca, y después aprende | Parte 10 |
| 5 | 11. Cinco ejercicios | Parte 11 |
| 5 | 12. Examen de lectura | Parte 12 |
| 5 | 13, 14 y 15. Chuleta, palabras y mapa | Parte 13 |
| | 16. Para curiosos | Parte 14 |

Aquí cada celda usa lo que crearon las anteriores. Si vuelves otro día, haz clic donde te quedaste y elige «Ejecutar celdas anteriores».

La imagen para llevarte: una mano que ha doblado un dedo veinte veces, de cualquier manera. Unas se pasó, otras no llegó. No tiró ninguna. Las puso todas sobre la mesa, vio que estaban en fila, y desde ese día sabe ir a sitios donde nunca ha estado.

---

Se acaba la etapa 0. Hace dieciséis cuadernos no sabías qué era una celda. Hoy lees un programa de 190 líneas, y has escrito uno que aprende. Quiero que te pares un momento en eso, porque dentro de unas semanas te parecerá normal y se te olvidará que hubo un día en que no lo era.

Despacio y sin miedo.

Un abrazo,<br>tu abuelo

**P.D.** Hasta aquí, todo lo que se ha movido se ha movido porque la mano lo mandaba. En la etapa 1 aparece por primera vez algo que **no obedece a nadie**: un cubo que cae. La primera carta será la de P1.1, y en ella fabricarás un mundo entero escribiéndolo. Antes de pasar página, vuelve sin prisa a la carta de esta etapa que más te haya costado. Y si se te sigue resistiendo, dime en qué frase, que esa la escribimos de otra manera.
