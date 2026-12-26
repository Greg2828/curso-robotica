"""El cuaderno C1.4: ángulos, grados y radianes, seno y coseno. Lo monta generar_cuadernos.py."""
from comun import CARRIL, CUBO, MUNDOS, PENDULO
from cuaderno import CORRECTOR, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- H. Lo que usa este cuaderno ---
def desenrollar(angulos=(30, 90, 210, 330)):
    """Un punto que da la vuelta a un círculo de radio 1 y, a la derecha, su altura según lo que ha girado."""
    figura, (circulo, onda) = plt.subplots(1, 2, figsize=(11, 3.9), sharey=True, gridspec_kw={"width_ratios": [1, 2.1]})
    vuelta = np.radians(np.arange(0, 361))
    circulo.plot(np.cos(vuelta), np.sin(vuelta), color=GRIS, linewidth=1.5)
    circulo.set_aspect("equal")
    circulo.set_title("un punto que da la vuelta")
    onda.plot(np.degrees(vuelta), np.sin(vuelta), color=GRIS, linewidth=1.5)
    onda.set_xticks(range(0, 361, 90))
    onda.set_xlabel("cuánto ha girado (grados)")
    onda.set_title("su altura")
    for grados, color in zip(angulos, [ROJO, AZUL, VERDE, "#b45f06"]):
        a = np.radians(grados)
        circulo.plot([0, np.cos(a)], [0, np.sin(a)], color=color, linewidth=1.2)
        circulo.plot(np.cos(a), np.sin(a), "o", color=color, markersize=9)
        onda.plot([grados, grados], [0, np.sin(a)], color=color, linewidth=1.2)
        onda.plot(grados, np.sin(a), "o", color=color, markersize=9)
        onda.text(grados + 8, np.sin(a), f"{grados}°", color=color, va="center")
    plt.show()

def el_radian():
    """Un círculo con un trozo de borde que mide lo mismo que el radio."""
    figura, cuadro = plt.subplots(figsize=(4.4, 4.4))
    vuelta = np.radians(np.arange(0, 361))
    cuadro.plot(np.cos(vuelta), np.sin(vuelta), color="#c5ccd1", linewidth=2)
    trozo = np.linspace(0, 1, 50)
    cuadro.plot([0, 1], [0, 0], color=AZUL, linewidth=4)
    cuadro.plot([0, np.cos(1)], [0, np.sin(1)], color=GRIS, linewidth=1.5)
    cuadro.plot(np.cos(trozo), np.sin(trozo), color=ROJO, linewidth=5)
    cuadro.text(0.5, -0.12, "un radio", color=AZUL, ha="center", fontsize=11)
    cuadro.text(0.97, 0.55, "otro radio,\\nenrollado en el borde", color=ROJO, fontsize=11)
    cuadro.text(0.22, 0.13, "1 radián", fontsize=11)
    cuadro.set_aspect("equal")
    cuadro.set_xlim(-1.1, 1.9)
    cuadro.axis("off")
    plt.show()

def seno_y_coseno():
    """Las dos ondas, en una vuelta entera."""
    grados = np.arange(0, 361)
    plt.figure(figsize=(8, 3.5))
    plt.plot(grados, np.sin(np.radians(grados)), color=ROJO, linewidth=2)
    plt.plot(grados, np.cos(np.radians(grados)), color=AZUL, linewidth=2)
    plt.text(96, 1.04, "seno", color=ROJO, ha="left")
    plt.text(332, 1.04, "coseno", color=AZUL, ha="left")
    plt.axhline(0, color="#5f6b73", linewidth=0.8)
    plt.xticks(range(0, 361, 45))
    plt.ylim(-1.1, 1.2)
    plt.xlabel("ángulo (grados)")
    plt.show()

