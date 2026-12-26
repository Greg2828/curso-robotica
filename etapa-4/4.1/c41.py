"""El cuaderno C4.1: contacto, fuerza normal, palanca y presión. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno
from comun3 import HECHO

EXTRA = '''
# --- R. Lo que usa este cuaderno: tres mundos pequeños, y mirar dentro de un contacto ---
CIELO = """<mujoco><worldbody><light pos="0 0 3"/><geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>"""
CUBO_ROJO = """<body name="cubo" pos="SITIO"><freejoint name="cubo"/>
<geom name="cubo" type="box" size="0.05 0.05 0.05" mass="KILOS" rgba="1 0.05 0.05 1" priority="1" solref="BLANDO 1" friction="1 0.005 0.0001"/></body>"""

def abrir_rampa(grados, kilos=0.5, blando=0.02):
    """Un cubo quieto sobre una rampa que rasca mucho, para que no resbale."""
    s, c = np.sin(np.radians(grados)), np.cos(np.radians(grados))
    abrir(CIELO + f'<geom name="tabla" type="box" size="0.4 0.06 0.01" pos="0 0 0.45" euler="0 {grados} 0" rgba="0.45 0.5 0.55 1"/>'
          + CUBO_ROJO.replace("SITIO", f"{0.06 * s} 0 {0.45 + 0.06 * c}").replace("<body name", f'<body euler="0 {grados} 0" name')
          .replace("KILOS", str(kilos)).replace("BLANDO", str(blando)) + "</worldbody></mujoco>", regla=False)
    mujoco.mj_step(modelo, datos, nstep=700)

def abrir_tablon(donde):
    """Un cubo sobre un tablón, con dos apoyos a 40 cm del centro. donde: en centímetros, hacia la derecha."""
    abrir(CIELO + """<geom name="izquierda" type="box" size="0.01 0.06 0.15" pos="-0.4 0 0.3" rgba="0.12 0.44 0.84 1"/>
