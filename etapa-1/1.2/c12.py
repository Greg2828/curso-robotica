"""El cuaderno C1.2: la integral y la aceleración. Lo monta generar_cuadernos.py."""
from comun import CUBO, MUNDOS
from cuaderno import CORRECTOR, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
def dibujar_tiras(cuantas=(4, 10, 40), hasta=0.4):
    """La recta de la velocidad de una caída, rellena con tiras cada vez más finas."""
    figura, cuadros = plt.subplots(1, len(cuantas), figsize=(13, 3.8), sharey=True)
    for cuadro, n in zip(cuadros, cuantas):
        ancho = hasta / n
        izquierda = np.arange(n) * ancho
        altos = 9.8 * izquierda
        cuadro.bar(izquierda, altos, width=ancho, align="edge", color="#b9d2f3", edgecolor=AZUL, linewidth=0.8)
        cuadro.plot([0, hasta], [0, 9.8 * hasta], color=ROJO, linewidth=2)
        cuadro.set_title(f"{n} tiras: suman " + con_coma((altos * ancho).sum() * 100) + " cm")
        cuadro.set_xlabel("tiempo (s)")
    cuadros[0].set_ylabel("velocidad (m/s)")
    plt.show()

def pasear_el_dedo(segundos=12):
    """El índice sube y baja despacio. Cada centésima apunta: tiempo, ángulo de verdad, velocidad según un sensor
    barato y ángulo según la última foto. Solo hace una foto cada 40 centésimas."""
    volver_a_la_mano()
    azar = np.random.default_rng(2)
    mujoco.mj_resetData(modelo, datos)
    ordenar("indice", 20)
    mujoco.mj_step(modelo, datos, nstep=500)
    paginas = []
    for n in range(segundos * 100):
        fase = (n / 400) % 1
        ordenar("indice", 20 + 35 * (2 * fase if fase < 0.5 else 2 - 2 * fase))
        mujoco.mj_step(modelo, datos, nstep=5)
        if n % 40 == 0:
            visto = 28.6 + (205 - buscar_yema(foto(), "indice")[1]) * 0.339
        velocidad = float(np.degrees(datos.joint("if_mcp").qvel[0])) + 1 + azar.normal(0, 3)
        paginas.append([n / 100, angulo_real("indice"), velocidad, visto])
    return np.array(paginas)

print("Taller listo.")
'''

C = [md(r'''
# C1.2 · Sumar trocitos: la integral

**Etapa 1, un mundo con física. Cuaderno de ciencia.** Acompaña a P1.2, donde escribiste tu propio simulador.

## Qué vas a entender hoy

En C1.1 aprendiste a **bajar** un piso: de la posición a la velocidad. En P1.2, tu bucle hacía lo contrario, **subir**: de la velocidad a la posición. Hoy toca entender esa subida, que se llama **integral**. El símbolo asusta, $\int$, y la idea es de las más sencillas de las matemáticas: **sumar muchos trocitos**.

1. Por qué el **área** debajo de una gráfica de velocidad es la distancia recorrida.
2. De dónde salía el misterioso **4,9** de C1.1.
3. Por qué tu simulador, y también MuJoCo, caen siempre una pizca de más.
4. Por qué la derivada y la integral se deshacen la una a la otra, y qué se pierde por el camino.
5. Por qué un robot que solo se fía de su velocidad acaba **perdido**, y cómo lo salvan sus ojos.

Hay cinco «✏ Tu turno». Calcula una hora y tres cuartos; el final del apartado 5 es buen sitio para parar.
'''), recuerda([
    ("¿Cuál es la derivada de $4{,}9 \\cdot t^2$?", "$9{,}8 \\cdot t$. La de $t^2$ es $2t$, y el 4,9 multiplica."),
    ("¿Qué es la aceleración?", "La rapidez con la que cambia la velocidad. En una caída en la Tierra, 9,81 m/s² hacia abajo, siempre."),
    ("¿Cuáles son las dos líneas de tu simulador, y en qué orden?", "Primero la velocidad nueva: velocidad − gravedad × paso. Después la altura nueva, con la velocidad ya nueva: altura + velocidad × paso."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + MUNDOS + CUBO + CORRECTOR + EXTRA, True), md(r'''
## 2. Verlo: rellenar un triángulo con tiras

