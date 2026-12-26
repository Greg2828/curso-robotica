"""El cuaderno C1.3: fuerza, masa, peso y las leyes de Newton. Lo monta generar_cuadernos.py."""
from comun import CARRIL, CUBO, MUNDOS
from cuaderno import CORRECTOR, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
def empujar_y_soltar(fuerza=2, empujando=0.2, total=0.6):
    """Empuja el cubo del carril un rato y después lo deja en paz. Dibuja su velocidad."""
    abrir_carril(0.5)
    tiempos, velocidades = [], []
    for _ in range(round(total / 0.002)):
        tiempos.append(datos.time)
        velocidades.append(float(datos.joint("cubo").qvel[0]))
        datos.body("cubo").xfrc_applied[0] = fuerza if datos.time < empujando else 0
        mujoco.mj_step(modelo, datos)
    plt.figure(figsize=(7, 3.6))
    plt.axvspan(0, empujando, color="#e4edf9")
    plt.plot(tiempos, velocidades, color=AZUL, linewidth=2)
    plt.text(empujando / 2, 0.05, "empujando", ha="center", color="#48617f")
    plt.text((empujando + total) / 2, 0.05, "nadie lo toca", ha="center", color="#5f6b73")
    plt.xlabel("tiempo (segundos)")
    plt.ylabel("velocidad (m/s)")
    plt.show()

def empuje_que_mide_el_suelo(fuerza, masa):
    """Apoya un cubo en el suelo, tira de él hacia arriba con esa fuerza y suma lo que empuja el suelo en cada contacto."""
    abrir(primer_mundo.replace('rgba="1 0.05', f'mass="{masa}" rgba="1 0.05'))
    colocar(0.05)
    datos.body("cubo").xfrc_applied[2] = fuerza
    mujoco.mj_step(modelo, datos, nstep=500)
    suma, una = 0, np.zeros(6)
    for i in range(datos.ncon):
        mujoco.mj_contactForce(modelo, datos, i, una)
        suma = suma + float(una[0])
    return suma

def choque(masa_rojo, masa_verde, velocidad=1.0, video=False):
    """El cubo rojo va por el carril hacia el verde, que está quieto. Devuelve las velocidades de después."""
    cubo = lambda nombre, x, masa, color: (f'<body name="{nombre}" pos="{x} 0 0.5"><joint name="{nombre}" type="slide" axis="1 0 0"/>'
                                           f'<geom type="box" size="0.05 0.05 0.05" mass="{masa}" rgba="{color} 1"/></body>')
    abrir('<mujoco><worldbody><light pos="0 0 3"/><geom type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>'
          '<geom type="box" pos="0 0 0.434" size="0.75 0.02 0.01" rgba="0.45 0.5 0.55 1"/>'
          + cubo("rojo", -0.5, masa_rojo, "1 0.05 0.05") + cubo("verde", 0, masa_verde, "0.05 0.9 0.05")
          + "</worldbody></mujoco>", regla=False)
    datos.joint("rojo").qvel[0] = velocidad
    fotos = []
    for _ in range(40):
        if video:
            fotos.append(foto())
        mujoco.mj_step(modelo, datos, nstep=10)
    if video:
        mediapy.show_video(fotos, fps=12, width=400)
    return float(datos.joint("rojo").qvel[0]), float(datos.joint("verde").qvel[0])

def grabar_empujon(fuerza=1, masa=0.5, segundos=0.6):
    """Empuja y hace una foto en cada paso. Devuelve en qué metro VE el cubo cada vez."""
    abrir_carril(masa)
    vistas = []
    for _ in range(round(segundos / 0.002) + 1):
        vistas.append(columna() * METROS_POR_COLUMNA)
        datos.body("cubo").xfrc_applied[0] = fuerza
        mujoco.mj_step(modelo, datos)
    return np.array(vistas)

print("Taller listo.")
'''

C = [md(r'''
# C1.3 · Fuerza, masa y peso: las leyes de Newton

**Etapa 1, un mundo con física. Cuaderno de ciencia.** Acompaña a P1.3, donde la mano pesó cubos mirándolos.