def cuanto_falla_el_ojo(grados):
    """Coloca el péndulo en 17 ángulos alrededor de ese y calcula el ángulo de tres maneras: con la fila, con la columna y con las dos.
    Devuelve los tres errores medios, en grados."""
    con_fila, con_columna, con_las_dos = [], [], []
    for poco in np.linspace(-4, 4, 17):
        de_verdad = grados + poco
        girar_a(de_verdad)
        columna_vista, fila_vista = buscar_yema(foto(), "indice")
        lado, bajada = (columna_vista - 239.5) * METROS_POR_COLUMNA, 0.7 - altura_de(fila_vista)
        por_bajada = np.degrees(np.arccos(np.clip(bajada / 0.4, -1, 1)))
        por_lado = np.degrees(np.arcsin(np.clip(lado / 0.4, -1, 1)))
        con_fila.append(abs(por_bajada - abs(de_verdad)))
        con_columna.append(abs(por_lado - min(de_verdad, 180 - de_verdad)))
        con_las_dos.append(abs(np.degrees(np.arctan2(lado, bajada)) - de_verdad))
    return [float(np.mean(errores)) for errores in (con_fila, con_columna, con_las_dos)]

print("Taller listo.")
'''

C = [md(r'''
# C1.4 · Ángulos, radianes, seno y coseno

**Etapa 1, un mundo con física. Cuaderno de ciencia.** Acompaña a P1.4, donde el dedo resultó ser un péndulo.

## Qué vas a entender hoy

En P1.4 usaste el seno y el coseno como quien usa un mando a distancia: pulsas y funciona. Hoy lo abrimos.

1. Qué es un **radián** y de dónde salen los famosos 57,3 grados.
2. Por qué el seno, si lo dibujas, es una **onda**.
3. El teorema de **Pitágoras**, y cómo saber lo largo que es algo por lo que se va de lado y de alto.
4. La derivada del seno, que te debía desde C1.1.
5. La fuerza que mueve un péndulo, con tu propio simulador.

Y para terminar, por qué el ojo de la mano necesita la fila **y** la columna, y no se arregla con una sola.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 5 es buen sitio para parar.
'''), recuerda([
    ("Con el péndulo colgando, ¿qué es el seno y qué es el coseno?", "El seno, lo que la punta se va de lado; el coseno, lo que queda por debajo. Los dos, con un palo de 1 metro."),
    ("Con el dedo tumbado, los papeles se cambiaban. ¿Cómo se sabe cuál es cuál?", "Mirando el ángulo 0: el que es todo es el coseno, y el que es nada, el seno."),
    ("¿Qué dice la segunda ley de Newton?", "Fuerza = masa × aceleración. Y la fuerza es la suma de todas, con su signo."),
]), md('''
## 1. Preparar el taller

El de siempre. Espera a leer «Taller listo».
'''), code(TALLER + MUNDOS + CUBO + CARRIL + PENDULO + CORRECTOR + EXTRA, True), md(r'''
## 2. Verlo: una vuelta, desenrollada

A la izquierda, un punto que da la vuelta a un círculo, como la válvula de una rueda. Empieza a la derecha y sube. A la derecha, **su altura** según lo que lleva girado.
'''), code('desenrollar()'), md(r'''
**Qué acabas de ver.** Sube, llega arriba a los 90 grados, baja, cruza el centro a los 180, toca fondo a los 270 y vuelve a empezar. Esa curva es **el seno**. No es un dibujo raro que alguien inventó: es la altura de algo que da vueltas.

Por eso aparece en todas partes donde algo gira o va y viene: una rueda, un péndulo, un dedo, un muelle, una nota de guitarra.
'''), md(r'''
## 3. El radián

### 3.1. ¿Por qué 360?

Una vuelta son 360 grados porque así lo dejaron los astrónomos antiguos: 360 se parte bien entre 2, 3, 4, 5, 6, 8, 9, 10 y 12, y se acerca a los días del año. Es cómodo, pero es una **costumbre**. Podrían haber sido 100 o 400.

Para hacer cuentas hay una unidad que no se inventa nadie, porque está en el propio círculo. Coge una cuerda tan larga como el radio y enróllala en el borde:
'''), code('el_radian()'), md(r'''
El ángulo que abarca esa cuerda es **un radián**.