La recta roja es la velocidad de un cubo que cae durante 0,4 segundos. (Hoy contamos la velocidad hacia abajo como positiva, para no arrastrar el signo menos.) Debajo, la misma recta rellena con tiras cada vez más finas:
'''), code('dibujar_tiras()'), md(r'''
**Qué acabas de ver.** Cada tira tiene un ancho, que es un trocito de tiempo, y un alto, que es una velocidad. El título suma lo que ocupan todas.

Con 4 tiras quedan huecos grandes y la suma se queda corta. Con 40, casi no quedan huecos, y la suma es de unos 76 centímetros. ¿Te suena? En P1.1, tras 0,4 segundos, el cubo había caído de 100 a 21 centímetros: **79**.

No es casualidad. **Lo que ocupan las tiras es lo que ha caído el cubo.**
'''), md(r'''
## 3. El área es la distancia

### 3.1. Lo fácil: siempre a la misma velocidad

Un coche va a 90 kilómetros por hora durante 2 horas. Recorre 90 × 2 = 180. Dibújalo: la velocidad es una línea plana, a la altura 90, y dura 2 horas.

```text
 velocidad
   90 ┤■■■■■■■■■■■■■■■
      │■■■■■■■■■■■■■■■        ancho × alto = 2 × 90 = 180 km
      │■■■■■■■■■■■■■■■
      └────────────────► tiempo
                      2 h
```

El **área** de un rectángulo es ancho por alto. Y aquí, ancho por alto es tiempo por velocidad, que es **distancia**. Las unidades lo confirman: horas × kilómetros/hora = kilómetros.

### 3.2. El triángulo: de dónde sale el 4,9

El cubo que cae no va siempre igual: su velocidad es una recta que sube, $9{,}8 \cdot t$. Lo que queda debajo es un **triángulo**. Y un triángulo como este es la mitad de un rectángulo:

```text
      ┌───────────╱│
      │         ╱■■│
      │       ╱■■■■│  alto = 9,8 · t        área = ½ · ancho · alto
      │     ╱■■■■■■│                             = ½ · t · 9,8 · t
      │   ╱■■■■■■■■│                             = 4,9 · t²
      │ ╱■■■■■■■■■■│
      └────────────┘
         ancho = t
```

**Ahí está el 4,9.** En C1.1 salió de medir, y no sabíamos por qué. Es la **mitad de la gravedad**, y esa mitad viene de que el área de un triángulo es la mitad de la del rectángulo.
'''), *turno('''
En la Luna, la gravedad es 1,62 m/s². ¿Cuántos **metros** cae un cubo en 1 segundo? Dibuja el triángulo en un papel: ¿cuánto miden su ancho y su alto?
''', '''metros = ...
comprueba(metros, 0.81)''', ['''metros = 1 * (1.62 * 1) / 2'''],
    "El ancho es el tiempo, 1 segundo. El alto es la velocidad que lleva al final: la gravedad por el tiempo. Y es un triángulo.",
    "81 centímetros en un segundo entero. En la Tierra serían 4,9 metros. Por eso los astronautas parecen flotar al saltar.",
    titulo="Caer en la Luna"), md(r'''
> **Para recordar:** el área debajo de la gráfica de velocidad es la distancia recorrida.
'''), md(r'''
## 4. Cuando la forma no es un triángulo: tiras

### 4.1. La idea

Para un rectángulo o un triángulo hay fórmula. Pero la velocidad de un dedo hace curvas, frena y rebota, y no hay fórmula que valga. Entonces se rellena con **tiras**:

1. Se parte el tiempo en trocitos.
2. En cada uno se hace como si la velocidad **no cambiara**. Eso es un rectángulo.
3. Se suman todos.

Eso es una **integral**, y se escribe así:

$$\text{distancia} = \int v \, dt$$

El símbolo $\int$ es una **S** estirada, de «suma». $v \, dt$ es una tira: velocidad por un trocito de tiempo. Se lee «la integral de $v$ respecto al tiempo», y dice «suma todas las tiras de velocidad por tiempo».
'''), *turno('''
Escribe la suma. `inicios` son los tiempos en los que empieza cada tira, y `v` es una función: `v(inicios)` da la velocidad en todos ellos de golpe. Falta sumar **alto por ancho** de todas las tiras. Una línea.
''', '''def suma_de_tiras(v, hasta, cuantas):
    ancho = hasta / cuantas
    inicios = np.arange(cuantas) * ancho
    return ...

