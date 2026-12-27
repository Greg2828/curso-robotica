"""El cuaderno C7.4: el centro de masas de un vaso que se llena, el oleaje y la resonancia. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
def agitar(aceleraciones, periodo, freno=0.04, paso=0.001):
    """El agua, como una masa con muelle, dentro de un vaso que acelera. Devuelve los grados que se inclina el agua en cada paso."""
    w, sitio, velocidad, grados = 2 * np.pi / periodo, 0.0, 0.0, []
    for a in aceleraciones:
        velocidad = velocidad + (-w**2 * sitio - 2 * freno * w * velocidad - a) * paso
        sitio = sitio + velocidad * paso
        grados.append(np.degrees(np.arctan(w**2 * sitio / 9.81)))
    return np.array(grados)

def aceleracion_del_viaje(distancia, tiempo, total, paso=0.001):
    """La aceleración de la curva suave de P7.1, y ceros después de llegar."""
    t = np.arange(0, total, paso) / tiempo
    return np.where(t < 1, distancia / tiempo**2 * (60 * t - 180 * t**2 + 120 * t**3), 0)

print("Taller listo.")
'''

C = [md(r'''
# C7.4 · El centro y la ola

**Etapa 7, coge y deja. Cuaderno de ciencia.** Acompaña a P7.4.

## Qué vas a entender hoy

Un vaso medio lleno parece una cosa. Son dos: el papel, que va donde lo llevas, y el agua, que va donde quiere.

1. Dónde está el centro de un vaso, y por qué primero **baja** y luego sube al llenarlo.
2. Por qué, al arrancar, el agua se inclina: es el ascensor de C7.2, tumbado.
3. Que el agua tiene su propio **ritmo**, y depende del ancho del vaso.
4. Qué pasa si la meneas justo a ese ritmo. Es la razón de que se derrame el café al andar.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Dónde se equilibra un balancín con un niño y un adulto?", "Más cerca del adulto: donde los pares suman cero (C6.1)."),
    ("Si la carga acelera, ¿aguantas solo el peso?", "No: el peso y lo que cuesta acelerarla (C7.2)."),
    ("¿Qué hace un muelle con una masa, si nadie lo frena?", "Ir y venir, siempre al mismo ritmo (P1.5)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. El centro de dos cosas

El **centro de masas** es el punto por el que podrías sostener algo con un dedo sin que se incline. Si tienes dos cosas, está entre las dos, más cerca de la que más pesa. La cuenta es una **media con peso**:

$$\text{centro} = \frac{m_1 \cdot h_1 + m_2 \cdot h_2}{m_1 + m_2}$$

En nuestro vaso, una cosa es el papel: 15 gramos, con su centro a 70 mm de la mesa. La otra, el agua. Con `lleno` milímetros, su centro está a la mitad: `lleno / 2`.
'''), *turno('''
Escríbelo: `(papel * 70 + agua * lleno / 2) / (papel + agua)`. `papel` y `agua` son gramos.
''', '''def centro_del_vaso(papel, agua, lleno):
    return ...

comprueba(limpio(respuesta_de(centro_del_vaso, 15.0, 15.0, 20.0)), 40.0)
listo_1 = hecho(centro_del_vaso, 15.0, 15.0, 20.0)
if listo_1:
    llenos = np.arange(0, 131)
    aguas = np.pi * 3.5**2 * llenos / 10                     # gramos: un centímetro cúbico de agua pesa un gramo
    plt.figure(figsize=(7, 3))
    for papel, nombre, color in [(15, "de papel, 15 g", AZUL), (150, "de cristal, 150 g", VERDE)]:
        centros = centro_del_vaso(papel, aguas, llenos)
        abajo = np.argmin(centros)
        plt.plot(llenos, centros, color=color, label=nombre)
        plt.plot(llenos[abajo], centros[abajo], "o", color=color)
        print(f"Vaso {nombre}: lo más bajo que llega el centro es a {con_coma(centros[abajo])} mm, con {llenos[abajo]} mm de agua")
    plt.plot(llenos, llenos, color=GRIS, linestyle=":", label="la superficie del agua")
    plt.xlabel("mm de agua")
    plt.ylabel("altura del centro (mm)")
    plt.ylim(0, 80)
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return (papel * 70 + agua * lleno / 2) / (papel + agua)'''],
    "`(papel * 70 + agua * lleno / 2) / (papel + agua)`.",
    "Vacío, el centro está a media altura. Echas un poco de agua, y **baja**: hay más peso abajo. Sigues echando, y vuelve a subir. Fíjate en dónde da la vuelta: justo cuando la superficie del agua está a la **misma altura** que el centro. Tiene su lógica. El agua que echas por debajo del centro lo baja, y la que echas por encima, lo sube. El vaso más difícil de tumbar no es el lleno ni el vacío. Es el que lleva un dedo o dos de agua.",
    titulo="Una media con peso"), md(r'''
## 3. Colgado o de puntillas

Coges el vaso por un punto. El centro de masas puede quedar **por debajo** de tus dedos o **por encima**. Si se inclina un poco, el peso hace un par (C6.1). Por debajo, ese par lo **endereza**, como un columpio. Por encima, lo **tumba** más, como un palo de escoba en la mano.

$$\text{par} = \text{masa} \cdot 9{,}81 \cdot \text{brazo} \cdot \sin(\text{inclinación})$$

`brazo` es cuánto hay de los dedos al centro. Positivo, si el centro está por debajo.
'''), *turno('''
En kilos, metros y grados: `masa * 9.81 * brazo * np.sin(np.radians(inclinacion))`.
''', '''def par_que_endereza(masa, brazo, inclinacion):
    return ...

comprueba(limpio(respuesta_de(par_que_endereza, 1.0, 0.1, 90.0), 3), 0.981)
listo_2 = listo_1 and hecho(par_que_endereza, 1.0, 0.1, 90.0)
if listo_2:
    print("Inclinado 10 grados, con los dedos a tal altura, el vaso casi lleno (120 mm de agua):")
    agua = np.pi * 3.5**2 * 12
    centro = centro_del_vaso(15, agua, 120)
    for dedos in [120, 85, 60, 30]:
        par = par_que_endereza((15 + agua) / 1000, (dedos - centro) / 1000, 10.0)
        print(f"   dedos a {dedos:>3} mm: {con_coma(1000 * par):>6} milésimas de N·m. {'Se endereza solo' if par > 0 else 'Se tumba más'}")''', [
    '''    return masa * 9.81 * brazo * np.sin(np.radians(inclinacion))'''],
    "`masa * 9.81 * brazo * np.sin(np.radians(inclinacion))`.",
    "Nuestra mano lo coge a 85 mm, y el centro del vaso lleno está a unos 60. Queda **por debajo**, y el propio peso ayuda. Si lo cogiera por la base, tendría que ir corrigiendo todo el rato. Tú también coges los vasos de la mitad para arriba, y nadie te lo ha explicado.",
    titulo="Los dedos, por encima del centro"), md(r'''
## 4. El ascensor tumbado

El vaso acelera hacia un lado. El agua no se entera, y se queda atrás. Vista desde dentro del vaso, es como si la gravedad se hubiera **torcido**. La superficie se pone de través a esa gravedad nueva:

$$\text{inclinación} = \arctan\left(\frac{\text{aceleración}}{9{,}81}\right)$$
'''), *turno('''
En grados: `np.degrees(np.arctan(aceleracion / 9.81))`.
''', '''def inclinacion_del_agua(aceleracion):
    return ...

comprueba(limpio(respuesta_de(inclinacion_del_agua, 9.81), 1), 45.0)
listo_3 = listo_2 and hecho(inclinacion_del_agua, 9.81)
if listo_3:
    print("Llevar el vaso 30 cm con la curva suave:")
    for tiempo in [2.0, 1.5, 1.1, 0.9, 0.7, 0.5]:
        a = 5.77 * 0.30 / tiempo**2
        ola = np.abs(agitar(aceleracion_del_viaje(0.30, tiempo, tiempo + 1), 0.276)).max()
        print(f"   en {con_coma(tiempo)} s: la cuenta dice {round(inclinacion_del_agua(a)):>2} grados. El agua que se balancea llega a {round(ola)}")''', [
    '''    return np.degrees(np.arctan(aceleracion / 9.81))'''],
    "`np.degrees(np.arctan(aceleracion / 9.81))`.",
    "Yendo despacio, la cuenta acierta: el agua se inclina lo que dice la gravedad torcida. Con prisa, llega a **más**: 50 grados en vez de 35. ¿De dónde salen los otros quince? De que el agua no se inclina y se queda quieta. Coge carrerilla, se pasa, y vuelve. Tiene su propio ritmo.",
    titulo="La gravedad torcida"), md('''
El truco del camarero sale de aquí. Al arrancar, **inclina** la bandeja hacia delante justo ese ángulo. Para el agua, entonces, la gravedad sigue saliendo recta por el fondo del vaso, y no se entera de nada. Nuestra muñeca podría hacerlo. No la dejamos porque el hito pide no inclinar el vaso.

**Buen sitio para parar.**
'''), md(r'''
## 5. El ritmo del agua

Dale un golpecito a un vaso. El agua va y viene, siempre al mismo ritmo. No depende de lo fuerte que le des, sino del **ancho** del vaso. Para un recipiente redondo y con agua suficiente:

$$\text{tiempo de una ola} = 2\pi\sqrt{\frac{\text{radio}}{1{,}841 \cdot 9{,}81}}$$

El 1,841 sale de unas funciones que inventó Bessel para los tambores, que también son redondos.
'''), *turno('''
Con el radio en metros: `2 * np.pi * np.sqrt(radio / (1.841 * 9.81))`.
''', '''def tiempo_de_una_ola(radio):
    return ...

comprueba(limpio(respuesta_de(tiempo_de_una_ola, 0.035), 3), 0.277)
listo_4 = listo_3 and hecho(tiempo_de_una_ola, 0.035)
if listo_4:
    for nombre, radio in [("un vasito de café", 0.025), ("nuestro vaso", 0.035), ("una taza grande", 0.045), ("una olla", 0.12), ("un cubo de fregar", 0.15), ("una piscina redonda", 3.0)]:
        periodo = tiempo_de_una_ola(radio)
        print(f"{nombre:<22} una ola cada {con_coma(periodo, 2)} s, o {con_coma(1 / periodo)} por segundo")''', [
    '''    return 2 * np.pi * np.sqrt(radio / (1.841 * 9.81))'''],
    "`2 * np.pi * np.sqrt(radio / (1.841 * 9.81))`.",
    "Cuanto más ancho, más lento. Una persona andando da unos **dos pasos** por segundo. Mira cuáles de la lista se le parecen: la olla y el cubo de fregar. Por eso es tan difícil llevar un cubo lleno sin mojarse los pies. Y la taza de café tampoco se libra. Andar no es un meneo limpio: dentro de cada paso hay tirones más rápidos, y esos sí llegan a su ritmo.",
    titulo="Cuanto más ancho, más lento"), md(r'''
## 6. Empujar a tiempo

Para columpiar a alguien no hace falta fuerza. Hace falta empujar **a tiempo**. Si empujas al ritmo del columpio, cada empujón se suma al anterior. Eso es la **resonancia**, y al agua le pasa lo mismo. Si no hay freno, el movimiento crece tantas veces:

$$\text{aumento} = \frac{1}{\left|1 - (f / f_{\text{agua}})^2\right|}$$

`f` es a qué ritmo la meneas, y `f_agua`, su ritmo propio.
'''), *turno('''
Escríbelo: `1 / np.abs(1 - (f / f_agua)**2)`.
''', '''def aumento(f, f_agua):
    return ...

comprueba(limpio(respuesta_de(aumento, 1.0, 2.0), 3), 1.333)
listo = listo_4 and hecho(aumento, 1.0, 2.0)
if listo:
    f_agua = 1 / tiempo_de_una_ola(0.035)
    ritmos, t = np.arange(0.5, 7.0, 0.1), np.arange(0, 8, 0.001)
    llega = [np.abs(agitar(0.3 * np.sin(2 * np.pi * f * t), 1 / f_agua)).max() for f in ritmos]
    quieto = inclinacion_del_agua(0.3)
    plt.figure(figsize=(7, 3))
    plt.plot(ritmos, llega, color=AZUL, label="agitando de verdad")
    plt.plot(ritmos, np.minimum(quieto * aumento(ritmos, f_agua), 40), color=ROJO, linestyle="--", label="la cuenta, sin freno")
    plt.axvline(f_agua, color=GRIS, linestyle=":")
    plt.xlabel("meneos por segundo")
    plt.ylabel("grados que llega a inclinarse")
    plt.ylim(0, 40)
    plt.legend()
    plt.show()
    print(f"Con el mismo meneo, muy suave: a 1 por segundo, {con_coma(llega[5])} grados. A {con_coma(f_agua)} por segundo, {con_coma(max(llega))}")''', [
    '''    return 1 / np.abs(1 - (f / f_agua)**2)'''],
    "`1 / np.abs(1 - (f / f_agua)**2)`.",
    "El **mismo** meneo, que apenas se nota. A un ritmo cualquiera, el agua se mueve un par de grados. A su ritmo, veinte: nueve veces más. La cuenta sin freno (la roja) dice que crecería hasta el infinito. La de verdad se para en algún sitio, porque el agua se frena un poco en cada ola. Y pasado ese ritmo, ocurre algo curioso: si la meneas **muy** deprisa, casi ni se entera.",
    titulo="El columpio"), md('''
> **Para recordar:** lo que se mueve por dentro tiene su propio ritmo. Tan importante como la fuerza con que lo mueves es **cuándo**.

## 7. Y la cámara, ¿qué pinta aquí?

El ritmo del agua se puede **ver**. Con una foto cada tres centésimas de segundo, en una ola caben ocho o nueve. Bastan para contar cuánto tarda en ir y volver, y de ahí sale lo ancho que es el vaso por dentro, sin medirlo. Y al revés: si sabes el ancho y las olas no cuadran, lo de dentro no es agua. La miel, por ejemplo, no hace olas: se frena antes.

Es la idea de P1.3, cuando la mano pesaba cubos mirando cómo respondían.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Tratar el vaso lleno como un cilindro macizo que pesa lo mismo | Calculas bien la fuerza y mal la ola | Una parte va con el vaso, y otra se balancea |
| «Más despacio siempre es mejor» | Si vas y vienes al ritmo del agua, derramas yendo despacio | Mira también el ritmo |
| Coger por debajo del centro | Hay que corregir sin parar | Los dedos, por encima |

## 9. Qué está simplificado

- **Solo la primera ola.** Hay más, más pequeñas y rápidas.
- **Olas pequeñas.** Con mucha inclinación el agua salpica, rompe y gira, y la cuenta deja de valer.
- **El freno lo hemos puesto a ojo:** un 4 por ciento, que es lo normal en vasos pequeños de agua. La sopa tiene más.
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Centro de masas | El punto por el que se sostiene en equilibrio. Una media con peso |
| Ritmo propio (frecuencia natural) | Las veces por segundo que algo va y viene si lo dejas solo |
| Resonancia | Lo que crece un movimiento cuando lo empujas a su ritmo |

**Sigue en P7.5**: averiguar dónde está la cámara, que hasta hoy se lo hemos regalado.
''')]