¿Cuántos caben en una vuelta entera? Tantos como radios caben en el borde del círculo. Y eso es un número famoso: el borde mide $2\pi$ radios, unos **6,28**. ($\pi$, «pi», es 3,14159…, lo que mide el borde de cualquier círculo dividido entre su anchura.) Así que:

$$360 \text{ grados} = 2\pi \text{ radianes} \qquad 180 \text{ grados} = \pi \text{ radianes}$$

Y un radián son $180 / \pi = 57{,}3$ grados. Ya sabes de dónde salía.

### 3.2. Para qué sirve

Para esto. Si el ángulo está en radianes, el camino que recorre la punta es:

$$\text{camino} = \text{largo} \cdot \text{ángulo}$$

Sin tabla y sin más números. Un radián, un largo. Dos radianes, dos largos. Con grados habría que arrastrar el 57,3 en cada cuenta.
'''), *turno('''
La yema del índice está a **0,125 metros** de su nudillo. El nudillo gira **60 grados**. ¿Cuántos **centímetros** recorre la yema por su arco?

Haz la conversión a mano, sin `np.radians`: grados × π / 180. En NumPy, π es `np.pi`.
''', '''en_radianes = ...
centimetros = ...
comprueba(limpio(en_radianes), 1.047)
comprueba(limpio(centimetros, 1), 13.1)''', [
    '''en_radianes = 60 * np.pi / 180''',
    '''centimetros = 0.125 * en_radianes * 100'''],
    "El camino es el largo por el ángulo en radianes. Sale en metros: por 100, en centímetros.",
    "Haz ahora la cuenta con **1 solo grado**: salen 2,2 milímetros. Si el sensor del nudillo se equivoca en un grado, la yema está dos milímetros más allá de donde la mano cree. Para coger un vaso da igual; para meter un tornillo, no. Por eso, en la industria, los sensores de los brazos afinan hasta milésimas de grado.",
    titulo="El camino de la yema"), md(r'''
## 4. Seno y coseno, vistos enteros

### 4.1. Dos ondas iguales
'''), code('seno_y_coseno()'), md(r'''
Míralas sin prisa. Casi todo lo que hay que saber está aquí:

- **Nunca pasan de 1 ni bajan de −1.** El palo mide 1: la sombra no puede ser más larga que el palo.
- **Son la misma onda**, una adelantada 90 grados. Por eso en P1.4 se cambiaban los papeles al tumbar el dedo.
- **Donde una está en lo alto, la otra cruza el cero.** Cuando una no cambia, la otra cambia todo lo deprisa que puede. Guarda esto para el apartado 7.
- **Se repiten** cada 360 grados. Una vuelta de más no cambia dónde está la punta.

### 4.2. Pitágoras: lo largo a partir del lado y la bajada

El palo, el lado y la bajada forman un triángulo con una esquina recta, como la de una hoja de papel. En todos los triángulos así se cumple:

$$\text{lado}^2 + \text{bajada}^2 = \text{largo}^2$$

Es el teorema de **Pitágoras**. Para sacar el largo hay que deshacer el cuadrado, y eso lo hace la **raíz cuadrada**: $\text{largo} = \sqrt{\text{lado}^2 + \text{bajada}^2}$. En NumPy, `np.sqrt`.

Y si el palo mide 1, el lado es el seno y la bajada el coseno: el seno al cuadrado más el coseno al cuadrado dan **siempre 1**, sea cual sea el ángulo.
'''), *turno('''
El ojo ve una bola a **0,24 metros** a un lado de la bisagra y **0,32 metros** por debajo. ¿Cuánto mide el palo?

Escribe la función. Si aciertas, el ojo mide un péndulo que no conoce en cinco posturas: el largo tiene que salir siempre igual.
''', '''def largo_del_palo(lado, bajada):
    return ...