def siempre_90(t):
    return 90 + 0 * t

def caida(t):
    return 9.8 * t

comprueba(suma_de_tiras(siempre_90, 2, 4), 180.0)
if suma_de_tiras(caida, 0.4, 4) is not ...:
    for cuantas in [4, 10, 100, 1000, 100000]:
        print(f"{cuantas:>6} tiras → {suma_de_tiras(caida, 0.4, cuantas):.5f} m")
    print("El triángulo exacto:", round(4.9 * 0.4 ** 2, 5), "m")''', [
    '''    return float((v(inicios) * ancho).sum())'''],
    "`v(inicios)` son los altos. Multiplícalos por `ancho`, suma con `.sum()` y mételo todo en `float(...)`.",
    "Con una velocidad que no cambia bastan 4 tiras, porque no queda ningún hueco. Con la caída, cuantas más tiras, más se acerca a 0,784. Es el **límite** de C1.1: acercarse tanto como quieras.",
    titulo="Sumar tiras"), md(r'''
### 4.2. ⚠️ Cortas, largas y a medias

Cada tira tiene un solo alto, pero la velocidad cambia mientras dura. ¿Cuál se le pone: la del principio del trocito, la del final o la de en medio?

```text
   la del principio          la del final           la de en medio
          ╱                    ┌─╱                       ╱
        ╱─┐                    │╱│                     ┌╱┐
      ╱ │ │                   ╱  │                    ╱│ │
     quedan huecos          sobran picos          lo que falta y lo que
     (corta)                (larga)               sobra se compensan
```
'''), code('''print("tiras | la del principio | la del final | la de en medio")
for cuantas in [4, 10, 100, 1000]:
    ancho = 0.4 / cuantas
    inicios = np.arange(cuantas) * ancho
    sumas = [float((9.8 * (inicios + parte * ancho) * ancho).sum()) for parte in [0, 1, 0.5]]
    print(f"{cuantas:>5} | {con_coma(sumas[0], 4):>16} | {con_coma(sumas[1], 4):>12} | {con_coma(sumas[2], 4):>14}")'''), md(r'''
La de en medio clava 0,784 incluso con 4 tiras. Es el mismo truco que «mirar a los dos lados» de C1.1: lo que falta a un lado sobra al otro. (Aquí sale exacta porque la velocidad es una recta. Con una curva sería muy buena, pero no perfecta.)

**Y ahora se resuelven dos misterios.**

**El de P1.2.** Tus dos líneas usan la velocidad **nueva**, la del final del trocito: caen una pizca **de más**. Con el orden cambiado se usa la vieja, la del principio: caen una pizca **de menos**. Por eso un orden dejaba el cubo a 4,6 centímetros y el otro a 5,5. La verdad está justo en medio.

**El de C1.1.** Lo caído entre $t^2$ no daba 4,9, sino algo más: 4,93, 4,95, 5,00. MuJoCo también usa la velocidad del final.

¿Por qué, si no es la más exacta? Porque para usar la de en medio habría que saber cómo va a cambiar la velocidad, y eso, con choques y motores, no siempre se puede. Y entre las otras dos, la del final tiene una virtud que verás en el tema 1.5: aguanta mucho mejor los muelles sin explotar.

> **Para recordar:** una integral es una suma de tiras. Más finas, más exacta y más cuentas.
'''), md(r'''
## 5. Ida y vuelta

### 5.1. Restar y sumar se deshacen

La derivada **resta** posiciones vecinas y divide. La integral **multiplica** y suma. Son operaciones contrarias, como las de C0.3: una deshace a la otra.

```text
              derivar:  restar vecinos y dividir entre el tiempo
     posición  ─────────────────────────────────────►  velocidad
               ◄─────────────────────────────────────
              integrar:  multiplicar por el tiempo e ir sumando
```

En NumPy, restar vecinos es `np.diff`. Ir sumando es **`np.cumsum`** (*cumulative sum*, suma acumulada): devuelve cuánto llevas en cada momento.
'''), code('''print(np.cumsum([1, 3, 5, 7]))
print(np.diff([0, 1, 4, 9, 16]))'''), md(r'''
¿Los reconoces? Son los impares y los cuadrados de Galileo, en los dos sentidos.
'''), *turno('''
Un cubo se mueve por una mesa. Cada segundo, un sensor dice a qué velocidad ha ido, en centímetros por segundo: a veces hacia la derecha y a veces hacia la izquierda, que es negativo. Al empezar estaba en el centímetro **10**. ¿Dónde estaba al final de cada segundo? Una línea.
''', '''velocidades = np.array([2, 4, -1, -5])

