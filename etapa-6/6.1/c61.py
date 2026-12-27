"""El cuaderno C6.1: el par, el equilibrio de giros y el vuelco. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- S. Una caja en una mesa que se inclina, y dibujos con flechas ---
def caja_en_la_mesa(ancho, alto, roce=1.5, lastre=0.0):
    """Una caja sobre una mesa. Las medidas, en centímetros. lastre: cuánto sube (o baja, si es negativo) el centro del peso."""
    mundo = mujoco.MjModel.from_xml_string(f"""
    <mujoco><option timestep="0.002" cone="elliptic" impratio="50"/>
      <worldbody><light pos="0 -0.5 1"/>
        <geom type="plane" size="1 1 0.1" rgba="0.8 0.85 0.8 1" friction="{roce}"/>
        <body name="caja" pos="0 0 {alto / 200}"><freejoint/>
          <inertial pos="0 0 {lastre / 100}" mass="0.2" diaginertia="0.0002 0.0002 0.0002"/>
          <geom type="box" size="{ancho / 200} {ancho / 200} {alto / 200}" rgba="0.1 0.3 1 1" friction="{roce}"/></body>
      </worldbody></mujoco>""")
    return mundo, mujoco.MjData(mundo)

def inclinar(ancho, alto, roce=1.5, lastre=0.0):
    """Inclina la mesa poco a poco, medio grado cada vez (girando la gravedad). Devuelve a cuántos grados vuelca, o None si antes resbala."""
    mundo, mesa = caja_en_la_mesa(ancho, alto, roce, lastre)
    for medio in range(0, 160):
        grados = medio / 2
        mundo.opt.gravity[:] = 9.81 * np.array([np.sin(np.radians(grados)), 0, -np.cos(np.radians(grados))])
        mujoco.mj_step(mundo, mesa, nstep=100)
        tumbada = np.degrees(np.arccos(np.clip(mesa.body("caja").xmat[8], -1, 1)))
        if tumbada > 20:
            return grados
        if mesa.body("caja").xpos[0] > 0.05:
            return None
    return None

def flecha(cuadro, sitio, fuerza, color, texto="", escala=0.4):
    cuadro.annotate("", xy=np.array(sitio) + np.array(fuerza) * escala, xytext=sitio, arrowprops=dict(arrowstyle="-|>", color=color, linewidth=2.5))
    cuadro.text(*(np.array(sitio) + np.array(fuerza) * escala * 1.15), texto, color=color, ha="center", va="center", fontsize=9)

print("Taller listo.")
'''

C = [md(r'''
# C6.1 · Que no se caiga, y que no gire

**Etapa 6, sujeta. Cuaderno de ciencia.** Acompaña a P6.1.

## Qué vas a entender hoy

En P6.1 las fuerzas sobre el cubo sumaban cero. ¿Basta con eso para que se quede quieto? Pon un lápiz en la mesa y empújalo con dos dedos, igual de fuerte y en sentidos contrarios, pero uno por la punta y otro por la goma. Las dos fuerzas suman cero. Y el lápiz **gira**.

1. Qué es el **par**: la fuerza, pero para girar. Se entiende con un balancín.
2. Cómo se calcula con flechas, en cualquier dirección.
3. Cuánto aguanta cada dedo cuando dos sostienen algo.
4. Por qué un vaso alto se vuelca y un plato no.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Cuándo no acelera un objeto?", "Cuando las fuerzas que recibe suman cero (P1.2 y P6.1)."),
    ("¿En qué se mide la fuerza de giro de un motor?", "En newtons-metro, N·m (P2.2)."),
    ("¿Por qué una caja resbala en una cuesta?", "Porque la cuesta pasa del ángulo de su roce. No depende de lo que pese (C4.4)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. El balancín

Una niña de 20 kilos y su padre, de 80, se suben a un balancín. Si se sientan los dos a la misma distancia del centro, la niña sale volando. ¿Y si el padre se acerca? Hay un sitio en el que se quedan **en equilibrio**, y es fácil de encontrar: el padre pesa cuatro veces más, así que se pone cuatro veces **más cerca**.

Lo que cuenta para girar no es la fuerza sola. Es la fuerza **por la distancia al eje**. Se llama **par**:

$$\text{par} = \text{distancia} \cdot \text{fuerza}$$

Uno hace girar hacia un lado y el otro hacia el contrario. A uno le ponemos signo más, y al otro, menos. Si suman cero, no gira.
'''), *turno('''
Escribe el par: la distancia por la fuerza.
''', '''def par(distancia, fuerza):
    return ...

comprueba(limpio(respuesta_de(par, 2.0, 200.0)), 400.0)
listo_1 = hecho(par, 2.0, 200.0)
if listo_1:
    nina = par(2.0, 20 * 9.81)
    sitios = np.linspace(0.1, 2, 50)
    plt.figure(figsize=(7, 2.8))
    plt.plot(sitios, [par(sitio, 80 * 9.81) for sitio in sitios], color=ROJO, linewidth=2, label="el padre")
    plt.axhline(nina, color=VERDE, linewidth=2, label="la niña, a 2 metros")
    plt.xlabel("a qué distancia del centro se sienta el padre (metros)")
    plt.ylabel("par (N·m)")
    plt.legend()
    plt.show()
    print("Con el padre a 0,5 metros, los pares suman", con_coma(nina - par(0.5, 80 * 9.81)))''', [
    '''    return distancia * fuerza'''],
    "`distancia * fuerza`.",
    "Las dos líneas se cruzan en medio metro: cuatro veces menos que la niña. Es lo que haces al abrir una puerta: empujas por el picaporte, que está lejos de las bisagras. Prueba a abrirla empujando al lado de la bisagra.",
    titulo="La niña y el padre"), md(r'''
## 3. Con flechas

En una mano, los dedos no empujan bien rectos. ¿Cuál es la distancia que cuenta cuando la fuerza va torcida? Solo la parte de la fuerza que va **de través** hace girar. La que apunta al centro, no: empuja una puerta de canto, hacia la bisagra, y no se mueve.

Hay una fórmula que lo hace sola. Si el dedo toca en el sitio $(x, y)$, contado desde el centro, y empuja con $(F_x, F_y)$:

$$\text{par} = x \cdot F_y - y \cdot F_x$$

Positivo es girar al contrario que las agujas del reloj.
'''), *turno('''
Escríbela. `sitio[0]` es la x y `sitio[1]`, la y. Lo mismo con la fuerza.
''', '''def par_con_flechas(sitio, fuerza):
    return ...

comprueba([limpio(respuesta_de(par_con_flechas, (2.0, 0.0), (0.0, 3.0))), limpio(respuesta_de(par_con_flechas, (2.0, 0.0), (3.0, 0.0)))], [6.0, 0.0])
listo_2 = listo_1 and hecho(par_con_flechas, (2.0, 0.0), (0.0, 3.0))
if listo_2:
    casos = {"de frente": [((-2, 0), (4, 0)), ((2, 0), (-4, 0))],
             "cruzados": [((-2, 1.2), (4, 0)), ((2, -1.2), (-4, 0))],
             "tres dedos": [((-2, 0), (4, 0)), ((2, 1.2), (-2, 0)), ((2, -1.2), (-2, 0))]}
    fig, cuadros = plt.subplots(1, 3, figsize=(11, 3.2))
    for cuadro, (nombre, dedos) in zip(cuadros, casos.items()):
        cuadro.add_patch(plt.Rectangle((-2, -2), 4, 4, color=AZUL, alpha=0.3))
        for sitio, fuerza in dedos:
            flecha(cuadro, np.array(sitio) - np.array(fuerza) * 0.4, fuerza, ROJO)
        suma, giro = np.sum([fuerza for _, fuerza in dedos], axis=0), sum(par_con_flechas(*dedo) for dedo in dedos)
        cuadro.set_title(f"{nombre}\\nfuerzas: {con_coma(suma[0], 0)} y {con_coma(suma[1], 0)}; par: {con_coma(giro, 1)}", fontsize=10)
        cuadro.set_xlim(-4.5, 4.5)
        cuadro.set_ylim(-3, 3)
        cuadro.set_aspect("equal")
        cuadro.axis("off")
    plt.show()''', [
    '''    return sitio[0] * fuerza[1] - sitio[1] * fuerza[0]'''],
    "`sitio[0] * fuerza[1] - sitio[1] * fuerza[0]`.",
    "En los tres casos las fuerzas suman cero. Pero en el del medio el par no: el objeto se queda en su sitio **dando vueltas**. Es el lápiz del principio. Los tres dedos del último lo arreglan sin estar enfrente uno de otro.",
    titulo="De través"), md('''
> **Para recordar:** para que algo se esté quieto hacen falta **dos** ceros: el de las fuerzas y el de los pares.

En el espacio hay tres maneras de girar, así que hay tres pares, uno por cada eje. Tres fuerzas y tres pares: **seis ceros**. Es lo que cumplía el cubo de P6.1, boca abajo, aunque solo comprobaste tres.

**Buen sitio para parar.**
'''), md(r'''
## 4. Quién carga más

Dos dedos sostienen una regla por debajo, uno en cada punta. En algún sitio de la regla hay un peso. ¿Cuánto aguanta cada dedo?

Con dos ceros se resuelve. Llama $L$ a lo que mide la regla y $d$ a lo que dista el peso del dedo izquierdo. Pon el eje **en el dedo izquierdo**: así su fuerza no hace par (está a distancia cero), y desaparece de la cuenta. Quedan el peso, que gira hacia un lado, y el dedo derecho, hacia el otro:

$$\text{derecho} \cdot L = \text{peso} \cdot d$$
'''), *turno('''
Despeja lo que aguanta el dedo derecho: `peso * d / largo`. Lo del izquierdo es lo que falta hasta el peso entero.
''', '''def dedo_derecho(peso, d, largo):
    return ...

comprueba(limpio(respuesta_de(dedo_derecho, 6.0, 10.0, 30.0)), 2.0)
listo_3 = listo_2 and hecho(dedo_derecho, 6.0, 10.0, 30.0)
if listo_3:
    for d in [0, 7.5, 15, 30]:
        derecho = dedo_derecho(6.0, d, 30)
        print(f"El peso a {con_coma(d):>4} cm del izquierdo: izquierdo {con_coma(6 - derecho)} N, derecho {con_coma(derecho)} N")''', [
    '''    return peso * d / largo'''],
    "`peso * d / largo`.",
    "Lo de siempre: el que está más cerca carga más. Y mira qué útil al revés. Si los dos dedos llevan un sensor, con sus dos números sabes **dónde está el peso** sin mirar. Es lo que hacía la mano en P4.1 con la bandeja.",
    titulo="El reparto"), md('''
## 5. Volcar

Una botella llena, de pie en una mesa que se va inclinando. Dos cosas pueden pasar: que resbale (C4.4) o que **vuelque**. ¿Cuándo vuelca?

Para volcar tiene que girar sobre su canto de abajo. El peso tira desde el **centro de gravedad**, el punto donde se puede imaginar todo el peso junto. Mientras ese punto caiga **dentro** de la base, el peso la devuelve a su sitio. En cuanto cae fuera, la tumba.

```text
      ┌───┐            ╱╲
      │   │           ╱  ╲
      │ ● │          ╱ ●  ╲         ● el centro de gravedad
      │ ┆ │          ╲ ┆  ╱
      └─┆─┘           ╲┆ ╱
     ═══╪═══          ═╪╲╱══
      dentro         justo en el canto: un pelo más, y se cae
```

El ángulo sale de un triángulo: media base entre la altura del centro.
'''), *turno('''
Escribe a cuántos grados vuelca: `np.degrees(np.arctan2(ancho / 2, altura_del_centro))`.
''', '''def vuelca_a(ancho, altura_del_centro):
    return ...

comprueba(limpio(respuesta_de(vuelca_a, 4.0, 2.0)), 45.0)
listo_4 = listo_3 and hecho(vuelca_a, 4.0, 2.0)
if listo_4:
    print("caja (cm)           según tu fórmula    en el simulador")
    for ancho, alto, lastre, nombre in [(5, 5, 0, "5 x 5"), (5, 10, 0, "5 x 10"), (5, 15, 0, "5 x 15"), (5, 15, -5, "5 x 15, con plomo abajo")]:
        medido = inclinar(ancho, alto, lastre=lastre)
        print(f"{nombre:<25} {con_coma(vuelca_a(ancho, alto / 2 + lastre)):>8} {con_coma(medido) if medido is not None else 'resbala':>16}")''', [
    '''    return np.degrees(np.arctan2(ancho / 2, altura_del_centro))'''],
    "`np.degrees(np.arctan2(ancho / 2, altura_del_centro))`.",
    "Tu fórmula acierta con un grado de margen: hay que pasarse un poquito para que la caja se decida. Y mira las dos últimas. Por fuera son **la misma caja**, y una aguanta más del doble que la otra. Por eso los barcos llevan el peso en la quilla, y los coches de carreras van pegados al suelo.",
    titulo="Media base entre la altura"), md('''
## 6. Y la cámara, ¿qué pinta aquí?

El ojo ve la **forma** de las cosas. No ve dónde está el peso. Una caja con un plomo en una esquina y otra vacía son iguales en la foto. Si la mano las coge por el centro de lo que ve, una de las dos se le tuerce.

¿Cómo lo sabes tú? Al levantarla un poquito notas que la muñeca se te va. Eso es un **par**, y lo nota la piel. Después de una vez, ya coges el martillo por donde toca sin pensarlo: has aprendido a **verlo** pesado por la cabeza. En 6.4 la mano hará lo primero, y en la etapa 7, lo segundo.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Comprobar solo que las fuerzas suman cero | El objeto gira en la mano | Hay que comprobar los pares también |
| Medir la distancia desde un sitio en una fuerza y desde otro en la siguiente | Los pares no cuadran | Se elige **un** eje, el que sea, y se miden todas desde él |
| Olvidar el peso | Falta una fuerza | El peso también empuja, y desde el centro de gravedad |
| Coger por el centro de la forma | Se tuerce | Coge cerca del centro del **peso** |

## 8. Qué está simplificado

- **Casi todo en plano.** En el espacio el par es una flecha, y la fórmula tiene tres partes como la del apartado 3. La hace `np.cross(sitio, fuerza)`.
- **Dedos de un punto.** Una yema de verdad es blanda y toca en una mancha. Eso le permite, además, frenar un poco el giro sobre sí misma.
- **La mesa se inclina muy despacio.** De golpe, vuelca antes.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `inclinar(ancho, alto, roce, lastre)` | Inclina la mesa medio grado cada vez. Como en P6.1, lo que gira es la gravedad |
| `mesa.body("caja").xmat[8]` | El coseno de lo tumbada que está la caja |
| `flecha(cuadro, sitio, fuerza, color)` | Dibuja una fuerza |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Par | Distancia al eje por la fuerza que va de través. Es lo que hace girar. También, *momento* o *torque* |
| Centro de gravedad | El punto donde se puede imaginar todo el peso junto |
| Equilibrio | Fuerzas que suman cero y pares que suman cero |

**Sigue en P6.2**: dos agarres parecen iguales, y uno se cae al primer empujón. Vas a aprender a distinguirlos **antes** de probarlos.
''')]