comprueba(limpio(largo_del_palo(0.24, 0.32)), 0.4)
if limpio(largo_del_palo(0.24, 0.32)) == 0.4:
    abrir_pendulo(0.33)
    for grados in [-70, -20, 0, 45, 120]:
        girar_a(grados)
        columna_vista, fila_vista = buscar_yema(foto(), "indice")
        lado, bajada = (columna_vista - 239.5) * METROS_POR_COLUMNA, 0.7 - altura_de(fila_vista)
        print(f"a {grados:>3} grados: lado {con_coma(lado * 100):>5} cm, bajada {con_coma(bajada * 100):>5} cm → palo de {con_coma(largo_del_palo(lado, bajada) * 100)} cm")''', [
    '''    return np.sqrt(lado ** 2 + bajada ** 2)'''],
    "El cuadrado de cada uno, la suma, y la raíz de todo.",
    "El lado y la bajada cambian con cada postura; el largo, no. **Lo que no cambia cuando todo se mueve es lo que de verdad es el objeto.** La mano usará esta idea para reconocer su cuerpo. En el hito de P1.4, `np.hypot` hacía esta misma cuenta.",
    titulo="Medir un palo que gira"), md(r'''
## 5. La derivada del seno

En C1.1 aprendiste dos reglas para derivar y te quedó pendiente la del seno. Vamos a descubrirla midiendo, como siempre: la pendiente entre dos puntos muy juntos.
'''), *turno('''
Escribe la pendiente del seno en un punto `a`: lo que cambia el seno al avanzar un poquito, `h`, dividido entre `h`. Es la fórmula de C1.1.

La celda la calcula en varios ángulos. **Busca en qué otra columna está la respuesta.**
''', '''def pendiente_del_seno(a, h=0.0001):
    return ...

comprueba(limpio(pendiente_del_seno(0.0)), 1.0)
if limpio(pendiente_del_seno(0.0)) == 1:
    print("grados | seno   | coseno | pendiente del seno")
    for grados in [0, 30, 60, 90, 120, 180]:
        a = np.radians(grados)
        print(f"{grados:>6} | {con_coma(np.sin(a), 3):>6} | {con_coma(np.cos(a), 3):>6} | {con_coma(pendiente_del_seno(a), 3):>6}")''', [
    '''    return (np.sin(a + h) - np.sin(a)) / h'''],
    "El seno un poco más adelante es `np.sin(a + h)`. Réstale el de ahora y divide entre h.",
    "**La derivada del seno es el coseno.** Míralo en las dos ondas del apartado 4: donde el seno sube más deprisa, en el 0, el coseno vale 1; donde el seno está en la cima y no sube ni baja, en el 90, el coseno vale 0.",
    titulo="Descubrir la regla"), md(r'''
| Función | Derivada |
|---|---|
| $\sin(x)$ | $\cos(x)$ |
| $\cos(x)$ | $-\sin(x)$ |

La segunda sale igual, con un signo menos: desde el 0, el coseno empieza **bajando**.

Y aquí está la razón de que MuJoCo, NumPy y todo el mundo que hace cuentas use radianes. **Esa regla tan limpia solo vale en radianes.** Si mides en grados, la pendiente del seno en el 0 no es 1:
'''), code('''print("en radianes:", con_coma((np.sin(0.001) - np.sin(0)) / 0.001, 5))
print("en grados:  ", con_coma((np.sin(np.radians(0.001)) - np.sin(0)) / 0.001, 5), " y 1 / 57,3 es", con_coma(1 / 57.2958, 5))'''), md(r'''
Con grados, el 57,3 se cuela en cada derivada. Y como aprender es seguir derivadas, se colaría en todo lo que aprenda la mano.

> **Para recordar:** en radianes, camino = largo × ángulo, y la derivada del seno es el coseno.

**Buen sitio para parar.**
'''), md(r'''
## 6. Qué fuerza mueve un péndulo

### 6.1. La parte del peso que cuenta

El peso de la bola tira siempre hacia abajo, y siempre igual. Pero la bola solo puede ir **a lo largo del arco**: el palo no la deja otra cosa. Así que del peso solo cuenta la parte que va en esa dirección.

```text
   cuelga recta                     de lado                     en horizontal

        ●                            ●                              ●━━━━━━⬤
        │                             ╲                                    │
        │                              ╲                                   ▼ peso
        ⬤                               ⬤
        │                              ╱│                    todo el peso empuja
        ▼ peso                        ╱ ▼ peso                por el arco
                                     ▼
  el peso tira del palo:        una parte empuja
  no la mueve nada              por el arco
```