## Qué vas a entender hoy

En 1687, Newton publicó tres frases con las que se puede calcular cómo se mueve casi todo: una manzana, la Luna y los dedos de un robot. En P1.3 has usado la segunda. Hoy, las tres:

1. **Sin fuerza, nada cambia.** Y eso no es lo que nos dice la intuición.
2. **Fuerza = masa × aceleración.** Qué dice cada letra y cómo despejarla.
3. **Quien empuja es empujado.** Por eso el suelo aguanta las cosas, y por eso un dedo puede **sentir**.

Y al final, una cuenta que explica por qué a esta mano le falta un sentido: con los ojos, **la fuerza casi no se ve**.

Hay cinco «✏ Tu turno». Calcula una hora y tres cuartos; el final del apartado 5 es buen sitio para parar.
'''), recuerda([
    ("¿Qué diferencia hay entre masa y peso?", "La masa es del objeto y no cambia. El peso es la fuerza con la que el planeta tira de él: masa × gravedad."),
    ("¿Por qué un cubo de 10 kilos no cae más deprisa que uno de 100 gramos?", "Porque el planeta tira 100 veces más de él, pero también se resiste 100 veces más a acelerar."),
    ("¿Cuánto vale la aceleración en lo más alto de un lanzamiento?", "Lo de siempre, 9,81 m/s² hacia abajo. La que es cero es la velocidad."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + MUNDOS + CUBO + CARRIL + CORRECTOR + EXTRA, True), md(r'''
## 2. Verlo: ¿qué pasa cuando dejas de empujar?

El cubo del carril está quieto. Lo empujamos durante dos décimas de segundo y después **lo dejamos en paz**. Antes de ejecutar, decide qué hará cuando nadie lo toque: ¿se para de golpe, frena poco a poco o sigue?
'''), code('empujar_y_soltar()'), md(r'''
**Qué acabas de ver.** Mientras hay empujón, la velocidad crece. Cuando se acaba, la velocidad **no baja: se queda como estaba**. El cubo seguirá así para siempre, o hasta que algo lo estorbe.

Casi todo el mundo espera que se pare. Es lo que vemos a diario: dejas de empujar un carro y se detiene. Durante casi dos mil años se pensó que moverse **gasta** fuerza, y que hay que empujar para mantener el movimiento.

No es así. El carro se para porque **algo lo frena**: el roce de las ruedas y del suelo. En el carril del simulador no hay roce, y se ve lo que hay debajo.
'''), md(r'''
## 3. Primera ley: sin fuerza, nada cambia

> **Si la suma de las fuerzas es cero, la velocidad no cambia.** Si estaba quieto, sigue quieto. Si se movía, sigue igual, en línea recta y a la misma velocidad.

Dos consecuencias que usarás mucho:

- **Quieto no significa «sin fuerzas»**. Significa que las fuerzas **suman cero**. Un vaso en la mesa tiene dos: su peso y el empujón de la mesa.
- **Si algo cambia de velocidad, hay una fuerza.** Aunque no la veas. Es la mejor pista que tiene un robot: si un dedo frena sin que nadie se lo haya ordenado, es que **ha tocado algo**.
'''), md(r'''
## 4. Segunda ley: $F = m \cdot a$

### 4.1. Lo que dice

$$F = m \cdot a$$

| Letra | Qué es | Unidad |
|---|---|---|
| $F$ | La **suma** de todas las fuerzas, con su signo | newton (N) |
| $m$ | La masa | kilogramo (kg) |
| $a$ | La aceleración que resulta | m/s² |

Con las unidades se ve qué es un newton: la fuerza que hace que **1 kilo** gane **1 metro por segundo cada segundo**. Es decir, $1 \text{ N} = 1 \text{ kg} \cdot \text{m/s}^2$.

Y con C0.3 sabes despejarla. Son tres preguntas distintas con la misma ecuación:

| Pregunta | Despejada | Dónde la has usado |
|---|---|---|
| ¿Cómo responderá? | $a = F / m$ | P1.3, apartado 4 |
| ¿Cuánta masa tiene? | $m = F / a$ | P1.3, apartado 6 |
| ¿Cuánto tengo que empujar? | $F = m \cdot a$ | Ahora mismo |