posiciones = ...
comprueba(limpio(posiciones), [12.0, 16.0, 15.0, 10.0])''', [
    '''posiciones = 10 + np.cumsum(velocidades * 1.0)'''],
    "Cada trocito dura 1 segundo, así que cada tira es la velocidad por 1. Ve sumándolas con `np.cumsum`, y no te olvides de dónde empezó.",
    "Ha vuelto al punto de partida: lo que avanzó hacia la derecha es lo mismo que retrocedió. Las tiras por debajo de cero **restan**.",
    titulo="¿Dónde está el cubo?"), md(r'''
### 5.2. Lo que se pierde al bajar

¿Y si no te hubieran dicho lo del centímetro 10? Sabrías **cuánto** se ha movido, pero no **dónde está**. Dos cubos que hacen lo mismo en dos puntas de la mesa tienen exactamente las mismas velocidades.

Ya lo viste al derivar: el número suelto desaparece, porque no cambia. Por eso, para subir de piso hace falta **un dato más: el punto de partida**. En tu simulador eran los parámetros `altura` y `velocidad`: sin ellos no podía empezar.

Y por eso el estado $s_t$ de C0.1 tiene posición **y** velocidad. La física dice cómo cambia la velocidad; las otras dos cosas hay que saberlas.

> **Para recordar:** la derivada olvida dónde empezaste. La integral te lo pregunta.

**Buen sitio para parar.**
'''), md(r'''
## 6. La aceleración, con sus signos

La aceleración es la derivada de la velocidad: la derivada **de la derivada** de la posición. En robótica se escribe con dos puntos, $\ddot{z}$, y en MuJoCo, `qacc`.

Lo que más confunde son los signos. «Acelerar» en la calle es ir más deprisa. En física es **cambiar de velocidad**, también al frenar:

| Velocidad | Aceleración | Qué pasa | Ejemplo |
|---|---|---|---|
| Hacia arriba | Hacia arriba | Sube cada vez más deprisa | Un cohete al despegar |
| Hacia arriba | Hacia abajo | Sube **frenando** | Una pelota recién lanzada |
| Hacia abajo | Hacia abajo | Baja cada vez más deprisa | El cubo que cae |
| Hacia abajo | Hacia arriba | Baja **frenando** | Un paracaídas al abrirse |

### ⚠️ La pregunta trampa

Lanzas un cubo hacia arriba. En lo más alto, durante un instante, está parado. **¿Cuánto vale ahí su aceleración?** Contesta antes de ejecutar.
'''), code('''abrir(primer_mundo)
colocar(0.3, 3)                                     # hacia arriba, a 3 metros por segundo
while datos.joint("cubo").qvel[2] > 0:
    mujoco.mj_step(modelo, datos)
print("Se para a los", con_coma(datos.time, 3), "segundos, a", con_coma(datos.joint("cubo").qpos[2] * 100), "cm de altura")
print("Velocidad:  ", con_coma(datos.joint("cubo").qvel[2], 2), "m/s")
print("Aceleración:", con_coma(datos.joint("cubo").qacc[2], 2), "m/s²")'''), md(r'''
**−9,81, como siempre.** Casi todo el mundo dice «cero». Pero si la aceleración fuera cero, la velocidad dejaría de cambiar… y el cubo se quedaría parado ahí arriba para siempre. La velocidad es cero *en ese instante*; que esté cambiando es justo lo que le hace volver.
'''), *turno('''
Lanzas el cubo hacia arriba a **5 metros por segundo**. La gravedad le quita 9,81 cada segundo. ¿A los cuántos segundos se para? La velocidad es $5 - 9{,}81 \\cdot t$: ponla igual a cero y despeja la $t$, como en C0.3. Redondea a 2 decimales.
''', '''segundos = ...
comprueba(segundos, 0.51)''', ['''segundos = round(5 / 9.81, 2)'''],
    "$5 - 9{,}81 \\cdot t = 0$. Pasa la $t$ al otro lado: $5 = 9{,}81 \\cdot t$. Divide.",
    "Es la derivada igual a cero de C1.1: así se encuentra el punto más alto sin dibujar nada. La máquina de arriba lo confirma con 3 m/s: 3 / 9,81 = 0,306 segundos.",
    titulo="¿Cuándo se para?"), md(r'''