Nada en el 0, todo en el 90. **Es el seno**. La aceleración a lo largo del arco es $g \cdot \sin(\text{ángulo})$, y siempre **hacia el centro**: si está a la derecha, la empuja a la izquierda. De ahí el signo menos.

Nos falta un detalle. La bisagra no cuenta metros, cuenta ángulo. Y ya sabes pasar de uno a otro: camino = largo × ángulo, así que ángulo = camino / largo. Lo mismo vale para la aceleración:

$$\text{aceleración del giro} = -\frac{g}{\text{largo}} \cdot \sin(\text{ángulo})$$

La masa no aparece por ninguna parte: se ha anulado, como en la caída.
'''), *turno('''
Escribe esa aceleración. El ángulo ya viene en **radianes**.

La celda la mete en el simulador que escribiste en P1.2, sin cambiarle nada más, y lo compara con MuJoCo durante 3 segundos, soltando la bola desde 60 grados y desde 150.
''', '''def aceleracion_del_giro(angulo, largo):
    return ...

def mi_pendulo(grados, largo, segundos):
    angulo, giro, camino = np.radians(grados), 0, []
    for _ in range(round(segundos / 0.002) + 1):
        camino.append(np.degrees(angulo))
        giro = giro + aceleracion_del_giro(angulo, largo) * 0.002        # la velocidad de giro
        angulo = angulo + giro * 0.002                                  # y el ángulo
    return np.array(camino)

comprueba(limpio(aceleracion_del_giro(np.pi / 2, 0.4)), -24.525)
if limpio(aceleracion_del_giro(np.pi / 2, 0.4)) == -24.525:
    abrir_pendulo(0.4)
    figura, cuadros = plt.subplots(1, 2, figsize=(11, 3.5))
    for cuadro, grados in zip(cuadros, [60, 150]):
        de_mujoco, mio = soltar(grados, 3), mi_pendulo(grados, 0.4, 3)
        cuadro.plot(de_mujoco[:, 0], de_mujoco[:, 1], color=GRIS, linewidth=6, alpha=0.5, label="MuJoCo")
        cuadro.plot(de_mujoco[:, 0], mio, color=ROJO, linewidth=1.5, label="el tuyo")
        cuadro.set_title(f"desde {grados} grados")
        cuadro.set_xlabel("tiempo (segundos)")
        cuadro.legend(loc="upper right")
    cuadros[0].set_ylabel("ángulo (grados)")
    plt.show()''', [
    '''    return -9.81 / largo * np.sin(angulo)'''],
    "Es la fórmula de arriba, tal cual, con 9.81 en el sitio de la g. No olvides el signo menos.",
    "Has cambiado **una línea** y tu simulador de caídas ha pasado a ser uno de péndulos. Eso es la física: el bucle es siempre el mismo; lo que cambia es la fuerza. Fíjate también en la curva de 150 grados: arriba se queda casi parada, porque allí el seno es pequeño. Ya no es una onda redonda.",
    titulo="Tu simulador de péndulos"), md(r'''
### 6.2. De cerca, el seno es una recta

Mira el seno de ángulos pequeños, en radianes:
'''), code('''print("grados | radianes | seno")
for grados in [1, 5, 10, 20, 45, 90]:
    a = np.radians(grados)
    print(f"{grados:>6} | {con_coma(a, 4):>8} | {con_coma(np.sin(a), 4)}")'''), md(r'''
Hasta unos 20 grados, **el seno y el ángulo son casi el mismo número**. Es lo de C0.5: de cerca, toda curva parece una recta. Entonces, en un balanceo corto, la fuerza que devuelve la bola al centro es **proporcional a lo que se ha apartado**: el doble de lejos, el doble de tirón.

Algo que tira hacia el centro, y más cuanto más te alejas. Eso tiene nombre: es un **muelle**. Será el tema 1.5.

### 6.3. Por qué cuatro veces más largo tarda el doble