La tercera es la que más usa un robot. Quiere que algo se mueva **de cierta manera**, y tiene que decidir la fuerza.
'''), *turno('''
Un dedo tiene que llevar un cubo de **0,3 kilos** desde parado hasta **2 metros por segundo** en **una décima de segundo**. ¿Con qué fuerza tiene que empujar?
''', '''fuerza = ...
comprueba(fuerza, 6)
if fuerza is not ...:
    abrir_carril(0.3)
    print("El simulador, con tu fuerza durante 0,1 s: llega a", con_coma(empujar(fuerza, 0.1)[-1, 2], 2), "m/s")''', [
    '''fuerza = 0.3 * (2 / 0.1)'''],
    "Primero la aceleración: pasa de 0 a 2 metros por segundo en 0,1 segundos. Después, por la masa.",
    "Tiene que ganar 20 m/s cada segundo, y con 0,3 kilos son 6 newtons: lo mismo que sostener 600 gramos.",
    titulo="¿Cuánto empujo?"), md(r'''
### 4.2. El simulador, otra vez

En P1.2 escribiste un simulador de dos líneas, y la gravedad estaba puesta a mano. Ya puedes escribirlo entero. En cada paso:

1. **Sumar** todas las fuerzas.
2. **Aceleración** = suma / masa.
3. Velocidad nueva = velocidad + aceleración × paso.
4. Posición nueva = posición + velocidad nueva × paso.

Los pasos 3 y 4 ya los tenías. El 1 y el 2 son los que faltaban en C0.1, donde dijimos: «esta parte necesita física que llega en la etapa 1». Es esta. En los temas 1.4 y 1.5 solo cambiará **qué fuerzas** se suman.
'''), md(r'''
## 5. Peso, masa y básculas

### 5.1. Una báscula no mide tu masa

Una báscula de baño mide **cuánto la aprietas**, es decir, una fuerza, en newtons. Pero en la pantalla pone kilos. ¿Cómo lo hace? Divide entre 9,81, porque supone que estás en la Tierra.
'''), *turno('''
Una persona de **70 kilos** se lleva su báscula a la **Luna**, donde la gravedad es 1,62. ¿Qué número leerá? Primero, cuánto aprieta allí la báscula; después, lo que hace la báscula con esa fuerza. Redondea a 1 decimal.
''', '''lee = ...
comprueba(lee, 11.6)''', ['''lee = round(70 * 1.62 / 9.81, 1)'''],
    "Aprieta con su peso en la Luna: 70 × 1,62 newtons. Y la báscula lo divide entre 9,81.",
    "No ha adelgazado: su masa sigue siendo de 70 kilos, y chocar con ella dolería igual que en la Tierra. Lo que ha cambiado es cuánto tira el planeta.",
    titulo="Pesarse en la Luna"), md(r'''
### 5.2. ¿Y cómo se mide la masa?

Con la segunda ley: empujando y viendo cuánto acelera. Es lo que hizo la mano en P1.3, y funciona igual en la Luna, en Júpiter o flotando en el espacio. En la Estación Espacial, los astronautas se «pesan» así: un aparato tira de ellos con una fuerza conocida y mide cómo responden.

> **Para recordar:** el peso se nota al **levantar**; la masa, al **mover y al frenar**.

**Buen sitio para parar.**
'''), md(r'''
## 6. Tercera ley: quien empuja es empujado

### 6.1. El suelo empuja

En P1.3 viste que, si tiras poco de un cubo apoyado, no pasa nada. Las fuerzas tienen que sumar cero, así que **alguien pone la que falta**: el suelo.

```text
         ▲ tú: 1 N    ▲ el suelo: lo que falte
         │            │
        ┌──────────────┐
        │    0,2 kg    │        1 + suelo − 1,96 = 0     →     suelo = 0,96 N
        └──────────────┘
               │
               ▼ peso: 1,96 N
```