<geom name="derecha" type="box" size="0.01 0.06 0.15" pos="0.4 0 0.3" rgba="0.06 0.54 0.37 1"/>
<body name="tabla" pos="0 0 0.46"><freejoint/><geom name="tabla" type="box" size="0.5 0.06 0.01" mass="0.1" rgba="0.45 0.5 0.55 1"/></body>"""
          + CUBO_ROJO.replace("SITIO", f"{donde / 100} 0 0.52").replace("KILOS", "0.5").replace("BLANDO", "0.02") + "</worldbody></mujoco>", regla=False)
    mujoco.mj_step(modelo, datos, nstep=1000)

def abrir_mesa(patas, mas_corta=0):
    """Un tablero de un kilo sobre tres o cuatro patas. La primera se puede acortar, en milímetros."""
    sitios = [(-.25, -.25), (.25, -.25), (.25, .25), (-.25, .25)] if patas == 4 else [(-.25, -.25), (.25, -.25), (0, .25)]
    bolas = "".join(f'<geom name="pata {n}" type="sphere" size="0.02" pos="{x} {y} {0.38 - (mas_corta / 1000 if n == 0 else 0)}"/>' for n, (x, y) in enumerate(sitios))
    abrir(CIELO + bolas + """<body name="tabla" pos="0 0 0.4115"><freejoint/><geom name="tabla" type="box" size="0.3 0.3 0.01" mass="1"/></body></worldbody></mujoco>""", regla=False)
    mujoco.mj_step(modelo, datos, nstep=1500)

def contacto(una, otra):
    """Mira dentro del contacto entre dos cosas. Devuelve tres números: lo que se empujan en perpendicular, lo que se
    empujan de lado (los dos en newtons) y cuánto se han hundido, en milímetros."""
    perpendicular, de_lado, hundido, nota = 0.0, np.zeros(3), 0.0, np.zeros(6)
    for n in range(datos.ncon):
        punto = datos.contact[n]
        if {modelo.geom(punto.geom1).name, modelo.geom(punto.geom2).name} == {una, otra}:
            mujoco.mj_contactForce(modelo, datos, n, nota)
            flechas = punto.frame.reshape(3, 3)
            perpendicular += float(nota[0])
            de_lado += nota[1] * flechas[1] + nota[2] * flechas[2]
            hundido = max(hundido, float(-punto.dist * 1000))
    return perpendicular, float(np.linalg.norm(de_lado)), hundido

print("Taller listo.")
'''

C = [md(r'''
# C4.1 · Qué es tocar

**Etapa 4, se toca. Cuaderno de ciencia.** Acompaña a P4.1.

## Qué vas a entender hoy

En P4.1 sumaste lo que notaban cuatro yemas y salió el peso. ¿Por qué? ¿Y saldría siempre?

1. Nadie empuja solo: las fuerzas van **de dos en dos**.
2. La **fuerza normal**: la parte que empuja en perpendicular. Es lo único que nota una yema.
3. Cuándo se equivocaría el camarero.
4. Por qué cada yema se lleva una parte distinta: la **palanca**.
5. Por qué cojean las mesas de cuatro patas y no los taburetes de tres.
6. Qué hace por dentro el simulador cuando dos cosas se tocan.

Hay cuatro «✏ Tu turno». Calcula hora y tres cuartos; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("Una cosa está quieta. ¿Qué sabes de las fuerzas que recibe?", "Que se compensan: su suma es cero (C1.3)."),
    ("¿Qué dice el producto escalar de una flecha con otra de largo 1?", "Cuánto avanza la primera en la dirección de la segunda (C3.6)."),
    ("Un palo de largo 1 está inclinado un ángulo. ¿Qué dos números dan su ancho y su alto?", "El coseno y el seno de ese ángulo (C1.4)."),
]), md('''
## 1. Preparar el taller

Hoy la mano descansa. Usamos mundos pequeños: una rampa, un tablón y una mesa.
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md('''
## 2. Nadie empuja solo

Aprieta la mesa con un dedo. Tú empujas la mesa, y la yema se te aplasta: **la mesa te empuja a ti**, con la misma fuerza y en sentido contrario. No es que la mesa «quiera». Un contacto es una sola cosa vista desde dos lados.

```text
          tu dedo
             │  ▲
   lo que    │  │   lo que
   haces tú  ▼  │   notas tú
        ═════════════  mesa
```

Es la **tercera ley de Newton**, la que faltaba en C1.3. Por eso un sensor en la yema sirve para pesar: el peso de la bandeja la empuja contra la yema, y la yema nota exactamente eso.
'''), code('''abrir_rampa(0)
empuje, de_lado, hundido = contacto("tabla", "cubo")
print("El cubo pesa", con_coma(0.5 * 9.81, 2), "newtons")
print("La tabla y el cubo se empujan con", con_coma(empuje, 2), "newtons")
mediapy.show_image(foto(), width=380)'''), md('''
## 3. La parte que empuja de frente

Ahora la tabla se inclina. El peso sigue tirando hacia **abajo**, pero la tabla ya no está justo debajo. El peso hace dos trabajos a la vez: una parte **aprieta** el cubo contra la tabla y otra lo **arrastra** cuesta abajo.
'''), code('''fotos = []
for grados in [0, 15, 30]:
    abrir_rampa(grados)
    empuje, de_lado, _ = contacto("tabla", "cubo")
    fotos.append(foto())
    print(f"{grados:>2} grados: aprieta {con_coma(empuje, 2)} newtons, y arrastra {con_coma(de_lado, 2)}")
mediapy.show_images(fotos, titles=["0 grados", "15 grados", "30 grados"], width=330)'''), md(r'''
A la parte que aprieta se la llama **fuerza normal**. «Normal» aquí no quiere decir corriente: en geometría significa **perpendicular**. A la otra se la llama **tangencial**: la que va a lo largo de la superficie.

Para calcular la normal hace falta la flecha **n**, que sale de la tabla en perpendicular y mide 1. Y después, un producto escalar:

$$N = \text{peso} \cdot \vec{n} \qquad\qquad T = \text{lo que queda}$$

```text
        n                    n: perpendicular a la tabla, de largo 1
         \\                   peso: siempre hacia abajo
          \\  ▄▄
           \\▐██▌ ·           N: lo que el peso empuja contra la tabla
         ___▀▀│   · ·  T     T: lo que lo arrastra
              ▼ peso
```
'''), *turno('''
`peso` y `n` son flechas de dos números: hacia la derecha y hacia arriba. El peso apunta hacia abajo y `n`, hacia arriba, así que el producto escalar sale negativo: cámbiale el signo.

Después, `T` es lo que le falta al peso cuando le quitas la parte normal. La flecha normal es `-N * n`.
''', '''def en_dos_partes(peso, n):
    N = ...
    if N is ...: return ...
    T = ...
    return N, float(np.linalg.norm(T))

for grados in [0, 15, 30]:
    a = np.radians(grados)
    n = np.array([np.sin(a), np.cos(a)])
    partes = respuesta_de(en_dos_partes, np.array([0, -4.905]), n)
    abrir_rampa(grados)
    comprueba(numeros(partes, 1), numeros(contacto("tabla", "cubo")[:2], 1))''', [
    '''    N = float(-(peso @ n))''',
    '''    T = peso - (-N * n)'''],
    "`-(peso @ n)` y `peso - (-N * n)`. Lo segundo es una flecha, y la última línea mide su largo.",
    "Lo comparas con lo que mide el simulador dentro del contacto, y coincide. Si lo miras despacio, $N$ es el peso por el **coseno** de la inclinación, y $T$, el peso por el **seno**. Son el ancho y el alto de C1.4.",
    titulo="Partir una fuerza en dos"), md('''
## 4. Cuándo se equivoca el camarero

El sensor de la yema solo nota la parte normal. En P4.1 la bandeja estaba casi plana y daba igual. Pero si se inclina, parte del peso se va de lado, y la báscula **pesa de menos**. ¿Cuánto se puede inclinar?
'''), *turno('''
La báscula nota el peso por el coseno. Escribe qué porcentaje pierde con esa inclinación: `(1 - coseno) * 100`. Recuerda pasar los grados a radianes.
''', '''def porcentaje_perdido(grados):
    return ...

comprueba(limpio(respuesta_de(porcentaje_perdido, 60), 1), 50.0)
if hecho(porcentaje_perdido, 1):
    grados = np.arange(0, 31)
    plt.figure(figsize=(7, 3.2))
    plt.plot(grados, porcentaje_perdido(grados), color=ROJO, linewidth=2)
    plt.axhline(5, color=GRIS, linestyle=":")
    plt.text(1, 5.3, "el 5 % que pedía el hito", fontsize=9, color="#3b444b")
    plt.xlabel("inclinación de la bandeja (grados)")
    plt.ylabel("peso que se pierde (%)")
    plt.show()
    print("Con 2 grados pierde un", con_coma(porcentaje_perdido(2), 2), "%. El primero que pasa del 5 % es", int(grados[porcentaje_perdido(grados) > 5][0]), "grados")''', [
    '''    return (1 - np.cos(np.radians(grados))) * 100'''],
    "`(1 - np.cos(np.radians(grados))) * 100`.",
    "Sorprende lo plana que empieza la curva: hasta diez grados casi no se pierde nada. Por eso en P4.1, con la bandeja a dos grados, ni se notó. El coseno perdona los ángulos pequeños y castiga los grandes.",
    titulo="Lo que se pierde al inclinar"), md('''
> **Para recordar:** un sensor de presión no mide el peso. Mide lo que empuja **en perpendicular a él**. Las dos cosas coinciden cuando la superficie está plana.

**Buen sitio para parar.**
'''), md('''
## 5. La palanca: quién se lleva más

Dos personas llevan un sofá. Si el peso está en medio, mitad y mitad. Si está más cerca de una, esa sufre más. Todo el mundo lo sabe; vamos a ponerle números.

El cubo está sobre un tablón con dos apoyos, a 40 centímetros del centro cada uno.
'''), code('''plt.figure(figsize=(7, 3.2))
sitios, izquierda, derecha = [-30, -20, -10, 0, 10, 20, 30], [], []
for donde in sitios:
    abrir_tablon(donde)
    izquierda.append(contacto("izquierda", "tabla")[0] - 0.49)            # se descuenta lo que pesa el tablón
    derecha.append(contacto("derecha", "tabla")[0] - 0.49)
plt.plot(sitios, izquierda, "o-", color=AZUL, label="apoyo izquierdo")
plt.plot(sitios, derecha, "o-", color=VERDE, label="apoyo derecho")
plt.xlabel("dónde está el cubo (centímetros)")
plt.ylabel("lo que aguanta (newtons)")
plt.legend()
plt.show()
mediapy.show_image(foto(), width=380)'''), md('''
Dos rectas que se cruzan en el centro. Y en todos los sitios suman lo mismo: el peso del cubo.

La regla sale de que el tablón **no gira**. Lo que hace girar no es la fuerza sola, sino la fuerza **por su distancia** al punto de giro: es la fuerza de giro de C2.2. Pon el dedo en el apoyo izquierdo e imagina que el tablón gira ahí. El cubo lo hace girar hacia un lado; el apoyo derecho, hacia el otro. Si está quieto, empatan:

```text
   peso × distancia del cubo al apoyo izquierdo  =  derecha × distancia entre los apoyos
```
'''), *turno('''
Despeja cuánto aguanta el apoyo derecho. El cubo está a `donde + 40` centímetros del apoyo izquierdo, y entre los dos hay 80.
''', '''def apoyo_derecho(peso, donde):
    return ...

comprueba(limpio(respuesta_de(apoyo_derecho, 8, 0)), 4.0)
if hecho(apoyo_derecho, 1, 1):
    for donde, medido in zip(sitios, derecha):
        print(f"cubo en {donde:>3}: calculado {con_coma(apoyo_derecho(4.905, donde), 2)} | medido {con_coma(medido, 2)}")''', [
    '''    return peso * (donde + 40) / 80'''],
    "`peso * (donde + 40) / 80`.",
    "Dale la vuelta y tienes P4.1: si sabes lo que aguanta cada apoyo, sabes **dónde está el cubo**. La mano lo aprendió con ocho ejemplos y mínimos cuadrados. Funcionó con tan pocos porque la regla de verdad es así de simple: una mezcla.",
    titulo="La regla de la palanca"), md('''
## 6. Por qué cojean las mesas

Un tablero de un kilo, primero con cuatro patas y luego con tres. Acortamos **una** de ellas la décima parte de un milímetro: el grosor de un papel.
'''), code('''for patas in [4, 3]:
    for corta in [0, 0.1, 1]:
        abrir_mesa(patas, corta)
        aguantan = [contacto(f"pata {n}", "tabla")[0] for n in range(patas)]
        print(f"{patas} patas, la primera {con_coma(corta)} mm más corta:", "  ".join(con_coma(a, 2) for a in aguantan), "| suman", con_coma(sum(aguantan), 2))
    print()'''), md('''
Con **tres** patas da igual: el reparto no cambia. Con **cuatro**, un papel ya mueve una cuarta parte de la carga de una pata a otra, y con un milímetro la mesa se apoya en dos esquinas opuestas y las otras dos no trabajan. Cojea.

La razón son las cuentas. Para que un tablero esté quieto hay que cumplir **tres** cosas: que no caiga, que no vuelque hacia delante y que no vuelque hacia el lado. Tres ecuaciones.

- Con tres patas hay tres incógnitas: **una sola solución**.
- Con cuatro, sobra una: hay **infinitos repartos** que la dejan quieta. Cuál toca depende de detalles diminutos.

Tu bandeja de P4.1 tenía cuatro yemas. O sea que cojeaba. ¿Y por qué salió bien? Porque los dedos son blandos: cada motor es un muelle, y al ceder, los cuatro acaban tocando. Y porque la suma, y el punto de equilibrio, **no dependen** de cómo se repartan.

> **Para recordar:** para agarrar algo con seguridad hacen falta al menos tres contactos bien puestos. Los que pasan de ahí ayudan, pero nadie sabe de antemano cuánto lleva cada uno. En la etapa 6 vivirás de esto.
'''), md('''
## 7. Fuerza no es presión

Un tacón de aguja marca el parqué, y una bota no, aunque la persona pese lo mismo. Lo que marca no es la fuerza: es la fuerza **repartida en cuánto suelo**. Eso es la **presión**.
'''), *turno('''
Presión = fuerza / superficie. Escríbela, con la fuerza en newtons y la superficie en centímetros cuadrados.
''', '''def presion(fuerza, superficie):
    return ...

comprueba(limpio(respuesta_de(presion, 10, 4)), 2.5)
if hecho(presion, 1, 1):
    for cosa, fuerza, superficie in [("Una bota, con una persona de 60 kilos", 589, 200), ("Un tacón de aguja, la misma persona", 589, 1),
                                     ("La yema de la mano con 1 newton", 1, 1), ("Un alfiler con 1 newton", 1, 0.0001)]:
        print(f"{cosa:<40} {con_coma(presion(fuerza, superficie), 0):>6} newtons por centímetro cuadrado")''', [
    '''    return fuerza / superficie'''],
    "Una división.",
    "Con la misma fuerza, el alfiler aprieta diez mil veces más que la yema. El sensor de P4.1 no distingue uno de otro: suma todo lo que empuja y pierde el reparto. Una piel con muchos puntitos, como la tuya, sí lo sabría.",
    titulo="El tacón y la bota"), md('''
## 8. Dentro del simulador: un contacto es un muelle

En el mundo real, al apretar dos cosas, las dos se aplastan un poquito. En MuJoCo son piezas rígidas, que no se aplastan. Lo que hace es dejarlas **meterse una en otra** una pizca, y empujarlas hacia fuera, más cuanto más se metan. O sea, un muelle con freno, como los de P1.5.
'''), code('''for blando, nombre in [(0.02, "blando"), (0.005, "duro   ")]:
    for kilos in [0.1, 0.5, 5]:
        abrir_rampa(0, kilos, blando)
        empuje, _, hundido = contacto("tabla", "cubo")
        print(f"Contacto {nombre} | cubo de {con_coma(kilos)} kilos | se empujan {con_coma(empuje, 2):>6} N | se hunde {con_coma(hundido, 3)} mm")'''), md('''
El contacto blando se hunde más o menos lo que mide de grueso un pelo, y el duro, quince veces menos. Y ahora fíjate en algo **que no pasa en el mundo real**: el cubo de cinco kilos se hunde **lo mismo** que el de cien gramos. MuJoCo ajusta la dureza del muelle a la masa de lo que apoya, porque así la simulación no explota (C1.5).

La fuerza sale bien, y es lo que usamos. Pero si algún día quieres saber cuánto se aplasta una fresa, este simulador no te lo va a decir.
'''), md('''
## 9. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| «El sensor mide el peso» | Falla al inclinarse | Mide la fuerza normal |
| Repartir el peso a partes iguales | Casi nunca es así | Depende de la distancia: la palanca |
| Confundir fuerza y presión | Rompes un huevo con «poca fuerza» | Presión es fuerza entre superficie |
| Creerse el reparto entre cuatro apoyos | Un papel lo cambia | Fíate de la suma y del punto de equilibrio |

## 10. Qué está simplificado

- **La bandeja estaba quieta.** Si la mano sube deprisa, las yemas notan más que el peso, como tú en un ascensor. Esa parte es la segunda ley de C1.3.
- **El contacto real** entre goma y cristal ocupa una mancha que crece al apretar. Aquí son unos pocos puntos.
- **La superficie de la yema** en la tabla de presiones, un centímetro cuadrado, está puesta a ojo.
'''), md('''
## 11. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de la etapa 1. Lo nuevo está en R.

| Orden | Qué hace |
|---|---|
| `abrir_rampa`, `abrir_tablon`, `abrir_mesa` | Escriben el texto de un mundo, lo abren y dejan pasar un rato |
| `contacto(una, otra)` | Recorre los puntos en que se tocan y suma sus fuerzas |
| `mujoco.mj_contactForce(...)` | Las fuerzas de un punto: primero la normal y luego las dos de lado |
| `punto.frame` | Las tres flechas del contacto: la perpendicular y las dos que van por la superficie |
| `punto.dist` | La distancia entre las dos cosas. Si es negativa, se han metido una en otra |
'''), md('''
## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Fuerza normal | La parte de una fuerza que empuja en perpendicular a la superficie |
| Fuerza tangencial | La parte que va a lo largo de la superficie |
| Tercera ley de Newton | Si algo empuja a otra cosa, recibe lo mismo de vuelta |
| Presión | Fuerza repartida entre la superficie que toca |
| Indeterminado | Que tiene más incógnitas que ecuaciones, y muchas soluciones |

**Sigue en P4.2.** Hoy los sensores eran perfectos. Los de verdad tiemblan todo el rato, y una mano que se cree cada temblor se vuelve loca.
''')]