En P1.4 lo mediste. La explicación ya la tienes, y es de C1.2: con la misma aceleración, el camino crece con el **cuadrado** del tiempo. Un palo cuatro veces más largo, soltado desde el mismo ángulo, tiene la misma aceleración por el arco, $g \cdot \sin$, pero un arco **cuatro veces más largo**. Para recorrer cuatro veces más hace falta el **doble** de tiempo.

Si se hace la cuenta entera, para balanceos cortos sale:

$$T = 2\pi \sqrt{\frac{\text{largo}}{g}}$$

donde $T$, el **periodo**, es lo que tarda en ir y volver.
'''), *turno('''
Quieres un péndulo que tarde **exactamente 1 segundo** en ir y volver. ¿Cuánto tiene que medir el palo?

Despejado, el largo es $g \\cdot (T / 2\\pi)^2$. Escríbelo en metros. Si aciertas, el simulador lo cronometra.
''', '''largo_de_un_segundo = ...
comprueba(limpio(largo_de_un_segundo), 0.248)
if largo_de_un_segundo is not ...:
    print("Tarda", con_coma(ritmo(round(largo_de_un_segundo, 3), 0.2, 5), 2), "segundos en ir y volver")''', [
    '''largo_de_un_segundo = 9.81 * (1 / (2 * np.pi)) ** 2'''],
    "T vale 1. Cuidado con los paréntesis: se divide entre todo `(2 * np.pi)`, y después se eleva al cuadrado.",
    "Unos 25 centímetros. Para que tarde 2 segundos, un tic y un tac de un segundo cada uno, hace falta un metro: por eso los relojes de péndulo antiguos son tan altos.",
    titulo="Un reloj"), md(r'''
## 7. Lo que ve la mano: la fila y la columna se reparten el trabajo

En C0.5 la mano descubrió que hay posturas donde mueve el dedo y **la yema casi no cambia de fila**: pendiente casi cero, a ciegas. Ahora puedes explicarlo.

La fila de la bola depende del **coseno**. Su pendiente es menos el **seno**, que en el 0 vale 0. Es decir, cuando el péndulo cuelga recto, un giro pequeño **no cambia la fila**. Pero la columna depende del seno, y su pendiente es el coseno, que en el 0 vale 1: la columna cambia todo lo que puede. A los 90 grados pasa al revés.

Vamos a medir el ángulo de tres maneras: usando solo la fila, solo la columna o las dos.
'''), code('''abrir_pendulo(0.4)
giros = list(range(0, 91, 10))
fallos_del_ojo = np.array([cuanto_falla_el_ojo(g) for g in giros])

plt.figure(figsize=(8, 3.8))
for k, nombre, color in [(0, "solo la fila", AZUL), (1, "solo la columna", ROJO), (2, "las dos", VERDE)]:
    plt.plot(giros, fallos_del_ojo[:, k], "o-", color=color, label=nombre)
plt.xlabel("ángulo del péndulo (grados)")
plt.ylabel("error del ojo (grados)")
plt.legend()
plt.show()
print("ángulo | solo la fila | solo la columna | las dos")
for g, (f, c, d) in zip(giros, fallos_del_ojo):
    print(f"{g:>6} | {con_coma(f, 2):>12} | {con_coma(c, 2):>15} | {con_coma(d, 2):>7}")'''), md(r'''
Solo con la fila, el ojo falla varios grados cuando el péndulo cuelga, y acierta cuando está en horizontal. Solo con la columna, exactamente lo contrario. Con **las dos**, falla poco más de una décima de grado **en todas partes**.

No es suerte. Es Pitágoras: $\sin^2 + \cos^2 = 1$. Lo que pierde una lo gana la otra, y entre las dos ven siempre lo mismo.

Quédate con la idea, que es más grande que el péndulo: **dos medidas que fallan en sitios distintos valen mucho más que una medida buena.** Por eso la mano tendrá ojo y tacto. Y por eso una red a la que solo le das la fila no puede aprender lo que la fila no cuenta, por muy grande que sea.

