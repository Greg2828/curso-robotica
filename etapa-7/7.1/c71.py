"""El cuaderno C7.1: marcos de referencia encadenados y curvas que arrancan y frenan. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def giro_z(grados):
    """La matriz de girar en la mesa, vista desde arriba."""
    c, s = np.cos(np.radians(grados)), np.sin(np.radians(grados))
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])

def giro_y(grados):
    """La matriz de agachar o levantar la cabeza."""
    c, s = np.cos(np.radians(grados)), np.sin(np.radians(grados))
    return np.array([[c, 0, s], [0, 1.0, 0], [-s, 0, c]])

def flechas(cuadro, sitio, giro, nombre):
    """Dibuja un marco: roja hacia delante, verde hacia la izquierda."""
    for eje, color in [(0, ROJO), (1, VERDE)]:
        cuadro.annotate("", xy=sitio[:2] + 60 * giro[:2, eje], xytext=sitio[:2], arrowprops=dict(arrowstyle="-|>", color=color, linewidth=2))
    cuadro.text(sitio[0] - 10, sitio[1] - 32, nombre, fontsize=9)

print("Taller listo.")
'''

C = [md(r'''
# C7.1 · Desde dónde se mira

**Etapa 7, coge y deja. Cuaderno de ciencia.** Acompaña a P7.1.

## Qué vas a entender hoy

«¿Dónde está el vaso?» No tiene una respuesta. Tiene una por cada sitio desde el que preguntes. En un robot hay muchos: la mesa, la mano, el ojo, la yema. La mitad de los errores de una célula industrial vienen de mezclarlos.

1. Cómo se guarda «dónde estoy y hacia dónde miro» en una sola tabla.
2. Cómo se encadenan: de la mesa a la mano, y de la mano al ojo.
3. Cómo se vuelve atrás.
4. Por qué la curva para arrancar y frenar es justo esa, y qué pasa si vas con el doble de prisa.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Cómo se gira un punto alrededor de un centro que no es el origen?", "Restar, girar y sumar (P3.6)."),
    ("Dos giros seguidos, ¿qué matriz va a la derecha?", "La del primero, que es la que toca antes al punto (C6.6)."),
    ("¿Qué es la aceleración?", "Lo deprisa que cambia la velocidad (C1.2)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. Un marco

Un **marco** es un sitio y tres flechas: delante, izquierda y arriba. La mano tiene el suyo, y va con ella.

Si un punto está a 100 mm por delante de la mano, y la mano está en un sitio y girada, ¿dónde está el punto en la mesa? Primero se gira, y luego se suma el sitio:

$$\text{en la mesa} = R \cdot \text{punto} + \text{sitio}$$

Es el camino de vuelta de P7.1.
'''), *turno('''
Escríbelo: `giro @ punto + sitio`.
''', '''def a_la_mesa(punto, giro, sitio):
    return ...

prueba = np.array([100.0, 0, 0]), giro_z(90), np.array([200.0, 50, 0])
comprueba(limpio(respuesta_de(a_la_mesa, *prueba) + 0.0, 1) if hecho(a_la_mesa, *prueba) else Ellipsis, [200.0, 150.0, 0.0])
listo_1 = hecho(a_la_mesa, *prueba)
if listo_1:
    fig, cuadro = plt.subplots(figsize=(5.5, 4.4))
    flechas(cuadro, np.zeros(3), giro_z(0), "la mesa")
    for grados, sitio in [(30, [120, 40, 0]), (110, [260, 120, 0])]:
        vaso = a_la_mesa(np.array([100.0, 0, 0]), giro_z(grados), np.array(sitio, float))
        flechas(cuadro, np.array(sitio, float), giro_z(grados), f"la mano, a {grados} grados")
        cuadro.plot(*vaso[:2], "o", color=AZUL, markersize=12)
        print(f"Con la mano en {sitio[:2]} y a {grados} grados, 100 mm por delante es el punto ({round(vaso[0])}, {round(vaso[1])}) de la mesa")
    cuadro.set_xlim(-60, 340)
    cuadro.set_ylim(-60, 280)
    cuadro.set_aspect("equal")
    plt.show()''', [
    '''    return giro @ punto + sitio'''],
    "`giro @ punto + sitio`.",
    "Los dos puntos azules son «100 mm por delante». Para la mano, el **mismo**. En la mesa, dos sitios distintos.",
    titulo="De la mano a la mesa"), md(r'''
## 3. Todo en una tabla

Girar y sumar son dos cuentas, y encadenar tres o cuatro se vuelve un lío. Hay un truco, y lo usan todos los robots del mundo. Se añade un 1 al final del punto, y se mete todo en una tabla de **4 × 4**:

$$T = \begin{pmatrix} R & \text{sitio} \\ 0\ 0\ 0 & 1 \end{pmatrix}$$

Ahora `T @ punto` gira **y** suma, de una vez. Y para encadenar marcos, se multiplican las tablas.
'''), *turno('''
El ojo está atornillado a la mano: `mano_ojo` dice dónde está **en la mano**. Y `mesa_mano`, dónde está la mano en la mesa. ¿Dónde está el ojo en la mesa? Fíjate en los nombres: lo de en medio se toca y desaparece. `mesa_mano @ mano_ojo`.
''', '''def tabla(giro, sitio):
    T = np.eye(4)
    T[:3, :3], T[:3, 3] = giro, sitio
    return T

def encadenar(mesa_mano, mano_ojo):
    return ...

prueba = tabla(giro_z(90), [200, 50, 0]), tabla(giro_y(40), [-100, 0, 200])
comprueba(limpio(respuesta_de(encadenar, *prueba)[:3, 3] + 0.0, 1) if hecho(encadenar, *prueba) else Ellipsis, [200.0, -50.0, 200.0])
listo_2 = listo_1 and hecho(encadenar, *prueba)
if listo_2:
    mano_ojo = tabla(giro_y(40), [-100, 0, 200])
    for grados in [0, 45, 90]:
        ojo = encadenar(tabla(giro_z(grados), [200, 50, 0]), mano_ojo)
        print(f"La mano no se mueve de sitio, y gira a {grados:>2} grados: el ojo está en ({round(ojo[0, 3])}, {round(ojo[1, 3])}, {round(ojo[2, 3])})")
    al_reves = mano_ojo @ tabla(giro_z(90), [200, 50, 0])
    print(f"Multiplicando al revés, a 90 grados saldría ({round(al_reves[0, 3])}, {round(al_reves[1, 3])}, {round(al_reves[2, 3])}). Mal")''', [
    '''    return mesa_mano @ mano_ojo'''],
    "`mesa_mano @ mano_ojo`.",
    "La mano solo ha girado, y el ojo ha hecho un viaje de 14 cm. Es lo que pasa en un brazo con cualquier cosa atornillada en la punta. Y si multiplicas al revés, el programa **no da error**: da otro sitio. Por eso ayuda poner nombres como `mesa_mano` y `mano_ojo`: si lo de en medio no coincide, está mal.",
    titulo="Lo de en medio desaparece"), md(r'''
## 4. El camino de vuelta

El ojo ve el vaso 300 mm por delante de él. ¿Dónde está en la mesa? Eso ya sabes. ¿Y al revés: algo de la mesa, dónde lo ve el ojo? Hace falta **deshacer** la tabla. Primero se quita lo sumado, y luego se deshace el giro:

$$T^{-1} = \begin{pmatrix} R^T & -R^T\,\text{sitio} \\ 0\ 0\ 0 & 1 \end{pmatrix}$$
'''), *turno('''
`giro` y `sitio` ya están sacados de la tabla. Construye la contraria con `tabla(giro.T, -giro.T @ sitio)`.
''', '''def al_contrario(T):
    giro, sitio = T[:3, :3], T[:3, 3]
    return ...

prueba = tabla(giro_z(30) @ giro_y(20), [120, -40, 90]),
comprueba(limpio(respuesta_de(al_contrario, *prueba) @ prueba[0] + 0.0, 2) if hecho(al_contrario, *prueba) else Ellipsis, [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]])
listo_3 = listo_2 and hecho(al_contrario, *prueba)
if listo_3:
    mesa_ojo = encadenar(tabla(giro_z(20), [-250, 60, 120]), mano_ojo)
    vaso = np.array([30.0, -20, 70, 1])
    visto = al_contrario(mesa_ojo) @ vaso
    print(f"En la mesa, el vaso está en (30, -20, 70). Para el ojo: {round(visto[0])} mm delante, {round(visto[1])} a la izquierda y {round(visto[2])} arriba")
    vuelta = mesa_ojo @ visto
    print(f"Y de vuelta a la mesa: ({round(vuelta[0])}, {round(vuelta[1])}, {round(vuelta[2])})")
    for error in [0.5, 1, 2]:
        torcido = encadenar(tabla(giro_z(20), [-250, 60, 120]), mano_ojo @ tabla(giro_z(error), [0, 0, 0]))
        print(f"Si el ojo está atornillado {con_coma(error)} grados torcido y no lo sabes, te equivocas en {con_coma(np.linalg.norm((torcido @ visto - vaso)[:3]))} mm")''', [
    '''    return tabla(giro.T, -giro.T @ sitio)'''],
    "`tabla(giro.T, -giro.T @ sitio)`.",
    "Ida y vuelta, y sale el mismo punto. Mira las tres últimas líneas. El ojo está bien puesto, pero **medio grado** torcido, y nadie lo ha apuntado. Con el vaso a casi medio metro, la mano iría a 4 milímetros de donde está. Con dos grados, a más de un centímetro y medio: ya no lo coge. Por eso existe el tema 7.5, que consiste en averiguar esa tabla.",
    titulo="Deshacer la tabla"), md('''
> **Para recordar:** un sitio sin decir **desde dónde** no significa nada.

**Buen sitio para parar.**
'''), md(r'''
## 5. La curva que arranca y frena

En P7.1 usaste $10t^3 - 15t^4 + 6t^5$. ¿De dónde sale? Se le piden seis cosas: salir de 0 y llegar a 1; que al salir y al llegar la **velocidad** sea 0; y que la **aceleración**, también. Seis condiciones, seis números. Los tres primeros salen 0, y los otros tres son 10, −15 y 6.
'''), *turno('''
Compruébalo con la velocidad. La derivada de `t**3` es `3 * t**2`, la de `t**4` es `4 * t**3`, y la de `t**5`, `5 * t**4`. Multiplica cada una por su número: `30 * t**2 - 60 * t**3 + 30 * t**4`.
''', '''def velocidad(t):
    return ...

comprueba([limpio(respuesta_de(velocidad, t)) for t in [0.0, 0.5, 1.0]] if hecho(velocidad, 0.5) else Ellipsis, [0.0, 1.875, 0.0])
listo_4 = listo_3 and hecho(velocidad, 0.5)
if listo_4:
    t = np.linspace(0, 1, 201)
    fig, cuadros = plt.subplots(1, 3, figsize=(12, 2.8))
    curvas = {"de golpe": (t, np.ones(201), GRIS), "suave": (10 * t**3 - 15 * t**4 + 6 * t**5, velocidad(t), VERDE)}
    for nombre, (sitio, deprisa, color) in curvas.items():
        cuadros[0].plot(t, sitio, color=color, label=nombre)
        cuadros[1].plot(t, deprisa, color=color)
        if nombre == "suave":
            cuadros[2].plot(t, np.gradient(deprisa, t), color=color)
    for cuadro, titulo in zip(cuadros, ["sitio", "velocidad", "aceleración (la de golpe es infinita)"]):
        cuadro.set_title(titulo, fontsize=10)
        cuadro.set_xlabel("parte del tiempo")
    cuadros[0].legend()
    plt.show()
    print(f"En mitad del camino va {con_coma(velocidad(0.5), 2)} veces más deprisa que la que va siempre igual")''', [
    '''    return 30 * t**2 - 60 * t**3 + 30 * t**4'''],
    "`30 * t**2 - 60 * t**3 + 30 * t**4`.",
    "La suave corre casi el **doble** en el medio. Es lo que paga por salir y llegar parada: el tiempo que pierde al principio y al final lo recupera ahí.",
    titulo="Lo deprisa que va"), md(r'''
## 6. El doble de prisa

En una fábrica, cada décima cuenta. «Hazlo en la mitad de tiempo.» ¿Qué cuesta? La velocidad se dobla, claro. ¿Y la fuerza? La fuerza va con la aceleración (Newton, C1.3), y ahí el tiempo entra **al cuadrado**:

$$\text{aceleración máxima} = 5{,}77 \cdot \frac{\text{distancia}}{\text{tiempo}^2}$$
'''), *turno('''
Escríbelo, con la distancia en metros: `5.77 * distancia / tiempo**2`.
''', '''def aceleracion_maxima(distancia, tiempo):
    return ...

comprueba(limpio(respuesta_de(aceleracion_maxima, 0.5, 1.0)), 2.885)
listo = listo_4 and hecho(aceleracion_maxima, 0.5, 1.0)
if listo:
    print("Llevar una mano de 750 gramos a medio metro:")
    for tiempo in [2.0, 1.0, 0.5, 0.25]:
        a = aceleracion_maxima(0.5, tiempo)
        print(f"   en {con_coma(tiempo, 2)} segundos: aceleración de {con_coma(a)} m/s², {con_coma(0.75 * a)} newtons, y un vaso lleno se inclinaría {round(np.degrees(np.arctan(a / 9.81)))} grados por dentro")''', [
    '''    return 5.77 * distancia / tiempo**2'''],
    "`5.77 * distancia / tiempo**2`.",
    "De un segundo a medio, cuatro veces más fuerza. De un segundo a un cuarto, **dieciséis**. Y mira la última columna: a medio segundo, el agua se inclina 50 grados dentro del vaso, y se derrama. En una célula de fábrica el tiempo no lo suele poner el motor. Lo pone lo que llevas en la mano.",
    titulo="Lo que cuesta la prisa"), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Un sitio sin decir en qué marco | Dos programas se entienden mal, y la mano va a otro lado | Ponlo en el nombre: `vaso_en_la_mesa` |
| Multiplicar las tablas al revés | Sale un sitio, y no es | `mesa_mano @ mano_ojo`: lo de en medio se toca |
| Olvidar el 1 del final | No suma el sitio | Punto de 4 números |
| Mezclar metros y milímetros | Mil veces más lejos | Elige uno. MuJoCo usa metros |

## 8. Qué está simplificado

- **La curva es solo una de muchas.** Los brazos industriales suelen acelerar a tope un rato, ir a velocidad fija y frenar a tope (trapecio), porque así tardan menos.
- **Un tramo cada vez.** Entre tramo y tramo, P7.1 se para. En 8.2 los tramos se unirán sin parar.
'''), md('''
## 9. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Marco | Un sitio y tres flechas desde los que se mide |
| Transformación homogénea | La tabla de 4 × 4 que gira y suma a la vez |
| Encadenar | Multiplicar tablas: de la mesa a la mano, de la mano al ojo |

**Sigue en P7.2**: por fin, cerrar los dedos y levantarlo.
''')]