## 7. Lo que ve la mano: perderse y encontrarse

### 7.1. El dedo que cuenta sus pasos

Cierra los ojos y anda por tu casa contando los pasos y los giros. Al principio sabes dónde estás. Al cabo de un minuto te das con una puerta. No has cometido ningún error grande: has **sumado** muchos pequeños.

A la mano le pasa igual. El índice sube y baja despacio durante 12 segundos. Lleva un sensor de velocidad barato, que se equivoca muy poco: marca siempre **1 grado por segundo de más**, y tiembla otro poco. La mano calcula su ángulo integrando, es decir, sumando tiras:
'''), code('''paseo = pasear_el_dedo()
tiempos, de_verdad, sensor, foto_ultima = paseo[:, 0], paseo[:, 1], paseo[:, 2], paseo[:, 3]

integrando = de_verdad[0] + np.cumsum(sensor * 0.01)

plt.figure(figsize=(9, 4))
plt.plot(tiempos, de_verdad, color="#c3cad0", linewidth=7, label="de verdad")
plt.plot(tiempos, integrando, color=AZUL, linewidth=2, label="sumando la velocidad")
plt.xlabel("tiempo (segundos)")
plt.ylabel("ángulo del dedo (grados)")
plt.legend()
plt.show()
print("Error al principio:", con_coma(abs(integrando - de_verdad)[100]), "grados | al final:", con_coma(abs(integrando - de_verdad)[-1]), "grados")'''), md(r'''
La línea azul copia bien los movimientos, pero **se va separando poco a poco**. A eso se le llama **deriva**, como la de un barco. Un grado por segundo, durante 12 segundos, acaba siendo un error de unos 10 grados, y nada lo corrige: la integral no olvida ni un error.

Les pasa a los coches en un túnel, sin GPS, y a los robots que cuentan las vueltas de sus ruedas.

### 7.2. El ojo no se pierde

La cámara es justo lo contrario. Con la regla de C0.3 (de la fila al ángulo) falla menos de un grado, y **no acumula nada**: cada foto empieza de cero. Pero ver cuesta mucho, así que aquí solo hay una foto cada 0,4 segundos. Entre foto y foto, la mano está ciega.

| | Sumar la velocidad | Mirar |
|---|---|---|
| Cada cuánto llega | Cada centésima | Cada 0,4 segundos |
| Movimientos rápidos | Los sigue muy bien | Se los pierde |
| Al cabo de un rato | Se pierde | Sigue igual de bien |

Cada una falla donde la otra acierta. ¿Y si se juntan?
'''), *turno('''
La mano va sumando la velocidad, como antes. Pero **cuando llega una foto nueva**, una de cada 40 veces, tira lo que llevaba y se fía de lo que ve. Falta esa línea.
''', '''juntando = [de_verdad[0]]
for n in range(1, len(tiempos)):
    creo = juntando[-1] + sensor[n] * 0.01
    if n % 40 == 0:
        creo = ...
    juntando.append(creo)
    if creo is ...:
        break

if creo is not ...:
    juntando = np.array(juntando)
    plt.figure(figsize=(9, 4))
    plt.plot(tiempos, de_verdad, color="#c3cad0", linewidth=7, label="de verdad")
    plt.plot(tiempos, foto_ultima, color=GRIS, linewidth=1, label="solo la última foto")
    plt.plot(tiempos, juntando, color=ROJO, linewidth=2, label="las dos juntas")
    plt.xlabel("tiempo (segundos)")
    plt.ylabel("ángulo del dedo (grados)")
    plt.legend()
    plt.show()
    for nombre, estimado in [("sumando la velocidad", integrando), ("solo la última foto", foto_ultima), ("las dos juntas", juntando)]:
        print(f"{nombre:>21}: falla {con_coma(abs(estimado - de_verdad).mean())} grados de media")
comprueba(limpio(creo), limpio(foto_ultima[1160] + sensor[1161:].sum() * 0.01))''', {
    '        creo = ...': '        creo = foto_ultima[n]'},
    "La columna `foto_ultima` tiene, en cada momento, el ángulo según la última foto. ¿Qué posición toca ahora?",
    "De 4,6 grados con la velocidad y 3,5 con las fotos, a **medio grado** con las dos. Ningún sensor ha mejorado: lo que ha mejorado es cómo se combinan. (El corrector mira el último momento: la última foto, más lo sumado desde entonces.)",
    titulo="Que el ojo corrija"), md(r'''