> **Para recordar:** cuando algo gira, mira las dos coordenadas. Donde una está ciega, la otra ve mejor que nunca.
'''), md(r'''
## 8. Errores típicos

| Error | Ejemplo mal hecho | Cómo es |
|---|---|---|
| Dar grados a un seno | `np.sin(90)` da 0,894 | `np.sin(np.radians(90))` da 1 |
| Creer que el doble de ángulo es el doble de seno | seno de 60 = 2 × seno de 30 = 1 | Es 0,866. Solo vale con ángulos pequeños |
| Cambiar seno por coseno | | Prueba siempre con el ángulo 0: el coseno es 1, y el seno, 0 |
| Sumar los lados en vez de sus cuadrados | 0,24 + 0,32 = 0,56 | $\sqrt{0{,}24^2 + 0{,}32^2} = 0{,}4$ |
| Olvidar el signo menos del péndulo | La bola se escapa hacia arriba | La fuerza devuelve al centro: signo contrario al ángulo |
| Usar camino = largo × ángulo con grados | 0,125 × 60 = 7,5 metros | Solo vale en radianes |

## 9. Qué está simplificado

- **La bola no es un punto.** Tiene 4 centímetros de radio, y además de desplazarse, gira. MuJoCo lo tiene en cuenta, y tu simulador no: por eso, desde 60 grados, a los 3 segundos hay grado y medio de diferencia. Se corrige haciendo como si el palo midiera 40,16 centímetros en vez de 40, y entonces coinciden. De eso se encarga la **inercia** al girar.
- **No hay freno.** Este péndulo no se pararía nunca. Uno de verdad roza con el aire y con la bisagra. Es justo lo que se añade en el tema 1.5.
- **La fórmula del periodo** es solo para balanceos cortos. Desde 90 grados el péndulo tarda 1,50 segundos, y la fórmula dice 1,27.
- **Una sola bisagra, en un plano.** Con varias seguidas y en cualquier dirección hacen falta vectores y matrices, en el 3.6.
- **La cámara mira de frente.** Si mira en diagonal, el círculo se ve aplastado, como un plato visto de lado. Se arregla en el 2.4.
'''), md(r'''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques de los mundos son los de P1.4. Lo nuevo está en H.

| Orden | Qué hace |
|---|---|
| `desenrollar()`, `el_radian()`, `seno_y_coseno()` | Los dibujos de los apartados 2, 3 y 4 |
| `cuanto_falla_el_ojo(grados)` | Coloca el péndulo en 17 ángulos muy próximos y calcula cada uno de tres maneras |
| `np.arcsin(x)`, `np.arccos(x)` | Al revés que el seno y el coseno: de la sombra al ángulo |
| `np.clip(x, -1, 1)` | Recorta entre −1 y 1. Hace falta porque el ojo, al redondear, a veces ve una sombra más larga que el palo, y eso no tiene ángulo |

| En las celdas | Qué es |
|---|---|
| `for cuadro, grados in zip(cuadros, [60, 150])` | Recorre a la vez las dos gráficas y los dos ángulos |
| `for k, nombre, color in [(0, "solo la fila", AZUL), …]` | Tres vueltas; en cada una, tres datos: la columna de la tabla, el nombre y el color |
'''), md(r'''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Radián | El ángulo cuyo arco mide lo mismo que el radio. Unos 57,3 grados |
| $\pi$ (pi) | 3,14159… Lo que mide el borde de un círculo entre su anchura |
| Raíz cuadrada | Lo contrario de elevar al cuadrado: la raíz de 9 es 3 |
| Teorema de Pitágoras | $\text{lado}^2 + \text{bajada}^2 = \text{largo}^2$, en un triángulo con una esquina recta |
| Periodo | Lo que tarda algo que va y viene en volver a empezar |
| Velocidad de giro | Cuánto cambia el ángulo por segundo. En radianes por segundo |

**Has terminado el tema 1.4.** Tu péndulo no se para nunca, y un dedo que no se para no sirve para nada. **Sigue en P1.5**: un muelle, un freno y cómo encontrar el punto justo entre los dos.
''')]