A la fuerza con la que una superficie empuja a lo que la toca se le llama **fuerza normal**. «Normal» quiere decir aquí «en perpendicular»: siempre empuja hacia fuera de la superficie. Y tiene una rareza: el suelo **empuja, pero nunca tira**. No puede ser negativa.
'''), *turno('''
Escribe cuánto empuja el suelo a un cubo de esa masa cuando tiras de él hacia arriba con esa fuerza. Si tiras más que el peso, el suelo ya no lo toca: la respuesta es 0, y nunca un número negativo.

La celda lo compara con lo que MuJoCo mide **en los contactos** entre el cubo y el suelo.
''', '''def empuje_del_suelo(fuerza, masa):
    return ...

comprueba(limpio(empuje_del_suelo(1, 0.2)), 0.962)
comprueba(empuje_del_suelo(5, 0.2), 0)
if empuje_del_suelo(1, 0.2) is not ...:
    for fuerza in [0, 1, 1.9, 3]:
        print(f"tiras con {con_coma(fuerza)} N | tu cuenta: {con_coma(empuje_del_suelo(fuerza, 0.2), 3)} | el contacto mide: {con_coma(empuje_que_mide_el_suelo(fuerza, 0.2), 3)}")''', [
    '''    return max(0, masa * 9.81 - fuerza)'''],
    "Lo que falta es el peso menos tu fuerza. Para que nunca baje de cero, `max(0, ...)`, el truco de recortar de Py0.2.",
    "Coincide hasta la milésima. Ese número, la fuerza de un contacto, es exactamente lo que notará la yema de la mano cuando le pongamos tacto, en el tema 4.1.",
    titulo="El empuje del suelo"), md(r'''
### 6.2. Las fuerzas van de dos en dos

> **Si una cosa empuja a otra, la otra la empuja a ella con la misma fuerza y en sentido contrario.**

El cubo aprieta el suelo, y el suelo aprieta el cubo. Tú empujas una pared, y la pared te empuja a ti: si llevas patines, sales hacia atrás. En P1.3, el dedo empujaba el cubo de medio kilo y **el cubo frenaba el dedo**.

Se ve muy bien en un choque. El cubo rojo, de 200 gramos, va a 1 metro por segundo contra el verde, de 600, que está quieto:
'''), code('''rojo, verde = choque(0.2, 0.6, video=True)
print("Después del choque: el rojo va a", con_coma(rojo, 3), "y el verde, a", con_coma(verde, 3), "m/s")
print("El rojo ha cambiado", con_coma(rojo - 1, 3), "| el verde,", con_coma(verde, 3))
print("Masa × cambio, el rojo: ", con_coma(0.2 * (rojo - 1), 4))
print("Masa × cambio, el verde:", con_coma(0.6 * verde, 4))'''), md(r'''
Han cambiado de velocidad muy distinto: el rojo, tres veces más que el verde. Pero al multiplicar por la masa sale **el mismo número con el signo contrario**.

Tiene que ser así. Se han empujado con la misma fuerza y durante el mismo tiempo, así que:

$$\text{fuerza} \times \text{tiempo} = \text{masa} \times \text{cambio de velocidad}$$

(Es la segunda ley, con la aceleración escrita como «cambio de velocidad entre tiempo».) El triple de masa, un tercio del cambio. No sabemos cuánta fuerza hubo en el golpe, ni cuánto duró, y **no hace falta**: lo que gana uno lo pierde el otro.
'''), *turno('''
Usa esa regla para predecir otro choque. El rojo tiene **0,5 kilos**, el verde **0,1**, y sabemos que el rojo ha pasado de 1 m/s a **0,815**. ¿A qué velocidad sale el verde, que estaba quieto? Redondea a 2 decimales.
''', '''verde_previsto = ...
comprueba(verde_previsto, 0.93)
if verde_previsto is not ...:
    print("En el simulador, el verde sale a", con_coma(choque(0.5, 0.1)[1], 2))''', [
    '''verde_previsto = round(0.5 * (1 - 0.815) / 0.1, 2)'''],
    "Lo que ha perdido el rojo es 0,5 × (1 − 0,815). El verde ha ganado eso mismo, y su masa es 0,1: divide.",
    "La diferencia en la última cifra es porque 0,815 ya venía redondeado. El ligero sale más deprisa que el pesado que le dio: por eso una pelota vuela más rápido que la raqueta.",
    titulo="Lo que gana uno lo pierde el otro"), md(r'''