Guarda bien esta idea, porque es de las más importantes de la robótica: **el cuerpo dice deprisa cómo se mueve; el ojo dice despacio, pero de verdad, dónde está**. Casi todos los robots que se orientan solos hacen algo así.

Aquí el ojo ha mandado del todo. ¿Y si el ojo también se equivoca? Entonces hay que decidir **cuánto** fiarse de cada uno, y esa es la idea del filtro de Kalman, en el tema 4.2.

### 7.3. Derivar agranda, integrar arrastra

Con C1.1 y este cuaderno tienes la pareja completa:

| | Qué hace con los errores pequeños de una medida |
|---|---|
| **Derivar** | Los **agranda**: divide entre un tiempo pequeño |
| **Integrar** | Los alisa, porque unos compensan a otros; pero si todos van hacia el mismo lado, los **arrastra** para siempre |
'''), md(r'''
## 8. Errores típicos

| Error | Ejemplo mal hecho | Cómo es |
|---|---|---|
| Multiplicar la velocidad **final** por el tiempo | 3,92 m/s × 0,4 s = 1,57 m | Eso es el rectángulo entero. Es el triángulo, la mitad: 0,78 |
| Olvidar el punto de partida | `np.cumsum(v * paso)` a secas | Dice cuánto se ha movido, no dónde está |
| Olvidar el ancho de la tira | `np.cumsum(v)` | Hay que multiplicar por el tiempo de cada trocito |
| Creer que velocidad cero es aceleración cero | «Arriba del todo no le pasa nada» | Sigue siendo −9,81 |
| Creer que aceleración negativa es frenar | | Depende de hacia dónde vaya. Frena si la aceleración va **contra** la velocidad |

## 9. Qué está simplificado

- **La gravedad** se trata como si fuera igual a cualquier altura. Es casi verdad: a 10 kilómetros de altura cambia un 0,3 %.
- **El sensor del apartado 7** es inventado: su error es siempre de 1 grado por segundo. En los de verdad, ese error cambia con la temperatura y con el uso.
- **El área** se ha usado sin demostrar que funciona para cualquier curva. Funciona para todas las que verás en el curso.
- **«Tirar lo que llevaba y fiarse de la foto»** solo es buena idea si la foto es mucho mejor. En 4.2 se hace bien.
'''), md(r'''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de P1.1. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `dibujar_tiras(cuantas, hasta)` | Los tres dibujos del apartado 2. `plt.bar` dibuja barras; `align="edge"` las pega por su borde izquierdo |
| `pasear_el_dedo(segundos)` | Sube y baja el índice entre 20 y 55 grados cada 4 segundos. Cada centésima apunta el ángulo de verdad, la velocidad con su error y lo último que vio la cámara |
| `azar.normal(0, 3)` | Un número al azar que suele caer cerca de 0. El 3 dice cuánto se dispersa. Es el tema 2.5 |

| En las celdas | Qué es |
|---|---|
| `90 + 0 * t` | Un 90 por cada tiempo de la tabla: así la función sirve también cuando `t` son muchos números |
| `inicios + parte * ancho` | Dónde se mide la velocidad: al principio (0), al final (1) o en medio (0,5) |
| `if n % 40 == 0:` | Una de cada 40 veces: cuando el resto de dividir entre 40 es cero (Py0.1) |
'''), md(r'''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Integral, $\int$ | Una suma de muchísimas tiras finísimas. Con la velocidad, da la distancia |
| Área bajo la curva | Lo que ocupa el hueco entre una gráfica y el eje |
| `np.cumsum` | La suma acumulada: cuánto se lleva en cada momento |
| Punto de partida (condición inicial) | Lo que hay que saber para poder integrar |
| $\ddot{z}$, `qacc` | La aceleración: la derivada de la derivada |
| Deriva | El error que se acumula al integrar una medida que falla siempre hacia el mismo lado |
| Fusión de sensores | Combinar varios que fallan de distinta manera para acertar más que cualquiera de ellos |

**Has terminado el tema 1.2.** Sabes **cómo** se mueven las cosas cuando algo las acelera. Falta saber **qué** las acelera, y por qué un cubo pesado y uno ligero no responden igual al mismo empujón. **Sigue en P1.3.**
''')]
