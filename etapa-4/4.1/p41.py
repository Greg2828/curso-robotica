"""El cuaderno P4.1: tacto en las yemas, pesar y localizar un objeto. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import HECHO, RECTAS
from comun4 import BANDEJA, TACTO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno ---
montar_tacto(con_bandeja)
servir()
print("Taller listo. La mano tiene piel en las yemas, y sostiene una bandeja.")
'''

P = [md(r'''
# P4.1 · El camarero

**Etapa 4, se toca. Cuaderno de práctica.** Va después de C3.11.

## Qué vas a hacer hoy

Hasta ahora la mano se ha movido, se ha mirado y se ha reconocido. Pero **no siente nada**: si aprieta una pared con todas sus fuerzas, no se entera. Hoy le ponemos piel.

Hará de camarero. Sostendrá una bandeja de cristal con las cuatro yemas, le pondremos cosas encima y tendrá que decir, sin báscula:

1. **Cuánto pesa** lo que lleva.
2. **En qué sitio** de la bandeja está, con los ojos cerrados.

Nadie le va a dar las reglas. El peso lo aprenderá con unas pocas pesas conocidas, y el sitio se lo enseñará **su propio ojo**.

Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 5 es un buen sitio para parar.
'''), recuerda([
    ("¿Cuánto pesa, en newtons, un cubo de 100 gramos?", "Casi 1 newton: 0,1 kilos por 9,81. La masa en kilos se multiplica por 9,81 (C1.3)."),
    ("¿Cuáles son las dos líneas de los mínimos cuadrados?", "`M = tabla.T @ tabla`, `v = tabla.T @ y`, y se resuelve `M @ mandos = v` (C3.2 y P3.7)."),
    ("¿Por qué no aprendía nada la mano con el dedo siempre estirado, aunque hiciera treinta gestos?", "Porque todos los gestos contaban lo mismo. Hacen falta datos **distintos**, no solo muchos (C3.9)."),
]), md('''
## 1. Preparar el taller

El de siempre, y tres cosas nuevas: un sensor de presión en cada yema, una bandeja de cristal de 40 gramos y un cubo azul.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + TACTO + BANDEJA + CORRECTOR + EXTRA, True), md('''
## 2. Lo que el ojo no puede saber

Aquí hay dos fotos. En las dos, el mismo cubo azul en el mismo sitio de la bandeja. Uno pesa 30 gramos y el otro, 150: cinco veces más. Mira bien. ¿Cuál es el pesado?
'''), code('''fotos = []
for gramos in [150, 30]:
    servir(gramos, (10, 10))
    fotos.append(foto())
mediapy.show_images(fotos, titles=["A", "B"], width=420)
print("El centro del cubo, en la foto A:", numeros(ver_cubo(fotos[0]), 1), "| en la B:", numeros(ver_cubo(fotos[1]), 1))'''), md('''
El pesado era el **A**. Si has acertado, ha sido por suerte: el cubo se ve en el mismo sitio, con menos de un píxel de diferencia. (Hay un rastro, porque los dedos ceden un poco con el peso, pero nadie lo distinguiría a ojo.)

En P1.3 la mano pesó un cubo **mirando**, pero para eso tuvo que empujarlo y ver cómo se aceleraba. Si nada se mueve, la vista no dice nada del peso. Hace falta otro sentido.
'''), md('''
## 3. La piel

En la última pieza de cada dedo hay ahora un sensor. Mide **con cuánta fuerza la empujan**, en newtons, y nada más: ni la forma de lo que toca, ni si está frío. Es un tacto muy pobre, y vas a ver lo lejos que se llega con él.
'''), code('''for gramos in [0, 50, 100]:
    servir(gramos, (10, 10))
    nota = newtons()
    print(f"Con {gramos:>3} gramos encima:", "  ".join(f"{dedo} {con_coma(n, 2)}" for dedo, n in zip(DEDOS, nota)), " → en total", con_coma(nota.sum(), 2), "newtons")'''), md('''
Lo que acabas de ver: con la bandeja vacía ya notan algo, porque la bandeja pesa. Y al poner más, sube.

```text
              ▼ el peso empuja hacia abajo
        ┌───────────┐
   ═════╧═══════════╧═════   bandeja
     ▲      ▲      ▲      ▲
   pulgar  índice corazón anular      entre las cuatro lo sostienen TODO
```

La bandeja está quieta. Y si está quieta, lo que empuja hacia arriba y lo que empuja hacia abajo **se compensan** (C1.3). Las yemas son lo único que la sostiene. Así que la suma de lo que notan **es** el peso.
'''), *turno('''
Pasa a gramos lo que notan las yemas: suma los cuatro números, divide entre 9,81 y multiplica por 1000.
''', '''def en_gramos(nota):
    return ...

comprueba(limpio(respuesta_de(en_gramos, np.array([0.5, 0.2, 0.2, 0.081])), 1), 100.0)
if hecho(en_gramos, np.ones(4)):
    for gramos in [0, 20, 90, 150]:
        servir(gramos, (10, 10))
        print(f"Encima hay {gramos:>3} gramos. La mano nota {con_coma(en_gramos(newtons()))}")''', [
    '''    return nota.sum() / 9.81 * 1000'''],
    "`nota.sum()` suma los cuatro. El resto son una división y una multiplicación.",
    "Siempre nota 40 gramos de más: es la bandeja. Las básculas de cocina tienen un botón para eso, el de **tara**: recuerda lo que hay ahora, y desde entonces lo resta.",
    titulo="Una báscula en cuatro dedos"), md('''
## 4. La piel de verdad no habla en newtons

Lo anterior era un sueño. Ningún sensor del mundo te da newtons. Lo que sale por el cable es un número sin unidades, unas **cuentas**, y cada sensor cuenta a su manera, aunque sean del mismo modelo y de la misma caja.
'''), code('''servir()
print("Bandeja vacía:     ", piel())
servir(100, (10, 10))
print("Con 100 gramos:    ", piel())
print("En newtons, serían:", newtons().round(2), " ← esto, en un robot real, no lo ves nunca")'''), md('''
Hay dos líos mezclados. Con la bandeja vacía los números ya son grandes: cada sensor tiene su propio **cero**. Y cada uno sube más o menos por cada newton: tiene su propio **cambio**, como las monedas. No se pueden sumar tal cual, igual que no se suman euros con yenes.

El primer lío se arregla con la tara.
'''), *turno('''
La celda guarda en `CERO` lo que dice la piel con la bandeja vacía. Devuelve lo que ha subido cada yema desde entonces: lo que dice ahora, menos `CERO`.
''', '''servir()
CERO = piel()

def notado(ahora):
    return ...

comprueba(limpio(respuesta_de(notado, CERO + 7)), [7.0, 7.0, 7.0, 7.0])
if hecho(notado, CERO):
    for sitio in [(35, 25), (35, -25), (-30, 3)]:
        servir(100, sitio)
        print("El mismo cubo de 100 gramos en", sitio, "→", notado(piel()), "| suma:", con_coma(notado(piel()).sum(), 0))''', [
    '''    return ahora - CERO'''],
    "Es una resta de dos tablas de cuatro números.",
    "Ha quitado de golpe los cuatro ceros y el peso de la bandeja. Pero mira la suma: el mismo cubo da cifras distintas según dónde lo pongas, porque se apoya en yemas que cuentan distinto.",
    titulo="La tara"), md('''
## 5. Aprender el cambio

¿Cuántos gramos vale una cuenta de cada yema? Nadie lo sabe. Pero la mano puede **aprenderlo**, con unas pocas pesas de las que sí sabe cuánto pesan:

```text
   lo notado (4 números)    ×    los 4 cambios    =    los gramos

   índice  corazón  anular  pulgar
   [ 21      40       63     105 ]      [ ? ]
   [ 88      31        9      77 ]  @   [ ? ]     =    [ 61 , 58 , ... ]
   [  …       …        …       … ]      [ ? ]
                                        [ ? ]
```

Una fila por cada pesa. Cuatro mandos que ajustar para que cuadren todas. Lo has hecho ya con rectas, con motores y con huesos: **mínimos cuadrados**.
'''), *turno('''
Escribe las dos líneas de siempre, en una: `np.linalg.solve(tabla.T @ tabla, tabla.T @ quiero)`.

La celda pone ocho pesas conocidas, en ocho sitios distintos. Luego examina a la mano con seis cubos nuevos.
''', '''def aprender(tabla, quiero):
    return ...

comprueba(numeros(respuesta_de(aprender, np.array([[1.0, 0.0], [0.0, 2.0], [1.0, 2.0]]), np.array([3.0, 8.0, 11.0]))), [3.0, 4.0])
listo = hecho(notado, CERO) and hecho(aprender, np.eye(4), np.ones(4))

def practicar(cuantas, azar):
    """Pone pesas conocidas en sitios variados. Devuelve lo notado, los gramos y dónde veía el ojo el cubo."""
    tabla, pesos, vistos = [], [], []
    for _ in range(cuantas):
        gramos = azar.uniform(20, 150)
        servir(gramos, sitio_al_azar(azar))
        tabla.append(notado(piel()))
        pesos.append(gramos)
        vistos.append(ver_cubo(foto()))
    return np.array(tabla), np.array(pesos), np.array(vistos)

if listo:
    tabla, pesos, vistos = practicar(8, np.random.default_rng(1))
    CAMBIO = aprender(tabla, pesos)
    print("Gramos que vale cada cuenta:", dict(zip(DEDOS, numeros(CAMBIO))))
    nuevos, de_verdad, _ = practicar(6, np.random.default_rng(2))
    for nota, gramos in zip(nuevos, de_verdad):
        print(f"Pesa {con_coma(gramos):>6} gramos. La mano dice {con_coma(nota @ CAMBIO):>6}")''', [
    '''    return np.linalg.solve(tabla.T @ tabla, tabla.T @ quiero)'''],
    "Cópialo del enunciado y piensa qué es cada cosa: la tabla de lo notado y lo que tendría que salir.",
    "Con ocho pesas, la mano se ha convertido en una báscula. Esto se llama **calibrar**, y es de lo primero que se hace con cualquier sensor real.",
    titulo="Cuántos gramos vale una cuenta"), md('''
### ⚠️ Una pereza que sale cara

Mover la pesa cada vez es un rollo. ¿Y si ponemos las ocho siempre en el centro?
'''), code('''if listo:
    azar, centro = np.random.default_rng(3), []
    pesas = azar.uniform(20, 150, 8)
    for gramos in pesas:
        servir(gramos, (0, 0))
        centro.append(notado(piel()))
    perezoso = aprender(np.array(centro), pesas)
    fallo = lambda cambio, tabla, verdad: con_coma(np.abs(tabla @ cambio / verdad - 1).max() * 100)
    print("El peor fallo, en porcentaje:")
    print("  aprendió en sitios variados → en el examen, un", fallo(CAMBIO, nuevos, de_verdad))
    print("  aprendió siempre en el centro → en el centro, un", fallo(perezoso, np.array(centro), pesas), "| en el examen, un", fallo(perezoso, nuevos, de_verdad))'''), md('''
En el centro, perfecto. En cualquier otro sitio, un desastre. Es la lección de C3.9 con otro disfraz: con el cubo siempre en el centro, las cuatro yemas suben y bajan **a la vez**, y no hay manera de saber cuánto vale cada una.

> **Para recordar:** se calibra como se va a trabajar. Un sensor que solo ha practicado en un sitio solo sabe de ese sitio.

**Buen sitio para parar.**
'''), md('''
## 6. ¿Dónde está? El ojo se lo enseña al tacto

Si el cubo está cerca del pulgar, el pulgar nota más. Así que las cuatro yemas no solo saben cuánto pesa: también saben, entre todas, **dónde está**.

Para eso no importa si es pesado o ligero. Importa **qué parte** del peso se lleva cada una.
'''), *turno('''
Primero se pasa lo notado a gramos, yema a yema: `nota * CAMBIO`. Devuelve qué parte del total lleva cada una: esos cuatro números, divididos entre su suma.
''', '''def reparto(nota):
    gramos = nota * CAMBIO
    return ...

listo_2 = listo and hecho(reparto, np.ones(4))
if not listo_2: print("✏ Todavía no: falta este hueco o alguno de los anteriores")
else:
    comprueba(limpio(reparto(np.array([1.0, 1.0, 0.0, 2.0]) / CAMBIO), 2), [0.25, 0.25, 0.0, 0.5])
    for gramos in [40, 140]:
        servir(gramos, (30, -20))
        print(f"{gramos:>3} gramos en el mismo sitio:", numeros(reparto(notado(piel())), 2))''', [
    '''    return gramos / gramos.sum()'''],
    "`gramos / gramos.sum()`.",
    "Pesan muy distinto, y el reparto casi no cambia. Es una **huella del sitio**.",
    titulo="Qué parte se lleva cada una"), md('''
Falta traducir esa huella a un sitio. Y aquí viene lo bonito: la mano **tiene un ojo**, que ha estado mirando las ocho pesas del apartado 5. Para cada una, sabe lo que notó y sabe en qué píxel la vio.

Es otra tabla de mínimos cuadrados. Por un lado, los repartos; por otro, la columna y la fila que vio el ojo. **Sirve la misma receta que has escrito**, sin tocar una letra.
'''), *turno('''
`SITIOS` tendrá cuatro filas, una por yema, con dos números: la columna y la fila que «valen» por ella. El sitio que adivina el tacto es la mezcla de las cuatro: `huella @ SITIOS`.

Escríbelo. La celda pone seis cubos nuevos, **con el ojo tapado**, y al final lo destapa para ver si acertó.
''', '''def adivinar_sitio(huella, SITIOS):
    return ...

comprueba(limpio(respuesta_de(adivinar_sitio, np.array([0.5, 0.0, 0.0, 0.5]), np.array([[100, 20], [0, 0], [0, 0], [200, 40]])), 1), [150.0, 30.0])
listo_3 = listo_2 and hecho(adivinar_sitio, np.ones(4), np.ones((4, 2)))
if listo_3:
    SITIOS = aprender(np.array([reparto(nota) for nota in tabla]), vistos)
    print("Lo que vale cada yema, en columna y fila:", {dedo: numeros(s, 0) for dedo, s in zip(DEDOS, SITIOS)})
    azar, comparacion = np.random.default_rng(5), []
    for n in range(6):
        servir(azar.uniform(20, 150), sitio_al_azar(azar))
        siente = adivinar_sitio(reparto(notado(piel())), SITIOS)
        ve = ver_cubo(foto())
        comparacion.append((foto(), siente))
        print(f"El tacto dice {numeros(siente, 0)} | el ojo, al destaparse, {numeros(ve, 0)} | se llevan {con_coma(np.linalg.norm(siente - ve))} píxeles")''', [
    '''    return huella @ SITIOS'''],
    "`huella @ SITIOS`: cuatro partes por cuatro sitios.",
    "**Un sentido ha enseñado a otro.** El ojo ha hecho de maestro y ahora el tacto se vale solo. Nadie le ha dicho a la mano dónde están sus yemas ni qué es una bandeja.",
    titulo="Con los ojos cerrados"), md('''
## 7. Lo que ve la mano

La cruz blanca es lo que dice el **tacto**, dibujado encima de lo que ve el **ojo**:
'''), code('''if listo_3:
    mediapy.show_images([cruz(imagen, punto) for imagen, punto in comparacion], columns=3, width=330)'''), md('''
Los tres sentidos que tiene ya la mano, y lo que sabe cada uno de un cubo en la bandeja:

| | ¿Dónde está? | ¿Cuánto pesa? | ¿De qué color es? | ¿Y a oscuras? |
|---|---|---|---|---|
| El **ojo** | Sí | No, si nada se mueve | Sí | No |
| El **tacto** | Sí, si lo ha aprendido | Sí | No | Sí |
| El **sensor** de cada motor | No | Un rastro: el dedo cede un poco | No | Sí |

Ninguno sobra. Casi todo lo que viene en el curso trata de juntarlos bien.
'''), md('''
## 8. La mente del robot

Vamos a buscarle las cosquillas. Tres pruebas:
'''), code('''if listo_3:
    def preguntar(titulo):
        nota = notado(piel())
        siente, ve = adivinar_sitio(reparto(nota), SITIOS), ver_cubo(foto())
        print(f"{titulo}\\n   dice que hay {con_coma(nota @ CAMBIO)} gramos en {numeros(siente, 0)} | el ojo: {numeros(ve, 0)}")
        return cruz(foto(), siente)

    servir(60, (35, 28), otro=(60, (35, -28)))
    a = preguntar("Prueba 1. Dos cubos de 60 gramos, uno a cada lado:")
    servir(100, (10, 0))
    datos.body("bandeja").xfrc_applied[2] = 0.4
    mujoco.mj_step(modelo, datos, nstep=500)
    b = preguntar("Prueba 2. Un cubo de 100 gramos, y un hilo invisible que tira de la bandeja hacia arriba:")
    datos.body("bandeja").xfrc_applied[2] = 0
    servir()
    datos.joint("bandeja").qvel[0] = 0.05
    mujoco.mj_step(modelo, datos, nstep=500)
    c = preguntar("Prueba 3. La bandeja vacía, después de un golpecito:")
    mediapy.show_images([a, b, c], titles=["1. dos cubos", "2. el hilo", "3. vacía"], width=330)'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Percibe cuánto empujan en cuatro puntos. Con eso saca un peso y un sitio. Se le escapa todo lo demás: **cuántas** cosas hay, qué forma tienen, y qué empuja y qué tira.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que en la bandeja hay **una** cosa, y que todo lo que nota es su peso. En la prueba 1 señala justo el centro, donde **no hay nada**. Es lo mismo que le pasaba en P0.3 al buscador con dos pegatinas rojas: daba el punto medio. Y le pasa también hoy a su ojo, porque usa el mismo truco. La diferencia es que en la foto los dos cubos **están**, y con un buscador mejor se podrían separar. En cuatro números, no.

**3. ¿Cómo decide?**
Con una multiplicación y una suma. En la prueba 3 se ve lo que tiene de malo: sin nada encima, el peso sale casi cero, como debe ser, y aun así **da un sitio**. Divide entre casi nada, y contesta un disparate. Haría falta una regla más: *«si pesa menos de tanto, di que no hay nada»*.

**4. ¿Qué ha cambiado dentro al aprender?**
Doce números: cuatro cambios y cuatro sitios de dos números cada uno. Se pueden leer uno a uno, y cada uno significa algo.

**5. ¿Qué ayuda necesita ahora?**
Mejores sentidos: una piel con muchos puntos en cada yema notaría la forma. Y saber dudar, que es el tema 4.2.
'''), md('''
## 9. Dónde está el aprendizaje

La mano no sabía cuánto vale una cuenta ni dónde caen sus yemas en la foto. Lo ha sacado de **ocho experiencias**. Y ha usado dos maestros distintos: las pesas, de fuera, y su propio ojo, de dentro. El segundo es el que interesa, porque ese maestro **va siempre con ella** y no se cansa.

**Con un bebé.** Se pasa meses tocando todo lo que ve y mirando todo lo que toca. De recién nacido ya relaciona algo de los dos sentidos, pero la puntería fina la gana así. Luego puede buscar el chupete a oscuras, en la cuna, y encontrarlo.

**Dónde falla la comparación.** Tu piel tiene miles de sensores, de varios tipos: unos notan la presión y otros, la vibración, el calor o el daño. Aquí hay cuatro números. Y tú no resuelves un sistema de ecuaciones para sostener una bandeja, o no te enteras.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Un sensor de presión en cada yema | En todo lo que queda de curso |
| Tara y calibración | En 14.8, con sensores de verdad, y en cualquier báscula industrial |
| Un sentido que enseña a otro | En 4.6, y en 7.6, para coger lo que no se ve |
| El reparto del peso entre los dedos | En 6.1 y 6.2, para que no se caiga lo que agarras |
| Saber cuánto pesa lo que acabas de coger | En 13, para descubrir un tarro mal llenado |
'''), md('''
## 10. Hito 4.1

**Medir el peso de un objeto con menos de un 5 % de error, y decir dónde está con los ojos cerrados, a menos de 10 píxeles.**

Para que no valga aprenderse los números de memoria, le ponemos **piel nueva**: cuatro sensores que no conoce. Tiene ocho pesas para volver a aprender y, después, diez cubos de examen.
'''), code('''fallos = 0
if not listo_3:
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 6")
    fallos = 1
else:
    azar = np.random.default_rng(41)
    cambiar_piel(41)
    servir()
    CERO = piel()
    tabla, pesos, vistos = practicar(8, azar)
    CAMBIO = aprender(tabla, pesos)
    SITIOS = aprender(np.array([reparto(nota) for nota in tabla]), vistos)
    notas, gramos, vistos = practicar(10, azar)
    for n in range(10):
        dice, siente = float(notas[n] @ CAMBIO), adivinar_sitio(reparto(notas[n]), SITIOS)
        error, lejos = abs(dice / gramos[n] - 1) * 100, float(np.linalg.norm(siente - vistos[n]))
        bien = error < 5 and lejos < 10
        print(f"Cubo {n + 1:>2}: pesa {con_coma(gramos[n]):>5} g, dice {con_coma(dice):>5} (error del {con_coma(error)} %); lo sitúa a {con_coma(lejos)} píxeles", "" if bien else "  ← mal")
        if not bien:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 4.1 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `zip(DEDOS, nota)` | Va cogiendo de dos en dos: un dedo y su número |
| `tabla, pesos, _ = practicar(...)` | Tres resultados. El último no interesa |
| `aprender(repartos, vistos)` | Como `vistos` tiene dos columnas, resuelve las dos a la vez |
| `xfrc_applied[2] = 0.4` | Una fuerza de 0,4 newtons hacia arriba, como en P1.3 |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de la etapa 3. Lo nuevo:

| Orden | Qué hace |
|---|---|
| `montar_tacto(cosas)` | Construye la mano con su ojo y le añade una esfera invisible en cada yema. El sensor `mjSENS_TOUCH` suma lo que empujan los contactos que caen dentro |
| `con_bandeja(plano)` | Añade la bandeja y dos cubos azules, que esperan lejos |
| `servir(gramos, sitio)` | Coloca la bandeja y el cubo, y deja pasar 1,2 segundos |
| `sitio_al_azar(azar)` | Un sitio entre las yemas. Más afuera, la bandeja volcaría |
| `newtons()` | Lo que nota cada yema, con unidades. Un lujo de simulador |
| `piel()` | Lo mismo, pasado por un cambio y un cero que no conoces |
| `ver_cubo(imagen)` | El buscador de P0.3, para el azul |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El peso sale con 40 gramos de más | Falta la tara, o `CERO` se guardó con algo encima |
| Acierta en unos sitios y falla en otros | Las pesas de aprender estaban todas en el mismo sitio |
| `Singular matrix` | Alguna yema no ha notado nada en ninguna pesa. Pon más, en sitios más variados |
| El sitio sale lejísimos | La bandeja está vacía o casi: el reparto divide entre cero |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Sensor de presión | El que mide con cuánta fuerza lo empujan |
| Cuentas | Lo que da un sensor sin traducir, sin unidades |
| Tara | Lo que se resta para empezar desde cero |
| Calibrar | Aprender a traducir las cuentas, comparando con algo conocido |

**Sigue en C4.1**, el cuaderno de ciencia: qué pasa justo donde se tocan dos cosas, por qué la suma daba el peso, y cuándo deja de darlo.
''')]