### 6.3. Por qué esto es el tacto

Si el objeto no empujara de vuelta, **no podrías sentirlo**. Lo que notas en la yema al tocar una mesa es la tercera ley: aprietas, y te aprietan.

La próxima vez que cojas un vaso, fíjate: sabes que lo tienes agarrado porque te empuja los dedos. Una mano sin ese sentido tendría que averiguarlo todo mirando. Vamos a ver qué tal se le da.
'''), md(r'''
## 7. Lo que ve la mano: la fuerza casi no se ve

### 7.1. Tres fotos para una aceleración

Para ver dónde está algo basta una foto. Para la velocidad, dos. Para la **aceleración** hacen falta **tres**: con las dos primeras se saca una velocidad; con las dos últimas, otra; y se mira cuánto ha cambiado.

```text
   foto 0        foto 1        foto 2
     x0            x1            x2
      └─ velocidad ─┘└─ velocidad ─┘
         (x1−x0)/h      (x2−x1)/h
              └── aceleración ──┘
```

$$a = \frac{\dfrac{x_2 - x_1}{h} - \dfrac{x_1 - x_0}{h}}{h} = \frac{x_2 - 2 x_1 + x_0}{h^2}$$

Fíjate en el $h^2$ de abajo: se divide **dos veces** entre el tiempo.
'''), *turno('''
Escribe esa fórmula. La celda la prueba con una grabación del carril: un cubo de medio kilo empujado con 1 newton, cuya aceleración de verdad es **2 m/s²** en todo momento.
''', '''def con_tres_fotos(x0, x1, x2, h):
    return ...

comprueba(con_tres_fotos(0, 1, 4, 1), 2.0)
if con_tres_fotos(0, 1, 4, 1) is not ...:
    vistas = grabar_empujon()
    print("entre fotos | la aceleración que ve va de… a…  (la de verdad es 2)")
    for k in [1, 5, 10, 20, 50, 100]:
        vista = con_tres_fotos(vistas[:-2 * k], vistas[k:-k], vistas[2 * k:], k * 0.002)
        print(f"{k * 2:>8} ms | de {con_coma(vista.min()):>6} a {con_coma(vista.max()):>6}")''', [
    '''    return (x2 - 2 * x1 + x0) / h ** 2'''],
    "Es la fórmula de la derecha, tal cual. El paréntesis abraza toda la parte de arriba.",
    "La prueba usa los cuadrados, 0, 1 y 4: su derivada es $2x$, y la derivada de eso, 2. Y ahora mira lo que sale con las fotos muy juntas.",
    titulo="Ver la aceleración"), md(r'''
Con fotos cada 2 milésimas, el ojo cree que la aceleración va de cientos hacia un lado a cientos hacia el otro. La de verdad es 2, sin moverse.

Es el problema de C1.1, **al cuadrado**. El ojo falla en media columna, unos 2 milímetros, y ahora se divide entre $h$ dos veces. Hay que separar las fotos una o dos décimas de segundo para que salga algo parecido a 2, y para entonces el momento ya ha pasado.

| Para saber… | hacen falta | el error del ojo se divide entre |
|---|---|---|
| dónde está | 1 foto | nada |
| a qué velocidad va | 2 fotos | $h$ |
| qué fuerza recibe | 3 fotos | $h^2$ |

### 7.2. La conclusión

**La cámara es muy buena diciendo dónde están las cosas, regular diciendo cómo se mueven y malísima diciendo con qué fuerza se tocan.** Y agarrar es, sobre todo, cuestión de fuerza: un huevo se rompe o se cae por diferencias que en una foto no se ven.

En P1.3 la mano consiguió pesar mirando porque hizo trampa: la fuerza la **ponía ella**, y la mantuvo fija durante medio segundo entero. Cuando la fuerza cambie en un instante, como al tocar, no le servirá.

Por eso en la etapa 4 le daremos **otro sentido**. El tacto mide la fuerza directamente, sin restar fotos. Y entonces tendrá dos sentidos que no siempre dicen lo mismo, y tendrá que aprender a unirlos.

> **Para recordar:** la vista dice dónde. El tacto dice cuánto.
'''), md(r'''
## 8. Errores típicos

| Error | Ejemplo mal hecho | Cómo es |
|---|---|---|
| Creer que hace falta fuerza para seguir moviéndose | «Si no lo empujo, se para» | Se para si algo lo frena |
| Decir el peso en kilos | «Pesa 2 kilos» | En la calle vale. En una cuenta, 2 kilos es la **masa**; el peso son 19,6 N |
| Usar una sola fuerza en $F = m \cdot a$ | $a = F / m$ al levantar | La $F$ es la **suma**: hay que restar el peso |
| Mezclar gramos y newtons | $6 / 200$ | La masa, en kilos: $6 / 0{,}2$ |
| Creer que en un choque el pequeño recibe más fuerza | | Reciben **la misma**. El pequeño cambia más de velocidad porque tiene menos masa |
| Pensar que la acción y la reacción se anulan | «Entonces nada se movería» | Actúan sobre cosas **distintas**: una sobre el cubo y otra sobre el dedo |

## 9. Qué está simplificado

- **Todo va en una sola línea**: arriba y abajo, o izquierda y derecha. Con fuerzas en diagonal hacen falta vectores, en el tema 3.6.
- **El carril no roza.** En el mundo real, casi todo roza. El rozamiento es el tema 4.4.
- **Los cubos no giran.** Empujar una caja por una esquina, además de moverla, la hace girar. Es el par, en el 6.1.
- **Los choques de MuJoCo son un poco blandos**: los cubos se hunden una pizca uno en el otro mientras se empujan. Cuánto rebotan depende de ajustes del simulador, y en un robot real hay que medirlos. Que lo que gana uno lo pierde el otro, en cambio, se cumple siempre.
- **Las leyes de Newton** fallan para cosas rapidísimas, cercanas a la velocidad de la luz, o diminutas, como un átomo. Para un robot son perfectas.
'''), md(r'''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G y los del cubo y el carril son los de P1.3. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `empujar_y_soltar()` | Pone la fuerza durante 0,2 segundos y después la deja en 0. Dibuja la velocidad |
| `empuje_que_mide_el_suelo(fuerza, masa)` | Espera un segundo a que todo se asiente y suma la fuerza de cada contacto. Un cubo apoyado toca el suelo en cuatro puntos, sus esquinas |
| `mujoco.mj_contactForce(modelo, datos, i, una)` | Escribe en la tabla `una` la fuerza del contacto número `i`. El primer número es la fuerza normal |
| `choque(masa_rojo, masa_verde)` | Un carril con dos cubos. Devuelve sus velocidades después de 0,8 segundos |
| `grabar_empujon()` | Empuja y hace una foto **en cada paso**: 301 fotos |

| En las celdas | Qué es |
|---|---|
| `vistas[:-2 * k], vistas[k:-k], vistas[2 * k:]` | Las tres fotos de cada trío, para todos los instantes a la vez: la primera, la de en medio y la última |
'''), md(r'''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Primera ley (inercia) | Sin fuerza, la velocidad no cambia |
| Segunda ley | $F = m \cdot a$, con la **suma** de las fuerzas |
| Tercera ley (acción y reacción) | Si A empuja a B, B empuja a A igual y al revés |
| Newton (N) | La fuerza que da a 1 kilo una aceleración de 1 m/s² |
| Fuerza normal | La que hace una superficie contra lo que la toca, en perpendicular |
| Equilibrio | Cuando las fuerzas suman cero |
| Cantidad de movimiento | Masa × velocidad. En un choque, lo que pierde uno lo gana el otro |

**Has terminado el tema 1.3.** Los cubos de hoy iban en línea recta. Los dedos no: **giran**. **Sigue en P1.4**, con el movimiento más parecido a un dedo que existe: un péndulo.
''')]
